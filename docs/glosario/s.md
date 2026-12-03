# Glosario — S

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-sampler"></a>

## Sampler

La regla que propone el próximo intento.

Es la estrategia que decide qué valores probar a continuación en una búsqueda. Puede ser aleatoria o usar el historial para concentrarse en zonas prometedoras, como `TPESampler` en Optuna. Fijar su semilla ayuda a repetir una búsqueda secuencial. En modelos de difusión la palabra designa algo distinto: el procedimiento numérico que genera una muestra quitando ruido paso a paso, cuya elección afecta velocidad y calidad.

**Ejemplo:** `optuna.samplers.TPESampler(seed=42)`

**Cuidado:** Con ejecución en paralelo, la semilla puede no bastar para reproducir el resultado.

**Clases:** [Clase 058 — Optuna y HPO bayesiano dedicado](../../classes/parte-1-machine-learning-clasico/058-optuna-bayesian-hpo-dedicado/README.md) · [Clase 159 — Modelos de difusión (+ Stable Diffusion XL, ControlNet, LCM)](../../classes/parte-2-deep-learning/159-modelos-de-difusion-ddpm-score-based/README.md)

**Términos asociados:** [Study](s.md#t-study) · [Trial](t.md#t-trial) · [Pruner](p.md#t-pruner) · [`RandomizedSearchCV(estimator, param_distributions, n_iter, cv, scoring)`](r.md#t-randomizedsearchcvestimatorparamdistributionsnitercvscoring)

**Fuentes de la clase 058:**

- Akiba et al. (2019), *Optuna*, KDD.
- [Optuna docs](https://optuna.org/) — tutorials y examples.
- Bergstra, Bardenet, Bengio & Kégl (2011), *Algorithms for Hyper-Parameter Optimization*, NeurIPS — paper original TPE.

<a id="t-samplingbias"></a>

## Sampling bias

La muestra de entrenamiento no es representativa de la población. Caso clásico: encuesta Literary Digest 1936, predijo Landon ganador porque encuestaron a suscriptores con teléfono (sesgo socioeconómico). En ML moderno: entrenar reconocimiento facial con caras mayormente blancas y desplegarlo global.

Aparece cuando los datos de entrenamiento representan mal a la población donde se usará el modelo, porque ciertos grupos están de más, de menos o ausentes. Juntar más datos con el mismo método no lo corrige. Revisá cómo se recolectó la muestra, quién quedó fuera y compará su composición con la población objetivo. Podés mejorar la recolección, ponderar o evaluar por subgrupos.

**Ejemplo:** La encuesta de Literary Digest de 1936 falló en buena parte por a quiénes llegó y quiénes respondieron.

**Cuidado:** Una buena métrica global puede esconder un mal desempeño en grupos poco representados.

**Clases:** [Clase 051 — Desafíos del ML: overfitting, underfitting, datos insuficientes](../../classes/parte-1-machine-learning-clasico/051-desafios-del-ml-overfitting-underfitting-datos-insuficientes/README.md)

**Términos asociados:** [Generalización](g.md#t-generalizacion) · [Estratificar](e.md#t-estratificar) · [Etiqueta (`y`)](e.md#t-etiquetay)

**Contenidos asociados:** Datos insuficientes; Datos no representativos (sampling bias); Datos de mala calidad (outliers, NaN, ruido); Features irrelevantes / feature engineering; Overfitting; Underfitting; Regularización (L1/L2, early stopping, dropout)

**Fuentes de la clase 051:**

- Géron, **cap. 1** § "Main challenges of machine learning" y § "Testing and validating".
- [sklearn — Validation curves](https://scikit-learn.org/1.8/modules/learning_curve.html)
- [sklearn — Underfitting vs. overfitting](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_underfitting_overfitting.html)
- Banko & Brill (2001), *Scaling to very very large corpora for natural language disambiguation*.
- Halevy, Norvig & Pereira (2009), *The Unreasonable Effectiveness of Data*.

<a id="t-saturar"></a>

## Saturar

Estar en una zona donde la pendiente es casi cero.

Una activación satura cuando z cae en una región plana: cambiar la entrada casi no cambia la salida. Ahí la derivada es casi cero, el gradiente que pasa por esa neurona se apaga y los pesos anteriores apenas se actualizan. Es típico de sigmoide y tanh con valores muy grandes en magnitud, y explica parte del problema de gradientes que se desvanecen. Se previene con activaciones tipo ReLU, buena inicialización y normalización de las capas ocultas.

**Ejemplo:** Una sigmoide con una entrada muy positiva devuelve casi uno y apenas responde a cambios.

**Clases:** [Clase 109 — Activaciones: ReLU, ELU, GELU, Swish, Mish](../../classes/parte-2-deep-learning/109-activaciones-relu-elu-gelu-swish-mish/README.md)

**Términos asociados:** [Derivada o pendiente](d.md#t-derivadaopendiente) · [Sigmoid (`σ`)](s.md#t-sigmoid) · [Neurona muerta](n.md#t-neuronamuerta) · [Normalizar](n.md#t-normalizar)

**Fuentes de la clase 109:**

- Géron, **cap. 11** — *Better Activation Functions*.
- Krizhevsky et al. (2012), *AlexNet* — ReLU al mainstream.
- Clevert et al. (2015), *ELU*, ICLR.
- Hendrycks & Gimpel (2016), *Gaussian Error Linear Units (GELUs)*.
- Ramachandran et al. (2017), *Searching for Activation Functions*, ICLR — Swish.
- Misra (2019), *Mish: A Self Regularized Non-Monotonic Activation Function*.

<a id="t-savedmodel"></a>

## SavedModel

Carpeta con el cómputo y los pesos de un modelo TensorFlow.

Es el formato de TensorFlow que guarda en una carpeta el grafo de cómputo, los pesos y las firmas que describen entradas y salidas. No necesita el código Python original para ejecutarse, por eso es lo que consumen TF Serving y varias herramientas de conversión. En TF Serving se organiza con una subcarpeta numerada por versión, lo que permite actualizar y volver atrás.

**Cuidado:** Revisá la firma exportada: nombres o formas distintos de los esperados rompen a los clientes.

**Clases:** [Clase 166 — TF Serving + gRPC (+ ONNX, TensorRT, vLLM/TGI)](../../classes/parte-2-deep-learning/166-tf-serving-grpc/README.md)

**Términos asociados:** [Servir](s.md#t-servir) · [REST / gRPC](r.md#t-restgrpc) · [ONNX](o.md#t-onnx) · [Model Registry](m.md#t-modelregistry)

**Fuentes de la clase 166:**

- Géron, **cap. 19** — *Deploying a Model to a Service*.
- [TF Serving docs](https://www.tensorflow.org/tfx/guide/serving).
- [ONNX docs](https://onnx.ai/), [ONNX Runtime](https://onnxruntime.ai/).
- [Triton Inference Server](https://github.com/triton-inference-server/server).
- [vLLM docs](https://docs.vllm.ai/), [TGI docs](https://huggingface.co/docs/text-generation-inference).

<a id="t-scatter"></a>

## Scatter

Puntos no conectados. Muestra **relación** entre 2 continuas. Con `c=` codificas 3ª dim (color), con `s=` 4ª (tamaño). Más de 4 dims sobrecarga.

Representa cada observación como un punto según dos variables numéricas. Permite ver relaciones, grupos, curvaturas, dispersión desigual y valores atípicos que un coeficiente resumen no muestra. Color y tamaño agregan dimensiones. Con muchos puntos superpuestos conviene bajar la opacidad o pasar a un mapa de densidad. Es el primer gráfico a mirar antes de ajustar una regresión. Decidí siempre según lo que quieras comunicar.

**Ejemplo:** Graficar superficie contra precio de viviendas para ver si la relación es lineal.

**Cuidado:** Una nube con tendencia no demuestra causalidad.

**Clases:** [Clase 036 — Matplotlib: line, scatter, bar, histogram, boxplot](../../classes/parte-0-prerrequisitos/036-matplotlib-line-scatter-bar-histogram-boxplot/README.md)

**Términos asociados:** [Line plot](l.md#t-lineplot) · [Variable continua](v.md#t-variablecontinua) · [Outlier](o.md#t-outlier) · [Confounder](c.md#t-confounder)

**Contenidos asociados:** Line: tendencias y series temporales; Scatter: relación entre dos variables; Bar y barh: categóricas; Histogram: distribución de una continua; Boxplot: distribución resumida + outliers; Errorbar y fill_between

**Fuentes de la clase 036:**

- VanderPlas, **cap. 4** §§ 4.2-4.5.
- [matplotlib gallery](https://matplotlib.org/3.10.8/gallery/index.html)

<a id="t-scd"></a>

## SCD

Regla para dimensiones que cambian despacio.

Las dimensiones que cambian lentamente plantean qué hacer cuando un atributo se actualiza. El tipo 1 sobrescribe y pierde la historia; el tipo 2 agrega una fila nueva con clave propia y fechas de vigencia, conservando lo que era cierto antes. Elegí según la pregunta: ventas por la ciudad actual del cliente o por la ciudad que tenía al comprar. Definí intervalos sin solapes ni huecos.

**Ejemplo:** Ana compra en Lima, se muda y compra en Quito: con tipo 2 cada venta conserva su ciudad.

**Clases:** [Clase 215 — Modelado dimensional: star/snowflake schemas](../../classes/parte-5-ingenieria-de-datos/215-modelado-dimensional-star-snowflake-schemas/README.md)

**Términos asociados:** [Dimensión](d.md#t-dimension) · [Clave subrogada](c.md#t-clavesubrogada) · [Hecho (*fact*)](h.md#t-hechofact) · [Point-in-time](p.md#t-pointintime)

**Contenidos asociados:** Star schema: fact + dims; Snowflake schema: dims normalizadas; Surrogate keys vs natural keys; Slowly Changing Dimensions (SCD 1/2/3); Date dimension; Granularidad de la fact

**Fuentes de la clase 215:**

- Kimball, R. & Ross, M. *The Data Warehouse Toolkit* (Wiley, 3ª ed., 2013) — la biblia del modelado dimensional.
- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 8**.
- [dbt docs](https://docs.getdbt.com/) — el ecosistema moderno.
- [The Open Source Data Stack Conference](https://www.coalesce.io/) — talks de Kimball moderno con DuckDB/dbt.
- [`dim_date` SQL generator](https://github.com/calogica/dbt-date) — dbt package listo para usar.

<a id="t-schedule"></a>

## Schedule

Función que dice qué `η` usar en cada step.

Una tasa de aprendizaje fija rara vez es la mejor durante todo el entrenamiento: al principio conviene avanzar con cuidado, luego rápido y al final afinar. El schedule es una función que, dado el número de step, devuelve la tasa η que se usa en ese momento. Hay decaimientos escalonados, exponenciales o coseno, a menudo precedidos por warmup. Lo configurás en el optimizador o con un callback, según la librería.

**Cuidado:** No combines dos mecanismos que modifiquen la tasa a la vez, y calibrá su duración con los steps totales.

**Clases:** [Clase 115 — Learning rate scheduling](../../classes/parte-2-deep-learning/115-learning-rate-scheduling/README.md)

**Términos asociados:** [Warmup](w.md#t-warmup) · [Step](s.md#t-step) · [Learning schedule](l.md#t-learningschedule) · [Learning rate `η` (eta)](l.md#t-learningrateeta)

**Fuentes de la clase 115:**

- Géron, **cap. 11** — *Learning Rate Scheduling*.
- Loshchilov & Hutter (2017), *SGDR: Stochastic Gradient Descent with Warm Restarts*, ICLR.
- Smith (2018), *Super-Convergence: Very Fast Training of Neural Networks Using Large Learning Rates*.
- [Keras LR schedules](https://keras.io/api/optimizers/learning_rate_schedules/).

<a id="t-scheduler"></a>

## Scheduler

Decide qué trials siguen.

En Ray Tune, el scheduler decide durante la búsqueda qué trials continúan, cuáles se detienen o cómo se modifican, según las métricas que reportan. Sirve para no gastar el presupuesto en configuraciones sin futuro. ASHA recorta temprano y PBT modifica una población en marcha. Elegilo según tu entrenamiento y definí con claridad la métrica, el sentido de mejora y la unidad de avance.

**Cuidado:** No confundas este scheduler con el de la tasa de aprendizaje.

**Clases:** [Clase 106 — Ray Tune: HPO distribuido y a escala](../../classes/parte-2-deep-learning/106-ray-tune-hpo-distribuido/README.md)

**Términos asociados:** [ASHA](a.md#t-asha) · [PBT](p.md#t-pbt) · [Successive halving](s.md#t-successivehalving) · [Trainable](t.md#t-trainable)

**Fuentes de la clase 106:**

- Liaw et al. (2018), *Tune: A Research Platform for Distributed Model Selection and Training*.
- Li et al. (2018), *ASHA*.
- Jaderberg et al. (2017), *Population Based Training*, DeepMind.
- [Ray Tune docs](https://docs.ray.io/en/releases-2.57.0/tune/index.html).

<a id="t-schema"></a>

## Schema

Descripción de qué campos hay y de qué tipo.

Describe qué campos tiene un dato, de qué tipo es cada uno y, a veces, su forma. Sirve como contrato entre quien escribe y quien lee. Para parsear un TFRecord le das a TensorFlow una descripción de las características esperadas; si no coincide con lo escrito, falla o devuelve valores por defecto. Conviene versionarlo junto al código y validar los datos contra él antes de entrenar.

**Cuidado:** Un cambio de nombre o tipo de campo puede romper lectores existentes.

**Clases:** [Clase 125 — TFRecord](../../classes/parte-2-deep-learning/125-tfrecord/README.md)

**Términos asociados:** [Protobuf](p.md#t-protobuf) · [Registro](r.md#t-registro) · [Schema evolution](s.md#t-schemaevolution) · [Esquema](e.md#t-esquema)

**Fuentes de la clase 125:**

- Géron, **cap. 13** — *The TFRecord Format*.
- [TF — TFRecord and tf.train.Example](https://www.tensorflow.org/tutorials/load_data/tfrecord).
- [WebDataset](https://github.com/webdataset/webdataset) — alternativa PyTorch.
- [Hugging Face datasets](https://huggingface.co/docs/datasets/) — alternativa moderna multi-framework.

<a id="t-schemaevolution"></a>

## Schema evolution

Cambiar la estructura sin romper a quien lee.

Permite cambiar la estructura de los datos mientras productores y consumidores usan versiones distintas. En Avro se lee combinando el esquema del que escribió con el del que lee: los campos desconocidos se ignoran y los ausentes toman su valor por defecto. Agregar campos con valor por defecto suele ser seguro; renombrar requiere alias y cambiar tipos puede romper. Definí qué compatibilidad exigís.

**Ejemplo:** Un lector viejo que lee datos nuevos es compatibilidad forward.

**Clases:** [Clase 214 — Formatos columnares: Parquet, Avro](../../classes/parte-5-ingenieria-de-datos/214-formatos-columnares-parquet-avro/README.md)

**Términos asociados:** [Schema](s.md#t-schema) · [Esquema](e.md#t-esquema) · [Formato por filas](f.md#t-formatoporfilas) · [Contrato de la API](c.md#t-contratodelaapi)

**Contenidos asociados:** Row vs columnar; Parquet anatomy: file > row group > column chunk > page; Compresión: snappy, zstd, gzip, lz4; Dictionary encoding, RLE; Avro: schema-first, row-based, compact binary; Schema evolution: forward/backward/full compat

**Fuentes de la clase 214:**

- [Parquet docs](https://parquet.apache.org/docs/) — file format spec.
- [Avro spec](https://avro.apache.org/docs/) — schema language.
- [PyArrow Parquet API](https://arrow.apache.org/docs/python/parquet.html).
- [Apache Iceberg](https://iceberg.apache.org/) — table format moderno.
- [*CSV is dead, long live Parquet* (mejor para 2026)](https://wesmckinney.com/blog/apache-arrow-pandas-internals/).

<a id="t-score"></a>

## Score

Número continuo que indica cuánto se inclina el modelo.

Es la salida graduada del modelo antes de decidir: permite ordenar casos del más al menos sospechoso. Con un umbral lo convertís en respuesta, o podés usar el orden para priorizar revisiones cuando la capacidad es limitada. Según el algoritmo puede ser una distancia sin límites o un valor entre cero y uno. Usalo en lugar de la clase cuando quieras ajustar el balance de errores o evaluar curvas.

**Cuidado:** Un puntaje entre 0 y 1 no es necesariamente una probabilidad calibrada.

**Clases:** [Clase 062 — Clasificación binaria con MNIST](../../classes/parte-1-machine-learning-clasico/062-clasificacion-binaria-con-mnist/README.md) · [Clase 065 — Precision/Recall tradeoff](../../classes/parte-1-machine-learning-clasico/065-precision-recall-tradeoff/README.md)

**Términos asociados:** [`decision_function(X)`](d.md#t-decisionfunctionx) · [Umbral](u.md#t-umbral) · [Calibración](c.md#t-calibracion) · [Score (`z`)](s.md#t-scorez)

**Contenidos asociados:** `fetch_openml('mnist_784')`; Target binario 5 vs no-5; `SGDClassifier(random_state=42)`; `cross_val_score` + `StratifiedKFold`; Accuracy paradox; `predict` vs `decision_function` vs `predict_proba`

**Fuentes de la clase 062:**

- Géron, **cap. 3** § "Training a Binary Classifier" y "Measuring Accuracy Using Cross-Validation".
- [sklearn `SGDClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDClassifier.html)
- [sklearn `fetch_openml`](https://scikit-learn.org/1.8/modules/generated/sklearn.datasets.fetch_openml.html)
- [sklearn `StratifiedKFold`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.StratifiedKFold.html)

<a id="t-scorez"></a>

## Score (`z`)

Suma ponderada `w·x + b`; puede ser cualquier número.

Es la cantidad que un modelo logístico calcula antes de convertirla en probabilidad: cada variable por su peso, sumadas, más el sesgo. Puede ser negativa o muy grande. Representa los log-odds de la clase positiva, así que cero equivale a probabilidad de un medio. Usalo para entender cómo contribuye cada variable de forma aditiva. No lo confundas con el z-score de estandarización.

**Clases:** [Clase 075 — Regresión logística binaria y softmax](../../classes/parte-1-machine-learning-clasico/075-regresion-logistica-binaria-y-softmax/README.md)

**Términos asociados:** [Sigmoide](s.md#t-sigmoide) · [Odds](o.md#t-odds) · [Log-loss](l.md#t-logloss) · [Score](s.md#t-score)

**Contenidos asociados:** Sigmoide y log-odds; Log-loss (cross-entropy binaria); Regularización (`C`, `penalty`); Softmax para multiclase; Softmax vs one-vs-rest; Predict_proba y calibración

**Fuentes de la clase 075:**

- Géron, **cap. 4** § *Logistic Regression* y § *Softmax Regression*.
- [sklearn — Probability calibration](https://scikit-learn.org/1.8/modules/calibration.html)
- [sklearn — `LogisticRegression`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LogisticRegression.html)
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML — paper canónico sobre Platt vs isotonic en RF, SVM, boosting, NB.
- Guo et al. (2017), *On Calibration of Modern Neural Networks* — temperature scaling.

<a id="t-scoredecv"></a>

## Score de CV

Promedio de la métrica en los folds de validación.

Es el promedio de la métrica en los folds de validación para una configuración. Las búsquedas lo usan para ordenar candidatos y se guarda en `best_score_` para el ganador. Interpretalo con su dispersión y recordando el signo de las métricas negadas. Sirve para elegir, pero después de seleccionar entre muchas opciones tiende a favorecer al ganador. La estimación final se obtiene en datos no usados.

**Ejemplo:** `busqueda.best_score_`

**Cuidado:** Diferencias pequeñas frente a la variación entre folds pueden ser azar.

**Clases:** [Clase 057 — Fine-tuning: grid search y randomized search](../../classes/parte-1-machine-learning-clasico/057-fine-tuning-grid-search-randomized-search/README.md)

**Términos asociados:** [Error de CV](e.md#t-errordecv) · [`cv_results_`](c.md#t-cvresults) · [`scoring`](s.md#t-scoring) · [Test](t.md#t-test)

**Contenidos asociados:** Hiperparámetros vs parámetros; `param_grid` y `scoring`; `cv` y `n_jobs=-1`; `GridSearchCV`; `RandomizedSearchCV` con distribuciones (`randint`, `loguniform`); Pipelines + HPO con sintaxis `step__hparam`; Inspeccionar `cv_results_`

**Fuentes de la clase 057:**

- Géron, **cap. 2** § *Fine-Tune Your Model*.
- [sklearn — `GridSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.GridSearchCV.html)
- [sklearn — `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.RandomizedSearchCV.html)
- [sklearn — Successive Halving (experimental)](https://scikit-learn.org/1.8/modules/grid_search.html#successive-halving-user-guide)
- [Optuna docs](https://optuna.readthedocs.io/) — TPE, pruners, dashboard.
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.

<a id="t-scoresamplesx"></a>

## `score_samples(X)`

Devuelve un score continuo de "normalidad" por instancia (más alto = más normal). Útil para rankear top-k anomalías o elegir el umbral a mano en lugar de confiar en `contamination`.

Este método devuelve un puntaje continuo por observación en lugar de una etiqueta cerrada. En los detectores de scikit-learn que lo ofrecen, valores más altos indican mayor normalidad y más bajos mayor sospecha. Sirve para ordenar casos, revisar los primeros según tu capacidad y fijar un umbral propio con ejemplos validados. Para obtener un puntaje donde mayor signifique más anómalo, cambiale el signo.

**Ejemplo:** Ordenar de menor a mayor score_samples deja arriba las filas más sospechosas.

**Cuidado:** No son probabilidades y no se comparan entre algoritmos; LOF solo expone este método con novelty activado.

**Clases:** [Clase 099 — Detección de anomalías: Isolation Forest, LOF, One-Class SVM](../../classes/parte-1-machine-learning-clasico/099-deteccion-de-anomalias-isolation-forest-lof-one-class-svm/README.md)

**Términos asociados:** [Puntaje de anomalía](p.md#t-puntajedeanomalia) · [Precision@k](p.md#t-precisionk) · [`contamination`](c.md#t-contamination) · [Isolation Forest](i.md#t-isolationforest)

**Contenidos asociados:** Outlier vs novelty detection; Isolation Forest; Local Outlier Factor (LOF); One-Class SVM; Elliptic Envelope; `score_samples` y umbrales; Evaluación sin labels

**Fuentes de la clase 099:**

- Géron, **cap. 9** § *Anomaly Detection*.
- [sklearn — Novelty and Outlier Detection](https://scikit-learn.org/1.8/modules/outlier_detection.html)
- [sklearn — IsolationForest](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.IsolationForest.html)
- [sklearn — LocalOutlierFactor](https://scikit-learn.org/1.8/modules/generated/sklearn.neighbors.LocalOutlierFactor.html)
- Liu, Ting & Zhou (2008), *Isolation Forest*, ICDM.

<a id="t-scoring"></a>

## `scoring`

String que selecciona la métrica. Para regresión: `'neg_root_mean_squared_error'`, `'neg_mean_absolute_error'`, `'r2'`. Para clasificación: `'accuracy'`, `'f1'`, `'roc_auc'`. La lista completa está en [Scoring parameter](https://scikit-learn.org/1.8/modules/model_evaluation.html#scoring-parameter).

Es el argumento con el que le indicás a las herramientas de scikit-learn qué métrica usar para evaluar o seleccionar. Acepta un nombre predefinido o una función propia creada con `make_scorer`. La convención es maximizar, por eso las métricas de error se nombran con prefijo `neg_`. Elegilo según el costo real de equivocarse; si no lo indicás, se usa el puntaje por defecto del estimador, que puede no ser lo que necesitás.

**Ejemplo:** `GridSearchCV(pipe, grilla, scoring="f1")`

**Cuidado:** Con clases desbalanceadas, `accuracy` puede ser engañosa.

**Clases:** [Clase 056 — Selección y entrenamiento de modelo](../../classes/parte-1-machine-learning-clasico/056-seleccion-y-entrenamiento-de-modelo/README.md) · [Clase 057 — Fine-tuning: grid search y randomized search](../../classes/parte-1-machine-learning-clasico/057-fine-tuning-grid-search-randomized-search/README.md)

**Términos asociados:** [`cross_val_score(estimator, X, y, cv, scoring)`](c.md#t-crossvalscoreestimatorxycvscoring) · [Métrica vs función de costo](m.md#t-metricavsfunciondecosto) · [AUC](a.md#t-auc) · [RMSE](r.md#t-rmse)

**Contenidos asociados:** Entrenar baseline `LinearRegression` y medir RMSE en train; `DecisionTreeRegressor` con RMSE = 0 en train; `cross_val_score(..., cv=10, scoring='neg_root_mean_squared_error')`; `RandomForestRegressor` y comparación con los anteriores; `learning_curve` — train vs validation score vs tamaño de muestra; `validation_curve` — score vs un hiperparámetro; Decidir cuándo pasar a HPO vs cuándo seguir feature-engineering

**Fuentes de la clase 056:**

- Géron, **cap. 2** § *Select and Train a Model* + § *Better Evaluation Using Cross-Validation*.
- [sklearn `cross_val_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_score.html)
- [sklearn `learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html)
- [sklearn Scoring parameter](https://scikit-learn.org/1.8/modules/model_evaluation.html#scoring-parameter)
- [Model Cards for Model Reporting (Mitchell et al., 2019)](https://arxiv.org/abs/1810.03993)

<a id="t-sdpa"></a>

## SDPA

Scaled dot-product attention.

Es la operación central de la atención: producto punto entre queries y keys, división por la raíz de la dimensión, softmax y suma ponderada de values. La escala evita que los puntajes crezcan y saturen softmax. En PyTorch, la función scaled_dot_product_attention la implementa y puede elegir un backend optimizado, como FlashAttention, si está disponible. Usala en lugar de escribir la operación a mano.

**Cuidado:** Con caché y largos distintos de query y key, is_causal no produce la máscara que esperás: pasá una propia.

**Clases:** [Clase 144 — Flash Attention v2/v3, RoPE, GQA: el motor de los LLMs modernos](../../classes/parte-2-deep-learning/144-flash-attention-rope-gqa-llm-engines/README.md)

**Términos asociados:** [Query (`Q`)](q.md#t-queryq) · [Key (`K`)](k.md#t-keyk) · [Value (`V`)](v.md#t-valuev) · [FlashAttention](f.md#t-flashattention) · [Softmax](s.md#t-softmax)

**Fuentes de la clase 144:**

- Dao et al. (2022, 2023, 2024), *FlashAttention v1/v2/v3*.
- Su et al. (2021), *RoFormer: Enhanced Transformer with Rotary Position Embedding*.
- Ainslie et al. (2023), *GQA: Training Generalized Multi-Query Transformer Models*.
- Touvron et al. (2023), *Llama 2*.

<a id="t-seaborn"></a>

## Seaborn

Wrapper sobre matplotlib con (1) defaults estéticos mejores, (2) API tipada para DataFrames (`x=`, `y=`, `hue=`), (3) plots estadísticos directos (regresión, distribuciones, facetas).

Es una librería de visualización estadística construida sobre matplotlib. Trabaja directamente con columnas de un DataFrame, asigna color según categorías, calcula resúmenes y crea facetas con poco código. Es muy útil en análisis exploratorio. Como el resultado sigue siendo matplotlib, podés ajustar detalles con sus métodos. Rinde mejor con datos en formato largo. También incluye temas que mejoran la apariencia general.

**Ejemplo:** Un diagrama de dispersión coloreado por especie indicando solo los nombres de columnas.

**Cuidado:** Algunas funciones agregan datos y muestran intervalos automáticamente; verificá qué se está calculando.

**Clases:** [Clase 041 — Seaborn: distribuciones, relaciones, categóricas, facetas](../../classes/parte-0-prerrequisitos/041-seaborn-distribuciones-relaciones-categoricas-facetas/README.md)

**Términos asociados:** [`hue`, `style`, `size`](h.md#t-huestylesize) · [Figure-level](f.md#t-figurelevel) · [Axes-level](a.md#t-axeslevel) · [Tabla larga (*tidy*)](t.md#t-tablalargatidy)

**Contenidos asociados:** seaborn vs matplotlib; Figure-level (`displot`, `relplot`, `catplot`) vs axes-level (`histplot`, `scatterplot`, `boxplot`); `hue`, `style`, `size`; Facetas con `col`, `row`; `pairplot` para EDA; Themes y paletas

**Fuentes de la clase 041:**

- VanderPlas, **cap. 4** § 4.13.
- [seaborn user guide](https://seaborn.pydata.org/tutorial.html)
- Waskom, [seaborn paper (JOSS, 2021)](https://joss.theoj.org/papers/10.21105/joss.03021)

<a id="t-secuencia"></a>

## Secuencia

Datos donde el orden importa: una serie, una frase, un audio.

Es un conjunto de datos donde la posición importa: reordenarlos cambia el significado. Una serie temporal, una frase o una señal de audio son secuencias, a menudo de largo variable. Los modelos para este tipo de datos, como redes recurrentes, convoluciones unidimensionales o Transformers, usan el orden y las dependencias entre posiciones. En Keras, las capas recurrentes esperan una forma de lote, pasos y características.

**Cuidado:** Mezclar los elementos dentro de la secuencia destruye la información; en series temporales tampoco partas al azar.

**Clases:** [Clase 135 — RNNs: neuronas recurrentes, BPTT](../../classes/parte-2-deep-learning/135-rnns-neuronas-recurrentes-bptt/README.md)

**Términos asociados:** [Timestep (`t`)](t.md#t-timestept) · [Estado oculto (`h_t`)](e.md#t-estadoocultoht) · [Forecasting](f.md#t-forecasting) · [Token](t.md#t-token)

**Fuentes de la clase 135:**

- Géron, **cap. 15** — *Recurrent Neural Networks*.
- Pascanu et al. (2013), *On the difficulty of training RNNs*.
- [Keras RNN guide](https://keras.io/guides/working_with_rnns/).

<a id="t-secuencial"></a>

## Secuencial

Cada modelo se entrena después de ver los errores de los anteriores.

Describe cómo trabaja el boosting: los modelos se entrenan uno detrás de otro y cada uno considera los errores acumulados hasta ese momento. AdaBoost da más peso a las filas mal clasificadas; el gradient boosting ajusta cada modelo para reducir la pérdida que queda. Esto permite corregir sesgo progresivamente, a diferencia del bagging, cuyos modelos son independientes. La contracara es que la secuencia de modelos no se puede entrenar en paralelo del mismo modo.

**Cuidado:** Al insistir en los errores, puede terminar persiguiendo etiquetas mal puestas o valores atípicos.

**Clases:** [Clase 088 — Boosting: AdaBoost y Gradient Boosting](../../classes/parte-1-machine-learning-clasico/088-boosting-adaboost-gradient-boosting/README.md)

**Términos asociados:** [Modelo débil](m.md#t-modelodebil) · [Peso de una fila](p.md#t-pesodeunafila) · [Bagging](b.md#t-bagging) · [Early stopping](e.md#t-earlystopping)

**Fuentes de la clase 088:**

- Géron, **Hands-On Machine Learning**, 3ra ed., cap. 7 — "Ensemble Learning and Random Forests", sección **Boosting**.
- scikit-learn user guide: [Ensemble methods → Boosting](https://scikit-learn.org/1.8/modules/ensemble.html#adaboost).
- Friedman, J. (2001). *Greedy Function Approximation: A Gradient Boosting Machine*. Annals of Statistics.
- Freund & Schapire (1997). *A Decision-Theoretic Generalization of On-Line Learning and an Application to Boosting*.

<a id="t-seedsemilla"></a>

## Seed (semilla)

Estado inicial del PRNG. Mismo seed y mismas llamadas → misma secuencia con la misma versión de NumPy. Es la base de la reproducibilidad científica.

Fija el punto de arranque del generador, de modo que otra persona, o vos mismo más tarde, obtenga los mismos sorteos. Es útil para depurar, comparar modelos con la misma partición y documentar resultados. La repetición depende de usar la misma semilla, hacer las mismas llamadas en el mismo orden y mantener la versión de la librería. Conviene declararla una sola vez, en un lugar visible del código, y pasar el generador a las funciones.

**Ejemplo:** Si insertás una llamada nueva antes de partir los datos, la partición cambia aunque la semilla sea la misma.

**Cuidado:** Probar semillas hasta que el resultado se vea mejor es hacer trampa; si el resultado varía mucho, reportá esa variación.

**Clases:** [Clase 021 — NumPy: aleatoriedad y semillas](../../classes/parte-0-prerrequisitos/021-numpy-aleatoriedad-y-semillas/README.md)

**Términos asociados:** [Generador (`rng`)](g.md#t-generadorrng) · [Generador pseudoaleatorio (PRNG)](g.md#t-generadorpseudoaleatorioprng) · [Reproducible](r.md#t-reproducible) · [Semilla (`seed`)](s.md#t-semillaseed)

**Contenidos asociados:** `np.random.default_rng(seed)`; Distribuciones continuas: uniform, normal, exponential, gamma, beta; Distribuciones discretas: integers, binomial, poisson; `permutation` y `choice`; Reproducibilidad: por qué importa; Múltiples generadores independientes

**Fuentes de la clase 021:**

- [NumPy `random.Generator`](https://numpy.org/doc/2.4/reference/random/generator.html)
- [NEP 19 — Random number generator policy](https://numpy.org/neps/nep-0019-rng-policy.html)
- Press et al., *Numerical Recipes* 3e — cap. 7 *Random Numbers*.

<a id="t-selectorcss"></a>

## Selector CSS

Un patrón para señalar elementos, como `.precio`.

Es un patrón corto que describe qué elementos de una página querés. Podés pedir por clase, por identificador, por etiqueta, por atributo o por su ubicación dentro de otro. En BeautifulSoup lo usás con `select`, que devuelve todas las coincidencias, o `select_one`, que devuelve la primera. Conviene que sea tan específico como necesario y no más, para resistir cambios menores de la página.

**Ejemplo:** `soup.select_one(".precio").get_text(strip=True)`

**Cuidado:** Si la lista sale vacía, revisá que el elemento exista en el HTML descargado.

**Clases:** [Clase 048 — Web scraping con BeautifulSoup](../../classes/parte-0-prerrequisitos/048-web-scraping-con-beautifulsoup/README.md)

**Términos asociados:** [CSS selector](c.md#t-cssselector) · [BeautifulSoup](b.md#t-beautifulsoup) · [HTML](h.md#t-html)

**Contenidos asociados:** HTTP → HTML → parser tree; BeautifulSoup: find vs select; Extracción de texto y atributos; Páginas dinámicas (JS) — `requests` no las renderiza; robots.txt — qué dice y por qué respetar; Ética: ToS, rate limiting, datos personales

**Fuentes de la clase 048:**

- Mitchell, *Web Scraping with Python* 2e, caps. 1-3.
- [BeautifulSoup docs](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [quotes.toscrape.com](https://quotes.toscrape.com/) (sitio para practicar)
- [Google — robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

<a id="t-semaforo"></a>

## Semáforo

Contador que limita cuántas tareas entran a la vez.

Controla cuántas tareas pueden estar a la vez en una sección del código. Tiene un contador: cada tarea que entra toma un permiso y al salir lo devuelve; si no quedan, espera. Con `asyncio.Semaphore` evitás lanzar una avalancha de pedidos contra una API. Usalo junto con `gather`, que lanza las tareas mientras el semáforo regula el ritmo. Limita simultaneidad, no pedidos por segundo.

**Ejemplo:** `limite = asyncio.Semaphore(5)` y dentro de la tarea `async with limite: ...`

**Cuidado:** Si creás un semáforo nuevo dentro de cada tarea, no limita nada.

**Clases:** [Clase 049 — async / httpx / aiohttp para data scientists](../../classes/parte-0-prerrequisitos/049-async-httpx-aiohttp-para-data-scientists/README.md)

**Términos asociados:** [Concurrencia](c.md#t-concurrencia) · [Rate limiting](r.md#t-ratelimiting) · [`await`](a.md#t-await) · [Coroutine](c.md#t-coroutine)

**Fuentes de la clase 049:**

- [httpx docs](https://www.python-httpx.org/)
- [asyncio docs](https://docs.python.org/3.12/library/asyncio.html)
- [aiohttp docs](https://docs.aiohttp.org/)
- Beazley, D. *Python Concurrency from the Ground Up* (PyCon 2015).
- [tenacity](https://tenacity.readthedocs.io/) para retries.

<a id="t-semilla"></a>

## Semilla

El número que fija una secuencia aleatoria.

Los números aleatorios de la computadora salen de un procedimiento determinista. La semilla fija su punto de partida: con la misma semilla, el mismo generador y las mismas llamadas, obtenés la misma secuencia. Sirve para depurar, comparar cambios y compartir resultados repetibles. Fijala al crear el generador. No elijas una según cuál da el mejor resultado, y no la uses como fuente de seguridad.

**Ejemplo:** Dos ejecuciones con `default_rng(7)` producen la misma muestra.

**Cuidado:** Para contraseñas o tokens usá el módulo `secrets`, no un generador con semilla.

**Clases:** [Clase 014 — NumPy: tipos, creación, atributos](../../classes/parte-0-prerrequisitos/014-numpy-tipos-creacion-atributos/README.md) · [Clase 228 — Reproducibilidad: seeds, lock files, versionado de datasets](../../classes/parte-7-etica-fairness-privacidad/228-reproducibilidad-seeds-lock-files-versionado-de-datasets/README.md)

**Términos asociados:** [`Generator` (random)](g.md#t-generatorrandom) · [Reproducible](r.md#t-reproducible)

**Contenidos asociados:** `ndarray`: memoria contigua + dtype fijo; Creación: `array`, `zeros`, `arange`, `linspace`; `dtype`: int8/16/32/64, float32/64, bool; Atributos: shape, dtype, ndim, size, nbytes; `astype` y promoción de tipos; `random` moderno: `default_rng(seed)`

**Fuentes de la clase 014:**

- VanderPlas, **cap. 2**, §§ 2.1–2.2 *Understanding Data Types* + *The Basics of NumPy Arrays*.
- [NumPy user guide — Array creation](https://numpy.org/doc/2.4/user/basics.creation.html)
- [NumPy dtypes](https://numpy.org/doc/2.4/reference/arrays.dtypes.html)
- [`Generator` random API](https://numpy.org/doc/2.4/reference/random/generator.html)

<a id="t-semillaseed"></a>

## Semilla (`seed`)

El punto de partida de la secuencia.

Es el entero que le das al generador para decidir dónde empieza su secuencia. Resuelve el problema de que un análisis con sorteos dé resultados distintos en cada ejecución, lo que complica depurar y comparar. Con la semilla fijada, las mismas operaciones en el mismo orden y con la misma versión entregan los mismos valores. El número elegido no tiene significado especial: lo importante es dejarlo escrito junto al experimento.

**Ejemplo:** Al escribir default_rng con la semilla 42, la muestra sorteada coincide entre dos ejecuciones del script.

**Cuidado:** Fijar la semilla de NumPy no fija la de otras librerías que mantienen su propio generador.

**Clases:** [Clase 021 — NumPy: aleatoriedad y semillas](../../classes/parte-0-prerrequisitos/021-numpy-aleatoriedad-y-semillas/README.md)

**Términos asociados:** [Seed (semilla)](s.md#t-seedsemilla) · [Generador (`rng`)](g.md#t-generadorrng) · [Reproducible](r.md#t-reproducible)

**Contenidos asociados:** `np.random.default_rng(seed)`; Distribuciones continuas: uniform, normal, exponential, gamma, beta; Distribuciones discretas: integers, binomial, poisson; `permutation` y `choice`; Reproducibilidad: por qué importa; Múltiples generadores independientes

**Fuentes de la clase 021:**

- [NumPy `random.Generator`](https://numpy.org/doc/2.4/reference/random/generator.html)
- [NEP 19 — Random number generator policy](https://numpy.org/neps/nep-0019-rng-policy.html)
- Press et al., *Numerical Recipes* 3e — cap. 7 *Random Numbers*.

<a id="t-senal"></a>

## Señal

La relación real que querés aprender.

Es la parte de los datos que refleja una relación real y repetible entre las entradas y lo que querés predecir. Es lo que un modelo debería aprender, a diferencia del ruido. No se observa por separado: se infiere cuando un patrón se sostiene en datos no vistos. Si ningún modelo supera una referencia simple, puede que la señal sea débil, que falten variables o que haya un problema en los datos.

**Ejemplo:** La tendencia de que viviendas más grandes tengan precios más altos.

**Cuidado:** Un patrón fuerte solo en entrenamiento puede ser casualidad o fuga de información.

**Clases:** [Clase 051 — Desafíos del ML: overfitting, underfitting, datos insuficientes](../../classes/parte-1-machine-learning-clasico/051-desafios-del-ml-overfitting-underfitting-datos-insuficientes/README.md)

**Términos asociados:** [Ruido](r.md#t-ruido) · [Baseline](b.md#t-baseline) · [Generalización](g.md#t-generalizacion)

**Contenidos asociados:** Datos insuficientes; Datos no representativos (sampling bias); Datos de mala calidad (outliers, NaN, ruido); Features irrelevantes / feature engineering; Overfitting; Underfitting; Regularización (L1/L2, early stopping, dropout)

**Fuentes de la clase 051:**

- Géron, **cap. 1** § "Main challenges of machine learning" y § "Testing and validating".
- [sklearn — Validation curves](https://scikit-learn.org/1.8/modules/learning_curve.html)
- [sklearn — Underfitting vs. overfitting](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_underfitting_overfitting.html)
- Banko & Brill (2001), *Scaling to very very large corpora for natural language disambiguation*.
- Halevy, Norvig & Pereira (2009), *The Unreasonable Effectiveness of Data*.

<a id="t-sensibilidadf"></a>

## Sensibilidad (`Δf`)

Cuánto puede cambiar el resultado como máximo entre vecinos.

Mide cuánto puede influir como máximo una persona en el resultado de una consulta, comparando bases vecinas. Determina cuánto ruido hace falta: más sensibilidad, más ruido para el mismo épsilon. Un conteo tiene sensibilidad uno; para sumas o medias hay que recortar los valores a un rango fijado de antemano. No confundir con la sensibilidad en el sentido de recall.

**Ejemplo:** Media de 1000 valores entre 0 y 100, reemplazando a alguien: 0,1.

**Cuidado:** Elegir las cotas mirando los datos privados también filtra información.

**Clases:** [Clase 225 — Privacidad diferencial: intro](../../classes/parte-7-etica-fairness-privacidad/225-privacidad-diferencial-intro/README.md)

**Términos asociados:** [Datasets vecinos](d.md#t-datasetsvecinos) · [Ruido de Laplace](r.md#t-ruidodelaplace) · [`ε` (épsilon)](simbolos.md#t-epsilon) · [Clipping](c.md#t-clipping)

**Contenidos asociados:** Anonimización falla (Netflix Prize, AOL search logs); Definición (ε, δ)-DP y datasets vecinos; Sensibilidad `Δf`; Mecanismos Laplace y Gaussiano; Composición y post-processing; DP-SGD (Abadi 2016)

**Fuentes de la clase 225:**

- Dwork, McSherry, Nissim, Smith. [*Calibrating Noise to Sensitivity in Private Data Analysis*](https://link.springer.com/chapter/10.1007/11681878_14) (TCC 2006) — el paper original que define DP.
- Dwork, C., Roth, A. [*The Algorithmic Foundations of Differential Privacy*](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf) (Foundations and Trends, 2014) — el libro de referencia.
- Abadi et al. [*Deep Learning with Differential Privacy*](https://arxiv.org/abs/1607.00133) (CCS 2016) — DP-SGD + moments accountant.
- [Opacus](https://opacus.ai/) — DP-SGD en PyTorch (Meta).
- [TensorFlow Privacy](https://github.com/tensorflow/privacy) — DP-SGD en TF/Keras (Google).
- [IBM diffprivlib](https://github.com/IBM/differential-privacy-library) — mecanismos básicos sklearn-compatible.

<a id="t-serializar"></a>

## Serializar

Convertir una estructura en una secuencia de bytes.

Los objetos en memoria no se pueden escribir en un archivo ni enviar por red tal como están. Serializar es convertirlos en una secuencia de bytes con un formato definido, para después reconstruirlos. En TensorFlow, cada ejemplo se serializa antes de guardarlo en un TFRecord. La elección del formato afecta tamaño, velocidad y compatibilidad entre lenguajes. Siempre necesitás saber cómo se escribió para poder leerlo.

**Cuidado:** No deserialices con pickle archivos de origen no confiable: pueden ejecutar código.

**Clases:** [Clase 125 — TFRecord](../../classes/parte-2-deep-learning/125-tfrecord/README.md)

**Términos asociados:** [Protobuf](p.md#t-protobuf) · [Registro](r.md#t-registro) · [Schema](s.md#t-schema) · [Exportar](e.md#t-exportar)

**Fuentes de la clase 125:**

- Géron, **cap. 13** — *The TFRecord Format*.
- [TF — TFRecord and tf.train.Example](https://www.tensorflow.org/tutorials/load_data/tfrecord).
- [WebDataset](https://github.com/webdataset/webdataset) — alternativa PyTorch.
- [Hugging Face datasets](https://huggingface.co/docs/datasets/) — alternativa moderna multi-framework.

<a id="t-serietemporal"></a>

## Serie temporal

Datos ordenados en el tiempo, donde el orden importa.

Es un conjunto de observaciones indexadas por tiempo, donde el orden contiene información: tendencia, estacionalidad y dependencia con valores anteriores. Eso cambia la forma de trabajar: no se mezcla al azar, las variables se construyen con el pasado y la evaluación avanza hacia el futuro. Antes de modelar, ordená, revisá frecuencia, huecos y duplicados, y graficá. Compará siempre con una referencia simple, como repetir el último valor.

**Ejemplo:** Ventas diarias de una tienda ordenadas por fecha.

**Cuidado:** Si faltan fechas, un desplazamiento por filas no equivale siempre al mismo lapso.

**Clases:** [Clase 053 — Validación temporal: TimeSeriesSplit, walk-forward, blocking](../../classes/parte-1-machine-learning-clasico/053-validacion-temporal-timeseries-walk-forward/README.md)

**Términos asociados:** [Walk-forward](w.md#t-walkforward) · [Lag](l.md#t-lag) · [Horizonte](h.md#t-horizonte) · [Leak temporal](l.md#t-leaktemporal)

**Fuentes de la clase 053:**

- Bergmeir & Benítez (2012), *On the use of cross-validation for time series predictor evaluation*.
- López de Prado (2018), *Advances in Financial Machine Learning*, cap. 7.
- [`sklearn.model_selection.TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html).
- Hyndman & Athanasopoulos, *Forecasting: Principles and Practice*.

<a id="t-series"></a>

## `Series`

Estructura 1D = ndarray + index labelled. `s[label]` accede por etiqueta, `s.iloc[N]` por posición. Característica clave: el index permite alineación automática entre Series.

Es la pieza básica de pandas: una columna de valores acompañada de etiquetas. Resuelve el problema de perder la identidad de cada dato al trabajar con arrays desnudos. Podés acceder por etiqueta con loc o por posición con iloc, aplicar operaciones vectorizadas y combinar Series que se emparejan solas por su index. Cada columna que sacás de un DataFrame es una Series, con un único dtype y un nombre.

**Ejemplo:** Una Series de ventas con los nombres de las tiendas como index permite pedir directamente la venta de una tienda.

**Cuidado:** Si el index es de enteros, escribir corchetes simples puede confundir etiqueta con posición; usá loc o iloc.

**Clases:** [Clase 022 — Pandas: Series y DataFrame](../../classes/parte-0-prerrequisitos/022-pandas-series-y-dataframe/README.md)

**Términos asociados:** [`DataFrame`](d.md#t-dataframe) · [`Index`](i.md#t-index) · [Etiqueta](e.md#t-etiqueta) · [Alineación automática](a.md#t-alineacionautomatica)

**Contenidos asociados:** Series = ndarray + index; DataFrame = dict de Series alineadas; Construcción desde 5 fuentes; `.loc` vs `.iloc` vs `[]`; Index labels vs posición; `info` y `describe` como first-look

**Fuentes de la clase 022:**

- VanderPlas, **cap. 3** §§ 3.1, 3.2.
- [pandas user guide — DataFrame](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/dsintro.html)
- [Palmer Penguins](https://github.com/allisonhorst/palmerpenguins)
- [Polars user guide](https://docs.pola.rs/)

<a id="t-server"></a>

## Server

Programa que ofrece capacidades.

En MCP es el programa que ofrece capacidades a las aplicaciones con LLM: herramientas, recursos y prompts. Resuelve el problema de reescribir la misma integración para cada aplicación: la publicás una vez y cualquier host compatible la descubre e invoca. Puede correr en tu máquina, comunicándose por entrada y salida estándar, o remoto por HTTP. Armá uno cuando quieras exponer una base, una API o archivos a un asistente de forma estándar.

**Cuidado:** Cada server amplía lo que puede salir mal: dale los permisos mínimos y validá las entradas.

**Clases:** [Clase 153 — MCP (Model Context Protocol): herramientas y datos para LLMs](../../classes/parte-2-deep-learning/153-mcp-model-context-protocol/README.md)

**Términos asociados:** [Host](h.md#t-host) · [Client](c.md#t-client) · [Tool](t.md#t-tool) · [Resource](r.md#t-resource)

**Fuentes de la clase 153:**

- [MCP spec](https://modelcontextprotocol.io/).
- [MCP servers official repo](https://github.com/modelcontextprotocol/servers).
- [fastmcp](https://github.com/jlowin/fastmcp).
- Anthropic blog (Nov 2024), *Introducing the Model Context Protocol*.

<a id="t-service"></a>

## Service

Dirección estable que reparte pedidos entre pods listos.

Resuelve que los pods nacen y mueren con direcciones cambiantes. En Kubernetes es un nombre y una dirección estables que seleccionan pods por sus etiquetas y reparten el tráfico entre los que están listos según su readiness. Quien consume el modelo apunta al Service y no necesita saber cuántas réplicas hay ni dónde están. Usalo para exponer un conjunto de pods dentro del clúster o hacia afuera.

**Cuidado:** Un pod que corre pero no recibe tráfico suele tener la readiness fallando o etiquetas que no coinciden con el selector.

**Clases:** [Clase 200 — Kubernetes para servir modelos a escala](../../classes/parte-4-mlops/200-kubernetes-para-servir-modelos-a-escala/README.md)

**Términos asociados:** [Pod](p.md#t-pod) · [Probe](p.md#t-probe) · [HPA](h.md#t-hpa)

**Contenidos asociados:** Pod, Deployment, ReplicaSet, Service; Probes (liveness, readiness, startup); Resources: requests vs limits; HPA: CPU + custom metrics (latency, queue depth); Rolling update + rollback; Ingress + service mesh (mention)

**Fuentes de la clase 200:**

- Burns et al. *Kubernetes: Up and Running* (3ª ed., O'Reilly, 2022).
- [Kubernetes docs](https://kubernetes.io/docs/concepts/) — *Workloads*, *Services*, *Scheduling, Preemption and Eviction*.
- [Probes guide](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/) — patrones correctos.
- [Horizontal Pod Autoscaler walkthrough](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/).
- [Kind quickstart](https://kind.sigs.k8s.io/docs/user/quick-start/) — cluster local en segundos.

<a id="t-servicioadministrado"></a>

## Servicio administrado

El proveedor opera las máquinas; vos configurás qué correr.

Es un servicio donde el proveedor opera las máquinas y la infraestructura, y vos configurás qué correr: modelo, tipo de máquina y escalado. Vertex AI es un ejemplo. Ahorra instalar, actualizar y vigilar servidores, a cambio de costo, límites y dependencia del proveedor. Usalo cuando el equipo no quiere o no puede mantener su propia plataforma. Compará ese costo con el de operar la plataforma vos.

**Cuidado:** Sigue siendo tu responsabilidad controlar permisos, calidad del modelo y gasto: las réplicas desplegadas facturan aunque no reciban pedidos.

**Clases:** [Clase 168 — Despliegue en Vertex AI](../../classes/parte-2-deep-learning/168-despliegue-en-vertex-ai/README.md)

**Términos asociados:** [Model Registry](m.md#t-modelregistry) · [Réplica](r.md#t-replica) · [Traffic split](t.md#t-trafficsplit) · [Custom job](c.md#t-customjob)

**Fuentes de la clase 168:**

- Géron, **cap. 19** — *Deploying a Model to Vertex AI*.
- [Vertex AI docs](https://cloud.google.com/vertex-ai/docs).
- [SageMaker docs](https://docs.aws.amazon.com/sagemaker/).
- [Modal](https://modal.com/), [Replicate](https://replicate.com/).

<a id="t-servidor"></a>

## Servidor

Coordina las rondas y combina los modelos.

En aprendizaje federado es el coordinador: elige qué clientes participan, les envía el modelo actual, recibe sus versiones y las combina, normalmente con un promedio ponderado. No necesita los datos originales, pero ve las actualizaciones individuales salvo que se use agregación segura. Es una pieza de confianza y de infraestructura: debe manejar desconexiones, costos de comunicación y aportes defectuosos o maliciosos.

**Cuidado:** La agregación segura y los filtros de robustez entran en tensión, porque estos quieren ver cada aporte.

**Clases:** [Clase 226 — Federated learning: intro](../../classes/parte-7-etica-fairness-privacidad/226-federated-learning-intro/README.md)

**Términos asociados:** [Cliente](c.md#t-cliente) · [Ronda](r.md#t-ronda) · [FedAvg](f.md#t-fedavg) · [Fuga de gradiente](f.md#t-fugadegradiente)

**Contenidos asociados:** Setup FL: server + clientes + rondas; FedAvg: muestreo, local epochs, agregación ponderada; Cross-device vs cross-silo; Heterogeneidad: non-IID + system + partial; Ataques: model poisoning, gradient leakage (DLG); Defensas: secure aggregation, DP, Krum/Median

**Fuentes de la clase 226:**

- McMahan, B., Moore, E., Ramage, D., Hampson, S., Arcas, B. *Communication-Efficient Learning of Deep Networks from Decentralized Data* (AISTATS 2017) — el paper original de FedAvg: <https://arxiv.org/abs/1602.05629>.
- Kairouz, P. et al. *Advances and Open Problems in Federated Learning* (FnTML 2021) — survey canónico, 50+ autores: <https://arxiv.org/abs/1912.04977>.
- Zhu, L., Liu, Z., Han, S. *Deep Leakage from Gradients* (NeurIPS 2019) — el ataque de reconstrucción desde gradientes: <https://arxiv.org/abs/1906.08935>.
- Bonawitz, K. et al. *Practical Secure Aggregation for Privacy-Preserving Machine Learning* (CCS 2017) — el protocolo de Google.
- [Flower framework](https://flower.dev/) — librería FL agnóstica al framework ML.
- Li, T., Sahu, A., Talwalkar, A., Smith, V. *Federated Learning: Challenges, Methods, and Future Directions* (IEEE Signal Processing, 2020).

<a id="t-serving"></a>

## Serving

Atender solicitudes de un modelo en producción.

Es poner un modelo a atender solicitudes de forma continua. Además de ejecutar inferencia, hay que agrupar pedidos, administrar memoria, exponer una API, escalar y monitorear. En modelos de lenguaje, motores como vLLM o TGI optimizan el procesamiento por lotes y la caché de atención. Evaluá latencia, caudal y costo con una carga parecida a la real antes de elegir configuración.

**Cuidado:** Un modelo que responde bien a una solicitud aislada puede degradarse con muchas concurrentes.

**Clases:** [Clase 148 — LLMs aplicados: fine-tuning, prompting (+ LoRA / QLoRA, DPO, vLLM)](../../classes/parte-2-deep-learning/148-llms-aplicados-fine-tuning-prompting/README.md)

**Términos asociados:** [Servir](s.md#t-servir) · [Batching](b.md#t-batching) · [Throughput](t.md#t-throughput) · [TTFT](t.md#t-ttft) · [KV cache](k.md#t-kvcache)

**Fuentes de la clase 148:**

- Hu et al. (2021), *LoRA: Low-Rank Adaptation of Large Language Models*, ICLR.
- Dettmers et al. (2023), *QLoRA: Efficient Finetuning of Quantized LLMs*, NeurIPS.
- Rafailov et al. (2023), *Direct Preference Optimization*, NeurIPS.
- Kwon et al. (2023), *Efficient Memory Management for LLM Serving with PagedAttention*, SOSP.
- [PEFT docs](https://huggingface.co/docs/peft), [TRL docs](https://huggingface.co/docs/trl), [vLLM docs](https://docs.vllm.ai/).

<a id="t-servir"></a>

## Servir

Dejar un modelo cargado y respondiendo pedidos por red.

Es dejar un modelo cargado y respondiendo pedidos por la red. Resuelve cómo pasar de un archivo en un notebook a un servicio que otras aplicaciones consumen con un contrato estable. Un servidor como TF Serving carga versiones del modelo, expone endpoints y puede agrupar pedidos. Conviene cuando varios clientes necesitan predicciones en línea; si solo puntuás datos periódicamente, quizá alcance un proceso por lotes.

**Cuidado:** Antes de optimizar verificá que las predicciones servidas coincidan con las originales, incluido el preprocesamiento.

**Clases:** [Clase 166 — TF Serving + gRPC (+ ONNX, TensorRT, vLLM/TGI)](../../classes/parte-2-deep-learning/166-tf-serving-grpc/README.md)

**Términos asociados:** [SavedModel](s.md#t-savedmodel) · [REST / gRPC](r.md#t-restgrpc) · [Latencia P99](l.md#t-latenciap99) · [Réplica](r.md#t-replica)

**Fuentes de la clase 166:**

- Géron, **cap. 19** — *Deploying a Model to a Service*.
- [TF Serving docs](https://www.tensorflow.org/tfx/guide/serving).
- [ONNX docs](https://onnx.ai/), [ONNX Runtime](https://onnxruntime.ai/).
- [Triton Inference Server](https://github.com/triton-inference-server/server).
- [vLLM docs](https://docs.vllm.ai/), [TGI docs](https://huggingface.co/docs/text-generation-inference).

<a id="t-sesgo"></a>

## Sesgo

Error que persiste aunque promedies muchos modelos: la forma elegida no alcanza.

Nombra el error sistemático que aparece cuando el modelo no puede representar la relación real, por ejemplo una recta sobre una curva. Si entrenaras con muchas muestras distintas, el promedio de sus predicciones seguiría lejos de la verdad. Suele manifestarse como errores altos en entrenamiento y validación. Reducilo con un modelo más flexible, mejores variables o menos regularización; juntar más filas por sí solo no lo corrige.

**Cuidado:** No lo confundas con el sesgo social o de muestreo, que son otros significados de la palabra.

**Clases:** [Clase 072 — Curvas de aprendizaje y bias-variance tradeoff](../../classes/parte-1-machine-learning-clasico/072-curvas-de-aprendizaje-bias-variance/README.md)

**Términos asociados:** [Varianza](v.md#t-varianza) · [Bias-variance tradeoff](b.md#t-biasvariancetradeoff) · [Underfitting](u.md#t-underfitting) · [Ruido irreducible](r.md#t-ruidoirreducible)

**Fuentes de la clase 072:**

- Géron, A. *Hands-On Machine Learning*, 3ª ed., **cap. 4 — "Learning Curves"** y **cap. 7 — "Bias/Variance Tradeoff"**.
- scikit-learn user guide: [Validation curves: plotting scores to evaluate models](https://scikit-learn.org/1.8/modules/learning_curve.html).
- API: [`sklearn.model_selection.learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html).

<a id="t-sesgoalgoritmico"></a>

## Sesgo algorítmico

Diferencia sistemática en cómo un sistema trata o acierta según el grupo, y que causa un daño.

Describe fallas que no son errores aleatorios: un sistema trata o acierta de manera distinta según el grupo y eso perjudica a personas. Puede originarse en datos históricos, representación, medición, agregación, evaluación o despliegue, entre otras etapas. Identificar dónde entra orienta el arreglo, porque más filas no corrigen etiquetas sesgadas. Auditá métricas por grupo en cualquier modelo que afecte a personas.

**Ejemplo:** Buen promedio general y desempeño muy bajo en un grupo minoritario.

**Cuidado:** No encontrar diferencias en los grupos mirados no prueba nada sobre los demás.

**Clases:** [Clase 223 — Tipos de sesgo algorítmico y orígenes](../../classes/parte-7-etica-fairness-privacidad/223-tipos-de-sesgo-algoritmico-y-origenes/README.md)

**Términos asociados:** [Atributo sensible](a.md#t-atributosensible) · [Proxy](p.md#t-proxy) · [TPR / FPR](t.md#t-tprfpr) · [Tasa de selección](t.md#t-tasadeseleccion) · [Sampling bias](s.md#t-samplingbias)

**Contenidos asociados:** Sesgo histórico; Sesgo de representación; Sesgo de medición; Sesgo de agregación; Sesgo de evaluación; Sesgo de despliegue

**Fuentes de la clase 223:**

- Suresh, H., Guttag, J. [*A Framework for Understanding Sources of Harm throughout the ML Life Cycle*](https://arxiv.org/abs/1901.10002) (EAAMO 2021) — el framework canónico de los 6 tipos.
- Buolamwini, J., Gebru, T. [*Gender Shades: Intersectional Accuracy Disparities in Commercial Gender Classification*](http://proceedings.mlr.press/v81/buolamwini18a.html) (FAT* 2018) — el paper que disparó la auditoría algorítmica.
- Barocas, S., Hardt, M., Narayanan, A. [*Fairness and Machine Learning: Limitations and Opportunities*](https://fairmlbook.org/) (MIT Press, 2023) — caps. 1-2 (libre online).
- Mehrabi, N. et al. [*A Survey on Bias and Fairness in Machine Learning*](https://arxiv.org/abs/1908.09635) (ACM Computing Surveys, 2021).
- Angwin, J. et al. [*Machine Bias*](https://www.propublica.org/article/machine-bias-risk-assessments-in-criminal-sentencing) (ProPublica, 2016) — la investigación sobre COMPAS.
- Dastin, J. [*Amazon scraps secret AI recruiting tool that showed bias against women*](https://www.reuters.com/article/idUSKCN1MK0AG/) (Reuters, 2018).

<a id="t-session"></a>

## `Session`

Reuso de conexión TCP/TLS entre requests. Mantiene cookies. Suele ser bastante más rápido que `requests.get` repetido para múltiples requests al mismo host (la ganancia depende de la latencia).

Es el objeto de `requests` que conserva configuración y conexiones entre pedidos. Al reutilizar la conexión con un mismo servidor se evita repetir la negociación inicial, y además mantiene cookies y encabezados comunes. También es donde montás un adaptador con política de reintentos. Usala cuando vas a hacer varios pedidos, como recorrer páginas. Para uno aislado no aporta mucho. La mejora de velocidad depende de la latencia y del servidor.

**Ejemplo:** `with requests.Session() as s: r = s.get(url, timeout=10)`

**Cuidado:** No definas el `timeout` como atributo de la sesión, porque no se aplica: pasalo en cada pedido.

**Clases:** [Clase 047 — APIs REST con requests](../../classes/parte-0-prerrequisitos/047-apis-rest-con-requests/README.md)

**Términos asociados:** [`requests`](r.md#t-requests) · [Timeout](t.md#t-timeout) · [Paginación](p.md#t-paginacion) · [Bearer token](b.md#t-bearertoken)

**Contenidos asociados:** Métodos HTTP: GET, POST, PUT, DELETE; Status codes: 2xx/3xx/4xx/5xx; Params, headers, body; Autenticación: Bearer token, API key; Paginación: offset/limit, cursor, link header; Rate limiting + retry exponencial; `requests.Session` para reuso

**Fuentes de la clase 047:**

- [requests docs](https://requests.readthedocs.io/)
- [urllib3 Retry](https://urllib3.readthedocs.io/en/2.7.0/reference/urllib3.util.html#urllib3.util.Retry)
- [GitHub REST API](https://docs.github.com/en/rest)
- [HTTP status codes (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [httpx docs](https://www.python-httpx.org/)
- [asyncio + Jupyter (autoawait)](https://ipython.readthedocs.io/en/9.12.0/interactive/autoawait.html)

<a id="t-settingwithcopywarning"></a>

## `SettingWithCopyWarning`

Aviso de pandas **2.x** (pandas 3 lo eliminó): "estoy haciendo algo ambiguo, puede que tu asignación se pierda". Causado por chaining o asignación sobre subset no-explícito. Solución universal: `.loc[cond, col] = x` en una sola operación.

Es la advertencia con la que pandas 2.x señalaba que una asignación podía estar cayendo sobre una copia y perderse. No siempre indicaba un error real, pero sí código ambiguo. Para resolverla, asigná con una sola llamada a loc sobre la tabla original, o si querés trabajar sobre un subconjunto independiente, creá la copia explícitamente con copy. Pandas 3 adopta Copy-on-Write y elimina este aviso porque el comportamiento pasa a ser predecible.

**Cuidado:** Silenciar la advertencia no arregla nada; y que en pandas 3 no aparezca no significa que el encadenado ahora modifique el original.

**Clases:** [Clase 023 — Pandas: indexación (loc, iloc, at, iat)](../../classes/parte-0-prerrequisitos/023-pandas-indexacion-loc-iloc-at-iat/README.md)

**Términos asociados:** [Indexer chaining (`df[cond][col] = x`)](i.md#t-indexerchainingdfcondcolx) · [`.loc[fila, col]`](simbolos.md#t-locfilacol) · [Copia](c.md#t-copia)

**Contenidos asociados:** `[]` directo: shortcut con quirks; `.loc`: por label, slicing inclusivo; `.iloc`: por posición, slicing exclusivo (como Python); `.at` / `.iat`: single value; Mask + loc para filtros con asignación; Asignación encadenada: qué es y cómo evitarla

**Fuentes de la clase 023:**

- VanderPlas, **cap. 3** § 3.3.
- [pandas Indexing user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/indexing.html)
- [SettingWithCopyWarning explained](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/indexing.html#returning-a-view-versus-a-copy)

<a id="t-severidad"></a>

## Severidad

Si una falla frena el proceso o solo avisa.

Define qué pasa cuando una regla de calidad falla. Una falla crítica detiene el proceso porque seguir produciría resultados erróneos, como un cambio de esquema; una de aviso queda registrada para que alguien la revise sin frenar. Separarlas evita tanto dejar pasar errores graves como bloquear todo por detalles, que termina en equipos que ignoran las alertas. Decidila según el daño posible y revisala con la experiencia.

**Cuidado:** Un ingreso multiplicado por cien que solo genera aviso puede indicar una severidad mal elegida.

**Clases:** [Clase 206 — Testing de datos: Great Expectations, Deequ](../../classes/parte-4-mlops/206-testing-de-datos-great-expectations-deequ/README.md)

**Términos asociados:** [Expectativa](e.md#t-expectativa) · [Suite](s.md#t-suite) · [Gate](g.md#t-gate) · [Lote](l.md#t-lote)

**Contenidos asociados:** Por qué unit tests no alcanzan en data pipelines; Expectation Suite: schema + business rules; Profiling automático; Data Docs: docs ejecutables; Checkpoints e integración con pipelines; Deequ para Spark scale

**Fuentes de la clase 206:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 4** — *Training Data*.
- [Great Expectations docs](https://docs.greatexpectations.io/docs/) — 1.x es la versión actual (rompió compat con 0.x).
- [Pandera docs](https://pandera.readthedocs.io/) — schema validation for pandas/polars.
- [PyDeequ](https://github.com/awslabs/python-deequ) — Spark-scale data testing.
- Schelter et al. *Automating large-scale data quality verification* (VLDB 2018) — paper de Deequ.

<a id="t-sft"></a>

## SFT

Ajuste supervisado con pares instrucción y respuesta.

El ajuste fino supervisado entrena un modelo de lenguaje con pares de instrucción y respuesta deseada, para que aprenda a seguir pedidos en cierto formato y estilo. Se parte de un modelo preentrenado y se minimiza el error al predecir la respuesta. Usalo cuando el prompting no alcanza y tenés ejemplos de calidad. Es también el paso previo habitual a métodos de alineamiento como DPO.

**Cuidado:** El modelo copia los defectos de los ejemplos, y con pocos datos puede perder capacidades previas.

**Clases:** [Clase 148 — LLMs aplicados: fine-tuning, prompting (+ LoRA / QLoRA, DPO, vLLM)](../../classes/parte-2-deep-learning/148-llms-aplicados-fine-tuning-prompting/README.md)

**Términos asociados:** [Fine-tuning](f.md#t-finetuning) · [LoRA](l.md#t-lora) · [DPO](d.md#t-dpo) · [Modelo de referencia](m.md#t-modelodereferencia)

**Fuentes de la clase 148:**

- Hu et al. (2021), *LoRA: Low-Rank Adaptation of Large Language Models*, ICLR.
- Dettmers et al. (2023), *QLoRA: Efficient Finetuning of Quantized LLMs*, NeurIPS.
- Rafailov et al. (2023), *Direct Preference Optimization*, NeurIPS.
- Kwon et al. (2023), *Efficient Memory Management for LLM Serving with PagedAttention*, SOSP.
- [PEFT docs](https://huggingface.co/docs/peft), [TRL docs](https://huggingface.co/docs/trl), [vLLM docs](https://docs.vllm.ai/).

<a id="t-sgdclassifier"></a>

## `SGDClassifier`

Clasificador lineal entrenado con Stochastic Gradient Descent. Procesa instancias **de a una** (o mini-batch), lo que lo hace ideal para datasets grandes y aprendizaje online. Sensible al `random_state` (fijarlo siempre para reproducibilidad).

Entrena clasificadores lineales cuando los datos son muchos o llegan de a poco. Actualiza los pesos recorriendo las muestras una por una, y según la función de pérdida se comporta como un SVM lineal o una regresión logística, entre otros. Admite aprendizaje incremental con partial_fit. Usalo con conjuntos grandes o dispersos. Escalá las variables, porque es muy sensible a su magnitud, y fijá la semilla para reproducir resultados.

**Clases:** [Clase 062 — Clasificación binaria con MNIST](../../classes/parte-1-machine-learning-clasico/062-clasificacion-binaria-con-mnist/README.md)

**Términos asociados:** [Stochastic Gradient Descent (SGD)](s.md#t-stochasticgradientdescentsgd) · [Feature scaling](f.md#t-featurescaling) · [`decision_function(X)`](d.md#t-decisionfunctionx) · [Hinge loss](h.md#t-hingeloss)

**Contenidos asociados:** `fetch_openml('mnist_784')`; Target binario 5 vs no-5; `SGDClassifier(random_state=42)`; `cross_val_score` + `StratifiedKFold`; Accuracy paradox; `predict` vs `decision_function` vs `predict_proba`

**Fuentes de la clase 062:**

- Géron, **cap. 3** § "Training a Binary Classifier" y "Measuring Accuracy Using Cross-Validation".
- [sklearn `SGDClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDClassifier.html)
- [sklearn `fetch_openml`](https://scikit-learn.org/1.8/modules/generated/sklearn.datasets.fetch_openml.html)
- [sklearn `StratifiedKFold`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.StratifiedKFold.html)

<a id="t-shadow"></a>

## Shadow

El modelo nuevo calcula en paralelo y su respuesta no se usa.

Permite probar un modelo nuevo con tráfico real sin afectar a nadie. Cada pedido se envía también al candidato, pero al usuario solo llega la respuesta del modelo actual; ambas se registran. Así se detectan errores con entradas inesperadas, latencia y desacuerdos. Usalo antes de un canary. No mide cómo reaccionaría el usuario, porque nunca ve la salida nueva, y consume capacidad adicional.

**Cuidado:** Si el modelo produce efectos como cobrar o enviar correos, hay que aislarlos antes.

**Clases:** [Clase 204 — Shadow deployment y canary releases](../../classes/parte-4-mlops/204-shadow-deployment-y-canary-releases/README.md)

**Términos asociados:** [Canary](c.md#t-canary) · [Champion](c.md#t-champion) · [Challenger](c.md#t-challenger) · [Shadow deploy](s.md#t-shadowdeploy)

**Contenidos asociados:** Shadow vs canary vs blue-green vs A/B; Implementación: app-level vs infra-level; Métrica de "salud" del canary; Rollback automático; Análisis de shadow data; A/B test riguroso

**Fuentes de la clase 204:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 11** — *Model Deployment* y *Continuous Delivery*.
- Fowler, M. — [*CanaryRelease*](https://martinfowler.com/bliki/CanaryRelease.html) y [*BlueGreenDeployment*](https://martinfowler.com/bliki/BlueGreenDeployment.html).
- [Istio Traffic Splitting tutorial](https://istio.io/latest/docs/tasks/traffic-management/traffic-shifting/).
- Kohavi, R. et al. *Trustworthy Online Controlled Experiments* (Cambridge, 2020) — la biblia del A/B test.
- [LaunchDarkly](https://launchdarkly.com/) / [Unleash](https://www.getunleash.io/) — feature flags as a service.

<a id="t-shadowdeploy"></a>

## Shadow deploy

El modelo nuevo recibe los mismos requests que el viejo pero **sus predicciones no se devuelven al usuario** — se loguean para comparar. Cero riesgo, ideal para validar en datos reales antes del switch.

Permite probar un modelo con tráfico real sin que sus errores lleguen a nadie. Cada pedido llega al modelo vigente, que responde al usuario, y también al candidato, cuya salida solo se registra. Después comparás predicciones, latencia y fallos entre ambos. Conviene antes de un cambio importante o cuando un error es caro. Duplica cómputo y no muestra cómo reaccionaría el usuario ante las predicciones nuevas, algo que requiere un canary o un test A/B.

**Cuidado:** El riesgo para el usuario es bajo, no nulo, si el modelo en sombra comparte recursos o dispara efectos secundarios.

**Clases:** [Clase 059 — Launch, monitoreo y mantenimiento de modelos](../../classes/parte-1-machine-learning-clasico/059-launch-monitoreo-y-mantenimiento/README.md)

**Términos asociados:** [Canary](c.md#t-canary) · [A/B test](a.md#t-abtest) · [Rollback](r.md#t-rollback) · [Producción](p.md#t-produccion)

**Contenidos asociados:** Pipeline de deploy: `joblib.dump`, contenedor, endpoint; Data drift (inputs cambian) vs. model drift (performance baja); Métricas de drift: PSI, KS-test, distancia de Wasserstein; Retraining: calendario, trigger por drift, trigger por KPI; Estrategias de release: shadow, canary, A/B; Alertas y observabilidad; Model Cards y Datasheets; Governance y rollback

**Fuentes de la clase 059:**

- Géron, **cap. 2** § *Launch, Monitor, and Maintain Your System*.
- Mitchell et al. (2019). [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993). FAT* 2019.
- Gebru et al. (2018). [*Datasheets for Datasets*](https://arxiv.org/abs/1803.09010).
- [HuggingFace Model Cards guide](https://huggingface.co/docs/hub/model-cards).
- [Google `model-card-toolkit`](https://github.com/tensorflow/model-card-toolkit).
- [EU AI Act — documentación técnica (Anexo IV)](https://artificialintelligenceact.eu/).

<a id="t-shape"></a>

## `shape`

Tupla con tamaño de cada dimensión: `(10,)` 1D, `(3, 4)` matriz, `(2, 3, 4)` tensor 3D. `len(shape)` = `ndim`. `prod(shape)` = `size` (total elementos).

Describe la estructura de un array: cuántos elementos hay a lo largo de cada dimensión. Saber leerla es esencial porque determina qué operaciones son válidas y qué significa cada eje. Revisala después de cargar datos, reorganizar o combinar arrays. `reshape` cambia la forma conservando la cantidad total de elementos, y `-1` deja que NumPy calcule una dimensión. Imprimirla es el primer paso al depurar.

**Ejemplo:** Una tabla de 100 observaciones y 3 variables tiene shape `(100, 3)`.

**Cuidado:** `(3,)` y `(3, 1)` no son lo mismo y se comportan distinto al operar.

**Clases:** [Clase 014 — NumPy: tipos, creación, atributos](../../classes/parte-0-prerrequisitos/014-numpy-tipos-creacion-atributos/README.md) · [Clase 016 — NumPy: agregaciones](../../classes/parte-0-prerrequisitos/016-numpy-agregaciones/README.md) · [Clase 017 — NumPy: broadcasting](../../classes/parte-0-prerrequisitos/017-numpy-broadcasting/README.md) · [Clase 102 — Keras Sequential API](../../classes/parte-2-deep-learning/102-keras-sequential-api/README.md) · [Clase 118 — TensorFlow: tensores, variables, operaciones](../../classes/parte-2-deep-learning/118-tensorflow-tensores-variables-operaciones/README.md)

**Términos asociados:** [`ndarray`](n.md#t-ndarray) · [`axis`](a.md#t-axis) · [Broadcasting](b.md#t-broadcasting) · [`np.newaxis`](n.md#t-npnewaxis)

**Contenidos asociados:** `ndarray`: memoria contigua + dtype fijo; Creación: `array`, `zeros`, `arange`, `linspace`; `dtype`: int8/16/32/64, float32/64, bool; Atributos: shape, dtype, ndim, size, nbytes; `astype` y promoción de tipos; `random` moderno: `default_rng(seed)`

**Fuentes de la clase 014:**

- VanderPlas, **cap. 2**, §§ 2.1–2.2 *Understanding Data Types* + *The Basics of NumPy Arrays*.
- [NumPy user guide — Array creation](https://numpy.org/doc/2.4/user/basics.creation.html)
- [NumPy dtypes](https://numpy.org/doc/2.4/reference/arrays.dtypes.html)
- [`Generator` random API](https://numpy.org/doc/2.4/reference/random/generator.html)

<a id="t-shard"></a>

## Shard

Uno de los varios archivos en que se divide un dataset.

Dividir un dataset grande en varios archivos permite leerlos en paralelo, repartirlos entre trabajadores y mezclar mejor el orden en que se procesan. Cada parte es un shard. Es habitual en TFRecord y en los pesos de modelos grandes que se descargan para el navegador. Elegí una cantidad que produzca archivos manejables: demasiados archivos diminutos agregan sobrecarga y muy pocos limitan el paralelismo.

**Cuidado:** En entrenamiento distribuido, asegurate de que cada trabajador reciba una porción distinta.

**Clases:** [Clase 125 — TFRecord](../../classes/parte-2-deep-learning/125-tfrecord/README.md) · [Clase 170 — TensorFlow.js (navegador)](../../classes/parte-2-deep-learning/170-tensorflow-js-navegador/README.md)

**Términos asociados:** [Sharding](s.md#t-sharding) · [Registro](r.md#t-registro) · [Pipeline de datos](p.md#t-pipelinededatos) · [`model.json`](m.md#t-modeljson)

**Fuentes de la clase 125:**

- Géron, **cap. 13** — *The TFRecord Format*.
- [TF — TFRecord and tf.train.Example](https://www.tensorflow.org/tutorials/load_data/tfrecord).
- [WebDataset](https://github.com/webdataset/webdataset) — alternativa PyTorch.
- [Hugging Face datasets](https://huggingface.co/docs/datasets/) — alternativa moderna multi-framework.

<a id="t-sharding"></a>

## Sharding

Repartir un objeto (pesos, estados) para que nadie guarde todo.

Es repartir un objeto grande, como pesos o estados del optimizador, de modo que ningún dispositivo guarde todo. Resuelve que un modelo no entre en una sola GPU o TPU, algo que replicarlo con paralelismo de datos no soluciona. Cada dispositivo conserva una parte y se comunica cuando necesita las demás. Usalo en modelos grandes, con APIs como FSDP o la de sharding de JAX.

**Cuidado:** Cambia memoria por comunicación y complica guardar y cargar checkpoints.

**Clases:** [Clase 172 — Entrenamiento multi-dispositivo, tf.distribute](../../classes/parte-2-deep-learning/172-entrenamiento-multi-dispositivo-tf-distribute/README.md)

**Términos asociados:** [All-reduce](a.md#t-allreduce) · [Batch por réplica](b.md#t-batchporreplica) · [`jit`](j.md#t-jit)

**Fuentes de la clase 172:**

- Géron, **cap. 19** — *Training Models Across Multiple Devices*.
- [tf.distribute guide](https://www.tensorflow.org/guide/distributed_training).
- [PyTorch DDP](https://pytorch.org/docs/2.13/notes/ddp.html), [FSDP](https://pytorch.org/docs/2.13/fsdp.html).
- [DeepSpeed](https://www.deepspeed.ai/).
- Rajbhandari et al. (2020), *ZeRO: Memory Optimizations Toward Training Trillion Parameter Models*.

<a id="t-sharexsharey"></a>

## `sharex` / `sharey`

Comparten escala entre axes del grid. Ideal para comparar distribuciones de la misma magnitud sin distorsión visual.

Hacen que varios paneles usen los mismos límites en el eje horizontal o vertical. Así las diferencias visuales reflejan diferencias reales y no escalas distintas, y se reducen etiquetas repetidas. Conviene cuando todos muestran la misma magnitud. Si las unidades u órdenes de magnitud difieren, compartir la escala puede aplastar algunos gráficos. Se pasan como argumentos al crear la grilla, y pueden compartirse todos, solo por fila o solo por columna.

**Ejemplo:** Comparar histogramas de tiempos por región con el mismo eje horizontal.

**Cuidado:** Al compartir ejes, cambiar los límites o la escala en un panel modifica los demás.

**Clases:** [Clase 037 — Matplotlib: subplots y gridspec](../../classes/parte-0-prerrequisitos/037-matplotlib-subplots-y-gridspec/README.md)

**Términos asociados:** [`plt.subplots(n, m)`](p.md#t-pltsubplotsnm) · [`GridSpec`](g.md#t-gridspec) · [Escala log](e.md#t-escalalog)

**Contenidos asociados:** `plt.subplots(nrows, ncols)`; Iterar con `.flat`; `sharex`/`sharey`; `GridSpec` para layouts irregulares; `constrained_layout` vs `tight_layout`; `add_subplot` con posiciones custom

**Fuentes de la clase 037:**

- VanderPlas, **cap. 4** § 4.6.
- [GridSpec tutorial](https://matplotlib.org/3.10.8/users/explain/axes/arranging_axes.html)

<a id="t-shiftdiffpctchange"></a>

## `shift` / `diff` / `pct_change`

**`shift(N)`**: desplaza N posiciones (NaN al inicio). **`diff(N)`**: `s - s.shift(N)` (cambio absoluto). **`pct_change()`**: cambio relativo.

Permiten comparar cada momento con uno anterior. shift mueve los valores respecto del índice y sirve para crear rezagos; diff calcula el cambio absoluto; pct_change el cambio relativo. Son base para análisis de crecimiento y para variables predictivas en series temporales. Los datos deben estar ordenados y, si hay varias entidades, la operación debe hacerse por grupo. El argumento indica cuántos períodos retroceder.

**Ejemplo:** Calcular cuánto varió la venta respecto del día anterior.

**Cuidado:** pct_change devuelve una fracción, no un porcentaje multiplicado por cien; un shift negativo trae datos del futuro.

**Clases:** [Clase 031 — Pandas: series de tiempo, resampling, rolling](../../classes/parte-0-prerrequisitos/031-pandas-series-de-tiempo-resampling-rolling/README.md)

**Términos asociados:** [Lag](l.md#t-lag) · [Rolling window](r.md#t-rollingwindow) · [Leak temporal](l.md#t-leaktemporal) · [Serie temporal](s.md#t-serietemporal)

**Contenidos asociados:** `pd.to_datetime` con errors='coerce'; DatetimeIndex y slicing por fecha; Resampling: 'D', 'W', 'ME', 'QE', 'YE', 'h'; Rolling windows; `shift` y `diff`; Timezones: localize → convert

**Fuentes de la clase 031:**

- VanderPlas, **cap. 3** § 3.12.
- [pandas Time Series user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/timeseries.html)

<a id="t-shrinkage"></a>

## Shrinkage

Acercar al promedio las estimaciones con pocos datos.

Protege contra conclusiones extremas basadas en pocos datos. La estimación de cada elemento se acerca a un promedio global, con más fuerza cuantas menos observaciones tiene; al acumular datos domina su propio valor. En un ranking por notas evita que dos opiniones perfectas superen a cientos de muy buenas. La intensidad es un parámetro que se ajusta por validación. Así el orden resulta más estable.

**Ejemplo:** Con dos notas de 5, media global 3,5 y peso 10, el puntaje es 3,75.

**Cuidado:** Un peso demasiado grande deja a todos casi iguales.

**Clases:** [Clase 221 — Cold-start problem](../../classes/parte-6-sistemas-de-recomendacion/221-cold-start-problem/README.md)

**Términos asociados:** [Prior](p.md#t-prior) · [Modelo jerárquico](m.md#t-modelojerarquico) · [Cold start](c.md#t-coldstart) · [Smoothing](s.md#t-smoothing)

**Contenidos asociados:** 3 tipos de cold-start; Popularity fallback; Bayesian shrinkage para popularity; Onboarding: preguntar al user; Content-based para item cold-start; Bandits para explorar

**Fuentes de la clase 221:**

- Schein, A. et al. *Methods and Metrics for Cold-Start Recommendations* (SIGIR 2002).
- Aggarwal *Recommender Systems: The Textbook* (Springer, 2016), **cap. 13** — *Advanced Topics* (incluye cold-start).
- Sutton & Barto, *Reinforcement Learning: An Introduction* (2nd ed., 2018), **cap. 2** — Multi-armed bandits.
- [Vowpal Wabbit contextual bandits](https://vowpalwabbit.org/docs/vowpal_wabbit/python/9.11.2/tutorials/python_Contextual_bandits_and_Vowpal_Wabbit.html).
- *Two Decades of Recommender Systems at Amazon* (Smith & Linden, IEEE, 2017) — perspectiva histórica.

<a id="t-shuffle"></a>

## Shuffle

Redistribuir filas entre particiones según una clave.

Ocurre cuando una operación necesita juntar filas de una misma clave que están repartidas en distintas particiones, como al agrupar o unir. Spark redistribuye los datos entre ejecutores por la red y el disco, lo que suele ser de lo más costoso del trabajo. Para reducirlo, filtrá y elegí columnas antes, aprovechá la agregación local y usá broadcast join si una tabla es chica.

**Cuidado:** El valor por defecto de particiones tras un shuffle puede ser excesivo para datos pequeños.

**Clases:** [Clase 210 — PySpark para datasets grandes](../../classes/parte-5-ingenieria-de-datos/210-pyspark-para-datasets-grandes/README.md)

**Términos asociados:** [Skew](s.md#t-skew) · [Acción](a.md#t-accion) · [Join](j.md#t-join)

**Contenidos asociados:** RDD vs DataFrame vs SQL — 3 APIs; Lazy evaluation + DAG de ejecución; Particionado: al leer, al escribir, en memoria; Joins: broadcast vs shuffle vs sort-merge; Caching / persist; Spark UI: stages, shuffle, skew

**Fuentes de la clase 210:**

- Chambers, B. & Zaharia, M. *Spark: The Definitive Guide* (O'Reilly, 2018) — algo viejo pero los conceptos siguen.
- [PySpark docs 3.5+](https://spark.apache.org/docs/4.2.0/api/python/) — empezar por *Quickstart: DataFrame*.
- [*Adaptive Query Execution deep dive*](https://www.databricks.com/blog/2020/05/29/adaptive-query-execution-speeding-up-spark-sql-at-runtime.html).
- [*Spark Performance Tuning* (official)](https://spark.apache.org/docs/4.2.0/sql-performance-tuning.html).
- [`pyspark-stubs`](https://github.com/zero323/pyspark-stubs) — type hints (incluidos en 3.4+).

<a id="t-sigmoid"></a>

## Sigmoid (`σ`)

Función que convierte cualquier número en uno entre 0 y 1.

Es una función en forma de S que comprime cualquier número real al intervalo entre cero y uno; en cero vale un medio. Se usa como salida en clasificación binaria o multilabel, donde se interpreta como probabilidad, y como compuerta en LSTM y GRU. En capas ocultas profundas suele evitarse porque satura en los extremos y su pendiente es chica, lo que debilita el gradiente.

**Cuidado:** Que su salida esté entre cero y uno no garantiza que sea una probabilidad bien calibrada.

**Clases:** [Clase 137 — LSTM, GRU](../../classes/parte-2-deep-learning/137-lstm-gru/README.md)

**Términos asociados:** [Sigmoide](s.md#t-sigmoide) · [Saturar](s.md#t-saturar) · [Gate (compuerta)](g.md#t-gatecompuerta) · [Calibración](c.md#t-calibracion)

**Fuentes de la clase 137:**

- Géron, **cap. 15** — *Tackling Short-Term Memory Problems*.
- Hochreiter & Schmidhuber (1997), *Long Short-Term Memory*, Neural Computation.
- Cho et al. (2014), *Learning Phrase Representations using RNN Encoder–Decoder (GRU)*, EMNLP.
- Chung et al. (2014), *Empirical Evaluation of Gated Recurrent Neural Networks*.

<a id="t-sigmoide"></a>

## Sigmoide

Función que lleva `z` al intervalo entre 0 y 1.

Resuelve cómo pasar de un puntaje sin límites a un número que pueda leerse como probabilidad. Aplica una curva suave y creciente que acerca los valores muy negativos a cero y los muy positivos a uno, sin tocar los extremos. Usala en clasificación binaria. Como es creciente, no altera el orden de los casos. Que su salida esté en ese intervalo no asegura que esté calibrada.

**Clases:** [Clase 075 — Regresión logística binaria y softmax](../../classes/parte-1-machine-learning-clasico/075-regresion-logistica-binaria-y-softmax/README.md)

**Términos asociados:** [Sigmoide σ(z)](s.md#t-sigmoidez) · [Score (`z`)](s.md#t-scorez) · [Odds](o.md#t-odds) · [Calibración](c.md#t-calibracion)

**Contenidos asociados:** Sigmoide y log-odds; Log-loss (cross-entropy binaria); Regularización (`C`, `penalty`); Softmax para multiclase; Softmax vs one-vs-rest; Predict_proba y calibración

**Fuentes de la clase 075:**

- Géron, **cap. 4** § *Logistic Regression* y § *Softmax Regression*.
- [sklearn — Probability calibration](https://scikit-learn.org/1.8/modules/calibration.html)
- [sklearn — `LogisticRegression`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LogisticRegression.html)
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML — paper canónico sobre Platt vs isotonic en RF, SVM, boosting, NB.
- Guo et al. (2017), *On Calibration of Modern Neural Networks* — temperature scaling.

<a id="t-sigmoidez"></a>

## Sigmoide σ(z)

Función `1/(1+exp(-z))` que mapea ℝ → (0,1). Su inverso es el **logit** `log(p/(1-p))`. La regresión logística modela `logit(p) = w·x + b` (linealidad en los log-odds).

Convierte cualquier número real en un valor entre cero y uno, que la regresión logística interpreta como probabilidad de la clase positiva. Es una curva en forma de S: vale un medio en cero y se aplana en los extremos. Su inversa son los log-odds. Usala en salidas binarias o multilabel. En capas ocultas profundas su saturación puede frenar el aprendizaje.

**Clases:** [Clase 075 — Regresión logística binaria y softmax](../../classes/parte-1-machine-learning-clasico/075-regresion-logistica-binaria-y-softmax/README.md)

**Términos asociados:** [Sigmoide](s.md#t-sigmoide) · [Odds](o.md#t-odds) · [Log-loss](l.md#t-logloss) · [Softmax](s.md#t-softmax)

**Contenidos asociados:** Sigmoide y log-odds; Log-loss (cross-entropy binaria); Regularización (`C`, `penalty`); Softmax para multiclase; Softmax vs one-vs-rest; Predict_proba y calibración

**Fuentes de la clase 075:**

- Géron, **cap. 4** § *Logistic Regression* y § *Softmax Regression*.
- [sklearn — Probability calibration](https://scikit-learn.org/1.8/modules/calibration.html)
- [sklearn — `LogisticRegression`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LogisticRegression.html)
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML — paper canónico sobre Platt vs isotonic en RF, SVM, boosting, NB.
- Guo et al. (2017), *On Calibration of Modern Neural Networks* — temperature scaling.

<a id="t-silhouette"></a>

## Silhouette

Número entre −1 y 1: cuánto más cerca está cada fila de su grupo que del vecino.

El coeficiente silhouette evalúa un agrupamiento sin etiquetas. Para cada fila compara la distancia media a las de su grupo con la distancia media al grupo vecino más cercano. Va de menos uno a uno: valores altos indican buena asignación, cercanos a cero zonas de frontera y negativos posibles errores. El promedio ayuda a comparar distintos valores de k, y el detalle por cluster revela grupos débiles.

**Cuidado:** Favorece grupos compactos y bien separados; puede puntuar mal formas alargadas que DBSCAN identifica correctamente.

**Clases:** [Clase 095 — Clustering K-Means: selección de K, MiniBatch](../../classes/parte-1-machine-learning-clasico/095-clustering-k-means-seleccion-de-k-mini-batch/README.md)

**Términos asociados:** [Inercia](i.md#t-inercia) · [Cluster](c.md#t-cluster) · [Centroide](c.md#t-centroide) · [DBSCAN](d.md#t-dbscan)

**Fuentes de la clase 095:**

- Géron, A. *Hands-On Machine Learning* (3ra ed.), cap. 9 — sección "K-Means".
- scikit-learn user guide: [Clustering — K-Means](https://scikit-learn.org/1.8/modules/clustering.html#k-means).
- Arthur, D. & Vassilvitskii, S. (2007). *k-means++: The Advantages of Careful Seeding*.
- Sculley, D. (2010). *Web-Scale K-Means Clustering* (paper original de MiniBatchKMeans).

<a id="t-similaritymatrix"></a>

## Similarity matrix

Matriz n×n donde `S[i,j]` mide qué tan parecidos son los puntos i y j (alta similitud = cerca). Es la entrada de Spectral y Affinity Propagation. Para Spectral con kernel RBF: `S[i,j] = exp(-γ · ||xᵢ − xⱼ||²)`.

Es una tabla cuadrada que indica cuánto se parece cada punto a cada otro. Permite que algoritmos como el clustering espectral o Affinity Propagation trabajen con relaciones en vez de coordenadas. Se puede construir con un kernel RBF, vecinos cercanos o una medida específica del dominio. Usala cuando puedas definir parecido mejor que con distancia euclidiana. Revisá que mayor valor signifique mayor similitud y no al revés.

**Ejemplo:** Con kernel RBF, dos puntos idénticos tienen similitud uno y los lejanos se acercan a cero.

**Cuidado:** Su tamaño crece con el cuadrado de la cantidad de filas.

**Clases:** [Clase 097 — Agglomerative, BIRCH, Mean Shift, Affinity Propagation, Spectral](../../classes/parte-1-machine-learning-clasico/097-clustering-agglomerative-birch-mean-shift-affinity-propagation-spectra/README.md)

**Términos asociados:** [Grafo de similitud](g.md#t-grafodesimilitud) · [Spectral Clustering](s.md#t-spectralclustering) · [Affinity Propagation](a.md#t-affinitypropagation) · [Kernel RBF (Gaussian)](k.md#t-kernelrbfgaussian)

**Contenidos asociados:** **Agglomerative**; **BIRCH**; **Mean Shift**; **Affinity Propagation**; **Spectral**

**Fuentes de la clase 097:**

- Géron, *Hands-On ML*, **cap. 9** § *Other Clustering Algorithms*.
- [scikit-learn — Clustering overview (tabla comparativa)](https://scikit-learn.org/1.8/modules/clustering.html#overview-of-clustering-methods)
- [scipy `linkage` + `dendrogram`](https://docs.scipy.org/doc/scipy-1.18.0/reference/cluster.hierarchy.html)
- [Frey & Dueck (2007) — Affinity Propagation paper](https://www.science.org/doi/10.1126/science.1136800)
- [von Luxburg (2007) — A Tutorial on Spectral Clustering](https://arxiv.org/abs/0711.0189)

<a id="t-similitud"></a>

## Similitud

Número que dice cuánto se parecen dos filas o dos columnas.

Permite encontrar vecinos en un recomendador: asigna un número al parecido entre dos usuarios o dos ítems comparando sus interacciones o atributos. El coseno y la correlación de Pearson son opciones comunes. Con ese valor se ponderan los votos de los vecinos. Elegí la medida según el tipo de dato y exigí un mínimo de coincidencias, porque con una sola en común puede salir un parecido perfecto engañoso.

**Cuidado:** Pearson debe calcularse sobre celdas observadas, no tratando los huecos como notas.

**Clases:** [Clase 216 — Filtrado colaborativo: user-based e item-based](../../classes/parte-6-sistemas-de-recomendacion/216-filtrado-colaborativo-user-based-e-item-based/README.md)

**Términos asociados:** [Coseno](c.md#t-coseno) · [Similitud coseno](s.md#t-similitudcoseno) · [Matriz usuario-ítem (`R`)](m.md#t-matrizusuarioitemr) · [Top-N](t.md#t-topn)

**Contenidos asociados:** Matriz usuario-item: dense vs sparse; Similitud coseno, Pearson, Jaccard; User-based kNN; Item-based kNN; Implicit vs explicit feedback; Mean centering

**Fuentes de la clase 216:**

- Aggarwal, C. *Recommender Systems: The Textbook* (Springer, 2016), **cap. 2** — *Neighborhood-Based Collaborative Filtering*.
- Linden, G., Smith, B., York, J. *Amazon.com Recommendations: Item-to-Item Collaborative Filtering* (IEEE Internet Computing, 2003) — el paper fundacional.
- [MovieLens datasets](https://grouplens.org/datasets/movielens/).
- [`sklearn.metrics.pairwise.cosine_similarity`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html) — con `dense_output=False` para sparse.
- *Programming Collective Intelligence* (Segaran, 2007) — introducción accesible.

<a id="t-similitudcoseno"></a>

## Similitud coseno

Cuánto apuntan dos vectores en la misma dirección.

Mide cuánto apuntan dos vectores en la misma dirección: es el producto punto dividido por el producto de sus normas. Va de -1 a 1 y no depende del largo de los vectores, solo del ángulo. En RAG se usa para comparar el embedding de una consulta con los de los fragmentos y traer los más parecidos. Si los vectores ya están normalizados, equivale al producto punto y se calcula más rápido.

**Cuidado:** Un valor alto indica cercanía según ese modelo de embeddings, no que el texto responda la pregunta; los umbrales no se trasladan entre modelos.

**Clases:** [Clase 152 — RAG básico y embeddings (+ hybrid search, re-ranking, MCP)](../../classes/parte-2-deep-learning/152-rag-basico-y-embeddings/README.md)

**Términos asociados:** [BM25](b.md#t-bm25) · [Re-ranking](r.md#t-reranking) · [Recall@k](r.md#t-recallk)

**Fuentes de la clase 152:**

- Lewis et al. (2020), *Retrieval-Augmented Generation*, NeurIPS — paper original.
- Reimers & Gurevych (2019), *Sentence-BERT*, EMNLP.
- Robertson & Zaragoza (2009), *BM25 and Beyond*.
- Anthropic (2024), *Model Context Protocol* — <https://modelcontextprotocol.io/>.
- [LlamaIndex docs](https://docs.llamaindex.ai/), [LangChain docs](https://docs.langchain.com/).

<a id="t-simpleimputer"></a>

## `SimpleImputer`

Imputación univariada (media/mediana/moda/constante). Default razonable para empezar; reemplazable por `KNNImputer` o `IterativeImputer` sin cambiar el resto del pipeline.

Rellena valores faltantes de cada columna con un estadístico aprendido en entrenamiento o con una constante. Es un punto de partida rápido y estable para modelos que no aceptan huecos. Elegí mediana para numéricas con atípicos y la moda para categóricas. Con `add_indicator=True` conservás además la señal de que el dato faltaba. Si las columnas están relacionadas, probá imputación multivariada y compará con validación.

**Ejemplo:** `SimpleImputer(strategy="median", add_indicator=True)`

**Cuidado:** Reduce artificialmente la variabilidad y puede distorsionar relaciones entre columnas.

**Clases:** [Clase 054 — Proyecto end-to-end: visión, datos, exploración, preparación](../../classes/parte-1-machine-learning-clasico/054-proyecto-end-to-end-vision-datos-exploracion-preparacion/README.md)

**Términos asociados:** [Imputación univariada](i.md#t-imputacionunivariada) · [Imputación multivariada](i.md#t-imputacionmultivariada) · [`Pipeline` (sklearn)](p.md#t-pipelinesklearn)

**Contenidos asociados:** Framing del problema; EDA: describe, hist, corr, geo plot; Stratified split por income bucket; Limpieza: NaN, outliers, tipos; Encoding categórico (`OneHotEncoder`, `OrdinalEncoder`); Scaling (`StandardScaler`, `MinMaxScaler`); Pipelines + `ColumnTransformer`

**Fuentes de la clase 054:**

- Géron, **cap. 2** — *End-to-End Machine Learning Project* (California Housing).
- [sklearn — `Pipeline` y `ColumnTransformer`](https://scikit-learn.org/1.8/modules/compose.html)
- [sklearn — `impute` (`SimpleImputer`, `KNNImputer`, `IterativeImputer`)](https://scikit-learn.org/1.8/modules/impute.html)
- [sklearn — `TargetEncoder`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.TargetEncoder.html)
- [`category_encoders` docs](https://contrib.scikit-learn.org/category_encoders/)
- Rubin, D. B. (1976). *Inference and missing data*. Biometrika.

<a id="t-sitioestatico"></a>

## Sitio estático

Archivos ya generados, sin un servidor propio que ejecute código.

Es un sitio formado por archivos ya generados, como HTML, CSS e imágenes, que un hosting entrega tal cual sin ejecutar código tuyo en el servidor. Es barato o gratuito, simple de mantener y suficiente para un portafolio o documentación; GitHub Pages lo permite y herramientas como MkDocs lo generan. No sirve por sí solo para servir un modelo en Python, que necesita otro alojamiento.

**Ejemplo:** Publicar un portafolio con MkDocs en GitHub Pages.

**Cuidado:** Todo lo publicado es visible: nunca incluyas claves.

**Clases:** [Clase 232 — Portafolio público en GitHub Pages y presentación](../../classes/parte-8-capstones/232-portafolio-publico-en-github-pages-y-presentacion/README.md)

**Términos asociados:** [Portafolio](p.md#t-portafolio) · [Despliegue](d.md#t-despliegue) · [Demo](d.md#t-demo)

**Contenidos asociados:** **README pulido** por proyecto; **Demos hosted** (Streamlit/HF Spaces); **Blog técnico** (1 post por capstone); **Presentación (deck 10-15 slides)**; **Video demo (2-3 min)**; **CV técnico (1 página)**

**Fuentes de la clase 232:**

- Chip Huyen, *How to build a data science portfolio* — [huyenchip.com](https://huyenchip.com/).
- Eugene Yan, *What I learned from looking at 200 ML portfolios* — [eugeneyan.com](https://eugeneyan.com/).
- [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) — documentación oficial.
- [Quarto](https://quarto.org/) — sitio oficial, especialmente *Websites* y *Blogs*.
- [HuggingFace Spaces](https://huggingface.co/spaces) — hosting gratis para demos.
- Mitchell, M. et al. *Model Cards for Model Reporting* (FAT* 2019) — [arxiv:1810.03993](https://arxiv.org/abs/1810.03993).

<a id="t-skew"></a>

## Skew

Una clave concentra muchas más filas que las demás.

Es el desbalance en que una o pocas claves concentran gran parte de las filas. Como cada clave va a una partición, una tarea hace casi todo el trabajo mientras las demás esperan, y agregar máquinas no lo soluciona. Se detecta cuando una tarea tarda mucho más que el resto. Una técnica es el salting: dividir la clave con un número adicional y luego volver a combinar; en joins hay que replicar la otra tabla por cada sal.

**Cuidado:** La agregación local ya atenúa el problema en sumas y conteos; donde más pesa es en joins.

**Clases:** [Clase 210 — PySpark para datasets grandes](../../classes/parte-5-ingenieria-de-datos/210-pyspark-para-datasets-grandes/README.md)

**Términos asociados:** [Shuffle](s.md#t-shuffle) · [Join](j.md#t-join) · [Particionado](p.md#t-particionado)

**Contenidos asociados:** RDD vs DataFrame vs SQL — 3 APIs; Lazy evaluation + DAG de ejecución; Particionado: al leer, al escribir, en memoria; Joins: broadcast vs shuffle vs sort-merge; Caching / persist; Spark UI: stages, shuffle, skew

**Fuentes de la clase 210:**

- Chambers, B. & Zaharia, M. *Spark: The Definitive Guide* (O'Reilly, 2018) — algo viejo pero los conceptos siguen.
- [PySpark docs 3.5+](https://spark.apache.org/docs/4.2.0/api/python/) — empezar por *Quickstart: DataFrame*.
- [*Adaptive Query Execution deep dive*](https://www.databricks.com/blog/2020/05/29/adaptive-query-execution-speeding-up-spark-sql-at-runtime.html).
- [*Spark Performance Tuning* (official)](https://spark.apache.org/docs/4.2.0/sql-performance-tuning.html).
- [`pyspark-stubs`](https://github.com/zero323/pyspark-stubs) — type hints (incluidos en 3.4+).

<a id="t-skipconnection"></a>

## Skip connection

Un atajo que suma la entrada a la salida de un bloque.

Es un atajo que lleva la entrada de un bloque directamente a su salida y la suma con lo que el bloque calculó. Así el bloque solo necesita aprender una corrección, y los gradientes tienen un camino más directo hacia capas tempranas. Esto facilita entrenar redes profundas y es central en ResNet y Transformers. En Keras se arma con la API funcional y una capa de suma.

**Cuidado:** Para sumar, las formas deben coincidir; si no, necesitás una proyección en el atajo.

**Clases:** [Clase 103 — Keras Functional API y Subclassing](../../classes/parte-2-deep-learning/103-keras-functional-api-y-subclassing/README.md)

**Términos asociados:** [Bloque residual](b.md#t-bloqueresidual) · [Conexión residual](c.md#t-conexionresidual) · [Grafo](g.md#t-grafo) · [Backpropagation](b.md#t-backpropagation)

**Fuentes de la clase 103:**

- Géron, **cap. 10** — *The Functional API* y *The Subclassing API*.
- Cheng et al. (2016), *Wide & Deep Learning for Recommender Systems*, DLRS.
- [Keras — The Functional API](https://keras.io/guides/functional_api/).
- [Keras — Making new layers and models via subclassing](https://keras.io/guides/making_new_layers_and_models_via_subclassing/).

<a id="t-slice"></a>

## Slice

Subconjunto de los datos definido por una característica.

Es una porción de los datos definida por una característica o combinación de ellas, como las compras hechas desde el celular. Sirve para evaluar o monitorear dónde el modelo se comporta distinto del promedio. Elegí cortes relevantes para el negocio, la equidad o los riesgos conocidos. Informá su tamaño y evitá fragmentar tanto que las métricas se vuelvan puro ruido. Una misma fila puede pertenecer a varios cortes.

**Clases:** [Clase 068 — Análisis de errores](../../classes/parte-1-machine-learning-clasico/068-analisis-de-errores/README.md) · [Clase 207 — Testing de modelos: invariance + behavioral tests](../../classes/parte-4-mlops/207-testing-de-modelos-invariance-behavioral-tests/README.md) · [Clase 230 — Capstone 2: NLP o series de tiempo end-to-end](../../classes/parte-8-capstones/230-capstone-2-nlp-o-series-de-tiempo-end-to-end/README.md)

**Términos asociados:** [Slice analysis](s.md#t-sliceanalysis) · [Subgrupo](s.md#t-subgrupo) · [Soporte](s.md#t-soporte)

**Contenidos asociados:** Confusion matrix cruda vs normalizada por fila; Off-diagonals: qué clase se confunde con cuál; Inspección visual de hard examples; Slice analysis (error por subgrupo); Data-centric AI: cuándo arreglar datos; Error analysis loop

**Fuentes de la clase 068:**

- Géron, *Hands-On ML*, **cap. 3** § "Error Analysis".
- Andrew Ng — [A Chat with Andrew on MLOps: From Model-centric to Data-centric AI](https://www.youtube.com/watch?v=06-AZXmwHjo).
- [scikit-learn — `confusion_matrix` y `ConfusionMatrixDisplay`](https://scikit-learn.org/1.8/modules/model_evaluation.html#confusion-matrix).
- [scikit-learn — `cross_val_predict`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_predict.html).

<a id="t-sliceanalysis"></a>

## Slice analysis

Computar métricas no en el set completo sino en subconjuntos definidos por una variable (edad, región, tipo de cámara, longitud del texto). Detecta sesgos que el promedio entierra.

Descubre fallas que el promedio general tapa. Definís subconjuntos por atributos como región, dispositivo o longitud del texto y calculás las métricas en cada uno. Usalo antes de desplegar, al investigar quejas y al monitorear. Priorizá cortes con sentido para el dominio y revisá su tamaño: si explorás muchísimos, alguno parecerá malo solo por azar. Una diferencia observada abre una investigación; no explica por sí misma la causa.

**Clases:** [Clase 068 — Análisis de errores](../../classes/parte-1-machine-learning-clasico/068-analisis-de-errores/README.md)

**Términos asociados:** [Slice](s.md#t-slice) · [Subgrupo](s.md#t-subgrupo) · [Soporte](s.md#t-soporte) · [Error analysis loop](e.md#t-erroranalysisloop)

**Contenidos asociados:** Confusion matrix cruda vs normalizada por fila; Off-diagonals: qué clase se confunde con cuál; Inspección visual de hard examples; Slice analysis (error por subgrupo); Data-centric AI: cuándo arreglar datos; Error analysis loop

**Fuentes de la clase 068:**

- Géron, *Hands-On ML*, **cap. 3** § "Error Analysis".
- Andrew Ng — [A Chat with Andrew on MLOps: From Model-centric to Data-centric AI](https://www.youtube.com/watch?v=06-AZXmwHjo).
- [scikit-learn — `confusion_matrix` y `ConfusionMatrixDisplay`](https://scikit-learn.org/1.8/modules/model_evaluation.html#confusion-matrix).
- [scikit-learn — `cross_val_predict`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_predict.html).

<a id="t-slicing"></a>

## Slicing

Tomar un tramo: `a[1:4]`.

Permite obtener una porción contigua o regular sin recorrerla a mano. La notación es inicio, fin y paso, donde el fin no se incluye y cualquier parte puede omitirse. Funciona en listas, cadenas y arrays, también en varias dimensiones. En listas crea una lista nueva; en NumPy, el slicing básico devuelve una vista de los mismos datos. Es muy útil para tomar muestras.

**Ejemplo:** `a[1:4]` toma las posiciones 1, 2 y 3.

**Cuidado:** Modificar un slice de NumPy altera el array original si no hiciste `copy()`.

**Clases:** [Clase 018 — NumPy: boolean masks y fancy indexing](../../classes/parte-0-prerrequisitos/018-numpy-boolean-masks-y-fancy-indexing/README.md) · [Clase 023 — Pandas: indexación (loc, iloc, at, iat)](../../classes/parte-0-prerrequisitos/023-pandas-indexacion-loc-iloc-at-iat/README.md) · [Clase 127 — TensorFlow Datasets (TFDS)](../../classes/parte-2-deep-learning/127-tensorflow-datasets-tfds/README.md)

**Términos asociados:** [Índice](i.md#t-indice) · [Vista](v.md#t-vista) · [Vista (view) vs copia (copy)](v.md#t-vistaviewvscopiacopy)

**Contenidos asociados:** Comparaciones elementwise → arrays bool; `np.count_nonzero`, `np.sum` sobre bool; Combinar máscaras con `&`, `|`, `~`; Fancy indexing con array de índices; Vista vs copia; `np.where(cond)` (sin alternativas)

**Fuentes de la clase 018:**

- VanderPlas, **cap. 2** §§ 2.6, 2.7.
- [NumPy indexing user guide](https://numpy.org/doc/2.4/user/basics.indexing.html)

<a id="t-smoothing"></a>

## Smoothing

Acercar al promedio global las categorías con pocas filas.

Corrige la poca confiabilidad de los promedios calculados con pocas filas. En target encoding mezcla el promedio de la categoría con el promedio global, dando más peso al propio cuando hay más observaciones. Así una categoría vista una vez no queda con un valor extremo. La intensidad se controla con un parámetro, `smooth` en scikit-learn. Ajustalo con validación según cuántas categorías raras haya.

**Ejemplo:** Una reseña única de cinco estrellas convence menos que muchas con promedio similar.

**Cuidado:** El suavizado reduce el ruido pero no reemplaza al cross fitting para evitar fugas.

**Clases:** [Clase 055 — Feature Engineering avanzado: target encoding + MICE imputation](../../classes/parte-1-machine-learning-clasico/055-feature-engineering-avanzado-target-encoding-mice/README.md)

**Términos asociados:** [Target encoding](t.md#t-targetencoding) · [Cross fitting](c.md#t-crossfitting) · [Regularización](r.md#t-regularizacion)

**Fuentes de la clase 055:**

- Micci-Barreca (2001), *A Preprocessing Scheme for High-Cardinality Categorical Attributes*.
- Van Buuren (2018), *Flexible Imputation of Missing Data* (libro gratuito).
- [category_encoders docs](https://contrib.scikit-learn.org/category_encoders/).
- [`sklearn IterativeImputer`](https://scikit-learn.org/1.8/modules/generated/sklearn.impute.IterativeImputer.html).

<a id="t-snapshot"></a>

## Snapshot

Copia del modelo guardada en la mejor época.

Conserva el estado del modelo que querés recuperar, ya que seguir entrenando puede empeorarlo. Cada vez que la validación mejora guardás una copia independiente de sus parámetros y al final restaurás la última guardada. Usalo con parada temprana o entrenamientos largos. En Python no basta asignar el objeto a otra variable, porque apunta al mismo: copialo en profundidad o serializá los pesos.

**Clases:** [Clase 074 — Early stopping](../../classes/parte-1-machine-learning-clasico/074-early-stopping/README.md)

**Términos asociados:** [Mejor época](m.md#t-mejorepoca) · [Checkpoint](c.md#t-checkpoint) · [Early stopping](e.md#t-earlystopping) · [Copia](c.md#t-copia)

**Fuentes de la clase 074:**

- Géron, A. (2022). *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3ª ed.), cap. 4, sección "Early Stopping".
- scikit-learn docs: [`SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html) (parámetros `early_stopping`, `validation_fraction`, `n_iter_no_change`, `tol`).
- Prechelt, L. (1998). *Early Stopping — But When?* en *Neural Networks: Tricks of the Trade*.

<a id="t-sobreajuste"></a>

## Sobreajuste

Aprender el ruido del entrenamiento como si fuera señal.

Ocurre cuando un modelo aprende detalles accidentales del entrenamiento como si fueran patrones reales. Se reconoce porque el error en entrenamiento es muy bajo mientras el de validación es bastante mayor. Aparece con modelos demasiado flexibles, pocos datos o demasiadas columnas ruidosas. Para combatirlo podés conseguir más datos, limitar la complejidad, regularizar o promediar varios modelos. Conviene vigilarlo siempre comparando contra datos que el modelo no usó para ajustarse.

**Ejemplo:** Un árbol sin límites puede acertar todo el entrenamiento y fallar bastante en filas nuevas.

**Cuidado:** Mirar solo la métrica de entrenamiento no permite detectarlo.

**Clases:** [Clase 081 — Regularización de árboles](../../classes/parte-1-machine-learning-clasico/081-regularizacion-de-arboles/README.md) · [Clase 116 — Regularización: L1/L2, dropout, max-norm, MC dropout (+ Stochastic Depth, DropPath)](../../classes/parte-2-deep-learning/116-regularizacion-l1-l2-dropout-max-norm-mc-dropout/README.md)

**Términos asociados:** [Overfitting](o.md#t-overfitting) · [Regularización](r.md#t-regularizacion) · [Pre-poda](p.md#t-prepoda) · [Validación](v.md#t-validacion)

**Contenidos asociados:** Árboles sin regularizar = overfitting garantizado; `max_depth` y `max_leaf_nodes`; `min_samples_split` / `min_samples_leaf`; `max_features`; `ccp_alpha` (cost-complexity pruning); Pre-pruning vs post-pruning

**Fuentes de la clase 081:**

- Géron, **cap. 6** § "Regularization Hyperparameters".
- [scikit-learn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [scikit-learn — Post pruning decision trees with cost complexity pruning](https://scikit-learn.org/1.8/auto_examples/tree/plot_cost_complexity_pruning.html)
- Breiman, Friedman, Olshen & Stone (1984), *Classification and Regression Trees* — el paper original de CART y cost-complexity pruning.

<a id="t-sobreespecializacion"></a>

## Sobreespecialización

Recomendar siempre variantes de lo mismo.

Aparece cuando un recomendador por contenido solo ofrece cosas casi iguales a las ya consumidas, porque su único criterio es el parecido. La persona no descubre nada nuevo y la lista se vuelve repetitiva. Se mitiga reordenando para penalizar la semejanza entre elegidos, como en MMR, mezclando señal colaborativa o reservando lugares para explorar. Conviene medir diversidad además de aciertos.

**Ejemplo:** Recomendar una y otra vez secuelas de la misma película.

**Cuidado:** Diversificar al azar baja la relevancia: es un equilibrio que se mide.

**Clases:** [Clase 218 — Content-based filtering](../../classes/parte-6-sistemas-de-recomendacion/218-content-based-filtering/README.md)

**Términos asociados:** [CB](c.md#t-cb) · [Perfil de usuario](p.md#t-perfildeusuario) · [Híbrido](h.md#t-hibrido) · [Bandit](b.md#t-bandit)

**Contenidos asociados:** TF-IDF + cosine similarity; One-hot vs multi-hot features categóricas; User profile como media ponderada; Embeddings semánticos (sentence-transformers); FAISS para top-N rápido; Hybrid con CF (Clase 219)

**Fuentes de la clase 218:**

- Aggarwal, C. *Recommender Systems: The Textbook* (Springer, 2016), **cap. 4** — *Content-Based Recommender Systems*.
- [sklearn TfidfVectorizer](https://scikit-learn.org/1.8/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html).
- [`sentence-transformers`](https://www.sbert.net/) — modelo pre-entrenados.
- [FAISS](https://github.com/facebookresearch/faiss) — similarity search.
- Carbonell & Goldstein, *The Use of MMR, Diversity-Based Reranking for Reordering Documents* (1998) — para combatir filter bubble.

<a id="t-softmax"></a>

## Softmax

Generalización de la sigmoide a K clases: `softmax(z_k) = exp(z_k) / Σ exp(z_j)`. Probabilidades positivas que suman 1. Es la activación final de logística multinomial y de la última capa en clasificadores neuronales.

Convierte los puntajes de varias clases excluyentes en una distribución de probabilidades. Exponencia cada puntaje y lo divide por la suma, de manera que todos quedan positivos y suman uno; las diferencias grandes se acentúan. Usalo en la salida de clasificadores multiclase. No corresponde para multilabel, donde cada etiqueta necesita su propia sigmoide. Una probabilidad alta no garantiza que el modelo esté calibrado ni que reconozca entradas extrañas.

**Clases:** [Clase 075 — Regresión logística binaria y softmax](../../classes/parte-1-machine-learning-clasico/075-regresion-logistica-binaria-y-softmax/README.md) · [Clase 142 — Mecanismos de atención](../../classes/parte-2-deep-learning/142-mecanismos-de-atencion/README.md)

**Términos asociados:** [Sigmoide σ(z)](s.md#t-sigmoidez) · [Cross-entropy categórica](c.md#t-crossentropycategorica) · [Clasificación multiclase](c.md#t-clasificacionmulticlase) · [Logits](l.md#t-logits)

**Contenidos asociados:** Sigmoide y log-odds; Log-loss (cross-entropy binaria); Regularización (`C`, `penalty`); Softmax para multiclase; Softmax vs one-vs-rest; Predict_proba y calibración

**Fuentes de la clase 075:**

- Géron, **cap. 4** § *Logistic Regression* y § *Softmax Regression*.
- [sklearn — Probability calibration](https://scikit-learn.org/1.8/modules/calibration.html)
- [sklearn — `LogisticRegression`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LogisticRegression.html)
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML — paper canónico sobre Platt vs isotonic en RF, SVM, boosting, NB.
- Guo et al. (2017), *On Calibration of Modern Neural Networks* — temperature scaling.

<a id="t-soporte"></a>

## Soporte

Cuántos casos reales hay de una clase.

Indica sobre cuántos ejemplos reales se calculó la métrica de cada clase, y por lo tanto cuánta confianza merece. En scikit-learn aparece como support en el informe de clasificación. Miralo junto a precision, recall y F1: un valor perfecto basado en un puñado de casos puede cambiar por completo con una muestra nueva. También explica por qué el promedio ponderado puede diferir tanto del promedio simple entre clases.

**Clases:** [Clase 063 — Métricas: confusion matrix, precision, recall, F1](../../classes/parte-1-machine-learning-clasico/063-metricas-confusion-matrix-precision-recall-f1/README.md)

**Términos asociados:** [Clase minoritaria](c.md#t-claseminoritaria) · [Macro vs micro averaging](m.md#t-macrovsmicroaveraging) · [Prevalencia](p.md#t-prevalencia) · [Subgrupo](s.md#t-subgrupo)

**Contenidos asociados:** Confusion matrix (TP/FP/TN/FN); Precision = TP / (TP+FP); Recall = TP / (TP+FN); F1 y F-beta; `classification_report` y macro/weighted avg; Accuracy y por qué falla con clases desbalanceadas; Class imbalance: class_weight, SMOTE, threshold tuning

**Fuentes de la clase 063:**

- Géron, **cap. 3** — *Performance Measures*, *Confusion Matrix*, *Precision and Recall*, *The Precision/Recall Trade-off*.
- [scikit-learn — Classification metrics](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)
- [imbalanced-learn — User guide](https://imbalanced-learn.org/0.14/user_guide.html)
- [imbalanced-learn — SMOTE](https://imbalanced-learn.org/0.14/references/generated/imblearn.over_sampling.SMOTE.html)
- Chawla et al. (2002), *SMOTE: Synthetic Minority Over-sampling Technique*, JAIR 16.

<a id="t-span"></a>

## Span

Un Axes que ocupa varias celdas de la grilla.

Se llama así al hecho de que un gráfico abarque varias celdas contiguas de la grilla, a lo ancho, a lo alto o ambas. Permite darle más espacio al panel principal. Con GridSpec se indica usando rangos de filas y columnas. Conviene reservar el tamaño según la importancia y la cantidad de detalle de cada vista. Es lo que permite composiciones asimétricas.

**Ejemplo:** Un panel superior que cubre las tres columnas de la primera fila.

**Cuidado:** Como en los slices de Python, el extremo final del rango no se incluye. En axvspan y axhspan, span significa una banda sombreada.

**Clases:** [Clase 037 — Matplotlib: subplots y gridspec](../../classes/parte-0-prerrequisitos/037-matplotlib-subplots-y-gridspec/README.md)

**Términos asociados:** [`GridSpec`](g.md#t-gridspec) · [Grilla](g.md#t-grilla) · [Líneas/bandas de referencia](l.md#t-lineasbandasdereferencia)

**Contenidos asociados:** `plt.subplots(nrows, ncols)`; Iterar con `.flat`; `sharex`/`sharey`; `GridSpec` para layouts irregulares; `constrained_layout` vs `tight_layout`; `add_subplot` con posiciones custom

**Fuentes de la clase 037:**

- VanderPlas, **cap. 4** § 4.6.
- [GridSpec tutorial](https://matplotlib.org/3.10.8/users/explain/axes/arranging_axes.html)

<a id="t-sparse"></a>

## Sparse

Con muchos coeficientes exactamente en cero.

Describe una solución o una matriz donde la mayoría de los valores son cero. En modelos, significa que solo unas pocas variables participan, lo que facilita leerlos y puede ahorrar cómputo. En datos, como textos convertidos a conteos, permite almacenar únicamente los valores no nulos. Aprovechalo con muchas dimensiones. Que un coeficiente sea cero no prueba que la variable sea irrelevante: otra correlacionada puede estar cubriendo su información.

**Clases:** [Clase 073 — Regularización: Ridge, Lasso, Elastic Net](../../classes/parte-1-machine-learning-clasico/073-regularizacion-ridge-lasso-elastic-net/README.md)

**Términos asociados:** [L1 (Lasso)](l.md#t-l1lasso) · [Colinealidad](c.md#t-colinealidad) · [Regularizar](r.md#t-regularizar)

**Fuentes de la clase 073:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3.ª ed.), **cap. 4** — sección "Regularized Linear Models".
- scikit-learn — [Linear Models: Ridge, Lasso, Elastic Net](https://scikit-learn.org/1.8/modules/linear_model.html#ridge-regression).
- Hastie, Tibshirani, Friedman — *The Elements of Statistical Learning*, cap. 3.4 (Shrinkage Methods).
- Zou & Hastie (2005), "Regularization and variable selection via the elastic net".

<a id="t-sparsityexponencial"></a>

## Sparsity exponencial

Para mantener una densidad constante de puntos en un hipercubo `[0,1]^d`, hace falta `n^d` muestras. Con `d=100` y `n=10` por eje son `10^100` puntos — más que átomos en el universo observable. Consecuencia: en alta dimensión **todos los datasets son chicos**.

Explica por qué en alta dimensión casi cualquier dataset resulta escaso. Si querés conservar la misma densidad de puntos al agregar ejes, la cantidad de muestras necesaria se multiplica con cada dimensión, es decir, crece exponencialmente. En consecuencia, los vecinos de un punto quedan lejos y muchas zonas nunca se observan. Esto justifica usar modelos con supuestos que ayuden a generalizar, seleccionar columnas o reducir dimensiones antes de aplicar métodos locales.

**Ejemplo:** Con 10 posiciones por eje, dos dimensiones requieren 100 celdas y tres requieren 1000.

**Cuidado:** Los datos reales pueden ocupar una estructura de menor dimensión y ser menos hostiles que el caso uniforme.

**Clases:** [Clase 091 — La maldición de la dimensionalidad](../../classes/parte-1-machine-learning-clasico/091-maldicion-de-la-dimensionalidad/README.md)

**Términos asociados:** [Maldición de la dimensionalidad](m.md#t-maldiciondeladimensionalidad) · [Manifold hypothesis](m.md#t-manifoldhypothesis) · [Dimensión intrínseca](d.md#t-dimensionintrinseca) · [Vecino más cercano](v.md#t-vecinomascercano)

**Contenidos asociados:** Intuición geométrica: hipercubo y volumen del borde; Sparsity exponencial; Concentración de la medida; Distancia euclidiana pierde sentido; Hubness; Manifold hypothesis; Implicaciones prácticas para ML

**Fuentes de la clase 091:**

- Géron, **cap. 8** § *The Curse of Dimensionality* y § *Main Approaches for Dimensionality Reduction*.
- Bellman, R. (1961). *Adaptive Control Processes: A Guided Tour* — origen del término.
- Beyer, K. et al. (1999). *When Is "Nearest Neighbor" Meaningful?* — paper clásico sobre concentración de distancias.
- Radovanović, M. (2010). *Hubs in space: Popular nearest neighbors in high-dimensional data* — fenómeno de hubness.
- [scikit-learn — Manifold learning](https://scikit-learn.org/1.8/modules/manifold.html)

<a id="t-spearman"></a>

## Spearman

Correlación entre dos ordenamientos: 1 significa que el orden se conserva.

La correlación de Spearman compara dos ordenamientos: calcula la correlación sobre las posiciones o rangos en lugar de los valores. Vale uno si el orden se conserva exactamente, menos uno si se invierte y cerca de cero si no hay relación monótona. Es útil para relaciones no lineales pero crecientes, y para revisar si una reducción de dimensionalidad respeta el orden de una variable conocida o de las distancias. Es menos sensible a valores extremos que Pearson.

**Ejemplo:** Para valores positivos de x, la correlación de Spearman entre x y su cuadrado vale uno.

**Cuidado:** Una relación en forma de U puede dar cerca de cero aunque sea muy fuerte.

**Clases:** [Clase 093 — LLE (Locally Linear Embedding)](../../classes/parte-1-machine-learning-clasico/093-lle/README.md)

**Términos asociados:** [Correlación `ρ`](c.md#t-correlacion) · [Embedding](e.md#t-embedding) · [Distancia geodésica](d.md#t-distanciageodesica)

**Fuentes de la clase 093:**

- Géron, A. *Hands-On Machine Learning*, 3ra ed., **cap. 8 — Dimensionality Reduction**, sección "LLE".
- Roweis, S. & Saul, L. (2000). *Nonlinear Dimensionality Reduction by Locally Linear Embedding*. **Science**, 290(5500).
- scikit-learn docs: [`LocallyLinearEmbedding`](https://scikit-learn.org/1.8/modules/generated/sklearn.manifold.LocallyLinearEmbedding.html) y [manifold learning comparison](https://scikit-learn.org/1.8/modules/manifold.html).
- Zhang, Z. & Wang, J. (2007). *MLLE: Modified Locally Linear Embedding Using Multiple Weights*.

<a id="t-spectralclustering"></a>

## Spectral Clustering

Construye una **matriz de similitud** S (típicamente con kernel RBF o k-NN), calcula el grafo Laplaciano L = D − S, toma los k autovectores de menor autovalor, los apila como nuevas features y corre K-Means en ese embedding. Funciona donde K-Means falla: clusters no convexos, dos lunas entrelazadas, círculos concéntricos. Cuello de botella: eigendecomposición O(n³).

El clustering espectral agrupa según cómo están conectados los puntos, no según su cercanía a un centro. Construye un grafo de similitud, calcula autovectores de su laplaciano y aplica un agrupamiento, como K-Means, en esa nueva representación. Así separa formas no convexas, como anillos o lunas. Usalo en datos de tamaño moderado cuando conozcas la cantidad de grupos y K-Means falle por la geometría.

**Ejemplo:** Puede separar dos círculos concéntricos usando un grafo de vecinos.

**Cuidado:** El resultado depende mucho de cómo definas la similitud y el cálculo de autovectores es caro.

**Clases:** [Clase 097 — Agglomerative, BIRCH, Mean Shift, Affinity Propagation, Spectral](../../classes/parte-1-machine-learning-clasico/097-clustering-agglomerative-birch-mean-shift-affinity-propagation-spectra/README.md)

**Términos asociados:** [Grafo de similitud](g.md#t-grafodesimilitud) · [Similarity matrix](s.md#t-similaritymatrix) · [Eigen (eigenvalues/eigenvectors)](e.md#t-eigeneigenvalueseigenvectors) · [Cluster](c.md#t-cluster)

**Contenidos asociados:** **Agglomerative**; **BIRCH**; **Mean Shift**; **Affinity Propagation**; **Spectral**

**Fuentes de la clase 097:**

- Géron, *Hands-On ML*, **cap. 9** § *Other Clustering Algorithms*.
- [scikit-learn — Clustering overview (tabla comparativa)](https://scikit-learn.org/1.8/modules/clustering.html#overview-of-clustering-methods)
- [scipy `linkage` + `dendrogram`](https://docs.scipy.org/doc/scipy-1.18.0/reference/cluster.hierarchy.html)
- [Frey & Dueck (2007) — Affinity Propagation paper](https://www.science.org/doi/10.1126/science.1136800)
- [von Luxburg (2007) — A Tutorial on Spectral Clustering](https://arxiv.org/abs/0711.0189)

<a id="t-speedup"></a>

## Speedup

Tiempo con un dispositivo dividido por tiempo con `N`.

Es el tiempo con un dispositivo dividido por el tiempo con N para el mismo trabajo. Indica cuánto se aceleró realmente al paralelizar. Lo ideal sería N, pero la comunicación, las partes secuenciales y la carga de datos suelen reducirlo. Medilo antes de escalar y calculá la eficiencia, que es el speedup dividido por N, para decidir si el costo extra conviene.

**Cuidado:** Compará con igual objetivo y calidad: más ejemplos por segundo no garantiza llegar antes a la misma métrica.

**Clases:** [Clase 172 — Entrenamiento multi-dispositivo, tf.distribute](../../classes/parte-2-deep-learning/172-entrenamiento-multi-dispositivo-tf-distribute/README.md)

**Términos asociados:** [All-reduce](a.md#t-allreduce) · [Batch global](b.md#t-batchglobal) · [Throughput](t.md#t-throughput)

**Fuentes de la clase 172:**

- Géron, **cap. 19** — *Training Models Across Multiple Devices*.
- [tf.distribute guide](https://www.tensorflow.org/guide/distributed_training).
- [PyTorch DDP](https://pytorch.org/docs/2.13/notes/ddp.html), [FSDP](https://pytorch.org/docs/2.13/fsdp.html).
- [DeepSpeed](https://www.deepspeed.ai/).
- Rajbhandari et al. (2020), *ZeRO: Memory Optimizations Toward Training Trillion Parameter Models*.

<a id="t-split"></a>

## Split

Subconjunto con un propósito: train, validación o test.

Para saber si un modelo generaliza no podés evaluarlo con lo mismo que usó para aprender. Un split es una partición con un propósito: entrenamiento para ajustar, validación para decidir entre opciones y test para la estimación final. TFDS permite pedirlos por nombre y recortar porcentajes. La forma de dividir debe respetar la estructura de los datos, como el tiempo o los grupos.

**Ejemplo:** Tomar una parte del split de entrenamiento como validación mediante la sintaxis de porcentajes de TFDS.

**Cuidado:** Si usás test para elegir hiperparámetros, deja de ser una estimación honesta.

**Clases:** [Clase 127 — TensorFlow Datasets (TFDS)](../../classes/parte-2-deep-learning/127-tensorflow-datasets-tfds/README.md)

**Términos asociados:** [Train](t.md#t-train) · [Validación](v.md#t-validacion) · [Test](t.md#t-test) · [Train / validation / test split](t.md#t-trainvalidationtestsplit) · [Leakage](l.md#t-leakage)

**Fuentes de la clase 127:**

- Géron, **cap. 13** — *The TensorFlow Datasets (TFDS) Project*.
- [TFDS catalog](https://www.tensorflow.org/datasets/catalog/overview).
- [Hugging Face datasets](https://huggingface.co/docs/datasets/).

<a id="t-splitapplycombine"></a>

## Split-apply-combine

Patrón: (1) **split** divide datos por valor de columna(s) → grupos; (2) **apply** ejecuta función en cada grupo; (3) **combine** junta resultados. El más usado en análisis tabular.

Es la estructura mental para responder preguntas del tipo por cada grupo. Primero se separan las filas según una o más claves, después se aplica un cálculo a cada parte y al final se reúnen los resultados. En pandas lo expresás con groupby seguido de una operación. Según cuál elijas, obtenés una fila por grupo, un valor por fila original o un subconjunto de filas.

**Ejemplo:** Calcular el gasto promedio de cada ciudad a partir de una tabla de compras.

**Cuidado:** Llamar a groupby solo no calcula resultados todavía; y por defecto las claves faltantes se excluyen.

**Clases:** [Clase 028 — Pandas: groupby (split-apply-combine)](../../classes/parte-0-prerrequisitos/028-pandas-groupby-split-apply-combine/README.md)

**Términos asociados:** [`agg` (= aggregate)](a.md#t-aggaggregate) · [`transform`](t.md#t-transform) · [`filter` (groupby)](f.md#t-filtergroupby) · [Grupo](g.md#t-grupo)

**Contenidos asociados:** Split-apply-combine: el patrón; `agg` (= aggregate); `transform`; `filter`; `apply`: el más flexible, el más lento; Múltiples columnas de agrupación

**Fuentes de la clase 028:**

- VanderPlas, **cap. 3** § 3.9.
- [pandas groupby user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/groupby.html)
- Wickham, ["The split-apply-combine strategy for data analysis"](https://www.jstatsoft.org/article/view/v040i01) (J Stat Software, 2011).

<a id="t-spot"></a>

## Spot

Máquina más barata que el proveedor puede quitarte.

Es una máquina ofrecida con descuento que el proveedor puede quitarte cuando necesita la capacidad. Sirve para abaratar trabajos tolerantes a interrupciones, como entrenamientos que guardan checkpoints y pueden retomarse desde el último. Antes de usarla, verificá que la recarga realmente funcione y que todo lo importante quede en almacenamiento persistente, fuera de la máquina. Estimá además cuánto trabajo repetirías ante cada interrupción.

**Cuidado:** Sin checkpoints recuperables podés perder todo el avance; no es adecuada para servicios que no toleran cortes.

**Clases:** [Clase 174 — Entrenamiento a escala con Vertex AI](../../classes/parte-2-deep-learning/174-entrenamiento-a-escala-con-vertex-ai/README.md)

**Términos asociados:** [Custom job](c.md#t-customjob) · [Worker pool](w.md#t-workerpool) · [Contenedor](c.md#t-contenedor)

**Fuentes de la clase 174:**

- Géron, **cap. 19** — *Running Large Training Jobs on Vertex AI*.
- [Vertex AI Training docs](https://cloud.google.com/vertex-ai/docs/training/overview).
- [SageMaker Training](https://docs.aws.amazon.com/sagemaker/latest/dg/how-it-works-training.html).
- [Modal](https://modal.com/), [Together AI](https://www.together.ai/), [RunPod](https://www.runpod.io/).

<a id="t-sqlstructuredquerylanguage"></a>

## SQL (Structured Query Language)

Lenguaje declarativo para bases de datos relacionales. Describes **qué** quieres (no cómo) y el motor lo ejecuta. Estandarizado pero con dialectos (SQLite, PostgreSQL, MySQL, BigQuery).

Permite consultar y modificar datos guardados en tablas relacionadas sin programar cómo recorrerlas. Escribís qué columnas querés, de qué tablas, con qué condiciones y agrupaciones, y el motor decide el plan de ejecución usando índices si los hay. Usalo cuando los datos viven en una base: filtrar y agregar allí evita traer todo a memoria. La base del lenguaje es común, pero cada motor tiene funciones y detalles propios, así que revisá la documentación del que uses antes de copiar una consulta.

**Ejemplo:** `SELECT ciudad, COUNT(*) FROM clientes GROUP BY ciudad;`

**Clases:** [Clase 043 — SQL fundamental: SELECT, WHERE, JOIN, GROUP BY, HAVING](../../classes/parte-0-prerrequisitos/043-sql-fundamental-select-where-join-group-by-having/README.md)

**Términos asociados:** [Tabla](t.md#t-tabla) · [Orden lógico vs escrito](o.md#t-ordenlogicovsescrito) · [GROUP BY + HAVING](g.md#t-groupbyhaving) · [CTE](c.md#t-cte)

**Contenidos asociados:** SELECT, FROM, WHERE; Operadores WHERE; JOINs (inner/left/right/full); GROUP BY + agregadas; HAVING vs WHERE; ORDER BY, LIMIT, OFFSET; Orden lógico ≠ orden escrito

**Fuentes de la clase 043:**

- Tanimura, *SQL for Data Scientists*, caps. 1-3.
- [SQLite SELECT docs](https://www.sqlite.org/lang_select.html)
- [DuckDB docs](https://duckdb.org/docs/)

<a id="t-sqlinjection"></a>

## SQL injection

Inyección de SQL malicioso via concatenación de strings con input de usuario. **Prevención**: SIEMPRE parameterized queries, nunca f-string con valores externos.

Es el ataque que aparece cuando un programa arma SQL pegando texto que viene de afuera. Un valor preparado con comillas y operadores deja de ser dato y pasa a modificar la consulta: puede exponer, alterar o borrar información. Se previene enviando los valores como parámetros, no con f-strings ni concatenación. Importa en cualquier lugar donde la entrada no la controlás vos: formularios, APIs, archivos. Sumá permisos mínimos para el usuario de la base como defensa adicional.

**Ejemplo:** En vez de `f"WHERE nombre = '{n}'"` usá `execute("... WHERE nombre = ?", (n,))`

**Cuidado:** Filtrar caracteres a mano no es una protección confiable.

**Clases:** [Clase 045 — SQL desde Python: sqlite3, SQLAlchemy, DuckDB](../../classes/parte-0-prerrequisitos/045-sql-desde-python-sqlite3-sqlalchemy-duckdb/README.md)

**Términos asociados:** [Parameterized query (`?` o `:name`)](p.md#t-parameterizedqueryoname) · [`sqlite3` (stdlib)](s.md#t-sqlite3stdlib) · [Request](r.md#t-request)

**Contenidos asociados:** `sqlite3` stdlib: connect, cursor, fetchall; Placeholders `?` y `:nombre`; SQLAlchemy `create_engine('postgresql://...')`; `pd.read_sql` y `df.to_sql`; DuckDB: SQL sobre DataFrames y archivos; Cuándo cada uno

**Fuentes de la clase 045:**

- [Python `sqlite3` docs](https://docs.python.org/3.12/library/sqlite3.html)
- [SQLAlchemy tutorial](https://docs.sqlalchemy.org/en/20/tutorial/)
- [DuckDB Python API](https://duckdb.org/docs/api/python/overview)
- [OWASP — SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

<a id="t-sqlalchemy"></a>

## SQLAlchemy

Toolkit ORM + Core para Python. Backend-agnostic: cambias el URL del engine para pasar entre SQLite/Postgres/MySQL (el SQL específico de un dialecto puede requerir cambios). `create_engine('postgresql://...')`.

Resuelve cómo trabajar con distintas bases desde Python con una interfaz común. Tiene dos niveles: Core, que construye y ejecuta SQL, y ORM, que representa tablas como clases y filas como objetos. Creás un engine con una URL que identifica motor y base, y él administra las conexiones. Usalo en aplicaciones que deben crecer, cambiar de motor o integrarse con pandas. Para un script chico sobre SQLite, `sqlite3` alcanza. El SQL escrito a mano puede seguir dependiendo del dialecto.

**Ejemplo:** `engine = create_engine("sqlite:///datos.db")`

**Cuidado:** No escribas credenciales dentro del código; leelas de variables de entorno.

**Clases:** [Clase 045 — SQL desde Python: sqlite3, SQLAlchemy, DuckDB](../../classes/parte-0-prerrequisitos/045-sql-desde-python-sqlite3-sqlalchemy-duckdb/README.md)

**Términos asociados:** [Engine](e.md#t-engine) · [Driver](d.md#t-driver) · [Conexión](c.md#t-conexion) · [`pd.read_sql` / `df.to_sql`](p.md#t-pdreadsqldftosql)

**Contenidos asociados:** `sqlite3` stdlib: connect, cursor, fetchall; Placeholders `?` y `:nombre`; SQLAlchemy `create_engine('postgresql://...')`; `pd.read_sql` y `df.to_sql`; DuckDB: SQL sobre DataFrames y archivos; Cuándo cada uno

**Fuentes de la clase 045:**

- [Python `sqlite3` docs](https://docs.python.org/3.12/library/sqlite3.html)
- [SQLAlchemy tutorial](https://docs.sqlalchemy.org/en/20/tutorial/)
- [DuckDB Python API](https://duckdb.org/docs/api/python/overview)
- [OWASP — SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

<a id="t-sqlite3stdlib"></a>

## `sqlite3` (stdlib)

Driver Python para SQLite. Sin dependencias externas. Patrón: `connect(...)` → `cursor()` → `execute(sql, params)` → `fetchall()`.

Es el módulo incluido en Python para trabajar con SQLite, una base que vive en un archivo o en memoria y no necesita servidor. Resuelve el almacenamiento consultable sin instalar nada. El flujo es conectar, ejecutar SQL con parámetros, leer resultados y confirmar los cambios. Usalo para prototipos, aplicaciones locales y pruebas. Para muchas escrituras concurrentes conviene un servidor como PostgreSQL, y para análisis pesados por columnas, DuckDB.

**Ejemplo:** `con = sqlite3.connect(":memory:")` y `con.execute("SELECT ?", (1,)).fetchall()`

**Cuidado:** Usar la conexión en un `with` maneja la transacción, pero no cierra la conexión.

**Clases:** [Clase 045 — SQL desde Python: sqlite3, SQLAlchemy, DuckDB](../../classes/parte-0-prerrequisitos/045-sql-desde-python-sqlite3-sqlalchemy-duckdb/README.md)

**Términos asociados:** [Driver](d.md#t-driver) · [Conexión](c.md#t-conexion) · [Cursor](c.md#t-cursor) · [Parameterized query (`?` o `:name`)](p.md#t-parameterizedqueryoname) · [Transacción](t.md#t-transaccion)

**Contenidos asociados:** `sqlite3` stdlib: connect, cursor, fetchall; Placeholders `?` y `:nombre`; SQLAlchemy `create_engine('postgresql://...')`; `pd.read_sql` y `df.to_sql`; DuckDB: SQL sobre DataFrames y archivos; Cuándo cada uno

**Fuentes de la clase 045:**

- [Python `sqlite3` docs](https://docs.python.org/3.12/library/sqlite3.html)
- [SQLAlchemy tutorial](https://docs.sqlalchemy.org/en/20/tutorial/)
- [DuckDB Python API](https://duckdb.org/docs/api/python/overview)
- [OWASP — SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

<a id="t-srm"></a>

## SRM

El reparto observado no coincide con el planificado.

Sigla de sample ratio mismatch: el reparto de usuarios observado se aparta del planificado más de lo que explica el azar. Señala fallas de asignación, registro o filtrado que pueden sesgar todo el experimento. Se revisa con un test chi-cuadrado de bondad de ajuste antes de mirar cualquier resultado. Si aparece, investigá la causa antes de concluir nada. Es un control de calidad obligatorio.

**Cuidado:** Corregir los pesos sin entender el origen no recupera necesariamente la comparabilidad.

**Clases:** [Clase 185 — A/B testing: tamaño de muestra, poder estadístico](../../classes/parte-3-estadistica-inferencial/185-a-b-testing-tamano-de-muestra-poder-estadistico/README.md)

**Términos asociados:** [Control (A) y variante (B)](c.md#t-controlayvarianteb) · [χ²](simbolos.md#t-χ²) · [Observado (`O`)](o.md#t-observadoo) · [Esperado (`E`)](e.md#t-esperadoe)

**Fuentes de la clase 185:**

- Bruce & Bruce, **cap. 3** — *A/B Testing*.
- Kohavi, R., Tang, D. & Xu, Y. (2020), *Trustworthy Online Controlled Experiments*, Cambridge University Press — la biblia industrial.
- Deng, A. et al. (2013), *Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data*, WSDM (CUPED original).
- Howard, Ramdas, McAuliffe & Sekhon (2021), *Time-Uniform, Nonparametric, Nonasymptotic Confidence Sequences*, Annals of Statistics.
- [`statsmodels.stats.power`](https://www.statsmodels.org/v0.14.6/stats.html#power-and-sample-size-calculations).
- [confseq](https://github.com/gostevehoward/confseq) — always-valid CIs.

<a id="t-srt"></a>

## SRT

Formato de texto para subtítulos.

Es un formato de texto simple para subtítulos: cada entrada tiene un número, el intervalo de inicio y fin y las líneas que se muestran, separadas de la siguiente por una línea en blanco. Se genera a partir de las marcas de tiempo que devuelve el modelo de transcripción y lo reconocen muchos reproductores. Es útil para entregar el resultado editable. Revisá la sincronización y el largo de cada línea antes de publicar.

**Cuidado:** Los tiempos usan coma antes de los milisegundos, y con audio troceado hay que sumar el desplazamiento de cada tramo.

**Clases:** [Clase 147 — Whisper: ASR, transcripción, traducción de audio](../../classes/parte-2-deep-learning/147-whisper-asr-audio-transcripcion-traduccion/README.md)

**Términos asociados:** [ASR](a.md#t-asr) · [Chunk](c.md#t-chunk) · [WER](w.md#t-wer)

**Fuentes de la clase 147:**

- Radford et al. (2022), *Robust Speech Recognition via Large-Scale Weak Supervision*, OpenAI.
- [Whisper repo](https://github.com/openai/whisper).
- [Distil-Whisper](https://github.com/huggingface/distil-whisper).
- [Insanely Fast Whisper](https://github.com/Vaibhavs10/insanely-fast-whisper).

<a id="t-stackunstack"></a>

## `stack` / `unstack`

Mueven niveles entre filas y columnas. **`unstack`** sube un nivel del index a columnas (long→wide). **`stack`** baja un nivel de columnas al index (wide→long). Reversibles.

Cambian la forma de una tabla sin recalcular valores. unstack toma un nivel de las filas y lo despliega como columnas, útil para comparar categorías lado a lado; stack hace el camino inverso y deja una fila por combinación, práctico para graficar o modelar. Por defecto trabajan con el nivel más interno, pero podés indicar otro. Complementan a pivot y melt.

**Ejemplo:** Con ventas por país y año, unstack del año produce una columna por cada año.

**Cuidado:** La ida y vuelta puede no ser idéntica: aparecen faltantes para combinaciones ausentes y pueden cambiar tipos u orden.

**Clases:** [Clase 026 — Pandas: MultiIndex](../../classes/parte-0-prerrequisitos/026-pandas-multiindex/README.md)

**Términos asociados:** [`MultiIndex`](m.md#t-multiindex) · [Formato ancho](f.md#t-formatoancho) · [Formato largo](f.md#t-formatolargo) · [`pivot` (sin _table)](p.md#t-pivotsintable)

**Contenidos asociados:** MultiIndex: motivación; Construcción: tuples, arrays, from_product; Indexación: tuple selector; `stack` / `unstack` — pivot rápido; groupby + multiindex resultado; Cuándo aplanar

**Fuentes de la clase 026:**

- VanderPlas, **cap. 3** § 3.6.
- [pandas MultiIndex user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/advanced.html)

<a id="t-stackingstackedgeneralization"></a>

## Stacking (stacked generalization)

Técnica de ensamble donde se entrenan **M modelos base** sobre el train set; sus predicciones (out-of-fold) se usan como features para entrenar un **meta-modelo** que aprende a combinarlas. Introducido por Wolpert (1992).

El stacking combina modelos aprendiendo cuánto y cuándo confiar en cada uno. Primero entrena varios modelos base y genera predicciones out-of-fold; esas predicciones son las columnas de entrada de un meta-modelo, que aprende a combinarlas. Resulta útil cuando tenés modelos buenos y distintos entre sí y querés exprimir una mejora adicional. A cambio aumentan el tiempo de entrenamiento, la complejidad de despliegue y la dificultad para explicar el resultado.

**Cuidado:** Usar predicciones de modelos sobre filas con las que se entrenaron produce fuga y sobreajuste del meta-modelo.

**Clases:** [Clase 090 — Stacking (stacked generalization)](../../classes/parte-1-machine-learning-clasico/090-stacking/README.md)

**Términos asociados:** [Meta-modelo](m.md#t-metamodelo) · [Out-of-fold (OOF)](o.md#t-outoffoldoof) · [Base learners (nivel 0)](b.md#t-baselearnersnivel0) · [Stacking vs voting](s.md#t-stackingvsvoting)

**Contenidos asociados:** Idea: ensamble de dos niveles; Base learners heterogéneos; Meta-modelo (blender); Out-of-fold predictions; `StackingClassifier` / `StackingRegressor`; `passthrough`; Costo y cuándo conviene

**Fuentes de la clase 090:**

- Géron, **cap. 7** § *Stacking*.
- Wolpert, D. (1992). *Stacked Generalization*. Neural Networks 5(2).
- [sklearn `StackingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingClassifier.html)
- [sklearn `StackingRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingRegressor.html)
- [sklearn user guide — Stacked generalization](https://scikit-learn.org/1.8/modules/ensemble.html#stacked-generalization)

<a id="t-stackingvsvoting"></a>

## Stacking vs voting

Voting (hard/soft) **promedia** o **vota** las predicciones de los base con pesos fijos. Stacking **aprende los pesos** (y combinaciones no lineales) vía el blender. Más expresivo pero más caro y más propenso a overfit si el blender es complejo.

La diferencia está en cómo se combinan los modelos. Voting usa una regla fijada de antemano, mayoría o promedio, eventualmente con pesos que elegís. Stacking entrena un modelo adicional que aprende la combinación a partir de predicciones out-of-fold, y puede captar que un integrante es mejor en ciertas situaciones. Empezá por voting porque es simple y barato; pasá a stacking si la validación muestra una ganancia que justifique la complejidad.

**Cuidado:** Stacking no garantiza superar a voting ni al mejor modelo individual.

**Clases:** [Clase 090 — Stacking (stacked generalization)](../../classes/parte-1-machine-learning-clasico/090-stacking/README.md)

**Términos asociados:** [Voto *soft](v.md#t-votosoft) · [Voto *hard](v.md#t-votohard) · [Stacking (stacked generalization)](s.md#t-stackingstackedgeneralization) · [Meta-modelo](m.md#t-metamodelo)

**Contenidos asociados:** Idea: ensamble de dos niveles; Base learners heterogéneos; Meta-modelo (blender); Out-of-fold predictions; `StackingClassifier` / `StackingRegressor`; `passthrough`; Costo y cuándo conviene

**Fuentes de la clase 090:**

- Géron, **cap. 7** § *Stacking*.
- Wolpert, D. (1992). *Stacked Generalization*. Neural Networks 5(2).
- [sklearn `StackingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingClassifier.html)
- [sklearn `StackingRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingRegressor.html)
- [sklearn user guide — Stacked generalization](https://scikit-learn.org/1.8/modules/ensemble.html#stacked-generalization)

<a id="t-stackingclassifierstackingregressor"></a>

## `StackingClassifier` / `StackingRegressor`

Implementación de sklearn (`sklearn.ensemble`). API: `StackingClassifier(estimators=[(nombre, modelo), ...], final_estimator=Logistic(), cv=5)`. Internamente entrena los base con CV para generar predicciones out-of-fold, después reentrena cada base sobre todo el train, y entrena el blender sobre las predicciones OOF.

Son las clases de scikit-learn que automatizan el stacking para clasificación y regresión. Les pasás una lista de modelos con nombre y un estimador final. Internamente generan predicciones con validación cruzada para entrenar al estimador final y ajustan cada modelo base con todo el entrenamiento para usarlo al predecir. Conviene usarlas en vez de armarlo a mano, porque reducen el riesgo de fuga y se integran con pipelines y búsqueda de hiperparámetros.

**Ejemplo:** StackingClassifier con un bosque y una SVM como estimators y una regresión logística como final_estimator.

**Cuidado:** El preprocesamiento que se aprende de los datos debe ir dentro de un pipeline para no filtrar información entre pliegues.

**Clases:** [Clase 090 — Stacking (stacked generalization)](../../classes/parte-1-machine-learning-clasico/090-stacking/README.md)

**Términos asociados:** [`cv` en stacking](c.md#t-cvenstacking) · [`passthrough=True`](p.md#t-passthroughtrue) · [Out-of-fold predictions (OOF)](o.md#t-outoffoldpredictionsoof) · [`Pipeline` (sklearn)](p.md#t-pipelinesklearn)

**Contenidos asociados:** Idea: ensamble de dos niveles; Base learners heterogéneos; Meta-modelo (blender); Out-of-fold predictions; `StackingClassifier` / `StackingRegressor`; `passthrough`; Costo y cuándo conviene

**Fuentes de la clase 090:**

- Géron, **cap. 7** § *Stacking*.
- Wolpert, D. (1992). *Stacked Generalization*. Neural Networks 5(2).
- [sklearn `StackingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingClassifier.html)
- [sklearn `StackingRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingRegressor.html)
- [sklearn user guide — Stacked generalization](https://scikit-learn.org/1.8/modules/ensemble.html#stacked-generalization)

<a id="t-stage"></a>

## Stage

Paso del pipeline con sus entradas, salidas y comando.

En DVC es un eslabón del pipeline declarado en dvc.yaml: un comando junto con sus dependencias, parámetros y salidas. Al reproducir, DVC compara las huellas actuales con las anotadas en dvc.lock y saltea los pasos cuyas entradas no cambiaron, así que no repetís trabajo caro. Decide por contenido, no por fecha de modificación. Usalo para encadenar preparación, entrenamiento y evaluación de forma reproducible.

**Ejemplo:** Un paso prepare genera datos limpios y un paso train los consume.

**Cuidado:** Si el script no figura en las dependencias, lo editás y DVC cree que todo está al día. No confundir con los stages de MLflow.

**Clases:** [Clase 194 — Versionado de datos con DVC](../../classes/parte-4-mlops/194-versionado-de-datos-con-dvc/README.md)

**Términos asociados:** [Puntero (`.dvc`)](p.md#t-punterodvc) · [Hash](h.md#t-hash) · [Pipeline](p.md#t-pipeline) · [Reproducible](r.md#t-reproducible)

**Contenidos asociados:** El problema: git LFS no escala a TB; Modelo mental DVC: pointer en git + blob en remote; `dvc add` vs `dvc.yaml` stages; Remotes (S3, GCS, Azure, SSH, local); `dvc.lock` — el "lockfile" de tu pipeline; `dvc exp` — branching-less experiments

**Fuentes de la clase 194:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 6** — *Model Development and Offline Evaluation*, sección sobre data versioning.
- [DVC 3.x documentation](https://dvc.org/doc) — empezar por *Get Started*.
- [DVC `dvc.yaml` reference](https://dvc.org/doc/user-guide/project-structure/dvcyaml-files) — todos los campos de stage.
- [Iterative Studio](https://studio.iterative.ai) — UI hosted opcional para visualizar pipelines DVC (no requerida, gratis para repos públicos).
- Comparativa práctica DVC vs LFS vs LakeFS: [*Data versioning landscape 2024*](https://lakefs.io/blog/data-version-control/).

<a id="t-staging"></a>

## Staging

Los cambios elegidos para la próxima foto.

Es la antesala del commit. Te deja decidir qué cambios forman parte de la próxima foto, aunque hayas modificado muchas cosas a la vez. Con `git add` pasás cambios a esa zona y con `git diff --staged` revisás exactamente lo que vas a registrar. Sirve para armar commits ordenados, separando una corrección de un experimento, y para evitar incluir archivos temporales o con datos sensibles. Podés sacar algo de ahí sin perder la edición.

**Ejemplo:** Agregás el archivo corregido y dejás afuera un notebook de pruebas.

**Cuidado:** Usar `git add .` sin mirar `git status` y terminar commiteando datos o credenciales.

**Clases:** [Clase 003 — Git y GitHub para data scientists](../../classes/parte-0-prerrequisitos/003-git-y-github-para-data-scientists/README.md)

**Términos asociados:** [Commit](c.md#t-commit) · [Working tree / Staging / Repo / Remote](w.md#t-workingtreestagingreporemote)

**Contenidos asociados:** Modelo de git: working tree → staging → repo → remote; Commits atómicos + mensajes convencionales; Branches y merge vs rebase; `.gitignore` para data science; Conflictos: anatomía y resolución; Pull Requests + review en GitHub; `git reflog` — la red de seguridad

**Fuentes de la clase 003:**

- [Pro Git book](https://git-scm.com/book) — cap. 2 *Git Basics*, cap. 3 *Branching*.
- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub CLI manual](https://cli.github.com/manual/)

<a id="t-standardscaler"></a>

## `StandardScaler`

Resta media y divide por desvío estándar (z-score). Necesario para modelos sensibles a escala: SVM, KNN, redes neuronales, regresión regularizada (Ridge/Lasso). Árboles no lo necesitan.

Lleva cada variable numérica a media cero y desvío uno usando estadísticas aprendidas en entrenamiento. Importa en métodos que dependen de distancias, penalizaciones o gradientes, donde una columna con números grandes puede dominar. Los árboles en general no lo necesitan. Ponelo en un pipeline para que `fit` use solo entrenamiento. No cambia la forma de la distribución ni la vuelve normal.

**Ejemplo:** `make_pipeline(StandardScaler(), KNeighborsClassifier())`

**Cuidado:** Es sensible a atípicos; si son muchos, mirá `RobustScaler`.

**Clases:** [Clase 054 — Proyecto end-to-end: visión, datos, exploración, preparación](../../classes/parte-1-machine-learning-clasico/054-proyecto-end-to-end-vision-datos-exploracion-preparacion/README.md)

**Términos asociados:** [`fit` / `transform`](f.md#t-fittransform) · [`Pipeline` (sklearn)](p.md#t-pipelinesklearn) · [Regularización](r.md#t-regularizacion) · [Instance-based learning](i.md#t-instancebasedlearning)

**Contenidos asociados:** Framing del problema; EDA: describe, hist, corr, geo plot; Stratified split por income bucket; Limpieza: NaN, outliers, tipos; Encoding categórico (`OneHotEncoder`, `OrdinalEncoder`); Scaling (`StandardScaler`, `MinMaxScaler`); Pipelines + `ColumnTransformer`

**Fuentes de la clase 054:**

- Géron, **cap. 2** — *End-to-End Machine Learning Project* (California Housing).
- [sklearn — `Pipeline` y `ColumnTransformer`](https://scikit-learn.org/1.8/modules/compose.html)
- [sklearn — `impute` (`SimpleImputer`, `KNNImputer`, `IterativeImputer`)](https://scikit-learn.org/1.8/modules/impute.html)
- [sklearn — `TargetEncoder`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.TargetEncoder.html)
- [`category_encoders` docs](https://contrib.scikit-learn.org/category_encoders/)
- Rubin, D. B. (1976). *Inference and missing data*. Biometrika.

<a id="t-stateful"></a>

## Stateful

Que acumula información entre batches.

Describe un objeto que conserva información entre llamadas. Una métrica stateful acumula conteos o sumas lote tras lote y calcula el resultado al final, en lugar de promediar resultados parciales, lo que sería incorrecto para métricas como la precisión. También hay capas recurrentes que guardan su estado entre lotes consecutivos. Usalo cuando el cálculo depende de todo lo visto, y definí cuándo se reinicia.

**Cuidado:** Si no reiniciás el estado entre épocas o conjuntos, arrastrás valores anteriores.

**Clases:** [Clase 119 — Losses, métricas, capas, modelos custom](../../classes/parte-2-deep-learning/119-losses-metricas-capas-modelos-custom/README.md)

**Términos asociados:** [Métrica](m.md#t-metrica) · [`train_step`](t.md#t-trainstep) · [Lote (batch)](l.md#t-lotebatch) · [Estado oculto](e.md#t-estadooculto)

**Fuentes de la clase 119:**

- Géron, **cap. 12** — *Custom Loss Functions, Metrics, Layers and Models*.
- Lin et al. (2017), *Focal Loss for Dense Object Detection*, ICCV.
- [Keras — Making new layers and models](https://keras.io/guides/making_new_layers_and_models_via_subclassing/).
- [Keras — Customize what happens in `fit()`](https://keras.io/guides/customizing_what_happens_in_fit/).

<a id="t-statuscode"></a>

## Status code

Número HTTP que indica resultado: **2xx** éxito, **3xx** redirect, **4xx** error cliente (404 no encontrado, 401 no auth, 403 prohibido, 429 rate limited), **5xx** error servidor.

Es el número con el que el servidor resume qué pasó con tu pedido, antes de que mires el cuerpo. La primera cifra indica la familia: éxito, redirección, error del cliente o error del servidor. Te permite decidir qué hacer: corregir el pedido, autenticarte, esperar o reintentar. Revisalo siempre, porque una respuesta de error igual llega como objeto y puede traer texto que parece válido. En `requests`, `raise_for_status` convierte errores en excepciones.

**Ejemplo:** Ante un 429 esperás y reintentás; ante un 404 revisás la dirección.

**Cuidado:** Reintentar un error del cliente sin cambiar el pedido no suele servir.

**Clases:** [Clase 047 — APIs REST con requests](../../classes/parte-0-prerrequisitos/047-apis-rest-con-requests/README.md)

**Términos asociados:** [Response](r.md#t-response) · [Rate limiting](r.md#t-ratelimiting) · [`requests`](r.md#t-requests)

**Contenidos asociados:** Métodos HTTP: GET, POST, PUT, DELETE; Status codes: 2xx/3xx/4xx/5xx; Params, headers, body; Autenticación: Bearer token, API key; Paginación: offset/limit, cursor, link header; Rate limiting + retry exponencial; `requests.Session` para reuso

**Fuentes de la clase 047:**

- [requests docs](https://requests.readthedocs.io/)
- [urllib3 Retry](https://urllib3.readthedocs.io/en/2.7.0/reference/urllib3.util.html#urllib3.util.Retry)
- [GitHub REST API](https://docs.github.com/en/rest)
- [HTTP status codes (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [httpx docs](https://www.python-httpx.org/)
- [asyncio + Jupyter (autoawait)](https://ipython.readthedocs.io/en/9.12.0/interactive/autoawait.html)

<a id="t-step"></a>

## Step

Una actualización de pesos (un batch).

Es la unidad de avance del entrenamiento: se toma un lote, se calcula la pérdida y su gradiente, y el optimizador actualiza los pesos una vez. Una época contiene tantos steps como lotes tengan los datos. Muchos ajustes se expresan en steps, como la duración del warmup o la forma del schedule, porque así no dependen del tamaño de la época. Contarlos bien evita que la tasa de aprendizaje decaiga antes o después de lo previsto.

**Cuidado:** Con acumulación de gradientes, varios lotes forman una sola actualización.

**Clases:** [Clase 115 — Learning rate scheduling](../../classes/parte-2-deep-learning/115-learning-rate-scheduling/README.md)

**Términos asociados:** [Lote (batch)](l.md#t-lotebatch) · [Epoch](e.md#t-epoch) · [Schedule](s.md#t-schedule) · [Optimizer step](o.md#t-optimizerstep)

**Fuentes de la clase 115:**

- Géron, **cap. 11** — *Learning Rate Scheduling*.
- Loshchilov & Hutter (2017), *SGDR: Stochastic Gradient Descent with Warm Restarts*, ICLR.
- Smith (2018), *Super-Convergence: Very Fast Training of Neural Networks Using Large Learning Rates*.
- [Keras LR schedules](https://keras.io/api/optimizers/learning_rate_schedules/).

<a id="t-stochasticdepth"></a>

## Stochastic Depth

Saltear la corrección `b(x)` al azar durante el entrenamiento.

Regulariza redes residuales profundas saltando bloques enteros al azar durante el entrenamiento: se omite la corrección b(x) y la entrada sigue por el atajo. Así cada paso entrena una red de distinta profundidad y los bloques no dependen tanto unos de otros. En inferencia se usan todos. Suele asignarse una probabilidad de descarte que crece con la profundidad. Solo ahorra cómputo si realmente no calculás la rama descartada.

**Cuidado:** Necesita un camino residual; sin él, descartar un bloque cortaría la información.

**Clases:** [Clase 117 — Regularización moderna: Stochastic Depth, DropPath, LayerDrop](../../classes/parte-2-deep-learning/117-stochastic-depth-droppath-layerdrop/README.md)

**Términos asociados:** [`p`](p.md#t-p) · [DropPath](d.md#t-droppath) · [LayerDrop](l.md#t-layerdrop) · [Bloque residual](b.md#t-bloqueresidual) · [Dropout](d.md#t-dropout)

**Fuentes de la clase 117:**

- Huang et al. (2016), *Deep Networks with Stochastic Depth*, ECCV.
- Fan et al. (2020), *Reducing Transformer Depth on Demand with Structured Dropout (LayerDrop)*, ICLR.
- Touvron et al. (2021), *DeiT* — stochastic depth en ViT.
- [timm DropPath](https://timm.fast.ai/).

<a id="t-stochasticgradientdescentsgd"></a>

## Stochastic Gradient Descent (SGD)

Cada update usa **una sola** muestra (elegida al azar). Costo O(n) por iteración. Camino ruidoso, "rebota" cerca del mínimo sin asentarse → requiere `learning_schedule` decreciente para que el ruido baje con el tiempo.

Actualiza los parámetros con una sola muestra por vez, así empieza a mejorar sin recorrer todos los datos. Es útil con conjuntos enormes y aprendizaje incremental. La dirección de cada paso es ruidosa: eso puede ayudar a salir de zonas malas, pero impide asentarse en el mínimo si la tasa no disminuye. Mezclá el orden de las muestras en cada época y escalá las variables.

**Clases:** [Clase 070 — Gradient Descent: batch, stochastic, mini-batch](../../classes/parte-1-machine-learning-clasico/070-gradient-descent-batch-stochastic-mini-batch/README.md)

**Términos asociados:** [`SGDClassifier`](s.md#t-sgdclassifier) · [Mini-batch Gradient Descent](m.md#t-minibatchgradientdescent) · [Batch Gradient Descent (BGD)](b.md#t-batchgradientdescentbgd) · [Learning schedule](l.md#t-learningschedule)

**Contenidos asociados:** Gradiente de la MSE y regla de update `θ := θ - η·∇`; Batch GD: usa todo el dataset por step; Stochastic GD: 1 muestra por step; Mini-batch GD: lotes de 32–256; Learning rate `η` y learning schedule; Feature scaling como prerrequisito; `SGDRegressor` de sklearn

**Fuentes de la clase 070:**

- Géron, **cap. 4** — *Training Models*, sección "Gradient Descent".
- [scikit-learn — `SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html)
- [scikit-learn — Stochastic Gradient Descent user guide](https://scikit-learn.org/1.8/modules/sgd.html)
- [Sebastian Ruder — *An overview of gradient descent optimization algorithms*](https://www.ruder.io/optimizing-gradient-descent/)

<a id="t-stratifiedsplit"></a>

## Stratified split

Separación train/test que preserva la distribución de una variable clave (target en clasificación, o un bucket de una numérica como `income_cat`). Evita que el test caiga sesgado por azar — crítico en N chico.

Es una separación que conserva en cada parte las proporciones de una variable importante. Evita que, por azar, la prueba quede casi sin una clase rara o sin un segmento. En clasificación se estratifica por la etiqueta; en regresión se puede discretizar una variable en tramos. Usalo cuando hay desbalance o pocos datos. No corresponde si la separación debe respetar el tiempo, y para grupos se necesitan esquemas específicos.

**Ejemplo:** `train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)`

**Cuidado:** Cada estrato necesita suficientes casos para repartirse.

**Clases:** [Clase 054 — Proyecto end-to-end: visión, datos, exploración, preparación](../../classes/parte-1-machine-learning-clasico/054-proyecto-end-to-end-vision-datos-exploracion-preparacion/README.md)

**Términos asociados:** [Estratificar](e.md#t-estratificar) · [Sampling bias](s.md#t-samplingbias) · [Train / validation / test split](t.md#t-trainvalidationtestsplit)

**Contenidos asociados:** Framing del problema; EDA: describe, hist, corr, geo plot; Stratified split por income bucket; Limpieza: NaN, outliers, tipos; Encoding categórico (`OneHotEncoder`, `OrdinalEncoder`); Scaling (`StandardScaler`, `MinMaxScaler`); Pipelines + `ColumnTransformer`

**Fuentes de la clase 054:**

- Géron, **cap. 2** — *End-to-End Machine Learning Project* (California Housing).
- [sklearn — `Pipeline` y `ColumnTransformer`](https://scikit-learn.org/1.8/modules/compose.html)
- [sklearn — `impute` (`SimpleImputer`, `KNNImputer`, `IterativeImputer`)](https://scikit-learn.org/1.8/modules/impute.html)
- [sklearn — `TargetEncoder`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.TargetEncoder.html)
- [`category_encoders` docs](https://contrib.scikit-learn.org/category_encoders/)
- Rubin, D. B. (1976). *Inference and missing data*. Biometrika.

<a id="t-stratifiedkfold"></a>

## `StratifiedKFold`

Variante de K-Fold que **conserva la proporción de clases** en cada fold. Imprescindible con desbalanceo: con K-Fold común podrías terminar con un fold sin un solo 5.

Evita que la validación cruzada dé resultados erráticos porque un fold quedó casi sin casos de una clase. Reparte las muestras en k partes manteniendo aproximadamente la proporción original de clases en cada una, y rota cuál se usa para evaluar. Usalo en clasificación, especialmente con desbalance. No resuelve dependencias entre filas: si hay grupos repetidos o un orden temporal, necesitás particiones que respeten eso.

**Clases:** [Clase 062 — Clasificación binaria con MNIST](../../classes/parte-1-machine-learning-clasico/062-clasificacion-binaria-con-mnist/README.md)

**Términos asociados:** [Cross-validation (CV)](c.md#t-crossvalidationcv) · [Fold](f.md#t-fold) · [Stratified split](s.md#t-stratifiedsplit) · [`cross_val_score(clf, X, y, cv=3, scoring='accuracy')`](c.md#t-crossvalscoreclfxycv3scoringaccuracy)

**Contenidos asociados:** `fetch_openml('mnist_784')`; Target binario 5 vs no-5; `SGDClassifier(random_state=42)`; `cross_val_score` + `StratifiedKFold`; Accuracy paradox; `predict` vs `decision_function` vs `predict_proba`

**Fuentes de la clase 062:**

- Géron, **cap. 3** § "Training a Binary Classifier" y "Measuring Accuracy Using Cross-Validation".
- [sklearn `SGDClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDClassifier.html)
- [sklearn `fetch_openml`](https://scikit-learn.org/1.8/modules/generated/sklearn.datasets.fetch_openml.html)
- [sklearn `StratifiedKFold`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.StratifiedKFold.html)

<a id="t-stride"></a>

## Stride

Cuántas posiciones avanza el filtro cada vez.

Es el salto que da el filtro, o la ventana de pooling, entre una posición y la siguiente. Con stride uno recorre todas las posiciones; con stride mayor saltea y produce un mapa más chico, lo que ahorra cómputo y amplía el campo receptivo de las capas posteriores. Es una alternativa al pooling para reducir resolución. Elegilo según cuánto detalle espacial necesite tu tarea.

**Cuidado:** Un stride mayor que el tamaño del filtro deja posiciones sin mirar.

**Clases:** [Clase 128 — Capas convolucionales, filtros, feature maps](../../classes/parte-2-deep-learning/128-capas-convolucionales-filtros-feature-maps/README.md) · [Clase 134 — YOLOv11 práctico: detección, segmentación, pose, tracking](../../classes/parte-2-deep-learning/134-yolov11-deteccion-segmentacion-practica/README.md)

**Términos asociados:** [Filtro (kernel)](f.md#t-filtrokernel) · [Padding](p.md#t-padding) · [Pooling](p.md#t-pooling) · [Campo receptivo](c.md#t-camporeceptivo)

**Fuentes de la clase 128:**

- Géron, **cap. 14** — *Deep Computer Vision Using Convolutional Neural Networks*.
- LeCun et al. (1998), *Gradient-based learning applied to document recognition* — LeNet, paper canónico.
- [Keras Conv2D](https://keras.io/api/layers/convolution_layers/convolution2d/).
- [CS231n CNN notes](https://cs231n.github.io/convolutional-networks/) — referencia clásica de Stanford.

<a id="t-strides"></a>

## `strides`

Bytes que el array salta para moverse 1 paso en cada dimensión. Permite vistas eficientes sin copiar memoria (transpose, slicing). Detalle interno pero útil para entender por qué algunas operaciones son gratis.

Explican cómo NumPy interpreta un bloque lineal de memoria como una grilla. Cada número dice cuántos bytes avanzar para pasar al siguiente elemento de un eje. Cambiando solo estos pasos y la forma se puede trasponer o tomar uno de cada dos elementos sin copiar datos. Normalmente no los manipulás; conocerlos ayuda a entender las vistas y por qué algunos recorridos de memoria resultan más rápidos que otros.

**Ejemplo:** En `a[::2]`, el stride se duplica y los datos siguen siendo los mismos.

**Cuidado:** Confundir stride, medido en bytes, con cantidad de elementos.

**Clases:** [Clase 014 — NumPy: tipos, creación, atributos](../../classes/parte-0-prerrequisitos/014-numpy-tipos-creacion-atributos/README.md)

**Términos asociados:** [`ndarray`](n.md#t-ndarray) · [Vista](v.md#t-vista) · [Byte](b.md#t-byte) · [Slicing](s.md#t-slicing)

**Contenidos asociados:** `ndarray`: memoria contigua + dtype fijo; Creación: `array`, `zeros`, `arange`, `linspace`; `dtype`: int8/16/32/64, float32/64, bool; Atributos: shape, dtype, ndim, size, nbytes; `astype` y promoción de tipos; `random` moderno: `default_rng(seed)`

**Fuentes de la clase 014:**

- VanderPlas, **cap. 2**, §§ 2.1–2.2 *Understanding Data Types* + *The Basics of NumPy Arrays*.
- [NumPy user guide — Array creation](https://numpy.org/doc/2.4/user/basics.creation.html)
- [NumPy dtypes](https://numpy.org/doc/2.4/reference/arrays.dtypes.html)
- [`Generator` random API](https://numpy.org/doc/2.4/reference/random/generator.html)

<a id="t-string"></a>

## String

Una cadena de texto, como `"Ana"`.

Es una secuencia de caracteres, el tipo str de Python, usado para nombres, códigos, descripciones o mensajes. Es inmutable: cada transformación produce una cadena nueva. En datos reales suele venir con mayúsculas inconsistentes, espacios o acentos que impiden coincidencias, así que normalizar texto es parte frecuente de la limpieza. En pandas las operaciones sobre columnas de texto se hacen con el accesorio str.

**Ejemplo:** La cadena Ana con un espacio al final no es igual a Ana sin él.

**Cuidado:** Un número guardado como texto concatena en vez de sumar.

**Clases:** [Clase 030 — Pandas: operaciones vectorizadas sobre strings](../../classes/parte-0-prerrequisitos/030-pandas-operaciones-vectorizadas-sobre-strings/README.md)

**Términos asociados:** [Accessor `.str`](a.md#t-accessorstr) · [Regex](r.md#t-regex) · [Inmutable](i.md#t-inmutable) · [Codificación](c.md#t-codificacion)

**Contenidos asociados:** Accessor `.str`; Casos típicos: lower, strip, replace, contains; Regex con `.str.extract` y grupos nombrados; `.str.split(expand=True)` → DataFrame; `dtype='string'` (nullable) vs object; `Categorical` para baja cardinalidad

**Fuentes de la clase 030:**

- VanderPlas, **cap. 3** § 3.11.
- [pandas Text data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/text.html)
- [pandas Categorical](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/categorical.html)
- [Python `re` HOWTO](https://docs.python.org/3.12/howto/regex.html)

<a id="t-study"></a>

## Study

El historial de todos los intentos de una búsqueda.

Es el objeto de Optuna que dirige una optimización y guarda su historial. Definís si querés maximizar o minimizar, llamás a `optimize` con la función objetivo y después consultás el mejor valor, sus parámetros y todos los intentos. Con un almacenamiento persistente se puede reanudar o compartir entre procesos. Su historial alimenta al sampler para proponer nuevos valores a medida que avanza.

**Ejemplo:** `study = optuna.create_study(direction="minimize")` y `study.optimize(objetivo, n_trials=30)`

**Cuidado:** La dirección por defecto es minimizar; si devolvés un puntaje, indicá maximizar.

**Clases:** [Clase 058 — Optuna y HPO bayesiano dedicado](../../classes/parte-1-machine-learning-clasico/058-optuna-bayesian-hpo-dedicado/README.md)

**Términos asociados:** [Trial](t.md#t-trial) · [Función objetivo](f.md#t-funcionobjetivo) · [Sampler](s.md#t-sampler) · [Pruner](p.md#t-pruner)

**Fuentes de la clase 058:**

- Akiba et al. (2019), *Optuna*, KDD.
- [Optuna docs](https://optuna.org/) — tutorials y examples.
- Bergstra, Bardenet, Bengio & Kégl (2011), *Algorithms for Hyper-Parameter Optimization*, NeurIPS — paper original TPE.

<a id="t-stylesheet"></a>

## Stylesheet

Conjunto de rcParams predefinidos en un archivo `.mplstyle`. Activa con `plt.style.use('nombre')`. Cambia colors, fonts, grids, spines, etc., consistentemente.

Reúne en un solo nombre un conjunto de preferencias visuales, de modo que todos los gráficos tengan la misma apariencia sin repetir código. Matplotlib trae varios y podés crear los tuyos. Se activa globalmente con plt.style.use o de forma temporal con un contexto. Es útil para identidad de equipo, publicaciones o impresión. Así separás las decisiones estéticas del código que analiza datos.

**Ejemplo:** Aplicar un estilo en escala de grises para un informe que se imprimirá.

**Cuidado:** Los estilos afectan lo que se crea después de activarlos y pueden combinarse, pisando valores anteriores.

**Clases:** [Clase 039 — Matplotlib: stylesheets](../../classes/parte-0-prerrequisitos/039-matplotlib-stylesheets/README.md)

**Términos asociados:** [`rcParams`](r.md#t-rcparams) · [`.mplstyle`](simbolos.md#t-mplstyle) · [`plt.style.context(name)`](p.md#t-pltstylecontextname) · [`plt.style.available`](p.md#t-pltstyleavailable)

**Contenidos asociados:** `plt.style.available`; `plt.style.use(...)` global; `with plt.style.context(...)`; Archivo `.mplstyle` propio; Stylesheets comunes; rcParams override puntual

**Fuentes de la clase 039:**

- VanderPlas, **cap. 4** § 4.11.
- [matplotlib stylesheets gallery](https://matplotlib.org/3.10.8/gallery/style_sheets/style_sheets_reference.html)

<a id="t-subclassing"></a>

## Subclassing

Definir el modelo como una clase de Python.

Es definir un modelo como una clase de Python que hereda de la clase base: declarás las capas en el constructor y escribís el paso hacia adelante en call o forward. Da libertad para usar condiciones, bucles y lógica dinámica. Usalo cuando la arquitectura no se exprese cómodamente como secuencia o grafo fijo. Para casos simples, las API Sequential o funcional son más fáciles de inspeccionar y guardar.

**Cuidado:** En Keras, el modelo puede no conocer sus formas hasta ejecutarse y guardarlo requiere cuidar la serialización de la configuración.

**Clases:** [Clase 103 — Keras Functional API y Subclassing](../../classes/parte-2-deep-learning/103-keras-functional-api-y-subclassing/README.md)

**Términos asociados:** [Grafo](g.md#t-grafo) · [Tensor simbólico](t.md#t-tensorsimbolico) · [Herencia](h.md#t-herencia) · [`nn.Module`](n.md#t-nnmodule)

**Fuentes de la clase 103:**

- Géron, **cap. 10** — *The Functional API* y *The Subclassing API*.
- Cheng et al. (2016), *Wide & Deep Learning for Recommender Systems*, DLRS.
- [Keras — The Functional API](https://keras.io/guides/functional_api/).
- [Keras — Making new layers and models via subclassing](https://keras.io/guides/making_new_layers_and_models_via_subclassing/).

<a id="t-subgrupo"></a>

## Subgrupo

Parte de la población que se evalúa por separado.

Un promedio global puede esconder que el modelo falla mucho con cierta gente. Al separar la evaluación por grupos, por ejemplo por rango de edad o región, calculás las mismas métricas en cada parte y comparás. Hacelo antes de publicar el modelo y durante el monitoreo, en especial cuando las decisiones afectan personas. Los grupos con pocos casos dan estimaciones inestables, así que informá siempre cuántos ejemplos hay en cada uno.

**Clases:** [Clase 060 — Model Cards y Responsible ML](../../classes/parte-1-machine-learning-clasico/060-model-cards-y-responsible-ml/README.md) · [Clase 223 — Tipos de sesgo algorítmico y orígenes](../../classes/parte-7-etica-fairness-privacidad/223-tipos-de-sesgo-algoritmico-y-origenes/README.md)

**Términos asociados:** [Slice](s.md#t-slice) · [Slice analysis](s.md#t-sliceanalysis) · [Soporte](s.md#t-soporte) · [Model card](m.md#t-modelcard)

**Fuentes de la clase 060:**

- Mitchell, M., et al. (2018), *Model Cards for Model Reporting*, FAT* 2019.
- Gebru, T., et al. (2018), *Datasheets for Datasets*, CACM 2021.
- EU AI Act texto completo: <https://artificialintelligenceact.eu/>.
- NIST AI Risk Management Framework: <https://www.nist.gov/itl/ai-risk-management-framework>.
- HuggingFace Model Cards: <https://huggingface.co/docs/hub/model-cards>.

<a id="t-subquery"></a>

## Subquery

Una consulta escrita dentro de otra.

Es una consulta usada como parte de otra. Resuelve preguntas en dos pasos: primero obtener un valor, una lista o una tabla intermedia, y después usarlo. Puede ir en `WHERE` con `IN` o `EXISTS`, en `FROM` como tabla derivada o en `SELECT` si devuelve un único valor. Usala para pasos cortos y puntuales. Cuando hay varios niveles anidados o necesitás referirte al mismo resultado más de una vez, pasalo a una CTE para que se lea de arriba hacia abajo.

**Ejemplo:** `SELECT * FROM ordenes WHERE monto > (SELECT AVG(monto) FROM ordenes)`

**Cuidado:** Donde se espera un solo valor, devolver varias filas es un error en muchos motores, y SQLite toma la primera.

**Clases:** [Clase 044 — SQL avanzado: CTEs, window functions, subqueries correlacionadas](../../classes/parte-0-prerrequisitos/044-sql-avanzado-ctes-window-functions-subqueries-correlacionadas/README.md)

**Términos asociados:** [Subquery correlacionada](s.md#t-subquerycorrelacionada) · [CTE](c.md#t-cte) · [Correlacionada](c.md#t-correlacionada)

**Contenidos asociados:** CTEs: `WITH name AS (...)`; Múltiples CTEs encadenadas; Recursive CTEs; Window functions: `OVER (PARTITION BY ... ORDER BY ...)`; `ROW_NUMBER`, `RANK`, `DENSE_RANK`; `LAG`, `LEAD`: comparar con fila anterior/siguiente; Subqueries correlacionadas

**Fuentes de la clase 044:**

- Tanimura, *SQL for Data Scientists*, caps. 4-5.
- [PostgreSQL window functions tutorial](https://www.postgresql.org/docs/current/tutorial-window.html)
- [Modern SQL — CTEs](https://modern-sql.com/feature/with)

<a id="t-subquerycorrelacionada"></a>

## Subquery correlacionada

Subquery que **depende** de la outer query (referencia sus columnas). Conceptualmente se ejecuta una vez por cada fila de la outer (el motor puede optimizarlo). Suele ser más lenta que un JOIN equivalente.

Es útil cuando la condición para cada fila depende de datos de esa misma fila, por ejemplo órdenes mayores que el promedio de su propio cliente. La consulta interna referencia columnas de la externa, así que conceptualmente se evalúa una vez por cada fila; el motor puede optimizarlo. Se usa mucho con `EXISTS`. Cuando las tablas son grandes, compará con una versión basada en `JOIN` o en funciones de ventana, que suele expresar lo mismo con menos trabajo.

**Ejemplo:** `SELECT * FROM ordenes o WHERE monto > (SELECT AVG(monto) FROM ordenes i WHERE i.cliente_id = o.cliente_id)`

**Cuidado:** Usá alias distintos; una referencia ambigua puede cambiar el significado sin dar error.

**Clases:** [Clase 044 — SQL avanzado: CTEs, window functions, subqueries correlacionadas](../../classes/parte-0-prerrequisitos/044-sql-avanzado-ctes-window-functions-subqueries-correlacionadas/README.md)

**Términos asociados:** [Correlacionada](c.md#t-correlacionada) · [Subquery](s.md#t-subquery) · [Window function](w.md#t-windowfunction)

**Contenidos asociados:** CTEs: `WITH name AS (...)`; Múltiples CTEs encadenadas; Recursive CTEs; Window functions: `OVER (PARTITION BY ... ORDER BY ...)`; `ROW_NUMBER`, `RANK`, `DENSE_RANK`; `LAG`, `LEAD`: comparar con fila anterior/siguiente; Subqueries correlacionadas

**Fuentes de la clase 044:**

- Tanimura, *SQL for Data Scientists*, caps. 4-5.
- [PostgreSQL window functions tutorial](https://www.postgresql.org/docs/current/tutorial-window.html)
- [Modern SQL — CTEs](https://modern-sql.com/feature/with)

<a id="t-successivehalving"></a>

## Successive halving

Rondas que descartan a los peores y dan más presupuesto al resto.

Reparte mejor el presupuesto de búsqueda. Empieza probando muchas configuraciones con pocos recursos, como pocas épocas, descarta las peores y asigna más a las que quedan, repitiendo en rondas. Así no gasta entrenamiento completo en opciones claramente malas. Hyperband se apoya en esta idea. Usalo cuando el rendimiento temprano sea un indicio razonable del final y cada entrenamiento completo resulte caro.

**Cuidado:** Puede eliminar configuraciones que arrancan lento pero terminarían siendo las mejores.

**Clases:** [Clase 105 — Keras Tuner (+ Optuna, Ray Tune)](../../classes/parte-2-deep-learning/105-keras-tuner/README.md)

**Términos asociados:** [ASHA](a.md#t-asha) · [Scheduler](s.md#t-scheduler) · [Pruner](p.md#t-pruner) · [Espacio de búsqueda](e.md#t-espaciodebusqueda)

**Fuentes de la clase 105:**

- Géron, **cap. 10** — *Fine-Tuning Neural Network Hyperparameters*.
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
- Li et al. (2017), *Hyperband*, JMLR.
- Akiba et al. (2019), *Optuna: A Next-Generation Hyperparameter Optimization Framework*, KDD.
- Liaw et al. (2018), *Tune: A Research Platform for Distributed Model Selection and Training*.
- [Keras Tuner docs](https://keras.io/keras_tuner/), [Optuna docs](https://optuna.org/), [Ray Tune docs](https://docs.ray.io/en/releases-2.57.0/tune/index.html).

<a id="t-suite"></a>

## Suite

El conjunto de expectativas de un dataset.

Agrupa las expectativas que forman el contrato de un dataset. Se escribe una vez, se versiona con el código y se ejecuta sobre cada lote nuevo, devolviendo si pasa y qué reglas fallaron. Conviene empezar con pocas reglas críticas y crecer según los problemas observados; una suite generada automáticamente con cientos de reglas suele producir falsas alarmas. Probala rompiendo datos a propósito.

**Cuidado:** Reglas columna por columna no detectan que se hayan mezclado valores entre filas.

**Clases:** [Clase 206 — Testing de datos: Great Expectations, Deequ](../../classes/parte-4-mlops/206-testing-de-datos-great-expectations-deequ/README.md)

**Términos asociados:** [Expectativa](e.md#t-expectativa) · [Lote](l.md#t-lote) · [Severidad](s.md#t-severidad) · [Gate](g.md#t-gate)

**Contenidos asociados:** Por qué unit tests no alcanzan en data pipelines; Expectation Suite: schema + business rules; Profiling automático; Data Docs: docs ejecutables; Checkpoints e integración con pipelines; Deequ para Spark scale

**Fuentes de la clase 206:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 4** — *Training Data*.
- [Great Expectations docs](https://docs.greatexpectations.io/docs/) — 1.x es la versión actual (rompió compat con 0.x).
- [Pandera docs](https://pandera.readthedocs.io/) — schema validation for pandas/polars.
- [PyDeequ](https://github.com/awslabs/python-deequ) — Spark-scale data testing.
- Schelter et al. *Automating large-scale data quality verification* (VLDB 2018) — paper de Deequ.

<a id="t-sumadecuadradosdentro"></a>

## Suma de cuadrados dentro

Cuánto varían los datos alrededor de la media de su grupo.

Suma los desvíos al cuadrado de cada dato respecto de la media de su propio grupo. Representa la variación que el factor no explica, o sea el ruido. Dividida por sus grados de libertad estima la varianza residual, que es el denominador de F. Si es grande, cuesta más detectar diferencias entre medias; bloquear o medir covariables puede reducirla. Es el piso de comparación.

**Cuidado:** El ANOVA clásico supone varianzas parecidas entre grupos; si no, usá Welch.

**Clases:** [Clase 179 — ANOVA (one-way, two-way)](../../classes/parte-3-estadistica-inferencial/179-anova-one-way-two-way/README.md)

**Términos asociados:** [Suma de cuadrados entre](s.md#t-sumadecuadradosentre) · [`F`](f.md#t-f) · [Factor](f.md#t-factor) · [Covariable previa](c.md#t-covariableprevia)

**Fuentes de la clase 179:**

- ISLP, **cap. 13** — sección sobre ANOVA y multiple testing.
- Bruce & Bruce, **cap. 3** — sección *ANOVA*.
- Welch, B.L. (1951), *On the comparison of several mean values: an alternative approach*, Biometrika.
- [`scipy.stats.f_oneway`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f_oneway.html), [`pingouin.welch_anova`](https://pingouin-stats.org/generated/pingouin.welch_anova.html), [`pingouin.pairwise_tukey`](https://pingouin-stats.org/generated/pingouin.pairwise_tukey.html).
- [statsmodels — ANOVA](https://www.statsmodels.org/v0.14.6/anova.html) (para Type II/III SS y modelos mixtos).

<a id="t-sumadecuadradosentre"></a>

## Suma de cuadrados entre

Cuánto se separan las medias de los grupos.

Mide cuánto se separan las medias de los grupos respecto de la media general, ponderando cada una por el tamaño de su grupo. En un ANOVA representa la variación asociada al factor. Dividida por sus grados de libertad forma el cuadrado medio que va en el numerador de F. También interviene en eta cuadrado, como proporción de la variación total.

**Cuidado:** Un valor grande no significa nada por sí solo: depende de las unidades, de n y del ruido interno.

**Clases:** [Clase 179 — ANOVA (one-way, two-way)](../../classes/parte-3-estadistica-inferencial/179-anova-one-way-two-way/README.md)

**Términos asociados:** [Suma de cuadrados dentro](s.md#t-sumadecuadradosdentro) · [`F`](f.md#t-f) · [Factor](f.md#t-factor)

**Fuentes de la clase 179:**

- ISLP, **cap. 13** — sección sobre ANOVA y multiple testing.
- Bruce & Bruce, **cap. 3** — sección *ANOVA*.
- Welch, B.L. (1951), *On the comparison of several mean values: an alternative approach*, Biometrika.
- [`scipy.stats.f_oneway`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f_oneway.html), [`pingouin.welch_anova`](https://pingouin-stats.org/generated/pingouin.welch_anova.html), [`pingouin.pairwise_tukey`](https://pingouin-stats.org/generated/pingouin.pairwise_tukey.html).
- [statsmodels — ANOVA](https://www.statsmodels.org/v0.14.6/anova.html) (para Type II/III SS y modelos mixtos).

<a id="t-superficie"></a>

## Superficie

La altura `z` calculada en cada punto de la malla.

Es la representación de una cantidad que depende de dos variables como una forma en el espacio: cada posición del plano tiene una altura. Permite intuir mínimos, máximos, pendientes e interacciones, por ejemplo en una función de costo. Se calcula evaluando la función sobre una malla. Para lectura precisa, un gráfico de contorno suele ser más claro. Elegí ejes y unidades claros.

**Ejemplo:** La pérdida de un modelo según dos de sus parámetros.

**Cuidado:** El dibujo interpola entre puntos de la malla; con poca resolución puede ocultar detalles.

**Clases:** [Clase 040 — Matplotlib: 3D plotting](../../classes/parte-0-prerrequisitos/040-matplotlib-3d-plotting/README.md)

**Términos asociados:** [Malla (*mesh*)](m.md#t-mallamesh) · [`plot_surface(X, Y, Z)`](p.md#t-plotsurfacexyz) · [Contorno](c.md#t-contorno) · [Wireframe](w.md#t-wireframe)

**Contenidos asociados:** `projection='3d'`; Scatter 3D con codificación por color; `plot_surface` para z = f(x, y); `plot_wireframe` y `contour3D`; `view_init`: rotar interactivo; Cuándo NO usar 3D

**Fuentes de la clase 040:**

- VanderPlas, **cap. 4** § 4.12.
- [matplotlib mplot3d tutorial](https://matplotlib.org/3.10.8/users/explain/toolkits/mplot3d.html)

<a id="t-svdsingularvaluedecomposition"></a>

## SVD (Singular Value Decomposition)

Descomposición universal: `M = U·Σ·Vᵀ`. U y V son ortogonales; Σ diagonal con valores singulares decrecientes ≥ 0. Base de PCA, recomendadores (matrix factorization), compresión, pseudo-inversa.

Descompone cualquier matriz en direcciones de entrada, intensidades y direcciones de salida. Los valores singulares indican cuánto pesa cada componente, y conservando los mayores obtenés una aproximación más compacta. Se usa para reducir dimensiones, comprimir, recomendar y resolver problemas mal comportados. NumPy devuelve los valores singulares como vector y la tercera matriz ya traspuesta. Elegir cuántos componentes guardar es un equilibrio entre tamaño y fidelidad.

**Ejemplo:** Guardar solo los primeros componentes de una imagen en grises produce una versión aproximada que ocupa menos.

**Cuidado:** Para usarla como PCA hay que centrar los datos antes.

**Clases:** [Clase 020 — NumPy: álgebra lineal con numpy.linalg](../../classes/parte-0-prerrequisitos/020-numpy-algebra-lineal-con-numpy-linalg/README.md)

**Términos asociados:** [Eigen (eigenvalues/eigenvectors)](e.md#t-eigeneigenvalueseigenvectors) · [Número de condición (`cond`)](n.md#t-numerodecondicioncond) · [Componente principal](c.md#t-componenteprincipal)

**Contenidos asociados:** `@` operador (PEP 465): multiplicación matricial; Producto punto vs producto matricial; Resolver sistemas: `solve` vs `inv`; Norma, det, rank, trace; SVD — la factorización universal; Eigen

**Fuentes de la clase 020:**

- VanderPlas cap. 2 (overview NumPy).
- [`numpy.linalg` reference](https://numpy.org/doc/2.4/reference/routines.linalg.html)
- [PEP 465 — `@` operator](https://peps.python.org/pep-0465/)
- Trefethen & Bau, *Numerical Linear Algebra* (1997) — fondo matemático.
