# Clase 055 — Feature Engineering avanzado: target encoding + MICE imputation

> Parte: **1 — Machine Learning Clásico** · Fuente: Micci-Barreca (2001) target encoding + Van Buuren (2018) *Flexible Imputation of Missing Data*. ⏱️ Duración estimada: **85 min**.
> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Dominar **feature engineering moderno** más allá de one-hot y `SimpleImputer`: **target encoding** con regularización + cross-validation (evita leakage), **KNNImputer** y **IterativeImputer (MICE)** para imputación multivariada inteligente, y **category_encoders** library para codificaciones modernas (CatBoost, James-Stein, hashing).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Aplicar **target encoding** con CV (no leak): `sklearn.preprocessing.TargetEncoder(cv=5, smooth=10.0)`.
- Aplicar **KNNImputer**: imputa basado en vecinos.
- Aplicar **IterativeImputer (MICE)** de sklearn — predice cada feature con modelo de las demás.
- Decidir entre métodos: SimpleImputer (baseline), KNN (correlaciones locales), MICE (multivariada).
- Reconocer leakage en target encoding y evitarlo con CV interno.

## 🗺️ Temas

- Target encoding clásico + smoothing bayesiano.
- Leak en target encoding sin CV: features ven sus propios targets.
- KNNImputer (sklearn): nearest neighbors por filas.
- IterativeImputer / MICE: estima cada feature con regresión.
- category_encoders: CatBoost, James-Stein, target, hashing.
- Pipeline-safe imputation.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Cardinalidad | Cantidad de valores distintos de una categoría. |
| Target encoding | Reemplazar cada categoría por un resumen de `y` en esa categoría. |
| Smoothing | Acercar al promedio global las categorías con pocas filas. |
| Cross fitting | Codificar cada fila con estadísticas de **otras** filas. |
| Imputación univariada | Rellenar mirando solo la columna con el hueco. |
| Imputación multivariada | Rellenar usando también las demás columnas. |
| AUC | Calidad del ordenamiento: 0.5 es azar y 1 es perfecto. |

**Recorrido de la lección:** el problema → target encoding a mano → el leakage en código → imputación → MICE → diagnóstico → práctica.

### 1. El problema

Una columna `ciudad` con 500 valores genera 500 columnas con one-hot, casi todas en cero. Y rellenar un hueco con la media ignora todo lo que las otras columnas cuentan sobre esa fila.

### 2. Target encoding a mano

La idea: reemplazar "ciudad" por "qué fracción de esa ciudad compró". Es como puntuar un restaurante: una sola reseña de 5 estrellas no convence tanto como cien. Con smoothing `m`:

`código = (suma de y en la categoría + m · promedio global) / (n + m)`

Con promedio global 0.5 y `m = 10`:

| Categoría | Filas `n` | Compras | Promedio crudo | Código suavizado |
|---|---|---|---|---|
| A | 1 | 1 | 1.00 | `(1 + 5) / 11 = 0.545` |
| B | 100 | 90 | 0.90 | `(90 + 5) / 110 = 0.864` |

A tiene una sola fila y apenas se mueve del promedio; B tiene evidencia y casi conserva su valor. Esta es la forma con `m` fijo; `smooth="auto"` de scikit-learn y la librería `category_encoders` calculan el peso de otra manera.

### 3. La trampa: cada fila mira su propia respuesta

El promedio de A usa la `y` de la misma fila que después se quiere predecir. En categorías chicas, el código es casi la respuesta disfrazada. El **cross fitting** lo evita: parte el train en folds y codifica cada fold con lo aprendido en los demás.

![Cross fitting: cada bloque se codifica con promedios calculados en los otros bloques](img/cross-fitting.svg)

Para verlo sin ambigüedad, generamos una situación donde **no hay nada que aprender**: `ciudad` e `y` son azar independiente.

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import TargetEncoder

rng = np.random.default_rng(42)
ciudad = rng.integers(0, 500, 2000).reshape(-1, 1)    # 500 categorías, unas 4 filas cada una
y = rng.integers(0, 2, 2000)                          # azar puro: no hay NADA que aprender
c_tr, c_te, y_tr, y_te = train_test_split(ciudad, y, test_size=0.5, random_state=42)

enc = TargetEncoder(smooth=0.001, cv=5, random_state=42)   # casi sin smoothing
mal = enc.fit(c_tr, y_tr).transform(c_tr)             # cada fila usa su propio y
bien = enc.fit_transform(c_tr, y_tr)                  # cross fitting: usa los otros folds
prueba = enc.transform(c_te)

for nombre, train in [("fit + transform", mal), ("fit_transform", bien)]:
    m = LogisticRegression().fit(train, y_tr)
    print(f"{nombre:16s} AUC train {roc_auc_score(y_tr, m.predict_proba(train)[:, 1]):.3f}"
          f"  AUC test {roc_auc_score(y_te, m.predict_proba(prueba)[:, 1]):.3f}")
```

![AUC en train y test con una codificación que filtra la respuesta frente a una codificación con cross fitting](img/leakage.svg)

Con `fit` seguido de `transform`, el AUC de train es 0.864 sobre puro ruido. En test cae a 0.519, cerca del azar. Con `fit_transform`, el train marca 0.504 y no promete lo que no hay. Exageramos el efecto con `smooth=0.001`; más smoothing lo atenúa, pero no reemplaza al cross fitting.

En scikit-learn, `fit(X, y).transform(X)` **no** equivale a `fit_transform(X, y)`. Dentro de un `Pipeline` el entrenamiento usa `fit_transform` y la predicción usa `transform`, que es justo lo que querés. En datos temporales, además, los códigos deben salir solo del pasado: el cross fitting con folds ordinarios no lo garantiza.

### 4. Imputar usando las otras columnas

Si falta el peso de una persona pero conocés su altura, es razonable no rellenarlo con el peso promedio de todos.

- **`SimpleImputer`:** un mismo valor (media o mediana) para todos los huecos de la columna.
- **`KNNImputer`:** promedia ese dato en las filas más parecidas.
- **`IterativeImputer`:** ajusta un modelo que predice cada columna con huecos a partir de las otras, y repite.

Ejemplo a mano: supongamos que en las filas completas se cumple `peso = altura − 100`, con peso medio 70. Para alguien de 180 cm sin peso, la media propone 70; una regresión sobre la altura propone 80.

```python
from sklearn.experimental import enable_iterative_imputer  # noqa: F401 - habilita MICE
from sklearn.impute import IterativeImputer, KNNImputer, SimpleImputer

rng = np.random.default_rng(0)
a = rng.normal(0, 1, 1000)
b = 2 * a + rng.normal(0, 0.5, 1000)          # b depende de a
real = np.c_[a, b]
huecos = rng.random(1000) < 0.3
roto = real.copy()
roto[huecos, 1] = np.nan                      # borramos el 30 % de b

for imp in (SimpleImputer(), KNNImputer(n_neighbors=5), IterativeImputer(random_state=0)):
    lleno = imp.fit_transform(roto)
    error = np.sqrt(np.mean((lleno[huecos, 1] - real[huecos, 1]) ** 2))
    print(f"{type(imp).__name__:17s} RMSE {error:.2f}  desvío de b {lleno[:, 1].std():.2f}")
print(f"desvío real de b {real[:, 1].std():.2f}")
```

| Método | RMSE en los huecos | Desvío de `b` tras imputar |
|---|---|---|
| Media | 1.94 | 1.76 |
| KNN (5) | 0.56 | 2.04 |
| Iterativo | 0.52 | 2.04 |

El desvío real es 2.05. La media, además de errar más, **encoge** la variable. Podemos medir el error porque borramos los datos a propósito; en un caso real, la forma de evaluar es ver si mejora el modelo final por CV.

![Valores imputados con la media, en una línea horizontal, y con el imputador iterativo, siguiendo la relación entre las dos columnas](img/imputacion.svg)

### 5. Sobre MICE

MICE (*imputación multivariada por ecuaciones encadenadas*) se usa para generar **varias** versiones completas de los datos, analizar cada una y combinar los resultados, de modo que se refleje la incertidumbre. `IterativeImputer` está inspirado en MICE, pero por defecto devuelve **una sola** imputación. Para predicción suele alcanzar; para inferencia estadística, no equivale.

Todos estos imputadores se ajustan en train, dentro del pipeline. El valor imputado es una estimación, no el dato recuperado.

### 6. Diagnóstico y cuándo usarlos

- **Pocas categorías:** one-hot, simple y sin riesgo de leakage por `y`.
- **Muchas categorías:** target encoding con cross fitting.
- **AUC de train muy superior al de validación:** revisá cómo se codificó.
- **Columnas relacionadas:** vale probar KNN o iterativo. Si no hay relación, no aportan.
- **KNN:** escalá antes, porque se basa en distancias; se encarece con muchas filas.
- **El hueco puede informar algo** (por ejemplo, quién decide no declarar ingresos): agregá un indicador de faltante. Ningún imputador adivina por sí solo por qué faltan los datos.

En la **clase 056** comparamos modelos ya con los datos preparados.

### Practicá antes de los ejercicios

1. Con global 0.2, `m = 10`, `n = 10` y 8 positivos, ¿cuál es el código?
2. ¿Qué valor recibe una categoría que no apareció en train?
3. ¿Por qué el AUC de train 0.864 era imposible de sostener?
4. ¿Cuándo `IterativeImputer` no mejora a la media?

**Respuestas**

1. `(8 + 2) / 20 = 0.5`.
2. El promedio global del train.
3. No había relación real: el modelo leía la respuesta filtrada en la feature.
4. Cuando las otras columnas no informan sobre la que tiene huecos.

### Ideas para llevarte

- Target encoding comprime muchas categorías en una columna.
- Smoothing frena categorías raras; cross fitting evita que cada fila se mire a sí misma.
- La media distorsiona la dispersión.
- Imputar usando relaciones ayuda solo si existen.
- Elegí por validación, con todo dentro del pipeline.

## 📖 Definiciones y características

- **Target encoding**: reemplazar categoría con su mean target. Con smoothing: combina con global mean.
- **Smoothing**: `enc = (n·mean_cat + k·global) / (n + k)` — protege categorías raras.
- **CV target encoding**: cada fold usa encoding fitted en otros folds → sin leakage.
- **KNNImputer**: para cada NaN, promedia k vecinos en feature space.
- **MICE**: imputación múltiple por ecuaciones encadenadas. `IterativeImputer` se inspira en ella, pero por defecto devuelve una sola imputación.
- **CatBoostEncoder**: variant de target encoding sin necesitar CV (ordering trick).

## 📂 Dataset / recursos

- `fetch_openml('credit-g')` o California Housing con NaN inyectados.
- Librerías: `category_encoders` (`pip install category_encoders`), `scikit-learn`, `pandas`.

## 🧪 Ejercicios

1. **Target encoding leak**: encoding sobre train+test → métrica inflada. Mostrar.
2. **Target encoding con CV**: `sklearn.preprocessing.TargetEncoder(cv=5, smooth=10)` dentro de pipeline. Sin leak.
3. **CatBoost encoder**: alternativa sin CV. Comparar performance.
4. **KNNImputer**: con dataset con NaN, imputar con k=5; comparar contra SimpleImputer (mean).
5. **MICE**: `IterativeImputer(estimator=BayesianRidge(), max_iter=10)` (antes importá `enable_iterative_imputer` desde `sklearn.experimental`). Comparar.

## 📝 Homework verificable

Sobre credit-g con NaN sintéticos (10 % de missing en 3 columnas):

1. Pipeline 1: SimpleImputer + OneHot + LogReg.
2. Pipeline 2: KNNImputer + TargetEncoder(CV) + LogReg.
3. Pipeline 3: MICE + CatBoostEncoder + LogReg.
4. Comparar accuracy + tiempo.

**Criterio de aceptación**: se informa AUC y accuracy de los tres pipelines con la misma CV, se explica el resultado (aunque no superen al baseline) y no hay target leakage.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Target encoding fitted sobre `X` completo → AUC infladísimo | Leak. **Fix**: `TargetEncoder` dentro de pipeline + CV externo. |
| MICE con `max_iter=2` poco convergente | **Fix**: 10-20 iterations. |
| KNNImputer lento con N grande | O(N²) en distancia. **Fix**: KNN con `n_neighbors=5` solo si N < 100k. |
| Smoothing=0 sobre categoría con n=1 | Encoding = ese 1 target → overfit. **Fix**: smoothing ≥ 5. |
| OneHot para 10k+ categorías | Curse of dimensionality. **Fix**: target encoding o hashing. |

## ❓ Preguntas frecuentes

**❓ Target encoding mejor que one-hot?**

Para alta cardinalidad (> 50 categorías), sí — mucho. Para baja, comparable o peor.

**❓ MICE o KNN?**

MICE mejor con features correlated (predice con modelo). KNN mejor con clusters locales. Probar.

**❓ Smoothing value?**

Empírico — 5-30 típicamente. Más smoothing = más conservador hacia global mean.

**❓ category_encoders integrado en sklearn?**

No, lib externa. sklearn tiene `TargetEncoder` desde 1.3, pero `category_encoders` tiene más options.

**❓ Para tree-based (XGBoost)?**

Mucho menos crítico — los árboles manejan categóricas razonable. Pero target encoding ayuda con cardinalidad alta.

## 🔗 Referencias

- Micci-Barreca (2001), *A Preprocessing Scheme for High-Cardinality Categorical Attributes*.
- Van Buuren (2018), *Flexible Imputation of Missing Data* (libro gratuito).
- [category_encoders docs](https://contrib.scikit-learn.org/category_encoders/).
- [`sklearn IterativeImputer`](https://scikit-learn.org/1.8/modules/generated/sklearn.impute.IterativeImputer.html).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-055-feature-engineering-avanzado-target-encoding-mice-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-055-feature-engineering-avanzado-target-encoding-mice-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 056 — Selección y entrenamiento de modelo](../056-seleccion-y-entrenamiento-de-modelo/README.md)
