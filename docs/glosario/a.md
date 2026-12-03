# Glosario — A

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-a"></a>

## `a`

Aceleración: cuánto cambia el error estándar según el valor del parámetro.

En el intervalo BCa es la aceleración: describe cómo cambia el error estándar del estimador según el valor del parámetro, algo ligado a la asimetría. Habitualmente se estima con jackknife, mirando cuánto influye cada observación. Junto con la corrección de sesgo desplaza los cuantiles que definen el intervalo. La librería la calcula; entenderla explica por qué el intervalo queda asimétrico.

**Cuidado:** Estimadores no suaves o muestras muy chicas pueden dar valores inestables.

**Clases:** [Clase 184 — BCa bootstrap y APIs modernas de scipy](../../classes/parte-3-estadistica-inferencial/184-bca-bootstrap-scipy-permutation-test-moderno/README.md)

**Términos asociados:** [`z₀`](z.md#t-z) · [Jackknife](j.md#t-jackknife) · [Percentile](p.md#t-percentile) · [Error estándar (SE)](e.md#t-errorestandarse)

**Fuentes de la clase 184:**

- Efron (1987), *Better Bootstrap Confidence Intervals*, JASA.
- DiCiccio & Efron (1996), *Bootstrap Confidence Intervals*, Statistical Science.
- [`scipy.stats.bootstrap`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bootstrap.html).
- [`scipy.stats.permutation_test`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.permutation_test.html).

<a id="t-abtest"></a>

## A/B test

Dos versiones del modelo sirven tráfico en paralelo (e.g. 50/50). Se compara KPI de negocio con significancia estadística. Requiere volumen.

Sirve para saber si un modelo nuevo mejora el resultado de negocio y no solo la métrica offline. Se reparte el tráfico al azar entre la versión actual y la candidata, se mide el mismo indicador en ambos grupos y se evalúa si la diferencia supera lo esperable por azar. Usalo cuando tengas volumen suficiente y puedas tolerar que una parte de los usuarios reciba predicciones todavía no probadas en producción.

**Cuidado:** Mirar los resultados a cada rato y cortar apenas aparece significancia infla los falsos positivos.

**Clases:** [Clase 059 — Launch, monitoreo y mantenimiento de modelos](../../classes/parte-1-machine-learning-clasico/059-launch-monitoreo-y-mantenimiento/README.md)

**Términos asociados:** [Shadow deploy](s.md#t-shadowdeploy) · [Canary](c.md#t-canary) · [MDE](m.md#t-mde) · [Poder estadístico](p.md#t-poderestadistico) · [Rollback](r.md#t-rollback)

**Contenidos asociados:** Pipeline de deploy: `joblib.dump`, contenedor, endpoint; Data drift (inputs cambian) vs. model drift (performance baja); Métricas de drift: PSI, KS-test, distancia de Wasserstein; Retraining: calendario, trigger por drift, trigger por KPI; Estrategias de release: shadow, canary, A/B; Alertas y observabilidad; Model Cards y Datasheets; Governance y rollback

**Fuentes de la clase 059:**

- Géron, **cap. 2** § *Launch, Monitor, and Maintain Your System*.
- Mitchell et al. (2019). [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993). FAT* 2019.
- Gebru et al. (2018). [*Datasheets for Datasets*](https://arxiv.org/abs/1803.09010).
- [HuggingFace Model Cards guide](https://huggingface.co/docs/hub/model-cards).
- [Google `model-card-toolkit`](https://github.com/tensorflow/model-card-toolkit).
- [EU AI Act — documentación técnica (Anexo IV)](https://artificialintelligenceact.eu/).

<a id="t-accessorstr"></a>

## Accessor `.str`

Espacio de nombres en Series con métodos string vectorizados. Análogos a los de Python (`.lower()`, `.split()`, `.replace()`) pero aplicados elementwise y NaN-aware (propagan NaN sin error).

Da acceso a operaciones de texto sobre toda una Series: pasar a minúsculas, quitar espacios, buscar, reemplazar o cortar. Evita bucles y maneja los faltantes propagándolos en lugar de fallar. Se pueden encadenar, repitiendo el accesorio en cada paso. Es la herramienta habitual para normalizar categorías y claves antes de agrupar o unir. Solo está disponible en columnas que contienen texto.

**Ejemplo:** Limpiar nombres de ciudades quitando espacios y unificando mayúsculas.

**Cuidado:** Algunos métodos como contains interpretan el patrón como regex; si buscás un punto literal, usá regex en falso.

**Clases:** [Clase 030 — Pandas: operaciones vectorizadas sobre strings](../../classes/parte-0-prerrequisitos/030-pandas-operaciones-vectorizadas-sobre-strings/README.md)

**Términos asociados:** [String](s.md#t-string) · [Regex](r.md#t-regex) · [`.str.extract(pattern)`](simbolos.md#t-strextractpattern) · [`.str.split(sep, expand=True)`](simbolos.md#t-strsplitsepexpandtrue)

**Contenidos asociados:** Accessor `.str`; Casos típicos: lower, strip, replace, contains; Regex con `.str.extract` y grupos nombrados; `.str.split(expand=True)` → DataFrame; `dtype='string'` (nullable) vs object; `Categorical` para baja cardinalidad

**Fuentes de la clase 030:**

- VanderPlas, **cap. 3** § 3.11.
- [pandas Text data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/text.html)
- [pandas Categorical](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/categorical.html)
- [Python `re` HOWTO](https://docs.python.org/3.12/howto/regex.html)

<a id="t-accion"></a>

## Acción

La operación que obliga a ejecutar el plan.

En Spark las transformaciones, como filtrar o seleccionar, solo van armando un plan. Una acción pide un resultado concreto y obliga a ejecutarlo: contar, mostrar, traer filas o escribir. Esta evaluación diferida permite optimizar toda la cadena antes de leer datos. Tenelo presente porque cada acción puede recalcular el plan completo; si vas a reutilizar un resultado intermedio, conviene cachearlo.

**Ejemplo:** count y write ejecutan; filter solo agrega un paso al plan.

**Cuidado:** collect y toPandas llevan todo al driver y pueden agotar su memoria.

**Clases:** [Clase 210 — PySpark para datasets grandes](../../classes/parte-5-ingenieria-de-datos/210-pyspark-para-datasets-grandes/README.md)

**Términos asociados:** [Lazy](l.md#t-lazy) · [`collect()`](c.md#t-collect) · [Shuffle](s.md#t-shuffle) · [Evaluación perezosa](e.md#t-evaluacionperezosa)

**Contenidos asociados:** RDD vs DataFrame vs SQL — 3 APIs; Lazy evaluation + DAG de ejecución; Particionado: al leer, al escribir, en memoria; Joins: broadcast vs shuffle vs sort-merge; Caching / persist; Spark UI: stages, shuffle, skew

**Fuentes de la clase 210:**

- Chambers, B. & Zaharia, M. *Spark: The Definitive Guide* (O'Reilly, 2018) — algo viejo pero los conceptos siguen.
- [PySpark docs 3.5+](https://spark.apache.org/docs/4.2.0/api/python/) — empezar por *Quickstart: DataFrame*.
- [*Adaptive Query Execution deep dive*](https://www.databricks.com/blog/2020/05/29/adaptive-query-execution-speeding-up-spark-sql-at-runtime.html).
- [*Spark Performance Tuning* (official)](https://spark.apache.org/docs/4.2.0/sql-performance-tuning.html).
- [`pyspark-stubs`](https://github.com/zero323/pyspark-stubs) — type hints (incluidos en 3.4+).

<a id="t-accuracy"></a>

## Accuracy

`(TP + TN) / total`. Métrica obvia pero traicionera: si el 90% de tus instancias son de la clase negativa, predecir "siempre negativo" te da 90% sin haber aprendido nada.

Resume en un número qué fracción de todas las predicciones fue correcta. Es fácil de explicar y razonable cuando las clases están parejas y los dos tipos de error cuestan parecido. Con desbalance engaña, porque acertar siempre la clase abundante ya da un valor alto. Compará siempre contra un clasificador trivial y mirá además la matriz de confusión, precision y recall para saber en qué se equivoca.

**Clases:** [Clase 062 — Clasificación binaria con MNIST](../../classes/parte-1-machine-learning-clasico/062-clasificacion-binaria-con-mnist/README.md)

**Términos asociados:** [Baseline trivial (dummy classifier)](b.md#t-baselinetrivialdummyclassifier) · [Confusion matrix](c.md#t-confusionmatrix) · [Precision](p.md#t-precision) · [Recall](r.md#t-recall)

**Contenidos asociados:** `fetch_openml('mnist_784')`; Target binario 5 vs no-5; `SGDClassifier(random_state=42)`; `cross_val_score` + `StratifiedKFold`; Accuracy paradox; `predict` vs `decision_function` vs `predict_proba`

**Fuentes de la clase 062:**

- Géron, **cap. 3** § "Training a Binary Classifier" y "Measuring Accuracy Using Cross-Validation".
- [sklearn `SGDClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDClassifier.html)
- [sklearn `fetch_openml`](https://scikit-learn.org/1.8/modules/generated/sklearn.datasets.fetch_openml.html)
- [sklearn `StratifiedKFold`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.StratifiedKFold.html)

<a id="t-activacion"></a>

## Activación

La función que se aplica a la suma.

La función de activación transforma la suma ponderada de una neurona e introduce no linealidad. Sin ella, apilar capas equivaldría a una sola transformación lineal. En capas ocultas son habituales ReLU y variantes como GELU o ELU; en la salida se elige según la tarea. La elección afecta cómo fluyen los gradientes y la velocidad de aprendizaje. Empezá con ReLU y cambiá si tenés una razón medida.

**Ejemplo:** ReLU deja pasar los valores positivos y convierte los negativos en cero.

**Cuidado:** Sigmoide y tangente hiperbólica se saturan y pueden causar gradientes muy chicos en redes profundas.

**Clases:** [Clase 100 — Perceptrón, MLP y backpropagation](../../classes/parte-2-deep-learning/100-perceptron-mlp-y-backpropagation/README.md) · [Clase 107 — Vanishing/exploding gradients](../../classes/parte-2-deep-learning/107-vanishing-exploding-gradients/README.md) · [Clase 109 — Activaciones: ReLU, ELU, GELU, Swish, Mish](../../classes/parte-2-deep-learning/109-activaciones-relu-elu-gelu-swish-mish/README.md)

**Términos asociados:** [Neurona](n.md#t-neurona) · [Activación de salida](a.md#t-activaciondesalida) · [Saturar](s.md#t-saturar) · [Neurona muerta](n.md#t-neuronamuerta)

**Contenidos asociados:** Perceptrón clásico (Rosenblatt 1957); El problema XOR; MLP: input → hidden → output; Activación no lineal; Backpropagation (Rumelhart, Hinton & Williams 1986); Autograd / autodiff

**Fuentes de la clase 100:**

- Géron, **cap. 10** — *Introduction to Artificial Neural Networks with Keras*.
- Rumelhart, Hinton & Williams (1986), *Learning representations by back-propagating errors*, Nature — paper original de backprop.
- Goodfellow, Bengio & Courville (2016), *Deep Learning*, cap. 6 (online: <https://www.deeplearningbook.org/>).
- 3Blue1Brown — serie "But what is a neural network?" (4 videos, intuición visual de backprop).
- [Keras docs — Sequential model](https://keras.io/guides/sequential_model/).

<a id="t-activaciondesalida"></a>

## Activación de salida

Convierte el logit al formato de la respuesta.

Es la función que da a la salida de la red el formato que exige el problema. Para regresión sin restricciones no se usa ninguna; para clasificación binaria o etiquetas independientes, sigmoide; para elegir una entre varias clases excluyentes, softmax. Debe ser coherente con la pérdida. Elegila a partir del significado de la respuesta, no de lo que funciona en las capas ocultas.

**Ejemplo:** Un clasificador de diez dígitos excluyentes usa softmax sobre diez salidas.

**Cuidado:** Usar softmax en un problema multietiqueta obliga a las clases a competir cuando pueden coexistir.

**Clases:** [Clase 101 — Regresión y clasificación con MLP](../../classes/parte-2-deep-learning/101-regresion-y-clasificacion-con-mlp/README.md)

**Términos asociados:** [Logit](l.md#t-logit) · [Softmax](s.md#t-softmax) · [Sigmoide](s.md#t-sigmoide) · [Pérdida](p.md#t-perdida)

**Fuentes de la clase 101:**

- Géron, **cap. 10** — *Building an Image Classifier Using the Sequential API* y *Building a Regression MLP*.
- [Keras docs — Training & evaluation](https://keras.io/guides/training_with_built_in_methods/).
- [Keras docs — Callbacks API](https://keras.io/api/callbacks/).
- Glorot & Bengio (2010), *Understanding the difficulty of training deep feedforward neural networks*.

<a id="t-actor"></a>

## Actor

La red que elige acciones (la policy).

En los métodos actor-critic es la red que elige las acciones, o sea la policy. Aprende moviendo sus probabilidades hacia las acciones que el critic señala como mejores de lo esperado. Separar quién decide de quién evalúa reduce el ruido frente a esperar el retorno completo. Aparece en A3C, PPO y SAC. Al desplegar el agente, normalmente solo necesitás el actor.

**Cuidado:** Si el critic estima mal, el actor aprende en la dirección equivocada.

**Clases:** [Clase 165 — RL moderno: A3C, PPO, SAC (vista general)](../../classes/parte-2-deep-learning/165-rl-moderno-a3c-ppo-sac-vista-general/README.md)

**Términos asociados:** [Critic](c.md#t-critic) · [Advantage (`A`)](a.md#t-advantagea) · [Policy (`π`)](p.md#t-policy) · [Entropía](e.md#t-entropia)

**Fuentes de la clase 165:**

- Mnih et al. (2016), *Asynchronous Methods for Deep Reinforcement Learning (A3C)*, ICML.
- Schulman et al. (2017), *PPO*.
- Haarnoja et al. (2018), *Soft Actor-Critic*, ICML.
- [Stable-Baselines3 docs](https://stable-baselines3.readthedocs.io/).
- Sutton & Barto, capítulos avanzados.

<a id="t-actual"></a>

## Actual

Datos recientes de producción que querés comparar.

En monitoreo es la ventana de datos recientes de producción que se compara contra una referencia fija, normalmente la del entrenamiento. Con ella se calculan proporciones, distancias y tests para detectar cambios en las entradas o las salidas, aun cuando las respuestas correctas todavía no llegaron. Hay que elegir su tamaño: muy chica produce medidas ruidosas y muy grande tarda en reaccionar y diluye cambios bruscos.

**Cuidado:** Los intervalos de comparación se definen solo con la referencia, no con esta ventana.

**Clases:** [Clase 202 — Monitoreo: data drift, model drift, alertas](../../classes/parte-4-mlops/202-monitoreo-data-drift-model-drift-alertas/README.md)

**Términos asociados:** [Referencia](r.md#t-referencia) · [PSI](p.md#t-psi) · [Data drift](d.md#t-datadrift) · [Drift](d.md#t-drift)

**Contenidos asociados:** 3 tipos de drift y por qué importan distinto; PSI: umbral 0.1 / 0.2; K-S, chi-cuadrado, Wasserstein; Performance estimation sin labels (CBPE); Reference window vs current window; Alertas: umbral + cooldown + canal

**Fuentes de la clase 202:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 8** — *Monitoring*.
- [Evidently AI](https://docs.evidentlyai.com/) — reportes y tests.
- [NannyML](https://nannyml.readthedocs.io/) — CBPE y DLE.
- Gama et al., *A Survey on Concept Drift Adaptation* (ACM Computing Surveys, 2014) — taxonomía clásica.
- [*Monitoring ML Models: Theory* (Tagliabue)](https://www.tecton.ai/blog/monitoring-machine-learning/) — visión práctica.

<a id="t-acumulativascumsumcumprod"></a>

## Acumulativas (`cumsum`, `cumprod`)

No colapsan — devuelven array de igual shape con valores acumulados hasta cada posición. Útiles para series temporales (precio acumulado, drawdown).

Muestran cómo evoluciona un total en vez de dar solo el final. Cada posición combina todos los valores anteriores y el actual, mediante suma o producto. Sirven para saldos, ventas acumuladas o crecimiento compuesto. El orden de los datos importa, así que ordená por tiempo antes. Con `axis` acumulás por columna o fila; sin él, NumPy aplana el array. El resultado se grafica fácilmente.

**Ejemplo:** `np.cumsum([10, 5, -3])` entrega `[10, 15, 12]`.

**Cuidado:** Un `nan` afecta todas las posiciones posteriores en la versión común.

**Clases:** [Clase 016 — NumPy: agregaciones](../../classes/parte-0-prerrequisitos/016-numpy-agregaciones/README.md)

**Términos asociados:** [Agregación / reducción](a.md#t-agregacionreduccion) · [`axis`](a.md#t-axis) · [Propagación de NaN](p.md#t-propagaciondenan)

**Contenidos asociados:** Reducciones básicas; Eje: el bug más común; Variantes NaN-aware; Acumulativas; argmin/argmax; `all` y `any`

**Fuentes de la clase 016:**

- VanderPlas, **cap. 2** § 2.4.
- [NumPy statistics functions](https://numpy.org/doc/2.4/reference/routines.statistics.html)

<a id="t-adapt"></a>

## `adapt`

Calcular estadísticas o vocabulario a partir de datos.

Algunas capas de preprocesamiento de Keras necesitan aprender datos del conjunto antes de usarse: la media y varianza en Normalization, o la lista de términos en StringLookup y TextVectorization. El método adapt recorre los datos y fija ese estado. No es entrenamiento por gradiente. Se ejecuta antes de entrenar y el resultado queda guardado dentro de la capa, así se aplica igual en producción.

**Cuidado:** Adaptá solo con entrenamiento; incluir validación o test es fuga de información.

**Clases:** [Clase 126 — Keras preprocessing layers](../../classes/parte-2-deep-learning/126-keras-preprocessing-layers/README.md)

**Términos asociados:** [Preprocesamiento](p.md#t-preprocesamiento) · [Vocabulario](v.md#t-vocabulario) · [Normalizar](n.md#t-normalizar) · [`fit` / `transform`](f.md#t-fittransform)

**Fuentes de la clase 126:**

- Géron, **cap. 13** — *Preprocessing Data with Keras Preprocessing Layers*.
- [Keras — Preprocessing layers](https://keras.io/api/layers/preprocessing_layers/).
- [Keras — Working with preprocessing layers](https://keras.io/guides/preprocessing_layers/).

<a id="t-adapter"></a>

## Adapter

Las dos matrices chicas (`A` y `B`) que se entrenan y se guardan.

En LoRA, el adapter son las matrices pequeñas A y B que se entrenan, junto con su configuración. Se guardan aparte del modelo base, ocupan poco y se pueden cargar o intercambiar según la tarea. Para simplificar el despliegue también podés fusionarlos con los pesos base. Registrá con qué modelo y versión se entrenaron, porque solo tienen sentido sobre esa base.

**Cuidado:** Cargar un adapter sobre otra base falla o produce resultados malos; si necesitás la base intacta, guardala antes de fusionar.

**Clases:** [Clase 149 — LoRA / QLoRA: fine-tuning eficiente de LLMs](../../classes/parte-2-deep-learning/149-lora-qlora-fine-tuning-eficiente/README.md)

**Términos asociados:** [LoRA](l.md#t-lora) · [Rango (`r`)](r.md#t-rangor) · [Base](b.md#t-base) · [Cuantizar](c.md#t-cuantizar)

**Fuentes de la clase 149:**

- Hu et al. (2021), *LoRA*, ICLR.
- Dettmers et al. (2023), *QLoRA*, NeurIPS.
- [PEFT docs](https://huggingface.co/docs/peft).
- [TRL docs](https://huggingface.co/docs/trl).

<a id="t-addsubplotspec"></a>

## `add_subplot(spec)`

Añade un axes a una figure según una posición específica (índice 121, o GridSpec). Útil cuando subplots no alcanza.

Es el método de la figura para sumar un eje en una ubicación determinada. La posición puede expresarse con tres números, que indican filas, columnas e índice, o con una porción de un GridSpec. Es útil cuando construís el panel de a uno, mezclás proyecciones distintas o necesitás un eje 3D junto a otros en dos dimensiones. Cada llamada devuelve el eje creado para que grafiques en él.

**Ejemplo:** Agregar un eje con proyección 3D al lado de uno común en la misma figura.

**Cuidado:** El índice de la notación numérica empieza en uno, no en cero.

**Clases:** [Clase 037 — Matplotlib: subplots y gridspec](../../classes/parte-0-prerrequisitos/037-matplotlib-subplots-y-gridspec/README.md)

**Términos asociados:** [`GridSpec`](g.md#t-gridspec) · [Figure](f.md#t-figure) · [`projection='3d'`](p.md#t-projection3d) · [Span](s.md#t-span)

**Contenidos asociados:** `plt.subplots(nrows, ncols)`; Iterar con `.flat`; `sharex`/`sharey`; `GridSpec` para layouts irregulares; `constrained_layout` vs `tight_layout`; `add_subplot` con posiciones custom

**Fuentes de la clase 037:**

- VanderPlas, **cap. 4** § 4.6.
- [GridSpec tutorial](https://matplotlib.org/3.10.8/users/explain/axes/arranging_axes.html)

<a id="t-advantagea"></a>

## Advantage (`A`)

Cuánto mejor resultó una acción respecto de lo esperado.

Mide cuánto mejor resultó una acción respecto de lo esperado en ese estado; formalmente, Q menos V. Una ventaja positiva aumenta la probabilidad de la acción y una negativa la reduce. En la práctica se estima con errores TD, por ejemplo mediante GAE, cuyo parámetro lambda regula el balance entre ruido y sesgo. Es la señal que usan muchos métodos actor-critic.

**Cuidado:** Es una estimación: su calidad depende del critic y de los datos recolectados.

**Clases:** [Clase 165 — RL moderno: A3C, PPO, SAC (vista general)](../../classes/parte-2-deep-learning/165-rl-moderno-a3c-ppo-sac-vista-general/README.md)

**Términos asociados:** [Actor](a.md#t-actor) · [Critic](c.md#t-critic) · [Baseline (`b`)](b.md#t-baselineb) · [Ratio](r.md#t-ratio)

**Fuentes de la clase 165:**

- Mnih et al. (2016), *Asynchronous Methods for Deep Reinforcement Learning (A3C)*, ICML.
- Schulman et al. (2017), *PPO*.
- Haarnoja et al. (2018), *Soft Actor-Critic*, ICML.
- [Stable-Baselines3 docs](https://stable-baselines3.readthedocs.io/).
- Sutton & Barto, capítulos avanzados.

<a id="t-affinitypropagation"></a>

## Affinity Propagation

Algoritmo de *message passing* entre puntos. Cada punto manda dos tipos de mensajes (*responsibility* y *availability*) a los demás hasta que emerge un subconjunto de **exemplars** (puntos representativos reales del dataset) y cada otro punto se asigna al exemplar más afín. No requiere k. **Caro**: O(n²) en memoria y O(n²·T) en tiempo — no escala más allá de unos miles de puntos. Hiperparámetros: `damping` (entre 0.5 y 1, para evitar oscilaciones) y `preference` (controla cuántos exemplars emergen).

Affinity Propagation elige como representantes filas reales del dataset sin fijar la cantidad de grupos. Los puntos intercambian mensajes de responsabilidad y disponibilidad, que expresan cuán apropiado es que uno represente a otro, hasta estabilizarse. La preferencia influye en cuántos representantes surgen y damping ayuda a evitar oscilaciones. Usalo en conjuntos chicos cuando quieras ejemplos representativos y tengas una medida de similitud significativa.

**Cuidado:** Su memoria crece con el cuadrado de las muestras y puede no converger; revisá las advertencias.

**Clases:** [Clase 097 — Agglomerative, BIRCH, Mean Shift, Affinity Propagation, Spectral](../../classes/parte-1-machine-learning-clasico/097-clustering-agglomerative-birch-mean-shift-affinity-propagation-spectra/README.md)

**Términos asociados:** [Exemplar](e.md#t-exemplar) · [Similarity matrix](s.md#t-similaritymatrix) · [Grafo de similitud](g.md#t-grafodesimilitud) · [Cluster](c.md#t-cluster)

**Contenidos asociados:** **Agglomerative**; **BIRCH**; **Mean Shift**; **Affinity Propagation**; **Spectral**

**Fuentes de la clase 097:**

- Géron, *Hands-On ML*, **cap. 9** § *Other Clustering Algorithms*.
- [scikit-learn — Clustering overview (tabla comparativa)](https://scikit-learn.org/1.8/modules/clustering.html#overview-of-clustering-methods)
- [scipy `linkage` + `dendrogram`](https://docs.scipy.org/doc/scipy-1.18.0/reference/cluster.hierarchy.html)
- [Frey & Dueck (2007) — Affinity Propagation paper](https://www.science.org/doi/10.1126/science.1136800)
- [von Luxburg (2007) — A Tutorial on Spectral Clustering](https://arxiv.org/abs/0711.0189)

<a id="t-agente"></a>

## Agente

Un LLM que decide, en un loop, qué herramienta usar y cuándo terminar.

Es un LLM que, dentro de un loop, decide qué herramienta usar, mira el resultado y define cuándo terminar. Sirve para tareas cuyos pasos no se conocen de antemano. El programa controla el ciclo, ejecuta las herramientas y fija límites. En aprendizaje por refuerzo la misma palabra nombra a quien observa un estado, elige acciones y recibe recompensas. Usá un agente solo si un flujo fijo no alcanza, porque más autonomía suele costar más y fallar en más puntos.

**Cuidado:** Sin tope de iteraciones, registro y permisos acotados, puede repetir llamadas o actuar donde no debía.

**Clases:** [Clase 154 — Agentes: tool use, ReAct, multi-agent](../../classes/parte-2-deep-learning/154-agentes-tool-use-react-multi-agent/README.md) · [Clase 161 — RL: aprendizaje por recompensa, Gymnasium (Farama)](../../classes/parte-2-deep-learning/161-rl-aprendizaje-por-recompensa-openai-gymnasium/README.md)

**Términos asociados:** [Workflow](w.md#t-workflow) · [ReAct](r.md#t-react) · [`max_iterations`](m.md#t-maxiterations) · [Entorno](e.md#t-entorno)

**Fuentes de la clase 154:**

- Yao et al. (2023), *ReAct: Synergizing Reasoning and Acting*, ICLR.
- Schick et al. (2023), *Toolformer*, NeurIPS.
- Anthropic (2024), *Building Effective Agents* — patterns guide.
- [LangGraph docs](https://langchain-ai.github.io/langgraph/), [CrewAI](https://www.crewai.com/), [AutoGen](https://microsoft.github.io/autogen/).

<a id="t-aggaggregate"></a>

## `agg` (= aggregate)

Reduce cada grupo a una fila (sum, mean, count, std). Acepta función nombrada, lista de funciones, o dict por columna: `agg({'a': 'sum', 'b': ['min','max']})`.

Resume cada grupo en uno o pocos números. Podés pasar el nombre de una función, una lista para obtener varias métricas, o indicar cuáles aplicar a cada columna. Las funciones nombradas como sum o mean usan implementaciones optimizadas, preferibles a funciones propias. Usalo cuando el resultado debe tener una fila por grupo; si necesitás conservar las filas originales, corresponde transform.

**Ejemplo:** Obtener por tienda el total vendido y el ticket promedio.

**Cuidado:** count cuenta valores no faltantes y size cuenta todas las filas del grupo.

**Clases:** [Clase 028 — Pandas: groupby (split-apply-combine)](../../classes/parte-0-prerrequisitos/028-pandas-groupby-split-apply-combine/README.md)

**Términos asociados:** [Split-apply-combine](s.md#t-splitapplycombine) · [Named aggregation](n.md#t-namedaggregation) · [`transform`](t.md#t-transform) · [Agregar](a.md#t-agregar)

**Contenidos asociados:** Split-apply-combine: el patrón; `agg` (= aggregate); `transform`; `filter`; `apply`: el más flexible, el más lento; Múltiples columnas de agrupación

**Fuentes de la clase 028:**

- VanderPlas, **cap. 3** § 3.9.
- [pandas groupby user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/groupby.html)
- Wickham, ["The split-apply-combine strategy for data analysis"](https://www.jstatsoft.org/article/view/v040i01) (J Stat Software, 2011).

<a id="t-aggfunc"></a>

## `aggfunc`

La función que hace esa agregación.

Es el parámetro que indica cómo resumir cuando varias filas corresponden a la misma celda de una tabla dinámica. Puede ser media, suma, conteo, máximo, una lista de funciones o un diccionario por columna. La elección cambia por completo la interpretación, así que conviene declararla siempre. En pivot_table la opción por defecto es la media. Pensá primero la pregunta y después la función.

**Ejemplo:** Usar suma para ingresos y conteo para saber cuántas operaciones hubo.

**Cuidado:** Omitirlo y creer que la tabla muestra totales cuando muestra promedios.

**Clases:** [Clase 029 — Pandas: pivot tables y crosstab](../../classes/parte-0-prerrequisitos/029-pandas-pivot-tables-y-crosstab/README.md)

**Términos asociados:** [`pivot_table`](p.md#t-pivottable) · [Agregar](a.md#t-agregar) · [`agg` (= aggregate)](a.md#t-aggaggregate)

**Contenidos asociados:** `pivot` vs `pivot_table`; Parámetros: index, columns, values, aggfunc; `margins=True`: totales; `crosstab`: tabla de contingencia; `normalize` en crosstab; Pivot → heatmap

**Fuentes de la clase 029:**

- VanderPlas, **cap. 3** § 3.10.
- [pandas Pivot guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/reshaping.html)

<a id="t-aggregationpipeline"></a>

## Aggregation pipeline

Equivalente Mongo a CTEs encadenadas: lista de etapas (`$match`, `$group`, `$sort`, `$project`, `$lookup`) que procesan documentos secuencialmente.

Permite resumir y transformar datos dentro de MongoDB. Es una lista de etapas donde la salida de una es la entrada de la siguiente: filtrar con `$match`, agrupar con `$group`, ordenar con `$sort`, elegir campos con `$project` o cruzar colecciones con `$lookup`. Usalo cuando `find` no alcanza porque necesitás métricas o cambiar la forma de los documentos. Poné los filtros al principio para procesar menos y aprovechar índices.

**Ejemplo:** `[{"$match": {"activo": True}}, {"$group": {"_id": "$categoria", "n": {"$sum": 1}}}, {"$sort": {"n": -1}}]`

**Cuidado:** `mongomock` no reproduce todo el comportamiento de un servidor real.

**Clases:** [Clase 046 — NoSQL: MongoDB con pymongo](../../classes/parte-0-prerrequisitos/046-nosql-mongodb-con-pymongo/README.md)

**Términos asociados:** [Operador (`$gt`, `$in`, `$elemMatch`)](o.md#t-operadorgtinelemmatch) · [Filtro](f.md#t-filtro) · [CTE](c.md#t-cte) · [GROUP BY + HAVING](g.md#t-groupbyhaving)

**Contenidos asociados:** SQL vs NoSQL — cuándo cada uno; Modelo documento: collections + docs JSON; pymongo: connect, insert_one, find, update_one; Operadores de query: $gt/$lt/$in/$regex; Aggregation pipeline; Cuándo NO usar Mongo

**Fuentes de la clase 046:**

- [pymongo docs](https://pymongo.readthedocs.io/)
- [MongoDB query operators](https://www.mongodb.com/docs/manual/reference/operator/query/)
- [mongomock](https://github.com/mongomock/mongomock)
- Bradshaw, *MongoDB: The Definitive Guide* 3e, cap. 1.

<a id="t-agregacion"></a>

## Agregación

Resumir varios números en uno: suma, promedio, máximo.

Es tomar muchos datos y quedarte con un número que los describe, como el total, el promedio o el máximo. Ayuda a ver lo que una lista larga no muestra. Se puede aplicar a todo o por grupos, columnas o períodos. Cada resumen pierde información: dos conjuntos muy distintos pueden compartir el mismo promedio, por eso conviene mirar también la dispersión.

**Ejemplo:** De las ventas diarias calculás el total del mes.

**Cuidado:** Interpretar el promedio como el caso típico cuando hay valores extremos.

**Clases:** [Clase 016 — NumPy: agregaciones](../../classes/parte-0-prerrequisitos/016-numpy-agregaciones/README.md) · [Clase 043 — SQL fundamental: SELECT, WHERE, JOIN, GROUP BY, HAVING](../../classes/parte-0-prerrequisitos/043-sql-fundamental-select-where-join-group-by-having/README.md)

**Términos asociados:** [Agregación / reducción](a.md#t-agregacionreduccion) · [Mediana](m.md#t-mediana) · [Desviación estándar](d.md#t-desviacionestandar) · [`axis`](a.md#t-axis)

**Contenidos asociados:** Reducciones básicas; Eje: el bug más común; Variantes NaN-aware; Acumulativas; argmin/argmax; `all` y `any`

**Fuentes de la clase 016:**

- VanderPlas, **cap. 2** § 2.4.
- [NumPy statistics functions](https://numpy.org/doc/2.4/reference/routines.statistics.html)

<a id="t-agregacionreduccion"></a>

## Agregación / reducción

Operación que **colapsa** un array a menos dimensiones: `sum`, `mean`, `std`, `min`, `max`, `argmax`. Sin `axis`, reduce a un escalar; con `axis=N`, elimina la dimensión N.

Convierte muchos valores en un resumen, algo central para entender datos. NumPy puede reducir todo el array a un número o hacerlo a lo largo de un eje, obteniendo un resumen por fila o columna. La dimensión usada desaparece salvo que pidas `keepdims=True`, útil para operar luego con el original. Elegí la medida según la pregunta y revisá si hay ausencias o valores extremos.

**Ejemplo:** `ventas.sum(axis=0)` da el total de cada columna.

**Cuidado:** Olvidar `axis` y obtener un único valor de toda la matriz.

**Clases:** [Clase 016 — NumPy: agregaciones](../../classes/parte-0-prerrequisitos/016-numpy-agregaciones/README.md)

**Términos asociados:** [Agregación](a.md#t-agregacion) · [`axis`](a.md#t-axis) · [`axis=0` vs `axis=1`](a.md#t-axis0vsaxis1) · [Variantes `nan*`](v.md#t-variantesnan)

**Contenidos asociados:** Reducciones básicas; Eje: el bug más común; Variantes NaN-aware; Acumulativas; argmin/argmax; `all` y `any`

**Fuentes de la clase 016:**

- VanderPlas, **cap. 2** § 2.4.
- [NumPy statistics functions](https://numpy.org/doc/2.4/reference/routines.statistics.html)

<a id="t-agregar"></a>

## Agregar

Reducir varias filas a un número.

Es condensar muchas filas en una medida resumen, como suma, conteo, media o máximo. Permite pasar del detalle de transacciones a indicadores por categoría o período. La función elegida determina qué pregunta respondés y qué información se pierde. En pandas aparece en groupby, pivot_table y resample. Conviene calcular junto al resumen la cantidad de casos que lo sostienen, para saber cuánto confiar en cada número antes de comparar categorías.

**Ejemplo:** Reducir las ventas de cada día a un único total diario.

**Cuidado:** Promediar promedios de grupos de distinto tamaño no da el promedio general; y acá agregar significa resumir, no añadir.

**Clases:** [Clase 028 — Pandas: groupby (split-apply-combine)](../../classes/parte-0-prerrequisitos/028-pandas-groupby-split-apply-combine/README.md) · [Clase 029 — Pandas: pivot tables y crosstab](../../classes/parte-0-prerrequisitos/029-pandas-pivot-tables-y-crosstab/README.md)

**Términos asociados:** [`agg` (= aggregate)](a.md#t-aggaggregate) · [`aggfunc`](a.md#t-aggfunc) · [Agregación / reducción](a.md#t-agregacionreduccion) · [Resampling](r.md#t-resampling)

**Contenidos asociados:** Split-apply-combine: el patrón; `agg` (= aggregate); `transform`; `filter`; `apply`: el más flexible, el más lento; Múltiples columnas de agrupación

**Fuentes de la clase 028:**

- VanderPlas, **cap. 3** § 3.9.
- [pandas groupby user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/groupby.html)
- Wickham, ["The split-apply-combine strategy for data analysis"](https://www.jstatsoft.org/article/view/v040i01) (J Stat Software, 2011).

<a id="t-alias"></a>

## Alias

Etiqueta móvil, como `champion`, que apunta a una versión del modelo.

Separa la pregunta de qué versiones de un modelo existen de cuál está en uso. Es un nombre móvil, como champion, que apunta a una versión del registro; el servicio carga por ese nombre sin mencionar números. Promover un modelo nuevo o volver al anterior consiste en mover el puntero, sin reentrenar ni cambiar código. En MLflow es la alternativa recomendada a los stages, marcados como obsoletos desde la versión 2.9.

**Ejemplo:** El servicio pide champion; para hacer rollback apuntás el alias a la versión previa.

**Cuidado:** Un proceso que ya cargó el modelo no cambia solo: tiene que volver a cargarlo.

**Clases:** [Clase 195 — Versionado de modelos y experimentos con MLflow](../../classes/parte-4-mlops/195-versionado-de-modelos-y-experimentos-con-mlflow/README.md)

**Términos asociados:** [Champion](c.md#t-champion) · [Challenger](c.md#t-challenger) · [Model Registry](m.md#t-modelregistry) · [Rollback](r.md#t-rollback)

**Contenidos asociados:** Tracking server: backend store + artifact store; Runs, experiments, tags; `log_param`, `log_metric`, `log_artifact`, `log_model`; Autolog por framework (sklearn, PyTorch, XGBoost, LightGBM); Model Registry + stages; MLflow Models flavor (`pyfunc`, `sklearn`, `pytorch`, ...)

**Fuentes de la clase 195:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 6** (experimentos) y **cap. 11** (model serving).
- [MLflow Docs](https://mlflow.org/docs/2.19.0/) — Tracking + Model Registry + Models.
- [`mlflow.sklearn.autolog`](https://mlflow.org/docs/2.19.0/python_api/mlflow.sklearn.html#mlflow.sklearn.autolog) — qué se captura automáticamente.
- [MLflow Model Registry](https://mlflow.org/docs/2.19.0/model-registry.html) — stages, aliases (2.5+), webhooks.
- [Comparativa MLflow vs W&B vs Neptune (2024)](https://neptune.ai/blog/mlflow-vs-wandb-vs-neptune) — tomar con grano de sal (parte interesada).

<a id="t-aliasing"></a>

## Aliasing

Dos efectos que el diseño no puede separar.

Es la confusión entre dos efectos que un diseño no puede separar porque sus columnas varían exactamente juntas. Ocurre en los factoriales fraccionales, que ahorran corridas probando solo una parte de las combinaciones. La resolución del diseño indica qué efectos quedan mezclados. Revisalo antes de ejecutar y procurá que lo importante solo se confunda con términos que puedas suponer despreciables.

**Cuidado:** El análisis posterior no puede deshacer la mezcla sin corridas adicionales o supuestos.

**Clases:** [Clase 187 — Diseño experimental](../../classes/parte-3-estadistica-inferencial/187-diseno-experimental/README.md)

**Términos asociados:** [Interacción](i.md#t-interaccion) · [Factor](f.md#t-factor)

**Fuentes de la clase 187:**

- Montgomery, D.C. (2017), *Design and Analysis of Experiments* (8ª ed.) — referencia clásica completa.
- Kohavi, R., Tang, D. & Xu, Y. (2020), *Trustworthy Online Controlled Experiments*, caps. 4-5 (advanced designs, interference).
- Imbens & Rubin (2015), *Causal Inference for Statistics, Social, and Biomedical Sciences*.
- [pyDOE2](https://github.com/clicumu/pyDOE2) — generación de matrices de diseño.
- Athey, Eckles & Imbens (2018), *Exact p-Values for Network Interference*, JASA.

<a id="t-alineacion"></a>

## Alineación

Emparejar datos por etiqueta antes de operar.

Es el paso previo en que pandas hace corresponder los datos de dos objetos según sus etiquetas antes de calcular. Gracias a eso, el orden de las filas no altera el resultado. La contracara es que las etiquetas sin pareja generan huecos, así que conviene revisar los índices cuando algo sale inesperadamente vacío. También interviene al asignar una Series como columna nueva de un DataFrame.

**Ejemplo:** Al agregar una columna desde otra Series, cada valor cae en la fila de su misma etiqueta.

**Cuidado:** Si querías copiar por orden, la alineación puede reubicar o vaciar valores.

**Clases:** [Clase 024 — Pandas: operaciones y alineación](../../classes/parte-0-prerrequisitos/024-pandas-operaciones-y-alineacion/README.md)

**Términos asociados:** [Alineación por index](a.md#t-alineacionporindex) · [Alineación automática](a.md#t-alineacionautomatica) · [`Index`](i.md#t-index) · [Etiqueta](e.md#t-etiqueta)

**Contenidos asociados:** Alineación automática por index; `fill_value` para operaciones; `apply` axis=0 vs axis=1; `map` para Series con dict; `df.map` (era `applymap`) — elementwise; Vectorización > apply

**Fuentes de la clase 024:**

- VanderPlas, **cap. 3** § 3.4.
- [pandas — apply, map](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/basics.html#function-application)

<a id="t-alineacionautomatica"></a>

## Alineación automática

Cuando operas dos Series/DataFrames, pandas alinea por **index**, NO por posición. Posiciones sin match → NaN. Esto es lo que distingue pandas de NumPy.

Evita sumar datos que no corresponden entre sí solo porque ocupan el mismo lugar. Al operar dos Series o DataFrames, pandas empareja por etiqueta de fila y de columna, arma la unión de ambas y deja faltante donde una de las dos no tiene dato. Es muy útil al combinar fuentes en distinto orden. Si de verdad querés operar por posición, tenés que convertir a array o reiniciar los índices antes.

**Ejemplo:** Dos Series de stock con productos en distinto orden se suman producto por producto, no renglón por renglón.

**Cuidado:** Un resultado lleno de NaN suele indicar índices que no coinciden, por ejemplo después de filtrar o reordenar.

**Clases:** [Clase 022 — Pandas: Series y DataFrame](../../classes/parte-0-prerrequisitos/022-pandas-series-y-dataframe/README.md)

**Términos asociados:** [`Index`](i.md#t-index) · [Alineación por index](a.md#t-alineacionporindex) · [`fill_value` en operaciones](f.md#t-fillvalueenoperaciones) · [`NaN`](n.md#t-nan)

**Contenidos asociados:** Series = ndarray + index; DataFrame = dict de Series alineadas; Construcción desde 5 fuentes; `.loc` vs `.iloc` vs `[]`; Index labels vs posición; `info` y `describe` como first-look

**Fuentes de la clase 022:**

- VanderPlas, **cap. 3** §§ 3.1, 3.2.
- [pandas user guide — DataFrame](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/dsintro.html)
- [Palmer Penguins](https://github.com/allisonhorst/palmerpenguins)
- [Polars user guide](https://docs.pola.rs/)

<a id="t-alineacionporindex"></a>

## Alineación por index

Operación matemática entre dos pandas (Series + Series, DF + Series, etc.) alinea por **etiqueta** de index. Labels que no estén en ambos → NaN.

Es la regla por la que una operación aritmética entre objetos de pandas empareja valores según sus etiquetas. El resultado incluye la unión de las etiquetas de ambos lados, y las que faltan en uno producen faltante. En DataFrames se aplica tanto a filas como a columnas. Protege contra cruces erróneos, pero exige que los índices representen la misma entidad. Si necesitás tratar los ausentes como un valor, usá métodos como add con fill_value.

**Ejemplo:** Al restar presupuesto menos gasto por área, un área presente solo en el gasto queda como faltante.

**Cuidado:** Si hay etiquetas duplicadas, la alineación puede multiplicar filas y dar un resultado más largo de lo esperado.

**Clases:** [Clase 024 — Pandas: operaciones y alineación](../../classes/parte-0-prerrequisitos/024-pandas-operaciones-y-alineacion/README.md)

**Términos asociados:** [Alineación automática](a.md#t-alineacionautomatica) · [`fill_value` en operaciones](f.md#t-fillvalueenoperaciones) · [`Index`](i.md#t-index) · [Alineación](a.md#t-alineacion)

**Contenidos asociados:** Alineación automática por index; `fill_value` para operaciones; `apply` axis=0 vs axis=1; `map` para Series con dict; `df.map` (era `applymap`) — elementwise; Vectorización > apply

**Fuentes de la clase 024:**

- VanderPlas, **cap. 3** § 3.4.
- [pandas — apply, map](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/basics.html#function-application)

<a id="t-allreduce"></a>

## All-reduce

Combinar valores de todos los dispositivos y devolver a todos el resultado.

Es la operación que combina valores de todos los dispositivos, por ejemplo sumando o promediando gradientes, y devuelve el resultado a todos. Así las réplicas aplican la misma actualización y se mantienen idénticas. La ejecutan librerías de comunicación como NCCL. Importa en entrenamiento multi-GPU porque su costo crece con el tamaño del modelo y depende de la velocidad de la interconexión.

**Cuidado:** Una red lenta entre máquinas puede comerse la ganancia de agregar hardware.

**Clases:** [Clase 172 — Entrenamiento multi-dispositivo, tf.distribute](../../classes/parte-2-deep-learning/172-entrenamiento-multi-dispositivo-tf-distribute/README.md)

**Términos asociados:** [Batch global](b.md#t-batchglobal) · [Batch por réplica](b.md#t-batchporreplica) · [Speedup](s.md#t-speedup) · [Sharding](s.md#t-sharding)

**Fuentes de la clase 172:**

- Géron, **cap. 19** — *Training Models Across Multiple Devices*.
- [tf.distribute guide](https://www.tensorflow.org/guide/distributed_training).
- [PyTorch DDP](https://pytorch.org/docs/2.13/notes/ddp.html), [FSDP](https://pytorch.org/docs/2.13/fsdp.html).
- [DeepSpeed](https://www.deepspeed.ai/).
- Rajbhandari et al. (2020), *ZeRO: Memory Optimizations Toward Training Trillion Parameter Models*.

<a id="t-almacenamientocolumnar"></a>

## Almacenamiento columnar

Cada columna se guarda junta.

Guarda juntos los valores de cada columna en lugar de juntar cada registro. Así una consulta analítica lee solo las columnas que usa, y los valores parecidos se comprimen muy bien con técnicas como diccionario o codificación de repeticiones. Es la base de Parquet y de los warehouses. Conviene para agregaciones sobre muchas filas; para leer o modificar registros completos uno a uno, el formato por filas resulta más cómodo.

**Ejemplo:** Sumar los montos sin cargar nombres ni direcciones.

**Clases:** [Clase 212 — Data warehouses: BigQuery, Snowflake, DuckDB](../../classes/parte-5-ingenieria-de-datos/212-data-warehouses-bigquery-snowflake-duckdb/README.md)

**Términos asociados:** [Formato columnar](f.md#t-formatocolumnar) · [Formato por filas](f.md#t-formatoporfilas) · [Projection pushdown](p.md#t-projectionpushdown) · [Parquet](p.md#t-parquet) · [OLAP](o.md#t-olap)

**Contenidos asociados:** Compute/storage separation; Particionado vs clustering; BigQuery: SQL standard + UDF + ML; Snowflake: virtual warehouses, time travel, data sharing; DuckDB: el DW que entra en `pip install`; Costo: cómo NO gastar miles

**Fuentes de la clase 212:**

- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 6** (storage) y **9** (queries).
- [BigQuery docs](https://cloud.google.com/bigquery/docs) — empezar por *Quickstarts*.
- [Snowflake docs](https://docs.snowflake.com/) — *Quickstarts* + *Cost optimization*.
- [DuckDB docs](https://duckdb.org/docs/) + [MotherDuck](https://motherduck.com/) (DuckDB managed).
- *Designing Data-Intensive Applications* (Kleppmann, 2017) — fundamentos OLAP.

<a id="t-alpha"></a>

## `alpha`

Cuánto pesa esa penalización; lo elegís vos.

Gradúa el equilibrio entre ajustar los datos y mantener el modelo contenido en estimadores como Ridge y Lasso de scikit-learn. En cero no hay penalización; al aumentarlo los coeficientes se achican y el modelo se vuelve más rígido. Elegilo con validación cruzada recorriendo varios órdenes de magnitud. No compares el mismo valor entre estimadores distintos, porque sus funciones de costo pueden estar escaladas de manera diferente.

**Cuidado:** En SVM y regresión logística de scikit-learn se usa C, que actúa en sentido inverso.

**Clases:** [Clase 073 — Regularización: Ridge, Lasso, Elastic Net](../../classes/parte-1-machine-learning-clasico/073-regularizacion-ridge-lasso-elastic-net/README.md)

**Términos asociados:** [Regularizar](r.md#t-regularizar) · [L2 (Ridge)](l.md#t-l2ridge) · [L1 (Lasso)](l.md#t-l1lasso) · [`C` (regularización)](c.md#t-cregularizacion)

**Fuentes de la clase 073:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3.ª ed.), **cap. 4** — sección "Regularized Linear Models".
- scikit-learn — [Linear Models: Ridge, Lasso, Elastic Net](https://scikit-learn.org/1.8/modules/linear_model.html#ridge-regression).
- Hastie, Tibshirani, Friedman — *The Elements of Statistical Learning*, cap. 3.4 (Shrinkage Methods).
- Zou & Hastie (2005), "Regularization and variable selection via the elastic net".

<a id="t-als"></a>

## ALS

Alternar: fijar `Q` y resolver `P`, fijar `P` y resolver `Q`.

Los mínimos cuadrados alternados resuelven la factorización de matrices, que es difícil si se buscan ambas partes a la vez. Se fijan los vectores de ítem y cada usuario se vuelve un problema lineal pequeño con solución exacta; luego se invierten los papeles, y se repite. Se paraleliza bien y su versión con confianza es muy usada para feedback implícito. La pérdida no debería subir entre iteraciones.

**Cuidado:** Una pérdida baja no garantiza buenas recomendaciones: elegí k y regularización con métricas de ranking.

**Clases:** [Clase 217 — Factorización de matrices: SVD, ALS](../../classes/parte-6-sistemas-de-recomendacion/217-factorizacion-de-matrices-svd-als/README.md)

**Términos asociados:** [`P` y `Q`](p.md#t-pyq) · [Factor latente](f.md#t-factorlatente) · [Confianza (`c`)](c.md#t-confianzac) · [Fold-in](f.md#t-foldin)

**Contenidos asociados:** Modelo latente: factores escondidos; SVD vs SVD truncado vs ALS; Biases: `μ`, `b_u`, `b_i`; Implicit feedback + confidence; Regularización L2; Cold-start parcial: con biases

**Fuentes de la clase 217:**

- Koren, Y., Bell, R., Volinsky, C. *Matrix Factorization Techniques for Recommender Systems* (IEEE Computer, 2009) — el clásico Netflix Prize.
- Hu, Y., Koren, Y., Volinsky, C. *Collaborative Filtering for Implicit Feedback Datasets* (ICDM 2008) — implicit ALS.
- [`implicit` library](https://implicit.readthedocs.io/) — ALS + BPR en Cython.
- [Funk SVD blog (Simon Funk, 2006)](https://sifter.org/~simon/journal/20061211.html) — el blog que cambió la historia.
- *Recommender Systems: An Introduction* (Jannach et al., 2010).

<a id="t-anomalyoutlierdetection"></a>

## Anomaly / outlier detection

Tarea no supervisada de identificar instancias que difieren significativamente de la mayoría. Entrena sobre un dataset **contaminado** (con algunas anomalías) y las marca dentro del mismo dataset. Salida sklearn: `+1` (inlier) / `-1` (outlier).

Busca observaciones que se apartan marcadamente de la mayoría cuando casi nunca tenés etiquetas. El conjunto de ajuste puede contener los mismos casos raros que querés encontrar. Los métodos asignan un puntaje o una marca según aislamiento, densidad o distancia a la región habitual. Usala para revisar fraudes, fallas o errores de datos, y validá los resultados con alguien que conozca el dominio.

**Ejemplo:** En scikit-learn, la predicción devuelve más uno para casos normales y menos uno para atípicos.

**Cuidado:** Raro no significa necesariamente erróneo o fraudulento.

**Clases:** [Clase 099 — Detección de anomalías: Isolation Forest, LOF, One-Class SVM](../../classes/parte-1-machine-learning-clasico/099-deteccion-de-anomalias-isolation-forest-lof-one-class-svm/README.md)

**Términos asociados:** [Novelty detection](n.md#t-noveltydetection) · [Isolation Forest](i.md#t-isolationforest) · [Local Outlier Factor (LOF)](l.md#t-localoutlierfactorlof) · [`contamination`](c.md#t-contamination)

**Contenidos asociados:** Outlier vs novelty detection; Isolation Forest; Local Outlier Factor (LOF); One-Class SVM; Elliptic Envelope; `score_samples` y umbrales; Evaluación sin labels

**Fuentes de la clase 099:**

- Géron, **cap. 9** § *Anomaly Detection*.
- [sklearn — Novelty and Outlier Detection](https://scikit-learn.org/1.8/modules/outlier_detection.html)
- [sklearn — IsolationForest](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.IsolationForest.html)
- [sklearn — LocalOutlierFactor](https://scikit-learn.org/1.8/modules/generated/sklearn.neighbors.LocalOutlierFactor.html)
- Liu, Ting & Zhou (2008), *Isolation Forest*, ICDM.

<a id="t-anotacion"></a>

## Anotación

Texto, a veces con flecha, que señala un punto.

Es un rótulo puesto sobre el gráfico para explicar algo puntual que los datos por sí solos no dicen, a veces con una flecha hacia el lugar exacto. Ayuda a que el lector entienda la conclusión sin buscarla. En matplotlib se hace con annotate o text. Debe ser breve y no tapar información. Reservala para el mensaje que querés que el lector se lleve.

**Ejemplo:** Escribir junto a un pico la causa conocida de ese valor.

**Cuidado:** Una anotación que afirma una causa no la demuestra.

**Clases:** [Clase 038 — Matplotlib: legends, colorbars, ticks, anotaciones](../../classes/parte-0-prerrequisitos/038-matplotlib-legends-colorbars-ticks-anotaciones/README.md)

**Términos asociados:** [`ax.annotate`](a.md#t-axannotate) · [Leyenda](l.md#t-leyenda) · [Líneas/bandas de referencia](l.md#t-lineasbandasdereferencia)

**Contenidos asociados:** Legend con bbox_to_anchor; Colorbar con label y ticks discretos; Tick formatters: percent, scientific, custom; `ax.annotate` con flecha; `axhline` / `axvline` / `axhspan`; Log scale: `ax.set_yscale('log')`

**Fuentes de la clase 038:**

- VanderPlas, **cap. 4** §§ 4.7-4.9.
- [matplotlib text and annotations](https://matplotlib.org/3.10.8/users/explain/text/annotations.html)

<a id="t-apmap"></a>

## AP / MAP

Premia que los aciertos estén arriba; MAP es su promedio.

La precisión media evalúa una lista teniendo en cuenta el orden: calcula la precision en cada posición donde hay un acierto y las promedia sobre los relevantes alcanzables. Así los aciertos arriba valen más. MAP es el promedio de ese valor entre usuarios o consultas. Usalo con relevancia binaria cuando importan las primeras posiciones y querés un solo número para comparar rankings.

**Ejemplo:** Con aciertos en las posiciones 1 y 3 y tres relevantes, AP en 5 es cercano a 0,556.

**Cuidado:** Las librerías difieren en el denominador de AP: declará cuál usás.

**Clases:** [Clase 220 — Métricas: MAP@k, NDCG, recall@k](../../classes/parte-6-sistemas-de-recomendacion/220-metricas-map-k-ndcg-recall-k/README.md)

**Términos asociados:** [NDCG](n.md#t-ndcg) · [`@k`](simbolos.md#t-k) · [Relevante](r.md#t-relevante) · [Hit rate@10](h.md#t-hitrate10)

**Contenidos asociados:** Por qué NO usar RMSE de rating; Precision@k vs recall@k; MAP@k: precision promediada por posición; NDCG@k con descuento `log2(i+1)`; Leave-one-out vs temporal split; Coverage + diversity (beyond accuracy)

**Fuentes de la clase 220:**

- Aggarwal *Recommender Systems: The Textbook* (Springer, 2016), **cap. 7** — *Evaluating Recommender Systems*.
- Järvelin, K. & Kekäläinen, J. *Cumulated Gain-Based Evaluation of IR Techniques* (ACM TOIS 2002) — paper original de NDCG.
- [`recmetrics`](https://github.com/statisticianinstilettos/recmetrics) — libreria con todas implementadas.
- *Beyond accuracy: evaluating recommender systems by coverage and serendipity* (Ge et al., RecSys 2010).

<a id="t-apymap"></a>

## AP y mAP

Área bajo la curva precisión-recall, y su promedio.

Resume el desempeño de un detector sin atarte a un único umbral de confianza. AP es el área bajo la curva precisión-recall de una clase; mAP es el promedio de las AP de todas las clases y, según el protocolo, también de varios umbrales de IoU. Sirve para comparar modelos bajo el mismo criterio de evaluación. Revisá además las AP por clase, porque el promedio puede ocultar categorías que funcionan mal.

**Cuidado:** Valores calculados con distintos umbrales de IoU o protocolos no son comparables.

**Clases:** [Clase 132 — Localización, detección, segmentación (+ DETR, Segment Anything, YOLOv11)](../../classes/parte-2-deep-learning/132-localizacion-deteccion-yolo-faster-r-cnn-segmentacion-semantica/README.md)

**Términos asociados:** [Precisión / recall](p.md#t-precisionrecall) · [IoU](i.md#t-iou) · [Average precision (AP)](a.md#t-averageprecisionap) · [NMS](n.md#t-nms)

**Fuentes de la clase 132:**

- Géron, **cap. 14** — *Object Detection* y *Semantic Segmentation*.
- Carion et al. (2020), *End-to-End Object Detection with Transformers (DETR)*, ECCV.
- Kirillov et al. (2023), *Segment Anything*, ICCV.
- Ravi et al. (2024), *SAM 2: Segment Anything in Images and Videos*, Meta.
- [Ultralytics YOLOv11 docs](https://docs.ultralytics.com/).
- [Segment Anything project](https://segment-anything.com/).

<a id="t-api"></a>

## API

Un contrato para que un programa pida datos o acciones a otro.

Es el acuerdo sobre cómo un programa le pide algo a otro: qué operaciones existen, qué datos hay que enviar y qué se recibe. Permite usar un servicio sin conocer su implementación. En la web suele tratarse de HTTP y JSON. Como consumidor leés datos de terceros; como productor exponés tu modelo para que otras aplicaciones pidan predicciones, por ejemplo con FastAPI. Cuidá la validación de entradas y el versionado para no romper clientes.

**Ejemplo:** Un servicio que recibe las características de una casa y devuelve el precio estimado.

**Cuidado:** El contrato puede cambiar; manejá campos ausentes y errores.

**Clases:** [Clase 047 — APIs REST con requests](../../classes/parte-0-prerrequisitos/047-apis-rest-con-requests/README.md) · [Clase 199 — APIs con FastAPI sirviendo modelos](../../classes/parte-4-mlops/199-apis-con-fastapi-sirviendo-modelos/README.md)

**Términos asociados:** [Endpoint](e.md#t-endpoint) · [Request](r.md#t-request) · [Response](r.md#t-response) · [REST (REpresentational State Transfer)](r.md#t-restrepresentationalstatetransfer) · [Deployment](d.md#t-deployment)

**Contenidos asociados:** Métodos HTTP: GET, POST, PUT, DELETE; Status codes: 2xx/3xx/4xx/5xx; Params, headers, body; Autenticación: Bearer token, API key; Paginación: offset/limit, cursor, link header; Rate limiting + retry exponencial; `requests.Session` para reuso

**Fuentes de la clase 047:**

- [requests docs](https://requests.readthedocs.io/)
- [urllib3 Retry](https://urllib3.readthedocs.io/en/2.7.0/reference/urllib3.util.html#urllib3.util.Retry)
- [GitHub REST API](https://docs.github.com/en/rest)
- [HTTP status codes (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [httpx docs](https://www.python-httpx.org/)
- [asyncio + Jupyter (autoawait)](https://ipython.readthedocs.io/en/9.12.0/interactive/autoawait.html)

<a id="t-apioovspyplot"></a>

## API OO vs pyplot

**OO**: `fig, ax = plt.subplots(); ax.plot(...)` — explícito, escalable. **pyplot**: `plt.plot(...)` — estilo MATLAB, estado global, menos predecible. Usa OO siempre.

Matplotlib ofrece dos estilos. En el orientado a objetos tenés variables para la figura y los ejes y llamás métodos sobre ellas. En pyplot las funciones actúan sobre la figura y el eje actuales, que quedan implícitos. Para una prueba rápida el segundo alcanza; con varios paneles, funciones o código que se mantiene, el primero evita dibujar en el lugar equivocado.

**Ejemplo:** Una función que recibe un eje y dibuja en él se puede reutilizar en cualquier composición.

**Cuidado:** Mezclar ambos estilos sin saber cuál es el eje actual produce resultados confusos.

**Clases:** [Clase 035 — Matplotlib: anatomía figura/axes](../../classes/parte-0-prerrequisitos/035-matplotlib-anatomia-figura-axes/README.md)

**Términos asociados:** [Axes](a.md#t-axes) · [Figure](f.md#t-figure) · [`plt.subplots(n, m)`](p.md#t-pltsubplotsnm) · [Axes-level](a.md#t-axeslevel)

**Contenidos asociados:** Figure (canvas) → Axes (gráfico) → Artist (elementos); pyplot vs OO API; `fig, ax = plt.subplots()`; `fig.savefig` y formatos; Liberar memoria: `plt.close(fig)`; `plt.rcParams` y stylesheets

**Fuentes de la clase 035:**

- VanderPlas, **cap. 4** § 4.1.
- [matplotlib quick start](https://matplotlib.org/3.10.8/users/explain/quick_start.html)
- [Anatomy of a figure (matplotlib gallery)](https://matplotlib.org/3.10.8/gallery/showcase/anatomy.html)

<a id="t-aplanarflatten"></a>

## Aplanar (flatten)

Convertir MultiIndex a Index plano: `df.reset_index()` (vuelve a default 0..N) o `df.index = ['_'.join(map(str, t)) for t in df.index]` (concatena niveles).

Convierte una estructura jerárquica en una tabla simple, más fácil de exportar, unir o graficar. Con reset_index los niveles de filas pasan a ser columnas normales. Cuando la jerarquía está en las columnas, algo frecuente tras agregar con varias funciones, podés unir los textos de cada tupla en un nombre único. Hacelo al final de la transformación, cuando ya no necesites operar por niveles.

**Ejemplo:** Las columnas monto y sum, jerárquicas, pasan a llamarse monto_sum.

**Cuidado:** reset_index actúa sobre el índice de filas; no aplana nombres de columnas jerárquicos.

**Clases:** [Clase 026 — Pandas: MultiIndex](../../classes/parte-0-prerrequisitos/026-pandas-multiindex/README.md)

**Términos asociados:** [`MultiIndex`](m.md#t-multiindex) · [Named aggregation](n.md#t-namedaggregation) · [Nivel (level)](n.md#t-nivellevel)

**Contenidos asociados:** MultiIndex: motivación; Construcción: tuples, arrays, from_product; Indexación: tuple selector; `stack` / `unstack` — pivot rápido; groupby + multiindex resultado; Cuándo aplanar

**Fuentes de la clase 026:**

- VanderPlas, **cap. 3** § 3.6.
- [pandas MultiIndex user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/advanced.html)

<a id="t-apply"></a>

## `apply`

Aplica función a cada fila (`axis=1`) o columna (`axis=0`) de un DataFrame, o cada elemento de una Series. **Lento** porque itera en Python. Usa solo si vectorización no aplica.

Permite aprovechar una función propia sobre columnas, filas o elementos cuando no existe una operación vectorizada equivalente. En un DataFrame, axis igual a 0 le pasa cada columna y axis igual a 1 cada fila. Es flexible porque puede devolver escalares o Series, pero por lo general ejecuta Python repetidamente y resulta lento en tablas grandes. Antes de usarlo, buscá métodos nativos, aritmética entre columnas, np.where o los accesorios de texto y fechas.

**Ejemplo:** Una regla de negocio que combina varias columnas con lógica difícil de expresar puede escribirse con apply por fila.

**Cuidado:** axis igual a 1 significa que la función recibe una fila, no que opera sobre una columna.

**Clases:** [Clase 024 — Pandas: operaciones y alineación](../../classes/parte-0-prerrequisitos/024-pandas-operaciones-y-alineacion/README.md)

**Términos asociados:** [`map` (Series)](m.md#t-mapseries) · [Operación vectorizada](o.md#t-operacionvectorizada) · [`apply` (groupby)](a.md#t-applygroupby) · [`df.map` (antes `applymap`)](d.md#t-dfmapantesapplymap)

**Contenidos asociados:** Alineación automática por index; `fill_value` para operaciones; `apply` axis=0 vs axis=1; `map` para Series con dict; `df.map` (era `applymap`) — elementwise; Vectorización > apply

**Fuentes de la clase 024:**

- VanderPlas, **cap. 3** § 3.4.
- [pandas — apply, map](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/basics.html#function-application)

<a id="t-applygroupby"></a>

## `apply` (groupby)

El más flexible y el más lento. Cualquier función custom por grupo (puede devolver Series, DataFrame, escalar). Úsalo solo cuando agg/transform/filter no alcanzan.

Entrega cada grupo a una función tuya, que puede devolver un número, una Series o una tabla, y pandas intenta ensamblar los resultados. Esa libertad cubre lógica que no encaja en resumir, transformar o filtrar, pero cuesta rendimiento y hace menos predecible la forma de salida. Probá la función sobre un solo grupo antes de aplicarla a todos. Dejalo como último recurso, cuando las otras opciones no alcanzan.

**Ejemplo:** Devolver las dos ventas más grandes de cada vendedor.

**Cuidado:** La forma del resultado cambia según lo que devuelva la función, y el tratamiento de las columnas de agrupación varió entre versiones.

**Clases:** [Clase 028 — Pandas: groupby (split-apply-combine)](../../classes/parte-0-prerrequisitos/028-pandas-groupby-split-apply-combine/README.md)

**Términos asociados:** [`apply`](a.md#t-apply) · [`agg` (= aggregate)](a.md#t-aggaggregate) · [`transform`](t.md#t-transform) · [Split-apply-combine](s.md#t-splitapplycombine)

**Contenidos asociados:** Split-apply-combine: el patrón; `agg` (= aggregate); `transform`; `filter`; `apply`: el más flexible, el más lento; Múltiples columnas de agrupación

**Fuentes de la clase 028:**

- VanderPlas, **cap. 3** § 3.9.
- [pandas groupby user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/groupby.html)
- Wickham, ["The split-apply-combine strategy for data analysis"](https://www.jstatsoft.org/article/view/v040i01) (J Stat Software, 2011).

<a id="t-aprendizajecontrastivo"></a>

## Aprendizaje contrastivo

Acercar pares correctos y alejar los incorrectos.

Aprende representaciones comparando ejemplos en vez de predecir etiquetas fijas: acerca los pares que corresponden, como una imagen y su texto, y aleja los que no. En CLIP, los demás pares del lote actúan como negativos. Permite aprovechar grandes cantidades de datos emparejados y luego usar el espacio aprendido para búsqueda o clasificación. La calidad de los pares y el tamaño del lote influyen en el resultado.

**Cuidado:** Los falsos negativos, como dos imágenes que admiten la misma descripción, confunden el entrenamiento.

**Clases:** [Clase 146 — CLIP, SigLIP: multimodal embeddings (visión + texto)](../../classes/parte-2-deep-learning/146-clip-siglip-multimodal-embeddings/README.md)

**Términos asociados:** [Dual encoder](d.md#t-dualencoder) · [Embedding multimodal](e.md#t-embeddingmultimodal) · [Temperatura](t.md#t-temperatura) · [Cosine similarity](c.md#t-cosinesimilarity)

**Fuentes de la clase 146:**

- Radford et al. (2021), *CLIP*, ICML.
- Zhai et al. (2023), *Sigmoid Loss for Language Image Pre-Training (SigLIP)*, ICCV.
- [OpenCLIP](https://github.com/mlfoundations/open_clip).
- [LAION-5B](https://laion.ai/) — dataset abierto.

<a id="t-aprendizajenosupervisado"></a>

## Aprendizaje no supervisado

Solo hay `X`, sin `y`. El algoritmo busca estructura: clusters (k-means), componentes (PCA), densidad (DBSCAN), anomalías (isolation forest). Métricas de éxito son menos directas que en supervisado.

Sirve para explorar datos sin una respuesta que predecir. Los algoritmos buscan estructura: grupos de casos parecidos, direcciones que concentran la variación, zonas densas o puntos atípicos. Usalo para segmentar, reducir dimensiones, visualizar o detectar anomalías. Como no hay etiqueta contra la cual comparar, la evaluación combina métricas internas, estabilidad y criterio del dominio. Preparar bien la escala de las variables importa mucho cuando el método se basa en distancias.

**Ejemplo:** Agrupar clientes por comportamiento de compra con k-means.

**Cuidado:** Un algoritmo de clustering puede devolver grupos aunque los datos no tengan grupos reales.

**Clases:** [Clase 050 — Panorama del ML: tipos, batch vs online, instance vs model-based](../../classes/parte-1-machine-learning-clasico/050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md)

**Términos asociados:** [Aprendizaje supervisado](a.md#t-aprendizajesupervisado) · [Aprendizaje semi-supervisado](a.md#t-aprendizajesemisupervisado) · [`StandardScaler`](s.md#t-standardscaler)

**Contenidos asociados:** Qué es ML (Samuel 1959, Mitchell 1997); Aprendizaje supervisado; Aprendizaje no supervisado; Semi-supervisado y auto-supervisado; Aprendizaje por refuerzo; Batch vs online learning; Instance-based vs model-based

**Fuentes de la clase 050:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed., O'Reilly, 2022), **cap. 1** — *The Machine Learning Landscape*.
- [scikit-learn User Guide — Supervised learning](https://scikit-learn.org/1.8/supervised_learning.html)
- [scikit-learn User Guide — Unsupervised learning](https://scikit-learn.org/1.8/unsupervised_learning.html)
- [scikit-learn — Scaling strategies (out-of-core)](https://scikit-learn.org/1.8/computing/scaling_strategies.html) — base teórica de `partial_fit`.
- Mitchell, T. *Machine Learning* (McGraw-Hill, 1997) — definición clásica de aprendizaje (T, P, E).
- [Distill — *A visual exploration of Gaussian Processes*](https://distill.pub/2019/visual-exploration-gaussian-processes/) — bonus para entender model-based no paramétrico.

<a id="t-aprendizajeporrefuerzorl"></a>

## Aprendizaje por refuerzo (RL)

Un *agente* observa el entorno, toma acciones, recibe *recompensa* (positiva o negativa), aprende una *política* que maximiza recompensa acumulada. Distinto de supervisado: no hay "respuesta correcta", solo señal de recompensa. Ej: AlphaGo, robots, trading bots.

Sirve para problemas de decisiones en secuencia, donde cada acción cambia lo que viene después. Un agente observa la situación, actúa y recibe una recompensa, y con la experiencia aprende una política que busca maximizar la recompensa acumulada. No hay una respuesta correcta para cada paso, y el beneficio puede llegar tarde. Usalo en juegos, control o robótica, idealmente con un simulador. Para predecir a partir de un historial fijo, el aprendizaje supervisado es más simple.

**Ejemplo:** Un programa que aprende a jugar probando jugadas y recibiendo el resultado de la partida.

**Cuidado:** Una recompensa mal diseñada puede producir conductas que la maximizan sin lograr lo que querías.

**Clases:** [Clase 050 — Panorama del ML: tipos, batch vs online, instance vs model-based](../../classes/parte-1-machine-learning-clasico/050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md)

**Términos asociados:** [Aprendizaje supervisado](a.md#t-aprendizajesupervisado) · [Aprendizaje no supervisado](a.md#t-aprendizajenosupervisado) · [Online learning (incremental)](o.md#t-onlinelearningincremental)

**Contenidos asociados:** Qué es ML (Samuel 1959, Mitchell 1997); Aprendizaje supervisado; Aprendizaje no supervisado; Semi-supervisado y auto-supervisado; Aprendizaje por refuerzo; Batch vs online learning; Instance-based vs model-based

**Fuentes de la clase 050:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed., O'Reilly, 2022), **cap. 1** — *The Machine Learning Landscape*.
- [scikit-learn User Guide — Supervised learning](https://scikit-learn.org/1.8/supervised_learning.html)
- [scikit-learn User Guide — Unsupervised learning](https://scikit-learn.org/1.8/unsupervised_learning.html)
- [scikit-learn — Scaling strategies (out-of-core)](https://scikit-learn.org/1.8/computing/scaling_strategies.html) — base teórica de `partial_fit`.
- Mitchell, T. *Machine Learning* (McGraw-Hill, 1997) — definición clásica de aprendizaje (T, P, E).
- [Distill — *A visual exploration of Gaussian Processes*](https://distill.pub/2019/visual-exploration-gaussian-processes/) — bonus para entender model-based no paramétrico.

<a id="t-aprendizajesemisupervisado"></a>

## Aprendizaje semi-supervisado

Mezcla — pocas instancias etiquetadas + muchas sin etiqueta. Típico cuando etiquetar es caro (imagenes médicas, audio transcripto). Google Photos lo usa para clusterear caras y pedirte el nombre solo del cluster.

Atiende el caso frecuente en que hay muchos datos pero etiquetarlos es caro. Combina pocos ejemplos con respuesta y muchos sin ella, aprovechando la estructura de estos últimos: si dos casos son muy parecidos o pertenecen al mismo grupo, probablemente compartan etiqueta. Usalo cuando el etiquetado exige expertos o tiempo, como en imágenes médicas o audio. Compará siempre contra un modelo entrenado solo con lo etiquetado.

**Ejemplo:** Agrupar rostros parecidos y pedir un nombre por grupo en lugar de por foto.

**Cuidado:** Si las etiquetas inferidas son erróneas, el modelo puede reforzar sus propios errores.

**Clases:** [Clase 050 — Panorama del ML: tipos, batch vs online, instance vs model-based](../../classes/parte-1-machine-learning-clasico/050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md)

**Términos asociados:** [Aprendizaje supervisado](a.md#t-aprendizajesupervisado) · [Aprendizaje no supervisado](a.md#t-aprendizajenosupervisado) · [Etiqueta (`y`)](e.md#t-etiquetay)

**Contenidos asociados:** Qué es ML (Samuel 1959, Mitchell 1997); Aprendizaje supervisado; Aprendizaje no supervisado; Semi-supervisado y auto-supervisado; Aprendizaje por refuerzo; Batch vs online learning; Instance-based vs model-based

**Fuentes de la clase 050:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed., O'Reilly, 2022), **cap. 1** — *The Machine Learning Landscape*.
- [scikit-learn User Guide — Supervised learning](https://scikit-learn.org/1.8/supervised_learning.html)
- [scikit-learn User Guide — Unsupervised learning](https://scikit-learn.org/1.8/unsupervised_learning.html)
- [scikit-learn — Scaling strategies (out-of-core)](https://scikit-learn.org/1.8/computing/scaling_strategies.html) — base teórica de `partial_fit`.
- Mitchell, T. *Machine Learning* (McGraw-Hill, 1997) — definición clásica de aprendizaje (T, P, E).
- [Distill — *A visual exploration of Gaussian Processes*](https://distill.pub/2019/visual-exploration-gaussian-processes/) — bonus para entender model-based no paramétrico.

<a id="t-aprendizajesupervisado"></a>

## Aprendizaje supervisado

El dataset trae cada instancia con su etiqueta (`y`). El algoritmo aprende un mapeo `f: X → y`. Sub-divisiones: *clasificación* (y categórica) y *regresión* (y continua). Ejemplos: spam filter, predicción de precio de casa.

Se usa cuando querés predecir algo y tenés ejemplos del pasado con la respuesta conocida. El algoritmo ajusta una relación entre las características y la etiqueta, y después la aplica a casos nuevos. Si la respuesta es una categoría es clasificación; si es un número, regresión. Su calidad se mide comparando predicciones con respuestas en datos no usados para entrenar. Antes de elegirlo, verificá que las etiquetas existan, sean confiables y estén definidas de forma consistente.

**Ejemplo:** Predecir el precio de una casa a partir de ventas anteriores con sus características.

**Cuidado:** El modelo hereda los errores y sesgos de las etiquetas.

**Clases:** [Clase 050 — Panorama del ML: tipos, batch vs online, instance vs model-based](../../classes/parte-1-machine-learning-clasico/050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md)

**Términos asociados:** [Aprendizaje no supervisado](a.md#t-aprendizajenosupervisado) · [Etiqueta (`y`)](e.md#t-etiquetay) · [Feature (`X`)](f.md#t-featurex) · [Generalización](g.md#t-generalizacion)

**Contenidos asociados:** Qué es ML (Samuel 1959, Mitchell 1997); Aprendizaje supervisado; Aprendizaje no supervisado; Semi-supervisado y auto-supervisado; Aprendizaje por refuerzo; Batch vs online learning; Instance-based vs model-based

**Fuentes de la clase 050:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed., O'Reilly, 2022), **cap. 1** — *The Machine Learning Landscape*.
- [scikit-learn User Guide — Supervised learning](https://scikit-learn.org/1.8/supervised_learning.html)
- [scikit-learn User Guide — Unsupervised learning](https://scikit-learn.org/1.8/unsupervised_learning.html)
- [scikit-learn — Scaling strategies (out-of-core)](https://scikit-learn.org/1.8/computing/scaling_strategies.html) — base teórica de `partial_fit`.
- Mitchell, T. *Machine Learning* (McGraw-Hill, 1997) — definición clásica de aprendizaje (T, P, E).
- [Distill — *A visual exploration of Gaussian Processes*](https://distill.pub/2019/visual-exploration-gaussian-processes/) — bonus para entender model-based no paramétrico.

<a id="t-arbolsimetrico"></a>

## Árbol simétrico

Todos los nodos de un mismo nivel hacen la misma pregunta.

En un árbol simétrico, u oblivious, todos los nodos de un mismo nivel usan la misma columna y el mismo umbral. Es la estructura característica de CatBoost. Esa restricción hace cada árbol menos flexible, lo que actúa como regularización, y permite predecir muy rápido porque el camino se resume en una secuencia fija de respuestas. Es atractivo cuando necesitás inferencia veloz y resultados robustos sin demasiado ajuste.

**Cuidado:** Cada árbol por sí solo expresa menos que uno asimétrico de igual profundidad.

**Clases:** [Clase 089 — XGBoost, LightGBM y CatBoost](../../classes/parte-1-machine-learning-clasico/089-xgboost-lightgbm-catboost/README.md)

**Términos asociados:** [Level-wise](l.md#t-levelwise) · [Leaf-wise](l.md#t-leafwise) · [Target statistics](t.md#t-targetstatistics) · [Regularización](r.md#t-regularizacion)

**Fuentes de la clase 089:**

- **XGBoost docs** — <https://xgboost.readthedocs.io/>
- **LightGBM docs** — <https://lightgbm.readthedocs.io/>
- **CatBoost docs** — <https://catboost.ai/docs/>
- Chen, T. & Guestrin, C. (2016). *XGBoost: A Scalable Tree Boosting System*. KDD. <https://arxiv.org/abs/1603.02754>
- Ke, G. et al. (2017). *LightGBM: A Highly Efficient Gradient Boosting Decision Tree*. NeurIPS.
- Prokhorenkova, L. et al. (2018). *CatBoost: unbiased boosting with categorical features*. NeurIPS. <https://arxiv.org/abs/1706.09516>
- Géron, A. *Hands-On Machine Learning*, **cap. 7** (Ensemble Learning — mención a XGBoost).

<a id="t-argminargmax"></a>

## `argmin` / `argmax`

Devuelven el **índice** del extremo (no el valor). `arr.argmax()` = posición del máximo; `arr[arr.argmax()]` = valor máximo. Con `axis=` devuelven array de índices por fila/columna.

Responden dónde está el extremo, no cuánto vale. Eso permite recuperar el nombre, la fecha u otro dato asociado que está en la misma posición de otro array. Sin eje, la posición se cuenta sobre el array aplanado; con eje, obtenés una posición por fila o columna. Si hay empates, devuelven la primera aparición. Para varios mejores, mirá `argsort` o la partición.

**Ejemplo:** `nombres[puntajes.argmax()]` obtiene quién tiene el puntaje más alto.

**Cuidado:** Tomar el índice devuelto como si fuera el valor máximo.

**Clases:** [Clase 016 — NumPy: agregaciones](../../classes/parte-0-prerrequisitos/016-numpy-agregaciones/README.md)

**Términos asociados:** [Índice](i.md#t-indice) · [`argsort`](a.md#t-argsort) · [Agregación / reducción](a.md#t-agregacionreduccion)

**Contenidos asociados:** Reducciones básicas; Eje: el bug más común; Variantes NaN-aware; Acumulativas; argmin/argmax; `all` y `any`

**Fuentes de la clase 016:**

- VanderPlas, **cap. 2** § 2.4.
- [NumPy statistics functions](https://numpy.org/doc/2.4/reference/routines.statistics.html)

<a id="t-argsort"></a>

## `argsort`

Devuelve los **índices** que ordenarían el array. `idx = arr.argsort(); ordenado = arr[idx]`. Base de top-K, rankings, alineación entre arrays correlacionados.

Resuelve el problema de ordenar una cosa según otra. En lugar de devolver valores ordenados, devuelve las posiciones en el orden en que habría que tomarlos, y podés aplicarlas a varios arrays para que sigan alineados. Para orden descendente se suele invertir el resultado. Si solo querés unos pocos extremos de un conjunto grande, la partición evita ordenar todo. No modifica el array original.

**Ejemplo:** `nombres[np.argsort(puntajes)]` ordena los nombres de menor a mayor puntaje.

**Cuidado:** Usarlo sobre una matriz esperando mover filas completas.

**Clases:** [Clase 019 — NumPy: ordenamiento y búsqueda](../../classes/parte-0-prerrequisitos/019-numpy-ordenamiento-y-busqueda/README.md)

**Términos asociados:** [Fancy indexing](f.md#t-fancyindexing) · [Top-K](t.md#t-topk) · [`np.partition`](n.md#t-nppartition) · [`np.sort` vs `arr.sort()`](n.md#t-npsortvsarrsort)

**Contenidos asociados:** `np.sort` vs `arr.sort()`; `argsort`: el truco del top-K; Ordenamiento por eje; `np.partition` para top-K; `np.searchsorted` — binaria O(log n); `np.unique`

**Fuentes de la clase 019:**

- VanderPlas, **cap. 2** § 2.8.
- [NumPy sorting reference](https://numpy.org/doc/2.4/reference/routines.sort.html)

<a id="t-argumento"></a>

## Argumento

El valor concreto que pasás al llamar (`f(100)`).

Es el dato real que entra a la función en una llamada concreta. Puede asignarse por posición, según el orden de los parámetros, o por nombre, que hace la intención más clara. Python recibe la referencia al objeto, no una copia: si es mutable y la función lo modifica, quien llamó lo nota. Usá nombres cuando haya varios valores del mismo tipo fáciles de confundir.

**Ejemplo:** En `dividir(total=100, partes=4)`, 100 y 4 son argumentos pasados por nombre.

**Cuidado:** Poner un argumento posicional después de uno nombrado es un error de sintaxis.

**Clases:** [Clase 008 — Funciones: args, kwargs, lambdas, closures](../../classes/parte-0-prerrequisitos/008-funciones-args-kwargs-lambdas-closures/README.md)

**Términos asociados:** [Parámetro](p.md#t-parametro) · [Función](f.md#t-funcion) · [Mutable](m.md#t-mutable) · [Keyword-only argument](k.md#t-keywordonlyargument)

**Contenidos asociados:** Argumentos: posicional, keyword, default; `*args` y `**kwargs`; Keyword-only con `*` separador; Funciones como objetos; Lambdas: dónde sí y dónde no; Closures: capturando scope

**Fuentes de la clase 008:**

- Ramalho, *Fluent Python* 2e — caps. 7 y 9.
- [Python docs — More on Defining Functions](https://docs.python.org/3.12/tutorial/controlflow.html#more-on-defining-functions)
- [PEP 3102 — Keyword-Only Arguments](https://peps.python.org/pep-3102/)

<a id="t-arquitectura"></a>

## Arquitectura

El plano de la red: qué bloques hay y cómo se conectan.

Es el diseño de la red: qué bloques la forman, en qué orden, con qué dimensiones y cómo se conectan. Determina la cantidad de parámetros, el costo de cómputo y qué tipo de patrones puede aprender con facilidad. En visión podés partir de familias conocidas como ResNet o EfficientNet en lugar de inventar una. Elegí según datos disponibles, precisión requerida y restricciones de latencia o memoria, midiendo en tu hardware.

**Cuidado:** La arquitectura no incluye los valores de los pesos: la misma puede estar sin entrenar o preentrenada.

**Clases:** [Clase 130 — Arquitecturas CNN: LeNet, AlexNet, VGG, GoogLeNet, ResNet, Xception, SENet, EfficientNet, ConvNeXt](../../classes/parte-2-deep-learning/130-arquitecturas-cnn-lenet-alexnet-vgg-googlenet-resnet-xception-senet-ef/README.md)

**Términos asociados:** [Bloque](b.md#t-bloque) · [Conexión residual](c.md#t-conexionresidual) · [Bottleneck](b.md#t-bottleneck) · [Base](b.md#t-base)

**Fuentes de la clase 130:**

- Géron, **cap. 14** — *CNN Architectures*.
- Krizhevsky et al. (2012), *AlexNet*, NeurIPS.
- Simonyan & Zisserman (2014), *VGG*.
- Szegedy et al. (2015), *Inception (GoogLeNet)*, CVPR.
- He et al. (2015), *Deep Residual Learning (ResNet)*, CVPR.
- Chollet (2017), *Xception*.
- Hu et al. (2018), *Squeeze-and-Excitation Networks*, CVPR.
- Tan & Le (2019), *EfficientNet*, ICML.
- Liu et al. (2022), *A ConvNet for the 2020s (ConvNeXt)*, CVPR.

<a id="t-arrayndarray"></a>

## Array (`ndarray`)

Una grilla de valores del mismo tipo.

Pensalo como una tabla o grilla donde todo es del mismo tipo, con una o varias dimensiones. Esa uniformidad permite calcular sobre todos los elementos a la vez de manera eficiente. Es la base de gran parte del ecosistema de datos en Python. Usalo para datos numéricos con forma regular; para mezclas de texto, fechas y números con nombres de columna, un DataFrame de pandas resulta más cómodo.

**Ejemplo:** `np.zeros((2, 3))` crea una grilla de dos filas y tres columnas.

**Cuidado:** Mezclar números y texto convierte todo el array a texto.

**Clases:** [Clase 014 — NumPy: tipos, creación, atributos](../../classes/parte-0-prerrequisitos/014-numpy-tipos-creacion-atributos/README.md) · [Clase 015 — NumPy: ufuncs y vectorización](../../classes/parte-0-prerrequisitos/015-numpy-ufuncs-y-vectorizacion/README.md)

**Términos asociados:** [`ndarray`](n.md#t-ndarray) · [`shape`](s.md#t-shape) · [`dtype`](d.md#t-dtype)

**Contenidos asociados:** `ndarray`: memoria contigua + dtype fijo; Creación: `array`, `zeros`, `arange`, `linspace`; `dtype`: int8/16/32/64, float32/64, bool; Atributos: shape, dtype, ndim, size, nbytes; `astype` y promoción de tipos; `random` moderno: `default_rng(seed)`

**Fuentes de la clase 014:**

- VanderPlas, **cap. 2**, §§ 2.1–2.2 *Understanding Data Types* + *The Basics of NumPy Arrays*.
- [NumPy user guide — Array creation](https://numpy.org/doc/2.4/user/basics.creation.html)
- [NumPy dtypes](https://numpy.org/doc/2.4/reference/arrays.dtypes.html)
- [`Generator` random API](https://numpy.org/doc/2.4/reference/random/generator.html)

<a id="t-arrow"></a>

## Arrow

Formato columnar para datos en **memoria**.

Define cómo representar tablas columnares en memoria de forma estándar e independiente del lenguaje. Así distintas herramientas pueden compartir datos sin convertirlos una y otra vez, a veces sin copiarlos. Es la base interna o el puente de varias librerías de datos. Complementa a Parquet: uno está pensado para trabajar en memoria y el otro para persistir en disco. Reduce el costo de pasar datos entre sistemas.

**Ejemplo:** Una tabla Arrow puede ser consultada por DuckDB sin exportarla antes a un archivo.

**Cuidado:** No toda conversión desde o hacia Arrow es sin copia; depende de los tipos.

**Clases:** [Clase 034 — Parquet, Arrow, PyArrow, DuckDB](../../classes/parte-0-prerrequisitos/034-parquet-arrow-pyarrow-duckdb/README.md)

**Términos asociados:** [Parquet](p.md#t-parquet) · [PyArrow](p.md#t-pyarrow) · [Formato columnar](f.md#t-formatocolumnar) · [DuckDB](d.md#t-duckdb)

**Fuentes de la clase 034:**

- [Apache Arrow project](https://arrow.apache.org/)
- [Apache Parquet docs](https://parquet.apache.org/)
- [DuckDB docs](https://duckdb.org/docs/)
- McKinney (2017 blog), *Apache Arrow and the "10 Things I Hate About pandas"*.

<a id="t-artefacto"></a>

## Artefacto

Archivo producido por la corrida: modelo, gráfico, reporte.

Es cualquier archivo que produce una corrida y conviene conservar: el modelo serializado, un gráfico, un reporte o una tabla de predicciones. Guardarlo ligado al run permite recuperar exactamente lo que se evaluó, no solo sus números. En CI, además, es la forma de pasar archivos entre jobs que corren en máquinas distintas. Registralo siempre que luego quieras desplegar, auditar o comparar el resultado.

**Ejemplo:** El modelo entrenado y su matriz de confusión guardados dentro del mismo run.

**Cuidado:** Cargar un pickle puede ejecutar código: usá solo artefactos de un origen que controlás.

**Clases:** [Clase 195 — Versionado de modelos y experimentos con MLflow](../../classes/parte-4-mlops/195-versionado-de-modelos-y-experimentos-con-mlflow/README.md)

**Términos asociados:** [Run](r.md#t-run) · [Job](j.md#t-job) · [Model Registry](m.md#t-modelregistry) · [`joblib.dump` / `joblib.load`](j.md#t-joblibdumpjoblibload)

**Contenidos asociados:** Tracking server: backend store + artifact store; Runs, experiments, tags; `log_param`, `log_metric`, `log_artifact`, `log_model`; Autolog por framework (sklearn, PyTorch, XGBoost, LightGBM); Model Registry + stages; MLflow Models flavor (`pyfunc`, `sklearn`, `pytorch`, ...)

**Fuentes de la clase 195:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 6** (experimentos) y **cap. 11** (model serving).
- [MLflow Docs](https://mlflow.org/docs/2.19.0/) — Tracking + Model Registry + Models.
- [`mlflow.sklearn.autolog`](https://mlflow.org/docs/2.19.0/python_api/mlflow.sklearn.html#mlflow.sklearn.autolog) — qué se captura automáticamente.
- [MLflow Model Registry](https://mlflow.org/docs/2.19.0/model-registry.html) — stages, aliases (2.5+), webhooks.
- [Comparativa MLflow vs W&B vs Neptune (2024)](https://neptune.ai/blog/mlflow-vs-wandb-vs-neptune) — tomar con grano de sal (parte interesada).

<a id="t-artist"></a>

## Artist

Todo lo dibujado: lines (Line2D), puntos (PathCollection), texto, leyenda. Cada element es un Artist con propiedades modificables.

En matplotlib todo lo visible es un objeto de este tipo: figura, ejes, líneas, textos, parches y leyendas. Esa jerarquía permite modificar cualquier elemento después de crearlo. Muchas funciones de graficado devuelven los artistas generados, y podés guardarlos para cambiar color, grosor o transparencia, o para construir una leyenda a medida y animaciones. Entenderlo te ayuda cuando una opción no aparece como argumento.

**Ejemplo:** Guardar la línea devuelta por plot y cambiar su grosor más tarde.

**Cuidado:** plot devuelve una lista de líneas, no una sola; hay que desempaquetarla.

**Clases:** [Clase 035 — Matplotlib: anatomía figura/axes](../../classes/parte-0-prerrequisitos/035-matplotlib-anatomia-figura-axes/README.md)

**Términos asociados:** [Figure](f.md#t-figure) · [Axes](a.md#t-axes) · [Leyenda (`ax.legend`)](l.md#t-leyendaaxlegend)

**Contenidos asociados:** Figure (canvas) → Axes (gráfico) → Artist (elementos); pyplot vs OO API; `fig, ax = plt.subplots()`; `fig.savefig` y formatos; Liberar memoria: `plt.close(fig)`; `plt.rcParams` y stylesheets

**Fuentes de la clase 035:**

- VanderPlas, **cap. 4** § 4.1.
- [matplotlib quick start](https://matplotlib.org/3.10.8/users/explain/quick_start.html)
- [Anatomy of a figure (matplotlib gallery)](https://matplotlib.org/3.10.8/gallery/showcase/anatomy.html)

<a id="t-asha"></a>

## ASHA

Successive halving sin esperar a que termine toda la ronda.

ASHA es la versión asincrónica de successive halving. En lugar de esperar que todos los trials de una ronda terminen, evalúa cada uno al llegar a un punto de control y decide si promoverlo o detenerlo con la información disponible. Así los trabajadores no quedan ociosos y escala bien en paralelo. Usalo cuando tengas muchas configuraciones y reportes intermedios informativos.

**Cuidado:** Un período de gracia demasiado corto puede descartar modelos lentos para arrancar.

**Clases:** [Clase 106 — Ray Tune: HPO distribuido y a escala](../../classes/parte-2-deep-learning/106-ray-tune-hpo-distribuido/README.md)

**Términos asociados:** [Successive halving](s.md#t-successivehalving) · [Scheduler](s.md#t-scheduler) · [PBT](p.md#t-pbt) · [Pruner](p.md#t-pruner)

**Fuentes de la clase 106:**

- Liaw et al. (2018), *Tune: A Research Platform for Distributed Model Selection and Training*.
- Li et al. (2018), *ASHA*.
- Jaderberg et al. (2017), *Population Based Training*, DeepMind.
- [Ray Tune docs](https://docs.ray.io/en/releases-2.57.0/tune/index.html).

<a id="t-asignacionestable"></a>

## Asignación estable

El mismo usuario cae siempre en el mismo grupo.

Evita que una persona salte entre modelos de un pedido a otro, lo que confundiría su experiencia y arruinaría la comparación. Se calcula un hash del identificador junto con el nombre del experimento y se lo convierte en un balde numerado; los baldes bajo cierto límite reciben la variante nueva. Al ampliar el porcentaje, quienes ya estaban permanecen. Usalo en canary y pruebas A/B.

**Ejemplo:** Quien cae en el balde 12 queda fuera con un 10% y entra con un 25%.

**Cuidado:** En Python no uses hash() para textos: cambia entre procesos.

**Clases:** [Clase 204 — Shadow deployment y canary releases](../../classes/parte-4-mlops/204-shadow-deployment-y-canary-releases/README.md)

**Términos asociados:** [Canary](c.md#t-canary) · [Hash](h.md#t-hash) · [A/B test](a.md#t-abtest) · [Control (A) y variante (B)](c.md#t-controlayvarianteb)

**Contenidos asociados:** Shadow vs canary vs blue-green vs A/B; Implementación: app-level vs infra-level; Métrica de "salud" del canary; Rollback automático; Análisis de shadow data; A/B test riguroso

**Fuentes de la clase 204:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 11** — *Model Deployment* y *Continuous Delivery*.
- Fowler, M. — [*CanaryRelease*](https://martinfowler.com/bliki/CanaryRelease.html) y [*BlueGreenDeployment*](https://martinfowler.com/bliki/BlueGreenDeployment.html).
- [Istio Traffic Splitting tutorial](https://istio.io/latest/docs/tasks/traffic-management/traffic-shifting/).
- Kohavi, R. et al. *Trustworthy Online Controlled Experiments* (Cambridge, 2020) — la biblia del A/B test.
- [LaunchDarkly](https://launchdarkly.com/) / [Unleash](https://www.getunleash.io/) — feature flags as a service.

<a id="t-asr"></a>

## ASR

Reconocimiento automático del habla: de audio a texto.

El reconocimiento automático del habla convierte audio en texto. El sistema representa la señal, a menudo como espectrograma, y un modelo genera la transcripción; Whisper además puede detectar el idioma y traducir al inglés. Se usa para subtitular, indexar grabaciones o construir interfaces por voz. La calidad depende del ruido, el acento y el vocabulario, así que medila con audio parecido al de tu caso.

**Ejemplo:** Transcribir una reunión grabada y generar subtítulos.

**Cuidado:** En silencios o audio ruidoso, algunos modelos inventan texto.

**Clases:** [Clase 147 — Whisper: ASR, transcripción, traducción de audio](../../classes/parte-2-deep-learning/147-whisper-asr-audio-transcripcion-traduccion/README.md)

**Términos asociados:** [WER](w.md#t-wer) · [Espectrograma](e.md#t-espectrograma) · [Frecuencia de muestreo](f.md#t-frecuenciademuestreo) · [Chunk](c.md#t-chunk) · [SRT](s.md#t-srt)

**Fuentes de la clase 147:**

- Radford et al. (2022), *Robust Speech Recognition via Large-Scale Weak Supervision*, OpenAI.
- [Whisper repo](https://github.com/openai/whisper).
- [Distil-Whisper](https://github.com/huggingface/distil-whisper).
- [Insanely Fast Whisper](https://github.com/Vaibhavs10/insanely-fast-whisper).

<a id="t-assetdagster"></a>

## Asset (Dagster)

Un dato persistente que querés tener actualizado: tabla, archivo, modelo.

Cambia el foco de qué pasos corrieron a qué datos existen y si están al día. Un asset representa algo persistente, como una tabla, un archivo o un modelo, junto con la función que lo produce y de qué otros depende. Dagster arma el grafo a partir de esas dependencias y permite ver el linaje. Usalo cuando tu trabajo gira alrededor de productos de datos que otros consumen.

**Ejemplo:** Un reporte que depende de un promedio, que a su vez depende de los precios.

**Clases:** [Clase 209 — Pipelines con Prefect o Dagster](../../classes/parte-5-ingenieria-de-datos/209-pipelines-con-prefect-o-dagster/README.md)

**Términos asociados:** [Materializar](m.md#t-materializar) · [Desactualizado](d.md#t-desactualizado) · [Flow (Prefect)](f.md#t-flowprefect)

**Contenidos asociados:** Prefect 3: flows, tasks, deployments; Work pools + workers; Dagster: asset-oriented vs task-oriented; Software-defined assets (SDA); Scheduling: cron, interval, event-driven; Cuándo migrar de Airflow

**Fuentes de la clase 209:**

- [Prefect 3 docs](https://docs.prefect.io/) — empezar por *Quickstart*.
- [Dagster docs](https://docs.dagster.io/) — *Concepts → Assets*.
- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 8**.
- [*Prefect vs Airflow* (Prefect, 2024)](https://www.prefect.io/blog/airflow-vs-prefect) — sesgado pero útil.
- [`dagster-dbt` integration](https://docs.dagster.io/integrations/dbt) — el combo más usado.

<a id="t-ate"></a>

## ATE

Efecto promedio en la población.

Sigla de average treatment effect: el efecto promedio del tratamiento en la población, o sea la diferencia esperada entre que todos lo reciban y que nadie lo reciba. Un experimento aleatorizado permite estimarlo comparando medias; con datos observacionales requiere supuestos de identificación explícitos. Usalo para decidir sobre medidas que se aplican a todos por igual. Es una de las preguntas causales más comunes en la práctica.

**Cuidado:** Puede esconder efectos opuestos entre subgrupos: un promedio cercano a cero no implica que no afecte a nadie.

**Clases:** [Clase 189 — DoubleML / EconML: Machine Learning para causalidad](../../classes/parte-3-estadistica-inferencial/189-doubleml-econml-ml-para-causalidad/README.md)

**Términos asociados:** [CATE](c.md#t-cate) · [Uplift](u.md#t-uplift) · [Tratamiento (`T`)](t.md#t-tratamientot) · [Contrafactual](c.md#t-contrafactual)

**Fuentes de la clase 189:**

- Chernozhukov, Chetverikov, Demirer et al. (2018), *Double/Debiased Machine Learning*, Econometrics Journal.
- Athey & Wager (2019), *Estimating Treatment Effects with Causal Forests*.
- Imbens (2020), *Potential Outcome and Directed Acyclic Graph Approaches to Causality*.
- [DoubleML docs](https://docs.doubleml.org/), [EconML docs](https://econml.azurewebsites.net/).

<a id="t-atributo"></a>

## Atributo

Un dato guardado en el objeto (`alumno.nombre`).

Es donde un objeto recuerda su información. Se accede con un punto y puede leerse o modificarse según el diseño de la clase. Los atributos de instancia se asignan normalmente en `__init__` usando `self` y son propios de cada objeto; los de clase se definen en el cuerpo y se comparten. Usalos para datos que describen al objeto, no para resultados temporales de un cálculo.

**Ejemplo:** `self.nombre = nombre` guarda el nombre en cada alumno.

**Cuidado:** Escribir mal el nombre al asignar crea un atributo nuevo sin avisar.

**Clases:** [Clase 010 — OOP básico, dataclasses, herencia](../../classes/parte-0-prerrequisitos/010-oop-basico-dataclasses-herencia/README.md) · [Clase 048 — Web scraping con BeautifulSoup](../../classes/parte-0-prerrequisitos/048-web-scraping-con-beautifulsoup/README.md) · [Clase 218 — Content-based filtering](../../classes/parte-6-sistemas-de-recomendacion/218-content-based-filtering/README.md)

**Términos asociados:** [Instancia](i.md#t-instancia) · [Clase](c.md#t-clase) · [Método](m.md#t-metodo) · [Composición](c.md#t-composicion)

**Contenidos asociados:** Clase mínima: `__init__` + atributos + métodos; `@dataclass(frozen=True)`; Herencia + `super()`; Composición > herencia; Métodos dunder; `dataclass` vs `NamedTuple` vs `TypedDict`

**Fuentes de la clase 010:**

- Ramalho, *Fluent Python* 2e — caps. 5, 11, 14.
- [`dataclasses` docs](https://docs.python.org/3.12/library/dataclasses.html)
- [Python Tutorial — Classes](https://docs.python.org/3.12/tutorial/classes.html)

<a id="t-atributosensible"></a>

## Atributo sensible

Característica como sexo, edad u origen sobre la que querés auditar.

Es una característica de las personas respecto de la cual querés comprobar que no haya trato desigual, como sexo, edad u origen. Aunque no se use como entrada, hace falta conocerla para medir diferencias entre grupos. Qué atributos considerar depende del contexto y la normativa. Guardarlos exige base legal, control de acceso y cuidado, y conviene mirar también cruces entre ellos.

**Ejemplo:** Calcular el recall por separado según el grupo.

**Cuidado:** Quitar la columna no elimina el sesgo, porque otras pueden reconstruirla.

**Clases:** [Clase 223 — Tipos de sesgo algorítmico y orígenes](../../classes/parte-7-etica-fairness-privacidad/223-tipos-de-sesgo-algoritmico-y-origenes/README.md)

**Términos asociados:** [Proxy](p.md#t-proxy) · [Sesgo algorítmico](s.md#t-sesgoalgoritmico) · [Dato personal](d.md#t-datopersonal) · [Base legal](b.md#t-baselegal)

**Contenidos asociados:** Sesgo histórico; Sesgo de representación; Sesgo de medición; Sesgo de agregación; Sesgo de evaluación; Sesgo de despliegue

**Fuentes de la clase 223:**

- Suresh, H., Guttag, J. [*A Framework for Understanding Sources of Harm throughout the ML Life Cycle*](https://arxiv.org/abs/1901.10002) (EAAMO 2021) — el framework canónico de los 6 tipos.
- Buolamwini, J., Gebru, T. [*Gender Shades: Intersectional Accuracy Disparities in Commercial Gender Classification*](http://proceedings.mlr.press/v81/buolamwini18a.html) (FAT* 2018) — el paper que disparó la auditoría algorítmica.
- Barocas, S., Hardt, M., Narayanan, A. [*Fairness and Machine Learning: Limitations and Opportunities*](https://fairmlbook.org/) (MIT Press, 2023) — caps. 1-2 (libre online).
- Mehrabi, N. et al. [*A Survey on Bias and Fairness in Machine Learning*](https://arxiv.org/abs/1908.09635) (ACM Computing Surveys, 2021).
- Angwin, J. et al. [*Machine Bias*](https://www.propublica.org/article/machine-bias-risk-assessments-in-criminal-sentencing) (ProPublica, 2016) — la investigación sobre COMPAS.
- Dastin, J. [*Amazon scraps secret AI recruiting tool that showed bias against women*](https://www.reuters.com/article/idUSKCN1MK0AG/) (Reuters, 2018).

<a id="t-attentionmask"></a>

## `attention_mask`

1 para tokens reales, 0 para relleno.

Indica a qué posiciones puede prestar atención el modelo. En las entradas de Transformers vale uno para tokens reales y cero para relleno, de modo que el padding no influya en el resultado. El tokenizer la devuelve junto con los identificadores y tenés que pasarla al modelo, especialmente con lotes de largos distintos. Las máscaras causales, relacionadas, impiden además mirar posiciones futuras.

**Cuidado:** Las convenciones varían entre librerías: en algunas capas el valor verdadero significa bloquear.

**Clases:** [Clase 145 — Hugging Face Transformers (uso práctico)](../../classes/parte-2-deep-learning/145-hugging-face-transformers-uso-practico/README.md)

**Términos asociados:** [Padding y máscara](p.md#t-paddingymascara) · [`input_ids`](i.md#t-inputids) · [Tokenizer](t.md#t-tokenizer) · [Causal](c.md#t-causal)

**Fuentes de la clase 145:**

- [Hugging Face Transformers docs](https://huggingface.co/docs/transformers/v5.15.1/en/).
- [Hugging Face course](https://huggingface.co/learn/nlp-course) — el mejor recurso gratuito para empezar.
- Wolf et al. (2020), *Transformers: State-of-the-Art Natural Language Processing*, EMNLP demo.

<a id="t-auc"></a>

## AUC

Calidad del ordenamiento: 0.5 es azar y 1 es perfecto.

El área bajo la curva ROC mide qué tan bien un modelo ordena: la probabilidad de que un positivo elegido al azar reciba un puntaje mayor que un negativo. No depende de un umbral particular. Usala para comparar capacidad de discriminación en clasificación binaria. Hay que calcularla con puntajes o probabilidades, no con clases ya decididas. Con positivos muy escasos, revisá además la curva de precisión y recall.

**Ejemplo:** `roc_auc_score(y_val, modelo.predict_proba(X_val)[:, 1])`

**Cuidado:** Un valor menor que el azar puede indicar etiquetas o puntajes invertidos, y una buena AUC no asegura probabilidades calibradas.

**Clases:** [Clase 055 — Feature Engineering avanzado: target encoding + MICE imputation](../../classes/parte-1-machine-learning-clasico/055-feature-engineering-avanzado-target-encoding-mice/README.md) · [Clase 066 — Curva ROC y AUC](../../classes/parte-1-machine-learning-clasico/066-curva-roc-y-auc/README.md)

**Términos asociados:** [`scoring`](s.md#t-scoring) · [Baseline](b.md#t-baseline) · [Target leakage](t.md#t-targetleakage) · [Métrica vs función de costo](m.md#t-metricavsfunciondecosto)

**Fuentes de la clase 055:**

- Micci-Barreca (2001), *A Preprocessing Scheme for High-Cardinality Categorical Attributes*.
- Van Buuren (2018), *Flexible Imputation of Missing Data* (libro gratuito).
- [category_encoders docs](https://contrib.scikit-learn.org/category_encoders/).
- [`sklearn IterativeImputer`](https://scikit-learn.org/1.8/modules/generated/sklearn.impute.IterativeImputer.html).

<a id="t-aucareaunderthecurve"></a>

## AUC (Area Under the Curve)

Área bajo la curva ROC. Probabilidad de que el modelo asigne mayor score a un positivo aleatorio que a un negativo aleatorio. `0.5` = azar, `1.0` = perfecto, `<0.5` = ordena peor que el azar (revisá signo, columna y etiquetas).

Resume la curva ROC en un número que mide qué tan bien ordena el modelo: la probabilidad de que un positivo tomado al azar reciba más puntaje que un negativo tomado al azar. Usalo para comparar modelos antes de fijar el umbral. No informa calibración, costos ni cuántas alarmas serán ciertas, y dos curvas con igual área pueden diferir justo en la zona donde vas a operar.

**Clases:** [Clase 066 — Curva ROC y AUC](../../classes/parte-1-machine-learning-clasico/066-curva-roc-y-auc/README.md)

**Términos asociados:** [Curva ROC (Receiver Operating Characteristic)](c.md#t-curvarocreceiveroperatingcharacteristic) · [Discriminación](d.md#t-discriminacion) · [Diagonal de azar](d.md#t-diagonaldeazar) · [Average precision (AP)](a.md#t-averageprecisionap)

**Contenidos asociados:** TPR (recall) y FPR; Curva ROC con `roc_curve`; AUC con `roc_auc_score`; Diagonal de azar y modelo perfecto; ROC vs Precision-Recall; Comparación de modelos

**Fuentes de la clase 066:**

- Géron, **cap. 3** § *The ROC Curve* y § *Precision/Recall Trade-off*.
- [scikit-learn — `roc_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_curve.html)
- [scikit-learn — `roc_auc_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_auc_score.html)
- [scikit-learn — *Precision-Recall vs ROC*](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)
- Saito & Rehmsmeier (2015), *The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets*.

<a id="t-augmentation"></a>

## Augmentation

Variar las imágenes de entrenamiento sin cambiar su etiqueta.

Con pocos datos, la red memoriza detalles irrelevantes. La augmentation genera variantes durante el entrenamiento, como giros, recortes o cambios de brillo, que conservan la etiqueta, así el modelo ve más diversidad y aprende a ignorar esas diferencias. Se aplica al vuelo y solo al conjunto de entrenamiento. Elegí transformaciones que reflejen variaciones reales de tu problema. En detección o segmentación, las cajas y máscaras deben transformarse igual.

**Cuidado:** Una transformación que cambia el significado de la etiqueta introduce ruido.

**Clases:** [Clase 131 — Transfer learning con CNNs preentrenadas](../../classes/parte-2-deep-learning/131-transfer-learning-con-cnns-preentrenadas/README.md) · [Clase 231 — Capstone 3: visión por computadora con transfer learning](../../classes/parte-8-capstones/231-capstone-3-vision-por-computadora-con-transfer-learning/README.md)

**Términos asociados:** [Invariancia](i.md#t-invariancia) · [Preprocesamiento](p.md#t-preprocesamiento) · [Sobreajuste](s.md#t-sobreajuste) · [Bounding box](b.md#t-boundingbox)

**Fuentes de la clase 131:**

- Géron, **cap. 14** — *Using Pretrained Models from Keras*.
- Yosinski et al. (2014), *How transferable are features in deep neural networks?*, NeurIPS.
- Cubuk et al. (2020), *RandAugment*.
- [Keras — Image data preprocessing](https://keras.io/api/data_loading/image/).

<a id="t-autograd"></a>

## Autograd

El sistema que recorre ese grafo al revés para obtener gradientes.

Calcular derivadas a mano para millones de parámetros sería inviable y propenso a errores. Autograd, el sistema de PyTorch, registra las operaciones sobre tensores que piden gradiente y, al llamar backward, recorre ese registro al revés aplicando la regla de la cadena. Vos definís solo el cálculo hacia adelante. Cuando no necesitás gradientes, como en evaluación, usá torch.no_grad() para ahorrar memoria y tiempo.

**Cuidado:** Por defecto libera el grafo después del primer backward; volver a llamarlo da error.

**Clases:** [Clase 122 — PyTorch fundamentos: tensores, autograd, nn.Module](../../classes/parte-2-deep-learning/122-pytorch-fundamentos-tensores-autograd/README.md)

**Términos asociados:** [Grafo de cómputo](g.md#t-grafodecomputo) · [Backward](b.md#t-backward) · [Backpropagation](b.md#t-backpropagation) · [Tensor](t.md#t-tensor)

**Fuentes de la clase 122:**

- [PyTorch tutorials](https://pytorch.org/tutorials/).
- Howard & Gugger, *Deep Learning for Coders with fastai & PyTorch*.
- Paszke et al. (2019), *PyTorch: An Imperative Style, High-Performance Deep Learning Library*, NeurIPS.

<a id="t-autograph"></a>

## AutoGraph

Traductor de `if` y bucles Python a operaciones de grafo.

Un grafo no entiende directamente las sentencias de control de Python cuando dependen de tensores. AutoGraph, parte de tf.function, reescribe if, for y while en operaciones de grafo equivalentes, de modo que la decisión se tome al ejecutar y no solo al trazar. Te permite escribir código natural y aun así compilarlo. Cuando la conversión falla o es confusa, podés usar explícitamente operaciones como tf.cond o tf.while_loop.

**Cuidado:** No convierte todo Python: efectos como agregar a una lista requieren estructuras como tf.TensorArray.

**Clases:** [Clase 120 — Funciones y grafos (autograph)](../../classes/parte-2-deep-learning/120-funciones-y-grafos-autograph/README.md)

**Términos asociados:** [Tracing](t.md#t-tracing) · [Retracing](r.md#t-retracing) · [Grafo](g.md#t-grafo)

**Fuentes de la clase 120:**

- Géron, **cap. 12** — *TF Functions and Graphs*.
- [TF — Better performance with tf.function](https://www.tensorflow.org/guide/function).
- [TF — AutoGraph](https://www.tensorflow.org/guide/autograph).

<a id="t-averagepooling"></a>

## Average pooling

El resumen es el promedio.

Resume cada ventana con el promedio de sus valores. A diferencia del máximo, todos aportan, así que suaviza el mapa y refleja la presencia general de una característica más que su pico. Se usa para reducir resolución en algunas arquitecturas y, aplicado a todo el mapa, como cierre de la red. Conviene cuando te interesa la intensidad media de la zona y no solo la respuesta más fuerte.

**Ejemplo:** En una ventana con valores 1, 7, 2 y 2, el promedio es 3.

**Cuidado:** Puede diluir una respuesta fuerte pero muy localizada.

**Clases:** [Clase 129 — Pooling](../../classes/parte-2-deep-learning/129-pooling/README.md)

**Términos asociados:** [Pooling](p.md#t-pooling) · [Max pooling](m.md#t-maxpooling) · [Global average pooling](g.md#t-globalaveragepooling)

**Fuentes de la clase 129:**

- Géron, **cap. 14** — *Pooling Layers*.
- [Keras MaxPooling2D](https://keras.io/api/layers/pooling_layers/max_pooling2d/).
- Springenberg et al. (2015), *Striving for Simplicity: The All Convolutional Net* — argumenta eliminar pool intermedio.

<a id="t-averageprecisionap"></a>

## Average precision (AP)

Resumen de la curva precision-recall en un solo número.

Condensa en un número cómo ordena el modelo los positivos por encima del resto, a lo largo de todos los niveles de recall. Un valor mayor indica que mantiene mejor la precision mientras encuentra más casos. Usalo para comparar modelos en problemas desbalanceados o de recuperación de resultados. No indica qué umbral usar ni si las probabilidades están calibradas; para operar tenés que mirar el punto concreto de la curva.

**Clases:** [Clase 065 — Precision/Recall tradeoff](../../classes/parte-1-machine-learning-clasico/065-precision-recall-tradeoff/README.md)

**Términos asociados:** [`average_precision_score(y_true, scores)` (AP)](a.md#t-averageprecisionscoreytruescoresap) · [Curva Precision-Recall (PR)](c.md#t-curvaprecisionrecallpr) · [Precision](p.md#t-precision) · [Recall](r.md#t-recall)

**Contenidos asociados:** Threshold de decisión: el default `0` no es sagrado; `decision_function` vs `predict_proba` vs `predict`; `precision_recall_curve`; Elegir threshold según restricción de negocio; `average_precision_score` (AP); Cuándo PR > ROC

**Fuentes de la clase 065:**

- Géron, **cap. 3** § *Precision/Recall Tradeoff* y § *The ROC Curve*.
- [scikit-learn — `precision_recall_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.precision_recall_curve.html)
- [scikit-learn — `average_precision_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.average_precision_score.html)
- [scikit-learn — Precision-Recall example](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)

<a id="t-averageprecisionscoreytruescoresap"></a>

## `average_precision_score(y_true, scores)` (AP)

Área bajo la curva precision-recall, calculada como promedio ponderado de precisions en cada threshold. Métrica resumen — mejor que F1 cuando hay desbalance fuerte.

Resume toda la curva precision-recall para comparar modelos sin fijar todavía un umbral. Promedia la precision alcanzada en cada punto, ponderada por cuánto aumenta el recall respecto del anterior. Pasale puntajes o probabilidades, no clases. Es especialmente informativa cuando interesa una clase positiva rara. Su referencia de azar ronda la prevalencia, así que tenelo presente antes de comparar conjuntos con distinta proporción de positivos.

**Clases:** [Clase 065 — Precision/Recall tradeoff](../../classes/parte-1-machine-learning-clasico/065-precision-recall-tradeoff/README.md)

**Términos asociados:** [Average precision (AP)](a.md#t-averageprecisionap) · [Curva Precision-Recall (PR)](c.md#t-curvaprecisionrecallpr) · [Prevalencia](p.md#t-prevalencia) · [`precision_recall_curve(y_true, scores)`](p.md#t-precisionrecallcurveytruescores)

**Contenidos asociados:** Threshold de decisión: el default `0` no es sagrado; `decision_function` vs `predict_proba` vs `predict`; `precision_recall_curve`; Elegir threshold según restricción de negocio; `average_precision_score` (AP); Cuándo PR > ROC

**Fuentes de la clase 065:**

- Géron, **cap. 3** § *Precision/Recall Tradeoff* y § *The ROC Curve*.
- [scikit-learn — `precision_recall_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.precision_recall_curve.html)
- [scikit-learn — `average_precision_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.average_precision_score.html)
- [scikit-learn — Precision-Recall example](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)

<a id="t-await"></a>

## `await`

"Esperá este resultado; mientras tanto, que avance otro".

Es la palabra que marca dónde una coroutine espera un resultado y puede ceder el control para que otras avancen. Solo puede usarse dentro de funciones `async`, o directamente en entornos como Jupyter. Por sí sola no vuelve concurrente el código: esperar una tarea tras otra sigue siendo secuencial. Para que se solapen en el tiempo, juntalas con `asyncio.gather` o creá tareas antes de esperarlas.

**Ejemplo:** `resultados = await asyncio.gather(*(traer(c, u) for u in urls))`

**Cuidado:** Una función bloqueante, como `time.sleep` o `requests.get`, detiene todo el loop aunque esté dentro de código `async`.

**Clases:** [Clase 049 — async / httpx / aiohttp para data scientists](../../classes/parte-0-prerrequisitos/049-async-httpx-aiohttp-para-data-scientists/README.md)

**Términos asociados:** [Coroutine](c.md#t-coroutine) · [Event loop](e.md#t-eventloop) · [Concurrencia](c.md#t-concurrencia)

**Fuentes de la clase 049:**

- [httpx docs](https://www.python-httpx.org/)
- [asyncio docs](https://docs.python.org/3.12/library/asyncio.html)
- [aiohttp docs](https://docs.aiohttp.org/)
- Beazley, D. *Python Concurrency from the Ground Up* (PyCon 2015).
- [tenacity](https://tenacity.readthedocs.io/) para retries.

<a id="t-axannotate"></a>

## `ax.annotate`

Texto con flecha apuntando a un punto. Parámetros: `xy` (punto a apuntar), `xytext` (posición del texto), `arrowprops` (estilo flecha).

Coloca un texto vinculado a un punto específico, con una flecha opcional, para guiar la atención hacia lo importante: un máximo, un evento o un caso raro. xy marca el objetivo y xytext la ubicación del mensaje, en el sistema de coordenadas que elijas. Usalo con moderación, porque demasiadas notas compiten entre sí. Es parte de convertir un gráfico exploratorio en uno explicativo.

**Ejemplo:** Señalar en una serie el día en que se lanzó una campaña.

**Cuidado:** Si el texto queda fuera de los límites, puede no verse o deformar la figura al exportar.

**Clases:** [Clase 038 — Matplotlib: legends, colorbars, ticks, anotaciones](../../classes/parte-0-prerrequisitos/038-matplotlib-legends-colorbars-ticks-anotaciones/README.md)

**Términos asociados:** [Anotación](a.md#t-anotacion) · [Líneas/bandas de referencia](l.md#t-lineasbandasdereferencia) · [Axes](a.md#t-axes)

**Contenidos asociados:** Legend con bbox_to_anchor; Colorbar con label y ticks discretos; Tick formatters: percent, scientific, custom; `ax.annotate` con flecha; `axhline` / `axvline` / `axhspan`; Log scale: `ax.set_yscale('log')`

**Fuentes de la clase 038:**

- VanderPlas, **cap. 4** §§ 4.7-4.9.
- [matplotlib text and annotations](https://matplotlib.org/3.10.8/users/explain/text/annotations.html)

<a id="t-axes"></a>

## Axes

Un gráfico individual con sus ejes X/Y, ticks, labels, leyenda. Aunque en inglés es el plural de *axis*, en matplotlib nombra **un** objeto: 'el rectángulo donde se dibuja'.

Es el área donde efectivamente se grafican los datos, con sus escalas, etiquetas, título y leyenda. Una figura puede contener varios. Los métodos como plot, scatter o set_xlabel se llaman sobre el objeto Axes, lo que deja claro en qué panel estás trabajando. Es la unidad que conviene pasar como argumento a funciones de graficado reutilizables. La mayoría de las personalizaciones ocurren a este nivel.

**Ejemplo:** Con dos Axes podés mostrar la serie original en uno y su distribución en otro.

**Cuidado:** Axes es un gráfico completo y Axis es cada uno de sus ejes; los nombres de métodos cambian respecto de pyplot, como set_title.

**Clases:** [Clase 035 — Matplotlib: anatomía figura/axes](../../classes/parte-0-prerrequisitos/035-matplotlib-anatomia-figura-axes/README.md) · [Clase 037 — Matplotlib: subplots y gridspec](../../classes/parte-0-prerrequisitos/037-matplotlib-subplots-y-gridspec/README.md)

**Términos asociados:** [Figure](f.md#t-figure) · [API OO vs pyplot](a.md#t-apioovspyplot) · [Tick](t.md#t-tick) · [Artist](a.md#t-artist)

**Contenidos asociados:** Figure (canvas) → Axes (gráfico) → Artist (elementos); pyplot vs OO API; `fig, ax = plt.subplots()`; `fig.savefig` y formatos; Liberar memoria: `plt.close(fig)`; `plt.rcParams` y stylesheets

**Fuentes de la clase 035:**

- VanderPlas, **cap. 4** § 4.1.
- [matplotlib quick start](https://matplotlib.org/3.10.8/users/explain/quick_start.html)
- [Anatomy of a figure (matplotlib gallery)](https://matplotlib.org/3.10.8/gallery/showcase/anatomy.html)

<a id="t-axeslevel"></a>

## Axes-level

Función que dibuja en un panel que ya tenés.

Describe a las funciones de seaborn que dibujan sobre un único `Axes` de Matplotlib, como `histplot`, `scatterplot` o `boxplot`. Reciben el parámetro `ax`, así que podés ubicar cada gráfico donde quieras dentro de una figura que armaste con `plt.subplots`. Después ajustás títulos, etiquetas y límites con los métodos normales de Matplotlib. Usalas cuando necesitás combinar gráficos de tipos distintos en un mismo tablero o controlar la composición. Si lo que querés es una grilla automática por categorías, te conviene una función figure-level.

**Ejemplo:** `fig, axes = plt.subplots(1, 2)` y luego `sns.boxplot(df, x="especie", y="masa", ax=axes[0])`

**Clases:** [Clase 041 — Seaborn: distribuciones, relaciones, categóricas, facetas](../../classes/parte-0-prerrequisitos/041-seaborn-distribuciones-relaciones-categoricas-facetas/README.md)

**Términos asociados:** [Figure-level](f.md#t-figurelevel) · [Faceta](f.md#t-faceta) · [`hue`](h.md#t-hue)

**Contenidos asociados:** seaborn vs matplotlib; Figure-level (`displot`, `relplot`, `catplot`) vs axes-level (`histplot`, `scatterplot`, `boxplot`); `hue`, `style`, `size`; Facetas con `col`, `row`; `pairplot` para EDA; Themes y paletas

**Fuentes de la clase 041:**

- VanderPlas, **cap. 4** § 4.13.
- [seaborn user guide](https://seaborn.pydata.org/tutorial.html)
- Waskom, [seaborn paper (JOSS, 2021)](https://joss.theoj.org/papers/10.21105/joss.03021)

<a id="t-axeslevelhistplotscatterplotboxplot"></a>

## Axes-level (histplot, scatterplot, boxplot)

Funciones que dibujan en un `ax` que tú pasas. Más bajo nivel, integran con layouts custom de matplotlib.

Son funciones de seaborn que dibujan un único gráfico sobre un eje de matplotlib y lo devuelven. Podés indicarles dónde dibujar con el parámetro ax, lo que permite integrarlas en composiciones propias junto a otros gráficos. Usalas cuando necesitás controlar la disposición. Para facetas automáticas, las de nivel figura son más cómodas. Aceptan además hue para separar categorías por color y devuelven un eje sobre el que podés seguir ajustando.

**Ejemplo:** Colocar un histograma y un diagrama de cajas en dos paneles creados con subplots.

**Cuidado:** Si no pasás ax, dibujan en el eje actual, que puede no ser el que querías.

**Clases:** [Clase 041 — Seaborn: distribuciones, relaciones, categóricas, facetas](../../classes/parte-0-prerrequisitos/041-seaborn-distribuciones-relaciones-categoricas-facetas/README.md)

**Términos asociados:** [Axes-level](a.md#t-axeslevel) · [Figure-level (displot, relplot, catplot)](f.md#t-figureleveldisplotrelplotcatplot) · [`plt.subplots(n, m)`](p.md#t-pltsubplotsnm) · [Seaborn](s.md#t-seaborn)

**Contenidos asociados:** seaborn vs matplotlib; Figure-level (`displot`, `relplot`, `catplot`) vs axes-level (`histplot`, `scatterplot`, `boxplot`); `hue`, `style`, `size`; Facetas con `col`, `row`; `pairplot` para EDA; Themes y paletas

**Fuentes de la clase 041:**

- VanderPlas, **cap. 4** § 4.13.
- [seaborn user guide](https://seaborn.pydata.org/tutorial.html)
- Waskom, [seaborn paper (JOSS, 2021)](https://joss.theoj.org/papers/10.21105/joss.03021)

<a id="t-axis"></a>

## `axis`

La dimensión que se recorre y que desaparece del resultado.

Nombra las direcciones de un array para decirle a una función hacia dónde trabajar. Se numeran desde cero según el orden de la shape. En una reducción, el eje elegido se recorre y deja de aparecer en el resultado; en operaciones acumulativas se recorre pero la forma se conserva. Cuando dudes, probá con una matriz pequeña de filas y columnas distintas.

**Ejemplo:** Con shape `(2, 3)`, `max(axis=1)` devuelve dos valores.

**Cuidado:** Probar con una matriz cuadrada y no notar que elegiste el eje equivocado.

**Clases:** [Clase 016 — NumPy: agregaciones](../../classes/parte-0-prerrequisitos/016-numpy-agregaciones/README.md) · [Clase 035 — Matplotlib: anatomía figura/axes](../../classes/parte-0-prerrequisitos/035-matplotlib-anatomia-figura-axes/README.md)

**Términos asociados:** [`axis=0` vs `axis=1`](a.md#t-axis0vsaxis1) · [`shape`](s.md#t-shape) · [Agregación](a.md#t-agregacion)

**Contenidos asociados:** Reducciones básicas; Eje: el bug más común; Variantes NaN-aware; Acumulativas; argmin/argmax; `all` y `any`

**Fuentes de la clase 016:**

- VanderPlas, **cap. 2** § 2.4.
- [NumPy statistics functions](https://numpy.org/doc/2.4/reference/routines.statistics.html)

<a id="t-axis0vsaxis1"></a>

## `axis=0` vs `axis=1`

**Regla**: el axis que pasas es el que **desaparece**. En matriz `(filas, cols)`: `axis=0` colapsa filas → un valor por columna; `axis=1` colapsa cols → un valor por fila. Mnemónico inverso al que muchos esperan.

Indica en qué dirección se hace el cálculo. En una matriz, el eje 0 recorre las filas hacia abajo y el eje 1 recorre las columnas hacia el costado. En una reducción, el eje indicado se colapsa y sobrevive el otro. Para no confundirte, mirá la shape antes y después. Pensar en qué dimensión desaparece funciona también con más de dos dimensiones.

**Ejemplo:** En una matriz `(4, 3)`, `sum(axis=0)` devuelve 3 valores y `sum(axis=1)` devuelve 4.

**Cuidado:** Leer `axis=0` como un resultado por fila.

**Clases:** [Clase 016 — NumPy: agregaciones](../../classes/parte-0-prerrequisitos/016-numpy-agregaciones/README.md)

**Términos asociados:** [`axis`](a.md#t-axis) · [`shape`](s.md#t-shape) · [Agregación / reducción](a.md#t-agregacionreduccion)

**Contenidos asociados:** Reducciones básicas; Eje: el bug más común; Variantes NaN-aware; Acumulativas; argmin/argmax; `all` y `any`

**Fuentes de la clase 016:**

- VanderPlas, **cap. 2** § 2.4.
- [NumPy statistics functions](https://numpy.org/doc/2.4/reference/routines.statistics.html)
