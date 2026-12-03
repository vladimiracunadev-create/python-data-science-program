# Clase 189 — DoubleML / EconML: Machine Learning para causalidad

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: Chernozhukov et al. (2018) DML + docs DoubleML + EconML. ⏱️ Duración estimada: **95 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Aplicar **Double Machine Learning** (Chernozhukov 2018) y **EconML** (Microsoft Research) para estimar **ATE** y **CATE** (Conditional ATE — heterogeneidad del efecto) usando cualquier ML como **nuisance estimator** (Random Forest, XGBoost, neural net). Inference válida (CI, p-value) sin asumir linearidad de los confounders.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Explicar el score Neyman-orthogonal y en qué se diferencia de ser doubly robust.
- Aplicar `DoubleMLPLR` para ATE con ML nuisance.
- Usar `CausalForestDML` de EconML para CATE personalizado.
- Cross-fitting: K-fold para evitar overfitting del nuisance.
- Inspeccionar policy óptimo: `policy_tree` para árbol de decisión de tratamiento.

## 🗺️ Temas

- Marco PLR (Partially Linear Regression): `Y = θT + g(X) + ε`, `T = m(X) + v`.
- Score orthogonal: derivada respecto a nuisances = 0 en expectation.
- Cross-fitting: estimar nuisances en fold A, evaluar en B.
- CATE: efecto por subgroup.
- Heterogeneity tests.
- Policy learning: decidir a quién tratar.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Nuisance | Modelo auxiliar que necesitás, pero cuyo resultado no es lo que querés informar. |
| Residuo | Lo que queda de una variable después de restarle la predicción. |
| Cross-fitting | Predecir cada fila con un modelo que no la usó para entrenar. |
| PLR | Modelo `Y = θ·T + g(X) + ε`, con `g` de cualquier forma. |
| ATE | Efecto promedio en la población. |
| CATE | Efecto promedio para quienes tienen características `X = x`. |

**Recorrido de la lección:** el problema → restar lo explicable → ejemplo a mano → cross-fitting → efectos heterogéneos → librerías → diagnóstico → práctica.

### 1. El problema

En la clase 188 ajustaste con una regresión lineal. Eso supone que el confounder actúa en línea recta. Si la relación es curva, queda confusión sin quitar y el coeficiente de `T` se la lleva.

La intuición: querés saber si dos relojes se influyen **entre sí**, y no solo porque ambos dependen de la temperatura. A cada uno le restás lo que la temperatura explica y comparás lo que sobra.

### 2. El mecanismo

1. Predecir `Y` a partir de `X` y quedarse con el residuo `ỹ`.
2. Predecir `T` a partir de `X` y quedarse con el residuo `t̃`.
3. Hacer la regresión de `ỹ` sobre `t̃`: `θ = Σ t̃·ỹ / Σ t̃²`.

`t̃` es la parte del tratamiento que `X` no explica, la que funciona «como un experimento», siempre que no haya confounders fuera de `X`.

### 3. Un ejemplo que se puede hacer a mano

| Fila | `t̃` | `ỹ` | `t̃·ỹ` | `t̃²` |
|---|---|---|---|---|
| 1 | −1 | −2,1 | 2,1 | 1 |
| 2 | 0 | 0,1 | 0 | 0 |
| 3 | 1 | 1,9 | 1,9 | 1 |

`θ = (2,1 + 0 + 1,9) / 2 = 2`. La fila 2 no aporta: su tratamiento fue exactamente el esperado.

### 4. Del lineal al machine learning

Datos con confusión no lineal y efecto verdadero 2:

```python
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, cross_val_predict

rng = np.random.default_rng(0)
n = 3000
X = rng.uniform(-2, 2, size=(n, 3))
confusion = X[:, 0] ** 2 + np.sin(2 * X[:, 1])      # relación no lineal
t = confusion + rng.normal(size=n)
y = 2 * t + 3 * confusion + rng.normal(size=n)      # theta verdadero = 2

ols = LinearRegression().fit(np.column_stack([t, X]), y).coef_[0]
print("OLS lineal:", round(ols, 3))
```

La regresión lineal da 3,974, casi el doble. Ahora reemplazamos las predicciones por un random forest:

![Esquema de cross-fitting y regresión de residuos](img/cross-fitting.svg)

```python
folds = KFold(5, shuffle=True, random_state=0)
bosque = RandomForestRegressor(n_estimators=100, min_samples_leaf=5, random_state=0)

# Cada fila se predice con un modelo que no la vio (cross-fitting)
res_y = y - cross_val_predict(bosque, X, y, cv=folds)
res_t = t - cross_val_predict(bosque, X, t, cv=folds)

theta = (res_t @ res_y) / (res_t @ res_t)           # regresión residuo contra residuo
psi = res_t * (res_y - theta * res_t)
se = np.sqrt(np.mean(psi ** 2) / n) / np.mean(res_t ** 2)
print("DML:", round(theta, 3), "IC95:", np.round([theta - 1.96 * se, theta + 1.96 * se], 3))
```

![Estimaciones de OLS lineal y DML frente al valor verdadero](img/ols-vs-dml.svg)

DML da 1,979 con intervalo de 95 % entre 1,94 y 2,018, que contiene el 2.

Dos ideas sostienen esto:

- **Ortogonalidad:** un error pequeño en un nuisance casi no mueve `θ`, porque aparece multiplicado por otro error o por ruido. Así se tolera que el bosque no sea perfecto.
- **Cross-fitting:** si el bosque predice filas que memorizó, los residuos salen artificialmente chicos y sesgan el resultado. Por eso se predice siempre fuera de la muestra.

Esto **no** corrige confounders que no mediste.

### 5. Cuando el efecto cambia según la persona

Si el efecto depende de `X`, un solo `θ` es un promedio que puede esconder ganadores y perdedores. La versión más simple de CATE supone `θ(x) = a + b·x`:

```python
# Efecto heterogéneo: ahora theta(x) = 1 + x3
y_het = (1 + X[:, 2]) * t + 3 * confusion + rng.normal(size=n)
res_h = y_het - cross_val_predict(bosque, X, y_het, cv=folds)

# theta(x) = a + b*x3  ->  res_h = a*res_t + b*res_t*x3
D = np.column_stack([res_t, res_t * X[:, 2]])
a, b = np.linalg.lstsq(D, res_h, rcond=None)[0]
print("theta(x3) =", round(a, 3), "+", round(b, 3), "* x3")
```

La verdad era `1 + 1·x3`; se recupera `1,035 + 1,019·x3`. Un **causal forest** hace algo parecido sin imponer la forma: divide los datos buscando grupos cuyos **efectos sean lo más distintos posible entre sí**, y estima el efecto de cada persona a partir de sus vecinos en esas hojas.

La decisión sale del CATE: si tratar cuesta 1 unidad de resultado, conviene tratar donde `θ(x) > 1`, es decir, con `x3 > 0` aproximadamente. Eso es *policy learning* en su forma más chica.

### 6. Cómo se ve con las librerías

Estas librerías no se ejecutaron acá.

```text
# DoubleML (en PLR: ml_l aprende E[Y|X] y ml_m aprende E[T|X])
datos = DoubleMLData(df, y_col="y", d_cols="t", x_cols=["x1", "x2", "x3"])
modelo = DoubleMLPLR(datos, ml_l=bosque_y, ml_m=bosque_t, n_folds=5)
modelo.fit()
modelo.summary
```

```text
# EconML
est = CausalForestDML(model_y=bosque_y, model_t=bosque_t, cv=5)
est.fit(y, T, X=X_efecto, W=X_control)
est.effect(X_nuevo)
est.effect_interval(X_nuevo)
```

En EconML, `X` son las variables por las que querés ver heterogeneidad y `W` las que solo controlás.

### 7. Diagnóstico y cuándo usarlo

1. **¿`t̃` es casi cero?** `T` queda determinado por `X`: no hay overlap y el error estándar explota.
2. **¿El estimado cambia mucho con otra partición?** Repetí el cross-fitting y reportá la dispersión.
3. **¿Los nuisances predicen mal?** Compará su error fuera de muestra y ajustá hiperparámetros.
4. **¿Incluiste variables posteriores al tratamiento?** El ML no distingue un mediador de un confounder.

Usalo con muchos controles o formas desconocidas. Con pocos controles y relaciones casi lineales, una regresión alcanza. En la **clase 190** aparecen otras dos herramientas: comparar antes y después, y ordenar personas por su efecto.

> **Comprobá que entendiste:** ¿por qué se hace la regresión entre residuos y no entre `Y` y `T`?

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con `t̃ = [−2, 2]` y `ỹ = [−3, 3]`, ¿cuánto vale `θ`?
2. ¿Qué pasa si predecís los nuisances sobre las mismas filas de entrenamiento con un árbol sin límite?
3. Con `θ(x) = 1 + x3`, ¿cuál es el efecto en `x3 = −2`?
4. ¿DML sirve si falta un confounder importante?

**Respuestas**

1. `(6 + 6) / 8 = 1,5`.
2. El árbol memoriza, los residuos se acercan a cero y el estimado deja de ser confiable.
3. `−1`: ahí el tratamiento perjudica.
4. No. Queda sesgado; hace falta otro diseño, como un instrumento.

### Ideas para llevarte

- DML resta a `Y` y a `T` lo que `X` explica y compara lo que sobra.
- El machine learning modela los nuisances; el efecto sigue siendo interpretable.
- Cross-fitting evita que la memorización contamine el estimado.
- CATE muestra para quién funciona.
- El supuesto de no tener confounders ocultos no se arregla con modelos más potentes.

## 📖 Definiciones y características

- **ATE (Average Treatment Effect)**: `E[Y(1) - Y(0)]`.
- **CATE**: `E[Y(1) - Y(0) | X=x]`.
- **Nuisance functions**: `g(X) = E[Y|X]`, `m(X) = E[T|X]`.
- **Doubly robust**: consistente si uno de los dos modelos es correcto. Vale para el score AIPW (IRM), no para el *partialling-out* de PLR, que es ortogonal.
- **Cross-fitting**: K folds, estimar nuisance en train fold, evaluar score en test fold.
- **`CausalForestDML`**: random forest cuyas divisiones maximizan la heterogeneidad del efecto entre nodos (no minimiza error de predicción).

## 📂 Dataset / recursos

- Sintético con efectos conocidos (de `econml.data.dgps`).
- Lalonde 1986 (NSW training program) — clásico.
- IHDP (Infant Health and Development).
- Librerías: `doubleml`, `econml`, `scikit-learn`, `xgboost`.

## 🧪 Ejercicios

1. **Sintético**: simular `Y = 2·T + 3·X1 + X2² + ε`, `T = P(...|X)`. ATE verdadero = 2.
2. **DML básico**: `DoubleMLPLR(data, ml_l=RF, ml_m=RF, n_folds=5)`. Reportar θ̂.
3. **Comparar OLS vs DML**: OLS lineal con `Y ~ T + X1 + X2` sesgado por X2 no lineal. DML lo recupera.
4. **CausalForestDML**: con dataset heterogéneo, estimar CATE. Mapa por `X1`.
5. **Policy tree**: `econml.policy.PolicyTree` para decidir a quién tratar.

## 📝 Homework verificable

Estimar efecto causal sobre dataset con confounders no lineales:

1. Generar dataset sintético (`econml.data.dgps.ihdp_surface_B` o custom).
2. Estimar ATE con: (a) diferencia ingenua, (b) OLS lineal, (c) DML RF, (d) DML XGBoost.
3. Reportar bias contra ground truth.
4. CATE con CausalForestDML; visualizar heterogeneidad.

**Criterio de aceptación**: DML recupera ATE con bias < 5 %; OLS lineal sesgado; CATE muestra variación por subgrupo.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| DML con `n_folds=2` inestable | **Fix**: 5-10 folds. |
| Confounders no observados → DML sesgado | DML asume unconfoundedness. **Fix**: si hay IV o panel data, usar otros métodos. |
| `ml_g` muy expresivo overfittea | Cross-fitting ayuda pero no inmune. **Fix**: regularización en nuisance. |
| Reportar CATE sin IC | Necesario para inference. **Fix**: `est.effect_interval(X)`. |
| Asumir SUTVA cuando hay interferencia | **Fix**: ajustar diseño experimental. |

## ❓ Preguntas frecuentes

**❓ DML o regresión clásica?**

Si confounders few + relación cerca-lineal: regresión OK. Si muchos / no lineales / interacciones: DML.

**❓ DoubleML vs EconML?**

DoubleML: más académico, claro framework. EconML: más features (instrumental variables, dynamic treatment, policy). En la práctica complementarios.

**❓ Random Forest mejor que XGBoost como nuisance?**

Suele dar similar. Probar ambos y elegir el mejor en out-of-fold prediction.

**❓ Causal Forest = Random Forest?**

NO. Causal Forest divide para maximizar la diferencia de efecto causal entre nodos, no para reducir el error de Y.

**❓ Cuántos samples?**

Mínimo 1000-5000 para CATE confiable. Para ATE, menos.

## 🔗 Referencias

- Chernozhukov, Chetverikov, Demirer et al. (2018), *Double/Debiased Machine Learning*, Econometrics Journal.
- Athey & Wager (2019), *Estimating Treatment Effects with Causal Forests*.
- Imbens (2020), *Potential Outcome and Directed Acyclic Graph Approaches to Causality*.
- [DoubleML docs](https://docs.doubleml.org/), [EconML docs](https://econml.azurewebsites.net/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-189-doubleml-econml-ml-para-causalidad-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-189-doubleml-econml-ml-para-causalidad-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 190 — Uplift modeling, DiD (difference-in-differences)](../190-uplift-modeling-did-difference-in-differences/README.md)
