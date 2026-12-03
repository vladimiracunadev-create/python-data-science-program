# Clase 089 — XGBoost, LightGBM y CatBoost

> Parte: **1 — Machine Learning Clásico** · Fuente: docs XGBoost/LightGBM/CatBoost + Géron, **cap. 7**. ⏱️ Duración estimada: **80 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Conocer las tres librerías de **gradient boosting moderno** que dominan tabular ML —XGBoost, LightGBM y CatBoost—, entender sus diferencias algorítmicas (level-wise vs leaf-wise, manejo de categóricas, regularización) y saber elegir la adecuada según el problema, usando sus APIs sklearn-compatibles con early stopping.

## 📚 Resultados de aprendizaje

Al terminar la clase, vas a poder:

1. Instalar y usar `xgboost`, `lightgbm` y `catboost` con la **API sklearn** (`fit`/`predict`/`predict_proba`).
2. Explicar la diferencia entre crecimiento **level-wise** (XGBoost por defecto) y **leaf-wise** (LightGBM) y sus implicancias en velocidad y overfitting.
3. Configurar **early stopping** con `eval_set` y `early_stopping_rounds` (en LightGBM 4, el callback `lgb.early_stopping`) para evitar overfitting y ahorrar tiempo.
4. Manejar features categóricas: `enable_categorical=True` o encoding en XGBoost, `categorical_feature` en LightGBM, `cat_features` nativo en CatBoost con **ordered target statistics**.
5. Elegir la librería apropiada según tamaño de dataset, presencia de categóricas y necesidad de velocidad de entrenamiento o inferencia.

## 🗺️ Temas

1. Repaso: gradient boosting como ensemble secuencial (de clase 088).
2. **XGBoost**: histogram-based, level-wise, regularización L1+L2, sparse-aware.
3. **LightGBM**: leaf-wise growth, **GOSS** (Gradient-based One-Side Sampling), **EFB** (Exclusive Feature Bundling).
4. **CatBoost**: **ordered boosting**, manejo nativo de categóricas, symmetric trees.
5. Tabla comparativa de los 3.
6. Instalación: `pip install xgboost lightgbm catboost`.
7. API sklearn unificada: `XGBClassifier`, `LGBMClassifier`, `CatBoostClassifier`.
8. Early stopping con `eval_set`.
9. Categorical features en cada uno.
10. Cuándo cada uno: heurísticas prácticas.

### Tabla comparativa

| Aspecto | XGBoost | LightGBM | CatBoost |
|---|---|---|---|
| Crecimiento del árbol | Level-wise (default) | Leaf-wise | Symmetric (oblivious) |
| Velocidad entrenamiento | Media | **Muy rápida** | Media |
| Velocidad inferencia | Rápida | Rápida | **Muy rápida** |
| Categóricas nativas | ✅ (`enable_categorical`) | ⚠️ (índices, ordinal) | ✅ (ordered target statistics) |
| Manejo de NaN | ✅ | ✅ | ✅ |
| Overfitting en datasets chicos | Bajo | **Más riesgo** (leaf-wise) | Bajo |
| Hiperparámetro clave | `max_depth` | `num_leaves` | `depth` |
| GPU | ✅ | ✅ | ✅ |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Histograma | Agrupar los valores de una columna en cajones para probar menos cortes. |
| Level-wise | Crecer el árbol piso por piso. |
| Leaf-wise | Partir siempre la hoja que más reduce la pérdida. |
| Árbol simétrico | Todos los nodos de un mismo nivel hacen la misma pregunta. |
| Hessiano (`h`) | Cuánto se curva la pérdida en cada fila; pondera su corrección. |
| Target statistics | Reemplazar una categoría por un resumen de la respuesta. |

**Recorrido de la lección:** qué cambia respecto del boosting clásico → el valor de una hoja a mano → formas de crecer → early stopping → categóricas → diagnóstico y práctica.

### 1. El problema y la intuición

El gradient boosting de la clase 088 funciona, pero con muchas filas probar cada corte posible es lento, y sin frenos memoriza. XGBoost, LightGBM y CatBoost son tres talleres que fabrican **el mismo producto** (árboles que corrigen errores en cadena) con herramientas distintas: atajos para buscar cortes, castigos a hojas extremas y tratamiento propio de categorías.

La búsqueda por histograma es el atajo principal: en vez de probar un millón de valores distintos como umbral, se agrupan en unos cientos de cajones y se prueban los bordes.

### 2. El valor de una hoja, a mano

XGBoost calcula cada hoja con `w = −G / (H + λ)`, donde `G` suma los gradientes y `H` los hessianos de las filas que caen ahí. Con pérdida `½·(y − ŷ)²`, el gradiente es `ŷ − y` y el hessiano es 1.

Tres filas con residuos `y − ŷ = 4, 5, 6`: `G = −15`, `H = 3`.

| `λ` | Valor de la hoja | Lectura |
|---|---|---|
| 0 | 15 / 3 = **5.00** | El promedio de los residuos. |
| 1 | 15 / 4 = **3.75** | Corrige con prudencia. |
| 10 | 15 / 13 = **1.15** | Corrige muy poco. |

![Valor de una hoja según lambda, con tres filas y con treinta](img/regularizacion-hoja.svg)

El freno pesa más cuando la hoja tiene **pocas filas**: con 30 filas de residuo promedio 5 y `λ = 1`, la hoja vale `150/31 = 4.84`, casi lo mismo que sin freno. Después, además, la corrección se multiplica por el `learning_rate`.

### 3. Tres formas de crecer

![Esquema de árboles level-wise, leaf-wise y simétrico](img/crecimiento.svg)

- **Level-wise** (XGBoost por defecto): equilibrado; se controla con `max_depth`.
- **Leaf-wise** (LightGBM): gasta las hojas donde más rinden y puede quedar muy profundo en una rama; se controla con `num_leaves`, `min_child_samples` y `max_depth`.
- **Simétrico** (CatBoost por defecto): menos flexible por árbol, lo que actúa como freno, y muy rápido al predecir.

Un árbol de profundidad 4 puede tener hasta `2⁴ = 16` hojas. Por eso `num_leaves=31` en LightGBM no es "equivalente" a `max_depth=4`.

### 4. Early stopping en la práctica

Las librerías se detienen cuando la pérdida de validación lleva un número de rondas sin mejorar, pero **se pide distinto**: en XGBoost `early_stopping_rounds` va en el constructor; en LightGBM se pasa un *callback* a `fit`.

```python
import lightgbm as lgb
import xgboost as xgb
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split

X, y = make_classification(5000, 20, n_informative=8, flip_y=0.05, random_state=42)
X_resto, X_te, y_resto, y_te = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
X_tr, X_va, y_tr, y_va = train_test_split(X_resto, y_resto, test_size=0.25,
                                          random_state=42, stratify=y_resto)

m_xgb = xgb.XGBClassifier(n_estimators=1000, learning_rate=0.05, max_depth=4,
                          early_stopping_rounds=30, eval_metric="logloss",
                          random_state=42, n_jobs=1)
m_xgb.fit(X_tr, y_tr, eval_set=[(X_va, y_va)], verbose=False)

m_lgb = lgb.LGBMClassifier(n_estimators=1000, learning_rate=0.05, num_leaves=15,
                           random_state=42, n_jobs=1, verbose=-1)
# LightGBM 4.7 avisa que eval_set está obsoleto y propone eval_X / eval_y
m_lgb.fit(X_tr, y_tr, eval_set=[(X_va, y_va)],
          callbacks=[lgb.early_stopping(30, verbose=False)])

print("XGBoost :", m_xgb.best_iteration + 1, "árboles, test", m_xgb.score(X_te, y_te))
print("LightGBM:", m_lgb.best_iteration_, "árboles, test", m_lgb.score(X_te, y_te))
```

En esta corrida XGBoost usa 389 árboles y acierta 0.902; LightGBM usa 406 y acierta 0.925. **No es un ranking**: es un solo dataset sintético, sin ajustar hiperparámetros, y las dos configuraciones no son equivalentes. Para elegir, compará con tus datos y las mismas particiones.

### 5. Categóricas

Supongamos que `ciudad` se reemplaza por el promedio de la respuesta de esa ciudad. Si una ciudad tiene una sola fila, el número codificado **es su respuesta**: el modelo hace trampa en train. CatBoost lo evita ordenando las filas al azar y codificando cada una solo con las **anteriores**:

| Orden | Ciudad | `y` | Previas de esa ciudad | Codificación con prior 0.5 |
|---|---|---|---|---|
| 1 | A | 1 | ninguna | (0 + 0.5) / (0 + 1) = 0.50 |
| 2 | A | 0 | `[1]` | (1 + 0.5) / (1 + 1) = 0.75 |
| 3 | A | 1 | `[1, 0]` | (1 + 0.5) / (2 + 1) = 0.50 |

Eso son las *ordered target statistics*. El *ordered boosting* es una idea hermana, aplicada al cálculo de los residuos, y es una opción del entrenamiento (`boosting_type`).

XGBoost (`enable_categorical=True`) y LightGBM (columnas de tipo `category` en pandas) también dividen por categorías sin one-hot. CatBoost no está instalado en el entorno donde se verificó esta sección, así que el ejemplo queda sin ejecutar:

```text
from catboost import CatBoostClassifier
modelo = CatBoostClassifier(iterations=1000, cat_features=["ciudad"], verbose=False)
modelo.fit(X_tr, y_tr, eval_set=(X_va, y_va), early_stopping_rounds=50)
```

### 6. Diagnóstico, cuándo usarlo y qué sigue

| Síntoma | Qué probar |
|---|---|
| `best_iteration` pegado al máximo | No llegó a parar: subí `n_estimators` o el `learning_rate`. |
| Para en muy pocas rondas | `learning_rate` alto o validación chica y ruidosa. |
| Gran brecha entre train y validación | Menos hojas o profundidad, más filas mínimas por hoja, más `λ`, submuestreo. |
| Validación excelente y producción mala | Buscá fugas, sobre todo en categorías codificadas con la respuesta. |

Empezá con la librería que tu equipo pueda mantener. Con muy pocas filas, un modelo lineal o un random forest pueden bastar. En la **clase 090** vamos a combinar modelos distintos, incluidos estos, con stacking.

### Practicá antes de los ejercicios

1. `G = −8`, `H = 3`, `λ = 1`. ¿Cuánto vale la hoja?
2. ¿Qué parámetro limita directamente la complejidad leaf-wise?
3. ¿Por qué el conjunto de early stopping no debería ser el test final?
4. Primera fila de una categoría nueva con prior 0.3: ¿qué codificación ordenada recibe?

**Respuestas**

1. `8 / 4 = 2`.
2. `num_leaves`.
3. Porque se usa para decidir el número de árboles: deja de ser una evaluación independiente.
4. 0.3, el prior, porque no hay filas anteriores.

### Ideas para llevarte

- Las tres son gradient boosting; difieren en cómo construyen cada árbol.
- `λ` frena sobre todo las hojas con poca evidencia.
- Leaf-wise se controla con hojas, no solo con profundidad.
- La sintaxis de early stopping cambia entre librerías y versiones.
- Codificar con la respuesta exige cuidar las fugas.

## 📖 Definiciones y características

- **XGBoost (eXtreme Gradient Boosting)**: implementación optimizada de gradient boosting con regularización L1/L2 explícita, manejo de sparsity y construcción de árboles **level-wise** (todos los nodos de un nivel antes de bajar). Paper de Chen & Guestrin (2016).
- **LightGBM**: librería de Microsoft (2017) que crece árboles **leaf-wise** (expande la hoja con mayor pérdida), histogram-based, mucho más rápida en datasets grandes. Más propensa a overfit en datos chicos.
- **CatBoost**: librería de Yandex (2017) optimizada para features categóricas; usa **ordered boosting** para evitar target leakage y **symmetric trees** (todos los splits del mismo nivel usan la misma condición) que aceleran inferencia.
- **Level-wise growth**: estrategia de XGBoost; expande **todos los nodos de un nivel** antes de pasar al siguiente. Árbol balanceado, menos overfitting, más lento.
- **Leaf-wise growth**: estrategia de LightGBM; expande siempre la **hoja con mayor reducción de pérdida**. Árbol desbalanceado, más rápido, mayor riesgo de overfit si no se controla `num_leaves`.
- **Histogram-based splitting**: bucketea features continuas en `max_bin` histogramas (típicamente 255) para evaluar splits en O(bins) en lugar de O(n). Usado por los tres.
- **GOSS (Gradient-based One-Side Sampling)**: técnica de LightGBM que retiene **todas las instancias con gradiente grande** y submuestrea aleatoriamente las de gradiente chico, acelerando sin perder precisión.
- **EFB (Exclusive Feature Bundling)**: en LightGBM, agrupa features sparse mutuamente excluyentes en una sola, reduciendo dimensionalidad efectiva.
- **Ordered boosting**: técnica de CatBoost; para cada muestra usa un modelo entrenado **sin esa muestra** para calcular su residual, evitando el **target leakage** que ocurre al encodear categóricas con target mean usando la misma muestra.
- **Target leakage en categóricas**: cuando se codifica una categoría usando el target de las mismas filas que se entrenan, inflando artificialmente la performance en train; CatBoost lo evita con ordered TS (target statistics).

## 📂 Dataset / recursos

- `sklearn.datasets.fetch_openml('adult')` o `'credit-g'` — datasets con mezcla de numéricas y categóricas, ideales para comparar las 3 librerías.
- Alternativa: cualquier dataset tabular con >10k filas y columnas categóricas.
- Notebook: `notebook.ipynb` (no editar — se entrega).

## 🧪 Ejercicios

1. **Instalación y smoke test**: instalar las 3 librerías, importarlas e imprimir versiones. Confirmar que cargan sin error.
2. **XGBoost básico**: entrenar `XGBClassifier` sobre `adult` (con OneHotEncoder para categóricas), usar `eval_set` y `early_stopping_rounds=20` (en el constructor), reportar accuracy en test y la mejor iteración.
3. **LightGBM con leaf-wise**: entrenar `LGBMClassifier` pasando `categorical_feature` con los índices de columnas categóricas (encoding ordinal previo). Comparar tiempo de entrenamiento vs XGBoost.
4. **CatBoost nativo**: entrenar `CatBoostClassifier` pasando `cat_features` con los nombres de columnas — **sin encoding manual**. Verificar que la accuracy se mantiene o mejora respecto a 2 y 3.
5. **Comparativa final**: entrenar los 3 modelos sobre el **mismo dataset** con los mismos splits, reportar en una tabla: accuracy test, tiempo de fit, tiempo de predict y mejor iteración. Concluir cuál elegirías.

## 📝 Homework verificable

Construí un script `boosting_showdown.py` que reciba `--dataset <nombre openml>` y entrene los tres modelos (XGBoost, LightGBM, CatBoost) con early stopping de 50 rondas (en LightGBM, `callbacks=[lgb.early_stopping(50)]`), los mismos `train/test_split(random_state=42)`, y emita un CSV `resultados.csv` con columnas: `modelo`, `accuracy_test`, `tiempo_fit_seg`, `tiempo_predict_seg`, `mejor_iter`.

**Criterio de aprobado**:

- Los 3 modelos entrenan sin error sobre al menos un dataset con categóricas.
- CatBoost se entrena **sin OneHotEncoder previo** (usa `cat_features`).
- El CSV contiene las 3 filas con valores no nulos.
- En el README del homework, una conclusión de 3 líneas justificando cuál elegirías.

## ⚠️ Errores comunes

1. **Olvidar `early_stopping_rounds` con `eval_set`**: si pasás `eval_set` pero no `early_stopping_rounds`, entrenás las `n_estimators` completas sin parar — desperdiciás tiempo y podés overfittear.
2. **Usar `max_depth` alto en LightGBM**: como crece leaf-wise, `num_leaves` es el parámetro de control real; `max_depth=-1` (sin límite) con `num_leaves` alto explota en overfit.
3. **Pasar strings a XGBoost**: XGBoost **no maneja categóricas como strings** por default (sí desde 1.5 con `enable_categorical=True`, pero limitado); olvidarse y obtener `ValueError: could not convert string to float`.
4. **OneHotEncodear para CatBoost**: anula su ventaja principal —las ordered target statistics—; pasale las categóricas crudas con `cat_features`.
5. **Comparar con `n_estimators` distintos**: si XGBoost para en 200 y LightGBM en 800 por early stopping, comparar tiempos absolutos sin normalizar es injusto; reportá también iteraciones.

## ❓ Preguntas frecuentes

1. **¿XGBoost, LightGBM o CatBoost?**
   - **LightGBM** si tenés dataset grande (>100k filas) y querés velocidad.
   - **CatBoost** si tenés muchas categóricas de alta cardinalidad.
   - **XGBoost** si necesitás máxima madurez del ecosistema, integración con Spark/Dask, o ya tenés pipeline montado.

2. **¿Cuál gana competencias de Kaggle?** Históricamente XGBoost, hoy mezclado: LightGBM y CatBoost ganan terreno. Stacking de los tres suele rendir mejor que cualquiera solo.

3. **¿Son sklearn-compatibles?** Sí — todos exponen `XGBClassifier`/`LGBMClassifier`/`CatBoostClassifier` con `fit`/`predict`/`predict_proba`/`score`, usables en `Pipeline`, `GridSearchCV`, `cross_val_score`.

4. **¿Soportan GPU?** Sí los tres. XGBoost con `device='cuda'`, LightGBM con `device='gpu'`, CatBoost con `task_type='GPU'`. Útil con datasets grandes.

5. **¿Cómo elijo `num_leaves` en LightGBM?** Regla práctica: `num_leaves < 2^max_depth`. Empezá con `31` (default) y subí gradualmente monitoreando val loss.

## 🔗 Referencias

- **XGBoost docs** — <https://xgboost.readthedocs.io/>
- **LightGBM docs** — <https://lightgbm.readthedocs.io/>
- **CatBoost docs** — <https://catboost.ai/docs/>
- Chen, T. & Guestrin, C. (2016). *XGBoost: A Scalable Tree Boosting System*. KDD. <https://arxiv.org/abs/1603.02754>
- Ke, G. et al. (2017). *LightGBM: A Highly Efficient Gradient Boosting Decision Tree*. NeurIPS.
- Prokhorenkova, L. et al. (2018). *CatBoost: unbiased boosting with categorical features*. NeurIPS. <https://arxiv.org/abs/1706.09516>
- Géron, A. *Hands-On Machine Learning*, **cap. 7** (Ensemble Learning — mención a XGBoost).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-089-xgboost-lightgbm-catboost-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-089-xgboost-lightgbm-catboost-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 090 — Stacking (stacked generalization)](../090-stacking/README.md)
