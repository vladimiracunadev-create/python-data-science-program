# Clase 101 — Regresión y clasificación con MLP

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 10** § *Building an Image Classifier* y § *Building a Regression MLP*. ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Saber construir y entrenar un MLP para los **tres tipos de problemas tabulares** estándar — **regresión**, **clasificación binaria** y **clasificación multiclase** — eligiendo correctamente la **activación de salida** y la **loss** para cada caso. Hacer un train/val/test split adecuado y leer las curvas de entrenamiento.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Mapear problema → activación de salida → loss: regresión → `linear` + MSE; binario → `sigmoid` + `binary_crossentropy`; multiclase → `softmax` + `sparse_categorical_crossentropy`.
- Hacer split `train / validation / test` con `train_test_split` y pasar `validation_data` a `model.fit`.
- Leer `history.history['loss']` y `['val_loss']`, identificar overfitting (val sube mientras train baja).
- Aplicar `EarlyStopping` y `ModelCheckpoint` callbacks como protección estándar.
- Diferenciar `sparse_categorical_crossentropy` (labels enteros) de `categorical_crossentropy` (labels one-hot).

## 🗺️ Temas

- Mapeo problema → arquitectura de salida + loss.
- Activación de salida: `linear`, `sigmoid`, `softmax`.
- Train/val/test split — por qué hace falta los tres (val para selección, test para reporte final).
- Curvas de aprendizaje: lectura visual (subfitting / overfitting).
- Callbacks: `EarlyStopping(patience=5, restore_best_weights=True)`, `ModelCheckpoint`.
- Normalización de inputs con `Normalization()` layer o `StandardScaler`.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Logit | La salida de la última capa antes de la activación. |
| Activación de salida | Convierte el logit al formato de la respuesta. |
| Pérdida | El número que el entrenamiento intenta bajar. |
| Métrica | El número que leés vos (accuracy, MAE); no guía el gradiente. |
| Validación | Datos que no entrenan y sirven para decidir. |

**Recorrido de la lección:** tres tipos de respuesta → sus pérdidas con números → entrenar un MLP → curvas → práctica.

### 1. El problema y la intuición

El cuerpo de un MLP puede ser igual para predecir un precio, detectar fraude o reconocer prendas. Lo que cambia es la **boquilla** del final, como en una manguera: la misma agua sale como chorro, lluvia o niebla.

| Problema | Neuronas de salida | Activación | Pérdida |
|---|---|---|---|
| Regresión de un valor | 1 | ninguna (`linear`) | MSE o MAE |
| Binario | 1 | `sigmoid` | `binary_crossentropy` |
| Multiclase (una sola clase correcta) | K | `softmax` | `sparse_categorical_crossentropy` |
| Multietiqueta (varias a la vez) | K | `sigmoid` en cada una | `binary_crossentropy` |

### 2. Las cuentas, a mano

**Binario.** Logit `z = 2`: `p = σ(2) = 0.881`. Si la clase real es 1, la pérdida es `−ln(0.881) = 0.127`. Si era 0, es `−ln(1 − 0.881) = 2.127`.

**Multiclase.** Logits `[2, 1, 0]`: se exponencia cada uno (`7.39, 2.72, 1.00`) y se divide por la suma (`11.11`). Quedan probabilidades `[0.665, 0.245, 0.090]`. Si la clase correcta es la primera, la pérdida es `−ln(0.665) = 0.408`.

![Logits convertidos en probabilidades por softmax y pérdida según la clase correcta](img/softmax.svg)

**Regresión.** Errores `[1, −1, 10]`: MAE es `4`, MSE es `34`. El error de 10 aporta 100 de los 102 puntos de la suma de cuadrados: por eso MSE es sensible a valores atípicos.

```python
import numpy as np

p = 1 / (1 + np.exp(-2.0))
print(round(float(p), 3), np.round([-np.log(p), -np.log(1 - p)], 3))

def softmax(z):
    e = np.exp(z - z.max())          # restar el máximo evita desbordes
    return e / e.sum()

P = softmax(np.array([2.0, 1.0, 0.0]))
print(P.round(3), round(float(-np.log(P[0])), 3))

errores = np.array([1.0, -1.0, 10.0])
print(np.abs(errores).mean(), (errores ** 2).mean())
```

**Sparse o no.** `sparse_categorical_crossentropy` recibe la etiqueta como entero (`0`); `categorical_crossentropy` la recibe en one-hot (`[1, 0, 0]`). La cuenta es la misma.

### 3. Un MLP real con scikit-learn

Usamos datos incluidos en la biblioteca y separamos tres partes. El escalador se ajusta solo con entrenamiento, dentro del `Pipeline`.

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_breast_cancer(return_X_y=True)
X_tmp, X_test, y_tmp, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)
X_train, X_val, y_train, y_val = train_test_split(
    X_tmp, y_tmp, test_size=0.2, stratify=y_tmp, random_state=42)
print(len(y_train), len(y_val), len(y_test))

modelo = make_pipeline(
    StandardScaler(),
    MLPClassifier(hidden_layer_sizes=(32, 16), max_iter=500, random_state=42),
).fit(X_train, y_train)
print(round(modelo.score(X_val, y_val), 3))
```

El equivalente en Keras (no se ejecuta acá; las variables `_s` son los datos ya escalados):

```text
model = keras.Sequential([
    keras.layers.Input((30,)),
    keras.layers.Dense(32, activation="relu"),
    keras.layers.Dense(16, activation="relu"),
    keras.layers.Dense(1, activation="sigmoid"),
])
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
history = model.fit(X_train_s, y_train, validation_data=(X_val_s, y_val),
                    epochs=100, callbacks=[keras.callbacks.EarlyStopping(
                        patience=10, restore_best_weights=True)])
```

### 4. Leer las curvas

Para ver sobreajuste armamos un caso difícil a propósito: pocas filas, ruido y una red grande.

```python
import numpy as np
from sklearn.datasets import make_moons
from sklearn.metrics import log_loss
from sklearn.neural_network import MLPClassifier

Xm, ym = make_moons(n_samples=200, noise=0.35, random_state=0)
Xa, ya, Xb, yb = Xm[:100], ym[:100], Xm[100:], ym[100:]
red = MLPClassifier(hidden_layer_sizes=(100, 100), learning_rate_init=0.01,
                    alpha=0.0, random_state=0)
curva_train, curva_val = [], []
for epoca in range(300):
    red.partial_fit(Xa, ya, classes=[0, 1])     # una pasada más
    curva_train.append(log_loss(ya, red.predict_proba(Xa)))
    curva_val.append(log_loss(yb, red.predict_proba(Xb)))

mejor = int(np.argmin(curva_val))
print(mejor + 1, round(curva_val[mejor], 3))
print(round(curva_train[-1], 3), round(curva_val[-1], 3))
```

![Curvas de pérdida de entrenamiento y validación con el punto de menor validación](img/curvas.svg)

La pérdida de entrenamiento sigue bajando y la de validación toca un mínimo y vuelve a subir. Desde ahí la red aprende detalles del ruido. Early stopping se queda con los pesos de ese punto.

### 5. Diagnóstico, límites y qué sigue

- **Las dos curvas quedan altas:** subajuste; dale más capacidad o más épocas.
- **Se separan:** sobreajuste; cortá antes, achicá la red, regularizá o conseguí datos.
- **`nan`:** revisá escalado y learning rate.
- **Mirá el test una sola vez.** Si decidís cosas mirando test, deja de medir generalización.
- **Cuándo no:** si un modelo lineal ya alcanza lo que necesitás, es más fácil de mantener y explicar.

En la **clase 102** vas a escribir estas redes con la API Sequential de Keras.

### Practicá antes de los ejercicios

1. Querés etiquetar una foto con varias etiquetas a la vez: ¿softmax o sigmoid?
2. Si hay 10 clases y el modelo reparte `0.1` a cada una, ¿cuánto vale la pérdida?
3. ¿Qué activación de salida usarías para un precio que nunca es negativo?
4. La validación sube desde la época 20 y el entrenamiento sigue bajando. ¿Qué hacés?

**Respuestas**

1. Sigmoid por etiqueta: las probabilidades no compiten entre sí.
2. `−ln(0.1) ≈ 2.30`.
3. `softplus` o `relu`; otra opción es predecir el logaritmo del precio con salida lineal.
4. Early stopping restaurando los mejores pesos; después, probar regularización o más datos.

### Ideas para llevarte

- La salida y la pérdida se eligen juntas, según la forma de la respuesta.
- Softmax reparte una probabilidad total de 1; sigmoid decide cada salida por separado.
- La curva de validación decide cuándo parar; el test solo informa.
- Escalá las entradas con estadísticas del entrenamiento.

## 📖 Definiciones y características

- **`linear` activation**: sin transformación. Salida no acotada. Para regresión.
- **`sigmoid`**: `1/(1+e⁻ˣ)`, sale en `(0, 1)`. Una neurona = probabilidad binaria.
- **`softmax`**: `e^xᵢ / Σ e^xⱼ`. Convierte logits en distribución de probabilidad sobre K clases.
- **MSE**: `mean((y - ŷ)²)`. Para regresión. Sensible a outliers (cuadrado).
- **MAE**: `mean(|y - ŷ|)`. Robusto a outliers.
- **Binary Cross-Entropy**: `-[y·log(p) + (1-y)·log(1-p)]`. Para 2 clases.
- **Sparse Categorical Cross-Entropy**: como categorical pero con labels enteros (`[0, 2, 1, ...]`). Más eficiente y común.
- **EarlyStopping**: corta entrenamiento cuando val_loss deja de bajar por `patience` épocas.

## 📂 Dataset / recursos

- **Regresión**: `sklearn.datasets.fetch_california_housing()`.
- **Clasificación binaria**: `sklearn.datasets.load_breast_cancer()`.
- **Multiclase**: `keras.datasets.fashion_mnist.load_data()` (10 clases).
- Librerías: `tensorflow`, `keras`, `scikit-learn`, `matplotlib`.

## 🧪 Ejercicios

1. **MLP regresión**: California Housing, MLP `[64, 32]` con `Normalization()`, salida `linear`, loss `mse`. Reportar MAE en test.
2. **MLP binario**: breast_cancer, MLP `[32, 16]`, salida `sigmoid`, loss `binary_crossentropy`. Reportar accuracy y AUC.
3. **MLP multiclase**: Fashion-MNIST (aplastado a 784), MLP `[256, 128]`, salida `softmax(10)`, loss `sparse_categorical_crossentropy`. Reportar accuracy.
4. **Curvas y overfitting**: entrenar el modelo 3 por 50 épocas sin early stopping. Graficar `loss` y `val_loss`; identificar la época donde arranca overfitting.
5. **EarlyStopping**: repetir con `EarlyStopping(patience=5, restore_best_weights=True)`. Verificar que cortó antes y los pesos guardados son los mejores.

## 📝 Homework verificable

Fashion-MNIST end-to-end:

1. Cargar y normalizar (`/ 255`).
2. Split train (50 000) / val (10 000) / test (10 000).
3. MLP `[300, 100]`, ReLU, salida softmax.
4. Compilar con `optimizer='adam'`, `loss='sparse_categorical_crossentropy'`, `metrics=['accuracy']`.
5. Entrenar con `EarlyStopping(patience=5)` y `ModelCheckpoint('best.keras', save_best_only=True)`.
6. Reportar accuracy en test y matriz de confusión.

**Criterio de aceptación**: accuracy en test ≥ 0.87; matriz de confusión muestra que las prendas más confundidas son `Shirt` / `T-shirt` / `Pullover`.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `loss = nan` desde la época 1 | Inputs sin escalar + LR alta. **Fix**: `StandardScaler` o `keras.layers.Normalization()`. |
| `softmax` + `binary_crossentropy` | Mismatch. **Fix**: `softmax` va con `(sparse_)categorical_crossentropy`; binario va con `sigmoid` + `binary_crossentropy`. |
| `categorical_crossentropy` con labels enteros | Espera one-hot. **Fix**: usar `sparse_categorical_crossentropy` o `keras.utils.to_categorical(y)`. |
| `accuracy = 0.10` en Fashion-MNIST sin entrenar | Predicción aleatoria. **Fix**: `model.fit(...)`. |
| Reportar accuracy en val como "test final" | Validation está contaminada por la búsqueda de hiperparámetros. **Fix**: usar test set **solo una vez** al final. |

## ❓ Preguntas frecuentes

**❓ ¿Cuántas neuronas por capa?**

No hay una regla fija; un punto de partida habitual es que las capas se vayan angostando (pirámide). Ej.: 784 → 256 → 128 → 10. Refinar con tuning (Clase 105).

**❓ ¿Qué optimizador uso?**

`Adam` con LR default (1e-3) es el caballito de batalla. Para producción, `AdamW` con LR ajustada (Clase 113).

**❓ ¿Cuántas épocas?**

Las que decidan tus callbacks. Setear `epochs=100` + `EarlyStopping(patience=10)`.

**❓ ¿Hay que normalizar siempre?**

**Siempre** para features con escalas distintas. Para imágenes basta `/ 255`. Sin normalizar, el optimizador zigzaguea.

**❓ ¿Por qué la última capa de Fashion-MNIST tiene 10 neuronas?**

Una neurona por clase. Softmax convierte los 10 logits en probabilidades que suman 1. El argmax es la predicción.

## 🔗 Referencias

- Géron, **cap. 10** — *Building an Image Classifier Using the Sequential API* y *Building a Regression MLP*.
- [Keras docs — Training & evaluation](https://keras.io/guides/training_with_built_in_methods/).
- [Keras docs — Callbacks API](https://keras.io/api/callbacks/).
- Glorot & Bengio (2010), *Understanding the difficulty of training deep feedforward neural networks*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-101-regresion-y-clasificacion-con-mlp-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-101-regresion-y-clasificacion-con-mlp-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 102 — Keras Sequential API](../102-keras-sequential-api/README.md)
