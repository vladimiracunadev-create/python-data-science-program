# Clase 054 — Proyecto end-to-end: visión, datos, exploración, preparación

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 2** (California Housing). ⏱️ Duración estimada: **90 min**.
> 🎚️ **Nivel:** Básico-Intermedio

---

## 🎯 Objetivo

Que el alumno recorra la primera mitad de un proyecto de ML real de punta a punta: framear el problema en términos de negocio, conseguir los datos, hacer un EDA honesto, separar train/test sin contaminarse, y dejar el pipeline de preparación (limpieza, encoding, scaling) listo para entrenar — todo sobre el dataset California Housing del capítulo 2 de Géron.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Framear el problema** en términos de negocio: tipo de tarea (regresión/clasificación), métrica, baseline.
2. **Hacer un EDA reproducible**: `describe`, `info`, `hist`, `corr`, scatter matrix, mapas geográficos.
3. **Separar train/test correctamente** con `train_test_split` estratificado por una variable clave (income bucket).
4. **Construir un pipeline** con `Pipeline` + `ColumnTransformer` que limpie, encode (`OneHotEncoder`) y escale (`StandardScaler`) en un solo objeto.
5. **Evitar data leakage**: todo cálculo (medias, encodings, scalers) se ajusta **solo en train** y se aplica en test.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Framing del problema | Sin objetivo claro y métrica, cualquier modelo "anda". |
| 2 | EDA: describe, hist, corr, geo plot | Conocer los datos antes de modelar. |
| 3 | Stratified split por income bucket | Test representativo, no muestreo aleatorio ingenuo. |
| 4 | Limpieza: NaN, outliers, tipos | El 60% del trabajo real. |
| 5 | Encoding categórico (`OneHotEncoder`, `OrdinalEncoder`) | Los modelos no comen strings. |
| 6 | Scaling (`StandardScaler`, `MinMaxScaler`) | Imprescindible para modelos sensibles a escala. |
| 7 | Pipelines + `ColumnTransformer` | Reproducible, sin leakage, deployable. |



## 📌 Versión profundizada — 2026

El tema moderno que vivía como complemento dentro de esta clase ahora tiene clase propia dedicada con patrón completo, ejercicios y homework:

- 👉 [Clase 055 — Feature Engineering avanzado + MICE imputation](../055-feature-engineering-avanzado-target-encoding-mice/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Framing | Traducir la necesidad a una tarea: qué predecir, con qué y cómo medir. |
| EDA | Exploración de los datos para conocerlos antes de modelar. |
| Imputar | Rellenar un valor faltante. |
| Estratificar | Separar conservando las proporciones de un grupo. |
| One-hot | Convertir una categoría en columnas de 0 y 1. |
| `fit` / `transform` | Aprender un estadístico / aplicarlo. |

**Recorrido de la lección:** framing → datos y exploración → split estratificado → preparación a mano → pipeline → diagnóstico → práctica.

**Sobre los datos de esta explicación:** para no descargar nada usamos datos **sintéticos** de viviendas, inspirados en California Housing. Las cifras no describen California.

### 1. El problema: primero las preguntas

Antes de escribir código, respondé:

- **¿Qué se predice?** El precio de un distrito: es una **regresión**.
- **¿Para qué?** Para tomar una decisión concreta, por ejemplo dónde estudiar una inversión.
- **¿Cómo se mide?** RMSE, en la moneda del precio.
- **¿Contra qué se compara?** Contra un **baseline**: predecir siempre el promedio.

La preparación se parece a una receta escrita: si cocinás "a ojo" cada vez, el plato de producción no sale igual que el de entrenamiento.

![Flujo del proyecto: separar train y test, aprender la preparación solo en train y aplicarla igual en ambos](img/flujo.svg)

### 2. Conocer los datos

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 2000
ingreso = rng.gamma(4.0, 1.0, n)                       # ingreso medio del distrito
hogares = rng.integers(100, 1500, n)
habitaciones = hogares * rng.uniform(3, 8, n)
zona = rng.choice(["interior", "costa", "bahia"], n, p=[0.5, 0.35, 0.15])
precio = (40_000 * ingreso + 8_000 * habitaciones / hogares
          + np.select([zona == "costa", zona == "bahia"], [50_000, 80_000], 0)
          + rng.normal(0, 30_000, n))
df = pd.DataFrame({"ingreso": ingreso, "hogares": hogares, "habitaciones": habitaciones,
                   "zona": zona, "precio": precio})
df.loc[rng.random(n) < 0.05, "habitaciones"] = np.nan  # faltantes inyectados a propósito

print(df.shape, "faltantes:", int(df["habitaciones"].isna().sum()))
df["hab_por_hogar"] = df["habitaciones"] / df["hogares"]   # ratio por fila
print(df.select_dtypes("number").corr()["precio"].round(2))
```

Qué mirar y qué decisión dispara cada cosa:

- Hay 84 faltantes en `habitaciones` (los pusimos nosotros): hay que decidir cómo imputar.
- `habitaciones` casi no correlaciona con el precio (0.06): el total depende del tamaño del distrito. El cociente `hab_por_hogar` es algo más informativo (0.10), aunque la señal sigue siendo débil.
- `ingreso` correlaciona 0.87: es la variable que más conviene representar bien en el test.
- `zona` es texto: hay que codificarla.

La correlación solo mide relación lineal: complementala con histogramas y gráficos de dispersión. En un proyecto real, si la exploración va a guiar decisiones, hacela sobre el train.

### 3. Separar antes de aprender

```python
from sklearn.model_selection import train_test_split

estrato = pd.cut(df["ingreso"], bins=[0, 2, 3, 4.5, 6, np.inf], labels=[1, 2, 3, 4, 5])
X, y = df.drop(columns="precio"), df["precio"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=estrato, random_state=42)

print(pd.DataFrame({"total": estrato.value_counts(normalize=True),
                    "test": estrato.loc[X_test.index].value_counts(normalize=True)})
      .sort_index().round(3))
```

![Proporción de cada estrato de ingreso en el total y en el test estratificado](img/estratos.svg)

Cortamos el ingreso en cinco tramos y pedimos que el test los respete: las proporciones coinciden con una diferencia de 0.001 como máximo. Sin estratificar también pueden salir parecidas con 2.000 filas; la diferencia importa sobre todo cuando un grupo es chico.

### 4. La preparación, a mano

Train: `[2, 4, faltante, 6]`. Test: `[10, faltante]`.

1. **Aprender en train:** la mediana de `2, 4, 6` es **4**.
2. Train imputado: `[2, 4, 4, 6]`; media **4**, desvío `√((4 + 0 + 0 + 4) / 4) = 1.41`.
3. **Aplicar a test:** el faltante se rellena con 4 (la mediana de train) y el 10 se convierte en `(10 − 4) / 1.41 = 4.24`.

Un 4.24 indica que el valor está muy lejos de lo visto. Si hubieras calculado la media incluyendo el 10, esa señal se habría diluido y el test habría influido en la preparación.

Para `zona`, one-hot crea una columna por categoría: con el orden `bahia, costa, interior`, `costa` es `[0, 1, 0]`. Una zona desconocida queda `[0, 0, 0]` gracias a `handle_unknown="ignore"`. No asignes 1, 2, 3 a categorías sin orden: lo estarías inventando.

### 5. Todo en un pipeline

```python
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import root_mean_squared_error
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

numericas = ["ingreso", "hogares", "habitaciones", "hab_por_hogar"]
preparar = ColumnTransformer([
    ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), numericas),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["zona"]),   # no falla ante zonas nuevas
])
for nombre, estimador in [("baseline (media)", DummyRegressor()), ("lineal", LinearRegression())]:
    pipe = make_pipeline(preparar, estimador)
    rmse = -cross_val_score(pipe, X_train, y_train, cv=5,
                            scoring="neg_root_mean_squared_error")
    print(f"{nombre:17s} RMSE CV {rmse.mean():,.0f}")

pipe.fit(X_train, y_train)
print("mediana aprendida en train:", round(float(
    pipe[0].named_transformers_["num"][0].statistics_[2]), 1))
print("columnas que entran al modelo:", pipe[0].transform(X_train).shape[1])
```

El `ColumnTransformer` manda cada grupo de columnas por su camino y une los resultados: 4 numéricas más 3 columnas de zona son las 7 que entran al modelo. En cada fold de la CV, la mediana, la escala y las categorías se aprenden de nuevo solo con la parte de entrenamiento.

La regresión lineal logra un RMSE de 30.695 contra 93.398 del baseline (la salida del código usa la coma como separador de miles). El ruido que pusimos al generar los datos tiene desvío 30.000, así que casi no queda margen. Con datos reales no conocés ese piso. El test sigue sin usarse: se mide al final.

`hab_por_hogar` se calcula fila por fila, sin mirar otras filas, así que hacerlo antes del split no filtra información. En producción tenés que calcularla igual; conviene incorporarla al pipeline con un `FunctionTransformer`.

### 6. Diagnóstico y límites

| Síntoma | Revisá |
|---|---|
| No le gana al baseline | Las features, la definición del objetivo, errores de carga |
| Resultado casi perfecto | Alguna columna que contiene la respuesta (*target leakage*) |
| Error al predecir una categoría nueva | `handle_unknown` |
| Falla porque hay `NaN` | Columnas que no pasan por el imputador |
| Bien en CV, mal después | Si cambió la población o la forma de capturar los datos |

Imputar con la mediana es un punto de partida razonable, no una verdad: reduce la dispersión y oculta que el dato faltaba. `SimpleImputer(add_indicator=True)` conserva esa pista. Los árboles no necesitan escalado; los modelos lineales regularizados, KNN y SVM sí se ven afectados por la escala.

La siguiente clase, la **055**, presenta alternativas a estas dos decisiones simples (one-hot y mediana): codificación por objetivo e imputación multivariada.

### Practicá antes de los ejercicios

1. En el ejemplo a mano, ¿con qué número se rellena un faltante del test?
2. ¿Por qué `train_test_split` va antes del `fit` del imputador?
3. Tenés 200 códigos postales. ¿Cuántas columnas crea one-hot sin agrupar?
4. ¿Para qué sirve el `DummyRegressor`?

**Respuestas**

1. Con 4, la mediana del train.
2. Para que ningún estadístico del test participe en la preparación.
3. 200 (una menos si usás `drop="first"`).
4. Muestra el error de no usar ninguna feature: el piso que hay que superar.

### Ideas para llevarte

- Definí objetivo, métrica y baseline antes de modelar.
- La exploración sirve si termina en decisiones.
- Lo que se aprende de los datos, se aprende solo en train.
- El pipeline es la receta completa: preparación más modelo.
- El test se reserva para el final.

## 📖 Definiciones y características

**`Pipeline` (sklearn)**
: Secuencia de transformaciones `(nombre, estimator)` que termina opcionalmente en un modelo. `fit` ajusta cada paso con la salida del anterior; `transform`/`predict` aplica en orden. Encadena todo en un objeto y previene leakage cuando se usa con CV.

**`ColumnTransformer`**
: Aplica transformadores distintos a subconjuntos de columnas (numéricas → scaler, categóricas → encoder) y concatena el resultado. Es el pegamento entre EDA y modelo.

**Stratified split**
: Separación train/test que preserva la distribución de una variable clave (target en clasificación, o un bucket de una numérica como `income_cat`). Evita que el test caiga sesgado por azar — crítico en N chico.

**`OneHotEncoder`**
: Convierte cada valor único de una categórica en una columna binaria. Default sklearn: sparse matrix. Parámetros clave: `handle_unknown='ignore'` (para categorías nuevas en test), `drop='first'` (para evitar multicolinealidad en modelos lineales).

**`StandardScaler`**
: Resta media y divide por desvío estándar (z-score). Necesario para modelos sensibles a escala: SVM, KNN, redes neuronales, regresión regularizada (Ridge/Lasso). Árboles no lo necesitan.

**Target leakage**
: Cualquier feature, encoding o estadístico que contenga información del target o del test al momento de entrenar. Inflará métricas en validación y colapsará en producción. Síntoma típico: AUC > 0.99 sospechoso.

**`SimpleImputer`**
: Imputación univariada (media/mediana/moda/constante). Default razonable para empezar; reemplazable por `KNNImputer` o `IterativeImputer` sin cambiar el resto del pipeline.

**Métrica vs función de costo**
: La **métrica** la elige el negocio (RMSE en dólares, recall en fraude); la **función de costo** la usa el optimizador internamente (puede ser distinta — MSE para entrenar, RMSE para reportar).

## 📂 Dataset / recursos

**California Housing** (Géron cap. 2), en la versión CSV (`housing.csv`) del repositorio del libro: es la que usan estos ejercicios, con la categórica `ocean_proximity`, faltantes en `total_bedrooms` y target `median_house_value`. Ojo: `sklearn.datasets.fetch_california_housing()` es otra versión, con 20 640 filas, 8 features numéricas ya agregadas, sin esa categórica y con otros nombres de columna. El notebook de la clase usa datos sintéticos.

## 🧪 Ejercicios

**1.** **EDA mínimo.** Cargá el dataset y producí: `df.info()`, `df.describe()`, `df.hist(bins=50, figsize=(12,8))`. Identificá al menos 2 anomalías (cap visual de `median_house_value`, distribución skewed de `population`).

**2.** **Stratified split por income bucket.** Creá `income_cat = pd.cut(df['median_income'], bins=[0, 1.5, 3, 4.5, 6, np.inf])` y usá `StratifiedShuffleSplit` para train/test 80/20. Verificá que la distribución de `income_cat` sea casi idéntica en train y test.

**3.** **Target encoding sin leakage.** Tomá una variable categórica (creá `zipcode_fake` a partir de buckets de lat/long si querés). Implementá target encoding con `category_encoders.TargetEncoder` ajustado **solo en train**. Compará RMSE de un `RandomForestRegressor` con (a) one-hot vs (b) target encoded.

**4.** **`KNNImputer` vs `SimpleImputer`.** Sobre `total_bedrooms` (que tiene NaN reales), comparen RMSE final del pipeline usando `SimpleImputer(strategy='median')` vs `KNNImputer(n_neighbors=5)`. Reportá cuál ganó y en cuánto.

**5.** **Pipeline completo.** Armá un `ColumnTransformer` con: numéricas → `SimpleImputer(median)` + `StandardScaler`; categóricas → `OneHotEncoder(handle_unknown='ignore')`. Envolvelo en un `Pipeline` con `LinearRegression` al final. `fit` en train, RMSE en test.

## 📝 Homework verificable

Notebook con: (a) carga del dataset + EDA con al menos 4 gráficos; (b) stratified split por income bucket con verificación de proporciones; (c) pipeline `ColumnTransformer` (numéricas con `KNNImputer`+`StandardScaler`, categóricas con `OneHotEncoder`); (d) feature engineering manual con al menos 2 features derivadas (`rooms_per_household`, `bedrooms_per_room`); (e) baseline `LinearRegression` con RMSE reportado en train y test.

**Criterio de aceptación:** El pipeline se entrena con `pipeline.fit(X_train, y_train)` sin tocar `X_test` antes del scoring final. RMSE de test reportado. Sin warnings de sklearn por leakage o categorías nuevas.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Target encoding da AUC casi perfecto en train pero malísimo en test | Encoding calculado sobre todo el dataset → **target leakage**. **Fix**: target encoding **después** del split, con CV out-of-fold (`TargetEncoder(cv=5)` o K-Fold manual). |
| `ValueError: Found unknown categories ['X'] in column` al predecir | El test trae una categoría nueva no vista en train. **Fix**: `OneHotEncoder(handle_unknown='ignore')` o `'infrequent_if_exist'`. |
| RMSE de test ridículamente bajo, idéntico al de train | Imputaste/escalaste sobre `pd.concat([train, test])` antes de splitear. **Fix**: `train_test_split` **primero**, todo `.fit()` solo en train. |
| `fillna(df.mean())` baja drásticamente la varianza de una columna | Imputación univariada con media aplasta la distribución. **Fix**: `KNNImputer` o `IterativeImputer`, o como mínimo `strategy='median'` + `MissingIndicator`. |
| Modelo lineal con coeficientes raros (uno enorme, otros minúsculos) | Olvidaste el `StandardScaler` — features están en escalas distintas (`median_income` vs `population`). **Fix**: incluir `StandardScaler` en el pipeline para numéricas. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo target encoding > one-hot?**

Cuando la cardinalidad es alta (>~15 valores únicos) y existe relación monotónica entre categoría y target. One-hot con 1000 zipcodes te da 1000 columnas sparse y árboles que no convergen; target encoding te da 1 sola columna numérica informativa. Siempre con CV out-of-fold para no filtrar el target.

**❓ ¿Necesito escalar si uso Random Forest o XGBoost?**

**No.** Los árboles particionan por umbrales, son invariantes a transformaciones monotónicas. Sí lo necesitás para SVM, KNN, redes, regresión lineal/logística con regularización.

**❓ ¿Stratified split en regresión?**

Sí — pero estratificás por una **versión bucketizada** del target o de una feature clave (como `income_cat` en California Housing). `StratifiedShuffleSplit` no acepta target continuo directamente.

**❓ ¿`StandardScaler` o `MinMaxScaler`?**

`StandardScaler` por default (z-score, asume distribución aprox. normal). `MinMaxScaler` cuando necesitás bounds fijos `[0,1]` (redes con sigmoide, ciertos algoritmos de visión). `RobustScaler` si hay outliers fuertes.

**❓ ¿Hago feature engineering antes o después del split?**

Features que dependen **solo de la fila** (ratios, log, sin/cos): antes o después, da igual. Features que dependen de **estadísticos agregados** (target encoding, frequency encoding, z-scores globales): **siempre después del split y fit solo en train**.

## 🔗 Referencias

- Géron, **cap. 2** — *End-to-End Machine Learning Project* (California Housing).
- [sklearn — `Pipeline` y `ColumnTransformer`](https://scikit-learn.org/1.8/modules/compose.html)
- [sklearn — `impute` (`SimpleImputer`, `KNNImputer`, `IterativeImputer`)](https://scikit-learn.org/1.8/modules/impute.html)
- [sklearn — `TargetEncoder`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.TargetEncoder.html)
- [`category_encoders` docs](https://contrib.scikit-learn.org/category_encoders/)
- Rubin, D. B. (1976). *Inference and missing data*. Biometrika.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-054-proyecto-end-to-end-vision-datos-exploracion-preparacion-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-054-proyecto-end-to-end-vision-datos-exploracion-preparacion-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 055 — Feature Engineering avanzado: target encoding + MICE imputation](../055-feature-engineering-avanzado-target-encoding-mice/README.md)
