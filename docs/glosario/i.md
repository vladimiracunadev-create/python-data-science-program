# Glosario — I

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-io"></a>

## I/O

Esperar algo externo: red, disco, base de datos.

Es la entrada y salida: todo intercambio con algo fuera del procesador y la memoria del programa, como red, disco o base de datos. Suele implicar esperas durante las cuales la CPU no hace nada útil para esa tarea. Distinguir si tu trabajo está limitado por I/O o por cálculo define la estrategia: asincronía o hilos para lo primero, procesos o código vectorizado para lo segundo. Medí antes de decidir.

**Ejemplo:** Descargar muchas páginas está limitado por I/O; entrenar un modelo, normalmente por cómputo.

**Cuidado:** Usar `async` no ayuda si la librería que llamás es bloqueante.

**Clases:** [Clase 049 — async / httpx / aiohttp para data scientists](../../classes/parte-0-prerrequisitos/049-async-httpx-aiohttp-para-data-scientists/README.md)

**Términos asociados:** [Concurrencia](c.md#t-concurrencia) · [Coroutine](c.md#t-coroutine) · [Timeout](t.md#t-timeout)

**Fuentes de la clase 049:**

- [httpx docs](https://www.python-httpx.org/)
- [asyncio docs](https://docs.python.org/3.12/library/asyncio.html)
- [aiohttp docs](https://docs.aiohttp.org/)
- Beazley, D. *Python Concurrency from the Ground Up* (PyCon 2015).
- [tenacity](https://tenacity.readthedocs.io/) para retries.

<a id="t-id"></a>

## `_id`

Identificador único que cada documento tiene; si no lo das, se genera.

Es el campo que identifica de forma única cada documento en una colección de MongoDB. Si insertás sin indicarlo, el driver o el servidor genera un `ObjectId`; si lo definís vos, no puede repetirse. Está indexado automáticamente, así que buscar por él es rápido. Usalo para referenciar un documento desde otro lugar. Recordá que un `ObjectId` no es una cadena: al recibirlo como texto hay que convertirlo antes de consultar.

**Ejemplo:** `productos.find_one({"_id": ObjectId(texto_id)})`

**Cuidado:** Un `ObjectId` no se serializa a JSON directamente; convertilo a texto.

**Clases:** [Clase 046 — NoSQL: MongoDB con pymongo](../../classes/parte-0-prerrequisitos/046-nosql-mongodb-con-pymongo/README.md)

**Términos asociados:** [Documento](d.md#t-documento) · [Clave primaria (`id`)](c.md#t-claveprimariaid) · [Documento (`dict` BSON)](d.md#t-documentodictbson)

**Contenidos asociados:** SQL vs NoSQL — cuándo cada uno; Modelo documento: collections + docs JSON; pymongo: connect, insert_one, find, update_one; Operadores de query: $gt/$lt/$in/$regex; Aggregation pipeline; Cuándo NO usar Mongo

**Fuentes de la clase 046:**

- [pymongo docs](https://pymongo.readthedocs.io/)
- [MongoDB query operators](https://www.mongodb.com/docs/manual/reference/operator/query/)
- [mongomock](https://github.com/mongomock/mongomock)
- Bradshaw, *MongoDB: The Definitive Guide* 3e, cap. 1.

<a id="t-idempotente"></a>

## Idempotente

Ejecutarlo dos veces deja lo mismo que ejecutarlo una.

Es la propiedad que hace seguro repetir una operación: ejecutarla dos veces deja el mismo estado que una. Importa porque orquestadores y sistemas de mensajes reintentan tras fallas, y los backfills reprocesan períodos. Se logra reemplazando la partición del período dentro de una transacción o actualizando por clave, en vez de agregar filas a ciegas. Diseñá así toda tarea que escriba datos o produzca efectos.

**Ejemplo:** Borrar el día y volver a cargarlo no duplica; un insert simple sí.

**Cuidado:** Usá la fecha lógica recibida como parámetro, no la fecha actual.

**Clases:** [Clase 203 — Reentrenamiento programado](../../classes/parte-4-mlops/203-reentrenamiento-programado/README.md) · [Clase 208 — Pipelines ETL/ELT con Airflow](../../classes/parte-5-ingenieria-de-datos/208-pipelines-etl-elt-con-airflow/README.md)

**Términos asociados:** [Tarea](t.md#t-tarea) · [Fecha lógica](f.md#t-fechalogica) · [Orquestador](o.md#t-orquestador) · [Offset](o.md#t-offset)

**Contenidos asociados:** Triggers: schedule vs drift vs degradation; DAG = grafo de tareas con deps; Champion-challenger; Idempotencia; Online vs continual training; Catastrophic forgetting

**Fuentes de la clase 203:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 9** — *Continual Learning and Test in Production*.
- [Airflow docs](https://airflow.apache.org/docs/apache-airflow/3.3.1/) — DAGs y operators.
- [Prefect docs](https://docs.prefect.io/) — flows modernos.
- Kirkpatrick et al. *Overcoming catastrophic forgetting in neural networks* (PNAS, 2017) — EWC.
- [SageMaker Pipelines](https://docs.aws.amazon.com/sagemaker/latest/dg/pipelines.html) — equivalente managed AWS.

<a id="t-imagen"></a>

## Imagen

Plantilla inmutable con el sistema de archivos, las librerías y tu código.

Resuelve el problema de que algo funcione en tu máquina y falle en el servidor. Es un paquete de solo lectura, construido por capas, con sistema de archivos, intérprete, librerías y código; a partir de él se crean contenedores. Cambiar algo implica construir una imagen nueva. Usala cuando el modelo corre en otra máquina, ordenando las instrucciones de lo que cambia poco a lo que cambia mucho para aprovechar el cache.

**Cuidado:** Un secreto escrito en una capa sigue ahí aunque lo borres en una posterior.

**Clases:** [Clase 198 — Docker para empaquetar modelos](../../classes/parte-4-mlops/198-docker-para-empaquetar-modelos/README.md)

**Términos asociados:** [Contenedor](c.md#t-contenedor) · [Digest](d.md#t-digest) · [Contexto de build](c.md#t-contextodebuild) · [Pod](p.md#t-pod)

**Contenidos asociados:** Imagen, capa, container, registry; Dockerfile: `FROM`, `COPY`, `RUN`, `CMD`, `ENTRYPOINT`; Layer caching: orden de instrucciones; Multi-stage build; Imágenes base: `python:slim` vs `distroless` vs `alpine`; Security: non-root user, secrets via env/mount

**Fuentes de la clase 198:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 11** — *Model Deployment and Prediction Service*.
- [Docker official docs](https://docs.docker.com/) — *Best practices for writing Dockerfiles*.
- [Dive](https://github.com/wagoodman/dive) — TUI para inspeccionar capas y eficiencia.
- [Docker Scout](https://docs.docker.com/scout/) / [Trivy](https://github.com/aquasecurity/trivy) — vulnerability scanning.
- [`distroless`](https://github.com/GoogleContainerTools/distroless) — imágenes mínimas de Google.

<a id="t-imgsz"></a>

## `imgsz`

Tamaño al que se lleva la imagen para el modelo.

Define el tamaño al que se lleva cada imagen antes de entrar al modelo, tanto al entrenar como al predecir. Un valor mayor conserva más detalle y ayuda con objetos pequeños, pero consume más memoria y tiempo. Uno menor acelera a costa de precisión. Elegilo según el tamaño de los objetos y tus restricciones de latencia, comparando métricas. El redimensionado suele conservar la proporción usando letterbox.

**Cuidado:** Cambiarlo respecto del usado al entrenar puede alterar el desempeño.

**Clases:** [Clase 134 — YOLOv11 práctico: detección, segmentación, pose, tracking](../../classes/parte-2-deep-learning/134-yolov11-deteccion-segmentacion-practica/README.md)

**Términos asociados:** [Letterbox](l.md#t-letterbox) · [YOLO11](y.md#t-yolo11) · [Preprocesamiento](p.md#t-preprocesamiento) · [Campo receptivo](c.md#t-camporeceptivo)

**Fuentes de la clase 134:**

- [Ultralytics YOLOv11](https://docs.ultralytics.com/).
- Redmon et al. (2016), *You Only Look Once* — paper original.
- [Roboflow Universe](https://universe.roboflow.com/) — datasets pre-anotados.

<a id="t-implicito"></a>

## Implícito

Solo se observa su conducta.

Es el tipo de dato en que la preferencia se infiere de la conducta: reproducciones, clics, compras o tiempo de uso. Hay mucho volumen sin pedir nada al usuario, pero no existe una señal clara de rechazo. Por eso se usan métodos que ponderan la confianza, como ALS implícito, o que aprenden a ordenar, como BPR. Elegí la librería y la métrica según este tipo de dato.

**Cuidado:** Un ítem no visto no es necesariamente un ítem que no gusta.

**Clases:** [Clase 222 — Librerías: LightFM, Implicit, Surprise](../../classes/parte-6-sistemas-de-recomendacion/222-librerias-lightfm-implicit-surprise/README.md)

**Términos asociados:** [Feedback implícito](f.md#t-feedbackimplicito) · [Explícito](e.md#t-explicito) · [BPR](b.md#t-bpr) · [Confianza (`c`)](c.md#t-confianzac) · [ALS](a.md#t-als)

**Contenidos asociados:** Surprise: explicit, didáctica; Implicit: ALS/BPR Cython; LightFM: CF + features; TF Recommenders + Spotlight; Spark `pyspark.ml.recommendation.ALS`; Vector DBs (FAISS, Milvus, Pinecone)

**Fuentes de la clase 222:**

- [Surprise docs](https://surprise.readthedocs.io/).
- [Implicit docs](https://implicit.readthedocs.io/) + [GitHub](https://github.com/benfred/implicit).
- [LightFM docs](https://making.lyst.com/lightfm/docs/home.html).
- [TensorFlow Recommenders](https://www.tensorflow.org/recommenders) — two-tower + ranking.
- [FAISS docs](https://github.com/facebookresearch/faiss) — vector similarity search.

<a id="t-importancia"></a>

## Importancia

Un número que resume cuánto **usa** o **necesita** el modelo una columna.

La importancia resume en un número cuánto usa o necesita un modelo cada columna. Sirve para explorar, depurar, detectar fugas y comunicar de qué dependen las predicciones. Hay varios métodos y miden cosas distintas: MDI mira las reducciones de impureza en entrenamiento, la permutación mide cuánto empeora el modelo al desordenar una columna y SHAP reparte cada predicción. Compará más de uno antes de sacar conclusiones o eliminar variables.

**Cuidado:** Importancia no implica causalidad, y columnas correlacionadas pueden repartirse u ocultarse el mérito.

**Clases:** [Clase 086 — Feature importance](../../classes/parte-1-machine-learning-clasico/086-feature-importance/README.md)

**Términos asociados:** [MDI](m.md#t-mdi) · [Permutación](p.md#t-permutacion) · [Valor de Shapley (`φ`)](v.md#t-valordeshapley) · [Feature](f.md#t-feature)

**Fuentes de la clase 086:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed.), cap. 7 "Ensemble Learning and Random Forests" — sección "Feature Importance".
- scikit-learn docs: [Permutation feature importance](https://scikit-learn.org/1.8/modules/permutation_importance.html) y [`partial_dependence`](https://scikit-learn.org/1.8/modules/partial_dependence.html).
- SHAP docs: <https://shap.readthedocs.io/> — Lundberg & Lee (2017), *A Unified Approach to Interpreting Model Predictions*, NeurIPS.
- LIME paper: Ribeiro, Singh & Guestrin (2016), *"Why Should I Trust You?": Explaining the Predictions of Any Classifier*, KDD. Repo: <https://github.com/marcotcr/lime>.
- Molnar, C. *Interpretable Machine Learning* (libro online gratuito): <https://christophm.github.io/interpretable-ml-book/>.

<a id="t-impureza"></a>

## Impureza

Cuánto se mezclan las clases dentro de un nodo.

La impureza responde a la pregunta de cuánto se mezclan las clases dentro de un grupo de filas, y le da al árbol un número para comparar cortes. Un nodo con una sola clase tiene impureza cero; uno repartido en partes iguales tiene la máxima. Para cada corte posible se promedia la impureza de los dos hijos según su tamaño, y se elige el que más la reduce respecto del padre. Se mide con Gini o entropía en clasificación y es la base de la importancia MDI.

**Cuidado:** Reducir impureza en entrenamiento no significa mejorar en datos nuevos.

**Clases:** [Clase 080 — Árboles de decisión: entrenamiento, visualización, CART](../../classes/parte-1-machine-learning-clasico/080-arboles-de-decision-entrenamiento-visualizacion-cart/README.md)

**Términos asociados:** [Gini](g.md#t-gini) · [Entropía (information gain)](e.md#t-entropiainformationgain) · [MDI](m.md#t-mdi) · [CART](c.md#t-cart)

**Contenidos asociados:** `DecisionTreeClassifier` API; Algoritmo CART; Criterio Gini vs Entropy; Visualización: `plot_tree` y Graphviz; Interpretación de nodos; Decision boundary axis-aligned

**Fuentes de la clase 080:**

- Géron, **cap. 6** — *Decision Trees*, secciones *Training and Visualizing* y *Making Predictions*.
- [sklearn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [`DecisionTreeClassifier` API](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeClassifier.html)
- [Graphviz](https://graphviz.org/) — para `export_graphviz` + `dot`.

<a id="t-impurezagini"></a>

## Impureza Gini

`G_i = 1 - Σ p_{i,k}²` sobre las `k` clases del nodo `i`. Vale 0 si el nodo es puro (una sola clase) y máximo cuando las clases están balanceadas. Es el default en sklearn.

Mide cuán mezcladas están las clases dentro de un nodo, para que el árbol elija qué corte las separa mejor. Es uno menos la suma de los cuadrados de las proporciones: cero significa un nodo puro. Se puede leer como la probabilidad de equivocarte si etiquetás al azar según esas proporciones. Es la opción por defecto en clasificación; la entropía suele producir árboles similares.

**Clases:** [Clase 080 — Árboles de decisión: entrenamiento, visualización, CART](../../classes/parte-1-machine-learning-clasico/080-arboles-de-decision-entrenamiento-visualizacion-cart/README.md) · [Clase 086 — Feature importance](../../classes/parte-1-machine-learning-clasico/086-feature-importance/README.md)

**Términos asociados:** [Gini](g.md#t-gini) · [Entropía (information gain)](e.md#t-entropiainformationgain) · [Impureza](i.md#t-impureza) · [CART (Classification And Regression Trees)](c.md#t-cartclassificationandregressiontrees)

**Contenidos asociados:** `DecisionTreeClassifier` API; Algoritmo CART; Criterio Gini vs Entropy; Visualización: `plot_tree` y Graphviz; Interpretación de nodos; Decision boundary axis-aligned

**Fuentes de la clase 080:**

- Géron, **cap. 6** — *Decision Trees*, secciones *Training and Visualizing* y *Making Predictions*.
- [sklearn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [`DecisionTreeClassifier` API](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeClassifier.html)
- [Graphviz](https://graphviz.org/) — para `export_graphviz` + `dot`.

<a id="t-imputacion"></a>

## Imputación

Reemplazar missing con un valor estimado. Estrategias: media/mediana/moda global, por grupo (`groupby.transform`), forward-fill (series temporales), KNN, regresión, MICE.

Muchos algoritmos no aceptan huecos y borrar filas puede desperdiciar información o sesgar la muestra. Imputar completa esos lugares con estimaciones: un estadístico global, uno por grupo, el último valor en series temporales o un modelo basado en otras variables. Los métodos simples son transparentes pero reducen la variabilidad. En modelado, el imputador se ajusta solo con entrenamiento y luego se aplica a validación y prueba.

**Ejemplo:** Completar el precio faltante con la mediana de productos de la misma categoría.

**Cuidado:** Calcular la media con todos los datos antes de partirlos filtra información de prueba.

**Clases:** [Clase 025 — Pandas: datos faltantes](../../classes/parte-0-prerrequisitos/025-pandas-datos-faltantes/README.md)

**Términos asociados:** [Imputar](i.md#t-imputar) · [`SimpleImputer`](s.md#t-simpleimputer) · [Imputación multivariada](i.md#t-imputacionmultivariada) · [`was_missing` flag](w.md#t-wasmissingflag) · [Leakage](l.md#t-leakage)

**Contenidos asociados:** Tipos de missing en pandas: NaN, None, NaT, pd.NA; Detección: `isna`, `notna`, `isna().sum()`; `dropna`: how='any'/'all', thresh, subset; `fillna`: escalar, dict, ffill, bfill, interpolate; Dtypes nullable: Int64, Float64, boolean; `was_missing` como feature

**Fuentes de la clase 025:**

- VanderPlas, **cap. 3** § 3.5.
- [pandas — Missing data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/missing_data.html)
- [pandas nullable Integer dtypes](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/integer_na.html)

<a id="t-imputacionmultivariada"></a>

## Imputación multivariada

Rellenar usando también las demás columnas.

Estima cada valor faltante apoyándose en las otras columnas. Puede buscar filas parecidas, como `KNNImputer`, o modelar iterativamente cada variable en función de las demás, en la línea de MICE. Conserva mejor las relaciones cuando las variables están asociadas, a cambio de más cómputo y complejidad. Ajustala solo con entrenamiento, dentro del pipeline, y compará su efecto con una imputación simple mediante validación.

**Ejemplo:** `IterativeImputer` requiere importar antes `enable_iterative_imputer` desde `sklearn.experimental`.

**Cuidado:** Una sola imputación no refleja la incertidumbre sobre el valor faltante, algo importante en inferencia.

**Clases:** [Clase 055 — Feature Engineering avanzado: target encoding + MICE imputation](../../classes/parte-1-machine-learning-clasico/055-feature-engineering-avanzado-target-encoding-mice/README.md)

**Términos asociados:** [Imputación univariada](i.md#t-imputacionunivariada) · [`SimpleImputer`](s.md#t-simpleimputer) · [`Pipeline` (sklearn)](p.md#t-pipelinesklearn)

**Fuentes de la clase 055:**

- Micci-Barreca (2001), *A Preprocessing Scheme for High-Cardinality Categorical Attributes*.
- Van Buuren (2018), *Flexible Imputation of Missing Data* (libro gratuito).
- [category_encoders docs](https://contrib.scikit-learn.org/category_encoders/).
- [`sklearn IterativeImputer`](https://scikit-learn.org/1.8/modules/generated/sklearn.impute.IterativeImputer.html).

<a id="t-imputacionunivariada"></a>

## Imputación univariada

Rellenar mirando solo la columna con el hueco.

Rellena los huecos de una columna usando únicamente sus propios valores, por ejemplo con la mediana, la moda o una constante. Es rápida, fácil de explicar y suficiente como primera referencia. Ignora lo que otras variables podrían sugerir sobre el dato ausente, y concentra valores en un mismo punto. Aprendé el estadístico solo en entrenamiento y considerá agregar un indicador de faltante.

**Ejemplo:** `SimpleImputer(strategy="most_frequent")`

**Cuidado:** Si la ausencia depende de algo relevante, rellenar así puede ocultar un patrón o introducir sesgo.

**Clases:** [Clase 055 — Feature Engineering avanzado: target encoding + MICE imputation](../../classes/parte-1-machine-learning-clasico/055-feature-engineering-avanzado-target-encoding-mice/README.md)

**Términos asociados:** [`SimpleImputer`](s.md#t-simpleimputer) · [Imputación multivariada](i.md#t-imputacionmultivariada) · [EDA](e.md#t-eda)

**Fuentes de la clase 055:**

- Micci-Barreca (2001), *A Preprocessing Scheme for High-Cardinality Categorical Attributes*.
- Van Buuren (2018), *Flexible Imputation of Missing Data* (libro gratuito).
- [category_encoders docs](https://contrib.scikit-learn.org/category_encoders/).
- [`sklearn IterativeImputer`](https://scikit-learn.org/1.8/modules/generated/sklearn.impute.IterativeImputer.html).

<a id="t-imputar"></a>

## Imputar

Rellenar un faltante con un valor estimado.

Es la acción de poner un valor estimado donde había un hueco, para poder seguir analizando o entrenando. En pandas se hace con fillna, ffill o transformaciones por grupo; en scikit-learn con imputadores que encajan en un pipeline. El valor elegido es una suposición, no una medición recuperada, así que conviene documentar el criterio y comprobar si cambia las conclusiones.

**Ejemplo:** Rellenar con la categoría Desconocido una columna de texto sin dato.

**Cuidado:** Rellenar todo con cero puede inventar un significado que el dato no tenía.

**Clases:** [Clase 025 — Pandas: datos faltantes](../../classes/parte-0-prerrequisitos/025-pandas-datos-faltantes/README.md) · [Clase 054 — Proyecto end-to-end: visión, datos, exploración, preparación](../../classes/parte-1-machine-learning-clasico/054-proyecto-end-to-end-vision-datos-exploracion-preparacion/README.md)

**Términos asociados:** [Imputación](i.md#t-imputacion) · [Dato faltante](d.md#t-datofaltante) · [Indicador](i.md#t-indicador) · [`SimpleImputer`](s.md#t-simpleimputer)

**Contenidos asociados:** Tipos de missing en pandas: NaN, None, NaT, pd.NA; Detección: `isna`, `notna`, `isna().sum()`; `dropna`: how='any'/'all', thresh, subset; `fillna`: escalar, dict, ffill, bfill, interpolate; Dtypes nullable: Int64, Float64, boolean; `was_missing` como feature

**Fuentes de la clase 025:**

- VanderPlas, **cap. 3** § 3.5.
- [pandas — Missing data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/missing_data.html)
- [pandas nullable Integer dtypes](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/integer_na.html)

<a id="t-inplaceout"></a>

## In-place (`out=`)

Escribir el resultado de una ufunc en un array existente, sin allocar memoria nueva: `np.multiply(a, 2, out=a)`. Útil con arrays grandes donde la copia temporal duplicaría la memoria pico.

Normalmente cada operación crea un array nuevo para el resultado. Con `out` le indicás a una ufunc dónde escribirlo, reutilizando memoria ya reservada. Ayuda con arrays grandes o cálculos repetidos. El destino debe tener forma y tipo compatibles, y si es el mismo array de entrada perdés los valores originales. Usalo cuando la memoria sea un problema comprobado; en otros casos, la versión simple es más clara.

**Ejemplo:** `np.add(a, 1, out=a)` actualiza `a` sin crear otro array para el resultado.

**Cuidado:** Intentar guardar decimales en un destino entero produce un error de conversión.

**Clases:** [Clase 015 — NumPy: ufuncs y vectorización](../../classes/parte-0-prerrequisitos/015-numpy-ufuncs-y-vectorizacion/README.md)

**Términos asociados:** [Ufunc (universal function)](u.md#t-ufuncuniversalfunction) · [Vista](v.md#t-vista) · [`dtype`](d.md#t-dtype)

**Contenidos asociados:** ¿Qué es una ufunc?; Ufuncs unarias y binarias; Operadores → ufuncs; `out=` para in-place; Trampas: overflow, NaN, inf, división por cero; `np.where(cond, a, b)`

**Fuentes de la clase 015:**

- VanderPlas, **cap. 2** § 2.3 *Computation on NumPy Arrays*.
- [NumPy ufuncs reference](https://numpy.org/doc/2.4/reference/ufuncs.html)

<a id="t-incertidumbre"></a>

## Incertidumbre

Cuánto varía la respuesta ante perturbaciones del modelo.

Una predicción sola no te dice cuánto confiar en ella. Una forma de estimarlo es perturbar el modelo y observar cuánto varía la respuesta: con MC Dropout dejás el dropout activo en inferencia, hacés varias pasadas y mirás la media y la dispersión. Mucha variación sugiere un caso donde el modelo está menos seguro, y puede servir para derivarlo a revisión humana. El costo es ejecutar la red varias veces por ejemplo.

**Cuidado:** Es una aproximación: poca dispersión no garantiza que la predicción sea correcta ni que esté calibrada.

**Clases:** [Clase 116 — Regularización: L1/L2, dropout, max-norm, MC dropout (+ Stochastic Depth, DropPath)](../../classes/parte-2-deep-learning/116-regularizacion-l1-l2-dropout-max-norm-mc-dropout/README.md)

**Términos asociados:** [Dropout](d.md#t-dropout) · [Calibración](c.md#t-calibracion) · [Inferencia](i.md#t-inferencia) · [Diversidad](d.md#t-diversidad)

**Fuentes de la clase 116:**

- Géron, **cap. 11** — *Regularization Using Dropout*.
- Srivastava et al. (2014), *Dropout*, JMLR.
- Gal & Ghahramani (2016), *Dropout as a Bayesian Approximation*, ICML — MC dropout.
- Huang et al. (2016), *Deep Networks with Stochastic Depth*, ECCV.
- Fan et al. (2020), *Reducing Transformer Depth on Demand with Structured Dropout (LayerDrop)*.
- [Keras — capas de regularización](https://keras.io/api/layers/regularization_layers/).

<a id="t-index"></a>

## `Index`

Estructura que etiqueta cada fila (o columna). Puede ser entero default (RangeIndex), strings, fechas (DatetimeIndex), o jerárquico (MultiIndex). Inmutable — para cambiarlo, `set_index`/`reset_index`.

Es el sistema de etiquetas que da identidad a filas y columnas. Permite buscar por nombre o fecha, alinear datos de distintas fuentes y organizar jerarquías. Por defecto es un rango de enteros, pero podés promover una columna con set_index y devolverla con reset_index. El objeto es inmutable, aunque podés reemplazarlo entero. Un buen index hace el código más legible y habilita selecciones por intervalo, por ejemplo sobre fechas.

**Ejemplo:** Al poner la fecha como index podés pedir con loc todas las filas de un mes.

**Cuidado:** Pandas permite etiquetas repetidas; si esperás unicidad, verificala con index.is_unique.

**Clases:** [Clase 022 — Pandas: Series y DataFrame](../../classes/parte-0-prerrequisitos/022-pandas-series-y-dataframe/README.md)

**Términos asociados:** [`Series`](s.md#t-series) · [`DataFrame`](d.md#t-dataframe) · [`MultiIndex`](m.md#t-multiindex) · [`DatetimeIndex`](d.md#t-datetimeindex) · [Etiqueta](e.md#t-etiqueta)

**Contenidos asociados:** Series = ndarray + index; DataFrame = dict de Series alineadas; Construcción desde 5 fuentes; `.loc` vs `.iloc` vs `[]`; Index labels vs posición; `info` y `describe` como first-look

**Fuentes de la clase 022:**

- VanderPlas, **cap. 3** §§ 3.1, 3.2.
- [pandas user guide — DataFrame](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/dsintro.html)
- [Palmer Penguins](https://github.com/allisonhorst/palmerpenguins)
- [Polars user guide](https://docs.pola.rs/)

<a id="t-indexar"></a>

## Indexar

Elegir una parte de la tabla.

Es elegir qué parte de los datos vas a leer o modificar. Podés hacerlo por nombre, por posición o por condición, y cada forma responde a una necesidad distinta: buscar un registro conocido, tomar los primeros casos o quedarte con los que cumplen un criterio. Pandas ofrece loc, iloc, at e iat para que la intención quede explícita. Escribir selecciones claras evita errores silenciosos y asignaciones que no se aplican.

**Ejemplo:** Pedir las filas de un país y solo la columna de población es indexar en dos dimensiones.

**Cuidado:** No confundas indexar, que es seleccionar, con definir el index de una tabla.

**Clases:** [Clase 023 — Pandas: indexación (loc, iloc, at, iat)](../../classes/parte-0-prerrequisitos/023-pandas-indexacion-loc-iloc-at-iat/README.md)

**Términos asociados:** [`.loc[fila, col]`](simbolos.md#t-locfilacol) · [`.iloc[fila, col]`](simbolos.md#t-ilocfilacol) · [Máscara booleana](m.md#t-mascarabooleana) · [Slicing](s.md#t-slicing)

**Contenidos asociados:** `[]` directo: shortcut con quirks; `.loc`: por label, slicing inclusivo; `.iloc`: por posición, slicing exclusivo (como Python); `.at` / `.iat`: single value; Mask + loc para filtros con asignación; Asignación encadenada: qué es y cómo evitarla

**Fuentes de la clase 023:**

- VanderPlas, **cap. 3** § 3.3.
- [pandas Indexing user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/indexing.html)
- [SettingWithCopyWarning explained](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/indexing.html#returning-a-view-versus-a-copy)

<a id="t-indexerchainingdfcondcolx"></a>

## Indexer chaining (`df[cond][col] = x`)

Encadenar dos `[]` operaciones de acceso. La asignación cae sobre un objeto intermedio; en pandas 3 nunca modifica el original. **Evítalo siempre**.

Ocurre al seleccionar en dos pasos y asignar sobre el segundo. El primer corchete devuelve un objeto intermedio, y la asignación modifica ese objeto en vez de la tabla original. En pandas 3, con Copy-on-Write, el original nunca cambia por esta vía; en versiones anteriores el resultado dependía del caso. La solución es expresar filas y columna en una única llamada a loc, que deja clara la intención.

**Ejemplo:** En lugar de filtrar y después elegir la columna para asignar, pasá la condición y el nombre de columna juntos a loc.

**Cuidado:** El encadenado puede esconderse en dos líneas: guardar un filtrado en una variable y asignarle valores no actualiza la tabla de origen.

**Clases:** [Clase 023 — Pandas: indexación (loc, iloc, at, iat)](../../classes/parte-0-prerrequisitos/023-pandas-indexacion-loc-iloc-at-iat/README.md)

**Términos asociados:** [`SettingWithCopyWarning`](s.md#t-settingwithcopywarning) · [`.loc[fila, col]`](simbolos.md#t-locfilacol) · [Vista](v.md#t-vista) · [Copia](c.md#t-copia)

**Contenidos asociados:** `[]` directo: shortcut con quirks; `.loc`: por label, slicing inclusivo; `.iloc`: por posición, slicing exclusivo (como Python); `.at` / `.iat`: single value; Mask + loc para filtros con asignación; Asignación encadenada: qué es y cómo evitarla

**Fuentes de la clase 023:**

- VanderPlas, **cap. 3** § 3.3.
- [pandas Indexing user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/indexing.html)
- [SettingWithCopyWarning explained](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/indexing.html#returning-a-view-versus-a-copy)

<a id="t-indicador"></a>

## Indicador

Columna que recuerda que el dato faltaba.

Es una columna adicional, de verdadero o falso, que deja registrado que un valor original no estaba. Sirve para no confundir después un dato imputado con uno medido y para que un modelo pueda usar la ausencia como señal. Se construye con isna antes de completar. Scikit-learn permite generarlo automáticamente al configurar el imputador con add_indicator. Así la decisión de rellenar queda visible y se puede revisar.

**Ejemplo:** Junto a la columna de ingreso rellenada, otra señala qué clientes no lo habían informado.

**Cuidado:** No confundirlo con indicator de merge, que informa de qué lado provino cada fila.

**Clases:** [Clase 025 — Pandas: datos faltantes](../../classes/parte-0-prerrequisitos/025-pandas-datos-faltantes/README.md)

**Términos asociados:** [`was_missing` flag](w.md#t-wasmissingflag) · [Imputar](i.md#t-imputar) · [`indicator=True`](i.md#t-indicatortrue)

**Contenidos asociados:** Tipos de missing en pandas: NaN, None, NaT, pd.NA; Detección: `isna`, `notna`, `isna().sum()`; `dropna`: how='any'/'all', thresh, subset; `fillna`: escalar, dict, ffill, bfill, interpolate; Dtypes nullable: Int64, Float64, boolean; `was_missing` como feature

**Fuentes de la clase 025:**

- VanderPlas, **cap. 3** § 3.5.
- [pandas — Missing data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/missing_data.html)
- [pandas nullable Integer dtypes](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/integer_na.html)

<a id="t-indicatortrue"></a>

## `indicator=True`

Añade columna `_merge` con `'left_only'`/`'right_only'`/`'both'`. Útil para auditar qué tipo de match tuvo cada fila.

Agrega al resultado de merge una columna llamada _merge que dice si cada fila vino solo de la izquierda, solo de la derecha o de ambas. Convierte una unión en una auditoría: contando esos valores sabés cuántas claves coincidieron y cuáles quedaron sin pareja. Es especialmente informativo con uniones externas. Una vez revisado, podés filtrar por la columna y luego eliminarla.

**Ejemplo:** Filtrar las filas marcadas left_only muestra los pedidos cuyo cliente no existe en el maestro.

**Cuidado:** Con inner join todas las filas dicen both, así que no revela lo que se descartó.

**Clases:** [Clase 027 — Pandas: concat, merge, join](../../classes/parte-0-prerrequisitos/027-pandas-concat-merge-join/README.md)

**Términos asociados:** [OUTER JOIN](o.md#t-outerjoin) · [Huérfano](h.md#t-huerfano) · [`merge` (SQL-style join)](m.md#t-mergesqlstylejoin) · [`validate`](v.md#t-validate)

**Contenidos asociados:** `concat` axis=0 (filas) vs axis=1 (columnas); `merge` how='inner'/'left'/'right'/'outer'; `on` vs `left_on`/`right_on`; `validate` para evitar duplicación; `indicator=True` para auditar; `df.join` por index

**Fuentes de la clase 027:**

- VanderPlas, **cap. 3** §§ 3.7-3.8.
- [pandas Merge user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/merging.html)

<a id="t-indice"></a>

## Índice

La posición de un elemento, contando desde 0.

Es la dirección de un elemento dentro de una secuencia. Python empieza a contar en cero, así que el primero está en la posición 0 y el último en largo menos uno; los índices negativos cuentan desde el final. En matrices se indica uno por dimensión. Usalo cuando importa la posición; para elegir por una propiedad, filtrá con una condición.

**Ejemplo:** En `a = [10, 20, 30]`, `a[0]` es 10 y `a[-1]` es 30.

**Cuidado:** Pedir la posición igual al largo produce `IndexError`.

**Clases:** [Clase 018 — NumPy: boolean masks y fancy indexing](../../classes/parte-0-prerrequisitos/018-numpy-boolean-masks-y-fancy-indexing/README.md)

**Términos asociados:** [Slicing](s.md#t-slicing) · [Fancy indexing](f.md#t-fancyindexing) · [`argmin` / `argmax`](a.md#t-argminargmax)

**Contenidos asociados:** Comparaciones elementwise → arrays bool; `np.count_nonzero`, `np.sum` sobre bool; Combinar máscaras con `&`, `|`, `~`; Fancy indexing con array de índices; Vista vs copia; `np.where(cond)` (sin alternativas)

**Fuentes de la clase 018:**

- VanderPlas, **cap. 2** §§ 2.6, 2.7.
- [NumPy indexing user guide](https://numpy.org/doc/2.4/user/basics.indexing.html)

<a id="t-indiceaproximado"></a>

## Índice aproximado

Revisa una parte del catálogo a cambio de velocidad.

Acelera la búsqueda de vecinos revisando solo una parte del catálogo. Un índice IVF agrupa los vectores y consulta los grupos más cercanos; subir la cantidad revisada mejora el recall y cuesta tiempo. Conviene con catálogos grandes donde la búsqueda exacta es lenta. Acelerar no implica ahorrar memoria: para eso hace falta comprimir, por ejemplo con cuantización por productos. Compará siempre contra la búsqueda exacta.

**Ejemplo:** Revisar todos los grupos equivale a la búsqueda exacta.

**Cuidado:** La ganancia depende de la estructura de los vectores: medila con tus datos.

**Clases:** [Clase 222 — Librerías: LightFM, Implicit, Surprise](../../classes/parte-6-sistemas-de-recomendacion/222-librerias-lightfm-implicit-surprise/README.md)

**Términos asociados:** [Retrieval](r.md#t-retrieval) · [Vecino más cercano](v.md#t-vecinomascercano) · [Similitud coseno](s.md#t-similitudcoseno) · [Cuantización](c.md#t-cuantizacion)

**Contenidos asociados:** Surprise: explicit, didáctica; Implicit: ALS/BPR Cython; LightFM: CF + features; TF Recommenders + Spotlight; Spark `pyspark.ml.recommendation.ALS`; Vector DBs (FAISS, Milvus, Pinecone)

**Fuentes de la clase 222:**

- [Surprise docs](https://surprise.readthedocs.io/).
- [Implicit docs](https://implicit.readthedocs.io/) + [GitHub](https://github.com/benfred/implicit).
- [LightFM docs](https://making.lyst.com/lightfm/docs/home.html).
- [TensorFlow Recommenders](https://www.tensorflow.org/recommenders) — two-tower + ranking.
- [FAISS docs](https://github.com/facebookresearch/faiss) — vector similarity search.

<a id="t-inercia"></a>

## Inercia

Suma de las distancias al cuadrado de cada fila a su centroide.

La inercia es la suma de las distancias al cuadrado entre cada fila y el centroide de su grupo. Es la cantidad que K-Means intenta minimizar y mide cuán compactos quedaron los clusters. Sirve para comparar corridas con el mismo número de grupos y para el método del codo: graficás la inercia para varios k y buscás dónde la mejora se vuelve pequeña. Complementala con silhouette y con el criterio del problema.

**Cuidado:** Disminuye casi siempre al aumentar k, así que no elijas simplemente el valor con menor inercia.

**Clases:** [Clase 095 — Clustering K-Means: selección de K, MiniBatch](../../classes/parte-1-machine-learning-clasico/095-clustering-k-means-seleccion-de-k-mini-batch/README.md)

**Términos asociados:** [Centroide](c.md#t-centroide) · [Silhouette](s.md#t-silhouette) · [`n_init`](n.md#t-ninit) · [Cluster](c.md#t-cluster)

**Fuentes de la clase 095:**

- Géron, A. *Hands-On Machine Learning* (3ra ed.), cap. 9 — sección "K-Means".
- scikit-learn user guide: [Clustering — K-Means](https://scikit-learn.org/1.8/modules/clustering.html#k-means).
- Arthur, D. & Vassilvitskii, S. (2007). *k-means++: The Advantages of Careful Seeding*.
- Sculley, D. (2010). *Web-Scale K-Means Clustering* (paper original de MiniBatchKMeans).

<a id="t-infnan"></a>

## `inf` / `nan`

"Infinito" y "no es un número": resultados especiales de los decimales.

El cálculo con decimales necesita representar resultados que no son números corrientes. `inf` indica un infinito, positivo o negativo, y `nan` un resultado indefinido o faltante. En NumPy aparecen, con avisos, al dividir por cero, en lugar de detener el programa. Revisalos con `np.isfinite`, `np.isinf` o `np.isnan` antes de resumir datos, porque se propagan y distorsionan los resultados. Después decidí cómo tratarlos.

**Ejemplo:** En un array de floats, `1/0` da `inf` y `0/0` da `nan`.

**Cuidado:** `nan` es de tipo flotante: no cabe en un array entero.

**Clases:** [Clase 015 — NumPy: ufuncs y vectorización](../../classes/parte-0-prerrequisitos/015-numpy-ufuncs-y-vectorizacion/README.md)

**Términos asociados:** [Propagación de NaN](p.md#t-propagaciondenan) · [Variantes `nan*`](v.md#t-variantesnan) · [`dtype`](d.md#t-dtype)

**Contenidos asociados:** ¿Qué es una ufunc?; Ufuncs unarias y binarias; Operadores → ufuncs; `out=` para in-place; Trampas: overflow, NaN, inf, división por cero; `np.where(cond, a, b)`

**Fuentes de la clase 015:**

- VanderPlas, **cap. 2** § 2.3 *Computation on NumPy Arrays*.
- [NumPy ufuncs reference](https://numpy.org/doc/2.4/reference/ufuncs.html)

<a id="t-inferencia"></a>

## Inferencia

Usar el modelo ya entrenado para predecir.

Es la etapa de uso: los parámetros ya están fijos y el modelo recibe datos nuevos para producir predicciones. No hay cálculo de gradientes ni actualización de pesos, así que consume menos memoria y permite optimizaciones. Algunas capas cambian de comportamiento: Dropout se apaga y BatchNorm usa las estadísticas acumuladas en lugar de las del lote. La usás al evaluar y en producción, donde importan la latencia, el costo y que el preprocesamiento sea el mismo que al entrenar.

**Cuidado:** En PyTorch, model.eval() cambia el modo de las capas y torch.no_grad() desactiva el gradiente; son cosas distintas.

**Clases:** [Clase 110 — Batch Normalization, Layer Normalization](../../classes/parte-2-deep-learning/110-batch-normalization-layer-normalization/README.md)

**Términos asociados:** [Modo entrenamiento](m.md#t-modoentrenamiento) · [Estadísticas de BatchNorm](e.md#t-estadisticasdebatchnorm) · [Serving](s.md#t-serving) · [Train-serve skew](t.md#t-trainserveskew)

**Fuentes de la clase 110:**

- Géron, **cap. 11** — *Batch Normalization*.
- Ioffe & Szegedy (2015), *Batch Normalization*, ICML.
- Ba, Kiros & Hinton (2016), *Layer Normalization*.
- Wu & He (2018), *Group Normalization*, ECCV.
- Santurkar et al. (2018), *How Does Batch Normalization Help Optimization?*, NeurIPS — explicación moderna.

<a id="t-inicializacion"></a>

## Inicialización

Los valores con los que arrancan los pesos, antes de entrenar.

Son los valores con los que empiezan los pesos antes de entrenar. Importan porque si son iguales las neuronas aprenden lo mismo, y si su escala es inadecuada las señales y gradientes pueden apagarse o crecer a través de las capas. Glorot suele acompañar activaciones como tanh o sigmoide y He a ReLU y variantes. En general elegí según la activación; los frameworks permiten indicarlo por capa.

**Ejemplo:** En Keras podés usar kernel_initializer igual a he_normal en capas con ReLU.

**Cuidado:** Una buena inicialización ayuda pero no elimina todos los problemas de gradientes.

**Clases:** [Clase 108 — Inicialización (Glorot, He)](../../classes/parte-2-deep-learning/108-inicializacion-glorot-he/README.md)

**Términos asociados:** [Desvío estándar](d.md#t-desvioestandar) · [`fan_in`](f.md#t-fanin) · [`fan_out`](f.md#t-fanout) · [Activación](a.md#t-activacion)

**Fuentes de la clase 108:**

- Géron, **cap. 11** — *Glorot and He Initialization*.
- Glorot & Bengio (2010), *Understanding the difficulty of training deep feedforward neural networks*, AISTATS.
- He, Zhang, Ren & Sun (2015), *Delving Deep into Rectifiers*, ICCV — paper original de He init.
- [Keras initializers](https://keras.io/api/layers/initializers/).

<a id="t-inmutable"></a>

## Inmutable

Objeto que NO se puede modificar; cualquier 'modificación' produce un objeto nuevo (`int`, `float`, `str`, `tuple`, `frozenset`). Característica clave: suelen ser **hashables** y poder ser claves de dict o miembros de set (una tupla solo si todo su contenido es hashable).

Da seguridad: una vez creado, el valor no cambia bajo tus pies, por más lugares que lo compartan. Cuando parece que lo modificás, Python construye otro objeto y reasigna el nombre. Conviene para identificadores, claves y configuraciones que no deben alterarse. Tené presente que una tupla no permite reemplazar sus elementos, pero si contiene una lista, esa lista sigue pudiendo cambiar.

**Ejemplo:** `texto.upper()` devuelve una cadena nueva; la original queda igual.

**Cuidado:** Llamar un método de cadena y no guardar el resultado.

**Clases:** [Clase 006 — Python: tipos, estructuras, control de flujo](../../classes/parte-0-prerrequisitos/006-python-tipos-estructuras-control-de-flujo/README.md)

**Términos asociados:** [Mutable](m.md#t-mutable) · [Hashable](h.md#t-hashable) · [Objeto](o.md#t-objeto)

**Contenidos asociados:** Mutables vs inmutables; list, tuple, set, dict — cuándo cada uno; Iteración: for, enumerate, zip; Unpacking y starred expressions; Truthiness y operadores `and`/`or`; Default mutables: el clásico

**Fuentes de la clase 006:**

- [Python Tutorial — Data Structures](https://docs.python.org/3.12/tutorial/datastructures.html)
- Ramalho, *Fluent Python* 2e — cap. 1 *The Python Data Model*.
- [Python Tutorial — Control flow](https://docs.python.org/3.12/tutorial/controlflow.html)

<a id="t-innerjoin"></a>

## INNER JOIN

Solo filas presentes en AMBOS lados de la key. Si la key no matchea, se descarta. **Default** de `merge`.

Conserva únicamente las claves que aparecen en las dos tablas. Es apropiado cuando una fila sin información del otro lado no sirve para el análisis. Tiene el riesgo de descartar datos en silencio: una diferencia de tipo, espacios o mayúsculas en la clave hace que no coincida. Compará el número de filas antes y después, o probá primero una unión externa con indicator para ver qué quedaría afuera.

**Ejemplo:** Cruzar inscripciones con pagos y quedarte solo con quienes figuran en ambos.

**Cuidado:** No garantiza que haya igual o menos filas: con claves duplicadas el resultado puede crecer.

**Clases:** [Clase 027 — Pandas: concat, merge, join](../../classes/parte-0-prerrequisitos/027-pandas-concat-merge-join/README.md)

**Términos asociados:** [LEFT JOIN](l.md#t-leftjoin) · [OUTER JOIN](o.md#t-outerjoin) · [`merge` (SQL-style join)](m.md#t-mergesqlstylejoin) · [Clave](c.md#t-clave)

**Contenidos asociados:** `concat` axis=0 (filas) vs axis=1 (columnas); `merge` how='inner'/'left'/'right'/'outer'; `on` vs `left_on`/`right_on`; `validate` para evitar duplicación; `indicator=True` para auditar; `df.join` por index

**Fuentes de la clase 027:**

- VanderPlas, **cap. 3** §§ 3.7-3.8.
- [pandas Merge user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/merging.html)

<a id="t-inputids"></a>

## `input_ids`

Los números que recibe el modelo.

Es el nombre habitual del tensor con los identificadores de tokens que recibe un modelo de la librería Transformers. Cada número es un índice en el vocabulario y se transforma internamente en un embedding. Tiene forma de lote por largo de secuencia, así que las frases cortas se rellenan y las largas pueden truncarse. Normalmente lo genera el tokenizer; revisarlo decodificado ayuda a depurar.

**Cuidado:** El valor numérico no tiene orden ni magnitud con significado: es solo un índice.

**Clases:** [Clase 145 — Hugging Face Transformers (uso práctico)](../../classes/parte-2-deep-learning/145-hugging-face-transformers-uso-practico/README.md)

**Términos asociados:** [Tokenizer](t.md#t-tokenizer) · [Token](t.md#t-token) · [`attention_mask`](a.md#t-attentionmask) · [Embedding](e.md#t-embedding)

**Fuentes de la clase 145:**

- [Hugging Face Transformers docs](https://huggingface.co/docs/transformers/v5.15.1/en/).
- [Hugging Face course](https://huggingface.co/learn/nlp-course) — el mejor recurso gratuito para empezar.
- Wolf et al. (2020), *Transformers: State-of-the-Art Natural Language Processing*, EMNLP demo.

<a id="t-instancebasedlearning"></a>

## Instance-based learning

El sistema "memoriza" las instancias de entrenamiento y generaliza comparando una nueva instancia con las vistas, vía una **medida de similitud**. Ejemplo canónico: KNN. No hay parámetros aprendidos — el "modelo" es el propio dataset.

Es una forma de generalizar comparando el caso nuevo con ejemplos guardados. En lugar de ajustar una fórmula, el sistema conserva los datos y responde según los más parecidos, de acuerdo con una medida de similitud; KNN es el ejemplo clásico. Se adapta a formas irregulares y es fácil de explicar mostrando vecinos. A cambio, la predicción puede ser costosa y necesita memoria. Suele funcionar mejor con pocas dimensiones y variables en escalas comparables.

**Ejemplo:** Estimar el precio de una casa promediando las más parecidas.

**Cuidado:** Hay hiperparámetros que elegir, como la cantidad de vecinos, aunque no haya coeficientes aprendidos.

**Clases:** [Clase 050 — Panorama del ML: tipos, batch vs online, instance vs model-based](../../classes/parte-1-machine-learning-clasico/050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md)

**Términos asociados:** [Model-based learning](m.md#t-modelbasedlearning) · [`StandardScaler`](s.md#t-standardscaler) · [Capacidad](c.md#t-capacidad)

**Contenidos asociados:** Qué es ML (Samuel 1959, Mitchell 1997); Aprendizaje supervisado; Aprendizaje no supervisado; Semi-supervisado y auto-supervisado; Aprendizaje por refuerzo; Batch vs online learning; Instance-based vs model-based

**Fuentes de la clase 050:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed., O'Reilly, 2022), **cap. 1** — *The Machine Learning Landscape*.
- [scikit-learn User Guide — Supervised learning](https://scikit-learn.org/1.8/supervised_learning.html)
- [scikit-learn User Guide — Unsupervised learning](https://scikit-learn.org/1.8/unsupervised_learning.html)
- [scikit-learn — Scaling strategies (out-of-core)](https://scikit-learn.org/1.8/computing/scaling_strategies.html) — base teórica de `partial_fit`.
- Mitchell, T. *Machine Learning* (McGraw-Hill, 1997) — definición clásica de aprendizaje (T, P, E).
- [Distill — *A visual exploration of Gaussian Processes*](https://distill.pub/2019/visual-exploration-gaussian-processes/) — bonus para entender model-based no paramétrico.

<a id="t-instancia"></a>

## Instancia

Un objeto concreto creado con ese molde.

Es cada ejemplar concreto que creás a partir de una clase. Comparte con los demás los métodos definidos, pero tiene su propio estado en sus atributos. Se crea llamando a la clase como si fuera una función. Pensá la clase como un formulario en blanco y cada instancia como un formulario completado. Podés comprobar si un objeto corresponde a una clase o a una subclase con `isinstance`.

**Ejemplo:** `ana = Alumno("Ana")` crea una instancia de `Alumno`.

**Cuidado:** Escribir `ana = Alumno` sin paréntesis guarda la clase, no crea un objeto.

**Clases:** [Clase 010 — OOP básico, dataclasses, herencia](../../classes/parte-0-prerrequisitos/010-oop-basico-dataclasses-herencia/README.md) · [Clase 050 — Panorama del ML: tipos, batch vs online, instance vs model-based](../../classes/parte-1-machine-learning-clasico/050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md) · [Clase 201 — Serverless ML: AWS Lambda, GCP Cloud Functions](../../classes/parte-4-mlops/201-serverless-ml-aws-lambda-gcp-cloud-functions/README.md)

**Términos asociados:** [Clase](c.md#t-clase) · [Objeto](o.md#t-objeto) · [Atributo](a.md#t-atributo) · [Clase / instancia](c.md#t-claseinstancia)

**Contenidos asociados:** Clase mínima: `__init__` + atributos + métodos; `@dataclass(frozen=True)`; Herencia + `super()`; Composición > herencia; Métodos dunder; `dataclass` vs `NamedTuple` vs `TypedDict`

**Fuentes de la clase 010:**

- Ramalho, *Fluent Python* 2e — caps. 5, 11, 14.
- [`dataclasses` docs](https://docs.python.org/3.12/library/dataclasses.html)
- [Python Tutorial — Classes](https://docs.python.org/3.12/tutorial/classes.html)

<a id="t-instrumento"></a>

## Instrumento

Algo que empuja a `T`, no toca `Y` por otro lado y no comparte causas con `Y` (tampoco las no observadas).

Es una variable que empuja al tratamiento, que solo afecta al resultado a través de él y que además es independiente de los confounders no observados. Permite estimar un efecto causal cuando no podés controlar todo, por ejemplo con mínimos cuadrados en dos etapas. Buscalo en sorteos, incentivos asignados al azar o cambios de reglas. Justificá cada supuesto con conocimiento del contexto.

**Cuidado:** La exclusión y la independencia no se prueban solo con datos, y un instrumento débil da estimaciones inestables.

**Clases:** [Clase 188 — Inferencia causal: DAGs, confounders, instrumentos](../../classes/parte-3-estadistica-inferencial/188-inferencia-causal-dags-confounders-instrumentos/README.md)

**Términos asociados:** [Confounder](c.md#t-confounder) · [Tratamiento (`T`)](t.md#t-tratamientot) · [DAG](d.md#t-dag)

**Fuentes de la clase 188:**

- Pearl, J. (2018), *The Book of Why* — intuición sin matemática pesada.
- Pearl, J., Glymour, M. & Jewell, N. (2016), *Causal Inference in Statistics: A Primer* — el libro técnico corto.
- Hernán, M. & Robins, J. (2024), *Causal Inference: What If*. [Libro gratuito](https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/).
- Chernozhukov et al. (2018), *Double/Debiased Machine Learning for Treatment and Structural Parameters*, Econometrics Journal.
- [doubleml docs](https://docs.doubleml.org/) (Python + R).
- [EconML docs](https://econml.azurewebsites.net/) — Microsoft Research.
- [DoWhy](https://www.pywhy.org/dowhy/) — framework de identificación + estimación + refutación.

<a id="t-interaccion"></a>

## Interacción

El efecto de un factor cambia según el otro.

Hay interacción cuando el efecto de un factor cambia según el nivel de otro. Se estudia con diseños factoriales, que cruzan los niveles, y se visualiza como líneas de medias que no son paralelas. Importa porque un efecto promedio puede ocultar que algo ayuda en un grupo y perjudica en otro. Si es relevante, interpretá los efectos nivel por nivel.

**Ejemplo:** Una promoción que funciona en la aplicación móvil pero no en la web.

**Cuidado:** Detectarla suele requerir más datos que un efecto principal, y su presencia puede depender de la escala de medición.

**Clases:** [Clase 179 — ANOVA (one-way, two-way)](../../classes/parte-3-estadistica-inferencial/179-anova-one-way-two-way/README.md) · [Clase 187 — Diseño experimental](../../classes/parte-3-estadistica-inferencial/187-diseno-experimental/README.md)

**Términos asociados:** [Factor](f.md#t-factor) · [`F`](f.md#t-f) · [Aliasing](a.md#t-aliasing) · [CATE](c.md#t-cate)

**Fuentes de la clase 179:**

- ISLP, **cap. 13** — sección sobre ANOVA y multiple testing.
- Bruce & Bruce, **cap. 3** — sección *ANOVA*.
- Welch, B.L. (1951), *On the comparison of several mean values: an alternative approach*, Biometrika.
- [`scipy.stats.f_oneway`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f_oneway.html), [`pingouin.welch_anova`](https://pingouin-stats.org/generated/pingouin.welch_anova.html), [`pingouin.pairwise_tukey`](https://pingouin-stats.org/generated/pingouin.pairwise_tukey.html).
- [statsmodels — ANOVA](https://www.statsmodels.org/v0.14.6/anova.html) (para Type II/III SS y modelos mixtos).

<a id="t-interactiononlytrue"></a>

## `interaction_only=True`

Genera solo productos cruzados entre features distintas, sin potencias (`x₁², x₂²` quedan fuera). Útil cuando el efecto no lineal viene de interacciones, no de curvatura individual.

Sirve cuando sospechás que el efecto de una variable depende de otra, pero no querés agregar potencias. Con esta opción el transformador genera productos de variables distintas y omite cuadrados o cubos de una sola. Reduce la cantidad de columnas respecto de la expansión completa y facilita leer las interacciones. No capta la curvatura propia de una variable; si los residuos la muestran, necesitás sus potencias u otra transformación.

**Clases:** [Clase 071 — Regresión polinomial](../../classes/parte-1-machine-learning-clasico/071-regresion-polinomial/README.md)

**Términos asociados:** [Término de interacción](t.md#t-terminodeinteraccion) · [`PolynomialFeatures`](p.md#t-polynomialfeatures) · [Explosión combinatoria](e.md#t-explosioncombinatoria)

**Contenidos asociados:** Modelo lineal sobre features no lineales; `PolynomialFeatures(degree, include_bias, interaction_only)`; Combinatoria de features: `C(n+d, d)`; Overfitting con grado alto; Validación con train/test split; Interaction-only vs full polynomial

**Fuentes de la clase 071:**

- Géron, **cap. 4** § *Polynomial Regression* y § *Learning Curves*.
- [sklearn `PolynomialFeatures`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.PolynomialFeatures.html)
- [sklearn user guide § Polynomial regression](https://scikit-learn.org/1.8/modules/linear_model.html#polynomial-regression-extending-linear-models-with-basis-functions)

<a id="t-intercepto"></a>

## Intercepto (`θ₀`)

Valor predicho cuando todas las features valen 0.

Fija el punto de partida de la recta o hiperplano: la predicción cuando todas las variables son cero. Se aprende junto con los demás parámetros y permite desplazar el ajuste hacia arriba o abajo. Interpretalo solo si ese punto tiene sentido en tus datos; una casa de superficie cero, por ejemplo, queda fuera del rango observado. Si centrás las variables, pasa a representar la predicción en sus valores medios.

**Clases:** [Clase 069 — Regresión lineal: ecuación normal vs gradient descent](../../classes/parte-1-machine-learning-clasico/069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md)

**Términos asociados:** [Pendiente (`θ₁`)](p.md#t-pendiente) · [`fit_intercept=True`](f.md#t-fitintercepttrue) · [Hipótesis lineal](h.md#t-hipotesislineal)

**Contenidos asociados:** Hipótesis lineal y notación vectorial; MSE como función de costo; Ecuación normal (forma cerrada); Pseudoinversa SVD; Gradient descent (intuición); Complejidad computacional

**Fuentes de la clase 069:**

- Géron, **cap. 4** § *Linear Regression*, *The Normal Equation*, *Computational Complexity*.
- [sklearn LinearRegression](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LinearRegression.html)
- [NumPy `linalg.pinv`](https://numpy.org/doc/2.4/reference/generated/numpy.linalg.pinv.html)
- [Wikipedia — Moore-Penrose pseudoinverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse)

<a id="t-interprete"></a>

## Intérprete

El programa `python` que lee tu código y lo ejecuta.

La computadora no entiende directamente tu archivo `.py`: necesita un programa que lo lea y haga lo que dice. Ese es el intérprete, que traduce el código a instrucciones internas y las ejecuta en orden. Podés tener varios instalados, cada uno con sus propios paquetes, y eso explica muchos errores de importación. Conviene saber siempre cuál estás usando, sobre todo al combinar terminal, editor y notebooks, que pueden elegir intérpretes diferentes.

**Ejemplo:** `import sys; print(sys.executable)` muestra la ruta del intérprete que está corriendo tu código.

**Cuidado:** Pensar que instalar un paquete lo deja disponible para todos los intérpretes de la máquina.

**Clases:** [Clase 001 — Instalación de Python 3.12+ y entornos virtuales (venv, uv, conda)](../../classes/parte-0-prerrequisitos/001-instalacion-de-python-3-12-y-entornos-virtuales-venv-uv-conda/README.md) · [Clase 005 — VS Code / Cursor para Python y Jupyter](../../classes/parte-0-prerrequisitos/005-vs-code-cursor-para-python-y-jupyter/README.md) · [Clase 169 — TF Lite (mobile/embedded)](../../classes/parte-2-deep-learning/169-tf-lite-mobile-embedded/README.md)

**Términos asociados:** [Intérprete Python](i.md#t-interpretepython) · [Entorno virtual (venv)](e.md#t-entornovirtualvenv) · [Kernel](k.md#t-kernel)

**Contenidos asociados:** Qué es Python "del sistema" y por qué no tocarlo; Instaladores oficiales vs. `pyenv` / `mise`; `venv` (stdlib); `uv` (Astral); `conda` / `mamba`; `requirements.txt` vs `pyproject.toml` vs `environment.yml`; El bug más común: "pip install funciona pero `import` falla"

**Fuentes de la clase 001:**

- VanderPlas, *Python Data Science Handbook*, **Preface § "Installation Considerations"**.
- [PEP 405](https://peps.python.org/pep-0405/) — `venv` (especificación oficial).
- [Astral uv — Getting started](https://docs.astral.sh/uv/getting-started/).
- [Conda vs pip vs venv](https://www.anaconda.com/blog/understanding-conda-and-pip) — comparación oficial.

<a id="t-interpretepython"></a>

## Intérprete Python

Ejecutable concreto (`/path/to/.venv/bin/python`). VS Code recuerda **uno por workspace**. Es el origen del 90% de los "funciona en mi máquina" entre IDE y terminal.

El editor necesita saber qué ejecutable concreto usar para correr, depurar y analizar tu código, porque de él dependen la versión de Python y los paquetes visibles. En VS Code lo elegís con el comando de selección de intérprete; lo normal es el del entorno virtual del proyecto. Revisalo ante imports marcados como faltantes o diferencias entre lo que pasa en el editor y en la terminal.

**Ejemplo:** Seleccionás el Python dentro de `.venv` y desaparece el aviso de que `pandas` no existe.

**Cuidado:** Cambiar el intérprete y seguir usando una terminal abierta antes, con otro entorno activo.

**Clases:** [Clase 005 — VS Code / Cursor para Python y Jupyter](../../classes/parte-0-prerrequisitos/005-vs-code-cursor-para-python-y-jupyter/README.md)

**Términos asociados:** [Intérprete](i.md#t-interprete) · [Entorno virtual (venv)](e.md#t-entornovirtualvenv) · [Workspace](w.md#t-workspace) · [Kernel](k.md#t-kernel)

**Contenidos asociados:** Selección de intérprete por workspace; Debugger gráfico vs `print`; Notebooks nativos en VS Code; ruff = linter + formatter en uno; Tests integrados (`pytest`); Extensiones esenciales; Cursor: cuándo sí

**Fuentes de la clase 005:**

- [VS Code Python docs](https://code.visualstudio.com/docs/python/python-tutorial)
- [VS Code Jupyter docs](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)
- [ruff docs](https://docs.astral.sh/ruff/)
- [Cursor docs](https://docs.cursor.com/)

<a id="t-invariancia"></a>

## Invariancia

La salida no cambia aunque la entrada cambie un poco.

Una buena clasificación no debería cambiar porque el objeto se movió unos píxeles. La invariancia es esa propiedad: la salida se mantiene ante ciertas transformaciones de la entrada. El pooling aporta una tolerancia local a desplazamientos y la augmentation ayuda a aprenderla para rotaciones, recortes o cambios de luz. Decidí cuáles te interesan según la tarea, porque algunas transformaciones sí cambian la respuesta correcta.

**Cuidado:** La convolución es más bien equivariante a traslaciones; la invariancia de la red es solo aproximada. Voltear un dígito puede cambiar su significado.

**Clases:** [Clase 129 — Pooling](../../classes/parte-2-deep-learning/129-pooling/README.md)

**Términos asociados:** [Pooling](p.md#t-pooling) · [Augmentation](a.md#t-augmentation) · [Max pooling](m.md#t-maxpooling)

**Fuentes de la clase 129:**

- Géron, **cap. 14** — *Pooling Layers*.
- [Keras MaxPooling2D](https://keras.io/api/layers/pooling_layers/max_pooling2d/).
- Springenberg et al. (2015), *Striving for Simplicity: The All Convolutional Net* — argumenta eliminar pool intermedio.

<a id="t-invarianzainv"></a>

## Invarianza (INV)

Un cambio irrelevante no debe cambiar la salida.

Comprueba que el modelo no reaccione a lo que no debería. Tomás un ejemplo, cambiás una sola cosa irrelevante para la decisión y exigís que la salida se mantenga. No necesitás saber la respuesta correcta, porque comparás el modelo consigo mismo. Es útil para nombres, errores de tipeo o atributos sensibles. La perturbación tiene que ser realista y de verdad irrelevante.

**Ejemplo:** Cambiar solo el nombre de la persona no debería cambiar la aprobación de un crédito.

**Cuidado:** Pasarla no descarta que otras variables actúen como proxy del atributo.

**Clases:** [Clase 207 — Testing de modelos: invariance + behavioral tests](../../classes/parte-4-mlops/207-testing-de-modelos-invariance-behavioral-tests/README.md)

**Términos asociados:** [MFT](m.md#t-mft) · [Direccional (DIR)](d.md#t-direccionaldir) · [Proxy](p.md#t-proxy) · [Tasa de falla](t.md#t-tasadefalla)

**Contenidos asociados:** Accuracy ≠ corrección — los 3 tipos de test; Invariance tests; Directional tests; MFT (Minimum Functionality); Slice-based testing; Integración con CI

**Fuentes de la clase 207:**

- Ribeiro, M. et al. *Beyond Accuracy: Behavioral Testing of NLP Models with CheckList* (ACL 2020) — el paper que estableció el vocabulario.
- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 9** — *Continual Learning and Test in Production*.
- [Deepchecks docs](https://docs.deepchecks.com/) — suites para tabular/vision/NLP.
- [CheckList GitHub](https://github.com/marcotcr/checklist) — framework de Ribeiro.
- [promptfoo](https://www.promptfoo.dev/) / [LangSmith](https://www.langchain.com/langsmith) — equivalente para LLMs.

<a id="t-inversa"></a>

## Inversa

La matriz que deshace la multiplicación por otra.

Permite deshacer una transformación lineal: si A multiplicada por x da b, la inversa de A aplicada a b recupera x. El producto de una matriz por su inversa da la identidad. Solo existe para matrices cuadradas cuyas columnas no sean redundantes entre sí. En la práctica casi nunca conviene calcularla para resolver un sistema: np.linalg.solve es más estable y directo. La inversa queda para cuando realmente necesitás la matriz en sí.

**Cuidado:** Una matriz singular no tiene inversa, y una mal condicionada puede devolver un resultado numéricamente poco confiable sin avisarte.

**Clases:** [Clase 020 — NumPy: álgebra lineal con numpy.linalg](../../classes/parte-0-prerrequisitos/020-numpy-algebra-lineal-con-numpy-linalg/README.md)

**Términos asociados:** [Matriz](m.md#t-matriz) · [`np.linalg.solve(A, b)`](n.md#t-nplinalgsolveab) · [Número de condición (`cond`)](n.md#t-numerodecondicioncond) · [Pseudoinversa de Moore-Penrose ($X^+$)](p.md#t-pseudoinversademoorepenrosex)

**Contenidos asociados:** `@` operador (PEP 465): multiplicación matricial; Producto punto vs producto matricial; Resolver sistemas: `solve` vs `inv`; Norma, det, rank, trace; SVD — la factorización universal; Eigen

**Fuentes de la clase 020:**

- VanderPlas cap. 2 (overview NumPy).
- [`numpy.linalg` reference](https://numpy.org/doc/2.4/reference/routines.linalg.html)
- [PEP 465 — `@` operator](https://peps.python.org/pep-0465/)
- Trefethen & Bau, *Numerical Linear Algebra* (1997) — fondo matemático.

<a id="t-iou"></a>

## IoU

Cuánto se superponen dos regiones, de 0 a 1.

Mide cuánto coinciden dos regiones: divide el área de su intersección por el área de su unión. Vale cero si no se tocan y uno si son idénticas. En detección sirve para decidir si una caja predicha acierta a una real según un umbral, y dentro de NMS para identificar cajas repetidas. También se usa con máscaras de segmentación. El umbral elegido cambia las métricas, así que informalo.

**Ejemplo:** Dos cajas iguales tienen IoU uno; dos separadas, cero.

**Clases:** [Clase 132 — Localización, detección, segmentación (+ DETR, Segment Anything, YOLOv11)](../../classes/parte-2-deep-learning/132-localizacion-deteccion-yolo-faster-r-cnn-segmentacion-semantica/README.md)

**Términos asociados:** [Bounding box](b.md#t-boundingbox) · [NMS](n.md#t-nms) · [AP y mAP](a.md#t-apymap) · [Precisión / recall](p.md#t-precisionrecall)

**Fuentes de la clase 132:**

- Géron, **cap. 14** — *Object Detection* y *Semantic Segmentation*.
- Carion et al. (2020), *End-to-End Object Detection with Transformers (DETR)*, ECCV.
- Kirillov et al. (2023), *Segment Anything*, ICCV.
- Ravi et al. (2024), *SAM 2: Segment Anything in Images and Videos*, Meta.
- [Ultralytics YOLOv11 docs](https://docs.ultralytics.com/).
- [Segment Anything project](https://segment-anything.com/).

<a id="t-iqr"></a>

## IQR

Q3 menos Q1: el ancho de la mitad central de los datos.

El rango intercuartílico mide la amplitud de la mitad central de los datos, restando el primer cuartil al tercero. Es una medida de dispersión resistente a valores extremos, útil en distribuciones asimétricas. También se usa en la regla habitual de atípicos: marcar lo que queda a más de una vez y media ese rango por fuera de la caja. Es una convención de exploración.

**Ejemplo:** En un boxplot, el IQR es el largo de la caja.

**Cuidado:** Un IQR igual a cero puede aparecer cuando un mismo valor se repite mucho, y entonces la regla marca demasiado.

**Clases:** [Clase 036 — Matplotlib: line, scatter, bar, histogram, boxplot](../../classes/parte-0-prerrequisitos/036-matplotlib-line-scatter-bar-histogram-boxplot/README.md)

**Términos asociados:** [Cuartil](c.md#t-cuartil) · [Boxplot](b.md#t-boxplot) · [Outlier](o.md#t-outlier) · [Desviación estándar](d.md#t-desviacionestandar)

**Contenidos asociados:** Line: tendencias y series temporales; Scatter: relación entre dos variables; Bar y barh: categóricas; Histogram: distribución de una continua; Boxplot: distribución resumida + outliers; Errorbar y fill_between

**Fuentes de la clase 036:**

- VanderPlas, **cap. 4** §§ 4.2-4.5.
- [matplotlib gallery](https://matplotlib.org/3.10.8/gallery/index.html)

<a id="t-iso3"></a>

## ISO-3

Código de tres letras de un país: `CHL`, `ESP`.

Los nombres de países se escriben de muchas maneras, con tildes, abreviaturas o en distintos idiomas, y eso rompe los cruces entre tablas. El código de tres letras de la norma ISO 3166 da un identificador estable y único. Plotly lo usa para saber qué país pintar en un choropleth. Conviene guardarlo como columna desde el principio y usarlo como clave en las uniones. Si tus datos solo traen nombres, armá una tabla de equivalencias y revisá los que no encuentren pareja.

**Ejemplo:** `px.choropleth(df, locations="codigo", locationmode="ISO-3", color="valor")`

**Cuidado:** No lo confundas con el código de dos letras.

**Clases:** [Clase 042 — Visualización geográfica (Plotly / folium)](../../classes/parte-0-prerrequisitos/042-visualizacion-geografica-plotly-folium/README.md)

**Términos asociados:** [Choropleth](c.md#t-choropleth) · [plotly geo](p.md#t-plotlygeo) · [GeoJSON](g.md#t-geojson)

**Contenidos asociados:** Sistemas de coordenadas: lat/lng; folium: mapa + markers + popups; folium choropleth con GeoJSON; plotly choropleth y scatter_geo; Tile providers (OSM, CartoDB); Cuándo geopandas

**Fuentes de la clase 042:**

- [folium docs](https://python-visualization.github.io/folium/)
- [plotly choropleth docs](https://plotly.com/python/choropleth-maps/)
- [Natural Earth GeoJSON](https://datahub.io/core/geo-countries)

<a id="t-isolationforest"></a>

## Isolation Forest

Ensemble de árboles que aíslan puntos eligiendo features y splits al azar. Las anomalías quedan aisladas con **menos splits** (path corto). Escala bien a alta dimensión y N grande. Default recomendado.

Isolation Forest detecta anomalías aprovechando que son más fáciles de separar del resto. Construye muchos árboles eligiendo columnas y umbrales al azar, y mide cuántos cortes hacen falta para dejar sola cada observación: los caminos cortos indican rareza. No necesita calcular distancias entre todos los puntos y escala bien. Es una buena primera opción en datos tabulares grandes; usá su puntaje para priorizar revisiones.

**Cuidado:** Los cortes por un solo eje pueden pasar por alto anomalías que dependen de combinaciones, y contamination fija el umbral, no descubre la proporción real.

**Clases:** [Clase 099 — Detección de anomalías: Isolation Forest, LOF, One-Class SVM](../../classes/parte-1-machine-learning-clasico/099-deteccion-de-anomalias-isolation-forest-lof-one-class-svm/README.md)

**Términos asociados:** [`contamination`](c.md#t-contamination) · [`score_samples(X)`](s.md#t-scoresamplesx) · [Anomaly / outlier detection](a.md#t-anomalyoutlierdetection) · [Extra Trees](e.md#t-extratrees)

**Contenidos asociados:** Outlier vs novelty detection; Isolation Forest; Local Outlier Factor (LOF); One-Class SVM; Elliptic Envelope; `score_samples` y umbrales; Evaluación sin labels

**Fuentes de la clase 099:**

- Géron, **cap. 9** § *Anomaly Detection*.
- [sklearn — Novelty and Outlier Detection](https://scikit-learn.org/1.8/modules/outlier_detection.html)
- [sklearn — IsolationForest](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.IsolationForest.html)
- [sklearn — LocalOutlierFactor](https://scikit-learn.org/1.8/modules/generated/sklearn.neighbors.LocalOutlierFactor.html)
- Liu, Ting & Zhou (2008), *Isolation Forest*, ICDM.

<a id="t-itemfrio"></a>

## Ítem frío

Ítem sin interacciones en entrenamiento.

Es un ítem que no tiene interacciones en los datos de entrenamiento, como un producto recién publicado. Para el filtrado colaborativo no hay señal: no tiene vecinos ni un vector aprendido útil. Se puede recomendar por sus atributos, reservarle posiciones o explorar mostrándolo a algunos usuarios. Evaluá estos ítems por separado, porque el promedio general puede ocultar que nunca aparecen.

**Cuidado:** Una cascada que preselecciona con CF los deja afuera antes de que otra señal pueda rescatarlos.

**Clases:** [Clase 219 — Recomendadores híbridos](../../classes/parte-6-sistemas-de-recomendacion/219-recomendadores-hibridos/README.md)

**Términos asociados:** [Cold start](c.md#t-coldstart) · [CB](c.md#t-cb) · [Híbrido](h.md#t-hibrido) · [Bandit](b.md#t-bandit) · [Cascada](c.md#t-cascada)

**Contenidos asociados:** 7 patrones de Burke (2002); Weighted hybrid: `α × CF + (1-α) × CB`; Switching: cold-start triage; LightFM: hybrid aprendido; Tuning `α` por segmento; Two-tower modelo (concept)

**Fuentes de la clase 219:**

- Burke, R. *Hybrid Recommender Systems: Survey and Experiments* (UMUAI 2002) — los 7 patrones canónicos.
- Kula, M. *Metadata Embeddings for User and Item Cold-start Recommendations* (DLRS 2015) — LightFM paper.
- [LightFM docs](https://making.lyst.com/lightfm/docs/home.html).
- [TensorFlow Recommenders](https://www.tensorflow.org/recommenders) — two-tower moderno.
- Aggarwal **cap. 6** — *Ensemble-Based and Hybrid Recommender Systems*.

<a id="t-iterable"></a>

## Iterable

Algo que se puede recorrer con `for`.

Es la idea que permite usar el mismo `for` con listas, cadenas, diccionarios, archivos o generadores. Un objeto iterable sabe entregar un iterador, que va dando los elementos de a uno. No necesita tener todos los valores en memoria ni permitir acceso por índice. Aprovechalo al escribir funciones que acepten cualquier secuencia de datos. Algunos iterables, como los generadores, se agotan después del primer recorrido.

**Ejemplo:** `for linea in archivo:` procesa un archivo línea por línea.

**Cuidado:** Intentar `gen[0]` o `len(gen)` sobre un generador.

**Clases:** [Clase 006 — Python: tipos, estructuras, control de flujo](../../classes/parte-0-prerrequisitos/006-python-tipos-estructuras-control-de-flujo/README.md) · [Clase 007 — Comprehensions y generadores](../../classes/parte-0-prerrequisitos/007-comprehensions-y-generadores/README.md)

**Términos asociados:** [Iterador](i.md#t-iterador) · [Generador](g.md#t-generador) · [Comprehension](c.md#t-comprehension) · [Unpacking](u.md#t-unpacking)

**Contenidos asociados:** Mutables vs inmutables; list, tuple, set, dict — cuándo cada uno; Iteración: for, enumerate, zip; Unpacking y starred expressions; Truthiness y operadores `and`/`or`; Default mutables: el clásico

**Fuentes de la clase 006:**

- [Python Tutorial — Data Structures](https://docs.python.org/3.12/tutorial/datastructures.html)
- Ramalho, *Fluent Python* 2e — cap. 1 *The Python Data Model*.
- [Python Tutorial — Control flow](https://docs.python.org/3.12/tutorial/controlflow.html)

<a id="t-iteracion"></a>

## Iteración

CRISP-DM no es cascada — hay idas y vueltas frecuentes entre fases (no todas las flechas del diagrama son dobles), y la flecha externa cierra el ciclo (Deployment → nueva ronda de Business Understanding). Iterar es la norma, no la excepción.

Los proyectos de datos casi nunca salen derechos al primer intento: al explorar o modelar aparecen cosas que cambian decisiones anteriores. Iterar es volver a una fase previa con lo aprendido, por ejemplo conseguir otra variable o redefinir el objetivo. Planificá ciclos cortos con un primer resultado simple y revisiones frecuentes. Registrá qué cambió y por qué, para no dar vueltas sobre lo mismo ni perder la capacidad de comparar.

**Clases:** [Clase 061 — CRISP-DM como framework metodológico](../../classes/parte-1-machine-learning-clasico/061-crisp-dm-como-framework-metodologico/README.md)

**Términos asociados:** [CRISP-DM](c.md#t-crispdm) · [Error analysis loop](e.md#t-erroranalysisloop) · [Business Understanding](b.md#t-businessunderstanding) · [Modeling](m.md#t-modeling)

**Contenidos asociados:** Business Understanding; Data Understanding; Data Preparation; Modeling; Evaluation; Deployment; Iteración + comparación TDSP / ML lifecycle

**Fuentes de la clase 061:**

- [CRISP-DM 1.0 step-by-step data mining guide](https://www.kde.cs.uni-kassel.de/wp-content/uploads/lehre/ws2012-13/kdd/files/CRISPWP-0800.pdf)
- Géron, **cap. 2** *End-to-End Machine Learning Project*.
- [Microsoft Team Data Science Process (TDSP)](https://learn.microsoft.com/en-us/azure/architecture/data-science-process/overview)
- [Google ML Lifecycle / MLOps levels](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)

<a id="t-iterador"></a>

## Iterador

Objeto con métodos `__iter__()` y `__next__()`; este último devuelve el siguiente valor o lanza `StopIteration`. Es lo que está *detrás* de un for. Características: lazy, single-pass, memoria O(1).

Es el mecanismo que recuerda por dónde va un recorrido. Cada llamada a `next()` entrega el elemento siguiente y, cuando no quedan, lanza `StopIteration`, que el `for` maneja solo. Un iterable puede crear iteradores nuevos; un iterador avanza y se consume. Normalmente no necesitás escribirlos a mano, porque los generadores lo hacen por vos, pero entenderlos explica por qué ciertos objetos quedan vacíos después de usarlos.

**Ejemplo:** Con `it = iter([1, 2])`, dos llamadas a `next(it)` devuelven 1 y después 2.

**Cuidado:** Pasar el mismo iterador a dos funciones y esperar que ambas vean todos los datos.

**Clases:** [Clase 007 — Comprehensions y generadores](../../classes/parte-0-prerrequisitos/007-comprehensions-y-generadores/README.md)

**Términos asociados:** [Iterable](i.md#t-iterable) · [Generador](g.md#t-generador) · [Perezoso](p.md#t-perezoso)

**Contenidos asociados:** List comprehension: `[expr for x in xs if cond]`; Dict/set comprehensions; Generator expressions: `(expr for x in xs)`; Funciones generadoras con `yield`; `itertools` — la caja de herramientas; Comprehension vs loop: cuándo NO

**Fuentes de la clase 007:**

- Ramalho, *Fluent Python* 2e — caps. 2 y 17.
- [PEP 202 — List Comprehensions](https://peps.python.org/pep-0202/)
- [PEP 255 — Simple Generators](https://peps.python.org/pep-0255/)
- [`itertools` docs](https://docs.python.org/3.12/library/itertools.html)

<a id="t-itertools"></a>

## `itertools`

Librería stdlib con bloques perezosos componibles: `chain` (concatena), `islice` (slicing perezoso), `groupby` (agrupa consecutivos), `accumulate` (sum/prod corridos), `takewhile`, `combinations`, `product`.

Ofrece piezas listas para recorrer datos de formas habituales sin escribir bucles complicados ni crear copias intermedias. Podés encadenar fuentes, cortar un tramo de un flujo, generar combinaciones o acumular valores, y combinar estas piezas entre sí. Viene con Python, no hay que instalar nada. Usala al trabajar con generadores o secuencias grandes. Ojo con las funciones combinatorias: la cantidad de resultados crece muy rápido.

**Ejemplo:** `itertools.islice(filas, 5)` toma las primeras cinco filas de un generador.

**Cuidado:** `groupby` agrupa solo elementos consecutivos; generalmente hay que ordenar antes por la misma clave.

**Clases:** [Clase 007 — Comprehensions y generadores](../../classes/parte-0-prerrequisitos/007-comprehensions-y-generadores/README.md)

**Términos asociados:** [Generador](g.md#t-generador) · [Iterador](i.md#t-iterador) · [Perezoso](p.md#t-perezoso)

**Contenidos asociados:** List comprehension: `[expr for x in xs if cond]`; Dict/set comprehensions; Generator expressions: `(expr for x in xs)`; Funciones generadoras con `yield`; `itertools` — la caja de herramientas; Comprehension vs loop: cuándo NO

**Fuentes de la clase 007:**

- Ramalho, *Fluent Python* 2e — caps. 2 y 17.
- [PEP 202 — List Comprehensions](https://peps.python.org/pep-0202/)
- [PEP 255 — Simple Generators](https://peps.python.org/pep-0255/)
- [`itertools` docs](https://docs.python.org/3.12/library/itertools.html)
