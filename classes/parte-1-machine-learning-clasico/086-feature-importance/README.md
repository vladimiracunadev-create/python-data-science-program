# Clase 086 — Feature importance

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 7** + sklearn permutation_importance docs. ⏱️ Duración estimada: **70 min**.

> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Aprender a medir y comunicar qué variables aportan a un modelo basado en árboles, distinguiendo entre **Mean Decrease in Impurity (MDI)** —el `feature_importances_` por default de scikit-learn— y **permutation importance**, entendiendo los sesgos de cada método. Como complemento, conocer las herramientas modernas de interpretabilidad **SHAP** y **LIME** para explicar predicciones individuales.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Calcular `feature_importances_` en un `RandomForestClassifier` / `GradientBoostingRegressor` y explicar qué mide MDI.
- Aplicar `sklearn.inspection.permutation_importance` sobre el set de validación y comparar el ranking con MDI.
- Identificar los sesgos de MDI (favorece features de alta cardinalidad y continuas) y de permutation (problemas con features correlacionadas).
- Generar explicaciones locales con `shap.TreeExplainer` e interpretar `summary_plot` y `waterfall_plot`.
- Decidir cuándo usar MDI, permutation, SHAP o LIME según contexto (auditoría, debugging, comunicación).

## 🗺️ Temas

- Recordatorio: cómo los árboles eligen splits (impurity / variance reduction).
- MDI: suma ponderada de la reducción de impureza por feature, promediada sobre los árboles.
- Permutation importance: caída del score al permutar aleatoriamente los valores de una feature.
- Sesgos: cardinalidad alta infla MDI; correlación infla/desinfla permutation.
- MDI se calcula sobre train (riesgo de overfitting); permutation se calcula sobre test/valid.
- Interpretabilidad global vs local.
- Complemento moderno: SHAP, LIME, PDP, ICE.

## 📌 Versión profundizada — 2026

El tema moderno que antes vivía como complemento dentro de esta clase ahora tiene su(s) clase(s) propia(s) con patrón completo, ejercicios y homework:

- 👉 [Clase 087 — SHAP en profundidad: TreeExplainer, KernelExplainer, DeepExplainer](../087-shap-en-profundidad-treeexplainer-deepexplainer/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Feature | Una columna de entrada del modelo. |
| Importancia | Un número que resume cuánto **usa** o **necesita** el modelo una columna. |
| Impureza (Gini) | Cuán mezcladas están las clases en un nodo: 0 es un nodo puro. |
| MDI | Importancia calculada con las bajadas de impureza durante el entrenamiento. |
| Permutación | Desordenar los valores de una columna y medir cuánto empeora el modelo. |

**Recorrido de la lección:** la pregunta → la intuición → MDI a mano → permutación a mano → un experimento con ruido → columnas correlacionadas → diagnóstico y práctica.

### 1. El problema

Entrenaste un random forest y funciona. Alguien pregunta: "¿en qué se fija?". Un bosque tiene cientos de árboles y miles de preguntas encadenadas, así que no se puede leer. Necesitamos un resumen por columna. El detalle es que "importante" admite dos sentidos distintos:

- ¿Cuánto usó el modelo esta columna **mientras aprendía**? Eso mide MDI.
- ¿Cuánto **empeoran las predicciones** sobre datos nuevos si la pierdo? Eso mide la permutación.

### 2. La intuición

Pensá en un equipo de trabajo. Una forma de medir a cada persona es contar cuántas veces intervino en las reuniones (MDI). Otra es pedirle que falte una semana y ver cuánto se resiente el resultado (permutación). Alguien puede hablar muchísimo sin aportar nada. Y si dos personas saben exactamente lo mismo, la falta de una casi no se nota.

### 3. MDI en un ejemplo a mano

Un nodo tiene 10 filas: 5 de clase A y 5 de clase B. Su Gini es `1 − 0.5² − 0.5² = 0.5`. El árbol pregunta por la columna `x1` y separa:

| Hijo | Filas | A / B | Gini |
|---|---|---|---|
| Izquierdo | 6 | 5 / 1 | `1 − (5/6)² − (1/6)² = 0.278` |
| Derecho | 4 | 0 / 4 | 0 |

La impureza promedio después del corte es `0.6·0.278 + 0.4·0 = 0.167`. La bajada es `0.5 − 0.167 = 0.333`, y se anota a favor de `x1`. MDI suma todas las bajadas de cada columna (ponderadas por cuántas filas pasan por el nodo), las promedia entre árboles y las normaliza para que sumen 1.

Fijate qué **no** aparece en la cuenta: datos nuevos. Si un árbol corta por una columna de puro ruido para memorizar filas, esa bajada también suma.

### 4. Permutación en un ejemplo a mano

Un modelo predice "aprueba" si `horas > 5`. Con cuatro alumnos:

| horas | real | predicción | horas permutadas | predicción |
|---|---|---|---|---|
| 2 | no | no | 8 | sí |
| 3 | no | no | 3 | no |
| 8 | sí | sí | 2 | no |
| 9 | sí | sí | 9 | sí |

La accuracy original es 4/4 = 1.00 y la permutada es 2/4 = 0.50. La importancia de `horas` es `1.00 − 0.50 = 0.50`. Como el resultado depende del azar del desorden, se repite varias veces (`n_repeats`) y se informa el promedio. No se reentrena nada: solo se vuelve a predecir.

### 5. El experimento: una columna que es puro ruido

Creamos datos donde sabemos la verdad: `x1` (continua) y `x2` (0 o 1) determinan la respuesta; `ruido` (continua) no interviene.

```python
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(42)
x1 = rng.normal(size=1000)
x2 = rng.integers(0, 2, 1000)
ruido = rng.normal(size=1000)                      # no influye en y
y = (x1 + 1.5 * x2 + rng.normal(size=1000) > 0.75).astype(int)
X = np.c_[x1, x2, ruido]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, random_state=42)

modelo = RandomForestClassifier(n_estimators=200, random_state=42).fit(X_tr, y_tr)
print("accuracy train y test:", modelo.score(X_tr, y_tr), modelo.score(X_te, y_te))
print("MDI:", modelo.feature_importances_.round(3))

for nombre, datos, resp in [("test", X_te, y_te), ("train", X_tr, y_tr)]:
    r = permutation_importance(modelo, datos, resp, n_repeats=20, random_state=42)
    print("permutación en", nombre, r.importances_mean.round(3))
```

![Comparación de MDI y permutación en test para dos columnas útiles y una de ruido](img/mdi-vs-permutacion.svg)

El bosque acierta 1.00 en train y 0.79 en test: memorizó parte del ruido. Mirá las consecuencias:

- **MDI** da 0.571 a `x1`, 0.132 a `x2` y **0.297 a `ruido`**. El ruido queda por encima de `x2`, que sí importa: una columna continua ofrece muchísimos puntos de corte, y una binaria solo uno.
- **Permutación en test** da 0.188, 0.146 y 0.002. El ruido queda en cero, como corresponde.
- **Permutación en train** da 0.204 al ruido: el modelo lo usa para memorizar. Por eso se mide sobre datos no vistos.

Las dos escalas no se comparan entre sí: MDI son proporciones que suman 1; permutación son puntos de accuracy perdidos.

### 6. La trampa de las columnas correlacionadas

Ahora agregamos una copia exacta de `x1`.

```python
X2 = np.c_[X, x1]                                  # la cuarta columna repite x1
X_tr, X_te, y_tr, y_te = train_test_split(X2, y, random_state=42)
modelo2 = RandomForestClassifier(n_estimators=200, random_state=42).fit(X_tr, y_tr)

r = permutation_importance(modelo2, X_te, y_te, n_repeats=20, random_state=42)
print("accuracy:", modelo2.score(X_te, y_te))
print("permutación:", r.importances_mean.round(3))

# permutar las dos copias juntas, con el mismo desorden
roto = X_te.copy()
orden = np.random.default_rng(0).permutation(len(X_te))
roto[:, [0, 3]] = X_te[orden][:, [0, 3]]
print("caída del grupo:", round(modelo2.score(X_te, y_te) - modelo2.score(roto, y_te), 3))
```

![Importancia por permutación de x1 sola, con una copia y permutando el grupo](img/correlacionadas.svg)

La información es la misma y la accuracy se mantiene (0.804), pero `x1` baja de 0.188 a 0.089 y su copia muestra 0.058: al romper una, el modelo se apoya en la otra. Permutando **las dos a la vez**, la caída es 0.172. La lectura correcta es sobre el grupo, no sobre cada columna.

### 7. Diagnóstico, cuándo usarlo y qué sigue

| Síntoma | Qué revisar |
|---|---|
| Un ID o una columna al azar aparece arriba en MDI | Sesgo por cardinalidad: confirmá con permutación en test. |
| Todas las permutaciones dan casi cero, pero el modelo acierta | Columnas redundantes: agrupalas y permutá juntas. |
| Importancias negativas pequeñas | La columna no aporta; la diferencia es azar. Mirá `importances_std`. |
| El ranking cambia mucho al cambiar la semilla | Pocos datos o pocas repeticiones: informá la dispersión. |

- **MDI** sirve como primera mirada rápida y gratuita durante la exploración.
- **Permutación** es la opción para decidir o informar, siempre que el modelo ya prediga bien: la importancia de un modelo malo no dice nada del problema.
- Ninguna de las dos indica la **dirección** del efecto ni demuestra **causalidad**.
- Ninguna explica una predicción en particular. Para eso está la **clase 087**, sobre SHAP, que reparte cada predicción entre las columnas.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Un nodo con Gini 0.5 se divide en dos hijos puros. ¿Cuánto baja la impureza?
2. ¿Por qué `id_cliente` puede salir alto en MDI?
3. Permutar una columna deja la accuracy igual. ¿Significa que la columna no se relaciona con la respuesta?
4. ¿La permutación requiere reentrenar el modelo?

**Respuestas**

1. 0.5, porque los hijos tienen impureza cero.
2. Tiene muchos valores distintos y permite cortes que memorizan filas de train.
3. No. Puede haber otra columna con la misma información, o el modelo puede no haberla aprovechado.
4. No. Se desordena la columna y se vuelve a predecir con el mismo modelo.

### Ideas para llevarte

- La importancia describe al **modelo**, no al mundo.
- MDI es rápida, usa train y favorece columnas con muchos valores.
- La permutación se mide en datos no vistos y habla el idioma de tu métrica.
- Con columnas redundantes, evaluá grupos.

## 📖 Definiciones y características

- **`feature_importances_`**: atributo de los estimadores tree-based de sklearn que devuelve un array normalizado (suma 1) con la importancia MDI de cada feature.
- **MDI (Mean Decrease in Impurity)**: para cada feature, suma de las reducciones de impureza (Gini/entropy/MSE) en cada split que la usa, ponderadas por la fracción de muestras que pasan por ese nodo, promediado sobre todos los árboles del ensemble.
- **Sesgo MDI por cardinalidad**: features con muchos valores únicos (IDs, continuas) ofrecen más splits candidatos y suelen aparecer infladas aunque no tengan poder predictivo real.
- **Permutation importance**: diferencia entre el score del modelo con la columna original y el score tras permutar aleatoriamente esa columna. Se calcula sobre datos **no vistos** (test/valid).
- **SHAP value**: contribución de una feature a la predicción de una instancia específica, promediada sobre todos los órdenes posibles de inclusión (Shapley values de teoría de juegos).
- **LIME**: aproximación local con un modelo interpretable (regresión lineal/árbol pequeño) entrenado sobre perturbaciones de la instancia ponderadas por cercanía.
- **PDP (Partial Dependence Plot)**: efecto marginal promedio de una o dos features sobre la predicción, marginalizando sobre el resto.
- **ICE (Individual Conditional Expectation)**: como PDP pero una curva por instancia, revela heterogeneidad oculta por el promedio.

## 📂 Dataset / recursos

- Dataset: `sklearn.datasets.fetch_california_housing` (regresión) y/o `load_breast_cancer` (clasificación).
- Librerías: `scikit-learn`, `shap`, `lime`, `matplotlib`.
- Instalación: `pip install shap lime`.

## 🧪 Ejercicios

1. Entrená un `RandomForestRegressor` sobre California Housing. Imprimí `feature_importances_` ordenado y graficalo como `barh`.
2. Calculá `permutation_importance` sobre el set de test con `n_repeats=10`. Comparalo con MDI en un DataFrame lado a lado. ¿Coincide el top-3?
3. Agregá una columna `random_id = np.arange(len(X))` y reentrená. Mostrá cómo MDI le asigna importancia espuria mientras permutation la ignora.
4. Generá `shap.summary_plot` con `TreeExplainer` y explicá la diferencia entre el plot tipo *beeswarm* (impacto + dirección) y un bar plot de MDI.
5. Elegí una instancia mal clasificada (o con error grande en regresión) y explicala con `shap.waterfall_plot`. Anotá las 3 features que más empujaron la predicción.

## 📝 Homework verificable

Sobre el dataset `load_breast_cancer`, entrená un `RandomForestClassifier` y entregá un notebook que:

1. Reporte el top-5 de features según MDI y según permutation (sobre test).
2. Genere `shap.summary_plot` y guarde el PNG.
3. Explique con SHAP una predicción correcta y una incorrecta (`waterfall_plot`).

**Criterio de aceptación**: los rankings MDI y permutation pueden diferir, pero el alumno debe justificar la diferencia en 2-3 líneas mencionando cardinalidad/correlación. El SHAP debe mostrar que las contribuciones suman (aproximadamente) la diferencia entre `expected_value` y la predicción.

## ⚠️ Errores comunes

1. **Interpretar MDI con features de alta cardinalidad**: IDs, fechas como int, o continuas con muchos decimales aparecen infladas. Siempre validá con permutation.
2. **Calcular permutation importance sobre train**: si el modelo overfittea, el ranking es inútil. Siempre sobre test/valid.
3. **Confiar en permutation con features correlacionadas**: si dos features llevan info redundante, permutar una sola subestima ambas (el modelo se apoya en la otra). Considerá agrupar features correlacionadas.
4. **Usar `KernelExplainer` de SHAP sobre un Random Forest**: lento e innecesario. Usá `TreeExplainer`, que es exacto y ~100x más rápido.
5. **Reportar feature importance sin escalado/contexto**: un valor de 0.15 no significa nada si no decís contra qué se compara. Mostrá ranking o porcentajes acumulados.

## ❓ Preguntas frecuentes

1. **¿SHAP o LIME?** SHAP si trabajás con tabular y querés rigor (especialmente con árboles, por `TreeExplainer`). LIME si necesitás explicar texto/imagen o un modelo donde SHAP es prohibitivamente lento.
2. **¿Por qué MDI suma 1 y permutation no?** MDI está normalizado por construcción; permutation devuelve la caída absoluta de score, que depende de la métrica usada.
3. **¿Puedo usar feature importance para selección de features?** Sí, pero con cuidado: usá permutation sobre validación, no MDI sobre train. Mejor aún: `SelectFromModel` o RFE con CV.
4. **¿Qué pasa si dos features están perfectamente correlacionadas?** MDI las reparte arbitrariamente; permutation puede mostrar ambas como poco importantes. SHAP también distribuye entre ellas. Detectalas con `corr()` antes de entrenar.
5. **¿SHAP funciona con XGBoost/LightGBM/CatBoost?** Sí, los tres tienen integración nativa con `TreeExplainer`. De hecho, XGBoost y LightGBM exponen `pred_contribs` que son SHAP values calculados internamente.

## 🔗 Referencias

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed.), cap. 7 "Ensemble Learning and Random Forests" — sección "Feature Importance".
- scikit-learn docs: [Permutation feature importance](https://scikit-learn.org/1.8/modules/permutation_importance.html) y [`partial_dependence`](https://scikit-learn.org/1.8/modules/partial_dependence.html).
- SHAP docs: <https://shap.readthedocs.io/> — Lundberg & Lee (2017), *A Unified Approach to Interpreting Model Predictions*, NeurIPS.
- LIME paper: Ribeiro, Singh & Guestrin (2016), *"Why Should I Trust You?": Explaining the Predictions of Any Classifier*, KDD. Repo: <https://github.com/marcotcr/lime>.
- Molnar, C. *Interpretable Machine Learning* (libro online gratuito): <https://christophm.github.io/interpretable-ml-book/>.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-086-feature-importance-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-086-feature-importance-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 087 — SHAP en profundidad: TreeExplainer, KernelExplainer, DeepExplainer](../087-shap-en-profundidad-treeexplainer-deepexplainer/README.md)
