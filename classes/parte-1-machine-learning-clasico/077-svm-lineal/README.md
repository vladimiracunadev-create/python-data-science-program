# Clase 077 — SVM lineal

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 5**. ⏱️ Duración estimada: **60 min**.
>
> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Entender el principio de **maximización del margen** que define a las Support Vector Machines lineales, distinguir entre **hard margin** y **soft margin**, y entrenar un clasificador con `LinearSVC` controlando el trade-off bias/varianza mediante el hiperparámetro **C**.

## 📚 Resultados de aprendizaje

Al finalizar la clase, podrás:

- Explicar qué es el **margen** y por qué SVM busca el hiperplano que lo maximiza.
- Diferenciar **hard margin** (datos linealmente separables, sin tolerancia) de **soft margin** (admite violaciones).
- Interpretar el hiperparámetro **C** y su efecto sobre el ancho del margen y las violaciones permitidas.
- Entrenar un `LinearSVC` en scikit-learn con un `Pipeline` que incluya `StandardScaler`.
- Identificar los **vectores soporte** y entender por qué son los únicos puntos que definen la frontera.

## 🗺️ Temas

- Intuición geométrica: hiperplano separador y margen.
- Hard margin: condiciones y limitaciones (sensibilidad a outliers, exige separabilidad).
- Soft margin: introducción de variables de holgura (slack).
- Hiperparámetro **C**: regularización, trade-off margen ancho vs. violaciones.
- Función de pérdida **hinge loss**.
- API de scikit-learn: `LinearSVC`, `loss`, `C`, `dual`, `max_iter`.
- Importancia crítica del **escalado de features** en SVM.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Hiperplano | La frontera lineal: una recta en 2D, un plano en 3D. |
| `f(x) = w·x + b` | Score; su signo da la clase. |
| Margen | La franja entre `f = −1` y `f = +1`. |
| Vector soporte | Punto sobre el borde de la franja, dentro de ella o mal clasificado. |
| Hinge loss | Castigo cero fuera del margen correcto; crece al invadirlo. |
| `C` | Precio de cada violación del margen. |

**Recorrido de la lección:** el problema → la analogía → el margen a mano → el efecto de `C` → hinge loss → código → diagnóstico → práctica.

### 1. El problema

Si dos clases se pueden separar con una recta, suele haber infinitas rectas que lo logran. Algunas pasan rozando un punto: un dato nuevo apenas distinto cae del otro lado. ¿Cuál elegir?

### 2. La intuición

Imaginá que trazás una calle entre dos barrios y querés que sea **lo más ancha posible**. La línea central es la frontera; los bordes de la calle se apoyan en las casas más cercanas. Esas casas son los vectores soporte. Mover una casa lejana, sin acercarla a la calle, no cambia el trazado.

### 3. Un ejemplo que se puede hacer a mano

En una sola dimensión: negativos en `x = 1` y `x = 2`; positivos en `x = 4` y `x = 5`. Usamos etiquetas `t = −1` y `t = +1`.

La frontera más alejada de ambas clases está en `3`. Con `f(x) = x − 3`:

- `f(2) = −1` y `f(4) = +1`: esos dos puntos están en los bordes. Son los vectores soporte.
- `f(1) = −2` y `f(5) = +2`: están fuera de la franja y no la condicionan.
- El ancho del margen es `2 / |w| = 2 / 1 = 2`, de `x = 2` a `x = 4`.

Por eso «maximizar el margen» se escribe como «minimizar `|w|`»: `w` chico, franja ancha.

**Aparece un intruso:** un positivo en `x = 2.5`. Comparemos dos soluciones candidatas con el costo `½·w² + C·Σ violaciones`. La violación de un punto es `max(0, 1 − t·f(x))`.

| Candidata | Margen | Violación del intruso | Costo con `C = 1` | Costo con `C = 100` |
|---|---|---|---|---|
| A: `f = x − 3` | 2 | `1 − (−0.5) = 1.5` | `0.5 + 1.5 = 2` | `0.5 + 150 = 150.5` |
| B: `f = 4x − 9` | 0.5 | 0 | `8` | `8` |

Con `C = 1` conviene A: calle ancha, aunque quede un error. Con `C = 100` conviene B: calle angosta que respeta a todos. Es una comparación entre dos candidatas, para ver qué premia `C`; el algoritmo busca entre todas.

**Hard margin** no admite ninguna violación y no tiene solución si las clases se mezclan. **Soft margin** las permite pagando; es lo que usa scikit-learn.

### 4. Hinge loss

![Hinge loss en función de t por f de x, comparada con la pérdida logística](img/hinge.svg)

El eje horizontal es `t·f(x)`: positivo si el punto está del lado correcto.

- `t·f ≥ 1`: pérdida `0`. Ya está bien, no importa cuánto de más.
- `0 < t·f < 1`: bien clasificado pero dentro de la franja; paga algo.
- `t·f < 0`: mal clasificado; paga más de `1`.

La parte plana en cero explica por qué solo algunos puntos definen el modelo. La pérdida logística (**clase 075**) nunca llega exactamente a cero, así que todos los puntos influyen un poco.

```python
import numpy as np

x = np.array([1.0, 2.0, 4.0, 5.0, 2.5])
t = np.array([-1, -1, 1, 1, 1])          # el último es el intruso

for w, b in [(1.0, -3.0), (4.0, -9.0)]:
    hinge = np.maximum(0, 1 - t * (w * x + b))
    for C in (1, 100):
        print(w, b, "C =", C, "costo =", 0.5 * w**2 + C * hinge.sum())
```

### 5. En Iris

Separamos *virginica* del resto usando largo y ancho del pétalo.

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import LinearSVC

iris = load_iris()
X = iris.data[:, 2:]                      # pétalo: largo y ancho
y = (iris.target == 2).astype(int)
X_tr, X_te, y_tr, y_te = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

for C in (0.01, 1, 100):
    modelo = make_pipeline(StandardScaler(),     # imprescindible en SVM
                           LinearSVC(C=C, loss="hinge", max_iter=100_000,
                                     random_state=42))
    modelo.fit(X_tr, y_tr)
    w = modelo[-1].coef_[0]
    en_margen = (2 * y_tr - 1) * modelo.decision_function(X_tr) <= 1 + 1e-3
    print(C, "ancho", round(float(2 / np.linalg.norm(w)), 2),
          "puntos en o dentro del margen", int(en_margen.sum()),
          "test", round(float(modelo.score(X_te, y_te)), 3))
```

| `C` | Ancho del margen | Puntos en o dentro | Accuracy test |
|---|---|---|---|
| 0.01 | 3.74 | 83 | 0.700 |
| 1 | 0.80 | 27 | 0.967 |
| 100 | 0.36 | 12 | 0.967 |

![Frontera y márgenes de SVM lineal en Iris con tres valores de C](img/margen-c.svg)

El ancho está en unidades **escaladas**. Con `C = 0.01` violar el margen es tan barato que la franja queda enorme y el modelo subajusta. Entre `1` y `100` la accuracy de test no cambia: con 30 ejemplos no se puede distinguir. Elegí `C` con validación cruzada.

`LinearSVC` no tiene `support_`: por eso contamos los puntos con `t·f ≤ 1`, con una tolerancia numérica. `SVC(kernel="linear")` sí los expone. Los dos no dan resultados idénticos, entre otras cosas porque `liblinear` también penaliza el intercepto.

### Diagnóstico y cuándo usarlo

- **`ConvergenceWarning`:** escalá, subí `max_iter` o bajá `C`.
- **Malo en train y validación:** `C` demasiado chico o frontera no lineal.
- **Muy bueno en train, peor en validación:** bajá `C`.
- **Necesitás probabilidades:** `decision_function` no lo es; calibrá (**clase 076**).

El margen suave **no** vuelve inmune al modelo frente a outliers: un punto mal ubicado sigue siendo vector soporte y tira de la frontera, sobre todo con `C` alto. SVM lineal es buena opción con muchas columnas, por ejemplo en texto. Si querés probabilidades de entrada, la logística es más directa. Con muchísimas filas o datos que llegan de a poco, considerá `SGDClassifier(loss="hinge")`.

En la **clase 078** la misma idea de margen se aplica a fronteras curvas mediante kernels.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Si `|w| = 4`, ¿cuánto mide el margen?
2. Un positivo tiene `f(x) = 0.3`. ¿Está bien clasificado? ¿Cuánto vale su hinge?
3. Borrás un punto con `t·f = 5` y reentrenás. ¿Cambia la frontera?
4. ¿Subir `C` regulariza más o menos?

**Respuestas**

1. `2 / 4 = 0.5`.
2. Sí, pero dentro del margen: paga `0.7`.
3. En la formulación con hinge, la solución óptima no cambia (salvo detalles numéricos del solver).
4. Menos: las violaciones se vuelven más caras.

### Ideas para llevarte

- Entre las fronteras posibles, SVM prefiere la de franja ancha.
- Solo los puntos en el margen o que lo violan definen la solución.
- `C` negocia ancho contra violaciones.
- Sin escalado, la distancia depende de las unidades.

## 📖 Definiciones y características

- **Margen (margin):** distancia perpendicular entre el hiperplano separador y los puntos más cercanos de cada clase. SVM busca **maximizarlo**.
- **Vectores soporte (support vectors):** instancias que tocan o violan el margen. Son los únicos puntos que determinan la frontera; el resto del dataset no influye.
- **Hard margin classification:** exige que **todas** las instancias estén del lado correcto del margen. Solo funciona si los datos son linealmente separables y es muy sensible a outliers.
- **Soft margin classification:** permite violaciones del margen (instancias dentro del margen o del lado equivocado) a cambio de un margen más ancho y robusto.
- **Hiperparámetro C:** controla cuánto se penalizan las violaciones del margen. **C alto** → poco tolerante, margen estrecho, riesgo de overfitting. **C bajo** → más tolerante, margen ancho, más regularización.
- **`LinearSVC`:** implementación eficiente de SVM lineal en scikit-learn, basada en `liblinear`. Escala mejor que `SVC(kernel="linear")` en datasets grandes.
- **Hinge loss:** función de pérdida que SVM minimiza, definida como `max(0, 1 - t·y)` donde `t` es la etiqueta (±1) e `y` la salida del modelo. Es cero cuando la predicción está del lado correcto y fuera del margen.
- **Escalado:** SVM es sensible a la escala de los features; sin `StandardScaler` el margen queda dominado por las variables de mayor rango.

## 📂 Dataset / recursos

- **Iris** (`sklearn.datasets.load_iris`) — filtrado a dos clases (Iris-Virginica vs. resto) usando los features *petal length* y *petal width*. Es el ejemplo canónico del capítulo 5 de Géron.
- Opcional: dataset sintético con `make_classification` o `make_blobs` para visualizar el efecto de `C` y de outliers.

## 🧪 Ejercicios

1. Cargá Iris, quedate con dos features (`petal length`, `petal width`) y la clase Virginica como problema binario. Entrená un `Pipeline([StandardScaler, LinearSVC(C=1, loss="hinge")])` y reportá `accuracy` sobre un split train/test.
2. Repetí el entrenamiento con `C=0.1`, `C=1`, `C=100`. Compará accuracy, cantidad de puntos en o dentro del margen (`LinearSVC` no expone `support_`) y ancho del margen. ¿Qué pasa en los extremos?
3. Graficá la frontera de decisión y el margen para los tres valores de `C` del ejercicio anterior (scatter de los datos + línea + márgenes punteados).
4. Agregá un outlier artificial a la clase minoritaria y volvé a entrenar con `C` alto y `C` bajo. Mostrá cómo `C` bajo absorbe mejor el outlier.
5. Compará tiempo de entrenamiento de `LinearSVC` vs. `SVC(kernel="linear")` sobre un dataset de ~10.000 muestras (`make_classification`). Confirmá que `LinearSVC` es más rápido.

## 📝 Homework verificable

Entregá un script `tarea_077.py` que:

1. Cargue Iris binarizado (Virginica vs. resto) con `petal length` y `petal width`.
2. Construya un `Pipeline` con `StandardScaler` + `LinearSVC(C=1, loss="hinge", random_state=42)`.
3. Haga `train_test_split(test_size=0.2, random_state=42, stratify=y)` y entrene.
4. Imprima `accuracy` sobre test y los coeficientes del clasificador (`coef_`, `intercept_`).

**Criterio de aceptación:** `accuracy >= 0.93` sobre el test set y los coeficientes deben provenir del modelo escalado (no del crudo).

## ⚠️ Errores comunes

1. **No escalar features.** SVM es sensible a la escala; sin `StandardScaler` el margen lo domina la variable de mayor rango y el modelo rinde mal.
2. **Confundir la dirección de C.** `C` alto = menos regularización (margen estrecho, más overfitting). `C` bajo = más regularización. Es **inversa** a `alpha` de Ridge/Lasso.
3. **Usar `SVC(kernel="linear")` en datasets grandes.** Es O(m²) a O(m³); preferí `LinearSVC` (basado en `liblinear`) que escala mejor.
4. **Esperar `predict_proba` de `LinearSVC`.** No lo soporta directamente. Usá `CalibratedClassifierCV` o `decision_function` si necesitás scores.
5. **Olvidar `loss="hinge"`.** El default de `LinearSVC` es `"squared_hinge"`, que no es la pérdida SVM canónica del libro.

## ❓ Preguntas frecuentes

1. **¿C alto o bajo?** Depende del problema. Empezá con `C=1` y ajustá con `GridSearchCV`. Si hay overfitting, bajá `C`; si hay underfitting o el modelo es demasiado tolerante, subí `C`.
2. **¿Por qué se llaman "vectores soporte"?** Porque son los únicos puntos que "sostienen" la frontera: si los movés, el hiperplano cambia. Los demás puntos no afectan al modelo.
3. **¿SVM lineal sirve si los datos no son linealmente separables?** Con soft margin sí, tolera violaciones. Si la separación claramente no es lineal, pasá a kernels (clase 078).
4. **¿`LinearSVC` vs. `LogisticRegression`?** Ambos producen fronteras lineales. SVM optimiza margen (hinge loss), LogReg optimiza log-likelihood. En la práctica suelen dar resultados similares; SVM tiende a ser más robusto a outliers cuando `C` es moderado.
5. **¿Funciona para multiclase?** Sí, vía one-vs-rest automáticamente en `LinearSVC`.

## 🔗 Referencias

- Géron, A. *Hands-On Machine Learning*, 3ra ed., **cap. 5 — "Support Vector Machines"**, sección *"Linear SVM Classification"*.
- scikit-learn user guide: [1.4. Support Vector Machines](https://scikit-learn.org/1.8/modules/svm.html).
- API: [`sklearn.svm.LinearSVC`](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.LinearSVC.html).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-077-svm-lineal-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-077-svm-lineal-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 078 — SVM no lineal: kernel polinomial y RBF](../078-svm-no-lineal-kernel-polinomial-rbf/README.md)
