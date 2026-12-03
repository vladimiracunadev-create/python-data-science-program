# Clase 078 — SVM no lineal: kernel polinomial y RBF

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 5**. ⏱️ Duración estimada: **70 min**.
>
> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno entrene SVMs sobre datos **no linealmente separables** usando el **kernel trick**: en lugar de generar features polinómicas a mano (caro en memoria), `SVC` calcula el producto interno en el espacio expandido vía una función kernel. Foco en kernel **polinomial** y **RBF (Gaussian)**, y cómo `gamma` y `C` controlan el bias-variance trade-off.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Explicar el kernel trick**: por qué `K(x, x')` evita materializar el feature map `φ(x)`.
2. **Entrenar `SVC(kernel='poly')` y `SVC(kernel='rbf')`** en datasets no lineales (moons, circles).
3. **Tunear `gamma` y `C`** con `GridSearchCV` entendiendo el efecto en la frontera.
4. **Elegir kernel** según geometría del problema (polinomial vs RBF vs lineal).
5. **Reconocer el límite computacional** de `SVC`: complejidad entre **O(n²)** y **O(n³)**, no escala a >100k filas.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Datos no linealmente separables (moons, circles) | Motivación: lineal no alcanza. |
| 2 | Polynomial features manuales vs kernel trick | Kernel evita explosión combinatoria. |
| 3 | Kernel polinomial: `degree`, `coef0`, `gamma` | Captura interacciones de orden d. |
| 4 | Kernel RBF (Gaussian): `gamma` como inverso del ancho | Default robusto en sklearn. |
| 5 | `C` (regularización) × `gamma` (forma) | Grid 2D clásico. |
| 6 | Complejidad O(n²)–O(n³) y `LinearSVC` / `SGDClassifier` para N grande | Cuándo NO usar `SVC`. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Feature map `φ` | Transformación que crea columnas nuevas a partir de las originales. |
| Kernel `K(x, z)` | Número que equivale al producto interno de `φ(x)` y `φ(z)`. |
| RBF | Similitud que cae con la distancia. |
| `gamma` | Qué tan rápido cae esa similitud. |
| `C` | Precio de violar el margen (**clase 077**). |
| Vector soporte | Ejemplo de entrenamiento que participa en la predicción. |

**Recorrido de la lección:** el problema → la analogía → agregar una columna → el truco a mano → RBF → `gamma` y `C` en código → búsqueda → diagnóstico → práctica.

### 1. El problema

Hay datos que ninguna recta separa: dos medias lunas encajadas, o una clase rodeando a la otra. La SVM lineal de la clase anterior queda limitada aunque ajustes `C`.

### 2. La intuición

Dibujá puntos sobre una línea: rojos en `−2` y `2`, azules en `−1`, `0` y `1`. Ningún corte único los separa. Ahora levantá cada punto hasta la altura `x²`: los rojos quedan en altura `4` y los azules en `0` o `1`. Una recta horizontal en `2.5` los separa.

![Puntos inseparables en una dimensión que se separan al agregar la columna x al cuadrado](img/elevar.svg)

La frontera es **recta en el espacio nuevo** y **no lineal en el original**: acá equivale a decidir por `|x| > 1.58`.

### 3. El truco del kernel, a mano

Crear todas las columnas polinómicas se vuelve caro con muchas features. Pero la SVM, en su formulación dual, solo necesita **productos internos** entre ejemplos.

Con `x = (1, 2)` y `z = (3, 1)`, el mapa de grado 2 es `φ(a) = (a₁², √2·a₁·a₂, a₂²)`.

1. **Camino largo:** `φ(x) = (1, 2.83, 4)` y `φ(z) = (9, 4.24, 1)`. Producto: `9 + 12 + 4 = 25`.
2. **Atajo:** `x·z = 1·3 + 2·1 = 5`, y `5² = 25`.

Mismo resultado sin construir `φ`. Eso es el **kernel trick**. El kernel polinomial general es `(γ·x·z + coef0)^degree`.

El **RBF** es `K(x, z) = exp(−γ·‖x − z‖²)`. Con `γ = 0.5`:

| Distancia | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Similitud | 1.000 | 0.607 | 0.135 | 0.011 |

Se puede leer así: cada vector soporte emite una influencia a su alrededor, positiva o negativa según su clase. La predicción suma esas influencias, ponderadas por lo que aprendió, más un intercepto. `gamma` fija el alcance.

```python
import numpy as np

x, z = np.array([1.0, 2.0]), np.array([3.0, 1.0])

def phi(a):
    return np.array([a[0]**2, np.sqrt(2) * a[0] * a[1], a[1]**2])

print(round(float(phi(x) @ phi(z)), 6), (x @ z) ** 2)   # los dos dan 25
for distancia in (0, 1, 2, 3):
    print(distancia, round(float(np.exp(-0.5 * distancia**2)), 3))
```

### 4. Tres kernels sobre las medias lunas

```python
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

X, y = make_moons(n_samples=1000, noise=0.2, random_state=42)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)

def probar(nombre, **parametros):
    modelo = make_pipeline(StandardScaler(), SVC(**parametros)).fit(X_tr, y_tr)
    print(f"{nombre:16s} train {modelo.score(X_tr, y_tr):.3f}  "
          f"test {modelo.score(X_te, y_te):.3f}  "
          f"soportes {modelo[-1].n_support_.sum()}")

probar("lineal", kernel="linear")
probar("polinomial 3", kernel="poly", degree=3, coef0=1)
probar("rbf", kernel="rbf")
```

El lineal queda en `0.855` de test; polinomial y RBF llegan a `0.980`. La diferencia con el lineal es de 12.5 puntos en este caso.

### 5. `gamma` y `C`

```python
for gamma, C in [(0.01, 1), (1, 1), (100, 1), (1, 0.01), (1, 100)]:
    probar(f"g={gamma} C={C}", gamma=gamma, C=C)
```

| `gamma` | `C` | Train | Test | Vectores soporte (de 800) |
|---|---|---|---|---|
| 0.01 | 1 | 0.865 | 0.845 | 320 |
| 1 | 1 | 0.971 | 0.990 | 110 |
| 100 | 1 | 0.984 | 0.970 | 632 |
| 1 | 0.01 | 0.911 | 0.920 | 687 |
| 1 | 100 | 0.976 | 0.985 | 64 |

![Fronteras de SVM RBF sobre medias lunas con gamma bajo, medio y alto](img/gamma.svg)

- **`gamma` bajo:** influencias amplias, frontera casi recta, subajuste.
- **`gamma` alto:** cada soporte influye solo muy cerca; la frontera se ciñe a los puntos y aparecen islas.
- **`C` bajo:** muchas violaciones permitidas, por eso muchos soportes.

Fijate en la columna de soportes: hay muchos tanto con `gamma` alto como con `C` bajo. «Muchos vectores soporte» no diagnostica por sí solo sobreajuste.

Los dos parámetros interactúan, así que se buscan **juntos**, en escala logarítmica y con el escalador dentro del pipeline:

```python
from sklearn.model_selection import GridSearchCV

busqueda = GridSearchCV(
    make_pipeline(StandardScaler(), SVC()),
    {"svc__C": [0.1, 1, 10, 100], "svc__gamma": [0.01, 0.1, 1, 10]},
    cv=5).fit(X_tr, y_tr)                     # el test no participa
print(busqueda.best_params_, round(float(busqueda.best_score_), 4))
print(round(float(busqueda.score(X_te, y_te)), 3))
```

Elige `C = 0.1` y `gamma = 10`, con `0.9675` en validación cruzada y `0.980` en test. Es menos que el `0.990` de `gamma = 1, C = 1`, pero no cambies la elección por eso: sería ajustar mirando el test, y un punto de 200 ejemplos son dos casos. En cambio, sí hay algo para revisar: el ganador cae en **los bordes** de la grilla (el menor `C` y el mayor `gamma`), así que conviene ampliarla.

### Diagnóstico y cuándo usarlo

| Síntoma | Qué probar |
|---|---|
| Train y validación bajos | Subir `gamma` o `C` |
| Train mucho mayor que validación | Bajar `gamma` o `C` |
| Resultado pobre con columnas de escalas distintas | Escalar dentro del pipeline |
| Mejor valor en un borde de la grilla | Ampliar la grilla |
| `fit` demasiado lento | Menos filas, o aproximar el kernel con `Nystroem` |

**Cuándo sí:** datasets chicos o medianos, con fronteras curvas y features numéricas. **Cuándo no:** cientos de miles de filas, porque el costo de entrenamiento crece más que linealmente y predecir exige comparar con todos los soportes. Si una recta funciona igual de bien, quedate con el modelo lineal. Para probabilidades, calibrá (**clase 076**).

En la **clase 079** el margen se usa para regresión: se busca un tubo que contenga la mayoría de los puntos.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con `x = (1, 1)` y `z = (2, 0)`, ¿cuánto da `(x·z)²`?
2. ¿Cuánto vale el RBF de un punto consigo mismo?
3. Train `1.00` y validación `0.70`. ¿Hacia dónde movés `gamma`?
4. ¿Por qué escalar antes del kernel RBF?

**Respuestas**

1. `x·z = 2`, así que `4`.
2. `1`, para cualquier `gamma`.
3. Hacia abajo; revisá también un `C` menor.
4. Porque usa distancias: la columna de mayor escala las dominaría.

### Ideas para llevarte

- Una frontera lineal en otro espacio puede ser curva en el tuyo.
- El kernel calcula productos internos sin crear las columnas.
- `gamma` fija el alcance; `C`, la tolerancia a violaciones.
- Se ajustan juntos y con validación cruzada.

## 📖 Definiciones y características

**Kernel trick**
: Truco matemático que reemplaza el producto interno `φ(x)·φ(x')` en el espacio expandido por una función `K(x, x')` calculable directamente en el espacio original. Permite trabajar en espacios de dimensión infinita (RBF) sin materializarlos. Requisito: `K` debe ser definida positiva (**condición de Mercer**).

**Kernel RBF (Gaussian)**
: `K(x, x') = exp(-γ · ||x - x'||²)`. Mide similitud por distancia: 1 si `x = x'`, → 0 cuando se alejan. Equivale a un feature map infinito-dimensional. Default razonable cuando no sabés qué kernel usar.

**`gamma` (γ)**
: Inverso del ancho del kernel RBF. **γ alto** → cada punto influye solo en su vecindad inmediata → frontera muy ondulada → **overfitting**. **γ bajo** → influencia amplia → frontera suave → **underfitting**. En sklearn: `gamma='scale'` (default) = `1 / (n_features · X.var())`.

**Kernel polinomial**
: `K(x, x') = (γ · x·x' + coef0)^degree`. Captura interacciones hasta orden `degree`. `coef0` controla el peso de los términos de orden alto vs bajo. Típicamente `degree=2` o `3`; más alto suele overfittear.

**Kernel sigmoid**
: `K(x, x') = tanh(γ · x·x' + coef0)`. Rara vez supera a RBF en la práctica; se mantiene por razones históricas (similitud con redes neuronales).

**Complejidad O(n²)–O(n³)**
: `SVC` resuelve un QP cuadrático sobre los `n` ejemplos. En la práctica, libsvm escala **entre O(n²) y O(n³)** según la fracción de support vectors. Para >50k–100k filas: usar `LinearSVC` (si es lineal) o `SGDClassifier(loss='hinge')`.

**Condición de Mercer**
: Para que una función `K` sea un kernel válido, su matriz de Gram `[K(xᵢ, xⱼ)]` debe ser **semidefinida positiva** para cualquier conjunto finito de puntos. RBF, polinomial y lineal la cumplen; sigmoid solo bajo ciertos parámetros.

**`C` (regularización)**
: Inverso del parámetro de regularización L2. **C alto** → poca tolerancia a violaciones del margen → margen estrecho, posible overfit. **C bajo** → margen amplio, más violaciones permitidas, modelo más simple.

## 📂 Dataset / recursos

- `sklearn.datasets.make_moons(n_samples=500, noise=0.15)` — clásico no lineal.
- `sklearn.datasets.make_circles(n_samples=500, noise=0.1, factor=0.4)` — radial puro, ideal para mostrar RBF.

## 🧪 Ejercicios

**1.** **Lineal falla.** Entrená `SVC(kernel='linear')` sobre `make_moons`. Reportá accuracy y graficá la frontera. Mostrá visualmente que es inadecuada.

**2.** **Polynomial kernel.** `SVC(kernel='poly', degree=3, coef0=1, C=5)` sobre `moons`. Comparar accuracy y forma de la frontera vs lineal.

**3.** **RBF kernel.** `SVC(kernel='rbf', gamma=5, C=1)` sobre `circles`. Variar `gamma ∈ {0.1, 1, 10, 100}` con el mismo `C` y graficar las 4 fronteras lado a lado.

**4.** **Grid search 2D.** `GridSearchCV` sobre `gamma ∈ {0.01, 0.1, 1, 10}` × `C ∈ {0.1, 1, 10, 100}` con `cv=5` sobre `moons`. Reportar el mejor par y matriz de scores como heatmap.

**5.** **Pipeline con StandardScaler.** SVMs son sensibles a escala. Armá `Pipeline([('sc', StandardScaler()), ('svc', SVC(kernel='rbf'))])` y comparar accuracy con y sin scaler en un dataset con features de magnitudes muy distintas.

## 📝 Homework verificable

Notebook con `make_moons(n_samples=1000, noise=0.2)`. Train/test split 80/20. Entrenar tres modelos: (a) `SVC(kernel='linear')`, (b) `SVC(kernel='poly', degree=3)`, (c) `SVC(kernel='rbf')` con `gamma` y `C` tuneados vía `GridSearchCV(cv=5)`. Reportar accuracy en test de los tres y graficar las tres fronteras de decisión en una grilla 1×3.

**Criterio de aceptación:** El modelo RBF tuneado supera al lineal en al menos **+10 puntos** de accuracy. El notebook incluye el heatmap de `GridSearchCV` y las tres fronteras visualizadas.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| **Usar `SVC` en datasets >100k filas** y que el `.fit()` no termine | Complejidad O(n²)–O(n³). **Fix**: si el problema es lineal, `LinearSVC` (O(n)); si no, `SGDClassifier(loss='hinge')` o aproximar el kernel con `Nystroem` / `RBFSampler`. |
| Accuracy pésima sin escalar features | RBF y polinomial dependen de distancias. Una feature de magnitud 1000 domina. **Fix**: siempre `StandardScaler` antes de `SVC`. |
| `gamma` alto da 100% en train y 60% en test | Overfitting clásico: γ alto = frontera ondulada que memoriza. **Fix**: bajar `gamma`, usar `GridSearchCV` con `cv`. |
| `SVC(kernel='poly', degree=10)` tarda eternidades | Polinomios de alto grado explotan numéricamente y agregan support vectors. **Fix**: rara vez `degree > 3` ayuda; preferir RBF. |
| No setear `random_state` y resultados irreproducibles | Suele ser el split o el orden de los folds; en `SVC`, `random_state` solo influye con `probability=True`. **Fix**: fijá `random_state=42` en el split. |

## ❓ Preguntas frecuentes

**❓ ¿RBF o polynomial?**

Si no sabés nada del problema: **RBF** (default robusto, un solo hiperparámetro relevante `gamma`). Polynomial conviene si tenés razones para creer que las interacciones son de **orden bajo y fijo** (ej. features físicas que se multiplican). RBF tiende a ganar en benchmarks tabulares.

**❓ ¿Qué pasa si γ → 0 en RBF?**

El kernel tiende a constante y todos los puntos parecen casi iguales. Con `C` fijo, el modelo subajusta y tiende a predecir la clase mayoritaria.

**❓ ¿Cuántos support vectors es "muchos"?**

No hay un umbral universal. Muchos vectores soporte pueden venir de clases solapadas, de un `C` bajo (subajuste) o de un `gamma` muy alto; diagnosticá comparando train y validación. Más soportes hacen más lenta la predicción.

**❓ ¿Por qué `gamma='scale'` y no `'auto'`?**

`'scale'` = `1 / (n_features · X.var())` — tiene en cuenta la varianza de los datos, robusto a escala. `'auto'` = `1 / n_features` (default viejo, deprecado conceptualmente). Usá `'scale'` o un valor explícito tuneado.

**❓ ¿Puedo usar SVM kernelizada con 1M de filas?**

**No con `SVC`**. Alternativas: (a) `LinearSVC` si el problema es separable linealmente tras feature engineering; (b) `Nystroem` + `LinearSVC` para aproximar RBF en O(n); (c) `SGDClassifier(loss='hinge')`; (d) cambiar de modelo (Gradient Boosting suele ganar en tabular grande).

## 🔗 Referencias

- Géron, **cap. 5** — *Nonlinear SVM Classification* y *The Kernel Trick*.
- [sklearn — SVC](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.SVC.html)
- [sklearn — RBF kernel intuition](https://scikit-learn.org/1.8/auto_examples/svm/plot_rbf_parameters.html)
- [sklearn — Kernel approximation (Nystroem)](https://scikit-learn.org/1.8/modules/kernel_approximation.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-078-svm-no-lineal-kernel-polinomial-rbf-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-078-svm-no-lineal-kernel-polinomial-rbf-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 079 — SVM para regresión (SVR)](../079-svm-para-regresion/README.md)
