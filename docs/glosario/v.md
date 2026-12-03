# Glosario — V

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-vdecramer"></a>

## V de Cramér

Fuerza de la asociación, de 0 a 1.

Mide la fuerza de la asociación entre dos variables categóricas, de cero a uno. Se obtiene a partir del chi-cuadrado, corrigiendo por el tamaño de muestra y las dimensiones de la tabla. Complementa al p-value: con muchos datos, una asociación mínima puede ser significativa. Usala para comparar intensidades, y mirá después las celdas para entender el patrón. Informala siempre junto al test.

**Cuidado:** No tiene signo ni dirección, y su interpretación depende del tamaño de la tabla y del dominio.

**Clases:** [Clase 178 — Test chi-cuadrado de independencia y bondad de ajuste](../../classes/parte-3-estadistica-inferencial/178-test-chi-cuadrado-de-independencia-y-bondad-de-ajuste/README.md)

**Términos asociados:** [χ²](simbolos.md#t-χ²) · [Tabla de contingencia](t.md#t-tabladecontingencia) · [Tamaño del efecto](t.md#t-tamanodelefecto)

**Contenidos asociados:** Tablas de contingencia; Estadístico χ² = Σ (O - E)² / E; Grados de libertad `(r-1)·(c-1)`; Supuesto de E ≥ 5 (Cochran); Fisher exact para 2×2 con n chico; Cramér's V; Bondad de ajuste vs independencia

**Fuentes de la clase 178:**

- ISLP, **cap. 4** — *Classification*, parte sobre datos categóricos.
- Bruce & Bruce, **cap. 3** — sección *Chi-Square Test*.
- Cochran, W.G. (1954), *Some Methods for Strengthening the Common χ² Tests*, Biometrics.
- [`scipy.stats.chi2_contingency`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi2_contingency.html) y [`fisher_exact`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisher_exact.html).
- [pingouin.chi2_independence](https://pingouin-stats.org/generated/pingouin.chi2_independence.html) — reporta Cramér's V automáticamente.

<a id="t-vs"></a>

## `V(s)`

Cuánto vale estar en un estado: retorno esperado desde ahí.

Es la función de valor de estado: el retorno esperado si arrancás en s y seguís una determinada policy. Resume en un número las consecuencias futuras de estar ahí. La ecuación de Bellman la define a partir de la recompensa inmediata y el valor de los estados siguientes, lo que permite calcularla iterando. Usala para evaluar policies, como baseline o como lo que estima el critic.

**Cuidado:** El valor siempre depende de una policy y del descuento; el valor óptimo es un caso particular.

**Clases:** [Clase 163 — Markov Decision Processes](../../classes/parte-2-deep-learning/163-markov-decision-processes/README.md)

**Términos asociados:** [`Q(s,a)`](q.md#t-qsa) · [MDP](m.md#t-mdp) · [Critic](c.md#t-critic) · [Advantage (`A`)](a.md#t-advantagea)

**Fuentes de la clase 163:**

- Géron, **cap. 18** — *Markov Decision Processes*.
- Sutton & Barto, cap. 3-4.
- Bellman (1957), *Dynamic Programming*.

<a id="t-vae"></a>

## VAE

Comprime la imagen a un latente y la reconstruye.

En Stable Diffusion, el VAE comprime la imagen a un latente mucho más chico y después lo reconstruye. La difusión ocurre en ese espacio, lo que reduce mucho memoria y cómputo frente a trabajar sobre píxeles. Al generar a partir de texto, solo se usa el decoder al final; al editar una imagen, primero interviene el encoder. En general, un VAE es un autoencoder probabilístico que permite generar muestreando su latente.

**Cuidado:** La compresión pierde detalle fino, como texto pequeño; además el decoder puede agotar la memoria en resoluciones altas.

**Clases:** [Clase 160 — Stable Diffusion XL + ControlNet en profundidad](../../classes/parte-2-deep-learning/160-stable-diffusion-xl-controlnet/README.md)

**Términos asociados:** [U-Net](u.md#t-unet) · [Text encoder](t.md#t-textencoder) · [Latente `z`](l.md#t-latentez) · [ELBO](e.md#t-elbo)

**Fuentes de la clase 160:**

- Podell et al. (2023), *SDXL*.
- Zhang et al. (2023), *ControlNet*, ICCV.
- [diffusers docs](https://huggingface.co/docs/diffusers).
- [Flux (Black Forest Labs)](https://blackforestlabs.ai/).
- [CivitAI](https://civitai.com/) — comunidad LoRA/checkpoints.

<a id="t-validacion"></a>

## Validación

Datos que no se usan para ajustar y sirven para comparar opciones.

Es el conjunto de datos, o el procedimiento, que usás para comparar modelos e hiperparámetros sin tocar la prueba final. El modelo no ajusta sus parámetros con ellos, pero vos sí tomás decisiones según el resultado. Puede ser una partición fija o varios folds. Debe imitar la situación real, respetando tiempo o grupos cuando corresponda. En redes también sirve para decidir cuándo detener el entrenamiento.

**Ejemplo:** Elegir la profundidad de un árbol según el error en validación.

**Cuidado:** Tras muchas comparaciones su puntaje queda optimista; la estimación final es la de test.

**Clases:** [Clase 051 — Desafíos del ML: overfitting, underfitting, datos insuficientes](../../classes/parte-1-machine-learning-clasico/051-desafios-del-ml-overfitting-underfitting-datos-insuficientes/README.md) · [Clase 052 — Testing, validación, hyperparameter tuning, no free lunch theorem](../../classes/parte-1-machine-learning-clasico/052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem/README.md) · [Clase 071 — Regresión polinomial](../../classes/parte-1-machine-learning-clasico/071-regresion-polinomial/README.md) · [Clase 074 — Early stopping](../../classes/parte-1-machine-learning-clasico/074-early-stopping/README.md) · [Clase 101 — Regresión y clasificación con MLP](../../classes/parte-2-deep-learning/101-regresion-y-clasificacion-con-mlp/README.md)

**Términos asociados:** [Test](t.md#t-test) · [Hold-out](h.md#t-holdout) · [Cross-validation (CV)](c.md#t-crossvalidationcv) · [Train / validation / test split](t.md#t-trainvalidationtestsplit)

**Contenidos asociados:** Datos insuficientes; Datos no representativos (sampling bias); Datos de mala calidad (outliers, NaN, ruido); Features irrelevantes / feature engineering; Overfitting; Underfitting; Regularización (L1/L2, early stopping, dropout)

**Fuentes de la clase 051:**

- Géron, **cap. 1** § "Main challenges of machine learning" y § "Testing and validating".
- [sklearn — Validation curves](https://scikit-learn.org/1.8/modules/learning_curve.html)
- [sklearn — Underfitting vs. overfitting](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_underfitting_overfitting.html)
- Banko & Brill (2001), *Scaling to very very large corpora for natural language disambiguation*.
- Halevy, Norvig & Pereira (2009), *The Unreasonable Effectiveness of Data*.

<a id="t-validacioncruzadacv"></a>

## Validación cruzada (CV)

Evaluar varias veces dentro del entrenamiento (clase 052).

La validación cruzada estima cómo va a rendir un modelo sin depender de una única partición afortunada o desafortunada. Divide el entrenamiento en varios pliegues, ajusta con todos menos uno, evalúa en el que quedó afuera y rota hasta usar cada pliegue. El promedio sirve para comparar modelos o hiperparámetros, y la dispersión muestra cuánto varía el resultado. Usala sobre todo con datos limitados, y reservá un test aparte para la evaluación final.

**Cuidado:** Con series temporales o filas agrupadas necesitás particiones que respeten el orden o los grupos, o vas a filtrar información.

**Clases:** [Clase 081 — Regularización de árboles](../../classes/parte-1-machine-learning-clasico/081-regularizacion-de-arboles/README.md)

**Términos asociados:** [Cross-validation (CV)](c.md#t-crossvalidationcv) · [`StratifiedKFold`](s.md#t-stratifiedkfold) · [Fold](f.md#t-fold) · [Leakage](l.md#t-leakage)

**Contenidos asociados:** Árboles sin regularizar = overfitting garantizado; `max_depth` y `max_leaf_nodes`; `min_samples_split` / `min_samples_leaf`; `max_features`; `ccp_alpha` (cost-complexity pruning); Pre-pruning vs post-pruning

**Fuentes de la clase 081:**

- Géron, **cap. 6** § "Regularization Hyperparameters".
- [scikit-learn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [scikit-learn — Post pruning decision trees with cost complexity pruning](https://scikit-learn.org/1.8/auto_examples/tree/plot_cost_complexity_pruning.html)
- Breiman, Friedman, Olshen & Stone (1984), *Classification and Regression Trees* — el paper original de CART y cost-complexity pruning.

<a id="t-validate"></a>

## `validate`

Parámetro de `merge` que valida la cardinalidad esperada: `'one_to_one'`, `'one_to_many'`, `'many_to_one'`, `'many_to_many'`. Si los datos no la cumplen, lanza error → evita duplicados ocultos. Excepción: `'many_to_many'` se acepta pero no comprueba nada.

Hace explícita tu expectativa sobre cómo se repiten las claves antes de unir. Si declarás muchos a uno y la tabla derecha tiene duplicados, merge falla en lugar de devolver filas multiplicadas. Es un control barato y valioso en pipelines, donde los datos de entrada cambian con el tiempo. Elegí el valor según el significado de las tablas, no según lo que haga pasar la ejecución.

**Ejemplo:** Al unir ventas con un catálogo de productos, exigís muchos a uno para asegurar un solo registro por producto.

**Cuidado:** La opción many_to_many no impone ninguna restricción, y validate tampoco comprueba que todas las claves encuentren pareja.

**Clases:** [Clase 027 — Pandas: concat, merge, join](../../classes/parte-0-prerrequisitos/027-pandas-concat-merge-join/README.md)

**Términos asociados:** [Cardinalidad](c.md#t-cardinalidad) · [`merge` (SQL-style join)](m.md#t-mergesqlstylejoin) · [`indicator=True`](i.md#t-indicatortrue)

**Contenidos asociados:** `concat` axis=0 (filas) vs axis=1 (columnas); `merge` how='inner'/'left'/'right'/'outer'; `on` vs `left_on`/`right_on`; `validate` para evitar duplicación; `indicator=True` para auditar; `df.join` por index

**Fuentes de la clase 027:**

- VanderPlas, **cap. 3** §§ 3.7-3.8.
- [pandas Merge user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/merging.html)

<a id="t-validationcurve"></a>

## Validation curve

Gráfico de score (train y validation) en función de un **hiperparámetro** (`max_depth`, `n_estimators`, etc.). Te muestra a ojo el rango interesante antes de tirar un grid search.

Muestra el efecto de un solo hiperparámetro sobre los resultados de entrenamiento y validación. Permite ver desde dónde el modelo subajusta, dónde empieza a sobreajustar y qué rango vale la pena explorar. Se calcula con `validation_curve`, manteniendo fijo lo demás. Usala para entender el comportamiento antes de una búsqueda más amplia. Como los hiperparámetros interactúan, el mejor valor aislado puede cambiar al ajustar otros.

**Ejemplo:** `validation_curve(modelo, X, y, param_name="max_depth", param_range=[2, 4, 8], cv=5)`

**Cuidado:** No la calcules sobre el test.

**Clases:** [Clase 056 — Selección y entrenamiento de modelo](../../classes/parte-1-machine-learning-clasico/056-seleccion-y-entrenamiento-de-modelo/README.md)

**Términos asociados:** [Learning curve](l.md#t-learningcurve) · [Hiperparámetro](h.md#t-hiperparametro) · [`GridSearchCV(estimator, param_grid, cv, scoring, n_jobs)`](g.md#t-gridsearchcvestimatorparamgridcvscoringnjobs) · [Capacidad](c.md#t-capacidad)

**Contenidos asociados:** Entrenar baseline `LinearRegression` y medir RMSE en train; `DecisionTreeRegressor` con RMSE = 0 en train; `cross_val_score(..., cv=10, scoring='neg_root_mean_squared_error')`; `RandomForestRegressor` y comparación con los anteriores; `learning_curve` — train vs validation score vs tamaño de muestra; `validation_curve` — score vs un hiperparámetro; Decidir cuándo pasar a HPO vs cuándo seguir feature-engineering

**Fuentes de la clase 056:**

- Géron, **cap. 2** § *Select and Train a Model* + § *Better Evaluation Using Cross-Validation*.
- [sklearn `cross_val_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_score.html)
- [sklearn `learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html)
- [sklearn Scoring parameter](https://scikit-learn.org/1.8/modules/model_evaluation.html#scoring-parameter)
- [Model Cards for Model Reporting (Mitchell et al., 2019)](https://arxiv.org/abs/1810.03993)

<a id="t-valordeshapley"></a>

## Valor de Shapley (`φ`)

La parte de la diferencia contra la base que se le asigna a una columna.

El valor de Shapley reparte de manera justa, entre las columnas, la diferencia entre una predicción y la predicción base. La idea viene de la teoría de juegos: se mide cuánto aporta una columna al sumarse a distintos subconjuntos de las demás y se promedian esos aportes con ponderaciones específicas. Un valor positivo empuja la salida hacia arriba y uno negativo hacia abajo. Usalo para explicar casos concretos; TreeExplainer lo calcula eficientemente en modelos de árboles.

**Cuidado:** Explica el comportamiento del modelo, no las causas del fenómeno real.

**Clases:** [Clase 087 — SHAP en profundidad: TreeExplainer, KernelExplainer, DeepExplainer](../../classes/parte-1-machine-learning-clasico/087-shap-en-profundidad-treeexplainer-deepexplainer/README.md) · [Clase 205 — Interpretabilidad: SHAP, LIME, PDP, ICE](../../classes/parte-4-mlops/205-interpretabilidad-shap-lime-pdp-ice/README.md)

**Términos asociados:** [Predicción base](p.md#t-prediccionbase) · [Coalición](c.md#t-coalicion) · [Explicación local](e.md#t-explicacionlocal) · [Log-odds](l.md#t-logodds)

**Fuentes de la clase 087:**

- Lundberg & Lee (2017), *A Unified Approach to Interpreting Model Predictions*, NeurIPS.
- Lundberg et al. (2020), *From local explanations to global understanding with explainable AI for trees*, Nature Machine Intelligence.
- [SHAP docs](https://shap.readthedocs.io/).
- Molnar, C. *Interpretable Machine Learning* — cap. SHAP.

<a id="t-valuev"></a>

## Value (`V`)

Información que cada elemento entrega si resulta elegido.

Es el contenido que se transfiere en la atención. Una vez calculados los pesos al comparar la query con las keys, la salida es la suma ponderada de los values: cada elemento aporta en proporción a cuánto se lo atendió. Separar value de key permite que lo que sirve para encontrar un elemento sea distinto de la información que entrega. También es una proyección aprendida.

**Cuidado:** Un peso de atención alto no es por sí solo una explicación confiable de la decisión del modelo.

**Clases:** [Clase 142 — Mecanismos de atención](../../classes/parte-2-deep-learning/142-mecanismos-de-atencion/README.md)

**Términos asociados:** [Query (`Q`)](q.md#t-queryq) · [Key (`K`)](k.md#t-keyk) · [KV cache](k.md#t-kvcache) · [SDPA](s.md#t-sdpa)

**Fuentes de la clase 142:**

- Géron, **cap. 16** — *Attention Mechanisms*.
- Bahdanau, Cho & Bengio (2015), *Neural Machine Translation by Jointly Learning to Align and Translate*, ICLR.
- Luong, Pham & Manning (2015), *Effective Approaches to Attention-based Neural Machine Translation*, EMNLP.
- Vaswani et al. (2017), *Attention Is All You Need*, NeurIPS — paper del Transformer.

<a id="t-variable"></a>

## Variable

Un nombre que apunta a un objeto.

Sirve para guardar un resultado y referirte a él después con un nombre claro. En Python, asignar no copia el valor dentro de una caja: hace que el nombre apunte a un objeto. Por eso el mismo nombre puede reasignarse a otra cosa, incluso de otro tipo, aunque mezclarlo confunde. Elegí nombres que digan qué representan. Si dos nombres apuntan a una lista, modificarla desde uno afecta al otro.

**Ejemplo:** `total = precio * cantidad` crea el nombre `total` para el resultado.

**Cuidado:** Creer que `b = a` duplica una lista.

**Clases:** [Clase 006 — Python: tipos, estructuras, control de flujo](../../classes/parte-0-prerrequisitos/006-python-tipos-estructuras-control-de-flujo/README.md) · [Clase 032 — Pandas: eval y query](../../classes/parte-0-prerrequisitos/032-pandas-eval-y-query/README.md) · [Clase 118 — TensorFlow: tensores, variables, operaciones](../../classes/parte-2-deep-learning/118-tensorflow-tensores-variables-operaciones/README.md)

**Términos asociados:** [Objeto](o.md#t-objeto) · [Mutable](m.md#t-mutable) · [Tipo](t.md#t-tipo)

**Contenidos asociados:** Mutables vs inmutables; list, tuple, set, dict — cuándo cada uno; Iteración: for, enumerate, zip; Unpacking y starred expressions; Truthiness y operadores `and`/`or`; Default mutables: el clásico

**Fuentes de la clase 006:**

- [Python Tutorial — Data Structures](https://docs.python.org/3.12/tutorial/datastructures.html)
- Ramalho, *Fluent Python* 2e — cap. 1 *The Python Data Model*.
- [Python Tutorial — Control flow](https://docs.python.org/3.12/tutorial/controlflow.html)

<a id="t-variablealeatoria"></a>

## Variable aleatoria

Un número cuyo valor depende del azar, como los llamados de la próxima hora.

Es una cantidad numérica cuyo valor depende del azar, como las llamadas que van a llegar en la próxima hora. Permite razonar sobre incertidumbre: en vez de predecir un único valor, describís cuáles son posibles y con qué probabilidad. Puede ser discreta, como un conteo, o continua, como un tiempo de espera. Elegí su distribución según el mecanismo que genera el dato.

**Cuidado:** La variable describe lo que puede pasar antes de observar; el número que ya mediste es una realización.

**Clases:** [Clase 175 — Distribuciones: normal, binomial, Poisson, exponencial](../../classes/parte-3-estadistica-inferencial/175-distribuciones-normal-binomial-poisson-exponencial/README.md)

**Términos asociados:** [PMF / PDF](p.md#t-pmfpdf) · [CDF](c.md#t-cdf) · [Media muestral](m.md#t-mediamuestral)

**Contenidos asociados:** Distribución normal `N(μ, σ²)`; Distribución binomial `Bin(n, p)`; Distribución de Poisson `Poi(λ)`; Distribución exponencial `Exp(λ)`; Teorema Central del Límite (TCL); Verificación empírica: Q-Q plot + KS test

**Fuentes de la clase 175:**

- ISLP (James et al.), **cap. 2** — *Statistical Learning*, sección sobre distribuciones.
- Bruce, P. & Bruce, A. *Practical Statistics for Data Scientists* (2ª ed., O'Reilly), **cap. 2** *Data and Sampling Distributions*.
- [scipy.stats reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html) — objetos `norm`, `binom`, `poisson`, `expon`.
- [`numpy.random.Generator`](https://numpy.org/doc/2.4/reference/random/generator.html) — API moderna recomendada desde NumPy 1.17.
- 3Blue1Brown — *Why π appears in the normal distribution* (intuición visual del TCL).

<a id="t-variablecategorica"></a>

## Variable categórica

Nombre de un grupo: especie, país, producto.

Indica a qué grupo pertenece cada observación. Puede ser nominal, sin orden, u ordinal, con un orden natural. Se resume con conteos y proporciones y se grafica con barras; para comparar una medida numérica entre grupos sirven las cajas. Muchos modelos necesitan convertirla a números mediante codificaciones como one-hot, y pandas ofrece el tipo categórico para almacenarla. Revisá categorías raras o mal escritas antes de modelar.

**Ejemplo:** La especie de una planta o el medio de pago de una compra.

**Cuidado:** Codificar categorías sin orden como 1, 2 y 3 puede hacer que un modelo crea que hay una jerarquía.

**Clases:** [Clase 036 — Matplotlib: line, scatter, bar, histogram, boxplot](../../classes/parte-0-prerrequisitos/036-matplotlib-line-scatter-bar-histogram-boxplot/README.md)

**Términos asociados:** [`Categorical`](c.md#t-categorical) · [One-hot](o.md#t-onehot) · [Variable continua](v.md#t-variablecontinua) · [Bar / barh](b.md#t-barbarh)

**Contenidos asociados:** Line: tendencias y series temporales; Scatter: relación entre dos variables; Bar y barh: categóricas; Histogram: distribución de una continua; Boxplot: distribución resumida + outliers; Errorbar y fill_between

**Fuentes de la clase 036:**

- VanderPlas, **cap. 4** §§ 4.2-4.5.
- [matplotlib gallery](https://matplotlib.org/3.10.8/gallery/index.html)

<a id="t-variablecontinua"></a>

## Variable continua

Número medido que puede tomar muchos valores: peso, tiempo, precio.

Es una magnitud numérica que, en principio, puede tomar cualquier valor dentro de un rango, limitada por la precisión de la medición. Permite calcular diferencias y promedios con sentido. Se explora con histogramas, densidades o boxplots, y su relación con otra se ve con dispersión. Algunos modelos requieren escalarla o transformarla si es muy asimétrica. Su tipo habitual en pandas es float.

**Ejemplo:** El peso de un paquete o el tiempo que tarda una consulta.

**Cuidado:** Un número no siempre es continuo: un código postal es una categoría.

**Clases:** [Clase 036 — Matplotlib: line, scatter, bar, histogram, boxplot](../../classes/parte-0-prerrequisitos/036-matplotlib-line-scatter-bar-histogram-boxplot/README.md)

**Términos asociados:** [Variable categórica](v.md#t-variablecategorica) · [Histogram](h.md#t-histogram) · [Scatter](s.md#t-scatter) · [Feature scaling](f.md#t-featurescaling)

**Contenidos asociados:** Line: tendencias y series temporales; Scatter: relación entre dos variables; Bar y barh: categóricas; Histogram: distribución de una continua; Boxplot: distribución resumida + outliers; Errorbar y fill_between

**Fuentes de la clase 036:**

- VanderPlas, **cap. 4** §§ 4.2-4.5.
- [matplotlib gallery](https://matplotlib.org/3.10.8/gallery/index.html)

<a id="t-variableslocalesvar"></a>

## Variables locales (`@var`)

Dentro de query/eval, prefijo `@` referencia variables del scope Python: `df.query('x > @threshold')`.

Dentro de query y eval los nombres se interpretan como columnas. La arroba indica que querés usar una variable de Python del entorno, como un umbral o una lista de valores permitidos. Así evitás armar la cadena con formateo, que es frágil con comillas y fechas. Facilita reutilizar el mismo filtro con distintos parámetros. El prefijo vale solo dentro de esas cadenas.

**Ejemplo:** Filtrar las filas cuyo valor supera una variable llamada umbral anteponiéndole arroba.

**Cuidado:** Si olvidás la arroba, pandas busca una columna con ese nombre y puede fallar o usar la equivocada.

**Clases:** [Clase 032 — Pandas: eval y query](../../classes/parte-0-prerrequisitos/032-pandas-eval-y-query/README.md)

**Términos asociados:** [`df.query()`](d.md#t-dfquery) · [`df.eval()`](d.md#t-dfeval) · [`query`](q.md#t-query)

**Contenidos asociados:** `df.query` — sintaxis tipo SQL; `df.eval` — expresiones aritméticas; Variables locales con `@`; `numexpr` para speedup; Trade-off: legibilidad vs introspección IDE

**Fuentes de la clase 032:**

- VanderPlas, **cap. 3** § 3.13.
- [pandas eval/query docs](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/enhancingperf.html)
- [`numexpr` project](https://numexpr.readthedocs.io/)

<a id="t-variantesnan"></a>

## Variantes `nan*`

Versiones que **ignoran NaN** en vez de propagarlo: `nansum`, `nanmean`, `nanstd`, `nanmin`, `nanmax`, `nanmedian`, `nanpercentile`, `nanargmax`. Útiles cuando los datos tienen missing.

Permiten resumir datos incompletos sin que una sola ausencia anule el resultado. Funciones como `nansum` o `nanmean` omiten los `nan` según la operación. Son útiles para exploración cuando entendés por qué faltan datos. Informá también cuántos valores válidos se usaron, porque dos promedios pueden basarse en cantidades muy distintas. Una suma de puros `nan` con `nansum` da cero, lo que puede engañar.

**Ejemplo:** `np.nanmean([2.0, np.nan, 4.0])` promedia los dos valores presentes.

**Cuidado:** Usarlas por reflejo y ocultar un problema en la carga de datos.

**Clases:** [Clase 016 — NumPy: agregaciones](../../classes/parte-0-prerrequisitos/016-numpy-agregaciones/README.md)

**Términos asociados:** [Propagación de NaN](p.md#t-propagaciondenan) · [`inf` / `nan`](i.md#t-infnan) · [Agregación / reducción](a.md#t-agregacionreduccion)

**Contenidos asociados:** Reducciones básicas; Eje: el bug más común; Variantes NaN-aware; Acumulativas; argmin/argmax; `all` y `any`

**Fuentes de la clase 016:**

- VanderPlas, **cap. 2** § 2.4.
- [NumPy statistics functions](https://numpy.org/doc/2.4/reference/routines.statistics.html)

<a id="t-varianza"></a>

## Varianza

Cuánto cambia la predicción si entrenás con otra muestra.

En el diagnóstico de modelos, mide cuánto dependen las predicciones de la muestra particular con que entrenaste. Una varianza alta significa que pequeños cambios en los datos producen modelos muy distintos, típico del sobreajuste: entrenamiento muy bueno y validación peor. Podés reducirla con más datos, regularización, modelos más simples o promediando muchos, como hace bagging. En estadística descriptiva la palabra indica, en cambio, la dispersión de una variable.

**Clases:** [Clase 072 — Curvas de aprendizaje y bias-variance tradeoff](../../classes/parte-1-machine-learning-clasico/072-curvas-de-aprendizaje-bias-variance/README.md) · [Clase 084 — Bagging y pasting](../../classes/parte-1-machine-learning-clasico/084-bagging-y-pasting/README.md) · [Clase 092 — PCA: proyección, varianza explicada, incremental, randomized, kernel](../../classes/parte-1-machine-learning-clasico/092-pca-proyeccion-varianza-explicada-incremental-randomized-kernel/README.md) · [Clase 108 — Inicialización (Glorot, He)](../../classes/parte-2-deep-learning/108-inicializacion-glorot-he/README.md)

**Términos asociados:** [Sesgo](s.md#t-sesgo) · [Overfitting](o.md#t-overfitting) · [Bagging](b.md#t-bagging) · [Bias-variance tradeoff](b.md#t-biasvariancetradeoff)

**Fuentes de la clase 072:**

- Géron, A. *Hands-On Machine Learning*, 3ª ed., **cap. 4 — "Learning Curves"** y **cap. 7 — "Bias/Variance Tradeoff"**.
- scikit-learn user guide: [Validation curves: plotting scores to evaluate models](https://scikit-learn.org/1.8/modules/learning_curve.html).
- API: [`sklearn.model_selection.learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html).

<a id="t-varianzaexplicada"></a>

## Varianza explicada

Fracción de la dispersión total que conserva un componente.

Indica qué fracción de la dispersión total de los datos conserva cada componente principal. Al acumularla ves cuánto retenés con los primeros k componentes, y podés decidir cuántos usar. En scikit-learn está en explained_variance_ratio_, y también podés pedir a PCA una fracción objetivo con n_components. Graficá la acumulada para encontrar dónde agregar dimensiones deja de aportar mucho, y validá esa elección con la tarea final.

**Ejemplo:** Si los dos primeros componentes explican 0,60 y 0,25, juntos conservan 0,85 de la varianza.

**Cuidado:** Una fracción alta puede dejar afuera una señal pequeña pero decisiva para clasificar.

**Clases:** [Clase 092 — PCA: proyección, varianza explicada, incremental, randomized, kernel](../../classes/parte-1-machine-learning-clasico/092-pca-proyeccion-varianza-explicada-incremental-randomized-kernel/README.md)

**Términos asociados:** [Componente principal](c.md#t-componenteprincipal) · [Reconstrucción](r.md#t-reconstruccion) · [Proyectar](p.md#t-proyectar) · [Dimensión intrínseca](d.md#t-dimensionintrinseca)

**Fuentes de la clase 092:**

- Géron, A. *Hands-On Machine Learning*, 3ª ed., **cap. 8 — Dimensionality Reduction**, secciones "PCA", "Randomized PCA", "Incremental PCA", "Kernel PCA".
- scikit-learn user guide: <https://scikit-learn.org/1.8/modules/decomposition.html#pca>
- Halko, Martinsson & Tropp (2011), *Finding structure with randomness* — paper original de Randomized SVD.
- Schölkopf, Smola & Müller (1998), *Nonlinear component analysis as a kernel eigenvalue problem*.

<a id="t-variedadmanifold"></a>

## Variedad (*manifold*)

Superficie de pocas dimensiones doblada dentro de un espacio más grande.

Una variedad es una superficie de pocas dimensiones que puede estar doblada dentro de un espacio de muchas más. De cerca se comporta como un plano o una línea, aunque en conjunto sea curva. El aprendizaje de variedades intenta desplegarla para describir los datos con pocas coordenadas. Métodos como LLE o Isomap son útiles cuando la proyección lineal de PCA mezcla zonas que sobre la superficie están lejos.

**Ejemplo:** Una hoja de papel enrollada ocupa tres dimensiones, pero sobre ella bastan dos coordenadas para ubicar un punto.

**Cuidado:** Con ruido alto o muestreo escaso, estos métodos pueden unir partes que no están conectadas.

**Clases:** [Clase 093 — LLE (Locally Linear Embedding)](../../classes/parte-1-machine-learning-clasico/093-lle/README.md)

**Términos asociados:** [Manifold hypothesis](m.md#t-manifoldhypothesis) · [Embedding](e.md#t-embedding) · [Distancia geodésica](d.md#t-distanciageodesica) · [Dimensión intrínseca](d.md#t-dimensionintrinseca)

**Fuentes de la clase 093:**

- Géron, A. *Hands-On Machine Learning*, 3ra ed., **cap. 8 — Dimensionality Reduction**, sección "LLE".
- Roweis, S. & Saul, L. (2000). *Nonlinear Dimensionality Reduction by Locally Linear Embedding*. **Science**, 290(5500).
- scikit-learn docs: [`LocallyLinearEmbedding`](https://scikit-learn.org/1.8/modules/generated/sklearn.manifold.LocallyLinearEmbedding.html) y [manifold learning comparison](https://scikit-learn.org/1.8/modules/manifold.html).
- Zhang, Z. & Wang, J. (2007). *MLLE: Modified Locally Linear Embedding Using Multiple Weights*.

<a id="t-vecinomascercano"></a>

## Vecino más cercano

La fila a menor distancia.

El vecino más cercano de una fila es la que está a menor distancia según la métrica elegida. Permite predecir o agrupar por analogía: casos parecidos probablemente tengan respuestas parecidas. En kNN se miran varios vecinos y se vota o promedia, lo que reduce el efecto del ruido. Usalo cuando exista una noción de similitud significativa, prepará las escalas y evaluá distintos valores de k.

**Cuidado:** En alta dimensión, el más cercano puede estar casi tan lejos como cualquier otro.

**Clases:** [Clase 091 — La maldición de la dimensionalidad](../../classes/parte-1-machine-learning-clasico/091-maldicion-de-la-dimensionalidad/README.md)

**Términos asociados:** [Vecinos](v.md#t-vecinos) · [Distancia euclidiana](d.md#t-distanciaeuclidiana) · [Contraste](c.md#t-contraste) · [Hubness](h.md#t-hubness)

**Contenidos asociados:** Intuición geométrica: hipercubo y volumen del borde; Sparsity exponencial; Concentración de la medida; Distancia euclidiana pierde sentido; Hubness; Manifold hypothesis; Implicaciones prácticas para ML

**Fuentes de la clase 091:**

- Géron, **cap. 8** § *The Curse of Dimensionality* y § *Main Approaches for Dimensionality Reduction*.
- Bellman, R. (1961). *Adaptive Control Processes: A Guided Tour* — origen del término.
- Beyer, K. et al. (1999). *When Is "Nearest Neighbor" Meaningful?* — paper clásico sobre concentración de distancias.
- Radovanović, M. (2010). *Hubs in space: Popular nearest neighbors in high-dimensional data* — fenómeno de hubness.
- [scikit-learn — Manifold learning](https://scikit-learn.org/1.8/modules/manifold.html)

<a id="t-vecinos"></a>

## Vecinos

Los `k` puntos más cercanos a un punto (`n_neighbors`).

Son los k puntos más cercanos a un punto dado, y definen su entorno local. Métodos como LLE, Isomap o LOF construyen su análisis a partir de ellos, y se controlan con n_neighbors. Pocos vecinos captan detalles finos pero son sensibles al ruido y pueden fragmentar la estructura; muchos suavizan y pueden mezclar regiones distintas. Probá varios valores y comprobá si el resultado se mantiene estable.

**Cuidado:** Estandarizá las columnas antes cuando tengan unidades distintas, porque la escala determina quién resulta vecino.

**Clases:** [Clase 093 — LLE (Locally Linear Embedding)](../../classes/parte-1-machine-learning-clasico/093-lle/README.md) · [Clase 216 — Filtrado colaborativo: user-based e item-based](../../classes/parte-6-sistemas-de-recomendacion/216-filtrado-colaborativo-user-based-e-item-based/README.md)

**Términos asociados:** [Vecino más cercano](v.md#t-vecinomascercano) · [Perplexity](p.md#t-perplexity) · [Peso de reconstrucción](p.md#t-pesodereconstruccion) · [Local Outlier Factor (LOF)](l.md#t-localoutlierfactorlof)

**Fuentes de la clase 093:**

- Géron, A. *Hands-On Machine Learning*, 3ra ed., **cap. 8 — Dimensionality Reduction**, sección "LLE".
- Roweis, S. & Saul, L. (2000). *Nonlinear Dimensionality Reduction by Locally Linear Embedding*. **Science**, 290(5500).
- scikit-learn docs: [`LocallyLinearEmbedding`](https://scikit-learn.org/1.8/modules/generated/sklearn.manifold.LocallyLinearEmbedding.html) y [manifold learning comparison](https://scikit-learn.org/1.8/modules/manifold.html).
- Zhang, Z. & Wang, J. (2007). *MLLE: Modified Locally Linear Embedding Using Multiple Weights*.

<a id="t-vector"></a>

## Vector

Una lista ordenada de números.

Resuelve el problema de tratar varios números relacionados como un solo objeto: las características de un cliente, las coordenadas de un punto o los factores de un usuario. En NumPy es un array de una dimensión y el orden importa, porque cada posición tiene un significado fijo. Con vectores podés sumar, escalar, medir longitudes y comparar direcciones sin escribir bucles. Usalo cada vez que una observación se describa con varias magnitudes que quieras operar juntas.

**Ejemplo:** Una casa descrita por superficie, cantidad de habitaciones y antigüedad es un vector de tres posiciones.

**Cuidado:** Un array de forma (n,) no es lo mismo que una matriz de forma (n, 1): se comportan distinto al transponer y al hacer broadcasting.

**Clases:** [Clase 020 — NumPy: álgebra lineal con numpy.linalg](../../classes/parte-0-prerrequisitos/020-numpy-algebra-lineal-con-numpy-linalg/README.md)

**Términos asociados:** [Matriz](m.md#t-matriz) · [Producto punto](p.md#t-productopunto) · [Norma](n.md#t-norma) · [`ndarray`](n.md#t-ndarray)

**Contenidos asociados:** `@` operador (PEP 465): multiplicación matricial; Producto punto vs producto matricial; Resolver sistemas: `solve` vs `inv`; Norma, det, rank, trace; SVD — la factorización universal; Eigen

**Fuentes de la clase 020:**

- VanderPlas cap. 2 (overview NumPy).
- [`numpy.linalg` reference](https://numpy.org/doc/2.4/reference/routines.linalg.html)
- [PEP 465 — `@` operator](https://peps.python.org/pep-0465/)
- Trefethen & Bau, *Numerical Linear Algebra* (1997) — fondo matemático.

<a id="t-vectordesoporte"></a>

## Vector de soporte

Fila que queda sobre el borde del tubo o fuera de él, y define la solución.

En regresión con SVM, son las observaciones que quedan en el borde del tubo de tolerancia o fuera de él. Ellas determinan la función ajustada; las que están estrictamente dentro no intervienen. Mirar cuántas hay ayuda a entender el efecto de épsilon: al ensanchar el tubo suelen disminuir. Con kernel, un modelo con muchos requiere más memoria y tarda más en predecir.

**Clases:** [Clase 079 — SVM para regresión (SVR)](../../classes/parte-1-machine-learning-clasico/079-svm-para-regresion/README.md)

**Términos asociados:** [Tubo `ε`](t.md#t-tubo) · [Pérdida `ε`-insensible](p.md#t-perdidainsensible) · [Vector soporte](v.md#t-vectorsoporte)

**Fuentes de la clase 079:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow* (3ª ed.), O'Reilly, cap. 5 — "SVM Regression".
- Smola, A. & Schölkopf, B. *A Tutorial on Support Vector Regression* (2004).
- scikit-learn docs: [`sklearn.svm.SVR`](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.SVR.html) y [`sklearn.svm.LinearSVR`](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.LinearSVR.html).
- scikit-learn user guide: [Support Vector Machines — Regression](https://scikit-learn.org/1.8/modules/svm.html#regression).

<a id="t-vectorsoporte"></a>

## Vector soporte

Punto sobre el borde de la franja, dentro de ella o mal clasificado.

Son los puntos que realmente determinan la frontera de un SVM: los que tocan el margen, lo invaden o quedan mal clasificados. El resto podría moverse sin cruzarlo y la solución no cambiaría. Su cantidad ayuda a diagnosticar el modelo: si casi todas las muestras lo son, la separación es difícil o los hiperparámetros no son adecuados. Con kernel, además, predecir cuesta más cuantos más haya.

**Clases:** [Clase 077 — SVM lineal](../../classes/parte-1-machine-learning-clasico/077-svm-lineal/README.md) · [Clase 078 — SVM no lineal: kernel polinomial y RBF](../../classes/parte-1-machine-learning-clasico/078-svm-no-lineal-kernel-polinomial-rbf/README.md)

**Términos asociados:** [Margen](m.md#t-margen) · [Hinge loss](h.md#t-hingeloss) · [`C`](c.md#t-c) · [Vector de soporte](v.md#t-vectordesoporte)

**Fuentes de la clase 077:**

- Géron, A. *Hands-On Machine Learning*, 3ra ed., **cap. 5 — "Support Vector Machines"**, sección *"Linear SVM Classification"*.
- scikit-learn user guide: [1.4. Support Vector Machines](https://scikit-learn.org/1.8/modules/svm.html).
- API: [`sklearn.svm.LinearSVC`](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.LinearSVC.html).

<a id="t-vectorizacion"></a>

## Vectorización

Operar sobre arrays completos en vez de loops Python: `arr * 2` en vez de `[x*2 for x in arr]`. La operación corre en C compilado sobre memoria contigua, sin overhead del intérprete por elemento.

Sustituye bucles de Python por operaciones sobre arrays completos. El trabajo repetitivo pasa a rutinas compiladas, lo que suele ser mucho más rápido y deja un código parecido a la fórmula matemática. Usala siempre que la misma operación se aplique a muchos números. Puede crear arrays temporales grandes, así que vigilá la memoria. Si cada paso depende del anterior, quizá no sea directa.

**Ejemplo:** `total = (precios * cantidades).sum()` reemplaza un bucle acumulador.

**Cuidado:** Creer que cualquier forma de ocultar el bucle acelera; importa dónde se ejecuta.

**Clases:** [Clase 015 — NumPy: ufuncs y vectorización](../../classes/parte-0-prerrequisitos/015-numpy-ufuncs-y-vectorizacion/README.md)

**Términos asociados:** [Vectorizar](v.md#t-vectorizar) · [Ufunc (universal function)](u.md#t-ufuncuniversalfunction) · [Broadcasting](b.md#t-broadcasting) · [Profiling](p.md#t-profiling)

**Contenidos asociados:** ¿Qué es una ufunc?; Ufuncs unarias y binarias; Operadores → ufuncs; `out=` para in-place; Trampas: overflow, NaN, inf, división por cero; `np.where(cond, a, b)`

**Fuentes de la clase 015:**

- VanderPlas, **cap. 2** § 2.3 *Computation on NumPy Arrays*.
- [NumPy ufuncs reference](https://numpy.org/doc/2.4/reference/ufuncs.html)

<a id="t-vectorizado"></a>

## Vectorizado

Escribís la operación una vez y se aplica a todos los elementos, sin bucle a la vista.

Describe un código en el que indicás la operación sobre un conjunto completo y la librería se encarga de recorrerlo. Gana en claridad y, cuando por debajo hay código compilado, también en velocidad. Es el estilo natural de NumPy, pandas y Polars. Pensar vectorizado implica trabajar con columnas y máscaras en lugar de fila por fila. Es la idea contraria a escribir un for que visite cada elemento.

**Ejemplo:** Multiplicar toda una columna por un factor en una sola expresión.

**Cuidado:** Algunos métodos de texto de pandas se escriben vectorizados pero internamente siguen recorriendo en Python según el tipo de dato.

**Clases:** [Clase 030 — Pandas: operaciones vectorizadas sobre strings](../../classes/parte-0-prerrequisitos/030-pandas-operaciones-vectorizadas-sobre-strings/README.md)

**Términos asociados:** [Operación vectorizada](o.md#t-operacionvectorizada) · [Vectorización](v.md#t-vectorizacion) · [Broadcasting](b.md#t-broadcasting) · [Accessor `.str`](a.md#t-accessorstr)

**Contenidos asociados:** Accessor `.str`; Casos típicos: lower, strip, replace, contains; Regex con `.str.extract` y grupos nombrados; `.str.split(expand=True)` → DataFrame; `dtype='string'` (nullable) vs object; `Categorical` para baja cardinalidad

**Fuentes de la clase 030:**

- VanderPlas, **cap. 3** § 3.11.
- [pandas Text data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/text.html)
- [pandas Categorical](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/categorical.html)
- [Python `re` HOWTO](https://docs.python.org/3.12/howto/regex.html)

<a id="t-vectorizar"></a>

## Vectorizar

Expresar el cálculo sobre el array entero y no elemento por elemento.

Es un cambio de forma de pensar: en vez de decir qué hacer con cada elemento, describís la operación sobre el conjunto. El código queda más corto y NumPy hace el recorrido de forma eficiente. Empezá identificando bucles que solo calculan, y reemplazalos por operaciones, máscaras o agregaciones. Verificá el resultado contra la versión con bucle usando un ejemplo pequeño.

**Ejemplo:** En lugar de recorrer temperaturas, escribís `fahrenheit = celsius * 9 / 5 + 32`.

**Cuidado:** Confundirlo con `np.vectorize`, que es una comodidad y no una optimización.

**Clases:** [Clase 015 — NumPy: ufuncs y vectorización](../../classes/parte-0-prerrequisitos/015-numpy-ufuncs-y-vectorizacion/README.md) · [Clase 140 — Análisis de sentimiento](../../classes/parte-2-deep-learning/140-analisis-de-sentimiento/README.md)

**Términos asociados:** [Vectorización](v.md#t-vectorizacion) · [ufunc](u.md#t-ufunc) · [Boolean mask](b.md#t-booleanmask)

**Contenidos asociados:** ¿Qué es una ufunc?; Ufuncs unarias y binarias; Operadores → ufuncs; `out=` para in-place; Trampas: overflow, NaN, inf, división por cero; `np.where(cond, a, b)`

**Fuentes de la clase 015:**

- VanderPlas, **cap. 2** § 2.3 *Computation on NumPy Arrays*.
- [NumPy ufuncs reference](https://numpy.org/doc/2.4/reference/ufuncs.html)

<a id="t-ventana"></a>

## Ventana

El conjunto de filas que una función puede mirar desde la fila actual.

Es el grupo de filas que una función de ventana toma en cuenta al calcular el valor de la fila actual. La definís dentro de `OVER`: la partición decide qué grupo, el orden fija la secuencia y un marco opcional con `ROWS` o `RANGE` recorta cuántas filas vecinas entran. Así se construyen totales acumulados y promedios móviles. Pensar la ventana antes de escribir la función ayuda a evitar resultados que parecen correctos pero miran filas de más.

**Ejemplo:** `AVG(monto) OVER (ORDER BY fecha ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)`

**Cuidado:** Con `ORDER BY` y sin marco explícito, las filas empatadas pueden entrar juntas al acumulado.

**Clases:** [Clase 044 — SQL avanzado: CTEs, window functions, subqueries correlacionadas](../../classes/parte-0-prerrequisitos/044-sql-avanzado-ctes-window-functions-subqueries-correlacionadas/README.md)

**Términos asociados:** [Window function](w.md#t-windowfunction) · [`OVER`](o.md#t-over) · [`PARTITION BY` vs `GROUP BY`](p.md#t-partitionbyvsgroupby) · [`LAG` / `LEAD`](l.md#t-laglead)

**Contenidos asociados:** CTEs: `WITH name AS (...)`; Múltiples CTEs encadenadas; Recursive CTEs; Window functions: `OVER (PARTITION BY ... ORDER BY ...)`; `ROW_NUMBER`, `RANK`, `DENSE_RANK`; `LAG`, `LEAD`: comparar con fila anterior/siguiente; Subqueries correlacionadas

**Fuentes de la clase 044:**

- Tanimura, *SQL for Data Scientists*, caps. 4-5.
- [PostgreSQL window functions tutorial](https://www.postgresql.org/docs/current/tutorial-window.html)
- [Modern SQL — CTEs](https://modern-sql.com/feature/with)

<a id="t-ventanamovil"></a>

## Ventana móvil

Los últimos N datos, que se van corriendo de a uno.

Es el bloque de observaciones recientes sobre el que se calcula una medida, y que avanza un paso cada vez: entra un dato nuevo y sale el más antiguo. Sirve para seguir tendencias y detectar cambios sin depender de un valor aislado. El tamaño es una decisión: corto reacciona rápido y con ruido, largo es estable y retrasado. En pandas se define con rolling.

**Ejemplo:** El promedio de los últimos treinta días recalculado cada día.

**Cuidado:** No es lo mismo que resample, que usa bloques fijos sin solaparse.

**Clases:** [Clase 031 — Pandas: series de tiempo, resampling, rolling](../../classes/parte-0-prerrequisitos/031-pandas-series-de-tiempo-resampling-rolling/README.md)

**Términos asociados:** [Rolling window](r.md#t-rollingwindow) · [Resampling](r.md#t-resampling) · [Lag](l.md#t-lag) · [Walk-forward](w.md#t-walkforward)

**Contenidos asociados:** `pd.to_datetime` con errors='coerce'; DatetimeIndex y slicing por fecha; Resampling: 'D', 'W', 'ME', 'QE', 'YE', 'h'; Rolling windows; `shift` y `diff`; Timezones: localize → convert

**Fuentes de la clase 031:**

- VanderPlas, **cap. 3** § 3.12.
- [pandas Time Series user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/timeseries.html)

<a id="t-verificacionestatica"></a>

## Verificación estática

Revisar el código sin ejecutarlo.

Busca problemas analizando el texto del programa, sin correrlo. Así revisa incluso ramas que tus pruebas no recorren y da respuesta rápida, sin necesitar datos. Los linters y verificadores de tipos hacen este trabajo. Integrala en el editor y antes de aceptar cambios. Tiene límites: no puede anticipar todo lo que depende de datos reales, y a veces avisa de algo que en la práctica no falla.

**Ejemplo:** Se detecta una variable mal escrita en un bloque de error que casi nunca se ejecuta.

**Cuidado:** Considerarla sustituto de las pruebas.

**Clases:** [Clase 013 — Type hints y mypy](../../classes/parte-0-prerrequisitos/013-type-hints-y-mypy/README.md)

**Términos asociados:** [mypy](m.md#t-mypy) · [Linter](l.md#t-linter) · [Runtime](r.md#t-runtime) · [ruff](r.md#t-ruff)

**Contenidos asociados:** Sintaxis básica: `x: int`, `-> bool`; Tipos compuestos modernos (3.9+): `list[int]`; `Optional[X]` y `X; `Literal`, `TypedDict`, `Protocol`; `mypy`: instalar y correr; `reveal_type(x)` y `# type: ignore`; Cuándo SÍ y cuándo NO

**Fuentes de la clase 013:**

- Ramalho, *Fluent Python* 2e — cap. 8.
- [`typing` docs](https://docs.python.org/3.12/library/typing.html)
- [mypy docs](https://mypy.readthedocs.io/)
- [PEP 484 — Type Hints](https://peps.python.org/pep-0484/)
- [PEP 604 — `X | Y` syntax](https://peps.python.org/pep-0604/)

<a id="t-version"></a>

## Versión

Identificador de una preparación concreta de los datos.

Un mismo dataset puede cambiar: se corrigen etiquetas, se modifica el procesamiento o las particiones. La versión identifica una preparación concreta para que puedas saber con qué datos se obtuvo un resultado y repetirlo. En TFDS se puede indicar junto al nombre. Fijala en tus experimentos y registrala con el código y el modelo. Si comparás métricas entre versiones distintas, la diferencia puede venir de los datos.

**Clases:** [Clase 127 — TensorFlow Datasets (TFDS)](../../classes/parte-2-deep-learning/127-tensorflow-datasets-tfds/README.md)

**Términos asociados:** [Catálogo](c.md#t-catalogo) · [Builder](b.md#t-builder) · [Reproducible](r.md#t-reproducible) · [Metadata](m.md#t-metadata)

**Fuentes de la clase 127:**

- Géron, **cap. 13** — *The TensorFlow Datasets (TFDS) Project*.
- [TFDS catalog](https://www.tensorflow.org/datasets/catalog/overview).
- [Hugging Face datasets](https://huggingface.co/docs/datasets/).

<a id="t-vi"></a>

## VI

Aproximar el posterior con una distribución simple, optimizando.

La inferencia variacional acelera el análisis bayesiano cuando MCMC resulta demasiado lento. En vez de generar muestras exactas, elige una familia de distribuciones sencillas y ajusta sus parámetros para que se parezca lo más posible al posterior, convirtiendo la inferencia en un problema de optimización. Conviene con modelos o datos grandes y para exploración rápida. La variante mean-field supone parámetros independientes, por lo que pierde correlaciones y puede informar menos incertidumbre de la que hay.

**Cuidado:** Contrastá con MCMC en una muestra si los intervalos salen muy angostos.

**Clases:** [Clase 193 — Stack bayesiano moderno: PyMC v5, NumPyro, ArviZ](../../classes/parte-3-estadistica-inferencial/193-pymc-v5-numpyro-arviz-stack-bayesiano/README.md)

**Términos asociados:** [MCMC](m.md#t-mcmc) · [Posterior](p.md#t-posterior) · [ELBO](e.md#t-elbo)

**Fuentes de la clase 193:**

- Salvatier, Wiecki & Fonnesbeck (2016), *PyMC3* — original paper.
- Phan, Pradhan & Jankowiak (2019), *NumPyro*.
- Vehtari et al. (2017), *Practical Bayesian model evaluation using leave-one-out cross-validation and WAIC*.
- McElreath (2020), *Statistical Rethinking* — best book intro bayesiano.

<a id="t-viewinitelevazim"></a>

## `view_init(elev, azim)`

Define ángulo de cámara. `elev` elevación (0=horizontal, 90=vista superior). `azim` rotación horizontal en grados. Animar varia azim para 360°.

Fija desde dónde se mira un gráfico 3D mediante la elevación y el giro alrededor del eje vertical. La vista inicial puede esconder justo la característica importante, así que conviene probar varios ángulos y dejar escrito el elegido para que la figura sea reproducible. Variar el azimut en una secuencia genera una animación giratoria. Se llama sobre el eje, después de graficar.

**Ejemplo:** Mirar desde arriba, con elevación de noventa grados, para ver la distribución en el plano.

**Cuidado:** Un ángulo elegido para favorecer una lectura puede distorsionar la impresión de pendientes y distancias.

**Clases:** [Clase 040 — Matplotlib: 3D plotting](../../classes/parte-0-prerrequisitos/040-matplotlib-3d-plotting/README.md)

**Términos asociados:** [`projection='3d'`](p.md#t-projection3d) · [Proyección](p.md#t-proyeccion) · [Oclusión](o.md#t-oclusion)

**Contenidos asociados:** `projection='3d'`; Scatter 3D con codificación por color; `plot_surface` para z = f(x, y); `plot_wireframe` y `contour3D`; `view_init`: rotar interactivo; Cuándo NO usar 3D

**Fuentes de la clase 040:**

- VanderPlas, **cap. 4** § 4.12.
- [matplotlib mplot3d tutorial](https://matplotlib.org/3.10.8/users/explain/toolkits/mplot3d.html)

<a id="t-vista"></a>

## Vista

Otra forma de mirar los mismos datos en memoria.

Permite trabajar con una parte o una reorganización de un array sin duplicar memoria. La vista tiene su propia forma y pasos, pero mira el mismo búfer, de modo que escribir en ella modifica al original. Es eficiente para datos grandes. Pedí una copia cuando vayas a transformar y quieras preservar lo anterior. El slicing básico es la forma más común de obtener una.

**Ejemplo:** `fila = matriz[0]` seguido de `fila[:] = 0` pone en cero la primera fila de la matriz.

**Cuidado:** Creer que un nombre nuevo implica datos nuevos.

**Clases:** [Clase 018 — NumPy: boolean masks y fancy indexing](../../classes/parte-0-prerrequisitos/018-numpy-boolean-masks-y-fancy-indexing/README.md)

**Términos asociados:** [Vista (view) vs copia (copy)](v.md#t-vistaviewvscopiacopy) · [Copia](c.md#t-copia) · [Slicing](s.md#t-slicing)

**Contenidos asociados:** Comparaciones elementwise → arrays bool; `np.count_nonzero`, `np.sum` sobre bool; Combinar máscaras con `&`, `|`, `~`; Fancy indexing con array de índices; Vista vs copia; `np.where(cond)` (sin alternativas)

**Fuentes de la clase 018:**

- VanderPlas, **cap. 2** §§ 2.6, 2.7.
- [NumPy indexing user guide](https://numpy.org/doc/2.4/user/basics.indexing.html)

<a id="t-vistaviewvscopiacopy"></a>

## Vista (view) vs copia (copy)

**Slicing** (`arr[:5]`) → vista (mismo storage, mutarla muta el original). **Mask / fancy** → copia (storage independiente). Fuente del 70% de los bugs sutiles.

Define si al modificar un resultado también cambiás el original. Una vista reutiliza la misma memoria con otra forma de recorrerla, algo eficiente; una copia tiene datos propios. El slicing básico suele dar vistas, mientras que indexar con máscaras o listas da copias. Cuando necesites independencia, llamá `copy()`. `np.shares_memory` ayuda a comprobar si dos arrays comparten datos. Revisalo especialmente al pasar arrays a funciones.

**Ejemplo:** Con `b = a[:2]`, cambiar `b[0]` también cambia `a[0]`.

**Cuidado:** Aplicar a arrays la intuición de las listas, donde un slice crea una lista nueva.

**Clases:** [Clase 018 — NumPy: boolean masks y fancy indexing](../../classes/parte-0-prerrequisitos/018-numpy-boolean-masks-y-fancy-indexing/README.md)

**Términos asociados:** [Vista](v.md#t-vista) · [Copia](c.md#t-copia) · [Slicing](s.md#t-slicing) · [`strides`](s.md#t-strides)

**Contenidos asociados:** Comparaciones elementwise → arrays bool; `np.count_nonzero`, `np.sum` sobre bool; Combinar máscaras con `&`, `|`, `~`; Fancy indexing con array de índices; Vista vs copia; `np.where(cond)` (sin alternativas)

**Fuentes de la clase 018:**

- VanderPlas, **cap. 2** §§ 2.6, 2.7.
- [NumPy indexing user guide](https://numpy.org/doc/2.4/user/basics.indexing.html)

<a id="t-vmap"></a>

## `vmap`

Transforma una función de un ejemplo en una de un lote.

Es la transformación de JAX que convierte una función pensada para un ejemplo en una que procesa un lote. Indicás sobre qué eje de cada argumento iterar y se encarga de vectorizar, sin que reescribas dimensiones ni uses un loop de Python. Es útil para predicciones por lote y para obtener gradientes por ejemplo. Se compone con grad y jit.

**Cuidado:** Es vectorización, no reparto automático entre dispositivos, y puede aumentar el uso de memoria.

**Clases:** [Clase 173 — JAX y Flax: el stack moderno de Google para DL](../../classes/parte-2-deep-learning/173-jax-flax-fundamentos/README.md)

**Términos asociados:** [`grad`](g.md#t-grad) · [`jit`](j.md#t-jit) · [Transformación](t.md#t-transformacion) · [Función pura](f.md#t-funcionpura)

**Fuentes de la clase 173:**

- [JAX docs](https://jax.readthedocs.io/).
- [Flax docs](https://flax.readthedocs.io/).
- [Optax docs](https://optax.readthedocs.io/).
- Bradbury et al. (2018), *JAX: composable transformations of Python+NumPy programs*.
- [MaxText](https://github.com/google/maxtext) — LLM training en JAX.

<a id="t-vocabulario"></a>

## Vocabulario

Lista de categorías o palabras conocidas.

Para convertir categorías o palabras en números hace falta una lista de cuáles se conocen y qué índice corresponde a cada una. Esa lista es el vocabulario, normalmente construida con los datos de entrenamiento y a veces limitada a los elementos más frecuentes. Un vocabulario grande conserva más detalle pero agrega parámetros; uno chico manda más casos al grupo de desconocidos. Debe guardarse junto con el modelo.

**Cuidado:** Cambiar el orden del vocabulario invalida los índices que el modelo aprendió.

**Clases:** [Clase 126 — Keras preprocessing layers](../../classes/parte-2-deep-learning/126-keras-preprocessing-layers/README.md) · [Clase 139 — Generación de texto char-RNN](../../classes/parte-2-deep-learning/139-generacion-de-texto-char-rnn/README.md)

**Términos asociados:** [OOV](o.md#t-oov) · [`adapt`](a.md#t-adapt) · [Tokenizer](t.md#t-tokenizer) · [Token](t.md#t-token)

**Fuentes de la clase 126:**

- Géron, **cap. 13** — *Preprocessing Data with Keras Preprocessing Layers*.
- [Keras — Preprocessing layers](https://keras.io/api/layers/preprocessing_layers/).
- [Keras — Working with preprocessing layers](https://keras.io/guides/preprocessing_layers/).

<a id="t-vorazgreedy"></a>

## Voraz (*greedy*)

Elige el mejor corte de ahora, sin mirar los siguientes.

Una estrategia voraz toma en cada paso la mejor decisión disponible sin evaluar lo que vendrá después. En los árboles se usa porque encontrar el árbol óptimo completo es computacionalmente inviable: se elige el corte que más reduce la impureza ahora, se fija y se sigue con los hijos. Es rápido y suele funcionar bien, pero puede perder combinaciones en las que un primer corte parece inútil y recién habilita una gran mejora más abajo. Los ensambles atenúan parte de esa limitación.

**Ejemplo:** En un patrón tipo XOR, ningún corte inicial mejora mucho por sí solo, aunque dos cortes seguidos separen las clases.

**Cuidado:** Voraz no garantiza el mejor árbol posible.

**Clases:** [Clase 080 — Árboles de decisión: entrenamiento, visualización, CART](../../classes/parte-1-machine-learning-clasico/080-arboles-de-decision-entrenamiento-visualizacion-cart/README.md)

**Términos asociados:** [CART](c.md#t-cart) · [Impureza](i.md#t-impureza) · [Random Forest](r.md#t-randomforest) · [Pre-pruning](p.md#t-prepruning)

**Contenidos asociados:** `DecisionTreeClassifier` API; Algoritmo CART; Criterio Gini vs Entropy; Visualización: `plot_tree` y Graphviz; Interpretación de nodos; Decision boundary axis-aligned

**Fuentes de la clase 080:**

- Géron, **cap. 6** — *Decision Trees*, secciones *Training and Visualizing* y *Making Predictions*.
- [sklearn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [`DecisionTreeClassifier` API](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeClassifier.html)
- [Graphviz](https://graphviz.org/) — para `export_graphviz` + `dot`.

<a id="t-votohard"></a>

## Voto *hard

Cada modelo elige una clase y gana la mayoría.

Es la forma más simple de combinar clasificadores: cada uno elige una clase y gana la que junta más votos. Sirve cuando los modelos no entregan probabilidades o cuando no confiás en ellas. En scikit-learn se usa con VotingClassifier y voting igual a hard. Conviene combinar modelos de familias distintas, porque así es más probable que sus errores no coincidan. La desventaja es que ignora la seguridad de cada voto: una decisión dudosa pesa igual que una muy firme.

**Ejemplo:** Si dos modelos dicen spam y uno dice no spam, el resultado es spam.

**Cuidado:** Con cantidad par de votantes pueden darse empates.

**Clases:** [Clase 083 — Voting classifiers: hard y soft](../../classes/parte-1-machine-learning-clasico/083-voting-classifiers-hard-soft/README.md)

**Términos asociados:** [Voto *soft](v.md#t-votosoft) · [Ensemble](e.md#t-ensemble) · [Diversidad](d.md#t-diversidad) · [Stacking vs voting](s.md#t-stackingvsvoting)

**Fuentes de la clase 083:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3ª ed.), cap. 7 — sección "Voting Classifiers".
- scikit-learn — [`VotingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.VotingClassifier.html).
- scikit-learn — [Ensemble methods: voting classifier](https://scikit-learn.org/1.8/modules/ensemble.html#voting-classifier).

<a id="t-votosoft"></a>

## Voto *soft

Se promedian las probabilidades y gana la mayor.

Combina clasificadores promediando las probabilidades que asigna cada uno a cada clase y eligiendo la de mayor promedio. A diferencia del voto hard, tiene en cuenta cuán seguro está cada modelo, y por eso suele rendir mejor. Requiere que todos implementen predict_proba; por ejemplo, en SVC tenés que habilitar la opción de probabilidades. Usalo cuando las probabilidades de los integrantes sean razonablemente confiables, y evaluá pesos distintos si algunos modelos son claramente mejores.

**Cuidado:** Un modelo mal calibrado y demasiado seguro puede dominar el promedio.

**Clases:** [Clase 083 — Voting classifiers: hard y soft](../../classes/parte-1-machine-learning-clasico/083-voting-classifiers-hard-soft/README.md)

**Términos asociados:** [Voto *hard](v.md#t-votohard) · [Calibración](c.md#t-calibracion) · [Ensemble](e.md#t-ensemble) · [Stacking vs voting](s.md#t-stackingvsvoting)

**Fuentes de la clase 083:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3ª ed.), cap. 7 — sección "Voting Classifiers".
- scikit-learn — [`VotingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.VotingClassifier.html).
- scikit-learn — [Ensemble methods: voting classifier](https://scikit-learn.org/1.8/modules/ensemble.html#voting-classifier).

<a id="t-vram"></a>

## VRAM

Memoria de la GPU.

Es la memoria propia de la GPU, donde tienen que estar los pesos, las activaciones, los gradientes y, al generar, la caché de atención. Suele ser el límite práctico que decide qué modelo y tamaño de lote podés usar. Si se agota aparece un error de falta de memoria. Para reducir consumo, bajá el lote, usá precisión menor, cuantización, LoRA o acumulación de gradientes.

**Cuidado:** Que los pesos entren no basta: entrenar necesita bastante más memoria que predecir.

**Clases:** [Clase 149 — LoRA / QLoRA: fine-tuning eficiente de LLMs](../../classes/parte-2-deep-learning/149-lora-qlora-fine-tuning-eficiente/README.md) · [Clase 171 — Aceleración con GPU](../../classes/parte-2-deep-learning/171-aceleracion-con-gpu/README.md)

**Términos asociados:** [Cuantizar](c.md#t-cuantizar) · [KV cache](k.md#t-kvcache) · [GPU](g.md#t-gpu) · [LoRA](l.md#t-lora)

**Fuentes de la clase 149:**

- Hu et al. (2021), *LoRA*, ICLR.
- Dettmers et al. (2023), *QLoRA*, NeurIPS.
- [PEFT docs](https://huggingface.co/docs/peft).
- [TRL docs](https://huggingface.co/docs/trl).
