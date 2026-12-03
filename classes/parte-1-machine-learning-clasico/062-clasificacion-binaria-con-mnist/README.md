# Clase 062 — Clasificación binaria con MNIST

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 3**. ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno arme su primer clasificador binario "de verdad" sobre MNIST (¿este dígito es un 5 o no?), entrenando un `SGDClassifier`, evaluándolo con `cross_val_score` sobre `StratifiedKFold`, y entendiendo por qué la **accuracy sola miente** cuando las clases están desbalanceadas.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Cargar MNIST** con `fetch_openml('mnist_784', as_frame=False)` y separar train/test respetando el split original (60k/10k).
2. **Construir un target binario** `y_train_5 = (y_train == 5)` y entrenar un `SGDClassifier` sobre él.
3. **Predecir y obtener scores** con `predict()` y `decision_function()`, entendiendo la diferencia entre clase y score continuo.
4. **Validar con cross_val_score** sobre `StratifiedKFold` y leer los 3 valores que devuelve.
5. **Detectar el accuracy paradox**: comparar contra un clasificador trivial "nunca-5" y ver que también saca ~90%.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | `fetch_openml('mnist_784')` | Dataset estándar de entrada a CV/ML; 70k imágenes 28×28 ya vectorizadas. |
| 2 | Target binario 5 vs no-5 | Forma canónica de empezar antes de meterse con multiclase. |
| 3 | `SGDClassifier(random_state=42)` | Lineal, escalable, online; el "hola mundo" de sklearn para clasificación. |
| 4 | `cross_val_score` + `StratifiedKFold` | Mantiene la proporción de clases en cada fold — clave con desbalanceo. |
| 5 | Accuracy paradox | 90% suena bien hasta que ves que `Never5Classifier` también lo saca. |
| 6 | `predict` vs `decision_function` vs `predict_proba` | Score continuo es lo que después te deja mover el umbral (clase 065). |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Clasificación binaria | Responder una pregunta de sí o no. |
| Clase positiva | Lo que buscás detectar: acá, "es un 5". |
| Score | Número continuo que indica cuánto se inclina el modelo. |
| Umbral | El corte que convierte el score en una respuesta. |
| Baseline | Una solución trivial que sirve de piso. |

**Recorrido de la lección:** una imagen como números → la cuenta del score → entrenar → comparar con el baseline → mirar los errores → práctica.

Para correr sin descargas usamos `load_digits`: imágenes de 8×8 incluidas en scikit-learn. El flujo es el mismo que con MNIST (28×28), pero **los números no son comparables**.

### El problema y la intuición

Una computadora no ve un cinco: ve una lista de intensidades. Cada imagen de 8×8 es una fila de 64 números, de 0 (fondo) a 16 (tinta plena).

![Un dígito 5 de ocho por ocho píxeles con su valor de intensidad en cada celda](img/digito-pixeles.svg)

Un clasificador lineal funciona como un jurado de 64 miembros. Cada píxel vota según su intensidad y su peso: algunos pesos empujan a "es 5", otros a "no es 5".

### La cuenta con tres píxeles

Pesos `[2, −1, 0.5]`, sesgo `−1` y una imagen reducida `[1, 0, 1]`:

`score = 2·1 + (−1)·0 + 0.5·1 − 1 = 1.5`

Como `1.5 > 0`, la respuesta es "sí". Con `[0, 1, 1]` el score es `−1.5`: "no". Entrenar consiste en encontrar pesos que den scores positivos a los 5 y negativos al resto.

El score **no es una probabilidad**: puede valer 1.5 o −700.

### Entrenar sin mirar el test

```python
import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import SGDClassifier
from sklearn.model_selection import cross_val_predict, cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_digits(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42)
es_5 = y_train == 5                                  # target binario
print(len(es_5), int(es_5.sum()), round(float(es_5.mean()), 3))

sgd = make_pipeline(StandardScaler(), SGDClassifier(random_state=42))
print(cross_val_score(sgd, X_train, es_5, cv=3).round(3))   # accuracy por fold
```

Hay 136 cincos entre 1.347 imágenes de entrenamiento: alrededor del 10 %. Los tres folds dan 0.987, 0.973 y 0.984. Con `cv=3` y un clasificador, scikit-learn estratifica: cada fold conserva la proporción de cincos.

### El piso: no detectar nunca nada

```python
from sklearn.dummy import DummyClassifier

nunca_5 = DummyClassifier(strategy="most_frequent")   # siempre la clase mayoritaria
print(cross_val_score(nunca_5, X_train, es_5, cv=3).round(3))
```

Da casi 0.90 en los tres folds y **no encuentra ni un cinco**. Es la paradoja de la accuracy: con 90 negativos de cada 100, acertar los negativos ya regala 90 puntos. El 0.98 del SGD se lee contra 0.90, no contra cero.

### Mirar qué clase de errores comete

`cross_val_predict` devuelve, para cada fila, la predicción hecha por un modelo que **no la usó** al entrenar.

```python
from sklearn.metrics import confusion_matrix

pred = cross_val_predict(sgd, X_train, es_5, cv=3)
print(confusion_matrix(es_5, pred))
```

La matriz es `[[1206, 5], [20, 116]]`: de 136 cincos se detectan 116 y se escapan 20; además, 5 imágenes que no eran cinco se marcaron como tales. La accuracy sola no mostraba que la mayoría de los errores son cincos perdidos.

### Score y umbral

```python
scores = cross_val_predict(sgd, X_train, es_5, cv=3, method="decision_function")
print(bool(((scores > 0) == pred).all()))           # predict equivale a cortar en 0
print(round(float(np.median(scores[es_5]))), round(float(np.median(scores[~es_5]))))
for umbral in [-5, 0, 5]:
    elegido = scores > umbral
    print(umbral, int((elegido & es_5).sum()), int((elegido & ~es_5).sum()))
```

![Histogramas del score para cincos y para el resto, con el umbral en cero](img/scores.svg)

La mediana del score es positiva (58) para los cincos y muy negativa (−186) para el resto. Subir el umbral hace al modelo más exigente: de −5 a 5, los cincos detectados bajan de 121 a 115 y las falsas alarmas de 5 a 4. El cambio es chico porque pocos scores caen cerca de cero. La magnitud de estos scores depende del entrenamiento; no compares umbrales entre modelos.

### Diagnóstico, cuándo usarlo y qué sigue

- **Accuracy igual a la proporción de negativos:** revisá si predice siempre "no".
- **Todo da `False` con MNIST:** las etiquetas quizá son texto; convertilas a enteros.
- **Convergencia mala:** escalá, y hacelo dentro del `Pipeline`.
- **Resultados que cambian:** fijá `random_state`.
- SGD lineal conviene con muchas filas o datos que llegan de a poco. Si la frontera no es lineal, puede quedarse corto.

El test sigue sin tocar. En la **clase 063** esos cuatro conteos se convierten en precision, recall y F1.

### Practicá antes de los ejercicios

1. Con pesos `[2, −1, 0.5]`, sesgo `−1` e imagen `[1, 1, 0]`, ¿qué se predice?
2. Hay 5 % de positivos. ¿Qué accuracy logra "siempre no"?
3. Si subís el umbral, ¿pueden aparecer más detecciones?
4. ¿Por qué el scaler va dentro del `Pipeline`?

**Respuestas**

1. `2 − 1 − 1 = 0`: está justo en la frontera. Un clasificador lineal de scikit-learn asigna la clase positiva solo si el score es mayor que 0, así que predice "no".
2. **95 %**.
3. No: el conjunto de positivos predichos solo puede achicarse o quedar igual.
4. Para que cada fold calcule media y desvío sin ver su validación.

### Ideas para llevarte

- Una imagen entra al modelo como una fila de números.
- `predict` es un corte sobre un score.
- Toda accuracy se compara con un baseline.
- Con clases desparejas, mirá los cuatro conteos.
- Usá predicciones fuera de fold para analizar errores.

## 📖 Definiciones y características

**MNIST**
: Dataset de 70.000 imágenes de dígitos manuscritos (0-9), 28×28 píxeles en escala de grises, aplanadas a vectores de 784 features. Split convencional: 60k train + 10k test, ya barajado. Es el "hello world" de ML — chico, limpio, sin sorpresas.

**`SGDClassifier`**
: Clasificador lineal entrenado con Stochastic Gradient Descent. Procesa instancias **de a una** (o mini-batch), lo que lo hace ideal para datasets grandes y aprendizaje online. Sensible al `random_state` (fijarlo siempre para reproducibilidad).

**`decision_function(X)`**
: Devuelve el **score crudo** (en un modelo lineal, `w·x + b`: proporcional a la distancia firmada al hiperplano, no igual salvo que `‖w‖ = 1`), no la clase. Score > 0 → clase positiva, score < 0 → negativa. Es lo que vas a necesitar después para mover el umbral y construir curvas PR/ROC.

**Accuracy**
: `(TP + TN) / total`. Métrica obvia pero traicionera: si el 90% de tus instancias son de la clase negativa, predecir "siempre negativo" te da 90% sin haber aprendido nada.

**Baseline trivial (dummy classifier)**
: Modelo que predice siempre la clase mayoritaria (o aleatorio). Sirve de **piso**: si tu modelo no le gana al dummy, no aprendió. En 5-vs-no-5, el dummy "nunca-5" saca ~91.0% (porque solo ~9.0% de los dígitos son 5).

**`StratifiedKFold`**
: Variante de K-Fold que **conserva la proporción de clases** en cada fold. Imprescindible con desbalanceo: con K-Fold común podrías terminar con un fold sin un solo 5.

**`cross_val_score(clf, X, y, cv=3, scoring='accuracy')`**
: Entrena y evalúa `clf` en `cv` folds y devuelve un array de `cv` scores. Por default usa `StratifiedKFold` cuando la tarea es clasificación.

## 📂 Dataset / recursos

> **📌 Nota — dataset en el notebook:** el **notebook** de esta clase usa `load_digits` de scikit-learn (dígitos manuscritos de **8×8 = 64 features**, ~1.800 imágenes, incluido en la librería) como **sustituto offline de MNIST**. La técnica y el flujo (clasificador binario 5-vs-no-5, `cross_val_score`, accuracy que engaña con clases desbalanceadas) son idénticos; se eligió `load_digits` para que la clase corra **sin descargar los ~55 MB de MNIST ni depender del servidor de OpenML**. El texto que sigue describe MNIST completo (`fetch_openml`) para quien quiera replicarlo a escala real.

**MNIST vía `fetch_openml`** (se cachea localmente en `~/scikit_learn_data/` después de la primera descarga):

```python
from sklearn.datasets import fetch_openml
mnist = fetch_openml('mnist_784', as_frame=False, parser='auto')
X, y = mnist.data, mnist.target.astype(int)
X_train, X_test = X[:60000], X[60000:]
y_train, y_test = y[:60000], y[60000:]
y_train_5 = (y_train == 5)
y_test_5  = (y_test == 5)
```

## 🧪 Ejercicios

**1.** **Cargar y explorar.** Cargá MNIST, imprimí `X.shape` y `y.shape`, mostrá un dígito con `matplotlib.imshow(X[0].reshape(28, 28), cmap='binary')` y verificá que `y[0] == 5`.

**2.** **Target binario + SGD.** Construí `y_train_5`, entrená `SGDClassifier(random_state=42)` y predecí sobre `X[0]`. ¿Devuelve `True`?

**3.** **decision_function.** Sobre la misma instancia, llamá a `decision_function([X[0]])` y compará el signo con el resultado de `predict`.

**4.** **Cross-validation.** Corré `cross_val_score(sgd, X_train, y_train_5, cv=3, scoring='accuracy')`. ¿Qué tres valores te da? ¿Cuál es el promedio?

**5.** **Baseline trampa.** Implementá un `Never5Classifier` (clase con `fit` que no hace nada y `predict` que devuelve `np.zeros(len(X), dtype=bool)`) y corré el mismo `cross_val_score`. Comparalo con el SGD: ¿la diferencia es la que esperabas?

## 📝 Homework verificable

Notebook que: (a) carga MNIST y arma el target 5-vs-no-5; (b) entrena `SGDClassifier(random_state=42)` sobre el train completo; (c) reporta accuracy 3-fold con `cross_val_score`; (d) reporta accuracy 3-fold del `Never5Classifier`; (e) en una celda markdown, explica en 2-3 líneas por qué ambos modelos están "cerca" en accuracy y por qué eso **no** significa que sean equivalentes.

**Criterio de aceptación:** accuracy del SGD claramente superior a la del dummy en los 3 folds (orientativo: ≥ 0.95), accuracy del dummy cercana a 0.91, y la celda markdown menciona explícitamente el desbalanceo (~9% de 5s) como causa del paradox.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| "¡Mi modelo saca 90% de accuracy, está genial!" | **Trampa clásica con clases desbalanceadas.** Solo el 9.0% del dataset son 5s, así que predecir "nunca 5" ya te da 91.0%. **Fix**: compará contra un baseline trivial (`Never5Classifier`) y usá precision/recall/F1 (clase 063). |
| `fetch_openml` tarda eternidades o falla | La primera vez descarga ~55MB y a veces el server de OpenML responde lento. **Fix**: paciencia + `parser='auto'`; queda cacheado en `~/scikit_learn_data/`. |
| `y` viene como strings (`'5'`, `'0'`, ...) y la comparación `y == 5` da todo `False` | Por default OpenML devuelve labels como string. **Fix**: `y = mnist.target.astype(int)` antes de comparar. |
| Resultados distintos cada vez que entrenás | `SGDClassifier` es estocástico. **Fix**: `SGDClassifier(random_state=42)` siempre. |
| `decision_function` no existe / `AttributeError` | Algunos clasificadores (como `RandomForest`) no exponen `decision_function`, solo `predict_proba`. **Fix**: chequeá la API del modelo; para SGD sí está disponible. |

## ❓ Preguntas frecuentes

**❓ ¿Por qué arrancar con clasificación binaria si MNIST es multiclase?**

Pedagógico: binario aísla los conceptos de score, umbral, precision/recall sin el ruido de "¿es 3 o 8?". Multiclase viene en la clase 067 (One-vs-Rest, One-vs-One).

**❓ ¿`SGDClassifier` con `loss='hinge'` (default) es lo mismo que SVM?**

Es un SVM lineal entrenado con SGD en vez de con el optimizador cuadrático de `SVC`. Misma frontera teórica, distinta forma de llegar. Para datasets grandes, SGD le gana en tiempo.

**❓ ¿Por qué `cv=3` y no `cv=10`?**

Géron usa 3 porque MNIST es grande (60k×784) y 10 folds tarda. En datasets chicos, 5-10 es lo habitual. La regla: más folds = menos varianza en la estimación pero más cómputo.

**❓ ¿`predict_proba` está disponible en `SGDClassifier`?**

Solo si entrenás con `loss='log_loss'` (regresión logística) o `loss='modified_huber'`. Con el default `'hinge'` no — usás `decision_function`.

**❓ ¿Hace falta escalar las features de MNIST?**

Para `SGDClassifier` sí, conviene (los píxeles 0-255 son grandes y SGD es sensible a escala). Géron en el cap. 3 lo omite para simplificar; en la práctica `StandardScaler` o dividir por 255 ayuda a la convergencia.

## 🔗 Referencias

- Géron, **cap. 3** § "Training a Binary Classifier" y "Measuring Accuracy Using Cross-Validation".
- [sklearn `SGDClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDClassifier.html)
- [sklearn `fetch_openml`](https://scikit-learn.org/1.8/modules/generated/sklearn.datasets.fetch_openml.html)
- [sklearn `StratifiedKFold`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.StratifiedKFold.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-062-clasificacion-binaria-con-mnist-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-062-clasificacion-binaria-con-mnist-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 063 — Métricas: confusion matrix, precision, recall, F1](../063-metricas-confusion-matrix-precision-recall-f1/README.md)
