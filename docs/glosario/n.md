# Glosario — N

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-ngrama"></a>

## N-grama

Secuencia de `n` palabras seguidas.

Es una secuencia de n elementos consecutivos, por lo general palabras. Contar n-gramas recupera parte del orden que la bolsa de palabras pierde: con pares, una negación queda unida a la palabra que modifica. También son la base de métricas como BLEU. Al aumentar n crece mucho la cantidad de combinaciones posibles y los datos se vuelven dispersos, así que en clasificación suelen usarse valores pequeños.

**Ejemplo:** En la frase no me gustó, los bigramas son no me y me gustó.

**Clases:** [Clase 140 — Análisis de sentimiento](../../classes/parte-2-deep-learning/140-analisis-de-sentimiento/README.md)

**Términos asociados:** [Bag of words](b.md#t-bagofwords) · [BLEU](b.md#t-bleu) · [TF-IDF](t.md#t-tfidf) · [Vocabulario](v.md#t-vocabulario)

**Fuentes de la clase 140:**

- Géron, **cap. 16** — *Sentiment Analysis*.
- Maas et al. (2011), *Learning Word Vectors for Sentiment Analysis* — IMDB dataset.
- Pennington et al. (2014), *GloVe*, EMNLP.

<a id="t-nestimators"></a>

## `n_estimators`

Número de predictores del ensemble. Más estimators = menos varianza, más cómputo. Típico: 100–500. La curva de mejora se aplana rápido.

Es la cantidad de modelos que componen un ensamble. En bagging y bosques, agregar más reduce la variación del promedio hasta que la mejora se aplana; a partir de ahí solo pagás más tiempo y memoria. En boosting actúa distinto: cada modelo corrige a los anteriores, así que demasiados pueden sobreajustar. Elegilo mirando la curva de validación u OOB, y en boosting combinalo con learning_rate y early stopping.

**Cuidado:** No asumas que más siempre es mejor: depende del tipo de ensamble.

**Clases:** [Clase 084 — Bagging y pasting](../../classes/parte-1-machine-learning-clasico/084-bagging-y-pasting/README.md)

**Términos asociados:** [Early stopping](e.md#t-earlystopping) · [`learning_rate`](l.md#t-learningrate) · [Random Forest](r.md#t-randomforest) · [Out-of-bag (OOB) score](o.md#t-outofbagoobscore)

**Contenidos asociados:** Bagging (bootstrap aggregating); Pasting; `BaggingClassifier` API; OOB evaluation; Random patches; Random subspaces; Paralelización con `n_jobs=-1`

**Fuentes de la clase 084:**

- Géron, *Hands-On ML*, **cap. 7** § "Bagging and Pasting", "Out-of-Bag Evaluation", "Random Patches and Random Subspaces".
- [sklearn `BaggingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.BaggingClassifier.html)
- [sklearn user guide — Bagging](https://scikit-learn.org/1.8/modules/ensemble.html#bagging)
- Breiman, L. (1996). *Bagging predictors*. Machine Learning, 24(2).

<a id="t-ninit"></a>

## `n_init`

Cuántas veces se reinicia el algoritmo para quedarse con el mejor intento.

Indica cuántas veces K-Means se ejecuta con distintas posiciones iniciales para quedarse con la de menor inercia. Hace falta porque el algoritmo puede estancarse en una solución mediocre según dónde empiece. Más inicializaciones mejoran la estabilidad a cambio de tiempo. Subilo si observás resultados distintos entre semillas, y fijá random_state para reproducirlos. La inicialización k-means++ también ayuda a partir de mejores posiciones.

**Cuidado:** El valor por defecto cambió entre versiones de scikit-learn; conviene declararlo explícitamente.

**Clases:** [Clase 095 — Clustering K-Means: selección de K, MiniBatch](../../classes/parte-1-machine-learning-clasico/095-clustering-k-means-seleccion-de-k-mini-batch/README.md)

**Términos asociados:** [Inercia](i.md#t-inercia) · [Centroide](c.md#t-centroide) · [Seed (semilla)](s.md#t-seedsemilla) · [Cluster](c.md#t-cluster)

**Fuentes de la clase 095:**

- Géron, A. *Hands-On Machine Learning* (3ra ed.), cap. 9 — sección "K-Means".
- scikit-learn user guide: [Clustering — K-Means](https://scikit-learn.org/1.8/modules/clustering.html#k-means).
- Arthur, D. & Vassilvitskii, S. (2007). *k-means++: The Advantages of Careful Seeding*.
- Sculley, D. (2010). *Web-Scale K-Means Clustering* (paper original de MiniBatchKMeans).

<a id="t-naiveestacional"></a>

## Naive estacional

Predecir el valor del mismo momento del ciclo anterior (p. ej., el mismo día de la semana pasada).

Es el baseline mínimo para series con patrones repetidos: el pronóstico de cada momento es el valor observado en el mismo punto del ciclo anterior, como el mismo día de la semana pasada. No requiere entrenamiento y a menudo es difícil de superar. Calculalo con las mismas ventanas que tu modelo. También sirve de escala para MASE. Si tu modelo no lo mejora, usá este.

**Ejemplo:** Para el próximo lunes, repetir el valor del lunes anterior.

**Cuidado:** Un MASE menor que uno no asegura ganarle en el período evaluado, porque su escala sale del entrenamiento.

**Clases:** [Clase 230 — Capstone 2: NLP o series de tiempo end-to-end](../../classes/parte-8-capstones/230-capstone-2-nlp-o-series-de-tiempo-end-to-end/README.md)

**Términos asociados:** [Backtesting](b.md#t-backtesting) · [Baseline](b.md#t-baseline) · [MAE](m.md#t-mae) · [Horizonte](h.md#t-horizonte)

**Contenidos asociados:** Definición + dataset + Model Card v0; EDA específico del dominio; Split honesto + baselines; Modelo moderno + MLflow tracking; Backtesting + intervalos; Empaquetado + endpoint + drift

**Fuentes de la clase 230:**

- Hyndman, R., Athanasopoulos, G. *Forecasting: Principles and Practice* (3ª ed., 2021) — https://otexts.com/fpp3/
- Hugging Face NLP course — https://huggingface.co/learn/nlp-course
- Hvitfeldt, E., Silge, J. *Supervised ML for Text Analysis* (2021) — https://smltar.com/ (R, conceptos aplican)
- Statsforecast docs — https://nixtlaverse.nixtla.io/statsforecast/index.html
- Darts (forecasting deep + clásico) — https://unit8co.github.io/darts/
- Mitchell, M. et al. *Model Cards for Model Reporting* (FAT* 2019).

<a id="t-namedaggregation"></a>

## Named aggregation

Sintaxis pandas 0.25+: `g.agg(total=('monto', 'sum'), n=('id', 'count'))`. Más legible que el dict tradicional, permite renombrar en el mismo paso.

Permite declarar en una sola llamada el nombre de cada columna de salida, de qué columna sale y qué función se usa. Evita encabezados jerárquicos y renombres posteriores, así que el resumen queda listo para unir o exportar. Cada argumento recibe un par con columna y función. Usalo cuando calculás varias métricas y querés que el código documente qué significa cada una.

**Ejemplo:** Definir total como suma de monto y pedidos como conteo de identificadores, por cliente.

**Cuidado:** El nombre de salida va como nombre de argumento, no dentro de la tupla.

**Clases:** [Clase 028 — Pandas: groupby (split-apply-combine)](../../classes/parte-0-prerrequisitos/028-pandas-groupby-split-apply-combine/README.md)

**Términos asociados:** [`agg` (= aggregate)](a.md#t-aggaggregate) · [Aplanar (flatten)](a.md#t-aplanarflatten) · [Grupo](g.md#t-grupo)

**Contenidos asociados:** Split-apply-combine: el patrón; `agg` (= aggregate); `transform`; `filter`; `apply`: el más flexible, el más lento; Múltiples columnas de agrupación

**Fuentes de la clase 028:**

- VanderPlas, **cap. 3** § 3.9.
- [pandas groupby user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/groupby.html)
- Wickham, ["The split-apply-combine strategy for data analysis"](https://www.jstatsoft.org/article/view/v040i01) (J Stat Software, 2011).

<a id="t-namedtuplevsdataclassvstypeddict"></a>

## NamedTuple vs dataclass vs TypedDict

**NamedTuple**: tupla con nombres, inmutable, hashable si sus valores lo son; admite métodos. **dataclass**: clase con boilerplate auto, mutable por default (mejor con métodos). **TypedDict**: dict con esquema (estructural, no nominal).

Las tres dan nombre a campos, pero producen cosas distintas. NamedTuple crea una tupla: se puede desempaquetar y sus campos no se reasignan. Una dataclass crea una clase común, cómoda cuando necesitás cambiar valores o agregar comportamiento. TypedDict no crea un tipo nuevo en ejecución: es un diccionario normal con un esquema para el verificador. Elegí según cómo llegan los datos y si deben modificarse.

**Ejemplo:** Para una respuesta JSON que seguís tratando como diccionario, usás `TypedDict`.

**Cuidado:** Esperar que `TypedDict` rechace claves o tipos incorrectos al ejecutar.

**Clases:** [Clase 010 — OOP básico, dataclasses, herencia](../../classes/parte-0-prerrequisitos/010-oop-basico-dataclasses-herencia/README.md)

**Términos asociados:** [`@dataclass`](simbolos.md#t-dataclass) · [`TypedDict`](t.md#t-typeddict) · [Inmutable](i.md#t-inmutable)

**Contenidos asociados:** Clase mínima: `__init__` + atributos + métodos; `@dataclass(frozen=True)`; Herencia + `super()`; Composición > herencia; Métodos dunder; `dataclass` vs `NamedTuple` vs `TypedDict`

**Fuentes de la clase 010:**

- Ramalho, *Fluent Python* 2e — caps. 5, 11, 14.
- [`dataclasses` docs](https://docs.python.org/3.12/library/dataclasses.html)
- [Python Tutorial — Classes](https://docs.python.org/3.12/tutorial/classes.html)

<a id="t-nan"></a>

## `NaN`

Marca de «no hay dato».

Es la forma en que pandas y NumPy anotan que un valor numérico no está disponible. Se propaga en la aritmética elemento a elemento, mientras que muchas agregaciones de pandas lo omiten por defecto. Para detectarlo usá isna, para quitarlo dropna y para rellenarlo fillna. Antes de decidir, conviene entender por qué falta el dato, porque eliminar o completar sin criterio puede sesgar el análisis.

**Ejemplo:** El promedio de una columna en pandas ignora los NaN, así que se calcula sobre menos filas de las que ves.

**Cuidado:** NaN no es cero ni cadena vacía, y compararlo con igualdad siempre da falso.

**Clases:** [Clase 024 — Pandas: operaciones y alineación](../../classes/parte-0-prerrequisitos/024-pandas-operaciones-y-alineacion/README.md)

**Términos asociados:** [`NaN` (Not a Number)](n.md#t-nannotanumber) · [Dato faltante](d.md#t-datofaltante) · [`pd.NA`](p.md#t-pdna) · [Imputar](i.md#t-imputar)

**Contenidos asociados:** Alineación automática por index; `fill_value` para operaciones; `apply` axis=0 vs axis=1; `map` para Series con dict; `df.map` (era `applymap`) — elementwise; Vectorización > apply

**Fuentes de la clase 024:**

- VanderPlas, **cap. 3** § 3.4.
- [pandas — apply, map](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/basics.html#function-application)

<a id="t-nannotanumber"></a>

## `NaN` (Not a Number)

Float especial IEEE 754 que representa missing en columnas numéricas. Característica: NO es igual a sí mismo (`np.nan == np.nan` → False). Usa `pd.isna()` para detectarlo.

Es un valor especial del estándar de punto flotante que pandas reutiliza para indicar ausencia en columnas numéricas. Por ser un float, introducirlo en una columna entera clásica la convierte a decimal. Su particularidad es que no es igual a nada, ni siquiera a sí mismo, de modo que los filtros por igualdad no lo encuentran. La detección correcta se hace con pd.isna o con el método isna.

**Ejemplo:** Filtrar con igualdad contra np.nan devuelve vacío aunque la columna tenga huecos.

**Cuidado:** En cálculos de NumPy un solo NaN contamina la suma o la media, salvo que uses las variantes que lo ignoran.

**Clases:** [Clase 025 — Pandas: datos faltantes](../../classes/parte-0-prerrequisitos/025-pandas-datos-faltantes/README.md)

**Términos asociados:** [`NaN`](n.md#t-nan) · [Variantes `nan*`](v.md#t-variantesnan) · [`None` vs `NaN`](n.md#t-nonevsnan) · [`pd.NA`](p.md#t-pdna)

**Contenidos asociados:** Tipos de missing en pandas: NaN, None, NaT, pd.NA; Detección: `isna`, `notna`, `isna().sum()`; `dropna`: how='any'/'all', thresh, subset; `fillna`: escalar, dict, ffill, bfill, interpolate; Dtypes nullable: Int64, Float64, boolean; `was_missing` como feature

**Fuentes de la clase 025:**

- VanderPlas, **cap. 3** § 3.5.
- [pandas — Missing data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/missing_data.html)
- [pandas nullable Integer dtypes](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/integer_na.html)

<a id="t-nannatpdna"></a>

## `NaN` / `NaT` / `pd.NA`

Marcas de faltante para números, fechas y tipos *nullable*.

Son las tres marcas que vas a encontrar según el tipo de columna: NaN en decimales, NaT en fechas y tiempos, y pd.NA en los tipos nullable. Aunque se vean distintas, isna, dropna y fillna las tratan como faltantes. Conviene reconocerlas para entender qué dtype tiene la columna y cómo se va a comportar en comparaciones y operaciones. Contalas por columna antes de decidir cómo tratarlas.

**Ejemplo:** Al convertir fechas con errores en modo coerce, las cadenas inválidas aparecen como NaT.

**Cuidado:** No las busques comparando con igualdad; usá siempre isna.

**Clases:** [Clase 025 — Pandas: datos faltantes](../../classes/parte-0-prerrequisitos/025-pandas-datos-faltantes/README.md)

**Términos asociados:** [`NaN`](n.md#t-nan) · [`pd.NA`](p.md#t-pdna) · [`pd.to_datetime`](p.md#t-pdtodatetime) · [Dato faltante](d.md#t-datofaltante)

**Contenidos asociados:** Tipos de missing en pandas: NaN, None, NaT, pd.NA; Detección: `isna`, `notna`, `isna().sum()`; `dropna`: how='any'/'all', thresh, subset; `fillna`: escalar, dict, ffill, bfill, interpolate; Dtypes nullable: Int64, Float64, boolean; `was_missing` como feature

**Fuentes de la clase 025:**

- VanderPlas, **cap. 3** § 3.5.
- [pandas — Missing data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/missing_data.html)
- [pandas nullable Integer dtypes](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/integer_na.html)

<a id="t-ndarray"></a>

## `ndarray`

Estructura de datos central de NumPy. Buffer de memoria con dtype fijo + metadata (shape, strides). Un array recién creado es contiguo; una vista (p. ej. `a[::2]`) puede no serlo. 50–100× más rápido que list por evitar el overhead de PyObject por elemento y permitir vectorización SIMD.

Resuelve la lentitud y el consumo de las listas para cálculo numérico. Guarda elementos de un mismo tipo en un búfer de memoria, junto con la forma y los pasos para recorrerlo, de modo que las operaciones se hacen en código compilado sobre todo el conjunto. Usalo para vectores, matrices, imágenes o series numéricas. Las vistas, como una transpuesta, pueden no estar contiguas aunque compartan el mismo búfer.

**Ejemplo:** `a = np.array([1, 2, 3])` seguido de `a * 2` multiplica cada elemento.

**Cuidado:** Esperar que `a * 2` repita el contenido como en una lista.

**Clases:** [Clase 014 — NumPy: tipos, creación, atributos](../../classes/parte-0-prerrequisitos/014-numpy-tipos-creacion-atributos/README.md)

**Términos asociados:** [Array (`ndarray`)](a.md#t-arrayndarray) · [`dtype`](d.md#t-dtype) · [`shape`](s.md#t-shape) · [`strides`](s.md#t-strides) · [Vectorización](v.md#t-vectorizacion)

**Contenidos asociados:** `ndarray`: memoria contigua + dtype fijo; Creación: `array`, `zeros`, `arange`, `linspace`; `dtype`: int8/16/32/64, float32/64, bool; Atributos: shape, dtype, ndim, size, nbytes; `astype` y promoción de tipos; `random` moderno: `default_rng(seed)`

**Fuentes de la clase 014:**

- VanderPlas, **cap. 2**, §§ 2.1–2.2 *Understanding Data Types* + *The Basics of NumPy Arrays*.
- [NumPy user guide — Array creation](https://numpy.org/doc/2.4/user/basics.creation.html)
- [NumPy dtypes](https://numpy.org/doc/2.4/reference/arrays.dtypes.html)
- [`Generator` random API](https://numpy.org/doc/2.4/reference/random/generator.html)

<a id="t-ndcg"></a>

## NDCG

Ganancia descontada por posición, comparada con la ideal.

Mide la calidad de un orden premiando que lo más relevante aparezca arriba. Cada acierto suma una ganancia descontada por el logaritmo de su posición, y el total se divide por el que lograría el orden ideal, de modo que queda entre cero y uno. Admite grados de relevancia, no solo sí o no. Usalo para comparar rankings con el mismo corte y los mismos datos.

**Ejemplo:** Un único relevante en la posición 3 da 0,5.

**Cuidado:** Un valor mayor que uno indica que el ideal está mal calculado.

**Clases:** [Clase 220 — Métricas: MAP@k, NDCG, recall@k](../../classes/parte-6-sistemas-de-recomendacion/220-metricas-map-k-ndcg-recall-k/README.md)

**Términos asociados:** [AP / MAP](a.md#t-apmap) · [`@k`](simbolos.md#t-k) · [Relevante](r.md#t-relevante) · [Top-N](t.md#t-topn)

**Contenidos asociados:** Por qué NO usar RMSE de rating; Precision@k vs recall@k; MAP@k: precision promediada por posición; NDCG@k con descuento `log2(i+1)`; Leave-one-out vs temporal split; Coverage + diversity (beyond accuracy)

**Fuentes de la clase 220:**

- Aggarwal *Recommender Systems: The Textbook* (Springer, 2016), **cap. 7** — *Evaluating Recommender Systems*.
- Järvelin, K. & Kekäläinen, J. *Cumulated Gain-Based Evaluation of IR Techniques* (ACM TOIS 2002) — paper original de NDCG.
- [`recmetrics`](https://github.com/statisticianinstilettos/recmetrics) — libreria con todas implementadas.
- *Beyond accuracy: evaluating recommender systems by coverage and serendipity* (Ge et al., RecSys 2010).

<a id="t-neurona"></a>

## Neurona

Suma ponderada de las entradas, más un sesgo, pasada por una función.

Una neurona artificial es la unidad básica de cálculo de una red. Multiplica cada entrada por un peso, suma los resultados con un sesgo y pasa ese número por una función de activación. Una sola neurona permite poca complejidad, pero organizadas en capas pueden representar relaciones muy variadas. Entenderla ayuda a interpretar qué aprende la red: ajusta pesos y sesgos para reducir la pérdida.

**Ejemplo:** Con entradas 2 y 3, pesos 1 y 1 y sesgo menos 1, la suma antes de activar es 4.

**Cuidado:** La analogía con el cerebro es limitada: es una operación matemática simple.

**Clases:** [Clase 100 — Perceptrón, MLP y backpropagation](../../classes/parte-2-deep-learning/100-perceptron-mlp-y-backpropagation/README.md)

**Términos asociados:** [Peso (`w`) y sesgo (`b`)](p.md#t-pesowysesgob) · [Activación](a.md#t-activacion) · [Capa oculta](c.md#t-capaoculta) · [Capa densa](c.md#t-capadensa)

**Contenidos asociados:** Perceptrón clásico (Rosenblatt 1957); El problema XOR; MLP: input → hidden → output; Activación no lineal; Backpropagation (Rumelhart, Hinton & Williams 1986); Autograd / autodiff

**Fuentes de la clase 100:**

- Géron, **cap. 10** — *Introduction to Artificial Neural Networks with Keras*.
- Rumelhart, Hinton & Williams (1986), *Learning representations by back-propagating errors*, Nature — paper original de backprop.
- Goodfellow, Bengio & Courville (2016), *Deep Learning*, cap. 6 (online: <https://www.deeplearningbook.org/>).
- 3Blue1Brown — serie "But what is a neural network?" (4 videos, intuición visual de backprop).
- [Keras docs — Sequential model](https://keras.io/guides/sequential_model/).

<a id="t-neuronamuerta"></a>

## Neurona muerta

Una ReLU que devuelve cero para todos los datos.

Ocurre cuando la preactivación de una ReLU es negativa para todos los datos: la salida es cero y la pendiente también, así que no llega gradiente que pueda corregir sus pesos. Suele aparecer tras un paso demasiado grande o una inicialización inadecuada, y desperdicia capacidad de la red. Podés detectarla midiendo qué activaciones quedan siempre en cero. Para mitigarla, probá bajar la tasa de aprendizaje o usar variantes con pendiente en la zona negativa, como Leaky ReLU, ELU o GELU.

**Cuidado:** Que una neurona devuelva cero para algunos datos es normal; el problema es que lo haga para todos.

**Clases:** [Clase 109 — Activaciones: ReLU, ELU, GELU, Swish, Mish](../../classes/parte-2-deep-learning/109-activaciones-relu-elu-gelu-swish-mish/README.md)

**Términos asociados:** [Saturar](s.md#t-saturar) · [Activación](a.md#t-activacion) · [Derivada o pendiente](d.md#t-derivadaopendiente) · [Learning rate `η` (eta)](l.md#t-learningrateeta)

**Fuentes de la clase 109:**

- Géron, **cap. 11** — *Better Activation Functions*.
- Krizhevsky et al. (2012), *AlexNet* — ReLU al mainstream.
- Clevert et al. (2015), *ELU*, ICLR.
- Hendrycks & Gimpel (2016), *Gaussian Error Linear Units (GELUs)*.
- Ramachandran et al. (2017), *Searching for Activation Functions*, ICLR — Swish.
- Misra (2019), *Mish: A Self Regularized Non-Monotonic Activation Function*.

<a id="t-nivel"></a>

## Nivel

La gravedad del mensaje.

Etiqueta cuán importante es cada mensaje para poder filtrar. En desarrollo conviene ver mucho detalle; en producción, lo relevante. El mismo código sirve para ambos cambiando el umbral de la configuración. Elegí el nivel pensando en quién lo va a leer y si tiene que actuar. Si un mensaje no aparece, revisá el umbral tanto del logger como del handler.

**Ejemplo:** Un reintento de conexión se registra como advertencia y el abandono definitivo como error.

**Cuidado:** Suponer que INFO se muestra por defecto; sin configurar, normalmente solo se ven WARNING y superiores.

**Clases:** [Clase 012 — Logging](../../classes/parte-0-prerrequisitos/012-logging/README.md) · [Clase 026 — Pandas: MultiIndex](../../classes/parte-0-prerrequisitos/026-pandas-multiindex/README.md)

**Términos asociados:** [Nivel (DEBUG/INFO/WARNING/ERROR/CRITICAL)](n.md#t-niveldebuginfowarningerrorcritical) · [Log](l.md#t-log) · [Handler](h.md#t-handler)

**Contenidos asociados:** `print` vs `logging`; Niveles: DEBUG/INFO/WARNING/ERROR/CRITICAL; Logger jerárquico por módulo; Handlers: consola, archivo, rotating; Formatters; `logging.basicConfig` y sus límites

**Fuentes de la clase 012:**

- [Logging HOWTO](https://docs.python.org/3.12/howto/logging.html)
- [Logging Cookbook](https://docs.python.org/3.12/howto/logging-cookbook.html)
- [`logging.config` — dictConfig](https://docs.python.org/3.12/library/logging.config.html)

<a id="t-niveldebuginfowarningerrorcritical"></a>

## Nivel (DEBUG/INFO/WARNING/ERROR/CRITICAL)

Severidad ascendente. Filtran qué se emite. **DEBUG**: detalle interno; **INFO**: progreso normal; **WARNING**: algo raro pero no fatal; **ERROR**: operación falló; **CRITICAL**: sistema no puede continuar.

Permite escribir muchos mensajes y elegir después cuántos ver. Cada registro tiene una severidad y el logger y el handler descartan lo que está por debajo de su umbral. Así activás detalle para investigar sin borrar líneas de código. Usá DEBUG para diagnóstico, INFO para hitos, WARNING para algo inesperado que no detiene, ERROR cuando una operación falla y CRITICAL cuando peligra el sistema completo.

**Ejemplo:** Con el umbral en WARNING, los mensajes INFO no aparecen.

**Cuidado:** Marcar todo como ERROR: se pierde la capacidad de distinguir lo urgente.

**Clases:** [Clase 012 — Logging](../../classes/parte-0-prerrequisitos/012-logging/README.md)

**Términos asociados:** [Nivel](n.md#t-nivel) · [Logger](l.md#t-logger) · [Handler](h.md#t-handler) · [Log](l.md#t-log)

**Contenidos asociados:** `print` vs `logging`; Niveles: DEBUG/INFO/WARNING/ERROR/CRITICAL; Logger jerárquico por módulo; Handlers: consola, archivo, rotating; Formatters; `logging.basicConfig` y sus límites

**Fuentes de la clase 012:**

- [Logging HOWTO](https://docs.python.org/3.12/howto/logging.html)
- [Logging Cookbook](https://docs.python.org/3.12/howto/logging-cookbook.html)
- [`logging.config` — dictConfig](https://docs.python.org/3.12/library/logging.config.html)

<a id="t-nivellevel"></a>

## Nivel (level)

Cada "capa" del MultiIndex. Se referencia por nombre (`level='año'`) o posición (`level=0`). Útil en operaciones como `unstack(level=...)`.

Cada nivel es una de las dimensiones que componen un índice jerárquico. Nombrarlos permite referirse a ellos sin recordar el orden: para agrupar, seleccionar, intercambiar o mover entre filas y columnas. El nivel 0 es el más externo. Poner nombres claros al construir el índice hace que las operaciones posteriores se lean como una descripción del dato. Podés consultar los nombres disponibles con index.names.

**Ejemplo:** En un índice de país y mes, agrupar por el nivel mes suma los países para cada mes.

**Cuidado:** Después de reorganizar, la numeración de niveles cambia; referirte por nombre es más seguro.

**Clases:** [Clase 026 — Pandas: MultiIndex](../../classes/parte-0-prerrequisitos/026-pandas-multiindex/README.md)

**Términos asociados:** [`MultiIndex`](m.md#t-multiindex) · [`stack` / `unstack`](s.md#t-stackunstack) · [`xs` (cross-section)](x.md#t-xscrosssection) · [Tupla](t.md#t-tupla)

**Contenidos asociados:** MultiIndex: motivación; Construcción: tuples, arrays, from_product; Indexación: tuple selector; `stack` / `unstack` — pivot rápido; groupby + multiindex resultado; Cuándo aplanar

**Fuentes de la clase 026:**

- VanderPlas, **cap. 3** § 3.6.
- [pandas MultiIndex user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/advanced.html)

<a id="t-nms"></a>

## NMS

Descartar cajas repetidas del mismo objeto.

Un detector suele proponer varias cajas muy parecidas para el mismo objeto. Non-Maximum Suppression ordena por puntaje, conserva la mejor y elimina las que se superponen con ella por encima de un umbral de IoU; luego repite con las restantes. Se aplica como posprocesamiento. Un umbral bajo elimina más cajas y puede borrar objetos reales muy juntos; uno alto deja duplicados.

**Cuidado:** Algunas arquitecturas, como DETR, están diseñadas para no necesitarlo.

**Clases:** [Clase 132 — Localización, detección, segmentación (+ DETR, Segment Anything, YOLOv11)](../../classes/parte-2-deep-learning/132-localizacion-deteccion-yolo-faster-r-cnn-segmentacion-semantica/README.md)

**Términos asociados:** [IoU](i.md#t-iou) · [Bounding box](b.md#t-boundingbox) · [AP y mAP](a.md#t-apymap)

**Fuentes de la clase 132:**

- Géron, **cap. 14** — *Object Detection* y *Semantic Segmentation*.
- Carion et al. (2020), *End-to-End Object Detection with Transformers (DETR)*, ECCV.
- Kirillov et al. (2023), *Segment Anything*, ICCV.
- Ravi et al. (2024), *SAM 2: Segment Anything in Images and Videos*, Meta.
- [Ultralytics YOLOv11 docs](https://docs.ultralytics.com/).
- [Segment Anything project](https://segment-anything.com/).

<a id="t-nnmodule"></a>

## `nn.Module`

Clase que agrupa capas y parámetros.

Es la clase base de PyTorch para organizar modelos. Definís en el constructor las capas y en forward cómo se conectan; el módulo registra automáticamente los parámetros y los submódulos, lo que permite pasarlos al optimizador, moverlos a la GPU, cambiar de modo y guardar su estado. Se pueden anidar módulos para armar bloques reutilizables. Usalo para cualquier red o capa propia.

**Cuidado:** Capas guardadas en una lista común de Python no quedan registradas: usá nn.ModuleList.

**Clases:** [Clase 122 — PyTorch fundamentos: tensores, autograd, nn.Module](../../classes/parte-2-deep-learning/122-pytorch-fundamentos-tensores-autograd/README.md)

**Términos asociados:** [Autograd](a.md#t-autograd) · [Capa](c.md#t-capa) · [Modo entrenamiento](m.md#t-modoentrenamiento) · [Checkpoint](c.md#t-checkpoint)

**Fuentes de la clase 122:**

- [PyTorch tutorials](https://pytorch.org/tutorials/).
- Howard & Gugger, *Deep Learning for Coders with fastai & PyTorch*.
- Paszke et al. (2019), *PyTorch: An Imperative Style, High-Performance Deep Learning Library*, NeurIPS.

<a id="t-nocentrada"></a>

## No centrada

Escribir el parámetro como media más escala por un ruido estándar.

Es una forma de escribir un modelo jerárquico que facilita el muestreo. En lugar de muestrear directamente el parámetro de grupo, se muestrea un ruido normal estándar y el parámetro se calcula como media más escala por ese ruido. El modelo es el mismo, pero cambian las coordenadas que recorre el muestreador, y a priori el ruido no depende de la escala, lo que deshace el embudo. Usala cuando aparecen divergencias y los grupos tienen pocos datos.

**Ejemplo:** Con media 10, escala 2 y ruido 1,5, el parámetro vale 13.

**Cuidado:** Con grupos muy informativos la versión centrada puede muestrear mejor.

**Clases:** [Clase 193 — Stack bayesiano moderno: PyMC v5, NumPyro, ArviZ](../../classes/parte-3-estadistica-inferencial/193-pymc-v5-numpyro-arviz-stack-bayesiano/README.md)

**Términos asociados:** [Embudo](e.md#t-embudo) · [Modelo jerárquico](m.md#t-modelojerarquico) · [Divergencia](d.md#t-divergencia) · [Reparametrización](r.md#t-reparametrizacion)

**Fuentes de la clase 193:**

- Salvatier, Wiecki & Fonnesbeck (2016), *PyMC3* — original paper.
- Phan, Pradhan & Jankowiak (2019), *NumPyro*.
- Vehtari et al. (2017), *Practical Bayesian model evaluation using leave-one-out cross-validation and WAIC*.
- McElreath (2020), *Statistical Rethinking* — best book intro bayesiano.

<a id="t-nofreelunchtheoremwolpert1996"></a>

## No free lunch theorem (Wolpert, 1996)

Promediado sobre **todos los problemas posibles**, ningún algoritmo de ML es mejor que otro. En la práctica: no hay un "mejor modelo" universal; siempre hay que comparar (linear, RF, GBM, etc.) sobre tu dataset específico.

Recuerda que ningún algoritmo es el mejor en todos los problemas posibles: la ventaja de uno viene de que sus supuestos encajan con la estructura de los datos. Su consecuencia práctica es no elegir por moda, sino comparar varias familias con un protocolo común sobre tu caso. No significa que todos rindan igual en tus datos ni que probar al azar sea una buena estrategia. El conocimiento del dominio ayuda a elegir candidatos.

**Ejemplo:** Comparar un modelo lineal y un bosque aleatorio con los mismos folds.

**Cuidado:** El enunciado promedia sobre todos los problemas posibles, no sobre los que suelen aparecer en la práctica.

**Clases:** [Clase 052 — Testing, validación, hyperparameter tuning, no free lunch theorem](../../classes/parte-1-machine-learning-clasico/052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem/README.md)

**Términos asociados:** [Baseline model](b.md#t-baselinemodel) · [Cross-validation (CV)](c.md#t-crossvalidationcv) · [Folds pareados](f.md#t-foldspareados)

**Contenidos asociados:** Train / validation / test split; `KFold` y `StratifiedKFold`; `cross_val_score` y `cross_validate`; `GridSearchCV` vs `RandomizedSearchCV`; Pipeline + CV (evitar leakage del scaler); No free lunch theorem

**Fuentes de la clase 052:**

- Géron, *Hands-On ML*, **cap. 2** — End-to-End ML Project (sección "Better Evaluation Using Cross-Validation").
- [sklearn — Cross-validation user guide](https://scikit-learn.org/1.8/modules/cross_validation.html)
- [sklearn — `TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
- [sklearn — `GridSearchCV` / `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/grid_search.html)
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
- Wolpert (1996), *The Lack of A Priori Distinctions Between Learning Algorithms*.

<a id="t-nodo"></a>

## Nodo

Punto del árbol donde se evalúa una condición `feature ≤ threshold`. Si se cumple, va al hijo izquierdo; si no, al derecho.

Un nodo es cada punto de decisión de un árbol y resuelve la tarea de dividir las filas en grupos más homogéneos. Evalúa una sola condición del tipo columna menor o igual que un umbral: las filas que la cumplen bajan a la izquierda y las demás a la derecha. El primer nodo es la raíz y los que ya no preguntan son hojas. Conviene mirar los nodos al visualizar un árbol, porque ahí ves qué columnas usa, con qué umbrales y cuántas muestras sostienen cada decisión.

**Ejemplo:** Un nodo podría preguntar si la edad es menor o igual a cierto umbral y mandar cada fila a una de dos ramas.

**Cuidado:** Los nodos profundos suelen tener muy pocas muestras y sus reglas son poco confiables.

**Clases:** [Clase 080 — Árboles de decisión: entrenamiento, visualización, CART](../../classes/parte-1-machine-learning-clasico/080-arboles-de-decision-entrenamiento-visualizacion-cart/README.md)

**Términos asociados:** [Hoja](h.md#t-hoja) · [CART](c.md#t-cart) · [Impureza](i.md#t-impureza) · [Profundidad (`max_depth`)](p.md#t-profundidadmaxdepth)

**Contenidos asociados:** `DecisionTreeClassifier` API; Algoritmo CART; Criterio Gini vs Entropy; Visualización: `plot_tree` y Graphviz; Interpretación de nodos; Decision boundary axis-aligned

**Fuentes de la clase 080:**

- Géron, **cap. 6** — *Decision Trees*, secciones *Training and Visualizing* y *Making Predictions*.
- [sklearn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [`DecisionTreeClassifier` API](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeClassifier.html)
- [Graphviz](https://graphviz.org/) — para `export_graphviz` + `dot`.

<a id="t-noisepointoutlier"></a>

## Noise point (outlier)

Punto que no es core ni border. DBSCAN lo etiqueta como `-1`. Sale gratis del modelo, sin entrenar un detector aparte.

Es un punto que no tiene suficientes vecinos para ser central ni está al alcance de uno que lo sea. DBSCAN lo deja fuera de todos los grupos y le asigna la etiqueta menos uno. Eso permite detectar casos aislados como subproducto del agrupamiento y evita forzarlos dentro de un cluster. Revisá esos puntos: pueden ser errores, casos raros legítimos o una señal de que los parámetros son demasiado estrictos.

**Cuidado:** No trates menos uno como si fuera un cluster más al calcular métricas o perfiles.

**Clases:** [Clase 096 — DBSCAN](../../classes/parte-1-machine-learning-clasico/096-dbscan/README.md)

**Términos asociados:** [Core point](c.md#t-corepoint) · [Border point](b.md#t-borderpoint) · [Anomaly / outlier detection](a.md#t-anomalyoutlierdetection) · [DBSCAN](d.md#t-dbscan)

**Contenidos asociados:** Intuición de densidad vs centroides; Hiperparámetros `eps` y `min_samples`; Core / border / noise points; k-distance plot para elegir `eps`; Etiqueta `-1` y detección de outliers; Limitaciones: densidad uniforme, curse of dimensionality; HDBSCAN como evolución

**Fuentes de la clase 096:**

- Géron, **cap. 9** § "DBSCAN".
- [scikit-learn DBSCAN user guide](https://scikit-learn.org/1.8/modules/clustering.html#dbscan)
- [HDBSCAN docs](https://hdbscan.readthedocs.io/) (scikit-learn ya incluye `sklearn.cluster.HDBSCAN`)
- Ester et al. (1996), *A Density-Based Algorithm for Discovering Clusters in Large Spatial Databases with Noise* — paper original.

<a id="t-noniid"></a>

## Non-IID

Cada cliente ve datos con una distribución distinta.

Significa que los datos no son independientes ni idénticamente distribuidos entre participantes: cada cliente ve su propia mezcla de clases, estilos o condiciones. Es lo habitual en aprendizaje federado y hace que los modelos locales tiren en direcciones distintas, volviendo inestable el promedio. Evaluá la curva completa y por cliente, y compará contra entrenamiento central simulado y local. No lo supongas parejo.

**Ejemplo:** Un caso extremo es que cada cliente tenga una sola clase.

**Cuidado:** El efecto depende del problema: no se puede asumir cuánto degrada.

**Clases:** [Clase 226 — Federated learning: intro](../../classes/parte-7-etica-fairness-privacidad/226-federated-learning-intro/README.md)

**Términos asociados:** [FedAvg](f.md#t-fedavg) · [Cliente](c.md#t-cliente) · [Ronda](r.md#t-ronda)

**Contenidos asociados:** Setup FL: server + clientes + rondas; FedAvg: muestreo, local epochs, agregación ponderada; Cross-device vs cross-silo; Heterogeneidad: non-IID + system + partial; Ataques: model poisoning, gradient leakage (DLG); Defensas: secure aggregation, DP, Krum/Median

**Fuentes de la clase 226:**

- McMahan, B., Moore, E., Ramage, D., Hampson, S., Arcas, B. *Communication-Efficient Learning of Deep Networks from Decentralized Data* (AISTATS 2017) — el paper original de FedAvg: <https://arxiv.org/abs/1602.05629>.
- Kairouz, P. et al. *Advances and Open Problems in Federated Learning* (FnTML 2021) — survey canónico, 50+ autores: <https://arxiv.org/abs/1912.04977>.
- Zhu, L., Liu, Z., Han, S. *Deep Leakage from Gradients* (NeurIPS 2019) — el ataque de reconstrucción desde gradientes: <https://arxiv.org/abs/1906.08935>.
- Bonawitz, K. et al. *Practical Secure Aggregation for Privacy-Preserving Machine Learning* (CCS 2017) — el protocolo de Google.
- [Flower framework](https://flower.dev/) — librería FL agnóstica al framework ML.
- Li, T., Sahu, A., Talwalkar, A., Smith, V. *Federated Learning: Challenges, Methods, and Future Directions* (IEEE Signal Processing, 2020).

<a id="t-nonevsnan"></a>

## `None` vs `NaN`

**`None`** es objeto Python (en columnas `object`). **`NaN`** es float (en columnas numéricas). Pandas trata ambos como missing pero internamente son distintos.

Ambos representan ausencia, pero tienen naturaleza distinta. None es el objeto nulo de Python y se compara por identidad; NaN es un número flotante especial que no es igual a sí mismo. En una Series numérica pandas convierte None en NaN, mientras que en una columna object puede conservarlo. Las funciones isna y notna reconocen los dos, y por eso son la manera segura de preguntar si falta un dato.

**Ejemplo:** Una lista con números y None, al volverse Series, queda como float con NaN.

**Cuidado:** Preguntar por igualdad con None sobre una columna no detecta los faltantes.

**Clases:** [Clase 025 — Pandas: datos faltantes](../../classes/parte-0-prerrequisitos/025-pandas-datos-faltantes/README.md)

**Términos asociados:** [`NaN` (Not a Number)](n.md#t-nannotanumber) · [`pd.NA`](p.md#t-pdna) · [`dtype` en pandas](d.md#t-dtypeenpandas)

**Contenidos asociados:** Tipos de missing en pandas: NaN, None, NaT, pd.NA; Detección: `isna`, `notna`, `isna().sum()`; `dropna`: how='any'/'all', thresh, subset; `fillna`: escalar, dict, ffill, bfill, interpolate; Dtypes nullable: Int64, Float64, boolean; `was_missing` como feature

**Fuentes de la clase 025:**

- VanderPlas, **cap. 3** § 3.5.
- [pandas — Missing data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/missing_data.html)
- [pandas nullable Integer dtypes](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/integer_na.html)

<a id="t-norma"></a>

## Norma

El largo de un vector.

Mide el tamaño de un vector con un solo número. La más común es la euclidiana: la raíz de la suma de los cuadrados. Permite calcular distancias (la norma de una resta), normalizar vectores y vigilar magnitudes durante el entrenamiento. En redes profundas, observar la norma del gradiente ayuda a detectar si se desvanece o explota, y el gradient clipping la usa como umbral para recortar actualizaciones demasiado grandes. En NumPy se calcula con np.linalg.norm.

**Ejemplo:** El vector con componentes 3 y 4 tiene norma euclidiana 5.

**Cuidado:** Hay varias normas (L1, L2, máximo) y no dan el mismo valor; además, largo no significa cantidad de elementos.

**Clases:** [Clase 020 — NumPy: álgebra lineal con numpy.linalg](../../classes/parte-0-prerrequisitos/020-numpy-algebra-lineal-con-numpy-linalg/README.md) · [Clase 107 — Vanishing/exploding gradients](../../classes/parte-2-deep-learning/107-vanishing-exploding-gradients/README.md) · [Clase 111 — Gradient clipping](../../classes/parte-2-deep-learning/111-gradient-clipping/README.md)

**Términos asociados:** [Vector](v.md#t-vector) · [Norma de un vector](n.md#t-normadeunvector) · [Clipping](c.md#t-clipping) · [L2 (Ridge)](l.md#t-l2ridge)

**Contenidos asociados:** `@` operador (PEP 465): multiplicación matricial; Producto punto vs producto matricial; Resolver sistemas: `solve` vs `inv`; Norma, det, rank, trace; SVD — la factorización universal; Eigen

**Fuentes de la clase 020:**

- VanderPlas cap. 2 (overview NumPy).
- [`numpy.linalg` reference](https://numpy.org/doc/2.4/reference/routines.linalg.html)
- [PEP 465 — `@` operator](https://peps.python.org/pep-0465/)
- Trefethen & Bau, *Numerical Linear Algebra* (1997) — fondo matemático.

<a id="t-normadeunvector"></a>

## Norma de un vector

Su "largo": `√(w₁² + w₂² + …)`.

Resume en un solo número el tamaño de un vector. La norma L2 es la raíz de la suma de los cuadrados de sus componentes. En deep learning la usás para medir cuán grande es un gradiente antes de recortarlo, para limitar los pesos de una neurona con max-norm y para normalizar embeddings antes de compararlos. Existen otras normas, como L1, que suma valores absolutos y favorece soluciones con ceros cuando se usa como penalización.

**Ejemplo:** El vector (3, 4) tiene norma L2 igual a 5.

**Clases:** [Clase 116 — Regularización: L1/L2, dropout, max-norm, MC dropout (+ Stochastic Depth, DropPath)](../../classes/parte-2-deep-learning/116-regularizacion-l1-l2-dropout-max-norm-mc-dropout/README.md)

**Términos asociados:** [Norma](n.md#t-norma) · [Clipping](c.md#t-clipping) · [Cosine similarity](c.md#t-cosinesimilarity) · [Weight decay](w.md#t-weightdecay)

**Fuentes de la clase 116:**

- Géron, **cap. 11** — *Regularization Using Dropout*.
- Srivastava et al. (2014), *Dropout*, JMLR.
- Gal & Ghahramani (2016), *Dropout as a Bayesian Approximation*, ICML — MC dropout.
- Huang et al. (2016), *Deep Networks with Stochastic Depth*, ECCV.
- Fan et al. (2020), *Reducing Transformer Depth on Demand with Structured Dropout (LayerDrop)*.
- [Keras — capas de regularización](https://keras.io/api/layers/regularization_layers/).

<a id="t-normalizar"></a>

## Normalizar

Restar la media y dividir por el desvío.

Pone los valores en una escala comparable: les restás la media, para centrarlos en cero, y los dividís por el desvío estándar, para que su dispersión sea uno. Dentro de una red, esto evita que la escala de las activaciones cambie sin control y suele hacer el entrenamiento más estable. BatchNorm calcula las estadísticas a través del lote y LayerNorm a través de las features de cada ejemplo. Usalo en entradas y, cuando convenga, entre capas ocultas.

**Cuidado:** Las estadísticas de las entradas se calculan solo con entrenamiento; usar validación o test filtra información.

**Clases:** [Clase 110 — Batch Normalization, Layer Normalization](../../classes/parte-2-deep-learning/110-batch-normalization-layer-normalization/README.md)

**Términos asociados:** [Estandarizar](e.md#t-estandarizar) · [Lote (batch)](l.md#t-lotebatch) · [`γ` y `β`](simbolos.md#t-y) · [LayerNorm](l.md#t-layernorm)

**Fuentes de la clase 110:**

- Géron, **cap. 11** — *Batch Normalization*.
- Ioffe & Szegedy (2015), *Batch Normalization*, ICML.
- Ba, Kiros & Hinton (2016), *Layer Normalization*.
- Wu & He (2018), *Group Normalization*, ECCV.
- Santurkar et al. (2018), *How Does Batch Normalization Help Optimization?*, NeurIPS — explicación moderna.

<a id="t-normalizarporfila"></a>

## Normalizar por fila

Dividir cada fila por su total, para leer fracciones de cada clase real.

Pone todas las clases en la misma escala para comparar cómo se reparten sus predicciones. Sumás los conteos de cada fila y dividís cada celda por esa suma, de modo que la fila total da uno. La pregunta que responde es qué fracción de una clase real fue a cada destino. Si normalizás por columna, en cambio, estudiás la composición de cada predicción, relacionada con la precision.

**Clases:** [Clase 068 — Análisis de errores](../../classes/parte-1-machine-learning-clasico/068-analisis-de-errores/README.md)

**Términos asociados:** [Confusion matrix normalizada por fila](c.md#t-confusionmatrixnormalizadaporfila) · [Matriz de confusión](m.md#t-matrizdeconfusion) · [Recall](r.md#t-recall) · [Precision](p.md#t-precision)

**Contenidos asociados:** Confusion matrix cruda vs normalizada por fila; Off-diagonals: qué clase se confunde con cuál; Inspección visual de hard examples; Slice analysis (error por subgrupo); Data-centric AI: cuándo arreglar datos; Error analysis loop

**Fuentes de la clase 068:**

- Géron, *Hands-On ML*, **cap. 3** § "Error Analysis".
- Andrew Ng — [A Chat with Andrew on MLOps: From Model-centric to Data-centric AI](https://www.youtube.com/watch?v=06-AZXmwHjo).
- [scikit-learn — `confusion_matrix` y `ConfusionMatrixDisplay`](https://scikit-learn.org/1.8/modules/model_evaluation.html#confusion-matrix).
- [scikit-learn — `cross_val_predict`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_predict.html).

<a id="t-nosqldocumento"></a>

## NoSQL documento

Familia de DBs que almacena **documentos JSON-like** (BSON en Mongo) en lugar de filas en tablas. Schema flexible — cada documento puede tener campos distintos.

Resuelve el almacenamiento de datos con estructura anidada o variable, como productos con atributos distintos. En vez de repartir la información en varias tablas, cada registro es un documento parecido a un JSON que puede incluir listas y objetos. MongoDB es el ejemplo de la clase. Usalo cuando leés y escribís la entidad completa y su forma cambia. Si dominan las relaciones entre muchas entidades y las restricciones estrictas, una base relacional suele ser más adecuada.

**Ejemplo:** `{"nombre": "silla", "colores": ["negro"], "reviews": [{"user": "ana", "rating": 5}]}`

**Cuidado:** Esquema flexible no significa sin diseño: campos inconsistentes complican las consultas.

**Clases:** [Clase 046 — NoSQL: MongoDB con pymongo](../../classes/parte-0-prerrequisitos/046-nosql-mongodb-con-pymongo/README.md)

**Términos asociados:** [Documento](d.md#t-documento) · [Colección](c.md#t-coleccion) · [Documento (`dict` BSON)](d.md#t-documentodictbson) · [Aggregation pipeline](a.md#t-aggregationpipeline)

**Contenidos asociados:** SQL vs NoSQL — cuándo cada uno; Modelo documento: collections + docs JSON; pymongo: connect, insert_one, find, update_one; Operadores de query: $gt/$lt/$in/$regex; Aggregation pipeline; Cuándo NO usar Mongo

**Fuentes de la clase 046:**

- [pymongo docs](https://pymongo.readthedocs.io/)
- [MongoDB query operators](https://www.mongodb.com/docs/manual/reference/operator/query/)
- [mongomock](https://github.com/mongomock/mongomock)
- Bradshaw, *MongoDB: The Definitive Guide* 3e, cap. 1.

<a id="t-notebook"></a>

## Notebook

Documento `.ipynb` con celdas de código, texto y resultados.

Combina en un solo documento el código, sus resultados y la explicación, lo que encaja con el análisis de datos: probás algo, mirás la salida y decidís el paso siguiente. El archivo `.ipynb` es JSON que guarda celdas y salidas; la ejecución la hace un kernel aparte. Es ideal para explorar y comunicar. Para lógica que se reutiliza o corre automáticamente, conviene moverla a módulos `.py` e importarla desde el notebook.

**Ejemplo:** Un análisis exploratorio con una celda que carga datos, otra que grafica y texto que interpreta el gráfico.

**Cuidado:** Ejecutar celdas fuera de orden y entregar un notebook que falla al correrlo desde cero.

**Clases:** [Clase 002 — Jupyter y JupyterLab — kernels, magics, debugging, profiling](../../classes/parte-0-prerrequisitos/002-jupyter-y-jupyterlab-kernels-magics-debugging-profiling/README.md)

**Términos asociados:** [Celda](c.md#t-celda) · [Kernel](k.md#t-kernel) · [Módulo](m.md#t-modulo) · [Reproducible](r.md#t-reproducible)

**Contenidos asociados:** Kernel ↔ frontend ↔ servidor; Modo comando vs modo edición + atajos; Magics line (`%`) vs cell (`%%`); `%timeit` y `%%time`; `%debug` + pdb; `%prun` y `%lprun`; Registro de kernels por venv

**Fuentes de la clase 002:**

- VanderPlas, **cap. 1** — *IPython: Beyond Normal Python*.
- [IPython magics reference](https://ipython.readthedocs.io/en/9.12.0/interactive/magics.html)
- [JupyterLab user guide](https://jupyterlab.readthedocs.io/)

<a id="t-noveltydetection"></a>

## Novelty detection

Variante donde el entrenamiento se hace sobre datos **limpios** (solo inliers), y luego en inferencia se predice si nuevos puntos son normales o novedosos. `LocalOutlierFactor(novelty=True)` y `OneClassSVM` operan en este modo.

La detección de novedades aprende cómo son los datos normales a partir de un conjunto limpio y después decide si observaciones nuevas se parecen a ellos. Sirve para monitorear equipos o procesos donde contás con ejemplos normales pero no con todas las fallas posibles. OneClassSVM y LocalOutlierFactor con novelty igual a True permiten este uso. Separá ejemplos para fijar y comprobar el umbral.

**Cuidado:** Si el entrenamiento contiene anomalías, el modelo puede aprenderlas como normales; los cambios legítimos también aparecerán como novedad.

**Clases:** [Clase 099 — Detección de anomalías: Isolation Forest, LOF, One-Class SVM](../../classes/parte-1-machine-learning-clasico/099-deteccion-de-anomalias-isolation-forest-lof-one-class-svm/README.md)

**Términos asociados:** [Anomaly / outlier detection](a.md#t-anomalyoutlierdetection) · [One-Class SVM](o.md#t-oneclasssvm) · [Local Outlier Factor (LOF)](l.md#t-localoutlierfactorlof) · [Data drift (covariate shift)](d.md#t-datadriftcovariateshift)

**Contenidos asociados:** Outlier vs novelty detection; Isolation Forest; Local Outlier Factor (LOF); One-Class SVM; Elliptic Envelope; `score_samples` y umbrales; Evaluación sin labels

**Fuentes de la clase 099:**

- Géron, **cap. 9** § *Anomaly Detection*.
- [sklearn — Novelty and Outlier Detection](https://scikit-learn.org/1.8/modules/outlier_detection.html)
- [sklearn — IsolationForest](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.IsolationForest.html)
- [sklearn — LocalOutlierFactor](https://scikit-learn.org/1.8/modules/generated/sklearn.neighbors.LocalOutlierFactor.html)
- Liu, Ting & Zhou (2008), *Isolation Forest*, ICDM.

<a id="t-nplinalgsolveab"></a>

## `np.linalg.solve(A, b)`

Resuelve `Ax = b` usando descomposición LU. **Siempre preferible a `inv(A) @ b`**: más rápido (no construye inversa), más estable numéricamente, menos memoria.

Resuelve un sistema de ecuaciones lineales escrito como matriz de coeficientes y vector de resultados. Factoriza la matriz y despeja las incógnitas sin calcular su inversa, lo que ahorra trabajo y reduce errores numéricos. Requiere una matriz cuadrada e invertible. Si tenés más observaciones que incógnitas, usá mínimos cuadrados con `lstsq`. Verificá la solución comparando `A @ x` con `b`.

**Ejemplo:** `x = np.linalg.solve(A, b)` y `np.allclose(A @ x, b)` comprueba el resultado.

**Cuidado:** Una matriz casi singular puede devolver números muy inestables sin lanzar error.

**Clases:** [Clase 020 — NumPy: álgebra lineal con numpy.linalg](../../classes/parte-0-prerrequisitos/020-numpy-algebra-lineal-con-numpy-linalg/README.md)

**Términos asociados:** [Número de condición (`cond`)](n.md#t-numerodecondicioncond) · [Inversa](i.md#t-inversa) · [Operador `@`](o.md#t-operador)

**Contenidos asociados:** `@` operador (PEP 465): multiplicación matricial; Producto punto vs producto matricial; Resolver sistemas: `solve` vs `inv`; Norma, det, rank, trace; SVD — la factorización universal; Eigen

**Fuentes de la clase 020:**

- VanderPlas cap. 2 (overview NumPy).
- [`numpy.linalg` reference](https://numpy.org/doc/2.4/reference/routines.linalg.html)
- [PEP 465 — `@` operator](https://peps.python.org/pep-0465/)
- Trefethen & Bau, *Numerical Linear Algebra* (1997) — fondo matemático.

<a id="t-npnewaxis"></a>

## `np.newaxis`

Forma de agregar una dimensión de tamaño 1.

A veces los datos son correctos pero su forma no encaja con la operación. `np.newaxis` añade un eje de largo 1 en el lugar donde lo escribís al indexar. No agrega ni modifica valores. Se usa para convertir vectores en filas o columnas y para preparar combinaciones por broadcasting. Comprobá la shape antes y después para asegurarte de que el eje quedó donde querías.

**Ejemplo:** `x[np.newaxis, :]` transforma shape `(3,)` en `(1, 3)`.

**Cuidado:** Confundirlo con crear un array nuevo lleno de datos.

**Clases:** [Clase 017 — NumPy: broadcasting](../../classes/parte-0-prerrequisitos/017-numpy-broadcasting/README.md)

**Términos asociados:** [`np.newaxis` (alias `None`)](n.md#t-npnewaxisaliasnone) · [`shape`](s.md#t-shape) · [Broadcasting](b.md#t-broadcasting)

**Contenidos asociados:** Las 3 reglas; Vector + matriz; `np.newaxis` / `None`; Caso canónico: centrar/escalar; Outer product sin loop; ValueError común: "operands could not be broadcast together"

**Fuentes de la clase 017:**

- VanderPlas, **cap. 2** § 2.5 *Broadcasting*.
- [NumPy broadcasting docs](https://numpy.org/doc/2.4/user/basics.broadcasting.html)

<a id="t-npnewaxisaliasnone"></a>

## `np.newaxis` (alias `None`)

Inserta una dimensión de tamaño 1 donde lo pongas. `v[:, None]` convierte vector `(3,)` en columna `(3, 1)`. Crítico para forzar broadcasting en la dirección correcta.

Sirve para controlar en qué dirección se hace el broadcasting. Insertar `None` dentro de los corchetes agrega una dimensión de tamaño 1 en esa posición, sin cambiar los valores. Con eso convertís un vector en columna o en fila explícita. Usalo para restar un valor por fila o comparar todos contra todos. `np.newaxis` expresa la intención con más claridad que `None`.

**Ejemplo:** Si `v` tiene shape `(3,)`, `v[:, np.newaxis]` tiene `(3, 1)`.

**Cuidado:** Trasponer un vector de una dimensión no lo convierte en columna.

**Clases:** [Clase 017 — NumPy: broadcasting](../../classes/parte-0-prerrequisitos/017-numpy-broadcasting/README.md)

**Términos asociados:** [`np.newaxis`](n.md#t-npnewaxis) · [Broadcasting](b.md#t-broadcasting) · [`shape`](s.md#t-shape)

**Contenidos asociados:** Las 3 reglas; Vector + matriz; `np.newaxis` / `None`; Caso canónico: centrar/escalar; Outer product sin loop; ValueError común: "operands could not be broadcast together"

**Fuentes de la clase 017:**

- VanderPlas, **cap. 2** § 2.5 *Broadcasting*.
- [NumPy broadcasting docs](https://numpy.org/doc/2.4/user/basics.broadcasting.html)

<a id="t-nppartition"></a>

## `np.partition`

Quick-select O(n): garantiza que los K menores quedan en las primeras K posiciones (no necesariamente ordenados entre sí), el resto después. Mucho más rápido que sort completo cuando solo necesitas top-K.

Cuando solo importan los K menores, ordenar todo es trabajo de más. La partición reacomoda hasta que el elemento en la posición pedida queda donde estaría al ordenar, con los menores o iguales antes y los mayores o iguales después. Dentro de cada lado no hay orden garantizado. Para los mayores, usá posiciones negativas. `argpartition` hace lo mismo devolviendo índices.

**Ejemplo:** `np.partition(a, 2)[:3]` entrega los tres valores más chicos, sin orden asegurado.

**Cuidado:** Presentar ese resultado como un ranking sin ordenarlo después.

**Clases:** [Clase 019 — NumPy: ordenamiento y búsqueda](../../classes/parte-0-prerrequisitos/019-numpy-ordenamiento-y-busqueda/README.md)

**Términos asociados:** [Partición](p.md#t-particion) · [Top-K](t.md#t-topk) · [`argsort`](a.md#t-argsort) · [`np.sort` vs `arr.sort()`](n.md#t-npsortvsarrsort)

**Contenidos asociados:** `np.sort` vs `arr.sort()`; `argsort`: el truco del top-K; Ordenamiento por eje; `np.partition` para top-K; `np.searchsorted` — binaria O(log n); `np.unique`

**Fuentes de la clase 019:**

- VanderPlas, **cap. 2** § 2.8.
- [NumPy sorting reference](https://numpy.org/doc/2.4/reference/routines.sort.html)

<a id="t-nprandomdefaultrngseed"></a>

## `np.random.default_rng(seed)`

API moderno (NumPy 1.17+). Devuelve `Generator` independiente — no toca estado global, múltiples generadores no se interfieren. Es la opción recomendada frente a `np.random.seed()` + funciones globales (legacy).

Crea un objeto Generator con estado propio, y así evita el problema del estado global, donde cualquier parte del programa puede alterar la secuencia de las demás. Pedís los números a través de sus métodos, como normal, integers, choice o permutation. Si le pasás una semilla, el resultado es repetible; si no, toma entropía del sistema. Es la forma recomendada para código nuevo, sobre todo cuando varias funciones o componentes necesitan azar independiente.

**Ejemplo:** Creás rng al inicio del script y lo recibís como argumento en la función que simula datos.

**Cuidado:** Llamar a default_rng con la misma semilla dentro de un bucle repite siempre los mismos valores.

**Clases:** [Clase 021 — NumPy: aleatoriedad y semillas](../../classes/parte-0-prerrequisitos/021-numpy-aleatoriedad-y-semillas/README.md)

**Términos asociados:** [Generador (`rng`)](g.md#t-generadorrng) · [Seed (semilla)](s.md#t-seedsemilla) · [`Generator` (random)](g.md#t-generatorrandom) · [Distribución](d.md#t-distribucion)

**Contenidos asociados:** `np.random.default_rng(seed)`; Distribuciones continuas: uniform, normal, exponential, gamma, beta; Distribuciones discretas: integers, binomial, poisson; `permutation` y `choice`; Reproducibilidad: por qué importa; Múltiples generadores independientes

**Fuentes de la clase 021:**

- [NumPy `random.Generator`](https://numpy.org/doc/2.4/reference/random/generator.html)
- [NEP 19 — Random number generator policy](https://numpy.org/neps/nep-0019-rng-policy.html)
- Press et al., *Numerical Recipes* 3e — cap. 7 *Random Numbers*.

<a id="t-npsearchsorted"></a>

## `np.searchsorted`

Búsqueda binaria O(log n) en array ordenado. Devuelve el índice donde insertar un valor para mantener orden. Útil para calcular percentiles, bucketing.

Encuentra dónde encajaría un valor en un array ya ordenado descartando mitades, por lo que es muy rápido incluso con muchos datos. Sirve para asignar valores a tramos o contar cuántos quedan por debajo de un límite. El parámetro `side` decide si, ante iguales, la posición queda antes o después. No verifica que el array esté ordenado: si no lo está, el resultado no sirve.

**Ejemplo:** En `[10, 20, 30]`, insertar 25 corresponde al índice 2.

**Cuidado:** Olvidar que puede devolver el largo del array, una posición que no se puede leer.

**Clases:** [Clase 019 — NumPy: ordenamiento y búsqueda](../../classes/parte-0-prerrequisitos/019-numpy-ordenamiento-y-busqueda/README.md)

**Términos asociados:** [Búsqueda binaria](b.md#t-busquedabinaria) · [`np.sort` vs `arr.sort()`](n.md#t-npsortvsarrsort) · [Índice](i.md#t-indice)

**Contenidos asociados:** `np.sort` vs `arr.sort()`; `argsort`: el truco del top-K; Ordenamiento por eje; `np.partition` para top-K; `np.searchsorted` — binaria O(log n); `np.unique`

**Fuentes de la clase 019:**

- VanderPlas, **cap. 2** § 2.8.
- [NumPy sorting reference](https://numpy.org/doc/2.4/reference/routines.sort.html)

<a id="t-npsortvsarrsort"></a>

## `np.sort` vs `arr.sort()`

**`np.sort(arr)`** devuelve copia ordenada (no muta). **`arr.sort()`** ordena in-place y retorna None. Mismo patrón que `sorted(list)` vs `list.sort()`.

La diferencia es qué pasa con el original. La función `np.sort` entrega un array ordenado nuevo; el método `sort` reorganiza el mismo y no devuelve nada. Usá la función si vas a necesitar el orden original y el método para ahorrar memoria. En matrices se ordena por el último eje por defecto, así que cada fila se ordena de forma independiente.

**Ejemplo:** `b = np.sort(a)` deja `a` como estaba.

**Cuidado:** Escribir `a = a.sort()` deja `a` en `None`.

**Clases:** [Clase 019 — NumPy: ordenamiento y búsqueda](../../classes/parte-0-prerrequisitos/019-numpy-ordenamiento-y-busqueda/README.md)

**Términos asociados:** [Ordenar](o.md#t-ordenar) · [`argsort`](a.md#t-argsort) · [In-place (`out=`)](i.md#t-inplaceout)

**Contenidos asociados:** `np.sort` vs `arr.sort()`; `argsort`: el truco del top-K; Ordenamiento por eje; `np.partition` para top-K; `np.searchsorted` — binaria O(log n); `np.unique`

**Fuentes de la clase 019:**

- VanderPlas, **cap. 2** § 2.8.
- [NumPy sorting reference](https://numpy.org/doc/2.4/reference/routines.sort.html)

<a id="t-npunique"></a>

## `np.unique`

Devuelve únicos ordenados. Con `return_counts=True` devuelve también las frecuencias — alternativa rápida a `Counter` para datos numéricos.

Responde qué valores distintos hay y, si lo pedís, cuántas veces aparece cada uno. Devuelve los únicos ordenados, no en orden de aparición. Es útil para explorar categorías, detectar valores inesperados o revisar el balance de clases. Puede devolver además índices para reconstruir o codificar los datos. En matrices aplana por defecto, salvo que indiques un eje. Es un buen primer vistazo.

**Ejemplo:** `np.unique([2, 1, 2], return_counts=True)` devuelve los valores 1 y 2 con frecuencias 1 y 2.

**Cuidado:** Esperar que respete el orden original.

**Clases:** [Clase 019 — NumPy: ordenamiento y búsqueda](../../classes/parte-0-prerrequisitos/019-numpy-ordenamiento-y-busqueda/README.md)

**Términos asociados:** [Ordenar](o.md#t-ordenar) · [Agregación](a.md#t-agregacion) · [`argsort`](a.md#t-argsort)

**Contenidos asociados:** `np.sort` vs `arr.sort()`; `argsort`: el truco del top-K; Ordenamiento por eje; `np.partition` para top-K; `np.searchsorted` — binaria O(log n); `np.unique`

**Fuentes de la clase 019:**

- VanderPlas, **cap. 2** § 2.8.
- [NumPy sorting reference](https://numpy.org/doc/2.4/reference/routines.sort.html)

<a id="t-npwherecond1arg"></a>

## `np.where(cond)` 1-arg

Sin alternativas, devuelve **tupla de arrays de índices** donde se cumple la condición. Diferente a `np.where(cond, a, b)` (ternario).

Cuando solo le pasás una condición, responde en qué posiciones se cumple. Devuelve una tupla con un array de índices por cada dimensión, que podés usar para indexar o para ubicar casos. En una dimensión, tomá el primer elemento de la tupla. Si solo querés los valores, la máscara booleana directa es más simple. Su versión de tres argumentos hace algo distinto: elige valores.

**Ejemplo:** `np.where(x > 5)[0]` da las posiciones de los valores mayores que 5.

**Cuidado:** Olvidar el `[0]` y operar con la tupla como si fuera un array.

**Clases:** [Clase 018 — NumPy: boolean masks y fancy indexing](../../classes/parte-0-prerrequisitos/018-numpy-boolean-masks-y-fancy-indexing/README.md)

**Términos asociados:** [`np.where(cond, a, b)`](n.md#t-npwherecondab) · [Boolean mask](b.md#t-booleanmask) · [Índice](i.md#t-indice)

**Contenidos asociados:** Comparaciones elementwise → arrays bool; `np.count_nonzero`, `np.sum` sobre bool; Combinar máscaras con `&`, `|`, `~`; Fancy indexing con array de índices; Vista vs copia; `np.where(cond)` (sin alternativas)

**Fuentes de la clase 018:**

- VanderPlas, **cap. 2** §§ 2.6, 2.7.
- [NumPy indexing user guide](https://numpy.org/doc/2.4/user/basics.indexing.html)

<a id="t-npwherecondab"></a>

## `np.where(cond, a, b)`

Ternario vectorizado: para cada elemento, si `cond` es True usa `a`, si no usa `b`. Equivale a `[a if c else b for c, a, b in zip(cond, a, b)]` pero mucho más rápido (decenas de veces).

Permite elegir valores elemento por elemento según una condición, sin bucles. Recibe una condición booleana y dos alternativas, que pueden ser escalares o arrays compatibles, y arma el resultado tomando de una u otra. Usalo para crear categorías de dos opciones o reemplazar valores. Con muchas condiciones, `np.select` queda más legible. Ambas alternativas se calculan antes de elegir. El resultado es un array nuevo.

**Ejemplo:** `np.where(notas >= 4, "aprobado", "reprobado")` etiqueta cada nota.

**Cuidado:** Usarlo para evitar una división por cero no impide que la división se evalúe y genere avisos.

**Clases:** [Clase 015 — NumPy: ufuncs y vectorización](../../classes/parte-0-prerrequisitos/015-numpy-ufuncs-y-vectorizacion/README.md)

**Términos asociados:** [`np.where(cond)` 1-arg](n.md#t-npwherecond1arg) · [Boolean mask](b.md#t-booleanmask) · [Broadcasting](b.md#t-broadcasting)

**Contenidos asociados:** ¿Qué es una ufunc?; Ufuncs unarias y binarias; Operadores → ufuncs; `out=` para in-place; Trampas: overflow, NaN, inf, división por cero; `np.where(cond, a, b)`

**Fuentes de la clase 015:**

- VanderPlas, **cap. 2** § 2.3 *Computation on NumPy Arrays*.
- [NumPy ufuncs reference](https://numpy.org/doc/2.4/reference/ufuncs.html)

<a id="t-nuisance"></a>

## Nuisance

Modelo auxiliar que necesitás, pero cuyo resultado no es lo que querés informar.

Es un modelo o cantidad auxiliar que necesitás para estimar el efecto, aunque no sea lo que querés informar. En DoubleML son, por ejemplo, la predicción del resultado y la del tratamiento a partir de las covariables. Se aprenden con modelos flexibles y se usan para descontar lo que X explica, con cross-fitting para evitar que el sobreajuste contamine la estimación.

**Cuidado:** Predecir bien los nuisances no elimina los confounders que no mediste.

**Clases:** [Clase 189 — DoubleML / EconML: Machine Learning para causalidad](../../classes/parte-3-estadistica-inferencial/189-doubleml-econml-ml-para-causalidad/README.md)

**Términos asociados:** [PLR](p.md#t-plr) · [ATE](a.md#t-ate) · [Confounder](c.md#t-confounder) · [CATE](c.md#t-cate)

**Fuentes de la clase 189:**

- Chernozhukov, Chetverikov, Demirer et al. (2018), *Double/Debiased Machine Learning*, Econometrics Journal.
- Athey & Wager (2019), *Estimating Treatment Effects with Causal Forests*.
- Imbens (2020), *Potential Outcome and Directed Acyclic Graph Approaches to Causality*.
- [DoubleML docs](https://docs.doubleml.org/), [EconML docs](https://econml.azurewebsites.net/).

<a id="t-null"></a>

## `NULL`

"No hay dato". No es cero ni texto vacío.

Representa la ausencia de un dato, algo distinto de cero o de una cadena vacía. Su particularidad es que compararlo no da verdadero ni falso sino desconocido, así que `= NULL` nunca encuentra filas. Se pregunta con `IS NULL` o `IS NOT NULL`, y se reemplaza con `COALESCE` cuando tiene sentido. Aparece también como resultado de un `LEFT JOIN` sin pareja. Antes de rellenarlo, entendé por qué falta, porque la respuesta cambia el análisis.

**Ejemplo:** `SELECT COALESCE(ciudad, 'sin dato') FROM clientes WHERE ciudad IS NULL`

**Cuidado:** `NOT IN` con una lista que contiene `NULL` puede no devolver ninguna fila.

**Clases:** [Clase 043 — SQL fundamental: SELECT, WHERE, JOIN, GROUP BY, HAVING](../../classes/parte-0-prerrequisitos/043-sql-fundamental-select-where-join-group-by-having/README.md)

**Términos asociados:** [Funciones de agregación](f.md#t-funcionesdeagregacion) · [Imputación univariada](i.md#t-imputacionunivariada) · [Fila](f.md#t-fila)

**Contenidos asociados:** SELECT, FROM, WHERE; Operadores WHERE; JOINs (inner/left/right/full); GROUP BY + agregadas; HAVING vs WHERE; ORDER BY, LIMIT, OFFSET; Orden lógico ≠ orden escrito

**Fuentes de la clase 043:**

- Tanimura, *SQL for Data Scientists*, caps. 1-3.
- [SQLite SELECT docs](https://www.sqlite.org/lang_select.html)
- [DuckDB docs](https://duckdb.org/docs/)

<a id="t-numerodecondicioncond"></a>

## Número de condición (`cond`)

Ratio entre el valor singular más grande y el más pequeño. Mide sensibilidad de la solución a perturbaciones. `cond > 1e10` ⇒ matriz mal condicionada, `solve` perderá precisión.

Advierte cuánto puede amplificarse un pequeño error en los datos al resolver un sistema. Un valor cercano a uno es bueno; uno muy grande indica que algunas direcciones de la matriz casi se pierden y que la solución puede cambiar mucho por un redondeo. Consultalo con `np.linalg.cond` ante resultados raros. Suele mejorar al quitar variables redundantes, cambiar escalas o regularizar.

**Ejemplo:** Dos columnas casi idénticas en una matriz de datos disparan el número de condición.

**Cuidado:** Juzgar la singularidad solo por el determinante, que depende de la escala.

**Clases:** [Clase 020 — NumPy: álgebra lineal con numpy.linalg](../../classes/parte-0-prerrequisitos/020-numpy-algebra-lineal-con-numpy-linalg/README.md)

**Términos asociados:** [`np.linalg.solve(A, b)`](n.md#t-nplinalgsolveab) · [SVD (Singular Value Decomposition)](s.md#t-svdsingularvaluedecomposition) · [Colinealidad](c.md#t-colinealidad)

**Contenidos asociados:** `@` operador (PEP 465): multiplicación matricial; Producto punto vs producto matricial; Resolver sistemas: `solve` vs `inv`; Norma, det, rank, trace; SVD — la factorización universal; Eigen

**Fuentes de la clase 020:**

- VanderPlas cap. 2 (overview NumPy).
- [`numpy.linalg` reference](https://numpy.org/doc/2.4/reference/routines.linalg.html)
- [PEP 465 — `@` operator](https://peps.python.org/pep-0465/)
- Trefethen & Bau, *Numerical Linear Algebra* (1997) — fondo matemático.

<a id="t-numeropseudoaleatorio"></a>

## Número pseudoaleatorio

Lo produce un algoritmo, pero se comporta como azar.

Es un valor calculado por una fórmula que, visto desde afuera, no muestra patrones útiles y se reparte como esperarías del azar. La ventaja frente al azar físico es que podés reproducirlo: con el mismo punto de partida salen los mismos números. Los usás para barajar filas, separar entrenamiento y prueba, inicializar pesos o simular escenarios. En NumPy los pedís a un objeto generador creado con default_rng.

**Cuidado:** Que una secuencia parezca azarosa no la hace impredecible: quien conozca el estado puede reconstruirla.

**Clases:** [Clase 021 — NumPy: aleatoriedad y semillas](../../classes/parte-0-prerrequisitos/021-numpy-aleatoriedad-y-semillas/README.md)

**Términos asociados:** [Semilla (`seed`)](s.md#t-semillaseed) · [Generador (`rng`)](g.md#t-generadorrng) · [Generador pseudoaleatorio (PRNG)](g.md#t-generadorpseudoaleatorioprng)

**Contenidos asociados:** `np.random.default_rng(seed)`; Distribuciones continuas: uniform, normal, exponential, gamma, beta; Distribuciones discretas: integers, binomial, poisson; `permutation` y `choice`; Reproducibilidad: por qué importa; Múltiples generadores independientes

**Fuentes de la clase 021:**

- [NumPy `random.Generator`](https://numpy.org/doc/2.4/reference/random/generator.html)
- [NEP 19 — Random number generator policy](https://numpy.org/neps/nep-0019-rng-policy.html)
- Press et al., *Numerical Recipes* 3e — cap. 7 *Random Numbers*.

<a id="t-numexpr"></a>

## `numexpr`

Motor de cómputo que vectoriza expresiones en C/SIMD. Usado por eval/query bajo el capó cuando los datasets son grandes. Acelera operaciones aritméticas complejas.

Es una librería que evalúa expresiones numéricas por bloques y puede usar varios núcleos, evitando crear muchos arrays intermedios. Pandas la aprovecha como motor opcional en eval y query cuando está instalada. El beneficio aparece sobre todo con muchos datos y expresiones compuestas; en tablas pequeñas el costo de interpretar la cadena puede pesar más que la ganancia. Medí antes de decidir.

**Cuidado:** No acelera funciones Python arbitrarias, y si no está instalada pandas usa otro motor.

**Clases:** [Clase 032 — Pandas: eval y query](../../classes/parte-0-prerrequisitos/032-pandas-eval-y-query/README.md)

**Términos asociados:** [`df.eval()`](d.md#t-dfeval) · [`df.query()`](d.md#t-dfquery) · [Vectorización](v.md#t-vectorizacion)

**Contenidos asociados:** `df.query` — sintaxis tipo SQL; `df.eval` — expresiones aritméticas; Variables locales con `@`; `numexpr` para speedup; Trade-off: legibilidad vs introspección IDE

**Fuentes de la clase 032:**

- VanderPlas, **cap. 3** § 3.13.
- [pandas eval/query docs](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/enhancingperf.html)
- [`numexpr` project](https://numexpr.readthedocs.io/)
