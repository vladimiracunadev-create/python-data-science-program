# Clase 137 — LSTM, GRU

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 15** § *Tackling Short-Term Memory Problems*. ⏱️ Duración estimada: **70 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Entender **LSTM** (Hochreiter & Schmidhuber 1997) y **GRU** (Cho et al. 2014) — celdas recurrentes con **gates** que mitigan el vanishing gradient de SimpleRNN: en LSTM la información puede fluir con poca atenuación por la **cell state**, y los gates aprenden qué olvidar, recordar y emitir.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Explicar los 3 gates de LSTM: **forget**, **input**, **output**, y la **cell state** que viaja "horizontal".
- Diferenciar LSTM (3 gates + 2 estados) de GRU (2 gates + 1 estado, más simple, casi igual de bueno).
- Usar `keras.layers.LSTM` y `keras.layers.GRU` con `return_sequences`, `return_state`, `recurrent_dropout`.
- Aplicar Bidirectional cuando la tarea lo permite.
- Reconocer que con `T > 100`, incluso LSTM lucha — preferir Transformers.

## 🗺️ Temas

- Cell state `c_t` (memoria larga) vs hidden state `h_t` (memoria corta).
- Forget gate: cuánto borrar de `c_{t-1}`.
- Input gate: cuánto agregar nuevo a `c_t`.
- Output gate: cuánto exponer en `h_t`.
- GRU: combina forget e input en una sola "update gate".
- Bidirectional + stacked LSTMs como receta clásica pre-Transformers.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Cell state (`c_t`) | La memoria que se transporta de paso en paso. |
| Hidden state (`h_t`) | Lo que la celda muestra hacia afuera en cada paso. |
| Gate (compuerta) | Número entre 0 y 1 que decide cuánto dejar pasar. |
| Sigmoid (`σ`) | Función que convierte cualquier número en uno entre 0 y 1. |

**Recorrido de la lección:** el problema → la analogía → las compuertas a mano → cuánto dura la memoria → compuertas en NumPy → GRU y parámetros → diagnóstico.

### 1. El problema y la intuición

La RNN de la clase 135 **reescribe toda** su memoria en cada paso y por eso lo antiguo se diluye. Pensá en una libreta en lugar de una tarjeta que se rehace: podés tachar algo, anotar algo nuevo y decidir qué leer en voz alta. Esas tres decisiones son las compuertas **forget**, **input** y **output**.

![Esquema de una celda LSTM con la línea de memoria y sus tres compuertas](img/celda-lstm.svg)

### 2. El mecanismo, con números

En cada paso, a partir de `h_{t-1}` y `x_t` se calculan `f`, `i`, `o` (con sigmoid) y un candidato `g` (con tanh):

- `c_t = f · c_{t-1} + i · g`
- `h_t = o · tanh(c_t)`

Supongamos `c_{t-1} = 2`, `f = 0.9`, `i = 0.2`, `g = 1` y `o = 0.5`. Entonces `c_t = 0.9·2 + 0.2·1 = 2.0` y `h_t = 0.5·tanh(2.0) ≈ 0.48`.

La clave está en la **suma**. A lo largo de la línea de memoria, la derivada de `c_t` respecto de `c_{t-1}` incluye el factor `f` sin pasar por una matriz de pesos ni por una tanh. Si la red aprende `f ≈ 1`, la información casi no se atenúa.

### 3. Cuánto dura una memoria

Si `f` fuera constante y no entrara nada nuevo, después de 100 pasos quedaría `f¹⁰⁰`.

```python
import numpy as np

for f in (0.5, 0.9, 0.99, 1.0):
    print(f"f={f:<5} queda tras 100 pasos: {f**100:.2e}")

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

for sesgo in (0, 1, 2, 5):
    print("sesgo", sesgo, "-> f =", round(float(sigmoid(sesgo)), 3))
```

![Fracción de memoria que sobrevive según el valor de la forget gate](img/memoria-gate.svg)

LSTM **mitiga** el vanishing, no lo elimina: con `f = 0.9`, tras 100 pasos queda cerca de `2.7e-05`. Un sesgo positivo en la forget gate hace que al comienzo la celda tienda a recordar; en Keras, `unit_forget_bias=True` viene activado.

### 4. Las compuertas en NumPy

Aislamos la línea de memoria para guardar un valor que llega en el primer paso. No se entrena nada: fijamos los sesgos para ver qué hace cada compuerta.

```python
def celda(c, escribir, valor, sesgo_olvido):
    f = sigmoid(sesgo_olvido)                   # cuánto conservo
    i = sigmoid(10 if escribir else -10)        # ¿anoto?
    g = np.tanh(valor)                          # qué anoto
    return f * c + i * g

for sesgo in (0, 3, 8):
    c = 0.0
    for t in range(50):
        entrada = 2.0 if t == 0 else -2.0       # después llega "ruido"
        c = celda(c, escribir=(t == 0), valor=entrada, sesgo_olvido=sesgo)
    print(f"sesgo de olvido {sesgo}: memoria final = {c:.3f}")
```

Con la compuerta de entrada casi cerrada después del primer paso, el ruido apenas entra. Lo que más decide la memoria final es cuánto conserva la forget gate. En una LSTM real, `f` e `i` **dependen de los datos** y se aprenden.

### 5. GRU y cantidad de parámetros

GRU usa un solo estado y dos compuertas: **update** (mezcla la memoria anterior con la candidata) y **reset** (cuánto del pasado usar para armar la candidata). LSTM tiene cuatro bloques de pesos y GRU tres.

```python
def parametros(units, features):
    bloque = units * (units + features) + units
    return {"SimpleRNN": bloque,
            "GRU": 3 * (bloque + units),     # Keras con reset_after=True
            "LSTM": 4 * bloque}

p = parametros(units=64, features=128)
print(p)
print("GRU / LSTM =", round(p["GRU"] / p["LSTM"], 2))
```

Con 64 unidades y 128 features: 12352, 37248 y 49408 parámetros. GRU tiene cerca de un 25 % menos que LSTM. Cuál rinde más depende de la tarea: medilo con varias semillas.

Uso en Keras, sin ejecutar:

```text
model = keras.Sequential([
    keras.layers.Embedding(20_000, 128, mask_zero=True),
    keras.layers.Bidirectional(keras.layers.LSTM(64)),
    keras.layers.Dense(1, activation="sigmoid"),
])
```

`Bidirectional` lee en ambos sentidos. Sirve para clasificar una reseña completa, pero no para predecir en cada paso lo que viene, porque las posiciones intermedias verían datos posteriores.

### 6. Diagnóstico, cuándo usarlas y qué sigue

- **No supera a la RNN simple:** quizá la tarea no necesita memoria larga.
- **Muy lenta en GPU:** `recurrent_dropout > 0` o `unroll=True` impiden usar la implementación cuDNN.
- **Sobreajuste:** menos unidades, dropout o menos capas apiladas.
- **Usalas** con secuencias moderadas, datos limitados o inferencia paso a paso. Para lenguaje con muchos datos, los Transformers (**clase 143**) son la opción habitual.

La **clase 138** muestra otra vía para las secuencias: convoluciones causales dilatadas.

### Practicá antes de los ejercicios

1. Con `f = 1` e `i = 0`, ¿qué pasa con `c_t`?
2. ¿Por qué las compuertas usan sigmoid y no ReLU?
3. ¿Cuántos estados devuelve una LSTM con `return_state=True`, además de la salida?
4. ¿Usarías `Bidirectional` para predecir en cada paso el precio del día siguiente?

**Respuestas**

1. Se copia sin cambios: `c_t = c_{t-1}`.
2. Porque deben actuar como proporciones entre 0 y 1.
3. Dos: `h` y `c`. GRU devuelve uno.
4. No: las posiciones intermedias verían datos posteriores.

### Ideas para llevarte

- LSTM separa memoria (`c`) de salida (`h`).
- Las compuertas son decisiones aprendidas entre 0 y 1.
- La actualización aditiva ayuda al gradiente, sin garantizar memoria infinita.
- GRU es más liviana; la comparación se resuelve midiendo.

## 📖 Definiciones y características

- **LSTM cell**: 3 gates con sigmoid (0-1) que controlan flujo, + tanh para candidatos.
- **GRU cell**: update + reset gate. Menos parámetros que LSTM.
- **`recurrent_dropout`**: dropout aplicado a las conexiones recurrentes (entre timesteps).
- **CuDNN kernel**: LSTM/GRU tienen implementación cuDNN ultra rápida si cumplís restricciones (default activation tanh, recurrent activation sigmoid, no `recurrent_dropout`).
- **Stacked LSTM**: apilar varios → mejor capacidad pero más caro.

## 📂 Dataset / recursos

- IMDB para sentimiento.
- Serie temporal del ejercicio anterior.
- Librerías: `tensorflow`, `keras`.

## 🧪 Ejercicios

1. **LSTM vs SimpleRNN**: en una serie de 100 pasos con dependencia long-range, comparar accuracy.
2. **GRU vs LSTM**: misma tarea, comparar. GRU ~ 25 % menos params; accuracy casi igual.
3. **Stacked**: 2-3 capas LSTM apiladas con `return_sequences=True` en las primeras.
4. **Bidirectional**: para sentimiento IMDB, comparar `LSTM` vs `Bidirectional(LSTM)`.
5. **cuDNN check**: medir velocidad LSTM vanilla vs con `recurrent_dropout` (desactiva cuDNN).

## 📝 Homework verificable

Clasificación de sentimiento sobre IMDB con LSTM:

1. Tokenizar con `TextVectorization(max_tokens=20_000, output_sequence_length=200)`.
2. `Embedding(20_000, 128) → Bidirectional(LSTM(64)) → Dense(64) → Dense(1, sigmoid)`.
3. Entrenar 5 épocas.
4. Reportar accuracy y comparar contra una baseline `Dense` sin RNN.

**Criterio de aceptación**: accuracy ≥ 0.85; el modelo recurrente claramente supera al baseline Dense.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| LSTM lento en GPU | Tal vez `recurrent_dropout > 0` o `unroll=True` desactivan cuDNN. **Fix**: usar config default. |
| Padding/masking ignorado | `mask_zero=True` en Embedding + `LSTM` que respeta mask. Verificar. |
| Bidirectional rompe en task causal (forecasting) | Bidirectional ve el futuro. **Fix**: solo Forward para tareas causales. |
| Stacked LSTM overfittea | Demasiado expresivo. **Fix**: dropout entre capas, menos units. |
| GRU vs LSTM comparados sin suficientes seeds | Diferencia chica puede ser ruido. **Fix**: ≥ 3 seeds. |

## ❓ Preguntas frecuentes

**❓ ¿LSTM o GRU?**

Empezá con LSTM (más conocido). GRU si necesitás eficiencia. La diferencia de accuracy suele ser chica, pero depende de la tarea.

**❓ ¿LSTM aún se usa en 2026?**

Sí, para forecasting de series temporales chicas, sistemas embedded, NER simple. Para NLP serio → Transformers.

**❓ ¿Cuántas capas?**

1-3. Más de 3 raramente justifica el costo. Para tareas serias, mejor un Transformer.

**❓ ¿`recurrent_dropout` vs `dropout`?**

`dropout` se aplica a inputs (entre capas); `recurrent_dropout` entre timesteps (intra-secuencia). El segundo desactiva cuDNN.

**❓ ¿Cómo manejo secuencias de longitud variable?**

`Embedding(..., mask_zero=True)` + padding con 0s. LSTM/GRU respetan la máscara automáticamente.

## 🔗 Referencias

- Géron, **cap. 15** — *Tackling Short-Term Memory Problems*.
- Hochreiter & Schmidhuber (1997), *Long Short-Term Memory*, Neural Computation.
- Cho et al. (2014), *Learning Phrase Representations using RNN Encoder–Decoder (GRU)*, EMNLP.
- Chung et al. (2014), *Empirical Evaluation of Gated Recurrent Neural Networks*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-137-lstm-gru-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-137-lstm-gru-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 138 — 1D CNNs y WaveNet](../138-1d-cnns-y-wavenet/README.md)
