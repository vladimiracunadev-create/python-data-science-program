# Clase 100 — Perceptrón, MLP y backpropagation

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 10** § *From Biological to Artificial Neurons*. ⏱️ Duración estimada: **80 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Que el alumno entienda la unidad fundamental del Deep Learning: la **neurona artificial** (perceptrón de Rosenblatt 1957), por qué un solo perceptrón **no puede aprender XOR**, cómo el **MLP** (Multi-Layer Perceptron) lo resuelve apilando capas con activaciones no lineales, y cómo **backpropagation** (regla de la cadena) permite calcular gradientes en cualquier grafo computacional — el algoritmo que destrabó el Deep Learning moderno.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Implementar a mano un perceptrón (`y = step(w·x + b)`) y mostrar por qué no separa XOR.
- Construir un MLP con `keras.Sequential([Dense(...), Dense(...)])` y entrenarlo sobre un dataset simple.
- Explicar **forward pass** (compute layer by layer) y **backward pass** (propagar gradientes con la regla de la cadena).
- Calcular a mano los gradientes para un MLP de 2 capas con una sola muestra.
- Reconocer que la **diferenciación automática** (autograd) hace innecesario derivar a mano para modelos arbitrarios.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Perceptrón clásico (Rosenblatt 1957) | La unidad atómica; ver sus límites motiva las capas. |
| 2 | El problema XOR | Por qué necesitamos no linealidad y profundidad. |
| 3 | MLP: input → hidden → output | La arquitectura mínima útil. |
| 4 | Activación no lineal | Sin activación, N capas = 1 capa lineal. |
| 5 | Backpropagation (Rumelhart, Hinton & Williams 1986) | La regla de la cadena aplicada a un grafo. |
| 6 | Autograd / autodiff | Lo que hace que TF/PyTorch/JAX te liberen de derivar. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Neurona | Suma ponderada de las entradas, más un sesgo, pasada por una función. |
| Peso (`w`) y sesgo (`b`) | Los números que la red aprende. |
| Activación | La función que se aplica a la suma. |
| Capa oculta | Capa entre las entradas y la salida. |
| Gradiente | Cuánto cambia el error si movés un poco cada peso. |

**Recorrido de la lección:** una neurona → por qué falla con XOR → dos capas → forward → backward → verificación → práctica.

### 1. El problema y la intuición

XOR responde 1 cuando las dos entradas son distintas. Son cuatro puntos, y no existe ninguna recta que deje los dos de clase 1 de un lado y los dos de clase 0 del otro. Una sola neurona de umbral solo sabe trazar **una** recta.

Pensalo como un club con dos porteros: uno pregunta "¿hay al menos una entrada encendida?" y otro "¿están las dos encendidas?". La respuesta final es "el primero dijo sí y el segundo dijo no". Cada portero es una neurona oculta; quien combina las respuestas es la neurona de salida.

![Los cuatro puntos de XOR en el plano de entrada y en el plano de las dos neuronas ocultas](img/xor-capa-oculta.svg)

### 2. XOR resuelto a mano

Usamos la función escalón (`1` si la suma es positiva, `0` si no):

- `h1 = escalón(x1 + x2 − 0.5)` (al menos una)
- `h2 = escalón(x1 + x2 − 1.5)` (las dos)
- `y = escalón(h1 − h2 − 0.5)`

| `x1, x2` | `h1` | `h2` | `y` |
|---|---|---|---|
| 0, 0 | 0 | 0 | 0 |
| 0, 1 | 1 | 0 | 1 |
| 1, 0 | 1 | 0 | 1 |
| 1, 1 | 1 | 1 | 0 |

La capa oculta **cambió las coordenadas**: en el plano `(h1, h2)` los puntos sí se separan con una recta.

```python
import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
t = np.array([0, 1, 1, 0], dtype=float)
escalon = lambda z: (z > 0).astype(float)

h = escalon(X @ np.ones((2, 2)) + np.array([-0.5, -1.5]))
print(escalon(h @ np.array([1.0, -1.0]) - 0.5))      # [0. 1. 1. 0.]

# Una sola neurona con la regla del perceptrón
w, b = np.zeros(2), 0.0
for epoca in range(100):
    for xi, ti in zip(X, t):
        err = ti - escalon(xi @ w + b)
        w, b = w + err * xi, b + err
print((escalon(X @ w + b) == t).mean())              # nunca llega a 1
```

### 3. Backpropagation con una sola muestra

El escalón tiene derivada cero en casi todos lados, así que no sirve para aprender por gradiente. Lo cambiamos por la sigmoide `σ(z) = 1/(1 + e^(−z))`, cuya derivada es `σ(z)·(1 − σ(z))`.

Red mínima: una entrada, una neurona oculta, una salida. Valores: `x = 1`, objetivo `t = 1`, `w1 = 0.5`, `w2 = 0.5`, sin sesgos, pérdida `L = (y − t)²/2`.

**Forward** (de la entrada a la salida):

1. `h = σ(0.5·1) = 0.6225`
2. `y = σ(0.5·0.6225) = 0.5772`
3. `L = (0.5772 − 1)²/2 = 0.0894`

**Backward** (de la salida a la entrada, multiplicando derivadas locales):

1. `δ_salida = (y − t)·y·(1 − y) = −0.1032`
2. `∂L/∂w2 = δ_salida·h = −0.0642`
3. `δ_oculta = δ_salida·w2·h·(1 − h) = −0.0121`
4. `∂L/∂w1 = δ_oculta·x = −0.0121`

![Grafo de la red mínima con los valores del forward y los gradientes del backward](img/forward-backward.svg)

Los dos gradientes son negativos: subir cualquiera de los pesos baja la pérdida. El de `w1` es más chico porque su señal atraviesa más derivadas, un anticipo de la clase 107.

La clave de backprop es **reutilizar**: `δ_salida` se calcula una vez y sirve para todos los pesos anteriores.

```python
import numpy as np

sig = lambda z: 1 / (1 + np.exp(-z))

def perdida(w1, w2, x=1.0, t=1.0):
    return (sig(w2 * sig(w1 * x)) - t) ** 2 / 2

h = sig(0.5)
y = sig(0.5 * h)
d_sal = (y - 1) * y * (1 - y)
g2 = d_sal * h
g1 = d_sal * 0.5 * h * (1 - h)
print(np.round([h, y, perdida(0.5, 0.5)], 4))
print(np.round([d_sal, g2, g1], 4))

# Verificación numérica: mover un peso y medir
e = 1e-5
n1 = (perdida(0.5 + e, 0.5) - perdida(0.5 - e, 0.5)) / (2 * e)
n2 = (perdida(0.5, 0.5 + e) - perdida(0.5, 0.5 - e)) / (2 * e)
print(np.allclose([g1, g2], [n1, n2]))
```

### 4. La red completa aprendiendo XOR

Lo mismo, en matrices. Con salida sigmoide y entropía cruzada, el delta de salida se simplifica a `p − t`.

```python
import numpy as np

rng = np.random.default_rng(42)
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
t = np.array([[0], [1], [1], [0]], dtype=float)
sig = lambda z: 1 / (1 + np.exp(-z))

W1, b1 = rng.normal(0, 1, (2, 4)), np.zeros(4)
W2, b2 = rng.normal(0, 1, (4, 1)), np.zeros(1)

for paso in range(2000):
    H = np.tanh(X @ W1 + b1)                  # forward
    p = sig(H @ W2 + b2)
    d2 = (p - t) / len(X)                     # backward
    d1 = d2 @ W2.T * (1 - H ** 2)             # usa W2 antes de actualizarlo
    W2 -= 0.5 * H.T @ d2
    b2 -= 0.5 * d2.sum(0)
    W1 -= 0.5 * X.T @ d1
    b1 -= 0.5 * d1.sum(0)

print(p.round(2).ravel())                     # cerca de 0, 1, 1, 0
```

Cambiá la semilla `42` por `0` y vas a ver el otro desenlace posible: dos de las cuatro predicciones se quedan cerca de `0.5`. El gradiente solo mira la pendiente local, así que el punto de partida importa.

Con una biblioteca, el backward lo calcula la diferenciación automática (no se ejecuta acá):

```text
model = keras.Sequential([
    keras.layers.Input((2,)),
    keras.layers.Dense(4, activation="tanh"),
    keras.layers.Dense(1, activation="sigmoid"),
])
model.compile(optimizer=keras.optimizers.Adam(0.05), loss="binary_crossentropy")
model.fit(X, t, epochs=500, verbose=0)
```

### 5. Diagnóstico, límites y qué sigue

- **La pérdida no baja:** revisá que haya activación no lineal y probá otro learning rate u otra semilla.
- **Las neuronas de una capa quedan iguales:** si las inicializás idénticas, reciben el mismo gradiente y nunca se diferencian. Por eso se inicializa al azar.
- **Escribís tu propio backward:** comparalo con diferencias finitas, como arriba.
- **Cuándo no usar un MLP:** con pocos datos tabulares, un modelo lineal o un ensemble de árboles suele ser un punto de partida más simple. Compará siempre contra uno.

En la **clase 101** vas a elegir la activación de salida y la pérdida según el problema.

### Practicá antes de los ejercicios

1. En la tabla de XOR, ¿qué pasa si quitás `h2`?
2. Si `y = t`, ¿cuánto valen los gradientes del ejemplo?
3. ¿Por qué no se puede entrenar con la función escalón y gradiente?
4. ¿Cuántos parámetros tiene la red 2 → 4 → 1?

**Respuestas**

1. Queda un OR: el punto `(1, 1)` sale 1 en lugar de 0.
2. Cero, porque el factor `(y − t)` anula el delta de salida y todo lo que depende de él.
3. Su derivada es cero (salvo en el salto, donde no existe): no indica hacia dónde mover los pesos.
4. `(2·4 + 4) + (4·1 + 1) = 17`.

### Ideas para llevarte

- Una neurona de umbral traza una sola frontera lineal.
- La capa oculta transforma las coordenadas hasta que el problema se vuelve separable.
- Sin activación no lineal, muchas capas equivalen a una.
- Backprop es la regla de la cadena aplicada de atrás hacia adelante, reutilizando resultados.

## 📖 Definiciones y características

- **Perceptrón**: `y = step(Σ wᵢ·xᵢ + b)`. Regla de aprendizaje: `wᵢ ← wᵢ + η·(y_true - y_pred)·xᵢ`. Converge si los datos son **linealmente separables**.
- **MLP (Multi-Layer Perceptron)**: red feedforward fully-connected con ≥ 1 capa oculta y activaciones no lineales (sigmoid, tanh, ReLU).
- **Forward pass**: `a⁽ˡ⁾ = σ(W⁽ˡ⁾ · a⁽ˡ⁻¹⁾ + b⁽ˡ⁾)`. Se compute layer-by-layer hasta la salida.
- **Loss function**: `L(y_pred, y_true)` — MSE para regresión, cross-entropy para clasificación.
- **Backward pass**: aplica la regla de la cadena para calcular `∂L/∂W⁽ˡ⁾` propagando el gradiente de la salida hacia la entrada.
- **Autograd**: TF (GradientTape), PyTorch (`backward()`), JAX (`grad`) — construyen el grafo y aplican backprop automáticamente.
- **Universal Approximation Theorem** (Cybenko 1989, Hornik 1991): un MLP con una sola capa oculta y "suficientes" neuronas puede aproximar cualquier función continua. En la práctica, **profundo** es más eficiente que **ancho**.

## 📂 Dataset / recursos

- `sklearn.datasets.make_moons(n_samples=500, noise=0.2)` — clásico para mostrar no linealidad.
- XOR como dataset de 4 puntos (ejercicio motivacional).
- Librerías: `tensorflow`, `keras` (incluido), `numpy`, `matplotlib`.

## 🧪 Ejercicios

1. **Perceptrón a mano**: implementá un perceptrón en numpy y entrenalo en AND/OR (separables). Después probá con XOR; mostrá que no converge.
2. **MLP con Keras**: `model = keras.Sequential([Dense(8, activation='relu', input_shape=(2,)), Dense(1, activation='sigmoid')])`. Entrenalo sobre XOR; debería llegar a accuracy 1.0.
3. **Visualización decision boundary**: con `make_moons`, entrená un MLP `[16, 8]` y graficá la frontera con un meshgrid.
4. **Backprop a mano**: para un MLP con 1 input, 1 hidden (2 neuronas), 1 output, con MSE, calculá `∂L/∂w` para una muestra y comparalo con `tf.GradientTape`.
5. **¿Y sin activación no lineal?**: cambiá las activaciones a `linear` en el MLP de XOR y mostrá que ya no puede aprenderlo.

## 📝 Homework verificable

Notebook que:

1. Carga `make_moons(noise=0.2, random_state=42)`.
2. Entrena 2 modelos: regresión logística (Parte 1) vs MLP `[16, 8]` con ReLU.
3. Reporta accuracy en test para ambos.
4. Grafica las dos decision boundaries lado a lado.
5. Explica en 3 líneas por qué el MLP captura la curvatura y la regresión logística no.

**Criterio de aceptación**: el MLP debe lograr ≥ 0.95 accuracy y la frontera debe ser claramente curva; la regresión logística queda en ≈ 0.85 con frontera recta.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| MLP no aprende XOR aunque la arquitectura "parece bien" | Probablemente sin activación no lineal, o LR demasiado alto/bajo. **Fix**: `activation='relu'` o `'tanh'` en la capa oculta, `Adam(learning_rate=0.01)`. |
| Loss `nan` desde la primera época | Inicialización mala + activación + LR. **Fix**: Keras usa Glorot por default — verificar que no estés sobreescribiendo a `RandomNormal(stddev=10)`; bajar LR. |
| Modelo sigmoid de salida con `loss='mse'` | Lento y mal calibrado. **Fix**: `loss='binary_crossentropy'` para clasificación binaria. |
| `input_shape` mal especificado: `(2,)` vs `2` | Tiene que ser tupla. **Fix**: `Dense(8, input_shape=(2,))` o usar `Input((2,))` explícito. |
| Modelo memoriza train y mal en test con XOR | XOR son 4 puntos — no hay nada para generalizar. **Fix**: este es el único caso donde "overfit perfecto" es lo esperado. |

## ❓ Preguntas frecuentes

**❓ ¿Una sola neurona equivale a regresión logística?**

Sí, exactamente: `sigmoid(w·x + b)` con cross-entropy = logistic regression. Por eso un MLP "es regresión logística apilada con no linealidades en medio".

**❓ ¿Por qué no se podía entrenar redes profundas hasta los 2000s?**

Por tres problemas: vanishing gradients (sigmoid satura), datasets chicos, hardware limitado. Lo resolvieron ReLU (2010), GPUs y ImageNet (2012). Lo verás en la clase 107.

**❓ ¿Cuántas capas y neuronas pongo?**

Empezá chico: 1-2 capas ocultas, 16-128 neuronas. Si underfittea, ensanchá o profundizá. Si overfittea, achicá o regularizá. La arquitectura se busca empíricamente con Keras Tuner (Clase 105) u Optuna.

**❓ ¿Qué es el "Universal Approximation Theorem" en la práctica?**

Que **existe** un MLP que aproxima tu función. **No dice nada** sobre cuán difícil es encontrarlo (el problema de optimización). Por eso "1 capa muy ancha" en teoría alcanza, pero "10 capas más angostas" en práctica converge mucho mejor.

**❓ ¿Forward + backward = una época?**

No. Una **iteración** (= un batch) es 1 forward + 1 backward + 1 update. Una **época** es haber visto todo el dataset una vez (= `n_samples / batch_size` iteraciones).

## 🔗 Referencias

- Géron, **cap. 10** — *Introduction to Artificial Neural Networks with Keras*.
- Rumelhart, Hinton & Williams (1986), *Learning representations by back-propagating errors*, Nature — paper original de backprop.
- Goodfellow, Bengio & Courville (2016), *Deep Learning*, cap. 6 (online: <https://www.deeplearningbook.org/>).
- 3Blue1Brown — serie "But what is a neural network?" (4 videos, intuición visual de backprop).
- [Keras docs — Sequential model](https://keras.io/guides/sequential_model/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-100-perceptron-mlp-y-backpropagation-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-100-perceptron-mlp-y-backpropagation-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 101 — Regresión y clasificación con MLP](../101-regresion-y-clasificacion-con-mlp/README.md)
