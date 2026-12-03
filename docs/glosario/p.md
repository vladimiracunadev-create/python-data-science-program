# Glosario — P

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-p"></a>

## `p`

Probabilidad de **descartar** el bloque.

En Stochastic Depth y DropPath, p controla cuán seguido se descarta la corrección de un bloque. Un valor de cero significa no descartar nunca; cuanto más alto, más fuerte la regularización. Es común usar valores bajos en los primeros bloques y aumentarlos linealmente hacia los finales, porque las primeras capas extraen información que todo lo demás necesita. El valor máximo se ajusta con validación.

**Cuidado:** Algunas fuentes y librerías definen la probabilidad de conservar en lugar de la de descartar: revisá la convención.

**Clases:** [Clase 117 — Regularización moderna: Stochastic Depth, DropPath, LayerDrop](../../classes/parte-2-deep-learning/117-stochastic-depth-droppath-layerdrop/README.md)

**Términos asociados:** [Stochastic Depth](s.md#t-stochasticdepth) · [DropPath](d.md#t-droppath) · [Bloque residual](b.md#t-bloqueresidual)

**Fuentes de la clase 117:**

- Huang et al. (2016), *Deep Networks with Stochastic Depth*, ECCV.
- Fan et al. (2020), *Reducing Transformer Depth on Demand with Structured Dropout (LayerDrop)*, ICLR.
- Touvron et al. (2021), *DeiT* — stochastic depth en ViT.
- [timm DropPath](https://timm.fast.ai/).

<a id="t-pajustado"></a>

## p ajustado

p-value transformado para compararlo directamente con α o `q`.

Es un p-value transformado por una corrección de comparaciones múltiples para que puedas compararlo directamente con alfa o con el nivel q. Incorpora cuántas pruebas hiciste y el método elegido. Es práctico para informar una tabla de resultados sin cambiar el umbral en cada fila. Aclará siempre si controla FWER o FDR, porque la conclusión significa cosas distintas. Informá también la familia.

**Cuidado:** No es la probabilidad de que la hipótesis nula sea cierta ni de que ese hallazgo sea falso.

**Clases:** [Clase 181 — Corrección de comparaciones múltiples (Bonferroni, FDR)](../../classes/parte-3-estadistica-inferencial/181-correccion-de-comparaciones-multiples-bonferroni-fdr/README.md)

**Términos asociados:** [p-value](p.md#t-pvalue) · [FWER](f.md#t-fwer) · [FDR](f.md#t-fdr) · [Familia](f.md#t-familia)

**Fuentes de la clase 181:**

- ISLP, **cap. 13** — *Multiple Testing*.
- Benjamini, Y. & Hochberg, Y. (1995), *Controlling the False Discovery Rate*, JRSS Series B.
- Holm, S. (1979), *A Simple Sequentially Rejective Multiple Test Procedure*, Scandinavian Journal of Statistics.
- [`statsmodels.stats.multitest.multipletests`](https://www.statsmodels.org/v0.14.6/generated/statsmodels.stats.multitest.multipletests.html) — todos los métodos en una sola función.
- Efron, B. (2010), *Large-Scale Inference: Empirical Bayes Methods for Estimation, Testing, and Prediction*.

<a id="t-pyq"></a>

## `P` y `Q`

Tablas con un vector de `k` números por usuario y por ítem.

Son las dos matrices que aprende la factorización: P tiene un vector por usuario y Q uno por ítem, ambos de longitud k. El producto de P por la transpuesta de Q aproxima la matriz de interacciones y completa las celdas vacías. Guardarlas ocupa mucho menos que la matriz completa. Para recomendar a alguien, se multiplica su vector por los de los ítems y se ordena.

**Ejemplo:** Con 1.000 usuarios, 500 ítems y k igual a 20 se guardan 30.000 números, sin sesgos.

**Cuidado:** Un usuario o ítem nuevo no tiene vector aprendido.

**Clases:** [Clase 217 — Factorización de matrices: SVD, ALS](../../classes/parte-6-sistemas-de-recomendacion/217-factorizacion-de-matrices-svd-als/README.md)

**Términos asociados:** [Factor latente](f.md#t-factorlatente) · [ALS](a.md#t-als) · [Fold-in](f.md#t-foldin) · [Matriz usuario-ítem (`R`)](m.md#t-matrizusuarioitemr)

**Contenidos asociados:** Modelo latente: factores escondidos; SVD vs SVD truncado vs ALS; Biases: `μ`, `b_u`, `b_i`; Implicit feedback + confidence; Regularización L2; Cold-start parcial: con biases

**Fuentes de la clase 217:**

- Koren, Y., Bell, R., Volinsky, C. *Matrix Factorization Techniques for Recommender Systems* (IEEE Computer, 2009) — el clásico Netflix Prize.
- Hu, Y., Koren, Y., Volinsky, C. *Collaborative Filtering for Implicit Feedback Datasets* (ICDM 2008) — implicit ALS.
- [`implicit` library](https://implicit.readthedocs.io/) — ALS + BPR en Cython.
- [Funk SVD blog (Simon Funk, 2006)](https://sifter.org/~simon/journal/20061211.html) — el blog que cambió la historia.
- *Recommender Systems: An Introduction* (Jannach et al., 2010).

<a id="t-pssa"></a>

## `P(s'∣s,a)`

Probabilidad de terminar en `s'` si en `s` hacés `a`.

Es la probabilidad de transición: la chance de terminar en el estado s prima si en el estado s hacés la acción a. Describe la incertidumbre del entorno, que puede no obedecer siempre lo que pediste. Con estas probabilidades y las recompensas podés planificar sin interactuar, aplicando las ecuaciones de Bellman. En entornos tabulares de Gymnasium suele consultarse a través del modelo interno del entorno.

**Ejemplo:** En un piso resbaladizo, pedir ir a la derecha puede terminar moviéndote en otra dirección.

**Cuidado:** En la mayoría de los problemas reales no la conocés y hay que aprender de muestras.

**Clases:** [Clase 163 — Markov Decision Processes](../../classes/parte-2-deep-learning/163-markov-decision-processes/README.md)

**Términos asociados:** [MDP](m.md#t-mdp) · [`V(s)`](v.md#t-vs) · [`Q(s,a)`](q.md#t-qsa) · [Error TD (`δ`)](e.md#t-errortd)

**Fuentes de la clase 163:**

- Géron, **cap. 18** — *Markov Decision Processes*.
- Sutton & Barto, cap. 3-4.
- Bellman (1957), *Dynamic Programming*.

<a id="t-pvalue"></a>

## p-value

Probabilidad, si `H₀` es cierta, de un `t` tan extremo o más.

Es la probabilidad, calculada suponiendo cierta la hipótesis nula, de obtener un estadístico tan extremo como el observado o más. Un valor chico indica que los datos encajan mal con ese supuesto. Se compara con el nivel de significancia fijado de antemano. Acompañalo con el tamaño del efecto y un intervalo, porque no dice cuán grande ni cuán importante es la diferencia.

**Cuidado:** No es la probabilidad de que la hipótesis nula sea cierta, y elegir tests mirando resultados lo invalida.

**Clases:** [Clase 176 — Test t (una muestra, dos muestras, pareado)](../../classes/parte-3-estadistica-inferencial/176-test-t-una-muestra-dos-muestras-pareado/README.md) · [Clase 183 — Bootstrap y permutation tests](../../classes/parte-3-estadistica-inferencial/183-bootstrap-y-permutation-tests/README.md)

**Términos asociados:** [`H₀`](h.md#t-h) · [α](simbolos.md#t-α) · [Tamaño del efecto](t.md#t-tamanodelefecto) · [p ajustado](p.md#t-pajustado)

**Fuentes de la clase 176:**

- ISLP, **cap. 13** — *Multiple Testing*, intro al p-value.
- Bruce & Bruce, **cap. 3** — *Statistical Experiments and Significance Testing*.
- Delacre, Lakens & Leys (2017), *Why Psychologists Should by Default Use Welch's t-test*, IRSP.
- Cohen, J. (1988), *Statistical Power Analysis for the Behavioral Sciences* — referencia canónica de effect size.
- [pingouin docs](https://pingouin-stats.org/) — Vallat, R. (2018), *Pingouin: statistics in Python*, JOSS.
- [`scipy.stats.ttest_ind`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ttest_ind.html) — atención a `equal_var` y `alternative`.

<a id="t-pvaluesiemprevalido"></a>

## p-value siempre válido

Un p-value que sigue siendo correcto aunque frenes cuando quieras.

Es un p-value construido para seguir siendo válido aunque mires continuamente y frenes cuando quieras. Métodos como mSPRT lo logran acumulando evidencia con una garantía que cubre todos los momentos a la vez. Usalo en paneles que se consultan a cada rato o en experimentos sin una duración fija. El precio suele ser menos potencia que con un diseño de muestra fija.

**Cuidado:** Sigue dependiendo de supuestos como una asignación correcta, y no corrige el uso de muchas métricas.

**Clases:** [Clase 186 — CUPED, sequential testing, always-valid p-values](../../classes/parte-3-estadistica-inferencial/186-cuped-sequential-testing-always-valid-p-values/README.md)

**Términos asociados:** [Mirada (look)](m.md#t-miradalook) · [Frontera](f.md#t-frontera) · [p-value](p.md#t-pvalue) · [α](simbolos.md#t-α)

**Fuentes de la clase 186:**

- Deng, Xu, Kohavi & Walker (2013), *Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data*, WSDM.
- Howard, Ramdas, McAuliffe & Sekhon (2021), *Time-uniform, nonparametric, nonasymptotic confidence sequences*, Annals of Statistics.
- Kohavi, Tang & Xu (2020), *Trustworthy Online Controlled Experiments*, Cambridge.
- [confseq](https://github.com/gostevehoward/confseq).

<a id="t-paciencia"></a>

## Paciencia

Cuántas épocas seguidas sin mejora tolerás antes de cortar.

Evita cortar el entrenamiento por una oscilación pasajera. Define cuántas épocas consecutivas sin una mejora suficiente esperás antes de detenerte. Un valor bajo ahorra tiempo pero puede parar demasiado pronto; uno alto da más oportunidades y gasta más cómputo. Ajustala según lo ruidosa que sea la curva de validación. Combinala con una mejora mínima y con la restauración del mejor modelo guardado.

**Clases:** [Clase 074 — Early stopping](../../classes/parte-1-machine-learning-clasico/074-early-stopping/README.md)

**Términos asociados:** [Patience](p.md#t-patience) · [`tol`](t.md#t-tol) · [Early stopping](e.md#t-earlystopping) · [Snapshot](s.md#t-snapshot)

**Fuentes de la clase 074:**

- Géron, A. (2022). *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3ª ed.), cap. 4, sección "Early Stopping".
- scikit-learn docs: [`SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html) (parámetros `early_stopping`, `validation_fraction`, `n_iter_no_change`, `tol`).
- Prechelt, L. (1998). *Early Stopping — But When?* en *Neural Networks: Tricks of the Trade*.

<a id="t-padding"></a>

## Padding

Ceros agregados alrededor de la entrada.

Sin relleno, cada convolución reduce el mapa porque el filtro no puede centrarse en los bordes, y los píxeles de la orilla participan menos. El padding agrega ceros alrededor de la entrada para controlar el tamaño de salida y aprovechar mejor los bordes. En Keras, valid no rellena y same mantiene el tamaño cuando el stride es uno. En secuencias, la palabra también refiere a igualar largos.

**Cuidado:** Con stride mayor que uno, same no conserva el tamaño original.

**Clases:** [Clase 128 — Capas convolucionales, filtros, feature maps](../../classes/parte-2-deep-learning/128-capas-convolucionales-filtros-feature-maps/README.md)

**Términos asociados:** [Stride](s.md#t-stride) · [Filtro (kernel)](f.md#t-filtrokernel) · [Padding y máscara](p.md#t-paddingymascara) · [Causal](c.md#t-causal)

**Fuentes de la clase 128:**

- Géron, **cap. 14** — *Deep Computer Vision Using Convolutional Neural Networks*.
- LeCun et al. (1998), *Gradient-based learning applied to document recognition* — LeNet, paper canónico.
- [Keras Conv2D](https://keras.io/api/layers/convolution_layers/convolution2d/).
- [CS231n CNN notes](https://cs231n.github.io/convolutional-networks/) — referencia clásica de Stanford.

<a id="t-paddingymascara"></a>

## Padding y máscara

Relleno para igualar largos, y la marca que dice que se ignore.

Las frases tienen largos distintos, pero un lote necesita una forma rectangular. El padding rellena las secuencias cortas con un valor especial, y la máscara marca qué posiciones son relleno para que las capas y la pérdida las ignoren. En Keras, mask_zero en Embedding genera la máscara; en Transformers se usa attention_mask. Sin ella, el modelo puede aprender patrones del relleno en vez del texto.

**Cuidado:** No todas las capas propagan la máscara: verificalo en tu arquitectura.

**Clases:** [Clase 140 — Análisis de sentimiento](../../classes/parte-2-deep-learning/140-analisis-de-sentimiento/README.md)

**Términos asociados:** [`attention_mask`](a.md#t-attentionmask) · [Padding](p.md#t-padding) · [Secuencia](s.md#t-secuencia) · [Tokenizer](t.md#t-tokenizer)

**Fuentes de la clase 140:**

- Géron, **cap. 16** — *Sentiment Analysis*.
- Maas et al. (2011), *Learning Word Vectors for Sentiment Analysis* — IMDB dataset.
- Pennington et al. (2014), *GloVe*, EMNLP.

<a id="t-paginacion"></a>

## Paginación

API que devuelve resultados en bloques (no todo de golpe). Patrones: **offset/limit** (`?page=2`), **cursor** (`?after=<id>`), **Link header** (`<url>; rel="next"`).

Evita que una API entregue miles de registros en una sola respuesta. Los datos llegan en bloques y vos pedís el siguiente hasta que no queden. Puede hacerse por número de página o desplazamiento, por un cursor que devuelve la respuesta anterior, o con un encabezado `Link`. Leé en la documentación cuál usa y cómo avisa el final. Ponele al bucle un límite de páginas y una pausa si hay cuota.

**Ejemplo:** Con `requests`, `r.links.get("next")` entrega la información del enlace siguiente cuando existe el encabezado `Link`.

**Cuidado:** Quedarte con la primera página produce un análisis incompleto sin ningún error.

**Clases:** [Clase 047 — APIs REST con requests](../../classes/parte-0-prerrequisitos/047-apis-rest-con-requests/README.md)

**Términos asociados:** [Rate limiting](r.md#t-ratelimiting) · [`requests`](r.md#t-requests) · [`Session`](s.md#t-session) · [Endpoint](e.md#t-endpoint)

**Contenidos asociados:** Métodos HTTP: GET, POST, PUT, DELETE; Status codes: 2xx/3xx/4xx/5xx; Params, headers, body; Autenticación: Bearer token, API key; Paginación: offset/limit, cursor, link header; Rate limiting + retry exponencial; `requests.Session` para reuso

**Fuentes de la clase 047:**

- [requests docs](https://requests.readthedocs.io/)
- [urllib3 Retry](https://urllib3.readthedocs.io/en/2.7.0/reference/urllib3.util.html#urllib3.util.Retry)
- [GitHub REST API](https://docs.github.com/en/rest)
- [HTTP status codes (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [httpx docs](https://www.python-httpx.org/)
- [asyncio + Jupyter (autoawait)](https://ipython.readthedocs.io/en/9.12.0/interactive/autoawait.html)

<a id="t-pairplot"></a>

## `pairplot`

Matriz de scatterplots de todas las parejas de variables numéricas, diagonal con KDE/histograma. EDA visual en una línea.

Resuelve la primera mirada a un conjunto con varias columnas numéricas: en vez de escribir un gráfico por cada pareja, arma una grilla donde cada celda cruza dos variables y la diagonal muestra la distribución de cada una. Con `hue` coloreás por grupo y ves de un vistazo qué combinaciones los separan. Usalo al comienzo del EDA para detectar relaciones, grupos y valores raros. Limitá las columnas con `vars` y usá `corner=True` para no repetir la mitad espejada. Después profundizá con gráficos individuales en las parejas que llamen la atención.

**Ejemplo:** `sns.pairplot(df, vars=["aleta", "masa"], hue="especie", corner=True)`

**Cuidado:** Con muchas columnas la grilla crece de forma cuadrática, tarda y deja de leerse.

**Clases:** [Clase 041 — Seaborn: distribuciones, relaciones, categóricas, facetas](../../classes/parte-0-prerrequisitos/041-seaborn-distribuciones-relaciones-categoricas-facetas/README.md)

**Términos asociados:** [EDA](e.md#t-eda) · [KDE](k.md#t-kde) · [`hue`, `style`, `size`](h.md#t-huestylesize) · [Figure-level](f.md#t-figurelevel)

**Contenidos asociados:** seaborn vs matplotlib; Figure-level (`displot`, `relplot`, `catplot`) vs axes-level (`histplot`, `scatterplot`, `boxplot`); `hue`, `style`, `size`; Facetas con `col`, `row`; `pairplot` para EDA; Themes y paletas

**Fuentes de la clase 041:**

- VanderPlas, **cap. 4** § 4.13.
- [seaborn user guide](https://seaborn.pydata.org/tutorial.html)
- Waskom, [seaborn paper (JOSS, 2021)](https://joss.theoj.org/papers/10.21105/joss.03021)

<a id="t-paquete"></a>

## Paquete

Código escrito por otras personas que instalás para usarlo (`numpy`, `pandas`).

Permite reutilizar soluciones ya probadas en vez de programarlas desde cero. Un paquete agrupa módulos de Python y se distribuye para que lo instales con un gestor como `pip`; después lo usás con `import`. Muchos dependen a su vez de otros, y el gestor se ocupa de traerlos. Usalos cuando la tarea es común y existe una opción mantenida. Instalalos dentro del entorno virtual del proyecto y anotá cuáles necesitás.

**Ejemplo:** Instalás `pandas` una vez en el entorno y luego escribís `import pandas as pd` en tus scripts.

**Cuidado:** Instalar nombres parecidos sin verificar: un paquete falso puede imitar a uno popular.

**Clases:** [Clase 001 — Instalación de Python 3.12+ y entornos virtuales (venv, uv, conda)](../../classes/parte-0-prerrequisitos/001-instalacion-de-python-3-12-y-entornos-virtuales-venv-uv-conda/README.md)

**Términos asociados:** [Módulo](m.md#t-modulo) · [`pip`](p.md#t-pip) · [Entorno virtual (venv)](e.md#t-entornovirtualvenv)

**Contenidos asociados:** Qué es Python "del sistema" y por qué no tocarlo; Instaladores oficiales vs. `pyenv` / `mise`; `venv` (stdlib); `uv` (Astral); `conda` / `mamba`; `requirements.txt` vs `pyproject.toml` vs `environment.yml`; El bug más común: "pip install funciona pero `import` falla"

**Fuentes de la clase 001:**

- VanderPlas, *Python Data Science Handbook*, **Preface § "Installation Considerations"**.
- [PEP 405](https://peps.python.org/pep-0405/) — `venv` (especificación oficial).
- [Astral uv — Getting started](https://docs.astral.sh/uv/getting-started/).
- [Conda vs pip vs venv](https://www.anaconda.com/blog/understanding-conda-and-pip) — comparación oficial.

<a id="t-paralleltrends"></a>

## Parallel trends

Sin tratamiento, ambos grupos habrían cambiado lo mismo.

Es el supuesto de que, sin tratamiento, el grupo tratado y el control habrían cambiado lo mismo. Permite usar la evolución del control como referencia en difference-in-differences. No exige que los niveles sean iguales, solo que los cambios lo fueran. Argumentalo con conocimiento del contexto y revisando las trayectorias previas, por ejemplo con un event study. Explicitalo al informar el resultado.

**Cuidado:** No se puede probar: tendencias previas parecidas ayudan, pero no garantizan lo que habría pasado después.

**Clases:** [Clase 190 — Uplift modeling, DiD (difference-in-differences)](../../classes/parte-3-estadistica-inferencial/190-uplift-modeling-did-difference-in-differences/README.md)

**Términos asociados:** [DiD](d.md#t-did) · [Event study](e.md#t-eventstudy) · [Contrafactual](c.md#t-contrafactual)

**Fuentes de la clase 190:**

- Angrist & Pischke (2009), *Mostly Harmless Econometrics*, cap. 5 (DiD).
- Künzel, Sekhon, Bickel & Yu (2019), *Metalearners for estimating heterogeneous treatment effects using ML*, PNAS.
- Abadie, Diamond & Hainmueller (2010), *Synthetic Control Methods*, JASA.
- Callaway & Sant'Anna (2021), *Difference-in-Differences with Multiple Time Periods*, J. of Econometrics.
- Gutierrez & Gerardy (2017), *Causal Inference and Uplift Modeling*, JMLR Workshop.
- [econml](https://econml.azurewebsites.net/), [causalml](https://github.com/uber/causalml) (Uber), [pysyncon](https://github.com/sdfordham/pysyncon), [SparseSC](https://github.com/microsoft/SparseSC).

<a id="t-paramdistributions"></a>

## `param_distributions`

Dict `{'hparam': distribución_o_lista}`. Para escalas tipo learning rate o `C` de SVM, usá `loguniform(1e-4, 1e0)` — random uniforme en log-space, no lineal.

Es el diccionario que define de dónde saca valores la búsqueda aleatoria. Cada clave es un hiperparámetro y su valor una lista o una distribución de SciPy. Elegir bien la distribución importa: para magnitudes que varían en órdenes, como la tasa de aprendizaje o `C`, una escala logarítmica reparte los intentos entre todos los órdenes. Para enteros usá `randint`. Definí rangos amplios pero con sentido.

**Ejemplo:** `{"C": loguniform(1e-3, 1e3), "gamma": loguniform(1e-4, 1e0)}`

**Cuidado:** En `scipy.stats.uniform` los argumentos son inicio y ancho, no mínimo y máximo.

**Clases:** [Clase 057 — Fine-tuning: grid search y randomized search](../../classes/parte-1-machine-learning-clasico/057-fine-tuning-grid-search-randomized-search/README.md)

**Términos asociados:** [`RandomizedSearchCV(estimator, param_distributions, n_iter, cv, scoring)`](r.md#t-randomizedsearchcvestimatorparamdistributionsnitercvscoring) · [Hiperparámetro](h.md#t-hiperparametro) · [Candidato](c.md#t-candidato)

**Contenidos asociados:** Hiperparámetros vs parámetros; `param_grid` y `scoring`; `cv` y `n_jobs=-1`; `GridSearchCV`; `RandomizedSearchCV` con distribuciones (`randint`, `loguniform`); Pipelines + HPO con sintaxis `step__hparam`; Inspeccionar `cv_results_`

**Fuentes de la clase 057:**

- Géron, **cap. 2** § *Fine-Tune Your Model*.
- [sklearn — `GridSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.GridSearchCV.html)
- [sklearn — `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.RandomizedSearchCV.html)
- [sklearn — Successive Halving (experimental)](https://scikit-learn.org/1.8/modules/grid_search.html#successive-halving-user-guide)
- [Optuna docs](https://optuna.readthedocs.io/) — TPE, pruners, dashboard.
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.

<a id="t-parameterizedqueryoname"></a>

## Parameterized query (`?` o `:name`)

Placeholder cuyo valor el driver envía separado del texto SQL. **Única forma segura** de pasar datos de usuario — previene SQL injection.

Separa la instrucción SQL de los datos. En el texto dejás un marcador y pasás los valores aparte; el motor los trata siempre como datos, nunca como código, sin que tengas que escapar comillas. Con `sqlite3` los marcadores son `?` por posición o `:nombre` con un diccionario; otros drivers usan otra sintaxis. Usalas para cualquier valor externo. Además de dar seguridad, permiten ejecutar la misma sentencia muchas veces con distintos valores.

**Ejemplo:** `cur.execute("SELECT * FROM clientes WHERE ciudad = ?", (ciudad,))`

**Cuidado:** No sirven para nombres de tablas o columnas; esos validalos contra una lista permitida.

**Clases:** [Clase 045 — SQL desde Python: sqlite3, SQLAlchemy, DuckDB](../../classes/parte-0-prerrequisitos/045-sql-desde-python-sqlite3-sqlalchemy-duckdb/README.md)

**Términos asociados:** [SQL injection](s.md#t-sqlinjection) · [`sqlite3` (stdlib)](s.md#t-sqlite3stdlib) · [Cursor](c.md#t-cursor)

**Contenidos asociados:** `sqlite3` stdlib: connect, cursor, fetchall; Placeholders `?` y `:nombre`; SQLAlchemy `create_engine('postgresql://...')`; `pd.read_sql` y `df.to_sql`; DuckDB: SQL sobre DataFrames y archivos; Cuándo cada uno

**Fuentes de la clase 045:**

- [Python `sqlite3` docs](https://docs.python.org/3.12/library/sqlite3.html)
- [SQLAlchemy tutorial](https://docs.sqlalchemy.org/en/20/tutorial/)
- [DuckDB Python API](https://duckdb.org/docs/api/python/overview)
- [OWASP — SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

<a id="t-parametro"></a>

## Parámetro

El nombre que aparece en la definición (`def f(precio)`).

Es el hueco con nombre que la función deja para recibir datos. Dentro del cuerpo se usa como una variable local que toma el valor entregado en cada llamada. Puede tener un valor por defecto, lo que lo vuelve opcional, y una anotación de tipo. Elegí nombres descriptivos para que la firma se explique sola. Los valores por defecto se evalúan una sola vez, al definir la función.

**Ejemplo:** En `def saludar(nombre, saludo="Hola")`, hay dos parámetros y el segundo es opcional.

**Cuidado:** Usar `[]` o `{}` como valor por defecto; preferí `None` y creá el objeto adentro.

**Clases:** [Clase 008 — Funciones: args, kwargs, lambdas, closures](../../classes/parte-0-prerrequisitos/008-funciones-args-kwargs-lambdas-closures/README.md) · [Clase 045 — SQL desde Python: sqlite3, SQLAlchemy, DuckDB](../../classes/parte-0-prerrequisitos/045-sql-desde-python-sqlite3-sqlalchemy-duckdb/README.md) · [Clase 057 — Fine-tuning: grid search y randomized search](../../classes/parte-1-machine-learning-clasico/057-fine-tuning-grid-search-randomized-search/README.md) · [Clase 070 — Gradient Descent: batch, stochastic, mini-batch](../../classes/parte-1-machine-learning-clasico/070-gradient-descent-batch-stochastic-mini-batch/README.md) · [Clase 102 — Keras Sequential API](../../classes/parte-2-deep-learning/102-keras-sequential-api/README.md) · [Clase 175 — Distribuciones: normal, binomial, Poisson, exponencial](../../classes/parte-3-estadistica-inferencial/175-distribuciones-normal-binomial-poisson-exponencial/README.md) · [Clase 182 — Intervalos de confianza](../../classes/parte-3-estadistica-inferencial/182-intervalos-de-confianza/README.md) · [Clase 195 — Versionado de modelos y experimentos con MLflow](../../classes/parte-4-mlops/195-versionado-de-modelos-y-experimentos-con-mlflow/README.md)

**Términos asociados:** [Argumento](a.md#t-argumento) · [Función](f.md#t-funcion) · [Keyword-only argument](k.md#t-keywordonlyargument) · [Type hint](t.md#t-typehint)

**Contenidos asociados:** Argumentos: posicional, keyword, default; `*args` y `**kwargs`; Keyword-only con `*` separador; Funciones como objetos; Lambdas: dónde sí y dónde no; Closures: capturando scope

**Fuentes de la clase 008:**

- Ramalho, *Fluent Python* 2e — caps. 7 y 9.
- [Python docs — More on Defining Functions](https://docs.python.org/3.12/tutorial/controlflow.html#more-on-defining-functions)
- [PEP 3102 — Keyword-Only Arguments](https://peps.python.org/pep-3102/)

<a id="t-parametros"></a>

## Parámetros (`θ`)

Los pesos que definen la policy y que se aprenden.

En métodos de gradiente de policy, son los pesos que definen la policy y que se aprenden. Cambiarlos modifica las probabilidades de las acciones, también en estados parecidos a los visitados, porque la red generaliza. Se actualizan por ascenso de gradiente sobre el retorno esperado, usando la derivada del logaritmo de la probabilidad de cada acción tomada, ponderada por lo bien que resultó.

**Cuidado:** La tasa de aprendizaje importa mucho: un salto grande empeora la policy y por lo tanto los datos que se recolectan después.

**Clases:** [Clase 162 — Policy gradients](../../classes/parte-2-deep-learning/162-policy-gradients/README.md)

**Términos asociados:** [Policy (`π`)](p.md#t-policy) · [Retorno (`G_t`)](r.md#t-retornogt) · [Baseline (`b`)](b.md#t-baselineb) · [Ratio](r.md#t-ratio)

**Fuentes de la clase 162:**

- Géron, **cap. 18** — *Policy Gradients*.
- Williams (1992), *Simple Statistical Gradient-Following Algorithms (REINFORCE)*.
- Sutton & Barto (2018), cap. 13.

<a id="t-parquet"></a>

## Parquet

Formato columnar de **archivo**.

Es un formato binario de archivo pensado para análisis. Guarda los datos por columnas, agrupados en bloques de filas, con su esquema, compresión y estadísticas que permiten saltar partes irrelevantes. Frente a CSV conserva los tipos y suele ocupar menos. Usalo para intercambiar y almacenar conjuntos que se leen muchas veces. En pandas se maneja con read_parquet y to_parquet. Es muy común en lagos de datos y pipelines analíticos.

**Ejemplo:** Guardar un dataset limpio en Parquet evita volver a inferir fechas y tipos en cada carga.

**Cuidado:** No se puede editar a mano ni está pensado para actualizar filas individuales.

**Clases:** [Clase 034 — Parquet, Arrow, PyArrow, DuckDB](../../classes/parte-0-prerrequisitos/034-parquet-arrow-pyarrow-duckdb/README.md)

**Términos asociados:** [Formato columnar](f.md#t-formatocolumnar) · [Row group](r.md#t-rowgroup) · [Arrow](a.md#t-arrow) · [PyArrow](p.md#t-pyarrow) · [Schema](s.md#t-schema)

**Fuentes de la clase 034:**

- [Apache Arrow project](https://arrow.apache.org/)
- [Apache Parquet docs](https://parquet.apache.org/)
- [DuckDB docs](https://duckdb.org/docs/)
- McKinney (2017 blog), *Apache Arrow and the "10 Things I Hate About pandas"*.

<a id="t-parser"></a>

## Parser

Programa que convierte el texto en un árbol navegable.

Es el componente que lee texto con una sintaxis y construye una estructura que el programa puede recorrer. En scraping transforma el HTML en un árbol de elementos. BeautifulSoup delega ese trabajo en un parser que elegís: `html.parser` viene con Python y `lxml` o `html5lib` son alternativas instalables. Pueden interpretar distinto un HTML defectuoso, por eso conviene indicarlo explícitamente para que el resultado sea reproducible.

**Ejemplo:** `BeautifulSoup(texto, "html.parser")`

**Cuidado:** Omitir el nombre puede dar resultados diferentes entre equipos.

**Clases:** [Clase 048 — Web scraping con BeautifulSoup](../../classes/parte-0-prerrequisitos/048-web-scraping-con-beautifulsoup/README.md)

**Términos asociados:** [BeautifulSoup](b.md#t-beautifulsoup) · [HTML](h.md#t-html) · [DOM (Document Object Model)](d.md#t-domdocumentobjectmodel)

**Contenidos asociados:** HTTP → HTML → parser tree; BeautifulSoup: find vs select; Extracción de texto y atributos; Páginas dinámicas (JS) — `requests` no las renderiza; robots.txt — qué dice y por qué respetar; Ética: ToS, rate limiting, datos personales

**Fuentes de la clase 048:**

- Mitchell, *Web Scraping with Python* 2e, caps. 1-3.
- [BeautifulSoup docs](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [quotes.toscrape.com](https://quotes.toscrape.com/) (sitio para practicar)
- [Google — robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

<a id="t-particion"></a>

## Partición

Separar los K menores del resto sin ordenar todo.

Es una forma de ordenar a medias: garantizás qué elementos quedan en cada lado de una posición, sin ordenar dentro de los grupos. Eso requiere menos trabajo que un orden completo. Sirve para seleccionar extremos o cortar por un punto. La palabra aparece también en otros temas, como dividir datos en archivos o servidores, así que fijate en el contexto.

**Ejemplo:** Separás las cinco edades menores del resto sin importar el orden entre ellas.

**Cuidado:** Asumir que el primer elemento de cualquier partición es el mínimo.

**Clases:** [Clase 019 — NumPy: ordenamiento y búsqueda](../../classes/parte-0-prerrequisitos/019-numpy-ordenamiento-y-busqueda/README.md) · [Clase 044 — SQL avanzado: CTEs, window functions, subqueries correlacionadas](../../classes/parte-0-prerrequisitos/044-sql-avanzado-ctes-window-functions-subqueries-correlacionadas/README.md) · [Clase 210 — PySpark para datasets grandes](../../classes/parte-5-ingenieria-de-datos/210-pyspark-para-datasets-grandes/README.md)

**Términos asociados:** [`np.partition`](n.md#t-nppartition) · [Top-K](t.md#t-topk) · [Ordenar](o.md#t-ordenar)

**Contenidos asociados:** `np.sort` vs `arr.sort()`; `argsort`: el truco del top-K; Ordenamiento por eje; `np.partition` para top-K; `np.searchsorted` — binaria O(log n); `np.unique`

**Fuentes de la clase 019:**

- VanderPlas, **cap. 2** § 2.8.
- [NumPy sorting reference](https://numpy.org/doc/2.4/reference/routines.sort.html)

<a id="t-particionado"></a>

## Particionado

Dividir la tabla según una columna para saltear partes.

Divide una tabla o un conjunto de archivos según el valor de una columna, por ejemplo la fecha, para que las consultas que filtran por ella salteen el resto. Baja tiempos y costos, y facilita reemplazar un período completo. Elegí una columna de cardinalidad moderada y usada en los filtros. Particionar por algo como el identificador de usuario genera una cantidad enorme de archivos diminutos.

**Ejemplo:** Una carpeta por mes permite leer solo febrero.

**Cuidado:** Si la consulta no filtra por esa columna, no ahorra nada.

**Clases:** [Clase 212 — Data warehouses: BigQuery, Snowflake, DuckDB](../../classes/parte-5-ingenieria-de-datos/212-data-warehouses-bigquery-snowflake-duckdb/README.md)

**Términos asociados:** [Clustering](c.md#t-clustering) · [Predicate pushdown](p.md#t-predicatepushdown) · [Fecha lógica](f.md#t-fechalogica) · [Idempotente](i.md#t-idempotente)

**Contenidos asociados:** Compute/storage separation; Particionado vs clustering; BigQuery: SQL standard + UDF + ML; Snowflake: virtual warehouses, time travel, data sharing; DuckDB: el DW que entra en `pip install`; Costo: cómo NO gastar miles

**Fuentes de la clase 212:**

- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 6** (storage) y **9** (queries).
- [BigQuery docs](https://cloud.google.com/bigquery/docs) — empezar por *Quickstarts*.
- [Snowflake docs](https://docs.snowflake.com/) — *Quickstarts* + *Cost optimization*.
- [DuckDB docs](https://duckdb.org/docs/) + [MotherDuck](https://motherduck.com/) (DuckDB managed).
- *Designing Data-Intensive Applications* (Kleppmann, 2017) — fundamentos OLAP.

<a id="t-partitionbyvsgroupby"></a>

## `PARTITION BY` vs `GROUP BY`

**PARTITION BY** (en window): subgrupos para la función, pero mantiene cada fila. **GROUP BY**: reduce a una fila por grupo.

Ambos separan los datos por grupos, pero cambian lo que sale. `GROUP BY` colapsa cada grupo en una fila de resumen. `PARTITION BY`, dentro de `OVER`, solo delimita sobre qué filas calcula la función y conserva todas las originales. Elegí `GROUP BY` para reportes por categoría y `PARTITION BY` cuando necesitás comparar cada registro con su grupo, por ejemplo qué parte del total representa. En pandas la distinción se parece a la que hay entre `agg` y `transform`.

**Ejemplo:** `SUM(monto) OVER (PARTITION BY cliente_id)` repite el total del cliente en cada orden.

**Cuidado:** Como el total se repite en cada fila del grupo, sumar esa columna después cuenta de más.

**Clases:** [Clase 044 — SQL avanzado: CTEs, window functions, subqueries correlacionadas](../../classes/parte-0-prerrequisitos/044-sql-avanzado-ctes-window-functions-subqueries-correlacionadas/README.md)

**Términos asociados:** [Window function](w.md#t-windowfunction) · [GROUP BY + HAVING](g.md#t-groupbyhaving) · [`OVER`](o.md#t-over)

**Contenidos asociados:** CTEs: `WITH name AS (...)`; Múltiples CTEs encadenadas; Recursive CTEs; Window functions: `OVER (PARTITION BY ... ORDER BY ...)`; `ROW_NUMBER`, `RANK`, `DENSE_RANK`; `LAG`, `LEAD`: comparar con fila anterior/siguiente; Subqueries correlacionadas

**Fuentes de la clase 044:**

- Tanimura, *SQL for Data Scientists*, caps. 4-5.
- [PostgreSQL window functions tutorial](https://www.postgresql.org/docs/current/tutorial-window.html)
- [Modern SQL — CTEs](https://modern-sql.com/feature/with)

<a id="t-pasoadaptativo"></a>

## Paso adaptativo

Cada peso recibe un paso de distinto tamaño.

No todos los parámetros necesitan el mismo tamaño de actualización: algunos reciben gradientes grandes y frecuentes, otros pequeños o raros. Los métodos adaptativos llevan, para cada peso, un registro de la magnitud de sus gradientes y dividen el paso según ese historial. Así avanzan más donde la señal es débil y se contienen donde es fuerte. AdaGrad, RMSProp y Adam usan esta idea. Suele facilitar el arranque, aunque no garantiza mejor generalización.

**Cuidado:** Seguís necesitando una tasa de aprendizaje global razonable.

**Clases:** [Clase 113 — Optimizadores: Momentum, Nesterov, AdaGrad, RMSProp, Adam, AdamW (+ Lion, Sophia)](../../classes/parte-2-deep-learning/113-optimizadores-momentum-nesterov-adagrad-rmsprop-adam-adamw/README.md)

**Términos asociados:** [Optimizador](o.md#t-optimizador) · [Momento](m.md#t-momento) · [Learning rate `η` (eta)](l.md#t-learningrateeta) · [Hessiano (diagonal)](h.md#t-hessianodiagonal)

**Fuentes de la clase 113:**

- Géron, **cap. 11** — *Faster Optimizers*.
- Kingma & Ba (2014), *Adam*, ICLR.
- Loshchilov & Hutter (2019), *Decoupled Weight Decay Regularization (AdamW)*, ICLR.
- Chen et al. (2023), *Symbolic Discovery of Optimization Algorithms (Lion)*, NeurIPS.
- Liu et al. (2023), *Sophia: A Scalable Stochastic Second-order Optimizer*.
- [Keras optimizers](https://keras.io/api/optimizers/).

<a id="t-passk"></a>

## Pass@k

Fracción de problemas con al menos una solución correcta entre `k` intentos.

Mide la fracción de problemas en los que al menos una de k soluciones generadas es correcta. Se usa sobre todo en código, donde la corrección se decide ejecutando pruebas. Refleja el escenario en que podés generar varios intentos y filtrar con un verificador. Usá k igual a uno si el usuario recibe una sola respuesta, y valores mayores si tu sistema puede probar y elegir.

**Ejemplo:** Un problema con varios intentos fallidos y uno que pasa las pruebas cuenta como resuelto.

**Cuidado:** Comparar valores con k distintos no tiene sentido, y pruebas débiles dejan pasar soluciones erradas.

**Clases:** [Clase 155 — LLM Evaluation: MMLU, MT-Bench, LLM-as-judge, evals propios](../../classes/parte-2-deep-learning/155-llm-evaluation-mmlu-mtbench-llm-as-judge/README.md)

**Términos asociados:** [Benchmark](b.md#t-benchmark) · [MCQ](m.md#t-mcq) · [Contaminación](c.md#t-contaminacion)

**Fuentes de la clase 155:**

- Hendrycks et al. (2021), *MMLU*, ICLR.
- Zheng et al. (2023), *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*, NeurIPS.
- [LM Evaluation Harness](https://github.com/EleutherAI/lm-evaluation-harness).
- [LMSys Arena](https://chat.lmsys.org/).
- [Inspect AI](https://inspect.ai-safety-institute.org.uk/) — UK AISI eval framework.

<a id="t-passthroughtrue"></a>

## `passthrough=True`

Concatena las **features originales `X`** al input del blender, junto con las predicciones de los base. El blender puede así aprovechar tanto los meta-features como las features crudas. Útil cuando los base learners no capturan toda la señal.

Con esta opción, el estimador final del stacking recibe las predicciones de los modelos base y además las columnas originales. Sirve cuando queda señal que los modelos base no capturan o cuando la confianza en cada uno depende de ciertas variables. Probalo comparando en validación contra la versión sin passthrough. Si el estimador final es lineal o sensible a la escala, asegurate de que las columnas agregadas estén bien preparadas.

**Cuidado:** Aumenta la dimensión de entrada del blender y con ella el riesgo de sobreajuste, sobre todo con pocos datos.

**Clases:** [Clase 090 — Stacking (stacked generalization)](../../classes/parte-1-machine-learning-clasico/090-stacking/README.md)

**Términos asociados:** [`StackingClassifier` / `StackingRegressor`](s.md#t-stackingclassifierstackingregressor) · [Meta-modelo / blender (nivel 1)](m.md#t-metamodeloblendernivel1) · [Meta-feature](m.md#t-metafeature) · [Feature scaling](f.md#t-featurescaling)

**Contenidos asociados:** Idea: ensamble de dos niveles; Base learners heterogéneos; Meta-modelo (blender); Out-of-fold predictions; `StackingClassifier` / `StackingRegressor`; `passthrough`; Costo y cuándo conviene

**Fuentes de la clase 090:**

- Géron, **cap. 7** § *Stacking*.
- Wolpert, D. (1992). *Stacked Generalization*. Neural Networks 5(2).
- [sklearn `StackingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingClassifier.html)
- [sklearn `StackingRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingRegressor.html)
- [sklearn user guide — Stacked generalization](https://scikit-learn.org/1.8/modules/ensemble.html#stacked-generalization)

<a id="t-pasting"></a>

## Pasting

Igual que bagging pero el sampling es **sin reemplazo**. Cada instancia aparece a lo sumo una vez por predictor. Bagging introduce más diversidad y a menudo rinde mejor, pero no siempre.

Pasting es la variante de bagging en la que cada muestra de entrenamiento se extrae sin reemplazo, así que una fila aparece a lo sumo una vez dentro de cada modelo. Los modelos se ajustan sobre subconjuntos distintos y sus respuestas se combinan por voto o promedio. Usalo cuando tengas muchos datos y puedas entrenar cada modelo con una fracción. En scikit-learn se activa con bootstrap igual a False y max_samples menor que el total; compará contra bagging en validación.

**Cuidado:** Sin reemplazo y con max_samples igual a todo el conjunto, todos los modelos ven las mismas filas.

**Clases:** [Clase 084 — Bagging y pasting](../../classes/parte-1-machine-learning-clasico/084-bagging-y-pasting/README.md)

**Términos asociados:** [Bagging (bootstrap aggregating)](b.md#t-baggingbootstrapaggregating) · [`BaggingClassifier`](b.md#t-baggingclassifier) · [Diversidad](d.md#t-diversidad) · [Con reemplazo](c.md#t-conreemplazo)

**Contenidos asociados:** Bagging (bootstrap aggregating); Pasting; `BaggingClassifier` API; OOB evaluation; Random patches; Random subspaces; Paralelización con `n_jobs=-1`

**Fuentes de la clase 084:**

- Géron, *Hands-On ML*, **cap. 7** § "Bagging and Pasting", "Out-of-Bag Evaluation", "Random Patches and Random Subspaces".
- [sklearn `BaggingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.BaggingClassifier.html)
- [sklearn user guide — Bagging](https://scikit-learn.org/1.8/modules/ensemble.html#bagging)
- Breiman, L. (1996). *Bagging predictors*. Machine Learning, 24(2).

<a id="t-path"></a>

## `PATH`

La lista de carpetas donde la terminal busca los programas, en orden.

Cuando escribís `python`, la computadora no revisa todo el disco: recorre las carpetas listadas en la variable `PATH`, de izquierda a derecha, y ejecuta la primera coincidencia. Por eso el orden importa. Activar un entorno virtual consiste, en gran parte, en poner su carpeta de ejecutables al principio. Revisalo cuando un comando no se encuentra o cuando responde una versión que no esperabas; los comandos `which` o `Get-Command` ayudan a ver cuál gana.

**Ejemplo:** Tenés dos instalaciones de Python y la terminal usa la que aparece primero en `PATH`.

**Cuidado:** Confundirlo con la ruta de un archivo o con `sys.path`, que es donde Python busca módulos.

**Clases:** [Clase 001 — Instalación de Python 3.12+ y entornos virtuales (venv, uv, conda)](../../classes/parte-0-prerrequisitos/001-instalacion-de-python-3-12-y-entornos-virtuales-venv-uv-conda/README.md) · [Clase 011 — pathlib, lectura y escritura de archivos](../../classes/parte-0-prerrequisitos/011-pathlib-lectura-y-escritura-de-archivos/README.md)

**Términos asociados:** [Terminal](t.md#t-terminal) · [Entorno virtual (venv)](e.md#t-entornovirtualvenv) · [Ruta](r.md#t-ruta)

**Contenidos asociados:** Qué es Python "del sistema" y por qué no tocarlo; Instaladores oficiales vs. `pyenv` / `mise`; `venv` (stdlib); `uv` (Astral); `conda` / `mamba`; `requirements.txt` vs `pyproject.toml` vs `environment.yml`; El bug más común: "pip install funciona pero `import` falla"

**Fuentes de la clase 001:**

- VanderPlas, *Python Data Science Handbook*, **Preface § "Installation Considerations"**.
- [PEP 405](https://peps.python.org/pep-0405/) — `venv` (especificación oficial).
- [Astral uv — Getting started](https://docs.astral.sh/uv/getting-started/).
- [Conda vs pip vs venv](https://www.anaconda.com/blog/understanding-conda-and-pip) — comparación oficial.

<a id="t-pathcwdvspathfileparent"></a>

## `Path.cwd()` vs `Path(__file__).parent`

`cwd()` es el directorio donde se ejecutó el script (cambia según el invocante). `__file__` es la ruta al archivo Python actual; `.parent` su carpeta. **Usa `__file__`** para recursos que viven junto al script.

Son dos puntos de partida distintos para armar rutas. `Path.cwd()` responde desde dónde se ejecutó el proceso, algo útil para herramientas que operan sobre la carpeta del usuario. `Path(__file__).parent` indica dónde está el archivo de código, ideal para plantillas o datos que lo acompañan, y no cambia porque ejecutes desde otro lado. En notebooks `__file__` normalmente no existe, así que ahí necesitás otra referencia.

**Ejemplo:** `Path(__file__).parent / "config.json"` encuentra la configuración ubicada junto al script.

**Cuidado:** Suponer que ambas coinciden porque en tus pruebas siempre ejecutaste desde la misma carpeta.

**Clases:** [Clase 011 — pathlib, lectura y escritura de archivos](../../classes/parte-0-prerrequisitos/011-pathlib-lectura-y-escritura-de-archivos/README.md)

**Términos asociados:** [Directorio de trabajo (cwd)](d.md#t-directoriodetrabajocwd) · [Ruta relativa](r.md#t-rutarelativa) · [Ruta](r.md#t-ruta) · [Notebook](n.md#t-notebook)

**Contenidos asociados:** `Path` vs strings; Operador `/` para componer; `read_text` / `write_text` / `read_bytes`; `glob` y `rglob`; `mkdir(parents=True, exist_ok=True)`; `Path(__file__).parent` y `resolve()`

**Fuentes de la clase 011:**

- [`pathlib` docs](https://docs.python.org/3.12/library/pathlib.html)
- [PEP 428 — Object-oriented filesystem paths](https://peps.python.org/pep-0428/)
- [Apache Arrow / Parquet](https://arrow.apache.org/docs/python/parquet.html)

<a id="t-patience"></a>

## Patience

Épocas sin mejora que se toleran antes de actuar.

La patience es la cantidad de épocas sin mejora que se toleran antes de actuar, como detener el entrenamiento o reducir la tasa de aprendizaje. Sirve porque las métricas oscilan y una época mala no significa que el modelo haya dejado de aprender. Elegí un valor acorde al ruido de la validación y al costo de cada época, y monitoreá una métrica de datos separados.

**Ejemplo:** Con EarlyStopping y restore_best_weights podés frenar tras varias épocas sin mejora y volver a los mejores pesos.

**Cuidado:** Muy poca paciencia corta antes de tiempo; demasiada desperdicia cómputo.

**Clases:** [Clase 104 — Callbacks, TensorBoard, guardar/restaurar modelos](../../classes/parte-2-deep-learning/104-callbacks-tensorboard-guardar-restaurar-modelos/README.md)

**Términos asociados:** [Early stopping](e.md#t-earlystopping) · [Paciencia](p.md#t-paciencia) · [Hook](h.md#t-hook) · [Checkpoint](c.md#t-checkpoint)

**Fuentes de la clase 104:**

- Géron, **cap. 10** — *Using Callbacks* y *Using TensorBoard*.
- [Keras callbacks](https://keras.io/api/callbacks/).
- [TensorBoard quickstart](https://www.tensorflow.org/tensorboard/get_started).

<a id="t-pbt"></a>

## PBT

Una población que copia a los mejores y varía sus hiperparámetros.

Population Based Training entrena una población de modelos en paralelo y ajusta sus hiperparámetros durante el camino. Periódicamente, los de peor rendimiento copian los pesos de otros mejores y alteran sus hiperparámetros para explorar. Así puede descubrir un calendario de valores, no solo una configuración fija. Usalo en entrenamientos largos cuando dispongas de recursos paralelos y checkpoints confiables para copiar estados.

**Cuidado:** Requiere guardar y restaurar estados, y no conviene mutar hiperparámetros que cambien la forma de los pesos.

**Clases:** [Clase 106 — Ray Tune: HPO distribuido y a escala](../../classes/parte-2-deep-learning/106-ray-tune-hpo-distribuido/README.md)

**Términos asociados:** [Scheduler](s.md#t-scheduler) · [ASHA](a.md#t-asha) · [Checkpoint](c.md#t-checkpoint) · [Espacio de búsqueda](e.md#t-espaciodebusqueda)

**Fuentes de la clase 106:**

- Liaw et al. (2018), *Tune: A Research Platform for Distributed Model Selection and Training*.
- Li et al. (2018), *ASHA*.
- Jaderberg et al. (2017), *Population Based Training*, DeepMind.
- [Ray Tune docs](https://docs.ray.io/en/releases-2.57.0/tune/index.html).

<a id="t-pdna"></a>

## `pd.NA`

Sentinel "missing universal" (pandas 1.0+) compatible con dtypes nullable (`Int64`, `boolean`, `string`). Comportamiento más consistente que NaN en operaciones.

Es un marcador de faltante pensado para funcionar igual en enteros, booleanos y texto, mediante los tipos nullable. Permite que una columna entera siga siendo entera aunque tenga huecos. En comparaciones sigue lógica de tres valores: el resultado de comparar con algo desconocido también es desconocido. Para usarlo, convertí las columnas al dtype correspondiente o aplicá convert_dtypes. Resulta útil cuando querés que los tipos se conserven al limpiar y unir datos.

**Ejemplo:** Una columna Int64 con un dato ausente muestra NA y mantiene el resto como enteros.

**Cuidado:** Usar pd.NA directamente en un if produce un error porque su valor de verdad es ambiguo.

**Clases:** [Clase 025 — Pandas: datos faltantes](../../classes/parte-0-prerrequisitos/025-pandas-datos-faltantes/README.md)

**Términos asociados:** [`NaN`](n.md#t-nan) · [`NaN` / `NaT` / `pd.NA`](n.md#t-nannatpdna) · [dtype `'string'` (nullable)](d.md#t-dtypestringnullable) · [`dtype` en pandas](d.md#t-dtypeenpandas)

**Contenidos asociados:** Tipos de missing en pandas: NaN, None, NaT, pd.NA; Detección: `isna`, `notna`, `isna().sum()`; `dropna`: how='any'/'all', thresh, subset; `fillna`: escalar, dict, ffill, bfill, interpolate; Dtypes nullable: Int64, Float64, boolean; `was_missing` como feature

**Fuentes de la clase 025:**

- VanderPlas, **cap. 3** § 3.5.
- [pandas — Missing data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/missing_data.html)
- [pandas nullable Integer dtypes](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/integer_na.html)

<a id="t-pdreadsqldftosql"></a>

## `pd.read_sql` / `df.to_sql`

Pasarela pandas↔BD. Acepta un engine/connection o URI de SQLAlchemy, una conexión ADBC o una de `sqlite3`. `read_sql_query` para consultas; `read_sql_table` para tablas completas (no funciona con `sqlite3`).

Conectan bases de datos con DataFrames sin escribir bucles. `read_sql` ejecuta una consulta y devuelve el resultado como tabla de pandas; `to_sql` escribe un DataFrame como tabla. Aceptan un engine o conexión de SQLAlchemy, o una conexión de `sqlite3`; la lectura de una tabla completa por nombre requiere SQLAlchemy. Usalas para llevar a memoria solo lo necesario: filtrá y agregá en SQL, y pasá los valores variables con `params`.

**Ejemplo:** `pd.read_sql("SELECT * FROM ordenes WHERE monto > ?", con, params=(100,))`

**Cuidado:** `to_sql` con `if_exists="replace"` elimina la tabla existente, con sus índices y restricciones.

**Clases:** [Clase 045 — SQL desde Python: sqlite3, SQLAlchemy, DuckDB](../../classes/parte-0-prerrequisitos/045-sql-desde-python-sqlite3-sqlalchemy-duckdb/README.md)

**Términos asociados:** [SQLAlchemy](s.md#t-sqlalchemy) · [`sqlite3` (stdlib)](s.md#t-sqlite3stdlib) · [Parameterized query (`?` o `:name`)](p.md#t-parameterizedqueryoname) · [Engine](e.md#t-engine)

**Contenidos asociados:** `sqlite3` stdlib: connect, cursor, fetchall; Placeholders `?` y `:nombre`; SQLAlchemy `create_engine('postgresql://...')`; `pd.read_sql` y `df.to_sql`; DuckDB: SQL sobre DataFrames y archivos; Cuándo cada uno

**Fuentes de la clase 045:**

- [Python `sqlite3` docs](https://docs.python.org/3.12/library/sqlite3.html)
- [SQLAlchemy tutorial](https://docs.sqlalchemy.org/en/20/tutorial/)
- [DuckDB Python API](https://duckdb.org/docs/api/python/overview)
- [OWASP — SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

<a id="t-pdtodatetime"></a>

## `pd.to_datetime`

Conversor robusto string→Timestamp. `errors='coerce'` convierte fallos a `NaT` (Not a Time) en vez de excepción.

Convierte textos o números en fechas de pandas. Podés indicar el formato para evitar ambigüedades y acelerar, y decidir qué hacer con valores inválidos: fallar o transformarlos en NaT. Conviene hacerlo apenas cargás los datos y luego revisar cuántos no se pudieron interpretar, porque silenciarlos puede esconder un problema de origen. Si mezclás orígenes con distintas zonas horarias, el argumento utc unifica todo en una sola referencia.

**Ejemplo:** Con formato día, mes y año explícito, una fecha como 03/04 no se confunde con marzo.

**Cuidado:** La opción coerce oculta errores si no contás los NaT que aparecieron.

**Clases:** [Clase 031 — Pandas: series de tiempo, resampling, rolling](../../classes/parte-0-prerrequisitos/031-pandas-series-de-tiempo-resampling-rolling/README.md)

**Términos asociados:** [`Timestamp` / `DatetimeIndex`](t.md#t-timestampdatetimeindex) · [`NaN` / `NaT` / `pd.NA`](n.md#t-nannatpdna) · [`tz_localize` vs `tz_convert`](t.md#t-tzlocalizevstzconvert)

**Contenidos asociados:** `pd.to_datetime` con errors='coerce'; DatetimeIndex y slicing por fecha; Resampling: 'D', 'W', 'ME', 'QE', 'YE', 'h'; Rolling windows; `shift` y `diff`; Timezones: localize → convert

**Fuentes de la clase 031:**

- VanderPlas, **cap. 3** § 3.12.
- [pandas Time Series user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/timeseries.html)

<a id="t-pdbdebug"></a>

## pdb / `%debug`

Debugger interactivo de Python. `%debug` lo lanza en modo **post-mortem** después de una excepción — entras al stack en el punto del error sin re-correr nada. Comandos: `n` siguiente línea, `s` entra a función, `c` continúa, `p var` imprime, `u/d` sube/baja en stack, `q` salir.

Cuando un error aparece, el mensaje dice dónde falló pero no siempre por qué. El depurador te deja detener el programa e inspeccionar las variables en ese momento. En un notebook, ejecutar `%debug` después de una excepción abre una sesión en el punto del fallo, y podés subir por las llamadas para ver quién pasó el valor equivocado. Usalo cuando llenar el código de `print` ya no alcanza. Salí con `q` para liberar el kernel.

**Ejemplo:** Tras un `KeyError`, escribís `%debug` y con `p fila` revisás qué claves tenía realmente el diccionario.

**Cuidado:** Dejar la sesión abierta: el notebook parece colgado porque el depurador espera un comando.

**Clases:** [Clase 002 — Jupyter y JupyterLab — kernels, magics, debugging, profiling](../../classes/parte-0-prerrequisitos/002-jupyter-y-jupyterlab-kernels-magics-debugging-profiling/README.md)

**Términos asociados:** [Breakpoint](b.md#t-breakpoint) · [Traceback](t.md#t-traceback) · [Magic](m.md#t-magic) · [Excepción](e.md#t-excepcion)

**Contenidos asociados:** Kernel ↔ frontend ↔ servidor; Modo comando vs modo edición + atajos; Magics line (`%`) vs cell (`%%`); `%timeit` y `%%time`; `%debug` + pdb; `%prun` y `%lprun`; Registro de kernels por venv

**Fuentes de la clase 002:**

- VanderPlas, **cap. 1** — *IPython: Beyond Normal Python*.
- [IPython magics reference](https://ipython.readthedocs.io/en/9.12.0/interactive/magics.html)
- [JupyterLab user guide](https://jupyterlab.readthedocs.io/)

<a id="t-pdpice"></a>

## PDP / ICE

Curva promedio / curvas individuales al mover una variable.

Muestran cómo responde el modelo al mover una variable. Las curvas ICE fijan el resto de una fila y recorren una grilla de valores, una curva por caso; el PDP es el promedio de todas. Usá el promedio para ver la tendencia general y las individuales para descubrir efectos distintos entre casos, que el promedio puede cancelar. Describen el comportamiento del modelo, no lo que pasaría al intervenir en la realidad.

**Ejemplo:** Si unas curvas suben y otras bajan, el PDP puede verse plano aunque la variable importe.

**Cuidado:** Con variables muy correlacionadas se evalúan combinaciones que casi no existen.

**Clases:** [Clase 205 — Interpretabilidad: SHAP, LIME, PDP, ICE](../../classes/parte-4-mlops/205-interpretabilidad-shap-lime-pdp-ice/README.md)

**Términos asociados:** [Explicación global](e.md#t-explicacionglobal) · [Explicación local](e.md#t-explicacionlocal) · [Permutación](p.md#t-permutacion) · [Interacción](i.md#t-interaccion)

**Contenidos asociados:** Local vs global, model-agnostic vs specific; SHAP: TreeExplainer vs KernelExplainer; LIME para texto/imágenes; PDP + ICE: efecto marginal vs heterogeneidad; Endpoint `/explain` en producción; Comunicar a stakeholders no técnicos

**Fuentes de la clase 205:**

- Molnar, C. *Interpretable Machine Learning* (2ª ed., libro online gratis): https://christophm.github.io/interpretable-ml-book/
- Lundberg, S. & Lee, S. *A Unified Approach to Interpreting Model Predictions* (NIPS 2017) — SHAP.
- Ribeiro, M. et al. *"Why Should I Trust You?": Explaining the Predictions of Any Classifier* (KDD 2016) — LIME.
- [SHAP docs](https://shap.readthedocs.io/) — TreeExplainer, KernelExplainer, plots.
- [InterpretML / EBM](https://interpret.ml/) — modelos intrínsecamente interpretables (Microsoft Research).

<a id="t-pendiente"></a>

## Pendiente (`θ₁`)

Cuánto cambia la predicción al subir la feature en 1.

Expresa la fuerza y dirección con que cambia la predicción al mover una variable. Positiva indica que sube, negativa que baja y cero que no cambia en ese modelo lineal. Usala para comunicar el efecto estimado en las unidades originales. Su tamaño depende de esas unidades, y cuando hay más variables se lee manteniendo las otras fijas. No la interpretes como causa sin un diseño que lo justifique.

**Clases:** [Clase 069 — Regresión lineal: ecuación normal vs gradient descent](../../classes/parte-1-machine-learning-clasico/069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md)

**Términos asociados:** [Coeficiente](c.md#t-coeficiente) · [Intercepto (`θ₀`)](i.md#t-intercepto) · [`coef_`](c.md#t-coef)

**Contenidos asociados:** Hipótesis lineal y notación vectorial; MSE como función de costo; Ecuación normal (forma cerrada); Pseudoinversa SVD; Gradient descent (intuición); Complejidad computacional

**Fuentes de la clase 069:**

- Géron, **cap. 4** § *Linear Regression*, *The Normal Equation*, *Computational Complexity*.
- [sklearn LinearRegression](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LinearRegression.html)
- [NumPy `linalg.pinv`](https://numpy.org/doc/2.4/reference/generated/numpy.linalg.pinv.html)
- [Wikipedia — Moore-Penrose pseudoinverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse)

<a id="t-percentile"></a>

## Percentile

Intervalo con los cuantiles directos de la distribución bootstrap.

Es el método bootstrap más directo: el intervalo se forma con los cuantiles de la distribución de estadísticos remuestreados, dejando habitualmente igual probabilidad en cada cola. Es fácil de entender y respeta los límites naturales del estadístico. Usalo como primera aproximación cuando la distribución bootstrap no muestra mucho sesgo ni asimetría. En ese caso, otros métodos como BCa suelen acercarse más a la cobertura prometida, aunque sin garantizarla.

**Cuidado:** Puede tener mala cobertura con muestras chicas o distribuciones muy sesgadas; compará con BCa.

**Clases:** [Clase 184 — BCa bootstrap y APIs modernas de scipy](../../classes/parte-3-estadistica-inferencial/184-bca-bootstrap-scipy-permutation-test-moderno/README.md)

**Términos asociados:** [Basic](b.md#t-basic) · [`z₀`](z.md#t-z) · [`a`](a.md#t-a) · [Remuestra](r.md#t-remuestra) · [Cobertura](c.md#t-cobertura)

**Fuentes de la clase 184:**

- Efron (1987), *Better Bootstrap Confidence Intervals*, JASA.
- DiCiccio & Efron (1996), *Bootstrap Confidence Intervals*, Statistical Science.
- [`scipy.stats.bootstrap`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bootstrap.html).
- [`scipy.stats.permutation_test`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.permutation_test.html).

<a id="t-percentilequantile"></a>

## `percentile` / `quantile`

Valor por debajo del cual cae el N% de los datos. `np.percentile(arr, 50)` = mediana. `np.percentile(arr, [25, 50, 75])` = cuartiles.

Ubican un valor dentro de la distribución y resumen la dispersión sin depender tanto de los extremos como el promedio. `percentile` usa una escala de 0 a 100 y `quantile` de 0 a 1. Usalos para cuartiles, tiempos de respuesta o detectar valores atípicos. Cuando el punto cae entre dos datos, NumPy interpola por defecto, así que el resultado puede no ser un valor observado.

**Ejemplo:** El percentil 50 y el cuantil 0.5 dan la mediana.

**Cuidado:** Pasar 0.95 a `percentile` queriendo decir 95.

**Clases:** [Clase 016 — NumPy: agregaciones](../../classes/parte-0-prerrequisitos/016-numpy-agregaciones/README.md)

**Términos asociados:** [Mediana](m.md#t-mediana) · [Agregación](a.md#t-agregacion) · [Desviación estándar](d.md#t-desviacionestandar)

**Contenidos asociados:** Reducciones básicas; Eje: el bug más común; Variantes NaN-aware; Acumulativas; argmin/argmax; `all` y `any`

**Fuentes de la clase 016:**

- VanderPlas, **cap. 2** § 2.4.
- [NumPy statistics functions](https://numpy.org/doc/2.4/reference/routines.statistics.html)

<a id="t-perdida"></a>

## Pérdida

El número que el entrenamiento intenta bajar.

La pérdida es el número que resume cuánto se equivoca el modelo de una manera que permite optimizar. El entrenamiento calcula su gradiente respecto de los parámetros y los ajusta para reducirla. Se elige según la tarea: error cuadrático o absoluto en regresión, entropía cruzada en clasificación. Seguila en entrenamiento y validación para detectar problemas, y revisá además las métricas que importan al negocio.

**Cuidado:** Bajar la pérdida no garantiza mejorar la métrica final en la misma proporción.

**Clases:** [Clase 101 — Regresión y clasificación con MLP](../../classes/parte-2-deep-learning/101-regresion-y-clasificacion-con-mlp/README.md)

**Términos asociados:** [Métrica](m.md#t-metrica) · [Métrica vs función de costo](m.md#t-metricavsfunciondecosto) · [Cross-entropy categórica](c.md#t-crossentropycategorica) · [Loss](l.md#t-loss)

**Fuentes de la clase 101:**

- Géron, **cap. 10** — *Building an Image Classifier Using the Sequential API* y *Building a Regression MLP*.
- [Keras docs — Training & evaluation](https://keras.io/guides/training_with_built_in_methods/).
- [Keras docs — Callbacks API](https://keras.io/api/callbacks/).
- Glorot & Bengio (2010), *Understanding the difficulty of training deep feedforward neural networks*.

<a id="t-perdidanosaturante"></a>

## Pérdida no saturante

`G` minimiza `−log D(G(z))`.

Es la pérdida alternativa para el generador de una GAN: en lugar de minimizar el logaritmo de uno menos D(G(z)), minimiza menos el logaritmo de D(G(z)). Busca lo mismo, engañar al discriminador, pero entrega gradientes fuertes justo cuando el generador todavía es malo y el discriminador lo rechaza con seguridad. Es la opción habitual. Se implementa usando entropía cruzada con etiqueta de real para las muestras falsas.

**Cuidado:** Evita un tipo de estancamiento, no elimina la inestabilidad ni el mode collapse.

**Clases:** [Clase 158 — GANs: DCGAN, Progressive GAN, StyleGAN](../../classes/parte-2-deep-learning/158-gans-dcgan-progressive-gan-stylegan/README.md)

**Términos asociados:** [Generador `G`](g.md#t-generadorg) · [Discriminador `D`](d.md#t-discriminadord) · [Entrenamiento alternado](e.md#t-entrenamientoalternado)

**Fuentes de la clase 158:**

- Géron, **cap. 17** — *Generative Adversarial Networks*.
- Goodfellow et al. (2014), *Generative Adversarial Networks*, NeurIPS.
- Radford et al. (2015), *DCGAN*, ICLR.
- Karras et al. (2018), *Progressive Growing of GANs*, ICLR.
- Karras et al. (2019, 2020, 2021), *StyleGAN1/2/3*, NeurIPS/CVPR.
- Gulrajani et al. (2017), *WGAN-GP*, NeurIPS.

<a id="t-perdidainsensible"></a>

## Pérdida `ε`-insensible

`max(0, abs(residuo) − ε)`: solo cobra lo que sobresale del tubo.

Permite que la regresión ignore desvíos que no te importan. Toma el valor absoluto del residuo, le resta épsilon y, si queda negativo, cuenta cero. Más allá de esa tolerancia crece linealmente, por lo que los valores extremos influyen menos que con el error cuadrático. Usala en SVR cuando hay un margen de error aceptable. El hiperparámetro C determina cuánto pesan los excesos frente a la simplicidad.

**Clases:** [Clase 079 — SVM para regresión (SVR)](../../classes/parte-1-machine-learning-clasico/079-svm-para-regresion/README.md)

**Términos asociados:** [Tubo `ε`](t.md#t-tubo) · [Residuo](r.md#t-residuo) · [`C`](c.md#t-c) · [MSE (Mean Squared Error)](m.md#t-msemeansquarederror)

**Fuentes de la clase 079:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow* (3ª ed.), O'Reilly, cap. 5 — "SVM Regression".
- Smola, A. & Schölkopf, B. *A Tutorial on Support Vector Regression* (2004).
- scikit-learn docs: [`sklearn.svm.SVR`](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.SVR.html) y [`sklearn.svm.LinearSVR`](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.LinearSVR.html).
- scikit-learn user guide: [Support Vector Machines — Regression](https://scikit-learn.org/1.8/modules/svm.html#regression).

<a id="t-perezoso"></a>

## Perezoso

Calcula un valor recién cuando se lo piden.

La evaluación perezosa posterga el trabajo hasta que el resultado hace falta. Eso ahorra memoria y tiempo cuando no vas a consumir todo, y permite manejar secuencias muy largas. Generadores, muchas herramientas de `itertools` y algunas librerías de datos funcionan así. Usala en procesamientos por etapas. La contracara es que los errores y el costo aparecen al consumir, no al definir, y eso puede desorientar al depurar.

**Ejemplo:** Buscás el primer registro inválido y el generador deja de calcular apenas lo encontrás.

**Cuidado:** Pensar que definir la operación ya la ejecutó.

**Clases:** [Clase 007 — Comprehensions y generadores](../../classes/parte-0-prerrequisitos/007-comprehensions-y-generadores/README.md)

**Términos asociados:** [Generador](g.md#t-generador) · [Generator expression](g.md#t-generatorexpression) · [Iterador](i.md#t-iterador)

**Contenidos asociados:** List comprehension: `[expr for x in xs if cond]`; Dict/set comprehensions; Generator expressions: `(expr for x in xs)`; Funciones generadoras con `yield`; `itertools` — la caja de herramientas; Comprehension vs loop: cuándo NO

**Fuentes de la clase 007:**

- Ramalho, *Fluent Python* 2e — caps. 2 y 17.
- [PEP 202 — List Comprehensions](https://peps.python.org/pep-0202/)
- [PEP 255 — Simple Generators](https://peps.python.org/pep-0255/)
- [`itertools` docs](https://docs.python.org/3.12/library/itertools.html)

<a id="t-perfildeitem"></a>

## Perfil de ítem

Vector que resume sus atributos.

Es la descripción numérica de un ítem a partir de lo que es: palabras de su texto, género, precio o un embedding. Permite comparar ítems sin que nadie los haya consumido, por lo que ayuda con los recién publicados. Cuando se combinan varios tipos de atributos, conviene normalizar cada bloque y darle un peso explícito. La calidad de los atributos pone el techo de las recomendaciones.

**Cuidado:** Sin normalizar, el bloque con números más grandes decide solo.

**Clases:** [Clase 218 — Content-based filtering](../../classes/parte-6-sistemas-de-recomendacion/218-content-based-filtering/README.md)

**Términos asociados:** [Perfil de usuario](p.md#t-perfildeusuario) · [TF-IDF](t.md#t-tfidf) · [Coseno](c.md#t-coseno) · [CB](c.md#t-cb) · [Ítem frío](i.md#t-itemfrio)

**Contenidos asociados:** TF-IDF + cosine similarity; One-hot vs multi-hot features categóricas; User profile como media ponderada; Embeddings semánticos (sentence-transformers); FAISS para top-N rápido; Hybrid con CF (Clase 219)

**Fuentes de la clase 218:**

- Aggarwal, C. *Recommender Systems: The Textbook* (Springer, 2016), **cap. 4** — *Content-Based Recommender Systems*.
- [sklearn TfidfVectorizer](https://scikit-learn.org/1.8/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html).
- [`sentence-transformers`](https://www.sbert.net/) — modelo pre-entrenados.
- [FAISS](https://github.com/facebookresearch/faiss) — similarity search.
- Carbonell & Goldstein, *The Use of MMR, Diversity-Based Reranking for Reordering Documents* (1998) — para combatir filter bubble.

<a id="t-perfildeusuario"></a>

## Perfil de usuario

Promedio de los vectores de lo que le gustó.

En un recomendador por contenido resume los gustos de una persona en el mismo espacio que los ítems, por ejemplo promediando los vectores de lo que le gustó. Después se ordenan los candidatos por su parecido con ese vector. No depende de otros usuarios y es fácil de explicar. Sin historial no hay perfil, así que hace falta preguntar preferencias o usar popularidad.

**Cuidado:** Promediar gustos muy distintos puede producir un perfil que no representa bien a ninguno.

**Clases:** [Clase 218 — Content-based filtering](../../classes/parte-6-sistemas-de-recomendacion/218-content-based-filtering/README.md)

**Términos asociados:** [Perfil de ítem](p.md#t-perfildeitem) · [CB](c.md#t-cb) · [Onboarding](o.md#t-onboarding) · [Sobreespecialización](s.md#t-sobreespecializacion) · [Coseno](c.md#t-coseno)

**Contenidos asociados:** TF-IDF + cosine similarity; One-hot vs multi-hot features categóricas; User profile como media ponderada; Embeddings semánticos (sentence-transformers); FAISS para top-N rápido; Hybrid con CF (Clase 219)

**Fuentes de la clase 218:**

- Aggarwal, C. *Recommender Systems: The Textbook* (Springer, 2016), **cap. 4** — *Content-Based Recommender Systems*.
- [sklearn TfidfVectorizer](https://scikit-learn.org/1.8/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html).
- [`sentence-transformers`](https://www.sbert.net/) — modelo pre-entrenados.
- [FAISS](https://github.com/facebookresearch/faiss) — similarity search.
- Carbonell & Goldstein, *The Use of MMR, Diversity-Based Reranking for Reordering Documents* (1998) — para combatir filter bubble.

<a id="t-permutacion"></a>

## Permutación

Desordenar los valores de una columna y medir cuánto empeora el modelo.

La importancia por permutación pregunta cuánto depende el modelo ya entrenado de una columna. Mezcla al azar los valores de esa columna, rompiendo su relación con el resultado, y mide cuánto cae la métrica; se repite varias veces y se promedia. Funciona con cualquier modelo y conviene aplicarla sobre validación, para reflejar utilidad en datos no vistos. En scikit-learn está en permutation_importance.

**Ejemplo:** Si al mezclar una columna la métrica casi no cambia, el modelo no la necesita demasiado en esas condiciones.

**Cuidado:** Con columnas correlacionadas puede dar importancias bajas a ambas, porque una sustituye a la otra.

**Clases:** [Clase 086 — Feature importance](../../classes/parte-1-machine-learning-clasico/086-feature-importance/README.md) · [Clase 183 — Bootstrap y permutation tests](../../classes/parte-3-estadistica-inferencial/183-bootstrap-y-permutation-tests/README.md)

**Términos asociados:** [Importancia](i.md#t-importancia) · [MDI](m.md#t-mdi) · [Correlación `ρ`](c.md#t-correlacion) · [Explicación global](e.md#t-explicacionglobal)

**Fuentes de la clase 086:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed.), cap. 7 "Ensemble Learning and Random Forests" — sección "Feature Importance".
- scikit-learn docs: [Permutation feature importance](https://scikit-learn.org/1.8/modules/permutation_importance.html) y [`partial_dependence`](https://scikit-learn.org/1.8/modules/partial_dependence.html).
- SHAP docs: <https://shap.readthedocs.io/> — Lundberg & Lee (2017), *A Unified Approach to Interpreting Model Predictions*, NeurIPS.
- LIME paper: Ribeiro, Singh & Guestrin (2016), *"Why Should I Trust You?": Explaining the Predictions of Any Classifier*, KDD. Repo: <https://github.com/marcotcr/lime>.
- Molnar, C. *Interpretable Machine Learning* (libro online gratuito): <https://christophm.github.io/interpretable-ml-book/>.

<a id="t-perplexity"></a>

## Perplexity

Cantidad aproximada de vecinos que t-SNE considera importantes.

Es el hiperparámetro de t-SNE que indica, de forma aproximada, cuántos vecinos considera relevantes cada punto. Con valores bajos el mapa destaca estructura muy local y puede fragmentar grupos; con valores altos incorpora un contexto más amplio. Debe ser menor que la cantidad de muestras. Probá varios valores y varias semillas, y confiá solo en los patrones que se repiten.

**Cuidado:** En un mapa t-SNE, el tamaño de los grupos y la distancia entre ellos no se deben interpretar literalmente.

**Clases:** [Clase 094 — MDS, Isomap, t-SNE, UMAP, LDA](../../classes/parte-1-machine-learning-clasico/094-mds-isomap-t-sne-umap-lda/README.md) · [Clase 139 — Generación de texto char-RNN](../../classes/parte-2-deep-learning/139-generacion-de-texto-char-rnn/README.md)

**Términos asociados:** [Vecinos](v.md#t-vecinos) · [Embedding](e.md#t-embedding) · [Método supervisado](m.md#t-metodosupervisado) · [Variedad (*manifold*)](v.md#t-variedadmanifold)

**Fuentes de la clase 094:**

- Géron, *Hands-On ML*, cap. 8 — "Other Dimensionality Reduction Techniques".
- McInnes, Healy & Melville (2018). *UMAP: Uniform Manifold Approximation and Projection*. arXiv:1802.03426.
- van der Maaten & Hinton (2008). *Visualizing Data using t-SNE*. JMLR.
- Documentación: <https://umap-learn.readthedocs.io/> · <https://scikit-learn.org/1.8/modules/manifold.html>

<a id="t-pesowysesgob"></a>

## Peso (`w`) y sesgo (`b`)

Los números que la red aprende.

Los pesos y sesgos son los parámetros que la red aprende. El peso determina cuánto y en qué sentido influye cada entrada; el sesgo desplaza el resultado antes de la activación, así la neurona puede responder aunque las entradas sean cero. Se inicializan y luego se ajustan con gradientes obtenidos por backpropagation. Su cantidad da una idea de la capacidad y del costo del modelo.

**Cuidado:** Pesos grandes o pequeños no equivalen directamente a importancia, sobre todo si las entradas tienen escalas diferentes.

**Clases:** [Clase 100 — Perceptrón, MLP y backpropagation](../../classes/parte-2-deep-learning/100-perceptron-mlp-y-backpropagation/README.md)

**Términos asociados:** [Neurona](n.md#t-neurona) · [Backpropagation](b.md#t-backpropagation) · [Inicialización](i.md#t-inicializacion) · [Learning rate `η` (eta)](l.md#t-learningrateeta)

**Contenidos asociados:** Perceptrón clásico (Rosenblatt 1957); El problema XOR; MLP: input → hidden → output; Activación no lineal; Backpropagation (Rumelhart, Hinton & Williams 1986); Autograd / autodiff

**Fuentes de la clase 100:**

- Géron, **cap. 10** — *Introduction to Artificial Neural Networks with Keras*.
- Rumelhart, Hinton & Williams (1986), *Learning representations by back-propagating errors*, Nature — paper original de backprop.
- Goodfellow, Bengio & Courville (2016), *Deep Learning*, cap. 6 (online: <https://www.deeplearningbook.org/>).
- 3Blue1Brown — serie "But what is a neural network?" (4 videos, intuición visual de backprop).
- [Keras docs — Sequential model](https://keras.io/guides/sequential_model/).

<a id="t-peso"></a>

## Peso (`π`)

Qué proporción de los datos explica cada componente.

En una mezcla gaussiana, el peso pi indica qué proporción de los datos atribuye el modelo a cada componente. Los pesos no son negativos y suman uno. Intervienen al calcular las responsabilidades: ante una misma verosimilitud, un componente más frecuente resulta más probable. Revisalos en weights_ después de ajustar; un peso muy pequeño puede señalar un grupo raro, valores atípicos o que sobran componentes.

**Ejemplo:** Pesos de 0,7 y 0,3 indican que el primer componente explica la mayor parte de los datos.

**Cuidado:** No lo confundas con los pesos de una red neuronal.

**Clases:** [Clase 098 — Gaussian Mixture Models](../../classes/parte-1-machine-learning-clasico/098-gaussian-mixture-models/README.md)

**Términos asociados:** [Componente](c.md#t-componente) · [Responsabilidad](r.md#t-responsabilidad) · [Covarianza](c.md#t-covarianza) · [BIC / AIC](b.md#t-bicaic)

**Fuentes de la clase 098:**

- Géron, *Hands-On ML* (3ª ed.), cap. 9 § "Gaussian Mixtures".
- scikit-learn — [Gaussian Mixture Models](https://scikit-learn.org/1.8/modules/mixture.html).
- scikit-learn — [`GaussianMixture`](https://scikit-learn.org/1.8/modules/generated/sklearn.mixture.GaussianMixture.html) y [`BayesianGaussianMixture`](https://scikit-learn.org/1.8/modules/generated/sklearn.mixture.BayesianGaussianMixture.html).
- Bishop, *Pattern Recognition and Machine Learning*, cap. 9 (EM y mixtures).

<a id="t-pesodeclase"></a>

## Peso de clase

Cuánto "cuesta" equivocarse en una muestra de esa clase durante el entrenamiento.

Permite decirle al algoritmo que no todos los errores valen igual. Cada muestra aporta a la pérdida multiplicada por el peso de su clase, así que subir el de la clase rara empuja la frontera para detectarla más. Usalo cuando hay desbalance o costos asimétricos y no querés duplicar datos. Elegí el valor mediante validación con la métrica que te importa; no existe uno correcto de antemano.

**Clases:** [Clase 064 — Class imbalance: SMOTE, ADASYN, class_weight, threshold tuning](../../classes/parte-1-machine-learning-clasico/064-class-imbalance-smote-adasyn-class-weight/README.md)

**Términos asociados:** [`class_weight`](c.md#t-classweight) · [Clase minoritaria](c.md#t-claseminoritaria) · [Oversampling](o.md#t-oversampling) · [Umbral](u.md#t-umbral)

**Fuentes de la clase 064:**

- Chawla et al. (2002), *SMOTE*, JAIR.
- He et al. (2008), *ADASYN*, IJCNN.
- Saito & Rehmsmeier (2015), *The Precision-Recall Plot Is More Informative than the ROC Plot*, PLOS ONE.
- [imbalanced-learn docs](https://imbalanced-learn.org/).

<a id="t-pesodereconstruccion"></a>

## Peso de reconstrucción

Cuánto aporta cada vecino para rearmar un punto; los pesos suman 1.

En LLE, cada punto se describe como una combinación de sus vecinos, y los pesos de reconstrucción dicen cuánto aporta cada uno. Se eligen para que la combinación se parezca lo más posible al punto original, con la condición de que sumen uno. Después LLE busca coordenadas en menos dimensiones donde esos mismos pesos sigan reconstruyendo bien cada punto. Así preserva las relaciones locales aunque la superficie esté curvada.

**Cuidado:** Los pesos pueden ser negativos, y con muchos vecinos conviene regularizar para que sean estables.

**Clases:** [Clase 093 — LLE (Locally Linear Embedding)](../../classes/parte-1-machine-learning-clasico/093-lle/README.md)

**Términos asociados:** [Vecinos](v.md#t-vecinos) · [Embedding](e.md#t-embedding) · [Variedad (*manifold*)](v.md#t-variedadmanifold) · [Reconstrucción](r.md#t-reconstruccion)

**Fuentes de la clase 093:**

- Géron, A. *Hands-On Machine Learning*, 3ra ed., **cap. 8 — Dimensionality Reduction**, sección "LLE".
- Roweis, S. & Saul, L. (2000). *Nonlinear Dimensionality Reduction by Locally Linear Embedding*. **Science**, 290(5500).
- scikit-learn docs: [`LocallyLinearEmbedding`](https://scikit-learn.org/1.8/modules/generated/sklearn.manifold.LocallyLinearEmbedding.html) y [manifold learning comparison](https://scikit-learn.org/1.8/modules/manifold.html).
- Zhang, Z. & Wang, J. (2007). *MLLE: Modified Locally Linear Embedding Using Multiple Weights*.

<a id="t-pesodeunafila"></a>

## Peso de una fila

Cuánta atención le presta el siguiente modelo.

Es un número que indica cuánta atención debe prestar el siguiente modelo a cada observación. En AdaBoost todas empiezan igual; después de cada ronda, las mal clasificadas ganan peso y las acertadas pierden importancia relativa, de modo que el próximo modelo se esfuerce en los casos difíciles. En scikit-learn muchos estimadores aceptan sample_weight para recibir esos pesos. Entenderlo ayuda a explicar por qué AdaBoost es sensible a datos ruidosos.

**Cuidado:** Una fila mal etiquetada puede acumular mucho peso y distorsionar las rondas siguientes.

**Clases:** [Clase 088 — Boosting: AdaBoost y Gradient Boosting](../../classes/parte-1-machine-learning-clasico/088-boosting-adaboost-gradient-boosting/README.md)

**Términos asociados:** [Secuencial](s.md#t-secuencial) · [Modelo débil](m.md#t-modelodebil) · [Peso de clase](p.md#t-pesodeclase)

**Fuentes de la clase 088:**

- Géron, **Hands-On Machine Learning**, 3ra ed., cap. 7 — "Ensemble Learning and Random Forests", sección **Boosting**.
- scikit-learn user guide: [Ensemble methods → Boosting](https://scikit-learn.org/1.8/modules/ensemble.html#adaboost).
- Friedman, J. (2001). *Greedy Function Approximation: A Gradient Boosting Machine*. Annals of Statistics.
- Freund & Schapire (1997). *A Decision-Theoretic Generalization of On-Line Learning and an Application to Boosting*.

<a id="t-pesoscompartidos"></a>

## Pesos compartidos

La misma celda, con los mismos pesos, se usa en todos los pasos.

En una red recurrente, la misma celda con los mismos pesos se aplica en todos los pasos. Así el número de parámetros no crece con el largo de la secuencia y lo aprendido en una posición sirve en otras. Las convoluciones aplican una idea parecida en el espacio. La consecuencia en el entrenamiento recurrente es que el gradiente de cada peso suma las contribuciones de todos los pasos.

**Cuidado:** Multiplicar repetidamente por los mismos pesos favorece que el gradiente explote o se desvanezca.

**Clases:** [Clase 135 — RNNs: neuronas recurrentes, BPTT](../../classes/parte-2-deep-learning/135-rnns-neuronas-recurrentes-bptt/README.md)

**Términos asociados:** [Estado oculto (`h_t`)](e.md#t-estadoocultoht) · [BPTT](b.md#t-bptt) · [Filtro (kernel)](f.md#t-filtrokernel) · [Timestep (`t`)](t.md#t-timestept)

**Fuentes de la clase 135:**

- Géron, **cap. 15** — *Recurrent Neural Networks*.
- Pascanu et al. (2013), *On the difficulty of training RNNs*.
- [Keras RNN guide](https://keras.io/guides/working_with_rnns/).

<a id="t-pip"></a>

## `pip`

Gestor de paquetes oficial de Python. Instala desde PyPI (Python Package Index). Característica clave: **usa el Python con el que se invoca** — siempre prefiere `python -m pip install` sobre `pip install` solo.

Sirve para no copiar código a mano: descarga paquetes desde PyPI junto con sus dependencias y los instala en un intérprete concreto. El detalle clave es cuál: el comando suelto `pip` puede pertenecer a un Python distinto del que ejecuta tu programa. Con `python -m pip` queda explícito que instalás donde después vas a importar. Usalo dentro de un entorno virtual y registrá las versiones que necesitás para que otra persona pueda reproducir la instalación.

**Ejemplo:** `python -m pip install numpy` instala NumPy en el mismo Python que responde a `python`.

**Cuidado:** Un `ModuleNotFoundError` justo después de instalar suele indicar que `pip` y `python` apuntan a lugares distintos.

**Clases:** [Clase 001 — Instalación de Python 3.12+ y entornos virtuales (venv, uv, conda)](../../classes/parte-0-prerrequisitos/001-instalacion-de-python-3-12-y-entornos-virtuales-venv-uv-conda/README.md)

**Términos asociados:** [Paquete](p.md#t-paquete) · [Entorno virtual (venv)](e.md#t-entornovirtualvenv) · [`uv` (Astral)](u.md#t-uvastral) · [`PATH`](p.md#t-path)

**Contenidos asociados:** Qué es Python "del sistema" y por qué no tocarlo; Instaladores oficiales vs. `pyenv` / `mise`; `venv` (stdlib); `uv` (Astral); `conda` / `mamba`; `requirements.txt` vs `pyproject.toml` vs `environment.yml`; El bug más común: "pip install funciona pero `import` falla"

**Fuentes de la clase 001:**

- VanderPlas, *Python Data Science Handbook*, **Preface § "Installation Considerations"**.
- [PEP 405](https://peps.python.org/pep-0405/) — `venv` (especificación oficial).
- [Astral uv — Getting started](https://docs.astral.sh/uv/getting-started/).
- [Conda vs pip vs venv](https://www.anaconda.com/blog/understanding-conda-and-pip) — comparación oficial.

<a id="t-pipeline"></a>

## Pipeline

Pasos que transforman una entrada en un resultado, en orden.

Organiza un trabajo con varias etapas para que la salida de una sea la entrada de la siguiente. En datos suele ser leer, validar, limpiar, transformar, entrenar y evaluar. Tenerlo escrito como código evita pasos manuales olvidados y permite repetirlo con datos nuevos. Usalo apenas el proceso deje de ser una prueba aislada. Dividirlo en funciones chicas ayuda a probar cada etapa y a encontrar dónde se rompió.

**Ejemplo:** Un script que carga un CSV, elimina duplicados, calcula totales y guarda un reporte.

**Cuidado:** Hacer un paso intermedio a mano: el resultado ya no se puede reconstruir automáticamente.

**Clases:** [Clase 004 — Estructura reproducible de proyecto (cookiecutter-data-science)](../../classes/parte-0-prerrequisitos/004-estructura-reproducible-de-proyecto-cookiecutter-data-science/README.md) · [Clase 046 — NoSQL: MongoDB con pymongo](../../classes/parte-0-prerrequisitos/046-nosql-mongodb-con-pymongo/README.md) · [Clase 145 — Hugging Face Transformers (uso práctico)](../../classes/parte-2-deep-learning/145-hugging-face-transformers-uso-practico/README.md) · [Clase 229 — Capstone 1: problema tabular end-to-end (EDA, modelo, API, dashboard)](../../classes/parte-8-capstones/229-capstone-1-problema-tabular-end-to-end-eda-modelo-api-dashboard/README.md)

**Términos asociados:** [`Makefile`](m.md#t-makefile) · [Datos crudos](d.md#t-datoscrudos) · [Reproducible](r.md#t-reproducible) · [Función](f.md#t-funcion)

**Contenidos asociados:** Estructura CCDS v2; `data/raw` es sagrado; `notebooks/` vs `src/`; `pyproject.toml` como fuente de verdad de deps; `Makefile` como interfaz; Olores típicos

**Fuentes de la clase 004:**

- [cookiecutter-data-science v2 docs](https://cookiecutter-data-science.drivendata.org/)
- Sculley et al., [*Hidden Technical Debt in ML Systems*](https://papers.nips.cc/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html) (NeurIPS 2015).
- [Palmer Penguins dataset](https://github.com/allisonhorst/palmerpenguins)
- [pytest docs](https://docs.pytest.org/)

<a id="t-pipelinesklearn"></a>

## `Pipeline` (sklearn)

Secuencia de transformaciones `(nombre, estimator)` que termina opcionalmente en un modelo. `fit` ajusta cada paso con la salida del anterior; `transform`/`predict` aplica en orden. Encadena todo en un objeto y previene leakage cuando se usa con CV.

Encadena preprocesamiento y modelo en un solo objeto. Al llamar `fit`, cada paso aprende con la salida del anterior; al predecir, se aplican las transformaciones ya aprendidas en el mismo orden. Resuelve dos problemas: repetir a mano los pasos y filtrar información entre particiones, ya que en validación cruzada todo se ajusta solo con el entrenamiento de cada ronda. Además podés ajustar hiperparámetros de cualquier paso y guardar el conjunto.

**Ejemplo:** `Pipeline([("imp", SimpleImputer()), ("esc", StandardScaler()), ("mod", Ridge())])`

**Cuidado:** Lo que transformes fuera del pipeline antes de validar no queda protegido.

**Clases:** [Clase 054 — Proyecto end-to-end: visión, datos, exploración, preparación](../../classes/parte-1-machine-learning-clasico/054-proyecto-end-to-end-vision-datos-exploracion-preparacion/README.md)

**Términos asociados:** [`ColumnTransformer`](c.md#t-columntransformer) · [`fit` / `transform`](f.md#t-fittransform) · [Leakage](l.md#t-leakage) · [`joblib.dump` / `joblib.load`](j.md#t-joblibdumpjoblibload)

**Contenidos asociados:** Framing del problema; EDA: describe, hist, corr, geo plot; Stratified split por income bucket; Limpieza: NaN, outliers, tipos; Encoding categórico (`OneHotEncoder`, `OrdinalEncoder`); Scaling (`StandardScaler`, `MinMaxScaler`); Pipelines + `ColumnTransformer`

**Fuentes de la clase 054:**

- Géron, **cap. 2** — *End-to-End Machine Learning Project* (California Housing).
- [sklearn — `Pipeline` y `ColumnTransformer`](https://scikit-learn.org/1.8/modules/compose.html)
- [sklearn — `impute` (`SimpleImputer`, `KNNImputer`, `IterativeImputer`)](https://scikit-learn.org/1.8/modules/impute.html)
- [sklearn — `TargetEncoder`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.TargetEncoder.html)
- [`category_encoders` docs](https://contrib.scikit-learn.org/category_encoders/)
- Rubin, D. B. (1976). *Inference and missing data*. Biometrika.

<a id="t-pipelinededatos"></a>

## Pipeline de datos

Cadena de pasos que lleva datos crudos a lotes listos.

Entre los archivos crudos y los lotes que consume la red hay que leer, decodificar, transformar, mezclar y agrupar. El pipeline de datos encadena esos pasos de forma declarativa y puede ejecutarlos en paralelo y adelantarse al entrenamiento. Así evitás cargar todo en memoria y que el acelerador quede ocioso. En TensorFlow se arma con tf.data. El orden de las operaciones importa para el rendimiento y para la aleatoriedad.

**Ejemplo:** Leer archivos, aplicar map, guardar en cache, mezclar, agrupar en lotes y terminar con prefetch.

**Cuidado:** Si usás cache después de shuffle, congelás un mismo orden para todas las épocas.

**Clases:** [Clase 124 — tf.data API](../../classes/parte-2-deep-learning/124-tf-data-api/README.md)

**Términos asociados:** [Evaluación perezosa](e.md#t-evaluacionperezosa) · [Prefetch](p.md#t-prefetch) · [Cache](c.md#t-cache) · [Cuello de botella](c.md#t-cuellodebotella) · [`DataLoader`](d.md#t-dataloader)

**Fuentes de la clase 124:**

- Géron, **cap. 13** — *The Data API*.
- [TF — tf.data: Build TensorFlow input pipelines](https://www.tensorflow.org/guide/data).
- [TF — Better performance with the tf.data API](https://www.tensorflow.org/guide/data_performance).

<a id="t-pivotsintable"></a>

## `pivot` (sin _table)

Variante que NO agrega — falla si hay duplicados en (index, columns). Más estricta; úsala solo cuando garantizas unicidad.

Reorganiza datos largos a formato ancho sin calcular nada. Cada combinación de fila y columna debe aparecer a lo sumo una vez; si hay repetidos, lanza un error, lo que funciona como control de calidad. Usalo cuando solo querés cambiar la forma. Si esperás varias observaciones por celda, necesitás pivot_table y decidir cómo resumirlas. Los argumentos principales son index, columns y values.

**Ejemplo:** Pasar una lectura única por sensor y fecha a una columna por sensor.

**Cuidado:** Cambiar a pivot_table para esquivar el error puede promediar duplicados que en realidad eran un problema.

**Clases:** [Clase 029 — Pandas: pivot tables y crosstab](../../classes/parte-0-prerrequisitos/029-pandas-pivot-tables-y-crosstab/README.md)

**Términos asociados:** [`pivot_table`](p.md#t-pivottable) · [`stack` / `unstack`](s.md#t-stackunstack) · [Formato ancho](f.md#t-formatoancho)

**Contenidos asociados:** `pivot` vs `pivot_table`; Parámetros: index, columns, values, aggfunc; `margins=True`: totales; `crosstab`: tabla de contingencia; `normalize` en crosstab; Pivot → heatmap

**Fuentes de la clase 029:**

- VanderPlas, **cap. 3** § 3.10.
- [pandas Pivot guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/reshaping.html)

<a id="t-pivottable"></a>

## `pivot_table`

Resumen tabular estilo Excel: defines `index`, `columns`, `values` y `aggfunc`. Acepta duplicados (agrega). El atajo más usado para reportes.

Convierte datos en formato largo en una tabla resumen cruzada: elegís qué va en filas, qué en columnas, qué valor se resume y con qué función. Si varias filas caen en la misma celda, las agrega. Es práctico para reportes y para preparar un mapa de calor. Podés sumar totales con margins y controlar las celdas vacías con fill_value. Revisá el resultado contra un total conocido.

**Ejemplo:** Ventas por región en filas y mes en columnas, sumando importes.

**Cuidado:** La función por defecto es la media; si querés totales, indicá la suma.

**Clases:** [Clase 029 — Pandas: pivot tables y crosstab](../../classes/parte-0-prerrequisitos/029-pandas-pivot-tables-y-crosstab/README.md)

**Términos asociados:** [`aggfunc`](a.md#t-aggfunc) · [`pivot` (sin _table)](p.md#t-pivotsintable) · [`margins=True`](m.md#t-marginstrue) · [`crosstab`](c.md#t-crosstab) · [Formato ancho](f.md#t-formatoancho)

**Contenidos asociados:** `pivot` vs `pivot_table`; Parámetros: index, columns, values, aggfunc; `margins=True`: totales; `crosstab`: tabla de contingencia; `normalize` en crosstab; Pivot → heatmap

**Fuentes de la clase 029:**

- VanderPlas, **cap. 3** § 3.10.
- [pandas Pivot guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/reshaping.html)

<a id="t-placebo"></a>

## Placebo

Repetir el análisis donde no debería haber efecto.

Ayuda a distinguir un efecto real de lo que el método produce por azar o por defectos propios. Repetís exactamente el mismo análisis donde sabés que no debería haber efecto: sobre cada donante como si hubiera sido tratado, o sobre una fecha falsa anterior a la intervención. Si esos ejercicios muestran brechas tan grandes como la original, tu resultado no es convincente. Es la forma de inferencia habitual en control sintético, donde no hay réplicas para un test clásico.

**Ejemplo:** Fingir que la política empezó varios períodos antes, usando solo datos previos al cambio real.

**Cuidado:** Con pocas unidades, la evidencia tiene un techo: el p mínimo depende de cuántas hay.

**Clases:** [Clase 191 — Synthetic Control Method dedicado (pysyncon, SparseSC)](../../classes/parte-3-estadistica-inferencial/191-synthetic-control-method-pysyncon/README.md)

**Términos asociados:** [Control sintético](c.md#t-controlsintetico) · [Donantes](d.md#t-donantes) · [RMSPE](r.md#t-rmspe) · [p-value](p.md#t-pvalue)

**Fuentes de la clase 191:**

- Abadie, Diamond & Hainmueller (2010), *Synthetic Control Methods for Comparative Case Studies*, JASA.
- Doudchenko & Imbens (2016), *Balancing, Regression, Difference-in-Differences and Synthetic Control Methods*.
- Arkhangelsky et al. (2021), *Synthetic Difference-in-Differences*, AER.
- [pysyncon](https://github.com/sdfordham/pysyncon).
- [SparseSC (Microsoft)](https://github.com/microsoft/SparseSC).
- Google CausalImpact (R / Python ports).

<a id="t-plotsurfacexyz"></a>

## `plot_surface(X, Y, Z)`

Superficie 3D para `z = f(x, y)`. Requiere mesh: `X, Y = np.meshgrid(x, y); Z = f(X, Y)`. Soporta `cmap` para color por valor de Z.

Dibuja una superficie continua a partir de tres matrices de igual forma que dan las coordenadas de cada punto de una malla. Normalmente se evalúa una función sobre las combinaciones de x e y. El color según la altura ayuda a leer el relieve. Los parámetros rstride, cstride, rcount y ccount controlan cuántas muestras se dibujan. Agregá una barra de color para leer las alturas.

**Ejemplo:** Mostrar el valle de una función cuadrática de dos variables.

**Cuidado:** Pasar vectores de una dimensión en lugar de matrices produce error o un resultado que no esperás.

**Clases:** [Clase 040 — Matplotlib: 3D plotting](../../classes/parte-0-prerrequisitos/040-matplotlib-3d-plotting/README.md)

**Términos asociados:** [Malla (*mesh*)](m.md#t-mallamesh) · [Superficie](s.md#t-superficie) · [`plot_wireframe(X, Y, Z)`](p.md#t-plotwireframexyz) · [Colormap](c.md#t-colormap)

**Contenidos asociados:** `projection='3d'`; Scatter 3D con codificación por color; `plot_surface` para z = f(x, y); `plot_wireframe` y `contour3D`; `view_init`: rotar interactivo; Cuándo NO usar 3D

**Fuentes de la clase 040:**

- VanderPlas, **cap. 4** § 4.12.
- [matplotlib mplot3d tutorial](https://matplotlib.org/3.10.8/users/explain/toolkits/mplot3d.html)

<a id="t-plotwireframexyz"></a>

## `plot_wireframe(X, Y, Z)`

Como surface pero solo líneas — deja ver a través de la malla, pero muestra peor la forma; con mallas densas las líneas se empastan (subí `rstride`/`cstride`).

Representa la superficie solo con las líneas de la malla, sin rellenar las caras. Deja ver parte de lo que hay detrás y suele ser liviano de dibujar. Requiere las mismas matrices que la superficie. Conviene regular la separación entre líneas: demasiadas se convierten en una mancha y muy pocas pierden la forma. Es una alternativa simple a la superficie rellena.

**Ejemplo:** Superponer puntos observados a una malla de un modelo ajustado para ver desvíos.

**Cuidado:** La definición dice mejor para densidad alta; con líneas muy juntas la lectura empeora, así que muestreá la malla.

**Clases:** [Clase 040 — Matplotlib: 3D plotting](../../classes/parte-0-prerrequisitos/040-matplotlib-3d-plotting/README.md)

**Términos asociados:** [Wireframe](w.md#t-wireframe) · [`plot_surface(X, Y, Z)`](p.md#t-plotsurfacexyz) · [Malla (*mesh*)](m.md#t-mallamesh)

**Contenidos asociados:** `projection='3d'`; Scatter 3D con codificación por color; `plot_surface` para z = f(x, y); `plot_wireframe` y `contour3D`; `view_init`: rotar interactivo; Cuándo NO usar 3D

**Fuentes de la clase 040:**

- VanderPlas, **cap. 4** § 4.12.
- [matplotlib mplot3d tutorial](https://matplotlib.org/3.10.8/users/explain/toolkits/mplot3d.html)

<a id="t-plotlygeo"></a>

## plotly geo

Mapas en plotly (scatter_geo, choropleth). Bonitos, interactivos, integran con dashboards Plotly/Dash. Para choropleth de países usa códigos ISO-3.

Son las funciones de mapas de Plotly, como `scatter_geo` para puntos y `choropleth` para colorear regiones. Resuelven la visualización geográfica interactiva a partir de un DataFrame: indicás columnas para posición o código de país y para color o tamaño, y obtenés un gráfico con información al pasar el cursor. Usalas cuando trabajás a escala de países o regiones amplias, o cuando el mapa va a vivir en un tablero de Plotly o Dash. Para recorrer calles o usar capas de baldosas, folium suele ser más cómodo.

**Ejemplo:** `px.choropleth(df, locations="iso3", color="valor")`

**Cuidado:** Si los códigos de país no coinciden con lo esperado, la región queda sin pintar y sin error visible.

**Clases:** [Clase 042 — Visualización geográfica (Plotly / folium)](../../classes/parte-0-prerrequisitos/042-visualizacion-geografica-plotly-folium/README.md)

**Términos asociados:** [Choropleth](c.md#t-choropleth) · [ISO-3](i.md#t-iso3) · [folium](f.md#t-folium) · [GeoJSON](g.md#t-geojson)

**Contenidos asociados:** Sistemas de coordenadas: lat/lng; folium: mapa + markers + popups; folium choropleth con GeoJSON; plotly choropleth y scatter_geo; Tile providers (OSM, CartoDB); Cuándo geopandas

**Fuentes de la clase 042:**

- [folium docs](https://python-visualization.github.io/folium/)
- [plotly choropleth docs](https://plotly.com/python/choropleth-maps/)
- [Natural Earth GeoJSON](https://datahub.io/core/geo-countries)

<a id="t-plr"></a>

## PLR

Modelo `Y = θ·T + g(X) + ε`, con `g` de cualquier forma.

Sigla de partially linear regression: modela el resultado como un efecto theta multiplicado por el tratamiento, más una función cualquiera de las covariables y un error. La parte del efecto queda interpretable y el resto puede aprenderse con machine learning. DoubleML la estima restando al resultado y al tratamiento lo que X predice, y relacionando los residuos. Es un punto de partida interpretable.

**Cuidado:** Supone esa forma lineal para el efecto y, para leerlo como causal, que no haya confounders ocultos.

**Clases:** [Clase 189 — DoubleML / EconML: Machine Learning para causalidad](../../classes/parte-3-estadistica-inferencial/189-doubleml-econml-ml-para-causalidad/README.md)

**Términos asociados:** [Nuisance](n.md#t-nuisance) · [ATE](a.md#t-ate) · [CATE](c.md#t-cate) · [Confounder](c.md#t-confounder)

**Fuentes de la clase 189:**

- Chernozhukov, Chetverikov, Demirer et al. (2018), *Double/Debiased Machine Learning*, Econometrics Journal.
- Athey & Wager (2019), *Estimating Treatment Effects with Causal Forests*.
- Imbens (2020), *Potential Outcome and Directed Acyclic Graph Approaches to Causality*.
- [DoubleML docs](https://docs.doubleml.org/), [EconML docs](https://econml.azurewebsites.net/).

<a id="t-pltstyleavailable"></a>

## `plt.style.available`

Lista de stylesheets built-in: `default`, `ggplot`, `seaborn-v0_8-whitegrid`, `bmh`, `grayscale`, `dark_background`, etc.

Es la lista con los nombres de las hojas de estilo que tu instalación puede usar. Consultarla evita adivinar nombres, que cambian entre versiones; por ejemplo, los estilos inspirados en seaborn llevan el sufijo v0_8. Podés recorrerla y dibujar el mismo gráfico con cada uno para elegir. La lista puede incluir además estilos propios instalados en la carpeta de configuración de matplotlib.

**Cuidado:** Es un atributo, no una función: no se llama con paréntesis.

**Clases:** [Clase 039 — Matplotlib: stylesheets](../../classes/parte-0-prerrequisitos/039-matplotlib-stylesheets/README.md)

**Términos asociados:** [Stylesheet](s.md#t-stylesheet) · [`plt.style.context(name)`](p.md#t-pltstylecontextname) · [Seaborn](s.md#t-seaborn)

**Contenidos asociados:** `plt.style.available`; `plt.style.use(...)` global; `with plt.style.context(...)`; Archivo `.mplstyle` propio; Stylesheets comunes; rcParams override puntual

**Fuentes de la clase 039:**

- VanderPlas, **cap. 4** § 4.11.
- [matplotlib stylesheets gallery](https://matplotlib.org/3.10.8/gallery/style_sheets/style_sheets_reference.html)

<a id="t-pltstylecontextname"></a>

## `plt.style.context(name)`

Aplica style solo dentro de un `with` block; al salir, vuelve al anterior. Útil cuando quieres style distinto para 1 plot sin afectar el resto.

Aplica una hoja de estilo solo dentro de un bloque with y restaura la configuración anterior al salir. Sirve para generar una figura especial, o comparar estilos, sin contaminar el resto del script o notebook. Creá la figura dentro del bloque para que tome los parámetros. También podés pasar una lista de estilos, que se aplican en orden y permiten combinar una base con ajustes propios.

**Ejemplo:** Generar una versión con fondo oscuro de un gráfico para una presentación.

**Cuidado:** Una figura creada fuera del bloque no adopta el estilo aunque dibujes dentro.

**Clases:** [Clase 039 — Matplotlib: stylesheets](../../classes/parte-0-prerrequisitos/039-matplotlib-stylesheets/README.md)

**Términos asociados:** [Stylesheet](s.md#t-stylesheet) · [rcParams override en context](r.md#t-rcparamsoverrideencontext) · [Context manager](c.md#t-contextmanager)

**Contenidos asociados:** `plt.style.available`; `plt.style.use(...)` global; `with plt.style.context(...)`; Archivo `.mplstyle` propio; Stylesheets comunes; rcParams override puntual

**Fuentes de la clase 039:**

- VanderPlas, **cap. 4** § 4.11.
- [matplotlib stylesheets gallery](https://matplotlib.org/3.10.8/gallery/style_sheets/style_sheets_reference.html)

<a id="t-pltsubplotsnm"></a>

## `plt.subplots(n, m)`

Crea figure + grilla regular de n filas × m columnas de axes. Devuelve `(fig, axes)` donde axes es array 2D — itera con `.flat` para llenar.

Crea en una línea la figura y una cuadrícula de paneles. Devuelve la figura y los ejes: un solo objeto si es un panel, un array de una dimensión si hay una fila o columna, y de dos dimensiones en una grilla. Recorrer con flat permite llenar todos en un bucle. Usalo para composiciones regulares; para tamaños desiguales, GridSpec. Combinalo con figsize para dar aire a cada panel.

**Ejemplo:** Una grilla de dos por tres para mostrar la distribución de seis variables.

**Cuidado:** La forma del objeto devuelto cambia con n y m; squeeze en falso la mantiene siempre bidimensional.

**Clases:** [Clase 037 — Matplotlib: subplots y gridspec](../../classes/parte-0-prerrequisitos/037-matplotlib-subplots-y-gridspec/README.md)

**Términos asociados:** [Figure](f.md#t-figure) · [Axes](a.md#t-axes) · [`GridSpec`](g.md#t-gridspec) · [`sharex` / `sharey`](s.md#t-sharexsharey)

**Contenidos asociados:** `plt.subplots(nrows, ncols)`; Iterar con `.flat`; `sharex`/`sharey`; `GridSpec` para layouts irregulares; `constrained_layout` vs `tight_layout`; `add_subplot` con posiciones custom

**Fuentes de la clase 037:**

- VanderPlas, **cap. 4** § 4.6.
- [GridSpec tutorial](https://matplotlib.org/3.10.8/users/explain/axes/arranging_axes.html)

<a id="t-pmfpdf"></a>

## PMF / PDF

Probabilidad de cada valor (discreta) o densidad (continua).

Describen cómo se reparte la probabilidad de una variable aleatoria. La PMF, para variables discretas, da la probabilidad de cada valor. La PDF, para continuas, da una densidad: la probabilidad se obtiene como área bajo la curva en un intervalo, y un punto exacto tiene probabilidad cero. Usalas para comparar un modelo teórico con tus datos, con histogramas normalizados en el caso continuo.

**Cuidado:** Una densidad puede ser mayor que uno; no es una probabilidad.

**Clases:** [Clase 175 — Distribuciones: normal, binomial, Poisson, exponencial](../../classes/parte-3-estadistica-inferencial/175-distribuciones-normal-binomial-poisson-exponencial/README.md)

**Términos asociados:** [CDF](c.md#t-cdf) · [Variable aleatoria](v.md#t-variablealeatoria) · [Media muestral](m.md#t-mediamuestral)

**Contenidos asociados:** Distribución normal `N(μ, σ²)`; Distribución binomial `Bin(n, p)`; Distribución de Poisson `Poi(λ)`; Distribución exponencial `Exp(λ)`; Teorema Central del Límite (TCL); Verificación empírica: Q-Q plot + KS test

**Fuentes de la clase 175:**

- ISLP (James et al.), **cap. 2** — *Statistical Learning*, sección sobre distribuciones.
- Bruce, P. & Bruce, A. *Practical Statistics for Data Scientists* (2ª ed., O'Reilly), **cap. 2** *Data and Sampling Distributions*.
- [scipy.stats reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html) — objetos `norm`, `binom`, `poisson`, `expon`.
- [`numpy.random.Generator`](https://numpy.org/doc/2.4/reference/random/generator.html) — API moderna recomendada desde NumPy 1.17.
- 3Blue1Brown — *Why π appears in the normal distribution* (intuición visual del TCL).

<a id="t-pod"></a>

## Pod

Uno o más contenedores que se programan juntos.

Es la unidad mínima que Kubernetes programa: uno o más contenedores que comparten red y almacenamiento y se ejecutan en el mismo nodo. Para servir un modelo suele haber un contenedor principal por pod y varias réplicas. Son descartables: si uno falla o hay una actualización, se reemplaza por otro con nueva dirección, y por eso se accede a través de un Service y no directamente.

**Cuidado:** Si queda en Pending, ningún nodo puede alojarlo: revisá la descripción del pod y sus recursos pedidos.

**Clases:** [Clase 200 — Kubernetes para servir modelos a escala](../../classes/parte-4-mlops/200-kubernetes-para-servir-modelos-a-escala/README.md)

**Términos asociados:** [Service](s.md#t-service) · [Probe](p.md#t-probe) · [`requests` / `limits`](r.md#t-requestslimits) · [HPA](h.md#t-hpa) · [Contenedor](c.md#t-contenedor)

**Contenidos asociados:** Pod, Deployment, ReplicaSet, Service; Probes (liveness, readiness, startup); Resources: requests vs limits; HPA: CPU + custom metrics (latency, queue depth); Rolling update + rollback; Ingress + service mesh (mention)

**Fuentes de la clase 200:**

- Burns et al. *Kubernetes: Up and Running* (3ª ed., O'Reilly, 2022).
- [Kubernetes docs](https://kubernetes.io/docs/concepts/) — *Workloads*, *Services*, *Scheduling, Preemption and Eviction*.
- [Probes guide](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/) — patrones correctos.
- [Horizontal Pod Autoscaler walkthrough](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/).
- [Kind quickstart](https://kind.sigs.k8s.io/docs/user/quick-start/) — cluster local en segundos.

<a id="t-poder1"></a>

## Poder (`1 − β`)

Probabilidad de detectar un efecto que sí existe, de un tamaño dado.

Es la probabilidad de detectar un efecto que sí existe, de un tamaño determinado; beta es el riesgo de no detectarlo. Depende del efecto, la variabilidad, el tamaño de muestra y alfa. Calculalo antes de experimentar para saber cuántos datos necesitás. Un estudio con poco poder puede perder mejoras valiosas y exagerar las que resultan significativas. Fijalo junto con el efecto mínimo.

**Cuidado:** Calcular el poder con el efecto observado, después del experimento, no agrega información útil.

**Clases:** [Clase 185 — A/B testing: tamaño de muestra, poder estadístico](../../classes/parte-3-estadistica-inferencial/185-a-b-testing-tamano-de-muestra-poder-estadistico/README.md)

**Términos asociados:** [MDE](m.md#t-mde) · [α](simbolos.md#t-α) · [Tamaño del efecto](t.md#t-tamanodelefecto) · [Margen de error](m.md#t-margendeerror)

**Fuentes de la clase 185:**

- Bruce & Bruce, **cap. 3** — *A/B Testing*.
- Kohavi, R., Tang, D. & Xu, Y. (2020), *Trustworthy Online Controlled Experiments*, Cambridge University Press — la biblia industrial.
- Deng, A. et al. (2013), *Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data*, WSDM (CUPED original).
- Howard, Ramdas, McAuliffe & Sekhon (2021), *Time-Uniform, Nonparametric, Nonasymptotic Confidence Sequences*, Annals of Statistics.
- [`statsmodels.stats.power`](https://www.statsmodels.org/v0.14.6/stats.html#power-and-sample-size-calculations).
- [confseq](https://github.com/gostevehoward/confseq) — always-valid CIs.

<a id="t-poderestadistico"></a>

## Poder estadístico

Probabilidad de detectar un efecto que realmente existe.

Responde si un experimento es capaz de ver lo que busca. Es la probabilidad de rechazar la hipótesis nula cuando existe un efecto de determinado tamaño. Crece con más datos y con efectos más grandes, y depende del nivel de significancia. Calculalo antes de empezar para fijar el tamaño de muestra. Un resultado no significativo con poco poder no demuestra que no haya efecto.

**Ejemplo:** Detectar un efecto de la mitad de tamaño exige cerca del cuádruple de datos.

**Cuidado:** En un canary desbalanceado, el grupo chico marca cuánto hay que esperar.

**Clases:** [Clase 204 — Shadow deployment y canary releases](../../classes/parte-4-mlops/204-shadow-deployment-y-canary-releases/README.md)

**Términos asociados:** [Poder (`1 − β`)](p.md#t-poder1) · [MDE](m.md#t-mde) · [Canary](c.md#t-canary) · [A/B test](a.md#t-abtest) · [α](simbolos.md#t-α)

**Contenidos asociados:** Shadow vs canary vs blue-green vs A/B; Implementación: app-level vs infra-level; Métrica de "salud" del canary; Rollback automático; Análisis de shadow data; A/B test riguroso

**Fuentes de la clase 204:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 11** — *Model Deployment* y *Continuous Delivery*.
- Fowler, M. — [*CanaryRelease*](https://martinfowler.com/bliki/CanaryRelease.html) y [*BlueGreenDeployment*](https://martinfowler.com/bliki/BlueGreenDeployment.html).
- [Istio Traffic Splitting tutorial](https://istio.io/latest/docs/tasks/traffic-management/traffic-shifting/).
- Kohavi, R. et al. *Trustworthy Online Controlled Experiments* (Cambridge, 2020) — la biblia del A/B test.
- [LaunchDarkly](https://launchdarkly.com/) / [Unleash](https://www.getunleash.io/) — feature flags as a service.

<a id="t-pointintime"></a>

## Point-in-time

Tomar el valor que se conocía en ese momento, no el de hoy.

Evita que el modelo entrene con información del futuro. Para cada ejemplo etiquetado, el join toma de la misma entidad el valor más reciente que ya estaba disponible en la fecha del ejemplo, y devuelve vacío si no había ninguno o si es demasiado viejo. Usalo siempre que las features cambien con el tiempo. Un join ingenuo con el valor actual infla la métrica offline y el modelo después falla en producción.

**Ejemplo:** Si hay mediciones los días 1, 4 y 8, un ejemplo del día 5 usa la del día 4.

**Cuidado:** Importa cuándo estuvo disponible el dato, no solo cuándo ocurrió.

**Clases:** [Clase 196 — Feature stores (Feast)](../../classes/parte-4-mlops/196-feature-stores-feast/README.md)

**Términos asociados:** [TTL](t.md#t-ttl) · [Offline store](o.md#t-offlinestore) · [Fuga (*leakage*)](f.md#t-fugaleakage) · [Leak temporal](l.md#t-leaktemporal)

**Contenidos asociados:** Training/serving skew — el bug más caro de MLOps; Offline vs online store; `Entity` + `FeatureView` + `FileSource`; Point-in-time joins; `materialize` / `materialize-incremental`; Feast vs construir uno propio

**Fuentes de la clase 196:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 6** — sección *Feature Engineering* y *Feature Store*.
- [Feast docs](https://docs.feast.dev/) — empezar por *Quickstart*.
- [*Point-in-time joins explained* (Feast blog)](https://feast.dev/blog/feature-stores-and-point-in-time-correctness/) — el por qué con ejemplos.
- [Tecton vs Feast (2024 comparison)](https://www.tecton.ai/blog/feast-vs-tecton/) — vendor-biased, leer con criterio.
- *MLOps at Reasonable Scale* (Tagliabue, 2022) — cuándo NO usar feature store.

<a id="t-policy"></a>

## Policy (`π`)

La regla que da la probabilidad de cada acción en cada estado.

Es la regla de decisión del agente: para cada estado, indica la probabilidad de cada acción. Puede ser una tabla o una red con parámetros. En los métodos de gradiente de policy se ajusta directamente para que las acciones que llevaron a mayor retorno se vuelvan más probables. Una policy estocástica explora sola; al desplegarla podés muestrear o elegir la acción más probable, según el problema.

**Cuidado:** Puede colapsar a una sola acción antes de tiempo; la entropía ayuda a detectarlo y frenarlo.

**Clases:** [Clase 162 — Policy gradients](../../classes/parte-2-deep-learning/162-policy-gradients/README.md)

**Términos asociados:** [Parámetros (`θ`)](p.md#t-parametros) · [Estado (`s`)](e.md#t-estados) · [Entropía](e.md#t-entropia) · [Actor](a.md#t-actor)

**Fuentes de la clase 162:**

- Géron, **cap. 18** — *Policy Gradients*.
- Williams (1992), *Simple Statistical Gradient-Following Algorithms (REINFORCE)*.
- Sutton & Barto (2018), cap. 13.

<a id="t-polimorfismo"></a>

## Polimorfismo

Distintas clases responden al mismo método con comportamiento distinto (`Animal.hablar()` → 'guau' o 'miau' según la subclase). Permite tratar instancias heterogéneas uniformemente.

Permite que un mismo código trabaje con objetos distintos sin preguntar de qué clase es cada uno. Alcanza con que todos ofrezcan el método esperado; cada cual lo resuelve a su manera. En Python no hace falta una clase base común. Usalo para reemplazar cadenas de `if` según el tipo y para agregar variantes sin modificar el código que las usa. Mantené firmas y resultados compatibles.

**Ejemplo:** Un bucle llama `exportar()` sobre objetos que generan CSV o JSON, sin distinguirlos.

**Cuidado:** Dar al mismo método significados o retornos incompatibles según la clase.

**Clases:** [Clase 010 — OOP básico, dataclasses, herencia](../../classes/parte-0-prerrequisitos/010-oop-basico-dataclasses-herencia/README.md)

**Términos asociados:** [Herencia](h.md#t-herencia) · [Composición](c.md#t-composicion) · [`Protocol` (structural typing)](p.md#t-protocolstructuraltyping) · [Método](m.md#t-metodo)

**Contenidos asociados:** Clase mínima: `__init__` + atributos + métodos; `@dataclass(frozen=True)`; Herencia + `super()`; Composición > herencia; Métodos dunder; `dataclass` vs `NamedTuple` vs `TypedDict`

**Fuentes de la clase 010:**

- Ramalho, *Fluent Python* 2e — caps. 5, 11, 14.
- [`dataclasses` docs](https://docs.python.org/3.12/library/dataclasses.html)
- [Python Tutorial — Classes](https://docs.python.org/3.12/tutorial/classes.html)

<a id="t-politica"></a>

## Política (`π`)

El modelo visto como distribución de probabilidad sobre respuestas.

Es la visión de un modelo como una distribución de probabilidad sobre acciones: en un modelo de lenguaje, qué respuestas produce para cada prompt. Se denota π. Alinear significa modificar esa distribución para que las respuestas preferidas sean más probables. En DPO se compara la política que entrenás con una de referencia. En aprendizaje por refuerzo, la política indica cómo actuar en cada estado.

**Cuidado:** La política da probabilidades: la misma entrada puede producir respuestas distintas.

**Clases:** [Clase 150 — DPO y RLHF: alineamiento de LLMs](../../classes/parte-2-deep-learning/150-dpo-rlhf-alineamiento-de-llms/README.md) · [Clase 161 — RL: aprendizaje por recompensa, Gymnasium (Farama)](../../classes/parte-2-deep-learning/161-rl-aprendizaje-por-recompensa-openai-gymnasium/README.md)

**Términos asociados:** [Policy (`π`)](p.md#t-policy) · [DPO](d.md#t-dpo) · [Modelo de referencia](m.md#t-modelodereferencia) · [Preferencia](p.md#t-preferencia)

**Fuentes de la clase 150:**

- Ouyang et al. (2022), *Training language models to follow instructions with human feedback (InstructGPT)*, NeurIPS.
- Rafailov et al. (2023), *Direct Preference Optimization*, NeurIPS.
- Ethayarajh et al. (2024), *KTO*, NeurIPS.
- Hong et al. (2024), *ORPO*.
- [TRL docs](https://huggingface.co/docs/trl).

<a id="t-polynomialfeatures"></a>

## `PolynomialFeatures`

Transformer de `sklearn.preprocessing` que genera todas las combinaciones polinómicas de las features de entrada hasta grado `degree`. Para `x` con grado 2: `[1, x, x²]`. Para `[x₁, x₂]` grado 2: `[1, x₁, x₂, x₁², x₁x₂, x₂²]`.

Permite que un modelo lineal capture curvas e interacciones. El transformador crea potencias y productos de las columnas originales hasta el grado elegido, y después el modelo asigna un peso a cada una. Usalo con pocas variables cuando los residuos muestran curvatura. Combinalo con escalado y regularización dentro de un Pipeline, y elegí el grado con validación. Las columnas generadas aumentan muy rápido y suelen estar muy correlacionadas.

**Clases:** [Clase 071 — Regresión polinomial](../../classes/parte-1-machine-learning-clasico/071-regresion-polinomial/README.md)

**Términos asociados:** [`degree`](d.md#t-degree) · [`interaction_only=True`](i.md#t-interactiononlytrue) · [Explosión combinatoria](e.md#t-explosioncombinatoria) · [Modelo lineal sobre features no lineales](m.md#t-modelolinealsobrefeaturesnolineales)

**Contenidos asociados:** Modelo lineal sobre features no lineales; `PolynomialFeatures(degree, include_bias, interaction_only)`; Combinatoria de features: `C(n+d, d)`; Overfitting con grado alto; Validación con train/test split; Interaction-only vs full polynomial

**Fuentes de la clase 071:**

- Géron, **cap. 4** § *Polynomial Regression* y § *Learning Curves*.
- [sklearn `PolynomialFeatures`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.PolynomialFeatures.html)
- [sklearn user guide § Polynomial regression](https://scikit-learn.org/1.8/modules/linear_model.html#polynomial-regression-extending-linear-models-with-basis-functions)

<a id="t-pooling"></a>

## Pooling

Resumir una ventana del mapa en un solo número.

Reduce el tamaño de los mapas de características resumiendo cada ventana en un número, normalmente el máximo o el promedio. Así baja el cómputo, amplía el campo receptivo y aporta cierta tolerancia a pequeños desplazamientos. No tiene pesos que aprender. Se intercala entre bloques convolucionales cuando no necesitás conservar toda la resolución. En tareas que requieren posiciones precisas, como segmentación, hay que usarlo con cuidado.

**Cuidado:** La información de posición exacta dentro de la ventana se pierde.

**Clases:** [Clase 129 — Pooling](../../classes/parte-2-deep-learning/129-pooling/README.md)

**Términos asociados:** [Max pooling](m.md#t-maxpooling) · [Average pooling](a.md#t-averagepooling) · [Global average pooling](g.md#t-globalaveragepooling) · [Invariancia](i.md#t-invariancia) · [Stride](s.md#t-stride)

**Fuentes de la clase 129:**

- Géron, **cap. 14** — *Pooling Layers*.
- [Keras MaxPooling2D](https://keras.io/api/layers/pooling_layers/max_pooling2d/).
- Springenberg et al. (2015), *Striving for Simplicity: The All Convolutional Net* — argumenta eliminar pool intermedio.

<a id="t-portafolio"></a>

## Portafolio

Sitio que reúne tus proyectos y permite comprobarlos.

Es la vidriera pública de tu trabajo: un sitio que reúne pocos proyectos terminados y permite verificarlos. Cada uno muestra problema, datos y licencia, métrica comparada con un baseline, una figura, limitaciones y cómo ejecutarlo. Sirve a quien evalúa y dispone de poco tiempo. Conviene probarlo con otra persona y mantenerlo al día. Si el trabajo es confidencial, usá datos públicos.

**Cuidado:** Antes de publicar, revisá claves, datos personales y datasets que no puedas redistribuir.

**Clases:** [Clase 232 — Portafolio público en GitHub Pages y presentación](../../classes/parte-8-capstones/232-portafolio-publico-en-github-pages-y-presentacion/README.md)

**Términos asociados:** [Evidencia](e.md#t-evidencia) · [Demo](d.md#t-demo) · [Sitio estático](s.md#t-sitioestatico) · [Despliegue](d.md#t-despliegue)

**Contenidos asociados:** **README pulido** por proyecto; **Demos hosted** (Streamlit/HF Spaces); **Blog técnico** (1 post por capstone); **Presentación (deck 10-15 slides)**; **Video demo (2-3 min)**; **CV técnico (1 página)**

**Fuentes de la clase 232:**

- Chip Huyen, *How to build a data science portfolio* — [huyenchip.com](https://huyenchip.com/).
- Eugene Yan, *What I learned from looking at 200 ML portfolios* — [eugeneyan.com](https://eugeneyan.com/).
- [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) — documentación oficial.
- [Quarto](https://quarto.org/) — sitio oficial, especialmente *Websites* y *Blogs*.
- [HuggingFace Spaces](https://huggingface.co/spaces) — hosting gratis para demos.
- Mitchell, M. et al. *Model Cards for Model Reporting* (FAT* 2019) — [arxiv:1810.03993](https://arxiv.org/abs/1810.03993).

<a id="t-posicion"></a>

## Posición

El lugar contando desde 0.

Es el número de orden de un elemento, empezando en cero, igual que en listas de Python y arrays de NumPy. Depende del orden actual de los datos: si ordenás o filtrás, el dato en una posición cambia. Se usa con iloc e iat. Resulta útil para recorrer tramos o tomar extremos, pero es frágil como forma de identificar un registro concreto, tarea para la que conviene la etiqueta.

**Ejemplo:** La primera fila de una tabla está en la posición 0.

**Cuidado:** Un index numérico puede parecer una posición, pero tras filtrar filas las etiquetas quedan salteadas y ya no coinciden.

**Clases:** [Clase 023 — Pandas: indexación (loc, iloc, at, iat)](../../classes/parte-0-prerrequisitos/023-pandas-indexacion-loc-iloc-at-iat/README.md)

**Términos asociados:** [Etiqueta](e.md#t-etiqueta) · [`.iloc[fila, col]`](simbolos.md#t-ilocfilacol) · [Índice](i.md#t-indice)

**Contenidos asociados:** `[]` directo: shortcut con quirks; `.loc`: por label, slicing inclusivo; `.iloc`: por posición, slicing exclusivo (como Python); `.at` / `.iat`: single value; Mask + loc para filtros con asignación; Asignación encadenada: qué es y cómo evitarla

**Fuentes de la clase 023:**

- VanderPlas, **cap. 3** § 3.3.
- [pandas Indexing user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/indexing.html)
- [SettingWithCopyWarning explained](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/indexing.html#returning-a-view-versus-a-copy)

<a id="t-positionalencoding"></a>

## Positional encoding

Señal que le dice al modelo en qué lugar está cada token.

La autoatención por sí sola no sabe en qué orden vienen los tokens. El positional encoding incorpora esa información, ya sea sumando a los embeddings vectores sinusoidales o aprendidos, o, como en RoPE, rotando queries y keys según la posición. Es necesario en Transformers para distinguir frases con las mismas palabras en otro orden. La elección influye en cómo se comporta el modelo con secuencias más largas.

**Cuidado:** Con posiciones aprendidas, no hay vector para posiciones que superen el máximo previsto.

**Clases:** [Clase 143 — Transformers: arquitectura, BERT, GPT (+ Flash Attention, RoPE, GQA)](../../classes/parte-2-deep-learning/143-transformers-arquitectura-bert-gpt/README.md)

**Términos asociados:** [RoPE](r.md#t-rope) · [Token](t.md#t-token) · [Query (`Q`)](q.md#t-queryq) · [Secuencia](s.md#t-secuencia)

**Fuentes de la clase 143:**

- Géron, **cap. 16** — *The Transformer Architecture*.
- Vaswani et al. (2017), *Attention Is All You Need*, NeurIPS.
- Devlin et al. (2018), *BERT*, NAACL.
- Radford et al. (2018-2019), *GPT, GPT-2*, OpenAI.
- Dao et al. (2022, 2023, 2024), *FlashAttention v1/v2/v3*.
- Su et al. (2021), *RoFormer: Enhanced Transformer with Rotary Position Embedding*.
- Ainslie et al. (2023), *GQA: Training Generalized Multi-Query Transformer Models*.

<a id="t-postpoda"></a>

## Post-poda

Dejarlo crecer y después cortar ramas.

Consiste en construir primero un árbol grande y después recortar las ramas que aportan poco. Resuelve el problema de decidir a ciegas cuándo parar: se puede juzgar cada rama una vez que se ve todo lo que cuelga de ella. En scikit-learn se controla con ccp_alpha, un precio por hoja que determina cuánto se recorta. Usala cuando la pre-poda no te convenza y puedas elegir ese precio con validación cruzada.

**Cuidado:** Podar mucho puede dejar un árbol demasiado simple, incluso reducido a la raíz.

**Clases:** [Clase 081 — Regularización de árboles](../../classes/parte-1-machine-learning-clasico/081-regularizacion-de-arboles/README.md)

**Términos asociados:** [Post-pruning](p.md#t-postpruning) · [Pre-poda](p.md#t-prepoda) · [`ccp_alpha`](c.md#t-ccpalpha) · [`ccp_alpha` (cost-complexity pruning)](c.md#t-ccpalphacostcomplexitypruning)

**Contenidos asociados:** Árboles sin regularizar = overfitting garantizado; `max_depth` y `max_leaf_nodes`; `min_samples_split` / `min_samples_leaf`; `max_features`; `ccp_alpha` (cost-complexity pruning); Pre-pruning vs post-pruning

**Fuentes de la clase 081:**

- Géron, **cap. 6** § "Regularization Hyperparameters".
- [scikit-learn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [scikit-learn — Post pruning decision trees with cost complexity pruning](https://scikit-learn.org/1.8/auto_examples/tree/plot_cost_complexity_pruning.html)
- Breiman, Friedman, Olshen & Stone (1984), *Classification and Regression Trees* — el paper original de CART y cost-complexity pruning.

<a id="t-postpruning"></a>

## Post-pruning

Dejar crecer el árbol completo y **después** podarlo con `ccp_alpha`. Más fundamentado teóricamente, pero requiere doble pasada (fit completo + path + CV).

La post-poda deja que el árbol crezca completo y recién después elimina las ramas que no justifican su complejidad. En scikit-learn se hace con ccp_alpha: se calcula la secuencia de alfas posibles y se evalúa cada uno con validación cruzada. Tiene la ventaja de ver la estructura entera antes de decidir, por lo que no descarta de entrada divisiones que habilitan mejoras posteriores. Conviene cuando podés pagar el cómputo extra y querés una selección más fundamentada que fijar límites a mano.

**Cuidado:** Requiere varios ajustes, así que en datasets grandes puede resultar costosa.

**Clases:** [Clase 081 — Regularización de árboles](../../classes/parte-1-machine-learning-clasico/081-regularizacion-de-arboles/README.md)

**Términos asociados:** [Pre-pruning](p.md#t-prepruning) · [`ccp_alpha` (cost-complexity pruning)](c.md#t-ccpalphacostcomplexitypruning) · [Post-poda](p.md#t-postpoda) · [Validación cruzada (CV)](v.md#t-validacioncruzadacv)

**Contenidos asociados:** Árboles sin regularizar = overfitting garantizado; `max_depth` y `max_leaf_nodes`; `min_samples_split` / `min_samples_leaf`; `max_features`; `ccp_alpha` (cost-complexity pruning); Pre-pruning vs post-pruning

**Fuentes de la clase 081:**

- Géron, **cap. 6** § "Regularization Hyperparameters".
- [scikit-learn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [scikit-learn — Post pruning decision trees with cost complexity pruning](https://scikit-learn.org/1.8/auto_examples/tree/plot_cost_complexity_pruning.html)
- Breiman, Friedman, Olshen & Stone (1984), *Classification and Regression Trees* — el paper original de CART y cost-complexity pruning.

<a id="t-posterior"></a>

## Posterior

Lo que creés después de combinar ambas cosas.

Es la respuesta de un análisis bayesiano: la distribución del parámetro después de combinar el prior con los datos. En lugar de un solo número, muestra qué valores son más y menos plausibles, y permite contestar preguntas como la probabilidad de que una tasa supere cierto umbral. En algunos casos tiene fórmula exacta, como Beta con datos binomiales; en general se aproxima con muestras de MCMC o con inferencia variacional. Sus conclusiones valen condicionadas al modelo y al prior usados.

**Ejemplo:** Con prior Beta(2, 2) y 3 éxitos en 10 intentos, el posterior es Beta(5, 9).

**Clases:** [Clase 192 — Bayes intro: priors, posterior, MCMC con PyMC](../../classes/parte-3-estadistica-inferencial/192-bayes-intro-priors-posterior-mcmc-con-pymc/README.md)

**Términos asociados:** [Prior](p.md#t-prior) · [Likelihood](l.md#t-likelihood) · [MCMC](m.md#t-mcmc) · [HDI](h.md#t-hdi) · [Posterior predictive](p.md#t-posteriorpredictive)

**Fuentes de la clase 192:**

- McElreath, R. (2020), *Statistical Rethinking* (2ª ed.), CRC Press — el mejor libro para empezar.
- Gelman et al. (2013), *Bayesian Data Analysis* (3ª ed.) — la referencia técnica completa.
- Martin, O. (2024), *Bayesian Modeling and Computation in Python* — Python-first, con PyMC v5.
- [PyMC v5 docs](https://www.pymc.io/) — sección *Introductory Overview*.
- [NumPyro docs](https://num.pyro.ai/) — JAX-based.
- [ArviZ docs](https://arviz-devs.github.io/arviz/) — diagnóstico backend-agnóstico.
- Hoffman & Gelman (2014), *The No-U-Turn Sampler*, JMLR — paper de NUTS.

<a id="t-posteriorpredictive"></a>

## Posterior predictive

Distribución de datos nuevos según el modelo ya actualizado.

Permite hacer predicciones y criticar el modelo. Para cada muestra del posterior generás datos nuevos con la likelihood, así que la distribución resultante suma dos incertidumbres: la del parámetro y el azar propio de las observaciones futuras. Por eso es más dispersa que la que solo mira el parámetro. Usala para dar rangos sobre lo que va a ocurrir y para comparar datos simulados con los reales: si no se parecen, hay que revisar el modelo.

**Ejemplo:** Preguntar cuántas compras habrá en las próximas visitas, no solo cuál es la tasa.

**Clases:** [Clase 192 — Bayes intro: priors, posterior, MCMC con PyMC](../../classes/parte-3-estadistica-inferencial/192-bayes-intro-priors-posterior-mcmc-con-pymc/README.md)

**Términos asociados:** [Posterior](p.md#t-posterior) · [Likelihood](l.md#t-likelihood) · [HDI](h.md#t-hdi) · [WAIC / LOO](w.md#t-waicloo)

**Fuentes de la clase 192:**

- McElreath, R. (2020), *Statistical Rethinking* (2ª ed.), CRC Press — el mejor libro para empezar.
- Gelman et al. (2013), *Bayesian Data Analysis* (3ª ed.) — la referencia técnica completa.
- Martin, O. (2024), *Bayesian Modeling and Computation in Python* — Python-first, con PyMC v5.
- [PyMC v5 docs](https://www.pymc.io/) — sección *Introductory Overview*.
- [NumPyro docs](https://num.pyro.ai/) — JAX-based.
- [ArviZ docs](https://arviz-devs.github.io/arviz/) — diagnóstico backend-agnóstico.
- Hoffman & Gelman (2014), *The No-U-Turn Sampler*, JMLR — paper de NUTS.

<a id="t-ppv"></a>

## PPV

De quienes recibieron un sí, qué fracción era positiva.

El valor predictivo positivo es la proporción de decisiones positivas que resultaron correctas; equivale a la precision. Responde cuánto vale un sí del modelo, y comparar ese valor entre grupos es la paridad predictiva. Usalo cuando importa que la señal signifique lo mismo para todos. Puede coincidir entre grupos mientras las tasas de error difieren, y no es lo mismo que la calibración del puntaje.

**Ejemplo:** 40 aciertos entre 50 aprobados dan 0,8.

**Cuidado:** Si el grupo no tiene decisiones positivas, no está definido.

**Clases:** [Clase 224 — Métricas de fairness: demographic parity, equalized odds, calibration](../../classes/parte-7-etica-fairness-privacidad/224-metricas-de-fairness-demographic-parity-equalized-odds-calibration/README.md)

**Términos asociados:** [Precision](p.md#t-precision) · [TPR / FPR](t.md#t-tprfpr) · [Tasa base](t.md#t-tasabase) · [Calibración](c.md#t-calibracion)

**Contenidos asociados:** Atributo protegido A y notación Y / Ŷ / Ŝ; Demographic parity (statistical parity); Equal opportunity y equalized odds (Hardt 2016); Calibration por grupo (Chouldechova 2017); Teorema de imposibilidad (KMR / Chouldechova 2017); Post-processing: threshold por grupo

**Fuentes de la clase 224:**

- Hardt, M., Price, E., Srebro, N. *Equality of Opportunity in Supervised Learning*, NeurIPS 2016. https://arxiv.org/abs/1610.02413
- Chouldechova, A. *Fair prediction with disparate impact: A study of bias in recidivism prediction instruments*, Big Data 2017. https://arxiv.org/abs/1610.07524
- Kleinberg, J., Mullainathan, S., Raghavan, M. *Inherent Trade-Offs in the Fair Determination of Risk Scores*, ITCS 2017. https://arxiv.org/abs/1609.05807
- Barocas, S., Hardt, M., Narayanan, A. *Fairness and Machine Learning* (fairmlbook.org), **cap. 3** — *Classification*.
- [`fairlearn` documentation](https://fairlearn.org/) — Microsoft, MIT license.
- [`AIF360` documentation](https://aif360.res.ibm.com/) — IBM, Apache 2.0.

<a id="t-prepoda"></a>

## Pre-poda

Frenar el árbol mientras crece.

Es la manera de limitar un árbol durante su crecimiento para que no llegue a memorizar. Se fijan de antemano condiciones de parada, como cuántos niveles puede tener o cuántas filas debe conservar cada hoja, y cuando un corte las viola no se realiza. Es simple y ahorra tiempo de entrenamiento. Usala como punto de partida con cualquier árbol y compará algunos valores en validación, porque límites demasiado estrictos dejan al modelo sin capacidad para captar el patrón.

**Cuidado:** Una pre-poda excesiva produce subajuste.

**Clases:** [Clase 081 — Regularización de árboles](../../classes/parte-1-machine-learning-clasico/081-regularizacion-de-arboles/README.md)

**Términos asociados:** [Pre-pruning](p.md#t-prepruning) · [Post-poda](p.md#t-postpoda) · [`max_depth`](m.md#t-maxdepth) · [Sobreajuste](s.md#t-sobreajuste)

**Contenidos asociados:** Árboles sin regularizar = overfitting garantizado; `max_depth` y `max_leaf_nodes`; `min_samples_split` / `min_samples_leaf`; `max_features`; `ccp_alpha` (cost-complexity pruning); Pre-pruning vs post-pruning

**Fuentes de la clase 081:**

- Géron, **cap. 6** § "Regularization Hyperparameters".
- [scikit-learn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [scikit-learn — Post pruning decision trees with cost complexity pruning](https://scikit-learn.org/1.8/auto_examples/tree/plot_cost_complexity_pruning.html)
- Breiman, Friedman, Olshen & Stone (1984), *Classification and Regression Trees* — el paper original de CART y cost-complexity pruning.

<a id="t-prepruning"></a>

## Pre-pruning

Frenar el crecimiento **durante** el fit con `max_depth`, `min_samples_*`, `max_leaf_nodes`. Rápido y simple — es lo que más se usa.

La pre-poda evita el sobreajuste frenando el árbol mientras se construye. Antes de aceptar un corte se revisan restricciones como la profundidad máxima, las muestras mínimas por nodo o por hoja y la cantidad máxima de hojas; si alguna no se cumple, esa rama se detiene. Es rápida, porque nunca llega a construir lo que no vas a usar, y es la opción práctica más común. Usala como primer recurso y ajustá los límites con validación cruzada.

**Cuidado:** Al ser voraz, puede cortar antes de llegar a una división muy útil que estaba un nivel más abajo.

**Clases:** [Clase 081 — Regularización de árboles](../../classes/parte-1-machine-learning-clasico/081-regularizacion-de-arboles/README.md)

**Términos asociados:** [Pre-poda](p.md#t-prepoda) · [Post-pruning](p.md#t-postpruning) · [`max_depth`](m.md#t-maxdepth) · [`min_samples_leaf`](m.md#t-minsamplesleaf)

**Contenidos asociados:** Árboles sin regularizar = overfitting garantizado; `max_depth` y `max_leaf_nodes`; `min_samples_split` / `min_samples_leaf`; `max_features`; `ccp_alpha` (cost-complexity pruning); Pre-pruning vs post-pruning

**Fuentes de la clase 081:**

- Géron, **cap. 6** § "Regularization Hyperparameters".
- [scikit-learn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [scikit-learn — Post pruning decision trees with cost complexity pruning](https://scikit-learn.org/1.8/auto_examples/tree/plot_cost_complexity_pruning.html)
- Breiman, Friedman, Olshen & Stone (1984), *Classification and Regression Trees* — el paper original de CART y cost-complexity pruning.

<a id="t-preactivacionz"></a>

## Preactivación (`z`)

La suma ponderada que entra a la activación.

Es el valor intermedio de una neurona: multiplicás cada entrada por su peso, sumás el sesgo y obtenés z, antes de aplicar la función de activación. Mirarlo sirve para diagnosticar problemas, porque de dónde cae z depende la pendiente que verá el gradiente. Si z queda muy lejos de cero en una sigmoide, la neurona satura; si queda siempre negativo en una ReLU, la salida es nula. La normalización y la buena inicialización buscan mantenerlo en una zona útil.

**Cuidado:** No lo confundas con la activación, que es el resultado de pasar z por la función.

**Clases:** [Clase 109 — Activaciones: ReLU, ELU, GELU, Swish, Mish](../../classes/parte-2-deep-learning/109-activaciones-relu-elu-gelu-swish-mish/README.md)

**Términos asociados:** [Activación](a.md#t-activacion) · [Peso (`w`) y sesgo (`b`)](p.md#t-pesowysesgob) · [Saturar](s.md#t-saturar) · [Derivada o pendiente](d.md#t-derivadaopendiente)

**Fuentes de la clase 109:**

- Géron, **cap. 11** — *Better Activation Functions*.
- Krizhevsky et al. (2012), *AlexNet* — ReLU al mainstream.
- Clevert et al. (2015), *ELU*, ICLR.
- Hendrycks & Gimpel (2016), *Gaussian Error Linear Units (GELUs)*.
- Ramachandran et al. (2017), *Searching for Activation Functions*, ICLR — Swish.
- Misra (2019), *Mish: A Self Regularized Non-Monotonic Activation Function*.

<a id="t-precision"></a>

## Precision

De lo que marqué como positivo, qué fracción lo era.

Responde cuánto podés confiar en una alarma del modelo. Se calcula como verdaderos positivos sobre todo lo marcado como positivo. Priorizala cuando cada intervención es costosa, como bloquear una cuenta o derivar a revisión manual. Se equilibra contra el recall mediante el umbral. Depende además de la prevalencia: un mismo modelo puede ser menos preciso donde los positivos son más raros. Nunca la informes sola.

**Clases:** [Clase 065 — Precision/Recall tradeoff](../../classes/parte-1-machine-learning-clasico/065-precision-recall-tradeoff/README.md) · [Clase 220 — Métricas: MAP@k, NDCG, recall@k](../../classes/parte-6-sistemas-de-recomendacion/220-metricas-map-k-ndcg-recall-k/README.md)

**Términos asociados:** [Recall](r.md#t-recall) · [FP](f.md#t-fp) · [Prevalencia](p.md#t-prevalencia) · [Umbral](u.md#t-umbral)

**Contenidos asociados:** Threshold de decisión: el default `0` no es sagrado; `decision_function` vs `predict_proba` vs `predict`; `precision_recall_curve`; Elegir threshold según restricción de negocio; `average_precision_score` (AP); Cuándo PR > ROC

**Fuentes de la clase 065:**

- Géron, **cap. 3** § *Precision/Recall Tradeoff* y § *The ROC Curve*.
- [scikit-learn — `precision_recall_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.precision_recall_curve.html)
- [scikit-learn — `average_precision_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.average_precision_score.html)
- [scikit-learn — Precision-Recall example](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)

<a id="t-precisionrecall"></a>

## Precisión / recall

Qué parte de las detecciones acertó / qué parte de los objetos encontraste.

En detección, la precisión responde qué fracción de lo que marcaste era correcto, y el recall qué fracción de los objetos reales encontraste. Una detección cuenta como acierto si coincide la clase y supera el umbral de IoU. Al subir el umbral de confianza suele ganar precisión y perder recall. Elegí el punto de operación según qué error cuesta más: falsas alarmas u objetos omitidos.

**Cuidado:** Mirar solo una de las dos es engañoso: pocas detecciones muy seguras pueden dejar casi todo sin encontrar.

**Clases:** [Clase 132 — Localización, detección, segmentación (+ DETR, Segment Anything, YOLOv11)](../../classes/parte-2-deep-learning/132-localizacion-deteccion-yolo-faster-r-cnn-segmentacion-semantica/README.md)

**Términos asociados:** [Precision](p.md#t-precision) · [Recall](r.md#t-recall) · [IoU](i.md#t-iou) · [AP y mAP](a.md#t-apymap)

**Fuentes de la clase 132:**

- Géron, **cap. 14** — *Object Detection* y *Semantic Segmentation*.
- Carion et al. (2020), *End-to-End Object Detection with Transformers (DETR)*, ECCV.
- Kirillov et al. (2023), *Segment Anything*, ICCV.
- Ravi et al. (2024), *SAM 2: Segment Anything in Images and Videos*, Meta.
- [Ultralytics YOLOv11 docs](https://docs.ultralytics.com/).
- [Segment Anything project](https://segment-anything.com/).

<a id="t-precisionk"></a>

## Precision@k

De las `k` primeras de la lista, qué fracción eran anomalías.

Precision@k mide qué fracción de los primeros k elementos de un ranking eran realmente relevantes, en este caso anomalías. Es útil cuando solo podés revisar una cantidad limitada y te importa la calidad del comienzo de la lista. Elegí k según esa capacidad. En detección de anomalías necesitás una muestra etiquetada o revisada para calcularlo, aunque el detector haya aprendido sin etiquetas.

**Ejemplo:** Si revisás 20 casos y 5 son anomalías, precision@20 es 0,25.

**Cuidado:** No dice cuántas anomalías quedaron fuera; complementalo con recall cuando conozcas el total.

**Clases:** [Clase 099 — Detección de anomalías: Isolation Forest, LOF, One-Class SVM](../../classes/parte-1-machine-learning-clasico/099-deteccion-de-anomalias-isolation-forest-lof-one-class-svm/README.md)

**Términos asociados:** [Puntaje de anomalía](p.md#t-puntajedeanomalia) · [Precision](p.md#t-precision) · [Recall@k](r.md#t-recallk) · [Pass@k](p.md#t-passk)

**Contenidos asociados:** Outlier vs novelty detection; Isolation Forest; Local Outlier Factor (LOF); One-Class SVM; Elliptic Envelope; `score_samples` y umbrales; Evaluación sin labels

**Fuentes de la clase 099:**

- Géron, **cap. 9** § *Anomaly Detection*.
- [sklearn — Novelty and Outlier Detection](https://scikit-learn.org/1.8/modules/outlier_detection.html)
- [sklearn — IsolationForest](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.IsolationForest.html)
- [sklearn — LocalOutlierFactor](https://scikit-learn.org/1.8/modules/generated/sklearn.neighbors.LocalOutlierFactor.html)
- Liu, Ting & Zhou (2008), *Isolation Forest*, ICDM.

<a id="t-precisionrecallcurveytruescores"></a>

## `precision_recall_curve(y_true, scores)`

Devuelve `(precisions, recalls, thresholds)` para todos los thresholds posibles. Notar que `precisions` y `recalls` tienen un elemento más que `thresholds` (el extremo donde recall=0).

Calcula de una vez cómo cambian precision y recall al mover el corte, para que no tengas que probar valores a mano. Recibe las etiquetas reales y puntajes continuos, no clases ya decididas, y devuelve arrays que podés graficar o filtrar para encontrar un umbral que cumpla tu objetivo. Usala en problemas binarios. Al indexar, recordá que los dos primeros arrays tienen un elemento más que el de umbrales.

**Clases:** [Clase 065 — Precision/Recall tradeoff](../../classes/parte-1-machine-learning-clasico/065-precision-recall-tradeoff/README.md)

**Términos asociados:** [Curva Precision-Recall (PR)](c.md#t-curvaprecisionrecallpr) · [Threshold de decisión](t.md#t-thresholddedecision) · [`cross_val_predict(..., method='decision_function')`](c.md#t-crossvalpredictmethoddecisionfunction) · [`average_precision_score(y_true, scores)` (AP)](a.md#t-averageprecisionscoreytruescoresap)

**Contenidos asociados:** Threshold de decisión: el default `0` no es sagrado; `decision_function` vs `predict_proba` vs `predict`; `precision_recall_curve`; Elegir threshold según restricción de negocio; `average_precision_score` (AP); Cuándo PR > ROC

**Fuentes de la clase 065:**

- Géron, **cap. 3** § *Precision/Recall Tradeoff* y § *The ROC Curve*.
- [scikit-learn — `precision_recall_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.precision_recall_curve.html)
- [scikit-learn — `average_precision_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.average_precision_score.html)
- [scikit-learn — Precision-Recall example](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)

<a id="t-precisionscoreytrueypred"></a>

## `precision_score(y_true, y_pred)`

`TP / (TP + FP)`. "De los que predije positivos, cuántos lo eran". Costo de FP alto → maximizar precision.

Calcula en scikit-learn qué proporción de las alarmas del modelo fue correcta. Recibe etiquetas reales y clases predichas. Usala cuando actuar sobre un falso positivo es caro, y reportala junto al recall, porque se puede lograr una precision alta marcando muy pocos casos. En multiclase tenés que indicar cómo promediar. Si no hay ninguna predicción positiva, la división no está definida y la librería avisa según el parámetro zero_division.

**Clases:** [Clase 065 — Precision/Recall tradeoff](../../classes/parte-1-machine-learning-clasico/065-precision-recall-tradeoff/README.md)

**Términos asociados:** [Precision](p.md#t-precision) · [`recall_score(y_true, y_pred)`](r.md#t-recallscoreytrueypred) · [FP](f.md#t-fp) · [Macro vs micro averaging](m.md#t-macrovsmicroaveraging)

**Contenidos asociados:** Threshold de decisión: el default `0` no es sagrado; `decision_function` vs `predict_proba` vs `predict`; `precision_recall_curve`; Elegir threshold según restricción de negocio; `average_precision_score` (AP); Cuándo PR > ROC

**Fuentes de la clase 065:**

- Géron, **cap. 3** § *Precision/Recall Tradeoff* y § *The ROC Curve*.
- [scikit-learn — `precision_recall_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.precision_recall_curve.html)
- [scikit-learn — `average_precision_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.average_precision_score.html)
- [scikit-learn — Precision-Recall example](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)

<a id="t-predicatepushdown"></a>

## Predicate pushdown

Aplicar el filtro al leer el archivo.

Reduce la lectura llevando las condiciones del filtro lo más cerca posible del archivo. En formatos como Parquet, el motor usa los mínimos y máximos de cada bloque para saltear los que no pueden cumplirlas, en vez de cargar todo y filtrar después. En Polars aparece al usar el modo lazy, que ve la consulta completa. Rinde cuando los datos están ordenados o agrupados según la columna filtrada.

**Cuidado:** Una función Python opaca puede impedirlo: revisá el plan con explain.

**Clases:** [Clase 211 — Polars como alternativa moderna](../../classes/parte-5-ingenieria-de-datos/211-polars-como-alternativa-moderna/README.md)

**Términos asociados:** [Projection pushdown](p.md#t-projectionpushdown) · [Row group](r.md#t-rowgroup) · [Estadísticas](e.md#t-estadisticas) · [Lazy](l.md#t-lazy) · [Particionado](p.md#t-particionado)

**Contenidos asociados:** Eager vs Lazy API; Expressions: paralelización implícita; `scan_parquet`/`scan_csv` + predicate pushdown; Streaming engine para datasets > RAM; Arrow interop con DuckDB/pandas; `when().then().otherwise()` y `over()`

**Fuentes de la clase 211:**

- [Polars docs](https://docs.pola.rs/) — empezar por *Getting started*.
- [Polars vs pandas migration guide](https://docs.pola.rs/user-guide/migration/pandas/).
- [DB benchmark (DuckDB Labs)](https://duckdblabs.github.io/db-benchmark/) — Polars vs DuckDB vs pandas vs Spark en 5/50/500 GB.
- *Modern Polars* (book): https://kevinheavey.github.io/modern-polars/
- [`hyperscan` Arrow ecosystem](https://arrow.apache.org/docs/) — zero-copy interop.

<a id="t-prediccionbase"></a>

## Predicción base

Lo que el modelo diría sin saber nada de la fila: un promedio de referencia.

Es el punto de partida contra el que se explica una predicción en SHAP: lo que el modelo diría en promedio sin conocer las columnas de esa fila, calculado sobre datos de referencia. A partir de ahí cada columna suma o resta una contribución, y la base más todas ellas reconstruye la salida del modelo para el caso. Revisala siempre al leer una explicación, porque define respecto de qué se está comparando.

**Ejemplo:** Si la base es 50 y las contribuciones son más 8 y menos 3, la salida explicada es 55.

**Cuidado:** Cambiar los datos de referencia cambia la base y las contribuciones.

**Clases:** [Clase 087 — SHAP en profundidad: TreeExplainer, KernelExplainer, DeepExplainer](../../classes/parte-1-machine-learning-clasico/087-shap-en-profundidad-treeexplainer-deepexplainer/README.md)

**Términos asociados:** [Valor de Shapley (`φ`)](v.md#t-valordeshapley) · [Explicación local](e.md#t-explicacionlocal) · [Log-odds](l.md#t-logodds) · [Coalición](c.md#t-coalicion)

**Fuentes de la clase 087:**

- Lundberg & Lee (2017), *A Unified Approach to Interpreting Model Predictions*, NeurIPS.
- Lundberg et al. (2020), *From local explanations to global understanding with explainable AI for trees*, Nature Machine Intelligence.
- [SHAP docs](https://shap.readthedocs.io/).
- Molnar, C. *Interpretable Machine Learning* — cap. SHAP.

<a id="t-prediccionoutoffold"></a>

## Predicción out-of-fold

Predicción hecha por un modelo que no entrenó con esa fila.

Permite diagnosticar sobre los datos de entrenamiento como si fueran nuevos. Se divide el conjunto en folds y cada fila recibe la predicción de un modelo ajustado con los otros. Usala para armar matrices de confusión, elegir umbrales, buscar ejemplos difíciles o alimentar un metamodelo en stacking. El preprocesamiento debe ajustarse dentro de cada fold; si usó la fila excluida, la predicción ya no es honesta.

**Clases:** [Clase 068 — Análisis de errores](../../classes/parte-1-machine-learning-clasico/068-analisis-de-errores/README.md)

**Términos asociados:** [`cross_val_predict(..., method='decision_function')`](c.md#t-crossvalpredictmethoddecisionfunction) · [Out-of-fold predictions (OOF)](o.md#t-outoffoldpredictionsoof) · [Fold](f.md#t-fold) · [Leakage](l.md#t-leakage)

**Contenidos asociados:** Confusion matrix cruda vs normalizada por fila; Off-diagonals: qué clase se confunde con cuál; Inspección visual de hard examples; Slice analysis (error por subgrupo); Data-centric AI: cuándo arreglar datos; Error analysis loop

**Fuentes de la clase 068:**

- Géron, *Hands-On ML*, **cap. 3** § "Error Analysis".
- Andrew Ng — [A Chat with Andrew on MLOps: From Model-centric to Data-centric AI](https://www.youtube.com/watch?v=06-AZXmwHjo).
- [scikit-learn — `confusion_matrix` y `ConfusionMatrixDisplay`](https://scikit-learn.org/1.8/modules/model_evaluation.html#confusion-matrix).
- [scikit-learn — `cross_val_predict`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_predict.html).

<a id="t-preferencia"></a>

## Preferencia

Un prompt con una respuesta elegida y otra rechazada.

Es el dato básico del alineamiento: un prompt acompañado de una respuesta elegida y otra rechazada. Para personas o modelos suele ser más fácil comparar dos opciones que asignar un puntaje absoluto. Estos pares entrenan un modelo de recompensa o se usan directamente en DPO. Su calidad es decisiva: definí criterios claros, revisá la consistencia entre anotadores y buscá variedad de situaciones.

**Ejemplo:** Ante una consulta, se marca como elegida la respuesta correcta y concisa frente a una evasiva.

**Cuidado:** Etiquetas inconsistentes o sesgadas se transfieren al modelo.

**Clases:** [Clase 150 — DPO y RLHF: alineamiento de LLMs](../../classes/parte-2-deep-learning/150-dpo-rlhf-alineamiento-de-llms/README.md)

**Términos asociados:** [DPO](d.md#t-dpo) · [Reward model](r.md#t-rewardmodel) · [Política (`π`)](p.md#t-politica) · [SFT](s.md#t-sft)

**Fuentes de la clase 150:**

- Ouyang et al. (2022), *Training language models to follow instructions with human feedback (InstructGPT)*, NeurIPS.
- Rafailov et al. (2023), *Direct Preference Optimization*, NeurIPS.
- Ethayarajh et al. (2024), *KTO*, NeurIPS.
- Hong et al. (2024), *ORPO*.
- [TRL docs](https://huggingface.co/docs/trl).

<a id="t-prefetch"></a>

## Prefetch

Preparar el próximo lote mientras se procesa el actual.

Si preparar datos y entrenar ocurren en serie, el acelerador espera mientras la CPU lee y viceversa. Prefetch superpone ambas tareas: mientras el modelo procesa un lote, se prepara el siguiente y se deja en un buffer. En tf.data se agrega al final del pipeline, con AUTOTUNE para que ajuste la cantidad. Reduce los tiempos muertos, aunque no arregla una etapa que es en sí demasiado lenta.

**Clases:** [Clase 124 — tf.data API](../../classes/parte-2-deep-learning/124-tf-data-api/README.md)

**Términos asociados:** [Buffer](b.md#t-buffer) · [Pipeline de datos](p.md#t-pipelinededatos) · [Cuello de botella](c.md#t-cuellodebotella) · [`DataLoader`](d.md#t-dataloader)

**Fuentes de la clase 124:**

- Géron, **cap. 13** — *The Data API*.
- [TF — tf.data: Build TensorFlow input pipelines](https://www.tensorflow.org/guide/data).
- [TF — Better performance with the tf.data API](https://www.tensorflow.org/guide/data_performance).

<a id="t-prefill"></a>

## Prefill

Procesar el prompt completo de una vez.

Es la primera fase de la inferencia de un LLM: el modelo procesa todos los tokens del prompt de una vez y construye la KV cache que después va a reutilizar. Resuelve el arranque de la generación sin repetir cuentas en cada paso. Como los tokens se calculan en paralelo, suele estar limitada por cómputo, y su duración pesa mucho en el tiempo hasta el primer token. Pensá en ella cuando diagnosticás demoras iniciales, sobre todo con prompts largos o contextos recuperados por RAG.

**Cuidado:** Un prompt muy largo puede frenar a otros pedidos que están generando si el servidor no reparte bien los turnos.

**Clases:** [Clase 151 — vLLM y TGI: serving de LLMs en producción](../../classes/parte-2-deep-learning/151-vllm-tgi-serving-llm-produccion/README.md)

**Términos asociados:** [Decode](d.md#t-decode) · [TTFT](t.md#t-ttft) · [Batching](b.md#t-batching)

**Fuentes de la clase 151:**

- Kwon et al. (2023), *Efficient Memory Management for LLM Serving with PagedAttention*, SOSP.
- [vLLM docs](https://docs.vllm.ai/).
- [TGI docs](https://huggingface.co/docs/text-generation-inference).
- [Outlines (structured output)](https://github.com/outlines-dev/outlines).

<a id="t-prefillydecode"></a>

## Prefill y decode

Procesar el prompt / generar token por token.

Generar texto tiene dos fases con comportamientos distintos. En prefill se procesa todo el prompt de una vez, en paralelo, y se llena la caché; suele estar limitada por cómputo y define buena parte del tiempo hasta el primer token. En decode se produce un token por vez, leyendo toda la caché, y suele limitar el ancho de banda de memoria. Medirlas por separado orienta qué optimizar.

**Cuidado:** Un promedio de velocidad que mezcle ambas fases puede ocultar dónde está el problema.

**Clases:** [Clase 144 — Flash Attention v2/v3, RoPE, GQA: el motor de los LLMs modernos](../../classes/parte-2-deep-learning/144-flash-attention-rope-gqa-llm-engines/README.md)

**Términos asociados:** [Prefill](p.md#t-prefill) · [Decode](d.md#t-decode) · [KV cache](k.md#t-kvcache) · [TTFT](t.md#t-ttft)

**Fuentes de la clase 144:**

- Dao et al. (2022, 2023, 2024), *FlashAttention v1/v2/v3*.
- Su et al. (2021), *RoFormer: Enhanced Transformer with Rotary Position Embedding*.
- Ainslie et al. (2023), *GQA: Training Generalized Multi-Query Transformer Models*.
- Touvron et al. (2023), *Llama 2*.

<a id="t-preprocesamiento"></a>

## Preprocesamiento

Transformar datos crudos en los números que espera la red.

La red solo opera con números en ciertos formatos y rangos. El preprocesamiento transforma lo crudo en eso: escalar píxeles, normalizar columnas, codificar categorías, tokenizar texto o redimensionar imágenes. Debe ser idéntico al entrenar y al predecir, por eso puede incluirse como capas dentro del modelo, de modo que viaje con él. Las estadísticas que necesite se calculan solo con los datos de entrenamiento.

**Cuidado:** Un rango de entrada distinto del que espera un modelo preentrenado degrada resultados sin dar error.

**Clases:** [Clase 126 — Keras preprocessing layers](../../classes/parte-2-deep-learning/126-keras-preprocessing-layers/README.md) · [Clase 170 — TensorFlow.js (navegador)](../../classes/parte-2-deep-learning/170-tensorflow-js-navegador/README.md)

**Términos asociados:** [`adapt`](a.md#t-adapt) · [Train-serve skew](t.md#t-trainserveskew) · [Vocabulario](v.md#t-vocabulario) · [Feature scaling](f.md#t-featurescaling)

**Fuentes de la clase 126:**

- Géron, **cap. 13** — *Preprocessing Data with Keras Preprocessing Layers*.
- [Keras — Preprocessing layers](https://keras.io/api/layers/preprocessing_layers/).
- [Keras — Working with preprocessing layers](https://keras.io/guides/preprocessing_layers/).

<a id="t-presupuesto"></a>

## Presupuesto

El `ε` total que aceptás gastar sobre los mismos datos.

Es el límite total de pérdida de privacidad que se acepta para un conjunto de datos. Cada consulta consume una parte y, por composición básica, los épsilon se suman; al agotarlo no deberían publicarse más resultados. Existe porque promediando muchas respuestas ruidosas se puede recuperar el valor real. Planificá cómo repartirlo entre consultas, incluida la validación. Registrá cada gasto realizado.

**Ejemplo:** Cinco consultas con épsilon 0,2 gastan 1 en total.

**Cuidado:** Procesar una salida ya publicada no gasta más, pero volver a mirar los datos sí.

**Clases:** [Clase 225 — Privacidad diferencial: intro](../../classes/parte-7-etica-fairness-privacidad/225-privacidad-diferencial-intro/README.md)

**Términos asociados:** [`ε` (épsilon)](simbolos.md#t-epsilon) · [Sensibilidad (`Δf`)](s.md#t-sensibilidadf) · [Ruido de Laplace](r.md#t-ruidodelaplace)

**Contenidos asociados:** Anonimización falla (Netflix Prize, AOL search logs); Definición (ε, δ)-DP y datasets vecinos; Sensibilidad `Δf`; Mecanismos Laplace y Gaussiano; Composición y post-processing; DP-SGD (Abadi 2016)

**Fuentes de la clase 225:**

- Dwork, McSherry, Nissim, Smith. [*Calibrating Noise to Sensitivity in Private Data Analysis*](https://link.springer.com/chapter/10.1007/11681878_14) (TCC 2006) — el paper original que define DP.
- Dwork, C., Roth, A. [*The Algorithmic Foundations of Differential Privacy*](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf) (Foundations and Trends, 2014) — el libro de referencia.
- Abadi et al. [*Deep Learning with Differential Privacy*](https://arxiv.org/abs/1607.00133) (CCS 2016) — DP-SGD + moments accountant.
- [Opacus](https://opacus.ai/) — DP-SGD en PyTorch (Meta).
- [TensorFlow Privacy](https://github.com/tensorflow/privacy) — DP-SGD en TF/Keras (Google).
- [IBM diffprivlib](https://github.com/IBM/differential-privacy-library) — mecanismos básicos sklearn-compatible.

<a id="t-prevalencia"></a>

## Prevalencia

Fracción de positivos en los datos.

Dice qué tan frecuente es lo que buscás, dato necesario para interpretar cualquier métrica. Se calcula dividiendo los positivos por el total. Fija el piso de la curva precision-recall y condiciona la precision: con el mismo comportamiento del modelo por clase, si los positivos son más raros, una alarma tiene menos chances de ser cierta. Medila en la población donde vas a operar, no en una muestra balanceada artificialmente.

**Clases:** [Clase 064 — Class imbalance: SMOTE, ADASYN, class_weight, threshold tuning](../../classes/parte-1-machine-learning-clasico/064-class-imbalance-smote-adasyn-class-weight/README.md) · [Clase 066 — Curva ROC y AUC](../../classes/parte-1-machine-learning-clasico/066-curva-roc-y-auc/README.md)

**Términos asociados:** [Clase minoritaria](c.md#t-claseminoritaria) · [Precision](p.md#t-precision) · [Curva Precision-Recall (PR)](c.md#t-curvaprecisionrecallpr) · [Calibración](c.md#t-calibracion)

**Fuentes de la clase 064:**

- Chawla et al. (2002), *SMOTE*, JAIR.
- He et al. (2008), *ADASYN*, IJCNN.
- Saito & Rehmsmeier (2015), *The Precision-Recall Plot Is More Informative than the ROC Plot*, PLOS ONE.
- [imbalanced-learn docs](https://imbalanced-learn.org/).

<a id="t-prior"></a>

## Prior

Lo que creés del parámetro antes de ver los datos.

Permite incorporar lo que sabés de un parámetro antes de mirar los datos nuevos, expresado como una distribución de probabilidad. Bayes lo combina con la likelihood para producir el posterior. Pesa mucho cuando hay pocos datos y poco cuando hay muchos. Es útil con conocimiento previo del dominio o muestras chicas; en recomendadores, acercar hacia un promedio global los ítems con pocas notas usa la misma idea. Conviene elegir priors débilmente informativos y comprobar si el resultado cambia con otro razonable.

**Ejemplo:** Una distribución Beta(1, 1) es uniforme: antes de ver datos trata por igual todas las tasas.

**Cuidado:** Un prior enorme y plano no es necesariamente neutral y puede volver inestable el muestreo.

**Clases:** [Clase 192 — Bayes intro: priors, posterior, MCMC con PyMC](../../classes/parte-3-estadistica-inferencial/192-bayes-intro-priors-posterior-mcmc-con-pymc/README.md) · [Clase 221 — Cold-start problem](../../classes/parte-6-sistemas-de-recomendacion/221-cold-start-problem/README.md)

**Términos asociados:** [Likelihood](l.md#t-likelihood) · [Posterior](p.md#t-posterior) · [Shrinkage](s.md#t-shrinkage) · [Modelo jerárquico](m.md#t-modelojerarquico)

**Fuentes de la clase 192:**

- McElreath, R. (2020), *Statistical Rethinking* (2ª ed.), CRC Press — el mejor libro para empezar.
- Gelman et al. (2013), *Bayesian Data Analysis* (3ª ed.) — la referencia técnica completa.
- Martin, O. (2024), *Bayesian Modeling and Computation in Python* — Python-first, con PyMC v5.
- [PyMC v5 docs](https://www.pymc.io/) — sección *Introductory Overview*.
- [NumPyro docs](https://num.pyro.ai/) — JAX-based.
- [ArviZ docs](https://arviz-devs.github.io/arviz/) — diagnóstico backend-agnóstico.
- Hoffman & Gelman (2014), *The No-U-Turn Sampler*, JMLR — paper de NUTS.

<a id="t-priorpz"></a>

## Prior `p(z)`

Cómo queremos que se repartan los códigos: `N(0, I)`.

Es la distribución que un VAE toma como referencia para repartir los códigos, habitualmente una normal estándar. Durante el entrenamiento, el término KL empuja la distribución que produce el encoder hacia ella, lo que ordena el espacio latente. Después, para generar datos nuevos, muestreás z del prior y lo pasás por el decoder. Sin esa regularización podrían quedar zonas vacías donde el decoder produce salidas sin sentido.

**Cuidado:** Si la KL domina demasiado, el encoder ignora la entrada: es el colapso del posterior.

**Clases:** [Clase 157 — Variational Autoencoders (VAE)](../../classes/parte-2-deep-learning/157-variational-autoencoders-vae/README.md)

**Términos asociados:** [Latente `z`](l.md#t-latentez) · [ELBO](e.md#t-elbo) · [Reparametrización](r.md#t-reparametrizacion)

**Fuentes de la clase 157:**

- Géron, **cap. 17** — *Variational Autoencoders*.
- Kingma & Welling (2014), *Auto-Encoding Variational Bayes*, ICLR.
- Higgins et al. (2017), *β-VAE*, ICLR.
- van den Oord et al. (2017), *Neural Discrete Representation Learning (VQ-VAE)*, NeurIPS.

<a id="t-probe"></a>

## Probe

Pregunta periódica sobre la salud de un contenedor.

Es la manera en que Kubernetes averigua el estado de un contenedor, mediante pedidos o comandos periódicos. Liveness pregunta si hay que reiniciarlo; readiness, si puede recibir tráfico; startup da tiempo a arranques lentos antes de que las otras actúen. Configurarlas bien permite actualizar sin cortes y recuperar procesos trabados. Para modelos, la readiness debe confirmar que se pueda predecir.

**Ejemplo:** Una startup probe que tolera 30 intentos cada 5 segundos concede hasta 150 segundos para arrancar.

**Cuidado:** No hagas depender la liveness de una base externa: si cae, se reinician todos los pods sin arreglar nada.

**Clases:** [Clase 200 — Kubernetes para servir modelos a escala](../../classes/parte-4-mlops/200-kubernetes-para-servir-modelos-a-escala/README.md)

**Términos asociados:** [Pod](p.md#t-pod) · [Service](s.md#t-service) · [503](simbolos.md#t-503) · [`requests` / `limits`](r.md#t-requestslimits)

**Contenidos asociados:** Pod, Deployment, ReplicaSet, Service; Probes (liveness, readiness, startup); Resources: requests vs limits; HPA: CPU + custom metrics (latency, queue depth); Rolling update + rollback; Ingress + service mesh (mention)

**Fuentes de la clase 200:**

- Burns et al. *Kubernetes: Up and Running* (3ª ed., O'Reilly, 2022).
- [Kubernetes docs](https://kubernetes.io/docs/concepts/) — *Workloads*, *Services*, *Scheduling, Preemption and Eviction*.
- [Probes guide](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/) — patrones correctos.
- [Horizontal Pod Autoscaler walkthrough](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/).
- [Kind quickstart](https://kind.sigs.k8s.io/docs/user/quick-start/) — cluster local en segundos.

<a id="t-procesoforward"></a>

## Proceso forward

Agregar ruido de a poco; no se aprende.

Es la parte fija de un modelo de difusión: se agrega ruido gaussiano de a poco a una imagen limpia hasta volverla prácticamente ruido puro. No tiene parámetros que aprender; lo define un calendario de varianzas. Tiene una fórmula cerrada para saltar directo a cualquier paso, y eso permite entrenar eligiendo pasos al azar. Con esos ejemplos ruidosos la red aprende a predecir el ruido agregado.

**Cuidado:** Cambiar el calendario cambia cuánta señal queda en cada paso y afecta el entrenamiento.

**Clases:** [Clase 159 — Modelos de difusión (+ Stable Diffusion XL, ControlNet, LCM)](../../classes/parte-2-deep-learning/159-modelos-de-difusion-ddpm-score-based/README.md)

**Términos asociados:** [Proceso reverse](p.md#t-procesoreverse) · [`β_t`](simbolos.md#t-t) · [Corrupción](c.md#t-corrupcion) · [U-Net](u.md#t-unet)

**Fuentes de la clase 159:**

- Géron, **cap. 17** — *Diffusion Models*.
- Ho, Jain & Abbeel (2020), *Denoising Diffusion Probabilistic Models*, NeurIPS.
- Rombach et al. (2022), *Stable Diffusion*, CVPR.
- Zhang, Rao & Agrawala (2023), *ControlNet*, ICCV.
- Luo et al. (2023), *Latent Consistency Models*.
- [diffusers docs](https://huggingface.co/docs/diffusers).

<a id="t-procesoreverse"></a>

## Proceso reverse

Quitar ruido de a poco; usa una red.

Es el camino de generación de un modelo de difusión: se parte de ruido y se lo quita de a poco, usando en cada paso una red que predice el ruido presente. El sampler decide cómo usar esa predicción para avanzar. Generar es iterativo, así que cuesta más que una sola pasada. Ajustá el número de pasos y el sampler para equilibrar calidad y tiempo, sin necesidad de reentrenar.

**Cuidado:** Pocos pasos pueden dar imágenes borrosas, salvo con modelos preparados para eso.

**Clases:** [Clase 159 — Modelos de difusión (+ Stable Diffusion XL, ControlNet, LCM)](../../classes/parte-2-deep-learning/159-modelos-de-difusion-ddpm-score-based/README.md)

**Términos asociados:** [Proceso forward](p.md#t-procesoforward) · [`β_t`](simbolos.md#t-t) · [U-Net](u.md#t-unet) · [CFG](c.md#t-cfg)

**Fuentes de la clase 159:**

- Géron, **cap. 17** — *Diffusion Models*.
- Ho, Jain & Abbeel (2020), *Denoising Diffusion Probabilistic Models*, NeurIPS.
- Rombach et al. (2022), *Stable Diffusion*, CVPR.
- Zhang, Rao & Agrawala (2023), *ControlNet*, ICCV.
- Luo et al. (2023), *Latent Consistency Models*.
- [diffusers docs](https://huggingface.co/docs/diffusers).

<a id="t-produccion"></a>

## Producción

El lugar donde el modelo atiende pedidos reales.

Es el entorno donde las predicciones tienen consecuencias: usuarios o sistemas reales las consumen. A diferencia del cuaderno de experimentos, acá importan la disponibilidad, la latencia, las entradas mal formadas y los cambios en los datos con el tiempo. Por eso necesitás empaquetar el modelo con su preprocesamiento, monitorearlo y tener forma de volver atrás. Llevá algo a producción cuando alguien vaya a depender de su respuesta, y asumí que ahí empieza el mantenimiento.

**Clases:** [Clase 059 — Launch, monitoreo y mantenimiento de modelos](../../classes/parte-1-machine-learning-clasico/059-launch-monitoreo-y-mantenimiento/README.md)

**Términos asociados:** [Deployment](d.md#t-deployment) · [Rollback](r.md#t-rollback) · [Data drift](d.md#t-datadrift) · [Governance](g.md#t-governance)

**Contenidos asociados:** Pipeline de deploy: `joblib.dump`, contenedor, endpoint; Data drift (inputs cambian) vs. model drift (performance baja); Métricas de drift: PSI, KS-test, distancia de Wasserstein; Retraining: calendario, trigger por drift, trigger por KPI; Estrategias de release: shadow, canary, A/B; Alertas y observabilidad; Model Cards y Datasheets; Governance y rollback

**Fuentes de la clase 059:**

- Géron, **cap. 2** § *Launch, Monitor, and Maintain Your System*.
- Mitchell et al. (2019). [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993). FAT* 2019.
- Gebru et al. (2018). [*Datasheets for Datasets*](https://arxiv.org/abs/1803.09010).
- [HuggingFace Model Cards guide](https://huggingface.co/docs/hub/model-cards).
- [Google `model-card-toolkit`](https://github.com/tensorflow/model-card-toolkit).
- [EU AI Act — documentación técnica (Anexo IV)](https://artificialintelligenceact.eu/).

<a id="t-productopunto"></a>

## Producto punto

Multiplicar dos vectores posición a posición y sumar.

Condensa dos vectores del mismo largo en un único número: se multiplica cada par de posiciones y se suman los resultados. Mide cuánto apuntan en la misma dirección, ponderado por sus longitudes. Es la operación básica detrás de una predicción lineal, de una neurona y de la factorización de matrices, donde la afinidad entre un usuario y un ítem se estima cruzando sus factores. En NumPy se escribe con arroba o con np.dot.

**Ejemplo:** Con pesos y cantidades como dos vectores, el producto punto devuelve el total ponderado.

**Cuidado:** Un valor grande puede deberse a vectores largos y no a que sean parecidos; para comparar solo la dirección usá similitud coseno.

**Clases:** [Clase 020 — NumPy: álgebra lineal con numpy.linalg](../../classes/parte-0-prerrequisitos/020-numpy-algebra-lineal-con-numpy-linalg/README.md) · [Clase 217 — Factorización de matrices: SVD, ALS](../../classes/parte-6-sistemas-de-recomendacion/217-factorizacion-de-matrices-svd-als/README.md)

**Términos asociados:** [Vector](v.md#t-vector) · [Norma](n.md#t-norma) · [Similitud coseno](s.md#t-similitudcoseno) · [Factor latente](f.md#t-factorlatente)

**Contenidos asociados:** `@` operador (PEP 465): multiplicación matricial; Producto punto vs producto matricial; Resolver sistemas: `solve` vs `inv`; Norma, det, rank, trace; SVD — la factorización universal; Eigen

**Fuentes de la clase 020:**

- VanderPlas cap. 2 (overview NumPy).
- [`numpy.linalg` reference](https://numpy.org/doc/2.4/reference/routines.linalg.html)
- [PEP 465 — `@` operator](https://peps.python.org/pep-0465/)
- Trefethen & Bau, *Numerical Linear Algebra* (1997) — fondo matemático.

<a id="t-productopuntovsproductomatricial"></a>

## Producto punto vs producto matricial

**Punto** (vector·vector → escalar): `a @ b` = `sum(a*b)`. **Matricial** (matriz @ matriz → matriz): regla "fila por columna". Shapes: `(m,n) @ (n,p) → (m,p)`.

El producto punto multiplica dos vectores posición a posición y suma, dando un número; sirve para totales ponderados y para medir alineación entre vectores. El producto matricial repite esa idea entre cada fila de una matriz y cada columna de otra, y permite aplicar muchas combinaciones a la vez. Antes de multiplicar, comprobá que coincidan las dimensiones internas. Anotar las shapes ayuda mucho.

**Ejemplo:** Cantidades `[2, 3]` por precios `[10, 5]` dan el total 35.

**Cuidado:** Confundirlos con la multiplicación elemento a elemento.

**Clases:** [Clase 020 — NumPy: álgebra lineal con numpy.linalg](../../classes/parte-0-prerrequisitos/020-numpy-algebra-lineal-con-numpy-linalg/README.md)

**Términos asociados:** [Operador `@`](o.md#t-operador) · [Producto punto](p.md#t-productopunto) · [Matriz](m.md#t-matriz)

**Contenidos asociados:** `@` operador (PEP 465): multiplicación matricial; Producto punto vs producto matricial; Resolver sistemas: `solve` vs `inv`; Norma, det, rank, trace; SVD — la factorización universal; Eigen

**Fuentes de la clase 020:**

- VanderPlas cap. 2 (overview NumPy).
- [`numpy.linalg` reference](https://numpy.org/doc/2.4/reference/routines.linalg.html)
- [PEP 465 — `@` operator](https://peps.python.org/pep-0465/)
- Trefethen & Bau, *Numerical Linear Algebra* (1997) — fondo matemático.

<a id="t-profiling"></a>

## Profiling

Medir en qué se va el tiempo de un programa.

Antes de optimizar hay que saber qué parte es lenta, porque la intuición suele equivocarse. Un perfilador ejecuta tu programa y registra cuánto tiempo, o memoria, consume cada función o línea. Con ese informe te concentrás en el tramo que realmente pesa. Usalo cuando algo funciona bien pero tarda demasiado; empezá midiendo en grande y después afiná. En IPython, `%prun` es una puerta de entrada. Volvé a medir después de cada cambio.

**Ejemplo:** Descubrís que casi todo el tiempo se va en leer archivos y no en el cálculo que pensabas reescribir.

**Cuidado:** Optimizar sin medir, o medir con datos tan chicos que no representan el caso real.

**Clases:** [Clase 002 — Jupyter y JupyterLab — kernels, magics, debugging, profiling](../../classes/parte-0-prerrequisitos/002-jupyter-y-jupyterlab-kernels-magics-debugging-profiling/README.md)

**Términos asociados:** [`%timeit` vs `%%time`](simbolos.md#t-timeitvstime) · [Magic](m.md#t-magic) · [Vectorización](v.md#t-vectorizacion)

**Contenidos asociados:** Kernel ↔ frontend ↔ servidor; Modo comando vs modo edición + atajos; Magics line (`%`) vs cell (`%%`); `%timeit` y `%%time`; `%debug` + pdb; `%prun` y `%lprun`; Registro de kernels por venv

**Fuentes de la clase 002:**

- VanderPlas, **cap. 1** — *IPython: Beyond Normal Python*.
- [IPython magics reference](https://ipython.readthedocs.io/en/9.12.0/interactive/magics.html)
- [JupyterLab user guide](https://jupyterlab.readthedocs.io/)

<a id="t-profundidadmaxdepth"></a>

## Profundidad (`max_depth`)

Distancia desde la raíz hasta la hoja más lejana. Controla complejidad: sin tope, CART crece hasta que cada hoja es pura → overfitting casi garantizado. Se ataca en la **Clase 081**.

La profundidad mide cuántas preguntas encadenadas hay desde la raíz hasta la hoja más lejana, y es la forma más directa de controlar cuán complejo es un árbol. Cada nivel permite partir los grupos anteriores y capturar interacciones más finas. Si no ponés un tope, CART sigue cortando hasta que las hojas quedan puras o no se puede dividir más, y memoriza el entrenamiento. Limitala con max_depth cuando notes mucha distancia entre el error de entrenamiento y el de validación, y elegí el valor con validación cruzada.

**Cuidado:** Un tope demasiado bajo produce subajuste: el árbol no llega a capturar patrones reales.

**Clases:** [Clase 080 — Árboles de decisión: entrenamiento, visualización, CART](../../classes/parte-1-machine-learning-clasico/080-arboles-de-decision-entrenamiento-visualizacion-cart/README.md)

**Términos asociados:** [`max_depth`](m.md#t-maxdepth) · [Sobreajuste](s.md#t-sobreajuste) · [Pre-pruning](p.md#t-prepruning) · [Hoja (leaf)](h.md#t-hojaleaf)

**Contenidos asociados:** `DecisionTreeClassifier` API; Algoritmo CART; Criterio Gini vs Entropy; Visualización: `plot_tree` y Graphviz; Interpretación de nodos; Decision boundary axis-aligned

**Fuentes de la clase 080:**

- Géron, **cap. 6** — *Decision Trees*, secciones *Training and Visualizing* y *Making Predictions*.
- [sklearn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [`DecisionTreeClassifier` API](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeClassifier.html)
- [Graphviz](https://graphviz.org/) — para `export_graphviz` + `dot`.

<a id="t-projectionpushdown"></a>

## Projection pushdown

Leer solo las columnas necesarias.

Consiste en leer solo las columnas que la consulta necesita, incluidas las usadas para filtrar o unir. En un formato columnar las demás ni se cargan ni se descomprimen, lo que ahorra tiempo, memoria y, en servicios que cobran por bytes, dinero. Motores como Polars lo aplican solos en modo lazy. Para aprovecharlo, evitá seleccionar todas las columnas por costumbre.

**Ejemplo:** Aunque pidas solo la tarifa, el motor lee también el día si filtrás por él.

**Clases:** [Clase 211 — Polars como alternativa moderna](../../classes/parte-5-ingenieria-de-datos/211-polars-como-alternativa-moderna/README.md)

**Términos asociados:** [Predicate pushdown](p.md#t-predicatepushdown) · [Almacenamiento columnar](a.md#t-almacenamientocolumnar) · [Formato columnar](f.md#t-formatocolumnar) · [Lazy](l.md#t-lazy)

**Contenidos asociados:** Eager vs Lazy API; Expressions: paralelización implícita; `scan_parquet`/`scan_csv` + predicate pushdown; Streaming engine para datasets > RAM; Arrow interop con DuckDB/pandas; `when().then().otherwise()` y `over()`

**Fuentes de la clase 211:**

- [Polars docs](https://docs.pola.rs/) — empezar por *Getting started*.
- [Polars vs pandas migration guide](https://docs.pola.rs/user-guide/migration/pandas/).
- [DB benchmark (DuckDB Labs)](https://duckdblabs.github.io/db-benchmark/) — Polars vs DuckDB vs pandas vs Spark en 5/50/500 GB.
- *Modern Polars* (book): https://kevinheavey.github.io/modern-polars/
- [`hyperscan` Arrow ecosystem](https://arrow.apache.org/docs/) — zero-copy interop.

<a id="t-projection3d"></a>

## `projection='3d'`

Parámetro al crear axes (`fig.add_subplot(111, projection='3d')`) que habilita el toolkit 3D (mplot3d). Sin esto, las llamadas 3D fallan.

Es la opción que convierte un eje común en uno tridimensional de mplot3d, con un tercer eje y métodos para superficies, mallas y puntos en el espacio. Se indica al crear el eje. Usalo cuando la forma volumétrica aporte comprensión; para comparar valores con precisión, un gráfico de contorno o un mapa de calor suele ser mejor. Después graficás con métodos del propio eje.

**Ejemplo:** Visualizar la superficie de una función de costo con dos parámetros.

**Cuidado:** La proyección se elige al crear el eje; no se le puede agregar después a uno de dos dimensiones.

**Clases:** [Clase 040 — Matplotlib: 3D plotting](../../classes/parte-0-prerrequisitos/040-matplotlib-3d-plotting/README.md)

**Términos asociados:** [`add_subplot(spec)`](a.md#t-addsubplotspec) · [`plot_surface(X, Y, Z)`](p.md#t-plotsurfacexyz) · [Oclusión](o.md#t-oclusion) · [`view_init(elev, azim)`](v.md#t-viewinitelevazim)

**Contenidos asociados:** `projection='3d'`; Scatter 3D con codificación por color; `plot_surface` para z = f(x, y); `plot_wireframe` y `contour3D`; `view_init`: rotar interactivo; Cuándo NO usar 3D

**Fuentes de la clase 040:**

- VanderPlas, **cap. 4** § 4.12.
- [matplotlib mplot3d tutorial](https://matplotlib.org/3.10.8/users/explain/toolkits/mplot3d.html)

<a id="t-promociondetipo"></a>

## Promoción de tipo

Cuando operas arrays de dtypes distintos, NumPy promueve al más amplio: `int + float = float`, `int8 + int16 = int16`. La regla evita pérdida silenciosa pero puede generar overflow en otros casos (clase: overflow int8).

Cuando dos arrays con tipos distintos se combinan, NumPy necesita un tipo para el resultado y elige uno capaz de representar ambos según sus reglas. Así sumar enteros con decimales conserva los decimales. Importa porque afecta memoria y precisión. Pero la promoción mira los tipos, no los valores: dos enteros chicos del mismo tipo siguen en ese tipo y pueden desbordarse. Convertí antes con `astype` si hace falta rango.

**Ejemplo:** Sumar un array entero con uno `float64` produce un resultado de punto flotante.

**Cuidado:** Suponer que la promoción evita todo desbordamiento.

**Clases:** [Clase 014 — NumPy: tipos, creación, atributos](../../classes/parte-0-prerrequisitos/014-numpy-tipos-creacion-atributos/README.md)

**Términos asociados:** [`dtype`](d.md#t-dtype) · [`ndarray`](n.md#t-ndarray) · [Ufunc (universal function)](u.md#t-ufuncuniversalfunction)

**Contenidos asociados:** `ndarray`: memoria contigua + dtype fijo; Creación: `array`, `zeros`, `arange`, `linspace`; `dtype`: int8/16/32/64, float32/64, bool; Atributos: shape, dtype, ndim, size, nbytes; `astype` y promoción de tipos; `random` moderno: `default_rng(seed)`

**Fuentes de la clase 014:**

- VanderPlas, **cap. 2**, §§ 2.1–2.2 *Understanding Data Types* + *The Basics of NumPy Arrays*.
- [NumPy user guide — Array creation](https://numpy.org/doc/2.4/user/basics.creation.html)
- [NumPy dtypes](https://numpy.org/doc/2.4/reference/arrays.dtypes.html)
- [`Generator` random API](https://numpy.org/doc/2.4/reference/random/generator.html)

<a id="t-prompt"></a>

## Prompt

La indicación: puntos, caja o máscara previa.

Es la indicación que le das a un modelo para decirle qué querés sin reentrenarlo. En un modelo de lenguaje es texto con instrucciones, contexto o ejemplos; en Segment Anything puede ser un punto, una caja o una máscara previa que señala el objeto. La calidad y claridad del prompt influyen en el resultado. Probá variantes sobre casos representativos y versioná las que usás en producción.

**Ejemplo:** En SAM, un clic sobre un objeto pide la máscara de esa zona; un punto negativo excluye el fondo.

**Cuidado:** Un prompt ambiguo admite varias respuestas válidas y el modelo puede elegir otra que la que esperabas.

**Clases:** [Clase 133 — Segment Anything (SAM / SAM 2): foundation model para segmentación](../../classes/parte-2-deep-learning/133-segment-anything-sam-sam2/README.md) · [Clase 148 — LLMs aplicados: fine-tuning, prompting (+ LoRA / QLoRA, DPO, vLLM)](../../classes/parte-2-deep-learning/148-llms-aplicados-fine-tuning-prompting/README.md) · [Clase 153 — MCP (Model Context Protocol): herramientas y datos para LLMs](../../classes/parte-2-deep-learning/153-mcp-model-context-protocol/README.md)

**Términos asociados:** [Few-shot](f.md#t-fewshot) · [Zero-shot](z.md#t-zeroshot) · [Decoder de máscaras](d.md#t-decoderdemascaras) · [LLM](l.md#t-llm)

**Fuentes de la clase 133:**

- Kirillov et al. (2023), *Segment Anything*, ICCV.
- Ravi et al. (2024), *SAM 2: Segment Anything in Images and Videos*.
- [Segment Anything project](https://segment-anything.com/).
- [Grounded-SAM](https://github.com/IDEA-Research/Grounded-Segment-Anything).

<a id="t-propagaciondenan"></a>

## Propagación de NaN

Cualquier operación que tenga `NaN` como input produce `NaN`. `np.array([1, np.nan, 3]).sum()` → `nan`. Para ignorar usa variantes `nan*`: `nansum`, `nanmean`, `nanmedian`.

Un valor desconocido contamina los cálculos que lo usan, para que no obtengas un número aparentemente válido sobre datos incompletos. Por eso una sola ausencia puede volver `nan` una suma o un promedio entero. Detectalo con `np.isnan`, porque no se puede comparar con `==`. Antes de ignorarlo, preguntate por qué falta: descartarlo cambia sobre cuántos datos se calcula. Así la decisión queda a la vista.

**Ejemplo:** El promedio de `[2, nan, 4]` es `nan`, mientras `np.nanmean` promedia solo 2 y 4.

**Cuidado:** Escribir `x == np.nan`, que siempre da falso.

**Clases:** [Clase 015 — NumPy: ufuncs y vectorización](../../classes/parte-0-prerrequisitos/015-numpy-ufuncs-y-vectorizacion/README.md)

**Términos asociados:** [`inf` / `nan`](i.md#t-infnan) · [Variantes `nan*`](v.md#t-variantesnan) · [Ufunc (universal function)](u.md#t-ufuncuniversalfunction)

**Contenidos asociados:** ¿Qué es una ufunc?; Ufuncs unarias y binarias; Operadores → ufuncs; `out=` para in-place; Trampas: overflow, NaN, inf, división por cero; `np.where(cond, a, b)`

**Fuentes de la clase 015:**

- VanderPlas, **cap. 2** § 2.3 *Computation on NumPy Arrays*.
- [NumPy ufuncs reference](https://numpy.org/doc/2.4/reference/ufuncs.html)

<a id="t-protobuf"></a>

## Protobuf

Formato binario de Google que usa `tf.train.Example`.

Protocol Buffers es un formato binario creado por Google para serializar datos estructurados de forma compacta. Se define el esquema de los mensajes y se genera código para escribirlos y leerlos desde distintos lenguajes. TensorFlow lo usa en tf.train.Example, donde cada ejemplo es un conjunto de características con nombre que pueden ser bytes, enteros o flotantes. Lo vas a encontrar al crear TFRecords.

**Cuidado:** No es legible a simple vista y para interpretarlo bien necesitás el esquema correspondiente.

**Clases:** [Clase 125 — TFRecord](../../classes/parte-2-deep-learning/125-tfrecord/README.md)

**Términos asociados:** [Serializar](s.md#t-serializar) · [Registro](r.md#t-registro) · [Schema](s.md#t-schema)

**Fuentes de la clase 125:**

- Géron, **cap. 13** — *The TFRecord Format*.
- [TF — TFRecord and tf.train.Example](https://www.tensorflow.org/tutorials/load_data/tfrecord).
- [WebDataset](https://github.com/webdataset/webdataset) — alternativa PyTorch.
- [Hugging Face datasets](https://huggingface.co/docs/datasets/) — alternativa moderna multi-framework.

<a id="t-protocolstructuraltyping"></a>

## `Protocol` (structural typing)

Define interfaz por **estructura** (duck typing tipado): `class TienePromedio(Protocol): def promedio(self) -> float: ...`. Cualquier clase con `.promedio()` la satisface, sin heredarla.

Permite exigir capacidades sin obligar a heredar de una clase. Declarás qué métodos o atributos necesitás y el verificador acepta cualquier objeto que los tenga con firmas compatibles. Mantiene la flexibilidad habitual de Python y agrega comprobación antes de ejecutar. Usalo cuando una función admite implementaciones distintas, incluso de librerías que no podés modificar. Por defecto no sirve para `isinstance`.

**Ejemplo:** Una función que pide un objeto con `.predict()` acepta cualquier modelo que ofrezca ese método compatible.

**Cuidado:** Creer que `@runtime_checkable` verifica firmas; solo comprueba que los miembros existan.

**Clases:** [Clase 013 — Type hints y mypy](../../classes/parte-0-prerrequisitos/013-type-hints-y-mypy/README.md)

**Términos asociados:** [Polimorfismo](p.md#t-polimorfismo) · [mypy](m.md#t-mypy) · [Type hint (annotation)](t.md#t-typehintannotation) · [Herencia](h.md#t-herencia)

**Contenidos asociados:** Sintaxis básica: `x: int`, `-> bool`; Tipos compuestos modernos (3.9+): `list[int]`; `Optional[X]` y `X; `Literal`, `TypedDict`, `Protocol`; `mypy`: instalar y correr; `reveal_type(x)` y `# type: ignore`; Cuándo SÍ y cuándo NO

**Fuentes de la clase 013:**

- Ramalho, *Fluent Python* 2e — cap. 8.
- [`typing` docs](https://docs.python.org/3.12/library/typing.html)
- [mypy docs](https://mypy.readthedocs.io/)
- [PEP 484 — Type Hints](https://peps.python.org/pep-0484/)
- [PEP 604 — `X | Y` syntax](https://peps.python.org/pep-0604/)

<a id="t-proveedorresponsabledeldespliegue"></a>

## Proveedor / responsable del despliegue

Roles del AI Act: quien ofrece el sistema y quien lo usa bajo su autoridad.

El AI Act distribuye obligaciones según el papel de cada actor. El proveedor desarrolla un sistema o lo ofrece bajo su nombre; el responsable del despliegue lo usa bajo su propia autoridad en una actividad. Una organización puede ocupar ambos papeles, y modificar un sistema o cambiar su finalidad puede alterar sus obligaciones. Determiná tu rol junto con la categoría de riesgo, confirmando en el texto vigente.

**Ejemplo:** Una empresa ofrece un filtro de currículos y otra lo usa para seleccionar.

**Cuidado:** Estos roles son distintos de responsable y encargado del GDPR, que también pueden aplicar.

**Clases:** [Clase 227 — GDPR y AI Act (EU)](../../classes/parte-7-etica-fairness-privacidad/227-gdpr-y-ai-act-eu/README.md)

**Términos asociados:** [Responsable](r.md#t-responsable) · [Encargado](e.md#t-encargado) · [DPIA](d.md#t-dpia)

**Contenidos asociados:** Bases legales (Art. 6) y categorías especiales (Art. 9) GDPR; Derechos del titular (acceso, supresión, portabilidad, Art. 22); DPIA (Art. 35) — Data Protection Impact Assessment; AI Act: pirámide de riesgo; Sistemas de alto riesgo (Anexo III); GPAI y modelos fundacionales

**Fuentes de la clase 227:**

- [Reglamento UE 2016/679 (GDPR) — texto consolidado en EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679/oj).
- [Reglamento UE 2024/1689 (AI Act) — texto consolidado en EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj).
- [European Data Protection Board — guidelines y decisiones](https://www.edpb.europa.eu/).
- [Council of Europe Framework Convention on AI (2024)](https://www.coe.int/en/web/artificial-intelligence/the-framework-convention-on-artificial-intelligence) — primer tratado internacional vinculante sobre IA.
- Wachter, S., Mittelstadt, B., Floridi, L. *Why a Right to Explanation of Automated Decision-Making Does Not Exist in the General Data Protection Regulation* (IDPL, 2017). <https://academic.oup.com/idpl/article/7/2/76/3860948>.
- Mitchell, M. et al. *Model Cards for Model Reporting* (FAT* 2019) — base de la model card que implementamos.

<a id="t-proxy"></a>

## Proxy

Variable que representa a otra: el código postal puede delatar el origen.

Es una variable que contiene información de otra que no se observa o no se quiere usar. En equidad, el código postal o el historial pueden permitir inferir el origen, así que el modelo discrimina aunque no reciba el atributo. En medición, usar el gasto como sustituto de la necesidad también introduce sesgo. Para detectarlo, probá predecir el atributo con las demás variables y compará resultados por grupo.

**Ejemplo:** El código postal como indicio del origen.

**Cuidado:** Cambiar solo la columna sensible en un test no detecta este uso indirecto.

**Clases:** [Clase 223 — Tipos de sesgo algorítmico y orígenes](../../classes/parte-7-etica-fairness-privacidad/223-tipos-de-sesgo-algoritmico-y-origenes/README.md)

**Términos asociados:** [Atributo sensible](a.md#t-atributosensible) · [Sesgo algorítmico](s.md#t-sesgoalgoritmico) · [Invarianza (INV)](i.md#t-invarianzainv) · [Target leakage](t.md#t-targetleakage)

**Contenidos asociados:** Sesgo histórico; Sesgo de representación; Sesgo de medición; Sesgo de agregación; Sesgo de evaluación; Sesgo de despliegue

**Fuentes de la clase 223:**

- Suresh, H., Guttag, J. [*A Framework for Understanding Sources of Harm throughout the ML Life Cycle*](https://arxiv.org/abs/1901.10002) (EAAMO 2021) — el framework canónico de los 6 tipos.
- Buolamwini, J., Gebru, T. [*Gender Shades: Intersectional Accuracy Disparities in Commercial Gender Classification*](http://proceedings.mlr.press/v81/buolamwini18a.html) (FAT* 2018) — el paper que disparó la auditoría algorítmica.
- Barocas, S., Hardt, M., Narayanan, A. [*Fairness and Machine Learning: Limitations and Opportunities*](https://fairmlbook.org/) (MIT Press, 2023) — caps. 1-2 (libre online).
- Mehrabi, N. et al. [*A Survey on Bias and Fairness in Machine Learning*](https://arxiv.org/abs/1908.09635) (ACM Computing Surveys, 2021).
- Angwin, J. et al. [*Machine Bias*](https://www.propublica.org/article/machine-bias-risk-assessments-in-criminal-sentencing) (ProPublica, 2016) — la investigación sobre COMPAS.
- Dastin, J. [*Amazon scraps secret AI recruiting tool that showed bias against women*](https://www.reuters.com/article/idUSKCN1MK0AG/) (Reuters, 2018).

<a id="t-proyeccion"></a>

## Proyección

Forma de dibujar algo con volumen en una pantalla plana.

Es la transformación que lleva puntos de tres dimensiones a la superficie plana de la pantalla. Como se pierde una dimensión, distancias y ángulos aparentes dependen del punto de vista, y puntos distintos pueden caer en el mismo lugar. Por eso conviene complementar un gráfico 3D con otras vistas. En reducción de dimensionalidad, proyectar tiene una idea afín. El tipo de perspectiva elegido también influye.

**Ejemplo:** Dos puntos que parecen juntos pueden estar muy separados en profundidad.

**Cuidado:** No leas valores exactos a ojo en una vista proyectada.

**Clases:** [Clase 040 — Matplotlib: 3D plotting](../../classes/parte-0-prerrequisitos/040-matplotlib-3d-plotting/README.md)

**Términos asociados:** [`projection='3d'`](p.md#t-projection3d) · [Oclusión](o.md#t-oclusion) · [`view_init(elev, azim)`](v.md#t-viewinitelevazim) · [Proyectar](p.md#t-proyectar)

**Contenidos asociados:** `projection='3d'`; Scatter 3D con codificación por color; `plot_surface` para z = f(x, y); `plot_wireframe` y `contour3D`; `view_init`: rotar interactivo; Cuándo NO usar 3D

**Fuentes de la clase 040:**

- VanderPlas, **cap. 4** § 4.12.
- [matplotlib mplot3d tutorial](https://matplotlib.org/3.10.8/users/explain/toolkits/mplot3d.html)

<a id="t-proyectar"></a>

## Proyectar

Quedarse con la sombra de cada punto sobre esas direcciones.

Proyectar es representar cada punto por su sombra sobre unas direcciones elegidas, quedándote con menos coordenadas. En PCA se centran los datos y se multiplican por los componentes principales; el resultado son las nuevas columnas. Sirve para comprimir, acelerar modelos o dibujar datos en dos dimensiones. Ajustá la proyección solo con el entrenamiento y aplicá la misma transformación a validación y producción.

**Ejemplo:** Aplanar una nube de puntos con forma de disco sobre el plano del disco conserva casi toda su disposición.

**Cuidado:** Puntos distintos pueden quedar superpuestos al proyectar: lo que estaba en las direcciones descartadas se pierde.

**Clases:** [Clase 092 — PCA: proyección, varianza explicada, incremental, randomized, kernel](../../classes/parte-1-machine-learning-clasico/092-pca-proyeccion-varianza-explicada-incremental-randomized-kernel/README.md)

**Términos asociados:** [Componente principal](c.md#t-componenteprincipal) · [Reconstrucción](r.md#t-reconstruccion) · [Varianza explicada](v.md#t-varianzaexplicada) · [Embedding](e.md#t-embedding)

**Fuentes de la clase 092:**

- Géron, A. *Hands-On Machine Learning*, 3ª ed., **cap. 8 — Dimensionality Reduction**, secciones "PCA", "Randomized PCA", "Incremental PCA", "Kernel PCA".
- scikit-learn user guide: <https://scikit-learn.org/1.8/modules/decomposition.html#pca>
- Halko, Martinsson & Tropp (2011), *Finding structure with randomness* — paper original de Randomized SVD.
- Schölkopf, Smola & Müller (1998), *Nonlinear component analysis as a kernel eigenvalue problem*.

<a id="t-pruner"></a>

## Pruner

La regla que abandona un intento antes de terminarlo.

Ahorra tiempo cortando intentos que van claramente peor antes de que terminen. Para eso el entrenamiento debe reportar resultados intermedios, por época o etapa, y consultar si conviene detenerse. Optuna ofrece, entre otros, `MedianPruner` y `HyperbandPruner`. Es útil cuando cada trial es largo y su progreso temprano orienta sobre el resultado final. Configurá un período de calentamiento para no descartar modelos que arrancan lento.

**Ejemplo:** `trial.report(valor, paso)` y luego `if trial.should_prune(): raise optuna.TrialPruned()`

**Cuidado:** Sin reportes intermedios el pruner no puede actuar; uno agresivo elimina buenos candidatos.

**Clases:** [Clase 058 — Optuna y HPO bayesiano dedicado](../../classes/parte-1-machine-learning-clasico/058-optuna-bayesian-hpo-dedicado/README.md)

**Términos asociados:** [Trial](t.md#t-trial) · [Study](s.md#t-study) · [Sampler](s.md#t-sampler)

**Fuentes de la clase 058:**

- Akiba et al. (2019), *Optuna*, KDD.
- [Optuna docs](https://optuna.org/) — tutorials y examples.
- Bergstra, Bardenet, Bengio & Kégl (2011), *Algorithms for Hyper-Parameter Optimization*, NeurIPS — paper original TPE.

<a id="t-pseudoinversademoorepenrosex"></a>

## Pseudoinversa de Moore-Penrose ($X^+$)

Generalización de la inversa que **siempre existe**, incluso si $X^T X$ es singular (features colineales) o no cuadrada. Se computa vía SVD: $X = U \Sigma V^T \Rightarrow X^+ = V \Sigma^+ U^T$. Sklearn, con datos densos, usa `scipy.linalg.lstsq` (basado en SVD) — más estable numéricamente que invertir $X^T X$.

Permite resolver mínimos cuadrados aun cuando no existe una inversa común, porque la matriz no es cuadrada o tiene columnas redundantes. Se calcula a partir de la descomposición en valores singulares, invirtiendo los que no son cero y descartando los despreciables. Entre las soluciones posibles entrega la de menor norma. Usala en lugar de invertir a mano. Resuelve el cálculo, pero no vuelve interpretables los coeficientes de variables colineales.

**Clases:** [Clase 069 — Regresión lineal: ecuación normal vs gradient descent](../../classes/parte-1-machine-learning-clasico/069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md)

**Términos asociados:** [SVD (Singular Value Decomposition)](s.md#t-svdsingularvaluedecomposition) · [Ecuación normal](e.md#t-ecuacionnormal) · [Colinealidad](c.md#t-colinealidad) · [`LinearRegression` (sklearn)](l.md#t-linearregressionsklearn)

**Contenidos asociados:** Hipótesis lineal y notación vectorial; MSE como función de costo; Ecuación normal (forma cerrada); Pseudoinversa SVD; Gradient descent (intuición); Complejidad computacional

**Fuentes de la clase 069:**

- Géron, **cap. 4** § *Linear Regression*, *The Normal Equation*, *Computational Complexity*.
- [sklearn LinearRegression](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LinearRegression.html)
- [NumPy `linalg.pinv`](https://numpy.org/doc/2.4/reference/generated/numpy.linalg.pinv.html)
- [Wikipedia — Moore-Penrose pseudoinverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse)

<a id="t-psi"></a>

## PSI

Número que resume cuánto difieren dos repartos en intervalos (bins).

El índice de estabilidad poblacional resume cuánto cambió la distribución de una variable. Se divide en intervalos definidos con la referencia, se calcula la proporción de cada uno en ambos conjuntos y se suma la diferencia de proporciones por el logaritmo de su cociente. Vale cero si son iguales. Usalo para monitorear entradas o puntajes; los cortes habituales de 0,1 y 0,2 son convenciones, no un test estadístico.

**Cuidado:** Con pocos datos es ruidoso, y no detecta un cambio en la relación entre entradas y objetivo.

**Clases:** [Clase 202 — Monitoreo: data drift, model drift, alertas](../../classes/parte-4-mlops/202-monitoreo-data-drift-model-drift-alertas/README.md)

**Términos asociados:** [Data drift](d.md#t-datadrift) · [Actual](a.md#t-actual) · [Referencia](r.md#t-referencia) · [Bin](b.md#t-bin) · [Concept drift](c.md#t-conceptdrift)

**Contenidos asociados:** 3 tipos de drift y por qué importan distinto; PSI: umbral 0.1 / 0.2; K-S, chi-cuadrado, Wasserstein; Performance estimation sin labels (CBPE); Reference window vs current window; Alertas: umbral + cooldown + canal

**Fuentes de la clase 202:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 8** — *Monitoring*.
- [Evidently AI](https://docs.evidentlyai.com/) — reportes y tests.
- [NannyML](https://nannyml.readthedocs.io/) — CBPE y DLE.
- Gama et al., *A Survey on Concept Drift Adaptation* (ACM Computing Surveys, 2014) — taxonomía clásica.
- [*Monitoring ML Models: Theory* (Tagliabue)](https://www.tecton.ai/blog/monitoring-machine-learning/) — visión práctica.

<a id="t-puntajedeanomalia"></a>

## Puntaje de anomalía

Número que ordena las filas de más a menos sospechosas.

Es un número que ordena las observaciones según cuán sospechosas le resultan al detector. Permite priorizar: revisás primero las más extremas y ajustás el umbral según cuánto cuesta una falsa alarma o dejar pasar un problema. Cada algoritmo usa su propia escala y dirección, así que confirmá si un valor alto significa normal o anómalo. Validá el ranking con casos revisados cuando existan.

**Cuidado:** No lo interpretes como probabilidad de fraude o falla.

**Clases:** [Clase 099 — Detección de anomalías: Isolation Forest, LOF, One-Class SVM](../../classes/parte-1-machine-learning-clasico/099-deteccion-de-anomalias-isolation-forest-lof-one-class-svm/README.md)

**Términos asociados:** [`score_samples(X)`](s.md#t-scoresamplesx) · [Precision@k](p.md#t-precisionk) · [Umbral](u.md#t-umbral) · [Anomaly / outlier detection](a.md#t-anomalyoutlierdetection)

**Contenidos asociados:** Outlier vs novelty detection; Isolation Forest; Local Outlier Factor (LOF); One-Class SVM; Elliptic Envelope; `score_samples` y umbrales; Evaluación sin labels

**Fuentes de la clase 099:**

- Géron, **cap. 9** § *Anomaly Detection*.
- [sklearn — Novelty and Outlier Detection](https://scikit-learn.org/1.8/modules/outlier_detection.html)
- [sklearn — IsolationForest](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.IsolationForest.html)
- [sklearn — LocalOutlierFactor](https://scikit-learn.org/1.8/modules/generated/sklearn.neighbors.LocalOutlierFactor.html)
- Liu, Ting & Zhou (2008), *Isolation Forest*, ICDM.

<a id="t-punterodvc"></a>

## Puntero (`.dvc`)

Archivo chico que guarda la huella, el tamaño y el nombre del dato.

Permite versionar datos grandes junto con el código sin meterlos en git. DVC calcula la huella del archivo, guarda una copia en su cache y escribe un archivo de texto pequeño con huella, tamaño y ruta. Ese puntero es lo que se confirma en git; al volver a un commit anterior, el puntero indica qué versión del dato recuperar. Usalo con datasets o modelos que cambian por versiones y deben quedar atados a un commit.

**Cuidado:** Hacer git push sin dvc push deja a tus colegas con punteros a datos que no pueden bajar.

**Clases:** [Clase 194 — Versionado de datos con DVC](../../classes/parte-4-mlops/194-versionado-de-datos-con-dvc/README.md)

**Términos asociados:** [Hash](h.md#t-hash) · [Remote](r.md#t-remote) · [Stage](s.md#t-stage) · [Commit](c.md#t-commit)

**Contenidos asociados:** El problema: git LFS no escala a TB; Modelo mental DVC: pointer en git + blob en remote; `dvc add` vs `dvc.yaml` stages; Remotes (S3, GCS, Azure, SSH, local); `dvc.lock` — el "lockfile" de tu pipeline; `dvc exp` — branching-less experiments

**Fuentes de la clase 194:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 6** — *Model Development and Offline Evaluation*, sección sobre data versioning.
- [DVC 3.x documentation](https://dvc.org/doc) — empezar por *Get Started*.
- [DVC `dvc.yaml` reference](https://dvc.org/doc/user-guide/project-structure/dvcyaml-files) — todos los campos de stage.
- [Iterative Studio](https://studio.iterative.ai) — UI hosted opcional para visualizar pipelines DVC (no requerida, gratis para repos públicos).
- Comparativa práctica DVC vs LFS vs LakeFS: [*Data versioning landscape 2024*](https://lakefs.io/blog/data-version-control/).

<a id="t-pyarrow"></a>

## PyArrow

La librería de Python para trabajar con Arrow y Parquet.

Es el paquete que da acceso a Arrow desde Python. Permite crear tablas, leer y escribir Parquet, trabajar con conjuntos particionados y convertir hacia y desde pandas. Pandas puede usarlo como motor para Parquet y para ciertos tipos de datos. Lo vas a usar directamente cuando necesites controlar esquema, compresión o lectura selectiva. También sirve de puente entre archivos columnares y otras herramientas.

**Ejemplo:** Leer solo dos columnas de un archivo Parquet grande.

**Cuidado:** Convertir una tabla Arrow completa a pandas materializa todo en memoria.

**Clases:** [Clase 034 — Parquet, Arrow, PyArrow, DuckDB](../../classes/parte-0-prerrequisitos/034-parquet-arrow-pyarrow-duckdb/README.md)

**Términos asociados:** [Arrow](a.md#t-arrow) · [Parquet](p.md#t-parquet) · [Formato columnar](f.md#t-formatocolumnar) · [Schema](s.md#t-schema)

**Fuentes de la clase 034:**

- [Apache Arrow project](https://arrow.apache.org/)
- [Apache Parquet docs](https://parquet.apache.org/)
- [DuckDB docs](https://duckdb.org/docs/)
- McKinney (2017 blog), *Apache Arrow and the "10 Things I Hate About pandas"*.

<a id="t-pyprojecttoml"></a>

## `pyproject.toml`

Estándar moderno (PEP 621) para metadata + dependencias + config de tools (ruff, mypy, pytest). Reemplaza `setup.py` + `setup.cfg` + `requirements.txt` suelto + configs sueltas.

Concentra en un archivo lo que antes estaba disperso: cómo se llama el proyecto, qué versión de Python requiere, de qué depende, cómo se construye y cómo se configuran herramientas. Usa el formato TOML, organizado en secciones entre corchetes. Las herramientas leen la sección que les corresponde. Conviene en cualquier proyecto que quieras instalar o compartir. Declarar dependencias ahí no fija por sí solo versiones exactas; para eso se usa un lockfile.

**Ejemplo:** En `[project]` listás las dependencias y en `[tool.ruff]` la configuración del linter.

**Cuidado:** Suponer que todas las herramientas leen este archivo; algunas todavía usan el suyo propio.

**Clases:** [Clase 004 — Estructura reproducible de proyecto (cookiecutter-data-science)](../../classes/parte-0-prerrequisitos/004-estructura-reproducible-de-proyecto-cookiecutter-data-science/README.md)

**Términos asociados:** [`requirements.txt` vs `pyproject.toml` vs `environment.yml`](r.md#t-requirementstxtvspyprojecttomlvsenvironmentyml) · [ruff](r.md#t-ruff) · [Editable install (`pip install -e .`)](e.md#t-editableinstallpipinstalle)

**Contenidos asociados:** Estructura CCDS v2; `data/raw` es sagrado; `notebooks/` vs `src/`; `pyproject.toml` como fuente de verdad de deps; `Makefile` como interfaz; Olores típicos

**Fuentes de la clase 004:**

- [cookiecutter-data-science v2 docs](https://cookiecutter-data-science.drivendata.org/)
- Sculley et al., [*Hidden Technical Debt in ML Systems*](https://papers.nips.cc/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html) (NeurIPS 2015).
- [Palmer Penguins dataset](https://github.com/allisonhorst/palmerpenguins)
- [pytest docs](https://docs.pytest.org/)

<a id="t-pythondelsistema"></a>

## Python "del sistema"

Intérprete instalado por el OS (macOS y Linux lo traen por default; Windows no). Lo usan herramientas internas del sistema — **modificarlo puede romper el OS**. Regla: nunca instales paquetes ahí.

Algunos sistemas operativos traen un Python propio porque ciertas herramientas internas dependen de él. Si instalás o actualizás librerías ahí, podés cambiar una versión que el sistema esperaba y provocar fallas difíciles de rastrear. Funciona como cualquier intérprete, pero no es tuyo: lo administra el sistema operativo. Para estudiar o trabajar, instalá una versión aparte y creá un entorno virtual por proyecto. Así experimentás con libertad y, si algo se rompe, borrás la carpeta del entorno sin consecuencias.

**Ejemplo:** Antes de instalar `pandas`, creás un venv en tu proyecto en lugar de usar el intérprete que vino con el sistema.

**Cuidado:** Usar `sudo pip install` para esquivar un error de permisos; la salida correcta es activar un venv.

**Clases:** [Clase 001 — Instalación de Python 3.12+ y entornos virtuales (venv, uv, conda)](../../classes/parte-0-prerrequisitos/001-instalacion-de-python-3-12-y-entornos-virtuales-venv-uv-conda/README.md)

**Términos asociados:** [Intérprete](i.md#t-interprete) · [Entorno virtual (venv)](e.md#t-entornovirtualvenv) · [`pip`](p.md#t-pip)

**Contenidos asociados:** Qué es Python "del sistema" y por qué no tocarlo; Instaladores oficiales vs. `pyenv` / `mise`; `venv` (stdlib); `uv` (Astral); `conda` / `mamba`; `requirements.txt` vs `pyproject.toml` vs `environment.yml`; El bug más común: "pip install funciona pero `import` falla"

**Fuentes de la clase 001:**

- VanderPlas, *Python Data Science Handbook*, **Preface § "Installation Considerations"**.
- [PEP 405](https://peps.python.org/pep-0405/) — `venv` (especificación oficial).
- [Astral uv — Getting started](https://docs.astral.sh/uv/getting-started/).
- [Conda vs pip vs venv](https://www.anaconda.com/blog/understanding-conda-and-pip) — comparación oficial.
