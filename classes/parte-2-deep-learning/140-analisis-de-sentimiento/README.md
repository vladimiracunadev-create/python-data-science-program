# Clase 140 — Análisis de sentimiento

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 16** § *Sentiment Analysis*. ⏱️ Duración estimada: **65 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Aplicar un modelo de **clasificación de texto** sobre IMDB reviews — la tarea NLP más clásica para benchmarks. Pipeline completo: `TextVectorization` → `Embedding` → arquitectura (Dense / CNN / RNN / Transformer) → `Dense(1, sigmoid)`. Comparar el zoo de approaches y reconocer que con Hugging Face hoy se hace en 3 líneas (clase 145).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Tokenizar y vectorizar texto con `TextVectorization(max_tokens=20_000, output_sequence_length=200)`.
- Aplicar `Embedding(vocab_size, dim)` y entender que es una lookup table aprendible.
- Construir 4 arquitecturas: bag-of-embeddings (sin orden), Conv1D, LSTM, Bidirectional LSTM.
- Comparar accuracy de las 4 vs un baseline `TfidfVectorizer + LogisticRegression`.
- Usar `Embedding(..., mask_zero=True)` para manejar padding correctamente.

## 🗺️ Temas

- TextVectorization moderno (Keras 3+).
- Embedding: lookup table inicializada random y entrenable.
- BagOfEmbeddings (mean pooling) como baseline DL.
- Conv1D para texto: capta n-gramas.
- LSTM + Bidirectional: captura contexto largo y bidireccional.
- Pre-trained embeddings (GloVe, Word2Vec) — históricamente importantes; hoy reemplazados por embeddings de transformers.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Vectorizar | Convertir texto en números. |
| Bag of words | Contar palabras ignorando el orden. |
| N-grama | Secuencia de `n` palabras seguidas. |
| Embedding | Vector aprendido para cada token. |
| Padding y máscara | Relleno para igualar largos, y la marca que dice que se ignore. |

**Recorrido de la lección:** el problema → texto a números → un baseline que falla con la negación → pooling y máscara → los modelos en Keras → diagnóstico.

### 1. El problema y la intuición

Querés saber si una reseña es positiva. Un lector apurado que solo cuenta palabras "buenas" y "malas" acierta bastante, hasta que lee "no es buena". El orden importa, y cada arquitectura lo trata distinto.

![Pipeline de clasificación de texto desde la reseña hasta la probabilidad](img/pipeline-sentimiento.svg)

### 2. De texto a números

Con el vocabulario `<pad>=0, <unk>=1, la=2, peli=3, es=4, buena=5` y largo fijo 6, la frase `la peli es genial` queda `[2, 3, 4, 1, 0, 0]`: `genial` no está en el vocabulario (1) y los ceros son relleno. El vocabulario se construye **solo con train**.

### 3. Un baseline que muestra el problema

Generamos reseñas sintéticas donde un `no` invierte el sentido. Así sabemos exactamente qué debe capturar el modelo.

```python
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression

rng = np.random.default_rng(0)
buenas, malas = ["buena", "genial", "linda"], ["mala", "floja", "aburrida"]

def generar(n):
    X, y = [], []
    for _ in range(n):
        positiva = bool(rng.integers(2))
        negada = bool(rng.random() < 0.4)
        adjetivo = rng.choice(buenas if positiva != negada else malas)
        cosa = rng.choice(["peli", "serie", "historia"])
        X.append(f"la {cosa} {'no ' if negada else ''}es {adjetivo}")
        y.append(int(positiva))
    return X, np.array(y)

Xtr, ytr = generar(600)
Xte, yte = generar(300)

for n_max in (1, 2, 3):
    vec = CountVectorizer(ngram_range=(1, n_max))
    modelo = LogisticRegression(C=10, max_iter=1000).fit(vec.fit_transform(Xtr), ytr)
    print(f"n-gramas hasta {n_max}: accuracy {modelo.score(vec.transform(Xte), yte):.3f}")
```

La accuracy es 0.557 con palabras sueltas, 0.613 con bigramas y 1.000 con trigramas. El motivo: `no es buena` ocupa tres palabras. Los bigramas ven `no es` y `es buena`, pero un modelo lineal suma sus pesos y no puede expresar "esta combinación invierte el sentido"; el trigrama la ve como una sola señal.

![Accuracy del baseline con n-gramas de hasta 1, 2 y 3 palabras](img/ngramas.svg)

Es un problema de juguete. En reseñas reales, un TF-IDF con regresión logística suele ser un rival fuerte: medilo antes de entrenar redes.

### 4. Pooling y máscara

Un embedding produce una matriz `(largo, dim)`. Para clasificar hace falta un solo vector. El **promedio** es lo más simple, pero si cuenta el relleno, el resultado depende de cuánto relleno hubo.

```python
E = np.array([[0.0, 0.0],     # <pad>
              [1.0, 0.0],     # token 1
              [0.0, 1.0]])    # token 2

def promedio(ids, usar_mascara):
    ids = np.array(ids)
    vectores = E[ids]                      # lookup: una fila por token
    mascara = (ids != 0) if usar_mascara else np.ones(len(ids), bool)
    return vectores[mascara].mean(axis=0).round(3)

for ids in ([1, 2], [1, 2, 0, 0, 0, 0]):
    print(ids, "sin máscara:", promedio(ids, False), "con máscara:", promedio(ids, True))

print("orden:", promedio([1, 2], True), promedio([2, 1], True))
```

Sin máscara, al rellenar la misma frase el vector pasa de `[0.5, 0.5]` a uno tres veces más chico. La última línea muestra además que el promedio **ignora el orden**.

### 5. Las arquitecturas en Keras

Sin ejecutar:

```text
vec = keras.layers.TextVectorization(max_tokens=20_000, output_sequence_length=200)
vec.adapt(textos_train)

# promedio de embeddings (sin orden)
[Embedding(20_000, 128, mask_zero=True), GlobalAveragePooling1D(), Dense(1, "sigmoid")]
# convolución (patrones locales, como n-gramas)
[Embedding(20_000, 128), Conv1D(64, 5, activation="relu"), GlobalMaxPooling1D(), Dense(1, "sigmoid")]
# recurrente bidireccional (orden en ambos sentidos)
[Embedding(20_000, 128, mask_zero=True), Bidirectional(LSTM(64)), Dense(1, "sigmoid")]
```

No todas las capas aceptan o propagan la máscara; revisá la documentación de las que combines. Con modelos preentrenados (**clase 145**) el pipeline se acorta mucho.

Para elegir el largo fijo, mirá los percentiles de longitud de **tu** train y cuánto texto cortás.

**Cómo elegir entre ellas.** Cada una supone algo distinto sobre el texto. El promedio asume que alcanza con saber qué palabras aparecen. La convolución busca frases cortas en cualquier posición y se queda con la activación más fuerte. La recurrente lee en orden y puede relacionar una negación con un adjetivo que está varias palabras después. Empezá por la más simple y pasá a la siguiente solo si los errores muestran que le falta esa capacidad.

### 6. Diagnóstico y qué sigue

- **Accuracy cerca de 0.5 en binaria balanceada:** revisá que etiquetas y textos estén alineados.
- **Train alto, test bajo:** vocabulario grande para pocos datos; reducí o regularizá.
- **Falla con negaciones o ironía:** separá esos casos y medí sobre ellos.
- **Muchos `<unk>`:** el dominio o el idioma no coincide con el vocabulario.

La **clase 141** pasa de una etiqueta por texto a generar **otra secuencia**: traducción.

### Practicá antes de los ejercicios

1. ¿`no es mala, es buena` y `no es buena, es mala` tienen la misma bolsa de palabras?
2. ¿Cuántos parámetros tiene `Embedding(20_000, 128)`?
3. ¿Para qué sirve el índice de `<unk>`?
4. ¿Por qué no ajustar el vocabulario con train y test juntos?

**Respuestas**

1. Sí, y significan lo contrario.
2. `20 000 · 128 = 2 560 000`.
3. Para representar palabras fuera del vocabulario.
4. Porque filtra información del test en el entrenamiento.

### Ideas para llevarte

- Un clasificador lineal sobre n-gramas es el primer rival.
- El promedio de embeddings pierde el orden.
- El padding sin máscara contamina el resultado.
- Analizá los errores por tipo, no solo la accuracy.

## 📖 Definiciones y características

- **Embedding**: matriz `(vocab_size, embed_dim)`. La fila `i` es la representación aprendida del token `i`.
- **Pooling**: tras Embedding tenés `(batch, T, dim)`; pooling reduce a `(batch, dim)`. Mean, max, attention.
- **Masking**: ignorar posiciones con padding (`0` por convención).
- **Bidirectional**: corre LSTM forward + backward y concatena.

## 📂 Dataset / recursos

- `keras.datasets.imdb.load_data()` o `tfds.load('imdb_reviews')`.
- Librerías: `tensorflow`, `keras`.

## 🧪 Ejercicios

1. **Baseline ML clásico**: TfidfVectorizer + LogisticRegression. Accuracy de referencia (~0.88).
2. **Bag-of-embeddings**: `Embedding → GlobalAveragePooling1D → Dense(1, sigmoid)`. Reportar accuracy.
3. **Conv1D**: `Embedding → Conv1D(64, 5) → GlobalMaxPool1D → Dense(1, sigmoid)`.
4. **Bidirectional LSTM**: `Embedding → Bidirectional(LSTM(64)) → Dense(1, sigmoid)`.
5. **Pre-trained**: cargar GloVe 100d y inicializar la matriz de Embedding con ellos. Comparar accuracy contra inicialización random.

## 📝 Homework verificable

IMDB sentiment classifier con 3 arquitecturas:

1. Pipeline `TextVectorization(20_000, 200)`.
2. Tres modelos: Conv1D, Bidirectional LSTM, BagOfEmbeddings.
3. Reportar accuracy en test para cada uno.
4. Comparar contra TFIDF + LogReg.

**Criterio de aceptación**: al menos uno de los modelos DL debe ≥ 0.88. Bidirectional LSTM suele ganar pero por margen pequeño vs Conv1D.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `output_sequence_length` muy chico | Trunca reviews largos. **Fix**: 200-500 para reviews IMDB. |
| Olvido `mask_zero=True` en Embedding | LSTM/GRU aún ven el padding como token válido. **Fix**: `mask_zero=True`. |
| Sin pooling antes del Dense → shapes incompatibles | **Fix**: `GlobalAveragePooling1D()`. |
| GloVe sin escalado de dimensiones | Embeddings vienen pre-trained con norma específica. **Fix**: usar como están, no normalizar. |
| Reviews en otros idiomas con tokenizer entrenado en inglés | Mal performance. **Fix**: usar un tokenizer multilenguaje o pre-entrenar embeddings. |

## ❓ Preguntas frecuentes

**❓ ¿Sentimiento en 2026: TextVectorization o HF?**

Para producción serio: HuggingFace + `distilbert-base-uncased-finetuned-sst-2-english` (pocas líneas de código; está afinado en SST-2, así que medilo en tus datos). Esta clase es pedagógica.

**❓ ¿Embeddings pre-trained todavía importan?**

Para tokens "raw" no — todo modelo moderno tiene su propio embedding integrado. Para visualizar relaciones semánticas (analogías), sí.

**❓ ¿Cuántos tokens y cuánta longitud?**

En IMDB, `max_tokens=20_000` conserva las palabras más frecuentes y `output_sequence_length=200` es un punto de partida; revisá los percentiles de longitud para saber cuánto truncás.

**❓ ¿Bidirectional siempre mejor?**

Para clasificación (non-causal), sí. Para generación o real-time, NO (necesitarías ver el futuro).

**❓ ¿Sentimiento multi-clase (estrellas 1-5)?**

Cambiar última capa a `Dense(5, softmax)` + `sparse_categorical_crossentropy`. Para sentiment ordinal, considerar ordinal regression.

## 🔗 Referencias

- Géron, **cap. 16** — *Sentiment Analysis*.
- Maas et al. (2011), *Learning Word Vectors for Sentiment Analysis* — IMDB dataset.
- Pennington et al. (2014), *GloVe*, EMNLP.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-140-analisis-de-sentimiento-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-140-analisis-de-sentimiento-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 141 — Encoder-Decoder para traducción](../141-encoder-decoder-para-traduccion/README.md)
