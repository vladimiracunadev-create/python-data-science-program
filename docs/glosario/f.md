# Glosario — F

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-f"></a>

## `F`

Variación entre dividida por variación dentro, cada una por sus gl.

Es el cociente entre la variación entre grupos y la variación dentro de ellos, cada una dividida por sus grados de libertad. Si no hubiera diferencias reales, ambas estimarían algo similar. Un valor grande sugiere que al menos una media difiere. Es el estadístico del ANOVA, que permite contrastar varios grupos a la vez sin empezar con muchas comparaciones de a dos.

**Cuidado:** No indica qué grupos difieren: para eso hacé comparaciones posteriores corregidas.

**Clases:** [Clase 179 — ANOVA (one-way, two-way)](../../classes/parte-3-estadistica-inferencial/179-anova-one-way-two-way/README.md)

**Términos asociados:** [Suma de cuadrados entre](s.md#t-sumadecuadradosentre) · [Suma de cuadrados dentro](s.md#t-sumadecuadradosdentro) · [Factor](f.md#t-factor) · [Grados de libertad (gl)](g.md#t-gradosdelibertadgl)

**Fuentes de la clase 179:**

- ISLP, **cap. 13** — sección sobre ANOVA y multiple testing.
- Bruce & Bruce, **cap. 3** — sección *ANOVA*.
- Welch, B.L. (1951), *On the comparison of several mean values: an alternative approach*, Biometrika.
- [`scipy.stats.f_oneway`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f_oneway.html), [`pingouin.welch_anova`](https://pingouin-stats.org/generated/pingouin.welch_anova.html), [`pingouin.pairwise_tukey`](https://pingouin-stats.org/generated/pingouin.pairwise_tukey.html).
- [statsmodels — ANOVA](https://www.statsmodels.org/v0.14.6/anova.html) (para Type II/III SS y modelos mixtos).

<a id="t-fxwxb"></a>

## `f(x) = w·x + b`

Score; su signo da la clase.

Es la función de decisión de un SVM lineal. Multiplica cada variable por su peso, suma el sesgo y devuelve un número: el signo indica de qué lado de la frontera cae el punto y, por lo tanto, la clase; la magnitud refleja lo lejos que está, en unidades que dependen de la norma de los pesos. Usalo para ordenar casos o ajustar umbrales. No es una probabilidad.

**Clases:** [Clase 077 — SVM lineal](../../classes/parte-1-machine-learning-clasico/077-svm-lineal/README.md)

**Términos asociados:** [Hiperplano](h.md#t-hiperplano) · [Margen](m.md#t-margen) · [`decision_function(X)`](d.md#t-decisionfunctionx) · [Vector soporte](v.md#t-vectorsoporte)

**Fuentes de la clase 077:**

- Géron, A. *Hands-On Machine Learning*, 3ra ed., **cap. 5 — "Support Vector Machines"**, sección *"Linear SVM Classification"*.
- scikit-learn user guide: [1.4. Support Vector Machines](https://scikit-learn.org/1.8/modules/svm.html).
- API: [`sklearn.svm.LinearSVC`](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.LinearSVC.html).

<a id="t-faceta"></a>

## Faceta

Un panel por cada valor de una categoría.

Es la idea de repetir el mismo gráfico en varios paneles pequeños, uno por cada categoría. Resuelve el problema de las curvas o puntos superpuestos que no dejan ver nada, y mantiene la comparación honesta porque los paneles suelen compartir escala. En seaborn la obtenés con `col` o `row` en las funciones que crean su propia figura. Usalas cuando la pregunta es si un patrón se repite en cada grupo. Si en cambio querés comparar valores muy cercanos, a veces conviene superponer con color en un solo panel.

**Ejemplo:** `sns.displot(df, x="masa", col="especie")`

**Clases:** [Clase 041 — Seaborn: distribuciones, relaciones, categóricas, facetas](../../classes/parte-0-prerrequisitos/041-seaborn-distribuciones-relaciones-categoricas-facetas/README.md)

**Términos asociados:** [Faceta (col/row)](f.md#t-facetacolrow) · [`hue`](h.md#t-hue) · [Figure-level](f.md#t-figurelevel)

**Contenidos asociados:** seaborn vs matplotlib; Figure-level (`displot`, `relplot`, `catplot`) vs axes-level (`histplot`, `scatterplot`, `boxplot`); `hue`, `style`, `size`; Facetas con `col`, `row`; `pairplot` para EDA; Themes y paletas

**Fuentes de la clase 041:**

- VanderPlas, **cap. 4** § 4.13.
- [seaborn user guide](https://seaborn.pydata.org/tutorial.html)
- Waskom, [seaborn paper (JOSS, 2021)](https://joss.theoj.org/papers/10.21105/joss.03021)

<a id="t-facetacolrow"></a>

## Faceta (col/row)

Una sub-figura por cada valor de una categórica. `relplot(..., col='species', row='sex')` produce grilla `n_species × n_sex` de plots automática.

Cuando superponer grupos en un mismo panel genera un amontonamiento, las facetas reparten los datos en una grilla de paneles que comparten el tipo de gráfico y, por defecto, los ejes. Pasás `col` para abrir columnas y `row` para abrir filas, y cada panel muestra solo el subconjunto que le corresponde. Están disponibles en las funciones figure-level como `relplot`, `displot` o `catplot`. Usalas para comparar el mismo patrón entre categorías con pocos valores distintos. Los ejes compartidos permiten comparar magnitudes a simple vista.

**Ejemplo:** `sns.relplot(df, x="aleta", y="masa", col="especie", row="sexo")`

**Cuidado:** Una categórica con muchos valores produce paneles diminutos; agrupá antes o usá `col_wrap`.

**Clases:** [Clase 041 — Seaborn: distribuciones, relaciones, categóricas, facetas](../../classes/parte-0-prerrequisitos/041-seaborn-distribuciones-relaciones-categoricas-facetas/README.md)

**Términos asociados:** [Faceta](f.md#t-faceta) · [Figure-level](f.md#t-figurelevel) · [`hue`, `style`, `size`](h.md#t-huestylesize) · [Tabla larga (*tidy*)](t.md#t-tablalargatidy)

**Contenidos asociados:** seaborn vs matplotlib; Figure-level (`displot`, `relplot`, `catplot`) vs axes-level (`histplot`, `scatterplot`, `boxplot`); `hue`, `style`, `size`; Facetas con `col`, `row`; `pairplot` para EDA; Themes y paletas

**Fuentes de la clase 041:**

- VanderPlas, **cap. 4** § 4.13.
- [seaborn user guide](https://seaborn.pydata.org/tutorial.html)
- Waskom, [seaborn paper (JOSS, 2021)](https://joss.theoj.org/papers/10.21105/joss.03021)

<a id="t-factor"></a>

## Factor

La variable categórica que define los grupos.

Es la variable categórica que define los grupos que se comparan en un ANOVA o en un experimento, como el tipo de tratamiento. Sus categorías se llaman niveles. Con un factor se estudia si cambian las medias entre niveles; con dos o más, también si interactúan. Elegilos al diseñar y asigná los niveles al azar cuando quieras sacar conclusiones causales.

**Cuidado:** Un número que codifica categorías debe declararse categórico para que el modelo no lo trate como cantidad.

**Clases:** [Clase 179 — ANOVA (one-way, two-way)](../../classes/parte-3-estadistica-inferencial/179-anova-one-way-two-way/README.md) · [Clase 187 — Diseño experimental](../../classes/parte-3-estadistica-inferencial/187-diseno-experimental/README.md)

**Términos asociados:** [Interacción](i.md#t-interaccion) · [Suma de cuadrados entre](s.md#t-sumadecuadradosentre) · [`F`](f.md#t-f)

**Fuentes de la clase 179:**

- ISLP, **cap. 13** — sección sobre ANOVA y multiple testing.
- Bruce & Bruce, **cap. 3** — sección *ANOVA*.
- Welch, B.L. (1951), *On the comparison of several mean values: an alternative approach*, Biometrika.
- [`scipy.stats.f_oneway`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.f_oneway.html), [`pingouin.welch_anova`](https://pingouin-stats.org/generated/pingouin.welch_anova.html), [`pingouin.pairwise_tukey`](https://pingouin-stats.org/generated/pingouin.pairwise_tukey.html).
- [statsmodels — ANOVA](https://www.statsmodels.org/v0.14.6/anova.html) (para Type II/III SS y modelos mixtos).

<a id="t-factorlatente"></a>

## Factor latente

Rasgo oculto que el modelo aprende; nadie le pone nombre.

Es una dimensión que el modelo de factorización inventa para explicar las interacciones. Cada usuario y cada ítem reciben un valor en cada factor, y su afinidad sale del producto entre ambos vectores. Podrían corresponder a algo como cuánta acción tiene una película, pero se aprenden solos y no siempre se pueden interpretar. Permiten generalizar entre usuarios que no comparten ítems. Su cantidad se elige por validación.

**Cuidado:** Más factores ajustan mejor lo visto y pueden recomendar peor.

**Clases:** [Clase 217 — Factorización de matrices: SVD, ALS](../../classes/parte-6-sistemas-de-recomendacion/217-factorizacion-de-matrices-svd-als/README.md)

**Términos asociados:** [`P` y `Q`](p.md#t-pyq) · [ALS](a.md#t-als) · [Confianza (`c`)](c.md#t-confianzac) · [Embedding](e.md#t-embedding)

**Contenidos asociados:** Modelo latente: factores escondidos; SVD vs SVD truncado vs ALS; Biases: `μ`, `b_u`, `b_i`; Implicit feedback + confidence; Regularización L2; Cold-start parcial: con biases

**Fuentes de la clase 217:**

- Koren, Y., Bell, R., Volinsky, C. *Matrix Factorization Techniques for Recommender Systems* (IEEE Computer, 2009) — el clásico Netflix Prize.
- Hu, Y., Koren, Y., Volinsky, C. *Collaborative Filtering for Implicit Feedback Datasets* (ICDM 2008) — implicit ALS.
- [`implicit` library](https://implicit.readthedocs.io/) — ALS + BPR en Cython.
- [Funk SVD blog (Simon Funk, 2006)](https://sifter.org/~simon/journal/20061211.html) — el blog que cambió la historia.
- *Recommender Systems: An Introduction* (Jannach et al., 2010).

<a id="t-falsopositivo"></a>

## Falso positivo

Rechazar una `H₀` que era cierta.

Es rechazar una hipótesis nula que era cierta: anunciar un efecto o asociación que no existe. Su probabilidad en un test bien aplicado se controla con el nivel alfa. Las oportunidades de cometerlo se acumulan al hacer muchas pruebas o al mirar repetidamente y frenar cuando conviene. Pensá en su costo al elegir alfa y confirmá los hallazgos importantes con datos nuevos.

**Cuidado:** Reducir mucho su riesgo, sin sumar datos, aumenta el de pasar por alto efectos reales.

**Clases:** [Clase 181 — Corrección de comparaciones múltiples (Bonferroni, FDR)](../../classes/parte-3-estadistica-inferencial/181-correccion-de-comparaciones-multiples-bonferroni-fdr/README.md)

**Términos asociados:** [α](simbolos.md#t-α) · [`H₀`](h.md#t-h) · [FWER](f.md#t-fwer) · [FDR](f.md#t-fdr)

**Fuentes de la clase 181:**

- ISLP, **cap. 13** — *Multiple Testing*.
- Benjamini, Y. & Hochberg, Y. (1995), *Controlling the False Discovery Rate*, JRSS Series B.
- Holm, S. (1979), *A Simple Sequentially Rejective Multiple Test Procedure*, Scandinavian Journal of Statistics.
- [`statsmodels.stats.multitest.multipletests`](https://www.statsmodels.org/v0.14.6/generated/statsmodels.stats.multitest.multipletests.html) — todos los métodos en una sola función.
- Efron, B. (2010), *Large-Scale Inference: Empirical Bayes Methods for Estimation, Testing, and Prediction*.

<a id="t-familia"></a>

## Familia

El conjunto de tests que sostienen una misma conclusión.

Es el conjunto de tests que sostienen una misma conclusión o decisión, por ejemplo todas las métricas o segmentos que revisás para declarar un hallazgo. Importa porque cuantas más pruebas hacés, más fácil es obtener un falso positivo por puro azar. La corrección por comparaciones múltiples se aplica sobre la familia completa. Definila antes de ver los datos. Documentá esa decisión junto con el análisis.

**Cuidado:** Achicar la familia después de mirar resultados es una forma de p-hacking.

**Clases:** [Clase 181 — Corrección de comparaciones múltiples (Bonferroni, FDR)](../../classes/parte-3-estadistica-inferencial/181-correccion-de-comparaciones-multiples-bonferroni-fdr/README.md)

**Términos asociados:** [FWER](f.md#t-fwer) · [FDR](f.md#t-fdr) · [p ajustado](p.md#t-pajustado) · [Falso positivo](f.md#t-falsopositivo)

**Fuentes de la clase 181:**

- ISLP, **cap. 13** — *Multiple Testing*.
- Benjamini, Y. & Hochberg, Y. (1995), *Controlling the False Discovery Rate*, JRSS Series B.
- Holm, S. (1979), *A Simple Sequentially Rejective Multiple Test Procedure*, Scandinavian Journal of Statistics.
- [`statsmodels.stats.multitest.multipletests`](https://www.statsmodels.org/v0.14.6/generated/statsmodels.stats.multitest.multipletests.html) — todos los métodos en una sola función.
- Efron, B. (2010), *Large-Scale Inference: Empirical Bayes Methods for Estimation, Testing, and Prediction*.

<a id="t-fanin"></a>

## `fan_in`

Cuántas entradas recibe cada neurona de la capa.

Sirve para elegir la escala de los pesos iniciales. Cada neurona suma muchas entradas multiplicadas por pesos: si son muchas y los pesos son grandes, la suma crece capa tras capa y la señal se descontrola. Por eso Glorot y He reparten la varianza dividiendo por la cantidad de entradas (Glorot combina además las salidas). Lo usás cada vez que inicializás una red o implementás una capa propia. En una densa es la dimensión de entrada; en una convolución cuenta el tamaño del kernel por los canales.

**Cuidado:** En una convolución no es solo la cantidad de canales de entrada: se multiplica por el alto y el ancho del kernel.

**Clases:** [Clase 108 — Inicialización (Glorot, He)](../../classes/parte-2-deep-learning/108-inicializacion-glorot-he/README.md)

**Términos asociados:** [`fan_out`](f.md#t-fanout) · [Inicialización](i.md#t-inicializacion) · [Desvío estándar](d.md#t-desvioestandar) · [Filtro (kernel)](f.md#t-filtrokernel)

**Fuentes de la clase 108:**

- Géron, **cap. 11** — *Glorot and He Initialization*.
- Glorot & Bengio (2010), *Understanding the difficulty of training deep feedforward neural networks*, AISTATS.
- He, Zhang, Ren & Sun (2015), *Delving Deep into Rectifiers*, ICCV — paper original de He init.
- [Keras initializers](https://keras.io/api/layers/initializers/).

<a id="t-fanout"></a>

## `fan_out`

Cuántas salidas produce la capa.

Indica cuántas conexiones salen hacia la capa siguiente y afecta cómo se propaga el gradiente hacia atrás. Durante backpropagation cada neurona recibe aportes de todas sus salidas, así que ese número influye en si el gradiente crece o se apaga. La inicialización Glorot promedia entradas y salidas para equilibrar la señal en ambas direcciones, mientras que He suele usar solo las entradas. Te importa cuando elegís el inicializador o calculás a mano la varianza de los pesos de una capa.

**Clases:** [Clase 108 — Inicialización (Glorot, He)](../../classes/parte-2-deep-learning/108-inicializacion-glorot-he/README.md)

**Términos asociados:** [`fan_in`](f.md#t-fanin) · [Inicialización](i.md#t-inicializacion) · [Backpropagation](b.md#t-backpropagation)

**Fuentes de la clase 108:**

- Géron, **cap. 11** — *Glorot and He Initialization*.
- Glorot & Bengio (2010), *Understanding the difficulty of training deep feedforward neural networks*, AISTATS.
- He, Zhang, Ren & Sun (2015), *Delving Deep into Rectifiers*, ICCV — paper original de He init.
- [Keras initializers](https://keras.io/api/layers/initializers/).

<a id="t-fancyindexing"></a>

## Fancy indexing

Indexar con array de **enteros** (índices arbitrarios, posiblemente no contiguos). `arr[[0, 3, 5]]` selecciona esas 3 posiciones. Devuelve copia.

Permite tomar elementos en cualquier orden, repetidos o salteados, pasando una lista o array de posiciones. Es útil para reordenar con el resultado de `argsort`, muestrear filas o alinear arrays relacionados. Devuelve una copia al leer. En matrices, dos listas de índices se emparejan posición a posición; no forman por sí solas el rectángulo de filas por columnas, para eso está `np.ix_`.

**Ejemplo:** `a[[2, 0, 2]]` toma el tercero, el primero y otra vez el tercero.

**Cuidado:** Suponer que `a[[0, 1], [0, 1]]` devuelve una submatriz.

**Clases:** [Clase 018 — NumPy: boolean masks y fancy indexing](../../classes/parte-0-prerrequisitos/018-numpy-boolean-masks-y-fancy-indexing/README.md)

**Términos asociados:** [Índice](i.md#t-indice) · [`argsort`](a.md#t-argsort) · [Copia](c.md#t-copia) · [Boolean mask](b.md#t-booleanmask)

**Contenidos asociados:** Comparaciones elementwise → arrays bool; `np.count_nonzero`, `np.sum` sobre bool; Combinar máscaras con `&`, `|`, `~`; Fancy indexing con array de índices; Vista vs copia; `np.where(cond)` (sin alternativas)

**Fuentes de la clase 018:**

- VanderPlas, **cap. 2** §§ 2.6, 2.7.
- [NumPy indexing user guide](https://numpy.org/doc/2.4/user/basics.indexing.html)

<a id="t-fdr"></a>

## FDR

Proporción esperada de falsos entre lo que declarás hallazgo.

Sigla de false discovery rate: la proporción esperada de falsos entre los resultados que declarás como hallazgos. El procedimiento de Benjamini-Hochberg la controla ordenando los p-values y usando umbrales crecientes, bajo independencia o cierta dependencia positiva. Usalo en exploraciones con muchas pruebas, donde aceptás algunos falsos a cambio de detectar más efectos. Los hallazgos conviene confirmarlos después con datos nuevos o con un experimento dirigido.

**Cuidado:** Es una garantía en promedio sobre el procedimiento, no la proporción exacta de errores en tu lista.

**Clases:** [Clase 181 — Corrección de comparaciones múltiples (Bonferroni, FDR)](../../classes/parte-3-estadistica-inferencial/181-correccion-de-comparaciones-multiples-bonferroni-fdr/README.md)

**Términos asociados:** [FWER](f.md#t-fwer) · [Familia](f.md#t-familia) · [p ajustado](p.md#t-pajustado) · [Falso positivo](f.md#t-falsopositivo)

**Fuentes de la clase 181:**

- ISLP, **cap. 13** — *Multiple Testing*.
- Benjamini, Y. & Hochberg, Y. (1995), *Controlling the False Discovery Rate*, JRSS Series B.
- Holm, S. (1979), *A Simple Sequentially Rejective Multiple Test Procedure*, Scandinavian Journal of Statistics.
- [`statsmodels.stats.multitest.multipletests`](https://www.statsmodels.org/v0.14.6/generated/statsmodels.stats.multitest.multipletests.html) — todos los métodos en una sola función.
- Efron, B. (2010), *Large-Scale Inference: Empirical Bayes Methods for Estimation, Testing, and Prediction*.

<a id="t-feature"></a>

## Feature

Una columna de entrada del modelo.

Una feature es una columna de entrada que describe algún aspecto de cada observación y que el modelo usa para predecir. Puede ser numérica, categórica o derivada de otras. Su calidad condiciona mucho lo que el modelo puede aprender, por eso conviene revisarlas, transformarlas y crear nuevas con conocimiento del problema. Asegurate de que cada una esté disponible en el momento de predecir, tal como estará en producción.

**Ejemplo:** En un modelo de precios de viviendas, la superficie y el barrio son features.

**Cuidado:** Una columna que contiene información del resultado futuro produce fuga de datos.

**Clases:** [Clase 086 — Feature importance](../../classes/parte-1-machine-learning-clasico/086-feature-importance/README.md) · [Clase 110 — Batch Normalization, Layer Normalization](../../classes/parte-2-deep-learning/110-batch-normalization-layer-normalization/README.md) · [Clase 196 — Feature stores (Feast)](../../classes/parte-4-mlops/196-feature-stores-feast/README.md)

**Términos asociados:** [Feature (`X`)](f.md#t-featurex) · [Feature engineering](f.md#t-featureengineering) · [Target leakage](t.md#t-targetleakage) · [Importancia](i.md#t-importancia)

**Fuentes de la clase 086:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed.), cap. 7 "Ensemble Learning and Random Forests" — sección "Feature Importance".
- scikit-learn docs: [Permutation feature importance](https://scikit-learn.org/1.8/modules/permutation_importance.html) y [`partial_dependence`](https://scikit-learn.org/1.8/modules/partial_dependence.html).
- SHAP docs: <https://shap.readthedocs.io/> — Lundberg & Lee (2017), *A Unified Approach to Interpreting Model Predictions*, NeurIPS.
- LIME paper: Ribeiro, Singh & Guestrin (2016), *"Why Should I Trust You?": Explaining the Predictions of Any Classifier*, KDD. Repo: <https://github.com/marcotcr/lime>.
- Molnar, C. *Interpretable Machine Learning* (libro online gratuito): <https://christophm.github.io/interpretable-ml-book/>.

<a id="t-featurex"></a>

## Feature (`X`)

Dato de entrada que describe la instancia.

Cada característica es un dato de entrada que describe un caso y que el modelo puede usar para predecir. Reunidas forman la matriz `X`, con una fila por instancia y una columna por característica. Su calidad suele pesar tanto como el algoritmo. Elegí las que tengan relación plausible con el objetivo y que estén disponibles en el momento de predecir. Muchas requieren transformación: codificar categorías, escalar números o extraer partes de fechas.

**Ejemplo:** Metros cuadrados y barrio para predecir el precio de una vivienda.

**Cuidado:** Una columna calculada después del hecho que querés predecir es una fuga de información.

**Clases:** [Clase 050 — Panorama del ML: tipos, batch vs online, instance vs model-based](../../classes/parte-1-machine-learning-clasico/050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md)

**Términos asociados:** [Etiqueta (`y`)](e.md#t-etiquetay) · [Feature engineering](f.md#t-featureengineering) · [Leakage](l.md#t-leakage)

**Contenidos asociados:** Qué es ML (Samuel 1959, Mitchell 1997); Aprendizaje supervisado; Aprendizaje no supervisado; Semi-supervisado y auto-supervisado; Aprendizaje por refuerzo; Batch vs online learning; Instance-based vs model-based

**Fuentes de la clase 050:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed., O'Reilly, 2022), **cap. 1** — *The Machine Learning Landscape*.
- [scikit-learn User Guide — Supervised learning](https://scikit-learn.org/1.8/supervised_learning.html)
- [scikit-learn User Guide — Unsupervised learning](https://scikit-learn.org/1.8/unsupervised_learning.html)
- [scikit-learn — Scaling strategies (out-of-core)](https://scikit-learn.org/1.8/computing/scaling_strategies.html) — base teórica de `partial_fit`.
- Mitchell, T. *Machine Learning* (McGraw-Hill, 1997) — definición clásica de aprendizaje (T, P, E).
- [Distill — *A visual exploration of Gaussian Processes*](https://distill.pub/2019/visual-exploration-gaussian-processes/) — bonus para entender model-based no paramétrico.

<a id="t-featureengineering"></a>

## Feature engineering

Proceso de construir features informativos a partir del raw data. Incluye selección (descartar irrelevantes), extracción (combinar features existentes), y creación (`fecha → día_de_semana, es_finde, mes`). Históricamente, **más palanca que cambiar de modelo**.

Es transformar los datos crudos en variables que expresen mejor lo que importa. A un modelo puede costarle deducir que una fecha corresponde a fin de semana o que conviene mirar un cociente entre dos columnas. Incluye crear, combinar, codificar y descartar variables. Usá conocimiento del dominio, probá cada idea con validación y dejá las transformaciones dentro de un pipeline para aplicarlas igual en producción.

**Ejemplo:** Derivar de una fecha el día de la semana y el mes.

**Cuidado:** Toda variable debe poder calcularse con información disponible al predecir.

**Clases:** [Clase 051 — Desafíos del ML: overfitting, underfitting, datos insuficientes](../../classes/parte-1-machine-learning-clasico/051-desafios-del-ml-overfitting-underfitting-datos-insuficientes/README.md)

**Términos asociados:** [Feature (`X`)](f.md#t-featurex) · [`Pipeline` (sklearn)](p.md#t-pipelinesklearn) · [Leakage](l.md#t-leakage) · [Target encoding](t.md#t-targetencoding)

**Contenidos asociados:** Datos insuficientes; Datos no representativos (sampling bias); Datos de mala calidad (outliers, NaN, ruido); Features irrelevantes / feature engineering; Overfitting; Underfitting; Regularización (L1/L2, early stopping, dropout)

**Fuentes de la clase 051:**

- Géron, **cap. 1** § "Main challenges of machine learning" y § "Testing and validating".
- [sklearn — Validation curves](https://scikit-learn.org/1.8/modules/learning_curve.html)
- [sklearn — Underfitting vs. overfitting](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_underfitting_overfitting.html)
- Banko & Brill (2001), *Scaling to very very large corpora for natural language disambiguation*.
- Halevy, Norvig & Pereira (2009), *The Unreasonable Effectiveness of Data*.

<a id="t-featuremap"></a>

## Feature map `φ`

Transformación que crea columnas nuevas a partir de las originales.

Lleva los datos a una representación donde un patrón complicado puede volverse simple, por ejemplo agregando cuadrados o productos para que una frontera curva sea lineal. Podés calcular las columnas explícitamente o, con kernels, trabajar solo con sus productos internos. Usalo cuando el modelo lineal no alcanza y tenés una idea de la estructura. Más dimensiones dan flexibilidad y también riesgo de sobreajuste y costo.

**Clases:** [Clase 078 — SVM no lineal: kernel polinomial y RBF](../../classes/parte-1-machine-learning-clasico/078-svm-no-lineal-kernel-polinomial-rbf/README.md) · [Clase 128 — Capas convolucionales, filtros, feature maps](../../classes/parte-2-deep-learning/128-capas-convolucionales-filtros-feature-maps/README.md)

**Términos asociados:** [Kernel trick](k.md#t-kerneltrick) · [`PolynomialFeatures`](p.md#t-polynomialfeatures) · [Kernel `K(x, z)`](k.md#t-kernelkxz) · [Modelo lineal sobre features no lineales](m.md#t-modelolinealsobrefeaturesnolineales)

**Contenidos asociados:** Datos no linealmente separables (moons, circles); Polynomial features manuales vs kernel trick; Kernel polinomial: `degree`, `coef0`, `gamma`; Kernel RBF (Gaussian): `gamma` como inverso del ancho; `C` (regularización) × `gamma` (forma); Complejidad O(n²)–O(n³) y `LinearSVC` / `SGDClassifier` para N grande

**Fuentes de la clase 078:**

- Géron, **cap. 5** — *Nonlinear SVM Classification* y *The Kernel Trick*.
- [sklearn — SVC](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.SVC.html)
- [sklearn — RBF kernel intuition](https://scikit-learn.org/1.8/auto_examples/svm/plot_rbf_parameters.html)
- [sklearn — Kernel approximation (Nystroem)](https://scikit-learn.org/1.8/modules/kernel_approximation.html)

<a id="t-featurescaling"></a>

## Feature scaling

Llevar las features a escala comparable (`StandardScaler`: media 0, std 1). Sin esto, una feature con valores `[0, 10⁶]` domina el gradiente y otra con `[0, 1]` es invisible → GD zigzaguea por un valle alargado.

Evita que las variables dominen solo por estar expresadas en números más grandes. Transformás sus rangos, por ejemplo estandarizando a media cero y desvío uno o llevándolas a un intervalo. Es importante para gradient descent, SVM, vecinos cercanos y regularización; los árboles casi no lo necesitan. Ajustá la transformación solo con entrenamiento y aplicá la misma a validación, prueba y producción, idealmente dentro de un Pipeline.

**Clases:** [Clase 070 — Gradient Descent: batch, stochastic, mini-batch](../../classes/parte-1-machine-learning-clasico/070-gradient-descent-batch-stochastic-mini-batch/README.md)

**Términos asociados:** [`StandardScaler`](s.md#t-standardscaler) · [`Pipeline` (sklearn)](p.md#t-pipelinesklearn) · [Gradient descent (intuición)](g.md#t-gradientdescentintuicion) · [Leakage](l.md#t-leakage)

**Contenidos asociados:** Gradiente de la MSE y regla de update `θ := θ - η·∇`; Batch GD: usa todo el dataset por step; Stochastic GD: 1 muestra por step; Mini-batch GD: lotes de 32–256; Learning rate `η` y learning schedule; Feature scaling como prerrequisito; `SGDRegressor` de sklearn

**Fuentes de la clase 070:**

- Géron, **cap. 4** — *Training Models*, sección "Gradient Descent".
- [scikit-learn — `SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html)
- [scikit-learn — Stochastic Gradient Descent user guide](https://scikit-learn.org/1.8/modules/sgd.html)
- [Sebastian Ruder — *An overview of gradient descent optimization algorithms*](https://www.ruder.io/optimizing-gradient-descent/)

<a id="t-fechalogica"></a>

## Fecha lógica

El período de datos que procesa un run, no la hora en que se ejecuta.

Identifica el período de datos al que corresponde una ejecución, independientemente del momento en que corre. Gracias a eso, un backfill puede procesar hoy datos de meses anteriores y escribirlos en el lugar correcto, y un reintento al día siguiente no cambia de período. La tarea debe recibirla como parámetro y usarla para filtrar y particionar la salida. Eso hace repetible cada corrida.

**Ejemplo:** Reprocesar un día de marzo hoy escribe en la partición de ese día de marzo.

**Cuidado:** Usar la hora actual dentro de la tarea rompe los reprocesos.

**Clases:** [Clase 208 — Pipelines ETL/ELT con Airflow](../../classes/parte-5-ingenieria-de-datos/208-pipelines-etl-elt-con-airflow/README.md)

**Términos asociados:** [Idempotente](i.md#t-idempotente) · [Orquestador](o.md#t-orquestador) · [Tarea](t.md#t-tarea) · [Particionado](p.md#t-particionado)

**Contenidos asociados:** ETL vs ELT — cuándo cada uno; DAG = grafo dirigido acíclico; TaskFlow API vs Operators clásicos; XComs — pasar data entre tasks; Schedule + catchup + backfill; Sensors, hooks, providers

**Fuentes de la clase 208:**

- Reis, J. & Housley, M. *Fundamentals of Data Engineering* (O'Reilly, 2022), **cap. 8** — *Queries, Modeling, and Transformation*.
- [Airflow docs 2.x](https://airflow.apache.org/docs/apache-airflow/3.3.1/) — TaskFlow API.
- [Awesome Apache Airflow](https://github.com/jghoman/awesome-apache-airflow).
- [dbt-core](https://docs.getdbt.com/) — el complemento natural para ELT.
- *Designing Data-Intensive Applications* (Kleppmann, 2017) — fundamentos.

<a id="t-fedavg"></a>

## FedAvg

Promedio de los pesos locales, ponderado por cantidad de datos.

Es el algoritmo básico para combinar lo aprendido en distintos clientes. Después del entrenamiento local, el servidor promedia sus pesos dando a cada uno una proporción según su cantidad de ejemplos, y usa ese promedio como nuevo modelo. Reduce la comunicación al permitir varios pasos locales. Con distribuciones muy distintas puede oscilar; probá menos épocas, más clientes o variantes como FedProx.

**Ejemplo:** Pesos 2 y 4 con 100 y 300 ejemplos dan 3,5.

**Cuidado:** Ponderar por cantidad puede perjudicar a los clientes pequeños.

**Clases:** [Clase 226 — Federated learning: intro](../../classes/parte-7-etica-fairness-privacidad/226-federated-learning-intro/README.md)

**Términos asociados:** [Ronda](r.md#t-ronda) · [Cliente](c.md#t-cliente) · [Servidor](s.md#t-servidor) · [Non-IID](n.md#t-noniid)

**Contenidos asociados:** Setup FL: server + clientes + rondas; FedAvg: muestreo, local epochs, agregación ponderada; Cross-device vs cross-silo; Heterogeneidad: non-IID + system + partial; Ataques: model poisoning, gradient leakage (DLG); Defensas: secure aggregation, DP, Krum/Median

**Fuentes de la clase 226:**

- McMahan, B., Moore, E., Ramage, D., Hampson, S., Arcas, B. *Communication-Efficient Learning of Deep Networks from Decentralized Data* (AISTATS 2017) — el paper original de FedAvg: <https://arxiv.org/abs/1602.05629>.
- Kairouz, P. et al. *Advances and Open Problems in Federated Learning* (FnTML 2021) — survey canónico, 50+ autores: <https://arxiv.org/abs/1912.04977>.
- Zhu, L., Liu, Z., Han, S. *Deep Leakage from Gradients* (NeurIPS 2019) — el ataque de reconstrucción desde gradientes: <https://arxiv.org/abs/1906.08935>.
- Bonawitz, K. et al. *Practical Secure Aggregation for Privacy-Preserving Machine Learning* (CCS 2017) — el protocolo de Google.
- [Flower framework](https://flower.dev/) — librería FL agnóstica al framework ML.
- Li, T., Sahu, A., Talwalkar, A., Smith, V. *Federated Learning: Challenges, Methods, and Future Directions* (IEEE Signal Processing, 2020).

<a id="t-feedbackimplicito"></a>

## Feedback implícito

Señales como «vio» o «compró», sin nota explícita.

Son señales de preferencia que salen del comportamiento, como ver, hacer clic o comprar, sin que la persona opine. Abundan mucho más que las notas, pero son ambiguas: una compra no asegura que haya gustado y la ausencia de interacción puede significar que nunca vio el ítem. Se suelen modelar con confianza según la intensidad o con objetivos de ordenamiento, y se evalúan con métricas de ranking.

**Cuidado:** No trates los ceros como notas negativas seguras ni uses RMSE para juzgar una lista de recomendaciones.

**Clases:** [Clase 216 — Filtrado colaborativo: user-based e item-based](../../classes/parte-6-sistemas-de-recomendacion/216-filtrado-colaborativo-user-based-e-item-based/README.md)

**Términos asociados:** [Implícito](i.md#t-implicito) · [Explícito](e.md#t-explicito) · [Confianza (`c`)](c.md#t-confianzac) · [BPR](b.md#t-bpr) · [Matriz usuario-ítem (`R`)](m.md#t-matrizusuarioitemr)

**Contenidos asociados:** Matriz usuario-item: dense vs sparse; Similitud coseno, Pearson, Jaccard; User-based kNN; Item-based kNN; Implicit vs explicit feedback; Mean centering

**Fuentes de la clase 216:**

- Aggarwal, C. *Recommender Systems: The Textbook* (Springer, 2016), **cap. 2** — *Neighborhood-Based Collaborative Filtering*.
- Linden, G., Smith, B., York, J. *Amazon.com Recommendations: Item-to-Item Collaborative Filtering* (IEEE Internet Computing, 2003) — el paper fundacional.
- [MovieLens datasets](https://grouplens.org/datasets/movielens/).
- [`sklearn.metrics.pairwise.cosine_similarity`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html) — con `dense_output=False` para sparse.
- *Programming Collective Intelligence* (Segaran, 2007) — introducción accesible.

<a id="t-fewshot"></a>

## Few-shot

Incluir ejemplos resueltos en el prompt.

Consiste en incluir en el prompt algunos ejemplos resueltos de la tarea antes del caso nuevo. El modelo infiere de ellos el formato y el criterio esperado, sin cambiar sus pesos. Conviene probarlo antes de ajustar un modelo, sobre todo cuando las instrucciones solas no logran consistencia. Elegí ejemplos variados y representativos, y recordá que ocupan contexto y suman costo en cada llamada.

**Ejemplo:** Mostrar tres reseñas con su etiqueta y pedir la etiqueta de una cuarta.

**Cuidado:** El modelo puede imitar sesgos o particularidades de los ejemplos elegidos.

**Clases:** [Clase 148 — LLMs aplicados: fine-tuning, prompting (+ LoRA / QLoRA, DPO, vLLM)](../../classes/parte-2-deep-learning/148-llms-aplicados-fine-tuning-prompting/README.md)

**Términos asociados:** [Zero-shot](z.md#t-zeroshot) · [Prompt](p.md#t-prompt) · [LLM](l.md#t-llm) · [SFT](s.md#t-sft)

**Fuentes de la clase 148:**

- Hu et al. (2021), *LoRA: Low-Rank Adaptation of Large Language Models*, ICLR.
- Dettmers et al. (2023), *QLoRA: Efficient Finetuning of Quantized LLMs*, NeurIPS.
- Rafailov et al. (2023), *Direct Preference Optimization*, NeurIPS.
- Kwon et al. (2023), *Efficient Memory Management for LLM Serving with PagedAttention*, SOSP.
- [PEFT docs](https://huggingface.co/docs/peft), [TRL docs](https://huggingface.co/docs/trl), [vLLM docs](https://docs.vllm.ai/).

<a id="t-ffn"></a>

## FFN

Red de dos capas que procesa cada posición por separado.

Después de que la atención mezcla información entre posiciones, la red feed-forward transforma cada una por separado. Son dos capas lineales con una activación en medio, usualmente expandiendo la dimensión y volviendo a reducirla, y se usan los mismos pesos para todas las posiciones. Agrega capacidad no lineal y concentra buena parte de los parámetros del bloque Transformer. Se acompaña de normalización y conexión residual.

**Cuidado:** La FFN no comunica posiciones entre sí; de eso se encarga la atención.

**Clases:** [Clase 143 — Transformers: arquitectura, BERT, GPT (+ Flash Attention, RoPE, GQA)](../../classes/parte-2-deep-learning/143-transformers-arquitectura-bert-gpt/README.md)

**Términos asociados:** [LayerNorm](l.md#t-layernorm) · [Conexión residual](c.md#t-conexionresidual) · [Activación](a.md#t-activacion) · [DropPath](d.md#t-droppath)

**Fuentes de la clase 143:**

- Géron, **cap. 16** — *The Transformer Architecture*.
- Vaswani et al. (2017), *Attention Is All You Need*, NeurIPS.
- Devlin et al. (2018), *BERT*, NAACL.
- Radford et al. (2018-2019), *GPT, GPT-2*, OpenAI.
- Dao et al. (2022, 2023, 2024), *FlashAttention v1/v2/v3*.
- Su et al. (2021), *RoFormer: Enhanced Transformer with Rotary Position Embedding*.
- Ainslie et al. (2023), *GQA: Training Generalized Multi-Query Transformer Models*.

<a id="t-fid"></a>

## FID

Distancia entre estadísticas de imágenes reales y generadas.

Sigla de Fréchet Inception Distance: compara imágenes generadas y reales a través de las estadísticas, media y covarianza, de las características que extrae una red Inception. Un valor menor indica distribuciones más parecidas y refleja tanto calidad como variedad. Usalo para comparar modelos o checkpoints bajo el mismo protocolo, con igual cantidad de muestras, igual preprocesamiento y la misma implementación.

**Cuidado:** Valores de protocolos distintos no son comparables, y con pocas muestras el estimado queda sesgado.

**Clases:** [Clase 158 — GANs: DCGAN, Progressive GAN, StyleGAN](../../classes/parte-2-deep-learning/158-gans-dcgan-progressive-gan-stylegan/README.md)

**Términos asociados:** [Mode collapse](m.md#t-modecollapse) · [Generador `G`](g.md#t-generadorg) · [Proceso reverse](p.md#t-procesoreverse)

**Fuentes de la clase 158:**

- Géron, **cap. 17** — *Generative Adversarial Networks*.
- Goodfellow et al. (2014), *Generative Adversarial Networks*, NeurIPS.
- Radford et al. (2015), *DCGAN*, ICLR.
- Karras et al. (2018), *Progressive Growing of GANs*, ICLR.
- Karras et al. (2019, 2020, 2021), *StyleGAN1/2/3*, NeurIPS/CVPR.
- Gulrajani et al. (2017), *WGAN-GP*, NeurIPS.

<a id="t-figure"></a>

## Figure

El canvas/lienzo completo (ventana, archivo PNG). Una Figure contiene N Axes.

Es el contenedor de nivel superior en matplotlib: la hoja completa donde se dibujan uno o varios gráficos, con título general y elementos compartidos. Controlás su tamaño y la exportás a archivo con savefig. Normalmente la creás junto con sus Axes mediante plt.subplots. Pensar en figura y ejes por separado permite armar composiciones y modificar cada parte con precisión. Todo lo que guardás en un archivo pertenece a ella.

**Ejemplo:** Una figura con dos gráficos lado a lado guardada como una sola imagen.

**Cuidado:** Crear muchas figuras sin cerrarlas consume memoria; usá plt.close.

**Clases:** [Clase 035 — Matplotlib: anatomía figura/axes](../../classes/parte-0-prerrequisitos/035-matplotlib-anatomia-figura-axes/README.md) · [Clase 037 — Matplotlib: subplots y gridspec](../../classes/parte-0-prerrequisitos/037-matplotlib-subplots-y-gridspec/README.md)

**Términos asociados:** [Axes](a.md#t-axes) · [Artist](a.md#t-artist) · [`plt.subplots(n, m)`](p.md#t-pltsubplotsnm) · [Layout](l.md#t-layout)

**Contenidos asociados:** Figure (canvas) → Axes (gráfico) → Artist (elementos); pyplot vs OO API; `fig, ax = plt.subplots()`; `fig.savefig` y formatos; Liberar memoria: `plt.close(fig)`; `plt.rcParams` y stylesheets

**Fuentes de la clase 035:**

- VanderPlas, **cap. 4** § 4.1.
- [matplotlib quick start](https://matplotlib.org/3.10.8/users/explain/quick_start.html)
- [Anatomy of a figure (matplotlib gallery)](https://matplotlib.org/3.10.8/gallery/showcase/anatomy.html)

<a id="t-figurelevel"></a>

## Figure-level

Función que crea su propia figura y sus paneles.

Son las funciones de seaborn que se encargan de la figura completa, como `relplot`, `displot`, `catplot`, `pairplot` o `jointplot`. Crean sus propios paneles y varias devuelven un objeto de grilla desde el que ajustás etiquetas y títulos de todos a la vez. Su gran ventaja es que `col` y `row` generan facetas sin escribir bucles. Usalas para exploración y comparaciones entre categorías. Cuando necesitás insertar el gráfico dentro de una composición propia, pasá a la versión axes-level equivalente.

**Ejemplo:** `g = sns.relplot(df, x="aleta", y="masa", col="especie")`

**Cuidado:** No aceptan `ax`; para cambiar el tamaño se usan `height` y `aspect` donde la función los admite.

**Clases:** [Clase 041 — Seaborn: distribuciones, relaciones, categóricas, facetas](../../classes/parte-0-prerrequisitos/041-seaborn-distribuciones-relaciones-categoricas-facetas/README.md)

**Términos asociados:** [Axes-level](a.md#t-axeslevel) · [Faceta (col/row)](f.md#t-facetacolrow) · [`pairplot`](p.md#t-pairplot)

**Contenidos asociados:** seaborn vs matplotlib; Figure-level (`displot`, `relplot`, `catplot`) vs axes-level (`histplot`, `scatterplot`, `boxplot`); `hue`, `style`, `size`; Facetas con `col`, `row`; `pairplot` para EDA; Themes y paletas

**Fuentes de la clase 041:**

- VanderPlas, **cap. 4** § 4.13.
- [seaborn user guide](https://seaborn.pydata.org/tutorial.html)
- Waskom, [seaborn paper (JOSS, 2021)](https://joss.theoj.org/papers/10.21105/joss.03021)

<a id="t-figureleveldisplotrelplotcatplot"></a>

## Figure-level (displot, relplot, catplot)

Funciones que crean su propia figura, soportan **facetas** (`col=`, `row=` para grilla automática). Más alto nivel, menos control fino.

Son funciones de seaborn que administran la figura completa y pueden dividirla en paneles según variables, usando col y row. Devuelven un objeto de grilla, con métodos para títulos y etiquetas globales. Convienen para comparar subconjuntos rápidamente. El tamaño se controla con height y aspect, no con figsize. El argumento kind elige el tipo de gráfico dentro de cada familia, y hue agrega color por categoría en todos los paneles.

**Ejemplo:** Usar relplot con una columna de región genera un panel por cada región.

**Cuidado:** No aceptan que les pases un ax propio; para eso usá las funciones de nivel axes.

**Clases:** [Clase 041 — Seaborn: distribuciones, relaciones, categóricas, facetas](../../classes/parte-0-prerrequisitos/041-seaborn-distribuciones-relaciones-categoricas-facetas/README.md)

**Términos asociados:** [Figure-level](f.md#t-figurelevel) · [Faceta (col/row)](f.md#t-facetacolrow) · [Axes-level (histplot, scatterplot, boxplot)](a.md#t-axeslevelhistplotscatterplotboxplot) · [Seaborn](s.md#t-seaborn)

**Contenidos asociados:** seaborn vs matplotlib; Figure-level (`displot`, `relplot`, `catplot`) vs axes-level (`histplot`, `scatterplot`, `boxplot`); `hue`, `style`, `size`; Facetas con `col`, `row`; `pairplot` para EDA; Themes y paletas

**Fuentes de la clase 041:**

- VanderPlas, **cap. 4** § 4.13.
- [seaborn user guide](https://seaborn.pydata.org/tutorial.html)
- Waskom, [seaborn paper (JOSS, 2021)](https://joss.theoj.org/papers/10.21105/joss.03021)

<a id="t-fila"></a>

## Fila

Un registro, por ejemplo una orden.

Es un registro individual dentro de una tabla: una orden, un cliente, un evento. Tiene un valor, o un `NULL`, en cada columna. Saber qué representa una fila, lo que suele llamarse la granularidad, es el paso previo a cualquier análisis: define qué significa contar, sumar o promediar. Antes de agregar o unir tablas, preguntate si hay una fila por cliente, por orden o por producto dentro de una orden.

**Ejemplo:** En una tabla de órdenes, cada fila es una compra con su fecha y su monto.

**Cuidado:** Un `JOIN` uno a muchos repite filas y puede inflar las sumas sin dar error.

**Clases:** [Clase 043 — SQL fundamental: SELECT, WHERE, JOIN, GROUP BY, HAVING](../../classes/parte-0-prerrequisitos/043-sql-fundamental-select-where-join-group-by-having/README.md)

**Términos asociados:** [Tabla](t.md#t-tabla) · [Clave primaria (`id`)](c.md#t-claveprimariaid) · [Tabla larga (*tidy*)](t.md#t-tablalargatidy)

**Contenidos asociados:** SELECT, FROM, WHERE; Operadores WHERE; JOINs (inner/left/right/full); GROUP BY + agregadas; HAVING vs WHERE; ORDER BY, LIMIT, OFFSET; Orden lógico ≠ orden escrito

**Fuentes de la clase 043:**

- Tanimura, *SQL for Data Scientists*, caps. 1-3.
- [SQLite SELECT docs](https://www.sqlite.org/lang_select.html)
- [DuckDB docs](https://duckdb.org/docs/)

<a id="t-fillvalueenoperaciones"></a>

## `fill_value` en operaciones

Parámetro que reemplaza NaN durante la operación: `s1.add(s2, fill_value=0)` trata índices ausentes como 0 en vez de propagar NaN.

Permite decidir qué valer cuando uno de los dos operandos no tiene dato para una etiqueta. Está disponible en los métodos aritméticos como add, sub, mul y div, no en los operadores simbólicos. Reemplaza el hueco antes de operar, de modo que la información del otro lado se conserva. Usalo solo cuando el valor neutro tenga sentido en el problema, por ejemplo cero ventas para un producto que no figura en un período.

**Ejemplo:** Sumás las ventas de dos meses con add y fill_value cero para no perder productos vendidos en uno solo.

**Cuidado:** Si el dato falta en ambos lados, el resultado sigue siendo faltante; y cero no es neutro al dividir.

**Clases:** [Clase 024 — Pandas: operaciones y alineación](../../classes/parte-0-prerrequisitos/024-pandas-operaciones-y-alineacion/README.md)

**Términos asociados:** [Alineación por index](a.md#t-alineacionporindex) · [`NaN`](n.md#t-nan) · [Imputación](i.md#t-imputacion)

**Contenidos asociados:** Alineación automática por index; `fill_value` para operaciones; `apply` axis=0 vs axis=1; `map` para Series con dict; `df.map` (era `applymap`) — elementwise; Vectorización > apply

**Fuentes de la clase 024:**

- VanderPlas, **cap. 3** § 3.4.
- [pandas — apply, map](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/basics.html#function-application)

<a id="t-filter"></a>

## `filter`

Conservar o descartar grupos completos.

En el contexto de agrupaciones, es la operación que evalúa cada grupo completo y mantiene todas sus filas o ninguna. Responde preguntas como cuáles categorías tienen suficiente volumen para analizarlas. No cambia los valores ni reduce el detalle. Ojo que en pandas también existe un filter de DataFrame que selecciona por nombres de columnas o etiquetas, con otro propósito. La condición se calcula sobre el grupo y no sobre cada fila.

**Ejemplo:** Descartar las tiendas que registraron muy pocas ventas, conservando el detalle de las demás.

**Cuidado:** DataFrame.filter no filtra según valores de las celdas.

**Clases:** [Clase 028 — Pandas: groupby (split-apply-combine)](../../classes/parte-0-prerrequisitos/028-pandas-groupby-split-apply-combine/README.md)

**Términos asociados:** [`filter` (groupby)](f.md#t-filtergroupby) · [Grupo](g.md#t-grupo) · [Split-apply-combine](s.md#t-splitapplycombine)

**Contenidos asociados:** Split-apply-combine: el patrón; `agg` (= aggregate); `transform`; `filter`; `apply`: el más flexible, el más lento; Múltiples columnas de agrupación

**Fuentes de la clase 028:**

- VanderPlas, **cap. 3** § 3.9.
- [pandas groupby user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/groupby.html)
- Wickham, ["The split-apply-combine strategy for data analysis"](https://www.jstatsoft.org/article/view/v040i01) (J Stat Software, 2011).

<a id="t-filtergroupby"></a>

## `filter` (groupby)

Filtra **grupos completos** (no filas) según una condición. `g.filter(lambda x: len(x) > 100)` mantiene solo grupos con >100 filas.

Decide si cada grupo entero permanece o se descarta según una condición calculada sobre él. La función recibe el grupo y debe devolver un único verdadero o falso. El resultado son las filas originales de los grupos aprobados, sin resumir. Es útil para exigir un mínimo de observaciones o quedarte con categorías relevantes antes de analizar. Pensalo como un control de admisión aplicado a cada categoría completa.

**Ejemplo:** Conservar solo los clientes que tienen más de una compra para estudiar recurrencia.

**Cuidado:** No filtra filas individuales; para eso usá una máscara booleana.

**Clases:** [Clase 028 — Pandas: groupby (split-apply-combine)](../../classes/parte-0-prerrequisitos/028-pandas-groupby-split-apply-combine/README.md)

**Términos asociados:** [`filter`](f.md#t-filter) · [Split-apply-combine](s.md#t-splitapplycombine) · [`agg` (= aggregate)](a.md#t-aggaggregate) · [Máscara booleana](m.md#t-mascarabooleana)

**Contenidos asociados:** Split-apply-combine: el patrón; `agg` (= aggregate); `transform`; `filter`; `apply`: el más flexible, el más lento; Múltiples columnas de agrupación

**Fuentes de la clase 028:**

- VanderPlas, **cap. 3** § 3.9.
- [pandas groupby user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/groupby.html)
- Wickham, ["The split-apply-combine strategy for data analysis"](https://www.jstatsoft.org/article/view/v040i01) (J Stat Software, 2011).

<a id="t-filtro"></a>

## Filtro

Diccionario que describe qué documentos buscás.

Es el diccionario con el que le decís a MongoDB qué documentos te interesan. Cada clave es un campo y su valor la condición, ya sea igualdad o un operador. Un diccionario vacío selecciona todo. Se usa en búsquedas, conteos, actualizaciones y borrados, así que conviene probarlo primero con `find` antes de modificar datos. Para campos anidados usá la notación de punto, y para varias condiciones sobre un mismo elemento de lista, `$elemMatch`.

**Ejemplo:** `productos.find({"stock.central": {"$gt": 0}})`

**Cuidado:** Un `delete_many({})` borra todos los documentos de la colección.

**Clases:** [Clase 046 — NoSQL: MongoDB con pymongo](../../classes/parte-0-prerrequisitos/046-nosql-mongodb-con-pymongo/README.md)

**Términos asociados:** [Operador (`$gt`, `$in`, `$elemMatch`)](o.md#t-operadorgtinelemmatch) · [`$elemMatch`](simbolos.md#t-elemmatch) · [Colección](c.md#t-coleccion)

**Contenidos asociados:** SQL vs NoSQL — cuándo cada uno; Modelo documento: collections + docs JSON; pymongo: connect, insert_one, find, update_one; Operadores de query: $gt/$lt/$in/$regex; Aggregation pipeline; Cuándo NO usar Mongo

**Fuentes de la clase 046:**

- [pymongo docs](https://pymongo.readthedocs.io/)
- [MongoDB query operators](https://www.mongodb.com/docs/manual/reference/operator/query/)
- [mongomock](https://github.com/mongomock/mongomock)
- Bradshaw, *MongoDB: The Definitive Guide* 3e, cap. 1.

<a id="t-filtrokernel"></a>

## Filtro (kernel)

Tabla chica de pesos que se desliza sobre la entrada.

Conectar cada píxel con cada neurona requiere demasiados parámetros e ignora que los patrones pueden aparecer en cualquier parte. Un filtro es una tabla pequeña de pesos que se desliza por la entrada, multiplica y suma en cada posición y genera un mapa que indica dónde aparece cierto patrón. Los pesos se comparten y se aprenden. Se usa en imágenes y también en secuencias o audio.

**Cuidado:** Cada filtro abarca todos los canales de entrada, no solo uno, salvo en convoluciones depthwise.

**Clases:** [Clase 128 — Capas convolucionales, filtros, feature maps](../../classes/parte-2-deep-learning/128-capas-convolucionales-filtros-feature-maps/README.md)

**Términos asociados:** [Canal](c.md#t-canal) · [Stride](s.md#t-stride) · [Padding](p.md#t-padding) · [Campo receptivo](c.md#t-camporeceptivo) · [Conv1D](c.md#t-conv1d)

**Fuentes de la clase 128:**

- Géron, **cap. 14** — *Deep Computer Vision Using Convolutional Neural Networks*.
- LeCun et al. (1998), *Gradient-based learning applied to document recognition* — LeNet, paper canónico.
- [Keras Conv2D](https://keras.io/api/layers/convolution_layers/convolution2d/).
- [CS231n CNN notes](https://cs231n.github.io/convolutional-networks/) — referencia clásica de Stanford.

<a id="t-finetuning"></a>

## Fine-tuning

Descongelar y seguir entrenando con pasos pequeños.

Adapta un modelo preentrenado a tu tarea aprovechando lo que ya aprendió. Después de entrenar la parte nueva, descongelás parte o toda la base y seguís entrenando con una tasa de aprendizaje bastante menor, para corregir sin borrar el conocimiento previo. Conviene cuando tus datos difieren del dominio original o cuando entrenar solo la cabeza no alcanza. En modelos grandes de lenguaje, técnicas como LoRA permiten hacerlo entrenando muchos menos parámetros.

**Cuidado:** Una tasa de aprendizaje alta puede causar olvido catastrófico de lo preentrenado.

**Clases:** [Clase 112 — Transfer learning, unsupervised pretraining](../../classes/parte-2-deep-learning/112-transfer-learning-unsupervised-pretraining/README.md) · [Clase 131 — Transfer learning con CNNs preentrenadas](../../classes/parte-2-deep-learning/131-transfer-learning-con-cnns-preentrenadas/README.md) · [Clase 149 — LoRA / QLoRA: fine-tuning eficiente de LLMs](../../classes/parte-2-deep-learning/149-lora-qlora-fine-tuning-eficiente/README.md) · [Clase 231 — Capstone 3: visión por computadora con transfer learning](../../classes/parte-8-capstones/231-capstone-3-vision-por-computadora-con-transfer-learning/README.md)

**Términos asociados:** [Congelar](c.md#t-congelar) · [Cabeza](c.md#t-cabeza) · [LoRA](l.md#t-lora) · [Tarea de origen y de destino](t.md#t-tareadeorigenydedestino)

**Fuentes de la clase 112:**

- Géron, **cap. 11** — *Reusing Pretrained Layers*.
- [Keras Applications](https://keras.io/api/applications/) — catálogo de modelos preentrenados.
- Pan & Yang (2010), *A Survey on Transfer Learning*, IEEE TKDE.
- Chen et al. (2020), *A Simple Framework for Contrastive Learning of Visual Representations (SimCLR)*, ICML.
- He et al. (2022), *Masked Autoencoders Are Scalable Vision Learners (MAE)*, CVPR.

<a id="t-firstclassobject"></a>

## First-class object

En Python, funciones son ciudadanos de primera clase: se asignan a variables (`f = saludar`), se pasan como argumento (`sorted(xs, key=f)`), se retornan de otras funciones. Esto habilita callbacks, decoradores y closures.

Que las funciones sean objetos como cualquier otro permite pasar comportamiento como dato. Podés guardarlas en un diccionario, entregarlas como criterio de ordenamiento o fabricar una función desde otra. Esto evita largas cadenas de condiciones y es la base de callbacks y decoradores. Fijate en los paréntesis: el nombre solo refiere a la función, mientras que con paréntesis la ejecutás y obtenés su resultado.

**Ejemplo:** Un diccionario asocia `"suma"` y `"max"` con las funciones `sum` y `max` para elegir cuál aplicar.

**Cuidado:** Escribir `key=f()` cuando querías pasar `key=f`.

**Clases:** [Clase 008 — Funciones: args, kwargs, lambdas, closures](../../classes/parte-0-prerrequisitos/008-funciones-args-kwargs-lambdas-closures/README.md)

**Términos asociados:** [Función](f.md#t-funcion) · [Callback](c.md#t-callback) · [Decorador](d.md#t-decorador) · [Closure](c.md#t-closure)

**Contenidos asociados:** Argumentos: posicional, keyword, default; `*args` y `**kwargs`; Keyword-only con `*` separador; Funciones como objetos; Lambdas: dónde sí y dónde no; Closures: capturando scope

**Fuentes de la clase 008:**

- Ramalho, *Fluent Python* 2e — caps. 7 y 9.
- [Python docs — More on Defining Functions](https://docs.python.org/3.12/tutorial/controlflow.html#more-on-defining-functions)
- [PEP 3102 — Keyword-Only Arguments](https://peps.python.org/pep-3102/)

<a id="t-fittransform"></a>

## `fit` / `transform`

Aprender un estadístico / aplicarlo.

Son las dos mitades de un preprocesamiento. `fit` calcula lo necesario a partir de los datos, como medias o categorías, y `transform` aplica eso a cualquier conjunto. Separarlas permite aprender solo con entrenamiento y tratar igual a validación, prueba y producción. `fit_transform` combina ambas y se usa en entrenamiento. En algunos transformadores, como `TargetEncoder`, su resultado difiere a propósito de llamar `fit` y luego `transform`.

**Ejemplo:** `esc.fit_transform(X_train)` y después `esc.transform(X_test)`

**Cuidado:** Hacer `fit` sobre test o sobre todos los datos filtra información.

**Clases:** [Clase 054 — Proyecto end-to-end: visión, datos, exploración, preparación](../../classes/parte-1-machine-learning-clasico/054-proyecto-end-to-end-vision-datos-exploracion-preparacion/README.md)

**Términos asociados:** [`Pipeline` (sklearn)](p.md#t-pipelinesklearn) · [`StandardScaler`](s.md#t-standardscaler) · [Entrenar (`fit`)](e.md#t-entrenarfit) · [Cross fitting](c.md#t-crossfitting)

**Contenidos asociados:** Framing del problema; EDA: describe, hist, corr, geo plot; Stratified split por income bucket; Limpieza: NaN, outliers, tipos; Encoding categórico (`OneHotEncoder`, `OrdinalEncoder`); Scaling (`StandardScaler`, `MinMaxScaler`); Pipelines + `ColumnTransformer`

**Fuentes de la clase 054:**

- Géron, **cap. 2** — *End-to-End Machine Learning Project* (California Housing).
- [sklearn — `Pipeline` y `ColumnTransformer`](https://scikit-learn.org/1.8/modules/compose.html)
- [sklearn — `impute` (`SimpleImputer`, `KNNImputer`, `IterativeImputer`)](https://scikit-learn.org/1.8/modules/impute.html)
- [sklearn — `TargetEncoder`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.TargetEncoder.html)
- [`category_encoders` docs](https://contrib.scikit-learn.org/category_encoders/)
- Rubin, D. B. (1976). *Inference and missing data*. Biometrika.

<a id="t-fitintercepttrue"></a>

## `fit_intercept=True`

Agrega automáticamente la columna de unos. Si tus features ya están centradas en cero (mean=0), podés ponerlo en `False`. Default `True` — dejalo así salvo que sepas lo que hacés.

Permite que el modelo no esté obligado a predecir cero cuando todas las variables valen cero. Con esta opción, scikit-learn estima además un término independiente sin que agregues la columna de unos. Dejala activada en general. Desactivala solo si sabés que la relación pasa por el origen o si los datos ya fueron centrados correctamente, incluido el objetivo: centrar solo las variables no elimina la necesidad del intercepto.

**Cuidado:** Si las entradas están centradas pero el objetivo no, desactivarlo sesga las predicciones.

**Clases:** [Clase 069 — Regresión lineal: ecuación normal vs gradient descent](../../classes/parte-1-machine-learning-clasico/069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md)

**Términos asociados:** [Intercepto (`θ₀`)](i.md#t-intercepto) · [`LinearRegression` (sklearn)](l.md#t-linearregressionsklearn) · [`coef_`](c.md#t-coef) · [Matriz de diseño (`X`)](m.md#t-matrizdedisenox)

**Contenidos asociados:** Hipótesis lineal y notación vectorial; MSE como función de costo; Ecuación normal (forma cerrada); Pseudoinversa SVD; Gradient descent (intuición); Complejidad computacional

**Fuentes de la clase 069:**

- Géron, **cap. 4** § *Linear Regression*, *The Normal Equation*, *Computational Complexity*.
- [sklearn LinearRegression](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LinearRegression.html)
- [NumPy `linalg.pinv`](https://numpy.org/doc/2.4/reference/generated/numpy.linalg.pinv.html)
- [Wikipedia — Moore-Penrose pseudoinverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse)

<a id="t-flashattention"></a>

## FlashAttention

Forma de calcular la misma atención sin guardar la matriz completa.

La atención clásica construye una matriz de puntajes cuyo tamaño crece con el cuadrado del largo, y moverla por la memoria de la GPU es lento. FlashAttention calcula el mismo resultado por bloques que caben en memoria rápida, sin guardar la matriz completa. Reduce memoria y tiempo, sobre todo en secuencias largas. La usás a través de implementaciones como SDPA o la librería flash-attn, según hardware y versiones.

**Cuidado:** La cantidad de operaciones sigue siendo cuadrática; lo que mejora es el uso de memoria. Requiere soporte de hardware.

**Clases:** [Clase 144 — Flash Attention v2/v3, RoPE, GQA: el motor de los LLMs modernos](../../classes/parte-2-deep-learning/144-flash-attention-rope-gqa-llm-engines/README.md)

**Términos asociados:** [SDPA](s.md#t-sdpa) · [KV cache](k.md#t-kvcache) · [VRAM](v.md#t-vram) · [Query (`Q`)](q.md#t-queryq)

**Fuentes de la clase 144:**

- Dao et al. (2022, 2023, 2024), *FlashAttention v1/v2/v3*.
- Su et al. (2021), *RoFormer: Enhanced Transformer with Rotary Position Embedding*.
- Ainslie et al. (2023), *GQA: Training Generalized Multi-Query Transformer Models*.
- Touvron et al. (2023), *Llama 2*.

<a id="t-flowprefect"></a>

## Flow (Prefect)

Una función Python que coordina tareas.

Es el contenedor principal de trabajo en Prefect: una función de Python decorada que llama tareas y otros pasos, y cuya ejecución queda registrada con estado y logs. Permite usar condicionales y bucles normales, por lo que envuelve código existente con poca ceremonia y soporta flujos dinámicos. Elegilo cuando el centro del problema son las acciones a coordinar; si pensás en tablas y su linaje, los assets de Dagster pueden encajar mejor.

**Cuidado:** Para que un despliegue se ejecute debe haber un worker o proceso atendiéndolo.

**Clases:** [Clase 209 — Pipelines con Prefect o Dagster](../../classes/parte-5-ingenieria-de-datos/209-pipelines-con-prefect-o-dagster/README.md)

**Términos asociados:** [Task](t.md#t-task) · [Orquestador](o.md#t-orquestador) · [Asset (Dagster)](a.md#t-assetdagster) · [Decorador](d.md#t-decorador)

**Contenidos asociados:** Prefect 3: flows, tasks, deployments; Work pools + workers; Dagster: asset-oriented vs task-oriented; Software-defined assets (SDA); Scheduling: cron, interval, event-driven; Cuándo migrar de Airflow

**Fuentes de la clase 209:**

- [Prefect 3 docs](https://docs.prefect.io/) — empezar por *Quickstart*.
- [Dagster docs](https://docs.dagster.io/) — *Concepts → Assets*.
- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 8**.
- [*Prefect vs Airflow* (Prefect, 2024)](https://www.prefect.io/blog/airflow-vs-prefect) — sesgado pero útil.
- [`dagster-dbt` integration](https://docs.dagster.io/integrations/dbt) — el combo más usado.

<a id="t-fn"></a>

## FN

Positivo real que se escapó.

Son los positivos que el modelo dejó pasar, por ejemplo un fraude aprobado como operación normal. Reducen el recall. Importan especialmente cuando no detectar tiene consecuencias graves, como en diagnóstico o seguridad. Podés reducirlos bajando el umbral, dando más peso a la clase positiva o mejorando las variables, aceptando normalmente más falsas alarmas. En producción a veces cuesta descubrirlos, porque nadie revisa lo que fue clasificado como negativo.

**Clases:** [Clase 063 — Métricas: confusion matrix, precision, recall, F1](../../classes/parte-1-machine-learning-clasico/063-metricas-confusion-matrix-precision-recall-f1/README.md)

**Términos asociados:** [TP / FP / TN / FN](t.md#t-tpfptnfn) · [Recall](r.md#t-recall) · [Umbral](u.md#t-umbral) · [TPR](t.md#t-tpr)

**Contenidos asociados:** Confusion matrix (TP/FP/TN/FN); Precision = TP / (TP+FP); Recall = TP / (TP+FN); F1 y F-beta; `classification_report` y macro/weighted avg; Accuracy y por qué falla con clases desbalanceadas; Class imbalance: class_weight, SMOTE, threshold tuning

**Fuentes de la clase 063:**

- Géron, **cap. 3** — *Performance Measures*, *Confusion Matrix*, *Precision and Recall*, *The Precision/Recall Trade-off*.
- [scikit-learn — Classification metrics](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)
- [imbalanced-learn — User guide](https://imbalanced-learn.org/0.14/user_guide.html)
- [imbalanced-learn — SMOTE](https://imbalanced-learn.org/0.14/references/generated/imblearn.over_sampling.SMOTE.html)
- Chawla et al. (2002), *SMOTE: Synthetic Minority Over-sampling Technique*, JAIR 16.

<a id="t-fold"></a>

## Fold

Cada una de las K partes en que se divide el conjunto de desarrollo.

Es cada una de las partes en que se divide el conjunto de desarrollo para validación cruzada. En cada ronda un fold queda para evaluar y los demás para entrenar. Observar el puntaje de cada uno, además del promedio, revela inestabilidad o subgrupos difíciles. En stacking, los folds permiten generar predicciones de cada modelo base sobre filas que no vio, que luego alimentan al modelo final. Elegí cómo formarlos según clases, grupos o tiempo.

**Ejemplo:** `KFold(n_splits=5, shuffle=True, random_state=42)`

**Cuidado:** No mezcles filas al azar si son una serie temporal.

**Clases:** [Clase 052 — Testing, validación, hyperparameter tuning, no free lunch theorem](../../classes/parte-1-machine-learning-clasico/052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem/README.md) · [Clase 057 — Fine-tuning: grid search y randomized search](../../classes/parte-1-machine-learning-clasico/057-fine-tuning-grid-search-randomized-search/README.md) · [Clase 090 — Stacking (stacked generalization)](../../classes/parte-1-machine-learning-clasico/090-stacking/README.md)

**Términos asociados:** [Cross-validation (CV)](c.md#t-crossvalidationcv) · [Folds pareados](f.md#t-foldspareados) · [Score de CV](s.md#t-scoredecv) · [Cross fitting](c.md#t-crossfitting)

**Contenidos asociados:** Train / validation / test split; `KFold` y `StratifiedKFold`; `cross_val_score` y `cross_validate`; `GridSearchCV` vs `RandomizedSearchCV`; Pipeline + CV (evitar leakage del scaler); No free lunch theorem

**Fuentes de la clase 052:**

- Géron, *Hands-On ML*, **cap. 2** — End-to-End ML Project (sección "Better Evaluation Using Cross-Validation").
- [sklearn — Cross-validation user guide](https://scikit-learn.org/1.8/modules/cross_validation.html)
- [sklearn — `TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
- [sklearn — `GridSearchCV` / `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/grid_search.html)
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
- Wolpert (1996), *The Lack of A Priori Distinctions Between Learning Algorithms*.

<a id="t-foldin"></a>

## Fold-in

Calcular el vector de un usuario nuevo sin reentrenar todo.

Permite personalizar a un usuario nuevo en un modelo de factorización sin reentrenar todo. Se dejan fijos los vectores de ítem y se resuelve solo el vector de esa persona con sus interacciones, igual que un paso de ALS. Es rápido y apto para el momento de la consulta. Necesita algo de historial: sin interacciones el resultado es el vector cero, y con muy pocas puede perder contra la popularidad.

**Cuidado:** No resuelve ítems ni patrones que el modelo nunca aprendió: igual hay que reentrenar periódicamente.

**Clases:** [Clase 221 — Cold-start problem](../../classes/parte-6-sistemas-de-recomendacion/221-cold-start-problem/README.md)

**Términos asociados:** [ALS](a.md#t-als) · [`P` y `Q`](p.md#t-pyq) · [Cold start](c.md#t-coldstart) · [Onboarding](o.md#t-onboarding)

**Contenidos asociados:** 3 tipos de cold-start; Popularity fallback; Bayesian shrinkage para popularity; Onboarding: preguntar al user; Content-based para item cold-start; Bandits para explorar

**Fuentes de la clase 221:**

- Schein, A. et al. *Methods and Metrics for Cold-Start Recommendations* (SIGIR 2002).
- Aggarwal *Recommender Systems: The Textbook* (Springer, 2016), **cap. 13** — *Advanced Topics* (incluye cold-start).
- Sutton & Barto, *Reinforcement Learning: An Introduction* (2nd ed., 2018), **cap. 2** — Multi-armed bandits.
- [Vowpal Wabbit contextual bandits](https://vowpalwabbit.org/docs/vowpal_wabbit/python/9.11.2/tutorials/python_Contextual_bandits_and_Vowpal_Wabbit.html).
- *Two Decades of Recommender Systems at Amazon* (Smith & Linden, IEEE, 2017) — perspectiva histórica.

<a id="t-foldspareados"></a>

## Folds pareados

Comparar dos modelos sobre exactamente las mismas particiones.

Es comparar modelos usando exactamente las mismas particiones. Así la diferencia entre ellos no se confunde con que uno haya recibido folds más fáciles, y podés mirar fold por fold quién gana y por cuánto. En scikit-learn definí un objeto de partición con semilla fija y pasalo a todas las evaluaciones. Es más informativo que comparar solo dos promedios de ejecuciones separadas.

**Ejemplo:** `cv = KFold(10, shuffle=True, random_state=42)` usado para ambos modelos.

**Cuidado:** Los folds comparten datos de entrenamiento, así que una prueba estadística simple sobre las diferencias puede ser demasiado optimista.

**Clases:** [Clase 056 — Selección y entrenamiento de modelo](../../classes/parte-1-machine-learning-clasico/056-seleccion-y-entrenamiento-de-modelo/README.md)

**Términos asociados:** [Fold](f.md#t-fold) · [Cross-validation (CV)](c.md#t-crossvalidationcv) · [Baseline model](b.md#t-baselinemodel)

**Contenidos asociados:** Entrenar baseline `LinearRegression` y medir RMSE en train; `DecisionTreeRegressor` con RMSE = 0 en train; `cross_val_score(..., cv=10, scoring='neg_root_mean_squared_error')`; `RandomForestRegressor` y comparación con los anteriores; `learning_curve` — train vs validation score vs tamaño de muestra; `validation_curve` — score vs un hiperparámetro; Decidir cuándo pasar a HPO vs cuándo seguir feature-engineering

**Fuentes de la clase 056:**

- Géron, **cap. 2** § *Select and Train a Model* + § *Better Evaluation Using Cross-Validation*.
- [sklearn `cross_val_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_score.html)
- [sklearn `learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html)
- [sklearn Scoring parameter](https://scikit-learn.org/1.8/modules/model_evaluation.html#scoring-parameter)
- [Model Cards for Model Reporting (Mitchell et al., 2019)](https://arxiv.org/abs/1810.03993)

<a id="t-folium"></a>

## folium

Wrapper Python de Leaflet.js. Mapas interactivos (zoom, pan, popups) embebidos en notebook como HTML. Ideal para exploración.

Resuelve la necesidad de explorar datos con ubicación sobre un mapa que se pueda mover y acercar, sin escribir JavaScript. Es una capa en Python sobre Leaflet: creás un mapa con un centro y un zoom, agregás marcadores, círculos o capas y el resultado es HTML que se ve en el notebook o se guarda como archivo. Usalo cuando importa el contexto de calles y relieve, o para revisar puntos uno por uno. Para tableros hechos con Plotly o Dash, los mapas de plotly se integran más directo.

**Ejemplo:** `mapa = folium.Map(location=[-35, -71.5], zoom_start=6)` y luego `mapa.save("mapa.html")`

**Cuidado:** Agregar muchísimos marcadores vuelve pesado el HTML.

**Clases:** [Clase 042 — Visualización geográfica (Plotly / folium)](../../classes/parte-0-prerrequisitos/042-visualizacion-geografica-plotly-folium/README.md)

**Términos asociados:** [Tile provider](t.md#t-tileprovider) · [Tile](t.md#t-tile) · [plotly geo](p.md#t-plotlygeo) · [Coordenadas geográficas (lat, lng)](c.md#t-coordenadasgeograficaslatlng)

**Contenidos asociados:** Sistemas de coordenadas: lat/lng; folium: mapa + markers + popups; folium choropleth con GeoJSON; plotly choropleth y scatter_geo; Tile providers (OSM, CartoDB); Cuándo geopandas

**Fuentes de la clase 042:**

- [folium docs](https://python-visualization.github.io/folium/)
- [plotly choropleth docs](https://plotly.com/python/choropleth-maps/)
- [Natural Earth GeoJSON](https://datahub.io/core/geo-countries)

<a id="t-fondobackground"></a>

## Fondo (*background*)

Datos de referencia que representan "no saber nada" del caso.

En explicaciones tipo Shapley es el punto de comparación: un conjunto de ejemplos que se usa para simular que no se conoce una variable, reemplazándola por sus valores y promediando la salida del modelo. De él sale la predicción base, y cada contribución se interpreta respecto de ella. Elegilo para que represente la población contra la que querés comparar, con un tamaño que el cálculo pueda soportar.

**Cuidado:** Cambiar el fondo puede cambiar los valores de Shapley sin que cambie el modelo: informá cuál usaste.

**Clases:** [Clase 205 — Interpretabilidad: SHAP, LIME, PDP, ICE](../../classes/parte-4-mlops/205-interpretabilidad-shap-lime-pdp-ice/README.md)

**Términos asociados:** [Predicción base](p.md#t-prediccionbase) · [Valor de Shapley (`φ`)](v.md#t-valordeshapley) · [Coalición](c.md#t-coalicion) · [Explicación local](e.md#t-explicacionlocal)

**Contenidos asociados:** Local vs global, model-agnostic vs specific; SHAP: TreeExplainer vs KernelExplainer; LIME para texto/imágenes; PDP + ICE: efecto marginal vs heterogeneidad; Endpoint `/explain` en producción; Comunicar a stakeholders no técnicos

**Fuentes de la clase 205:**

- Molnar, C. *Interpretable Machine Learning* (2ª ed., libro online gratis): https://christophm.github.io/interpretable-ml-book/
- Lundberg, S. & Lee, S. *A Unified Approach to Interpreting Model Predictions* (NIPS 2017) — SHAP.
- Ribeiro, M. et al. *"Why Should I Trust You?": Explaining the Predictions of Any Classifier* (KDD 2016) — LIME.
- [SHAP docs](https://shap.readthedocs.io/) — TreeExplainer, KernelExplainer, plots.
- [InterpretML / EBM](https://interpret.ml/) — modelos intrínsecamente interpretables (Microsoft Research).

<a id="t-forecasting"></a>

## Forecasting

Predecir valores futuros usando solo el pasado.

Es predecir valores futuros de una serie usando solo información disponible hasta el momento de la predicción. Se arma con ventanas: una cantidad de pasos pasados como entrada y un horizonte como objetivo. Podés usar modelos recurrentes, convolucionales o más simples. La evaluación debe respetar el tiempo, con cortes cronológicos, y comparar contra referencias ingenuas como repetir el último valor o el de la temporada anterior.

**Cuidado:** Mezclar al azar o normalizar con estadísticas de todo el período filtra el futuro.

**Clases:** [Clase 136 — Forecasting de series con RNN](../../classes/parte-2-deep-learning/136-forecasting-de-series-con-rnn/README.md)

**Términos asociados:** [Lookback (`L`)](l.md#t-lookbackl) · [Horizonte (`H`)](h.md#t-horizonteh) · [Naive estacional](n.md#t-naiveestacional) · [Backtesting](b.md#t-backtesting) · [Walk-forward](w.md#t-walkforward)

**Fuentes de la clase 136:**

- Géron, **cap. 15** — *Forecasting a Time Series*.
- Hyndman & Athanasopoulos (2021), *Forecasting: Principles and Practice* (libro gratuito).
- Lim et al. (2021), *Temporal Fusion Transformers*, IJF.
- Nie et al. (2023), *PatchTST*, ICLR.

<a id="t-formateador"></a>

## Formateador

Reordena espacios y saltos de línea con un estilo fijo.

Quita del camino las decisiones de estilo: sangrías, comillas, cortes de línea y espacios. Reescribe el archivo siguiendo reglas fijas sin pretender cambiar lo que hace. El beneficio principal es que todo el equipo produce código parecido y las diferencias en git muestran cambios reales. Configuralo para actuar al guardar. No busca errores de lógica ni variables sin usar; eso corresponde al linter y a las pruebas.

**Ejemplo:** Una llamada larga en una sola línea queda repartida de forma ordenada al guardar.

**Cuidado:** Reformatear todo el repositorio junto con una corrección y volver ilegible la revisión.

**Clases:** [Clase 005 — VS Code / Cursor para Python y Jupyter](../../classes/parte-0-prerrequisitos/005-vs-code-cursor-para-python-y-jupyter/README.md)

**Términos asociados:** [Linter](l.md#t-linter) · [ruff](r.md#t-ruff) · [Editor](e.md#t-editor)

**Contenidos asociados:** Selección de intérprete por workspace; Debugger gráfico vs `print`; Notebooks nativos en VS Code; ruff = linter + formatter en uno; Tests integrados (`pytest`); Extensiones esenciales; Cursor: cuándo sí

**Fuentes de la clase 005:**

- [VS Code Python docs](https://code.visualstudio.com/docs/python/python-tutorial)
- [VS Code Jupyter docs](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)
- [ruff docs](https://docs.astral.sh/ruff/)
- [Cursor docs](https://docs.cursor.com/)

<a id="t-formatoancho"></a>

## Formato ancho

Las categorías de un nivel repartidas en columnas.

Distribuye los valores de una categoría como columnas separadas, lo que facilita comparar a simple vista y presentar reportes. Es la forma típica de una tabla dinámica o una matriz para un mapa de calor. Se consigue con pivot, pivot_table o unstack. Para modelar o graficar por categorías suele convenir volver al formato largo, porque en el ancho la información queda escondida en los nombres de columna.

**Ejemplo:** Una fila por país y una columna por cada año es formato ancho.

**Cuidado:** Las combinaciones inexistentes aparecen como faltantes, que no siempre equivalen a cero.

**Clases:** [Clase 026 — Pandas: MultiIndex](../../classes/parte-0-prerrequisitos/026-pandas-multiindex/README.md) · [Clase 029 — Pandas: pivot tables y crosstab](../../classes/parte-0-prerrequisitos/029-pandas-pivot-tables-y-crosstab/README.md)

**Términos asociados:** [Formato largo](f.md#t-formatolargo) · [`pivot_table`](p.md#t-pivottable) · [`stack` / `unstack`](s.md#t-stackunstack) · [Heatmap de pivot](h.md#t-heatmapdepivot)

**Contenidos asociados:** MultiIndex: motivación; Construcción: tuples, arrays, from_product; Indexación: tuple selector; `stack` / `unstack` — pivot rápido; groupby + multiindex resultado; Cuándo aplanar

**Fuentes de la clase 026:**

- VanderPlas, **cap. 3** § 3.6.
- [pandas MultiIndex user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/advanced.html)

<a id="t-formatocolumnar"></a>

## Formato columnar

Guarda juntos los valores de una misma columna.

Organiza el almacenamiento por columnas en lugar de por filas. Como una consulta analítica suele usar pocas columnas de tablas anchas, puede leer solo esas y saltarse el resto. Además, los valores contiguos comparten tipo y se parecen, lo que mejora la compresión y el procesamiento por bloques. Es la elección típica para análisis; para insertar o modificar registros sueltos, un formato por filas suele ser más adecuado.

**Ejemplo:** Calcular el promedio de una columna en una tabla de cien columnas sin leer las otras noventa y nueve.

**Cuidado:** Columnar describe la disposición de los datos, no un formato de archivo único.

**Clases:** [Clase 034 — Parquet, Arrow, PyArrow, DuckDB](../../classes/parte-0-prerrequisitos/034-parquet-arrow-pyarrow-duckdb/README.md) · [Clase 214 — Formatos columnares: Parquet, Avro](../../classes/parte-5-ingenieria-de-datos/214-formatos-columnares-parquet-avro/README.md)

**Términos asociados:** [Parquet](p.md#t-parquet) · [Arrow](a.md#t-arrow) · [Formato por filas](f.md#t-formatoporfilas) · [Almacenamiento columnar](a.md#t-almacenamientocolumnar) · [Projection pushdown](p.md#t-projectionpushdown)

**Fuentes de la clase 034:**

- [Apache Arrow project](https://arrow.apache.org/)
- [Apache Parquet docs](https://parquet.apache.org/)
- [DuckDB docs](https://duckdb.org/docs/)
- McKinney (2017 blog), *Apache Arrow and the "10 Things I Hate About pandas"*.

<a id="t-formatolargo"></a>

## Formato largo

Una fila por cada combinación.

Organiza los datos con una fila por observación y columnas que dicen a qué categorías pertenece y cuál es su valor. Es cómodo para filtrar, agrupar y graficar, en especial con seaborn, donde una columna puede definir color o faceta. Agregar una categoría nueva suma filas, no columnas. Se obtiene desde el formato ancho con melt o stack. Es el que suele llamarse formato ordenado o tidy.

**Ejemplo:** Una tabla con columnas país, año y ventas, con una fila por cada par, está en formato largo.

**Cuidado:** Largo no implica desordenado ni duplicado: la repetición de etiquetas es parte del diseño.

**Clases:** [Clase 026 — Pandas: MultiIndex](../../classes/parte-0-prerrequisitos/026-pandas-multiindex/README.md) · [Clase 029 — Pandas: pivot tables y crosstab](../../classes/parte-0-prerrequisitos/029-pandas-pivot-tables-y-crosstab/README.md)

**Términos asociados:** [Formato ancho](f.md#t-formatoancho) · [`stack` / `unstack`](s.md#t-stackunstack) · [Tabla larga (*tidy*)](t.md#t-tablalargatidy)

**Contenidos asociados:** MultiIndex: motivación; Construcción: tuples, arrays, from_product; Indexación: tuple selector; `stack` / `unstack` — pivot rápido; groupby + multiindex resultado; Cuándo aplanar

**Fuentes de la clase 026:**

- VanderPlas, **cap. 3** § 3.6.
- [pandas MultiIndex user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/advanced.html)

<a id="t-formatoporfilas"></a>

## Formato por filas

Guarda juntos todos los campos de un registro.

Almacena de manera contigua todos los campos de cada registro, como hacen CSV, Avro o las bases transaccionales. Es práctico cuando se escribe o lee un registro completo por vez, como en mensajes que viajan de un sistema a otro. Para promediar una sola columna obliga a recorrer también las demás, y comprime peor que uno columnar. Elegí según el patrón de lectura y escritura.

**Ejemplo:** Avro para enviar registros uno a uno con un esquema que evoluciona.

**Clases:** [Clase 214 — Formatos columnares: Parquet, Avro](../../classes/parte-5-ingenieria-de-datos/214-formatos-columnares-parquet-avro/README.md)

**Términos asociados:** [Almacenamiento columnar](a.md#t-almacenamientocolumnar) · [Schema evolution](s.md#t-schemaevolution) · [OLTP](o.md#t-oltp) · [Parquet](p.md#t-parquet)

**Contenidos asociados:** Row vs columnar; Parquet anatomy: file > row group > column chunk > page; Compresión: snappy, zstd, gzip, lz4; Dictionary encoding, RLE; Avro: schema-first, row-based, compact binary; Schema evolution: forward/backward/full compat

**Fuentes de la clase 214:**

- [Parquet docs](https://parquet.apache.org/docs/) — file format spec.
- [Avro spec](https://avro.apache.org/docs/) — schema language.
- [PyArrow Parquet API](https://arrow.apache.org/docs/python/parquet.html).
- [Apache Iceberg](https://iceberg.apache.org/) — table format moderno.
- [*CSV is dead, long live Parquet* (mejor para 2026)](https://wesmckinney.com/blog/apache-arrow-pandas-internals/).

<a id="t-formatter"></a>

## Formatter

Define **cómo** se renderiza el log: `'%(asctime)s [%(levelname)s] %(name)s: %(message)s'`. Campos comunes: `asctime`, `levelname`, `name` (logger), `message`, `funcName`, `lineno`, `pathname`.

Decide qué información acompaña cada mensaje y en qué orden. Define una plantilla con campos como la fecha, el nivel y el módulo de origen, y se asigna a un handler. Un formato consistente permite buscar y filtrar los registros, y saber cuándo y dónde pasó algo. Incluí lo necesario para diagnosticar sin volver ilegible la línea. Cuidá que los mensajes no expongan contraseñas ni datos personales.

**Ejemplo:** Con `%(asctime)s %(levelname)s %(message)s` cada línea muestra hora, gravedad y texto.

**Cuidado:** Crear el formatter y olvidar asignarlo con `setFormatter`.

**Clases:** [Clase 012 — Logging](../../classes/parte-0-prerrequisitos/012-logging/README.md)

**Términos asociados:** [Handler](h.md#t-handler) · [Logger](l.md#t-logger) · [Log](l.md#t-log)

**Contenidos asociados:** `print` vs `logging`; Niveles: DEBUG/INFO/WARNING/ERROR/CRITICAL; Logger jerárquico por módulo; Handlers: consola, archivo, rotating; Formatters; `logging.basicConfig` y sus límites

**Fuentes de la clase 012:**

- [Logging HOWTO](https://docs.python.org/3.12/howto/logging.html)
- [Logging Cookbook](https://docs.python.org/3.12/howto/logging-cookbook.html)
- [`logging.config` — dictConfig](https://docs.python.org/3.12/library/logging.config.html)

<a id="t-forward"></a>

## Forward

Calcular la predicción y la pérdida con los parámetros actuales.

Es la primera mitad de un paso de entrenamiento: las entradas recorren la red capa por capa hasta producir la predicción, y con el objetivo se calcula la pérdida usando los parámetros actuales. Mientras tanto, el sistema de diferenciación registra las operaciones que luego permitirán calcular gradientes. En inferencia solo se hace esta parte, sin registrar nada. Si algo falla aquí, suele ser un problema de formas, tipos o dispositivo.

**Cuidado:** El forward no modifica los pesos entrenables, aunque capas como BatchNorm sí actualizan sus estadísticas en modo entrenamiento.

**Clases:** [Clase 121 — Custom training loops (+ PyTorch & PyTorch Lightning)](../../classes/parte-2-deep-learning/121-custom-training-loops/README.md)

**Términos asociados:** [Backward](b.md#t-backward) · [Optimizer step](o.md#t-optimizerstep) · [Loss](l.md#t-loss) · [Grafo de cómputo](g.md#t-grafodecomputo)

**Fuentes de la clase 121:**

- Géron, **cap. 12** — *Custom Training Loops*.
- [PyTorch tutorials](https://pytorch.org/tutorials/).
- [PyTorch Lightning docs](https://lightning.ai/docs/pytorch/2.5.6/).
- Falcon et al. (2019), *PyTorch Lightning*.
- [Hugging Face — Trainer (built on Lightning concepts)](https://huggingface.co/docs/transformers/v5.15.1/en/trainer).

<a id="t-fp"></a>

## FP

Negativo real marcado como positivo: falsa alarma.

Son las falsas alarmas: casos negativos que el modelo marcó como positivos, como un correo legítimo enviado a spam. Reducen la precision y aumentan el FPR. Prestales atención cuando actuar sin motivo cuesta dinero, tiempo de revisión o confianza del usuario. Para bajarlos podés subir el umbral o mejorar el modelo; lo primero suele hacer que se escapen más positivos, así que decidí según el costo relativo.

**Clases:** [Clase 063 — Métricas: confusion matrix, precision, recall, F1](../../classes/parte-1-machine-learning-clasico/063-metricas-confusion-matrix-precision-recall-f1/README.md)

**Términos asociados:** [TP / FP / TN / FN](t.md#t-tpfptnfn) · [Precision](p.md#t-precision) · [FPR](f.md#t-fpr) · [Umbral](u.md#t-umbral)

**Contenidos asociados:** Confusion matrix (TP/FP/TN/FN); Precision = TP / (TP+FP); Recall = TP / (TP+FN); F1 y F-beta; `classification_report` y macro/weighted avg; Accuracy y por qué falla con clases desbalanceadas; Class imbalance: class_weight, SMOTE, threshold tuning

**Fuentes de la clase 063:**

- Géron, **cap. 3** — *Performance Measures*, *Confusion Matrix*, *Precision and Recall*, *The Precision/Recall Trade-off*.
- [scikit-learn — Classification metrics](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)
- [imbalanced-learn — User guide](https://imbalanced-learn.org/0.14/user_guide.html)
- [imbalanced-learn — SMOTE](https://imbalanced-learn.org/0.14/references/generated/imblearn.over_sampling.SMOTE.html)
- Chawla et al. (2002), *SMOTE: Synthetic Minority Over-sampling Technique*, JAIR 16.

<a id="t-fpr"></a>

## FPR

De los negativos reales, la fracción marcada como positiva.

Mide cuántas falsas alarmas genera el modelo entre los casos que eran negativos. Se calcula como falsos positivos dividido falsos positivos más verdaderos negativos. Usalo cuando molestar o bloquear a alguien sin motivo tiene costo, y como eje horizontal de la curva ROC. Depende del umbral elegido: al bajarlo, sube o se mantiene. No lo confundas con la fracción de alarmas que son falsas, que se calcula sobre lo predicho como positivo.

**Cuidado:** Con muchísimos negativos, un FPR pequeño puede significar una enorme cantidad de falsas alarmas.

**Clases:** [Clase 060 — Model Cards y Responsible ML](../../classes/parte-1-machine-learning-clasico/060-model-cards-y-responsible-ml/README.md) · [Clase 066 — Curva ROC y AUC](../../classes/parte-1-machine-learning-clasico/066-curva-roc-y-auc/README.md)

**Términos asociados:** [TPR](t.md#t-tpr) · [FPR (False Positive Rate)](f.md#t-fprfalsepositiverate) · [Curva ROC](c.md#t-curvaroc) · [Precision](p.md#t-precision)

**Fuentes de la clase 060:**

- Mitchell, M., et al. (2018), *Model Cards for Model Reporting*, FAT* 2019.
- Gebru, T., et al. (2018), *Datasheets for Datasets*, CACM 2021.
- EU AI Act texto completo: <https://artificialintelligenceact.eu/>.
- NIST AI Risk Management Framework: <https://www.nist.gov/itl/ai-risk-management-framework>.
- HuggingFace Model Cards: <https://huggingface.co/docs/hub/model-cards>.

<a id="t-fprfalsepositiverate"></a>

## FPR (False Positive Rate)

Proporción de negativos reales clasificados erróneamente como positivos. `FPR = FP / (FP + TN) = 1 - especificidad`. Es el eje X de ROC.

Mide qué parte de los negativos reales recibe una alarma injusta o innecesaria. Es FP dividido FP más TN, el complemento de la especificidad, y ocupa el eje horizontal de la curva ROC. Usalo cuando querés limitar las molestias a casos normales, fijando un máximo tolerable y eligiendo el umbral que lo respete. Como no depende de cuántos positivos haya, puede verse bajo aunque las alarmas falsas sean mayoría.

**Clases:** [Clase 066 — Curva ROC y AUC](../../classes/parte-1-machine-learning-clasico/066-curva-roc-y-auc/README.md)

**Términos asociados:** [FPR](f.md#t-fpr) · [TPR (True Positive Rate / Recall / Sensibilidad)](t.md#t-tprtruepositiveraterecallsensibilidad) · [Curva ROC (Receiver Operating Characteristic)](c.md#t-curvarocreceiveroperatingcharacteristic) · [Precision](p.md#t-precision)

**Contenidos asociados:** TPR (recall) y FPR; Curva ROC con `roc_curve`; AUC con `roc_auc_score`; Diagonal de azar y modelo perfecto; ROC vs Precision-Recall; Comparación de modelos

**Fuentes de la clase 066:**

- Géron, **cap. 3** § *The ROC Curve* y § *Precision/Recall Trade-off*.
- [scikit-learn — `roc_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_curve.html)
- [scikit-learn — `roc_auc_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_auc_score.html)
- [scikit-learn — *Precision-Recall vs ROC*](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)
- Saito & Rehmsmeier (2015), *The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets*.

<a id="t-framing"></a>

## Framing

Traducir la necesidad a una tarea: qué predecir, con qué y cómo medir.

Es el paso de convertir una necesidad difusa en un problema que se pueda resolver con datos. Definís qué se predice, para qué decisión, con qué información disponible, en qué momento y cómo se medirá el éxito. También conviene preguntar si hace falta un modelo. Hacelo antes de tocar algoritmos, junto con quienes usarán el resultado. Un buen framing evita optimizar con precisión algo que no sirve.

**Ejemplo:** Pasar de reducir bajas a predecir qué clientes podrían irse en un plazo, para contactarlos.

**Cuidado:** Una variable fácil de medir puede ser un mal sustituto del objetivo real.

**Clases:** [Clase 054 — Proyecto end-to-end: visión, datos, exploración, preparación](../../classes/parte-1-machine-learning-clasico/054-proyecto-end-to-end-vision-datos-exploracion-preparacion/README.md)

**Términos asociados:** [Métrica vs función de costo](m.md#t-metricavsfunciondecosto) · [Etiqueta (`y`)](e.md#t-etiquetay) · [Baseline](b.md#t-baseline) · [EDA](e.md#t-eda)

**Contenidos asociados:** Framing del problema; EDA: describe, hist, corr, geo plot; Stratified split por income bucket; Limpieza: NaN, outliers, tipos; Encoding categórico (`OneHotEncoder`, `OrdinalEncoder`); Scaling (`StandardScaler`, `MinMaxScaler`); Pipelines + `ColumnTransformer`

**Fuentes de la clase 054:**

- Géron, **cap. 2** — *End-to-End Machine Learning Project* (California Housing).
- [sklearn — `Pipeline` y `ColumnTransformer`](https://scikit-learn.org/1.8/modules/compose.html)
- [sklearn — `impute` (`SimpleImputer`, `KNNImputer`, `IterativeImputer`)](https://scikit-learn.org/1.8/modules/impute.html)
- [sklearn — `TargetEncoder`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.TargetEncoder.html)
- [`category_encoders` docs](https://contrib.scikit-learn.org/category_encoders/)
- Rubin, D. B. (1976). *Inference and missing data*. Biometrika.

<a id="t-frecuencia"></a>

## Frecuencia

Cada cuánto hay un dato: diario, semanal, mensual.

Indica el espaciado temporal de las observaciones. Determina qué patrones podés ver, cómo interpretar los desplazamientos y qué ventanas tienen sentido. En pandas se escribe con códigos como D para día, h para hora o ME para fin de mes. Antes de modelar conviene comprobar que sea regular y decidir cómo tratar los intervalos sin registro. El método asfreq permite imponer una y hacer visibles los huecos.

**Ejemplo:** Un shift de uno significa un día en datos diarios y un mes en datos mensuales.

**Cuidado:** Si faltan fechas, desplazar una fila no equivale a retroceder un período.

**Clases:** [Clase 031 — Pandas: series de tiempo, resampling, rolling](../../classes/parte-0-prerrequisitos/031-pandas-series-de-tiempo-resampling-rolling/README.md)

**Términos asociados:** [Resampling](r.md#t-resampling) · [`DatetimeIndex`](d.md#t-datetimeindex) · [Serie temporal](s.md#t-serietemporal) · [Horizonte](h.md#t-horizonte)

**Contenidos asociados:** `pd.to_datetime` con errors='coerce'; DatetimeIndex y slicing por fecha; Resampling: 'D', 'W', 'ME', 'QE', 'YE', 'h'; Rolling windows; `shift` y `diff`; Timezones: localize → convert

**Fuentes de la clase 031:**

- VanderPlas, **cap. 3** § 3.12.
- [pandas Time Series user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/timeseries.html)

<a id="t-frecuenciademuestreo"></a>

## Frecuencia de muestreo

Cuántos números por segundo describen el audio.

El audio digital es una lista de mediciones de la señal tomadas a intervalos regulares. La frecuencia de muestreo dice cuántas por segundo, en hercios, y limita las frecuencias que se pueden representar: hasta la mitad de ese valor. Whisper espera 16 kHz en mono, así que hay que remuestrear al cargar. Verificarla evita errores silenciosos al combinar archivos de distintas fuentes.

**Ejemplo:** A 16 kHz, un segundo de audio mono son 16 000 muestras.

**Cuidado:** Declarar una frecuencia que no es la real cambia la velocidad percibida y arruina la transcripción.

**Clases:** [Clase 147 — Whisper: ASR, transcripción, traducción de audio](../../classes/parte-2-deep-learning/147-whisper-asr-audio-transcripcion-traduccion/README.md)

**Términos asociados:** [Espectrograma](e.md#t-espectrograma) · [ASR](a.md#t-asr) · [Escala mel](e.md#t-escalamel) · [Preprocesamiento](p.md#t-preprocesamiento)

**Fuentes de la clase 147:**

- Radford et al. (2022), *Robust Speech Recognition via Large-Scale Weak Supervision*, OpenAI.
- [Whisper repo](https://github.com/openai/whisper).
- [Distil-Whisper](https://github.com/huggingface/distil-whisper).
- [Insanely Fast Whisper](https://github.com/Vaibhavs10/insanely-fast-whisper).

<a id="t-frontend"></a>

## Frontend

La interfaz visual (Notebook clásico, JupyterLab, VS Code, Cursor, Colab). Todas hablan el mismo protocolo con el kernel — puedes cambiar de frontend sin perder datos si guardas el `.ipynb`.

Es la parte que ves y tocás: dónde escribís celdas, apretás ejecutar y mirás gráficos. No hace los cálculos; los pide al kernel mediante un protocolo común. Gracias a esa separación podés abrir el mismo archivo `.ipynb` en JupyterLab, VS Code u otra interfaz según tu comodidad. Elegilo por funciones de edición, depuración o colaboración. Recordá que cada uno puede estar conectado a un kernel distinto, aunque el documento sea el mismo.

**Ejemplo:** Empezás un análisis en JupyterLab y lo continuás en VS Code seleccionando el kernel del mismo entorno.

**Cuidado:** Creer que al cambiar de interfaz las variables viajan dentro del archivo; viven en la memoria del kernel.

**Clases:** [Clase 002 — Jupyter y JupyterLab — kernels, magics, debugging, profiling](../../classes/parte-0-prerrequisitos/002-jupyter-y-jupyterlab-kernels-magics-debugging-profiling/README.md)

**Términos asociados:** [Kernel](k.md#t-kernel) · [Notebook](n.md#t-notebook) · [Editor](e.md#t-editor)

**Contenidos asociados:** Kernel ↔ frontend ↔ servidor; Modo comando vs modo edición + atajos; Magics line (`%`) vs cell (`%%`); `%timeit` y `%%time`; `%debug` + pdb; `%prun` y `%lprun`; Registro de kernels por venv

**Fuentes de la clase 002:**

- VanderPlas, **cap. 1** — *IPython: Beyond Normal Python*.
- [IPython magics reference](https://ipython.readthedocs.io/en/9.12.0/interactive/magics.html)
- [JupyterLab user guide](https://jupyterlab.readthedocs.io/)

<a id="t-frontera"></a>

## Frontera

Valor que debe superar `z` para declarar un efecto en una mirada.

Es el valor que el estadístico z debe superar para declarar un efecto en una mirada determinada de un diseño secuencial. Se calcula con reglas fijadas de antemano para que el riesgo total de falso positivo no pase de alfa. Algunas, como O'Brien-Fleming, son muy exigentes al principio; la de Pocock reparte la exigencia de forma más pareja. Usá una librería probada.

**Cuidado:** Cambiar la regla o decidir las miradas según lo observado puede invalidar la garantía.

**Clases:** [Clase 186 — CUPED, sequential testing, always-valid p-values](../../classes/parte-3-estadistica-inferencial/186-cuped-sequential-testing-always-valid-p-values/README.md)

**Términos asociados:** [Mirada (look)](m.md#t-miradalook) · [α](simbolos.md#t-α) · [p-value siempre válido](p.md#t-pvaluesiemprevalido)

**Fuentes de la clase 186:**

- Deng, Xu, Kohavi & Walker (2013), *Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data*, WSDM.
- Howard, Ramdas, McAuliffe & Sekhon (2021), *Time-uniform, nonparametric, nonasymptotic confidence sequences*, Annals of Statistics.
- Kohavi, Tang & Xu (2020), *Trustworthy Online Controlled Experiments*, Cambridge.
- [confseq](https://github.com/gostevehoward/confseq).

<a id="t-fueradealcance"></a>

## Fuera de alcance

Usos para los que el modelo no debe emplearse.

Previene que un modelo se use para algo que nunca se evaluó. Es la sección de la documentación que enumera, de forma explícita, usos, poblaciones o contextos donde no corresponde aplicarlo. Escribila al preparar la model card y revisala cuando alguien proponga reutilizar el modelo en otro producto. Ayuda a compliance y a negocio a decidir sin leer código. No bloquea nada por sí sola: si el riesgo es serio, sumá controles técnicos.

**Clases:** [Clase 060 — Model Cards y Responsible ML](../../classes/parte-1-machine-learning-clasico/060-model-cards-y-responsible-ml/README.md)

**Términos asociados:** [Model card](m.md#t-modelcard) · [Governance](g.md#t-governance) · [Subgrupo](s.md#t-subgrupo)

**Fuentes de la clase 060:**

- Mitchell, M., et al. (2018), *Model Cards for Model Reporting*, FAT* 2019.
- Gebru, T., et al. (2018), *Datasheets for Datasets*, CACM 2021.
- EU AI Act texto completo: <https://artificialintelligenceact.eu/>.
- NIST AI Risk Management Framework: <https://www.nist.gov/itl/ai-risk-management-framework>.
- HuggingFace Model Cards: <https://huggingface.co/docs/hub/model-cards>.

<a id="t-fugaleakage"></a>

## Fuga (*leakage*)

Información que no vas a tener al predecir y que se cuela al entrenar.

Ocurre cuando el entrenamiento accede a información que no existirá al predecir o que proviene del conjunto de evaluación. Las métricas salen excelentes y el modelo falla en uso real. Aparece al ajustar transformaciones con todos los datos, usar variables posteriores al evento, mezclar filas del mismo individuo o barajar series. Prevenila separando primero, usando pipelines y partiendo por tiempo o grupo.

**Ejemplo:** Usar la fecha de cancelación para predecir si alguien cancelará.

**Cuidado:** Una métrica sospechosamente perfecta merece buscar fuga antes de celebrar.

**Clases:** [Clase 229 — Capstone 1: problema tabular end-to-end (EDA, modelo, API, dashboard)](../../classes/parte-8-capstones/229-capstone-1-problema-tabular-end-to-end-eda-modelo-api-dashboard/README.md)

**Términos asociados:** [Leakage](l.md#t-leakage) · [Target leakage](t.md#t-targetleakage) · [Leak temporal](l.md#t-leaktemporal) · [Point-in-time](p.md#t-pointintime) · [`Pipeline` (sklearn)](p.md#t-pipelinesklearn)

**Contenidos asociados:** EDA; Feature engineering; Modelo + tuning; Tracking + Model Card; API FastAPI; Dashboard + CI

**Fuentes de la clase 229:**

- Huyen, C. *Designing Machine Learning Systems* (O'Reilly, 2022) — caps. 4 (Training Data), 5 (Feature Engineering), 7 (Model Deployment).
- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow*, 3ª ed. (O'Reilly, 2022) — caps. 2-3, el end-to-end project canónico.
- [MLflow Tracking](https://mlflow.org/docs/2.19.0/tracking.html) — runs, params, metrics, artifacts.
- [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) — Pydantic v2 + OpenAPI auto.
- [Streamlit docs](https://docs.streamlit.io/) — `cache_resource`, `cache_data`, layout.
- Mitchell, M. et al. [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993) (FAT* 2019) — el template oficial.

<a id="t-fugadegradiente"></a>

## Fuga de gradiente

Reconstruir datos a partir de lo que un cliente envía.

Es un ataque en el que se reconstruye información privada a partir de los gradientes o actualizaciones que envía un cliente. En casos simples, como regresión logística con un solo ejemplo, el dato se recupera casi exacto dividiendo gradientes. Muestra que no compartir registros no basta. Se combate con agregación segura, privacidad diferencial con recorte y contabilidad, y lotes mayores, cada cosa con sus costos.

**Cuidado:** Agregar ruido sin recortar ni contabilizar no da ninguna garantía formal.

**Clases:** [Clase 226 — Federated learning: intro](../../classes/parte-7-etica-fairness-privacidad/226-federated-learning-intro/README.md)

**Términos asociados:** [Cliente](c.md#t-cliente) · [Servidor](s.md#t-servidor) · [`ε` (épsilon)](simbolos.md#t-epsilon) · [Gradiente](g.md#t-gradiente)

**Contenidos asociados:** Setup FL: server + clientes + rondas; FedAvg: muestreo, local epochs, agregación ponderada; Cross-device vs cross-silo; Heterogeneidad: non-IID + system + partial; Ataques: model poisoning, gradient leakage (DLG); Defensas: secure aggregation, DP, Krum/Median

**Fuentes de la clase 226:**

- McMahan, B., Moore, E., Ramage, D., Hampson, S., Arcas, B. *Communication-Efficient Learning of Deep Networks from Decentralized Data* (AISTATS 2017) — el paper original de FedAvg: <https://arxiv.org/abs/1602.05629>.
- Kairouz, P. et al. *Advances and Open Problems in Federated Learning* (FnTML 2021) — survey canónico, 50+ autores: <https://arxiv.org/abs/1912.04977>.
- Zhu, L., Liu, Z., Han, S. *Deep Leakage from Gradients* (NeurIPS 2019) — el ataque de reconstrucción desde gradientes: <https://arxiv.org/abs/1906.08935>.
- Bonawitz, K. et al. *Practical Secure Aggregation for Privacy-Preserving Machine Learning* (CCS 2017) — el protocolo de Google.
- [Flower framework](https://flower.dev/) — librería FL agnóstica al framework ML.
- Li, T., Sahu, A., Talwalkar, A., Smith, V. *Federated Learning: Challenges, Methods, and Future Directions* (IEEE Signal Processing, 2020).

<a id="t-funcion"></a>

## Función

Un bloque de código con nombre que recibe datos y devuelve un resultado.

Evita repetir código y permite pensar un problema por partes. Definís una vez qué recibe y qué hace, y la llamás cada vez que la necesitás; `return` entrega el resultado. Las variables creadas adentro son locales. Escribí una cuando un bloque tiene un propósito que podés nombrar. Las funciones que solo dependen de sus entradas y no modifican nada externo son las más fáciles de probar.

**Ejemplo:** `def con_iva(precio, tasa): return precio * (1 + tasa)`.

**Cuidado:** Confundir `print` con `return`: imprimir muestra el valor, pero no lo entrega a quien llamó.

**Clases:** [Clase 008 — Funciones: args, kwargs, lambdas, closures](../../classes/parte-0-prerrequisitos/008-funciones-args-kwargs-lambdas-closures/README.md)

**Términos asociados:** [Parámetro](p.md#t-parametro) · [Argumento](a.md#t-argumento) · [Módulo](m.md#t-modulo) · [Método](m.md#t-metodo)

**Contenidos asociados:** Argumentos: posicional, keyword, default; `*args` y `**kwargs`; Keyword-only con `*` separador; Funciones como objetos; Lambdas: dónde sí y dónde no; Closures: capturando scope

**Fuentes de la clase 008:**

- Ramalho, *Fluent Python* 2e — caps. 7 y 9.
- [Python docs — More on Defining Functions](https://docs.python.org/3.12/tutorial/controlflow.html#more-on-defining-functions)
- [PEP 3102 — Keyword-Only Arguments](https://peps.python.org/pep-3102/)

<a id="t-funcionescalonada"></a>

## Función escalonada

Constante por tramos, con saltos.

Describe la forma de las predicciones de un árbol de regresión: el resultado se mantiene constante dentro de cada región y cambia de golpe al cruzar un umbral. Esto pasa porque todas las filas de una misma hoja reciben el mismo promedio. Entenderlo ayuda a decidir cuándo usar árboles: son buenos para cambios bruscos, pero aproximan con escalones las relaciones suaves. Promediar muchos árboles, como en un bosque, produce escalones más finos y una curva más pareja.

**Cuidado:** No esperes que un árbol continúe una tendencia entre escalones ni más allá de los datos.

**Clases:** [Clase 082 — Regresión con árboles](../../classes/parte-1-machine-learning-clasico/082-regresion-con-arboles/README.md)

**Términos asociados:** [Hoja de regresión](h.md#t-hojaderegresion) · [Extrapolar](e.md#t-extrapolar) · [Decision boundary axis-aligned](d.md#t-decisionboundaryaxisaligned) · [Random Forest](r.md#t-randomforest)

**Fuentes de la clase 082:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow*, 3ra ed., **cap. 6 — sección "Regression"**.
- scikit-learn: [`DecisionTreeRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeRegressor.html).
- scikit-learn user guide: [Decision Trees — Regression](https://scikit-learn.org/1.8/modules/tree.html#regression).

<a id="t-funcionobjetivo"></a>

## Función objetivo

Recibe un trial y devuelve el número que querés mejorar.

Es la función que le dice al optimizador cómo evaluar una propuesta. En Optuna recibe un trial, pide valores de hiperparámetros, entrena, mide con validación y devuelve un número. Todo lo que importe debe reflejarse en ese número. Mantené fija la partición para que los intentos sean comparables y usá un pipeline para no filtrar datos. Nunca la calcules sobre el test.

**Ejemplo:** `def objetivo(trial): return cross_val_score(crear_modelo(trial), X, y, cv=5).mean()`

**Cuidado:** La búsqueda aprovecha cualquier fuga o defecto de la métrica.

**Clases:** [Clase 058 — Optuna y HPO bayesiano dedicado](../../classes/parte-1-machine-learning-clasico/058-optuna-bayesian-hpo-dedicado/README.md)

**Términos asociados:** [Trial](t.md#t-trial) · [Study](s.md#t-study) · [`scoring`](s.md#t-scoring) · [Métrica vs función de costo](m.md#t-metricavsfunciondecosto)

**Fuentes de la clase 058:**

- Akiba et al. (2019), *Optuna*, KDD.
- [Optuna docs](https://optuna.org/) — tutorials y examples.
- Bergstra, Bardenet, Bengio & Kégl (2011), *Algorithms for Hyper-Parameter Optimization*, NeurIPS — paper original TPE.

<a id="t-funcionpura"></a>

## Función pura

Devuelve lo mismo ante las mismas entradas y no modifica nada externo.

Es una función que devuelve lo mismo ante las mismas entradas y no modifica nada externo. JAX la necesita porque transforma funciones rastreando sus operaciones: variables globales cambiantes, mutaciones o azar oculto pueden quedar congelados o ignorados. Pasá todo lo necesario como argumento y devolvé todo como resultado, incluidas las claves aleatorias. Además facilita probar y razonar sobre el código.

**Cuidado:** Un print dentro de una función compilada puede ejecutarse solo al trazarla.

**Clases:** [Clase 173 — JAX y Flax: el stack moderno de Google para DL](../../classes/parte-2-deep-learning/173-jax-flax-fundamentos/README.md)

**Términos asociados:** [Transformación](t.md#t-transformacion) · [`jit`](j.md#t-jit) · [`grad`](g.md#t-grad) · [`vmap`](v.md#t-vmap)

**Fuentes de la clase 173:**

- [JAX docs](https://jax.readthedocs.io/).
- [Flax docs](https://flax.readthedocs.io/).
- [Optax docs](https://optax.readthedocs.io/).
- Bradbury et al. (2018), *JAX: composable transformations of Python+NumPy programs*.
- [MaxText](https://github.com/google/maxtext) — LLM training en JAX.

<a id="t-funcionserverless"></a>

## Función serverless

Código que el proveedor ejecuta cuando llega un pedido; vos no administrás la máquina.

Sirve para ejecutar código sin mantener servidores encendidos. Subís una función y el proveedor crea instancias cuando llegan pedidos, las reutiliza un rato y las descarta; pagás por uso. El modelo se carga fuera del handler para hacerlo una vez por instancia. Conviene con tráfico irregular y modelos livianos; no tanto si la latencia máxima es estricta o la carga es alta y constante.

**Ejemplo:** AWS Lambda o Cloud Functions atendiendo predicciones esporádicas.

**Cuidado:** Cada instancia tiene su memoria y puede desaparecer: guardá el estado afuera.

**Clases:** [Clase 201 — Serverless ML: AWS Lambda, GCP Cloud Functions](../../classes/parte-4-mlops/201-serverless-ml-aws-lambda-gcp-cloud-functions/README.md)

**Términos asociados:** [Cold start](c.md#t-coldstart) · [GB-segundo](g.md#t-gbsegundo) · [Contenedor](c.md#t-contenedor) · [Servicio administrado](s.md#t-servicioadministrado)

**Contenidos asociados:** Modelo de ejecución: scale-to-zero, request-per-instance; Cold start vs warm; Package formats: ZIP (≤250 MB) vs Container (≤10 GB); Cost model: invocations + GB-seconds; Provisioned concurrency / min-instances; Cuándo NO usar serverless

**Fuentes de la clase 201:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 11**.
- [AWS Lambda container images for Python](https://docs.aws.amazon.com/lambda/latest/dg/python-image.html).
- [Lambda SnapStart for Python](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html).
- [Cloud Functions 2nd gen](https://cloud.google.com/functions/docs/2nd-gen/overview).
- [Modal](https://modal.com/) — serverless con GPU para ML.

<a id="t-funcionesdeagregacion"></a>

## Funciones de agregación

Operan sobre grupos: `COUNT(*)`, `COUNT(DISTINCT x)`, `SUM`, `AVG`, `MIN`, `MAX`, `STDDEV` (este último no viene en SQLite). Devuelven UN valor por grupo.

Resumen muchas filas en un solo valor: contar, sumar, promediar o buscar mínimo y máximo. Sin `GROUP BY` resumen toda la tabla; con él entregan un resultado por grupo. Usalas para construir métricas directamente en la base. `COUNT(*)` cuenta filas, `COUNT(columna)` cuenta valores no nulos y `COUNT(DISTINCT columna)` cuenta valores diferentes. La disponibilidad de algunas funciones estadísticas depende del motor; SQLite, por ejemplo, no trae desvío estándar de fábrica.

**Ejemplo:** `SELECT COUNT(*), COUNT(DISTINCT cliente_id), AVG(monto) FROM ordenes`

**Cuidado:** Las agregaciones sobre columnas ignoran `NULL`, lo que cambia el denominador de un promedio.

**Clases:** [Clase 043 — SQL fundamental: SELECT, WHERE, JOIN, GROUP BY, HAVING](../../classes/parte-0-prerrequisitos/043-sql-fundamental-select-where-join-group-by-having/README.md)

**Términos asociados:** [GROUP BY + HAVING](g.md#t-groupbyhaving) · [`NULL`](n.md#t-null) · [Window function](w.md#t-windowfunction)

**Contenidos asociados:** SELECT, FROM, WHERE; Operadores WHERE; JOINs (inner/left/right/full); GROUP BY + agregadas; HAVING vs WHERE; ORDER BY, LIMIT, OFFSET; Orden lógico ≠ orden escrito

**Fuentes de la clase 043:**

- Tanimura, *SQL for Data Scientists*, caps. 1-3.
- [SQLite SELECT docs](https://www.sqlite.org/lang_select.html)
- [DuckDB docs](https://duckdb.org/docs/)

<a id="t-fwer"></a>

## FWER

Probabilidad de al menos un falso positivo en la familia.

Sigla de family-wise error rate: la probabilidad de cometer al menos un falso positivo en toda la familia de tests. Se controla con métodos como Bonferroni o Holm; este último rechaza al menos lo mismo que el primero sin pedir supuestos adicionales. Usalo cuando un solo hallazgo falso tiene un costo alto, como en una decisión confirmatoria. Definí antes qué tests abarca.

**Cuidado:** Con muchísimas pruebas resulta muy exigente y puede dejar pasar efectos reales.

**Clases:** [Clase 181 — Corrección de comparaciones múltiples (Bonferroni, FDR)](../../classes/parte-3-estadistica-inferencial/181-correccion-de-comparaciones-multiples-bonferroni-fdr/README.md)

**Términos asociados:** [FDR](f.md#t-fdr) · [Familia](f.md#t-familia) · [p ajustado](p.md#t-pajustado) · [Falso positivo](f.md#t-falsopositivo)

**Fuentes de la clase 181:**

- ISLP, **cap. 13** — *Multiple Testing*.
- Benjamini, Y. & Hochberg, Y. (1995), *Controlling the False Discovery Rate*, JRSS Series B.
- Holm, S. (1979), *A Simple Sequentially Rejective Multiple Test Procedure*, Scandinavian Journal of Statistics.
- [`statsmodels.stats.multitest.multipletests`](https://www.statsmodels.org/v0.14.6/generated/statsmodels.stats.multitest.multipletests.html) — todos los métodos en una sola función.
- Efron, B. (2010), *Large-Scale Inference: Empirical Bayes Methods for Estimation, Testing, and Prediction*.
