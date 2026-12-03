# Clase 087 — SHAP en profundidad: TreeExplainer, KernelExplainer, DeepExplainer

> Parte: **1 — Machine Learning Clásico** · Fuente: Lundberg & Lee (2017) + [shap docs](https://shap.readthedocs.io/). ⏱️ Duración estimada: **90 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Dominar **SHAP** (SHapley Additive exPlanations) en profundidad: teoría de Shapley values (teoría de juegos cooperativos), **TreeExplainer** (rápido y exacto para árboles), **KernelExplainer** (model-agnostic, lento), **DeepExplainer** (para NN), y los plots clave: `summary_plot`, `waterfall_plot`, `force_plot`, `dependence_plot`, `decision_plot`.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Explicar **Shapley value** intuitivamente: contribución marginal promedio sobre todos los órdenes de inclusión.
- Aplicar TreeExplainer en XGBoost/LightGBM/RF (segundos para millones de samples).
- Generar e interpretar los 5 plots SHAP principales.
- Diferenciar explicación **global** (`summary_plot` beeswarm) de **local** (`waterfall` de una predicción).
- Reconocer las limitaciones: SHAP asume cierta forma de "feature attribution" pero **no es causal**.

## 🗺️ Temas

- Shapley value: `φ_i = Σ |S|!(M-|S|-1)! / M! · [v(S ∪ {i}) - v(S)]`.
- 4 propiedades únicas: efficiency, symmetry, dummy, additivity.
- TreeExplainer: exacto para tree-based, O(TLD²).
- KernelExplainer: LIME-style con kernel especial → SHAP values aproximados.
- DeepExplainer: para Keras/PyTorch.
- Permutation explainer: alternativa moderna sin necesidad de árbol/red.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Predicción base | Lo que el modelo diría sin saber nada de la fila: un promedio de referencia. |
| Valor de Shapley (`φ`) | La parte de la diferencia contra la base que se le asigna a una columna. |
| Coalición | Un subconjunto de columnas que se consideran "conocidas". |
| Explicación local | La de una predicción concreta. |
| Explicación global | El resumen de muchas explicaciones locales. |
| Log-odds | Escala en la que suman muchos clasificadores antes de convertirse en probabilidad. |

**Recorrido de la lección:** el problema → repartir un premio → la cuenta a mano → el cálculo en código → árboles → probabilidades → límites y práctica.

> Los llamados a la librería `shap` aparecen como texto, sin salidas. Los cálculos ejecutables usan Python y las contribuciones SHAP que XGBoost trae incorporadas.

### 1. El problema

La importancia de la clase 086 dice qué columnas pesan **en general**. No responde "¿por qué a **esta** persona le dio 180?". Queremos repartir la diferencia entre la predicción de una fila y la predicción base, columna por columna, sin que sobre ni falte nada.

### 2. La intuición

Dos personas hacen un trabajo y cobran juntas. ¿Cómo repartir? Si trabajan bien en equipo, lo que aporta cada una depende de si la otra ya estaba. La propuesta de Shapley: probar **todos los órdenes de llegada**, anotar cuánto agrega cada persona al llegar y promediar.

En un modelo, las personas son columnas y el pago es la diferencia contra la base.

### 3. La cuenta a mano

Un modelo estima un precio con dos datos de una casa. La base es 100. Preguntamos cuánto predice conociendo cada combinación:

| Columnas conocidas | Predicción |
|---|---|
| ninguna | 100 |
| solo superficie | 130 |
| solo barrio | 110 |
| ambas | 160 |

| Orden de llegada | Aporta superficie | Aporta barrio |
|---|---|---|
| superficie, barrio | 130 − 100 = 30 | 160 − 130 = 30 |
| barrio, superficie | 160 − 110 = 50 | 110 − 100 = 10 |
| **Promedio (`φ`)** | **40** | **20** |

`100 + 40 + 20 = 160`: la base más las contribuciones reconstruye la predicción. Esa propiedad se llama **eficiencia**. El barrio aporta 10 solo y 30 acompañado: esa diferencia es una **interacción**, y Shapley la reparte en partes iguales.

![Cascada que parte de la base 100 y suma las contribuciones de superficie y barrio](img/cascada.svg)

Las otras propiedades: columnas que aportan igual reciben lo mismo (**simetría**), una que nunca cambia nada recibe cero (**dummy**) y las explicaciones de modelos sumados se suman (**aditividad**).

### 4. El mismo cálculo en código

```python
from itertools import permutations

valor = {frozenset(): 100, frozenset({"superficie"}): 130,
         frozenset({"barrio"}): 110, frozenset({"superficie", "barrio"}): 160}
columnas = ["superficie", "barrio"]
ordenes = list(permutations(columnas))
phi = dict.fromkeys(columnas, 0.0)

for orden in ordenes:
    conocidas = set()
    for c in orden:
        antes = valor[frozenset(conocidas)]
        conocidas.add(c)
        phi[c] += (valor[frozenset(conocidas)] - antes) / len(ordenes)

print(phi)                      # superficie 40, barrio 20
print(100 + sum(phi.values()))  # 160
```

Con 2 columnas hay 2 órdenes; con 10 ya hay 3.628.800. El costo explica por qué existen varios *explainers*:

| Explainer | Para qué modelos | Cómo calcula |
|---|---|---|
| `TreeExplainer` | Árboles y ensambles de árboles | Algoritmo polinomial que aprovecha la estructura del árbol. |
| `KernelExplainer` | Cualquiera | Aproxima probando coaliciones; es lento. |
| `DeepExplainer` | Redes neuronales | Aproximación que propaga contribuciones por las capas. |

"Conocer solo algunas columnas" tampoco tiene una única definición: según cómo se rellenen las desconocidas (con datos de referencia o siguiendo los caminos del árbol) los valores pueden cambiar, sobre todo si hay correlación.

### 5. Árboles de verdad: contribuciones de XGBoost

`pred_contribs=True` devuelve, por fila, una contribución por columna y **una columna extra** con la base.

```python
import numpy as np
import xgboost as xgb
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split

datos = load_diabetes()
X_tr, X_te, y_tr, y_te = train_test_split(datos.data, datos.target, random_state=42)
modelo = xgb.XGBRegressor(n_estimators=100, max_depth=3, learning_rate=0.05,
                          random_state=42, n_jobs=1).fit(X_tr, y_tr)

contrib = modelo.get_booster().predict(xgb.DMatrix(X_te), pred_contribs=True)
phi, base = contrib[:, :-1], contrib[0, -1]

print("base:", round(float(base), 2))
for nombre, v in zip(datos.feature_names, phi[0]):
    print(f"{nombre:4s} {v:7.2f}")
print("base + suma:", round(float(base + phi[0].sum()), 2))
print("predicción:", round(float(modelo.predict(X_te[:1])[0]), 2))

media_abs = np.abs(phi).mean(axis=0)           # resumen global
for i in np.argsort(media_abs)[::-1][:3]:
    print(datos.feature_names[i], round(float(media_abs[i]), 1))
```

En la primera fila, la base es 154.26 y la suma llega a 164.49, igual que la predicción. `s5` empuja hacia arriba (+21.47) y `bmi` hacia abajo (−13.26). Los promedios en valor absoluto ponen primero a `bmi` (23.6), `s5` (22.8) y `bp` (12.2): una columna puede ser la primera en general y no en una fila concreta.

![Valores SHAP de las filas de test para las cuatro columnas más influyentes](img/enjambre.svg)

Este gráfico es la idea del *beeswarm*: cada punto es una fila, la posición horizontal es su `φ` y el color indica si el valor de la columna es alto o bajo. Muestra tamaño **y dirección**, cosa que un ranking de importancia no hace.

Con la librería instalada, el equivalente es:

```text
import shap
explainer = shap.TreeExplainer(modelo)
explicacion = explainer(X_te)
shap.plots.beeswarm(explicacion)       # global
shap.plots.waterfall(explicacion[0])   # una fila
shap.plots.scatter(explicacion[:, 2])  # una columna contra su phi
```

### 6. En clasificación, mirá la escala

En un `XGBClassifier` binario las contribuciones suman **log-odds**, no probabilidad.

```python
from sklearn.datasets import load_breast_cancer

b = load_breast_cancer()
X_tr, X_te, y_tr, y_te = train_test_split(b.data, b.target, random_state=42, stratify=b.target)
clf = xgb.XGBClassifier(n_estimators=100, max_depth=3, random_state=42, n_jobs=1).fit(X_tr, y_tr)

margen = clf.get_booster().predict(xgb.DMatrix(X_te[:1]), pred_contribs=True)[0].sum()
print("suma en log-odds:", round(float(margen), 2))
print("convertida:", round(float(1 / (1 + np.exp(-margen))), 4))
print("predict_proba:", round(float(clf.predict_proba(X_te[:1])[0, 1]), 4))
```

La suma es 6.96; recién al pasarla por la sigmoide da 0.9991, la probabilidad de la clase 1. Decir "esta columna sumó 2 puntos de probabilidad" cuando son log-odds es un error.

### 7. Diagnóstico, límites y qué sigue

1. **La suma no coincide con la predicción:** compará en la misma escala (margen contra margen) y no olvides la base.
2. **Dos columnas parecidas se reparten el crédito de forma rara:** mirá la correlación e interpretalas como grupo.
3. **Una columna tiene `φ` grande pero el modelo falla mucho:** SHAP explica al modelo, también cuando se equivoca.
4. **"Si subo esta columna, subirá el resultado":** no se puede concluir. SHAP no es causal.

Usalo para auditar decisiones individuales y detectar columnas sospechosas (por ejemplo, fugas). Si solo necesitás un ranking general, la permutación es más simple. En la **clase 088** cambiamos de tema: cómo se construyen los ensambles secuenciales que acabás de explicar.

### Practicá antes de los ejercicios

1. Base 50, contribuciones +8, −3 y +1. ¿Cuál es la predicción?
2. Con base 100, solo A = 120, solo B = 100 y ambas = 140, ¿cuánto recibe cada una?
3. ¿Un `φ = 0` en una fila implica que la columna no importa nunca?
4. ¿Qué es la última columna de `pred_contribs`?

**Respuestas**

1. 56.
2. A: promedio de 20 y 40 = 30. B: promedio de 0 y 20 = 10.
3. No. En otras filas puede pesar mucho; para lo global hay que mirar todas.
4. La predicción base, en la escala del margen.

### Ideas para llevarte

- SHAP reparte `predicción − base` entre las columnas.
- Promediar órdenes de llegada resuelve el reparto cuando hay interacciones.
- En árboles el cálculo es eficiente; en modelos genéricos es una aproximación.
- Verificá siempre la escala: margen o probabilidad.
- Atribuir no es demostrar causas.

## 📖 Definiciones y características

- **Shapley value**: única atribución que satisface las 4 propiedades.
- **`shap_values`**: matriz `(n_samples, n_features)` con contribución de cada feature a cada predicción.
- **`expected_value`**: predicción de referencia (baseline). `Σ shap_values[i] + expected_value ≈ salida[i]`, en la escala que explica el modelo: en clasificadores como XGBoost suele ser log-odds, no probabilidad.
- **`summary_plot` beeswarm**: para cada feature, distribución de SHAP values; color = valor de la feature.
- **`waterfall_plot`**: para una predicción específica, contribución acumulada feature por feature.
- **`dependence_plot`**: feature en x, SHAP value en y; revela no-linearidades e interacciones.

## 📂 Dataset / recursos

- `fetch_california_housing` o `load_breast_cancer`.
- Librerías: `shap` (`pip install shap`), `xgboost`, `matplotlib`.

## 🧪 Ejercicios

1. **TreeExplainer**: XGBoost en California Housing → `explainer = shap.TreeExplainer(model); shap_values = explainer(X_test)`.
2. **Summary plot**: `shap.summary_plot(shap_values, X_test)`. Identificar las 3 features más importantes y su dirección.
3. **Waterfall**: elegir 1 muestra concreta → `shap.waterfall_plot(shap_values[0])`. Sumar contribuciones y verificar que reconstruye la predicción.
4. **Dependence plot**: `shap.dependence_plot('MedInc', shap_values.values, X_test)`. Detectar non-linearity.
5. **Interaction values**: `shap_interaction = explainer.shap_interaction_values(X_test)`. Identificar par de features con mayor interacción.

## 📝 Homework verificable

XGBoost sobre California Housing + análisis SHAP completo:

1. Modelo entrenado.
2. SHAP values con TreeExplainer.
3. Summary plot + force_plot de 3 predicciones (alta, media, baja).
4. Dependence plots para top-3 features.
5. Reporte de 1 página: insights de qué mueve el precio (en lenguaje no técnico).

**Criterio de aceptación**: el reporte identifica correctamente las features dominantes; las explicaciones individuales suman al valor del modelo (±0.01).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `KernelExplainer` sobre tree → muy lento | Usa el equivocado. **Fix**: TreeExplainer. |
| Asumir SHAP es causal | No lo es — atribución es estadística, no causal. **Fix**: clase 188 para causalidad. |
| Interpretar SHAP sobre train data | Sesgo por overfit. **Fix**: explicar sobre val/test. |
| `force_plot` no renderiza en Jupyter | Sin `shap.initjs()`. **Fix**: ejecutar al inicio del notebook. |
| Features muy correlacionadas → SHAP distribuye arbitrario | Limitación inherente. **Fix**: agrupar correlacionadas o usar `clustering=`. |

## ❓ Preguntas frecuentes

**❓ SHAP vs LIME?**

SHAP: fundamento teórico, exacto en tree-based, determinista. LIME: model-agnostic, rápido pero inestable. SHAP gana hoy.

**❓ ¿`explainer(X)` o `explainer.shap_values(X)`?**

API moderna (≥ 0.40): `explainer(X)` devuelve `Explanation` object. Compatible con todos los plots. Recomendado.

**❓ ¿SHAP para clasificación multiclase?**

Hay valores por clase, pero el formato (lista o array con un eje de clases) depende de la versión de `shap`. Revisá `shape` antes de seleccionar la clase y graficar.

**❓ ¿SHAP en LLM?**

Existe pero costoso por la combinatoria. Para LLMs se usan otras técnicas (attention rollout, integrated gradients).

**❓ ¿En producción reporto SHAP por predicción?**

Sí — para decisiones high-stake (crédito, medicina), el SHAP por predicción ayuda al human-in-the-loop a entender qué pasó.

## 🔗 Referencias

- Lundberg & Lee (2017), *A Unified Approach to Interpreting Model Predictions*, NeurIPS.
- Lundberg et al. (2020), *From local explanations to global understanding with explainable AI for trees*, Nature Machine Intelligence.
- [SHAP docs](https://shap.readthedocs.io/).
- Molnar, C. *Interpretable Machine Learning* — cap. SHAP.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-087-shap-en-profundidad-treeexplainer-deepexplainer-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-087-shap-en-profundidad-treeexplainer-deepexplainer-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 088 — Boosting: AdaBoost y Gradient Boosting](../088-boosting-adaboost-gradient-boosting/README.md)
