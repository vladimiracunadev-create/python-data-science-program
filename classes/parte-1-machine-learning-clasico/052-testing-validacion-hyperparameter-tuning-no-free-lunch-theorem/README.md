# Clase 052 — Testing, validación, hyperparameter tuning, no free lunch theorem

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 2** + sklearn user guide. ⏱️ Duración estimada: **70 min**.
> 🎚️ **Nivel:** Básico-Intermedio

---

## 🎯 Objetivo

Que el alumno entienda **cómo medir generalización sin engañarse** — separar train/val/test correctamente, usar cross-validation para estimar performance con poca varianza, tunear hiperparámetros con `GridSearchCV` / `RandomizedSearchCV`, y aceptar el *no free lunch theorem*: ningún modelo gana en todos los datasets.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Separar** un dataset en train/validation/test y justificar por qué el test no se toca hasta el final.
2. **Aplicar** `KFold` y `StratifiedKFold` con `cross_val_score` para estimar generalización.
3. **Tunear hiperparámetros** con `GridSearchCV` y `RandomizedSearchCV`, leyendo `cv_results_`.
4. **Reconocer** cuándo `KFold` rompe (datos temporales, grupos) y elegir el splitter correcto.
5. **Explicar** el no free lunch theorem y por qué siempre conviene comparar varios modelos.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Train / validation / test split | Test es sagrado: una sola medición al final. |
| 2 | `KFold` y `StratifiedKFold` | Estima generalización con menos varianza que un hold-out único. |
| 3 | `cross_val_score` y `cross_validate` | Una línea, K mediciones y su dispersión. |
| 4 | `GridSearchCV` vs `RandomizedSearchCV` | Grid es exhaustivo, random escala mejor en espacios grandes. |
| 5 | Pipeline + CV (evitar leakage del scaler) | Fitear el scaler dentro del fold, nunca afuera. |
| 6 | No free lunch theorem | Ningún algoritmo domina en todo dataset — siempre comparar. |


## 📌 Versión profundizada — 2026

El tema moderno que vivía como complemento dentro de esta clase ahora tiene clase propia dedicada con patrón completo, ejercicios y homework:

- 👉 [Clase 053 — Validación temporal: TimeSeriesSplit, walk-forward, blocking](../053-validacion-temporal-timeseries-walk-forward/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Train | Datos con los que el modelo aprende sus parámetros. |
| Validación | Datos para **elegir** entre opciones. |
| Test | Datos apartados para **estimar** el resultado final. |
| Hiperparámetro | Ajuste que se fija antes de entrenar, como `C` en un SVM. |
| Fold | Cada una de las K partes en que se divide el conjunto de desarrollo. |
| Leakage | Información que se cuela en el entrenamiento y no estaría disponible al predecir. |

**Recorrido de la lección:** el problema → analogía → CV a mano → medir en código → tuning → no free lunch → diagnóstico → práctica.

### 1. El problema

Querés saber cuánto va a acertar el modelo con datos que todavía no existen. Lo único que tenés son datos que ya existen. Y cada vez que mirás un resultado para decidir algo, ese conjunto deja de ser "nuevo": lo estás usando para construir el modelo.

### 2. La intuición

Pensá en un examen. Los ejercicios de la guía son el **train**; los simulacros, con los que decidís qué estudiar más, son la **validación**; el examen real es el **test**. Si conseguís el examen antes y practicás con él, la nota sube, pero ya no dice cuánto sabés.

![Los datos se dividen en desarrollo y test; el desarrollo se reparte en cinco folds que se turnan como validación](img/particiones.svg)

### 3. Cross-validation a mano

Con 6 filas (`A` a `F`) y 3 folds:

| Vuelta | Entrena con | Valida con | Accuracy supuesta |
|---|---|---|---|
| 1 | C D E F | A B | 0.8 |
| 2 | A B E F | C D | 0.9 |
| 3 | A B C D | E F | 1.0 |

(Las accuracies son inventadas, solo para hacer la cuenta.) La media es `(0.8 + 0.9 + 1.0) / 3 = 0.9` y el desvío poblacional `√((0.01 + 0 + 0.01) / 3) ≈ 0.082`. Cada fila sirve para validar **exactamente una vez**. Los tres modelos se descartan: la CV evalúa un *procedimiento*; después se reentrena con todo el desarrollo.

### 4. Un solo corte vs cross-validation

```python
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_breast_cancer(return_X_y=True)
# el test se aparta ahora y no se vuelve a mirar hasta el final
X_dev, X_test, y_dev, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)

pipe = make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000))

unicos = []
for semilla in range(10):     # diez particiones train/validación distintas
    a, b, c, d = train_test_split(X_dev, y_dev, test_size=0.2, stratify=y_dev, random_state=semilla)
    unicos.append(pipe.fit(a, c).score(b, d))
print(f"hold-out: entre {min(unicos):.3f} y {max(unicos):.3f}")

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scores = cross_val_score(pipe, X_dev, y_dev, cv=cv)
print("folds:", scores.round(3))
print(f"CV: {scores.mean():.3f} ± {scores.std():.3f}")
```

![Diez resultados de hold-out con distintas semillas frente a los cinco folds de la validación cruzada](img/holdout-vs-cv.svg)

Cambiando solo la semilla, el hold-out va de 0.978 a 1.000: quien tenga suerte puede anunciar un modelo "perfecto". La CV resume 5 mediciones: 0.978 ± 0.010. Ese ± describe cuánto varían los folds; **no es un intervalo de confianza**, porque los folds comparten datos de entrenamiento. La estabilidad viene de promediar, no de que cada fold por separado sea menos ruidoso.

`StratifiedKFold` mantiene en cada fold la proporción de clases. El `Pipeline` hace que el escalador calcule media y desvío solo con el train de cada vuelta.

### 5. Tuning: elegir sin tocar el test

`GridSearchCV` prueba todas las combinaciones, cada una con CV, y al final reentrena la ganadora con todo el desarrollo.

```python
from sklearn.model_selection import GridSearchCV
from sklearn.svm import SVC

busqueda = GridSearchCV(
    make_pipeline(StandardScaler(), SVC()),        # el scaler se ajusta dentro de cada fold
    {"svc__C": [0.1, 1, 10], "svc__gamma": [0.001, 0.01, 0.1]},
    cv=cv,
)
busqueda.fit(X_dev, y_dev)                         # 9 combinaciones x 5 folds
print(busqueda.best_params_, round(busqueda.best_score_, 3))
print("test (una sola vez):", round(busqueda.score(X_test, y_test), 3))
```

Son 9 combinaciones × 5 folds = 45 entrenamientos, más 1 final. El 0.976 es el **mejor de 9** números ruidosos, así que tiende a ser optimista: elegiste el máximo. El 0.982 del test es la estimación que no participó de la elección (con 114 filas, un caso vale casi 0.009, así que tampoco lo leas con tres decimales de precisión).

Si querés estimar la calidad del procedimiento completo de tuning sin gastar el test, usá **CV anidada**: `cross_val_score(busqueda, X_dev, y_dev, cv=5)`, donde la búsqueda se repite dentro de cada fold externo.

`RandomizedSearchCV` prueba un número fijo de combinaciones al azar: conviene cuando hay muchos hiperparámetros o rangos continuos.

### 6. No free lunch, en pequeño

Dos problemas sintéticos de regresión y dos modelos:

```python
from sklearn.datasets import make_friedman1, make_regression
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge

problemas = {"lineal": make_regression(300, 10, noise=10, random_state=0),
             "no lineal": make_friedman1(300, noise=1, random_state=0)}
for nombre, (A, b) in problemas.items():
    for m in (Ridge(), RandomForestRegressor(random_state=0)):
        r2 = cross_val_score(m, A, b, cv=5).mean()
        print(f"{nombre:10s} {type(m).__name__:22s} R² {r2:.3f}")
```

| Problema | Ridge | Random forest |
|---|---|---|
| Relación lineal | 0.997 | 0.710 |
| Relación no lineal (`friedman1`) | 0.691 | 0.770 |

El ganador cambia con el problema. El teorema de Wolpert es más fuerte y más abstracto (promedia sobre todos los problemas posibles, sin suponer nada de ellos); esto es solo una ilustración. La consecuencia práctica: compará familias distintas, incluido un baseline.

### 7. Diagnóstico y cuándo usar cada cosa

- **Muchos datos y modelo caro:** un hold-out grande alcanza.
- **Datos moderados:** CV de 5 o 10 folds.
- **Folds muy distintos entre sí:** pocos datos, subgrupos mal repartidos o casos extremos.
- **Filas del mismo paciente o cliente:** `GroupKFold`, para que no queden de los dos lados.
- **Datos con orden temporal:** no barajes. Es el tema de la **clase 053**, la que sigue.
- **Resultado sospechosamente alto:** buscá duplicados, columnas que revelan la respuesta o preprocesamiento ajustado antes del corte.

### Practicá antes de los ejercicios

1. Una grilla de 4 × 3 valores con 5 folds, ¿cuántos entrenamientos hace con `refit=True`?
2. Mirás el test, cambiás una feature y volvés a medir. ¿Qué es ahora ese conjunto?
3. ¿Por qué `best_score_` suele ser optimista?
4. ¿Qué tiene de malo escalar `X` completo antes de `cross_val_score`?

**Respuestas**

1. `12 × 5 + 1 = 61`.
2. Un conjunto de validación: ya participó en una decisión.
3. Porque es el máximo entre varias estimaciones con ruido.
4. La media y el desvío incluyen las filas de validación de cada fold: es leakage.

### Ideas para llevarte

- Train aprende, validación elige, test informa.
- La CV promedia varios cortes y muestra la dispersión.
- Todo preprocesamiento que aprende de los datos va dentro del `Pipeline`.
- El mejor puntaje de una búsqueda no es una evaluación independiente.
- No hay modelo ganador por defecto.

## 📖 Definiciones y características

**Train / validation / test split**
: Train entrena, validation tunea hiperparámetros, test se mira **una sola vez al final**. Proporciones típicas: 60/20/20 o 70/15/15. En CV el val se reemplaza por los K folds, pero el test queda igualmente intocable.

**Cross-validation (CV)**
: Estimar generalización promediando K mediciones rotando qué fold es val. Reduce varianza vs un hold-out único. Costo: K veces más entrenamientos.

**Hold-out**
: Una sola partición train/val. Rápido pero ruidoso — con datasets chicos la métrica depende mucho de qué muestras cayeron en val.

**Hyperparameter**
: Configuración del modelo que **no se aprende del data** (ej. `max_depth`, `C`, `learning_rate`). Se tunea en validation, nunca en test.

**Generalization gap**
: Diferencia entre score en train y score en val/test. Gap grande = overfitting. Gap chico pero score bajo = underfitting.

**No free lunch theorem (Wolpert, 1996)**
: Promediado sobre **todos los problemas posibles**, ningún algoritmo de ML es mejor que otro. En la práctica: no hay un "mejor modelo" universal; siempre hay que comparar (linear, RF, GBM, etc.) sobre tu dataset específico.

**Leak temporal**
: Cuando el train contiene información que en producción no estaría disponible al momento de predecir (típicamente, datos del futuro respecto al target). Mata silenciosamente proyectos de forecasting.

## 📂 Dataset / recursos

- `sklearn.datasets.load_breast_cancer` para CV estratificado.
- `sklearn.datasets.fetch_california_housing` para tuning con `GridSearchCV`.
- Serie sintética con `np.cumsum(np.random.randn(500))` para `TimeSeriesSplit`.

## 🧪 Ejercicios

**1.** **Hold-out vs CV.** Sobre `breast_cancer`, comparar el score de un único `train_test_split` (varios `random_state`) vs `cross_val_score(cv=5)`. Mostrar cuánto cambia el hold-out entre seeds y compararlo con el promedio de la CV.

**2.** **StratifiedKFold.** Con un target desbalanceado 90/10, comparar `KFold` vs `StratifiedKFold` mirando la proporción de la clase minoritaria en cada fold.

**3.** **GridSearchCV en pipeline.** `Pipeline([('scaler', StandardScaler()), ('svc', SVC())])` + `GridSearchCV` sobre `C` y `gamma`. Verificar que el scaler se fitea dentro de cada fold (no leakage).

**4.** **RandomizedSearchCV.** Mismo problema que (3) pero con `RandomizedSearchCV(n_iter=30)` y distribuciones (`scipy.stats.loguniform`). Comparar tiempo y `best_score_`.

**5.** **TimeSeriesSplit.** Generar serie con tendencia + ruido. Aplicar `TimeSeriesSplit(n_splits=5)` y entrenar `Ridge` con features lag-1, lag-7. Reportar score por fold. Repetir con `KFold(shuffle=True)` y mostrar que el score se infla artificialmente (leakage temporal).

## 📝 Homework verificable

Notebook que sobre `california_housing`: (a) split 80/20 train/test con `random_state=42`; (b) `GridSearchCV(cv=5)` con `RandomForestRegressor` sobre `n_estimators ∈ {100, 300}` y `max_depth ∈ {None, 10, 20}`; (c) reportar `best_params_` y `best_score_`; (d) evaluar el mejor modelo **una sola vez** sobre test; (e) comparar contra un baseline `DummyRegressor(strategy='mean')`.

**Criterio de aceptación:** El test se evalúa una única vez al final del notebook. El RF supera al baseline en R² al menos por 0.4. `cv_results_` queda exportado a CSV.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Score de CV altísimo pero en producción se cae | Leakage. **Fix:** scaler/encoder dentro del `Pipeline`, nunca fiteado antes del split. Si es serie temporal, usar `TimeSeriesSplit`. |
| Usar `KFold` con datos temporales y obtener R² inflado | Estás "viendo el futuro". **Fix:** `TimeSeriesSplit` (+ `gap` si hay autocorrelación). |
| `GridSearchCV` tarda horas | Espacio de búsqueda demasiado grande. **Fix:** `RandomizedSearchCV` o `HalvingGridSearchCV`. Reducir grid con criterio (loguniform para `C`, `alpha`). |
| Mirar el test set varias veces para "ajustar" | Estás haciendo overfitting del test → la métrica final ya no es honesta. **Fix:** dejar el test cerrado hasta el último día. Para iterar, usar CV sobre train. |
| Folds con clase minoritaria ausente (`ValueError: only one class present`) | `KFold` random en target desbalanceado. **Fix:** `StratifiedKFold`. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo `TimeSeriesSplit` en lugar de `KFold`?**

Siempre que haya **orden temporal con sentido predictivo**: forecasting, logs, sensores, transacciones, métricas de negocio. Si las observaciones son intercambiables (tabular cross-sectional, ej. clasificar imágenes independientes), `KFold`/`StratifiedKFold` está bien. Regla mecánica: si tu target depende del tiempo y predecís hacia adelante, `TimeSeriesSplit`.

**❓ ¿`GridSearchCV` o `RandomizedSearchCV`?**

Grid si tenés ≤ ~50 combinaciones y querés exhaustividad. Random a partir de espacios grandes (>100 combos) o cuando hay hiperparámetros continuos (`C`, `alpha`, `learning_rate`): con 30-60 iteraciones random llegás cerca del óptimo con una fracción del costo (resultado teórico de Bergstra & Bengio 2012).

**❓ ¿K=5 o K=10 en KFold?**

K=5 es el default razonable (buen compromiso varianza/costo). K=10 cuando el dataset es chico y necesitás más muestras por fold. K=N (LOOCV) casi nunca: costo absurdo y varianza alta.

**❓ ¿Por qué importa el no free lunch theorem en la práctica?**

Porque te recuerda no quedarte con un solo modelo "favorito". Para cualquier dataset nuevo, comparar al menos: un baseline tonto (`Dummy`), un lineal (`Ridge`/`LogReg`), un árbol ensamble (`RandomForest`/`GradientBoosting`). El que gane depende del problema, no de tu intuición previa.

**❓ ¿Puedo usar `cross_val_score` y después GridSearch sobre el mismo set?**

Sí, pero eso no es CV anidada: el puntaje de la configuración elegida tiende a ser optimista. Lo correcto cuando querés **estimar la performance del proceso de tuning**: `cross_val_score(GridSearchCV(...), X_train, y_train, cv=outer_cv)`. CV externa evalúa, CV interna tunea. Caro pero honesto.

## 🔗 Referencias

- Géron, *Hands-On ML*, **cap. 2** — End-to-End ML Project (sección "Better Evaluation Using Cross-Validation").
- [sklearn — Cross-validation user guide](https://scikit-learn.org/1.8/modules/cross_validation.html)
- [sklearn — `TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
- [sklearn — `GridSearchCV` / `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/grid_search.html)
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
- Wolpert (1996), *The Lack of A Priori Distinctions Between Learning Algorithms*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 053 — Validación temporal: TimeSeriesSplit, walk-forward, blocking](../053-validacion-temporal-timeseries-walk-forward/README.md)
