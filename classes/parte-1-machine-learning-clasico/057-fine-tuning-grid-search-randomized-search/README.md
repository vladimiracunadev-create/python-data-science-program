# Clase 057 — Fine-tuning: grid search y randomized search

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 2**. ⏱️ Duración estimada: **70 min**.
> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno deje de tunear hiperparámetros "a ojo" y use búsquedas sistemáticas con validación cruzada — `GridSearchCV` cuando el espacio es chico y discreto, `RandomizedSearchCV` cuando es grande o continuo — integradas dentro de un `Pipeline` para evitar data leakage del preprocesamiento.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Distinguir** parámetros entrenados (pesos del modelo) de **hiperparámetros** (los que vos fijás antes del fit).
2. **Configurar `GridSearchCV`** con `param_grid`, `cv`, `scoring`, `n_jobs=-1` y leer `best_params_` / `best_estimator_` / `cv_results_`.
3. **Usar `RandomizedSearchCV`** con `param_distributions` (scipy.stats: `randint`, `uniform`, `loguniform`) y `n_iter` para presupuestar trials.
4. **Integrar HPO dentro de un `Pipeline`** usando claves del tipo `'step__hparam'` para tunear preprocesamiento + modelo juntos.
5. **Decidir grid vs random vs bayesiano** según tamaño del espacio, costo por fit y continuidad de los hiperparámetros.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Hiperparámetros vs parámetros | El error conceptual #1 al arrancar con sklearn. |
| 2 | `param_grid` y `scoring` | Definís el espacio y la métrica que querés maximizar — pesa más que el modelo. |
| 3 | `cv` y `n_jobs=-1` | CV honesto + paralelismo gratis sobre todos los cores. |
| 4 | `GridSearchCV` | Producto cartesiano completo. Garantiza encontrar el mejor del grid; muere combinatorialmente. |
| 5 | `RandomizedSearchCV` con distribuciones (`randint`, `loguniform`) | Muestrea `n_iter` puntos; gana cuando pocos hparams importan. |
| 6 | Pipelines + HPO con sintaxis `step__hparam` | Evita leakage del scaler/imputer al hacer CV. |
| 7 | Inspeccionar `cv_results_` | DataFrame con todos los trials; sirve para decidir si refinar el grid. |

## 📌 Versión profundizada — 2026

El tema moderno que antes vivía como complemento dentro de esta clase ahora tiene su(s) clase(s) propia(s) con patrón completo, ejercicios y homework:

- 👉 [Clase 058 — Optuna y HPO bayesiano dedicado](../058-optuna-bayesian-hpo-dedicado/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Parámetro | Número que el modelo aprende en `fit`, como un peso. |
| Hiperparámetro | Número que fijás antes de `fit`, como `C` en una SVM. |
| Fold | Una de las partes en que se divide el train para validar. |
| Candidato | Una combinación concreta de hiperparámetros. |
| Score de CV | Promedio de la métrica en los folds de validación. |

**Recorrido de la lección:** el problema → grilla a mano → grilla en código → búsqueda aleatoria → fugas de información → diagnóstico → práctica.

### El problema y la intuición

Un mismo algoritmo puede rendir muy bien o muy mal según cómo lo configures. Probar valores sueltos y quedarte con el que "se ve mejor" en test tiene dos fallas: no sabés qué dejaste sin probar y, además, terminás ajustando el modelo al test.

Pensá en una radio con dos perillas. **Grid search** marca posiciones fijas en cada perilla y prueba todos los cruces. **Randomized search** prueba posiciones al azar dentro de un rango. En los dos casos, el "oído" que juzga cada posición es la validación cruzada sobre el train.

### El mecanismo, con números chicos

Supongamos 2 valores de `C`, 2 de `gamma` y 3 folds. Hay `2 × 2 = 4` candidatos y `4 × 3 = 12` entrenamientos. Estos son scores inventados solo para seguir la cuenta:

| Candidato | Fold 1 | Fold 2 | Fold 3 | Promedio |
|---|---|---|---|---|
| A | 0.80 | 0.82 | 0.84 | 0.82 |
| B | 0.90 | 0.88 | 0.86 | 0.88 |
| C | 0.95 | 0.75 | 0.85 | 0.85 |
| D | 0.84 | 0.84 | 0.87 | 0.85 |

Gana **B** por promedio. Con `refit=True` se hace un entrenamiento más, el número 13, con B sobre todo el train. Mirá además C y D: mismo promedio, pero C varía mucho más entre folds.

El costo crece multiplicando. Cinco hiperparámetros con 6 valores cada uno son `6⁵ = 7.776` candidatos; con 5 folds, `38.880` entrenamientos.

### Grid search en código

```python
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42)   # el test se aparta ya

modelo = make_pipeline(StandardScaler(), SVC())          # el escalado viaja con el modelo
cv = StratifiedKFold(5, shuffle=True, random_state=42)   # mismos folds para comparar
grilla = {"svc__C": [0.1, 1, 10], "svc__gamma": [0.001, 0.01, 0.1]}

busqueda = GridSearchCV(modelo, grilla, cv=cv).fit(X_train, y_train)
print(busqueda.best_params_)
print(round(busqueda.best_score_, 4))
print(busqueda.cv_results_["mean_test_score"].reshape(3, 3).round(3))
print(round(busqueda.cv_results_["std_test_score"][busqueda.best_index_], 4))
```

Son 9 candidatos y 45 entrenamientos, más el reentrenamiento final.

![Mapa de accuracy media de validación cruzada para las nueve combinaciones de C y gamma](img/grilla-cv.svg)

El mejor promedio es 0.9742, con `C = 10` y `gamma = 0.001`. La desviación entre folds del ganador es 0.0087, así que las celdas que quedan a pocas milésimas son prácticamente un empate. Además, el ganador está en el **borde** de la grilla: conviene ampliar el rango (`C = 100`, `gamma = 0.0001`) antes de dar la búsqueda por cerrada.

### Búsqueda aleatoria con el mismo presupuesto

```python
from scipy.stats import loguniform
from sklearn.model_selection import RandomizedSearchCV

rangos = {"svc__C": loguniform(1e-2, 1e3),       # uniforme en el exponente
          "svc__gamma": loguniform(1e-4, 1e0)}
azar = RandomizedSearchCV(modelo, rangos, n_iter=9, cv=cv,
                          random_state=42).fit(X_train, y_train)
print(round(azar.best_params_["svc__C"], 1), round(azar.best_params_["svc__gamma"], 5))
print(round(azar.best_score_, 4))
```

Con 9 candidatos, igual que la grilla, el azar obtiene 0.9695, un poco **menos** que 0.9742. No está garantizado que gane. Su ventaja es otra: la grilla probó solo 3 valores distintos de cada hiperparámetro y el azar probó 9.

![Puntos probados por grid search y por randomized search en escala logarítmica](img/grid-vs-random.svg)

Si un hiperparámetro casi no influye, la grilla gasta entrenamientos repitiendo los mismos pocos valores del que sí importa. Se usa `loguniform` porque pasar de 0.001 a 0.01 es un cambio tan grande como pasar de 0.1 a 1.

Sobre la regla de los "60 intentos": si cada intento es independiente, la probabilidad de que al menos uno caiga en el 5 % mejor del espacio muestreado es `1 − 0.95⁶⁰ ≈ 0.954`. Habla del espacio que **vos definiste**: si el rango está mal elegido, no te salva.

### Evaluar una sola vez

```python
print(round(busqueda.score(X_test, y_test), 4))   # se mira al final, una vez
```

Da 0.979. No uses este número para volver a ajustar la grilla: dejaría de ser una estimación honesta. Y `best_score_` suele ser algo optimista, porque es el máximo entre varios candidatos medidos en los mismos folds. Para estimar el procedimiento completo se usa validación cruzada anidada.

### Diagnóstico y cuándo usar cada una

- **El mejor valor cae en un borde:** extendé el rango.
- **Todos los candidatos empatan:** ese hiperparámetro no mueve la métrica; revisá features o modelo.
- **Train muy alto y validación baja** (pedí `return_train_score=True`): hay overfitting.
- **Preprocesaste antes de la búsqueda:** el fold de validación influyó en la media o la imputación. Meté el paso en el `Pipeline`.
- **Usá grid** con pocos valores discretos; **random** con rangos continuos o muchas dimensiones.
- **No busques** todavía si no tenés un baseline ni una métrica elegida.

Ninguna de las dos aprende de los intentos anteriores. La **clase 058** agrega justamente eso con Optuna.

### Practicá antes de los ejercicios

1. ¿Cuántos entrenamientos hace una grilla de `4 × 5` con `cv=3` y `refit=True`?
2. ¿Por qué el scaler va dentro del `Pipeline`?
3. Si el mejor `C` es el mayor de la lista, ¿qué hacés?
4. ¿Por qué no se elige el candidato mirando el test?

**Respuestas**

1. `4 × 5 × 3 = 60`, más 1 reentrenamiento: **61**.
2. Para que en cada fold se ajuste solo con la parte de entrenamiento.
3. Ampliar el rango hacia arriba y volver a buscar con CV.
4. Porque el test pasaría a ser parte del ajuste y su score saldría optimista.

### Ideas para llevarte

- Buscar es proponer candidatos y juzgarlos con CV sobre el train.
- La grilla es exhaustiva solo dentro de lo que escribiste.
- El azar explora más valores distintos por hiperparámetro.
- El preprocesamiento aprendido va dentro del `Pipeline`.
- El test se usa al final y una sola vez.

## 📖 Definiciones y características

**Hiperparámetro**
: Parámetro que vos fijás *antes* del entrenamiento y que el `fit` no aprende. Ej.: `max_depth`, `C`, `n_estimators`. Distinto de los parámetros aprendidos (pesos, splits del árbol).

**`GridSearchCV(estimator, param_grid, cv, scoring, n_jobs)`**
: Evalúa el **producto cartesiano** de `param_grid` con CV. Total de fits = ∏ |valores| × `cv`. Determinista y exhaustivo dentro del grid.

**`RandomizedSearchCV(estimator, param_distributions, n_iter, cv, scoring)`**
: Muestrea `n_iter` combinaciones de las distribuciones. Acepta tanto listas (como grid) como distribuciones scipy (`randint`, `uniform`, `loguniform`). Gana cuando algunos hparams son irrelevantes.

**`param_distributions`**
: Dict `{'hparam': distribución_o_lista}`. Para escalas tipo learning rate o `C` de SVM, usá `loguniform(1e-4, 1e0)` — random uniforme en log-space, no lineal.

**`refit=True` (default)**
: Tras encontrar la mejor combinación, re-entrena el estimador sobre **todo** el train set con esos hparams. Por eso `best_estimator_` viene listo para predecir.

**`best_params_`**
: Dict con la combinación ganadora.

**`best_estimator_`**
: El modelo ya re-entrenado en train completo. Es el que usás para `.predict()` en test.

**`scoring`**
: Métrica a maximizar. Strings como `'accuracy'`, `'f1'`, `'neg_root_mean_squared_error'` (negados porque sklearn **maximiza** siempre). También callables custom con `make_scorer`.

**`cv_results_`**
: Dict-of-arrays con todos los trials: parámetros, score de cada fold (`split0_test_score`, …), su media y desvío entre folds (`mean_test_score`, `std_test_score`) y tiempos. Lo cargás en un DataFrame para decidir si refinar.

## 📂 Dataset / recursos

`fetch_california_housing()` de sklearn (mismo que viene usando Géron en cap. 2). Para los ejercicios con clasificación, `load_breast_cancer()`.

## 🧪 Ejercicios

**1.** **GridSearchCV sobre `RandomForestRegressor`.** California Housing. `param_grid` con `n_estimators ∈ {50, 100, 200}` y `max_features ∈ {4, 6, 8}`. `cv=5`, `scoring='neg_root_mean_squared_error'`, `n_jobs=-1`. Reportá `best_params_` y RMSE en test.

**2.** **RandomizedSearchCV con distribuciones.** Mismo dataset, ahora con `n_estimators=randint(50, 500)`, `max_features=randint(2, 8)`, `min_samples_leaf=randint(1, 20)`. `n_iter=30`. Compará tiempo y score vs el grid del ej. 1.

**3.** **Pipeline + HPO.** Construí `Pipeline([('scaler', StandardScaler()), ('svr', SVR())])`. Tuneá `svr__C` con `loguniform(1e-1, 1e3)` y `svr__gamma` con `loguniform(1e-4, 1e-1)`. Mostrá por qué meter el `StandardScaler` afuera del CV sería data leakage.

**4.** **Inspección de `cv_results_`.** Cargá `search.cv_results_` en un DataFrame, ordenalo por `mean_test_score` y plotteá score vs `n_estimators`. ¿Hay meseta? ¿Vale subir más?

**5.** **Optuna sobre el mismo problema.** Repetí el ej. 2 pero con Optuna (`n_trials=30`, `TPESampler`, `MedianPruner`). Compará score final y tiempo con `RandomizedSearchCV`. Mostrá `study.best_params` y un plot de `optuna.visualization.plot_optimization_history`. (Optuna se explica en la clase 058; este ejercicio es un adelanto.)

## 📝 Homework verificable

Notebook que: (a) baseline con `RandomForestRegressor` sin tunear; (b) `GridSearchCV` con grid chico (≤27 combos); (c) `RandomizedSearchCV` con `n_iter=30` y distribuciones log; (d) Optuna con `n_trials=30` y `MedianPruner`; (e) tabla comparativa con RMSE en test, tiempo de búsqueda y mejor combinación de cada método.

**Criterio de aceptación:** los tres métodos (grid/random/Optuna) se comparan contra el baseline; si alguno no lo mejora, se informa y se discute por qué. La tabla final tiene RMSE_test, segundos y `best_params`. El `Pipeline` se usa en todos para evitar leakage del scaler.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `ValueError: Invalid parameter 'C' for estimator Pipeline` | Estás pasando `'C'` pero dentro de un Pipeline hay que prefijar con el nombre del step. **Fix**: `'svr__C'` (doble underscore). |
| `GridSearchCV` tarda eternidades | Producto cartesiano explotó. **Fix**: pasá a `RandomizedSearchCV` con `n_iter` acotado, o a `HalvingRandomSearchCV`, o a Optuna. |
| RMSE de CV mucho mejor que en test | Data leakage: aplicaste `StandardScaler.fit()` o `SimpleImputer.fit()` sobre **todo** X antes del CV. **Fix**: meté el preprocesamiento dentro del `Pipeline` para que `fit` se haga por fold. |
| `ImportError: cannot import name 'HalvingGridSearchCV'` | Sigue siendo experimental en sklearn. **Fix**: `from sklearn.experimental import enable_halving_search_cv  # noqa` **antes** del import del estimador. |
| `scoring='rmse'` tira `ValueError: 'rmse' is not a valid scoring value` | sklearn no tiene `'rmse'` directo; maximiza siempre. **Fix**: usá `scoring='neg_root_mean_squared_error'` y acordate de que el "mejor" será el menos negativo. |

## ❓ Preguntas frecuentes

**❓ ¿GridSearch, RandomSearch u Optuna?**

Regla de bolsillo: **espacio chico y discreto (≤50 combos)** → Grid, te asegura el óptimo del grid. **Espacio mediano o con hparams continuos** → Random con `loguniform` para los que viven en escala log. **Cada fit cuesta caro (XGBoost grande, red neuronal) o el espacio es enorme** → Optuna con TPE + MedianPruner. Para producción seria hoy, Optuna es default.

**❓ ¿Cuántos `n_iter` en RandomizedSearchCV?**

Bergstra & Bengio (2012) mostraron que la búsqueda aleatoria rinde bien cuando pocos hparams dominan. Además, por probabilidad básica, con **60 trials independientes** hay más de 95% de chance de que al menos uno caiga en el 5% mejor del espacio que definiste. Empezá con 30-60 y subí si `cv_results_` muestra que el top-N todavía mejora.

**❓ ¿`n_jobs=-1` en el search o en el modelo?**

Si lo ponés en los dos, se pelean por los cores. **Recomendación**: `n_jobs=-1` en el search (paraleliza folds × candidatos) y `n_jobs=1` dentro del estimador. Para modelos que ya paralelizan internamente y son rápidos (RandomForest chico), a veces es al revés — medilo.

**❓ ¿`cv=5` o `cv=10`?**

`cv=5` es el sweet spot por costo/varianza. `cv=10` baja un poco la varianza pero duplica tiempo. Para datasets chicos (≤1k filas), `cv=10` o incluso LOO. Para datasets grandes, `cv=3` ya alcanza.

**❓ ¿Tuneo sobre train y evalúo sobre test, o necesito un set de validación aparte?**

Con CV adentro de `GridSearchCV` ya tenés validación honesta sobre folds del train. **Test set se toca una sola vez al final**, con el `best_estimator_` ya elegido. Si vas a hacer muchas iteraciones de exploración manual encima, dejá un set de validación separado para no contaminar test.

## 🔗 Referencias

- Géron, **cap. 2** § *Fine-Tune Your Model*.
- [sklearn — `GridSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.GridSearchCV.html)
- [sklearn — `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.RandomizedSearchCV.html)
- [sklearn — Successive Halving (experimental)](https://scikit-learn.org/1.8/modules/grid_search.html#successive-halving-user-guide)
- [Optuna docs](https://optuna.readthedocs.io/) — TPE, pruners, dashboard.
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-057-fine-tuning-grid-search-randomized-search-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-057-fine-tuning-grid-search-randomized-search-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 058 — Optuna y HPO bayesiano dedicado](../058-optuna-bayesian-hpo-dedicado/README.md)
