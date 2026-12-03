# Clase 167 — ONNX y ONNX Runtime: portabilidad e inference optimizada

> Parte: **2 — Deep Learning** · Fuente: [ONNX docs](https://onnx.ai/) + ONNX Runtime team blogs. ⏱️ Duración estimada: **80 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Dominar **ONNX** (formato intermedio) y **ONNX Runtime** (runtime cross-platform) — la solución portable para inference: entrenás en TF/PyTorch/JAX, exportás a ONNX, corrés en cualquier hardware (CPU, GPU NVIDIA, GPU AMD, mobile, browser, edge). Conocer **TensorRT** (NVIDIA-specific, mayor performance).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Exportar modelos: `torch.onnx.export`, `tf2onnx.convert`.
- Cargar e inferir con `onnxruntime.InferenceSession`.
- Elegir **execution provider**: CPU, CUDA, TensorRT, OpenVINO, DirectML, CoreML.
- Optimizar modelos: graph optimization, quantization int8/fp16.
- Reconocer cuándo ONNX vs TF Serving vs vLLM (LLMs).

## 🗺️ Temas

- ONNX como protocolo (protobuf): operator set + tensor types.
- Conversión: cada framework tiene su exporter.
- Verificación: outputs deben coincidir framework ↔ ONNX (±1e-5).
- Optimization: graph simplification, layer fusion.
- Quantization: dynamic, static (con calibration), QAT.
- Execution providers: priority order.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| ONNX | Formato abierto que describe un modelo como un grafo de operaciones con pesos. |
| Opset | Versión del catálogo de operaciones que usa el archivo. |
| ONNX Runtime | Programa que carga ese archivo y lo ejecuta. |
| Execution provider | Componente que ejecuta operaciones en un hardware concreto. |
| Cuantización | Representar números con menos bits, por ejemplo enteros de 8. |

**Recorrido de la lección:** el problema → la intuición → un grafo a mano → fusión de operaciones → cuantización → exportar y ejecutar → verificación y diagnóstico → práctica.

### 1. El problema que resuelve

Entrenaste con un framework, pero el destino es otro: un servidor sin ese framework, una app móvil, un navegador. Reescribir el modelo a mano es lento y propenso a errores. ONNX separa **qué calcula** el modelo de **con qué se entrenó**.

### 2. La intuición

Es como una partitura: no importa con qué instrumento se compuso, cualquier músico que lea la notación puede tocarla. El exportador escribe la partitura; el runtime la toca. Si usás una nota que el músico no conoce (una operación sin equivalente), la obra no se puede interpretar.

![Distintos frameworks exportan a ONNX y el runtime ejecuta en distintos hardwares](img/onnx-puente.svg)

### 3. Un grafo a mano

Una capa densa con ReLU es `MatMul`, `Add`, `Relu`. Con `x = [1, 2]`, `W = [[1, −1], [0.5, 1]]` y `b = [0, −2]`:

1. `x·W = [1·1 + 2·0.5, 1·(−1) + 2·1] = [2, 1]`
2. `+ b = [2, −1]`
3. `Relu = [2, 0]`

Un archivo ONNX guarda justamente una lista de nodos así, con nombres de entradas y salidas. Este mini intérprete (no usa la librería `onnx`) muestra la idea:

```python
import numpy as np

pesos = {"W": np.array([[1.0, -1.0], [0.5, 1.0]]), "b": np.array([0.0, -2.0])}
nodos = [("MatMul", ["x", "W"], "h"),
         ("Add", ["h", "b"], "z"),
         ("Relu", ["z"], "y")]
operaciones = {"MatMul": np.matmul, "Add": np.add,
               "Relu": lambda v: np.maximum(v, 0),
               "Gemm": lambda a, W, b: a @ W + b}

def ejecutar(grafo, x):
    valores = dict(pesos, x=x)
    for tipo, entradas, salida in grafo:               # en orden de dependencias
        funcion = operaciones.get(tipo)
        valores[salida] = funcion(*[valores[n] for n in entradas])
    return valores.get("y")

x = np.array([[1.0, 2.0]])
print(ejecutar(nodos, x))
```

### 4. Optimizar el grafo sin cambiar el resultado

Un runtime puede **fusionar** nodos: `MatMul` + `Add` se convierten en un único `Gemm`. Hay menos resultados intermedios y más margen para usar rutinas optimizadas.

```python
fusionado = [("Gemm", ["x", "W", "b"], "z"),
             ("Relu", ["z"], "y")]
print(len(nodos), "nodos ->", len(fusionado))
print("misma salida:", np.allclose(ejecutar(nodos, x), ejecutar(fusionado, x)))
```

En ONNX Runtime esto se controla con `graph_optimization_level`; no hay que reescribir el grafo a mano.

### 5. Cuantizar: menos bits, algo de error

La idea básica es guardar enteros y un factor de escala: `peso ≈ escala · entero`.

```python
import numpy as np

rng = np.random.default_rng(0)
W32 = rng.normal(0, 0.5, (256, 128)).astype(np.float32)
X = rng.normal(0, 1, (500, 256)).astype(np.float32)

escala = np.abs(W32).max() / 127
W8 = np.round(W32 / escala).astype(np.int8)
Wq = W8.astype(np.float32) * escala            # reconstrucción

error = np.abs(X @ W32 - X @ Wq)
print("bytes:", W32.nbytes, "->", W8.nbytes)
print("error máximo de peso:", f"{np.abs(W32 - Wq).max():.4f}", "| media escala:", f"{escala / 2:.4f}")
print("error relativo de salida:", f"{error.mean() / np.abs(X @ W32).mean():.2%}")

W32[0, 0] = 200.0                               # un solo valor atípico
escala = np.abs(W32).max() / 127
Wq = np.round(W32 / escala) * escala
print("pesos que quedan en cero:", f"{np.mean(Wq == 0):.0%}")
```

![Error relativo de salida según el número de bits, con y sin un valor atípico](img/cuantizacion.svg)

Los pesos ocupan 4 veces menos y el error de redondeo no supera media escala. Pero un solo valor atípico agranda la escala y una gran parte de los pesos cae a cero. Para eso existen la escala **por canal** y la calibración cuidadosa de rangos. En la cuantización **estática** los rangos de las activaciones se fijan con datos de calibración; en la **dinámica** se calculan en cada ejecución.

Un archivo cuantizado no es necesariamente 4 veces más chico (pueden quedar cosas sin cuantizar) ni siempre más rápido.

### 6. Exportar y ejecutar de verdad

Requiere PyTorch y ONNX Runtime; no se ejecutó acá:

```text
import onnx, onnxruntime as ort, torch

modelo.eval()                                   # dropout y batchnorm en modo inferencia
ejemplo = torch.randn(1, 3, 224, 224)
torch.onnx.export(modelo, ejemplo, "m.onnx", opset_version=17,
                  input_names=["input"], output_names=["output"],
                  dynamic_axes={"input": {0: "batch"}, "output": {0: "batch"}})
onnx.checker.check_model(onnx.load("m.onnx"))

opciones = ort.SessionOptions()
opciones.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
sesion = ort.InferenceSession("m.onnx", opciones,
                              providers=["CUDAExecutionProvider", "CPUExecutionProvider"])
print(sesion.get_providers())                   # confirmar cuáles quedaron activos
salida = sesion.run(None, {"input": ejemplo.numpy()})
```

Los *providers* se listan por prioridad: lo que el primero no pueda ejecutar lo toma el siguiente. Según la versión de PyTorch, el exportador por defecto puede preferir `dynamic_shapes` y un opset más nuevo: leé los avisos.

### 7. Verificación, diagnóstico y qué sigue

1. Compará salidas del original y de ONNX con **muchas** entradas, incluidos tamaños de lote distintos.
2. Si difieren, revisá `eval()`, preprocesamiento y tipos antes de culpar al conversor.
3. Si es lento, confirmá el provider activo: puede haber caído a CPU.
4. Tras cuantizar, medí la **métrica del problema**, no solo la diferencia numérica.

Usá ONNX cuando el destino de ejecución difiere del de entrenamiento. Aporta poco si ya servís con el mismo framework y cumplís la latencia, y puede no servir si el modelo tiene operaciones que no exportan. En la **clase 168** el destino es un servicio administrado en la nube.

### Practicá antes de los ejercicios

1. Con `escala = 0.01`, ¿qué entero representa 0.537 y qué valor se reconstruye?
2. ¿Qué indica el opset?
3. ¿Por qué probar un lote de tamaño distinto al del ejemplo exportado?
4. Pediste CUDA y `get_providers()` solo muestra CPU. ¿Qué significa?

**Respuestas**

1. 54; se reconstruye 0.54.
2. La versión del conjunto de operaciones y su semántica.
3. Porque una dimensión pudo quedar fija en el grafo.
4. El provider de GPU no se cargó (paquete, drivers o versiones) y está corriendo en CPU.

### Ideas para llevarte

- ONNX es un grafo con pesos, independiente del framework.
- Fusionar operaciones no debe cambiar el resultado más allá del redondeo.
- Cuantizar ahorra espacio a cambio de error: medilo.
- Verificá siempre las salidas y el provider activo.

## 📖 Definiciones y características

- **ONNX**: formato; archivo `.onnx`.
- **Opset version**: versión del set de ops. Higher = newer ops (ej. opset 17 agrega `LayerNormalization`).
- **InferenceSession**: objeto runtime que carga modelo y ejecuta.
- **Execution Provider (EP)**: backend de hardware. ORT los prueba en orden de prioridad y asigna cada operación al primero que la soporte.
- **`onnxruntime-gpu`**: pip package específico para CUDA.
- **`onnxruntime-directml`**: Windows GPU (AMD/Intel via DirectX).

## 📂 Dataset / recursos

- Modelo de clases anteriores (Fashion-MNIST o ResNet preentrenado).
- Librerías: `onnx`, `onnxruntime` o `onnxruntime-gpu`, `tf2onnx` (TF), `torch.onnx` built-in.

## 🧪 Ejercicios

1. **PyTorch → ONNX**: `torch.onnx.export(model, dummy_input, 'model.onnx', opset_version=17, input_names=['input'], output_names=['output'])`.
2. **TF → ONNX**: `python -m tf2onnx.convert --saved-model dir/ --output model.onnx --opset 17`.
3. **Inference**: `sess = ort.InferenceSession('model.onnx', providers=['CUDAExecutionProvider', 'CPUExecutionProvider'])`. Verificar outputs.
4. **Graph optimization**: `sess_options.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL`.
5. **Quantization**: `onnxruntime.quantization.quantize_dynamic('model.onnx', 'model_q.onnx', weight_type=QuantType.QUInt8)`.

## 📝 Homework verificable

Exportar y deployar un modelo CNN ya entrenado:

1. PyTorch ResNet50 preentrenado → ONNX.
2. Quantization dynamic.
3. Comparar latencia + accuracy: PyTorch CUDA vs ORT CUDA vs ORT CPU vs ORT CPU quantized.
4. Verificar correctness (output diff < 1e-4 vs PyTorch).

**Criterio de aceptación**: ORT CUDA ≥ PyTorch CUDA en velocidad; quantization reduce tamaño (objetivo ~4×) con < 1 pp accuracy loss; en CNNs, ONNX Runtime recomienda cuantización estática.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `opset version X not supported` | EP version vieja. **Fix**: actualizar onnxruntime. |
| Output diff vs framework grande | Conversión incompleta (custom ops). **Fix**: `verbose=True` en export, identificar op problemática. |
| CUDA provider no disponible | Falta `onnxruntime-gpu` install. **Fix**: `pip install onnxruntime-gpu`. |
| Dynamic axes mal | Mal export. **Fix**: `dynamic_axes={'input': {0: 'batch'}}`. |
| Quantization rompe accuracy | Modelo sensible. **Fix**: usar static quantization con calibration set. |

## ❓ Preguntas frecuentes

**❓ ONNX vs TensorRT?**

ONNX Runtime + TensorRT EP combina ambos: ORT como interfaz, TensorRT como backend para GPUs NVIDIA. Best of both.

**❓ ONNX en mobile?**

ONNX Runtime Mobile: optimizado para Android/iOS. Soporta CoreML, NNAPI delegates.

**❓ ONNX en browser?**

ONNX Runtime Web (sucesor de ONNX.js): corre en WebGL/WebGPU/WASM.

**❓ LLMs con ONNX?**

Posible (especialmente con `onnxruntime-genai`). vLLM/TGI siguen siendo mejores para LLMs grandes.

**❓ Triton vs ORT?**

Triton (NVIDIA) puede servir modelos ONNX como uno de sus backends. Triton para infra multi-modelo; ORT solo para inference.

## 🔗 Referencias

- [ONNX](https://onnx.ai/).
- [ONNX Runtime](https://onnxruntime.ai/).
- [ONNX Runtime Mobile](https://onnxruntime.ai/docs/tutorials/mobile/).
- [ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-167-onnx-onnx-runtime-portabilidad-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-167-onnx-onnx-runtime-portabilidad-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 168 — Despliegue en Vertex AI](../168-despliegue-en-vertex-ai/README.md)
