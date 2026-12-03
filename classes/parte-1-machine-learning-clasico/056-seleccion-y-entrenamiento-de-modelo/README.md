# Clase 056 — Selección y entrenamiento de modelo

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 2** § *Select and Train a Model*.
> ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno entrene varios modelos baseline sobre un dataset de regresión (el notebook usa `load_diabetes` de scikit-learn, sin descargas), los compare con **cross-validation** en vez de un único split, identifique sub/overfitting con **learning curves**, y elija el candidato más prometedor para pasar a fine-tuning — sin malgastar tiempo afinando un modelo que no tiene techo.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Entrenar baselines** (`LinearRegression`, `DecisionTreeRegressor`, `RandomForestRegressor`) sobre `X` e `y` de `load_diabetes`.
2. **Evaluar con `cross_val_score`** usando K-Fold y `scoring='neg_root_mean_squared_error'` en vez de un solo train/test.
3. **Leer learning curves** para diagnosticar bias vs varianza (underfitting vs overfitting).
4. **Comparar modelos** con media ± desvío de los folds y decidir cuál merece HPO.
5. **Persistir el modelo elegido** con `joblib.dump(...)` para retomarlo en la próxima clase.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Entrenar baseline `LinearRegression` y medir RMSE en train | Punto de comparación honesto. Si el lineal ya está bien, no hace falta un bosque. |
| 2 | `DecisionTreeRegressor` con RMSE = 0 en train | Caso canónico de overfitting; te enseña a no confiar en el train score. |
| 3 | `cross_val_score(..., cv=10, scoring='neg_root_mean_squared_error')` | Estimación robusta de error de generalización sin tocar el test set. |
| 4 | `RandomForestRegressor` y comparación con los anteriores | Baseline fuerte en tabular; suele ganar antes de pensar en HPO. |
| 5 | `learning_curve` — train vs validation score vs tamaño de muestra | Diagnóstico visual de bias/varianza. |
| 6 | `validation_curve` — score vs un hiperparámetro | Antesala del grid search de la clase siguiente. |
| 7 | Decidir cuándo pasar a HPO vs cuándo seguir feature-engineering | Criterio de corte; evita el agujero del tuning prematuro. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Baseline | Referencia simple que cualquier modelo debe superar. |
| Error de train | Error sobre las mismas filas usadas para ajustar. |
| Error de CV | Promedio del error sobre filas que cada modelo no vio. |
| Folds pareados | Comparar dos modelos sobre exactamente las mismas particiones. |
| Learning curve | Error de train y validación según la cantidad de filas. |

**Recorrido de la lección:** el problema → comparación a mano → cuatro candidatos → comparación fold a fold → learning curves → decisión → práctica.

### 1. El problema

Hay muchos algoritmos y tiempo limitado. Antes de ajustar hiperparámetros conviene saber **cuáles merecen** ese esfuerzo. Es como una audición: todos tocan la misma pieza, en las mismas condiciones, antes de decidir a quién se le dan clases.

### 2. Un ejemplo a mano

RMSE de dos modelos en tres folds:

| Fold | Modelo A | Modelo B | B − A |
|---|---|---|---|
| 1 | 50 | 48 | −2 |
| 2 | 60 | 63 | +3 |
| 3 | 55 | 57 | +2 |
| Media | 55 | 56 | +1 |

A tiene menor media, pero B gana en el fold 1. Los dos suben y bajan juntos: el fold 2 es difícil para ambos. Por eso se mira la **diferencia fold a fold**, que descuenta la dificultad común.

### 3. Cuatro candidatos

Usamos `load_diabetes` (442 filas, incluido en scikit-learn). El objetivo es una medida de progresión de la enfermedad, no dinero.

```python
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import root_mean_squared_error
from sklearn.model_selection import KFold, cross_val_score
from sklearn.tree import DecisionTreeRegressor

X, y = load_diabetes(return_X_y=True)
modelos = {"media": DummyRegressor(),
           "lineal": LinearRegression(),
           "árbol": DecisionTreeRegressor(random_state=42),
           "random forest": RandomForestRegressor(n_estimators=100, random_state=42)}
cv = KFold(n_splits=10, shuffle=True, random_state=42)   # los mismos folds para todos

resultados = {}
for nombre, m in modelos.items():
    train = root_mean_squared_error(y, m.fit(X, y).predict(X))
    s = -cross_val_score(m, X, y, cv=cv, scoring="neg_root_mean_squared_error")
    resultados[nombre] = s
    print(f"{nombre:14s} train {train:5.1f}   CV {s.mean():5.1f} ± {s.std():.1f}")
```

| Modelo | RMSE train | RMSE CV | Lectura |
|---|---|---|---|
| Media | 77.0 | 77.0 ± 6.1 | El piso a superar |
| Lineal | 53.5 | 54.9 ± 3.7 | Train y CV cercanos |
| Árbol sin límite | 0.0 | 83.6 ± 6.4 | Memoriza; peor que la media |
| Random forest | 21.8 | 58.1 ± 5.2 | Gran brecha: sobreajusta |

Dos lecciones. El árbol tiene error de train cero y, en datos no vistos, es el peor. Y el modelo más complejo **no** ganó: acá el lineal supera al bosque con sus valores por defecto. Eso no prueba que haya un error en tus features; con pocas filas y relaciones cercanas a lineales, es un resultado posible y normal.

### 4. ¿La diferencia es consistente?

```python
dif = resultados["random forest"] - resultados["lineal"]   # fold contra fold
print(dif.round(1))
print(f"diferencia media {dif.mean():.1f}; el bosque gana en {(dif < 0).sum()} de 10 folds")
```

![RMSE por fold de la regresión lineal y del random forest sobre las mismas diez particiones](img/folds-pareados.svg)

Una diferencia positiva significa que el bosque erró más. Gana en 3 de los 10 folds (uno de ellos por menos de 0.05) y en promedio pierde por 3.2 puntos. Es evidencia a favor del lineal, no una prueba definitiva: los folds comparten datos de entrenamiento y otra semilla daría otros números. Cuando dos modelos quedan cerca, repetí la CV (`RepeatedKFold`) o preferí el más simple.

Fijar el mismo objeto `cv` para todos es lo que permite esta comparación.

### 5. Learning curves: ¿qué le falta a cada uno?

```python
from sklearn.model_selection import learning_curve

for nombre in ("lineal", "random forest"):
    tam, tr, va = learning_curve(modelos[nombre], X, y, cv=cv, train_sizes=[0.15, 0.4, 1.0],
                                 scoring="neg_root_mean_squared_error",
                                 shuffle=True, random_state=42)
    for n, a, b in zip(tam, -tr.mean(axis=1), -va.mean(axis=1)):
        print(f"{nombre:14s} n={n:3d}  train {a:5.1f}  validación {b:5.1f}")
```

![Curvas de aprendizaje de la regresión lineal y del random forest: error de train y de validación según la cantidad de filas](img/curvas.svg)

| Modelo | Train (397 filas) | Validación (397 filas) | Diagnóstico |
|---|---|---|---|
| Lineal | 53.4 | 54.9 | Curvas juntas: más filas del mismo tipo aportarían poco |
| Random forest | 21.8 | 58.5 | Brecha grande: variance alta |

La validación del bosque con 397 filas (58.5) difiere un poco del 58.1 anterior: `learning_curve` con `shuffle=True` reordena las filas de train, y el bosque es sensible a ese orden.

Para el **lineal**, mejorar probablemente pida features nuevas o transformaciones. "Probablemente", porque parte del error puede ser ruido que ninguna feature disponible explique. Para el **bosque**, lo natural es frenar la complejidad (`min_samples_leaf`, `max_features`); más datos también podría ayudar, aunque en el último tramo la validación casi no se mueve.

### 6. Decidir

1. Descartá lo que no supera claramente al baseline.
2. Compará CV con la misma métrica y los mismos folds; el train sirve solo para diagnosticar.
3. Considerá también tiempo de entrenamiento, latencia e interpretabilidad.
4. Pasá a tuning **dos o tres** candidatos, no solo el ganador por defecto: un bosque sin ajustar puede mejorar bastante.
5. Guardá el modelo con `joblib` junto con la versión de las librerías. Cargá solo archivos de confianza: abrirlos puede ejecutar código.

El preprocesamiento que aprende de los datos va dentro del `Pipeline` que le pasás a la CV; preparar todo de antemano y reutilizar esa matriz filtra información entre folds.

**Cuándo no alcanza esto:** si hay grupos repetidos o fechas, elegí el splitter adecuado (clases 052 y 053). Y no midas el test para elegir entre candidatos.

En la **clase 057** buscamos hiperparámetros para los modelos que quedaron en carrera.

### Practicá antes de los ejercicios

1. `cross_val_score` devuelve `-54.9` con `neg_root_mean_squared_error`. ¿Cuál es el RMSE?
2. Train 0 y CV 83.6: ¿qué diagnosticás?
3. ¿Por qué usar los mismos folds para ambos modelos?
4. ¿Qué probás primero si train y validación son altos y casi iguales?

**Respuestas**

1. 54.9. El signo se invierte porque en sklearn un score mayor es mejor.
2. Overfitting severo.
3. Para que la diferencia refleje a los modelos y no qué filas le tocaron a cada uno.
4. Mejores features o un modelo más expresivo, sin descartar que sea ruido.

### Ideas para llevarte

- Siempre empezá con un baseline.
- El error de train no sirve para elegir.
- Mirá media, dispersión y diferencia fold a fold.
- La learning curve orienta el siguiente paso.
- Más complejo no significa mejor.

## 📖 Definiciones y características

**Baseline model**
: Modelo simple (lineal, árbol corto, dummy) contra el cual se compara cualquier modelo más complejo. Que un Random Forest no le gane a `LinearRegression` es un resultado posible: no prueba por sí solo que fallen las features.

**`cross_val_score(estimator, X, y, cv, scoring)`**
: Parte los datos en `cv` folds disjuntos; entrena `cv` veces, cada vez con todos menos uno, evalúa en el que quedó afuera y devuelve un array de scores. En sklearn, **scoring siempre es "más alto es mejor"** — por eso para RMSE se usa `neg_root_mean_squared_error` (negado) y después se invierte el signo.

**`scoring`**
: String que selecciona la métrica. Para regresión: `'neg_root_mean_squared_error'`, `'neg_mean_absolute_error'`, `'r2'`. Para clasificación: `'accuracy'`, `'f1'`, `'roc_auc'`. La lista completa está en [Scoring parameter](https://scikit-learn.org/1.8/modules/model_evaluation.html#scoring-parameter).

**Learning curve**
: Gráfico de score (train y validation) en función del **tamaño del training set**. Diagnostica: brecha grande train ↔ val = overfitting (varianza alta); ambas curvas bajas y juntas = underfitting (bias alto); ambas convergen alto = modelo OK.

**Validation curve**
: Gráfico de score (train y validation) en función de un **hiperparámetro** (`max_depth`, `n_estimators`, etc.). Te muestra a ojo el rango interesante antes de tirar un grid search.

**Model card**
: Documento corto (markdown, una página) que registra: dataset, features, modelo, métricas en CV, hiperparámetros, fecha, supuestos y limitaciones. Práctica de Google/Hugging Face. Te salva cuando volvés al proyecto 3 meses después.

**`joblib.dump` / `joblib.load`**
: Serialización optimizada para objetos sklearn (matrices NumPy grandes). Preferido sobre `pickle` puro. Convención: `modelo.pkl` o `modelo.joblib`.

## 📂 Dataset / recursos

El notebook usa el dataset **Diabetes** de scikit-learn (`load_diabetes`) — un problema de regresión que viene incluido en la librería, **sin descargas ni conexión**. Conceptualmente equivale al flujo de California Housing de las clases 054-055 (mismo objetivo: comparar modelos baseline de regresión con un `X`/`y` ya preparado); se eligió `load_diabetes` para que la clase sea 100 % autocontenida y ejecutable offline.

## 🧪 Ejercicios

**1.** **Baseline lineal.** Entrená `LinearRegression()` sobre `X`, predecí sobre los primeros 5 ejemplos, compará con los `y` reales. Calculá RMSE sobre todo el train. Esperá un valor cercano a **53.5** (unidades del target, no dinero).

**2.** **Árbol que memoriza.** Entrená `DecisionTreeRegressor(random_state=42)` sin restringir profundidad. Calculá RMSE sobre train. Vas a obtener **0** (o casi). Discutí en una celda markdown por qué eso **no** significa que el modelo sea bueno.

**3.** **Cross-validation honesto.** Corré `cross_val_score(tree, X_prepared, y, scoring='neg_root_mean_squared_error', cv=10)`. Reportá media y desvío del RMSE (recordá negar el signo). Compará con el lineal evaluado con el mismo `cv=10`.

**4.** **Random Forest.** Entrená `RandomForestRegressor(n_estimators=100, random_state=42)` y evaluá con CV de 10 folds. Con `cv=10` esperá cerca de **58**, peor que el lineal (cerca de **54**). Hacé una tabla markdown con los 3 modelos: media ± desvío.

**5.** **Learning curve.** Usá `sklearn.model_selection.learning_curve` sobre el Random Forest con `train_sizes=np.linspace(0.1, 1.0, 5)`. Plotteá train_score y val_score vs tamaño. Diagnosticá: ¿alta varianza, alto bias, o convergencia?

## 📝 Homework verificable

Notebook que: (a) entrene los 3 baselines sobre `X`; (b) corra CV de 10 folds para cada uno y guarde los arrays de scores; (c) genere una tabla comparativa con `RMSE media`, `RMSE desvío`, `tiempo de fit`; (d) elija el modelo más prometedor con justificación de 3 líneas en markdown; (e) plottee la learning curve del elegido; (f) serialice el modelo entrenado en `models/modelo_baseline.pkl` con `joblib.dump`.

**Criterio de aceptación:** El árbol sin límite aparece con RMSE-CV peor que el lineal y el Random Forest, y la elección se justifica con RMSE-CV (con estos datos gana el lineal). El archivo `.pkl` se puede recargar con `joblib.load` y predice sin errores sobre los primeros 5 ejemplos de `X`.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Reporto el RMSE como un número enorme positivo viniendo de `cross_val_score` | Olvidaste que sklearn devuelve **scores negados** (`neg_root_mean_squared_error`). **Fix**: `rmse = -scores` o `rmse = np.sqrt(-scores)` si usaste `neg_mean_squared_error`. |
| Decision tree con RMSE = 0 en train y lo declaro ganador | Estás midiendo en el mismo set en que entrenó. **Fix**: usá `cross_val_score` o un hold-out, nunca el RMSE de train para comparar modelos. |
| `cross_val_score` tarda eternidad con Random Forest y `cv=10` | Cada fold reentrena el bosque entero. **Fix**: bajá a `cv=5` mientras iterás, y `n_jobs=-1` para paralelizar. |
| Learning curve plana en train y val ambas bajas | Underfitting. **Fix**: no es problema de datos — el modelo es muy simple o las features no informan. Sumá features o subí complejidad. |
| Hago `cross_val_score` sobre el `X` crudo (sin pipeline) y los scores son terribles | Te salteaste el preprocessing. **Fix**: pasale el `Pipeline` completo, no el estimador final solo. Así el CV preprocesa **dentro** de cada fold y evita data leakage. |

## ❓ Preguntas frecuentes

**❓ ¿Por qué CV de 10 y no un train/test split?**

Un solo split te da **un solo número** con varianza alta — podés tener mala/buena suerte con esa partición. CV te da 10 números: media + desvío. Si el desvío entre folds es grande, el modelo es inestable y un score puntual miente.

**❓ ¿`neg_root_mean_squared_error` o `neg_mean_squared_error`?**

`neg_root_mean_squared_error` está disponible desde sklearn 0.22 y te devuelve directo el RMSE negado. Si tu versión es vieja, usá `neg_mean_squared_error` y aplicá `np.sqrt(-scores)` a mano.

**❓ ¿Cuándo dejo de probar baselines y paso a HPO?**

Cuando el mejor baseline ya le saca margen claro al segundo, y la learning curve muestra que más datos no van a mover la aguja. Si seguís en bias alto, antes de HPO sumá features o subí la familia de modelo.

**❓ ¿Sirve mirar el RMSE de train?**

Sí, pero solo como **diagnóstico**, no como métrica de selección. Train bajo + val alto = overfitting. Train alto + val alto = underfitting. La métrica que ranquea modelos es siempre la de validation (o CV).

**❓ ¿Cuál es la diferencia entre `learning_curve` y `validation_curve`?**

`learning_curve` varía **el tamaño del training set** (¿necesito más datos?). `validation_curve` varía **un hiperparámetro** con N fijo (¿qué `max_depth` conviene?). Las dos comparten el formato train-vs-val pero responden preguntas distintas.

## 🔗 Referencias

- Géron, **cap. 2** § *Select and Train a Model* + § *Better Evaluation Using Cross-Validation*.
- [sklearn `cross_val_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_score.html)
- [sklearn `learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html)
- [sklearn Scoring parameter](https://scikit-learn.org/1.8/modules/model_evaluation.html#scoring-parameter)
- [Model Cards for Model Reporting (Mitchell et al., 2019)](https://arxiv.org/abs/1810.03993)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-056-seleccion-y-entrenamiento-de-modelo-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-056-seleccion-y-entrenamiento-de-modelo-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 057 — Fine-tuning: grid search y randomized search](../057-fine-tuning-grid-search-randomized-search/README.md)
