# Glosario — H

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-hammingloss"></a>

## Hamming loss

Fracción promedio de **etiquetas mal predichas** sobre el total `(n_samples × n_labels)`. Métrica natural para multilabel — un error en una de 5 etiquetas pesa 0.2, no 1.0 como subset accuracy. Cuanto más bajo, mejor.

Mide errores en problemas con varias etiquetas sin castigar toda la muestra por un solo fallo. Compara cada posición predicha con la real y calcula la proporción de posiciones equivocadas; cero es perfecto. Usalo cuando cada etiqueta tiene valor por separado. Si la mayoría de las etiquetas suele estar ausente, un modelo que predice casi todo vacío puede obtener una pérdida baja, así que acompañalo con recall, precision o F1.

**Clases:** [Clase 067 — Clasificación multiclase, multilabel, multioutput](../../classes/parte-1-machine-learning-clasico/067-clasificacion-multiclase-multilabel-multioutput/README.md)

**Términos asociados:** [Clasificación multilabel](c.md#t-clasificacionmultilabel) · [Etiqueta o salida](e.md#t-etiquetaosalida) · [Macro vs micro averaging](m.md#t-macrovsmicroaveraging)

**Contenidos asociados:** Multiclase: definición y clasificadores nativos; `OneVsRestClassifier` (OvR); `OneVsOneClassifier` (OvO); Multilabel: `y` es matriz binaria K-dim; Métricas multilabel: hamming loss, macro/micro F1; Multioutput: `MultiOutputClassifier` / `MultiOutputRegressor`

**Fuentes de la clase 067:**

- Géron, **cap. 3** § *Multiclass / Multilabel / Multioutput Classification*.
- [sklearn — Multiclass and multioutput algorithms](https://scikit-learn.org/1.8/modules/multiclass.html)
- [sklearn — `MultiOutputClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.multioutput.MultiOutputClassifier.html)
- [sklearn — Métricas de clasificación (`hamming_loss`, `f1_score`)](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)

<a id="t-handler"></a>

## Handler

Define **a dónde** van los logs (consola, archivo, syslog, sentry…). Un logger puede tener N handlers. Cada handler tiene su propio nivel y formatter.

Separa qué registrás de adónde lo enviás. Cada handler toma los mensajes que le llegan y los manda a un destino, como la consola o un archivo, con su propio filtro de severidad y formato. Por ejemplo, podés ver lo importante en pantalla y conservar el detalle en disco. Configuralos al arrancar la aplicación. En una librería es mejor dejar esa decisión a quien la usa.

**Ejemplo:** Un `FileHandler` guarda todo en un archivo y un `StreamHandler` muestra en consola solo advertencias y errores.

**Cuidado:** Ejecutar varias veces la configuración en un notebook y acumular handlers repetidos.

**Clases:** [Clase 012 — Logging](../../classes/parte-0-prerrequisitos/012-logging/README.md)

**Términos asociados:** [Logger](l.md#t-logger) · [Formatter](f.md#t-formatter) · [Nivel (DEBUG/INFO/WARNING/ERROR/CRITICAL)](n.md#t-niveldebuginfowarningerrorcritical)

**Contenidos asociados:** `print` vs `logging`; Niveles: DEBUG/INFO/WARNING/ERROR/CRITICAL; Logger jerárquico por módulo; Handlers: consola, archivo, rotating; Formatters; `logging.basicConfig` y sus límites

**Fuentes de la clase 012:**

- [Logging HOWTO](https://docs.python.org/3.12/howto/logging.html)
- [Logging Cookbook](https://docs.python.org/3.12/howto/logging-cookbook.html)
- [`logging.config` — dictConfig](https://docs.python.org/3.12/library/logging.config.html)

<a id="t-hardexample"></a>

## Hard example

Caso que el modelo falla o resuelve con muchas dudas.

Es un caso que pone en aprietos al modelo, ya sea porque lo clasifica mal o porque queda indeciso. Revisarlo ayuda a distinguir entre un problema del modelo, una etiqueta equivocada y una entrada realmente ambigua. Buscalos entre predicciones fuera de fold para no confundirte con lo memorizado. Podés usarlos para mejorar datos o instrucciones de etiquetado, sin sacar del conjunto de evaluación los que simplemente resultan incómodos.

**Clases:** [Clase 068 — Análisis de errores](../../classes/parte-1-machine-learning-clasico/068-analisis-de-errores/README.md)

**Términos asociados:** [Hard examples](h.md#t-hardexamples) · [Predicción out-of-fold](p.md#t-prediccionoutoffold) · [Error analysis loop](e.md#t-erroranalysisloop)

**Contenidos asociados:** Confusion matrix cruda vs normalizada por fila; Off-diagonals: qué clase se confunde con cuál; Inspección visual de hard examples; Slice analysis (error por subgrupo); Data-centric AI: cuándo arreglar datos; Error analysis loop

**Fuentes de la clase 068:**

- Géron, *Hands-On ML*, **cap. 3** § "Error Analysis".
- Andrew Ng — [A Chat with Andrew on MLOps: From Model-centric to Data-centric AI](https://www.youtube.com/watch?v=06-AZXmwHjo).
- [scikit-learn — `confusion_matrix` y `ConfusionMatrixDisplay`](https://scikit-learn.org/1.8/modules/model_evaluation.html#confusion-matrix).
- [scikit-learn — `cross_val_predict`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_predict.html).

<a id="t-hardexamples"></a>

## Hard examples

Instancias mal clasificadas con alta confianza, o cerca del borde de decisión. Inspeccionarlas a mano (50-100 alcanza) ayuda a descubrir causas raíz: labels equivocados, imágenes borrosas, ambigüedad ontológica, dominio fuera de distribución.

Son los casos que más enseñan sobre las limitaciones del sistema: errores muy seguros o predicciones al borde. Ordenás las muestras por pérdida, confianza equivocada o cercanía a la frontera y las inspeccionás. Así podés encontrar etiquetas erróneas, entradas ambiguas, variables faltantes o poblaciones poco representadas. Usalo después de una primera línea base. Después de actuar, volvé a medir con un conjunto que no hayas usado para decidir los cambios.

**Clases:** [Clase 068 — Análisis de errores](../../classes/parte-1-machine-learning-clasico/068-analisis-de-errores/README.md)

**Términos asociados:** [Hard example](h.md#t-hardexample) · [Error analysis loop](e.md#t-erroranalysisloop) · [Predicción out-of-fold](p.md#t-prediccionoutoffold) · [Data-centric AI](d.md#t-datacentricai)

**Contenidos asociados:** Confusion matrix cruda vs normalizada por fila; Off-diagonals: qué clase se confunde con cuál; Inspección visual de hard examples; Slice analysis (error por subgrupo); Data-centric AI: cuándo arreglar datos; Error analysis loop

**Fuentes de la clase 068:**

- Géron, *Hands-On ML*, **cap. 3** § "Error Analysis".
- Andrew Ng — [A Chat with Andrew on MLOps: From Model-centric to Data-centric AI](https://www.youtube.com/watch?v=06-AZXmwHjo).
- [scikit-learn — `confusion_matrix` y `ConfusionMatrixDisplay`](https://scikit-learn.org/1.8/modules/model_evaluation.html#confusion-matrix).
- [scikit-learn — `cross_val_predict`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_predict.html).

<a id="t-hash"></a>

## Hash

Huella corta calculada a partir del contenido: si cambia un byte, cambia la huella.

Sirve para identificar contenido sin compararlo byte por byte. Una función calcula a partir de los datos una huella de longitud fija: el mismo contenido produce siempre la misma huella y un cambio mínimo produce otra completamente distinta. Se usa para versionar datos, detectar corrupción, reutilizar cachés y asignar usuarios a grupos de forma estable. En reproducibilidad, anotar la huella del dataset permite saber si dos corridas usaron lo mismo.

**Ejemplo:** DVC calcula la huella de un archivo y la guarda en su puntero.

**Cuidado:** Identifica pero no conserva: necesitás guardar el contenido. Además, un hash sin clave de un dato corto se puede adivinar.

**Clases:** [Clase 194 — Versionado de datos con DVC](../../classes/parte-4-mlops/194-versionado-de-datos-con-dvc/README.md) · [Clase 228 — Reproducibilidad: seeds, lock files, versionado de datasets](../../classes/parte-7-etica-fairness-privacidad/228-reproducibilidad-seeds-lock-files-versionado-de-datasets/README.md)

**Términos asociados:** [Puntero (`.dvc`)](p.md#t-punterodvc) · [Digest](d.md#t-digest) · [Manifiesto](m.md#t-manifiesto) · [Asignación estable](a.md#t-asignacionestable)

**Contenidos asociados:** El problema: git LFS no escala a TB; Modelo mental DVC: pointer en git + blob en remote; `dvc add` vs `dvc.yaml` stages; Remotes (S3, GCS, Azure, SSH, local); `dvc.lock` — el "lockfile" de tu pipeline; `dvc exp` — branching-less experiments

**Fuentes de la clase 194:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 6** — *Model Development and Offline Evaluation*, sección sobre data versioning.
- [DVC 3.x documentation](https://dvc.org/doc) — empezar por *Get Started*.
- [DVC `dvc.yaml` reference](https://dvc.org/doc/user-guide/project-structure/dvcyaml-files) — todos los campos de stage.
- [Iterative Studio](https://studio.iterative.ai) — UI hosted opcional para visualizar pipelines DVC (no requerida, gratis para repos públicos).
- Comparativa práctica DVC vs LFS vs LakeFS: [*Data versioning landscape 2024*](https://lakefs.io/blog/data-version-control/).

<a id="t-hashable"></a>

## Hashable

Objeto con `__hash__` definido y constante durante su vida. Los inmutables built-in son hashables; las listas y dicts NO lo son. Es lo que permite el O(1) lookup de set/dict.

Es el requisito para que Python encuentre algo rápido en un diccionario o un conjunto. Calcula un número a partir del objeto y lo usa para saber dónde buscar, sin recorrer todos los elementos. Para que funcione, ese número no puede cambiar mientras el objeto está guardado, y objetos iguales deben dar el mismo. Te interesa al elegir claves: usá cadenas, números o tuplas de valores hashables.

**Ejemplo:** Una tupla `(año, mes)` sirve como clave de un diccionario de ventas; una lista no.

**Cuidado:** Ante `TypeError: unhashable type`, revisá si estás usando una lista, un dict o un set como clave o elemento.

**Clases:** [Clase 006 — Python: tipos, estructuras, control de flujo](../../classes/parte-0-prerrequisitos/006-python-tipos-estructuras-control-de-flujo/README.md)

**Términos asociados:** [Inmutable](i.md#t-inmutable) · [Mutable](m.md#t-mutable) · [`@dataclass`](simbolos.md#t-dataclass)

**Contenidos asociados:** Mutables vs inmutables; list, tuple, set, dict — cuándo cada uno; Iteración: for, enumerate, zip; Unpacking y starred expressions; Truthiness y operadores `and`/`or`; Default mutables: el clásico

**Fuentes de la clase 006:**

- [Python Tutorial — Data Structures](https://docs.python.org/3.12/tutorial/datastructures.html)
- Ramalho, *Fluent Python* 2e — cap. 1 *The Python Data Model*.
- [Python Tutorial — Control flow](https://docs.python.org/3.12/tutorial/controlflow.html)

<a id="t-hdi"></a>

## HDI

El intervalo más corto que contiene cierta probabilidad (si hay un solo pico).

Resume un posterior en un rango fácil de comunicar. Es el intervalo de máxima densidad: entre los que contienen cierta probabilidad, el más corto cuando la distribución tiene un solo pico, y sus valores son más plausibles que los de afuera. En distribuciones asimétricas difiere del intervalo de colas iguales, que deja la misma probabilidad a cada lado. Usalo para informar la incertidumbre de un parámetro, aclarando que la afirmación vale dado el modelo y el prior.

**Cuidado:** Describe el parámetro, no dónde caerán observaciones futuras; para eso está la predictiva posterior.

**Clases:** [Clase 192 — Bayes intro: priors, posterior, MCMC con PyMC](../../classes/parte-3-estadistica-inferencial/192-bayes-intro-priors-posterior-mcmc-con-pymc/README.md)

**Términos asociados:** [Posterior](p.md#t-posterior) · [Posterior predictive](p.md#t-posteriorpredictive) · [Cobertura](c.md#t-cobertura)

**Fuentes de la clase 192:**

- McElreath, R. (2020), *Statistical Rethinking* (2ª ed.), CRC Press — el mejor libro para empezar.
- Gelman et al. (2013), *Bayesian Data Analysis* (3ª ed.) — la referencia técnica completa.
- Martin, O. (2024), *Bayesian Modeling and Computation in Python* — Python-first, con PyMC v5.
- [PyMC v5 docs](https://www.pymc.io/) — sección *Introductory Overview*.
- [NumPyro docs](https://num.pyro.ai/) — JAX-based.
- [ArviZ docs](https://arviz-devs.github.io/arviz/) — diagnóstico backend-agnóstico.
- Hoffman & Gelman (2014), *The No-U-Turn Sampler*, JMLR — paper de NUTS.

<a id="t-head"></a>

## Head

Capa final específica de una tarea.

Es la capa o conjunto de capas finales que convierte las representaciones del modelo en la salida de una tarea: clases, etiquetas por token o el siguiente token. En Hugging Face, las clases AutoModelFor eligen una cabeza distinta según el uso. Si el checkpoint no incluye la que pedís, se crea con pesos aleatorios y hay que entrenarla antes de confiar en sus predicciones.

**Cuidado:** La advertencia de pesos recién inicializados significa que esa cabeza todavía no aprendió nada.

**Clases:** [Clase 145 — Hugging Face Transformers (uso práctico)](../../classes/parte-2-deep-learning/145-hugging-face-transformers-uso-practico/README.md)

**Términos asociados:** [Cabeza](c.md#t-cabeza) · [Base](b.md#t-base) · [Fine-tuning](f.md#t-finetuning) · [Logits](l.md#t-logits)

**Fuentes de la clase 145:**

- [Hugging Face Transformers docs](https://huggingface.co/docs/transformers/v5.15.1/en/).
- [Hugging Face course](https://huggingface.co/learn/nlp-course) — el mejor recurso gratuito para empezar.
- Wolf et al. (2020), *Transformers: State-of-the-Art Natural Language Processing*, EMNLP demo.

<a id="t-heatmapdepivot"></a>

## Heatmap de pivot

Renderizar el pivot como matriz coloreada (`plt.imshow` o `seaborn.heatmap`) — patrones visuales saltan a la vista.

Colorea cada celda de una tabla cruzada según su valor, de modo que concentraciones, huecos y tendencias se perciben antes que leyendo números. Se construye con pivot_table y luego seaborn o imshow. Conviene ordenar filas y columnas con sentido, elegir una paleta adecuada y anotar valores si la grilla es chica. Para datos con un centro natural, usá una paleta divergente.

**Ejemplo:** Un mapa de actividad por día de la semana y hora destaca los horarios pico.

**Cuidado:** Una sola categoría muy grande puede aplastar la escala de color y ocultar diferencias en las demás.

**Clases:** [Clase 029 — Pandas: pivot tables y crosstab](../../classes/parte-0-prerrequisitos/029-pandas-pivot-tables-y-crosstab/README.md)

**Términos asociados:** [`pivot_table`](p.md#t-pivottable) · [Colormap](c.md#t-colormap) · [Colorbar](c.md#t-colorbar) · [Seaborn](s.md#t-seaborn)

**Contenidos asociados:** `pivot` vs `pivot_table`; Parámetros: index, columns, values, aggfunc; `margins=True`: totales; `crosstab`: tabla de contingencia; `normalize` en crosstab; Pivot → heatmap

**Fuentes de la clase 029:**

- VanderPlas, **cap. 3** § 3.10.
- [pandas Pivot guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/reshaping.html)

<a id="t-hechofact"></a>

## Hecho (*fact*)

Un suceso medible: una línea de venta.

Es la tabla central de un modelo dimensional: cada fila registra un suceso medible del negocio, con sus cantidades y las claves hacia las dimensiones que lo describen. Antes de diseñarla se declara qué representa una fila. Usala para sumar y analizar procesos como ventas o envíos. No todas las medidas se suman igual: un saldo no se acumula a lo largo del tiempo.

**Ejemplo:** Una línea de venta con cantidad e importe.

**Cuidado:** Un join mal hecho con una dimensión puede multiplicar filas e inflar totales.

**Clases:** [Clase 215 — Modelado dimensional: star/snowflake schemas](../../classes/parte-5-ingenieria-de-datos/215-modelado-dimensional-star-snowflake-schemas/README.md)

**Términos asociados:** [Dimensión](d.md#t-dimension) · [Grano](g.md#t-grano) · [Clave subrogada](c.md#t-clavesubrogada) · [OLAP](o.md#t-olap)

**Contenidos asociados:** Star schema: fact + dims; Snowflake schema: dims normalizadas; Surrogate keys vs natural keys; Slowly Changing Dimensions (SCD 1/2/3); Date dimension; Granularidad de la fact

**Fuentes de la clase 215:**

- Kimball, R. & Ross, M. *The Data Warehouse Toolkit* (Wiley, 3ª ed., 2013) — la biblia del modelado dimensional.
- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 8**.
- [dbt docs](https://docs.getdbt.com/) — el ecosistema moderno.
- [The Open Source Data Stack Conference](https://www.coalesce.io/) — talks de Kimball moderno con DuckDB/dbt.
- [`dim_date` SQL generator](https://github.com/calogica/dbt-date) — dbt package listo para usar.

<a id="t-herencia"></a>

## Herencia

`class B(A)` — B hereda atributos y métodos de A; puede sobreescribirlos. `super()` invoca al método de la clase padre. Múltiple herencia existe pero se complica (MRO).

Permite reutilizar y especializar comportamiento: una subclase obtiene lo de la clase base y cambia o agrega lo que necesita. Cuando llamás un método, Python lo busca primero en la subclase y luego hacia arriba. Con `super()` extendés lo heredado sin copiarlo. Usala cuando la subclase realmente es un caso de la base y puede reemplazarla. Si solo querés aprovechar una función de otra clase, suele convenir la composición.

**Ejemplo:** `class CargadorCSV(Cargador)` hereda la validación común e implementa su propia lectura.

**Cuidado:** Redefinir `__init__` y olvidar llamar a `super().__init__()`.

**Clases:** [Clase 010 — OOP básico, dataclasses, herencia](../../classes/parte-0-prerrequisitos/010-oop-basico-dataclasses-herencia/README.md)

**Términos asociados:** [Composición](c.md#t-composicion) · [Polimorfismo](p.md#t-polimorfismo) · [Clase](c.md#t-clase) · [Jerarquía de excepciones](j.md#t-jerarquiadeexcepciones)

**Contenidos asociados:** Clase mínima: `__init__` + atributos + métodos; `@dataclass(frozen=True)`; Herencia + `super()`; Composición > herencia; Métodos dunder; `dataclass` vs `NamedTuple` vs `TypedDict`

**Fuentes de la clase 010:**

- Ramalho, *Fluent Python* 2e — caps. 5, 11, 14.
- [`dataclasses` docs](https://docs.python.org/3.12/library/dataclasses.html)
- [Python Tutorial — Classes](https://docs.python.org/3.12/tutorial/classes.html)

<a id="t-hessianodiagonal"></a>

## Hessiano (diagonal)

Cuánto se curva la loss en la dirección de cada parámetro.

La pendiente no dice si el terreno se curva mucho o poco. El hessiano reúne las segundas derivadas, pero calcularlo completo es inviable en redes grandes, así que se aproxima solo su diagonal: un número de curvatura por parámetro. Con eso se puede dar un paso más chico donde la pérdida se curva mucho y más grande donde es plana. Sophia lo estima con el método de Hutchinson y lo usa como precondicionador.

**Cuidado:** La estimación cuesta cómputo extra, por eso suele actualizarse cada varios pasos y no en todos.

**Clases:** [Clase 114 — Optimizadores modernos: Lion, Sophia, Schedule-Free](../../classes/parte-2-deep-learning/114-optimizadores-modernos-lion-sophia/README.md)

**Términos asociados:** [Hessiano (`h`)](h.md#t-hessianoh) · [Paso adaptativo](p.md#t-pasoadaptativo) · [Optimizador](o.md#t-optimizador) · [Gradiente (`g`)](g.md#t-gradienteg)

**Fuentes de la clase 114:**

- Chen et al. (2023), *Symbolic Discovery of Optimization Algorithms (Lion)*, NeurIPS.
- Liu et al. (2023), *Sophia: A Scalable Stochastic Second-order Optimizer*.
- Defazio et al. (2024), *The Road Less Scheduled (Schedule-Free)*.
- [schedulefree](https://github.com/facebookresearch/schedule_free).

<a id="t-hessianoh"></a>

## Hessiano (`h`)

Cuánto se curva la pérdida en cada fila; pondera su corrección.

El hessiano es la segunda derivada de la pérdida respecto de la predicción: indica cuánto se curva en cada fila. XGBoost y librerías similares lo usan junto al gradiente para decidir cuánto corregir y evaluar cortes. El gradiente señala la dirección y el hessiano pondera el tamaño del paso según la curvatura. Además, restricciones como min_child_weight se basan en la suma de hessianos de una hoja. Importa especialmente si escribís una pérdida propia.

**Ejemplo:** Para la pérdida cuadrática con factor un medio, el hessiano vale uno en todas las filas.

**Cuidado:** Si definís una pérdida personalizada, un hessiano mal calculado puede volver inestable el entrenamiento.

**Clases:** [Clase 089 — XGBoost, LightGBM y CatBoost](../../classes/parte-1-machine-learning-clasico/089-xgboost-lightgbm-catboost/README.md)

**Términos asociados:** [Gradiente (`g`)](g.md#t-gradienteg) · [`learning_rate`](l.md#t-learningrate) · [Secuencial](s.md#t-secuencial) · [Hessiano (diagonal)](h.md#t-hessianodiagonal)

**Fuentes de la clase 089:**

- **XGBoost docs** — <https://xgboost.readthedocs.io/>
- **LightGBM docs** — <https://lightgbm.readthedocs.io/>
- **CatBoost docs** — <https://catboost.ai/docs/>
- Chen, T. & Guestrin, C. (2016). *XGBoost: A Scalable Tree Boosting System*. KDD. <https://arxiv.org/abs/1603.02754>
- Ke, G. et al. (2017). *LightGBM: A Highly Efficient Gradient Boosting Decision Tree*. NeurIPS.
- Prokhorenkova, L. et al. (2018). *CatBoost: unbiased boosting with categorical features*. NeurIPS. <https://arxiv.org/abs/1706.09516>
- Géron, A. *Hands-On Machine Learning*, **cap. 7** (Ensemble Learning — mención a XGBoost).

<a id="t-hibrido"></a>

## Híbrido

Sistema que combina dos o más recomendadores.

Combina recomendadores para compensar las debilidades de cada uno, típicamente el colaborativo y el de contenido. Se puede mezclar puntajes con pesos, cambiar de modelo según el caso, mostrar listas separadas, encadenar etapas o entrenar un modelo único que use ambas señales. Usalo cuando tenés interacciones y atributos útiles. Mirá resultados por segmento, porque un buen total puede dejar en cero a los ítems nuevos.

**Cuidado:** Antes de sumar puntajes, llevalos a una escala comparable.

**Clases:** [Clase 219 — Recomendadores híbridos](../../classes/parte-6-sistemas-de-recomendacion/219-recomendadores-hibridos/README.md)

**Términos asociados:** [CF](c.md#t-cf) · [CB](c.md#t-cb) · [Cascada](c.md#t-cascada) · [`α`](simbolos.md#t-`α`) · [Ítem frío](i.md#t-itemfrio)

**Contenidos asociados:** 7 patrones de Burke (2002); Weighted hybrid: `α × CF + (1-α) × CB`; Switching: cold-start triage; LightFM: hybrid aprendido; Tuning `α` por segmento; Two-tower modelo (concept)

**Fuentes de la clase 219:**

- Burke, R. *Hybrid Recommender Systems: Survey and Experiments* (UMUAI 2002) — los 7 patrones canónicos.
- Kula, M. *Metadata Embeddings for User and Item Cold-start Recommendations* (DLRS 2015) — LightFM paper.
- [LightFM docs](https://making.lyst.com/lightfm/docs/home.html).
- [TensorFlow Recommenders](https://www.tensorflow.org/recommenders) — two-tower moderno.
- Aggarwal **cap. 6** — *Ensemble-Based and Hybrid Recommender Systems*.

<a id="t-hiddenstateht"></a>

## Hidden state (`h_t`)

Lo que la celda muestra hacia afuera en cada paso.

En una LSTM, h_t es lo que la celda expone en cada paso: se obtiene filtrando el estado de memoria con la compuerta de salida. Es lo que reciben las capas siguientes y lo que participa en el cálculo del próximo paso. En Keras, con return_sequences obtenés el h_t de todos los pasos, necesario al apilar capas recurrentes; sin esa opción, solo recibís el último.

**Cuidado:** Al apilar LSTM sin return_sequences, la capa siguiente no recibe una secuencia y aparece un error de forma.

**Clases:** [Clase 137 — LSTM, GRU](../../classes/parte-2-deep-learning/137-lstm-gru/README.md)

**Términos asociados:** [Cell state (`c_t`)](c.md#t-cellstatect) · [Gate (compuerta)](g.md#t-gatecompuerta) · [Estado oculto (`h_t`)](e.md#t-estadoocultoht) · [Timestep (`t`)](t.md#t-timestept)

**Fuentes de la clase 137:**

- Géron, **cap. 15** — *Tackling Short-Term Memory Problems*.
- Hochreiter & Schmidhuber (1997), *Long Short-Term Memory*, Neural Computation.
- Cho et al. (2014), *Learning Phrase Representations using RNN Encoder–Decoder (GRU)*, EMNLP.
- Chung et al. (2014), *Empirical Evaluation of Gated Recurrent Neural Networks*.

<a id="t-hingeloss"></a>

## Hinge loss

Castigo cero fuera del margen correcto; crece al invadirlo.

Es la penalización con la que entrena un SVM de clasificación. Con etiquetas menos uno y uno, vale el máximo entre cero y uno menos la etiqueta por el puntaje: no cobra nada si el punto está del lado correcto y fuera del margen, y crece linealmente al invadirlo. Usala cuando te interesa la frontera más que las probabilidades. SGDClassifier la emplea por defecto para entrenar un SVM lineal.

**Clases:** [Clase 077 — SVM lineal](../../classes/parte-1-machine-learning-clasico/077-svm-lineal/README.md)

**Términos asociados:** [Margen](m.md#t-margen) · [`C`](c.md#t-c) · [`SGDClassifier`](s.md#t-sgdclassifier) · [Log-loss](l.md#t-logloss)

**Fuentes de la clase 077:**

- Géron, A. *Hands-On Machine Learning*, 3ra ed., **cap. 5 — "Support Vector Machines"**, sección *"Linear SVM Classification"*.
- scikit-learn user guide: [1.4. Support Vector Machines](https://scikit-learn.org/1.8/modules/svm.html).
- API: [`sklearn.svm.LinearSVC`](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.LinearSVC.html).

<a id="t-hiperparametro"></a>

## Hiperparámetro

Ajuste que se fija antes de entrenar, como `C` en un SVM.

Es un ajuste que definís antes de entrenar y que condiciona lo que el modelo puede aprender o cómo lo hace: la regularización `C` en un SVM, la tasa de aprendizaje o la cantidad de neuronas. Se diferencia de los parámetros, que el entrenamiento calcula. Su búsqueda se hace con validación, mediante grillas, muestreo aleatorio o herramientas como Optuna o Keras Tuner. Definí rangos razonables y un presupuesto de intentos.

**Ejemplo:** `SVC(C=1.0, gamma="scale")`

**Cuidado:** Buscar demasiado sobre la misma validación puede sobreajustar a ella.

**Clases:** [Clase 052 — Testing, validación, hyperparameter tuning, no free lunch theorem](../../classes/parte-1-machine-learning-clasico/052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem/README.md) · [Clase 057 — Fine-tuning: grid search y randomized search](../../classes/parte-1-machine-learning-clasico/057-fine-tuning-grid-search-randomized-search/README.md) · [Clase 070 — Gradient Descent: batch, stochastic, mini-batch](../../classes/parte-1-machine-learning-clasico/070-gradient-descent-batch-stochastic-mini-batch/README.md) · [Clase 105 — Keras Tuner (+ Optuna, Ray Tune)](../../classes/parte-2-deep-learning/105-keras-tuner/README.md)

**Términos asociados:** [Hyperparameter](h.md#t-hyperparameter) · [Candidato](c.md#t-candidato) · [Trial](t.md#t-trial) · [`RandomizedSearchCV(estimator, param_distributions, n_iter, cv, scoring)`](r.md#t-randomizedsearchcvestimatorparamdistributionsnitercvscoring)

**Contenidos asociados:** Train / validation / test split; `KFold` y `StratifiedKFold`; `cross_val_score` y `cross_validate`; `GridSearchCV` vs `RandomizedSearchCV`; Pipeline + CV (evitar leakage del scaler); No free lunch theorem

**Fuentes de la clase 052:**

- Géron, *Hands-On ML*, **cap. 2** — End-to-End ML Project (sección "Better Evaluation Using Cross-Validation").
- [sklearn — Cross-validation user guide](https://scikit-learn.org/1.8/modules/cross_validation.html)
- [sklearn — `TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
- [sklearn — `GridSearchCV` / `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/grid_search.html)
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
- Wolpert (1996), *The Lack of A Priori Distinctions Between Learning Algorithms*.

<a id="t-hiperplano"></a>

## Hiperplano

La frontera lineal: una recta en 2D, un plano en 3D.

Es la frontera que usa un clasificador lineal para separar el espacio en dos lados. Se define con un vector de pesos y un sesgo: los puntos donde la suma ponderada da cero. En dos dimensiones es una recta y en tres un plano. Pensá en él para entender SVM y regresión logística. Si las clases no pueden separarse así, necesitás transformar variables, usar un kernel o cambiar de modelo.

**Clases:** [Clase 077 — SVM lineal](../../classes/parte-1-machine-learning-clasico/077-svm-lineal/README.md)

**Términos asociados:** [`f(x) = w·x + b`](f.md#t-fxwxb) · [Margen](m.md#t-margen) · [Kernel trick](k.md#t-kerneltrick) · [Decision boundary axis-aligned](d.md#t-decisionboundaryaxisaligned)

**Fuentes de la clase 077:**

- Géron, A. *Hands-On Machine Learning*, 3ra ed., **cap. 5 — "Support Vector Machines"**, sección *"Linear SVM Classification"*.
- scikit-learn user guide: [1.4. Support Vector Machines](https://scikit-learn.org/1.8/modules/svm.html).
- API: [`sklearn.svm.LinearSVC`](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.LinearSVC.html).

<a id="t-hipotesislineal"></a>

## Hipótesis lineal

Predicción $\hat{y} = \theta_0 + \theta_1 x_1 + \dots + \theta_n x_n = \theta^T x$ (agregando $x_0 = 1$ para absorber el bias). En forma matricial sobre todo el dataset: $\hat{y} = X\theta$, donde $X$ tiene shape $(m, n+1)$.

Es la forma que la regresión lineal supone para la relación: la predicción es una suma de las variables, cada una multiplicada por un peso, más un término independiente. Entrenar consiste en encontrar esos números. Usala como modelo base cuando buscás algo rápido e interpretable. La linealidad es respecto de los parámetros, así que podés capturar curvas agregando transformaciones de las variables. Revisá los residuos para detectar patrones que no captura.

**Clases:** [Clase 069 — Regresión lineal: ecuación normal vs gradient descent](../../classes/parte-1-machine-learning-clasico/069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md)

**Términos asociados:** [Coeficiente](c.md#t-coeficiente) · [Intercepto (`θ₀`)](i.md#t-intercepto) · [Matriz de diseño (`X`)](m.md#t-matrizdedisenox) · [`PolynomialFeatures`](p.md#t-polynomialfeatures)

**Contenidos asociados:** Hipótesis lineal y notación vectorial; MSE como función de costo; Ecuación normal (forma cerrada); Pseudoinversa SVD; Gradient descent (intuición); Complejidad computacional

**Fuentes de la clase 069:**

- Géron, **cap. 4** § *Linear Regression*, *The Normal Equation*, *Computational Complexity*.
- [sklearn LinearRegression](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LinearRegression.html)
- [NumPy `linalg.pinv`](https://numpy.org/doc/2.4/reference/generated/numpy.linalg.pinv.html)
- [Wikipedia — Moore-Penrose pseudoinverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse)

<a id="t-histogram"></a>

## Histogram

Distribución de UNA continua. Bins importan: pocos esconden estructura, muchos generan ruido. `bins='auto'` toma el ancho menor entre las reglas de Sturges y Freedman-Diaconis (buen default).

Agrupa los valores de una variable numérica en intervalos y dibuja cuántos caen en cada uno. Revela centro, dispersión, asimetría, varios picos o valores extraños. La cantidad de intervalos cambia la impresión visual, así que conviene probar más de una. Para comparar grupos de distinto tamaño, mostrá densidades y usá los mismos límites. En matplotlib se crea con hist. Decidí siempre según lo que quieras comunicar.

**Ejemplo:** Ver si los tiempos de respuesta tienen una cola larga.

**Cuidado:** No es un gráfico de barras de categorías: sus intervalos son contiguos y ordenados.

**Clases:** [Clase 036 — Matplotlib: line, scatter, bar, histogram, boxplot](../../classes/parte-0-prerrequisitos/036-matplotlib-line-scatter-bar-histogram-boxplot/README.md)

**Términos asociados:** [Bin](b.md#t-bin) · [Distribución](d.md#t-distribucion) · [Boxplot](b.md#t-boxplot) · [KDE](k.md#t-kde)

**Contenidos asociados:** Line: tendencias y series temporales; Scatter: relación entre dos variables; Bar y barh: categóricas; Histogram: distribución de una continua; Boxplot: distribución resumida + outliers; Errorbar y fill_between

**Fuentes de la clase 036:**

- VanderPlas, **cap. 4** §§ 4.2-4.5.
- [matplotlib gallery](https://matplotlib.org/3.10.8/gallery/index.html)

<a id="t-histograma"></a>

## Histograma

Agrupar los valores de una columna en cajones para probar menos cortes.

En las librerías de boosting, el histograma agrupa los valores de cada columna numérica en una cantidad limitada de cajones. En lugar de evaluar un corte entre cada par de valores distintos, el algoritmo acumula gradientes por cajón y prueba solo los límites entre ellos. Eso reduce mucho el tiempo y la memoria con una pérdida de precisión generalmente pequeña. Es especialmente útil con datasets grandes; lo usan LightGBM, XGBoost en modo hist y HistGradientBoosting.

**Cuidado:** Muy pocos cajones pueden ocultar umbrales importantes. No lo confundas con el gráfico de histograma.

**Clases:** [Clase 089 — XGBoost, LightGBM y CatBoost](../../classes/parte-1-machine-learning-clasico/089-xgboost-lightgbm-catboost/README.md)

**Términos asociados:** [Leaf-wise](l.md#t-leafwise) · [Level-wise](l.md#t-levelwise) · [Árbol simétrico](a.md#t-arbolsimetrico) · [Histogram](h.md#t-histogram)

**Fuentes de la clase 089:**

- **XGBoost docs** — <https://xgboost.readthedocs.io/>
- **LightGBM docs** — <https://lightgbm.readthedocs.io/>
- **CatBoost docs** — <https://catboost.ai/docs/>
- Chen, T. & Guestrin, C. (2016). *XGBoost: A Scalable Tree Boosting System*. KDD. <https://arxiv.org/abs/1603.02754>
- Ke, G. et al. (2017). *LightGBM: A Highly Efficient Gradient Boosting Decision Tree*. NeurIPS.
- Prokhorenkova, L. et al. (2018). *CatBoost: unbiased boosting with categorical features*. NeurIPS. <https://arxiv.org/abs/1706.09516>
- Géron, A. *Hands-On Machine Learning*, **cap. 7** (Ensemble Learning — mención a XGBoost).

<a id="t-hitrate10"></a>

## Hit rate@10

Fracción de usuarios cuyo ítem escondido aparece en su top-10.

Mide de forma simple si un recomendador logra recuperar algo que interesó. Se esconde una interacción por usuario, se genera una lista de diez y se cuenta la fracción de usuarios cuyo ítem escondido aparece en ella. Es fácil de explicar, pero no distingue si quedó primero o décimo; para eso están NDCG o MAP. Con un solo ítem relevante coincide con recall en diez.

**Cuidado:** El ítem escondido no puede estar en entrenamiento, y con datos fechados conviene separar por tiempo.

**Clases:** [Clase 216 — Filtrado colaborativo: user-based e item-based](../../classes/parte-6-sistemas-de-recomendacion/216-filtrado-colaborativo-user-based-e-item-based/README.md)

**Términos asociados:** [Top-N](t.md#t-topn) · [Recall@k](r.md#t-recallk) · [NDCG](n.md#t-ndcg) · [AP / MAP](a.md#t-apmap) · [`@k`](simbolos.md#t-k)

**Contenidos asociados:** Matriz usuario-item: dense vs sparse; Similitud coseno, Pearson, Jaccard; User-based kNN; Item-based kNN; Implicit vs explicit feedback; Mean centering

**Fuentes de la clase 216:**

- Aggarwal, C. *Recommender Systems: The Textbook* (Springer, 2016), **cap. 2** — *Neighborhood-Based Collaborative Filtering*.
- Linden, G., Smith, B., York, J. *Amazon.com Recommendations: Item-to-Item Collaborative Filtering* (IEEE Internet Computing, 2003) — el paper fundacional.
- [MovieLens datasets](https://grouplens.org/datasets/movielens/).
- [`sklearn.metrics.pairwise.cosine_similarity`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html) — con `dense_output=False` para sparse.
- *Programming Collective Intelligence* (Segaran, 2007) — introducción accesible.

<a id="t-hmcnuts"></a>

## HMC / NUTS

Muestreadores que usan el gradiente para moverse lejos.

Son muestreadores que evitan el paseo lento y al azar de Metropolis. Hamiltonian Monte Carlo trata la posición como una partícula: le da una velocidad aleatoria y simula su trayectoria usando el gradiente del posterior, así propone puntos lejanos con buena probabilidad de aceptación. NUTS es una variante que decide sola cuándo cortar la trayectoria, y PyMC la usa por defecto en parámetros continuos. Requieren gradientes, por lo que no se aplican directamente a variables discretas.

**Cuidado:** Si la trayectoria se vuelve numéricamente inestable aparecen divergencias.

**Clases:** [Clase 193 — Stack bayesiano moderno: PyMC v5, NumPyro, ArviZ](../../classes/parte-3-estadistica-inferencial/193-pymc-v5-numpyro-arviz-stack-bayesiano/README.md)

**Términos asociados:** [MCMC](m.md#t-mcmc) · [Divergencia](d.md#t-divergencia) · [Gradiente](g.md#t-gradiente) · [Embudo](e.md#t-embudo)

**Fuentes de la clase 193:**

- Salvatier, Wiecki & Fonnesbeck (2016), *PyMC3* — original paper.
- Phan, Pradhan & Jankowiak (2019), *NumPyro*.
- Vehtari et al. (2017), *Practical Bayesian model evaluation using leave-one-out cross-validation and WAIC*.
- McElreath (2020), *Statistical Rethinking* — best book intro bayesiano.

<a id="t-hoja"></a>

## Hoja

Nodo final: ya no pregunta, responde.

Es el final de un camino dentro del árbol: cuando una fila llega ahí, no hay más preguntas y el modelo responde. Resuelve cómo convertir una partición del espacio en una predicción. La respuesta se calcula con las filas de entrenamiento que cayeron en esa hoja: la clase más repetida si clasificás, el promedio si hacés regresión. La cantidad de hojas indica cuántas respuestas distintas puede dar el árbol, por eso limitarla es una manera práctica de frenar la complejidad.

**Cuidado:** Todas las filas que caen en la misma hoja reciben la misma predicción, aunque sean bastante distintas entre sí.

**Clases:** [Clase 080 — Árboles de decisión: entrenamiento, visualización, CART](../../classes/parte-1-machine-learning-clasico/080-arboles-de-decision-entrenamiento-visualizacion-cart/README.md) · [Clase 122 — PyTorch fundamentos: tensores, autograd, nn.Module](../../classes/parte-2-deep-learning/122-pytorch-fundamentos-tensores-autograd/README.md)

**Términos asociados:** [Hoja (leaf)](h.md#t-hojaleaf) · [Nodo](n.md#t-nodo) · [Hoja de regresión](h.md#t-hojaderegresion) · [`max_leaf_nodes`](m.md#t-maxleafnodes)

**Contenidos asociados:** `DecisionTreeClassifier` API; Algoritmo CART; Criterio Gini vs Entropy; Visualización: `plot_tree` y Graphviz; Interpretación de nodos; Decision boundary axis-aligned

**Fuentes de la clase 080:**

- Géron, **cap. 6** — *Decision Trees*, secciones *Training and Visualizing* y *Making Predictions*.
- [sklearn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [`DecisionTreeClassifier` API](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeClassifier.html)
- [Graphviz](https://graphviz.org/) — para `export_graphviz` + `dot`.

<a id="t-hojaleaf"></a>

## Hoja (leaf)

Nodo terminal, sin hijos. Predice la **clase mayoritaria** de las muestras de entrenamiento que cayeron en él. La probabilidad estimada es la proporción de cada clase en la hoja.

La hoja es el lugar donde el árbol deja de preguntar y entrega una respuesta. En clasificación predice la clase más frecuente entre las muestras de entrenamiento que llegaron hasta ella, y usa la proporción de cada clase como probabilidad estimada. En regresión responde con el promedio. Mirá las hojas cuando quieras entender qué tan respaldada está una predicción: una hoja con muchas muestras ofrece una estimación más estable que una con apenas unas pocas.

**Cuidado:** Una hoja pura con muy pocas muestras devuelve probabilidad uno, pero esa certeza es engañosa.

**Clases:** [Clase 080 — Árboles de decisión: entrenamiento, visualización, CART](../../classes/parte-1-machine-learning-clasico/080-arboles-de-decision-entrenamiento-visualizacion-cart/README.md)

**Términos asociados:** [Nodo](n.md#t-nodo) · [Hoja de regresión](h.md#t-hojaderegresion) · [`min_samples_leaf`](m.md#t-minsamplesleaf) · [Impureza](i.md#t-impureza)

**Contenidos asociados:** `DecisionTreeClassifier` API; Algoritmo CART; Criterio Gini vs Entropy; Visualización: `plot_tree` y Graphviz; Interpretación de nodos; Decision boundary axis-aligned

**Fuentes de la clase 080:**

- Géron, **cap. 6** — *Decision Trees*, secciones *Training and Visualizing* y *Making Predictions*.
- [sklearn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [`DecisionTreeClassifier` API](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeClassifier.html)
- [Graphviz](https://graphviz.org/) — para `export_graphviz` + `dot`.

<a id="t-hojaderegresion"></a>

## Hoja de regresión

Responde con el promedio de sus filas de entrenamiento.

Es la forma en que un árbol produce números. Cuando una fila llega a una hoja, el modelo responde con el promedio del valor objetivo de las filas de entrenamiento que terminaron allí. El árbol elige sus cortes para que esos grupos tengan valores parecidos, de modo que el promedio los represente bien. Es útil para captar relaciones no lineales sin transformar columnas, aunque la predicción cambia a saltos y no de forma continua.

**Ejemplo:** Si en una hoja quedaron los valores 10, 12 y 14, predice 12.

**Cuidado:** Con hojas muy chicas el promedio sigue al ruido; subí min_samples_leaf para estabilizarlo.

**Clases:** [Clase 082 — Regresión con árboles](../../classes/parte-1-machine-learning-clasico/082-regresion-con-arboles/README.md)

**Términos asociados:** [MSE de un nodo](m.md#t-msedeunnodo) · [Función escalonada](f.md#t-funcionescalonada) · [Extrapolar](e.md#t-extrapolar) · [`min_samples_leaf`](m.md#t-minsamplesleaf)

**Fuentes de la clase 082:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow*, 3ra ed., **cap. 6 — sección "Regression"**.
- scikit-learn: [`DecisionTreeRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeRegressor.html).
- scikit-learn user guide: [Decision Trees — Regression](https://scikit-learn.org/1.8/modules/tree.html#regression).

<a id="t-holdout"></a>

## Hold-out

Una sola partición train/val. Rápido pero ruidoso — con datasets chicos la métrica depende mucho de qué muestras cayeron en val.

Es la validación más simple: apartar una porción de los datos una sola vez y medir allí. Es barata y fácil de entender, adecuada cuando hay muchos datos o entrenar es muy costoso. Con conjuntos chicos, el resultado puede cambiar bastante según qué filas quedaron fuera. Si notás esa inestabilidad al variar la semilla, usá validación cruzada. En series temporales, apartá el tramo final en lugar de mezclar.

**Ejemplo:** `train_test_split(X, y, test_size=0.2, random_state=42)`

**Cuidado:** Fijar la semilla hace repetible el resultado, no más preciso.

**Clases:** [Clase 052 — Testing, validación, hyperparameter tuning, no free lunch theorem](../../classes/parte-1-machine-learning-clasico/052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem/README.md)

**Términos asociados:** [Validación](v.md#t-validacion) · [Cross-validation (CV)](c.md#t-crossvalidationcv) · [Train / validation / test split](t.md#t-trainvalidationtestsplit)

**Contenidos asociados:** Train / validation / test split; `KFold` y `StratifiedKFold`; `cross_val_score` y `cross_validate`; `GridSearchCV` vs `RandomizedSearchCV`; Pipeline + CV (evitar leakage del scaler); No free lunch theorem

**Fuentes de la clase 052:**

- Géron, *Hands-On ML*, **cap. 2** — End-to-End ML Project (sección "Better Evaluation Using Cross-Validation").
- [sklearn — Cross-validation user guide](https://scikit-learn.org/1.8/modules/cross_validation.html)
- [sklearn — `TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
- [sklearn — `GridSearchCV` / `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/grid_search.html)
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
- Wolpert (1996), *The Lack of A Priori Distinctions Between Learning Algorithms*.

<a id="t-hook"></a>

## Hook

Un momento del entrenamiento donde se ejecuta tu código.

Un hook es un punto previsto del entrenamiento donde podés ejecutar tu propio código, por ejemplo al terminar una época o un lote. Resuelve la necesidad de agregar registro, guardado o reglas de parada sin reescribir el bucle. En Keras se implementa con callbacks y sus métodos, como on_epoch_end. Usá los existentes cuando alcancen y escribí uno propio para comportamientos específicos.

**Ejemplo:** Un callback que al final de cada época registra la tasa de aprendizaje usa un hook.

**Cuidado:** Una operación lenta dentro de un hook por lote puede frenar mucho el entrenamiento.

**Clases:** [Clase 104 — Callbacks, TensorBoard, guardar/restaurar modelos](../../classes/parte-2-deep-learning/104-callbacks-tensorboard-guardar-restaurar-modelos/README.md) · [Clase 123 — PyTorch Lightning: Trainer, callbacks, distributed](../../classes/parte-2-deep-learning/123-pytorch-lightning-trainer-distribuido/README.md)

**Términos asociados:** [Patience](p.md#t-patience) · [Checkpoint](c.md#t-checkpoint) · [Callback](c.md#t-callback) · [`train_step`](t.md#t-trainstep)

**Fuentes de la clase 104:**

- Géron, **cap. 10** — *Using Callbacks* y *Using TensorBoard*.
- [Keras callbacks](https://keras.io/api/callbacks/).
- [TensorBoard quickstart](https://www.tensorflow.org/tensorboard/get_started).

<a id="t-horizonte"></a>

## Horizonte

Cuántos pasos hacia adelante querés predecir.

Es la distancia hacia el futuro que querés predecir, medida en pasos de la serie. Define el problema: qué datos estarán disponibles, cómo armar el objetivo y cómo evaluar. Predecir el paso siguiente suele ser distinto de predecir varias semanas, porque la incertidumbre tiende a crecer con la distancia. Fijalo según la decisión que se tomará con el pronóstico, y validá usando el mismo horizonte que tendrás en producción.

**Ejemplo:** Si hay que reponer con una semana de anticipación, el horizonte debe cubrir ese plazo.

**Cuidado:** Usar lags más cortos que el horizonte puede exigir valores que todavía no conocés.

**Clases:** [Clase 053 — Validación temporal: TimeSeriesSplit, walk-forward, blocking](../../classes/parte-1-machine-learning-clasico/053-validacion-temporal-timeseries-walk-forward/README.md) · [Clase 230 — Capstone 2: NLP o series de tiempo end-to-end](../../classes/parte-8-capstones/230-capstone-2-nlp-o-series-de-tiempo-end-to-end/README.md)

**Términos asociados:** [Serie temporal](s.md#t-serietemporal) · [Walk-forward](w.md#t-walkforward) · [Gap](g.md#t-gap) · [Lag](l.md#t-lag)

**Fuentes de la clase 053:**

- Bergmeir & Benítez (2012), *On the use of cross-validation for time series predictor evaluation*.
- López de Prado (2018), *Advances in Financial Machine Learning*, cap. 7.
- [`sklearn.model_selection.TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html).
- Hyndman & Athanasopoulos, *Forecasting: Principles and Practice*.

<a id="t-horizonteh"></a>

## Horizonte (`H`)

Cuántos pasos futuros predice.

Es cuántos pasos hacia adelante querés predecir. Podés producir todos de una vez, con una salida de tamaño H, o predecir de a uno y reutilizar la predicción como entrada. La segunda opción es flexible pero acumula errores. En general, cuanto más lejos predecís, mayor es la incertidumbre. Definilo según la decisión que se va a tomar y reportá el error por horizonte, no solo el promedio.

**Cuidado:** Evaluar solo a un paso no dice cómo se comporta el modelo a plazos largos.

**Clases:** [Clase 136 — Forecasting de series con RNN](../../classes/parte-2-deep-learning/136-forecasting-de-series-con-rnn/README.md)

**Términos asociados:** [Lookback (`L`)](l.md#t-lookbackl) · [Forecasting](f.md#t-forecasting) · [Horizonte](h.md#t-horizonte) · [Teacher forcing](t.md#t-teacherforcing)

**Fuentes de la clase 136:**

- Géron, **cap. 15** — *Forecasting a Time Series*.
- Hyndman & Athanasopoulos (2021), *Forecasting: Principles and Practice* (libro gratuito).
- Lim et al. (2021), *Temporal Fusion Transformers*, IJF.
- Nie et al. (2023), *PatchTST*, ICLR.

<a id="t-host"></a>

## Host

La aplicación que usa el LLM (un chat o un editor).

En MCP es la aplicación que la persona usa y que incorpora el LLM, como un chat de escritorio o un editor de código. Resuelve la coordinación: crea los clientes que se conectan a cada server, decide qué capacidades se le muestran al modelo, pide confirmación al usuario y maneja la conversación. Pensá en él cuando definís dónde viven los permisos y los controles, porque el modelo propone acciones pero es el software el que decide si se ejecutan.

**Cuidado:** No lo confundas con el server: el host consume capacidades, no las publica.

**Clases:** [Clase 153 — MCP (Model Context Protocol): herramientas y datos para LLMs](../../classes/parte-2-deep-learning/153-mcp-model-context-protocol/README.md)

**Términos asociados:** [Client](c.md#t-client) · [Server](s.md#t-server) · [Tool](t.md#t-tool) · [JSON-RPC](j.md#t-jsonrpc)

**Fuentes de la clase 153:**

- [MCP spec](https://modelcontextprotocol.io/).
- [MCP servers official repo](https://github.com/modelcontextprotocol/servers).
- [fastmcp](https://github.com/jlowin/fastmcp).
- Anthropic blog (Nov 2024), *Introducing the Model Context Protocol*.

<a id="t-hpa"></a>

## HPA

Ajusta la cantidad de pods según una métrica.

El autoescalador horizontal ajusta la cantidad de réplicas según la carga. Compara una métrica, como el uso de CPU, con su objetivo y calcula las réplicas deseadas multiplicando las actuales por esa razón y redondeando hacia arriba, dentro de un mínimo y un máximo. Ignora desvíos pequeños y espera antes de achicar. Usalo con tráfico variable; necesita métricas disponibles y requests definidos.

**Ejemplo:** Con 3 pods al 90% de CPU y objetivo de 50%, pide 6.

**Cuidado:** Los pods nuevos tardan en estar listos, así que no absorbe picos instantáneos.

**Clases:** [Clase 200 — Kubernetes para servir modelos a escala](../../classes/parte-4-mlops/200-kubernetes-para-servir-modelos-a-escala/README.md)

**Términos asociados:** [`requests` / `limits`](r.md#t-requestslimits) · [Pod](p.md#t-pod) · [Service](s.md#t-service) · [Réplica](r.md#t-replica)

**Contenidos asociados:** Pod, Deployment, ReplicaSet, Service; Probes (liveness, readiness, startup); Resources: requests vs limits; HPA: CPU + custom metrics (latency, queue depth); Rolling update + rollback; Ingress + service mesh (mention)

**Fuentes de la clase 200:**

- Burns et al. *Kubernetes: Up and Running* (3ª ed., O'Reilly, 2022).
- [Kubernetes docs](https://kubernetes.io/docs/concepts/) — *Workloads*, *Services*, *Scheduling, Preemption and Eviction*.
- [Probes guide](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/) — patrones correctos.
- [Horizontal Pod Autoscaler walkthrough](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/).
- [Kind quickstart](https://kind.sigs.k8s.io/docs/user/quick-start/) — cluster local en segundos.

<a id="t-html"></a>

## HTML

El texto con etiquetas que describe una página.

Es el lenguaje de marcado que describe la estructura de una página mediante etiquetas anidadas, con atributos como clase, identificador o enlace. Para el scraping es la materia prima: los datos están en el texto o en atributos de esas etiquetas. Inspeccionar el código en el navegador te muestra qué buscar. No está pensado como formato de intercambio de datos, así que la extracción depende del diseño; si existe una API, usala.

**Ejemplo:** `<span class="precio">texto</span>` se localiza con el selector `.precio`.

**Cuidado:** El HTML real suele tener errores; usá un parser tolerante en lugar de expresiones regulares.

**Clases:** [Clase 048 — Web scraping con BeautifulSoup](../../classes/parte-0-prerrequisitos/048-web-scraping-con-beautifulsoup/README.md)

**Términos asociados:** [Parser](p.md#t-parser) · [DOM (Document Object Model)](d.md#t-domdocumentobjectmodel) · [Selector CSS](s.md#t-selectorcss) · [JS rendering](j.md#t-jsrendering)

**Contenidos asociados:** HTTP → HTML → parser tree; BeautifulSoup: find vs select; Extracción de texto y atributos; Páginas dinámicas (JS) — `requests` no las renderiza; robots.txt — qué dice y por qué respetar; Ética: ToS, rate limiting, datos personales

**Fuentes de la clase 048:**

- Mitchell, *Web Scraping with Python* 2e, caps. 1-3.
- [BeautifulSoup docs](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [quotes.toscrape.com](https://quotes.toscrape.com/) (sitio para practicar)
- [Google — robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

<a id="t-hub"></a>

## Hub

Un punto que aparece como vecino de muchísimos otros.

Un hub es un punto que figura entre los vecinos más cercanos de una gran cantidad de otros puntos. Suele aparecer en alta dimensión, a menudo entre los puntos próximos al centro de la distribución. Importa porque en kNN o en búsqueda por similitud ese único punto puede influir en muchísimas respuestas, incluso si es poco representativo o está mal etiquetado. Detectalo contando las apariciones de cada punto en las listas de vecinos y revisá los más repetidos.

**Ejemplo:** En un buscador por similitud, un mismo documento que aparece para consultas muy distintas podría ser un hub.

**Cuidado:** No lo confundas con un centroide, que es un promedio calculado y no necesariamente una fila real.

**Clases:** [Clase 091 — La maldición de la dimensionalidad](../../classes/parte-1-machine-learning-clasico/091-maldicion-de-la-dimensionalidad/README.md) · [Clase 145 — Hugging Face Transformers (uso práctico)](../../classes/parte-2-deep-learning/145-hugging-face-transformers-uso-practico/README.md)

**Términos asociados:** [Hubness](h.md#t-hubness) · [Vecino más cercano](v.md#t-vecinomascercano) · [Centroide](c.md#t-centroide) · [Maldición de la dimensionalidad](m.md#t-maldiciondeladimensionalidad)

**Contenidos asociados:** Intuición geométrica: hipercubo y volumen del borde; Sparsity exponencial; Concentración de la medida; Distancia euclidiana pierde sentido; Hubness; Manifold hypothesis; Implicaciones prácticas para ML

**Fuentes de la clase 091:**

- Géron, **cap. 8** § *The Curse of Dimensionality* y § *Main Approaches for Dimensionality Reduction*.
- Bellman, R. (1961). *Adaptive Control Processes: A Guided Tour* — origen del término.
- Beyer, K. et al. (1999). *When Is "Nearest Neighbor" Meaningful?* — paper clásico sobre concentración de distancias.
- Radovanović, M. (2010). *Hubs in space: Popular nearest neighbors in high-dimensional data* — fenómeno de hubness.
- [scikit-learn — Manifold learning](https://scikit-learn.org/1.8/modules/manifold.html)

<a id="t-hubness"></a>

## Hubness

Fenómeno por el cual, en alta dimensión, ciertos puntos aparecen entre los `k` vecinos más cercanos de muchísimos otros (hubs), mientras otros nunca son vecinos de nadie (anti-hubs). Rompe el supuesto de simetría que asume kNN.

El hubness aparece cuando, en espacios de alta dimensión, unos pocos puntos resultan vecinos cercanos de muchísimos otros y otros casi nunca de ninguno. Esos puntos centrales influyen desproporcionadamente en kNN, sistemas de recomendación o búsquedas por similitud. Podés detectarlo contando cuántas veces cada punto aparece entre los k vecinos de los demás. Si la distribución está muy sesgada, probá reducir dimensiones, otra métrica o correcciones basadas en vecindad mutua.

**Cuidado:** Un hub no es necesariamente un representante útil ni un dato correcto.

**Clases:** [Clase 091 — La maldición de la dimensionalidad](../../classes/parte-1-machine-learning-clasico/091-maldicion-de-la-dimensionalidad/README.md)

**Términos asociados:** [Hub](h.md#t-hub) · [Vecino más cercano](v.md#t-vecinomascercano) · [Concentración de la medida](c.md#t-concentraciondelamedida) · [Maldición de la dimensionalidad](m.md#t-maldiciondeladimensionalidad)

**Contenidos asociados:** Intuición geométrica: hipercubo y volumen del borde; Sparsity exponencial; Concentración de la medida; Distancia euclidiana pierde sentido; Hubness; Manifold hypothesis; Implicaciones prácticas para ML

**Fuentes de la clase 091:**

- Géron, **cap. 8** § *The Curse of Dimensionality* y § *Main Approaches for Dimensionality Reduction*.
- Bellman, R. (1961). *Adaptive Control Processes: A Guided Tour* — origen del término.
- Beyer, K. et al. (1999). *When Is "Nearest Neighbor" Meaningful?* — paper clásico sobre concentración de distancias.
- Radovanović, M. (2010). *Hubs in space: Popular nearest neighbors in high-dimensional data* — fenómeno de hubness.
- [scikit-learn — Manifold learning](https://scikit-learn.org/1.8/modules/manifold.html)

<a id="t-hue"></a>

## `hue`

Columna que decide el color.

Es el parámetro de seaborn para distinguir grupos dentro de un mismo gráfico. Le das el nombre de una columna y cada valor recibe un color, con su leyenda automática, sin que tengas que filtrar el DataFrame ni dibujar en un bucle. Usalo cuando querés comparar cómo cambia una distribución o una relación entre categorías, por ejemplo entre especies. Si la columna es numérica, seaborn usa un degradado en vez de colores separados. Funciona mejor con pocos grupos; cuando hay muchos, separalos en paneles.

**Ejemplo:** `sns.histplot(df, x="masa", hue="especie", element="step")`

**Cuidado:** Demasiados colores se confunden, y algunas paletas no se distinguen para personas con daltonismo.

**Clases:** [Clase 041 — Seaborn: distribuciones, relaciones, categóricas, facetas](../../classes/parte-0-prerrequisitos/041-seaborn-distribuciones-relaciones-categoricas-facetas/README.md)

**Términos asociados:** [`hue`, `style`, `size`](h.md#t-huestylesize) · [Faceta](f.md#t-faceta) · [`pairplot`](p.md#t-pairplot)

**Contenidos asociados:** seaborn vs matplotlib; Figure-level (`displot`, `relplot`, `catplot`) vs axes-level (`histplot`, `scatterplot`, `boxplot`); `hue`, `style`, `size`; Facetas con `col`, `row`; `pairplot` para EDA; Themes y paletas

**Fuentes de la clase 041:**

- VanderPlas, **cap. 4** § 4.13.
- [seaborn user guide](https://seaborn.pydata.org/tutorial.html)
- Waskom, [seaborn paper (JOSS, 2021)](https://joss.theoj.org/papers/10.21105/joss.03021)

<a id="t-huestylesize"></a>

## `hue`, `style`, `size`

Codifican dimensiones extra: **`hue`** (color por categoría), **`style`** (marker por categoría), **`size`** (tamaño por valor continuo).

Sirven para meter más de dos variables en un mismo gráfico sin crear otra figura. En seaborn pasás el nombre de una columna y la librería arma sola la asignación visual y la leyenda: `hue` cambia el color, `style` cambia el marcador o el trazo y `size` cambia el tamaño. Usalos cuando querés ver si una relación se comporta distinto según un grupo o crece con una tercera magnitud. Empezá por `hue`, que es lo que más rápido se lee, y sumá los otros solo si agregan información. Si los grupos son muchos, suele funcionar mejor separar en facetas.

**Ejemplo:** `sns.scatterplot(df, x="aleta", y="masa", hue="especie", style="sexo")`

**Cuidado:** Combinar las tres codificaciones a la vez suele volver ilegible el gráfico.

**Clases:** [Clase 041 — Seaborn: distribuciones, relaciones, categóricas, facetas](../../classes/parte-0-prerrequisitos/041-seaborn-distribuciones-relaciones-categoricas-facetas/README.md)

**Términos asociados:** [`hue`](h.md#t-hue) · [Faceta](f.md#t-faceta) · [`pairplot`](p.md#t-pairplot) · [Faceta (col/row)](f.md#t-facetacolrow)

**Contenidos asociados:** seaborn vs matplotlib; Figure-level (`displot`, `relplot`, `catplot`) vs axes-level (`histplot`, `scatterplot`, `boxplot`); `hue`, `style`, `size`; Facetas con `col`, `row`; `pairplot` para EDA; Themes y paletas

**Fuentes de la clase 041:**

- VanderPlas, **cap. 4** § 4.13.
- [seaborn user guide](https://seaborn.pydata.org/tutorial.html)
- Waskom, [seaborn paper (JOSS, 2021)](https://joss.theoj.org/papers/10.21105/joss.03021)

<a id="t-huerfano"></a>

## Huérfano

Fila sin pareja en la otra tabla.

Es una fila cuya clave no encuentra correspondencia en la otra tabla. Puede deberse a datos borrados, cargas incompletas o diferencias de formato. Según el tipo de unión, se descarta o aparece con faltantes. Detectarlos temprano evita totales que no cierran. Una unión externa con indicator, o un filtro con isin, permite listarlos para investigar la causa. Registrá cuántos hay para decidir con criterio.

**Ejemplo:** Un pedido que apunta a un identificador de cliente inexistente.

**Cuidado:** Un inner join los elimina sin avisar, y los totales pueden bajar sin que lo notes.

**Clases:** [Clase 027 — Pandas: concat, merge, join](../../classes/parte-0-prerrequisitos/027-pandas-concat-merge-join/README.md)

**Términos asociados:** [`indicator=True`](i.md#t-indicatortrue) · [INNER JOIN](i.md#t-innerjoin) · [OUTER JOIN](o.md#t-outerjoin) · [Clave foránea (`cliente_id`)](c.md#t-claveforaneaclienteid)

**Contenidos asociados:** `concat` axis=0 (filas) vs axis=1 (columnas); `merge` how='inner'/'left'/'right'/'outer'; `on` vs `left_on`/`right_on`; `validate` para evitar duplicación; `indicator=True` para auditar; `df.join` por index

**Fuentes de la clase 027:**

- VanderPlas, **cap. 3** §§ 3.7-3.8.
- [pandas Merge user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/merging.html)

<a id="t-hyperparameter"></a>

## Hyperparameter

Configuración del modelo que **no se aprende del data** (ej. `max_depth`, `C`, `learning_rate`). Se tunea en validation, nunca en test.

Es una configuración que elegís antes del ajuste y que gobierna cómo aprende el modelo o cuán complejo puede ser, como la profundidad de un árbol o la tasa de aprendizaje. No se obtiene del ajuste normal de parámetros. Se selecciona probando valores y comparando en validación o validación cruzada. Empezá con los valores por defecto como referencia y ajustá primero los que más influyen en tu modelo.

**Ejemplo:** `RandomForestRegressor(max_depth=8)`

**Cuidado:** Elegirlos mirando el test contamina la evaluación final.

**Clases:** [Clase 052 — Testing, validación, hyperparameter tuning, no free lunch theorem](../../classes/parte-1-machine-learning-clasico/052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem/README.md)

**Términos asociados:** [Hiperparámetro](h.md#t-hiperparametro) · [Validación](v.md#t-validacion) · [`GridSearchCV(estimator, param_grid, cv, scoring, n_jobs)`](g.md#t-gridsearchcvestimatorparamgridcvscoringnjobs) · [Validation curve](v.md#t-validationcurve)

**Contenidos asociados:** Train / validation / test split; `KFold` y `StratifiedKFold`; `cross_val_score` y `cross_validate`; `GridSearchCV` vs `RandomizedSearchCV`; Pipeline + CV (evitar leakage del scaler); No free lunch theorem

**Fuentes de la clase 052:**

- Géron, *Hands-On ML*, **cap. 2** — End-to-End ML Project (sección "Better Evaluation Using Cross-Validation").
- [sklearn — Cross-validation user guide](https://scikit-learn.org/1.8/modules/cross_validation.html)
- [sklearn — `TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
- [sklearn — `GridSearchCV` / `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/grid_search.html)
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
- Wolpert (1996), *The Lack of A Priori Distinctions Between Learning Algorithms*.

<a id="t-h"></a>

## `H₀`

La hipótesis de "no hay diferencia" que ponemos a prueba.

Es la hipótesis nula, habitualmente la de que no hay diferencia o efecto, que ponés a prueba. Sirve como mundo de referencia: calculás cuán raros serían tus datos si fuera cierta. Si resultan muy incompatibles con ella, la rechazás; si no, no tenés evidencia suficiente. Definila, junto con la alternativa y el nivel de significancia, antes de mirar los resultados.

**Cuidado:** No rechazarla no prueba que sea verdadera: puede faltar poder.

**Clases:** [Clase 176 — Test t (una muestra, dos muestras, pareado)](../../classes/parte-3-estadistica-inferencial/176-test-t-una-muestra-dos-muestras-pareado/README.md) · [Clase 180 — Tests no paramétricos: Mann-Whitney, Wilcoxon, Kruskal-Wallis](../../classes/parte-3-estadistica-inferencial/180-tests-no-parametricos-mann-whitney-wilcoxon-kruskal-wallis/README.md)

**Términos asociados:** [p-value](p.md#t-pvalue) · [Falso positivo](f.md#t-falsopositivo) · [α](simbolos.md#t-α) · [Estadístico `t`](e.md#t-estadisticot)

**Fuentes de la clase 176:**

- ISLP, **cap. 13** — *Multiple Testing*, intro al p-value.
- Bruce & Bruce, **cap. 3** — *Statistical Experiments and Significance Testing*.
- Delacre, Lakens & Leys (2017), *Why Psychologists Should by Default Use Welch's t-test*, IRSP.
- Cohen, J. (1988), *Statistical Power Analysis for the Behavioral Sciences* — referencia canónica de effect size.
- [pingouin docs](https://pingouin-stats.org/) — Vallat, R. (2018), *Pingouin: statistics in Python*, JOSS.
- [`scipy.stats.ttest_ind`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ttest_ind.html) — atención a `equal_var` y `alternative`.
