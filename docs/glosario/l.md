# Glosario — L

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-l1lasso"></a>

## L1 (Lasso)

Penaliza la suma de los valores absolutos.

Reduce el sobreajuste y, a la vez, puede descartar variables. Penaliza la suma de los valores absolutos de los coeficientes, y esa forma hace que algunos queden exactamente en cero. Usalo cuando sospechás que pocas variables son relevantes o querés un modelo más compacto. Con columnas muy correlacionadas puede elegir una casi arbitrariamente y cambiar con la muestra; Elastic Net combina penalizaciones para suavizarlo.

**Clases:** [Clase 073 — Regularización: Ridge, Lasso, Elastic Net](../../classes/parte-1-machine-learning-clasico/073-regularizacion-ridge-lasso-elastic-net/README.md)

**Términos asociados:** [L2 (Ridge)](l.md#t-l2ridge) · [Sparse](s.md#t-sparse) · [Regularizar](r.md#t-regularizar) · [`alpha`](a.md#t-alpha)

**Fuentes de la clase 073:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3.ª ed.), **cap. 4** — sección "Regularized Linear Models".
- scikit-learn — [Linear Models: Ridge, Lasso, Elastic Net](https://scikit-learn.org/1.8/modules/linear_model.html#ridge-regression).
- Hastie, Tibshirani, Friedman — *The Elements of Statistical Learning*, cap. 3.4 (Shrinkage Methods).
- Zou & Hastie (2005), "Regularization and variable selection via the elastic net".

<a id="t-l2ridge"></a>

## L2 (Ridge)

Penaliza la suma de los coeficientes al cuadrado.

Estabiliza la regresión cuando hay variables correlacionadas o demasiado ajuste. Agrega al costo la suma de los coeficientes al cuadrado, lo que castiga especialmente los grandes y los encoge de forma suave hacia cero, sin anularlos por lo general. Usalo como regularización por defecto cuando creés que muchas variables aportan algo. Escalá las columnas y elegí la intensidad por validación. No sirve como selector de variables.

**Clases:** [Clase 073 — Regularización: Ridge, Lasso, Elastic Net](../../classes/parte-1-machine-learning-clasico/073-regularizacion-ridge-lasso-elastic-net/README.md)

**Términos asociados:** [L1 (Lasso)](l.md#t-l1lasso) · [Regularizar](r.md#t-regularizar) · [`alpha`](a.md#t-alpha) · [Colinealidad](c.md#t-colinealidad)

**Fuentes de la clase 073:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3.ª ed.), **cap. 4** — sección "Regularized Linear Models".
- scikit-learn — [Linear Models: Ridge, Lasso, Elastic Net](https://scikit-learn.org/1.8/modules/linear_model.html#ridge-regression).
- Hastie, Tibshirani, Friedman — *The Elements of Statistical Learning*, cap. 3.4 (Shrinkage Methods).
- Zou & Hastie (2005), "Regularization and variable selection via the elastic net".

<a id="t-lag"></a>

## Lag

El valor de la serie algunos pasos atrás.

Es un rezago: el valor que la serie tenía cierta cantidad de pasos antes. Convertido en columna, permite que un modelo común use el pasado como característica. En pandas se crea con `shift` positivo. Elegí rezagos que tengan sentido por la frecuencia y la estacionalidad. En streaming, por ejemplo con Kafka, la palabra designa otra cosa: cuánto se atrasa un consumidor respecto de los últimos mensajes producidos.

**Ejemplo:** `df["ventas_ayer"] = df["ventas"].shift(1)` en una serie diaria sin huecos.

**Cuidado:** Con varias series en una tabla, agrupá antes de desplazar para no mezclar entidades.

**Clases:** [Clase 053 — Validación temporal: TimeSeriesSplit, walk-forward, blocking](../../classes/parte-1-machine-learning-clasico/053-validacion-temporal-timeseries-walk-forward/README.md) · [Clase 213 — Streaming intro: Kafka, Kinesis](../../classes/parte-5-ingenieria-de-datos/213-streaming-intro-kafka-kinesis/README.md)

**Términos asociados:** [Serie temporal](s.md#t-serietemporal) · [Horizonte](h.md#t-horizonte) · [`LAG` / `LEAD`](l.md#t-laglead) · [Leak temporal](l.md#t-leaktemporal)

**Fuentes de la clase 053:**

- Bergmeir & Benítez (2012), *On the use of cross-validation for time series predictor evaluation*.
- López de Prado (2018), *Advances in Financial Machine Learning*, cap. 7.
- [`sklearn.model_selection.TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html).
- Hyndman & Athanasopoulos, *Forecasting: Principles and Practice*.

<a id="t-laglead"></a>

## `LAG` / `LEAD`

Acceden a la fila anterior/siguiente dentro de la partition. `LAG(monto, 1) OVER (PARTITION BY cliente ORDER BY fecha)`. Útil para diffs, growth rates.

Permiten comparar una fila con la anterior o la siguiente sin unir la tabla consigo misma. `LAG` mira hacia atrás y `LEAD` hacia adelante, según el orden declarado en `OVER`, y dentro de cada partición. Sirven para variaciones entre períodos, tiempo entre compras o detectar cambios de estado. En los extremos no hay fila vecina y devuelven `NULL`, salvo que indiques un valor por defecto. Ordená por una columna sin empates o agregá un desempate.

**Ejemplo:** `monto - LAG(monto) OVER (PARTITION BY cliente_id ORDER BY fecha)`

**Cuidado:** Cuentan filas, no períodos: si faltan fechas, la fila anterior no es el día anterior.

**Clases:** [Clase 044 — SQL avanzado: CTEs, window functions, subqueries correlacionadas](../../classes/parte-0-prerrequisitos/044-sql-avanzado-ctes-window-functions-subqueries-correlacionadas/README.md)

**Términos asociados:** [Window function](w.md#t-windowfunction) · [`OVER`](o.md#t-over) · [Lag](l.md#t-lag) · [Ventana](v.md#t-ventana)

**Contenidos asociados:** CTEs: `WITH name AS (...)`; Múltiples CTEs encadenadas; Recursive CTEs; Window functions: `OVER (PARTITION BY ... ORDER BY ...)`; `ROW_NUMBER`, `RANK`, `DENSE_RANK`; `LAG`, `LEAD`: comparar con fila anterior/siguiente; Subqueries correlacionadas

**Fuentes de la clase 044:**

- Tanimura, *SQL for Data Scientists*, caps. 4-5.
- [PostgreSQL window functions tutorial](https://www.postgresql.org/docs/current/tutorial-window.html)
- [Modern SQL — CTEs](https://modern-sql.com/feature/with)

<a id="t-lambda"></a>

## Lambda

Función anónima de UNA expresión: `lambda x: x*2`. Sin nombre, sin docstring, sin múltiples statements. Útil para callbacks cortos (`sorted(xs, key=lambda p: p['edad'])`). Si necesitas más, usa `def`.

Sirve para definir en el lugar una función muy pequeña que solo se usa ahí. Recibe parámetros y devuelve el resultado de una única expresión, sin `return`. Aparece sobre todo como criterio en `sorted`, `max` o al transformar columnas. Si la lógica tiene varios pasos, necesita explicación o se reutiliza, escribí una función con `def`: se lee mejor y los errores muestran un nombre útil.

**Ejemplo:** `sorted(alumnos, key=lambda a: a["nota"])` ordena por nota.

**Cuidado:** Las lambdas creadas en un bucle consultan la variable al ejecutarse, no al definirse.

**Clases:** [Clase 008 — Funciones: args, kwargs, lambdas, closures](../../classes/parte-0-prerrequisitos/008-funciones-args-kwargs-lambdas-closures/README.md)

**Términos asociados:** [Función](f.md#t-funcion) · [Callback](c.md#t-callback) · [Closure](c.md#t-closure) · [First-class object](f.md#t-firstclassobject)

**Contenidos asociados:** Argumentos: posicional, keyword, default; `*args` y `**kwargs`; Keyword-only con `*` separador; Funciones como objetos; Lambdas: dónde sí y dónde no; Closures: capturando scope

**Fuentes de la clase 008:**

- Ramalho, *Fluent Python* 2e — caps. 7 y 9.
- [Python docs — More on Defining Functions](https://docs.python.org/3.12/tutorial/controlflow.html#more-on-defining-functions)
- [PEP 3102 — Keyword-Only Arguments](https://peps.python.org/pep-3102/)

<a id="t-lanzarraise"></a>

## Lanzar (`raise`)

Emitir ese aviso e interrumpir el flujo normal.

Es la forma de decir que no se puede seguir como estaba previsto. Con `raise` creás una excepción, indicando su tipo y un mensaje, y la ejecución salta hacia quien pueda manejarla. Sirve para rechazar entradas inválidas temprano, antes de que produzcan resultados erróneos más adelante. Escribí mensajes que digan qué valor llegó y qué se esperaba. Dentro de un `except`, un `raise` solo vuelve a lanzar el error original.

**Ejemplo:** `raise ValueError("la cantidad no puede ser negativa")`.

**Cuidado:** Devolver un valor especial como `-1` que luego se usa como dato válido.

**Clases:** [Clase 009 — Manejo de excepciones y context managers](../../classes/parte-0-prerrequisitos/009-manejo-de-excepciones-y-context-managers/README.md)

**Términos asociados:** [Excepción](e.md#t-excepcion) · [Capturar (`except`)](c.md#t-capturarexcept) · [Excepción propia (custom)](e.md#t-excepcionpropiacustom)

**Contenidos asociados:** Jerarquía de excepciones built-in; `try/except/else/finally`; Capturar específico, no genérico; Excepciones propias; Context managers: protocolo `__enter__`/`__exit__`; `@contextmanager` de `contextlib`

**Fuentes de la clase 009:**

- [Python Tutorial — Errors and Exceptions](https://docs.python.org/3.12/tutorial/errors.html)
- Ramalho, *Fluent Python* 2e — cap. 18 *Context Managers and else Blocks*.
- [`contextlib` docs](https://docs.python.org/3.12/library/contextlib.html)

<a id="t-latenciap99"></a>

## Latencia P99

Tiempo que el 99 % de los pedidos no supera.

Es el tiempo de respuesta que el 99 % de los pedidos no supera. Muestra la cola lenta, que un promedio oculta y que afecta a usuarios reales, sobre todo cuando una pantalla depende de muchas llamadas. Se calcula sobre los tiempos medidos en una ventana. Usala en objetivos de servicio junto con la mediana y el throughput, y bajo una carga parecida a la de producción.

**Cuidado:** Con pocos pedidos el percentil es inestable, y los percentiles de varios servidores no se promedian.

**Clases:** [Clase 166 — TF Serving + gRPC (+ ONNX, TensorRT, vLLM/TGI)](../../classes/parte-2-deep-learning/166-tf-serving-grpc/README.md)

**Términos asociados:** [Throughput](t.md#t-throughput) · [TTFT](t.md#t-ttft) · [Batching](b.md#t-batching) · [Servir](s.md#t-servir)

**Fuentes de la clase 166:**

- Géron, **cap. 19** — *Deploying a Model to a Service*.
- [TF Serving docs](https://www.tensorflow.org/tfx/guide/serving).
- [ONNX docs](https://onnx.ai/), [ONNX Runtime](https://onnxruntime.ai/).
- [Triton Inference Server](https://github.com/triton-inference-server/server).
- [vLLM docs](https://docs.vllm.ai/), [TGI docs](https://huggingface.co/docs/text-generation-inference).

<a id="t-latentez"></a>

## Latente `z`

Código que resume un ejemplo.

En un VAE es el vector de código que resume un ejemplo. A diferencia de un autoencoder común, el encoder no entrega un punto fijo sino la media y la dispersión de una distribución de la que se muestrea z, y el decoder reconstruye a partir de esa muestra. Gracias a eso el espacio queda más continuo: podés interpolar entre ejemplos o muestrear códigos nuevos para generar. También se llama z al ruido de entrada de una GAN.

**Cuidado:** Las dimensiones no tienen por qué corresponder a conceptos interpretables por separado.

**Clases:** [Clase 157 — Variational Autoencoders (VAE)](../../classes/parte-2-deep-learning/157-variational-autoencoders-vae/README.md)

**Términos asociados:** [Prior `p(z)`](p.md#t-priorpz) · [Reparametrización](r.md#t-reparametrizacion) · [ELBO](e.md#t-elbo) · [Código o latente](c.md#t-codigoolatente)

**Fuentes de la clase 157:**

- Géron, **cap. 17** — *Variational Autoencoders*.
- Kingma & Welling (2014), *Auto-Encoding Variational Bayes*, ICLR.
- Higgins et al. (2017), *β-VAE*, ICLR.
- van den Oord et al. (2017), *Neural Discrete Representation Learning (VQ-VAE)*, NeurIPS.

<a id="t-latitud"></a>

## Latitud

Grados al norte (+) o al sur (−) del ecuador.

Es la coordenada que indica cuán al norte o al sur está un lugar respecto del ecuador, que vale cero. Los valores positivos van hacia el norte y los negativos hacia el sur, con extremos en los polos. Junto con la longitud permite ubicar puntos en un mapa. Es útil como verificación de calidad de datos: un valor fuera del rango posible indica columnas cruzadas, un error de carga o unidades equivocadas. En folium va primero dentro del par de coordenadas.

**Ejemplo:** Las ciudades de Chile tienen latitud negativa porque están al sur del ecuador.

**Cuidado:** Confundirla con la longitud desplaza los puntos a lugares absurdos.

**Clases:** [Clase 042 — Visualización geográfica (Plotly / folium)](../../classes/parte-0-prerrequisitos/042-visualizacion-geografica-plotly-folium/README.md)

**Términos asociados:** [Longitud](l.md#t-longitud) · [Coordenadas geográficas (lat, lng)](c.md#t-coordenadasgeograficaslatlng) · [GeoJSON](g.md#t-geojson)

**Contenidos asociados:** Sistemas de coordenadas: lat/lng; folium: mapa + markers + popups; folium choropleth con GeoJSON; plotly choropleth y scatter_geo; Tile providers (OSM, CartoDB); Cuándo geopandas

**Fuentes de la clase 042:**

- [folium docs](https://python-visualization.github.io/folium/)
- [plotly choropleth docs](https://plotly.com/python/choropleth-maps/)
- [Natural Earth GeoJSON](https://datahub.io/core/geo-countries)

<a id="t-launchjson"></a>

## `launch.json`

Config de debug de VS Code. Define perfiles: "debug archivo actual", "debug tests", "debug Django", etc. Cada perfil tiene su `program`, `args`, `env`, `justMyCode`.

Guarda cómo querés arrancar el depurador para no configurar lo mismo cada vez: qué programa ejecutar, con qué argumentos, qué variables de entorno y si debe entrar en código de librerías. Vive en `.vscode/` y puede contener varios perfiles seleccionables. Crealo cuando tu programa necesita parámetros o cuando depurar el archivo actual ya no alcanza. Si lo compartís, evitá rutas personales y secretos.

**Ejemplo:** Un perfil ejecuta tu script de entrenamiento con un argumento que apunta a una muestra chica de datos.

**Cuidado:** Dejar `justMyCode` activado y no entender por qué el depurador no entra en una librería.

**Clases:** [Clase 005 — VS Code / Cursor para Python y Jupyter](../../classes/parte-0-prerrequisitos/005-vs-code-cursor-para-python-y-jupyter/README.md)

**Términos asociados:** [Breakpoint](b.md#t-breakpoint) · [Workspace](w.md#t-workspace) · [Editor](e.md#t-editor)

**Contenidos asociados:** Selección de intérprete por workspace; Debugger gráfico vs `print`; Notebooks nativos en VS Code; ruff = linter + formatter en uno; Tests integrados (`pytest`); Extensiones esenciales; Cursor: cuándo sí

**Fuentes de la clase 005:**

- [VS Code Python docs](https://code.visualstudio.com/docs/python/python-tutorial)
- [VS Code Jupyter docs](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)
- [ruff docs](https://docs.astral.sh/ruff/)
- [Cursor docs](https://docs.cursor.com/)

<a id="t-layerdrop"></a>

## LayerDrop

Saltear capas de un Transformer, pensando en podar después.

Propone saltear capas completas de un Transformer durante el entrenamiento, para que el modelo aprenda a no depender de ninguna en particular. La diferencia con usarlo solo como regularizador es el objetivo: después querés quitar capas en inferencia y obtener un modelo más liviano sin volver a entrenar, como plantean Fan y coautores. Considerálo si anticipás que vas a necesitar versiones más chicas, y medí la pérdida de calidad al podar.

**Cuidado:** No esperes la misma tolerancia a la poda en un modelo que se entrenó sin LayerDrop.

**Clases:** [Clase 117 — Regularización moderna: Stochastic Depth, DropPath, LayerDrop](../../classes/parte-2-deep-learning/117-stochastic-depth-droppath-layerdrop/README.md)

**Términos asociados:** [Stochastic Depth](s.md#t-stochasticdepth) · [DropPath](d.md#t-droppath) · [Dropout](d.md#t-dropout) · [Inferencia](i.md#t-inferencia)

**Fuentes de la clase 117:**

- Huang et al. (2016), *Deep Networks with Stochastic Depth*, ECCV.
- Fan et al. (2020), *Reducing Transformer Depth on Demand with Structured Dropout (LayerDrop)*, ICLR.
- Touvron et al. (2021), *DeiT* — stochastic depth en ViT.
- [timm DropPath](https://timm.fast.ai/).

<a id="t-layernorm"></a>

## LayerNorm

Normalizar las features de cada token.

Normaliza las características de cada token o ejemplo usando su propia media y desvío, y luego aplica escala y desplazamiento aprendidos. Como no depende del resto del lote, se comporta igual al entrenar y predecir y funciona con secuencias de largo variable. Es la normalización habitual en Transformers. La variante pre-norm la aplica antes de cada subcapa y suele facilitar el entrenamiento.

**Cuidado:** No la confundas con BatchNorm, que calcula estadísticas a través del lote.

**Clases:** [Clase 143 — Transformers: arquitectura, BERT, GPT (+ Flash Attention, RoPE, GQA)](../../classes/parte-2-deep-learning/143-transformers-arquitectura-bert-gpt/README.md)

**Términos asociados:** [Normalizar](n.md#t-normalizar) · [`γ` y `β`](simbolos.md#t-y) · [FFN](f.md#t-ffn) · [Estadísticas de BatchNorm](e.md#t-estadisticasdebatchnorm)

**Fuentes de la clase 143:**

- Géron, **cap. 16** — *The Transformer Architecture*.
- Vaswani et al. (2017), *Attention Is All You Need*, NeurIPS.
- Devlin et al. (2018), *BERT*, NAACL.
- Radford et al. (2018-2019), *GPT, GPT-2*, OpenAI.
- Dao et al. (2022, 2023, 2024), *FlashAttention v1/v2/v3*.
- Su et al. (2021), *RoFormer: Enhanced Transformer with Rotary Position Embedding*.
- Ainslie et al. (2023), *GQA: Training Generalized Multi-Query Transformer Models*.

<a id="t-layout"></a>

## Layout

El algoritmo que reparte márgenes para que nada se pise.

Es la forma en que se distribuye el espacio de una figura entre paneles, títulos, etiquetas y leyendas. Un algoritmo automático ajusta márgenes para evitar superposiciones. Matplotlib ofrece constrained y tight; el primero maneja mejor composiciones complejas. Definí el tamaño de la figura pensando en el destino final, porque un mismo layout puede funcionar en pantalla y quedar apretado en un informe.

**Cuidado:** Guardar con bbox_inches ajustado puede cambiar el tamaño final de la imagen.

**Clases:** [Clase 037 — Matplotlib: subplots y gridspec](../../classes/parte-0-prerrequisitos/037-matplotlib-subplots-y-gridspec/README.md)

**Términos asociados:** [`constrained_layout=True`](c.md#t-constrainedlayouttrue) · [Figure](f.md#t-figure) · [`GridSpec`](g.md#t-gridspec)

**Contenidos asociados:** `plt.subplots(nrows, ncols)`; Iterar con `.flat`; `sharex`/`sharey`; `GridSpec` para layouts irregulares; `constrained_layout` vs `tight_layout`; `add_subplot` con posiciones custom

**Fuentes de la clase 037:**

- VanderPlas, **cap. 4** § 4.6.
- [GridSpec tutorial](https://matplotlib.org/3.10.8/users/explain/axes/arranging_axes.html)

<a id="t-lazy"></a>

## Lazy

Se arma un plan y se ejecuta al pedir el resultado.

En lugar de calcular en cada paso, se acumula una descripción de las operaciones. Cuando pedís el resultado, el motor analiza el plan completo y puede aplicar filtros antes, leer solo las columnas necesarias y paralelizar. En Polars se parte de scan o lazy y se termina con collect. Conviene para pipelines largos o archivos grandes. Es la forma recomendada cuando el volumen empieza a pesar.

**Ejemplo:** Escanear un Parquet, filtrar y agrupar permite evitar la lectura de columnas que no se usan.

**Cuidado:** Algunos errores recién aparecen al ejecutar, y recolectar varias veces puede repetir trabajo.

**Clases:** [Clase 033 — Polars: DataFrames modernos](../../classes/parte-0-prerrequisitos/033-polars-dataframes-modernos/README.md) · [Clase 211 — Polars como alternativa moderna](../../classes/parte-5-ingenieria-de-datos/211-polars-como-alternativa-moderna/README.md)

**Términos asociados:** [Eager](e.md#t-eager) · [`collect()`](c.md#t-collect) · [Predicate pushdown](p.md#t-predicatepushdown) · [Projection pushdown](p.md#t-projectionpushdown) · [Evaluación perezosa](e.md#t-evaluacionperezosa)

**Fuentes de la clase 033:**

- [Polars User Guide](https://docs.pola.rs/)
- [Polars Cookbook](https://docs.pola.rs/user-guide/expressions/)
- McKinney (2017 blog), *Apache Arrow and the "10 Things I Hate About pandas"*.
- Comparativa: <https://h2oai.github.io/db-benchmark/> — Polars consistentemente top.

<a id="t-leafwise"></a>

## Leaf-wise

Partir siempre la hoja que más reduce la pérdida.

El crecimiento leaf-wise elige, en cada paso, la hoja cuya división más reduce la pérdida, sin importar en qué nivel esté. Así concentra la capacidad donde hay más error y suele aprender rápido; es característico de LightGBM. El resultado son árboles asimétricos que pueden volverse muy profundos en una rama. Controlalo con la cantidad máxima de hojas y el mínimo de datos por hoja, particularmente cuando el dataset es chico.

**Cuidado:** En pocos datos sobreajusta con facilidad si dejás muchas hojas.

**Clases:** [Clase 089 — XGBoost, LightGBM y CatBoost](../../classes/parte-1-machine-learning-clasico/089-xgboost-lightgbm-catboost/README.md)

**Términos asociados:** [Level-wise](l.md#t-levelwise) · [`max_leaf_nodes`](m.md#t-maxleafnodes) · [Histograma](h.md#t-histograma) · [Voraz (*greedy*)](v.md#t-vorazgreedy)

**Fuentes de la clase 089:**

- **XGBoost docs** — <https://xgboost.readthedocs.io/>
- **LightGBM docs** — <https://lightgbm.readthedocs.io/>
- **CatBoost docs** — <https://catboost.ai/docs/>
- Chen, T. & Guestrin, C. (2016). *XGBoost: A Scalable Tree Boosting System*. KDD. <https://arxiv.org/abs/1603.02754>
- Ke, G. et al. (2017). *LightGBM: A Highly Efficient Gradient Boosting Decision Tree*. NeurIPS.
- Prokhorenkova, L. et al. (2018). *CatBoost: unbiased boosting with categorical features*. NeurIPS. <https://arxiv.org/abs/1706.09516>
- Géron, A. *Hands-On Machine Learning*, **cap. 7** (Ensemble Learning — mención a XGBoost).

<a id="t-leaktemporal"></a>

## Leak temporal

Cuando el train contiene información que en producción no estaría disponible al momento de predecir (típicamente, datos del futuro respecto al target). Mata silenciosamente proyectos de forecasting.

Se produce cuando el modelo aprende con información que en el momento real de predecir todavía no existía. Ocurre al mezclar filas al azar en datos con tiempo, al calcular agregados con todo el historial o al usar variables que se registran después. La evaluación luce excelente y en producción se derrumba. Ordená por fecha, evaluá hacia adelante y preguntate para cada variable cuándo se conoce. Dejá un gap si las etiquetas abarcan períodos que se solapan.

**Ejemplo:** Una media móvil centrada que incluye valores posteriores a la fecha a predecir.

**Cuidado:** `TimeSeriesSplit` no corrige variables mal construidas.

**Clases:** [Clase 052 — Testing, validación, hyperparameter tuning, no free lunch theorem](../../classes/parte-1-machine-learning-clasico/052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem/README.md)

**Términos asociados:** [Leakage](l.md#t-leakage) · [Walk-forward](w.md#t-walkforward) · [Gap](g.md#t-gap) · [Target leakage](t.md#t-targetleakage)

**Contenidos asociados:** Train / validation / test split; `KFold` y `StratifiedKFold`; `cross_val_score` y `cross_validate`; `GridSearchCV` vs `RandomizedSearchCV`; Pipeline + CV (evitar leakage del scaler); No free lunch theorem

**Fuentes de la clase 052:**

- Géron, *Hands-On ML*, **cap. 2** — End-to-End ML Project (sección "Better Evaluation Using Cross-Validation").
- [sklearn — Cross-validation user guide](https://scikit-learn.org/1.8/modules/cross_validation.html)
- [sklearn — `TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
- [sklearn — `GridSearchCV` / `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/grid_search.html)
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
- Wolpert (1996), *The Lack of A Priori Distinctions Between Learning Algorithms*.

<a id="t-leakage"></a>

## Leakage

Información que se cuela en el entrenamiento y no estaría disponible al predecir.

Es la fuga de información: algo que no estaría disponible al predecir se cuela en el entrenamiento o en la selección. Puede venir de una variable posterior al hecho, de preprocesar con todos los datos, de duplicados entre particiones o de mezclar tiempos. El síntoma es un rendimiento demasiado bueno que no se repite fuera. Prevenilo separando primero, usando pipelines y preguntando cuándo se conoce cada dato.

**Ejemplo:** Ajustar un escalador con todo el dataset antes de separar train y test.

**Cuidado:** No siempre produce métricas llamativas; auditá el proceso aunque parezcan normales.

**Clases:** [Clase 052 — Testing, validación, hyperparameter tuning, no free lunch theorem](../../classes/parte-1-machine-learning-clasico/052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem/README.md) · [Clase 090 — Stacking (stacked generalization)](../../classes/parte-1-machine-learning-clasico/090-stacking/README.md) · [Clase 136 — Forecasting de series con RNN](../../classes/parte-2-deep-learning/136-forecasting-de-series-con-rnn/README.md)

**Términos asociados:** [Target leakage](t.md#t-targetleakage) · [Leak temporal](l.md#t-leaktemporal) · [`Pipeline` (sklearn)](p.md#t-pipelinesklearn) · [Data snooping bias](d.md#t-datasnoopingbias)

**Contenidos asociados:** Train / validation / test split; `KFold` y `StratifiedKFold`; `cross_val_score` y `cross_validate`; `GridSearchCV` vs `RandomizedSearchCV`; Pipeline + CV (evitar leakage del scaler); No free lunch theorem

**Fuentes de la clase 052:**

- Géron, *Hands-On ML*, **cap. 2** — End-to-End ML Project (sección "Better Evaluation Using Cross-Validation").
- [sklearn — Cross-validation user guide](https://scikit-learn.org/1.8/modules/cross_validation.html)
- [sklearn — `TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
- [sklearn — `GridSearchCV` / `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/grid_search.html)
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
- Wolpert (1996), *The Lack of A Priori Distinctions Between Learning Algorithms*.

<a id="t-learningcurve"></a>

## Learning curve

Gráfico de score (train y validation) en función del **tamaño del training set**. Diagnostica: brecha grande train ↔ val = overfitting (varianza alta); ambas curvas bajas y juntas = underfitting (bias alto); ambas convergen alto = modelo OK.

Muestra cómo cambian los resultados de entrenamiento y validación al aumentar la cantidad de ejemplos. Ayuda a decidir qué hacer: si hay brecha amplia que se va cerrando, más datos pueden ayudar; si ambas curvas se estancan juntas en un mal nivel, conviene mejorar variables o capacidad. En scikit-learn se calcula con `learning_curve`. Mirá también la dispersión entre folds antes de interpretar diferencias pequeñas.

**Ejemplo:** `learning_curve(pipe, X, y, cv=5, train_sizes=[0.2, 0.5, 1.0])`

**Cuidado:** En redes, la misma expresión suele referirse a la evolución por época, que es otro gráfico.

**Clases:** [Clase 056 — Selección y entrenamiento de modelo](../../classes/parte-1-machine-learning-clasico/056-seleccion-y-entrenamiento-de-modelo/README.md)

**Términos asociados:** [Validation curve](v.md#t-validationcurve) · [Overfitting](o.md#t-overfitting) · [Underfitting](u.md#t-underfitting) · [Generalization gap](g.md#t-generalizationgap)

**Contenidos asociados:** Entrenar baseline `LinearRegression` y medir RMSE en train; `DecisionTreeRegressor` con RMSE = 0 en train; `cross_val_score(..., cv=10, scoring='neg_root_mean_squared_error')`; `RandomForestRegressor` y comparación con los anteriores; `learning_curve` — train vs validation score vs tamaño de muestra; `validation_curve` — score vs un hiperparámetro; Decidir cuándo pasar a HPO vs cuándo seguir feature-engineering

**Fuentes de la clase 056:**

- Géron, **cap. 2** § *Select and Train a Model* + § *Better Evaluation Using Cross-Validation*.
- [sklearn `cross_val_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_score.html)
- [sklearn `learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html)
- [sklearn Scoring parameter](https://scikit-learn.org/1.8/modules/model_evaluation.html#scoring-parameter)
- [Model Cards for Model Reporting (Mitchell et al., 2019)](https://arxiv.org/abs/1810.03993)

<a id="t-learningrateeta"></a>

## Learning rate `η` (eta)

Tamaño del paso. Hiperparámetro crítico. Muy alto: el costo diverge o oscila. Muy bajo: tarda eternidades. Valores típicos: `0.001` a `0.1`.

Controla cuánto cambian los parámetros en cada actualización. Un paso demasiado grande salta por encima del mínimo y puede divergir; uno demasiado chico avanza lentamente y consume muchas iteraciones. Probalo en escala logarítmica mirando la curva de pérdida, después de escalar las variables. El valor adecuado depende del problema, del optimizador y del tamaño de lote, de modo que no conviene copiar uno sin verificar.

**Clases:** [Clase 070 — Gradient Descent: batch, stochastic, mini-batch](../../classes/parte-1-machine-learning-clasico/070-gradient-descent-batch-stochastic-mini-batch/README.md)

**Términos asociados:** [Learning schedule](l.md#t-learningschedule) · [Gradient descent (intuición)](g.md#t-gradientdescentintuicion) · [Feature scaling](f.md#t-featurescaling)

**Contenidos asociados:** Gradiente de la MSE y regla de update `θ := θ - η·∇`; Batch GD: usa todo el dataset por step; Stochastic GD: 1 muestra por step; Mini-batch GD: lotes de 32–256; Learning rate `η` y learning schedule; Feature scaling como prerrequisito; `SGDRegressor` de sklearn

**Fuentes de la clase 070:**

- Géron, **cap. 4** — *Training Models*, sección "Gradient Descent".
- [scikit-learn — `SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html)
- [scikit-learn — Stochastic Gradient Descent user guide](https://scikit-learn.org/1.8/modules/sgd.html)
- [Sebastian Ruder — *An overview of gradient descent optimization algorithms*](https://www.ruder.io/optimizing-gradient-descent/)

<a id="t-learningschedule"></a>

## Learning schedule

Función que **baja `η` con el tiempo**. Patrón común: `η_t = η₀ / (1 + decay·t)`. En sklearn: `learning_rate='invscaling'` con `eta0` y `power_t`.

Resuelve que una sola tasa no sirve para todo el entrenamiento: conviene avanzar rápido al principio y afinar después. Es una regla que modifica la tasa según la iteración o la época, o cuando la validación deja de mejorar. Usalo especialmente con SGD para reducir el ruido final. Si la tasa cae demasiado pronto, el modelo se queda lejos de una buena solución aunque parezca haber convergido.

**Clases:** [Clase 070 — Gradient Descent: batch, stochastic, mini-batch](../../classes/parte-1-machine-learning-clasico/070-gradient-descent-batch-stochastic-mini-batch/README.md)

**Términos asociados:** [Learning rate `η` (eta)](l.md#t-learningrateeta) · [Stochastic Gradient Descent (SGD)](s.md#t-stochasticgradientdescentsgd) · [Schedule](s.md#t-schedule) · [Warmup](w.md#t-warmup)

**Contenidos asociados:** Gradiente de la MSE y regla de update `θ := θ - η·∇`; Batch GD: usa todo el dataset por step; Stochastic GD: 1 muestra por step; Mini-batch GD: lotes de 32–256; Learning rate `η` y learning schedule; Feature scaling como prerrequisito; `SGDRegressor` de sklearn

**Fuentes de la clase 070:**

- Géron, **cap. 4** — *Training Models*, sección "Gradient Descent".
- [scikit-learn — `SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html)
- [scikit-learn — Stochastic Gradient Descent user guide](https://scikit-learn.org/1.8/modules/sgd.html)
- [Sebastian Ruder — *An overview of gradient descent optimization algorithms*](https://www.ruder.io/optimizing-gradient-descent/)

<a id="t-learningrate"></a>

## `learning_rate`

Fracción de cada corrección que realmente se aplica.

En boosting, el learning rate define qué fracción de la corrección propuesta por cada nuevo árbol se incorpora al modelo. Valores chicos hacen que se avance con cautela: suelen generalizar mejor, pero requieren más árboles. Valores grandes aprenden rápido y pueden sobreajustar o volverse inestables. Ajustalo siempre junto con la cantidad de árboles; una práctica útil es fijar un valor moderado y dejar que early stopping determine cuántas iteraciones hacen falta.

**Cuidado:** Bajar la tasa sin aumentar las iteraciones suele dejar el modelo subajustado.

**Clases:** [Clase 088 — Boosting: AdaBoost y Gradient Boosting](../../classes/parte-1-machine-learning-clasico/088-boosting-adaboost-gradient-boosting/README.md) · [Clase 113 — Optimizadores: Momentum, Nesterov, AdaGrad, RMSProp, Adam, AdamW (+ Lion, Sophia)](../../classes/parte-2-deep-learning/113-optimizadores-momentum-nesterov-adagrad-rmsprop-adam-adamw/README.md) · [Clase 115 — Learning rate scheduling](../../classes/parte-2-deep-learning/115-learning-rate-scheduling/README.md)

**Términos asociados:** [Early stopping](e.md#t-earlystopping) · [`n_estimators`](n.md#t-nestimators) · [Secuencial](s.md#t-secuencial) · [Learning rate `η` (eta)](l.md#t-learningrateeta)

**Fuentes de la clase 088:**

- Géron, **Hands-On Machine Learning**, 3ra ed., cap. 7 — "Ensemble Learning and Random Forests", sección **Boosting**.
- scikit-learn user guide: [Ensemble methods → Boosting](https://scikit-learn.org/1.8/modules/ensemble.html#adaboost).
- Friedman, J. (2001). *Greedy Function Approximation: A Gradient Boosting Machine*. Annals of Statistics.
- Freund & Schapire (1997). *A Decision-Theoretic Generalization of On-Line Learning and an Application to Boosting*.

<a id="t-leftjoin"></a>

## LEFT JOIN

Todas las filas del lado izquierdo (`df1`). Si no hay match en el derecho, columnas derechas quedan NaN. Útil para enriquecer datos sin perder ninguno.

Mantiene completa la tabla izquierda y le agrega datos de la derecha cuando la clave coincide. Es la elección habitual para enriquecer una tabla principal sin perder registros. Donde no hay pareja, las columnas nuevas quedan vacías, lo que también revela referencias incompletas. Si esperás que cada fila izquierda siga siendo una sola, la tabla derecha debe tener claves únicas; podés exigirlo con validate.

**Ejemplo:** Sumar a la lista de clientes su última compra, conservando a quienes nunca compraron.

**Cuidado:** Left join no asegura el mismo número de filas si la clave se repite a la derecha.

**Clases:** [Clase 027 — Pandas: concat, merge, join](../../classes/parte-0-prerrequisitos/027-pandas-concat-merge-join/README.md)

**Términos asociados:** [INNER JOIN](i.md#t-innerjoin) · [OUTER JOIN](o.md#t-outerjoin) · [`validate`](v.md#t-validate) · [Huérfano](h.md#t-huerfano)

**Contenidos asociados:** `concat` axis=0 (filas) vs axis=1 (columnas); `merge` how='inner'/'left'/'right'/'outer'; `on` vs `left_on`/`right_on`; `validate` para evitar duplicación; `indicator=True` para auditar; `df.join` por index

**Fuentes de la clase 027:**

- VanderPlas, **cap. 3** §§ 3.7-3.8.
- [pandas Merge user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/merging.html)

<a id="t-letterbox"></a>

## Letterbox

Escalar sin deformar y rellenar lo que falta.

Estirar una imagen para que encaje en un formato fijo deforma los objetos. Letterbox la escala conservando la proporción hasta que entra en el lienzo y rellena el espacio sobrante con un color uniforme. Se usa en el preprocesamiento de detectores como YOLO. Al interpretar las predicciones hay que deshacer el escalado y el relleno para que las cajas vuelvan a las coordenadas de la imagen original.

**Ejemplo:** Una imagen apaisada en un lienzo cuadrado queda con bandas arriba y abajo.

**Cuidado:** Si implementás la inferencia por tu cuenta y olvidás deshacerlo, las cajas salen corridas.

**Clases:** [Clase 134 — YOLOv11 práctico: detección, segmentación, pose, tracking](../../classes/parte-2-deep-learning/134-yolov11-deteccion-segmentacion-practica/README.md)

**Términos asociados:** [`imgsz`](i.md#t-imgsz) · [Bounding box](b.md#t-boundingbox) · [Padding](p.md#t-padding) · [Preprocesamiento](p.md#t-preprocesamiento)

**Fuentes de la clase 134:**

- [Ultralytics YOLOv11](https://docs.ultralytics.com/).
- Redmon et al. (2016), *You Only Look Once* — paper original.
- [Roboflow Universe](https://universe.roboflow.com/) — datasets pre-anotados.

<a id="t-levelwise"></a>

## Level-wise

Crecer el árbol piso por piso.

Crecimiento level-wise significa construir el árbol piso por piso: se dividen los nodos de un mismo nivel antes de pasar al siguiente. Produce árboles equilibrados, cuya complejidad se controla bien con la profundidad máxima. Es la estrategia tradicional de XGBoost por defecto. Conviene cuando preferís un comportamiento más conservador. Como gasta divisiones también en ramas que aportan poco, puede necesitar más hojas que el crecimiento leaf-wise para lograr la misma reducción de pérdida.

**Cuidado:** Equilibrado no significa que no pueda sobreajustar: limitá la profundidad.

**Clases:** [Clase 089 — XGBoost, LightGBM y CatBoost](../../classes/parte-1-machine-learning-clasico/089-xgboost-lightgbm-catboost/README.md)

**Términos asociados:** [Leaf-wise](l.md#t-leafwise) · [Árbol simétrico](a.md#t-arbolsimetrico) · [`max_depth`](m.md#t-maxdepth) · [Histograma](h.md#t-histograma)

**Fuentes de la clase 089:**

- **XGBoost docs** — <https://xgboost.readthedocs.io/>
- **LightGBM docs** — <https://lightgbm.readthedocs.io/>
- **CatBoost docs** — <https://catboost.ai/docs/>
- Chen, T. & Guestrin, C. (2016). *XGBoost: A Scalable Tree Boosting System*. KDD. <https://arxiv.org/abs/1603.02754>
- Ke, G. et al. (2017). *LightGBM: A Highly Efficient Gradient Boosting Decision Tree*. NeurIPS.
- Prokhorenkova, L. et al. (2018). *CatBoost: unbiased boosting with categorical features*. NeurIPS. <https://arxiv.org/abs/1706.09516>
- Géron, A. *Hands-On Machine Learning*, **cap. 7** (Ensemble Learning — mención a XGBoost).

<a id="t-leyenda"></a>

## Leyenda

La clave que dice qué representa cada color o trazo.

Es el recuadro que relaciona cada estilo visual con su significado. Permite leer gráficos con varias series sin adivinar. Debe usar nombres claros, aparecer en un lugar que no tape datos y mantener los mismos colores entre figuras relacionadas. Si hay demasiadas entradas, probablemente convenga dividir en paneles o destacar solo lo importante. Sin ella, un gráfico con varias series queda ambiguo.

**Cuidado:** Depender solo del color dificulta la lectura en blanco y negro o para personas con daltonismo.

**Clases:** [Clase 038 — Matplotlib: legends, colorbars, ticks, anotaciones](../../classes/parte-0-prerrequisitos/038-matplotlib-legends-colorbars-ticks-anotaciones/README.md)

**Términos asociados:** [Leyenda (`ax.legend`)](l.md#t-leyendaaxlegend) · [Ciclo de colores](c.md#t-ciclodecolores) · [Luminancia](l.md#t-luminancia)

**Contenidos asociados:** Legend con bbox_to_anchor; Colorbar con label y ticks discretos; Tick formatters: percent, scientific, custom; `ax.annotate` con flecha; `axhline` / `axvline` / `axhspan`; Log scale: `ax.set_yscale('log')`

**Fuentes de la clase 038:**

- VanderPlas, **cap. 4** §§ 4.7-4.9.
- [matplotlib text and annotations](https://matplotlib.org/3.10.8/users/explain/text/annotations.html)

<a id="t-leyendaaxlegend"></a>

## Leyenda (`ax.legend`)

Mapeo labels↔elementos del plot. Auto-detecta si pones `label=` en `plot/scatter`. Posición con `loc=` o `bbox_to_anchor=` para colocarla fuera del axes.

Identifica qué representa cada color, marcador o línea. Matplotlib la construye a partir del texto que pasás en label al graficar, y la mostrás llamando a legend sobre el eje. Podés elegir ubicación, columnas y título, o anclarla fuera del área de datos. Con pocas series, a veces es más claro rotular directamente cada línea. Revisá que no tape puntos relevantes.

**Ejemplo:** Distinguir en un mismo gráfico las curvas de entrenamiento y validación.

**Cuidado:** Definir label sin llamar a legend no muestra nada.

**Clases:** [Clase 038 — Matplotlib: legends, colorbars, ticks, anotaciones](../../classes/parte-0-prerrequisitos/038-matplotlib-legends-colorbars-ticks-anotaciones/README.md)

**Términos asociados:** [Leyenda](l.md#t-leyenda) · [Axes](a.md#t-axes) · [Artist](a.md#t-artist) · [Anotación](a.md#t-anotacion)

**Contenidos asociados:** Legend con bbox_to_anchor; Colorbar con label y ticks discretos; Tick formatters: percent, scientific, custom; `ax.annotate` con flecha; `axhline` / `axvline` / `axhspan`; Log scale: `ax.set_yscale('log')`

**Fuentes de la clase 038:**

- VanderPlas, **cap. 4** §§ 4.7-4.9.
- [matplotlib text and annotations](https://matplotlib.org/3.10.8/users/explain/text/annotations.html)

<a id="t-lifespan"></a>

## `lifespan`

Código que corre al arrancar y al apagar la aplicación.

Es el lugar de FastAPI para preparar y liberar recursos que viven tanto como la aplicación. Se define como un gestor de contexto asíncrono: lo anterior al yield corre al arrancar y lo posterior al apagar. Usalo para cargar el modelo o abrir conexiones una sola vez y guardarlos en app.state, en lugar de repetir ese costo en cada pedido, que es una causa típica de latencia alta.

**Cuidado:** En tests, TestClient dispara este código solo si lo usás dentro de un bloque with.

**Clases:** [Clase 199 — APIs con FastAPI sirviendo modelos](../../classes/parte-4-mlops/199-apis-con-fastapi-sirviendo-modelos/README.md)

**Términos asociados:** [Esquema](e.md#t-esquema) · [503](simbolos.md#t-503) · [Context manager](c.md#t-contextmanager) · [Cold start](c.md#t-coldstart)

**Contenidos asociados:** ASGI vs WSGI: por qué FastAPI no es Flask; Pydantic v2: validación + serialización; Lifespan: cargar modelo 1 vez; Sync vs async para predict; Batching: `/predict-batch`; Observabilidad: `/health`, `/metrics`, logs estructurados

**Fuentes de la clase 199:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 11**.
- [FastAPI docs](https://fastapi.tiangolo.com/) — *Tutorial* y *Advanced User Guide*.
- [Pydantic v2 migration guide](https://docs.pydantic.dev/2.12/migration/) — qué cambió desde v1.
- [Locust](https://locust.io/) — loadtest distribuido en Python.
- [NVIDIA Triton](https://github.com/triton-inference-server/server) — alternativa para producción seria.

<a id="t-likelihood"></a>

## Likelihood

Qué tan probables son los datos para cada valor del parámetro.

Conecta los datos con los parámetros: para cada valor posible del parámetro dice qué tan probables son las observaciones que tenés, según el modelo elegido. Por ejemplo, para compras sobre visitas se suele usar un modelo binomial. En Bayes se multiplica por el prior para obtener el posterior. Elegirla bien es parte esencial del modelado, porque define qué se supone sobre cómo se generan los datos. Si los datos simulados no se parecen a los reales, es el primer lugar a revisar.

**Cuidado:** No es la probabilidad del parámetro: vista como función de él, no tiene por qué sumar uno.

**Clases:** [Clase 192 — Bayes intro: priors, posterior, MCMC con PyMC](../../classes/parte-3-estadistica-inferencial/192-bayes-intro-priors-posterior-mcmc-con-pymc/README.md)

**Términos asociados:** [Prior](p.md#t-prior) · [Posterior](p.md#t-posterior) · [MCMC](m.md#t-mcmc) · [Posterior predictive](p.md#t-posteriorpredictive)

**Fuentes de la clase 192:**

- McElreath, R. (2020), *Statistical Rethinking* (2ª ed.), CRC Press — el mejor libro para empezar.
- Gelman et al. (2013), *Bayesian Data Analysis* (3ª ed.) — la referencia técnica completa.
- Martin, O. (2024), *Bayesian Modeling and Computation in Python* — Python-first, con PyMC v5.
- [PyMC v5 docs](https://www.pymc.io/) — sección *Introductory Overview*.
- [NumPyro docs](https://num.pyro.ai/) — JAX-based.
- [ArviZ docs](https://arviz-devs.github.io/arviz/) — diagnóstico backend-agnóstico.
- Hoffman & Gelman (2014), *The No-U-Turn Sampler*, JMLR — paper de NUTS.

<a id="t-lineplot"></a>

## Line plot

Une puntos con líneas. Implica continuidad/orden en X — solo úsalo cuando X tiene **orden natural** (tiempo, espacio, secuencia).

Muestra cómo cambia una variable a lo largo de otra que tiene orden, y la línea sugiere continuidad entre puntos consecutivos. Es ideal para series temporales o curvas de una función. Los datos deben estar ordenados según el eje horizontal. Para comparar varias series, usá pocas líneas con leyenda clara o separalas en paneles. Los marcadores ayudan a ver dónde hay datos reales.

**Ejemplo:** La evolución mensual de usuarios activos.

**Cuidado:** Unir categorías sin orden inventa una tendencia, y los huecos temporales pueden quedar disimulados.

**Clases:** [Clase 036 — Matplotlib: line, scatter, bar, histogram, boxplot](../../classes/parte-0-prerrequisitos/036-matplotlib-line-scatter-bar-histogram-boxplot/README.md)

**Términos asociados:** [Scatter](s.md#t-scatter) · [Bar / barh](b.md#t-barbarh) · [Serie temporal](s.md#t-serietemporal)

**Contenidos asociados:** Line: tendencias y series temporales; Scatter: relación entre dos variables; Bar y barh: categóricas; Histogram: distribución de una continua; Boxplot: distribución resumida + outliers; Errorbar y fill_between

**Fuentes de la clase 036:**

- VanderPlas, **cap. 4** §§ 4.2-4.5.
- [matplotlib gallery](https://matplotlib.org/3.10.8/gallery/index.html)

<a id="t-linearregressionsklearn"></a>

## `LinearRegression` (sklearn)

Estimador en `sklearn.linear_model`. **No usa ecuación normal** — usa `scipy.linalg.lstsq` (pseudoinversa SVD). Sin hiperparámetros relevantes salvo `fit_intercept`. Atributos post-fit: `coef_` (los $\theta_1 \dots \theta_n$) e `intercept_` ($\theta_0$).

Es la implementación de mínimos cuadrados ordinarios de scikit-learn. Llamás a fit con las variables y el objetivo, y obtenés los coeficientes y el intercepto para predecir. Resuelve el problema de forma directa, sin tasa de aprendizaje ni iteraciones que ajustar en el caso denso habitual. Usala como línea base en regresión. No regulariza: si hay muchas variables correlacionadas o sobreajuste, probá Ridge o Lasso.

**Clases:** [Clase 069 — Regresión lineal: ecuación normal vs gradient descent](../../classes/parte-1-machine-learning-clasico/069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md)

**Términos asociados:** [Hipótesis lineal](h.md#t-hipotesislineal) · [Pseudoinversa de Moore-Penrose ($X^+$)](p.md#t-pseudoinversademoorepenrosex) · [`coef_`](c.md#t-coef) · [`fit_intercept=True`](f.md#t-fitintercepttrue)

**Contenidos asociados:** Hipótesis lineal y notación vectorial; MSE como función de costo; Ecuación normal (forma cerrada); Pseudoinversa SVD; Gradient descent (intuición); Complejidad computacional

**Fuentes de la clase 069:**

- Géron, **cap. 4** § *Linear Regression*, *The Normal Equation*, *Computational Complexity*.
- [sklearn LinearRegression](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LinearRegression.html)
- [NumPy `linalg.pinv`](https://numpy.org/doc/2.4/reference/generated/numpy.linalg.pinv.html)
- [Wikipedia — Moore-Penrose pseudoinverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse)

<a id="t-lineasbandasdereferencia"></a>

## Líneas/bandas de referencia

`axhline(y)` horizontal, `axvline(x)` vertical, `axhspan(y1, y2)` banda horizontal. Útiles para umbrales, medias, eventos.

Agregan contexto visual para juzgar los datos: un objetivo, un límite, un promedio o un período especial. Las líneas marcan un valor o un momento y las bandas un intervalo. axhline y axvline trazan rectas horizontales y verticales; axhspan y axvspan sombrean franjas. Conviene dibujarlas discretas y explicar qué representan. Dales una etiqueta si querés incluirlas en la leyenda. Decidí siempre según lo que quieras comunicar.

**Ejemplo:** Una línea horizontal con la meta mensual sobre las ventas reales.

**Cuidado:** Una banda sombreada manualmente no es un intervalo de confianza salvo que la hayas calculado como tal.

**Clases:** [Clase 038 — Matplotlib: legends, colorbars, ticks, anotaciones](../../classes/parte-0-prerrequisitos/038-matplotlib-legends-colorbars-ticks-anotaciones/README.md)

**Términos asociados:** [`ax.annotate`](a.md#t-axannotate) · [Leyenda](l.md#t-leyenda) · [Errorbar](e.md#t-errorbar)

**Contenidos asociados:** Legend con bbox_to_anchor; Colorbar con label y ticks discretos; Tick formatters: percent, scientific, custom; `ax.annotate` con flecha; `axhline` / `axvline` / `axhspan`; Log scale: `ax.set_yscale('log')`

**Fuentes de la clase 038:**

- VanderPlas, **cap. 4** §§ 4.7-4.9.
- [matplotlib text and annotations](https://matplotlib.org/3.10.8/users/explain/text/annotations.html)

<a id="t-linkage"></a>

## Linkage

Criterio para medir la distancia entre dos clusters durante la fusión. Las cuatro opciones que importan: - **`ward`** (default sklearn): minimiza la varianza intra-cluster al fusionar. Tiende a producir clusters de tamaño parecido. Solo con distancia euclidiana. - **`complete`** (max-linkage): distancia entre los dos puntos más lejanos. Produce clusters compactos. - **`average`**: promedio de todas las distancias entre puntos de ambos clusters. Compromiso razonable. - **`single`** (min-linkage): distancia entre los dos puntos más cercanos. Sufre *chaining* — un puente fino de puntos une dos clusters que deberían quedar separados.

El linkage define qué significa que dos grupos estén cerca en el clustering jerárquico. Ward fusiona buscando el menor aumento de varianza interna; complete mira los puntos más lejanos; average, el promedio de distancias; single, los más próximos. La elección cambia la forma de los grupos resultantes. Empezá con ward para grupos compactos numéricos y probá otros si la estructura es alargada o necesitás una métrica no euclidiana.

**Cuidado:** Single puede encadenar grupos distintos a través de unos pocos puntos intermedios.

**Clases:** [Clase 097 — Agglomerative, BIRCH, Mean Shift, Affinity Propagation, Spectral](../../classes/parte-1-machine-learning-clasico/097-clustering-agglomerative-birch-mean-shift-affinity-propagation-spectra/README.md)

**Términos asociados:** [Clustering aglomerativo (jerárquico)](c.md#t-clusteringaglomerativojerarquico) · [Dendrograma](d.md#t-dendrograma) · [Distancia euclidiana](d.md#t-distanciaeuclidiana) · [Cluster](c.md#t-cluster)

**Contenidos asociados:** **Agglomerative**; **BIRCH**; **Mean Shift**; **Affinity Propagation**; **Spectral**

**Fuentes de la clase 097:**

- Géron, *Hands-On ML*, **cap. 9** § *Other Clustering Algorithms*.
- [scikit-learn — Clustering overview (tabla comparativa)](https://scikit-learn.org/1.8/modules/clustering.html#overview-of-clustering-methods)
- [scipy `linkage` + `dendrogram`](https://docs.scipy.org/doc/scipy-1.18.0/reference/cluster.hierarchy.html)
- [Frey & Dueck (2007) — Affinity Propagation paper](https://www.science.org/doi/10.1126/science.1136800)
- [von Luxburg (2007) — A Tutorial on Spectral Clustering](https://arxiv.org/abs/0711.0189)

<a id="t-linter"></a>

## Linter

Revisa el código sin ejecutarlo y señala problemas.

Detecta errores y malas prácticas antes de que el programa corra. Lee el código y lo compara con un conjunto de reglas: nombres no definidos, imports sin usar, comparaciones sospechosas. Así te enterás al escribir y no después de una ejecución larga. Usalo en el editor y en las verificaciones automáticas del proyecto. Cada aviso merece entenderse; algunos se corrigen solos y otros son decisiones de estilo que el equipo puede desactivar.

**Ejemplo:** Escribís mal el nombre de una variable y el linter lo marca como indefinido.

**Cuidado:** Silenciar reglas a ciegas para que desaparezcan los avisos.

**Clases:** [Clase 005 — VS Code / Cursor para Python y Jupyter](../../classes/parte-0-prerrequisitos/005-vs-code-cursor-para-python-y-jupyter/README.md)

**Términos asociados:** [ruff](r.md#t-ruff) · [Formateador](f.md#t-formateador) · [Verificación estática](v.md#t-verificacionestatica)

**Contenidos asociados:** Selección de intérprete por workspace; Debugger gráfico vs `print`; Notebooks nativos en VS Code; ruff = linter + formatter en uno; Tests integrados (`pytest`); Extensiones esenciales; Cursor: cuándo sí

**Fuentes de la clase 005:**

- [VS Code Python docs](https://code.visualstudio.com/docs/python/python-tutorial)
- [VS Code Jupyter docs](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)
- [ruff docs](https://docs.astral.sh/ruff/)
- [Cursor docs](https://docs.cursor.com/)

<a id="t-listcomprehension"></a>

## List comprehension

Expresión `[expr for x in iterable if cond]` que **construye una lista** completa en memoria. Equivalente idiomático a `for + append + if`. Más rápida y legible *si la expresión es simple*.

Resume el patrón de crear una lista vacía, recorrer algo y agregar resultados. La expresión se lee: qué producir, a partir de qué y, opcionalmente, con qué filtro. Usala para transformaciones y filtros simples que querés tener completos en una lista. Si hay varios niveles anidados o efectos secundarios como imprimir, un bucle común se entiende mejor. Con muchísimos datos, considerá una generator expression para no cargar todo.

**Ejemplo:** `[p * 2 for p in precios if p > 0]` duplica solo los precios positivos.

**Cuidado:** El `if` que filtra va al final; un `if-else` que elige el valor va antes del `for`.

**Clases:** [Clase 007 — Comprehensions y generadores](../../classes/parte-0-prerrequisitos/007-comprehensions-y-generadores/README.md)

**Términos asociados:** [Comprehension](c.md#t-comprehension) · [Generator expression](g.md#t-generatorexpression) · [Iterable](i.md#t-iterable)

**Contenidos asociados:** List comprehension: `[expr for x in xs if cond]`; Dict/set comprehensions; Generator expressions: `(expr for x in xs)`; Funciones generadoras con `yield`; `itertools` — la caja de herramientas; Comprehension vs loop: cuándo NO

**Fuentes de la clase 007:**

- Ramalho, *Fluent Python* 2e — caps. 2 y 17.
- [PEP 202 — List Comprehensions](https://peps.python.org/pep-0202/)
- [PEP 255 — Simple Generators](https://peps.python.org/pep-0255/)
- [`itertools` docs](https://docs.python.org/3.12/library/itertools.html)

<a id="t-literal"></a>

## `Literal`

Restringe a un conjunto de valores: `Literal['asc', 'desc']` solo acepta esas 2 strings. Útil para flags, modos, enums simples.

Sirve cuando no alcanza con decir que algo es texto: solo ciertos valores son válidos. El verificador avisa si pasás otro, y el editor puede sugerir las opciones. Es útil para parámetros de modo o dirección. La restricción vale para el análisis estático, no en ejecución, así que una entrada externa se valida aparte. Si las opciones tienen comportamiento propio o se reutilizan mucho, un `Enum` puede ser mejor.

**Ejemplo:** `orden: Literal["asc", "desc"]` permite que mypy detecte `"ascendente"`.

**Cuidado:** Esperar una excepción al ejecutar con un valor no permitido.

**Clases:** [Clase 013 — Type hints y mypy](../../classes/parte-0-prerrequisitos/013-type-hints-y-mypy/README.md)

**Términos asociados:** [Type hint (annotation)](t.md#t-typehintannotation) · [mypy](m.md#t-mypy) · [Runtime](r.md#t-runtime)

**Contenidos asociados:** Sintaxis básica: `x: int`, `-> bool`; Tipos compuestos modernos (3.9+): `list[int]`; `Optional[X]` y `X; `Literal`, `TypedDict`, `Protocol`; `mypy`: instalar y correr; `reveal_type(x)` y `# type: ignore`; Cuándo SÍ y cuándo NO

**Fuentes de la clase 013:**

- Ramalho, *Fluent Python* 2e — cap. 8.
- [`typing` docs](https://docs.python.org/3.12/library/typing.html)
- [mypy docs](https://mypy.readthedocs.io/)
- [PEP 484 — Type Hints](https://peps.python.org/pep-0484/)
- [PEP 604 — `X | Y` syntax](https://peps.python.org/pep-0604/)

<a id="t-llm"></a>

## LLM

Modelo de lenguaje grande que predice el siguiente token.

Un modelo de lenguaje grande es una red, generalmente un Transformer, entrenada con enormes cantidades de texto para predecir el siguiente token. Con esa habilidad puede redactar, resumir, traducir o responder, guiado por instrucciones. Podés usarlo con prompting, agregarle documentos recuperados o ajustarlo. Elegí según calidad en tu tarea, costo, latencia y privacidad, y evaluá con casos propios. Medí antes de decidir.

**Cuidado:** Puede generar afirmaciones falsas con tono seguro; verificá cuando la exactitud importa.

**Clases:** [Clase 148 — LLMs aplicados: fine-tuning, prompting (+ LoRA / QLoRA, DPO, vLLM)](../../classes/parte-2-deep-learning/148-llms-aplicados-fine-tuning-prompting/README.md)

**Términos asociados:** [Token](t.md#t-token) · [Prompt](p.md#t-prompt) · [Few-shot](f.md#t-fewshot) · [SFT](s.md#t-sft) · [Serving](s.md#t-serving)

**Fuentes de la clase 148:**

- Hu et al. (2021), *LoRA: Low-Rank Adaptation of Large Language Models*, ICLR.
- Dettmers et al. (2023), *QLoRA: Efficient Finetuning of Quantized LLMs*, NeurIPS.
- Rafailov et al. (2023), *Direct Preference Optimization*, NeurIPS.
- Kwon et al. (2023), *Efficient Memory Management for LLM Serving with PagedAttention*, SOSP.
- [PEFT docs](https://huggingface.co/docs/peft), [TRL docs](https://huggingface.co/docs/trl), [vLLM docs](https://docs.vllm.ai/).

<a id="t-localoutlierfactorlof"></a>

## Local Outlier Factor (LOF)

Compara la densidad local de un punto con la de sus k vecinos. Si la densidad es mucho menor que la de sus vecinos, es outlier. Bueno para anomalías **locales** (un punto raro dentro de un cluster). No escala bien a N muy grande.

LOF compara la densidad alrededor de un punto con la que hay alrededor de sus vecinos. Un punto es sospechoso si está en un lugar mucho menos denso que ellos, aunque en términos globales no esté lejos. Eso permite hallar anomalías locales cuando existen grupos de densidades distintas. Usalo en datos de tamaño moderado y baja dimensión, escalá las columnas y probá distintos valores de n_neighbors.

**Cuidado:** Por defecto se usa con fit_predict sobre los mismos datos; para puntuar casos nuevos necesitás novelty igual a True.

**Clases:** [Clase 099 — Detección de anomalías: Isolation Forest, LOF, One-Class SVM](../../classes/parte-1-machine-learning-clasico/099-deteccion-de-anomalias-isolation-forest-lof-one-class-svm/README.md)

**Términos asociados:** [Vecinos](v.md#t-vecinos) · [Novelty detection](n.md#t-noveltydetection) · [Isolation Forest](i.md#t-isolationforest) · [Anomaly / outlier detection](a.md#t-anomalyoutlierdetection)

**Contenidos asociados:** Outlier vs novelty detection; Isolation Forest; Local Outlier Factor (LOF); One-Class SVM; Elliptic Envelope; `score_samples` y umbrales; Evaluación sin labels

**Fuentes de la clase 099:**

- Géron, **cap. 9** § *Anomaly Detection*.
- [sklearn — Novelty and Outlier Detection](https://scikit-learn.org/1.8/modules/outlier_detection.html)
- [sklearn — IsolationForest](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.IsolationForest.html)
- [sklearn — LocalOutlierFactor](https://scikit-learn.org/1.8/modules/generated/sklearn.neighbors.LocalOutlierFactor.html)
- Liu, Ting & Zhou (2008), *Isolation Forest*, ICDM.

<a id="t-lockfile"></a>

## Lock file

Lista resuelta con versiones exactas de todas las dependencias.

Fija exactamente qué se instala. A partir de las dependencias que pediste, un resolvedor elige versiones compatibles, incluidas las indirectas, y las anota, a menudo con hashes de los paquetes. Así otra máquina instala lo mismo en vez de lo más reciente. Usalo en proyectos que deban reproducirse o desplegarse, y actualizalo de forma deliberada. Conviene confirmarlo en git junto con el código que lo usa.

**Ejemplo:** uv.lock o poetry.lock confirmados en el repositorio.

**Cuidado:** No fija por sí solo el sistema operativo, controladores de GPU ni bibliotecas del sistema.

**Clases:** [Clase 228 — Reproducibilidad: seeds, lock files, versionado de datasets](../../classes/parte-7-etica-fairness-privacidad/228-reproducibilidad-seeds-lock-files-versionado-de-datasets/README.md)

**Términos asociados:** [Manifiesto](m.md#t-manifiesto) · [Determinismo](d.md#t-determinismo) · [`requirements.txt` vs `pyproject.toml` vs `environment.yml`](r.md#t-requirementstxtvspyprojecttomlvsenvironmentyml) · [Imagen](i.md#t-imagen) · [Hash](h.md#t-hash)

**Contenidos asociados:** Fuentes de no-determinismo; Seeds en stack Python; Lock files vs requirements; Ambiente reproducible; Versionado de datasets; Documentación: datasheets + model cards

**Fuentes de la clase 228:**

- Pineau, J. et al. [*Improving Reproducibility in Machine Learning Research*](https://arxiv.org/abs/2003.12206) (JMLR 2021) — el NeurIPS Reproducibility Checklist.
- Gebru, T. et al. [*Datasheets for Datasets*](https://arxiv.org/abs/1803.09010) (CACM 2021).
- Mitchell, M. et al. [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993) (FAT* 2019).
- Hutson, M. *Artificial intelligence faces reproducibility crisis* (Science, 2018).
- [PyTorch Reproducibility notes](https://pytorch.org/docs/2.13/notes/randomness.html) — qué controla cada flag.
- [DVC docs](https://dvc.org/doc) · [uv (lock files modernos)](https://docs.astral.sh/uv/).

<a id="t-log"></a>

## Log

Un mensaje que registra qué hizo el programa.

Es el diario de lo que hizo un programa. Cuando algo falla de noche o en otro servidor, los registros permiten reconstruir qué pasó sin haber estado mirando. Un buen mensaje dice qué operación ocurrió, sobre qué y con qué resultado. Registrá hitos, advertencias y errores, no cada paso trivial. A diferencia de `print`, el sistema de logging agrega gravedad, origen y destino configurables.

**Ejemplo:** Una línea indica que se procesó un archivo y cuántas filas se descartaron.

**Cuidado:** Escribir tokens, contraseñas o datos personales en los registros.

**Clases:** [Clase 012 — Logging](../../classes/parte-0-prerrequisitos/012-logging/README.md) · [Clase 157 — Variational Autoencoders (VAE)](../../classes/parte-2-deep-learning/157-variational-autoencoders-vae/README.md)

**Términos asociados:** [Logger](l.md#t-logger) · [Nivel](n.md#t-nivel) · [Traceback](t.md#t-traceback)

**Contenidos asociados:** `print` vs `logging`; Niveles: DEBUG/INFO/WARNING/ERROR/CRITICAL; Logger jerárquico por módulo; Handlers: consola, archivo, rotating; Formatters; `logging.basicConfig` y sus límites

**Fuentes de la clase 012:**

- [Logging HOWTO](https://docs.python.org/3.12/howto/logging.html)
- [Logging Cookbook](https://docs.python.org/3.12/howto/logging-cookbook.html)
- [`logging.config` — dictConfig](https://docs.python.org/3.12/library/logging.config.html)

<a id="t-logloss"></a>

## Log-loss

Castigo según la probabilidad que le diste a la respuesta correcta.

Puntúa un clasificador según cuánta probabilidad dio a lo que realmente pasó. Una respuesta correcta y confiada casi no cuesta; una equivocada y muy segura cuesta muchísimo. Se promedia sobre todas las muestras y menor es mejor. Usalo para entrenar o comparar modelos cuando las probabilidades importan. Es sensible a unos pocos errores extremos, que conviene inspeccionar porque pueden ser etiquetas mal puestas.

**Clases:** [Clase 075 — Regresión logística binaria y softmax](../../classes/parte-1-machine-learning-clasico/075-regresion-logistica-binaria-y-softmax/README.md)

**Términos asociados:** [Log-loss (cross-entropy binaria)](l.md#t-loglosscrossentropybinaria) · [Brier](b.md#t-brier) · [Sigmoide](s.md#t-sigmoide) · [Calibración](c.md#t-calibracion)

**Contenidos asociados:** Sigmoide y log-odds; Log-loss (cross-entropy binaria); Regularización (`C`, `penalty`); Softmax para multiclase; Softmax vs one-vs-rest; Predict_proba y calibración

**Fuentes de la clase 075:**

- Géron, **cap. 4** § *Logistic Regression* y § *Softmax Regression*.
- [sklearn — Probability calibration](https://scikit-learn.org/1.8/modules/calibration.html)
- [sklearn — `LogisticRegression`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LogisticRegression.html)
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML — paper canónico sobre Platt vs isotonic en RF, SVM, boosting, NB.
- Guo et al. (2017), *On Calibration of Modern Neural Networks* — temperature scaling.

<a id="t-loglosscrossentropybinaria"></a>

## Log-loss (cross-entropy binaria)

`-[y·log(p) + (1-y)·log(1-p)]`. Función de costo convexa de la logística. Penaliza fuerte la confianza alta cuando te equivocás (predecir 0.99 y que sea 0 cuesta ~4.6).

Es el costo que se minimiza al entrenar una regresión logística. Para cada muestra toma el logaritmo de la probabilidad asignada a la clase que realmente ocurrió, con signo negativo, y promedia. Así castiga muchísimo estar muy seguro y equivocarse. Usalo para entrenar y para evaluar probabilidades, no solo clases. Compará su valor con el de predecir siempre la prevalencia para saber si aporta.

**Clases:** [Clase 075 — Regresión logística binaria y softmax](../../classes/parte-1-machine-learning-clasico/075-regresion-logistica-binaria-y-softmax/README.md)

**Términos asociados:** [Log-loss](l.md#t-logloss) · [Cross-entropy categórica](c.md#t-crossentropycategorica) · [Sigmoide σ(z)](s.md#t-sigmoidez) · [Brier score](b.md#t-brierscore)

**Contenidos asociados:** Sigmoide y log-odds; Log-loss (cross-entropy binaria); Regularización (`C`, `penalty`); Softmax para multiclase; Softmax vs one-vs-rest; Predict_proba y calibración

**Fuentes de la clase 075:**

- Géron, **cap. 4** § *Logistic Regression* y § *Softmax Regression*.
- [sklearn — Probability calibration](https://scikit-learn.org/1.8/modules/calibration.html)
- [sklearn — `LogisticRegression`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LogisticRegression.html)
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML — paper canónico sobre Platt vs isotonic en RF, SVM, boosting, NB.
- Guo et al. (2017), *On Calibration of Modern Neural Networks* — temperature scaling.

<a id="t-logodds"></a>

## Log-odds

Escala en la que suman muchos clasificadores antes de convertirse en probabilidad.

Los log-odds son el logaritmo del cociente entre la probabilidad de un evento y la de que no ocurra. Muchos clasificadores, como la regresión logística o el boosting, suman contribuciones en esa escala, que no tiene límites, y al final la convierten en probabilidad con la sigmoide. Es clave al leer SHAP: las contribuciones pueden estar expresadas en log-odds, no en puntos de probabilidad. Convertí la suma completa, no cada aporte por separado.

**Ejemplo:** Un log-odds de cero equivale a una probabilidad de 0,5.

**Cuidado:** El mismo aporte en log-odds cambia la probabilidad de forma distinta según el punto de partida.

**Clases:** [Clase 087 — SHAP en profundidad: TreeExplainer, KernelExplainer, DeepExplainer](../../classes/parte-1-machine-learning-clasico/087-shap-en-profundidad-treeexplainer-deepexplainer/README.md)

**Términos asociados:** [Odds](o.md#t-odds) · [Sigmoide](s.md#t-sigmoide) · [Logit](l.md#t-logit) · [Valor de Shapley (`φ`)](v.md#t-valordeshapley)

**Fuentes de la clase 087:**

- Lundberg & Lee (2017), *A Unified Approach to Interpreting Model Predictions*, NeurIPS.
- Lundberg et al. (2020), *From local explanations to global understanding with explainable AI for trees*, Nature Machine Intelligence.
- [SHAP docs](https://shap.readthedocs.io/).
- Molnar, C. *Interpretable Machine Learning* — cap. SHAP.

<a id="t-loguniforme"></a>

## Log-uniforme

Muestreo que reparte por igual entre órdenes de magnitud.

El muestreo log-uniforme reparte las pruebas de manera pareja entre órdenes de magnitud, en lugar de entre intervalos de igual tamaño. Es lo adecuado para valores como la tasa de aprendizaje o la fuerza de regularización, donde importa la diferencia proporcional. Usalo cuando el rango abarque varias potencias de diez. Los límites tienen que ser positivos. En Keras Tuner se indica con sampling igual a log.

**Ejemplo:** Entre 0,0001 y 0,1, cada década recibe aproximadamente la misma cantidad de pruebas.

**Cuidado:** Un muestreo uniforme común en ese rango casi nunca probaría los valores más chicos.

**Clases:** [Clase 105 — Keras Tuner (+ Optuna, Ray Tune)](../../classes/parte-2-deep-learning/105-keras-tuner/README.md)

**Términos asociados:** [Espacio de búsqueda](e.md#t-espaciodebusqueda) · [Learning rate `η` (eta)](l.md#t-learningrateeta) · [`RandomizedSearchCV(estimator, param_distributions, n_iter, cv, scoring)`](r.md#t-randomizedsearchcvestimatorparamdistributionsnitercvscoring)

**Fuentes de la clase 105:**

- Géron, **cap. 10** — *Fine-Tuning Neural Network Hyperparameters*.
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
- Li et al. (2017), *Hyperband*, JMLR.
- Akiba et al. (2019), *Optuna: A Next-Generation Hyperparameter Optimization Framework*, KDD.
- Liaw et al. (2018), *Tune: A Research Platform for Distributed Model Selection and Training*.
- [Keras Tuner docs](https://keras.io/keras_tuner/), [Optuna docs](https://optuna.org/), [Ray Tune docs](https://docs.ray.io/en/releases-2.57.0/tune/index.html).

<a id="t-logger"></a>

## Logger

Punto de entrada para emitir logs. Se obtiene con `logging.getLogger(__name__)` — esto crea un logger nombrado por el módulo. Característica clave: los loggers son **jerárquicos** (separados por `.`); un hijo sin nivel propio hereda el nivel efectivo de sus ancestros, y sus registros se propagan hacia arriba hasta los handlers de root.

Es el objeto con el que tu código anota lo que ocurre, sin decidir dónde va a parar. Pedís uno con el nombre del módulo y llamás `info`, `warning` o `error`. Los nombres forman una jerarquía y los mensajes suben hacia los handlers de los loggers superiores, así que se puede configurar todo en un solo lugar. Usalo en vez de `print` en cualquier programa que vaya a correr sin que lo mires.

**Ejemplo:** `logger = logging.getLogger(__name__)` y luego `logger.info("carga completa")`.

**Cuidado:** Agregar handlers dentro de cada módulo termina duplicando mensajes.

**Clases:** [Clase 012 — Logging](../../classes/parte-0-prerrequisitos/012-logging/README.md)

**Términos asociados:** [Handler](h.md#t-handler) · [Formatter](f.md#t-formatter) · [Nivel (DEBUG/INFO/WARNING/ERROR/CRITICAL)](n.md#t-niveldebuginfowarningerrorcritical) · [`dictConfig`](d.md#t-dictconfig)

**Contenidos asociados:** `print` vs `logging`; Niveles: DEBUG/INFO/WARNING/ERROR/CRITICAL; Logger jerárquico por módulo; Handlers: consola, archivo, rotating; Formatters; `logging.basicConfig` y sus límites

**Fuentes de la clase 012:**

- [Logging HOWTO](https://docs.python.org/3.12/howto/logging.html)
- [Logging Cookbook](https://docs.python.org/3.12/howto/logging-cookbook.html)
- [`logging.config` — dictConfig](https://docs.python.org/3.12/library/logging.config.html)

<a id="t-logit"></a>

## Logit

La salida de la última capa antes de la activación.

El logit es el número que entrega la última capa antes de aplicar la activación de salida. No tiene límites y todavía no es una probabilidad. La sigmoide lo convierte en probabilidad en problemas binarios y softmax lo hace entre varias clases. Muchas funciones de pérdida reciben logits directamente porque así calculan de forma numéricamente más estable; en Keras se indica con from_logits.

**Ejemplo:** Un logit cero pasado por la sigmoide da 0,5.

**Cuidado:** Aplicar la activación y además declarar from_logits, o al revés, produce un entrenamiento incorrecto sin dar necesariamente error.

**Clases:** [Clase 101 — Regresión y clasificación con MLP](../../classes/parte-2-deep-learning/101-regresion-y-clasificacion-con-mlp/README.md)

**Términos asociados:** [Activación de salida](a.md#t-activaciondesalida) · [Log-odds](l.md#t-logodds) · [Softmax](s.md#t-softmax) · [Sigmoide](s.md#t-sigmoide)

**Fuentes de la clase 101:**

- Géron, **cap. 10** — *Building an Image Classifier Using the Sequential API* y *Building a Regression MLP*.
- [Keras docs — Training & evaluation](https://keras.io/guides/training_with_built_in_methods/).
- [Keras docs — Callbacks API](https://keras.io/api/callbacks/).
- Glorot & Bengio (2010), *Understanding the difficulty of training deep feedforward neural networks*.

<a id="t-logits"></a>

## Logits

Puntajes sin normalizar, uno por token.

Son los puntajes que entrega la última capa antes de convertirlos en probabilidades. En un modelo de lenguaje hay uno por cada token del vocabulario; softmax los transforma en una distribución. Muchas funciones de pérdida reciben los logits directamente porque es numéricamente más estable. Antes de muestrear se pueden ajustar, dividiéndolos por la temperatura o filtrando candidatos. Pueden ser negativos y no suman uno.

**Cuidado:** Si la pérdida espera logits y le pasás probabilidades, o al revés, el entrenamiento aprende mal sin avisar.

**Clases:** [Clase 139 — Generación de texto char-RNN](../../classes/parte-2-deep-learning/139-generacion-de-texto-char-rnn/README.md) · [Clase 143 — Transformers: arquitectura, BERT, GPT (+ Flash Attention, RoPE, GQA)](../../classes/parte-2-deep-learning/143-transformers-arquitectura-bert-gpt/README.md)

**Términos asociados:** [Logit](l.md#t-logit) · [Softmax](s.md#t-softmax) · [Temperatura (`T`)](t.md#t-temperaturat) · [Token](t.md#t-token)

**Fuentes de la clase 139:**

- Géron, **cap. 16** — *Generating Shakespearean Text*.
- Karpathy (2015), *The Unreasonable Effectiveness of Recurrent Neural Networks* (blog).
- Holtzman et al. (2020), *The Curious Case of Neural Text Degeneration (nucleus sampling)*, ICLR.

<a id="t-longitud"></a>

## Longitud

Grados al este (+) u oeste (−) de Greenwich.

Es la coordenada que indica cuán al este o al oeste está un lugar respecto del meridiano de Greenwich, que vale cero. Hacia el este es positiva y hacia el oeste negativa, y entre ambos extremos recorre una vuelta completa al planeta. Se combina con la latitud para fijar una posición. Prestá atención al orden: en GeoJSON se escribe antes que la latitud, mientras que folium la espera después. Revisar el signo ayuda a detectar datos mal cargados antes de interpretar un mapa.

**Ejemplo:** Las ciudades de América del Sur tienen longitud negativa porque están al oeste de Greenwich.

**Cuidado:** Un signo perdido manda el punto al hemisferio opuesto.

**Clases:** [Clase 042 — Visualización geográfica (Plotly / folium)](../../classes/parte-0-prerrequisitos/042-visualizacion-geografica-plotly-folium/README.md)

**Términos asociados:** [Latitud](l.md#t-latitud) · [Coordenadas geográficas (lat, lng)](c.md#t-coordenadasgeograficaslatlng) · [GeoJSON](g.md#t-geojson)

**Contenidos asociados:** Sistemas de coordenadas: lat/lng; folium: mapa + markers + popups; folium choropleth con GeoJSON; plotly choropleth y scatter_geo; Tile providers (OSM, CartoDB); Cuándo geopandas

**Fuentes de la clase 042:**

- [folium docs](https://python-visualization.github.io/folium/)
- [plotly choropleth docs](https://plotly.com/python/choropleth-maps/)
- [Natural Earth GeoJSON](https://datahub.io/core/geo-countries)

<a id="t-lookbackl"></a>

## Lookback (`L`)

Cuántos pasos pasados recibe el modelo.

Es la cantidad de pasos pasados que el modelo recibe para hacer cada predicción. Debe ser suficiente para cubrir los patrones relevantes, como un ciclo semanal si existe. Una ventana demasiado corta pierde contexto; una muy larga agrega ruido, cómputo y reduce la cantidad de ejemplos de entrenamiento disponibles. Es un hiperparámetro: probá varios valores con validación temporal en vez de elegirlo por intuición.

**Ejemplo:** En datos diarios con ciclo semanal, tiene sentido que la ventana cubra al menos una semana.

**Clases:** [Clase 136 — Forecasting de series con RNN](../../classes/parte-2-deep-learning/136-forecasting-de-series-con-rnn/README.md)

**Términos asociados:** [Horizonte (`H`)](h.md#t-horizonteh) · [Forecasting](f.md#t-forecasting) · [Timestep (`t`)](t.md#t-timestept) · [Campo receptivo](c.md#t-camporeceptivo)

**Fuentes de la clase 136:**

- Géron, **cap. 15** — *Forecasting a Time Series*.
- Hyndman & Athanasopoulos (2021), *Forecasting: Principles and Practice* (libro gratuito).
- Lim et al. (2021), *Temporal Fusion Transformers*, IJF.
- Nie et al. (2023), *PatchTST*, ICLR.

<a id="t-lora"></a>

## LoRA

Aprender una corrección de bajo rango y dejar fijos los pesos base.

Ajustar todos los pesos de un modelo grande exige mucha memoria. LoRA deja fijos los pesos base y entrena dos matrices pequeñas cuyo producto es una corrección de bajo rango que se suma a ciertas capas. Se entrenan y guardan muchos menos parámetros, y podés tener varios adaptadores para un mismo modelo. QLoRA lo combina con la base cuantizada. Usalo para adaptar modelos con recursos limitados.

**Cuidado:** Que haya pocos parámetros entrenables no elimina la memoria que ocupa el modelo base.

**Clases:** [Clase 148 — LLMs aplicados: fine-tuning, prompting (+ LoRA / QLoRA, DPO, vLLM)](../../classes/parte-2-deep-learning/148-llms-aplicados-fine-tuning-prompting/README.md) · [Clase 160 — Stable Diffusion XL + ControlNet en profundidad](../../classes/parte-2-deep-learning/160-stable-diffusion-xl-controlnet/README.md)

**Términos asociados:** [Rango (`r`)](r.md#t-rangor) · [Adapter](a.md#t-adapter) · [Cuantizar](c.md#t-cuantizar) · [Fine-tuning](f.md#t-finetuning) · [VRAM](v.md#t-vram)

**Fuentes de la clase 148:**

- Hu et al. (2021), *LoRA: Low-Rank Adaptation of Large Language Models*, ICLR.
- Dettmers et al. (2023), *QLoRA: Efficient Finetuning of Quantized LLMs*, NeurIPS.
- Rafailov et al. (2023), *Direct Preference Optimization*, NeurIPS.
- Kwon et al. (2023), *Efficient Memory Management for LLM Serving with PagedAttention*, SOSP.
- [PEFT docs](https://huggingface.co/docs/peft), [TRL docs](https://huggingface.co/docs/trl), [vLLM docs](https://docs.vllm.ai/).

<a id="t-loss"></a>

## Loss

Número derivable que el entrenamiento minimiza.

El entrenamiento necesita un número que diga cuán mal está el modelo y que permita calcular hacia dónde corregir. Esa es la loss o pérdida: compara predicciones con objetivos y debe ser derivable para obtener gradientes. Por ejemplo, error cuadrático en regresión y entropía cruzada en clasificación. Es distinta de la métrica, que informa desempeño en términos interpretables y no necesita derivarse. Podés definir una propia cuando el problema penaliza ciertos errores de forma particular.

**Cuidado:** Que baje la loss de entrenamiento no implica que el modelo generalice; mirá validación.

**Clases:** [Clase 119 — Losses, métricas, capas, modelos custom](../../classes/parte-2-deep-learning/119-losses-metricas-capas-modelos-custom/README.md) · [Clase 222 — Librerías: LightFM, Implicit, Surprise](../../classes/parte-6-sistemas-de-recomendacion/222-librerias-lightfm-implicit-surprise/README.md)

**Términos asociados:** [Pérdida](p.md#t-perdida) · [Métrica](m.md#t-metrica) · [Gradiente (`g`)](g.md#t-gradienteg) · [Log-loss](l.md#t-logloss)

**Fuentes de la clase 119:**

- Géron, **cap. 12** — *Custom Loss Functions, Metrics, Layers and Models*.
- Lin et al. (2017), *Focal Loss for Dense Object Detection*, ICCV.
- [Keras — Making new layers and models](https://keras.io/guides/making_new_layers_and_models_via_subclassing/).
- [Keras — Customize what happens in `fit()`](https://keras.io/guides/customizing_what_happens_in_fit/).

<a id="t-lossscaling"></a>

## Loss scaling

Multiplicar la pérdida por un factor para que los gradientes no desaparezcan.

Consiste en multiplicar la pérdida por un factor antes de calcular los gradientes, para que los muy chicos no se vuelvan cero en float16; después se dividen por el mismo factor antes de actualizar los pesos. La versión dinámica ajusta el factor cuando detecta desbordes. Usalo al entrenar con precisión mixta en float16; los frameworks ya lo ofrecen incorporado. Así se conserva la señal.

**Cuidado:** En un loop de entrenamiento propio hay que aplicar el escalado y el desescalado correctamente.

**Clases:** [Clase 171 — Aceleración con GPU](../../classes/parte-2-deep-learning/171-aceleracion-con-gpu/README.md)

**Términos asociados:** [Underflow / overflow](u.md#t-underflowoverflow) · [GPU](g.md#t-gpu)

**Fuentes de la clase 171:**

- Géron, **cap. 19** — *Using GPUs to Speed Up Computations*.
- [TF GPU guide](https://www.tensorflow.org/guide/gpu).
- [Mixed precision guide](https://www.tensorflow.org/guide/mixed_precision).
- NVIDIA H100 / Hopper architecture whitepaper.

<a id="t-lote"></a>

## Lote

Los datos concretos que se validan en una corrida.

Es la porción concreta de datos que se valida en una ejecución: el archivo de hoy, una partición por fecha o el resultado de una consulta. La suite de reglas permanece y los lotes cambian. Definirlo bien permite saber qué entrega falló y aislarla: si es rechazada, se envía a cuarentena y la tarea termina con error, en lugar de corregirla en silencio.

**Cuidado:** Revisá también la cantidad de filas: una carga duplicada puede tener cada valor válido.

**Clases:** [Clase 206 — Testing de datos: Great Expectations, Deequ](../../classes/parte-4-mlops/206-testing-de-datos-great-expectations-deequ/README.md)

**Términos asociados:** [Suite](s.md#t-suite) · [Expectativa](e.md#t-expectativa) · [Severidad](s.md#t-severidad) · [Fecha lógica](f.md#t-fechalogica)

**Contenidos asociados:** Por qué unit tests no alcanzan en data pipelines; Expectation Suite: schema + business rules; Profiling automático; Data Docs: docs ejecutables; Checkpoints e integración con pipelines; Deequ para Spark scale

**Fuentes de la clase 206:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 4** — *Training Data*.
- [Great Expectations docs](https://docs.greatexpectations.io/docs/) — 1.x es la versión actual (rompió compat con 0.x).
- [Pandera docs](https://pandera.readthedocs.io/) — schema validation for pandas/polars.
- [PyDeequ](https://github.com/awslabs/python-deequ) — Spark-scale data testing.
- Schelter et al. *Automating large-scale data quality verification* (VLDB 2018) — paper de Deequ.

<a id="t-lotebatch"></a>

## Lote (batch)

Las filas que se procesan juntas en un paso.

Entrenar con todos los datos a la vez puede no entrar en memoria, y hacerlo de a uno da un gradiente muy ruidoso. El lote es el punto medio: un grupo de filas que pasa junto por la red, produce un gradiente promedio y permite aprovechar el paralelismo de la GPU. Su tamaño es un hiperparámetro que afecta memoria, velocidad y estabilidad. BatchNorm además usa el lote para calcular sus medias y varianzas.

**Cuidado:** Con lotes muy chicos las estadísticas de BatchNorm son poco confiables; LayerNorm o GroupNorm no dependen del lote.

**Clases:** [Clase 110 — Batch Normalization, Layer Normalization](../../classes/parte-2-deep-learning/110-batch-normalization-layer-normalization/README.md)

**Términos asociados:** [Batch](b.md#t-batch) · [Step](s.md#t-step) · [Mini-batch Gradient Descent](m.md#t-minibatchgradientdescent) · [Normalizar](n.md#t-normalizar)

**Fuentes de la clase 110:**

- Géron, **cap. 11** — *Batch Normalization*.
- Ioffe & Szegedy (2015), *Batch Normalization*, ICML.
- Ba, Kiros & Hinton (2016), *Layer Normalization*.
- Wu & He (2018), *Group Normalization*, ECCV.
- Santurkar et al. (2018), *How Does Batch Normalization Help Optimization?*, NeurIPS — explicación moderna.

<a id="t-luminancia"></a>

## Luminancia

Cuán claro se ve un color; es lo que sobrevive en blanco y negro.

Es el brillo percibido de un color. Cuando se imprime en blanco y negro, o cuando alguien distingue mal los tonos, las diferencias de claridad son las que siguen visibles. Por eso las buenas paletas secuenciales cambian la luminancia de forma progresiva. Podés probar un gráfico convirtiéndolo a grises y comprobar que las categorías sigan separadas. Conviene revisarlo antes de publicar.

**Ejemplo:** Dos colores vivos de claridad parecida pueden verse como el mismo gris.

**Cuidado:** Tonos muy distintos no garantizan contraste suficiente.

**Clases:** [Clase 039 — Matplotlib: stylesheets](../../classes/parte-0-prerrequisitos/039-matplotlib-stylesheets/README.md)

**Términos asociados:** [Colormap](c.md#t-colormap) · [Ciclo de colores](c.md#t-ciclodecolores) · [Stylesheet](s.md#t-stylesheet)

**Contenidos asociados:** `plt.style.available`; `plt.style.use(...)` global; `with plt.style.context(...)`; Archivo `.mplstyle` propio; Stylesheets comunes; rcParams override puntual

**Fuentes de la clase 039:**

- VanderPlas, **cap. 4** § 4.11.
- [matplotlib stylesheets gallery](https://matplotlib.org/3.10.8/gallery/style_sheets/style_sheets_reference.html)
