# Clase 085 — Random Forests y Extra Trees

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 7**. ⏱️ Duración estimada: **60 min**.

> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Entender Random Forests y Extra Trees como ensambles de árboles decorrelacionados, diferenciar sus mecanismos de aleatoriedad y elegir hiperparámetros razonables para problemas reales de clasificación y regresión.

## 📚 Resultados de aprendizaje

Al terminar la clase vas a poder:

1. Explicar **por qué un Random Forest reduce varianza** respecto a un árbol único, usando los conceptos de bagging y subsampling de features.
2. Diferenciar **Random Forest vs Extra Trees** (thresholds óptimos vs aleatorios) y argumentar cuándo conviene cada uno.
3. Configurar los hiperparámetros clave (`n_estimators`, `max_features`, `max_depth`, `bootstrap`, `min_samples_leaf`) con criterios fundados.
4. Entrenar y comparar `RandomForestClassifier` y `ExtraTreesClassifier` de scikit-learn en un dataset tabular, midiendo accuracy y tiempo.
5. Interpretar `oob_score_` como estimación honesta del error de generalización sin necesidad de validación cruzada.

## 🗺️ Temas

- Repaso de bagging: bootstrap + agregación → reducción de varianza.
- Random Forest: bagging de árboles + **subsampling de features** en cada split.
- Extra Trees (Extremely Randomized Trees): thresholds **aleatorios** en lugar de óptimos.
- Hiperparámetros: `n_estimators`, `max_features`, `max_depth`, `min_samples_leaf`, `bootstrap`, `oob_score`.
- Out-of-Bag (OOB) score y su uso como reemplazo de CV.
- Comparativa empírica: bias, varianza, tiempo de entrenamiento.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Bagging | Entrenar cada árbol con una muestra distinta de las filas (clase 084). |
| `max_features` | Cuántas columnas se sortean como candidatas en cada corte. |
| Correlación `ρ` | Cuánto se parecen los errores de dos árboles. |
| Random Forest | Bagging de árboles más sorteo de columnas en cada nodo. |
| Extra Trees | Además sortea el umbral de cada columna candidata. |
| OOB | Evaluar cada fila con los árboles que no la usaron. |

**Recorrido de la lección:** el problema → la cuenta de la varianza → dos fuentes de azar → comparación → cuántos árboles → diagnóstico → práctica.

### 1. El problema

Con bagging, los árboles ven muestras distintas pero suelen descubrir lo mismo. Si una columna es muy fuerte, casi todos la usan en la raíz, terminan parecidos y promediarlos ayuda menos.

### 2. La intuición

Si en una reunión siempre habla primero la misma persona, las opiniones se alinean. Random Forest, en cada pregunta, deja opinar solo a algunas columnas elegidas al azar. Así aparecen caminos que de otro modo quedarían tapados.

### 3. La cuenta que lo justifica

Si cada árbol tiene varianza `σ²` y cada par tiene correlación `ρ`, el promedio de `B` árboles tiene varianza `ρσ² + (1 − ρ)σ²/B`. Con `σ² = 1`:

| `ρ` | `B = 10` | `B = 100` | Piso |
|---|---|---|---|
| 0.6 | 0.640 | 0.604 | 0.6 |
| 0.3 | 0.370 | 0.307 | 0.3 |

Pasar de 10 a 100 árboles con `ρ = 0.6` casi no cambia nada. Bajar `ρ` a 0.3 reduce la varianza a la mitad. El precio: cada árbol, al elegir entre menos opciones, suele ser algo peor por sí solo.

### 4. Dos formas de elegir un corte

En cada nodo:

- **Random Forest** sortea columnas y, en cada una, busca el **mejor** umbral.
- **Extra Trees** sortea columnas, sortea **un umbral** al azar para cada una y se queda con la mejor de esas propuestas.

Ejemplo: seis filas con clases `A A A B B B` y una columna con valores 1 a 6. Random Forest prueba todos los cortes y encuentra `≤ 3.5`, con Gini ponderado 0. Si Extra Trees sortea 2.2, quedan `A A` y `A B B B`: el Gini ponderado es `4/6 · 0.375 = 0.25`. Es un corte peor, pero distinto en cada árbol.

![Gini ponderado según el umbral, con el mejor corte y varios umbrales sorteados](img/umbrales.svg)

Por defecto, Random Forest usa `bootstrap=True` y Extra Trees usa todas las filas (`bootstrap=False`).

### 5. Comparación en el mismo problema

```python
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import BaggingClassifier, ExtraTreesClassifier, RandomForestClassifier
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

modelos = {
    "árbol": DecisionTreeClassifier(random_state=42),
    "bagging": BaggingClassifier(DecisionTreeClassifier(), n_estimators=200, random_state=42),
    "random forest": RandomForestClassifier(n_estimators=200, random_state=42),
    "extra trees": ExtraTreesClassifier(n_estimators=200, random_state=42),
}
for nombre, m in modelos.items():
    cv = cross_val_score(m, X_train, y_train, cv=5).mean()
    test = m.fit(X_train, y_train).score(X_test, y_test)
    print(f"{nombre:14} cv={cv:.3f} test={test:.3f}")
```

| Modelo | CV | Test |
|---|---|---|
| Árbol | 0.910 | 0.912 |
| Bagging | 0.958 | 0.947 |
| Random Forest | 0.960 | 0.956 |
| Extra Trees | 0.969 | 0.956 |

El salto grande es pasar de un árbol a muchos. Las diferencias entre ensembles son de pocas filas: no declares un ganador universal.

Ahora medimos si el sorteo de columnas de verdad separa a los árboles:

```python
import numpy as np

for mf in [1, "sqrt", 1.0]:      # 1 columna, raíz de 30, todas
    rf = RandomForestClassifier(n_estimators=200, max_features=mf, random_state=42)
    rf.fit(X_train, y_train)
    probas = np.array([t.predict_proba(X_test)[:, 1] for t in rf.estimators_])
    corr = np.corrcoef(probas - y_test)[np.triu_indices(200, 1)].mean()
    solo = np.mean((probas > 0.5) == y_test)
    print(f"{str(mf):5} correlación={corr:.3f} árbol promedio={solo:.3f} "
          f"bosque={rf.score(X_test, y_test):.3f}")
```

Con una columna por corte, la correlación media entre errores es 0.335; con la raíz, 0.397; con todas, 0.417. A la vez, el árbol promedio con una sola columna acierta menos (0.892 contra 0.918). `max_features` regula ese intercambio. Este diagnóstico usa el test solo para mostrarlo; no elijas el valor con él.

![Correlación entre errores y acierto del árbol promedio según max features](img/correlacion.svg)

### 6. Cuántos árboles, y sin tocar el test

```python
for n in [25, 50, 100, 200, 500]:
    rf = RandomForestClassifier(n_estimators=n, oob_score=True, random_state=42)
    rf.fit(X_train, y_train)
    print(n, "OOB:", round(rf.oob_score_, 3))
```

El OOB pasa de 0.947 con 25 árboles a 0.960 con 200 y 500, con pequeños vaivenes en el camino. Agregar árboles no suele aumentar el sobreajuste; cuesta tiempo y memoria.

![Score out-of-bag de un Random Forest según la cantidad de árboles](img/oob-arboles.svg)

### 7. Diagnóstico y cuándo usarlo

- **Train muy alto y OOB bajo:** subí `min_samples_leaf` o bajá `max_features`.
- **Train y OOB bajos:** aumentá `max_features` o mejorá las columnas.
- **OOB cambia mucho con la semilla:** faltan árboles o filas.
- **Datos por grupos o por fecha:** el OOB mezcla filas relacionadas y sale optimista; validá respetando esa estructura.

Es un buen primer modelo fuerte para datos tabulares. No extrapola (clase 082), ocupa más que un árbol y ya no se lee como una regla. En la **clase 086** vas a ver cómo preguntarle qué columnas usa, y con qué cautelas.

### Practicá antes de los ejercicios

1. Con 30 columnas, ¿cuántas candidatas usa `"sqrt"`?
2. ¿Qué diferencia a Extra Trees al elegir un umbral?
3. Si `ρ = 1`, ¿cuánto ayuda agregar árboles?
4. ¿Por qué `oob_score=True` falla con la configuración por defecto de Extra Trees?

**Respuestas**

1. La parte entera de `√30`: 5.
2. Lo sortea en vez de buscar el mejor.
3. Nada: la varianza queda en `σ²`.
4. Porque usa `bootstrap=False`: ninguna fila queda fuera.

### Ideas para llevarte

- Un bosque promedia árboles que se equivocan de forma algo distinta.
- El sorteo de columnas ocurre en cada nodo.
- Extra Trees agrega azar en los umbrales.
- Menos correlación suele costar árboles individuales más débiles.
- El OOB es útil si las filas son independientes.

## 📖 Definiciones y características

- **Random Forest**: ensamble de árboles de decisión entrenados sobre muestras bootstrap del dataset; en cada split solo se considera un subconjunto aleatorio de features. La predicción final es voto mayoritario (clasificación) o promedio (regresión).
- **Extra Trees**: variante de Random Forest donde, para cada feature candidata en un split, **el threshold se elige al azar** en lugar de buscar el óptimo. Esto añade más aleatoriedad → mayor reducción de varianza a costa de un poco más de sesgo, y es **más rápido** de entrenar.
- **`n_estimators`**: cantidad de árboles. Más árboles → mejor performance y mayor estabilidad, pero rendimiento decreciente. Valores típicos: 100–500.
- **`max_features`**: cantidad de features consideradas por split. Default `sqrt(n_features)` para clasificación, `n_features` (o `1.0`) para regresión. Bajarlo aumenta decorrelación entre árboles.
- **`bootstrap`**: si `True` (default en RF), cada árbol se entrena sobre una muestra bootstrap; si `False` (default en ExtraTrees), sobre todo el dataset. Solo con `bootstrap=True` se puede calcular OOB.
- **Feature subsampling**: técnica clave que diferencia RF de un simple bagging de árboles; obliga a cada árbol a explorar diferentes combinaciones, **decorrelacionando** sus errores.
- **Decorrelación**: cuanto menos correlacionados estén los errores de los árboles, mayor la reducción de varianza del ensamble (el promedio de variables correlacionadas reduce varianza más lento que el de independientes).
- **OOB score (`oob_score_`)**: precisión calculada sobre las muestras que no entraron en el bootstrap de cada árbol; estima generalización sin gastar un split de validación.

## 📂 Dataset / recursos

- **Dataset principal**: `sklearn.datasets.load_breast_cancer()` (569 muestras, 30 features, binario).
- **Dataset secundario** (regresión): `sklearn.datasets.fetch_california_housing()`.
- **Librerías**: `scikit-learn >= 1.3`, `numpy`, `pandas`, `matplotlib`.
- **Notebook**: `notebook.ipynb` con ejemplos guiados.

## 🧪 Ejercicios

1. **Baseline**: entrená un `DecisionTreeClassifier` único sobre `load_breast_cancer` con `random_state=42` y reportá accuracy en test (split 80/20).
2. **Random Forest**: entrená un `RandomForestClassifier(n_estimators=200, random_state=42)` y compará accuracy y tiempo contra el árbol único.
3. **Extra Trees**: entrená un `ExtraTreesClassifier(n_estimators=200, random_state=42)` y compará contra RF en accuracy y tiempo de entrenamiento.
4. **OOB**: entrená un RF con `oob_score=True, bootstrap=True` y compará `oob_score_` contra el accuracy de test; ¿se parecen?
5. **Sensibilidad a `max_features`**: variá `max_features` en `[1, 'sqrt', 'log2', 0.5, 1.0]` y graficá accuracy de CV; identificá el óptimo.

## 📝 Homework verificable

Sobre `fetch_california_housing`:

1. Entrená `RandomForestRegressor` y `ExtraTreesRegressor` con `n_estimators=300, random_state=42`.
2. Reportá `R²` en test (split 80/20) y tiempo de entrenamiento de cada uno.
3. Tuneá `max_features` con `GridSearchCV` (cv=3) sobre `[0.3, 0.5, 0.7, 1.0]` para el mejor de los dos.

**Criterio de aprobación**: el mejor modelo tuneado alcanza **R² ≥ 0.80** en test, y entregás una tabla comparativa con R², tiempo y `max_features` óptimo.

## ⚠️ Errores comunes

- **Confundir `bootstrap=False` con desactivar el ensamble**: los árboles siguen siendo distintos por el subsampling de features y, en ExtraTrees, por los thresholds aleatorios.
- **Pedir `oob_score=True` con `bootstrap=False`**: scikit-learn lanza error; el OOB requiere muestras fuera del bootstrap.
- **Inflar `n_estimators` sin medir**: pasar de 500 a 2000 árboles rara vez mueve la aguja y multiplica tiempo/memoria. Medí la curva.
- **No fijar `random_state`**: hace que los resultados no sean reproducibles entre corridas; siempre fijalo en ejercicios y benchmarks.
- **Usar `max_features=1.0` en clasificación**: anula el subsampling de features y degrada la decorrelación; quedate con `'sqrt'` salvo evidencia en contra.

## ❓ Preguntas frecuentes

- **¿RF o ExtraTrees?** Si tenés mucho ruido en los features o el dataset es grande y el tiempo importa, probá **ExtraTrees** (más rápido, más reducción de varianza). Ambos calculan OOB score con `bootstrap=True` (default solo en RF); con datasets chicos o limpios, compará los dos. En la práctica: probá los dos, la diferencia suele ser < 1%.
- **¿Cuántos árboles necesito?** Empezá con 100, subí a 300–500 si ves margen. Más allá, ganancias marginales.
- **¿Random Forest sufre overfitting?** Mucho menos que un árbol único, pero sí puede sobreajustar con datasets muy chicos o con árboles demasiado profundos sin regularización (`min_samples_leaf`).
- **¿Sirven para features categóricas?** Sí, pero scikit-learn requiere encoding previo (OneHot o Ordinal). Otros frameworks (LightGBM, CatBoost) los manejan nativamente.
- **¿Por qué el OOB es una buena estimación?** Cada muestra queda fuera de ~37% de los árboles (por la matemática del bootstrap), lo que da un estimador casi insesgado del error de generalización, gratis.

## 🔗 Referencias

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3ra ed.), **cap. 7 — Ensemble Learning and Random Forests**, sección "Random Forests".
- Breiman, L. (2001). *Random Forests*. Machine Learning, 45(1), 5–32.
- Geurts, P., Ernst, D., & Wehenkel, L. (2006). *Extremely Randomized Trees*. Machine Learning, 63(1), 3–42.
- Documentación scikit-learn: [`RandomForestClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.RandomForestClassifier.html) y [`ExtraTreesClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.ExtraTreesClassifier.html).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-085-random-forests-y-extra-trees-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-085-random-forests-y-extra-trees-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 086 — Feature importance](../086-feature-importance/README.md)
