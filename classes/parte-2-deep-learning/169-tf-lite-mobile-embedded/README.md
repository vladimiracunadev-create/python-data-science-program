# Clase 169 — TF Lite (mobile/embedded)

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 19** § *Deploying a Model to a Mobile or Embedded Device*. ⏱️ Duración estimada: **55 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Convertir y desplegar un modelo a **TensorFlow Lite (LiteRT)** — runtime optimizado para móviles (Android/iOS), IoT y embedded (Raspberry Pi, microcontroladores). Aplicar **quantization** (int8) para reducir el tamaño de los pesos unas 4× y, según el hardware, acelerar la inferencia.

> **Nota**: TF Lite fue renombrado a **LiteRT** en 2024 (mismo proyecto, nuevo branding bajo el paraguas de "AI Edge").

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Convertir SavedModel a `.tflite`: `converter = tf.lite.TFLiteConverter.from_saved_model('servable/1/'); tflite_model = converter.convert()`.
- Aplicar quantization post-training (dynamic range, int8 full).
- Cargar y ejecutar inference con `tf.lite.Interpreter`.
- Conocer alternativas modernas: **ONNX Runtime Mobile**, **CoreML** (iOS), **NNAPI** (Android).
- Reconocer trade-off accuracy vs tamaño/velocidad.

## 🗺️ Temas

- TF Lite vs TF: subset de ops, runtime minimal.
- Conversión SavedModel → tflite.
- Quantization types: dynamic range (weights int8), int8 full (weights + activations), float16.
- `tf.lite.Interpreter` API.
- Mobile delegates: NNAPI, GPU, CoreML.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Edge | El dispositivo donde nace el dato: teléfono, cámara, placa o microcontrolador. |
| Cuantizar | Guardar números reales como enteros (o floats más cortos) con una regla de conversión. |
| Escala (`s`) | Cuánto vale, en unidades reales, un salto de 1 entre enteros. |
| Zero point (`z`) | Entero que representa exactamente el 0 real. |
| Calibración | Pasar ejemplos representativos para medir el rango de las activaciones. |
| Intérprete | Programa chico que lee el `.tflite` y ejecuta sus operaciones. |

**Recorrido de la lección:** el problema → la regla entera, a mano → un clasificador cuantizado → calibración → comandos reales → diagnóstico → práctica.

### 1. El problema

Un modelo entrenado en un servidor suele usar `float32`: 4 bytes por número. En un teléfono eso pesa en la descarga, en la memoria y en la batería, y a veces no hay conexión para pedirle la respuesta a un servidor. Hacen falta dos cosas: un **runtime pequeño** (LiteRT, ex TF Lite) y un modelo **más liviano**.

**Intuición:** es como pasar una foto a una paleta de 256 colores. Ocupa mucho menos y casi siempre se reconoce igual, pero si la paleta se gasta en colores que casi no aparecen, los importantes quedan mal representados.

### 2. La regla de conversión, a mano

int8 tiene 256 valores, de −128 a 127. La cuantización afín usa:

- `real ≈ s · (q − z)`
- `q = redondear(real / s) + z`, recortado a [−128, 127]

Pesos `[−1.0, −0.2, 0.4, 1.5]`. El rango va de −1.0 a 1.5, así que `s = 2.5 / 255 ≈ 0.0098`. Para que −1.0 caiga en −128, `z = −26`.

| Real | `q` (int8) | Reconstruido |
|---|---|---|
| −1.0 | −128 | −1.000 |
| −0.2 | −46 | −0.196 |
| 0.4 | 15 | 0.402 |
| 1.5 | 127 | 1.500 |

El error de redondeo es como mucho **medio salto** (`s/2`) mientras el valor esté dentro del rango.

![Recta de valores reales entre -1 y 1,5 proyectada sobre los enteros de -128 a 127](img/cuantizacion-int8.svg)

### 3. Un clasificador cuantizado con NumPy

Esto no es LiteRT: es la misma aritmética sobre un modelo lineal, para ver qué se gana y qué se pierde.

```python
import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

X, y = load_digits(return_X_y=True)
X = (X / 16).astype(np.float32)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, random_state=0, stratify=y)
model = LogisticRegression(max_iter=2000).fit(X_tr, y_tr)
W = model.coef_.astype(np.float32)
b = model.intercept_.astype(np.float32)

def quantize(a, low, high):
    low, high = min(low, 0.0), max(high, 0.0)   # el cero real tiene que ser exacto
    s = (high - low) / 255
    z = int(round(-128 - low / s))
    q = np.clip(np.round(a / s) + z, -128, 127).astype(np.int8)
    return q, s, z

def dequantize(q, s, z):
    return (q.astype(np.float32) - z) * s

def accuracy(Xv, Wv):
    return np.mean(np.argmax(Xv @ Wv.T + b, axis=1) == y_te)

qW, sW, zW = quantize(W, W.min(), W.max())
Wq = dequantize(qW, sW, zW)
print("bytes de pesos float32:", W.nbytes, "| int8:", qW.nbytes)
print("error máximo:", round(float(np.abs(W - Wq).max()), 4), "| medio salto:", round(float(sW / 2), 4))
print("accuracy float32:", round(float(accuracy(X_te, W)), 4))
print("accuracy pesos int8:", round(float(accuracy(X_te, Wq)), 4))
```

Los pesos pasan de 2560 a 640 bytes: exactamente 4 veces menos. En un archivo real la reducción total es algo menor, porque la estructura, los sesgos y los metadatos no se achican igual. La accuracy hay que **medirla**, no suponerla.

### 4. Calibración: el rango de las activaciones

Los pesos se conocen al convertir. Las activaciones (y las entradas) no: dependen de los datos. Por eso el modo **int8 completo** pide un `representative_dataset`. Mirá qué pasa si la calibración incluye un valor atípico.

```python
def input_error(low, high):
    q, s, z = quantize(X_te, low, high)
    Xq = dequantize(q, s, z)
    return float(np.abs(X_te - Xq).mean()), float(accuracy(Xq, Wq))

sample = X_tr[:100]
for name, high in [("calibración típica", float(sample.max())), ("con un atípico de 50", 50.0)]:
    err, acc = input_error(float(sample.min()), high)
    print(f"{name}: error medio {err:.4f}, accuracy {acc:.4f}")
```

Con un máximo de 50, cada salto es 50 veces más ancho y los píxeles (entre 0 y 1) quedan repartidos en muy pocos niveles. El error de entrada crece mucho.

![Barras del error medio de las entradas con calibración típica y con un valor atípico](img/calibracion.svg)

Los tres modos habituales:

| Modo | Qué se convierte | Necesita datos |
|---|---|---|
| Dynamic range | Pesos a int8; las activaciones se manejan en float o se cuantizan al vuelo | No |
| float16 | Pesos a 16 bits | No |
| int8 completo | Pesos y activaciones | Sí |

### 5. Así se hace con las librerías (no ejecutado acá)

```text
converter = tf.lite.TFLiteConverter.from_saved_model("servable/1/")
converter.optimizations = [tf.lite.Optimize.DEFAULT]
converter.representative_dataset = representative_dataset      # solo para int8 completo
converter.target_spec.supported_ops = [tf.lite.OpsSet.TFLITE_BUILTINS_INT8]
tflite_model = converter.convert()

interpreter = tf.lite.Interpreter(model_content=tflite_model)
interpreter.allocate_tensors()
# set_tensor -> invoke -> get_tensor
```

Si la entrada del modelo convertido es int8, tenés que cuantizarla vos con la `s` y la `z` que informa `get_input_details()`.

### 6. Diagnóstico, cuándo usarlo y qué sigue

- **Accuracy cae mucho:** revisá la calibración y compará el preprocesamiento antes de culpar a int8. Si persiste, probá float16 o entrenamiento consciente de la cuantización (QAT).
- **No mejora la latencia:** int8 no garantiza velocidad; depende del procesador, de las operaciones y del delegate. Medí en el dispositivo destino.
- **Falla la conversión:** hay una operación sin equivalente.

**Usalo** cuando la inferencia tiene que funcionar sin red, con baja latencia o sin sacar datos del dispositivo. **No lo uses** si el modelo no entra en la memoria del equipo o si necesitás actualizarlo a cada rato y no podés distribuir versiones. En la [clase 170](../170-tensorflow-js-navegador/README.md) el "dispositivo" pasa a ser el navegador.

### Practicá antes de los ejercicios

1. Con `s = 0.5` y `z = 10`, ¿qué real representa `q = 14`?
2. ¿Por qué conviene que el cero real sea exacto?
3. ¿Por qué dynamic range no pide datos de calibración?
4. ¿La latencia medida en tu laptop sirve para decidir sobre un teléfono?

**Respuestas:** (1) `0.5 · (14 − 10) = 2.0`. (2) El relleno (padding) y las ReLU producen muchos ceros; si tuvieran error, se acumularía. (3) Porque lo que fija en el archivo son los pesos, cuyo rango ya se conoce. (4) No: cambian el procesador y los aceleradores.

### Ideas para llevarte

- int8 guarda un entero y una regla: `real ≈ s · (q − z)`.
- Los pesos ocupan 4 veces menos que en float32; el archivo completo puede reducirse menos.
- La calibración define la precisión de las activaciones, y un atípico la arruina.
- Accuracy y latencia se miden en el modelo convertido y en el dispositivo real.

## 📖 Definiciones y características

- **TF Lite**: runtime para edge devices.
- **Quantization**: convertir float32 → int8/float16 → modelo más chico y rápido.
- **Calibration dataset**: ~100 ejemplos para calibrar quantization de activaciones.
- **Delegate**: hardware-specific accelerator (NNAPI en Android, CoreML en iOS, Edge TPU).
- **`.tflite`**: archivo binario compacto.

## 📂 Dataset / recursos

- Modelo Fashion-MNIST.
- Librerías: `tensorflow`.

## 🧪 Ejercicios

1. **Convert**: `TFLiteConverter.from_saved_model(...).convert()` → guardar `.tflite`. Comparar tamaño vs SavedModel.
2. **Inference**: cargar `.tflite` y hacer predict con `Interpreter`. Verificar misma predicción que el modelo original.
3. **Dynamic range quant**: `converter.optimizations = [tf.lite.Optimize.DEFAULT]`. Tamaño hasta unas 4× menor.
4. **Full int8**: definir `representative_dataset` y `converter.target_spec.supported_ops = [tf.lite.OpsSet.TFLITE_BUILTINS_INT8]`. Comparar tamaño y accuracy.
5. **Latencia**: medir tiempo de inference en CPU laptop. Comparar versión float32 vs int8.

## 📝 Homework verificable

Pipeline de Fashion-MNIST a TF Lite:

1. Convertir + 3 quantizations (none, dynamic, int8 full).
2. Para cada uno: tamaño + accuracy en test + latencia.
3. Reportar tabla comparativa.

**Criterio de aceptación**: int8 reduce tamaño ~4× con < 1 pp accuracy loss; latencia medida y comparada (la aceleración depende del hardware).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `op not supported` al convertir | Algunas ops Keras no son TFLite-compatibles. **Fix**: `converter.target_spec.supported_ops = [tf.lite.OpsSet.TFLITE_BUILTINS, tf.lite.OpsSet.SELECT_TF_OPS]` (incluye TF runtime, modelo más grande) o reemplazar la op. |
| int8 full quant con representative dataset chico | Mala calibración. **Fix**: ≥ 100 ejemplos diversos. |
| Tamaño del `.tflite` no baja con quant | El modelo era pequeño. Quantization brilla con modelos grandes. |
| Inference más lenta de lo esperado | Sin delegate. **Fix**: GPU delegate o NPU del fabricante (Android; NNAPI está obsoleta desde Android 15), CoreML (iOS), GPU delegate (mobile GPU). |
| Predicciones distintas float vs int8 | Esperable; verificar accuracy en test set. |

## ❓ Preguntas frecuentes

**❓ ¿TFLite o ONNX Runtime Mobile?**

TFLite si entrenas en TF; ONNX para portabilidad multi-framework. Funcionalmente comparable.

**❓ ¿iOS — TFLite o CoreML?**

CoreML mejor integración con iOS (Neural Engine de Apple). Para CoreML, convertí con `coremltools` desde el modelo original (TensorFlow o PyTorch), no desde el `.tflite`.

**❓ ¿Microcontroladores ARM Cortex-M?**

**TF Lite Micro** (TFLM) — para inference en MCU con KB de RAM. Modelos diminutos (< 100 KB).

**❓ ¿Quantization durante training?**

QAT (Quantization-Aware Training) — entrenar simulando los efectos de int8. Mejor accuracy que post-training quant.

**❓ ¿Cuándo NO desplegar a mobile?**

Modelos grandes (>100 MB) o que requieren GPU server (LLMs grandes). Para LLMs en mobile, ver MLC LLM o llama.cpp con quantization GGUF.

## 🔗 Referencias

- Géron, **cap. 19** — *Deploying a Model to a Mobile or Embedded Device*.
- [TensorFlow Lite (LiteRT) docs](https://ai.google.dev/edge/litert).
- [ONNX Runtime Mobile](https://onnxruntime.ai/docs/tutorials/mobile/).
- [CoreML Tools](https://coremltools.readme.io/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-169-tf-lite-mobile-embedded-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-169-tf-lite-mobile-embedded-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 170 — TensorFlow.js (navegador)](../170-tensorflow-js-navegador/README.md)
