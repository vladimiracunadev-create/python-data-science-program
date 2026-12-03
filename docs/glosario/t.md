# Glosario — T

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-tlearner"></a>

## T-learner

Un modelo para tratados, otro para controles, y se restan.

Responde a quién conviene tratar, no solo cuánto sirve el tratamiento en promedio. Entrenás un modelo del resultado con las personas tratadas y otro con las de control; para cada individuo nuevo predecís con los dos y restás, y esa diferencia es su uplift estimado. Conviene cuando el tratamiento se asignó al azar y ambos brazos tienen datos suficientes. Es simple y admite cualquier algoritmo base, pero cada modelo se ajusta por separado, así que sus errores pueden aparecer en la resta como efectos que no existen.

**Ejemplo:** Para un cupón, restás la probabilidad de compra predicha sin cupón a la predicha con cupón.

**Cuidado:** Si un brazo es mucho más chico, su modelo sobreajusta; evaluá un X-learner.

**Clases:** [Clase 190 — Uplift modeling, DiD (difference-in-differences)](../../classes/parte-3-estadistica-inferencial/190-uplift-modeling-did-difference-in-differences/README.md)

**Términos asociados:** [Uplift](u.md#t-uplift) · [CATE](c.md#t-cate) · [Curva Qini](c.md#t-curvaqini) · [Tratamiento (`T`)](t.md#t-tratamientot)

**Fuentes de la clase 190:**

- Angrist & Pischke (2009), *Mostly Harmless Econometrics*, cap. 5 (DiD).
- Künzel, Sekhon, Bickel & Yu (2019), *Metalearners for estimating heterogeneous treatment effects using ML*, PNAS.
- Abadie, Diamond & Hainmueller (2010), *Synthetic Control Methods*, JASA.
- Callaway & Sant'Anna (2021), *Difference-in-Differences with Multiple Time Periods*, J. of Econometrics.
- Gutierrez & Gerardy (2017), *Causal Inference and Uplift Modeling*, JMLR Workshop.
- [econml](https://econml.azurewebsites.net/), [causalml](https://github.com/uber/causalml) (Uber), [pysyncon](https://github.com/sdfordham/pysyncon), [SparseSC](https://github.com/microsoft/SparseSC).

<a id="t-tabla"></a>

## Tabla

Una planilla con nombre: columnas fijas y muchas filas.

Es la estructura básica de una base relacional: un nombre, un conjunto fijo de columnas con su tipo y tantas filas como registros haya. Resuelve el problema de guardar información ordenada y sin repetirla: clientes en una, órdenes en otra, conectadas por claves. Pensala como una hoja de cálculo con reglas que la base hace cumplir. Cuando diseñes, procurá que cada tabla describa un solo tipo de cosa y combiná la información con `JOIN` al consultar.

**Ejemplo:** Una tabla `clientes` con columnas `id`, `nombre` y `ciudad`.

**Cuidado:** En SQLite los tipos declarados son más flexibles que en otros motores.

**Clases:** [Clase 043 — SQL fundamental: SELECT, WHERE, JOIN, GROUP BY, HAVING](../../classes/parte-0-prerrequisitos/043-sql-fundamental-select-where-join-group-by-having/README.md)

**Términos asociados:** [Fila](f.md#t-fila) · [Clave primaria (`id`)](c.md#t-claveprimariaid) · [Clave foránea (`cliente_id`)](c.md#t-claveforaneaclienteid) · [SQL (Structured Query Language)](s.md#t-sqlstructuredquerylanguage)

**Contenidos asociados:** SELECT, FROM, WHERE; Operadores WHERE; JOINs (inner/left/right/full); GROUP BY + agregadas; HAVING vs WHERE; ORDER BY, LIMIT, OFFSET; Orden lógico ≠ orden escrito

**Fuentes de la clase 043:**

- Tanimura, *SQL for Data Scientists*, caps. 1-3.
- [SQLite SELECT docs](https://www.sqlite.org/lang_select.html)
- [DuckDB docs](https://duckdb.org/docs/)

<a id="t-tabladecontingencia"></a>

## Tabla de contingencia

Conteos de cada combinación de dos categorías.

Es una tabla con los conteos de cada combinación de dos variables categóricas: una en las filas y otra en las columnas. Permite ver si la distribución de una cambia según la otra y es la entrada de los tests chi-cuadrado y exacto de Fisher. Se arma en pandas con crosstab. Mirá también los porcentajes por fila o columna para interpretarla.

**Cuidado:** Para el test tiene que contener conteos de observaciones independientes, no porcentajes ni promedios.

**Clases:** [Clase 178 — Test chi-cuadrado de independencia y bondad de ajuste](../../classes/parte-3-estadistica-inferencial/178-test-chi-cuadrado-de-independencia-y-bondad-de-ajuste/README.md)

**Términos asociados:** [Observado (`O`)](o.md#t-observadoo) · [Esperado (`E`)](e.md#t-esperadoe) · [χ²](simbolos.md#t-χ²) · [V de Cramér](v.md#t-vdecramer)

**Contenidos asociados:** Tablas de contingencia; Estadístico χ² = Σ (O - E)² / E; Grados de libertad `(r-1)·(c-1)`; Supuesto de E ≥ 5 (Cochran); Fisher exact para 2×2 con n chico; Cramér's V; Bondad de ajuste vs independencia

**Fuentes de la clase 178:**

- ISLP, **cap. 4** — *Classification*, parte sobre datos categóricos.
- Bruce & Bruce, **cap. 3** — sección *Chi-Square Test*.
- Cochran, W.G. (1954), *Some Methods for Strengthening the Common χ² Tests*, Biometrics.
- [`scipy.stats.chi2_contingency`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi2_contingency.html) y [`fisher_exact`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisher_exact.html).
- [pingouin.chi2_independence](https://pingouin-stats.org/generated/pingouin.chi2_independence.html) — reporta Cramér's V automáticamente.

<a id="t-tablalargatidy"></a>

## Tabla larga (*tidy*)

Una fila por observación y una columna por variable.

Es la forma de datos que las herramientas de análisis esperan: cada fila es una observación y cada columna una variable con un nombre claro. Así podés decirle a seaborn o a pandas qué columna va al eje, cuál al color y cuál a las facetas sin reescribir nada. Si tenés una columna por mes o por producto, los valores de una variable quedaron escondidos en los encabezados y conviene pasar a formato largo con `melt`. Usá este formato para graficar y agrupar; el formato ancho queda para presentar tablas a personas.

**Ejemplo:** `df.melt(id_vars="ciudad", var_name="mes", value_name="ventas")`

**Clases:** [Clase 041 — Seaborn: distribuciones, relaciones, categóricas, facetas](../../classes/parte-0-prerrequisitos/041-seaborn-distribuciones-relaciones-categoricas-facetas/README.md)

**Términos asociados:** [`hue`](h.md#t-hue) · [Faceta](f.md#t-faceta) · [Faceta (col/row)](f.md#t-facetacolrow) · [Tabla](t.md#t-tabla)

**Contenidos asociados:** seaborn vs matplotlib; Figure-level (`displot`, `relplot`, `catplot`) vs axes-level (`histplot`, `scatterplot`, `boxplot`); `hue`, `style`, `size`; Facetas con `col`, `row`; `pairplot` para EDA; Themes y paletas

**Fuentes de la clase 041:**

- VanderPlas, **cap. 4** § 4.13.
- [seaborn user guide](https://seaborn.pydata.org/tutorial.html)
- Waskom, [seaborn paper (JOSS, 2021)](https://joss.theoj.org/papers/10.21105/joss.03021)

<a id="t-tamanodelefecto"></a>

## Tamaño del efecto

Cuán grande es una diferencia, más allá de cuántos datos juntaste.

Expresa cuán grande es una diferencia o asociación, separada de la evidencia que aporta la cantidad de datos. Puede darse en unidades originales o estandarizado, como d de Cohen, delta de Cliff o V de Cramér. Sirve para decidir si un resultado importa en la práctica. Reportalo siempre con su intervalo y con la dirección de la comparación. Eso complementa al p-value.

**Cuidado:** Las etiquetas de chico, mediano o grande son orientativas: interpretá según el contexto.

**Clases:** [Clase 177 — Effect size dedicado: Cohen's d, Hedges' g, Cliff's δ con pingouin](../../classes/parte-3-estadistica-inferencial/177-effect-size-cohen-d-hedges-g-cliff-delta-pingouin/README.md)

**Términos asociados:** [`d` de Cohen](d.md#t-ddecohen) · [`g` de Hedges](g.md#t-gdehedges) · [δ de Cliff](simbolos.md#t-decliff) · [p-value](p.md#t-pvalue) · [V de Cramér](v.md#t-vdecramer)

**Fuentes de la clase 177:**

- Cohen (1988), *Statistical Power Analysis for the Behavioral Sciences*.
- Lakens (2013), *Calculating and reporting effect sizes to facilitate cumulative science*, Frontiers in Psychology.
- Romano et al. (2006), *Cliff's δ interpretation*.
- [pingouin docs](https://pingouin-stats.org/).
- APA Publication Manual 7th ed.

<a id="t-tarea"></a>

## Tarea

Un paso del trabajo: extraer, cargar, transformar o avisar.

Es la unidad de trabajo de un pipeline orquestado: un paso con un propósito claro, como extraer, cargar, transformar o avisar. Se conectan por dependencias y cada una puede reintentarse y monitorearse por separado, así una falla no obliga a repetir todo. En Airflow los valores pequeños viajan entre ellas por XCom; los datos grandes se guardan afuera y se pasa la ruta.

**Cuidado:** Solo es seguro reintentarla si es idempotente.

**Clases:** [Clase 208 — Pipelines ETL/ELT con Airflow](../../classes/parte-5-ingenieria-de-datos/208-pipelines-etl-elt-con-airflow/README.md)

**Términos asociados:** [Orquestador](o.md#t-orquestador) · [Idempotente](i.md#t-idempotente) · [Fecha lógica](f.md#t-fechalogica) · [Task](t.md#t-task)

**Contenidos asociados:** ETL vs ELT — cuándo cada uno; DAG = grafo dirigido acíclico; TaskFlow API vs Operators clásicos; XComs — pasar data entre tasks; Schedule + catchup + backfill; Sensors, hooks, providers

**Fuentes de la clase 208:**

- Reis, J. & Housley, M. *Fundamentals of Data Engineering* (O'Reilly, 2022), **cap. 8** — *Queries, Modeling, and Transformation*.
- [Airflow docs 2.x](https://airflow.apache.org/docs/apache-airflow/3.3.1/) — TaskFlow API.
- [Awesome Apache Airflow](https://github.com/jghoman/awesome-apache-airflow).
- [dbt-core](https://docs.getdbt.com/) — el complemento natural para ELT.
- *Designing Data-Intensive Applications* (Kleppmann, 2017) — fundamentos.

<a id="t-tareadeorigenydedestino"></a>

## Tarea de origen y de destino

Donde se preentrenó y donde querés usarlo.

Nombran los dos extremos del transfer learning. La tarea de origen es aquella con la que se preentrenó el modelo, normalmente con muchos datos; la de destino es la que querés resolver, a menudo con pocos. Cuanto más se parecen en tipo de datos y en patrones útiles, más conviene reutilizar los pesos. Si son muy distintas, puede ser necesario descongelar más capas o la transferencia puede no ayudar. Compará siempre contra una línea base propia.

**Cuidado:** Respetá el preprocesamiento que se usó en el origen, como el rango de los píxeles.

**Clases:** [Clase 112 — Transfer learning, unsupervised pretraining](../../classes/parte-2-deep-learning/112-transfer-learning-unsupervised-pretraining/README.md)

**Términos asociados:** [Fine-tuning](f.md#t-finetuning) · [Congelar](c.md#t-congelar) · [Base](b.md#t-base) · [Baseline](b.md#t-baseline)

**Fuentes de la clase 112:**

- Géron, **cap. 11** — *Reusing Pretrained Layers*.
- [Keras Applications](https://keras.io/api/applications/) — catálogo de modelos preentrenados.
- Pan & Yang (2010), *A Survey on Transfer Learning*, IEEE TKDE.
- Chen et al. (2020), *A Simple Framework for Contrastive Learning of Visual Representations (SimCLR)*, ICML.
- He et al. (2022), *Masked Autoencoders Are Scalable Vision Learners (MAE)*, CVPR.

<a id="t-targetencoding"></a>

## Target encoding

Reemplazar cada categoría por un resumen de `y` en esa categoría.

Sirve para categóricas con muchos valores, donde one-hot generaría demasiadas columnas. Cada categoría se reemplaza por un resumen del objetivo en ella, como la proporción de positivos o el promedio, produciendo en esos casos una columna informativa. Como usa la respuesta, hay riesgo de fuga: se necesita cross fitting y suavizado para categorías pequeñas. Usá `TargetEncoder` dentro de un pipeline y evaluá si realmente mejora frente a alternativas.

**Ejemplo:** `TargetEncoder(cv=5, smooth=10.0)` de scikit-learn.

**Cuidado:** Calcular los promedios con todo el dataset o con la propia fila infla las métricas.

**Clases:** [Clase 055 — Feature Engineering avanzado: target encoding + MICE imputation](../../classes/parte-1-machine-learning-clasico/055-feature-engineering-avanzado-target-encoding-mice/README.md)

**Términos asociados:** [Smoothing](s.md#t-smoothing) · [Cross fitting](c.md#t-crossfitting) · [Target leakage](t.md#t-targetleakage) · [`OneHotEncoder`](o.md#t-onehotencoder)

**Fuentes de la clase 055:**

- Micci-Barreca (2001), *A Preprocessing Scheme for High-Cardinality Categorical Attributes*.
- Van Buuren (2018), *Flexible Imputation of Missing Data* (libro gratuito).
- [category_encoders docs](https://contrib.scikit-learn.org/category_encoders/).
- [`sklearn IterativeImputer`](https://scikit-learn.org/1.8/modules/generated/sklearn.impute.IterativeImputer.html).

<a id="t-targetleakage"></a>

## Target leakage

Cualquier feature, encoding o estadístico que contenga información del target o del test al momento de entrenar. Inflará métricas en validación y colapsará en producción. Síntoma típico: AUC > 0.99 sospechoso.

Es la fuga en la que una variable o transformación revela la respuesta que se quiere predecir. Puede ser una columna registrada después del resultado o una codificación calculada con la etiqueta de la propia fila. La validación se ve extraordinaria y el uso real decepciona. Revisá el origen y el momento de cada variable, calculá codificaciones con cross fitting y desconfiá de métricas casi perfectas.

**Ejemplo:** Usar la fecha de baja como variable para predecir si un cliente se dará de baja.

**Cuidado:** Un AUC muy alto es una señal para investigar, no una prueba; y un valor normal no descarta la fuga.

**Clases:** [Clase 054 — Proyecto end-to-end: visión, datos, exploración, preparación](../../classes/parte-1-machine-learning-clasico/054-proyecto-end-to-end-vision-datos-exploracion-preparacion/README.md)

**Términos asociados:** [Leakage](l.md#t-leakage) · [Cross fitting](c.md#t-crossfitting) · [Target encoding](t.md#t-targetencoding) · [Data snooping bias](d.md#t-datasnoopingbias)

**Contenidos asociados:** Framing del problema; EDA: describe, hist, corr, geo plot; Stratified split por income bucket; Limpieza: NaN, outliers, tipos; Encoding categórico (`OneHotEncoder`, `OrdinalEncoder`); Scaling (`StandardScaler`, `MinMaxScaler`); Pipelines + `ColumnTransformer`

**Fuentes de la clase 054:**

- Géron, **cap. 2** — *End-to-End Machine Learning Project* (California Housing).
- [sklearn — `Pipeline` y `ColumnTransformer`](https://scikit-learn.org/1.8/modules/compose.html)
- [sklearn — `impute` (`SimpleImputer`, `KNNImputer`, `IterativeImputer`)](https://scikit-learn.org/1.8/modules/impute.html)
- [sklearn — `TargetEncoder`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.TargetEncoder.html)
- [`category_encoders` docs](https://contrib.scikit-learn.org/category_encoders/)
- Rubin, D. B. (1976). *Inference and missing data*. Biometrika.

<a id="t-targetstatistics"></a>

## Target statistics

Reemplazar una categoría por un resumen de la respuesta.

Las target statistics convierten una categoría en un número que resume el valor objetivo observado para ella, algo útil cuando hay muchas categorías y one-hot generaría demasiadas columnas. Para evitar que una fila use su propia respuesta, CatBoost calcula el resumen de forma ordenada, mirando solo filas anteriores en una permutación, y lo suaviza con un valor previo. Si lo implementás vos, calculalo dentro de cada pliegue de entrenamiento.

**Ejemplo:** Reemplazar cada ciudad por la tasa de compra vista en entrenamiento, suavizada hacia la tasa global.

**Cuidado:** Calcularlo con todo el dataset filtra la respuesta y vuelve engañosa la validación.

**Clases:** [Clase 089 — XGBoost, LightGBM y CatBoost](../../classes/parte-1-machine-learning-clasico/089-xgboost-lightgbm-catboost/README.md)

**Términos asociados:** [Target encoding](t.md#t-targetencoding) · [Smoothing](s.md#t-smoothing) · [Target leakage](t.md#t-targetleakage) · [Cross fitting](c.md#t-crossfitting)

**Fuentes de la clase 089:**

- **XGBoost docs** — <https://xgboost.readthedocs.io/>
- **LightGBM docs** — <https://lightgbm.readthedocs.io/>
- **CatBoost docs** — <https://catboost.ai/docs/>
- Chen, T. & Guestrin, C. (2016). *XGBoost: A Scalable Tree Boosting System*. KDD. <https://arxiv.org/abs/1603.02754>
- Ke, G. et al. (2017). *LightGBM: A Highly Efficient Gradient Boosting Decision Tree*. NeurIPS.
- Prokhorenkova, L. et al. (2018). *CatBoost: unbiased boosting with categorical features*. NeurIPS. <https://arxiv.org/abs/1706.09516>
- Géron, A. *Hands-On Machine Learning*, **cap. 7** (Ensemble Learning — mención a XGBoost).

<a id="t-tasabase"></a>

## Tasa base

Proporción de positivos reales en un grupo.

Es la proporción de casos realmente positivos dentro de un grupo, antes de que intervenga el modelo. Importa porque cuando difiere entre grupos no se pueden igualar a la vez el valor predictivo, la tasa de verdaderos positivos y la de falsos positivos, salvo casos especiales como la predicción perfecta. Informala siempre al auditar: explica por qué un mismo umbral produce resultados distintos.

**Cuidado:** Una tasa base observada puede reflejar cómo se recolectaron las etiquetas, no una diferencia real.

**Clases:** [Clase 224 — Métricas de fairness: demographic parity, equalized odds, calibration](../../classes/parte-7-etica-fairness-privacidad/224-metricas-de-fairness-demographic-parity-equalized-odds-calibration/README.md)

**Términos asociados:** [Prevalencia](p.md#t-prevalencia) · [PPV](p.md#t-ppv) · [TPR / FPR](t.md#t-tprfpr) · [Tasa de selección](t.md#t-tasadeseleccion) · [`Y`, `Ŷ`, `Ŝ`](y.md#t-yys)

**Contenidos asociados:** Atributo protegido A y notación Y / Ŷ / Ŝ; Demographic parity (statistical parity); Equal opportunity y equalized odds (Hardt 2016); Calibration por grupo (Chouldechova 2017); Teorema de imposibilidad (KMR / Chouldechova 2017); Post-processing: threshold por grupo

**Fuentes de la clase 224:**

- Hardt, M., Price, E., Srebro, N. *Equality of Opportunity in Supervised Learning*, NeurIPS 2016. https://arxiv.org/abs/1610.02413
- Chouldechova, A. *Fair prediction with disparate impact: A study of bias in recidivism prediction instruments*, Big Data 2017. https://arxiv.org/abs/1610.07524
- Kleinberg, J., Mullainathan, S., Raghavan, M. *Inherent Trade-Offs in the Fair Determination of Risk Scores*, ITCS 2017. https://arxiv.org/abs/1609.05807
- Barocas, S., Hardt, M., Narayanan, A. *Fairness and Machine Learning* (fairmlbook.org), **cap. 3** — *Classification*.
- [`fairlearn` documentation](https://fairlearn.org/) — Microsoft, MIT license.
- [`AIF360` documentation](https://aif360.res.ibm.com/) — IBM, Apache 2.0.

<a id="t-tasadefalla"></a>

## Tasa de falla

Proporción de casos que incumplen la expectativa.

Resume el resultado de una prueba de comportamiento: casos que incumplen la expectativa divididos por casos probados. Permite fijar un umbral de tolerancia antes de mirar los resultados y comparar versiones del modelo. Informala junto con la cantidad de casos y, si es posible, por subgrupo, porque un promedio bajo puede esconder un grupo muy afectado y con pocas filas la medida es inestable.

**Ejemplo:** Si cambian de decisión 3 de 200 pares, la tasa es 1,5 %.

**Clases:** [Clase 207 — Testing de modelos: invariance + behavioral tests](../../classes/parte-4-mlops/207-testing-de-modelos-invariance-behavioral-tests/README.md)

**Términos asociados:** [MFT](m.md#t-mft) · [Invarianza (INV)](i.md#t-invarianzainv) · [Direccional (DIR)](d.md#t-direccionaldir) · [Slice](s.md#t-slice) · [Gate](g.md#t-gate)

**Contenidos asociados:** Accuracy ≠ corrección — los 3 tipos de test; Invariance tests; Directional tests; MFT (Minimum Functionality); Slice-based testing; Integración con CI

**Fuentes de la clase 207:**

- Ribeiro, M. et al. *Beyond Accuracy: Behavioral Testing of NLP Models with CheckList* (ACL 2020) — el paper que estableció el vocabulario.
- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 9** — *Continual Learning and Test in Production*.
- [Deepchecks docs](https://docs.deepchecks.com/) — suites para tabular/vision/NLP.
- [CheckList GitHub](https://github.com/marcotcr/checklist) — framework de Ribeiro.
- [promptfoo](https://www.promptfoo.dev/) / [LangSmith](https://www.langchain.com/langsmith) — equivalente para LLMs.

<a id="t-tasadeseleccion"></a>

## Tasa de selección

Proporción a la que el modelo le dice que sí.

Es la fracción de personas de un grupo que recibe una decisión positiva. Compararla entre grupos es la base de la paridad demográfica, como diferencia o como razón. Es útil cuando importa repartir acceso o no se confía en las etiquetas. No mira si las decisiones fueron correctas. La regla de los cuatro quintos usada en selección de personal en Estados Unidos es una alerta orientativa, no un aprobado legal.

**Ejemplo:** Seleccionar 50 de 100 en un grupo y 25 de 100 en otro da una razón de 0,5.

**Cuidado:** Con pocas filas, la brecha puede ser ruido: informá los conteos.

**Clases:** [Clase 224 — Métricas de fairness: demographic parity, equalized odds, calibration](../../classes/parte-7-etica-fairness-privacidad/224-metricas-de-fairness-demographic-parity-equalized-odds-calibration/README.md)

**Términos asociados:** [TPR / FPR](t.md#t-tprfpr) · [PPV](p.md#t-ppv) · [Tasa base](t.md#t-tasabase) · [Atributo sensible](a.md#t-atributosensible)

**Contenidos asociados:** Atributo protegido A y notación Y / Ŷ / Ŝ; Demographic parity (statistical parity); Equal opportunity y equalized odds (Hardt 2016); Calibration por grupo (Chouldechova 2017); Teorema de imposibilidad (KMR / Chouldechova 2017); Post-processing: threshold por grupo

**Fuentes de la clase 224:**

- Hardt, M., Price, E., Srebro, N. *Equality of Opportunity in Supervised Learning*, NeurIPS 2016. https://arxiv.org/abs/1610.02413
- Chouldechova, A. *Fair prediction with disparate impact: A study of bias in recidivism prediction instruments*, Big Data 2017. https://arxiv.org/abs/1610.07524
- Kleinberg, J., Mullainathan, S., Raghavan, M. *Inherent Trade-Offs in the Fair Determination of Risk Scores*, ITCS 2017. https://arxiv.org/abs/1609.05807
- Barocas, S., Hardt, M., Narayanan, A. *Fairness and Machine Learning* (fairmlbook.org), **cap. 3** — *Classification*.
- [`fairlearn` documentation](https://fairlearn.org/) — Microsoft, MIT license.
- [`AIF360` documentation](https://aif360.res.ibm.com/) — IBM, Apache 2.0.

<a id="t-task"></a>

## Task

Un paso con sus propios reintentos y caché.

En Prefect es un paso dentro de un flow, declarado con un decorador, que tiene su propio estado, reintentos y caché. Separar el trabajo así permite repetir solo lo que falló y evitar recalcular cuando una política de caché reconoce las mismas entradas. Usalo para llamadas a servicios, cargas o cálculos que quieras observar por separado. Definí una expiración cuando la fuente pueda cambiar.

**Ejemplo:** Cuatro pedidos con entradas repetidas pueden resolverse con solo dos ejecuciones reales.

**Cuidado:** Si el resultado depende de algo que no está en los argumentos, la caché puede devolver datos viejos.

**Clases:** [Clase 209 — Pipelines con Prefect o Dagster](../../classes/parte-5-ingenieria-de-datos/209-pipelines-con-prefect-o-dagster/README.md)

**Términos asociados:** [Flow (Prefect)](f.md#t-flowprefect) · [Tarea](t.md#t-tarea) · [Cache](c.md#t-cache) · [Idempotente](i.md#t-idempotente)

**Contenidos asociados:** Prefect 3: flows, tasks, deployments; Work pools + workers; Dagster: asset-oriented vs task-oriented; Software-defined assets (SDA); Scheduling: cron, interval, event-driven; Cuándo migrar de Airflow

**Fuentes de la clase 209:**

- [Prefect 3 docs](https://docs.prefect.io/) — empezar por *Quickstart*.
- [Dagster docs](https://docs.dagster.io/) — *Concepts → Assets*.
- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 8**.
- [*Prefect vs Airflow* (Prefect, 2024)](https://www.prefect.io/blog/airflow-vs-prefect) — sesgado pero útil.
- [`dagster-dbt` integration](https://docs.dagster.io/integrations/dbt) — el combo más usado.

<a id="t-teacherforcing"></a>

## Teacher forcing

Al entrenar, el decoder recibe el token correcto anterior.

Entrenar un decoder usando sus propias predicciones iniciales sería lento e inestable, porque un error temprano arruina todo lo siguiente. Con teacher forcing, en cada paso recibe el token correcto anterior, aunque se haya equivocado. Esto acelera el aprendizaje y permite calcular posiciones en paralelo en algunos modelos. En inferencia no hay maestro, de modo que conviene evaluar generando de forma autónoma.

**Cuidado:** Esa diferencia entre entrenamiento y uso puede hacer que las métricas con teacher forcing parezcan mejores que la generación real.

**Clases:** [Clase 141 — Encoder-Decoder para traducción](../../classes/parte-2-deep-learning/141-encoder-decoder-para-traduccion/README.md)

**Términos asociados:** [Decoder](d.md#t-decoder) · [Encoder](e.md#t-encoder) · [Greedy / beam search](g.md#t-greedybeamsearch) · [BLEU](b.md#t-bleu)

**Fuentes de la clase 141:**

- Géron, **cap. 16** — *Encoder-Decoder Network for Neural Machine Translation*.
- Sutskever, Vinyals & Le (2014), *Sequence to Sequence Learning with Neural Networks*, NeurIPS.
- Cho et al. (2014), *Learning Phrase Representations using RNN Encoder-Decoder*.
- Papineni et al. (2002), *BLEU*, ACL.

<a id="t-temperatura"></a>

## Temperatura

Valor que regula cuán tajante es softmax.

Es un valor que divide los puntajes antes de softmax y regula cuán concentrada queda la distribución: baja, acentúa las diferencias y el mayor domina; alta, reparte más. En aprendizaje contrastivo, CLIP aprende su inversa como una escala sobre las similitudes, porque los cosenos solos tienen un rango estrecho. El mismo concepto controla la variedad al generar texto con un modelo de lenguaje.

**Cuidado:** Si calculás probabilidades de CLIP a mano y olvidás la escala, la distribución sale casi uniforme.

**Clases:** [Clase 146 — CLIP, SigLIP: multimodal embeddings (visión + texto)](../../classes/parte-2-deep-learning/146-clip-siglip-multimodal-embeddings/README.md)

**Términos asociados:** [Temperatura (`T`)](t.md#t-temperaturat) · [Softmax](s.md#t-softmax) · [Cosine similarity](c.md#t-cosinesimilarity) · [Aprendizaje contrastivo](a.md#t-aprendizajecontrastivo)

**Fuentes de la clase 146:**

- Radford et al. (2021), *CLIP*, ICML.
- Zhai et al. (2023), *Sigmoid Loss for Language Image Pre-Training (SigLIP)*, ICCV.
- [OpenCLIP](https://github.com/mlfoundations/open_clip).
- [LAION-5B](https://laion.ai/) — dataset abierto.

<a id="t-temperaturat"></a>

## Temperatura (`T`)

Número que hace el muestreo más o menos arriesgado.

Controla cuán variada es la generación. Los logits se dividen por T antes de softmax: con valores bajos la distribución se concentra en los tokens más probables y la salida es predecible; con valores altos se aplana y aparecen opciones menos probables. Usá temperaturas bajas cuando importa la consistencia y algo más altas para exploración creativa. Ajustala mirando salidas reales de tu modelo.

**Cuidado:** No agrega conocimiento ni garantiza veracidad. T igual a cero se trata como elección greedy, porque no se puede dividir por cero.

**Clases:** [Clase 139 — Generación de texto char-RNN](../../classes/parte-2-deep-learning/139-generacion-de-texto-char-rnn/README.md)

**Términos asociados:** [Temperatura](t.md#t-temperatura) · [Softmax](s.md#t-softmax) · [Logits](l.md#t-logits) · [Greedy / beam search](g.md#t-greedybeamsearch)

**Fuentes de la clase 139:**

- Géron, **cap. 16** — *Generating Shakespearean Text*.
- Karpathy (2015), *The Unreasonable Effectiveness of Recurrent Neural Networks* (blog).
- Holtzman et al. (2020), *The Curious Case of Neural Text Degeneration (nucleus sampling)*, ICLR.

<a id="t-tensor"></a>

## Tensor

Un arreglo de pesos de una capa (una matriz o un vector).

Es la estructura básica que manipulan las librerías de deep learning: un arreglo de números con cierta forma y tipo. Un escalar, un vector, una matriz o un bloque de imágenes se representan así, y las operaciones se ejecutan vectorizadas en CPU o GPU. En contexto de pesos, un tensor es la matriz o el vector de parámetros de una capa. Revisar la forma, el tipo y el dispositivo de tus tensores resuelve gran parte de los errores habituales.

**Cuidado:** Los tensores de TensorFlow son inmutables; para valores que cambian se usa tf.Variable.

**Clases:** [Clase 111 — Gradient clipping](../../classes/parte-2-deep-learning/111-gradient-clipping/README.md) · [Clase 118 — TensorFlow: tensores, variables, operaciones](../../classes/parte-2-deep-learning/118-tensorflow-tensores-variables-operaciones/README.md) · [Clase 122 — PyTorch fundamentos: tensores, autograd, nn.Module](../../classes/parte-2-deep-learning/122-pytorch-fundamentos-tensores-autograd/README.md)

**Términos asociados:** [`ndarray`](n.md#t-ndarray) · [`shape`](s.md#t-shape) · [`dtype`](d.md#t-dtype) · [Grafo de cómputo](g.md#t-grafodecomputo)

**Fuentes de la clase 111:**

- Géron, **cap. 11** — *Gradient Clipping*.
- Pascanu, Mikolov & Bengio (2013), *On the difficulty of training recurrent neural networks*, ICML.
- [`tf.clip_by_global_norm`](https://www.tensorflow.org/api_docs/python/tf/clip_by_global_norm).
- [Keras Optimizer base — `clipnorm`/`clipvalue`/`global_clipnorm`](https://keras.io/api/optimizers/).

<a id="t-tensorsimbolico"></a>

## Tensor simbólico

Un marcador con shape, todavía sin datos.

Es un marcador que describe la forma y el tipo de un dato sin contener valores todavía. En la API funcional de Keras se crea con Input y, al pasarlo por las capas, queda registrada la conexión entre ellas. Así Keras puede inferir dimensiones y detectar incompatibilidades antes de entrenar. Lo usás al definir la arquitectura; los datos reales llegan después, en fit o predict.

**Ejemplo:** Input con shape de 8 declara que cada muestra tendrá ocho valores, sin incluir el tamaño del lote.

**Cuidado:** No podés tratarlo como un arreglo con números, por ejemplo para decidir un if de Python según su contenido.

**Clases:** [Clase 103 — Keras Functional API y Subclassing](../../classes/parte-2-deep-learning/103-keras-functional-api-y-subclassing/README.md)

**Términos asociados:** [Grafo](g.md#t-grafo) · [Tensor](t.md#t-tensor) · [`shape`](s.md#t-shape) · [Subclassing](s.md#t-subclassing)

**Fuentes de la clase 103:**

- Géron, **cap. 10** — *The Functional API* y *The Subclassing API*.
- Cheng et al. (2016), *Wide & Deep Learning for Recommender Systems*, DLRS.
- [Keras — The Functional API](https://keras.io/guides/functional_api/).
- [Keras — Making new layers and models via subclassing](https://keras.io/guides/making_new_layers_and_models_via_subclassing/).

<a id="t-terminal"></a>

## Terminal

Ventana donde escribís comandos y la computadora responde con texto.

Es una forma de dar instrucciones escritas en lugar de hacer clic. Escribís un comando, presionás Enter, un programa llamado shell lo interpreta y muestra el resultado como texto. Resulta útil porque los comandos se pueden copiar, repetir y automatizar, y muchas herramientas de datos solo se manejan así. La vas a usar para crear entornos, instalar paquetes, ejecutar scripts y operar git. Prestá atención a en qué carpeta estás parado antes de ejecutar algo.

**Ejemplo:** Escribís `python --version` y la terminal responde con la versión instalada.

**Cuidado:** Pegar comandos de Python en la terminal, o comandos de terminal dentro del intérprete (el que muestra `>>>`).

**Clases:** [Clase 001 — Instalación de Python 3.12+ y entornos virtuales (venv, uv, conda)](../../classes/parte-0-prerrequisitos/001-instalacion-de-python-3-12-y-entornos-virtuales-venv-uv-conda/README.md)

**Términos asociados:** [Intérprete](i.md#t-interprete) · [`PATH`](p.md#t-path) · [Directorio de trabajo (cwd)](d.md#t-directoriodetrabajocwd)

**Contenidos asociados:** Qué es Python "del sistema" y por qué no tocarlo; Instaladores oficiales vs. `pyenv` / `mise`; `venv` (stdlib); `uv` (Astral); `conda` / `mamba`; `requirements.txt` vs `pyproject.toml` vs `environment.yml`; El bug más común: "pip install funciona pero `import` falla"

**Fuentes de la clase 001:**

- VanderPlas, *Python Data Science Handbook*, **Preface § "Installation Considerations"**.
- [PEP 405](https://peps.python.org/pep-0405/) — `venv` (especificación oficial).
- [Astral uv — Getting started](https://docs.astral.sh/uv/getting-started/).
- [Conda vs pip vs venv](https://www.anaconda.com/blog/understanding-conda-and-pip) — comparación oficial.

<a id="t-terminodeinteraccion"></a>

## Término de interacción

Producto de features distintas, como `x₁·x₂`.

Representa que el efecto de una variable cambia según el valor de otra, algo que una suma simple no expresa. Se crea multiplicando ambas y el modelo aprende un peso para ese producto. Usalo cuando el dominio sugiera dependencia, como entre superficie y ubicación. Al incluirlo, los coeficientes individuales se interpretan en relación con el valor cero de la otra variable, y centrar puede facilitar la lectura.

**Clases:** [Clase 071 — Regresión polinomial](../../classes/parte-1-machine-learning-clasico/071-regresion-polinomial/README.md)

**Términos asociados:** [`interaction_only=True`](i.md#t-interactiononlytrue) · [`PolynomialFeatures`](p.md#t-polynomialfeatures) · [Coeficiente](c.md#t-coeficiente)

**Contenidos asociados:** Modelo lineal sobre features no lineales; `PolynomialFeatures(degree, include_bias, interaction_only)`; Combinatoria de features: `C(n+d, d)`; Overfitting con grado alto; Validación con train/test split; Interaction-only vs full polynomial

**Fuentes de la clase 071:**

- Géron, **cap. 4** § *Polynomial Regression* y § *Learning Curves*.
- [sklearn `PolynomialFeatures`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.PolynomialFeatures.html)
- [sklearn user guide § Polynomial regression](https://scikit-learn.org/1.8/modules/linear_model.html#polynomial-regression-extending-linear-models-with-basis-functions)

<a id="t-test"></a>

## Test

Datos apartados para **estimar** el resultado final.

Es el conjunto que reservás para estimar cómo funcionará la solución ya decidida. No interviene en el ajuste ni en la selección. Se usa al final, una vez, y se reporta lo que salga. Es una estimación, con incertidumbre que crece cuando hay pocos casos, y vale solo si esos datos se parecen a los futuros. Para decidir entre alternativas usá validación o validación cruzada.

**Ejemplo:** Tras elegir modelo e hiperparámetros, evaluar con `X_test`.

**Cuidado:** Volver a ajustar después de ver el resultado convierte al test en validación.

**Clases:** [Clase 052 — Testing, validación, hyperparameter tuning, no free lunch theorem](../../classes/parte-1-machine-learning-clasico/052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem/README.md)

**Términos asociados:** [Validación](v.md#t-validacion) · [Data snooping bias](d.md#t-datasnoopingbias) · [Train / validation / test split](t.md#t-trainvalidationtestsplit)

**Contenidos asociados:** Train / validation / test split; `KFold` y `StratifiedKFold`; `cross_val_score` y `cross_validate`; `GridSearchCV` vs `RandomizedSearchCV`; Pipeline + CV (evitar leakage del scaler); No free lunch theorem

**Fuentes de la clase 052:**

- Géron, *Hands-On ML*, **cap. 2** — End-to-End ML Project (sección "Better Evaluation Using Cross-Validation").
- [sklearn — Cross-validation user guide](https://scikit-learn.org/1.8/modules/cross_validation.html)
- [sklearn — `TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
- [sklearn — `GridSearchCV` / `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/grid_search.html)
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
- Wolpert (1996), *The Lack of A Priori Distinctions Between Learning Algorithms*.

<a id="t-textencoder"></a>

## Text encoder

Convierte el prompt en vectores.

Es el componente que convierte el prompt en una secuencia de vectores que el modelo de difusión puede usar como condición. En Stable Diffusion se usan encoders de tipo CLIP, y SDXL combina dos. La U-Net consulta esos vectores mediante cross-attention en cada paso. Importa al escribir prompts, porque lo que el encoder no representa bien, el resto del sistema difícilmente pueda recuperarlo.

**Cuidado:** Tiene un límite de tokens: el texto que sobra puede truncarse sin que lo notes.

**Clases:** [Clase 160 — Stable Diffusion XL + ControlNet en profundidad](../../classes/parte-2-deep-learning/160-stable-diffusion-xl-controlnet/README.md)

**Términos asociados:** [U-Net](u.md#t-unet) · [CFG](c.md#t-cfg) · [`guidance_scale`](g.md#t-guidancescale) · [VAE](v.md#t-vae)

**Fuentes de la clase 160:**

- Podell et al. (2023), *SDXL*.
- Zhang et al. (2023), *ControlNet*, ICCV.
- [diffusers docs](https://huggingface.co/docs/diffusers).
- [Flux (Black Forest Labs)](https://blackforestlabs.ai/).
- [CivitAI](https://civitai.com/) — comunidad LoRA/checkpoints.

<a id="t-tfidf"></a>

## TF-IDF

Peso alto a palabras frecuentes en un ítem y raras en el resto.

Convierte texto en vectores que destacan las palabras distintivas. Multiplica cuántas veces aparece un término en un documento por una medida de su rareza en la colección, así las palabras presentes en todos pesan poco. Es rápido, interpretable y buen punto de partida para comparar descripciones o clasificar texto. No entiende sinónimos: dos palabras distintas no se parecen aunque signifiquen casi lo mismo; para eso sirven los embeddings.

**Ejemplo:** En las descripciones robot espacial y robot cocinero, espacial distingue más que robot.

**Cuidado:** Las librerías usan variantes suavizadas y normalizan, así que sus números difieren del cálculo simple.

**Clases:** [Clase 218 — Content-based filtering](../../classes/parte-6-sistemas-de-recomendacion/218-content-based-filtering/README.md)

**Términos asociados:** [Bag of words](b.md#t-bagofwords) · [Coseno](c.md#t-coseno) · [Perfil de ítem](p.md#t-perfildeitem) · [N-grama](n.md#t-ngrama)

**Contenidos asociados:** TF-IDF + cosine similarity; One-hot vs multi-hot features categóricas; User profile como media ponderada; Embeddings semánticos (sentence-transformers); FAISS para top-N rápido; Hybrid con CF (Clase 219)

**Fuentes de la clase 218:**

- Aggarwal, C. *Recommender Systems: The Textbook* (Springer, 2016), **cap. 4** — *Content-Based Recommender Systems*.
- [sklearn TfidfVectorizer](https://scikit-learn.org/1.8/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html).
- [`sentence-transformers`](https://www.sbert.net/) — modelo pre-entrenados.
- [FAISS](https://github.com/facebookresearch/faiss) — similarity search.
- Carbonell & Goldstein, *The Use of MMR, Diversity-Based Reranking for Reordering Documents* (1998) — para combatir filter bubble.

<a id="t-thresholddedecision"></a>

## Threshold de decisión

Punto de corte sobre el score. Subirlo → menos positivos predichos → el recall baja o se mantiene y la precision **tiende** a subir (puede bajar en algún tramo). Bajarlo → el recall sube o se mantiene y la precision tiende a bajar.

Es la palanca para adaptar un mismo modelo a distintas necesidades sin reentrenarlo. Recorrés los posibles cortes sobre datos de validación, calculás precision, recall o costo esperado en cada uno y elegís el que cumple el requisito, por ejemplo un recall mínimo. Usalo cuando los errores no cuestan lo mismo o las clases están desbalanceadas. Luego fijalo, evalualo en prueba y monitorealo, porque su efecto cambia si cambian los datos.

**Clases:** [Clase 065 — Precision/Recall tradeoff](../../classes/parte-1-machine-learning-clasico/065-precision-recall-tradeoff/README.md)

**Términos asociados:** [Umbral](u.md#t-umbral) · [`precision_recall_curve(y_true, scores)`](p.md#t-precisionrecallcurveytruescores) · [`decision_function(X)`](d.md#t-decisionfunctionx) · [Recall](r.md#t-recall)

**Contenidos asociados:** Threshold de decisión: el default `0` no es sagrado; `decision_function` vs `predict_proba` vs `predict`; `precision_recall_curve`; Elegir threshold según restricción de negocio; `average_precision_score` (AP); Cuándo PR > ROC

**Fuentes de la clase 065:**

- Géron, **cap. 3** § *Precision/Recall Tradeoff* y § *The ROC Curve*.
- [scikit-learn — `precision_recall_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.precision_recall_curve.html)
- [scikit-learn — `average_precision_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.average_precision_score.html)
- [scikit-learn — Precision-Recall example](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)

<a id="t-throughput"></a>

## Throughput

Tokens por segundo sumando todos los usuarios.

Mide cuánto trabajo completa el sistema por unidad de tiempo; en serving de LLMs, los tokens por segundo sumando a todos los usuarios, y en entrenamiento, los ejemplos o pasos por segundo. Sirve para dimensionar hardware y comparar configuraciones. Mejora con batching y con una GPU bien alimentada. Reportalo junto con la latencia y el tiempo hasta el primer token, porque describen experiencias distintas: el total del servidor y la espera de cada persona.

**Cuidado:** Con un solo pedido por vez un servidor optimizado puede parecer lento: probalo con la concurrencia real.

**Clases:** [Clase 151 — vLLM y TGI: serving de LLMs en producción](../../classes/parte-2-deep-learning/151-vllm-tgi-serving-llm-produccion/README.md) · [Clase 171 — Aceleración con GPU](../../classes/parte-2-deep-learning/171-aceleracion-con-gpu/README.md)

**Términos asociados:** [Batching](b.md#t-batching) · [TTFT](t.md#t-ttft) · [Latencia P99](l.md#t-latenciap99) · [GPU](g.md#t-gpu)

**Fuentes de la clase 151:**

- Kwon et al. (2023), *Efficient Memory Management for LLM Serving with PagedAttention*, SOSP.
- [vLLM docs](https://docs.vllm.ai/).
- [TGI docs](https://huggingface.co/docs/text-generation-inference).
- [Outlines (structured output)](https://github.com/outlines-dev/outlines).

<a id="t-tick"></a>

## Tick

Cada marca numerada de un eje.

Son las marcas de referencia sobre un eje, normalmente acompañadas por un texto. Permiten leer magnitudes. Podés controlar dónde se ubican con un locator y cómo se escriben con un formatter, rotar etiquetas o reducir su cantidad para que no se superpongan. Elegirlas bien mejora mucho la lectura sin cambiar los datos. Las marcas menores agregan referencia sin texto. Decidí siempre según lo que quieras comunicar.

**Ejemplo:** Mostrar los valores de un eje como porcentajes en lugar de fracciones.

**Cuidado:** Reemplazar solo los textos sin fijar las posiciones puede dejar etiquetas desalineadas con los datos.

**Clases:** [Clase 035 — Matplotlib: anatomía figura/axes](../../classes/parte-0-prerrequisitos/035-matplotlib-anatomia-figura-axes/README.md) · [Clase 038 — Matplotlib: legends, colorbars, ticks, anotaciones](../../classes/parte-0-prerrequisitos/038-matplotlib-legends-colorbars-ticks-anotaciones/README.md)

**Términos asociados:** [Tick / TickFormatter](t.md#t-ticktickformatter) · [Axes](a.md#t-axes) · [Escala log](e.md#t-escalalog)

**Contenidos asociados:** Figure (canvas) → Axes (gráfico) → Artist (elementos); pyplot vs OO API; `fig, ax = plt.subplots()`; `fig.savefig` y formatos; Liberar memoria: `plt.close(fig)`; `plt.rcParams` y stylesheets

**Fuentes de la clase 035:**

- VanderPlas, **cap. 4** § 4.1.
- [matplotlib quick start](https://matplotlib.org/3.10.8/users/explain/quick_start.html)
- [Anatomy of a figure (matplotlib gallery)](https://matplotlib.org/3.10.8/gallery/showcase/anatomy.html)

<a id="t-ticktickformatter"></a>

## Tick / TickFormatter

Marcas en los ejes y sus etiquetas. **Formatter** define el formato: `PercentFormatter`, `FuncFormatter(lambda x,p: f'${x:,.0f}')`, `LogFormatter`.

Las marcas dicen dónde leer y el formateador decide cómo se escribe cada valor: porcentaje, moneda, miles abreviados o escala logarítmica. Separar ambas cosas permite mantener los datos en sus unidades originales y cambiar solo la presentación. Se asigna al eje con set_major_formatter. Un formato coherente evita notación científica confusa. Así evitás convertir los datos solo para que se vean bien.

**Ejemplo:** Mostrar una proporción como porcentaje con PercentFormatter indicando que el máximo es uno.

**Cuidado:** PercentFormatter asume por defecto que el total es cien; con fracciones hay que ajustar xmax.

**Clases:** [Clase 038 — Matplotlib: legends, colorbars, ticks, anotaciones](../../classes/parte-0-prerrequisitos/038-matplotlib-legends-colorbars-ticks-anotaciones/README.md)

**Términos asociados:** [Tick](t.md#t-tick) · [Escala log](e.md#t-escalalog) · [Axes](a.md#t-axes)

**Contenidos asociados:** Legend con bbox_to_anchor; Colorbar con label y ticks discretos; Tick formatters: percent, scientific, custom; `ax.annotate` con flecha; `axhline` / `axvline` / `axhspan`; Log scale: `ax.set_yscale('log')`

**Fuentes de la clase 038:**

- VanderPlas, **cap. 4** §§ 4.7-4.9.
- [matplotlib text and annotations](https://matplotlib.org/3.10.8/users/explain/text/annotations.html)

<a id="t-tile"></a>

## Tile

Baldosa de imagen del mapa de fondo.

Es cada uno de los cuadrados de imagen que, puestos uno al lado del otro, forman el fondo de un mapa navegable. Resuelven el problema de transmitir un mapa enorme: el navegador solo pide los que se ven y, al acercarte, pide otros con más detalle. Vos no los manejás directamente; elegís el proveedor y la librería hace los pedidos. Tenerlo presente explica por qué un mapa puede verse gris o en blanco cuando falla la red o el proveedor rechaza la solicitud, aunque tus marcadores sí aparezcan.

**Clases:** [Clase 042 — Visualización geográfica (Plotly / folium)](../../classes/parte-0-prerrequisitos/042-visualizacion-geografica-plotly-folium/README.md)

**Términos asociados:** [Tile provider](t.md#t-tileprovider) · [folium](f.md#t-folium)

**Contenidos asociados:** Sistemas de coordenadas: lat/lng; folium: mapa + markers + popups; folium choropleth con GeoJSON; plotly choropleth y scatter_geo; Tile providers (OSM, CartoDB); Cuándo geopandas

**Fuentes de la clase 042:**

- [folium docs](https://python-visualization.github.io/folium/)
- [plotly choropleth docs](https://plotly.com/python/choropleth-maps/)
- [Natural Earth GeoJSON](https://datahub.io/core/geo-countries)

<a id="t-tileprovider"></a>

## Tile provider

Servidor de "baldosas" (imágenes 256×256) que componen el mapa de fondo. OpenStreetMap (default), CartoDB (limpio), Mapbox (premium).

Un mapa interactivo no descarga una imagen gigante del mundo: pide solo los cuadrados que cubren lo que estás mirando, al nivel de zoom actual. El proveedor de baldosas es el servicio que entrega esos cuadrados y define el aspecto del fondo. En folium se elige con el parámetro `tiles`. Un fondo sobrio ayuda a que tus datos resalten, y uno detallado sirve cuando importan calles y referencias. Revisá las condiciones de uso y la atribución que pide cada proveedor antes de publicar.

**Ejemplo:** `folium.Map(location=[-35, -71.5], tiles="CartoDB positron")`

**Cuidado:** Sin conexión el fondo no carga, y algunos proveedores requieren clave.

**Clases:** [Clase 042 — Visualización geográfica (Plotly / folium)](../../classes/parte-0-prerrequisitos/042-visualizacion-geografica-plotly-folium/README.md)

**Términos asociados:** [Tile](t.md#t-tile) · [folium](f.md#t-folium) · [plotly geo](p.md#t-plotlygeo)

**Contenidos asociados:** Sistemas de coordenadas: lat/lng; folium: mapa + markers + popups; folium choropleth con GeoJSON; plotly choropleth y scatter_geo; Tile providers (OSM, CartoDB); Cuándo geopandas

**Fuentes de la clase 042:**

- [folium docs](https://python-visualization.github.io/folium/)
- [plotly choropleth docs](https://plotly.com/python/choropleth-maps/)
- [Natural Earth GeoJSON](https://datahub.io/core/geo-countries)

<a id="t-timeout"></a>

## Timeout

Cuánto estás dispuesto a esperar antes de rendirte.

Es el límite de espera que le ponés a una operación externa. Sin él, un servidor que no responde puede dejar tu programa colgado. Cuando se cumple, la librería lanza una excepción que podés capturar para reintentar o registrar el fallo. En `requests` mide la espera para conectar y entre datos recibidos, no la duración total de la descarga. Elegí un valor acorde a lo que tarda normalmente el servicio.

**Ejemplo:** `requests.get(url, timeout=(3, 10))` separa conexión y lectura.

**Cuidado:** Que haya vencido no garantiza que el servidor no haya procesado un `POST`.

**Clases:** [Clase 047 — APIs REST con requests](../../classes/parte-0-prerrequisitos/047-apis-rest-con-requests/README.md)

**Términos asociados:** [`requests`](r.md#t-requests) · [Rate limiting](r.md#t-ratelimiting) · [I/O](i.md#t-io)

**Contenidos asociados:** Métodos HTTP: GET, POST, PUT, DELETE; Status codes: 2xx/3xx/4xx/5xx; Params, headers, body; Autenticación: Bearer token, API key; Paginación: offset/limit, cursor, link header; Rate limiting + retry exponencial; `requests.Session` para reuso

**Fuentes de la clase 047:**

- [requests docs](https://requests.readthedocs.io/)
- [urllib3 Retry](https://urllib3.readthedocs.io/en/2.7.0/reference/urllib3.util.html#urllib3.util.Retry)
- [GitHub REST API](https://docs.github.com/en/rest)
- [HTTP status codes (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [httpx docs](https://www.python-httpx.org/)
- [asyncio + Jupyter (autoawait)](https://ipython.readthedocs.io/en/9.12.0/interactive/autoawait.html)

<a id="t-timestamp"></a>

## `Timestamp`

Un instante concreto: fecha y hora.

Es un punto preciso en el tiempo, con fecha, hora y opcionalmente zona horaria. A diferencia de un texto, admite aritmética: restar dos da una duración y sumar una duración da otro instante. También permite consultar año, mes o día de la semana. En columnas se accede a esos componentes mediante el accesorio dt. Es el equivalente en pandas del datetime de Python.

**Ejemplo:** Restar la fecha de pedido a la de entrega da el tiempo que tardó.

**Cuidado:** Un instante sin zona horaria es ambiguo si los datos provienen de lugares distintos.

**Clases:** [Clase 031 — Pandas: series de tiempo, resampling, rolling](../../classes/parte-0-prerrequisitos/031-pandas-series-de-tiempo-resampling-rolling/README.md)

**Términos asociados:** [`DatetimeIndex`](d.md#t-datetimeindex) · [`pd.to_datetime`](p.md#t-pdtodatetime) · [`tz_localize` vs `tz_convert`](t.md#t-tzlocalizevstzconvert)

**Contenidos asociados:** `pd.to_datetime` con errors='coerce'; DatetimeIndex y slicing por fecha; Resampling: 'D', 'W', 'ME', 'QE', 'YE', 'h'; Rolling windows; `shift` y `diff`; Timezones: localize → convert

**Fuentes de la clase 031:**

- VanderPlas, **cap. 3** § 3.12.
- [pandas Time Series user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/timeseries.html)

<a id="t-timestampdatetimeindex"></a>

## `Timestamp` / `DatetimeIndex`

Tipo nativo de pandas para fechas-horas. Vectorizado. Permite indexar con strings: `df.loc['2024-01':'2024-03']`.

Timestamp representa un instante y DatetimeIndex una colección de instantes usada como índice. Tener fechas como tipo propio, en lugar de texto, permite restarlas, extraer componentes, remuestrear y seleccionar períodos escribiendo solo el año o el mes. Conviene ordenar el índice antes de hacer cortes por rango y definir la zona horaria cuando los datos vienen de distintos lugares. Es la base de todo el trabajo con series temporales en pandas.

**Ejemplo:** Pedir con loc un trimestre completo usando cadenas de año y mes.

**Cuidado:** Si la columna sigue siendo texto, el orden es alfabético y puede no coincidir con el cronológico.

**Clases:** [Clase 031 — Pandas: series de tiempo, resampling, rolling](../../classes/parte-0-prerrequisitos/031-pandas-series-de-tiempo-resampling-rolling/README.md)

**Términos asociados:** [`Timestamp`](t.md#t-timestamp) · [`DatetimeIndex`](d.md#t-datetimeindex) · [`pd.to_datetime`](p.md#t-pdtodatetime) · [Resampling](r.md#t-resampling)

**Contenidos asociados:** `pd.to_datetime` con errors='coerce'; DatetimeIndex y slicing por fecha; Resampling: 'D', 'W', 'ME', 'QE', 'YE', 'h'; Rolling windows; `shift` y `diff`; Timezones: localize → convert

**Fuentes de la clase 031:**

- VanderPlas, **cap. 3** § 3.12.
- [pandas Time Series user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/timeseries.html)

<a id="t-timestept"></a>

## Timestep (`t`)

Cada posición de la secuencia.

Es cada posición de una secuencia, indicada por t. Puede ser un instante en una serie, un token en un texto o un cuadro de audio. En cada uno hay un vector de características, y los modelos recurrentes procesan los pasos en orden actualizando su estado. El término no implica que el intervalo sea tiempo físico. Tener claras las dimensiones de lote, pasos y características evita muchos errores de forma.

**Cuidado:** En modelos de difusión, t refiere al nivel de ruido y no a una posición de la secuencia.

**Clases:** [Clase 135 — RNNs: neuronas recurrentes, BPTT](../../classes/parte-2-deep-learning/135-rnns-neuronas-recurrentes-bptt/README.md)

**Términos asociados:** [Secuencia](s.md#t-secuencia) · [Estado oculto (`h_t`)](e.md#t-estadoocultoht) · [Lookback (`L`)](l.md#t-lookbackl) · [`β_t`](simbolos.md#t-t)

**Fuentes de la clase 135:**

- Géron, **cap. 15** — *Recurrent Neural Networks*.
- Pascanu et al. (2013), *On the difficulty of training RNNs*.
- [Keras RNN guide](https://keras.io/guides/working_with_rnns/).

<a id="t-tipo"></a>

## Tipo

La clase de un valor: `int`, `str`, `list`.

Define qué clase de cosa es un valor y qué se puede hacer con él. Los números se suman aritméticamente, las cadenas se concatenan y las listas aceptan nuevos elementos. Muchos errores de principiante vienen de operar tipos distintos, por ejemplo con datos leídos como texto. Usá `type()` para inspeccionar y funciones como `int()` o `float()` para convertir cuando tenga sentido.

**Ejemplo:** Un valor leído de `input()` es `str`; hay que convertirlo antes de sumarlo como número.

**Cuidado:** Que `"2" + "3"` dé `"23"` y no `5`.

**Clases:** [Clase 013 — Type hints y mypy](../../classes/parte-0-prerrequisitos/013-type-hints-y-mypy/README.md)

**Términos asociados:** [Objeto](o.md#t-objeto) · [Variable](v.md#t-variable) · [Type hint](t.md#t-typehint) · [`dtype`](d.md#t-dtype)

**Contenidos asociados:** Sintaxis básica: `x: int`, `-> bool`; Tipos compuestos modernos (3.9+): `list[int]`; `Optional[X]` y `X; `Literal`, `TypedDict`, `Protocol`; `mypy`: instalar y correr; `reveal_type(x)` y `# type: ignore`; Cuándo SÍ y cuándo NO

**Fuentes de la clase 013:**

- Ramalho, *Fluent Python* 2e — cap. 8.
- [`typing` docs](https://docs.python.org/3.12/library/typing.html)
- [mypy docs](https://mypy.readthedocs.io/)
- [PEP 484 — Type Hints](https://peps.python.org/pep-0484/)
- [PEP 604 — `X | Y` syntax](https://peps.python.org/pep-0604/)

<a id="t-tn"></a>

## TN

Negativo real dejado como negativo.

Son los casos negativos que el modelo trató correctamente como negativos. Intervienen en accuracy, especificidad y FPR, pero no en precision ni en recall. Cuando la clase negativa domina, su cantidad enorme puede hacer que algunas métricas parezcan excelentes aunque se detecten mal los positivos. Tenelos en cuenta cuando importa no molestar a quien no corresponde, y mirá otras métricas cuando el interés está en la clase rara.

**Clases:** [Clase 063 — Métricas: confusion matrix, precision, recall, F1](../../classes/parte-1-machine-learning-clasico/063-metricas-confusion-matrix-precision-recall-f1/README.md)

**Términos asociados:** [TP / FP / TN / FN](t.md#t-tpfptnfn) · [Accuracy](a.md#t-accuracy) · [FPR](f.md#t-fpr) · [Curva Precision-Recall (PR)](c.md#t-curvaprecisionrecallpr)

**Contenidos asociados:** Confusion matrix (TP/FP/TN/FN); Precision = TP / (TP+FP); Recall = TP / (TP+FN); F1 y F-beta; `classification_report` y macro/weighted avg; Accuracy y por qué falla con clases desbalanceadas; Class imbalance: class_weight, SMOTE, threshold tuning

**Fuentes de la clase 063:**

- Géron, **cap. 3** — *Performance Measures*, *Confusion Matrix*, *Precision and Recall*, *The Precision/Recall Trade-off*.
- [scikit-learn — Classification metrics](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)
- [imbalanced-learn — User guide](https://imbalanced-learn.org/0.14/user_guide.html)
- [imbalanced-learn — SMOTE](https://imbalanced-learn.org/0.14/references/generated/imblearn.over_sampling.SMOTE.html)
- Chawla et al. (2002), *SMOTE: Synthetic Minority Over-sampling Technique*, JAIR 16.

<a id="t-token"></a>

## Token

Unidad que el modelo predice; acá, un carácter.

Es la unidad con la que trabaja un modelo de texto. Puede ser un carácter, una palabra o un fragmento de palabra, según el tokenizer; en un modelo de caracteres, cada letra es un token. El texto se convierte en identificadores y el modelo predice sobre ese conjunto. La cantidad de tokens determina el largo de contexto utilizado y suele definir el costo de procesamiento en modelos de lenguaje.

**Cuidado:** Un token no equivale necesariamente a una palabra, y distintos tokenizers parten el mismo texto de forma distinta.

**Clases:** [Clase 139 — Generación de texto char-RNN](../../classes/parte-2-deep-learning/139-generacion-de-texto-char-rnn/README.md) · [Clase 143 — Transformers: arquitectura, BERT, GPT (+ Flash Attention, RoPE, GQA)](../../classes/parte-2-deep-learning/143-transformers-arquitectura-bert-gpt/README.md)

**Términos asociados:** [Tokenizer](t.md#t-tokenizer) · [Vocabulario](v.md#t-vocabulario) · [Logits](l.md#t-logits) · [`input_ids`](i.md#t-inputids)

**Fuentes de la clase 139:**

- Géron, **cap. 16** — *Generating Shakespearean Text*.
- Karpathy (2015), *The Unreasonable Effectiveness of Recurrent Neural Networks* (blog).
- Holtzman et al. (2020), *The Curious Case of Neural Text Degeneration (nucleus sampling)*, ICLR.

<a id="t-tokenizer"></a>

## Tokenizer

Convierte texto en identificadores y viceversa.

Los modelos no leen texto: leen números. El tokenizer divide el texto en tokens según reglas y un vocabulario, y los convierte en identificadores; también hace el camino inverso. Además agrega tokens especiales y puede rellenar o truncar. En Hugging Face debés cargar el que corresponde al mismo checkpoint que el modelo, porque cada uno aprendió con su propia partición. AutoTokenizer facilita hacerlo.

**Cuidado:** Usar el tokenizer de otro modelo produce identificadores sin sentido para la red.

**Clases:** [Clase 145 — Hugging Face Transformers (uso práctico)](../../classes/parte-2-deep-learning/145-hugging-face-transformers-uso-practico/README.md)

**Términos asociados:** [Token](t.md#t-token) · [Vocabulario](v.md#t-vocabulario) · [`input_ids`](i.md#t-inputids) · [`attention_mask`](a.md#t-attentionmask)

**Fuentes de la clase 145:**

- [Hugging Face Transformers docs](https://huggingface.co/docs/transformers/v5.15.1/en/).
- [Hugging Face course](https://huggingface.co/learn/nlp-course) — el mejor recurso gratuito para empezar.
- Wolf et al. (2020), *Transformers: State-of-the-Art Natural Language Processing*, EMNLP demo.

<a id="t-tol"></a>

## `tol`

Mejora mínima para que cuente como mejora.

Fija cuándo un avance es tan pequeño que ya no justifica seguir. Si la métrica no mejora al menos ese margen respecto de la mejor registrada, la vuelta cuenta como sin progreso. En scikit-learn el mismo nombre aparece en distintos algoritmos como criterio de convergencia, con detalles propios. Subirlo detiene antes; bajarlo exige más iteraciones. Elegilo según la escala de la métrica o pérdida utilizada.

**Clases:** [Clase 074 — Early stopping](../../classes/parte-1-machine-learning-clasico/074-early-stopping/README.md)

**Términos asociados:** [Paciencia](p.md#t-paciencia) · [Early stopping](e.md#t-earlystopping) · [Mejor época](m.md#t-mejorepoca)

**Fuentes de la clase 074:**

- Géron, A. (2022). *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3ª ed.), cap. 4, sección "Early Stopping".
- scikit-learn docs: [`SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html) (parámetros `early_stopping`, `validation_fraction`, `n_iter_no_change`, `tol`).
- Prechelt, L. (1998). *Early Stopping — But When?* en *Neural Networks: Tricks of the Trade*.

<a id="t-tool"></a>

## Tool

Función que el modelo puede pedir que se ejecute.

Es una función que el modelo puede pedir que se ejecute, descrita con nombre, explicación y un esquema de parámetros. Resuelve una limitación: un LLM solo produce texto, y con herramientas puede consultar datos o actuar. El modelo devuelve el pedido con sus argumentos, tu programa lo valida, lo ejecuta y le devuelve el resultado. Usalas para información actual, cálculos exactos o acciones en otros sistemas, y escribí descripciones claras para que elija bien.

**Cuidado:** Los argumentos vienen del modelo: validalos y pedí confirmación para acciones irreversibles.

**Clases:** [Clase 153 — MCP (Model Context Protocol): herramientas y datos para LLMs](../../classes/parte-2-deep-learning/153-mcp-model-context-protocol/README.md)

**Términos asociados:** [Resource](r.md#t-resource) · [Server](s.md#t-server) · [Agente](a.md#t-agente) · [Observación](o.md#t-observacion)

**Fuentes de la clase 153:**

- [MCP spec](https://modelcontextprotocol.io/).
- [MCP servers official repo](https://github.com/modelcontextprotocol/servers).
- [fastmcp](https://github.com/jlowin/fastmcp).
- Anthropic blog (Nov 2024), *Introducing the Model Context Protocol*.

<a id="t-topk"></a>

## Top-K

Los K valores más altos o más bajos.

Es la pregunta habitual por los mejores o peores casos: productos más vendidos, errores más grandes, recomendaciones principales. Se puede resolver ordenando todo y cortando, o particionando para separar solo los K necesarios y luego ordenarlos, lo que rinde mejor con muchos datos y K chico. Decidí qué hacer con empates y excluí los valores faltantes antes. Definí antes qué significa mejor.

**Ejemplo:** Mostrar los 3 productos con más ventas usando sus índices para recuperar los nombres.

**Cuidado:** Tomar el principio de un orden ascendente cuando querías los más altos.

**Clases:** [Clase 019 — NumPy: ordenamiento y búsqueda](../../classes/parte-0-prerrequisitos/019-numpy-ordenamiento-y-busqueda/README.md)

**Términos asociados:** [`np.partition`](n.md#t-nppartition) · [`argsort`](a.md#t-argsort) · [Partición](p.md#t-particion)

**Contenidos asociados:** `np.sort` vs `arr.sort()`; `argsort`: el truco del top-K; Ordenamiento por eje; `np.partition` para top-K; `np.searchsorted` — binaria O(log n); `np.unique`

**Fuentes de la clase 019:**

- VanderPlas, **cap. 2** § 2.8.
- [NumPy sorting reference](https://numpy.org/doc/2.4/reference/routines.sort.html)

<a id="t-topkconfusiones"></a>

## Top-k confusiones

Los `k` pares `(i, j)` con `i != j` ordenados por `C_norm[i,j]` descendente. Son la lista priorizada de qué atacar primero.

Convierte una matriz grande en una lista corta de prioridades. Tomás las celdas fuera de la diagonal, que representan errores entre una clase real y otra predicha, las ordenás por su proporción normalizada y te quedás con las primeras. Usalo especialmente con muchas clases. Antes de decidir, considerá también la frecuencia y la gravedad: una proporción alta sobre muy pocos casos puede importar menos que otra moderada pero muy costosa.

**Clases:** [Clase 068 — Análisis de errores](../../classes/parte-1-machine-learning-clasico/068-analisis-de-errores/README.md)

**Términos asociados:** [Confusion matrix normalizada por fila](c.md#t-confusionmatrixnormalizadaporfila) · [Error analysis loop](e.md#t-erroranalysisloop) · [Error rate por clase](e.md#t-errorrateporclase)

**Contenidos asociados:** Confusion matrix cruda vs normalizada por fila; Off-diagonals: qué clase se confunde con cuál; Inspección visual de hard examples; Slice analysis (error por subgrupo); Data-centric AI: cuándo arreglar datos; Error analysis loop

**Fuentes de la clase 068:**

- Géron, *Hands-On ML*, **cap. 3** § "Error Analysis".
- Andrew Ng — [A Chat with Andrew on MLOps: From Model-centric to Data-centric AI](https://www.youtube.com/watch?v=06-AZXmwHjo).
- [scikit-learn — `confusion_matrix` y `ConfusionMatrixDisplay`](https://scikit-learn.org/1.8/modules/model_evaluation.html#confusion-matrix).
- [scikit-learn — `cross_val_predict`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_predict.html).

<a id="t-topn"></a>

## Top-N

Los `N` ítems con mayor puntaje que el usuario todavía no vio.

Es la salida habitual de un recomendador: puntuás los ítems, excluís los que la persona ya consumió, ordenás de mayor a menor y entregás los primeros N. Lo que importa es qué quedó arriba, no el valor exacto del puntaje, por eso se evalúa con métricas de ranking. Compará siempre contra recomendar lo popular, que es una vara simple y a veces difícil de superar.

**Cuidado:** Si no excluís lo visto en entrenamiento, ocupa lugares que no pueden contar como acierto.

**Clases:** [Clase 216 — Filtrado colaborativo: user-based e item-based](../../classes/parte-6-sistemas-de-recomendacion/216-filtrado-colaborativo-user-based-e-item-based/README.md)

**Términos asociados:** [Hit rate@10](h.md#t-hitrate10) · [`@k`](simbolos.md#t-k) · [Similitud](s.md#t-similitud) · [NDCG](n.md#t-ndcg)

**Contenidos asociados:** Matriz usuario-item: dense vs sparse; Similitud coseno, Pearson, Jaccard; User-based kNN; Item-based kNN; Implicit vs explicit feedback; Mean centering

**Fuentes de la clase 216:**

- Aggarwal, C. *Recommender Systems: The Textbook* (Springer, 2016), **cap. 2** — *Neighborhood-Based Collaborative Filtering*.
- Linden, G., Smith, B., York, J. *Amazon.com Recommendations: Item-to-Item Collaborative Filtering* (IEEE Internet Computing, 2003) — el paper fundacional.
- [MovieLens datasets](https://grouplens.org/datasets/movielens/).
- [`sklearn.metrics.pairwise.cosine_similarity`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html) — con `dense_output=False` para sparse.
- *Programming Collective Intelligence* (Segaran, 2007) — introducción accesible.

<a id="t-topicyparticion"></a>

## Topic y partición

Un log con nombre, dividido en varios logs ordenados.

Organizan los mensajes en sistemas como Kafka. Un topic es un registro con nombre al que solo se agrega; se divide en particiones para repartir carga y permitir lectura en paralelo. La clave del mensaje decide la partición, y el orden se garantiza dentro de cada una, no entre ellas. En un grupo de consumidores cada partición la lee uno solo, así que su número limita el paralelismo.

**Ejemplo:** Usar el id de usuario como clave mantiene en orden sus eventos.

**Cuidado:** Cambiar la cantidad de particiones altera a cuál va cada clave.

**Clases:** [Clase 213 — Streaming intro: Kafka, Kinesis](../../classes/parte-5-ingenieria-de-datos/213-streaming-intro-kafka-kinesis/README.md)

**Términos asociados:** [Offset](o.md#t-offset) · [Evento](e.md#t-evento) · [Shard](s.md#t-shard) · [Particionado](p.md#t-particionado)

**Contenidos asociados:** Batch vs streaming — el espectro real; Kafka model: topic, partition, offset; Producer: keys, acks, idempotence; Consumer groups + rebalancing; Delivery semantics: at-most/at-least/exactly-once; Kinesis comparison

**Fuentes de la clase 213:**

- Narkhede, Shapira, Palino *Kafka: The Definitive Guide* (O'Reilly, 2ª ed., 2021).
- [Kafka docs](https://kafka.apache.org/documentation/) — *Quickstart*, *Producer/Consumer configs*.
- [Confluent Cloud free tier](https://www.confluent.io/confluent-cloud/tryfree/).
- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 7**.
- [Awesome Kafka](https://github.com/monksy/awesome-kafka).

<a id="t-tp"></a>

## TP

Positivo real que el modelo detectó.

Cuenta los casos que eran positivos y el modelo identificó como tales: por ejemplo, un fraude real marcado como fraude. Es el numerador tanto de precision como de recall, que difieren en contra qué lo comparan. Miralo en números absolutos cuando importa cuánto valor se capturó. Un conteo alto no basta para juzgar el modelo, porque marcar todo como positivo también lo maximiza, a costa de muchas falsas alarmas.

**Clases:** [Clase 063 — Métricas: confusion matrix, precision, recall, F1](../../classes/parte-1-machine-learning-clasico/063-metricas-confusion-matrix-precision-recall-f1/README.md)

**Términos asociados:** [TP / FP / TN / FN](t.md#t-tpfptnfn) · [Precision](p.md#t-precision) · [Recall](r.md#t-recall) · [FP](f.md#t-fp)

**Contenidos asociados:** Confusion matrix (TP/FP/TN/FN); Precision = TP / (TP+FP); Recall = TP / (TP+FN); F1 y F-beta; `classification_report` y macro/weighted avg; Accuracy y por qué falla con clases desbalanceadas; Class imbalance: class_weight, SMOTE, threshold tuning

**Fuentes de la clase 063:**

- Géron, **cap. 3** — *Performance Measures*, *Confusion Matrix*, *Precision and Recall*, *The Precision/Recall Trade-off*.
- [scikit-learn — Classification metrics](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)
- [imbalanced-learn — User guide](https://imbalanced-learn.org/0.14/user_guide.html)
- [imbalanced-learn — SMOTE](https://imbalanced-learn.org/0.14/references/generated/imblearn.over_sampling.SMOTE.html)
- Chawla et al. (2002), *SMOTE: Synthetic Minority Over-sampling Technique*, JAIR 16.

<a id="t-tpfptnfn"></a>

## TP / FP / TN / FN

**True Positive**: positivo real predicho positivo. **False Positive**: negativo real predicho positivo (error tipo I). **True Negative**: negativo real predicho negativo. **False Negative**: positivo real predicho negativo (error tipo II). Toda métrica binaria se deriva de estos cuatro.

Descompone los resultados de una clasificación binaria en cuatro casos, según lo que pasó realmente y lo que dijo el modelo: aciertos positivos, falsas alarmas, aciertos negativos y positivos perdidos. A partir de esos conteos se construyen accuracy, precision, recall, F1 y las tasas de la curva ROC. Usalos para traducir una métrica a consecuencias concretas y asignar un costo distinto a cada tipo de error.

**Clases:** [Clase 063 — Métricas: confusion matrix, precision, recall, F1](../../classes/parte-1-machine-learning-clasico/063-metricas-confusion-matrix-precision-recall-f1/README.md)

**Términos asociados:** [Confusion matrix](c.md#t-confusionmatrix) · [TP](t.md#t-tp) · [FP](f.md#t-fp) · [FN](f.md#t-fn) · [TN](t.md#t-tn)

**Contenidos asociados:** Confusion matrix (TP/FP/TN/FN); Precision = TP / (TP+FP); Recall = TP / (TP+FN); F1 y F-beta; `classification_report` y macro/weighted avg; Accuracy y por qué falla con clases desbalanceadas; Class imbalance: class_weight, SMOTE, threshold tuning

**Fuentes de la clase 063:**

- Géron, **cap. 3** — *Performance Measures*, *Confusion Matrix*, *Precision and Recall*, *The Precision/Recall Trade-off*.
- [scikit-learn — Classification metrics](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)
- [imbalanced-learn — User guide](https://imbalanced-learn.org/0.14/user_guide.html)
- [imbalanced-learn — SMOTE](https://imbalanced-learn.org/0.14/references/generated/imblearn.over_sampling.SMOTE.html)
- Chawla et al. (2002), *SMOTE: Synthetic Minority Over-sampling Technique*, JAIR 16.

<a id="t-tpr"></a>

## TPR

De los positivos reales, la fracción que el modelo detecta.

Contesta qué proporción de los casos que querías detectar realmente detectaste. Se calcula como verdaderos positivos sobre todos los positivos reales, es decir TP dividido TP más FN. Es lo mismo que recall o sensibilidad. Miralo cuando dejar pasar un positivo es costoso, como una enfermedad o un fraude, y comparalo entre subgrupos para ver si el modelo protege a todos por igual. Solo no basta: marcar todo como positivo lo lleva al máximo.

**Clases:** [Clase 060 — Model Cards y Responsible ML](../../classes/parte-1-machine-learning-clasico/060-model-cards-y-responsible-ml/README.md)

**Términos asociados:** [TPR (recall)](t.md#t-tprrecall) · [Recall](r.md#t-recall) · [FPR](f.md#t-fpr) · [Curva ROC](c.md#t-curvaroc)

**Fuentes de la clase 060:**

- Mitchell, M., et al. (2018), *Model Cards for Model Reporting*, FAT* 2019.
- Gebru, T., et al. (2018), *Datasheets for Datasets*, CACM 2021.
- EU AI Act texto completo: <https://artificialintelligenceact.eu/>.
- NIST AI Risk Management Framework: <https://www.nist.gov/itl/ai-risk-management-framework>.
- HuggingFace Model Cards: <https://huggingface.co/docs/hub/model-cards>.

<a id="t-tprrecall"></a>

## TPR (recall)

De los positivos reales, qué fracción marqué.

Es la fracción de positivos verdaderos que el modelo marcó, con el nombre que usa la curva ROC y el que usa la evaluación de clasificadores. Calculalo como TP sobre todos los positivos reales. Usalo para fijar cuánta cobertura necesitás, por ejemplo al elegir el umbral de una alerta. Subirlo suele implicar aceptar más falsas alarmas, así que acordá también un límite de FPR o un mínimo de precision.

**Clases:** [Clase 066 — Curva ROC y AUC](../../classes/parte-1-machine-learning-clasico/066-curva-roc-y-auc/README.md)

**Términos asociados:** [Recall](r.md#t-recall) · [TPR](t.md#t-tpr) · [TPR (True Positive Rate / Recall / Sensibilidad)](t.md#t-tprtruepositiveraterecallsensibilidad) · [FPR](f.md#t-fpr)

**Contenidos asociados:** TPR (recall) y FPR; Curva ROC con `roc_curve`; AUC con `roc_auc_score`; Diagonal de azar y modelo perfecto; ROC vs Precision-Recall; Comparación de modelos

**Fuentes de la clase 066:**

- Géron, **cap. 3** § *The ROC Curve* y § *Precision/Recall Trade-off*.
- [scikit-learn — `roc_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_curve.html)
- [scikit-learn — `roc_auc_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_auc_score.html)
- [scikit-learn — *Precision-Recall vs ROC*](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)
- Saito & Rehmsmeier (2015), *The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets*.

<a id="t-tprtruepositiveraterecallsensibilidad"></a>

## TPR (True Positive Rate / Recall / Sensibilidad)

Proporción de positivos reales correctamente detectados. `TPR = TP / (TP + FN)`. Es el eje Y de ROC.

Distintas disciplinas llaman de formas diferentes a la misma pregunta: de los positivos reales, cuántos se detectaron. Se calcula como TP sobre TP más FN y forma el eje vertical de la curva ROC. Usalo para evaluar la capacidad de detección en medicina, fraude o alertas, y para comparar grupos. Interpretalo siempre junto al FPR o la precision, porque se puede elevar simplemente marcando más casos.

**Clases:** [Clase 066 — Curva ROC y AUC](../../classes/parte-1-machine-learning-clasico/066-curva-roc-y-auc/README.md)

**Términos asociados:** [TPR](t.md#t-tpr) · [TPR (recall)](t.md#t-tprrecall) · [FPR (False Positive Rate)](f.md#t-fprfalsepositiverate) · [Curva ROC (Receiver Operating Characteristic)](c.md#t-curvarocreceiveroperatingcharacteristic)

**Contenidos asociados:** TPR (recall) y FPR; Curva ROC con `roc_curve`; AUC con `roc_auc_score`; Diagonal de azar y modelo perfecto; ROC vs Precision-Recall; Comparación de modelos

**Fuentes de la clase 066:**

- Géron, **cap. 3** § *The ROC Curve* y § *Precision/Recall Trade-off*.
- [scikit-learn — `roc_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_curve.html)
- [scikit-learn — `roc_auc_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_auc_score.html)
- [scikit-learn — *Precision-Recall vs ROC*](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)
- Saito & Rehmsmeier (2015), *The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets*.

<a id="t-tprfpr"></a>

## TPR / FPR

De los positivos (o negativos) reales, qué fracción recibe un sí.

La tasa de verdaderos positivos es la fracción de positivos reales que reciben un sí; la de falsos positivos, la fracción de negativos reales que lo reciben. En equidad se comparan entre grupos: igualdad de oportunidades exige igualar la primera y equalized odds ambas. Mirá la que se relaciona con el daño: negar a quien merecía o marcar a quien no correspondía.

**Ejemplo:** Aprobar a 40 de 60 positivos es una tasa de verdaderos positivos de 0,67.

**Cuidado:** Requieren etiquetas confiables y suficientes casos por grupo.

**Clases:** [Clase 224 — Métricas de fairness: demographic parity, equalized odds, calibration](../../classes/parte-7-etica-fairness-privacidad/224-metricas-de-fairness-demographic-parity-equalized-odds-calibration/README.md)

**Términos asociados:** [TPR](t.md#t-tpr) · [FPR](f.md#t-fpr) · [PPV](p.md#t-ppv) · [Tasa base](t.md#t-tasabase) · [TPR (recall)](t.md#t-tprrecall)

**Contenidos asociados:** Atributo protegido A y notación Y / Ŷ / Ŝ; Demographic parity (statistical parity); Equal opportunity y equalized odds (Hardt 2016); Calibration por grupo (Chouldechova 2017); Teorema de imposibilidad (KMR / Chouldechova 2017); Post-processing: threshold por grupo

**Fuentes de la clase 224:**

- Hardt, M., Price, E., Srebro, N. *Equality of Opportunity in Supervised Learning*, NeurIPS 2016. https://arxiv.org/abs/1610.02413
- Chouldechova, A. *Fair prediction with disparate impact: A study of bias in recidivism prediction instruments*, Big Data 2017. https://arxiv.org/abs/1610.07524
- Kleinberg, J., Mullainathan, S., Raghavan, M. *Inherent Trade-Offs in the Fair Determination of Risk Scores*, ITCS 2017. https://arxiv.org/abs/1609.05807
- Barocas, S., Hardt, M., Narayanan, A. *Fairness and Machine Learning* (fairmlbook.org), **cap. 3** — *Classification*.
- [`fairlearn` documentation](https://fairlearn.org/) — Microsoft, MIT license.
- [`AIF360` documentation](https://aif360.res.ibm.com/) — IBM, Apache 2.0.

<a id="t-traceback"></a>

## Traceback

El informe que muestra por dónde pasó el error.

Es la pista principal para entender un fallo. Lista la cadena de llamadas que llevó al error, con archivo y línea, y termina con el tipo de excepción y su mensaje. Conviene leerlo desde abajo: primero qué pasó y después subir hasta la primera línea que pertenezca a tu código. Copialo completo al pedir ayuda. Si hay excepciones encadenadas, revisá también la causa original.

**Ejemplo:** La última línea dice `KeyError: 'precio'` y más arriba aparece la línea de tu script que pidió esa clave.

**Cuidado:** Mirar solo la primera línea y buscar el problema en el lugar equivocado.

**Clases:** [Clase 009 — Manejo de excepciones y context managers](../../classes/parte-0-prerrequisitos/009-manejo-de-excepciones-y-context-managers/README.md)

**Términos asociados:** [Excepción](e.md#t-excepcion) · [pdb / `%debug`](p.md#t-pdbdebug) · [Log](l.md#t-log)

**Contenidos asociados:** Jerarquía de excepciones built-in; `try/except/else/finally`; Capturar específico, no genérico; Excepciones propias; Context managers: protocolo `__enter__`/`__exit__`; `@contextmanager` de `contextlib`

**Fuentes de la clase 009:**

- [Python Tutorial — Errors and Exceptions](https://docs.python.org/3.12/tutorial/errors.html)
- Ramalho, *Fluent Python* 2e — cap. 18 *Context Managers and else Blocks*.
- [`contextlib` docs](https://docs.python.org/3.12/library/contextlib.html)

<a id="t-tracing"></a>

## Tracing

Ejecutar la función Python para construir el grafo.

Ejecutar operación por operación en Python tiene sobrecarga y dificulta optimizar. Con tf.function, TensorFlow ejecuta tu función una vez con tensores simbólicos para registrar sus operaciones y construir un grafo, que luego reutiliza. JAX hace algo parecido al compilar con jit. Eso acelera llamadas repetidas, pero el código Python común corre solo durante el trazado. Para mensajes o aleatoriedad en cada ejecución usá las operaciones de la librería.

**Ejemplo:** Un print dentro de la función aparece al trazar y no en las llamadas siguientes que reutilizan el grafo.

**Clases:** [Clase 120 — Funciones y grafos (autograph)](../../classes/parte-2-deep-learning/120-funciones-y-grafos-autograph/README.md) · [Clase 173 — JAX y Flax: el stack moderno de Google para DL](../../classes/parte-2-deep-learning/173-jax-flax-fundamentos/README.md)

**Términos asociados:** [Retracing](r.md#t-retracing) · [AutoGraph](a.md#t-autograph) · [Grafo](g.md#t-grafo) · [Tensor simbólico](t.md#t-tensorsimbolico) · [`jit`](j.md#t-jit)

**Fuentes de la clase 120:**

- Géron, **cap. 12** — *TF Functions and Graphs*.
- [TF — Better performance with tf.function](https://www.tensorflow.org/guide/function).
- [TF — AutoGraph](https://www.tensorflow.org/guide/autograph).

<a id="t-tradeofflegibilidadvside"></a>

## Trade-off legibilidad vs IDE

Query strings: más legibles para humanos. Filtros tradicionales: autocomplete del IDE, type checking. Elige según contexto.

Elegir entre expresiones en texto y código Python normal implica un equilibrio. Las cadenas de query se leen casi como una frase, pero el editor no autocompleta los nombres ni detecta errores tipográficos hasta ejecutar. Las máscaras tradicionales son más verbosas, aunque las herramientas las analizan mejor y son fáciles de depurar por partes. Decidí según quién va a mantener el código y cuán compleja es la condición.

**Ejemplo:** Un filtro exploratorio en un notebook puede ir con query; una regla central de un pipeline quizá convenga como máscara probada.

**Clases:** [Clase 032 — Pandas: eval y query](../../classes/parte-0-prerrequisitos/032-pandas-eval-y-query/README.md)

**Términos asociados:** [`df.query()`](d.md#t-dfquery) · [Máscara booleana](m.md#t-mascarabooleana) · [Linter](l.md#t-linter) · [Type hint](t.md#t-typehint)

**Contenidos asociados:** `df.query` — sintaxis tipo SQL; `df.eval` — expresiones aritméticas; Variables locales con `@`; `numexpr` para speedup; Trade-off: legibilidad vs introspección IDE

**Fuentes de la clase 032:**

- VanderPlas, **cap. 3** § 3.13.
- [pandas eval/query docs](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/enhancingperf.html)
- [`numexpr` project](https://numexpr.readthedocs.io/)

<a id="t-trafficsplit"></a>

## Traffic split

Qué porcentaje de pedidos recibe cada versión desplegada.

Es el porcentaje de pedidos que recibe cada versión desplegada en un mismo endpoint. Permite probar una versión nueva con una fracción chica del tráfico y aumentarla si se comporta bien, o volver atrás sin cambiar los clientes. Usalo para despliegues graduales y de bajo riesgo. Antes de empezar definí qué métricas vigilar y qué valor obliga a revertir. Subilo por etapas, no de golpe.

**Ejemplo:** Mandar una porción pequeña a la versión nueva y el resto a la estable.

**Cuidado:** Con poco tráfico los problemas raros tardan en aparecer, y sin una asignación diseñada no equivale a un experimento A/B riguroso.

**Clases:** [Clase 168 — Despliegue en Vertex AI](../../classes/parte-2-deep-learning/168-despliegue-en-vertex-ai/README.md)

**Términos asociados:** [Réplica](r.md#t-replica) · [Model Registry](m.md#t-modelregistry) · [Control (A) y variante (B)](c.md#t-controlayvarianteb)

**Fuentes de la clase 168:**

- Géron, **cap. 19** — *Deploying a Model to Vertex AI*.
- [Vertex AI docs](https://cloud.google.com/vertex-ai/docs).
- [SageMaker docs](https://docs.aws.amazon.com/sagemaker/).
- [Modal](https://modal.com/), [Replicate](https://replicate.com/).

<a id="t-train"></a>

## Train

Datos con los que el modelo aprende sus parámetros.

Es la porción de datos con la que el modelo ajusta sus parámetros y con la que se calculan las estadísticas de preprocesamiento. Debe ser representativa del uso esperado. El rendimiento sobre ella indica cuánto logró ajustarse, no cuánto generaliza. Mantenela separada de validación y prueba, y aplicá cualquier técnica de balanceo o imputación aprendida solo aquí. Si hay duplicados o registros del mismo individuo en varias particiones, revisá la separación.

**Ejemplo:** Ajustar el escalador y el modelo con `X_train` y aplicar ambos a `X_val`.

**Cuidado:** Un puntaje perfecto en train suele ser motivo de revisión.

**Clases:** [Clase 052 — Testing, validación, hyperparameter tuning, no free lunch theorem](../../classes/parte-1-machine-learning-clasico/052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem/README.md)

**Términos asociados:** [Test](t.md#t-test) · [Validación](v.md#t-validacion) · [Train / validation / test split](t.md#t-trainvalidationtestsplit) · [Error de train](e.md#t-errordetrain)

**Contenidos asociados:** Train / validation / test split; `KFold` y `StratifiedKFold`; `cross_val_score` y `cross_validate`; `GridSearchCV` vs `RandomizedSearchCV`; Pipeline + CV (evitar leakage del scaler); No free lunch theorem

**Fuentes de la clase 052:**

- Géron, *Hands-On ML*, **cap. 2** — End-to-End ML Project (sección "Better Evaluation Using Cross-Validation").
- [sklearn — Cross-validation user guide](https://scikit-learn.org/1.8/modules/cross_validation.html)
- [sklearn — `TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
- [sklearn — `GridSearchCV` / `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/grid_search.html)
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
- Wolpert (1996), *The Lack of A Priori Distinctions Between Learning Algorithms*.

<a id="t-trainvalidationtestsplit"></a>

## Train / validation / test split

Train entrena, validation tunea hiperparámetros, test se mira **una sola vez al final**. Proporciones típicas: 60/20/20 o 70/15/15. En CV el val se reemplaza por los K folds, pero el test queda igualmente intocable.

Separa los datos según su función para obtener una evaluación creíble: una parte para ajustar, otra para elegir entre opciones y otra para estimar el resultado final. Las proporciones dependen de la cantidad de datos y de cuánta precisión necesitás. Separá antes de explorar a fondo o preprocesar. Con tiempo o grupos, la división debe respetarlos. Con pocos datos, la validación cruzada reemplaza la partición fija de validación.

**Ejemplo:** Dos llamadas sucesivas a `train_test_split` producen las tres partes.

**Cuidado:** Si usás el test para decidir cambios, deja de ser una prueba independiente.

**Clases:** [Clase 052 — Testing, validación, hyperparameter tuning, no free lunch theorem](../../classes/parte-1-machine-learning-clasico/052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem/README.md)

**Términos asociados:** [Train](t.md#t-train) · [Validación](v.md#t-validacion) · [Test](t.md#t-test) · [Cross-validation (CV)](c.md#t-crossvalidationcv)

**Contenidos asociados:** Train / validation / test split; `KFold` y `StratifiedKFold`; `cross_val_score` y `cross_validate`; `GridSearchCV` vs `RandomizedSearchCV`; Pipeline + CV (evitar leakage del scaler); No free lunch theorem

**Fuentes de la clase 052:**

- Géron, *Hands-On ML*, **cap. 2** — End-to-End ML Project (sección "Better Evaluation Using Cross-Validation").
- [sklearn — Cross-validation user guide](https://scikit-learn.org/1.8/modules/cross_validation.html)
- [sklearn — `TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
- [sklearn — `GridSearchCV` / `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/grid_search.html)
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
- Wolpert (1996), *The Lack of A Priori Distinctions Between Learning Algorithms*.

<a id="t-trainserveskew"></a>

## Train-serve skew

Entrenar con una transformación y servir con otra.

Es la diferencia entre cómo se preparan los datos al entrenar y al servir el modelo. Aunque el modelo sea correcto, recibe entradas que no se parecen a las que aprendió y su desempeño cae, a menudo sin errores visibles. Surge al reimplementar transformaciones en otro lenguaje o usar estadísticas distintas. Se previene compartiendo un único código de preprocesamiento o incluyéndolo dentro del modelo exportado.

**Ejemplo:** Entrenar con píxeles escalados y enviar en producción los valores originales.

**Clases:** [Clase 126 — Keras preprocessing layers](../../classes/parte-2-deep-learning/126-keras-preprocessing-layers/README.md)

**Términos asociados:** [Preprocesamiento](p.md#t-preprocesamiento) · [Data drift](d.md#t-datadrift) · [Offline store](o.md#t-offlinestore) · [Online store](o.md#t-onlinestore)

**Fuentes de la clase 126:**

- Géron, **cap. 13** — *Preprocessing Data with Keras Preprocessing Layers*.
- [Keras — Preprocessing layers](https://keras.io/api/layers/preprocessing_layers/).
- [Keras — Working with preprocessing layers](https://keras.io/guides/preprocessing_layers/).

<a id="t-trainstep"></a>

## `train_step`

Lo que `fit` hace con cada batch.

En Keras, fit se encarga del bucle, y train_step es el método que define qué pasa con cada lote: pasada hacia adelante, pérdida, gradientes, actualización y métricas. Sobrescribirlo te permite cambiar la lógica de entrenamiento, por ejemplo con varias pérdidas o dos modelos, sin perder callbacks ni el resto de fit. Es la opción intermedia entre usar fit tal cual y escribir un bucle completo a mano.

**Cuidado:** Al sobrescribirlo tenés que actualizar y devolver las métricas, y el código depende de la versión y backend de Keras.

**Clases:** [Clase 119 — Losses, métricas, capas, modelos custom](../../classes/parte-2-deep-learning/119-losses-metricas-capas-modelos-custom/README.md)

**Términos asociados:** [Step](s.md#t-step) · [Forward](f.md#t-forward) · [Backward](b.md#t-backward) · [Trainer](t.md#t-trainer) · [Stateful](s.md#t-stateful)

**Fuentes de la clase 119:**

- Géron, **cap. 12** — *Custom Loss Functions, Metrics, Layers and Models*.
- Lin et al. (2017), *Focal Loss for Dense Object Detection*, ICCV.
- [Keras — Making new layers and models](https://keras.io/guides/making_new_layers_and_models_via_subclassing/).
- [Keras — Customize what happens in `fit()`](https://keras.io/guides/customizing_what_happens_in_fit/).

<a id="t-trainable"></a>

## Trainable

Tu función de entrenamiento, que recibe una configuración.

En Ray Tune, el trainable es tu código de entrenamiento envuelto de forma que el sistema pueda ejecutarlo muchas veces. Recibe una configuración de hiperparámetros, entrena y reporta métricas intermedias o finales. Tune lanza distintas copias como trials y usa esos reportes para compararlas o detenerlas. Puede ser una función o una clase. Informá resultados periódicamente si querés que un scheduler recorte las malas.

**Cuidado:** Si solo reporta al final, no hay oportunidad de detener antes una configuración mala.

**Clases:** [Clase 106 — Ray Tune: HPO distribuido y a escala](../../classes/parte-2-deep-learning/106-ray-tune-hpo-distribuido/README.md)

**Términos asociados:** [Trial](t.md#t-trial) · [Scheduler](s.md#t-scheduler) · [Recurso](r.md#t-recurso) · [Espacio de búsqueda](e.md#t-espaciodebusqueda)

**Fuentes de la clase 106:**

- Liaw et al. (2018), *Tune: A Research Platform for Distributed Model Selection and Training*.
- Li et al. (2018), *ASHA*.
- Jaderberg et al. (2017), *Population Based Training*, DeepMind.
- [Ray Tune docs](https://docs.ray.io/en/releases-2.57.0/tune/index.html).

<a id="t-trainer"></a>

## Trainer

Objeto que ejecuta el ciclo de entrenamiento.

Es el componente que orquesta el entrenamiento por vos: recorre épocas y lotes, ejecuta backward y el optimizador, maneja dispositivos, precisión mixta, validación, logs y checkpoints. En PyTorch Lightning le pasás un módulo y los datos; en Hugging Face, el modelo, los argumentos y los datasets. Te conviene cuando querés escalar o estandarizar proyectos sin reescribir el bucle. Si necesitás control muy particular, podés personalizar sus pasos.

**Cuidado:** Revisá los valores por defecto, como límites de épocas y uso de dispositivos.

**Clases:** [Clase 123 — PyTorch Lightning: Trainer, callbacks, distributed](../../classes/parte-2-deep-learning/123-pytorch-lightning-trainer-distribuido/README.md)

**Términos asociados:** [Boilerplate](b.md#t-boilerplate) · [DDP](d.md#t-ddp) · [`train_step`](t.md#t-trainstep) · [Checkpoint](c.md#t-checkpoint)

**Fuentes de la clase 123:**

- [Lightning docs](https://lightning.ai/docs/pytorch/2.5.6/).
- Falcon et al. (2019), *PyTorch Lightning*.
- W&B: <https://wandb.ai/>.

<a id="t-transaccion"></a>

## Transacción

Grupo de cambios que se confirman juntos o se descartan.

Evita que una operación de varios pasos quede a medias. Los cambios se agrupan y solo se vuelven permanentes al confirmar con `commit`; si algo falla, `rollback` los descarta. El caso típico es mover un saldo: restar y sumar deben ocurrir juntos. Usalas siempre que varias escrituras dependan entre sí, y mantenelas cortas para no bloquear a otros. En `sqlite3`, usar la conexión como contexto confirma si todo salió bien y revierte ante una excepción.

**Ejemplo:** `with con: con.execute("INSERT INTO ordenes (monto) VALUES (?)", (10,))`

**Cuidado:** Olvidar el `commit` puede hacer que los cambios se pierdan al cerrar, según la configuración del driver.

**Clases:** [Clase 045 — SQL desde Python: sqlite3, SQLAlchemy, DuckDB](../../classes/parte-0-prerrequisitos/045-sql-desde-python-sqlite3-sqlalchemy-duckdb/README.md)

**Términos asociados:** [Conexión](c.md#t-conexion) · [Cursor](c.md#t-cursor) · [`sqlite3` (stdlib)](s.md#t-sqlite3stdlib)

**Contenidos asociados:** `sqlite3` stdlib: connect, cursor, fetchall; Placeholders `?` y `:nombre`; SQLAlchemy `create_engine('postgresql://...')`; `pd.read_sql` y `df.to_sql`; DuckDB: SQL sobre DataFrames y archivos; Cuándo cada uno

**Fuentes de la clase 045:**

- [Python `sqlite3` docs](https://docs.python.org/3.12/library/sqlite3.html)
- [SQLAlchemy tutorial](https://docs.sqlalchemy.org/en/20/tutorial/)
- [DuckDB Python API](https://duckdb.org/docs/api/python/overview)
- [OWASP — SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

<a id="t-transform"></a>

## `transform`

Aplica función por grupo PERO mantiene la shape original (broadcastea resultado a cada fila). Ideal para z-score por grupo, imputación por grupo, ratios.

Calcula algo por grupo y lo devuelve repetido o ajustado para cada fila original, con el mismo index. Así podés comparar cada registro contra su propio grupo sin hacer una unión posterior. Sirve para proporciones dentro de una categoría, centrado, estandarización o relleno de faltantes con un estadístico del grupo. El resultado puede asignarse directamente como columna nueva. La función debe devolver un valor por grupo o tantos como filas tenga el grupo.

**Ejemplo:** Calcular qué parte del total de su sucursal representa cada venta.

**Cuidado:** Si usás estadísticos de todo el conjunto antes de separar entrenamiento y prueba, hay fuga de información.

**Clases:** [Clase 028 — Pandas: groupby (split-apply-combine)](../../classes/parte-0-prerrequisitos/028-pandas-groupby-split-apply-combine/README.md)

**Términos asociados:** [`agg` (= aggregate)](a.md#t-aggaggregate) · [Split-apply-combine](s.md#t-splitapplycombine) · [Imputación](i.md#t-imputacion) · [Estandarizar](e.md#t-estandarizar)

**Contenidos asociados:** Split-apply-combine: el patrón; `agg` (= aggregate); `transform`; `filter`; `apply`: el más flexible, el más lento; Múltiples columnas de agrupación

**Fuentes de la clase 028:**

- VanderPlas, **cap. 3** § 3.9.
- [pandas groupby user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/groupby.html)
- Wickham, ["The split-apply-combine strategy for data analysis"](https://www.jstatsoft.org/article/view/v040i01) (J Stat Software, 2011).

<a id="t-transformacion"></a>

## Transformación

Función que recibe una función y devuelve otra.

Es una función que recibe una función y devuelve otra con nuevas propiedades. En JAX, grad deriva, vmap vectoriza y jit compila, y las tres se pueden componer. Así escribís la lógica simple una sola vez y agregás capacidades sin reescribirla. En otros contextos, como el procesamiento distribuido de datos, la palabra nombra una operación que define un conjunto de datos nuevo a partir de otro.

**Cuidado:** En JAX las transformaciones suponen funciones puras.

**Clases:** [Clase 173 — JAX y Flax: el stack moderno de Google para DL](../../classes/parte-2-deep-learning/173-jax-flax-fundamentos/README.md) · [Clase 210 — PySpark para datasets grandes](../../classes/parte-5-ingenieria-de-datos/210-pyspark-para-datasets-grandes/README.md)

**Términos asociados:** [Función pura](f.md#t-funcionpura) · [`grad`](g.md#t-grad) · [`vmap`](v.md#t-vmap) · [`jit`](j.md#t-jit)

**Fuentes de la clase 173:**

- [JAX docs](https://jax.readthedocs.io/).
- [Flax docs](https://flax.readthedocs.io/).
- [Optax docs](https://optax.readthedocs.io/).
- Bradbury et al. (2018), *JAX: composable transformations of Python+NumPy programs*.
- [MaxText](https://github.com/google/maxtext) — LLM training en JAX.

<a id="t-transpuestat"></a>

## Transpuesta (`.T`)

La matriz con filas y columnas intercambiadas.

Intercambia filas por columnas: lo que estaba en la posición fila i, columna j pasa a fila j, columna i. Se usa para que las formas encajen antes de un producto matricial, o para cambiar la orientación en que leés una tabla. En NumPy y pandas se obtiene con el atributo .T, que en arrays no copia los datos sino que devuelve una vista. Aparece constantemente en álgebra lineal, por ejemplo en la ecuación normal.

**Ejemplo:** Una matriz de 3 filas y 2 columnas transpuesta queda de 2 filas y 3 columnas.

**Cuidado:** Aplicar .T a un array de una sola dimensión no hace nada; para obtener una columna tenés que cambiar la forma.

**Clases:** [Clase 020 — NumPy: álgebra lineal con numpy.linalg](../../classes/parte-0-prerrequisitos/020-numpy-algebra-lineal-con-numpy-linalg/README.md)

**Términos asociados:** [Matriz](m.md#t-matriz) · [Inversa](i.md#t-inversa) · [Ecuación normal](e.md#t-ecuacionnormal) · [Vista](v.md#t-vista)

**Contenidos asociados:** `@` operador (PEP 465): multiplicación matricial; Producto punto vs producto matricial; Resolver sistemas: `solve` vs `inv`; Norma, det, rank, trace; SVD — la factorización universal; Eigen

**Fuentes de la clase 020:**

- VanderPlas cap. 2 (overview NumPy).
- [`numpy.linalg` reference](https://numpy.org/doc/2.4/reference/routines.linalg.html)
- [PEP 465 — `@` operator](https://peps.python.org/pep-0465/)
- Trefethen & Bau, *Numerical Linear Algebra* (1997) — fondo matemático.

<a id="t-tratamientot"></a>

## Tratamiento (`T`)

Lo que podrías cambiar: una campaña, un remedio, un precio.

Es la variable que podrías cambiar y cuyo efecto querés conocer: una campaña, un remedio o un precio. Definirla con precisión implica decir qué versiones se comparan, para quién y cuándo. En un experimento se asigna al azar; en datos observacionales suele depender de otras variables y hay que ajustar. Sin esa definición, la pregunta causal queda ambigua. Escribilo antes de modelar.

**Cuidado:** Atributos que no se pueden intervenir de forma clara hacen difícil interpretar un efecto.

**Clases:** [Clase 188 — Inferencia causal: DAGs, confounders, instrumentos](../../classes/parte-3-estadistica-inferencial/188-inferencia-causal-dags-confounders-instrumentos/README.md)

**Términos asociados:** [Resultado (`Y`)](r.md#t-resultadoy) · [Confounder](c.md#t-confounder) · [ATE](a.md#t-ate) · [Instrumento](i.md#t-instrumento)

**Fuentes de la clase 188:**

- Pearl, J. (2018), *The Book of Why* — intuición sin matemática pesada.
- Pearl, J., Glymour, M. & Jewell, N. (2016), *Causal Inference in Statistics: A Primer* — el libro técnico corto.
- Hernán, M. & Robins, J. (2024), *Causal Inference: What If*. [Libro gratuito](https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/).
- Chernozhukov et al. (2018), *Double/Debiased Machine Learning for Treatment and Structural Parameters*, Econometrics Journal.
- [doubleml docs](https://docs.doubleml.org/) (Python + R).
- [EconML docs](https://econml.azurewebsites.net/) — Microsoft Research.
- [DoWhy](https://www.pywhy.org/dowhy/) — framework de identificación + estimación + refutación.

<a id="t-trial"></a>

## Trial

Un intento: elegir hiperparámetros, entrenar y medir.

Es una evaluación individual dentro de una búsqueda de hiperparámetros: se proponen valores, se entrena y se registra el resultado. En Optuna el objeto `trial` además es el que sugiere los valores dentro de la función objetivo y permite reportar resultados intermedios. Herramientas como Keras Tuner o Vertex AI usan la misma noción. El número de trials y su duración determinan el costo de la búsqueda.

**Ejemplo:** `profundidad = trial.suggest_int("max_depth", 2, 20)`

**Cuidado:** Un intento no es un fold: un mismo trial puede entrenar varias veces si usa validación cruzada.

**Clases:** [Clase 058 — Optuna y HPO bayesiano dedicado](../../classes/parte-1-machine-learning-clasico/058-optuna-bayesian-hpo-dedicado/README.md) · [Clase 105 — Keras Tuner (+ Optuna, Ray Tune)](../../classes/parte-2-deep-learning/105-keras-tuner/README.md) · [Clase 174 — Entrenamiento a escala con Vertex AI](../../classes/parte-2-deep-learning/174-entrenamiento-a-escala-con-vertex-ai/README.md)

**Términos asociados:** [Study](s.md#t-study) · [Función objetivo](f.md#t-funcionobjetivo) · [Sampler](s.md#t-sampler) · [Pruner](p.md#t-pruner) · [Candidato](c.md#t-candidato)

**Fuentes de la clase 058:**

- Akiba et al. (2019), *Optuna*, KDD.
- [Optuna docs](https://optuna.org/) — tutorials y examples.
- Bergstra, Bardenet, Bengio & Kégl (2011), *Algorithms for Hyper-Parameter Optimization*, NeurIPS — paper original TPE.

<a id="t-truthyfalsy"></a>

## Truthy / Falsy

Cómo evalúa Python un objeto en contexto booleano (`if x:`). Falsy: `False`, `None`, `0`, `0.0`, `''`, `[]`, `{}`, `set()`. Truthy: todo lo demás (incluso `' '` con espacio, `[0]`, `{None: None}`).

Permite escribir condiciones cortas sin comparar explícitamente. En un `if` o `while`, Python convierte el objeto a verdadero o falso: lo vacío, el cero y `None` cuentan como falso, y casi todo lo demás como verdadero. Es cómodo para preguntar si una lista tiene elementos. Cuando cero o una cadena vacía son valores válidos distintos de la ausencia, compará con `is None`. Algunos objetos, como arrays de NumPy, rechazan esta conversión.

**Ejemplo:** `if resultados:` entra solo si la lista tiene al menos un elemento.

**Cuidado:** Usar `if not precio:` y tratar un precio de cero como dato faltante.

**Clases:** [Clase 006 — Python: tipos, estructuras, control de flujo](../../classes/parte-0-prerrequisitos/006-python-tipos-estructuras-control-de-flujo/README.md)

**Términos asociados:** [Condición](c.md#t-condicion) · [Objeto](o.md#t-objeto) · [Operadores bitwise vs lógicos](o.md#t-operadoresbitwisevslogicos)

**Contenidos asociados:** Mutables vs inmutables; list, tuple, set, dict — cuándo cada uno; Iteración: for, enumerate, zip; Unpacking y starred expressions; Truthiness y operadores `and`/`or`; Default mutables: el clásico

**Fuentes de la clase 006:**

- [Python Tutorial — Data Structures](https://docs.python.org/3.12/tutorial/datastructures.html)
- Ramalho, *Fluent Python* 2e — cap. 1 *The Python Data Model*.
- [Python Tutorial — Control flow](https://docs.python.org/3.12/tutorial/controlflow.html)

<a id="t-tryexceptelsefinally"></a>

## `try/except/else/finally`

**`try`**: código riesgoso. **`except`**: maneja una excepción específica. **`else`**: corre si `try` no lanzó (raro pero útil). **`finally`**: cleanup garantizado, lanzó o no.

Organiza qué intentar, qué hacer si falla, qué hacer si salió bien y qué hacer pase lo que pase. Mantené en `try` solo las líneas que pueden provocar el error esperado y dejá en `else` lo que depende del éxito; así no atrapás fallos ajenos por accidente. `finally` sirve para liberar recursos. Para archivos y conexiones, muchas veces un `with` resulta más claro.

**Ejemplo:** Intentás abrir una configuración, usás valores por defecto ante `FileNotFoundError` y registrás el éxito en `else`.

**Cuidado:** Un `return` dentro de `finally` puede descartar una excepción en silencio.

**Clases:** [Clase 009 — Manejo de excepciones y context managers](../../classes/parte-0-prerrequisitos/009-manejo-de-excepciones-y-context-managers/README.md)

**Términos asociados:** [Excepción](e.md#t-excepcion) · [Capturar (`except`)](c.md#t-capturarexcept) · [Context manager](c.md#t-contextmanager) · [Jerarquía de excepciones](j.md#t-jerarquiadeexcepciones)

**Contenidos asociados:** Jerarquía de excepciones built-in; `try/except/else/finally`; Capturar específico, no genérico; Excepciones propias; Context managers: protocolo `__enter__`/`__exit__`; `@contextmanager` de `contextlib`

**Fuentes de la clase 009:**

- [Python Tutorial — Errors and Exceptions](https://docs.python.org/3.12/tutorial/errors.html)
- Ramalho, *Fluent Python* 2e — cap. 18 *Context Managers and else Blocks*.
- [`contextlib` docs](https://docs.python.org/3.12/library/contextlib.html)

<a id="t-ttft"></a>

## TTFT

Tiempo que espera un usuario hasta el primer token.

Sigla de time to first token: el tiempo que pasa desde que el usuario envía el pedido hasta que ve el primer token de la respuesta. Captura la sensación de que el sistema reaccionó. Incluye la espera en la cola, el procesamiento completo del prompt y la red. Miralo en chats y asistentes con respuesta en streaming, donde importa más empezar rápido que terminar rápido. Para bajarlo se acortan prompts, se agregan réplicas o se ajusta el planificador.

**Cuidado:** Un buen throughput global puede convivir con un TTFT malo si los pedidos hacen fila.

**Clases:** [Clase 151 — vLLM y TGI: serving de LLMs en producción](../../classes/parte-2-deep-learning/151-vllm-tgi-serving-llm-produccion/README.md)

**Términos asociados:** [Prefill](p.md#t-prefill) · [Decode](d.md#t-decode) · [Throughput](t.md#t-throughput) · [Latencia P99](l.md#t-latenciap99)

**Fuentes de la clase 151:**

- Kwon et al. (2023), *Efficient Memory Management for LLM Serving with PagedAttention*, SOSP.
- [vLLM docs](https://docs.vllm.ai/).
- [TGI docs](https://huggingface.co/docs/text-generation-inference).
- [Outlines (structured output)](https://github.com/outlines-dev/outlines).

<a id="t-ttl"></a>

## TTL

Antigüedad máxima para que un valor se considere vigente.

Pone un límite a la antigüedad de un dato. Si el último valor de una entidad es más viejo que ese plazo respecto del momento de la consulta, se devuelve vacío en vez de hacerlo pasar por actual. En feature stores se aplica tanto al armar datos de entrenamiento como al servir. Elegilo según cuán rápido cambia la variable: demasiado corto genera muchos vacíos y demasiado largo deja pasar información vencida.

**Ejemplo:** Con un TTL de 3 días, una medición del día 8 ya no sirve en el día 12.

**Cuidado:** Los vacíos que produce necesitan una respuesta definida en el modelo o el servicio.

**Clases:** [Clase 196 — Feature stores (Feast)](../../classes/parte-4-mlops/196-feature-stores-feast/README.md)

**Términos asociados:** [Point-in-time](p.md#t-pointintime) · [Online store](o.md#t-onlinestore) · [Entidad](e.md#t-entidad)

**Contenidos asociados:** Training/serving skew — el bug más caro de MLOps; Offline vs online store; `Entity` + `FeatureView` + `FileSource`; Point-in-time joins; `materialize` / `materialize-incremental`; Feast vs construir uno propio

**Fuentes de la clase 196:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 6** — sección *Feature Engineering* y *Feature Store*.
- [Feast docs](https://docs.feast.dev/) — empezar por *Quickstart*.
- [*Point-in-time joins explained* (Feast blog)](https://feast.dev/blog/feature-stores-and-point-in-time-correctness/) — el por qué con ejemplos.
- [Tecton vs Feast (2024 comparison)](https://www.tecton.ai/blog/feast-vs-tecton/) — vendor-biased, leer con criterio.
- *MLOps at Reasonable Scale* (Tagliabue, 2022) — cuándo NO usar feature store.

<a id="t-tubo"></a>

## Tubo `ε`

Franja de `±ε` alrededor de la predicción donde el error se perdona.

Es la idea central de la regresión con vectores de soporte: aceptar errores pequeños sin penalizarlos. Alrededor de la función ajustada se define una franja de semiancho épsilon, y solo los puntos fuera de ella suman costo. Un tubo ancho produce modelos más simples con menos vectores de soporte; uno angosto exige seguir más los datos. Elegí épsilon según el error tolerable, en las unidades del objetivo.

**Clases:** [Clase 079 — SVM para regresión (SVR)](../../classes/parte-1-machine-learning-clasico/079-svm-para-regresion/README.md)

**Términos asociados:** [Pérdida `ε`-insensible](p.md#t-perdidainsensible) · [Vector de soporte](v.md#t-vectordesoporte) · [`C`](c.md#t-c) · [Residuo](r.md#t-residuo)

**Fuentes de la clase 079:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow* (3ª ed.), O'Reilly, cap. 5 — "SVM Regression".
- Smola, A. & Schölkopf, B. *A Tutorial on Support Vector Regression* (2004).
- scikit-learn docs: [`sklearn.svm.SVR`](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.SVR.html) y [`sklearn.svm.LinearSVR`](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.LinearSVR.html).
- scikit-learn user guide: [Support Vector Machines — Regression](https://scikit-learn.org/1.8/modules/svm.html#regression).

<a id="t-tupla"></a>

## Tupla

Grupo ordenado de valores: `("Chile", 2024)`.

Es una secuencia ordenada e inmutable de valores de Python. En pandas se usa para nombrar una fila o columna dentro de un índice jerárquico: cada elemento corresponde a un nivel, y el orden importa. Pasarla a loc selecciona la combinación exacta. También aparece como resultado al agrupar por varias columnas o como forma de un array. Al no poder modificarse, sirve como identificador estable.

**Ejemplo:** La tupla con Chile y 2024 identifica la fila de ese país en ese año.

**Cuidado:** Para una tupla de un solo elemento hace falta la coma final; los paréntesis solos no la crean.

**Clases:** [Clase 026 — Pandas: MultiIndex](../../classes/parte-0-prerrequisitos/026-pandas-multiindex/README.md)

**Términos asociados:** [`MultiIndex`](m.md#t-multiindex) · [Nivel (level)](n.md#t-nivellevel) · [Inmutable](i.md#t-inmutable)

**Contenidos asociados:** MultiIndex: motivación; Construcción: tuples, arrays, from_product; Indexación: tuple selector; `stack` / `unstack` — pivot rápido; groupby + multiindex resultado; Cuándo aplanar

**Fuentes de la clase 026:**

- VanderPlas, **cap. 3** § 3.6.
- [pandas MultiIndex user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/advanced.html)

<a id="t-typehint"></a>

## Type hint

Una anotación que dice qué tipo se espera.

Es una nota en el código sobre qué tipo de valor se espera. Ayuda a quien lee y permite que el editor y las herramientas avisen de usos dudosos. Se escribe con dos puntos después del nombre y una flecha para el resultado. No cambia cómo se ejecuta el programa. Empezá por anotar las firmas de tus funciones, que es donde más aclaran la intención.

**Ejemplo:** `def saludar(nombre: str) -> str:`.

**Cuidado:** Pensar que una anotación equivocada hace fallar la ejecución; normalmente solo la detecta un verificador.

**Clases:** [Clase 013 — Type hints y mypy](../../classes/parte-0-prerrequisitos/013-type-hints-y-mypy/README.md)

**Términos asociados:** [Type hint (annotation)](t.md#t-typehintannotation) · [Tipo](t.md#t-tipo) · [mypy](m.md#t-mypy) · [Verificación estática](v.md#t-verificacionestatica)

**Contenidos asociados:** Sintaxis básica: `x: int`, `-> bool`; Tipos compuestos modernos (3.9+): `list[int]`; `Optional[X]` y `X; `Literal`, `TypedDict`, `Protocol`; `mypy`: instalar y correr; `reveal_type(x)` y `# type: ignore`; Cuándo SÍ y cuándo NO

**Fuentes de la clase 013:**

- Ramalho, *Fluent Python* 2e — cap. 8.
- [`typing` docs](https://docs.python.org/3.12/library/typing.html)
- [mypy docs](https://mypy.readthedocs.io/)
- [PEP 484 — Type Hints](https://peps.python.org/pep-0484/)
- [PEP 604 — `X | Y` syntax](https://peps.python.org/pep-0604/)

<a id="t-typehintannotation"></a>

## Type hint (annotation)

Anotación de tipo en signature o variable: `def f(x: int) -> str`. **Python NO verifica en runtime** — son metadata leída por IDE/linter/mypy. Disponibles en `f.__annotations__`.

Documenta qué se espera que entre y salga de una función de una forma que las herramientas pueden leer. El editor mejora el autocompletado y un verificador como mypy detecta incompatibilidades antes de ejecutar. Python no las hace cumplir: un valor del tipo equivocado pasa igual. Anotá sobre todo las funciones que otras personas o módulos usan. Si necesitás validar datos externos, hacelo explícitamente en ejecución.

**Ejemplo:** `def promedio(notas: list[float]) -> float:` dice qué recibe y qué devuelve.

**Cuidado:** Creer que anotar `int` convierte o rechaza una cadena.

**Clases:** [Clase 013 — Type hints y mypy](../../classes/parte-0-prerrequisitos/013-type-hints-y-mypy/README.md)

**Términos asociados:** [Type hint](t.md#t-typehint) · [mypy](m.md#t-mypy) · [Verificación estática](v.md#t-verificacionestatica) · [Runtime](r.md#t-runtime)

**Contenidos asociados:** Sintaxis básica: `x: int`, `-> bool`; Tipos compuestos modernos (3.9+): `list[int]`; `Optional[X]` y `X; `Literal`, `TypedDict`, `Protocol`; `mypy`: instalar y correr; `reveal_type(x)` y `# type: ignore`; Cuándo SÍ y cuándo NO

**Fuentes de la clase 013:**

- Ramalho, *Fluent Python* 2e — cap. 8.
- [`typing` docs](https://docs.python.org/3.12/library/typing.html)
- [mypy docs](https://mypy.readthedocs.io/)
- [PEP 484 — Type Hints](https://peps.python.org/pep-0484/)
- [PEP 604 — `X | Y` syntax](https://peps.python.org/pep-0604/)

<a id="t-typeddict"></a>

## `TypedDict`

Esquema para diccionarios: `class PersonaDict(TypedDict): nombre: str; edad: int`. Permite tipear dicts que vienen de JSON/API sin convertirlos a dataclass.

Muchos datos llegan como diccionarios y es fácil equivocarse en una clave. `TypedDict` declara qué claves existen y qué tipo tiene cada una, para que el editor y mypy avisen. En ejecución sigue siendo un diccionario normal, sin validación. Usalo para describir respuestas de API o configuraciones que querés mantener como diccionarios. Si necesitás métodos o validación real, considerá una dataclass o una librería de validación.

**Ejemplo:** Una clase con `nombre: str` y `edad: int` permite que mypy marque el acceso a una clave inexistente.

**Cuidado:** Confiar en que el JSON recibido cumple el esquema solo porque lo anotaste.

**Clases:** [Clase 013 — Type hints y mypy](../../classes/parte-0-prerrequisitos/013-type-hints-y-mypy/README.md)

**Términos asociados:** [NamedTuple vs dataclass vs TypedDict](n.md#t-namedtuplevsdataclassvstypeddict) · [Type hint (annotation)](t.md#t-typehintannotation) · [`@dataclass`](simbolos.md#t-dataclass) · [Runtime](r.md#t-runtime)

**Contenidos asociados:** Sintaxis básica: `x: int`, `-> bool`; Tipos compuestos modernos (3.9+): `list[int]`; `Optional[X]` y `X; `Literal`, `TypedDict`, `Protocol`; `mypy`: instalar y correr; `reveal_type(x)` y `# type: ignore`; Cuándo SÍ y cuándo NO

**Fuentes de la clase 013:**

- Ramalho, *Fluent Python* 2e — cap. 8.
- [`typing` docs](https://docs.python.org/3.12/library/typing.html)
- [mypy docs](https://mypy.readthedocs.io/)
- [PEP 484 — Type Hints](https://peps.python.org/pep-0484/)
- [PEP 604 — `X | Y` syntax](https://peps.python.org/pep-0604/)

<a id="t-tzlocalizevstzconvert"></a>

## `tz_localize` vs `tz_convert`

**`localize`** asigna TZ a fecha naive (no convierte). **`convert`** convierte de una TZ a otra (mantiene el instante). Patrón: localize primero, convert después.

Resuelven dos necesidades distintas con husos horarios. tz_localize le dice a pandas en qué zona fueron registradas fechas que no la tenían, sin cambiar la hora que se lee. tz_convert toma fechas que ya tienen zona y las expresa en otra, cambiando la hora mostrada pero no el instante. Una práctica común es llevar todo a UTC para almacenar y convertir solo al presentar.

**Ejemplo:** Localizás registros en la hora de la oficina y después los convertís a UTC.

**Cuidado:** Los cambios de horario de verano generan horas inexistentes o repetidas que pueden producir errores al localizar.

**Clases:** [Clase 031 — Pandas: series de tiempo, resampling, rolling](../../classes/parte-0-prerrequisitos/031-pandas-series-de-tiempo-resampling-rolling/README.md)

**Términos asociados:** [`Timestamp` / `DatetimeIndex`](t.md#t-timestampdatetimeindex) · [`Timestamp`](t.md#t-timestamp) · [`pd.to_datetime`](p.md#t-pdtodatetime)

**Contenidos asociados:** `pd.to_datetime` con errors='coerce'; DatetimeIndex y slicing por fecha; Resampling: 'D', 'W', 'ME', 'QE', 'YE', 'h'; Rolling windows; `shift` y `diff`; Timezones: localize → convert

**Fuentes de la clase 031:**

- VanderPlas, **cap. 3** § 3.12.
- [pandas Time Series user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/timeseries.html)
