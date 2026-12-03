# Clase 126 — Keras preprocessing layers

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 13** § *The Keras Preprocessing Layers*. ⏱️ Duración estimada: **65 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Hacer **preprocesamiento dentro del modelo** con las preprocessing layers de Keras (`Normalization`, `StringLookup`, `IntegerLookup`, `Discretization`, `CategoryEncoding`, `Hashing`, `TextVectorization`). Beneficio: el preprocesamiento viaja con el modelo (`.keras`), no como código separado — elimina el clásico "train-serve skew" en producción.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Usar `Normalization()` con `.adapt(data)` para escalar features tabulares.
- Usar `StringLookup` para encoding de categóricas.
- Aplicar `TextVectorization` para tokenización + indexing.
- Construir un modelo "todo en uno": preprocesamiento + red en el mismo `keras.Model`.
- Reconocer la ventaja: `model.predict(raw_data)` funciona, sin necesidad de scaler separado.

## 🗺️ Temas

- `Normalization`: substrae mean, divide por std. `.adapt(data)` aprende los stats.
- `StringLookup` / `IntegerLookup`: mapea categorías a índices enteros.
- `CategoryEncoding`: one-hot, multi-hot, count.
- `Discretization`: convierte continua en bucket (`bin_boundaries=...`).
- `Hashing`: mapea categorías a buckets via hash (sin necesidad de vocabulario).
- `TextVectorization`: tokeniza + lookup en una capa.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Preprocesamiento | Transformar datos crudos en los números que espera la red. |
| `adapt` | Calcular estadísticas o vocabulario a partir de datos. |
| Vocabulario | Lista de categorías o palabras conocidas. |
| OOV | Valor que no está en el vocabulario. |
| Colisión | Dos categorías distintas que caen en el mismo casillero. |
| Train-serve skew | Entrenar con una transformación y servir con otra. |

**Recorrido de la lección:** el problema → normalizar → categorías → hashing → texto → el modelo completo → diagnóstico.

### 1. El problema que resuelve

Entrenás restando la media y dividiendo por el desvío. En producción alguien reescribe ese paso con otros números, o lo olvida. El modelo no da error: responde mal. Si la transformación es una capa del modelo, se guarda y se carga con él.

**Analogía:** es entregar el aparato con el adaptador incorporado, en vez de pedirle a cada usuario que consiga el correcto.

### 2. Normalización con números

Datos de entrenamiento `[10, 20, 30]`: media 20, varianza 66.67, desvío 8.165. Transformados: `−1.22, 0, 1.22`. Un valor nuevo, 40, da `2.45`, usando **las mismas** media y desvío.

```python
import numpy as np

class Normalizacion:
    def adapt(self, X):                      # se llama solo con train
        self.media, self.desvio = X.mean(axis=0), X.std(axis=0)

    def __call__(self, X):
        return (X - self.media) / self.desvio

norm = Normalizacion()
train = np.array([10.0, 20.0, 30.0])
norm.adapt(train)
print(norm(train).round(2), norm(np.array([40.0])).round(2))
```

![Preprocesamiento fuera del modelo frente a preprocesamiento dentro](img/dentro-fuera.svg)

### 3. De categorías a índices

La red no entiende `"rojo"`. Se construye un vocabulario y cada categoría recibe un índice; en este ejemplo el 0 se reserva para lo desconocido.

```python
colores = ["rojo", "azul", "rojo", "verde", "rojo", "azul"]
valores, cuentas = np.unique(colores, return_counts=True)
vocab = [str(v) for v in valores[np.argsort(-cuentas)]]   # más frecuentes primero
indice = {v: i for i, v in enumerate(vocab, start=1)}
ids = [indice.get(c, 0) for c in ["azul", "violeta"]]
print(vocab, ids)
print(np.eye(len(vocab) + 1)[ids])                        # one-hot
```

`"violeta"` va al 0. Los índices no expresan cantidad: antes de una capa densa van como one-hot o pasan por un embedding.

### 4. Hashing

Cuando hay demasiadas categorías, se calcula un número a partir del texto y se toma el resto de dividirlo por la cantidad de casilleros. No hace falta vocabulario, pero hay colisiones.

```python
import zlib

categorias = [f"usuario_{i}" for i in range(1000)]
for bins in (256, 1024, 8192):
    usados = len({zlib.crc32(c.encode()) % bins for c in categorias})
    print(bins, "casilleros usados:", usados, "| sobrantes:", 1000 - usados)
```

“Sobrantes” es cuántas categorías de más hay respecto de los casilleros ocupados: cada una comparte lugar con otra.

![Categorías que no obtienen casillero propio según la cantidad de casilleros](img/colisiones.svg)

El resultado usa CRC32 como ilustración; la capa `Hashing` de Keras usa otra función, así que sus casilleros serán distintos. La idea se mantiene: más casilleros, menos colisiones y más columnas.

### 5. Texto

`TextVectorization` combina limpieza, división en palabras, vocabulario y relleno hasta un largo fijo. Una imitación mínima:

```python
corpus = ["el gato duerme", "el perro corre", "el gato corre"]
v, c = np.unique(" ".join(corpus).split(), return_counts=True)
voc = ["", "[UNK]"] + [str(p) for p in v[np.argsort(-c, kind="stable")]]

def codificar(frase, largo=5):
    ids = [voc.index(p) if p in voc else 1 for p in frase.split()][:largo]
    return ids + [0] * (largo - len(ids))

print(codificar("el loro duerme"))
```

“loro” no está y recibe el índice 1; los ceros finales son relleno.

### 6. El modelo completo

Esquema (no se ejecuta aquí):

```text
norm = keras.layers.Normalization()
norm.adapt(X_train)                    # solo train
inputs = keras.Input(shape=(8,))
x = norm(inputs)
x = keras.layers.Dense(64, activation="relu")(x)
outputs = keras.layers.Dense(1)(x)
model = keras.Model(inputs, outputs)
```

También podés aplicar la transformación en el pipeline de datos durante el entrenamiento y armar después un modelo de inferencia que la incluya: así evitás recalcularla en cada epoch.

Antes de dar el modelo por bueno, hacé una prueba de ida y vuelta: elegí unas pocas filas crudas, predecí, guardá en formato `.keras`, cargá en un proceso nuevo y volvé a predecir. Las dos salidas deben coincidir salvo diferencias numéricas mínimas. Compará además la salida de la capa de normalización contra el cálculo a mano con la media y el desvío de train. Esa prueba detecta capas sin adaptar, vocabularios que quedaron afuera del archivo y columnas entregadas en otro orden. Este último error es fácil de pasar por alto: la forma sigue siendo correcta, así que nada falla, pero cada número se normaliza con las estadísticas de otra columna.

**Diagnóstico y cuándo usarlo**

- **La salida no queda centrada:** verificá que `adapt` se haya ejecutado y con qué datos. Test no tiene por qué dar media exactamente 0.
- **Casi todo cae en OOV:** revisá mayúsculas, espacios y el tamaño del vocabulario.
- **Resultados distintos al servir:** compará la predicción de una misma fila antes de guardar y después de cargar.

Usá estas capas cuando el modelo se despliega y la transformación debe viajar con él. Para modelos de lenguaje preentrenados, usá su propio tokenizador. En la **clase 127** vas a cargar datasets ya preparados.

### Practicá antes de los ejercicios

1. Con media 50 y desvío 10, ¿cuánto vale transformado el 35?
2. ¿Por qué `adapt` no debe ver el test?
3. Con 10 categorías y 4 casilleros, ¿puede no haber colisiones?
4. Vocabulario `["a", "b"]` con 0 para OOV: ¿qué ids tienen `b, z, a`?

**Respuestas**

1. `−1.5`.
2. Porque filtraría información de test al entrenamiento.
3. No: como máximo 4 categorías pueden tener casillero distinto.
4. `2, 0, 1`.

### Ideas para llevarte

- Lo aprendido en `adapt` es parte del modelo.
- `adapt` se hace solo con entrenamiento.
- Los índices de categorías no son cantidades.
- Hashing cambia vocabulario por riesgo de colisión.
- Probá el modelo guardado con datos crudos.

## 📖 Definiciones y características

- **`.adapt(data)`**: aprende los parámetros (mean/std, vocabulario, etc.) desde un dataset. Reemplaza un fit-then-transform separado.
- **`Normalization`**: `(x - mean) / std`. Mean/std aprendidos con `.adapt`.
- **`StringLookup(vocabulary=..., output_mode='int')`**: dict {categoría: índice}. `'one_hot'` para one-hot; `'multi_hot'` para varias categorías a la vez.
- **`Hashing(num_bins=1024)`**: para vocabulario gigante o variable. Hash mod num_bins.
- **`TextVectorization(max_tokens=10_000, output_mode='int', output_sequence_length=100)`**: tokeniza + indexa.

## 📂 Dataset / recursos

- California Housing (tabular).
- IMDB reviews (texto).
- Librerías: `tensorflow`, `keras`.

## 🧪 Ejercicios

1. **Normalization tabular**: `norm = Normalization(); norm.adapt(X_train); X_norm = norm(X_test)`. Verificar que mean ≈ 0, std ≈ 1.
2. **StringLookup**: con un array de categorías, `lookup = StringLookup(); lookup.adapt(categorias); lookup(['A', 'B', 'C'])` → tensor de ints.
3. **Modelo end-to-end tabular**: `inputs = Input((n,)); x = Normalization()(inputs); x = Dense(64, ...)(x); ...`. Después `.adapt(...)` la capa norm con `X_train`.
4. **TextVectorization**: sobre IMDB, tokenizar, entrenar un modelo de sentimiento.
5. **Hashing**: con un dataset que tiene 100 000 categorías únicas, `Hashing(1024)` lo mapea a 1024 buckets. Comparar accuracy vs `StringLookup` con vocabulario truncado.

## 📝 Homework verificable

Modelo end-to-end sobre California Housing:

1. Pipeline tf.data con CSV.
2. Modelo con `Normalization` layer adaptada al train set.
3. Entrenar y guardar con `model.save('m.keras')`.
4. Recargar y predecir sobre datos RAW (sin pre-escalar). Verificar que funciona.

**Criterio de aceptación**: predicción sobre raw data debe dar el mismo resultado que pre-escalar a mano y pasar al modelo "sin Normalization layer".

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Olvido `.adapt()` y los stats de Normalization son default (0, 1) | Normalization no aprende. **Fix**: `.adapt(train_data)` antes de entrenar el modelo. |
| `.adapt` con val/test data | Leakage. **Fix**: solo train. |
| `StringLookup` no encuentra una categoría en inference | OOV (out-of-vocabulary). Por default se mapea al índice 0. **Fix**: ajustar `num_oov_indices` o aumentar el vocabulario. |
| `TextVectorization` muy lento | Suele ser por `max_tokens` enorme o `output_sequence_length` muy largo. **Fix**: limitar ambos. |
| Capa preprocessing fuera del modelo y al servir hace falta exportar el scaler aparte | Anti-pattern. **Fix**: meter las capas DENTRO del modelo. |

## ❓ Preguntas frecuentes

**❓ ¿`Normalization` o `StandardScaler` de sklearn?**

Si vas a deployar el modelo: `Normalization` de Keras (viaja con el modelo). Para análisis offline: `StandardScaler` es igual de bueno y más sklearn-idiomático.

**❓ ¿Cuándo `Hashing` vs `StringLookup`?**

Hashing para vocabularios gigantes (>100k) o dinámicos (categorías nuevas aparecen continuamente). StringLookup para vocabulario fijo y manejable.

**❓ ¿Preprocessing en GPU?**

Depende de dónde se apliquen: en el pipeline `tf.data` corren en CPU; dentro del modelo, las numéricas pueden correr en el acelerador (las de texto, no en GPU). La normalización es barata; image augmentation puede ser bueno en GPU.

**❓ ¿`TextVectorization` reemplaza a Hugging Face tokenizers?**

Para tokenización word-level simple, sí. Para BERT/GPT necesitás los tokenizers específicos (subword/BPE) de Hugging Face.

**❓ ¿Y para LLMs?**

LLMs llevan su propio tokenizer (BPE, SentencePiece, tiktoken). `TextVectorization` no aplica.

## 🔗 Referencias

- Géron, **cap. 13** — *Preprocessing Data with Keras Preprocessing Layers*.
- [Keras — Preprocessing layers](https://keras.io/api/layers/preprocessing_layers/).
- [Keras — Working with preprocessing layers](https://keras.io/guides/preprocessing_layers/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-126-keras-preprocessing-layers-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-126-keras-preprocessing-layers-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 127 — TensorFlow Datasets (TFDS)](../127-tensorflow-datasets-tfds/README.md)
