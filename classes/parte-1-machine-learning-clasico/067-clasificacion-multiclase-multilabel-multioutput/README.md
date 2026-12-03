# Clase 067 — Clasificación multiclase, multilabel, multioutput

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 3**. ⏱️ Duración estimada: **60 min**.
>
> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno distinga los tres escenarios de clasificación más allá del binario — **multiclase** (una salida con K>2 clases), **multilabel** (varias etiquetas por muestra) y **multioutput** (varias salidas, cada una con su propio rango de valores) — y sepa qué estrategia de sklearn (`OneVsRest`, `OneVsOne`, `MultiOutputClassifier`) usar en cada caso, eligiendo además la métrica correcta (accuracy global, hamming loss, macro/micro F1).

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Diferenciar** multiclase, multilabel y multioutput con un ejemplo concreto de cada uno.
2. **Elegir entre OvR y OvO** según el costo computacional del clasificador base y el tamaño del dataset.
3. **Entrenar un clasificador multilabel** con `KNeighborsClassifier` y evaluarlo con `f1_score(average='macro')` y `hamming_loss`.
4. **Envolver un clasificador binario** en `MultiOutputClassifier` para resolver un problema multioutput.
5. **Interpretar las salidas** de `predict_proba` en cada escenario (lista de arrays vs array 2D).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Multiclase: definición y clasificadores nativos | Decision Tree, Random Forest, Naive Bayes, SGD soportan K>2 sin envolver. |
| 2 | `OneVsRestClassifier` (OvR) | K modelos binarios — escala lineal en K, default para la mayoría. |
| 3 | `OneVsOneClassifier` (OvO) | K·(K-1)/2 modelos — caro en clases, barato en muestras (subsets pequeños). |
| 4 | Multilabel: `y` es matriz binaria K-dim | Tags de noticias, géneros de película, multi-disease diagnosis. |
| 5 | Métricas multilabel: hamming loss, macro/micro F1 | Accuracy global castiga demasiado; necesitamos métricas por etiqueta. |
| 6 | Multioutput: `MultiOutputClassifier` / `MultiOutputRegressor` | Cada salida es independiente, con sus propias clases. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Clase | Cada valor posible de una respuesta (los dígitos 0 a 9). |
| Etiqueta o salida | Cada pregunta que se responde; una columna de `y`. |
| OvR | Un clasificador por clase: "esta contra todas". |
| OvO | Un clasificador por cada par de clases. |
| Hamming loss | Fracción de casilleros de `y` mal predichos. |

**Recorrido de la lección:** tres formas de `y` → la intuición → OvR y OvO a mano → multiclase en código → multilabel y sus métricas → multioutput → diagnóstico → práctica.

### 1. El problema

Muchos algoritmos nacieron para responder sí o no. La vida real pregunta "¿cuál de estas diez?", "¿cuáles de estas etiquetas?" o "¿qué valor tiene cada uno de estos 64 píxeles?". Lo primero que hay que mirar es **la forma de `y`**.

![Forma de la matriz objetivo en clasificación multiclase, multilabel y multioutput](img/formas-de-y.svg)

### 2. La intuición

- **Multiclase:** un formulario de opción única.
- **Multilabel:** casillas para tildar; podés marcar ninguna, una o varias.
- **Multioutput:** varios formularios de opción única, uno al lado del otro.

### 3. OvR y OvO a mano

Con clases `{gato, perro, ave}`:

- **OvR** entrena 3 modelos (gato/no gato, perro/no perro, ave/no ave). Si los scores de un animal son `1.2, −0.3, 0.4`, gana "gato".
- **OvO** entrena `3·2/2 = 3` modelos (gato-perro, gato-ave, perro-ave) y vota. Si ganan gato, ave y ave, el resultado es "ave" con 2 votos.

Con 3 clases empatan en cantidad. Con más, no:

![Cantidad de clasificadores binarios que entrenan OvR y OvO según el número de clases](img/ovr-ovo.svg)

Con 10 clases son 10 contra 45. Pero cada modelo OvO usa solo las filas de dos clases (cerca del 20 % de los datos si están balanceadas), lo que conviene cuando el algoritmo se encarece mucho al crecer las filas, como un SVM con kernel.

### 4. Multiclase en código

Usamos los dígitos 8×8 de scikit-learn, con píxeles de 0 a 16.

```python
import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.multiclass import OneVsOneClassifier, OneVsRestClassifier
from sklearn.svm import SVC

X, y = load_digits(return_X_y=True)
X = X / 16                                      # llevar los píxeles a [0, 1]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, stratify=y, random_state=42)

base = LogisticRegression(max_iter=2000)
for estrategia in [OneVsRestClassifier(base), OneVsOneClassifier(base)]:
    estrategia.fit(X_tr, y_tr)
    print(type(estrategia).__name__, len(estrategia.estimators_),
          round(estrategia.score(X_te, y_te), 3))

svc = SVC().fit(X_tr, y_tr)                     # por dentro entrena OvO
print(svc.decision_function(X_te[:1]).shape)    # (1, 10): resumen por clase
svc_ovo = SVC(decision_function_shape="ovo").fit(X_tr, y_tr)
print(svc_ovo.decision_function(X_te[:1]).shape)   # (1, 45): un score por par
```

OvR entrena 10 modelos (accuracy 0.96) y OvO 45 (0.978). No es una regla: en otros datos puede ganar OvR.

Un detalle que sorprende: `SVC` **entrena** OvO, pero por defecto `decision_function` devuelve 10 columnas. Para ver las 45 hay que pedir `decision_function_shape="ovo"`.

No hace falta envolver todo: `LogisticRegression`, árboles, Random Forest y Naive Bayes manejan varias clases directamente.

### 5. Multilabel: varias respuestas a la vez

Dos preguntas por imagen: ¿el dígito es 7 o más? ¿es impar? Para un 9 la fila es `[1, 1]`; para un 2, `[0, 0]`.

Antes del código, las métricas con un ejemplo de 3 filas:

| Fila | Real | Predicho | Casilleros mal |
|---|---|---|---|
| 1 | `[1, 1]` | `[1, 1]` | 0 |
| 2 | `[0, 1]` | `[0, 0]` | 1 |
| 3 | `[1, 0]` | `[1, 0]` | 0 |

- **Hamming loss:** 1 casillero mal de 6 = 0.167.
- **Accuracy de sklearn** (exige la fila completa): 2 de 3 = 0.667.
- **F1 por etiqueta:** la primera tiene F1 = 1; la segunda, precision 1 y recall 0.5, o sea F1 = 0.667.
- **Macro F1:** promedio de los dos, 0.833. **Micro F1:** junta TP = 3, FP = 0, FN = 1 y da 0.857.

```python
from sklearn.metrics import accuracy_score, f1_score, hamming_loss
from sklearn.neighbors import KNeighborsClassifier

Y = np.c_[y >= 7, y % 2 == 1].astype(int)       # una columna por etiqueta
X_tr, X_te, Y_tr, Y_te = train_test_split(X, Y, random_state=42)
knn = KNeighborsClassifier().fit(X_tr, Y_tr)
pred = knn.predict(X_te)

print("hamming:", round(hamming_loss(Y_te, pred), 4))
print("fila completa:", round(accuracy_score(Y_te, pred), 3))
for promedio in ["macro", "micro"]:
    print(promedio, round(f1_score(Y_te, pred, average=promedio), 3))
print([p.shape for p in knn.predict_proba(X_te)])   # una matriz por etiqueta
```

El hamming loss es 0.0044 y la fila completa 0.993. `predict_proba` devuelve una **lista** con dos matrices de forma `(450, 2)`.

### 6. Multioutput: limpiar una imagen

La entrada es un dígito con ruido y la salida son los 64 píxeles limpios: 64 salidas, cada una con valores enteros de 0 a 16.

```python
rng = np.random.default_rng(42)
img = load_digits().data
limpio_tr, limpio_te = train_test_split(img, random_state=42)
sucio_tr = limpio_tr + rng.normal(0, 4, limpio_tr.shape)
sucio_te = limpio_te + rng.normal(0, 4, limpio_te.shape)

knn = KNeighborsClassifier(n_neighbors=3).fit(sucio_tr, limpio_tr.astype(int))
reconstruido = knn.predict(sucio_te)
print("error antes:", round(np.mean((sucio_te - limpio_te) ** 2), 1))
print("error después:", round(np.mean((reconstruido - limpio_te) ** 2), 1))
```

El error cuadrático medio baja de 16.1 a 10.9. Fijate que el clasificador trata cada intensidad como una clase sin orden: predecir 15 cuando era 16 le parece tan "mal" como predecir 0. Si los valores tienen orden, suele ser más natural plantearlo como regresión.

### 7. Diagnóstico, cuándo usarlo y qué sigue

- **Error al hacer `fit` con `y` de dos dimensiones:** el estimador no lo soporta; envolvelo en `MultiOutputClassifier` o `ClassifierChain`.
- **Fila completa muy baja y hamming bajo:** los errores están repartidos entre muchas filas.
- **Macro muy por debajo de micro:** probablemente alguna clase o etiqueta poco frecuente anda mal.
- **Etiquetas relacionadas:** `MultiOutputClassifier` las trata por separado; `ClassifierChain` usa las anteriores como pista (para etiquetas binarias o salidas encadenables).

En la **clase 068** vas a abrir la matriz de confusión para ver **cuáles** clases se confunden.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Una película puede ser "drama" y "comedia" a la vez. ¿Qué tipo de problema es?
2. Con 6 clases, ¿cuántos modelos entrenan OvR y OvO?
3. Con 100 filas, 4 etiquetas y 20 casilleros errados, ¿cuál es el hamming loss?
4. ¿Por qué la fila completa es más exigente?

**Respuestas**

1. Multilabel.
2. 6 y 15.
3. `20 / 400 = 0.05`.
4. Un solo casillero mal anula toda la fila.

### Ideas para llevarte

- Mirá la forma de `y` antes de elegir estimador.
- OvR crece con `K`; OvO con `K²`, pero cada modelo ve menos filas.
- En multilabel informá hamming loss y F1, no solo la fila completa.
- Macro da el mismo peso a las clases raras; micro refleja el volumen.

## 📖 Definiciones y características

**Clasificación multiclase**
: Una sola etiqueta por muestra pero con K>2 valores posibles (ej.: dígitos 0–9). `y` es vector 1D de enteros. Algunos clasificadores la soportan nativamente (`RandomForest`, `GaussianNB`, `SGDClassifier`); `LogisticRegression` también maneja K clases de forma nativa. Otros se basan en problemas binarios: `SVC` aplica OvO por dentro y `LinearSVC` usa OvR.

**One-vs-Rest (OvR / OvA)**
: Estrategia que entrena **K clasificadores binarios**, cada uno "esta clase vs todas las demás". Predice la clase del clasificador con mayor score. Default para la mayoría — lineal en K; conviene cuando el clasificador base escala bien con N, porque cada uno entrena con todas las muestras.

**One-vs-One (OvO)**
: Entrena **K·(K-1)/2 clasificadores binarios**, uno por cada par de clases. Cada uno ve solo las muestras de sus dos clases (subsets chicos). Conviene cuando el clasificador base escala mal con N (ej.: SVM kernelizado, O(N²)); sklearn lo usa por default para `SVC`.

**Clasificación multilabel**
: Cada muestra puede pertenecer a **varias clases simultáneamente**. `y` es matriz binaria `(n_samples, n_labels)` con 0/1 por etiqueta. Ejemplo: una foto puede tener `['perro', 'aire libre', 'soleado']` a la vez. `KNeighborsClassifier`, `RandomForestClassifier` y `DecisionTreeClassifier` lo soportan nativamente.

**Clasificación multioutput**
: Generalización: cada muestra tiene **varias salidas y cada salida es a su vez multiclase** (no binaria como en multilabel). Ejemplo típico de Géron: denoising de imagen — cada píxel es una "salida" con 256 valores posibles. Se resuelve con `MultiOutputClassifier(base_estimator)`.

**Hamming loss**
: Fracción promedio de **etiquetas mal predichas** sobre el total `(n_samples × n_labels)`. Métrica natural para multilabel — un error en una de 5 etiquetas pesa 0.2, no 1.0 como subset accuracy. Cuanto más bajo, mejor.

**Macro vs micro averaging**
: **Macro** = promedio simple de la métrica calculada por clase (cada clase pesa igual; bueno con desbalance si querés tratar todas las clases por igual). **Micro** = suma global de TP/FP/FN y luego cálculo (cada **muestra** pesa igual; bueno cuando importa el volumen total).

**`MultiOutputClassifier`**
: Wrapper de sklearn que entrena **un clasificador independiente por columna de salida**. No modela correlaciones entre salidas (para eso existe `ClassifierChain`). Trivial: `MultiOutputClassifier(RandomForestClassifier()).fit(X, Y)`.

## 📂 Dataset / recursos

MNIST (multiclase 10 clases) vía `fetch_openml('mnist_784', as_frame=False)`. Para multilabel/multioutput se construye `Y` sintético sobre MNIST: etiquetas `[es_grande (>=7), es_impar]` → multilabel; o `X_noisy → X_clean` → multioutput.

## 🧪 Ejercicios

**1.** **Multiclase nativo vs OvR.** Entrená `SGDClassifier` en MNIST (10 clases) y comparalo con `OneVsRestClassifier(SGDClassifier())`. ¿Cuántos clasificadores entrena cada uno? Mirá `.estimators_`.

**2.** **OvO con SVM.** Entrená `SVC()` sobre un subset de 5k muestras de MNIST. Compará la forma de `clf.decision_function(X[:1])` con el valor por defecto (10 columnas) y con `SVC(decision_function_shape='ovo')` (45 scores = `10·9/2`). Forzá luego `OneVsRestClassifier(SVC())` y compará tiempos.

**3.** **Multilabel con KNN.** Construí `Y_multilabel = np.c_[y >= 7, y % 2 == 1]`. Entrená `KNeighborsClassifier()` con ese `Y`. Reportá `f1_score(Y_test, Y_pred, average='macro')` y `hamming_loss(Y_test, Y_pred)`.

**4.** **Macro vs micro F1.** Con el modelo del ejercicio 3, calculá F1 con `average='macro'` y `average='micro'`. Si una de las etiquetas estuviera muy desbalanceada (ej.: solo 5% de positivos), ¿cuál cambiaría más y por qué?

**5.** **Multioutput denoising.** Generá `X_train_noisy = X_train + np.random.randint(0, 100, X_train.shape)`. Entrená `KNeighborsClassifier()` con `X_noisy` como features y `X_clean` como target (cada píxel es una salida multiclase 0–255). Predecí y visualizá una imagen denoised.

## 📝 Homework verificable

Notebook sobre MNIST con: (a) clasificador multiclase con `RandomForestClassifier` y matriz de confusión 10×10; (b) versión multilabel con etiquetas `[es_grande, es_impar]` usando `KNeighborsClassifier` y reporte de `hamming_loss` + `f1_score(average='macro')`; (c) ejemplo multioutput de denoising sobre 100 imágenes con ruido uniforme, mostrando 3 pares (ruidosa, denoised, original).

**Criterio de aceptación:** F1 macro multilabel > 0.95 sobre test. Hamming loss < 0.05. Denoising visualmente reconocible (no hace falta métrica numérica, sí imagen comparativa lado a lado).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `ValueError: y should be a 1d array, got ... shape (n, 2)` al hacer `fit(X, Y)` | El clasificador no soporta multilabel nativamente. **Fix**: envolvelo en `MultiOutputClassifier(clf)`, o usá uno que sí lo soporte (`KNeighborsClassifier`, `RandomForestClassifier`, `DecisionTreeClassifier`). |
| Accuracy multilabel sale carísima (1.0 es casi imposible) | `accuracy_score` en multilabel exige que **todas** las etiquetas coincidan exactamente (subset accuracy). **Fix**: usá `hamming_loss` o `f1_score(average='macro')`. |
| `SVC` tarda eternidades en MNIST completo | SVC con kernel es O(N²)–O(N³). Sklearn ya entrena con OvO (45 modelos sobre subsets), pero igual escala mal. **Fix**: bajá N (subset de 10k), o usá `LinearSVC` (OvR + lineal en N). |
| `predict_proba` de un multilabel devuelve **lista** de arrays, no un array 2D | Es lo esperado: una matriz `(n_samples, n_classes)` por cada etiqueta. **Fix**: si querés una sola matriz de probabilidades positivas, hacé `np.array([p[:, 1] for p in probas]).T`. |
| Macro F1 da muy distinto al micro F1 | Indica **desbalance fuerte entre clases/etiquetas**. No es un bug. **Fix**: decidí cuál métrica refleja tu objetivo (¿todas las clases por igual? macro. ¿peso por volumen? micro) y reportá la elegida con justificación. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo OvR y cuándo OvO?**

Default: **OvR** (lineal en K, simple). Usá **OvO** solo si el clasificador base escala mal con N (SVM kernelizado es el caso típico) y K es chico. Sklearn ya elige bien por default — rara vez hace falta override manual.

**❓ Multilabel vs multioutput, ¿en qué se diferencian exactamente?**

**Multilabel** = caso particular de multioutput donde cada salida es **binaria** (0/1 = "tiene/no tiene esa etiqueta"). **Multioutput** general = cada salida puede ser multiclase (ej.: 256 niveles de gris por píxel). Sklearn los trata casi igual; la diferencia es solo el rango de valores que puede tomar cada columna de `Y`.

**❓ ¿`MultiOutputClassifier` modela correlaciones entre las salidas?**

No — entrena un modelo independiente por columna. Si las etiquetas están correlacionadas (ej.: "es perro" y "tiene cola"), `ClassifierChain` aprende esa estructura: pasa la predicción de la primera etiqueta como feature extra al modelo de la siguiente.

**❓ ¿Por qué `cross_val_score` con `SGDClassifier` en MNIST da accuracy alta pero la matriz de confusión muestra confusión entre 3 y 5?**

Accuracy global enmascara errores localizados entre pocas clases. La matriz de confusión normalizada por filas es indispensable en multiclase — la clase 068 (la próxima) se dedica exactamente a eso.

**❓ ¿Puedo combinar `class_weight` / SMOTE con multilabel?**

`class_weight='balanced'` sí, etiqueta por etiqueta. SMOTE multilabel es más delicado (existe `MLSMOTE` en `imbalanced-learn`, no en sklearn core). Para el curso: usá `class_weight` y métricas macro.

## 🔗 Referencias

- Géron, **cap. 3** § *Multiclass / Multilabel / Multioutput Classification*.
- [sklearn — Multiclass and multioutput algorithms](https://scikit-learn.org/1.8/modules/multiclass.html)
- [sklearn — `MultiOutputClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.multioutput.MultiOutputClassifier.html)
- [sklearn — Métricas de clasificación (`hamming_loss`, `f1_score`)](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-067-clasificacion-multiclase-multilabel-multioutput-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-067-clasificacion-multiclase-multilabel-multioutput-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 068 — Análisis de errores](../068-analisis-de-errores/README.md)
