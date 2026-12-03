# Clase 166 — TF Serving + gRPC (+ ONNX, TensorRT, vLLM/TGI)

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 19** § *Deploying a Model to a Service* + docs ONNX, TensorRT, vLLM, TGI. ⏱️ Duración estimada: **100 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Servir un modelo entrenado a producción. Aprender **TF Serving** (oficial de TensorFlow, gRPC/REST, batching) y las **alternativas modernas multi-framework**: **ONNX + ONNX Runtime** (portable a cualquier framework / runtime), **TensorRT** (NVIDIA, máxima velocidad en GPU NVIDIA), y para **LLMs**: **vLLM** y **TGI** (Text Generation Inference) — específicos del caso autoregresivo con continuous batching.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Exportar un modelo Keras a SavedModel: `model.export('servable/1/')` (Keras 3).
- Levantar TF Serving con Docker: `docker run -p 8501:8501 -v $PWD/servable:/models/m tensorflow/serving --model_name=m`.
- Hacer requests REST/gRPC.
- Exportar a **ONNX** con `tf2onnx` / `torch.onnx.export`, servir con **ONNX Runtime**.
- Conocer cuándo usar **TensorRT** (latencia mínima en GPU NVIDIA) o **vLLM/TGI** (LLMs).

## 🗺️ Temas

- SavedModel format (TF nativo).
- TF Serving: configuración, versioning, model warm-up, batching.
- gRPC vs REST: gRPC más rápido (binary protobuf); REST más simple.
- **Complemento moderno**: ONNX/ONNX Runtime, TensorRT, vLLM/TGI.

## 📌 Versión profundizada — 2026

El tema moderno que antes vivía como complemento dentro de esta clase ahora tiene su(s) clase(s) propia(s) con patrón completo, ejercicios y homework:

- 👉 [Clase 167 — ONNX y ONNX Runtime: portabilidad e inference optimizada](../167-onnx-onnx-runtime-portabilidad/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Servir | Dejar un modelo cargado y respondiendo pedidos por red. |
| SavedModel | Carpeta con el cómputo y los pesos de un modelo TensorFlow. |
| REST / gRPC | Dos formas de pedir: JSON sobre HTTP, o mensajes binarios Protocol Buffers sobre HTTP/2. |
| Latencia P99 | Tiempo que el 99 % de los pedidos no supera. |
| Batching | Juntar varios pedidos y procesarlos en una sola pasada. |

**Recorrido de la lección:** el problema → la intuición → exportar y pedir → tamaño de los mensajes → batching → percentiles → verificación y diagnóstico → práctica.

### 1. El problema que resuelve

Un modelo en un notebook solo le sirve a quien lo tiene abierto. Para que una aplicación lo use hacen falta un proceso estable, un contrato de entrada y salida, versiones y una forma de actualizar sin cortar el servicio. Cargar el modelo dentro de cada aplicación obliga a repetir pesos, dependencias y despliegues.

### 2. La intuición

Es la diferencia entre cocinar en tu casa y tener un restaurante: el cliente no entra a la cocina; entrega un pedido en un formato acordado y recibe un plato. La cocina puede cambiar de receta (versión 2) sin que el cliente cambie cómo pide.

![Cliente, servidor de modelos y carpetas de versiones](img/serving.svg)

### 3. El mecanismo paso a paso

1. **Exportar** a una carpeta numerada: `servable/1/`. El número es la versión.
2. **Levantar** TensorFlow Serving apuntando a la carpeta padre.
3. **Pedir** por REST (puerto 8501) o gRPC (puerto 8500).
4. **Publicar la versión 2** copiando `servable/2/`; por defecto se sirve la de número más alto.

Nada de esto se ejecutó acá (requiere TensorFlow y Docker):

```text
# Python (Keras 3)
modelo.export("servable/1")          # genera saved_model.pb y variables/

# terminal
docker run -p 8500:8500 -p 8501:8501 \
  -v "$PWD/servable:/models/m" -e MODEL_NAME=m tensorflow/serving

saved_model_cli show --dir servable/1 --all     # nombres y formas de la signature
```

Mirá la signature antes de escribir el cliente: los nombres de entrada y salida salen de ahí. Un cliente REST y uno gRPC:

```text
import numpy as np, requests, grpc, tensorflow as tf
from tensorflow_serving.apis import predict_pb2, prediction_service_pb2_grpc

r = requests.post("http://localhost:8501/v1/models/m:predict",
                  json={"instances": X[:3].tolist()}, timeout=5)
r.raise_for_status()
y_rest = np.array(r.json().get("predictions"))

canal = grpc.insecure_channel("localhost:8500")     # solo para pruebas locales
stub = prediction_service_pb2_grpc.PredictionServiceStub(canal)
req = predict_pb2.PredictRequest()
req.model_spec.name = "m"
req.model_spec.signature_name = "serving_default"
req.inputs[NOMBRE_ENTRADA].CopyFrom(tf.make_tensor_proto(X[:3]))
resp = stub.Predict(req, timeout=5.0)
```

### 4. Por qué importa el formato del mensaje

JSON escribe cada número como texto. El formato binario manda los bytes. Se puede medir sin servidor, con tres imágenes sintéticas de 28×28:

```python
import json
import numpy as np

rng = np.random.default_rng(0)
X = rng.random((3, 28, 28), dtype=np.float32)

texto = len(json.dumps({"instances": X.tolist()}).encode())
binario = len(X.tobytes())
print("JSON:", texto, "bytes | binario:", binario, "bytes | factor:", round(texto / binario, 1))
```

Esto compara solo la **carga útil**; gRPC suma algo de envoltura, y los valores aleatorios tienen muchos decimales (con píxeles enteros el JSON sería más corto). La ventaja pesa con tensores grandes y casi no se nota si el modelo tarda mucho más que el transporte. REST sigue siendo cómodo para depurar con `curl`.

### 5. Batching: más pedidos por segundo, algo de espera

Una GPU puede procesar 32 ejemplos juntos en bastante menos que 32 veces el tiempo de uno. Supongamos un modelo de costo (**inventado para ilustrar**): cada lote cuesta 8 ms fijos más 0.5 ms por ejemplo.

```python
for n in (1, 8, 32, 128):
    ms = 8 + 0.5 * n
    print(f"lote {n:3}: {ms:5.1f} ms | {1000 * n / ms:6.0f} ejemplos/s")
```

![Throughput y tiempo por lote según el tamaño del lote en un modelo de costo ilustrativo](img/batching.svg)

El rendimiento sube, pero cada pedido tarda lo que tarda **todo su lote**, más la espera para completarlo. Por eso el batching tiene dos perillas: tamaño máximo y tiempo máximo de espera. En TensorFlow Serving no está activado por defecto: se habilita con `--enable_batching` y se ajusta con un archivo de parámetros.

### 6. Medir la cola, no solo el promedio

```python
import numpy as np

rng = np.random.default_rng(0)
latencias = rng.normal(20, 2, 1000)          # ms, sintéticas
latencias[:20] += 400                        # 2 % de pedidos muy lentos
print("media:", latencias.mean().round(1),
      "| P50:", np.percentile(latencias, 50).round(1),
      "| P99:", np.percentile(latencias, 99).round(1))
```

La mediana parece sana y la media apenas avisa, pero el P99 revela que algunos usuarios esperan muchísimo. Una causa posible es el arranque en frío. El **warm-up** (un archivo `tf_serving_warmup_requests` en `assets.extra/` de la versión) ejecuta pedidos de ejemplo al cargar, para que la primera consulta real no pague la inicialización.

Al comparar servidores, usá la misma máquina, las mismas entradas y la misma concurrencia, e informá por separado los primeros pedidos.

### 7. Verificación, diagnóstico y alternativas

Antes de mirar velocidad, comprobá que las predicciones **coincidan** con las del modelo original dentro de una tolerancia. Una API rápida con el preprocesamiento mal aplicado solo se equivoca rápido.

| Síntoma | Qué mirar |
|---|---|
| 404 del modelo | `MODEL_NAME`, ruta montada y carpeta numérica. |
| Error de forma o de nombre | La signature del SavedModel. |
| Resultados distintos | Normalización y tipo de dato en el cliente. |
| P99 alto | Warm-up, tamaño de lote y saturación. |

Alternativas según el caso: ONNX Runtime si querés independencia del framework (clase 167), TensorRT para exprimir GPU NVIDIA, y vLLM o TGI para modelos de lenguaje, que generan token por token y necesitan otro tipo de batching (clase 151). Si solo un proceso usa el modelo y corre por lotes de noche, quizá no necesitás ningún servidor.

### Practicá antes de los ejercicios

1. Tenés `servable/1` y `servable/3`. ¿Cuál se sirve por defecto?
2. ¿Qué pasa con la latencia individual si agrandás mucho el tiempo de espera del batching?
3. ¿Por qué no alcanza el promedio de latencia?
4. ¿Por qué `insecure_channel` no es apto para producción?

**Respuestas**

1. La 3, el número más alto.
2. Puede subir, sobre todo con poco tráfico, porque cada pedido espera compañeros que no llegan.
3. Mezcla y oculta los pocos pedidos muy lentos.
4. No cifra ni autentica la conexión.

### Ideas para llevarte

- Servir es ofrecer un contrato estable sobre un modelo versionado.
- gRPC manda binario; REST es más fácil de inspeccionar.
- Batching cambia latencia por rendimiento: medí los dos.
- Primero correctitud, después velocidad.
- Reportá percentiles, no solo medias.

## 📖 Definiciones y características

- **SavedModel**: formato TF para modelos servibles (variables + graph + signature).
- **Signature**: contrato del modelo (`predict` con inputs/outputs nombrados).
- **TF Serving**: server escrito en C++, batching (se activa con `--enable_batching`), versioning.
- **gRPC**: protocolo binario sobre HTTP/2. Más rápido que REST.
- **ONNX**: formato intermedio standard.
- **TensorRT**: optimizador NVIDIA específico.
- **Triton**: servidor multi-framework.

## 📂 Dataset / recursos

- Un modelo ya entrenado de las clases previas (Fashion-MNIST MLP).
- Librerías: `tensorflow`, `tensorflow-serving-api`, `tf2onnx`, `onnxruntime`, opcional `tensorrt`.

## 🧪 Ejercicios

1. **Export SavedModel**: `model.export('servable/1/')` (Keras 3). Inspeccionar la estructura `assets`, `variables`, `saved_model.pb`.
2. **TF Serving con Docker**: levantar el container con el modelo montado, hacer una request REST a `localhost:8501/v1/models/m:predict`.
3. **ONNX export**: convertir el TF model a ONNX con `tf2onnx`. Cargar con ONNX Runtime y verificar misma predicción.
4. **vLLM**: levantar `vllm` con `mistralai/Mistral-7B-Instruct-v0.3`. Cliente OpenAI-style. Medir tokens/sec.
5. **Latencia comparada**: TF Serving REST vs gRPC vs ONNX Runtime CPU vs TensorRT GPU sobre el mismo modelo. Reportar latencia P50 y P99.

## 📝 Homework verificable

Servir un modelo de Fashion-MNIST con TF Serving y comparar con ONNX:

1. `model.export('servable/1/')`.
2. Docker run TF Serving.
3. Convert TF → ONNX.
4. Inference con ambos sobre los mismos 100 inputs; verificar outputs idénticos (±1e-5).
5. Comparar latencia.

**Criterio de aceptación**: predicciones de TF Serving y ONNX Runtime coinciden; latencia reportada para ambos.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| TF Serving no encuentra modelo | Estructura de carpetas mal. **Fix**: `model_name/1/saved_model.pb` (el `1/` es el version). |
| Outputs cambian entre TF y ONNX | Conversión incompleta (capas custom). **Fix**: verificar `opset_version` compatible. |
| TensorRT engine no portable entre GPUs | Es específico al hardware. **Fix**: rebuild en cada target GPU. |
| vLLM no carga modelo cuantizado | Algunas quantizations no soportadas. **Fix**: GPTQ o AWQ pre-quantizados. |
| Latencia P99 alta | Sin warm-up. **Fix**: incluir `assets.extra/tf_serving_warmup_requests` en la versión del modelo. |

## ❓ Preguntas frecuentes

**❓ ¿REST o gRPC?**

gRPC para producción serio (más rápido). REST para debugging y compatibilidad universal.

**❓ ¿ONNX es siempre más rápido que TF Serving?**

No siempre. ONNX brilla en CPU + casos específicos. TF Serving está más optimizado para batching en GPU.

**❓ ¿TensorRT necesario?**

Solo si latencia es crítica. Para 99 % de los casos, ONNX Runtime + GPU es suficiente.

**❓ ¿Cómo manejo versioning de modelos?**

TF Serving por default sirve el "latest" entre las carpetas numeradas. Para A/B: serví varias versiones (`model_config_list`, con etiquetas de versión) y repartí el tráfico desde el cliente o un proxy.

**❓ ¿LLM en TF Serving o vLLM?**

**vLLM siempre** para LLMs. TF Serving es ineficiente para autoregresivo.

## 🔗 Referencias

- Géron, **cap. 19** — *Deploying a Model to a Service*.
- [TF Serving docs](https://www.tensorflow.org/tfx/guide/serving).
- [ONNX docs](https://onnx.ai/), [ONNX Runtime](https://onnxruntime.ai/).
- [Triton Inference Server](https://github.com/triton-inference-server/server).
- [vLLM docs](https://docs.vllm.ai/), [TGI docs](https://huggingface.co/docs/text-generation-inference).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-166-tf-serving-grpc-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-166-tf-serving-grpc-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 167 — ONNX y ONNX Runtime: portabilidad e inference optimizada](../167-onnx-onnx-runtime-portabilidad/README.md)
