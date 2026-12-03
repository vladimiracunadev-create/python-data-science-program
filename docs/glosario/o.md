# Glosario — O

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-objeto"></a>

## Objeto

Un valor guardado en memoria, con un tipo.

En Python todo lo que manipulás es un objeto: números, textos, listas, funciones y clases. Cada uno tiene una identidad, un tipo que define qué operaciones admite y un valor. Los nombres solo apuntan a ellos, y varios pueden apuntar al mismo. Entenderlo explica por qué a veces un cambio aparece en dos lugares y qué métodos ofrece cada cosa. Cuando dudes, `type()` y `dir()` ayudan a explorar.

**Ejemplo:** `"hola".upper()` llama a un método que el objeto cadena tiene por ser de tipo `str`.

**Cuidado:** Confundir `==`, que compara valores, con `is`, que pregunta si es el mismo objeto.

**Clases:** [Clase 006 — Python: tipos, estructuras, control de flujo](../../classes/parte-0-prerrequisitos/006-python-tipos-estructuras-control-de-flujo/README.md)

**Términos asociados:** [Variable](v.md#t-variable) · [Tipo](t.md#t-tipo) · [Instancia](i.md#t-instancia) · [Mutable](m.md#t-mutable)

**Contenidos asociados:** Mutables vs inmutables; list, tuple, set, dict — cuándo cada uno; Iteración: for, enumerate, zip; Unpacking y starred expressions; Truthiness y operadores `and`/`or`; Default mutables: el clásico

**Fuentes de la clase 006:**

- [Python Tutorial — Data Structures](https://docs.python.org/3.12/tutorial/datastructures.html)
- Ramalho, *Fluent Python* 2e — cap. 1 *The Python Data Model*.
- [Python Tutorial — Control flow](https://docs.python.org/3.12/tutorial/controlflow.html)

<a id="t-observacion"></a>

## Observación

Resultado que devuelve una herramienta y vuelve al modelo.

Es el resultado que devuelve una herramienta y que se le vuelve a entregar al modelo para que decida el paso siguiente; también los errores van como observación, porque son información para corregir. En aprendizaje por refuerzo, es lo que el entorno le muestra al agente después de cada acción. Cuidar su formato importa: una salida corta y clara ayuda a decidir mejor y gasta menos contexto.

**Ejemplo:** Si una búsqueda no encuentra nada, devolver ese mensaje permite que el modelo reformule.

**Cuidado:** El contenido que llega de herramientas puede incluir texto hostil; no lo trates como instrucción.

**Clases:** [Clase 154 — Agentes: tool use, ReAct, multi-agent](../../classes/parte-2-deep-learning/154-agentes-tool-use-react-multi-agent/README.md) · [Clase 161 — RL: aprendizaje por recompensa, Gymnasium (Farama)](../../classes/parte-2-deep-learning/161-rl-aprendizaje-por-recompensa-openai-gymnasium/README.md)

**Términos asociados:** [Agente](a.md#t-agente) · [ReAct](r.md#t-react) · [Tool](t.md#t-tool) · [Estado (`s`)](e.md#t-estados)

**Fuentes de la clase 154:**

- Yao et al. (2023), *ReAct: Synergizing Reasoning and Acting*, ICLR.
- Schick et al. (2023), *Toolformer*, NeurIPS.
- Anthropic (2024), *Building Effective Agents* — patterns guide.
- [LangGraph docs](https://langchain-ai.github.io/langgraph/), [CrewAI](https://www.crewai.com/), [AutoGen](https://microsoft.github.io/autogen/).

<a id="t-observadoo"></a>

## Observado (`O`)

Lo que contaste.

Es lo que efectivamente contaste en cada categoría o celda. En un test chi-cuadrado se compara con el conteo que esperarías si la hipótesis nula fuera cierta; las diferencias entre ambos son la materia prima del estadístico. Revisarlas celda por celda ayuda a entender dónde está la discrepancia, y no solo si existe una en el conjunto de la tabla.

**Cuidado:** Cada observación debe contarse una sola vez; mediciones repetidas de la misma unidad rompen la independencia.

**Clases:** [Clase 178 — Test chi-cuadrado de independencia y bondad de ajuste](../../classes/parte-3-estadistica-inferencial/178-test-chi-cuadrado-de-independencia-y-bondad-de-ajuste/README.md)

**Términos asociados:** [Esperado (`E`)](e.md#t-esperadoe) · [χ²](simbolos.md#t-χ²) · [Tabla de contingencia](t.md#t-tabladecontingencia)

**Contenidos asociados:** Tablas de contingencia; Estadístico χ² = Σ (O - E)² / E; Grados de libertad `(r-1)·(c-1)`; Supuesto de E ≥ 5 (Cochran); Fisher exact para 2×2 con n chico; Cramér's V; Bondad de ajuste vs independencia

**Fuentes de la clase 178:**

- ISLP, **cap. 4** — *Classification*, parte sobre datos categóricos.
- Bruce & Bruce, **cap. 3** — sección *Chi-Square Test*.
- Cochran, W.G. (1954), *Some Methods for Strengthening the Common χ² Tests*, Biometrics.
- [`scipy.stats.chi2_contingency`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi2_contingency.html) y [`fisher_exact`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisher_exact.html).
- [pingouin.chi2_independence](https://pingouin-stats.org/generated/pingouin.chi2_independence.html) — reporta Cramér's V automáticamente.

<a id="t-oclusion"></a>

## Oclusión

Limitación fundamental del 3D: objetos al frente tapan los del fondo, sin forma confiable de elegir qué ver. La razón principal por la que 3D es problemático.

Ocurre cuando partes cercanas de una escena tridimensional tapan a las más lejanas. En una imagen estática el lector no puede rodear el objeto, así que pierde información sin saberlo. Se atenúa cambiando el ángulo, usando transparencia o malla, o reemplazando la vista por contornos, mapas de calor o varios cortes en dos dimensiones. Es un motivo para desconfiar del 3D en reportes.

**Ejemplo:** Un pico delantero esconde un valle ubicado detrás.

**Cuidado:** Rotar interactivamente ayuda al explorar, pero no resuelve el problema en un informe impreso.

**Clases:** [Clase 040 — Matplotlib: 3D plotting](../../classes/parte-0-prerrequisitos/040-matplotlib-3d-plotting/README.md)

**Términos asociados:** [`projection='3d'`](p.md#t-projection3d) · [`view_init(elev, azim)`](v.md#t-viewinitelevazim) · [Contorno](c.md#t-contorno)

**Contenidos asociados:** `projection='3d'`; Scatter 3D con codificación por color; `plot_surface` para z = f(x, y); `plot_wireframe` y `contour3D`; `view_init`: rotar interactivo; Cuándo NO usar 3D

**Fuentes de la clase 040:**

- VanderPlas, **cap. 4** § 4.12.
- [matplotlib mplot3d tutorial](https://matplotlib.org/3.10.8/users/explain/toolkits/mplot3d.html)

<a id="t-odds"></a>

## Odds

Probabilidad de que sí dividida por la de que no.

Expresan una probabilidad como la razón entre que algo ocurra y que no ocurra. Se calculan como p dividido uno menos p, y su logaritmo, el logit, puede tomar cualquier valor real, lo que permite modelarlo linealmente. En regresión logística, la exponencial de un coeficiente indica por cuánto se multiplican los odds al subir la variable una unidad. No es multiplicar la probabilidad por ese mismo factor.

**Cuidado:** Odds y probabilidad se parecen solo cuando el evento es muy raro.

**Clases:** [Clase 075 — Regresión logística binaria y softmax](../../classes/parte-1-machine-learning-clasico/075-regresion-logistica-binaria-y-softmax/README.md)

**Términos asociados:** [Sigmoide σ(z)](s.md#t-sigmoidez) · [Score (`z`)](s.md#t-scorez) · [Coeficiente](c.md#t-coeficiente) · [Log-odds](l.md#t-logodds)

**Contenidos asociados:** Sigmoide y log-odds; Log-loss (cross-entropy binaria); Regularización (`C`, `penalty`); Softmax para multiclase; Softmax vs one-vs-rest; Predict_proba y calibración

**Fuentes de la clase 075:**

- Géron, **cap. 4** § *Logistic Regression* y § *Softmax Regression*.
- [sklearn — Probability calibration](https://scikit-learn.org/1.8/modules/calibration.html)
- [sklearn — `LogisticRegression`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LogisticRegression.html)
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML — paper canónico sobre Platt vs isotonic en RF, SVM, boosting, NB.
- Guo et al. (2017), *On Calibration of Modern Neural Networks* — temperature scaling.

<a id="t-offlinestore"></a>

## Offline store

El historial completo, para entrenar.

Guarda la historia completa de las features, cada valor con su fecha, para construir datos de entrenamiento y hacer procesos por lotes. A partir de él se puede reconstruir qué se sabía de cada entidad en cualquier momento pasado, mediante un join en el tiempo. Suele estar en archivos o en un warehouse, pensado para volumen y no para responder en milisegundos. Un proceso de materialización copia desde ahí lo más reciente al online store.

**Cuidado:** Particionalo por la fecha: una consulta que recorre toda la historia puede ser lenta y cara.

**Clases:** [Clase 196 — Feature stores (Feast)](../../classes/parte-4-mlops/196-feature-stores-feast/README.md)

**Términos asociados:** [Online store](o.md#t-onlinestore) · [Point-in-time](p.md#t-pointintime) · [Entidad](e.md#t-entidad) · [Materializar](m.md#t-materializar) · [Particionado](p.md#t-particionado)

**Contenidos asociados:** Training/serving skew — el bug más caro de MLOps; Offline vs online store; `Entity` + `FeatureView` + `FileSource`; Point-in-time joins; `materialize` / `materialize-incremental`; Feast vs construir uno propio

**Fuentes de la clase 196:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 6** — sección *Feature Engineering* y *Feature Store*.
- [Feast docs](https://docs.feast.dev/) — empezar por *Quickstart*.
- [*Point-in-time joins explained* (Feast blog)](https://feast.dev/blog/feature-stores-and-point-in-time-correctness/) — el por qué con ejemplos.
- [Tecton vs Feast (2024 comparison)](https://www.tecton.ai/blog/feast-vs-tecton/) — vendor-biased, leer con criterio.
- *MLOps at Reasonable Scale* (Tagliabue, 2022) — cuándo NO usar feature store.

<a id="t-offset"></a>

## Offset

La posición de un mensaje dentro de una partición.

Es el número que indica la posición de un mensaje dentro de una partición. Cada grupo de consumidores guarda hasta dónde llegó, de modo que puede retomar tras una caída o retroceder mientras los datos sigan retenidos. Cuándo confirmarlo importa: antes de procesar puede perder mensajes y después puede repetirlos. Lo habitual es confirmar después y hacer idempotente el efecto.

**Ejemplo:** La diferencia entre el último offset publicado y el consumido es el lag.

**Cuidado:** Un offset no identifica un mensaje entre particiones distintas.

**Clases:** [Clase 213 — Streaming intro: Kafka, Kinesis](../../classes/parte-5-ingenieria-de-datos/213-streaming-intro-kafka-kinesis/README.md)

**Términos asociados:** [Topic y partición](t.md#t-topicyparticion) · [Evento](e.md#t-evento) · [Idempotente](i.md#t-idempotente)

**Contenidos asociados:** Batch vs streaming — el espectro real; Kafka model: topic, partition, offset; Producer: keys, acks, idempotence; Consumer groups + rebalancing; Delivery semantics: at-most/at-least/exactly-once; Kinesis comparison

**Fuentes de la clase 213:**

- Narkhede, Shapira, Palino *Kafka: The Definitive Guide* (O'Reilly, 2ª ed., 2021).
- [Kafka docs](https://kafka.apache.org/documentation/) — *Quickstart*, *Producer/Consumer configs*.
- [Confluent Cloud free tier](https://www.confluent.io/confluent-cloud/tryfree/).
- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 7**.
- [Awesome Kafka](https://github.com/monksy/awesome-kafka).

<a id="t-olap"></a>

## OLAP

Base para resumir muchas filas: ventas por mes y región.

Se refiere al procesamiento analítico: pocas consultas, pero que recorren muchísimas filas y resumen pocas columnas para responder preguntas de negocio. Warehouses como BigQuery o Snowflake y motores como DuckDB están diseñados para eso, con almacenamiento columnar y particiones. Usalo para reportes, tableros y exploración histórica. No es la herramienta para atender las transacciones de una aplicación. Prioriza leer mucho sobre escribir seguido.

**Ejemplo:** Ventas por mes y región durante varios años.

**Clases:** [Clase 212 — Data warehouses: BigQuery, Snowflake, DuckDB](../../classes/parte-5-ingenieria-de-datos/212-data-warehouses-bigquery-snowflake-duckdb/README.md)

**Términos asociados:** [OLTP](o.md#t-oltp) · [Almacenamiento columnar](a.md#t-almacenamientocolumnar) · [Particionado](p.md#t-particionado) · [Dimensión](d.md#t-dimension) · [Hecho (*fact*)](h.md#t-hechofact)

**Contenidos asociados:** Compute/storage separation; Particionado vs clustering; BigQuery: SQL standard + UDF + ML; Snowflake: virtual warehouses, time travel, data sharing; DuckDB: el DW que entra en `pip install`; Costo: cómo NO gastar miles

**Fuentes de la clase 212:**

- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 6** (storage) y **9** (queries).
- [BigQuery docs](https://cloud.google.com/bigquery/docs) — empezar por *Quickstarts*.
- [Snowflake docs](https://docs.snowflake.com/) — *Quickstarts* + *Cost optimization*.
- [DuckDB docs](https://duckdb.org/docs/) + [MotherDuck](https://motherduck.com/) (DuckDB managed).
- *Designing Data-Intensive Applications* (Kleppmann, 2017) — fundamentos OLAP.

<a id="t-oltp"></a>

## OLTP

Base para muchas operaciones chicas: crear un pedido, cambiar un correo.

Describe sistemas pensados para el trabajo diario de una aplicación: muchas lecturas y escrituras pequeñas, concurrentes y consistentes, que tocan pocas filas. Suelen estar normalizados e indexados por clave. Usá una base así para registrar pedidos, pagos o cambios de usuarios. Las consultas analíticas que recorren años de historia compiten con los clientes, por eso se copian los datos a un sistema analítico.

**Ejemplo:** Crear un pedido o actualizar un correo.

**Clases:** [Clase 212 — Data warehouses: BigQuery, Snowflake, DuckDB](../../classes/parte-5-ingenieria-de-datos/212-data-warehouses-bigquery-snowflake-duckdb/README.md)

**Términos asociados:** [OLAP](o.md#t-olap) · [Transacción](t.md#t-transaccion) · [Formato por filas](f.md#t-formatoporfilas)

**Contenidos asociados:** Compute/storage separation; Particionado vs clustering; BigQuery: SQL standard + UDF + ML; Snowflake: virtual warehouses, time travel, data sharing; DuckDB: el DW que entra en `pip install`; Costo: cómo NO gastar miles

**Fuentes de la clase 212:**

- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 6** (storage) y **9** (queries).
- [BigQuery docs](https://cloud.google.com/bigquery/docs) — empezar por *Quickstarts*.
- [Snowflake docs](https://docs.snowflake.com/) — *Quickstarts* + *Cost optimization*.
- [DuckDB docs](https://duckdb.org/docs/) + [MotherDuck](https://motherduck.com/) (DuckDB managed).
- *Designing Data-Intensive Applications* (Kleppmann, 2017) — fundamentos OLAP.

<a id="t-onboarding"></a>

## Onboarding

Preguntar preferencias al empezar.

Es el paso inicial en que se le preguntan al usuario nuevo sus gustos para poder personalizar antes de que haya historial, por ejemplo eligiendo temas o ítems. Reduce el problema de arranque en frío. Conviene pedir pocas respuestas útiles, porque un cuestionario largo hace que la gente abandone, y complementar con lo que se observe en las primeras interacciones.

**Ejemplo:** Elegir unos pocos géneros al registrarse.

**Cuidado:** Las respuestas reales son parciales y ruidosas: una simulación con gustos perfectos es optimista.

**Clases:** [Clase 221 — Cold-start problem](../../classes/parte-6-sistemas-de-recomendacion/221-cold-start-problem/README.md)

**Términos asociados:** [Cold start](c.md#t-coldstart) · [Perfil de usuario](p.md#t-perfildeusuario) · [Fold-in](f.md#t-foldin) · [Bandit](b.md#t-bandit)

**Contenidos asociados:** 3 tipos de cold-start; Popularity fallback; Bayesian shrinkage para popularity; Onboarding: preguntar al user; Content-based para item cold-start; Bandits para explorar

**Fuentes de la clase 221:**

- Schein, A. et al. *Methods and Metrics for Cold-Start Recommendations* (SIGIR 2002).
- Aggarwal *Recommender Systems: The Textbook* (Springer, 2016), **cap. 13** — *Advanced Topics* (incluye cold-start).
- Sutton & Barto, *Reinforcement Learning: An Introduction* (2nd ed., 2018), **cap. 2** — Multi-armed bandits.
- [Vowpal Wabbit contextual bandits](https://vowpalwabbit.org/docs/vowpal_wabbit/python/9.11.2/tutorials/python_Contextual_bandits_and_Vowpal_Wabbit.html).
- *Two Decades of Recommender Systems at Amazon* (Smith & Linden, IEEE, 2017) — perspectiva histórica.

<a id="t-oneclasssvm"></a>

## One-Class SVM

Aprende una frontera (típicamente con kernel RBF) que envuelve la región "normal" del espacio. Sensible a escala (estandarizar siempre) y al hiperparámetro `nu` (cota superior de la fracción de outliers). Lento en N grande; preferir `SGDOneClassSVM` para datasets grandes.

One-Class SVM aprende una frontera que envuelve la región donde se concentran los datos normales, y marca lo que cae afuera. Con kernel RBF puede adoptar formas curvas. El parámetro nu acota la fracción de errores de entrenamiento y gamma controla cuán detallada es la frontera. Resulta apropiado para detección de novedades con datos limpios y no demasiado grandes. Estandarizá siempre antes de ajustar.

**Cuidado:** Es sensible a nu y gamma, escala mal con muchas filas y sin etiquetas cuesta validar la elección.

**Clases:** [Clase 099 — Detección de anomalías: Isolation Forest, LOF, One-Class SVM](../../classes/parte-1-machine-learning-clasico/099-deteccion-de-anomalias-isolation-forest-lof-one-class-svm/README.md)

**Términos asociados:** [Novelty detection](n.md#t-noveltydetection) · [Kernel RBF (Gaussian)](k.md#t-kernelrbfgaussian) · [`gamma` (γ)](g.md#t-gamma) · [Anomaly / outlier detection](a.md#t-anomalyoutlierdetection)

**Contenidos asociados:** Outlier vs novelty detection; Isolation Forest; Local Outlier Factor (LOF); One-Class SVM; Elliptic Envelope; `score_samples` y umbrales; Evaluación sin labels

**Fuentes de la clase 099:**

- Géron, **cap. 9** § *Anomaly Detection*.
- [sklearn — Novelty and Outlier Detection](https://scikit-learn.org/1.8/modules/outlier_detection.html)
- [sklearn — IsolationForest](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.IsolationForest.html)
- [sklearn — LocalOutlierFactor](https://scikit-learn.org/1.8/modules/generated/sklearn.neighbors.LocalOutlierFactor.html)
- Liu, Ting & Zhou (2008), *Isolation Forest*, ICDM.

<a id="t-onehot"></a>

## One-hot

Convertir una categoría en columnas de 0 y 1.

Es la manera de representar una categoría sin inventarle un orden: se crea una columna por valor posible y cada fila marca con uno la que corresponde y con cero las demás. Los modelos numéricos pueden usarlo así. Funciona bien con pocas categorías. Cuando hay muchísimas, la tabla se ensancha y algunas columnas casi no tienen datos. En proyectos con scikit-learn, preferí `OneHotEncoder` para mantener columnas consistentes.

**Ejemplo:** La columna color con rojo y azul pasa a dos columnas indicadoras.

**Cuidado:** Asignar números correlativos a categorías sin orden sugiere una jerarquía falsa a algunos modelos.

**Clases:** [Clase 054 — Proyecto end-to-end: visión, datos, exploración, preparación](../../classes/parte-1-machine-learning-clasico/054-proyecto-end-to-end-vision-datos-exploracion-preparacion/README.md)

**Términos asociados:** [`OneHotEncoder`](o.md#t-onehotencoder) · [Target encoding](t.md#t-targetencoding) · [Feature (`X`)](f.md#t-featurex)

**Contenidos asociados:** Framing del problema; EDA: describe, hist, corr, geo plot; Stratified split por income bucket; Limpieza: NaN, outliers, tipos; Encoding categórico (`OneHotEncoder`, `OrdinalEncoder`); Scaling (`StandardScaler`, `MinMaxScaler`); Pipelines + `ColumnTransformer`

**Fuentes de la clase 054:**

- Géron, **cap. 2** — *End-to-End Machine Learning Project* (California Housing).
- [sklearn — `Pipeline` y `ColumnTransformer`](https://scikit-learn.org/1.8/modules/compose.html)
- [sklearn — `impute` (`SimpleImputer`, `KNNImputer`, `IterativeImputer`)](https://scikit-learn.org/1.8/modules/impute.html)
- [sklearn — `TargetEncoder`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.TargetEncoder.html)
- [`category_encoders` docs](https://contrib.scikit-learn.org/category_encoders/)
- Rubin, D. B. (1976). *Inference and missing data*. Biometrika.

<a id="t-onevsoneovo"></a>

## One-vs-One (OvO)

Entrena **K·(K-1)/2 clasificadores binarios**, uno por cada par de clases. Cada uno ve solo las muestras de sus dos clases (subsets chicos). Conviene cuando el clasificador base escala mal con N (ej.: SVM kernelizado, O(N²)); sklearn lo usa por default para `SVC`.

Divide un problema de varias clases en duelos de a dos. Para cada par entrena un clasificador usando solo las muestras de ambas clases y, al predecir, combina los votos o puntajes. La cantidad de modelos crece con el cuadrado del número de clases, pero cada uno es más chico. Conviene cuando el algoritmo base se vuelve muy costoso al aumentar las muestras, como un SVM con kernel.

**Clases:** [Clase 067 — Clasificación multiclase, multilabel, multioutput](../../classes/parte-1-machine-learning-clasico/067-clasificacion-multiclase-multilabel-multioutput/README.md)

**Términos asociados:** [One-vs-Rest (OvR / OvA)](o.md#t-onevsrestovrova) · [OvO](o.md#t-ovo) · [Clasificación multiclase](c.md#t-clasificacionmulticlase) · [Complejidad O(n²)–O(n³)](c.md#t-complejidadonon)

**Contenidos asociados:** Multiclase: definición y clasificadores nativos; `OneVsRestClassifier` (OvR); `OneVsOneClassifier` (OvO); Multilabel: `y` es matriz binaria K-dim; Métricas multilabel: hamming loss, macro/micro F1; Multioutput: `MultiOutputClassifier` / `MultiOutputRegressor`

**Fuentes de la clase 067:**

- Géron, **cap. 3** § *Multiclass / Multilabel / Multioutput Classification*.
- [sklearn — Multiclass and multioutput algorithms](https://scikit-learn.org/1.8/modules/multiclass.html)
- [sklearn — `MultiOutputClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.multioutput.MultiOutputClassifier.html)
- [sklearn — Métricas de clasificación (`hamming_loss`, `f1_score`)](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)

<a id="t-onevsrestovrova"></a>

## One-vs-Rest (OvR / OvA)

Estrategia que entrena **K clasificadores binarios**, cada uno "esta clase vs todas las demás". Predice la clase del clasificador con mayor score. Default para la mayoría — lineal en K; conviene cuando el clasificador base escala bien con N, porque cada uno entrena con todas las muestras.

Permite resolver varias clases con un algoritmo que solo sabe separar dos. Entrena un clasificador por clase, donde esa clase es la positiva y todas las demás son negativas, y gana el puntaje más alto. Requiere tantos modelos como clases, cada uno con todos los datos. Es una opción razonable cuando entrenar escala bien con la cantidad de muestras. Cada problema binario puede quedar desbalanceado y los puntajes no siempre son comparables.

**Clases:** [Clase 067 — Clasificación multiclase, multilabel, multioutput](../../classes/parte-1-machine-learning-clasico/067-clasificacion-multiclase-multilabel-multioutput/README.md)

**Términos asociados:** [One-vs-One (OvO)](o.md#t-onevsoneovo) · [OvR](o.md#t-ovr) · [Clasificación multiclase](c.md#t-clasificacionmulticlase)

**Contenidos asociados:** Multiclase: definición y clasificadores nativos; `OneVsRestClassifier` (OvR); `OneVsOneClassifier` (OvO); Multilabel: `y` es matriz binaria K-dim; Métricas multilabel: hamming loss, macro/micro F1; Multioutput: `MultiOutputClassifier` / `MultiOutputRegressor`

**Fuentes de la clase 067:**

- Géron, **cap. 3** § *Multiclass / Multilabel / Multioutput Classification*.
- [sklearn — Multiclass and multioutput algorithms](https://scikit-learn.org/1.8/modules/multiclass.html)
- [sklearn — `MultiOutputClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.multioutput.MultiOutputClassifier.html)
- [sklearn — Métricas de clasificación (`hamming_loss`, `f1_score`)](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)

<a id="t-onehotencoder"></a>

## `OneHotEncoder`

Convierte cada valor único de una categórica en una columna binaria. Default sklearn: sparse matrix. Parámetros clave: `handle_unknown='ignore'` (para categorías nuevas en test), `drop='first'` (para evitar multicolinealidad en modelos lineales).

Es el transformador de scikit-learn que convierte categorías en columnas indicadoras. Aprende las categorías con `fit` y usa las mismas columnas después, lo que evita desajustes entre entrenamiento y producción. Por defecto devuelve una matriz dispersa. Conviene `handle_unknown="ignore"` para que una categoría nueva no rompa la predicción. Usalo con categorías sin orden y cardinalidad moderada; con muchísimos valores, considerá target encoding u otras opciones.

**Ejemplo:** `OneHotEncoder(handle_unknown="ignore")`

**Cuidado:** Con `drop="first"` junto a categorías desconocidas, una nueva puede quedar codificada igual que la categoría eliminada.

**Clases:** [Clase 054 — Proyecto end-to-end: visión, datos, exploración, preparación](../../classes/parte-1-machine-learning-clasico/054-proyecto-end-to-end-vision-datos-exploracion-preparacion/README.md)

**Términos asociados:** [One-hot](o.md#t-onehot) · [`ColumnTransformer`](c.md#t-columntransformer) · [Target encoding](t.md#t-targetencoding)

**Contenidos asociados:** Framing del problema; EDA: describe, hist, corr, geo plot; Stratified split por income bucket; Limpieza: NaN, outliers, tipos; Encoding categórico (`OneHotEncoder`, `OrdinalEncoder`); Scaling (`StandardScaler`, `MinMaxScaler`); Pipelines + `ColumnTransformer`

**Fuentes de la clase 054:**

- Géron, **cap. 2** — *End-to-End Machine Learning Project* (California Housing).
- [sklearn — `Pipeline` y `ColumnTransformer`](https://scikit-learn.org/1.8/modules/compose.html)
- [sklearn — `impute` (`SimpleImputer`, `KNNImputer`, `IterativeImputer`)](https://scikit-learn.org/1.8/modules/impute.html)
- [sklearn — `TargetEncoder`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.TargetEncoder.html)
- [`category_encoders` docs](https://contrib.scikit-learn.org/category_encoders/)
- Rubin, D. B. (1976). *Inference and missing data*. Biometrika.

<a id="t-onlinelearningincremental"></a>

## Online learning (incremental)

El modelo se actualiza con mini-batches o instancias una a la vez (`partial_fit` en sklearn). Ideal para *streaming* (precios, clicks) o datasets que no caben en RAM (*out-of-core*). El parámetro clave es el **learning rate**: alto = se adapta rápido pero olvida; bajo = estable pero lento.

Permite actualizar un modelo con lotes pequeños a medida que llegan, sin reentrenar desde cero. Sirve para flujos continuos y para datos que no caben en memoria. En scikit-learn algunos estimadores ofrecen `partial_fit`. La tasa de aprendizaje regula cuánto pesan los datos nuevos: alta adapta rápido pero olvida, baja es estable pero lenta. No todo uso incremental busca adaptarse; a veces solo es una forma de procesar un archivo enorme.

**Ejemplo:** `modelo.partial_fit(X_lote, y_lote)` en un bucle.

**Cuidado:** Un lote con errores de carga puede degradar el modelo; monitorealo y guardá versiones para volver atrás.

**Clases:** [Clase 050 — Panorama del ML: tipos, batch vs online, instance vs model-based](../../classes/parte-1-machine-learning-clasico/050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md)

**Términos asociados:** [Batch learning (offline)](b.md#t-batchlearningoffline) · [Drift](d.md#t-drift) · [Aprendizaje supervisado](a.md#t-aprendizajesupervisado)

**Contenidos asociados:** Qué es ML (Samuel 1959, Mitchell 1997); Aprendizaje supervisado; Aprendizaje no supervisado; Semi-supervisado y auto-supervisado; Aprendizaje por refuerzo; Batch vs online learning; Instance-based vs model-based

**Fuentes de la clase 050:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed., O'Reilly, 2022), **cap. 1** — *The Machine Learning Landscape*.
- [scikit-learn User Guide — Supervised learning](https://scikit-learn.org/1.8/supervised_learning.html)
- [scikit-learn User Guide — Unsupervised learning](https://scikit-learn.org/1.8/unsupervised_learning.html)
- [scikit-learn — Scaling strategies (out-of-core)](https://scikit-learn.org/1.8/computing/scaling_strategies.html) — base teórica de `partial_fit`.
- Mitchell, T. *Machine Learning* (McGraw-Hill, 1997) — definición clásica de aprendizaje (T, P, E).
- [Distill — *A visual exploration of Gaussian Processes*](https://distill.pub/2019/visual-exploration-gaussian-processes/) — bonus para entender model-based no paramétrico.

<a id="t-onlinestore"></a>

## Online store

El último valor por entidad, para responder rápido.

Permite que un servicio obtenga las features en el momento de predecir sin recorrer el historial. Es un almacén de clave y valor con lo último de cada entidad, que se llena mediante materializaciones programadas desde el offline store. Usalo cuando el modelo responde en línea y comparte las definiciones con el entrenamiento. Como es una copia, puede quedar atrasada, y el TTL ayuda a que un valor viejo no se use sin que se note.

**Cuidado:** Si la materialización se atrasa hay diferencias entre entrenamiento y servicio aunque la feature esté definida una sola vez.

**Clases:** [Clase 196 — Feature stores (Feast)](../../classes/parte-4-mlops/196-feature-stores-feast/README.md)

**Términos asociados:** [Offline store](o.md#t-offlinestore) · [TTL](t.md#t-ttl) · [Entidad](e.md#t-entidad) · [Train-serve skew](t.md#t-trainserveskew) · [Materializar](m.md#t-materializar)

**Contenidos asociados:** Training/serving skew — el bug más caro de MLOps; Offline vs online store; `Entity` + `FeatureView` + `FileSource`; Point-in-time joins; `materialize` / `materialize-incremental`; Feast vs construir uno propio

**Fuentes de la clase 196:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 6** — sección *Feature Engineering* y *Feature Store*.
- [Feast docs](https://docs.feast.dev/) — empezar por *Quickstart*.
- [*Point-in-time joins explained* (Feast blog)](https://feast.dev/blog/feature-stores-and-point-in-time-correctness/) — el por qué con ejemplos.
- [Tecton vs Feast (2024 comparison)](https://www.tecton.ai/blog/feast-vs-tecton/) — vendor-biased, leer con criterio.
- *MLOps at Reasonable Scale* (Tagliabue, 2022) — cuándo NO usar feature store.

<a id="t-onnx"></a>

## ONNX

Formato abierto que describe un modelo como un grafo de operaciones con pesos.

Sigla de Open Neural Network Exchange: un formato abierto que describe un modelo como un grafo de operaciones con sus pesos. Permite entrenar en un framework y ejecutar en otro entorno sin arrastrar el código de entrenamiento. Se exporta el modelo y se carga con un runtime compatible. Usalo para ganar portabilidad o para acelerar la inferencia en distintos hardwares.

**Cuidado:** La exportación puede fallar con operaciones propias o cambiar resultados: compará salidas con las del modelo original.

**Clases:** [Clase 167 — ONNX y ONNX Runtime: portabilidad e inference optimizada](../../classes/parte-2-deep-learning/167-onnx-onnx-runtime-portabilidad/README.md)

**Términos asociados:** [Opset](o.md#t-opset) · [ONNX Runtime](o.md#t-onnxruntime) · [Execution provider](e.md#t-executionprovider) · [Cuantización](c.md#t-cuantizacion)

**Fuentes de la clase 167:**

- [ONNX](https://onnx.ai/).
- [ONNX Runtime](https://onnxruntime.ai/).
- [ONNX Runtime Mobile](https://onnxruntime.ai/docs/tutorials/mobile/).
- [ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai).

<a id="t-onnxruntime"></a>

## ONNX Runtime

Programa que carga ese archivo y lo ejecuta.

Es el motor que carga un archivo ONNX y lo ejecuta. Optimiza el grafo, por ejemplo fusionando operaciones, y delega el cálculo a distintos proveedores según el hardware. Tiene interfaces para varios lenguajes, así que podés servir un modelo sin el framework de entrenamiento. Usalo para inferencia en CPU, GPU o dispositivos, y medí la mejora frente a tu implementación original.

**Cuidado:** Verificá qué provider quedó activo: puede estar usando CPU aunque esperes GPU.

**Clases:** [Clase 167 — ONNX y ONNX Runtime: portabilidad e inference optimizada](../../classes/parte-2-deep-learning/167-onnx-onnx-runtime-portabilidad/README.md)

**Términos asociados:** [ONNX](o.md#t-onnx) · [Execution provider](e.md#t-executionprovider) · [Opset](o.md#t-opset) · [Cuantización](c.md#t-cuantizacion)

**Fuentes de la clase 167:**

- [ONNX](https://onnx.ai/).
- [ONNX Runtime](https://onnxruntime.ai/).
- [ONNX Runtime Mobile](https://onnxruntime.ai/docs/tutorials/mobile/).
- [ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai).

<a id="t-oob"></a>

## OOB

Evaluar cada fila con los árboles que no la usaron.

OOB es la evaluación de un bosque usando, para cada fila, únicamente los árboles que no la tuvieron en su muestra de entrenamiento. Resuelve cómo medir generalización sin apartar datos: como el bootstrap deja filas afuera de cada árbol, casi todas quedan sin ver por una parte del bosque. En scikit-learn se activa con oob_score. Usalo para comparar configuraciones o decidir cuántos árboles alcanzan, y conservá un test para el resultado final.

**Cuidado:** Con muy pocos árboles, algunas filas casi no reciben votos OOB y la estimación es ruidosa.

**Clases:** [Clase 085 — Random Forests y Extra Trees](../../classes/parte-1-machine-learning-clasico/085-random-forests-y-extra-trees/README.md)

**Términos asociados:** [OOB (*out-of-bag*)](o.md#t-ooboutofbag) · [Out-of-bag (OOB) score](o.md#t-outofbagoobscore) · [Random Forest](r.md#t-randomforest) · [`n_estimators`](n.md#t-nestimators)

**Fuentes de la clase 085:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3ra ed.), **cap. 7 — Ensemble Learning and Random Forests**, sección "Random Forests".
- Breiman, L. (2001). *Random Forests*. Machine Learning, 45(1), 5–32.
- Geurts, P., Ernst, D., & Wehenkel, L. (2006). *Extremely Randomized Trees*. Machine Learning, 63(1), 3–42.
- Documentación scikit-learn: [`RandomForestClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.RandomForestClassifier.html) y [`ExtraTreesClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.ExtraTreesClassifier.html).

<a id="t-ooboutofbag"></a>

## OOB (*out-of-bag*)

Filas que un modelo no recibió al entrenar.

Se llama out-of-bag a las filas que, por azar del muestreo con reemplazo, un modelo del ensamble no recibió al entrenar. Para ese modelo funcionan como datos nuevos. Juntando para cada fila las predicciones de los modelos que no la usaron, se obtiene una estimación del error sin separar validación. Es práctico para evaluar bagging y bosques mientras los entrenás, sobre todo si no querés sacrificar datos.

**Cuidado:** Solo existe cuando el muestreo deja filas afuera; no la confundas con las predicciones out-of-fold de la validación cruzada.

**Clases:** [Clase 084 — Bagging y pasting](../../classes/parte-1-machine-learning-clasico/084-bagging-y-pasting/README.md)

**Términos asociados:** [Out-of-bag (OOB) score](o.md#t-outofbagoobscore) · [OOB](o.md#t-oob) · [Bagging](b.md#t-bagging) · [Out-of-fold (OOF)](o.md#t-outoffoldoof)

**Contenidos asociados:** Bagging (bootstrap aggregating); Pasting; `BaggingClassifier` API; OOB evaluation; Random patches; Random subspaces; Paralelización con `n_jobs=-1`

**Fuentes de la clase 084:**

- Géron, *Hands-On ML*, **cap. 7** § "Bagging and Pasting", "Out-of-Bag Evaluation", "Random Patches and Random Subspaces".
- [sklearn `BaggingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.BaggingClassifier.html)
- [sklearn user guide — Bagging](https://scikit-learn.org/1.8/modules/ensemble.html#bagging)
- Breiman, L. (1996). *Bagging predictors*. Machine Learning, 24(2).

<a id="t-oov"></a>

## OOV

Valor que no está en el vocabulario.

Significa fuera del vocabulario: un valor que aparece al usar el modelo y no estaba en la lista conocida. Sin un plan, el sistema fallaría o lo confundiría con otro. Las capas de búsqueda de Keras reservan uno o más índices para estos casos. Podés ampliar el vocabulario, usar varios casilleros OOV o tokenizar en unidades más pequeñas que la palabra. Monitorear su frecuencia ayuda a detectar cambios en los datos.

**Ejemplo:** Una ciudad nueva que no apareció en entrenamiento cae en el índice reservado para desconocidos.

**Clases:** [Clase 126 — Keras preprocessing layers](../../classes/parte-2-deep-learning/126-keras-preprocessing-layers/README.md)

**Términos asociados:** [Vocabulario](v.md#t-vocabulario) · [Colisión](c.md#t-colision) · [Data drift](d.md#t-datadrift) · [Tokenizer](t.md#t-tokenizer)

**Fuentes de la clase 126:**

- Géron, **cap. 13** — *Preprocessing Data with Keras Preprocessing Layers*.
- [Keras — Preprocessing layers](https://keras.io/api/layers/preprocessing_layers/).
- [Keras — Working with preprocessing layers](https://keras.io/guides/preprocessing_layers/).

<a id="t-operacionvectorizada"></a>

## Operación vectorizada

Se aplica a toda la columna de una vez, sin escribir un bucle.

Consiste en expresar un cálculo sobre una columna completa y dejar que la librería recorra los elementos en código compilado. Evita bucles de Python, que suelen ser más lentos y más largos de leer. Aritmética, comparaciones, funciones de NumPy y muchos métodos de pandas funcionan así. Usalo como primera opción; recurrí a apply o a un bucle solo cuando la lógica no se pueda expresar sobre columnas.

**Ejemplo:** Calcular el total multiplicando la columna de precio por la de cantidad en una sola línea.

**Cuidado:** No todo lo que se escribe sin bucle es rápido: apply oculta uno por dentro.

**Clases:** [Clase 024 — Pandas: operaciones y alineación](../../classes/parte-0-prerrequisitos/024-pandas-operaciones-y-alineacion/README.md)

**Términos asociados:** [Vectorizado](v.md#t-vectorizado) · [Vectorización](v.md#t-vectorizacion) · [`apply`](a.md#t-apply) · [Ufunc-aware](u.md#t-ufuncaware)

**Contenidos asociados:** Alineación automática por index; `fill_value` para operaciones; `apply` axis=0 vs axis=1; `map` para Series con dict; `df.map` (era `applymap`) — elementwise; Vectorización > apply

**Fuentes de la clase 024:**

- VanderPlas, **cap. 3** § 3.4.
- [pandas — apply, map](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/basics.html#function-application)

<a id="t-operadorgtinelemmatch"></a>

## Operador (`$gt`, `$in`, `$elemMatch`)

Prefijo `$` en las queries Mongo: `{'precio': {'$gt': 100}}` ≈ `WHERE precio > 100`. La query es un dict JSON, no string.

En MongoDB las condiciones se escriben como diccionarios, y las claves que empiezan con `$` son operadores: mayor que, pertenencia a una lista, coincidencia dentro de un arreglo y muchos otros. Así podés expresar filtros más allá de la igualdad y combinarlos desde código sin armar cadenas. Varias claves en un mismo diccionario se interpretan como condiciones que deben cumplirse a la vez. Usalos en `find`, en actualizaciones y en la etapa `$match` del pipeline.

**Ejemplo:** `productos.find({"precio": {"$gt": 100}, "categoria": {"$in": ["hogar", "oficina"]}})`

**Cuidado:** Si usás como filtro diccionarios recibidos de un usuario, podría inyectar operadores.

**Clases:** [Clase 046 — NoSQL: MongoDB con pymongo](../../classes/parte-0-prerrequisitos/046-nosql-mongodb-con-pymongo/README.md)

**Términos asociados:** [Filtro](f.md#t-filtro) · [`$elemMatch`](simbolos.md#t-elemmatch) · [Aggregation pipeline](a.md#t-aggregationpipeline)

**Contenidos asociados:** SQL vs NoSQL — cuándo cada uno; Modelo documento: collections + docs JSON; pymongo: connect, insert_one, find, update_one; Operadores de query: $gt/$lt/$in/$regex; Aggregation pipeline; Cuándo NO usar Mongo

**Fuentes de la clase 046:**

- [pymongo docs](https://pymongo.readthedocs.io/)
- [MongoDB query operators](https://www.mongodb.com/docs/manual/reference/operator/query/)
- [mongomock](https://github.com/mongomock/mongomock)
- Bradshaw, *MongoDB: The Definitive Guide* 3e, cap. 1.

<a id="t-operador"></a>

## Operador `@`

Multiplicación matricial (PEP 465). `A @ B` ≡ `np.matmul(A, B)` ≡ `A.dot(B)`. NO confundir con `*` (elementwise). Disponible Python 3.5+.

Expresa la multiplicación de matrices con un símbolo, de modo que las fórmulas de álgebra lineal se leen casi como en papel. Combina filas de la izquierda con columnas de la derecha y exige que las dimensiones internas coincidan. Con dos vectores devuelve su producto punto. Usalo en modelos lineales, transformaciones y proyecciones. El asterisco hace otra operación, elemento por elemento.

**Ejemplo:** Con `X` de shape `(100, 3)` y `w` de `(3,)`, `X @ w` produce 100 predicciones.

**Cuidado:** Cambiar el orden de los factores suele dar otro resultado o un error de shapes.

**Clases:** [Clase 020 — NumPy: álgebra lineal con numpy.linalg](../../classes/parte-0-prerrequisitos/020-numpy-algebra-lineal-con-numpy-linalg/README.md) · [Clase 046 — NoSQL: MongoDB con pymongo](../../classes/parte-0-prerrequisitos/046-nosql-mongodb-con-pymongo/README.md)

**Términos asociados:** [Producto punto vs producto matricial](p.md#t-productopuntovsproductomatricial) · [Matriz](m.md#t-matriz) · [`shape`](s.md#t-shape)

**Contenidos asociados:** `@` operador (PEP 465): multiplicación matricial; Producto punto vs producto matricial; Resolver sistemas: `solve` vs `inv`; Norma, det, rank, trace; SVD — la factorización universal; Eigen

**Fuentes de la clase 020:**

- VanderPlas cap. 2 (overview NumPy).
- [`numpy.linalg` reference](https://numpy.org/doc/2.4/reference/routines.linalg.html)
- [PEP 465 — `@` operator](https://peps.python.org/pep-0465/)
- Trefethen & Bau, *Numerical Linear Algebra* (1997) — fondo matemático.

<a id="t-operadoresbitwisevslogicos"></a>

## Operadores bitwise vs lógicos

Para combinar masks: `&`, `|`, `~` (bitwise, vectorizados, elementwise). **NO uses `and`, `or`, `not`** — son escalares Python y dan `ValueError: truth value of an array is ambiguous`.

Para combinar condiciones sobre arrays hace falta operar elemento por elemento. `&`, `|` y `~` lo hacen, mientras `and`, `or` y `not` intentan reducir todo el array a un solo verdadero o falso y fallan por ambigüedad. Encerrá cada comparación entre paréntesis, porque estos operadores tienen mayor precedencia que las comparaciones. Para resumir una máscara usá `any()` o `all()`. La regla vale igual al filtrar en pandas.

**Ejemplo:** `a[(a > 0) & (a < 10)]` selecciona los valores dentro del rango.

**Cuidado:** Omitir los paréntesis cambia el orden de evaluación y suele dar error.

**Clases:** [Clase 018 — NumPy: boolean masks y fancy indexing](../../classes/parte-0-prerrequisitos/018-numpy-boolean-masks-y-fancy-indexing/README.md)

**Términos asociados:** [Boolean mask](b.md#t-booleanmask) · [Máscara booleana](m.md#t-mascarabooleana) · [Truthy / Falsy](t.md#t-truthyfalsy)

**Contenidos asociados:** Comparaciones elementwise → arrays bool; `np.count_nonzero`, `np.sum` sobre bool; Combinar máscaras con `&`, `|`, `~`; Fancy indexing con array de índices; Vista vs copia; `np.where(cond)` (sin alternativas)

**Fuentes de la clase 018:**

- VanderPlas, **cap. 2** §§ 2.6, 2.7.
- [NumPy indexing user guide](https://numpy.org/doc/2.4/user/basics.indexing.html)

<a id="t-opset"></a>

## Opset

Versión del catálogo de operaciones que usa el archivo.

Es la versión del catálogo de operaciones ONNX que usa un archivo. Define qué operaciones existen y cómo se comportan exactamente. La elegís al exportar el modelo, y el runtime que lo carga tiene que soportarla. Una versión nueva permite usar operaciones recientes, mientras que una anterior puede ser necesaria para entornos que no se actualizaron. Anotala junto con las versiones de las librerías.

**Cuidado:** No es la versión de tu modelo ni la de ONNX Runtime.

**Clases:** [Clase 167 — ONNX y ONNX Runtime: portabilidad e inference optimizada](../../classes/parte-2-deep-learning/167-onnx-onnx-runtime-portabilidad/README.md)

**Términos asociados:** [ONNX](o.md#t-onnx) · [ONNX Runtime](o.md#t-onnxruntime) · [Execution provider](e.md#t-executionprovider)

**Fuentes de la clase 167:**

- [ONNX](https://onnx.ai/).
- [ONNX Runtime](https://onnxruntime.ai/).
- [ONNX Runtime Mobile](https://onnxruntime.ai/docs/tutorials/mobile/).
- [ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai).

<a id="t-optimizador"></a>

## Optimizador

La regla que convierte gradientes en cambios de pesos.

El gradiente dice hacia dónde crece la pérdida, pero no cuánto ni cómo moverse. El optimizador es la regla que toma esos gradientes y actualiza los pesos. La más simple, descenso por gradiente, resta el gradiente multiplicado por la tasa de aprendizaje; otras acumulan historia o adaptan el paso de cada parámetro, como Momentum, RMSProp o AdamW. Su elección afecta la velocidad de convergencia y la generalización, así que conviene comparar con tus datos.

**Cuidado:** Cambiar de optimizador suele obligar a volver a ajustar la tasa de aprendizaje.

**Clases:** [Clase 113 — Optimizadores: Momentum, Nesterov, AdaGrad, RMSProp, Adam, AdamW (+ Lion, Sophia)](../../classes/parte-2-deep-learning/113-optimizadores-momentum-nesterov-adagrad-rmsprop-adam-adamw/README.md)

**Términos asociados:** [Gradiente (`g`)](g.md#t-gradienteg) · [Momento](m.md#t-momento) · [Paso adaptativo](p.md#t-pasoadaptativo) · [Optimizer step](o.md#t-optimizerstep)

**Fuentes de la clase 113:**

- Géron, **cap. 11** — *Faster Optimizers*.
- Kingma & Ba (2014), *Adam*, ICLR.
- Loshchilov & Hutter (2019), *Decoupled Weight Decay Regularization (AdamW)*, ICLR.
- Chen et al. (2023), *Symbolic Discovery of Optimization Algorithms (Lion)*, NeurIPS.
- Liu et al. (2023), *Sophia: A Scalable Stochastic Second-order Optimizer*.
- [Keras optimizers](https://keras.io/api/optimizers/).

<a id="t-optimizerstep"></a>

## Optimizer step

Usar el gradiente para modificar los parámetros.

Es el momento en que el modelo efectivamente cambia. Después del forward y del backward, el optimizador toma los gradientes y aplica su regla, con la tasa de aprendizaje y su estado interno, para modificar los parámetros. En PyTorch es optimizer.step() y en TensorFlow apply_gradients. Separarlo del cálculo de gradientes permite intercalar recorte o acumulación entre ambos, algo útil en bucles de entrenamiento propios.

**Cuidado:** El recorte de gradientes va después del backward y antes de este paso.

**Clases:** [Clase 121 — Custom training loops (+ PyTorch & PyTorch Lightning)](../../classes/parte-2-deep-learning/121-custom-training-loops/README.md)

**Términos asociados:** [Optimizador](o.md#t-optimizador) · [Backward](b.md#t-backward) · [Step](s.md#t-step) · [Clipping](c.md#t-clipping)

**Fuentes de la clase 121:**

- Géron, **cap. 12** — *Custom Training Loops*.
- [PyTorch tutorials](https://pytorch.org/tutorials/).
- [PyTorch Lightning docs](https://lightning.ai/docs/pytorch/2.5.6/).
- Falcon et al. (2019), *PyTorch Lightning*.
- [Hugging Face — Trainer (built on Lightning concepts)](https://huggingface.co/docs/transformers/v5.15.1/en/trainer).

<a id="t-optionalxxnone"></a>

## `Optional[X]` / `X | None`

Indica que el valor puede ser `X` o `None`. `Optional[X]` ≡ `Union[X, None]` ≡ `X | None` (PEP 604, 3.10+). Usa la sintaxis con `|` en código nuevo.

Hace explícito que un valor puede faltar. Una búsqueda que a veces no encuentra nada devuelve `None`, y declararlo obliga al verificador a recordarte que manejes ese caso antes de usar el resultado. La forma `X | None` es equivalente a `Optional[X]`. Usala cuando la ausencia tiene sentido. El nombre confunde: no significa que el parámetro se pueda omitir; para eso hace falta un valor por defecto.

**Ejemplo:** `def buscar(id: int) -> str | None:` avisa que puede no haber resultado.

**Cuidado:** Usar el valor sin comprobar `is not None`.

**Clases:** [Clase 013 — Type hints y mypy](../../classes/parte-0-prerrequisitos/013-type-hints-y-mypy/README.md)

**Términos asociados:** [Type hint (annotation)](t.md#t-typehintannotation) · [mypy](m.md#t-mypy) · [Truthy / Falsy](t.md#t-truthyfalsy)

**Contenidos asociados:** Sintaxis básica: `x: int`, `-> bool`; Tipos compuestos modernos (3.9+): `list[int]`; `Optional[X]` y `X; `Literal`, `TypedDict`, `Protocol`; `mypy`: instalar y correr; `reveal_type(x)` y `# type: ignore`; Cuándo SÍ y cuándo NO

**Fuentes de la clase 013:**

- Ramalho, *Fluent Python* 2e — cap. 8.
- [`typing` docs](https://docs.python.org/3.12/library/typing.html)
- [mypy docs](https://mypy.readthedocs.io/)
- [PEP 484 — Type Hints](https://peps.python.org/pep-0484/)
- [PEP 604 — `X | Y` syntax](https://peps.python.org/pep-0604/)

<a id="t-ordenlogicovsescrito"></a>

## Orden lógico vs escrito

**Escribes**: SELECT-FROM-WHERE-GROUP-HAVING-ORDER. **Ejecuta**: FROM-WHERE-GROUP-HAVING-SELECT-ORDER-LIMIT. Por eso `WHERE SUM(...)` falla (aún no agrupado) — usa HAVING.

Explica errores que parecen arbitrarios. Una consulta se escribe empezando por `SELECT`, pero conceptualmente el motor primero reúne las tablas, después filtra filas, agrupa, filtra grupos, recién entonces calcula la selección y al final ordena y limita. Por eso una condición sobre una suma no puede ir en `WHERE`, que ocurre antes de agrupar. Usá este esquema para decidir dónde poner cada filtro y para depurar: construí la consulta en ese orden y revisá el resultado de cada paso.

**Ejemplo:** `WHERE estado = 'pagada'` filtra filas; `HAVING SUM(monto) > 0` filtra grupos.

**Cuidado:** Algunos motores permiten usar alias de `SELECT` en cláusulas donde este orden no lo haría esperar; no dependas de ello.

**Clases:** [Clase 043 — SQL fundamental: SELECT, WHERE, JOIN, GROUP BY, HAVING](../../classes/parte-0-prerrequisitos/043-sql-fundamental-select-where-join-group-by-having/README.md)

**Términos asociados:** [GROUP BY + HAVING](g.md#t-groupbyhaving) · [Funciones de agregación](f.md#t-funcionesdeagregacion) · [SQL (Structured Query Language)](s.md#t-sqlstructuredquerylanguage) · [Window function](w.md#t-windowfunction)

**Contenidos asociados:** SELECT, FROM, WHERE; Operadores WHERE; JOINs (inner/left/right/full); GROUP BY + agregadas; HAVING vs WHERE; ORDER BY, LIMIT, OFFSET; Orden lógico ≠ orden escrito

**Fuentes de la clase 043:**

- Tanimura, *SQL for Data Scientists*, caps. 1-3.
- [SQLite SELECT docs](https://www.sqlite.org/lang_select.html)
- [DuckDB docs](https://duckdb.org/docs/)

<a id="t-ordenar"></a>

## Ordenar

Reacomodar de menor a mayor.

Acomodar datos facilita encontrar extremos, calcular posiciones como la mediana, presentar rankings y buscar rápido. En NumPy podés obtener una copia ordenada, ordenar en el lugar o pedir los índices del orden. Elegí según si necesitás conservar el original o mantener otros datos alineados. En una tabla, ordená las filas completas con un mismo índice para no desarmar la relación entre columnas.

**Ejemplo:** `np.sort([3, 1, 2])` devuelve `[1, 2, 3]`.

**Cuidado:** Ordenar cada columna por separado mezcla datos de registros distintos.

**Clases:** [Clase 019 — NumPy: ordenamiento y búsqueda](../../classes/parte-0-prerrequisitos/019-numpy-ordenamiento-y-busqueda/README.md)

**Términos asociados:** [`np.sort` vs `arr.sort()`](n.md#t-npsortvsarrsort) · [`argsort`](a.md#t-argsort) · [Top-K](t.md#t-topk) · [Búsqueda binaria](b.md#t-busquedabinaria)

**Contenidos asociados:** `np.sort` vs `arr.sort()`; `argsort`: el truco del top-K; Ordenamiento por eje; `np.partition` para top-K; `np.searchsorted` — binaria O(log n); `np.unique`

**Fuentes de la clase 019:**

- VanderPlas, **cap. 2** § 2.8.
- [NumPy sorting reference](https://numpy.org/doc/2.4/reference/routines.sort.html)

<a id="t-orquestador"></a>

## Orquestador

El programa que decide qué tarea corre, cuándo y qué pasa si falla.

Responde las preguntas que un script suelto no cubre: quién lo lanza, en qué orden, qué hacer si falla y cómo reprocesar fechas pasadas. Mira el grafo de dependencias, ejecuta lo que está listo, reintenta, registra y alerta. Airflow, Prefect y Dagster son ejemplos. Vale la pena con varias tareas dependientes y horarios; para un único script, un cron con buenas alertas puede bastar.

**Cuidado:** Coordina el trabajo: el procesamiento pesado conviene delegarlo al motor adecuado.

**Clases:** [Clase 208 — Pipelines ETL/ELT con Airflow](../../classes/parte-5-ingenieria-de-datos/208-pipelines-etl-elt-con-airflow/README.md)

**Términos asociados:** [Tarea](t.md#t-tarea) · [Idempotente](i.md#t-idempotente) · [Fecha lógica](f.md#t-fechalogica) · [Pipeline](p.md#t-pipeline)

**Contenidos asociados:** ETL vs ELT — cuándo cada uno; DAG = grafo dirigido acíclico; TaskFlow API vs Operators clásicos; XComs — pasar data entre tasks; Schedule + catchup + backfill; Sensors, hooks, providers

**Fuentes de la clase 208:**

- Reis, J. & Housley, M. *Fundamentals of Data Engineering* (O'Reilly, 2022), **cap. 8** — *Queries, Modeling, and Transformation*.
- [Airflow docs 2.x](https://airflow.apache.org/docs/apache-airflow/3.3.1/) — TaskFlow API.
- [Awesome Apache Airflow](https://github.com/jghoman/awesome-apache-airflow).
- [dbt-core](https://docs.getdbt.com/) — el complemento natural para ELT.
- *Designing Data-Intensive Applications* (Kleppmann, 2017) — fundamentos.

<a id="t-outofbagoobscore"></a>

## Out-of-bag (OOB) score

Para cada predictor, las instancias **no muestreadas** (~37%) actúan como validation set. Agregando, para cada instancia, las predicciones de los predictores que no la vieron y puntuando el resultado, se obtiene una estimación del error de generalización **sin separar test set**. Activado con `oob_score=True`.

Permite estimar el error de un ensamble con bagging sin apartar un conjunto de validación. Como el muestreo con reemplazo, del mismo tamaño que el entrenamiento, deja afuera cerca del 37 por ciento de las filas en cada modelo, cada fila puede predecirse usando solo los modelos que no la vieron. Al puntuar esas predicciones se obtiene una medida de generalización. Activalo con oob_score igual a True para comparar configuraciones rápido, especialmente cuando los datos son escasos.

**Cuidado:** Requiere bootstrap, y con filas dependientes o series temporales puede ser demasiado optimista. No reemplaza un test final.

**Clases:** [Clase 084 — Bagging y pasting](../../classes/parte-1-machine-learning-clasico/084-bagging-y-pasting/README.md)

**Términos asociados:** [OOB (*out-of-bag*)](o.md#t-ooboutofbag) · [OOB](o.md#t-oob) · [`BaggingClassifier`](b.md#t-baggingclassifier) · [Validación cruzada (CV)](v.md#t-validacioncruzadacv)

**Contenidos asociados:** Bagging (bootstrap aggregating); Pasting; `BaggingClassifier` API; OOB evaluation; Random patches; Random subspaces; Paralelización con `n_jobs=-1`

**Fuentes de la clase 084:**

- Géron, *Hands-On ML*, **cap. 7** § "Bagging and Pasting", "Out-of-Bag Evaluation", "Random Patches and Random Subspaces".
- [sklearn `BaggingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.BaggingClassifier.html)
- [sklearn user guide — Bagging](https://scikit-learn.org/1.8/modules/ensemble.html#bagging)
- Breiman, L. (1996). *Bagging predictors*. Machine Learning, 24(2).

<a id="t-outoffoldoof"></a>

## Out-of-fold (OOF)

Predicción hecha por un modelo que no vio esa fila.

Out-of-fold describe una predicción hecha por un modelo para una fila que no formó parte de su entrenamiento, porque estaba en el pliegue apartado. Rotando los pliegues se obtiene una predicción de este tipo para cada fila. Resuelve la necesidad de tener predicciones honestas sobre todo el conjunto, útiles para stacking, análisis de errores o elección de umbrales. Es distinta de predecir con el modelo final sobre sus propios datos de ajuste.

**Cuidado:** Cada predicción proviene de un modelo distinto según el pliegue; no representa exactamente al modelo final.

**Clases:** [Clase 090 — Stacking (stacked generalization)](../../classes/parte-1-machine-learning-clasico/090-stacking/README.md)

**Términos asociados:** [Out-of-fold predictions (OOF)](o.md#t-outoffoldpredictionsoof) · [Meta-feature](m.md#t-metafeature) · [Predicción out-of-fold](p.md#t-prediccionoutoffold) · [Fold](f.md#t-fold)

**Contenidos asociados:** Idea: ensamble de dos niveles; Base learners heterogéneos; Meta-modelo (blender); Out-of-fold predictions; `StackingClassifier` / `StackingRegressor`; `passthrough`; Costo y cuándo conviene

**Fuentes de la clase 090:**

- Géron, **cap. 7** § *Stacking*.
- Wolpert, D. (1992). *Stacked Generalization*. Neural Networks 5(2).
- [sklearn `StackingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingClassifier.html)
- [sklearn `StackingRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingRegressor.html)
- [sklearn user guide — Stacked generalization](https://scikit-learn.org/1.8/modules/ensemble.html#stacked-generalization)

<a id="t-outoffoldpredictionsoof"></a>

## Out-of-fold predictions (OOF)

Para cada fila del train, su predicción del base learner se genera cuando esa fila estuvo en el **fold de validación** (no en el de entrenamiento). Esto garantiza que el blender ve predicciones generadas por un modelo que no vio esa fila — evita el leakage.

Las predicciones out-of-fold permiten obtener, para cada fila del entrenamiento, una predicción hecha por un modelo que no la usó. Se divide el entrenamiento en pliegues, se ajusta con todos menos uno y se predice el excluido, repitiendo hasta cubrirlos. Son indispensables en stacking, porque muestran al meta-modelo un comportamiento parecido al que verá con datos nuevos. También sirven para analizar errores sin tocar el test. En scikit-learn podés usar cross_val_predict.

**Cuidado:** Con datos temporales o agrupados, los pliegues deben respetar esa estructura.

**Clases:** [Clase 090 — Stacking (stacked generalization)](../../classes/parte-1-machine-learning-clasico/090-stacking/README.md)

**Términos asociados:** [Out-of-fold (OOF)](o.md#t-outoffoldoof) · [`cv` en stacking](c.md#t-cvenstacking) · [Meta-feature](m.md#t-metafeature) · [Leakage](l.md#t-leakage)

**Contenidos asociados:** Idea: ensamble de dos niveles; Base learners heterogéneos; Meta-modelo (blender); Out-of-fold predictions; `StackingClassifier` / `StackingRegressor`; `passthrough`; Costo y cuándo conviene

**Fuentes de la clase 090:**

- Géron, **cap. 7** § *Stacking*.
- Wolpert, D. (1992). *Stacked Generalization*. Neural Networks 5(2).
- [sklearn `StackingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingClassifier.html)
- [sklearn `StackingRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingRegressor.html)
- [sklearn user guide — Stacked generalization](https://scikit-learn.org/1.8/modules/ensemble.html#stacked-generalization)

<a id="t-outerjoin"></a>

## OUTER JOIN

Todas las filas de ambos lados; NaN donde no hay match. Vista "unión". Útil para auditoría.

Reúne todo lo que hay en ambos lados, coincida o no. Sirve para reconciliar dos fuentes y descubrir qué registros existen solo en una de ellas. Con indicator obtenés una columna que clasifica cada fila según su origen. Como produce faltantes en los dos lados, suele ser un paso de diagnóstico antes de decidir qué unión usar en el análisis definitivo.

**Ejemplo:** Comparar el padrón de un sistema con el de otro para listar altas que faltan en cada uno.

**Cuidado:** Los huecos introducidos pueden cambiar columnas enteras a decimales en los tipos clásicos.

**Clases:** [Clase 027 — Pandas: concat, merge, join](../../classes/parte-0-prerrequisitos/027-pandas-concat-merge-join/README.md)

**Términos asociados:** [INNER JOIN](i.md#t-innerjoin) · [LEFT JOIN](l.md#t-leftjoin) · [`indicator=True`](i.md#t-indicatortrue) · [Huérfano](h.md#t-huerfano)

**Contenidos asociados:** `concat` axis=0 (filas) vs axis=1 (columnas); `merge` how='inner'/'left'/'right'/'outer'; `on` vs `left_on`/`right_on`; `validate` para evitar duplicación; `indicator=True` para auditar; `df.join` por index

**Fuentes de la clase 027:**

- VanderPlas, **cap. 3** §§ 3.7-3.8.
- [pandas Merge user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/merging.html)

<a id="t-outerproductviabroadcasting"></a>

## Outer product vía broadcasting

`a[:, None] * b[None, :]` produce matriz `(len(a), len(b))` con todos los productos par a par — equivalente a `np.outer(a, b)` pero usando broadcasting puro.

Calcula todas las combinaciones entre los elementos de dos vectores. Al poner uno como columna y otro como fila, el broadcasting estira ambos y cada celda opera un par. La misma idea sirve con restas o comparaciones, por ejemplo para armar una tabla de diferencias. El resultado crece como el producto de ambos largos, así que conviene estimar la memoria antes.

**Ejemplo:** Con `[1, 2]` y `[10, 20, 30]` se obtiene una tabla de 2 por 3 con todos los productos.

**Cuidado:** Confundirlo con el producto punto, que devuelve un solo número.

**Clases:** [Clase 017 — NumPy: broadcasting](../../classes/parte-0-prerrequisitos/017-numpy-broadcasting/README.md)

**Términos asociados:** [Broadcasting](b.md#t-broadcasting) · [`np.newaxis` (alias `None`)](n.md#t-npnewaxisaliasnone) · [Producto punto vs producto matricial](p.md#t-productopuntovsproductomatricial)

**Contenidos asociados:** Las 3 reglas; Vector + matriz; `np.newaxis` / `None`; Caso canónico: centrar/escalar; Outer product sin loop; ValueError común: "operands could not be broadcast together"

**Fuentes de la clase 017:**

- VanderPlas, **cap. 2** § 2.5 *Broadcasting*.
- [NumPy broadcasting docs](https://numpy.org/doc/2.4/user/basics.broadcasting.html)

<a id="t-outlier"></a>

## Outlier

Valor muy alejado del resto según una regla; no significa "error".

Es una observación que se aparta mucho del patrón general según algún criterio, como el rango intercuartílico o la distancia en desvíos. Puede ser un error de carga, un caso legítimo raro o justamente lo más interesante, como un fraude. Antes de actuar, investigá su origen. Podés conservarlo, corregirlo, usar métodos robustos o analizar con y sin él, documentando la decisión.

**Ejemplo:** Una compra enorme puede ser un cliente mayorista real y no una falla.

**Cuidado:** Eliminar automáticamente todo lo extremo sesga el análisis.

**Clases:** [Clase 036 — Matplotlib: line, scatter, bar, histogram, boxplot](../../classes/parte-0-prerrequisitos/036-matplotlib-line-scatter-bar-histogram-boxplot/README.md)

**Términos asociados:** [IQR](i.md#t-iqr) · [Boxplot](b.md#t-boxplot) · [Anomaly / outlier detection](a.md#t-anomalyoutlierdetection) · [Isolation Forest](i.md#t-isolationforest)

**Contenidos asociados:** Line: tendencias y series temporales; Scatter: relación entre dos variables; Bar y barh: categóricas; Histogram: distribución de una continua; Boxplot: distribución resumida + outliers; Errorbar y fill_between

**Fuentes de la clase 036:**

- VanderPlas, **cap. 4** §§ 4.2-4.5.
- [matplotlib gallery](https://matplotlib.org/3.10.8/gallery/index.html)

<a id="t-outlierdetection"></a>

## Outlier detection

Buscar raros dentro de los mismos datos con los que ajustás.

Consiste en encontrar valores raros dentro del mismo conjunto de datos que usás para ajustar el detector. Es útil para depurar datos o investigar casos inusuales sin etiquetas. Como las anomalías participan del ajuste, conviene usar métodos que toleren esa contaminación, como Isolation Forest o LOF. Antes de eliminar algo, inspeccionalo y documentá el criterio, porque puede tratarse de un caso legítimo e importante para el problema.

**Cuidado:** Quitar atípicos usando también el conjunto de test vuelve optimista la evaluación.

**Clases:** [Clase 099 — Detección de anomalías: Isolation Forest, LOF, One-Class SVM](../../classes/parte-1-machine-learning-clasico/099-deteccion-de-anomalias-isolation-forest-lof-one-class-svm/README.md)

**Términos asociados:** [Anomaly / outlier detection](a.md#t-anomalyoutlierdetection) · [Novelty detection](n.md#t-noveltydetection) · [Outlier](o.md#t-outlier) · [Puntaje de anomalía](p.md#t-puntajedeanomalia)

**Contenidos asociados:** Outlier vs novelty detection; Isolation Forest; Local Outlier Factor (LOF); One-Class SVM; Elliptic Envelope; `score_samples` y umbrales; Evaluación sin labels

**Fuentes de la clase 099:**

- Géron, **cap. 9** § *Anomaly Detection*.
- [sklearn — Novelty and Outlier Detection](https://scikit-learn.org/1.8/modules/outlier_detection.html)
- [sklearn — IsolationForest](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.IsolationForest.html)
- [sklearn — LocalOutlierFactor](https://scikit-learn.org/1.8/modules/generated/sklearn.neighbors.LocalOutlierFactor.html)
- Liu, Ting & Zhou (2008), *Isolation Forest*, ICDM.

<a id="t-over"></a>

## `OVER`

La palabra que convierte una función en función de ventana.

Es la cláusula que le indica a SQL que una función debe calcularse sobre un conjunto de filas sin colapsarlas. Dentro de sus paréntesis describís la ventana: `PARTITION BY` para separar grupos y `ORDER BY` para establecer la secuencia. Vacía, toma todo el resultado. Escribila después de funciones como `SUM`, `RANK` o `LAG` cuando querés conservar el detalle. Sin ella, `SUM` actúa como una agregación común y resume las filas.

**Ejemplo:** `SELECT monto, SUM(monto) OVER () AS total FROM ordenes`

**Cuidado:** Agregar `ORDER BY` dentro de `OVER` convierte una suma total en un acumulado.

**Clases:** [Clase 044 — SQL avanzado: CTEs, window functions, subqueries correlacionadas](../../classes/parte-0-prerrequisitos/044-sql-avanzado-ctes-window-functions-subqueries-correlacionadas/README.md)

**Términos asociados:** [Window function](w.md#t-windowfunction) · [Ventana](v.md#t-ventana) · [`PARTITION BY` vs `GROUP BY`](p.md#t-partitionbyvsgroupby)

**Contenidos asociados:** CTEs: `WITH name AS (...)`; Múltiples CTEs encadenadas; Recursive CTEs; Window functions: `OVER (PARTITION BY ... ORDER BY ...)`; `ROW_NUMBER`, `RANK`, `DENSE_RANK`; `LAG`, `LEAD`: comparar con fila anterior/siguiente; Subqueries correlacionadas

**Fuentes de la clase 044:**

- Tanimura, *SQL for Data Scientists*, caps. 4-5.
- [PostgreSQL window functions tutorial](https://www.postgresql.org/docs/current/tutorial-window.html)
- [Modern SQL — CTEs](https://modern-sql.com/feature/with)

<a id="t-overfitting"></a>

## Overfitting

El modelo performa muy bien en train y mal en test. Memorizó ejemplos en vez de extraer patrones. Síntoma típico: `train_score ≫ test_score`. Causas: modelo demasiado complejo, pocas observaciones, ruido en los labels. Fixes: más datos, regularización, reducir capacidad, early stopping.

Ocurre cuando el modelo se adapta a particularidades y ruido de los datos de entrenamiento y pierde capacidad ante datos nuevos. Se reconoce por una diferencia marcada entre el rendimiento en entrenamiento y en validación. Para reducirlo podés sumar datos representativos, simplificar el modelo, regularizar o detener el entrenamiento a tiempo. Diagnosticalo con validación cruzada y curvas de aprendizaje. Antes de corregir, descartá fugas y particiones mal hechas.

**Ejemplo:** Un árbol sin límite de profundidad que acierta casi todo en train y bastante menos en validación.

**Cuidado:** Ajustar muchas veces contra la misma validación también produce sobreajuste a ella.

**Clases:** [Clase 051 — Desafíos del ML: overfitting, underfitting, datos insuficientes](../../classes/parte-1-machine-learning-clasico/051-desafios-del-ml-overfitting-underfitting-datos-insuficientes/README.md) · [Clase 071 — Regresión polinomial](../../classes/parte-1-machine-learning-clasico/071-regresion-polinomial/README.md)

**Términos asociados:** [Underfitting](u.md#t-underfitting) · [Regularización](r.md#t-regularizacion) · [Generalization gap](g.md#t-generalizationgap) · [Learning curve](l.md#t-learningcurve)

**Contenidos asociados:** Datos insuficientes; Datos no representativos (sampling bias); Datos de mala calidad (outliers, NaN, ruido); Features irrelevantes / feature engineering; Overfitting; Underfitting; Regularización (L1/L2, early stopping, dropout)

**Fuentes de la clase 051:**

- Géron, **cap. 1** § "Main challenges of machine learning" y § "Testing and validating".
- [sklearn — Validation curves](https://scikit-learn.org/1.8/modules/learning_curve.html)
- [sklearn — Underfitting vs. overfitting](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_underfitting_overfitting.html)
- Banko & Brill (2001), *Scaling to very very large corpora for natural language disambiguation*.
- Halevy, Norvig & Pereira (2009), *The Unreasonable Effectiveness of Data*.

<a id="t-oversampling"></a>

## Oversampling

Agregar filas de la clase minoritaria al conjunto de entrenamiento.

Busca que la clase rara tenga más presencia durante el aprendizaje. Podés repetir filas existentes o generar ejemplos sintéticos, como hace SMOTE interpolando entre vecinos. Probalo cuando el algoritmo no admite pesos o ignora la minoría, y compará contra alternativas más simples como pesos o ajuste de umbral. No crea información nueva y la repetición puede favorecer el sobreajuste. Además altera las probabilidades que estima el modelo.

**Cuidado:** Aplicalo solo dentro del entrenamiento de cada fold; antes de separar, copias del mismo caso contaminan la evaluación.

**Clases:** [Clase 064 — Class imbalance: SMOTE, ADASYN, class_weight, threshold tuning](../../classes/parte-1-machine-learning-clasico/064-class-imbalance-smote-adasyn-class-weight/README.md)

**Términos asociados:** [Clase minoritaria](c.md#t-claseminoritaria) · [Peso de clase](p.md#t-pesodeclase) · [Leakage](l.md#t-leakage) · [Overfitting](o.md#t-overfitting)

**Fuentes de la clase 064:**

- Chawla et al. (2002), *SMOTE*, JAIR.
- He et al. (2008), *ADASYN*, IJCNN.
- Saito & Rehmsmeier (2015), *The Precision-Recall Plot Is More Informative than the ROC Plot*, PLOS ONE.
- [imbalanced-learn docs](https://imbalanced-learn.org/).

<a id="t-ovo"></a>

## OvO

Un clasificador por cada par de clases.

Es la abreviatura de la estrategia que entrena un clasificador por cada pareja de clases y decide por votación entre ellos. Cada modelo ve solo una porción de los datos, lo que ayuda a algoritmos que escalan mal con muchas muestras. La contracara es que la cantidad de modelos crece rápido con las clases. En scikit-learn podés pedirla con OneVsOneClassifier; SVC ya la usa internamente.

**Clases:** [Clase 067 — Clasificación multiclase, multilabel, multioutput](../../classes/parte-1-machine-learning-clasico/067-clasificacion-multiclase-multilabel-multioutput/README.md)

**Términos asociados:** [One-vs-One (OvO)](o.md#t-onevsoneovo) · [OvR](o.md#t-ovr) · [Clasificación multiclase](c.md#t-clasificacionmulticlase)

**Contenidos asociados:** Multiclase: definición y clasificadores nativos; `OneVsRestClassifier` (OvR); `OneVsOneClassifier` (OvO); Multilabel: `y` es matriz binaria K-dim; Métricas multilabel: hamming loss, macro/micro F1; Multioutput: `MultiOutputClassifier` / `MultiOutputRegressor`

**Fuentes de la clase 067:**

- Géron, **cap. 3** § *Multiclass / Multilabel / Multioutput Classification*.
- [sklearn — Multiclass and multioutput algorithms](https://scikit-learn.org/1.8/modules/multiclass.html)
- [sklearn — `MultiOutputClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.multioutput.MultiOutputClassifier.html)
- [sklearn — Métricas de clasificación (`hamming_loss`, `f1_score`)](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)

<a id="t-ovr"></a>

## OvR

Un clasificador por clase: "esta contra todas".

Es la abreviatura de la estrategia que arma un clasificador binario por cada clase, enfrentándola a todas las restantes. Al predecir se comparan los puntajes y gana el mayor. Usala cuando tu algoritmo es binario y querés una cantidad de modelos que crezca linealmente con las clases. En scikit-learn podés forzarla con OneVsRestClassifier. Recordá que cada subproblema queda más desbalanceado a medida que hay más clases.

**Clases:** [Clase 067 — Clasificación multiclase, multilabel, multioutput](../../classes/parte-1-machine-learning-clasico/067-clasificacion-multiclase-multilabel-multioutput/README.md)

**Términos asociados:** [One-vs-Rest (OvR / OvA)](o.md#t-onevsrestovrova) · [OvO](o.md#t-ovo) · [Clasificación multiclase](c.md#t-clasificacionmulticlase)

**Contenidos asociados:** Multiclase: definición y clasificadores nativos; `OneVsRestClassifier` (OvR); `OneVsOneClassifier` (OvO); Multilabel: `y` es matriz binaria K-dim; Métricas multilabel: hamming loss, macro/micro F1; Multioutput: `MultiOutputClassifier` / `MultiOutputRegressor`

**Fuentes de la clase 067:**

- Géron, **cap. 3** § *Multiclass / Multilabel / Multioutput Classification*.
- [sklearn — Multiclass and multioutput algorithms](https://scikit-learn.org/1.8/modules/multiclass.html)
- [sklearn — `MultiOutputClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.multioutput.MultiOutputClassifier.html)
- [sklearn — Métricas de clasificación (`hamming_loss`, `f1_score`)](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)
