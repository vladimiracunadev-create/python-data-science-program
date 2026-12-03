# Clase 170 — TensorFlow.js (navegador)

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 19** § *Running a Model in a Web Page* + TF.js docs. ⏱️ Duración estimada: **55 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Servir modelos directamente en el **navegador** con **TensorFlow.js** — corre client-side (privacidad, sin server cost, sin latency network). Alternativas modernas: **ONNX Runtime Web**, **WebGPU-accelerated inference**, **transformers.js** (Hugging Face) para LLMs en el browser.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Convertir un Keras model a TF.js format con `tensorflowjs_converter`.
- Cargar y hacer inference desde JavaScript en el browser.
- Conocer **WebGL backend** (default TF.js) y **WebGPU** (nuevo, más rápido).
- Usar **transformers.js** para correr modelos NLP/visión en browser.
- Reconocer cuándo conviene client-side vs server-side.

## 🗺️ Temas

- Conversion: `tensorflowjs_converter --input_format=keras model.h5 tfjs_model/`.
- JS API: `const model = await tf.loadLayersModel('tfjs_model/model.json')`.
- Backends: WebGL (default), WASM, WebGPU.
- transformers.js: ONNX en browser, soporta BERT, GPT-2, Whisper.
- Edge cases: tamaño del modelo (~5-50 MB ideal), latencia primer load.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Client-side | El cálculo ocurre en la máquina del usuario, dentro del navegador. |
| Backend de TF.js | El motor que hace las cuentas: WebGL, WebGPU, WASM o JavaScript puro (`cpu`). |
| `model.json` | Archivo con la arquitectura y la lista de archivos de pesos. |
| Shard | Cada pedazo binario en que se reparten los pesos. |
| Preprocesamiento | Todo lo que se le hace al dato antes de entrar al modelo. |
| Warm-up | Primera inferencia, más lenta porque prepara el backend. |

**Recorrido de la lección:** el problema → el viaje del modelo → costo de descarga → preprocesamiento → código del navegador → diagnóstico → práctica.

### 1. El problema

Con un servidor, cada predicción viaja por la red y vos pagás el cómputo. Si el modelo corre en el navegador, el dato no necesita salir del equipo y no hay servidor de inferencia. El precio: el usuario **descarga el modelo** y usa **su** hardware, que no controlás.

**Intuición:** es la diferencia entre llamar por teléfono a un traductor y llevar un diccionario en la mochila. El diccionario pesa, pero responde sin señal.

### 2. El viaje del modelo

1. Entrenás en Python.
2. El conversor genera `model.json` y los shards de pesos.
3. Un servidor web publica esos archivos como cualquier imagen.
4. JavaScript los carga, preprocesa la entrada y predice.

![Flujo desde el modelo en Python hasta la predicción en el navegador](img/flujo-tfjs.svg)

Hay dos formatos con cargadores distintos: un modelo Keras convertido como **layers model** se abre con `tf.loadLayersModel`; un SavedModel convertido como **graph model** se abre con `tf.loadGraphModel`.

### 3. Cuánto pesa la primera visita

Cuenta a mano: un MLP `784 → 128 → 10` tiene `784·128 + 128 = 100480` parámetros en la primera capa y `128·10 + 10 = 1290` en la segunda: **101770**. En float32 son `101770 · 4 = 407080` bytes. A 10 Mbit/s (1.25 millones de bytes por segundo) tarda unos `0.33 s`.

```python
def download_seconds(params, bytes_per_param, mbps):
    return params * bytes_per_param * 8 / (mbps * 1e6)

mlp = 784 * 128 + 128 + 128 * 10 + 10
print("parámetros del MLP:", mlp)
for name, params in [("MLP", mlp), ("5 millones", 5_000_000), ("100 millones", 100_000_000)]:
    for fmt, size in [("float32", 4), ("int8", 1)]:
        mb = params * size / 1e6
        print(f"{name:12s} {fmt:7s} {mb:8.2f} MB  {download_seconds(params, size, 10):7.2f} s a 10 Mbit/s")
```

El tamaño crece linealmente con los parámetros. Con 100 millones en float32 son 400 MB: 320 segundos a esa velocidad. Cuantizar ayuda a la **descarga**; no implica que el cómputo sea más rápido, porque el backend puede volver a trabajar en float.

![Barras del tiempo de descarga de un modelo de 5 millones de parámetros según formato](img/descarga.svg)

### 4. El error más común: preprocesar distinto

El modelo aprendió con entradas en una escala. Si en el navegador mandás píxeles en otra escala, o con el fondo invertido (canvas blanco con trazo negro contra datos con fondo oscuro), no hay ningún error visible: solo predicciones malas.

```python
import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

X, y = load_digits(return_X_y=True)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, random_state=0, stratify=y)
model = LogisticRegression(max_iter=2000).fit(X_tr / 16, y_tr)

variants = [("igual que al entrenar", X_te / 16),
            ("sin dividir por 16", X_te),
            ("colores invertidos", 1 - X_te / 16)]
for name, data in variants:
    acc = model.score(data, y_te)
    conf = model.predict_proba(data).max(axis=1).mean()
    print(f"{name:22s} accuracy {acc:.3f}  confianza media {conf:.3f}")
```

Fijate en la confianza: puede seguir alta aunque la entrada esté mal. Los colores invertidos hunden la accuracy. Sin dividir por 16, la accuracy baja de 0.969 a 0.893 mientras la confianza **sube** a 0.992. La prueba correcta es pasar **la misma entrada** por Python y por JavaScript y comparar las salidas con tolerancia.

### 5. El código del navegador (no ejecutado acá)

```text
tensorflowjs_converter --input_format=keras model.h5 tfjs_model/
```

```text
const model = await tf.loadLayersModel("tfjs_model/model.json");
const probs = tf.tidy(() => {            // libera los tensores intermedios
  const x = tf.browser.fromPixels(canvas, 1)
              .resizeBilinear([28, 28]).toFloat().div(255)
              .reshape([1, 784]);        // la forma que espera TU modelo
  return model.predict(x);
});
const values = await probs.data();
probs.dispose();
```

`tf.tidy` y `dispose` importan: la memoria de los tensores en GPU no la libera sola el recolector de JavaScript. La compatibilidad del conversor con modelos de Keras 3 depende de las versiones; comprobá que el archivo cargue antes de construir la interfaz.

Para elegir backend: `await tf.setBackend("webgpu")` (requiere importar `@tensorflow/tfjs-backend-webgpu` y un navegador compatible) y luego `await tf.ready()`. Con modelos diminutos, WASM puede competir con la GPU: medí.

### 6. Diagnóstico, cuándo usarlo y qué sigue

- **No carga:** abrí la pestaña de red; revisá rutas, que los shards respondan y que no estés usando `file://`.
- **La primera predicción tarda:** hacé warm-up con una entrada de ceros al cargar.
- **La memoria crece sin parar:** mirá `tf.memory().numTensors`.

**Usalo** para modelos chicos, interacción inmediata o datos sensibles. **No lo uses** si el modelo es secreto (cualquiera puede descargar los archivos) o si necesitás los mismos tiempos en todos los equipos. Además, "client-side" no garantiza privacidad: tu página todavía podría enviar el dato. En la [clase 171](../171-aceleracion-con-gpu/README.md) vemos cómo aprovechar la GPU al entrenar.

### Practicá antes de los ejercicios

1. ¿Cuánto pesan los parámetros de un modelo de 2 millones en float32?
2. ¿Qué cargador usás para un graph model?
3. ¿Por qué una confianza alta no descarta un error de preprocesamiento?
4. ¿Cuantizar los pesos acelera siempre la inferencia?

**Respuestas:** (1) `2e6 · 4 = 8 MB`. (2) `tf.loadGraphModel`. (3) La softmax reparte probabilidad entre las clases conocidas aunque la entrada sea extraña. (4) No: reduce la descarga; la velocidad depende de cómo calcule el backend.

### Ideas para llevarte

- En el navegador no pagás inferencia, pero el usuario paga descarga y cómputo.
- El preprocesamiento es parte del modelo y tiene que ser idéntico.
- Liberá tensores y hacé warm-up.
- Todo lo que mandás al navegador es público.

## 📖 Definiciones y características

- **TF.js**: implementación de TF en JavaScript.
- **WebGL backend**: usa GPU del browser, default.
- **WebGPU**: API moderna; suele ser más rápida que WebGL, según modelo y equipo.
- **WASM backend**: CPU-only pero portable.
- **transformers.js**: HuggingFace en browser, ONNX-based.

## 📂 Dataset / recursos

- Modelo Fashion-MNIST.
- Librerías: `tensorflowjs` (pip, incluye `tensorflowjs_converter`) y `@tensorflow/tfjs` (JavaScript).

## 🧪 Ejercicios

1. **Convert**: `tensorflowjs_converter --input_format=tf_saved_model servable/1/ tfjs_model/`. Inspeccionar archivos (es un graph model: se carga con `tf.loadGraphModel`).
2. **HTML page**: pagina simple que carga `model.json`, dibuja una imagen 28×28 en canvas, predice.
3. **WebGPU**: `await tf.setBackend('webgpu')`. Comparar velocidad vs WebGL.
4. **transformers.js**: `import { pipeline } from '@huggingface/transformers'`. Correr sentiment-analysis en browser. 1 línea.
5. **PWA**: empaquetar como Progressive Web App con service worker para offline inference.

## 📝 Homework verificable

Demo de Fashion-MNIST en browser:

1. Convertir modelo a TF.js.
2. Página HTML con canvas donde el usuario dibuja.
3. Botón "Predict" → muestra clase + probabilidades.

**Criterio de aceptación**: la demo funciona en Chrome/Firefox; predicciones son razonables para dibujos sencillos.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `model.json not found` | Path mal o servidor no sirve archivos estáticos. **Fix**: usar `npx serve`. |
| OOM en browser con modelo grande | TF.js no es para GB-scale models. **Fix**: modelo < 50 MB, quantization. |
| WebGL fail en algunos browsers | Soporte de WebGL ausente o limitado. **Fix**: fallback a WASM. |
| Predicciones diferentes vs server | Diferencia en preprocesamiento. **Fix**: hacer mismo preprocess en JS. |
| Modelo carga lento | Sin caching. **Fix**: Service Worker + cache. |

## ❓ Preguntas frecuentes

**❓ ¿TF.js o ONNX Runtime Web?**

TF.js para modelos TF; ORT Web para portabilidad. ORT Web también soporta WebGPU.

**❓ ¿LLMs en browser?**

Sí — modelos chicos (DistilBERT, TinyLlama, Whisper tiny) con quantization. WebLLM proyecto usa MLC y WebGPU para Llama 2 7B en browser.

**❓ ¿Privacidad?**

Client-side = data nunca sale del navegador. Ideal para healthcare, finanzas.

**❓ ¿WebAssembly (WASM) vs WebGL?**

WASM usa CPU y es portable; puede rendir bien con modelos chicos. WebGL y WebGPU usan GPU; medí en tus equipos.

**❓ ¿Cuándo NO usar client-side?**

Modelos grandes (>100 MB), modelos propietarios (los archivos se pueden descargar), latencia inaceptable en primer load.

## 🔗 Referencias

- Géron, **cap. 19** — *Running a Model in a Web Page*.
- [TensorFlow.js docs](https://www.tensorflow.org/js).
- [transformers.js](https://huggingface.co/docs/transformers.js).
- [ONNX Runtime Web](https://onnxruntime.ai/docs/tutorials/web/).
- [MLC WebLLM](https://webllm.mlc.ai/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-170-tensorflow-js-navegador-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-170-tensorflow-js-navegador-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 171 — Aceleración con GPU](../171-aceleracion-con-gpu/README.md)
