# Clase 171 — Aceleración con GPU

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 19** § *Using GPUs to Speed Up Computations*. ⏱️ Duración estimada: **60 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Configurar GPU para DL: drivers, CUDA, cuDNN, verificación. Conocer **mixed precision** (bfloat16/float16) que puede aumentar bastante el throughput en GPUs modernas (Ampere/Hopper). Profilear con TensorBoard Profiler para identificar bottlenecks (data loading vs compute vs sync).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Verificar GPU: `tf.config.list_physical_devices('GPU')`, `torch.cuda.is_available()`.
- Activar **mixed precision**: `keras.mixed_precision.set_global_policy('mixed_float16')` (Volta+) o `'mixed_bfloat16'` (Ampere+).
- Limitar memoria GPU: `set_memory_growth(True)` para no consumir toda al inicio.
- Multi-GPU básico con `tf.distribute.MirroredStrategy` (clase 172 profundiza).
- Profilear con TensorBoard Profiler.

## 🗺️ Temas

- CUDA toolkit + cuDNN versions matching.
- `nvidia-smi` para monitor.
- Mixed precision: float16 (Volta+, valor máximo 65504) vs bfloat16 (Ampere+, mismo exponente que float32, más estable).
- Memory growth vs allocated all.
- Profiling con TensorBoard.
- GPUs típicos en 2026: H100, H200 (server); RTX 5090 (consumer).

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| GPU | Procesador con muchas unidades que hacen la misma operación sobre muchos datos. |
| VRAM | Memoria propia de la GPU. |
| Throughput | Ejemplos procesados por segundo. |
| Underflow / overflow | Número demasiado chico (se vuelve 0) o demasiado grande (se vuelve infinito). |
| Loss scaling | Multiplicar la pérdida por un factor para que los gradientes no desaparezcan. |
| Cuello de botella | La etapa que marca el ritmo de todas las demás. |

**Recorrido de la lección:** el problema → dónde se va el tiempo → formatos numéricos → loss scaling → comandos → diagnóstico → práctica.

### 1. El problema

Entrenar es repetir multiplicaciones de matrices millones de veces. Una GPU las paraleliza muy bien, pero tenerla no alcanza: puede quedarse **esperando datos**, quedarse sin memoria o calcular con más precisión de la necesaria.

**Intuición:** una cocina con un horno enorme. Si el ayudante corta las verduras de a una, el horno pasa vacío. Comprar un horno más grande no cambia nada.

### 2. Dónde se va el tiempo

Cada paso tiene dos etapas: preparar el lote (CPU) y calcular (GPU). Supongamos 30 ms de datos y 20 ms de cómputo.

- En serie: `30 + 20 = 50 ms` por paso.
- Con `prefetch` (se prepara el lote siguiente mientras la GPU trabaja): en régimen, `max(30, 20) = 30 ms`.
- Si además la GPU fuera el doble de rápida: `max(30, 10) = 30 ms`. **Ninguna ganancia.**

```python
def step_ms(data, compute, overlap):
    return max(data, compute) if overlap else data + compute

for label, data, compute, overlap in [("en serie", 30, 20, False),
                                      ("con prefetch", 30, 20, True),
                                      ("GPU 2x", 30, 10, True),
                                      ("datos 3x más rápidos", 10, 20, True)]:
    t = step_ms(data, compute, overlap)
    print(f"{label:22s} {t:3d} ms/paso  GPU ocupada {100 * compute / t:5.1f} %")
```

![Barras del tiempo por paso en cuatro configuraciones de datos y cómputo](img/cuello-de-botella.svg)

Son tiempos supuestos para razonar, no mediciones. En tu entrenamiento se miden con el profiler.

### 3. Formatos numéricos

| Formato | Bits de exponente | Bits de fracción | Consecuencia |
|---|---|---|---|
| float32 | 8 | 23 | Mucho rango y mucha precisión |
| float16 | 5 | 10 | Poco rango: máximo 65504 |
| bfloat16 | 8 | 7 | Rango parecido a float32, menos precisión |

![Reparto de bits de signo, exponente y fracción en float32, float16 y bfloat16](img/formatos.svg)

La precisión mixta calcula en 16 bits donde se puede y conserva los **pesos maestros en float32**. El motivo se ve así:

```python
import numpy as np

print("float16 máximo:", np.finfo(np.float16).max)
print("1e-8 en float16:", np.float16(1e-8))
with np.errstate(over="ignore"):
    print("70000 en float16:", np.array(70000.0).astype(np.float16))

w16 = np.float16(1.0)
w32 = np.float32(1.0)
for _ in range(1000):
    w16 = w16 + np.float16(1e-4)   # la actualización es menor que medio salto
    w32 = w32 + np.float32(1e-4)
print("1000 actualizaciones: float16", w16, "| float32", round(float(w32), 4))
```

El peso en float16 **no se mueve**: cerca de 1, el salto entre números representables es mayor que la actualización. En float32 llega a 1.1.

### 4. Loss scaling, paso a paso

Un gradiente de `1e-8` se vuelve 0 en float16. Si multiplicás la pérdida por 1024, por la regla de la cadena todos los gradientes se multiplican por 1024. Después, ya en float32, dividís.

```python
true_grad = np.array([1e-8, 3e-6, 2e-3], dtype=np.float32)
for scale in [1.0, 1024.0, 65536.0]:
    with np.errstate(over="ignore"):
        stored = (true_grad * scale).astype(np.float16)
    recovered = stored.astype(np.float32) / scale
    print(f"escala {scale:>7.0f}:", recovered, "| finito:", bool(np.isfinite(stored).all()))
```

Con escala 1 el primer gradiente se pierde. Con una escala mayor se recupera. Si la escala es excesiva y un gradiente grande da infinito, el escalado dinámico **descarta ese paso** y baja el factor.

### 5. Comandos reales (no ejecutados acá)

```text
nvidia-smi

for gpu in tf.config.list_physical_devices("GPU"):
    tf.config.experimental.set_memory_growth(gpu, True)   # antes de usar la GPU

keras.mixed_precision.set_global_policy("mixed_float16")
outputs = keras.layers.Activation("softmax", dtype="float32")(logits)
```

La salida se deja en float32 por estabilidad. `model.fit` agrega el loss scaling con `mixed_float16`; en un bucle propio tenés que usar `LossScaleOptimizer` y escalar la pérdida.

La ganancia de la precisión mixta depende de la GPU y del modelo. Con matrices chicas o con datos lentos puede ser nula.

### 6. Diagnóstico, cuándo usarlo y qué sigue

| Observás | Sospechá |
|---|---|
| GPU con uso bajo y CPU al máximo | Carga de datos |
| Falta de memoria al empezar | Lote o modelo demasiado grande, u otro proceso usando la VRAM |
| Pérdida `NaN` solo con 16 bits | Rango, falta de escalado o una operación inestable |
| La GPU no aparece | Versiones incompatibles de driver, CUDA y framework |

**Usá GPU** con redes y lotes grandes. **No esperes mejoras** en modelos diminutos, donde mover datos cuesta más que calcular. En la [clase 172](../172-entrenamiento-multi-dispositivo-tf-distribute/README.md) repartimos el trabajo entre varias.

### Practicá antes de los ejercicios

1. Datos 8 ms y cómputo 40 ms con prefetch: ¿cuánto dura el paso?
2. ¿Por qué bfloat16 normalmente no necesita loss scaling?
3. ¿Dividir los gradientes por la escala se hace antes o después de pasar a float32?
4. ¿Uso de memoria alto significa que la GPU está trabajando?

**Respuestas:** (1) 40 ms: manda el cómputo. (2) Tiene el mismo ancho de exponente que float32. (3) Después; si no, volverías a caer en underflow. (4) No: TensorFlow puede reservar memoria sin estar calculando.

### Ideas para llevarte

- Primero medí dónde está el cuello de botella.
- float16 ahorra memoria, pero tiene poco rango y poca precisión.
- Los pesos maestros quedan en float32.
- El loss scaling protege los gradientes chicos.

## 📖 Definiciones y características

- **CUDA**: API de NVIDIA para GPU compute.
- **cuDNN**: librería de primitives DL (Conv, RNN, MatMul).
- **Mixed precision**: usar float16/bfloat16 para forward+backward, float32 para weights master copy.
- **`mixed_float16`**: requiere loss scaling para evitar underflow.
- **`mixed_bfloat16`**: mismo rango que float32, no necesita scaling.
- **TPU**: ASIC de Google. Diferente API (XLA).

## 📂 Dataset / recursos

- Modelo + dataset cualquier de las clases previas.
- Librerías: `tensorflow`, opcional `nvidia-smi`.

## 🧪 Ejercicios

1. **GPU check**: imprimir `tf.config.list_physical_devices('GPU')`, `tf.config.list_logical_devices('GPU')`, `nvidia-smi`.
2. **Memory growth**: `tf.config.experimental.set_memory_growth(gpu, True)` para evitar reservar 100 % al inicio.
3. **Mixed precision**: `keras.mixed_precision.set_global_policy('mixed_float16')`. Re-entrenar modelo. Medir el speedup (depende de la GPU y del modelo).
4. **Profile**: `keras.callbacks.TensorBoard(log_dir=..., profile_batch=(5, 10))`. Abrir Profiler tab.
5. **Bottleneck**: si la GPU está al 30 %, el bottleneck es data loading. Optimizar pipeline (clase 124).

## 📝 Homework verificable

Optimizar el training de un modelo:

1. Baseline con default config.
2. Activar mixed precision + memory_growth.
3. Profile y identificar bottleneck.
4. Aplicar fix (más `prefetch`, batch más grande, etc.).
5. Reportar speedup wall-clock.

**Criterio de aceptación**: speedup con mixed precision medido y explicado (como referencia, ≥ 1.5× en un modelo grande limitado por cómputo); identificado el bottleneck correctamente.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `Could not find cuda drivers` | Drivers no instalados o versión incompatible. **Fix**: `nvidia-smi` para verificar; instalar TF que matchea CUDA version. |
| OOM al usar mixed precision | A veces el ahorro de memoria no es total. **Fix**: bajar batch_size. |
| `mixed_float16` loss = NaN | Loss scaling automático debe estar activo. **Fix**: verificar `LossScaleOptimizer`. |
| GPU al 100 % CPU al 100 % también | Data loading no es el bottleneck → OK. Si CPU bajo y GPU 30 % → data loading. |
| Múltiples GPU pero usa 1 | No configuraste strategy. **Fix**: `MirroredStrategy` (clase 172). |

## ❓ Preguntas frecuentes

**❓ ¿float16 o bfloat16?**

bfloat16 si GPU lo soporta (Ampere+, A100/H100, TPU). Más estable, sin loss scaling. float16 en GPUs viejas (V100, T4).

**❓ ¿GPU consumer (RTX) para DL profesional?**

Sí — RTX 4090 (24 GB de VRAM) y 5090 (32 GB) rinden muy bien. Para LLMs grandes (>30B), considerar A100/H100.

**❓ ¿Cuántas GPU necesito?**

1 GPU para experimentos. Multi-GPU para datasets grandes (ImageNet) o modelos grandes (LLMs).

**❓ ¿Apple Silicon (M-chips)?**

TF tiene soporte vía `tensorflow-metal`. PyTorch via MPS backend. Para experimentos chicos OK; producción serio sigue siendo NVIDIA o TPU.

**❓ ¿GPU en cloud?**

AWS p4/p5, GCP A2/A3, Lambda Labs, Vast.ai. Lambda/Vast son más baratos para experimentos.

## 🔗 Referencias

- Géron, **cap. 19** — *Using GPUs to Speed Up Computations*.
- [TF GPU guide](https://www.tensorflow.org/guide/gpu).
- [Mixed precision guide](https://www.tensorflow.org/guide/mixed_precision).
- NVIDIA H100 / Hopper architecture whitepaper.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-171-aceleracion-con-gpu-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-171-aceleracion-con-gpu-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 172 — Entrenamiento multi-dispositivo, tf.distribute](../172-entrenamiento-multi-dispositivo-tf-distribute/README.md)
