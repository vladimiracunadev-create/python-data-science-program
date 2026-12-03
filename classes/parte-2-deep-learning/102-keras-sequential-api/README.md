# Clase 102 — Keras Sequential API

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 10** § *The Sequential API*. ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Dominar la **Sequential API** de Keras — la forma más simple y declarativa de construir un modelo cuando es una **pila lineal** de capas. Saber cuándo NO alcanza (cualquier topología con ramas, skip connections, multi-input/multi-output → Functional API, clase 103).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Construir un modelo con `keras.Sequential([...])` o `model.add(...)` incrementalmente.
- Inspeccionar la arquitectura con `model.summary()` (parámetros por capa, output shape, total).
- Calcular a mano el número de parámetros de una `Dense(n)` (= `input_dim * n + n` por el bias).
- Compilar (`compile`), entrenar (`fit`), evaluar (`evaluate`) y predecir (`predict`).
- Guardar y cargar con el formato moderno `.keras` (HDF5 legacy).

## 🗺️ Temas

- Dos formas equivalentes: lista en el constructor vs `.add()` incremental.
- `Input` layer explícito vs `input_shape` en la primera capa.
- `model.summary()`: leer parámetros por capa + total trainable / non-trainable.
- `compile(optimizer, loss, metrics)`.
- `fit(X, y, epochs, batch_size, validation_split, callbacks, verbose)`.
- `model.save('m.keras')` (formato nativo Keras 3+) y `keras.models.load_model('m.keras')`.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Capa densa | Conecta cada entrada con cada neurona. |
| Shape | Las dimensiones de un array; la primera es el lote. |
| Parámetro | Un peso o un sesgo que se ajusta. |
| Compilar | Declarar optimizador, pérdida y métricas. |
| Batch | Las filas usadas en una actualización. |

**Recorrido de la lección:** una pila de capas → shapes → conteo de parámetros → el mecanismo en NumPy → el código Keras → práctica.

### 1. El problema y la intuición

Escribir a mano cada matriz de la clase 100 no escala. `Sequential` es una **línea de montaje**: cada estación recibe lo que entrega la anterior y no hay desvíos. Vos declarás las estaciones; Keras crea los pesos, calcula gradientes y recorre los lotes.

### 2. Shapes y parámetros a mano

Una capa `Dense(n)` que recibe `m` valores guarda una matriz de `m × n` pesos y `n` sesgos. Para la red `4 → 3 → 2`:

| Capa | Shape de salida (lote de 5) | Parámetros |
|---|---|---|
| Entrada | `(5, 4)` | 0 |
| `Dense(3)` | `(5, 3)` | `4·3 + 3 = 15` |
| `Dense(2)` | `(5, 2)` | `3·2 + 2 = 8` |

En total, 23. El tamaño del lote cambia las shapes, pero **no** la cantidad de parámetros.

![Pila de capas 784, 128, 64 y 10 con la shape de salida y los parámetros de cada una](img/pila-capas.svg)

Con Fashion-MNIST, `784 → 128 → 64 → 10` suma `100480 + 8256 + 650 = 109386`. La primera capa concentra casi todo porque la entrada es grande.

**Qué pasa si falta la activación.** Dos capas densas seguidas sin función no lineal calculan `(X·W1 + b1)·W2 + b2`, que se puede reescribir como una sola capa. Más parámetros, la misma familia de funciones. Por eso las capas ocultas llevan `activation="relu"` y la salida lleva la que pida el problema (clase 101).

### 3. Qué hace `Sequential` por dentro

```python
import numpy as np

rng = np.random.default_rng(0)

def densa(m, n):
    return rng.normal(0, 1 / np.sqrt(m), (m, n)), np.zeros(n)   # pesos y sesgos

capas = [(*densa(4, 3), lambda z: np.maximum(z, 0)),
         (*densa(3, 2), lambda z: z)]

def predecir(X):
    for W, b, activacion in capas:      # salida de una, entrada de la otra
        X = activacion(X @ W + b)
    return X

X = rng.normal(size=(5, 4))
print(predecir(X).shape)                                   # (5, 2)
print(sum(W.size + b.size for W, b, _ in capas))           # 23
print(predecir(X[:1]).shape)                               # (1, 2)

def contar(tamanos):
    return sum(m * n + n for m, n in zip(tamanos, tamanos[1:]))

print(contar([784, 128, 64, 10]))
print(contar([784, 256, 128, 10]), contar([784, 1024, 10]))
```

La última línea compara las redes "medium" (235.146) y "wide" (814.090) de la homework.

### 4. El mismo modelo en Keras

Este bloque no se ejecuta acá, así que no mostramos salidas:

```text
import keras

model = keras.Sequential([
    keras.layers.Input((784,)),                 # sin esto, los pesos se crean tarde
    keras.layers.Dense(128, activation="relu"),
    keras.layers.Dense(64, activation="relu"),
    keras.layers.Dense(10, activation="softmax"),
])
model.summary()                                 # shapes y parámetros por capa
model.compile(optimizer="adam",
              loss="sparse_categorical_crossentropy",
              metrics=["accuracy"])
model.fit(X_train, y_train, batch_size=32, epochs=5, validation_split=0.2)
model.evaluate(X_test, y_test)
probas = model.predict(X_test[:1])              # X_test[:1], no X_test[0]
model.save("m.keras")
recargado = keras.models.load_model("m.keras")
```

Cómo leer el flujo:

1. `Input` fija la forma de **una** muestra, sin contar el lote.
2. Cada `Dense` deduce sus entradas de la capa anterior.
3. `evaluate` devuelve la pérdida y las métricas declaradas en `compile`.
4. `predict` devuelve una fila de probabilidades por muestra; la clase elegida es la de mayor valor (`argmax`).

`compile` no entrena: solo registra cómo se va a entrenar. `fit` es quien actualiza los pesos.

### 5. Lotes, épocas y actualizaciones

Con 48.000 filas de entrenamiento y `batch_size=32`, cada época hace `48000 / 32 = 1500` actualizaciones. Si la división no es exacta, el último lote es más chico.

![Actualizaciones por época según el tamaño de lote para 48.000 filas](img/lotes.svg)

```python
import math

for lote in (32, 128, 1024):
    print(lote, math.ceil(48000 / lote))
```

`validation_split=0.2` aparta el **último** 20 % del array, antes de mezclar. Si tus datos están ordenados por clase, esa validación no representa nada: mezclá antes o pasá `validation_data`.

### 6. Diagnóstico, límites y qué sigue

- **Error de shape:** compará `model.input_shape` con `X.shape[1:]`.
- **`summary()` no muestra parámetros:** falta `Input`, así que el modelo todavía no está construido.
- **Una sola muestra falla:** usá `X[:1]` para conservar la dimensión del lote.
- **Cuándo no alcanza Sequential:** varias entradas o salidas, ramas, atajos o capas compartidas.

Ese es el tema de la **clase 103**.

### Practicá antes de los ejercicios

1. ¿Cuántos parámetros tiene `Dense(10)` sobre una entrada de 20?
2. Si duplicás el batch size, ¿cambia la cantidad de parámetros?
3. ¿Qué shape tiene la salida de la red `4 → 3 → 2` para 100 filas?
4. ¿Por qué `compile` no necesita datos?

**Respuestas**

1. `20·10 + 10 = 210`.
2. No. Cambian las actualizaciones por época y la memoria usada.
3. `(100, 2)`.
4. Solo guarda la configuración del entrenamiento; los datos llegan con `fit`.

### Ideas para llevarte

- `Sequential` es una pila: una entrada, una salida, sin desvíos.
- Parámetros de una densa: `entradas·neuronas + neuronas`.
- La primera dimensión siempre es el lote.
- Declarar `Input` permite inspeccionar el modelo antes de entrenar.

## 📖 Definiciones y características

- **Sequential model**: stack lineal — la salida de una capa es la entrada de la siguiente. No permite branching, skip connections, ni múltiples inputs/outputs.
- **Parámetros trainable**: pesos + bias que el optimizador actualiza. `Dense(n_out)` aplicada a entrada `n_in`: `n_in * n_out + n_out` params.
- **Parámetros non-trainable**: capas como `BatchNormalization` tienen estadísticas (running mean/var) que no se actualizan por backprop sino por moving average.
- **`.keras` format**: ZIP con `config.json` + `metadata.json` + pesos. Reemplaza al `.h5` desde Keras 3.
- **`batch_size`**: cuántas muestras procesa antes de actualizar pesos. Default 32. Más grande = más estable pero menos updates por época.

## 📂 Dataset / recursos

- Reutilizar Fashion-MNIST de la clase anterior.
- Librerías: `tensorflow`, `keras` (≥ 3.0).

## 🧪 Ejercicios

1. **Dos sintaxis**: construir el mismo modelo dos veces — una con `Sequential([...])` y otra con `model = Sequential(); model.add(...)`. Verificar que `summary()` produce el mismo resultado.
2. **Conteo de parámetros**: para `Sequential([Dense(128, input_shape=(784,)), Dense(64), Dense(10)])`, calcular a mano los parámetros y verificar contra `model.summary()`.
3. **Guardado/carga**: entrenar 5 épocas, `model.save('m.keras')`, recargar con `load_model`, verificar que `predict` da idéntico.
4. **Predict en batch vs individual**: predecir 1 sola muestra (¿cómo cambia la shape?) vs predecir 100. Cuidado con la dimensión batch.
5. **Verbose**: probá `fit(..., verbose=0)`, `verbose=1` (barra), `verbose=2` (1 línea por época). Útil para notebooks vs scripts.

## 📝 Homework verificable

Entrenar tres arquitecturas distintas sobre Fashion-MNIST y comparar:

1. **Tiny**: `Dense(64) → Dense(10)`.
2. **Medium**: `Dense(256) → Dense(128) → Dense(10)`.
3. **Wide**: `Dense(1024) → Dense(10)`.

Reportar: # parámetros, accuracy en test, tiempo de entrenamiento.

**Criterio de aceptación**: justificá cuál da el mejor balance entre accuracy y tiempo; el wide tiene más parámetros que el medium pero NO necesariamente mejor accuracy (más parámetros no garantizan mejor resultado).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `ValueError: Input shape mismatch` al cargar | El modelo guardado tiene un input shape distinto al que estás pasando. **Fix**: ver `model.input_shape` y ajustar. |
| `model.summary()` muestra `?` en output shape | No definiste el input shape de la primera capa. **Fix**: `Input(shape=(784,))` como primera capa o `input_shape=` en la primera Dense. |
| Olvido `compile()` y `fit()` falla | Sin `compile`, no hay optimizer/loss. **Fix**: `model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', ...)`. |
| Modelo guardado en `.h5` y se quiere cargar en Keras 3 sin compatibility flag | `.h5` está deprecado. **Fix**: `model.save('m.keras')` (formato nativo). Si es necesario `.h5`: `model.save('m.h5')` aún funciona pero con warning. |
| `model.add()` después de `compile()` y `fit()` ya corrió | El modelo compilado y entrenado ya no coincide con la arquitectura nueva. **Fix**: definir la arquitectura completa antes, o volver a compilar y entrenar. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo Sequential no alcanza?**

Cuando hay branching (skip connections de ResNet), multiple inputs (modelos de fusión), multiple outputs (multi-task), o capas compartidas. Para todo eso → Functional API (clase 103).

**❓ ¿Es más lento Sequential que Functional?**

No, son la misma cosa por dentro. La diferencia es solo sintáctica.

**❓ ¿Por qué `Input` separado y no `input_shape=`?**

Equivalentes funcionalmente. `Input(shape=(...))` es más explícito y es lo único que funciona en Functional API; mantenerlo es buena costumbre.

**❓ ¿`batch_size=32` siempre?**

Depende. Imágenes: 32–128. Texto/NLP: a menudo 8–16 por memoria. Tabular grande: 256–1024. Probá; el batch_size afecta no solo velocidad sino también la generalización (se ha observado que los batches grandes tienden a mínimos más "afilados", que pueden generalizar peor).

**❓ ¿`validation_split=0.2` o `validation_data=(X_val, y_val)`?**

`validation_split=0.2` toma el último 20 % del array; útil si los datos están bien mezclados. `validation_data=(...)` es explícito y obligatorio si los datos están ordenados.

## 🔗 Referencias

- Géron, **cap. 10** — *The Sequential API*.
- [Keras — The Sequential model](https://keras.io/guides/sequential_model/).
- [Keras 3 release notes](https://keras.io/keras_3/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-102-keras-sequential-api-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-102-keras-sequential-api-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 103 — Keras Functional API y Subclassing](../103-keras-functional-api-y-subclassing/README.md)
