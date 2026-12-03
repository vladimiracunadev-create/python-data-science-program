# Clase 127 — TensorFlow Datasets (TFDS)

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 13** § *The TensorFlow Datasets (TFDS) Project*. ⏱️ Duración estimada: **40 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Conocer **TFDS** —catálogo de datasets prearmados (CIFAR, ImageNet, IMDB, COCO, MNIST, GLUE, etc.)— y la alternativa moderna **Hugging Face `datasets`** (estándar en NLP/LLMs). Cargar datasets de prueba, hacer splits, y entender por qué TFDS es práctico para benchmarks reproducibles.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Listar datasets disponibles con `tfds.list_builders()`.
- Cargar con `tfds.load('cifar10', split=['train', 'test'], as_supervised=True)`.
- Hacer splits custom con la slicing API: `'train[:80%]'`, `'train[80%:]'`.
- Reconocer cuando usar `tfds` vs la librería `datasets` de Hugging Face.

## 🗺️ Temas

- Catálogo TFDS: 200+ datasets, descarga automática + cache.
- `as_supervised=True` → tuplas `(x, y)`.
- Splits: `'train[:80%]'`, `'train[-20%:]'`, `'all'`.
- `dataset.info` con metadata (shape, num_classes, etc.).
- Hugging Face `datasets`: estándar moderno multi-framework.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Catálogo | Colección de datasets con nombre que se pueden pedir. |
| Builder | El objeto que sabe descargar y preparar un dataset. |
| Split | Subconjunto con un propósito: train, validación o test. |
| Slicing | Pedir un tramo de un split, como en una lista. |
| Metadata | Información sobre el dataset: tamaños, formas, clases. |
| Versión | Identificador de una preparación concreta de los datos. |

**Recorrido de la lección:** el problema → qué entrega `load` → cortar splits → el riesgo del orden → el pipeline para CIFAR-10 → diagnóstico.

### 1. El problema que resuelve

Cada persona que descarga un dataset por su cuenta puede decodificarlo, dividirlo o limpiarlo distinto, y entonces los resultados no se comparan. Un catálogo fija la preparación y la versión.

**Analogía:** una biblioteca con ediciones numeradas: todos pueden citar el mismo libro y la misma página.

### 2. Qué entrega `load`

Esquema (requiere la librería y descargar datos; no se ejecuta aquí):

```text
(ds_train, ds_val, ds_test), info = tfds.load(
    "cifar10",
    split=["train[:90%]", "train[90%:]", "test"],
    as_supervised=True,
    with_info=True,
)
```

Con `as_supervised=True` cada elemento es una tupla `(imagen, etiqueta)`; sin él, un diccionario con nombres. `info` describe formas, clases y cantidad por split. Leelo antes de diseñar el modelo.

### 3. Cortar splits con números

CIFAR-10 tiene 50.000 imágenes de entrenamiento y 10.000 de test. Entonces `train[:90%]` son 45.000 y `train[90%:]` son 5.000. Los dos tramos no se superponen porque comparten el mismo punto de corte.

```python
import numpy as np

n = 50_000
ids = np.arange(n)
corte = n * 90 // 100
train, val = ids[:corte], ids[corte:]
print(len(train), len(val), len(np.intersect1d(train, val)))
```

![División de train en entrenamiento y validación, con test separado](img/splits.svg)

La misma idea permite validación cruzada: cada tramo del 20 % se usa una vez para validar y el resto para entrenar.

```python
for k in range(5):
    parte = ids[k * 10_000:(k + 1) * 10_000]
    resto = np.setdiff1d(ids, parte)
    print(k, len(resto), len(parte))
```

El test queda afuera: se usa al final.

### 4. El riesgo del orden

Cortar por posición solo es justo si el orden no está relacionado con la etiqueta. Esto es un ejemplo sintético, no una afirmación sobre un dataset del catálogo:

```python
etiquetas = np.repeat(np.arange(10), 100)       # ordenadas por clase
corte = 800
print("validación sin mezclar:", np.unique(etiquetas[corte:]))
mezcladas = np.random.default_rng(0).permutation(etiquetas)
print("validación mezclada:", np.bincount(mezcladas[corte:], minlength=10))
```

![Cantidad por clase en validación al cortar datos ordenados o mezclados](img/orden-clases.svg)

Sin mezclar, validación contiene solo las clases 8 y 9, y el entrenamiento nunca las ve. Contá siempre las clases de cada split. Para datos propios, mezclá con una semilla fija antes de cortar; en series de tiempo, en cambio, respetá el orden temporal.

### 5. El pipeline para CIFAR-10

Cada imagen es de 32×32×3, es decir 3.072 valores. Para el MLP del homework:

```python
capas = [3072, 1024, 512, 256, 10]
parametros = [a * b + b for a, b in zip(capas[:-1], capas[1:])]
print(parametros, sum(parametros))
print(int(np.ceil(45_000 / 32)), "lotes de 32 por epoch")
```

Son 3.805.450 parámetros sin contar BatchNorm, y 1.407 lotes por epoch.

```text
def preparar(imagen, etiqueta):
    return tf.cast(imagen, tf.float32) / 255.0, etiqueta

ds_train = (ds_train.map(preparar, num_parallel_calls=tf.data.AUTOTUNE)
            .cache().shuffle(10_000).batch(32).prefetch(tf.data.AUTOTUNE))
ds_val = ds_val.map(preparar).batch(32).prefetch(tf.data.AUTOTUNE)
```

La librería `datasets` de Hugging Face cumple un papel parecido:

```text
from datasets import load_dataset
ds = load_dataset("imdb", split="train")
partes = ds.train_test_split(test_size=0.1, seed=42)
```

Dos detalles del pipeline importan. El `cache` va después de `preparar`, que es determinista, de modo que la conversión no se repite en cada epoch; ojo, porque guardar imágenes ya convertidas a `float32` ocupa cuatro veces más que en `uint8`: 45.000 imágenes de 3.072 valores son unos 553 MB. Y validación no se mezcla, porque el orden no cambia el promedio de sus métricas.

Antes de entrenar, mirá un lote: formas, tipo, rango de los píxeles y algunas etiquetas. Con 10 clases balanceadas, acertar al azar ronda el 10 %, que es el piso contra el que se compara cualquier resultado. Si la exactitud se queda ahí, revisá primero que imágenes y etiquetas sigan alineadas y que la escala sea la misma en entrenamiento y validación.

### 6. Diagnóstico y cuándo usarlo

- **La primera carga tarda:** se está descargando y preparando; las siguientes reutilizan la copia local.
- **El modelo recibe un diccionario:** falta `as_supervised=True` o una función que extraiga los campos.
- **Resultados que no coinciden con los de otra persona:** compará versión, splits, preprocesamiento y semilla.
- **Espacio en disco:** revisá el tamaño antes de descargar.

Un catálogo conviene para aprender y comparar. En un producto real tus datos necesitan su propio control de calidad, y todo dataset tiene licencia y posibles sesgos que hay que revisar. En la **clase 128** empezás con capas convolucionales, pensadas para imágenes como estas.

### Practicá antes de los ejercicios

1. Con 60.000 ejemplos, ¿cuántos hay en `train[:80%]` y en `train[-20%:]`?
2. ¿Se superponen `train[:80%]` y `train[70%:]`?
3. ¿Para qué sirve fijar la versión?
4. ¿Por qué no elegir hiperparámetros con test?

**Respuestas**

1. 48.000 y 12.000.
2. Sí: comparten el tramo del 70 % al 80 %.
3. Para que la preparación de los datos sea la misma en cada corrida.
4. Porque la medida final dejaría de ser independiente.

### Ideas para llevarte

- Un catálogo ahorra trabajo y facilita reproducir.
- `info` se lee antes de modelar.
- Un corte por porcentaje es por posición.
- Contá las clases en cada split.
- Anotá nombre, versión, split y preprocesamiento.

## 📖 Definiciones y características

- **TFDS**: librería de Google con datasets pre-procesados en formato TFRecord.
- **`as_supervised`**: si `True`, devuelve `(input, label)`. Si `False`, devuelve dict con todas las features.
- **Slicing API**: notación tipo Python sobre los splits.
- **Hugging Face `datasets`**: equivalente moderno, basado en Arrow, soporta PyTorch/TF/JAX, comunidad enorme.

## 📂 Dataset / recursos

- CIFAR-10 vía TFDS.
- IMDB vía HF datasets.
- Librerías: `tensorflow-datasets` (`pip install tensorflow-datasets`), opcional `datasets` (HF).

## 🧪 Ejercicios

1. **Listar**: `tfds.list_builders()` → primeros 20 datasets.
2. **CIFAR-10**: `(ds_train, ds_test), info = tfds.load('cifar10', split=['train', 'test'], as_supervised=True, with_info=True)`. Imprimir `info`.
3. **Slicing**: cargar `train[:90%]` + `train[90%:]` como train/val split.
4. **Pipeline**: `ds_train.map(preprocess).cache().shuffle(1024).batch(32).prefetch(AUTOTUNE)`.
5. **HF datasets**: `from datasets import load_dataset; ds = load_dataset('imdb')`. Inspeccionar; convertir a tf.data con `ds.to_tf_dataset(...)`.

## 📝 Homework verificable

Entrenar un MLP simple en CIFAR-10 cargado vía TFDS:

1. Cargar con `tfds.load(..., as_supervised=True)`.
2. Pipeline con preprocessing, batch, prefetch.
3. MLP `[1024, 512, 256, 10]` con BN + Dropout.
4. Reportar accuracy en test.

**Criterio de aceptación**: accuracy en test ≥ 0.45 (MLP no es ideal para CIFAR — CNN gana — pero debe llegar a 45 %; las clases 128 en adelante lo mejoran con CNN).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Primera carga muy lenta | TFDS descarga + procesa. Cachea en `~/tensorflow_datasets/`. **Fix**: paciencia la primera vez. |
| `OutOfRangeError` al iterar | Te quedaste sin batches sin pasar `.repeat()`. **Fix**: agregar `.repeat()` si entrenás con `steps_per_epoch`. |
| Olvidar `as_supervised=True` | El dataset devuelve dicts, modelo espera tuplas. **Fix**: agregar el flag. |
| `tfds.load(split='train+test')` | Concatena ambos splits. Para train/val: usar slicing. |
| Disco lleno por datasets grandes (ImageNet ≈ 150 GB) | TFDS cachea todo. **Fix**: borrar `~/tensorflow_datasets/imagenet*` cuando no lo necesites. |

## ❓ Preguntas frecuentes

**❓ ¿TFDS o HF datasets?**

Para benchmarks tradicionales (CIFAR, IMDB, MNIST) ambos sirven. Para NLP moderno (text generation, instruction datasets), **HF**. Para TF nativo + GCP/Vertex AI, **TFDS**.

**❓ ¿TFDS funciona con PyTorch?**

Sí: `tfds.as_numpy(...)` entrega arreglos NumPy que podés convertir a tensores. Pero HF es más natural.

**❓ ¿Datasets propios cargo cómo?**

Para datasets locales no listados: `tfds.folder_dataset.ImageFolder('/path')`, o construir un `DatasetBuilder` custom. En HF: `load_dataset('csv', data_files='...')`.

**❓ ¿Datasets de imagen grandes (ImageNet)?**

TFDS los maneja bien (shardea, cache). Para TPU + Vertex AI, ya está optimizado.

**❓ ¿Versionado de datasets?**

TFDS versiona por defecto (`'cifar10:3.0.2'`). HF también. Es importante reportarlo en papers/reports.

## 🔗 Referencias

- Géron, **cap. 13** — *The TensorFlow Datasets (TFDS) Project*.
- [TFDS catalog](https://www.tensorflow.org/datasets/catalog/overview).
- [Hugging Face datasets](https://huggingface.co/docs/datasets/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-127-tensorflow-datasets-tfds-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-127-tensorflow-datasets-tfds-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 128 — Capas convolucionales, filtros, feature maps](../128-capas-convolucionales-filtros-feature-maps/README.md)
