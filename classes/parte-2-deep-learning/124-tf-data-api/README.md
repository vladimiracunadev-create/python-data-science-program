# Clase 124 — tf.data API

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 13** § *The Data API*. ⏱️ Duración estimada: **65 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Construir **pipelines de datos eficientes** con `tf.data.Dataset`: leer desde memoria/archivos/CSV, **transformar** (`map`, `filter`), **mezclar** (`shuffle`), **batchear** (`batch`), **prefetch** (paraleliza CPU↔GPU). Saber por qué un buen pipeline de datos es la diferencia entre "GPU al 30 %" y "GPU al 95 %".

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Crear datasets desde varias fuentes: `from_tensor_slices`, `list_files`, `TextLineDataset`.
- Encadenar transformaciones: `.map(fn, num_parallel_calls=tf.data.AUTOTUNE)`, `.filter`, `.shuffle(buffer)`, `.batch(N)`, `.prefetch(tf.data.AUTOTUNE)`.
- Reconocer el orden correcto: `cache → shuffle → batch → prefetch`.
- Usar `tf.data.AUTOTUNE` y profilear con TensorBoard Profiler.
- Saber cuándo `cache()` vale la pena (datasets que caben en RAM).

## 🗺️ Temas

- Lazy evaluation: el dataset es un grafo, no datos cargados.
- `shuffle(buffer_size)`: buffer chico → mal mezclado; buffer = dataset_size → perfecto pero RAM.
- `batch(N)` → cada elemento es ahora un mini-batch.
- `prefetch`: solapamiento CPU (loading) con GPU (training).
- `interleave` para leer múltiples archivos en paralelo.
- Cardinalidad: `ds.cardinality()` y `tf.data.experimental.assert_cardinality`.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Pipeline de datos | Cadena de pasos que lleva datos crudos a lotes listos. |
| Evaluación perezosa | Nada se calcula hasta que alguien pide el siguiente elemento. |
| Buffer | Espacio temporal que retiene algunos elementos. |
| Prefetch | Preparar el próximo lote mientras se procesa el actual. |
| Cache | Guardar un resultado para no volver a calcularlo. |
| Cuello de botella | La etapa que limita la velocidad del conjunto. |

**Recorrido de la lección:** el problema → el solapamiento → la evaluación perezosa → el buffer de shuffle → el orden de las operaciones → diagnóstico.

### 1. El problema que resuelve

El acelerador no puede entrenar con datos que todavía no llegaron. Si leer y transformar un lote tarda más que entrenar con él, el hardware caro espera. Además, los datos pueden no entrar en memoria.

**Analogía:** una cocina. Si el ayudante pica recién cuando el cocinero se queda sin ingredientes, el cocinero espera. Si pica mientras el otro cocina, casi no hay pausas.

### 2. El solapamiento con números

Supongamos que preparar un lote tarda 2 unidades, entrenar tarda 3 y hay 4 lotes.

- **En serie:** `4 · (2 + 3) = 20`.
- **Con prefetch ideal:** se espera el primero (2) y después cada lote cuesta `máx(2, 3) = 3`: `2 + 4·3 = 14`.

![Línea de tiempo de carga y entrenamiento, en serie y con prefetch](img/prefetch.svg)

El modelo es idealizado: asume que preparar y entrenar no compiten por los mismos recursos. Si preparar tardara 5 y entrenar 3, el total con prefetch sería `4·5 + 3 = 23`: prefetch no acelera la etapa lenta, solo la solapa.

### 3. Evaluación perezosa

Los generadores de Python muestran la idea: encadenar pasos no ejecuta nada.

```python
def origen(n):
    for i in range(n):
        print("leo", i)
        yield i

def transformar(it):
    for v in it:
        yield v * 10

pipeline = transformar(origen(1000))
print("pipeline armado, todavía no se leyó nada")
print(next(pipeline), next(pipeline))
```

Solo se leen los dos elementos pedidos.

### 4. Cómo mezcla `shuffle`

`shuffle(k)` no mezcla todo el dataset. Llena un buffer de `k` elementos, saca uno al azar y repone con el siguiente. Con datos `0…5` y `k = 3`, el primer elemento que sale solo puede ser `0`, `1` o `2`.

```python
import numpy as np

def mezclar(datos, k, rng):
    buffer = []
    for v in datos:
        if len(buffer) < k:
            buffer.append(v)
            continue
        i = rng.integers(k)
        yield buffer[i]                  # sale uno al azar
        buffer[i] = v                    # y entra el siguiente
    rng.shuffle(buffer)
    yield from buffer

etiquetas = np.repeat(np.arange(10), 100)        # ordenadas por clase
for k in (1, 10, 100, 1000):
    salida = np.array(list(mezclar(etiquetas, k, np.random.default_rng(0))))
    print(k, "clases en el primer lote de 32:", len(np.unique(salida[:32])))
```

Con buffers de 1 o 10 y datos ordenados, el primer lote tiene una sola clase; con 100 asoman dos; con el buffer del tamaño del dataset aparecen casi todas o todas.

![Posición original contra posición de salida para tres tamaños de buffer](img/shuffle-buffer.svg)

Si los datos vienen ordenados, mezclalos antes de guardarlos o usá un buffer que cubra el dataset. Un porcentaje fijo no garantiza una buena mezcla.

### 5. El orden de las operaciones

```text
ds = (tf.data.Dataset.from_tensor_slices((X, y))
      .map(preparar, num_parallel_calls=tf.data.AUTOTUNE)   # determinista
      .cache()
      .shuffle(len(X))
      .map(aumentar, num_parallel_calls=tf.data.AUTOTUNE)   # aleatorio
      .batch(128)
      .prefetch(tf.data.AUTOTUNE))
```

El esquema no se ejecuta aquí. La regla es:

1. Lo caro y **determinista** va antes de `cache`.
2. Lo **aleatorio** (como un volteo al azar) va después: si lo cacheás, las epochs siguientes repiten exactamente las mismas imágenes.
3. `shuffle` antes de `batch`, para mezclar ejemplos y no lotes ya armados.
4. `prefetch` al final.

Validación y test no necesitan mezcla y no se aumentan.

```python
datos = np.arange(10)
lotes = [datos[i:i + 4] for i in range(0, 10, 4)]
print([len(l) for l in lotes], [len(l) for l in lotes if len(l) == 4])
```

La primera lista imita `batch(4)`; la segunda, `drop_remainder=True`, que descarta las dos filas sobrantes.

### 6. Diagnóstico y cuándo usarlo

- **El acelerador espera:** recorré el dataset solo, sin modelo, y cronometralo. Si tarda casi lo mismo que una epoch de entrenamiento, el límite son los datos.
- **La primera epoch es lenta y las siguientes no:** es lo esperable mientras se llena el cache.
- **El cache agota la memoria:** cacheá en archivo o no caches.
- **Métricas raras al principio de cada epoch:** revisá el orden de los datos y el tamaño del buffer.

Con un arreglo chico en memoria, pasarlo directo a `fit` puede alcanzar. `tf.data` rinde cuando hay lectura de archivos, transformaciones costosas o datos grandes. La **clase 125** muestra un formato de archivo pensado para estos pipelines.

### Practicá antes de los ejercicios

1. Preparar tarda 4, entrenar 1, y hay 10 lotes. ¿Cuánto en serie y con prefetch ideal?
2. ¿Qué elementos pueden salir primero con `shuffle(5)` sobre `0…99`?
3. ¿Por qué no cachear después de un volteo aleatorio?
4. Con 1.000 ejemplos y `batch(128)`, ¿cuántos lotes hay?

**Respuestas**

1. En serie 50; con prefetch `10·4 + 1 = 41`.
2. Solo del `0` al `4`.
3. Porque quedaría fijado un mismo resultado del azar para las epochs siguientes.
4. Ocho; el último tiene 104. Con `drop_remainder=True`, siete.

### Ideas para llevarte

- El pipeline no calcula nada hasta que se le pide.
- Prefetch solapa etapas; la más lenta sigue mandando.
- El buffer de shuffle limita cuánto se puede mezclar.
- Cacheá antes de lo aleatorio, no después.
- Medí el pipeline por separado antes de tocar el modelo.

## 📖 Definiciones y características

- **`Dataset.from_tensor_slices`**: convierte un array NumPy en dataset.
- **`map(fn, num_parallel_calls=AUTOTUNE)`**: aplica fn a cada elemento; AUTOTUNE elige hilos.
- **`shuffle(buffer_size)`**: mezclado con buffer rotativo.
- **`batch(N, drop_remainder=False)`**: agrupa en batches.
- **`prefetch(n)`**: precarga n batches mientras la GPU procesa el actual.
- **`cache()`**: guarda en memoria (o archivo) después de la primera época.
- **`AUTOTUNE`**: TF mide y ajusta el número de hilos automáticamente.

## 📂 Dataset / recursos

- Fashion-MNIST cargado vía `tf.data`.
- CSV grande para testear pipelines a archivo (anticipa 110 TFRecord).
- Librerías: `tensorflow`.

## 🧪 Ejercicios

1. **Dataset desde NumPy**: `ds = tf.data.Dataset.from_tensor_slices((x_train, y_train)).shuffle(1024).batch(32).prefetch(tf.data.AUTOTUNE)`. Iterar y verificar shapes.
2. **Map con normalización**: `.map(lambda x, y: (tf.cast(x, tf.float32)/255., y), num_parallel_calls=tf.data.AUTOTUNE)`.
3. **Cache**: comparar tiempo del 1er epoch vs 2do epoch con y sin `.cache()`.
4. **Buffer chico**: comparar shuffle con `buffer_size=10` vs `buffer_size=len(data)`. Inspeccionar el primer batch.
5. **Profilear**: usar `tf.profiler` (vía TensorBoard) y verificar dónde está el bottleneck — data loading vs compute.

## 📝 Homework verificable

Pipeline production-ready para Fashion-MNIST:

1. `from_tensor_slices` con shuffle, augmentation simple (random flip), normalización, batch=128, prefetch.
2. Cachear el dataset (entra en RAM).
3. Train un MLP por 10 épocas; medir tiempo total.
4. Comparar contra pasar `x, y` directo a `model.fit`.

**Criterio de aceptación**: el pipeline tf.data debe igualar o ser un poco más rápido que pasar arrays directos; con cache, el 2do epoch en adelante es notablemente más rápido (skip de I/O y map).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `shuffle().batch()` muy mal mezclado | Buffer = 1000 con dataset de 60 000 → vecinos siempre cerca. **Fix**: buffer ≥ 10 % del dataset. |
| Cache + shuffle en orden incorrecto | `.cache().shuffle(...)`: ok. `.shuffle(...).cache()`: cachea **un** shuffle particular → mismo orden cada epoch. **Fix**: `.cache().shuffle()`. |
| `.batch(32, drop_remainder=False)` y el último batch tiene tamaño raro | A veces deseado, a veces rompe modelos custom. **Fix**: `drop_remainder=True` si el modelo asume batch fijo. |
| GPU idle 70 % | El pipeline es el bottleneck. **Fix**: `prefetch(AUTOTUNE)`, `num_parallel_calls=AUTOTUNE` en map, considerar TFRecord (clase 125). |
| `.map(py_function(...))` lento | Las py_function no se vectorizan ni se ejecutan en paralelo eficientemente. **Fix**: usar ops TF nativas en map. |

## ❓ Preguntas frecuentes

**❓ ¿Cuál es el orden canónico de las ops?**

`Dataset → map → cache → shuffle → batch → prefetch`. Cache después de map (para no remap), antes de shuffle (cache de elementos individuales).

**❓ ¿`prefetch(AUTOTUNE)` vs `prefetch(N)`?**

AUTOTUNE casi siempre. Mide y ajusta. Solo fijá N si tenés constraints muy específicos.

**❓ ¿`batch(32)` o `batch(128)`?**

Depende del modelo y la GPU. Imágenes en VRAM grande: 128. Modelos grandes/Transformers: 8-32. Probá y mirá VRAM.

**❓ ¿tf.data o PyTorch DataLoader?**

Si usás TF: tf.data. PyTorch: `DataLoader` (similar concepto, num_workers). En 2026, los pipelines de Hugging Face usan `datasets` library que tiene buen interfaz para ambos.

**❓ ¿Pipeline en GPU?**

Algunas ops sí (por ejemplo, decodificar JPG en GPU con NVIDIA DALI). En general el pipeline corre en CPU y el modelo en GPU; `prefetch` solapa.

## 🔗 Referencias

- Géron, **cap. 13** — *The Data API*.
- [TF — tf.data: Build TensorFlow input pipelines](https://www.tensorflow.org/guide/data).
- [TF — Better performance with the tf.data API](https://www.tensorflow.org/guide/data_performance).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-124-tf-data-api-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-124-tf-data-api-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 125 — TFRecord](../125-tfrecord/README.md)
