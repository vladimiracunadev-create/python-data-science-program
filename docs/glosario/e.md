# Glosario — E

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-eager"></a>

## Eager

Cada instrucción se ejecuta en el momento.

Es el modo en que cada operación se ejecuta apenas la escribís y devuelve un resultado materializado. Es intuitivo para explorar y depurar, porque podés inspeccionar cada paso. Como contrapartida, el motor no ve el conjunto de operaciones y optimiza menos. Pandas trabaja así; Polars lo ofrece junto al modo diferido. En frameworks de deep learning existe la misma distinción frente a la ejecución por grafos.

**Cuidado:** Eager no significa lento por sí mismo; para datos chicos puede ser la opción más cómoda.

**Clases:** [Clase 033 — Polars: DataFrames modernos](../../classes/parte-0-prerrequisitos/033-polars-dataframes-modernos/README.md) · [Clase 120 — Funciones y grafos (autograph)](../../classes/parte-2-deep-learning/120-funciones-y-grafos-autograph/README.md) · [Clase 211 — Polars como alternativa moderna](../../classes/parte-5-ingenieria-de-datos/211-polars-como-alternativa-moderna/README.md)

**Términos asociados:** [Lazy](l.md#t-lazy) · [`collect()`](c.md#t-collect) · [AutoGraph](a.md#t-autograph) · [Evaluación perezosa](e.md#t-evaluacionperezosa)

**Fuentes de la clase 033:**

- [Polars User Guide](https://docs.pola.rs/)
- [Polars Cookbook](https://docs.pola.rs/user-guide/expressions/)
- McKinney (2017 blog), *Apache Arrow and the "10 Things I Hate About pandas"*.
- Comparativa: <https://h2oai.github.io/db-benchmark/> — Polars consistentemente top.

<a id="t-earlystopping"></a>

## Early stopping

Quedarse con la cantidad de árboles donde el error de validación fue mínimo.

El early stopping evita seguir entrenando cuando ya no mejora lo que importa. En boosting se observa el error de validación a medida que se agregan árboles y se conserva la cantidad en la que fue mínimo; con una paciencia se detiene tras varias rondas sin progreso. Ahorra cómputo y limita el sobreajuste. Usalo en cualquier entrenamiento iterativo que permita evaluar sobre datos separados.

**Cuidado:** El conjunto usado para frenar ya influyó en el modelo: no lo reutilices como test final.

**Clases:** [Clase 088 — Boosting: AdaBoost y Gradient Boosting](../../classes/parte-1-machine-learning-clasico/088-boosting-adaboost-gradient-boosting/README.md)

**Términos asociados:** [Patience](p.md#t-patience) · [`learning_rate`](l.md#t-learningrate) · [`n_estimators`](n.md#t-nestimators) · [Mejor época](m.md#t-mejorepoca)

**Fuentes de la clase 088:**

- Géron, **Hands-On Machine Learning**, 3ra ed., cap. 7 — "Ensemble Learning and Random Forests", sección **Boosting**.
- scikit-learn user guide: [Ensemble methods → Boosting](https://scikit-learn.org/1.8/modules/ensemble.html#adaboost).
- Friedman, J. (2001). *Greedy Function Approximation: A Gradient Boosting Machine*. Annals of Statistics.
- Freund & Schapire (1997). *A Decision-Theoretic Generalization of On-Line Learning and an Application to Boosting*.

<a id="t-ece"></a>

## ECE

Brecha promedio, por bin, entre lo prometido y lo observado.

Resume en un número cuánto se desvían las probabilidades de la realidad. Se agrupan las predicciones en intervalos, se calcula en cada uno la distancia absoluta entre probabilidad media y frecuencia observada, y se promedia ponderando por la cantidad de casos. Usalo para comparar calibración junto al diagrama. Cambia según el número y tipo de intervalos, así que fijalos igual al comparar, y no mide discriminación.

**Clases:** [Clase 076 — Calibración de probabilidades: Platt, isotonic, temperature scaling](../../classes/parte-1-machine-learning-clasico/076-calibracion-de-probabilidades-platt-isotonic/README.md)

**Términos asociados:** [Calibrado](c.md#t-calibrado) · [Reliability diagram](r.md#t-reliabilitydiagram) · [Brier](b.md#t-brier) · [Discriminación](d.md#t-discriminacion)

**Fuentes de la clase 076:**

- Platt (1999), *Probabilistic Outputs for Support Vector Machines*.
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML.
- Guo et al. (2017), *On Calibration of Modern Neural Networks*, ICML.
- [sklearn calibration docs](https://scikit-learn.org/1.8/modules/calibration.html).

<a id="t-ecuacionnormal"></a>

## Ecuación normal

Solución cerrada que sale de igualar el gradiente del MSE a cero: $\hat{\theta} = (X^T X)^{-1} X^T y$. Da el óptimo exacto sin iteraciones. Requiere invertir una matriz $(n+1) \times (n+1)$.

Encuentra los parámetros que minimizan el error cuadrático con una fórmula, sin elegir tasa de aprendizaje ni iterar. Combina la matriz de datos y el vector objetivo y requiere resolver un sistema del tamaño de la cantidad de parámetros. Es práctica con pocas columnas y datos en memoria. Falla o es inestable si hay colinealidad, y se encarece mucho con muchas variables; las librerías suelen preferir métodos basados en SVD.

**Clases:** [Clase 069 — Regresión lineal: ecuación normal vs gradient descent](../../classes/parte-1-machine-learning-clasico/069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md)

**Términos asociados:** [Pseudoinversa de Moore-Penrose ($X^+$)](p.md#t-pseudoinversademoorepenrosex) · [Matriz de diseño (`X`)](m.md#t-matrizdedisenox) · [Colinealidad](c.md#t-colinealidad) · [Complejidad $O(n^3)$](c.md#t-complejidadon3)

**Contenidos asociados:** Hipótesis lineal y notación vectorial; MSE como función de costo; Ecuación normal (forma cerrada); Pseudoinversa SVD; Gradient descent (intuición); Complejidad computacional

**Fuentes de la clase 069:**

- Géron, **cap. 4** § *Linear Regression*, *The Normal Equation*, *Computational Complexity*.
- [sklearn LinearRegression](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LinearRegression.html)
- [NumPy `linalg.pinv`](https://numpy.org/doc/2.4/reference/generated/numpy.linalg.pinv.html)
- [Wikipedia — Moore-Penrose pseudoinverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse)

<a id="t-eda"></a>

## EDA

Exploración de los datos para conocerlos antes de modelar.

El análisis exploratorio sirve para conocer los datos antes de confiar en ellos. Revisás tamaños, tipos, faltantes, duplicados, distribuciones, relaciones y casos raros, con resúmenes y gráficos. De ahí salen decisiones de limpieza, variables a crear y riesgos como fugas o sesgos. Hacelo sobre el conjunto de entrenamiento cuando vayas a modelar, y anotá las conclusiones. No es una etapa única: se vuelve a ella cuando algo no cierra.

**Ejemplo:** `df.info()`, `df.describe()` e histogramas por columna.

**Cuidado:** Una relación observada al explorar no demuestra causalidad.

**Clases:** [Clase 054 — Proyecto end-to-end: visión, datos, exploración, preparación](../../classes/parte-1-machine-learning-clasico/054-proyecto-end-to-end-vision-datos-exploracion-preparacion/README.md)

**Términos asociados:** [`pairplot`](p.md#t-pairplot) · [KDE](k.md#t-kde) · [Data snooping bias](d.md#t-datasnoopingbias) · [Feature engineering](f.md#t-featureengineering)

**Contenidos asociados:** Framing del problema; EDA: describe, hist, corr, geo plot; Stratified split por income bucket; Limpieza: NaN, outliers, tipos; Encoding categórico (`OneHotEncoder`, `OrdinalEncoder`); Scaling (`StandardScaler`, `MinMaxScaler`); Pipelines + `ColumnTransformer`

**Fuentes de la clase 054:**

- Géron, **cap. 2** — *End-to-End Machine Learning Project* (California Housing).
- [sklearn — `Pipeline` y `ColumnTransformer`](https://scikit-learn.org/1.8/modules/compose.html)
- [sklearn — `impute` (`SimpleImputer`, `KNNImputer`, `IterativeImputer`)](https://scikit-learn.org/1.8/modules/impute.html)
- [sklearn — `TargetEncoder`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.TargetEncoder.html)
- [`category_encoders` docs](https://contrib.scikit-learn.org/category_encoders/)
- Rubin, D. B. (1976). *Inference and missing data*. Biometrika.

<a id="t-edge"></a>

## Edge

El dispositivo donde nace el dato: teléfono, cámara, placa o microcontrolador.

Se refiere al dispositivo donde nace el dato: teléfono, cámara, placa o microcontrolador. Ejecutar el modelo ahí evita enviar datos a un servidor, permite funcionar sin conexión y elimina la demora de red. A cambio hay límites de memoria, energía y cómputo, así que conviene un modelo chico y cuantizado. Usalo cuando importan la privacidad, la conectividad o la respuesta inmediata.

**Cuidado:** Medí en el dispositivo real, y pensá cómo vas a actualizar modelos ya distribuidos.

**Clases:** [Clase 169 — TF Lite (mobile/embedded)](../../classes/parte-2-deep-learning/169-tf-lite-mobile-embedded/README.md)

**Términos asociados:** [Cuantización](c.md#t-cuantizacion) · [Client-side](c.md#t-clientside) · [Escala (`s`)](e.md#t-escalas) · [ONNX](o.md#t-onnx)

**Fuentes de la clase 169:**

- Géron, **cap. 19** — *Deploying a Model to a Mobile or Embedded Device*.
- [TensorFlow Lite (LiteRT) docs](https://ai.google.dev/edge/litert).
- [ONNX Runtime Mobile](https://onnxruntime.ai/docs/tutorials/mobile/).
- [CoreML Tools](https://coremltools.readme.io/).

<a id="t-editableinstallpipinstalle"></a>

## Editable install (`pip install -e .`)

Instala el paquete pero apuntando al código fuente — los cambios se reflejan sin reinstalar. Habilita `from mi_proyecto.features import x` desde notebooks dentro del repo.

Sin instalar tu proyecto, importar código propio desde un notebook en otra carpeta suele fallar o terminar en trucos con `sys.path`. La instalación editable registra el paquete en el entorno, pero apuntando a tus archivos fuente, así que los cambios de código se usan en la siguiente importación. Hacela una vez por entorno en proyectos con un `pyproject.toml`. En un notebook ya abierto puede hacer falta reiniciar el kernel o activar la recarga automática.

**Ejemplo:** Tras `pip install -e .`, un notebook en `notebooks/` importa una función de limpieza definida en `src/`.

**Cuidado:** Instalar en un entorno y abrir el notebook con el kernel de otro.

**Clases:** [Clase 004 — Estructura reproducible de proyecto (cookiecutter-data-science)](../../classes/parte-0-prerrequisitos/004-estructura-reproducible-de-proyecto-cookiecutter-data-science/README.md)

**Términos asociados:** [`pyproject.toml`](p.md#t-pyprojecttoml) · [`pip`](p.md#t-pip) · [Módulo](m.md#t-modulo) · [Kernel](k.md#t-kernel)

**Contenidos asociados:** Estructura CCDS v2; `data/raw` es sagrado; `notebooks/` vs `src/`; `pyproject.toml` como fuente de verdad de deps; `Makefile` como interfaz; Olores típicos

**Fuentes de la clase 004:**

- [cookiecutter-data-science v2 docs](https://cookiecutter-data-science.drivendata.org/)
- Sculley et al., [*Hidden Technical Debt in ML Systems*](https://papers.nips.cc/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html) (NeurIPS 2015).
- [Palmer Penguins dataset](https://github.com/allisonhorst/palmerpenguins)
- [pytest docs](https://docs.pytest.org/)

<a id="t-editor"></a>

## Editor

Programa donde escribís el código.

Es donde pasás gran parte del tiempo escribiendo. Un editor de código agrega al texto plano resaltado de sintaxis, autocompletado, navegación entre archivos, terminal integrada y depuración, muchas veces mediante extensiones. No ejecuta Python por sí mismo: usa el intérprete que le indiques. Elegí uno cómodo y aprendé sus atajos básicos. Los procesadores de texto no sirven, porque pueden introducir formato y comillas que Python no entiende.

**Ejemplo:** En VS Code abrís la carpeta del proyecto, editás un script y lo ejecutás en la terminal integrada.

**Cuidado:** Creer que instalar el editor también instala Python.

**Clases:** [Clase 005 — VS Code / Cursor para Python y Jupyter](../../classes/parte-0-prerrequisitos/005-vs-code-cursor-para-python-y-jupyter/README.md)

**Términos asociados:** [Intérprete Python](i.md#t-interpretepython) · [Workspace](w.md#t-workspace) · [Linter](l.md#t-linter) · [Formateador](f.md#t-formateador)

**Contenidos asociados:** Selección de intérprete por workspace; Debugger gráfico vs `print`; Notebooks nativos en VS Code; ruff = linter + formatter en uno; Tests integrados (`pytest`); Extensiones esenciales; Cursor: cuándo sí

**Fuentes de la clase 005:**

- [VS Code Python docs](https://code.visualstudio.com/docs/python/python-tutorial)
- [VS Code Jupyter docs](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)
- [ruff docs](https://docs.astral.sh/ruff/)
- [Cursor docs](https://docs.cursor.com/)

<a id="t-eigeneigenvalueseigenvectors"></a>

## Eigen (eigenvalues/eigenvectors)

Para `A` cuadrada, `A v = λ v`. `eig` general; `eigh` para matrices simétricas (más rápido, garantiza eigenvalores reales). Base de PCA conceptual.

Buscan direcciones especiales de una transformación: al aplicar la matriz, un autovector sigue sobre la misma línea y solo se escala, y ese factor es su autovalor. Ayudan a entender estructura, estabilidad y varianza; en PCA, los de la matriz de covarianza señalan las direcciones principales. Para matrices simétricas usá `eigh`. No asumas que vienen ordenados de mayor a menor.

**Ejemplo:** Los autovectores de una covarianza indican hacia dónde se estira más una nube de puntos.

**Cuidado:** En NumPy los autovectores son las columnas del resultado, no las filas.

**Clases:** [Clase 020 — NumPy: álgebra lineal con numpy.linalg](../../classes/parte-0-prerrequisitos/020-numpy-algebra-lineal-con-numpy-linalg/README.md)

**Términos asociados:** [SVD (Singular Value Decomposition)](s.md#t-svdsingularvaluedecomposition) · [Componente principal](c.md#t-componenteprincipal) · [Matriz](m.md#t-matriz)

**Contenidos asociados:** `@` operador (PEP 465): multiplicación matricial; Producto punto vs producto matricial; Resolver sistemas: `solve` vs `inv`; Norma, det, rank, trace; SVD — la factorización universal; Eigen

**Fuentes de la clase 020:**

- VanderPlas cap. 2 (overview NumPy).
- [`numpy.linalg` reference](https://numpy.org/doc/2.4/reference/routines.linalg.html)
- [PEP 465 — `@` operator](https://peps.python.org/pep-0465/)
- Trefethen & Bau, *Numerical Linear Algebra* (1997) — fondo matemático.

<a id="t-elbo"></a>

## ELBO

Cota inferior de la log-verosimilitud que se maximiza.

Sigla de evidence lower bound: una cota inferior de la log-verosimilitud de los datos, que no se puede calcular de forma directa en un VAE. Se maximiza en su lugar y tiene dos partes: qué tan bien se reconstruye y cuánto se aleja el posterior aproximado del prior, medido con la divergencia KL. En la práctica se minimiza su negativo como pérdida. Mirá ambos términos por separado para diagnosticar.

**Cuidado:** Una loss total que baja puede esconder una KL casi nula y un latente sin información.

**Clases:** [Clase 157 — Variational Autoencoders (VAE)](../../classes/parte-2-deep-learning/157-variational-autoencoders-vae/README.md)

**Términos asociados:** [Prior `p(z)`](p.md#t-priorpz) · [Latente `z`](l.md#t-latentez) · [Reparametrización](r.md#t-reparametrizacion) · [Error de reconstrucción](e.md#t-errordereconstruccion)

**Fuentes de la clase 157:**

- Géron, **cap. 17** — *Variational Autoencoders*.
- Kingma & Welling (2014), *Auto-Encoding Variational Bayes*, ICLR.
- Higgins et al. (2017), *β-VAE*, ICLR.
- van den Oord et al. (2017), *Neural Discrete Representation Learning (VQ-VAE)*, NeurIPS.

<a id="t-ellipticenvelope"></a>

## Elliptic Envelope

Ajusta una **gaussiana robusta** a los datos y marca como outliers los puntos fuera de un elipsoide de confianza. Asume distribución unimodal aproximadamente gaussiana — si los datos son multimodales o tienen estructura compleja, falla.

Elliptic Envelope supone que los datos normales forman aproximadamente una nube gaussiana. Estima su centro y covarianza de manera robusta, para que los atípicos influyan poco, y marca los puntos alejados según la distancia de Mahalanobis. Usalo cuando la distribución tenga un solo foco con forma elíptica y haya bastantes más filas que columnas. Es simple de interpretar y considera la correlación entre variables.

**Cuidado:** Con varios grupos, asimetrías fuertes o alta dimensión puede fallar bastante.

**Clases:** [Clase 099 — Detección de anomalías: Isolation Forest, LOF, One-Class SVM](../../classes/parte-1-machine-learning-clasico/099-deteccion-de-anomalias-isolation-forest-lof-one-class-svm/README.md)

**Términos asociados:** [Covarianza](c.md#t-covarianza) · [Anomaly / outlier detection](a.md#t-anomalyoutlierdetection) · [`contamination`](c.md#t-contamination) · [Outlier](o.md#t-outlier)

**Contenidos asociados:** Outlier vs novelty detection; Isolation Forest; Local Outlier Factor (LOF); One-Class SVM; Elliptic Envelope; `score_samples` y umbrales; Evaluación sin labels

**Fuentes de la clase 099:**

- Géron, **cap. 9** § *Anomaly Detection*.
- [sklearn — Novelty and Outlier Detection](https://scikit-learn.org/1.8/modules/outlier_detection.html)
- [sklearn — IsolationForest](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.IsolationForest.html)
- [sklearn — LocalOutlierFactor](https://scikit-learn.org/1.8/modules/generated/sklearn.neighbors.LocalOutlierFactor.html)
- Liu, Ting & Zhou (2008), *Isolation Forest*, ICDM.

<a id="t-elo"></a>

## Elo

Puntaje que sube o baja según el resultado de duelos.

Es un sistema de puntaje basado en duelos: cada comparación hace subir al ganador y bajar al perdedor, y el cambio es mayor cuando el resultado sorprende según los puntajes previos. Permite ordenar muchos modelos sin comparar todos contra todos la misma cantidad de veces. Se usa en arenas donde personas o jueces eligen la mejor entre dos respuestas. Sirve para rankings relativos de preferencia.

**Cuidado:** Es relativo al conjunto de rivales y preguntas; en la versión incremental el orden de los duelos influye.

**Clases:** [Clase 155 — LLM Evaluation: MMLU, MT-Bench, LLM-as-judge, evals propios](../../classes/parte-2-deep-learning/155-llm-evaluation-mmlu-mtbench-llm-as-judge/README.md)

**Términos asociados:** [Juez](j.md#t-juez) · [Benchmark](b.md#t-benchmark)

**Fuentes de la clase 155:**

- Hendrycks et al. (2021), *MMLU*, ICLR.
- Zheng et al. (2023), *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*, NeurIPS.
- [LM Evaluation Harness](https://github.com/EleutherAI/lm-evaluation-harness).
- [LMSys Arena](https://chat.lmsys.org/).
- [Inspect AI](https://inspect.ai-safety-institute.org.uk/) — UK AISI eval framework.

<a id="t-embedding"></a>

## Embedding

Las coordenadas nuevas, en baja dimensión, de cada punto.

Un embedding es la representación de cada elemento mediante coordenadas en un espacio, habitualmente de menor dimensión que el original, construida para que la cercanía conserve alguna relación útil. En reducción de dimensionalidad son las nuevas coordenadas de cada punto; en texto o recomendación son vectores aprendidos que permiten comparar significados o gustos. Usalo para visualizar, buscar por similitud o alimentar otros modelos.

**Ejemplo:** En LLE, cada punto de un rollo tridimensional puede recibir dos coordenadas que lo despliegan.

**Cuidado:** Qué significa la cercanía depende de cómo se entrenó; no compares vectores de modelos distintos sin una alineación.

**Clases:** [Clase 093 — LLE (Locally Linear Embedding)](../../classes/parte-1-machine-learning-clasico/093-lle/README.md) · [Clase 094 — MDS, Isomap, t-SNE, UMAP, LDA](../../classes/parte-1-machine-learning-clasico/094-mds-isomap-t-sne-umap-lda/README.md) · [Clase 140 — Análisis de sentimiento](../../classes/parte-2-deep-learning/140-analisis-de-sentimiento/README.md) · [Clase 143 — Transformers: arquitectura, BERT, GPT (+ Flash Attention, RoPE, GQA)](../../classes/parte-2-deep-learning/143-transformers-arquitectura-bert-gpt/README.md) · [Clase 152 — RAG básico y embeddings (+ hybrid search, re-ranking, MCP)](../../classes/parte-2-deep-learning/152-rag-basico-y-embeddings/README.md)

**Términos asociados:** [Proyectar](p.md#t-proyectar) · [Variedad (*manifold*)](v.md#t-variedadmanifold) · [Similitud coseno](s.md#t-similitudcoseno) · [Factor latente](f.md#t-factorlatente)

**Fuentes de la clase 093:**

- Géron, A. *Hands-On Machine Learning*, 3ra ed., **cap. 8 — Dimensionality Reduction**, sección "LLE".
- Roweis, S. & Saul, L. (2000). *Nonlinear Dimensionality Reduction by Locally Linear Embedding*. **Science**, 290(5500).
- scikit-learn docs: [`LocallyLinearEmbedding`](https://scikit-learn.org/1.8/modules/generated/sklearn.manifold.LocallyLinearEmbedding.html) y [manifold learning comparison](https://scikit-learn.org/1.8/modules/manifold.html).
- Zhang, Z. & Wang, J. (2007). *MLLE: Modified Locally Linear Embedding Using Multiple Weights*.

<a id="t-embeddingmultimodal"></a>

## Embedding multimodal

Vector comparable entre tipos de dato distintos.

Es un vector en un espacio compartido por distintos tipos de datos, como imágenes y texto. El modelo se entrena para que una foto y su descripción queden cerca. Eso permite buscar imágenes escribiendo, clasificar sin entrenamiento específico o recuperar contenido parecido entre modalidades. CLIP y SigLIP producen este tipo de representaciones. Para comparar, usá embeddings generados por el mismo modelo.

**Ejemplo:** Buscar en una colección de fotos con la frase un perro en la playa.

**Cuidado:** La cercanía refleja lo aprendido en los datos de entrenamiento, incluidos sus sesgos.

**Clases:** [Clase 146 — CLIP, SigLIP: multimodal embeddings (visión + texto)](../../classes/parte-2-deep-learning/146-clip-siglip-multimodal-embeddings/README.md)

**Términos asociados:** [Dual encoder](d.md#t-dualencoder) · [Cosine similarity](c.md#t-cosinesimilarity) · [Aprendizaje contrastivo](a.md#t-aprendizajecontrastivo) · [Zero-shot](z.md#t-zeroshot)

**Fuentes de la clase 146:**

- Radford et al. (2021), *CLIP*, ICML.
- Zhai et al. (2023), *Sigmoid Loss for Language Image Pre-Training (SigLIP)*, ICCV.
- [OpenCLIP](https://github.com/mlfoundations/open_clip).
- [LAION-5B](https://laion.ai/) — dataset abierto.

<a id="t-embudo"></a>

## Embudo

Posterior que es ancho en una zona y muy estrecho en otra.

Describe una forma de posterior que complica el muestreo, típica de modelos jerárquicos. Cuando la dispersión entre grupos es pequeña, los parámetros de grupo deben estar muy juntos; cuando es grande, pueden separarse mucho. El resultado es una región ancha que termina en un cuello angosto, y un mismo tamaño de paso no sirve para ambas. El muestreador explora mal el cuello y los resultados quedan sesgados. Se detecta con divergencias y suele aliviarse con la parametrización no centrada.

**Cuidado:** Con muchos datos por grupo puede convenir la versión centrada; probá y diagnosticá.

**Clases:** [Clase 193 — Stack bayesiano moderno: PyMC v5, NumPyro, ArviZ](../../classes/parte-3-estadistica-inferencial/193-pymc-v5-numpyro-arviz-stack-bayesiano/README.md)

**Términos asociados:** [Modelo jerárquico](m.md#t-modelojerarquico) · [No centrada](n.md#t-nocentrada) · [Divergencia](d.md#t-divergencia) · [HMC / NUTS](h.md#t-hmcnuts)

**Fuentes de la clase 193:**

- Salvatier, Wiecki & Fonnesbeck (2016), *PyMC3* — original paper.
- Phan, Pradhan & Jankowiak (2019), *NumPyro*.
- Vehtari et al. (2017), *Practical Bayesian model evaluation using leave-one-out cross-validation and WAIC*.
- McElreath (2020), *Statistical Rethinking* — best book intro bayesiano.

<a id="t-encargado"></a>

## Encargado

Quien los trata por cuenta del responsable.

Es quien trata datos personales por cuenta del responsable y siguiendo sus instrucciones, como un proveedor de infraestructura o de procesamiento. La relación debe quedar regulada, con obligaciones de seguridad y condiciones para subcontratar. Si empieza a decidir sus propios fines con esos datos, puede pasar a considerarse responsable. Identificá a todos los encargados para poder atender pedidos como una supresión.

**Ejemplo:** Un servicio externo que aloja la base de clientes.

**Cuidado:** Delegar el tratamiento no elimina las obligaciones del responsable.

**Clases:** [Clase 227 — GDPR y AI Act (EU)](../../classes/parte-7-etica-fairness-privacidad/227-gdpr-y-ai-act-eu/README.md)

**Términos asociados:** [Responsable](r.md#t-responsable) · [Dato personal](d.md#t-datopersonal) · [Base legal](b.md#t-baselegal)

**Contenidos asociados:** Bases legales (Art. 6) y categorías especiales (Art. 9) GDPR; Derechos del titular (acceso, supresión, portabilidad, Art. 22); DPIA (Art. 35) — Data Protection Impact Assessment; AI Act: pirámide de riesgo; Sistemas de alto riesgo (Anexo III); GPAI y modelos fundacionales

**Fuentes de la clase 227:**

- [Reglamento UE 2016/679 (GDPR) — texto consolidado en EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679/oj).
- [Reglamento UE 2024/1689 (AI Act) — texto consolidado en EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj).
- [European Data Protection Board — guidelines y decisiones](https://www.edpb.europa.eu/).
- [Council of Europe Framework Convention on AI (2024)](https://www.coe.int/en/web/artificial-intelligence/the-framework-convention-on-artificial-intelligence) — primer tratado internacional vinculante sobre IA.
- Wachter, S., Mittelstadt, B., Floridi, L. *Why a Right to Explanation of Automated Decision-Making Does Not Exist in the General Data Protection Regulation* (IDPL, 2017). <https://academic.oup.com/idpl/article/7/2/76/3860948>.
- Mitchell, M. et al. *Model Cards for Model Reporting* (FAT* 2019) — base de la model card que implementamos.

<a id="t-encoder"></a>

## Encoder

Lee la oración fuente y la resume en un estado.

En un modelo encoder-decoder, el encoder lee la entrada, como la oración en el idioma fuente, y produce una representación que el decoder usa para generar la salida. En las versiones recurrentes simples esa representación es el estado final; con atención se conservan los estados de todas las posiciones. En Transformers también existen modelos solo encoder, útiles para comprender o clasificar texto.

**Cuidado:** Comprimir una oración larga en un único estado pierde información; la atención lo mitiga.

**Clases:** [Clase 141 — Encoder-Decoder para traducción](../../classes/parte-2-deep-learning/141-encoder-decoder-para-traduccion/README.md) · [Clase 156 — Autoencoders: undercomplete, stacked, denoising, sparse](../../classes/parte-2-deep-learning/156-autoencoders-undercomplete-stacked-denoising-sparse/README.md)

**Términos asociados:** [Decoder](d.md#t-decoder) · [Estado oculto](e.md#t-estadooculto) · [Teacher forcing](t.md#t-teacherforcing) · [Query (`Q`)](q.md#t-queryq)

**Fuentes de la clase 141:**

- Géron, **cap. 16** — *Encoder-Decoder Network for Neural Machine Translation*.
- Sutskever, Vinyals & Le (2014), *Sequence to Sequence Learning with Neural Networks*, NeurIPS.
- Cho et al. (2014), *Learning Phrase Representations using RNN Encoder-Decoder*.
- Papineni et al. (2002), *BLEU*, ACL.

<a id="t-encoderdeimagen"></a>

## Encoder de imagen

Parte pesada que convierte la imagen en un *embedding*.

En Segment Anything, es la red grande que procesa la imagen completa y la convierte en un embedding, una representación numérica rica. Es la parte costosa, pero se ejecuta una sola vez por imagen; después podés probar muchos prompts reutilizando ese resultado, lo que permite interactuar con rapidez. En otros modelos multimodales el término designa igualmente la rama que codifica imágenes. El tamaño elegido condiciona la memoria necesaria.

**Cuidado:** Si recalculás el embedding en cada clic, perdés la principal ventaja del diseño.

**Clases:** [Clase 133 — Segment Anything (SAM / SAM 2): foundation model para segmentación](../../classes/parte-2-deep-learning/133-segment-anything-sam-sam2/README.md)

**Términos asociados:** [Decoder de máscaras](d.md#t-decoderdemascaras) · [Prompt](p.md#t-prompt) · [Embedding](e.md#t-embedding) · [Dual encoder](d.md#t-dualencoder)

**Fuentes de la clase 133:**

- Kirillov et al. (2023), *Segment Anything*, ICCV.
- Ravi et al. (2024), *SAM 2: Segment Anything in Images and Videos*.
- [Segment Anything project](https://segment-anything.com/).
- [Grounded-SAM](https://github.com/IDEA-Research/Grounded-Segment-Anything).

<a id="t-endpoint"></a>

## Endpoint

Una dirección concreta de la API, como `/productos`.

Es una dirección específica de una API que atiende una operación o un recurso. Combinado con el método HTTP define qué se hace. Separar funciones en distintos endpoints hace que el servicio sea comprensible: uno para listar productos, otro para predecir, otro para comprobar salud. En despliegue de modelos, también se llama así al punto de servicio publicado al que se envían instancias para obtener predicciones.

**Ejemplo:** `POST /predict` para pedir una predicción a un modelo servido con FastAPI.

**Cuidado:** En plataformas administradas un endpoint activo puede generar costo aunque no reciba pedidos.

**Clases:** [Clase 047 — APIs REST con requests](../../classes/parte-0-prerrequisitos/047-apis-rest-con-requests/README.md) · [Clase 168 — Despliegue en Vertex AI](../../classes/parte-2-deep-learning/168-despliegue-en-vertex-ai/README.md) · [Clase 199 — APIs con FastAPI sirviendo modelos](../../classes/parte-4-mlops/199-apis-con-fastapi-sirviendo-modelos/README.md)

**Términos asociados:** [API](a.md#t-api) · [Request](r.md#t-request) · [Deployment](d.md#t-deployment) · [REST (REpresentational State Transfer)](r.md#t-restrepresentationalstatetransfer)

**Contenidos asociados:** Métodos HTTP: GET, POST, PUT, DELETE; Status codes: 2xx/3xx/4xx/5xx; Params, headers, body; Autenticación: Bearer token, API key; Paginación: offset/limit, cursor, link header; Rate limiting + retry exponencial; `requests.Session` para reuso

**Fuentes de la clase 047:**

- [requests docs](https://requests.readthedocs.io/)
- [urllib3 Retry](https://urllib3.readthedocs.io/en/2.7.0/reference/urllib3.util.html#urllib3.util.Retry)
- [GitHub REST API](https://docs.github.com/en/rest)
- [HTTP status codes (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [httpx docs](https://www.python-httpx.org/)
- [asyncio + Jupyter (autoawait)](https://ipython.readthedocs.io/en/9.12.0/interactive/autoawait.html)

<a id="t-engine"></a>

## Engine

En SQLAlchemy, el objeto que administra las conexiones a una base.

Es el punto central de SQLAlchemy para hablar con una base. Se crea a partir de una URL, conoce el dialecto y el driver, y entrega conexiones desde un pool que las reutiliza. Normalmente creás uno por base al iniciar el programa y lo compartís. Usalo para ejecutar consultas dentro de un bloque con `engine.connect()` o `engine.begin()`, o pasalo a pandas. Crear el engine no abre todavía una conexión; eso ocurre al usarlo.

**Ejemplo:** `with engine.begin() as con: con.execute(text("DELETE FROM temporal"))`

**Cuidado:** Un error en los datos de la URL puede aparecer recién en la primera consulta.

**Clases:** [Clase 045 — SQL desde Python: sqlite3, SQLAlchemy, DuckDB](../../classes/parte-0-prerrequisitos/045-sql-desde-python-sqlite3-sqlalchemy-duckdb/README.md)

**Términos asociados:** [SQLAlchemy](s.md#t-sqlalchemy) · [Conexión](c.md#t-conexion) · [Driver](d.md#t-driver) · [`pd.read_sql` / `df.to_sql`](p.md#t-pdreadsqldftosql)

**Contenidos asociados:** `sqlite3` stdlib: connect, cursor, fetchall; Placeholders `?` y `:nombre`; SQLAlchemy `create_engine('postgresql://...')`; `pd.read_sql` y `df.to_sql`; DuckDB: SQL sobre DataFrames y archivos; Cuándo cada uno

**Fuentes de la clase 045:**

- [Python `sqlite3` docs](https://docs.python.org/3.12/library/sqlite3.html)
- [SQLAlchemy tutorial](https://docs.sqlalchemy.org/en/20/tutorial/)
- [DuckDB Python API](https://duckdb.org/docs/api/python/overview)
- [OWASP — SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

<a id="t-ensemble"></a>

## Ensemble

Varios modelos que responden juntos.

Un ensamble combina varios modelos para que respondan juntos y reduzcan errores que uno solo cometería. Funciona porque, si los integrantes aciertan razonablemente y se equivocan en lugares distintos, al votar o promediar parte de los errores se compensa. Hay varias familias: voting, bagging, boosting y stacking, que difieren en cómo se entrenan y combinan. Usalo cuando necesites mejorar el rendimiento y puedas aceptar más cómputo, memoria y menor interpretabilidad.

**Cuidado:** Combinar modelos casi idénticos aporta muy poco.

**Clases:** [Clase 083 — Voting classifiers: hard y soft](../../classes/parte-1-machine-learning-clasico/083-voting-classifiers-hard-soft/README.md)

**Términos asociados:** [Modelo base](m.md#t-modelobase) · [Diversidad](d.md#t-diversidad) · [Bagging](b.md#t-bagging) · [Stacking (stacked generalization)](s.md#t-stackingstackedgeneralization)

**Fuentes de la clase 083:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3ª ed.), cap. 7 — sección "Voting Classifiers".
- scikit-learn — [`VotingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.VotingClassifier.html).
- scikit-learn — [Ensemble methods: voting classifier](https://scikit-learn.org/1.8/modules/ensemble.html#voting-classifier).

<a id="t-entidad"></a>

## Entidad

Sobre quién se calcula: un cliente, un conductor, un producto.

En un feature store es el objeto sobre el que se calculan las variables y la clave con la que se buscan: un cliente, un conductor o un producto. Cada fila de features pertenece a una entidad y a un momento, de modo que al entrenar se une cada ejemplo con lo que se sabía de ella entonces, y al servir se pide su último valor. Definirla bien permite que varios modelos reutilicen las mismas variables.

**Ejemplo:** La tasa de aceptación se calcula por conductor, identificado por su id.

**Cuidado:** Una entidad nueva no tiene historia: definí qué hace el modelo con valores vacíos.

**Clases:** [Clase 196 — Feature stores (Feast)](../../classes/parte-4-mlops/196-feature-stores-feast/README.md)

**Términos asociados:** [Offline store](o.md#t-offlinestore) · [Online store](o.md#t-onlinestore) · [Point-in-time](p.md#t-pointintime) · [TTL](t.md#t-ttl)

**Contenidos asociados:** Training/serving skew — el bug más caro de MLOps; Offline vs online store; `Entity` + `FeatureView` + `FileSource`; Point-in-time joins; `materialize` / `materialize-incremental`; Feast vs construir uno propio

**Fuentes de la clase 196:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 6** — sección *Feature Engineering* y *Feature Store*.
- [Feast docs](https://docs.feast.dev/) — empezar por *Quickstart*.
- [*Point-in-time joins explained* (Feast blog)](https://feast.dev/blog/feature-stores-and-point-in-time-correctness/) — el por qué con ejemplos.
- [Tecton vs Feast (2024 comparison)](https://www.tecton.ai/blog/feast-vs-tecton/) — vendor-biased, leer con criterio.
- *MLOps at Reasonable Scale* (Tagliabue, 2022) — cuándo NO usar feature store.

<a id="t-entorno"></a>

## Entorno

Lo que responde a las decisiones.

En aprendizaje por refuerzo es todo lo que responde a las decisiones del agente: recibe una acción, cambia de situación y devuelve una observación y una recompensa. En Gymnasium se maneja con reset para empezar y step para avanzar. Separarlo del agente permite probar distintos algoritmos sobre el mismo problema. Diseñalo con cuidado, porque el agente optimiza exactamente lo que el entorno premia.

**Cuidado:** Un simulador poco fiel puede producir una conducta que fracasa en el mundo real.

**Clases:** [Clase 161 — RL: aprendizaje por recompensa, Gymnasium (Farama)](../../classes/parte-2-deep-learning/161-rl-aprendizaje-por-recompensa-openai-gymnasium/README.md)

**Términos asociados:** [Recompensa](r.md#t-recompensa) · [Episodio](e.md#t-episodio) · [Estado (`s`)](e.md#t-estados) · [Agente](a.md#t-agente)

**Fuentes de la clase 161:**

- Géron, **cap. 18** — *Reinforcement Learning*.
- Sutton & Barto (2018), *Reinforcement Learning: An Introduction* (2nd ed.) — biblia del RL.
- [Gymnasium docs](https://gymnasium.farama.org/).
- [Stable-Baselines3 docs](https://stable-baselines3.readthedocs.io/).

<a id="t-entornovirtual"></a>

## Entorno virtual

Una carpeta con su propio lugar para paquetes, separada del resto.

Pensalo como una caja de herramientas separada para cada proyecto. Sin ella, todo se instala en el mismo lugar y actualizar una librería para un trabajo puede romper otro. Con un entorno virtual, cada proyecto tiene sus paquetes y versiones, y podés borrarlo y rehacerlo cuando algo sale mal. Se crea una vez y se activa cada vez que abrís una terminal para trabajar. Es un buen hábito desde el primer proyecto.

**Ejemplo:** Dos proyectos usan versiones distintas de la misma librería sin molestarse, cada uno en su carpeta `.venv`.

**Cuidado:** Guardar tus propios archivos de código dentro de la carpeta del entorno.

**Clases:** [Clase 001 — Instalación de Python 3.12+ y entornos virtuales (venv, uv, conda)](../../classes/parte-0-prerrequisitos/001-instalacion-de-python-3-12-y-entornos-virtuales-venv-uv-conda/README.md)

**Términos asociados:** [Entorno virtual (venv)](e.md#t-entornovirtualvenv) · [Paquete](p.md#t-paquete) · [`pip`](p.md#t-pip)

**Contenidos asociados:** Qué es Python "del sistema" y por qué no tocarlo; Instaladores oficiales vs. `pyenv` / `mise`; `venv` (stdlib); `uv` (Astral); `conda` / `mamba`; `requirements.txt` vs `pyproject.toml` vs `environment.yml`; El bug más común: "pip install funciona pero `import` falla"

**Fuentes de la clase 001:**

- VanderPlas, *Python Data Science Handbook*, **Preface § "Installation Considerations"**.
- [PEP 405](https://peps.python.org/pep-0405/) — `venv` (especificación oficial).
- [Astral uv — Getting started](https://docs.astral.sh/uv/getting-started/).
- [Conda vs pip vs venv](https://www.anaconda.com/blog/understanding-conda-and-pip) — comparación oficial.

<a id="t-entornovirtualvenv"></a>

## Entorno virtual (venv)

Carpeta autocontenida con su propio Python ejecutable y sus propios paquetes. Aislada del Python global y de otros venvs. Crear/destruir es barato — uno por proyecto es la norma.

Resuelve el choque de dependencias: un proyecto puede necesitar una versión de una librería y otro una distinta. El módulo `venv` crea una carpeta con su propio ejecutable de Python y su propio lugar para paquetes; al activarlo, la terminal busca primero ahí. Lo que instalás queda encerrado en ese proyecto. Usalo siempre que empieces algo nuevo. La carpeta no se versiona en git: lo que se guarda es la lista de dependencias para poder recrearla.

**Ejemplo:** `python -m venv .venv` crea el entorno dentro del proyecto; después lo activás e instalás los paquetes.

**Cuidado:** Olvidar activarlo y terminar instalando en otro Python.

**Clases:** [Clase 001 — Instalación de Python 3.12+ y entornos virtuales (venv, uv, conda)](../../classes/parte-0-prerrequisitos/001-instalacion-de-python-3-12-y-entornos-virtuales-venv-uv-conda/README.md)

**Términos asociados:** [Entorno virtual](e.md#t-entornovirtual) · [`pip`](p.md#t-pip) · [`PATH`](p.md#t-path) · [`requirements.txt` vs `pyproject.toml` vs `environment.yml`](r.md#t-requirementstxtvspyprojecttomlvsenvironmentyml)

**Contenidos asociados:** Qué es Python "del sistema" y por qué no tocarlo; Instaladores oficiales vs. `pyenv` / `mise`; `venv` (stdlib); `uv` (Astral); `conda` / `mamba`; `requirements.txt` vs `pyproject.toml` vs `environment.yml`; El bug más común: "pip install funciona pero `import` falla"

**Fuentes de la clase 001:**

- VanderPlas, *Python Data Science Handbook*, **Preface § "Installation Considerations"**.
- [PEP 405](https://peps.python.org/pep-0405/) — `venv` (especificación oficial).
- [Astral uv — Getting started](https://docs.astral.sh/uv/getting-started/).
- [Conda vs pip vs venv](https://www.anaconda.com/blog/understanding-conda-and-pip) — comparación oficial.

<a id="t-entregable"></a>

## Entregable

Lo concreto que queda al terminar una fase.

Hace verificable el avance: en lugar de decir que una fase está casi lista, mostrás algo concreto que otra persona puede revisar, como un informe de calidad de datos, un conjunto modelable con su script o una decisión documentada. Acordá qué entregable cierra cada fase y quién lo aprueba. Así detectás malentendidos temprano y el proyecto puede retomarse aunque cambie el equipo. Que sea útil importa más que su extensión.

**Clases:** [Clase 061 — CRISP-DM como framework metodológico](../../classes/parte-1-machine-learning-clasico/061-crisp-dm-como-framework-metodologico/README.md)

**Términos asociados:** [CRISP-DM](c.md#t-crispdm) · [Business Understanding](b.md#t-businessunderstanding) · [Evaluation](e.md#t-evaluation)

**Contenidos asociados:** Business Understanding; Data Understanding; Data Preparation; Modeling; Evaluation; Deployment; Iteración + comparación TDSP / ML lifecycle

**Fuentes de la clase 061:**

- [CRISP-DM 1.0 step-by-step data mining guide](https://www.kde.cs.uni-kassel.de/wp-content/uploads/lehre/ws2012-13/kdd/files/CRISPWP-0800.pdf)
- Géron, **cap. 2** *End-to-End Machine Learning Project*.
- [Microsoft Team Data Science Process (TDSP)](https://learn.microsoft.com/en-us/azure/architecture/data-science-process/overview)
- [Google ML Lifecycle / MLOps levels](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)

<a id="t-entrenamientoalternado"></a>

## Entrenamiento alternado

Un paso de `D`, un paso de `G`.

Es la forma habitual de entrenar una GAN: un paso actualiza el discriminador con muestras reales y generadas, y el siguiente actualiza el generador dejando fijo al discriminador. Así ambas redes mejoran enfrentadas sin modificar los pesos de la otra por error. La proporción de pasos y las tasas de aprendizaje controlan el equilibrio. Hace falta porque los objetivos son opuestos y no se resuelven como una única minimización.

**Cuidado:** Las curvas pueden oscilar sin indicar progreso: guardá muestras con ruido fijo para comparar.

**Clases:** [Clase 158 — GANs: DCGAN, Progressive GAN, StyleGAN](../../classes/parte-2-deep-learning/158-gans-dcgan-progressive-gan-stylegan/README.md)

**Términos asociados:** [Generador `G`](g.md#t-generadorg) · [Discriminador `D`](d.md#t-discriminadord) · [Mode collapse](m.md#t-modecollapse)

**Fuentes de la clase 158:**

- Géron, **cap. 17** — *Generative Adversarial Networks*.
- Goodfellow et al. (2014), *Generative Adversarial Networks*, NeurIPS.
- Radford et al. (2015), *DCGAN*, ICLR.
- Karras et al. (2018), *Progressive Growing of GANs*, ICLR.
- Karras et al. (2019, 2020, 2021), *StyleGAN1/2/3*, NeurIPS/CVPR.
- Gulrajani et al. (2017), *WGAN-GP*, NeurIPS.

<a id="t-entrenarfit"></a>

## Entrenar (`fit`)

Usar ejemplos para construir algo que después sirva para predecir.

Es el paso en que un algoritmo usa ejemplos para determinar lo que necesitará al predecir: coeficientes, reglas, estadísticas o, en métodos por vecinos, el propio conjunto guardado. En scikit-learn se hace con `fit`, y después usás `predict` o `transform`. Entrená solo con la parte destinada a ello; si el preprocesamiento aprende algo, también debe ajustarse ahí. Un `Pipeline` ordena esos pasos y reduce el riesgo de filtrar información.

**Ejemplo:** `modelo.fit(X_train, y_train)` y luego `modelo.predict(X_val)`

**Cuidado:** Llamar `fit` sobre el test invalida la evaluación.

**Clases:** [Clase 050 — Panorama del ML: tipos, batch vs online, instance vs model-based](../../classes/parte-1-machine-learning-clasico/050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md)

**Términos asociados:** [`fit` / `transform`](f.md#t-fittransform) · [Train](t.md#t-train) · [`Pipeline` (sklearn)](p.md#t-pipelinesklearn) · [Generalizar](g.md#t-generalizar)

**Contenidos asociados:** Qué es ML (Samuel 1959, Mitchell 1997); Aprendizaje supervisado; Aprendizaje no supervisado; Semi-supervisado y auto-supervisado; Aprendizaje por refuerzo; Batch vs online learning; Instance-based vs model-based

**Fuentes de la clase 050:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed., O'Reilly, 2022), **cap. 1** — *The Machine Learning Landscape*.
- [scikit-learn User Guide — Supervised learning](https://scikit-learn.org/1.8/supervised_learning.html)
- [scikit-learn User Guide — Unsupervised learning](https://scikit-learn.org/1.8/unsupervised_learning.html)
- [scikit-learn — Scaling strategies (out-of-core)](https://scikit-learn.org/1.8/computing/scaling_strategies.html) — base teórica de `partial_fit`.
- Mitchell, T. *Machine Learning* (McGraw-Hill, 1997) — definición clásica de aprendizaje (T, P, E).
- [Distill — *A visual exploration of Gaussian Processes*](https://distill.pub/2019/visual-exploration-gaussian-processes/) — bonus para entender model-based no paramétrico.

<a id="t-entropia"></a>

## Entropía

Medida de cuán repartida está la policy entre acciones.

Mide cuán repartida está la policy entre las acciones: es alta si duda entre varias y baja si casi siempre elige la misma. Sumarla como bonificación al objetivo estimula la exploración y evita que la policy se cierre demasiado pronto. PPO suele usar un coeficiente chico para ella, y SAC la hace parte central de lo que maximiza. Monitoreala durante el entrenamiento.

**Cuidado:** Demasiado peso en la entropía mantiene al agente actuando casi al azar.

**Clases:** [Clase 165 — RL moderno: A3C, PPO, SAC (vista general)](../../classes/parte-2-deep-learning/165-rl-moderno-a3c-ppo-sac-vista-general/README.md)

**Términos asociados:** [Policy (`π`)](p.md#t-policy) · [Actor](a.md#t-actor) · [ε-greedy](simbolos.md#t-greedy)

**Fuentes de la clase 165:**

- Mnih et al. (2016), *Asynchronous Methods for Deep Reinforcement Learning (A3C)*, ICML.
- Schulman et al. (2017), *PPO*.
- Haarnoja et al. (2018), *Soft Actor-Critic*, ICML.
- [Stable-Baselines3 docs](https://stable-baselines3.readthedocs.io/).
- Sutton & Barto, capítulos avanzados.

<a id="t-entropiainformationgain"></a>

## Entropía (information gain)

`H_i = - Σ p_{i,k} · log₂(p_{i,k})`. Mide desorden en bits. Se activa con `criterion='entropy'`. En la práctica produce árboles **muy similares** a Gini; Gini es marginalmente más rápido.

La entropía resuelve la pregunta de cómo medir cuán mezcladas están las clases dentro de un nodo. Vale cero cuando todas las muestras son de una sola clase y crece a medida que las proporciones se emparejan. El árbol prueba cortes y elige el que más baja la entropía ponderada de los hijos respecto del padre: esa baja es la ganancia de información. Usala con criterion igual a entropy cuando quieras comparar contra Gini; en general vas a obtener árboles muy parecidos, así que no suele ser lo primero que conviene tunear.

**Cuidado:** Una ganancia alta en entrenamiento no garantiza que el corte generalice; en nodos con pocas muestras puede estar capturando ruido.

**Clases:** [Clase 080 — Árboles de decisión: entrenamiento, visualización, CART](../../classes/parte-1-machine-learning-clasico/080-arboles-de-decision-entrenamiento-visualizacion-cart/README.md)

**Términos asociados:** [Gini](g.md#t-gini) · [Impureza](i.md#t-impureza) · [`criterion`](c.md#t-criterion) · [CART](c.md#t-cart)

**Contenidos asociados:** `DecisionTreeClassifier` API; Algoritmo CART; Criterio Gini vs Entropy; Visualización: `plot_tree` y Graphviz; Interpretación de nodos; Decision boundary axis-aligned

**Fuentes de la clase 080:**

- Géron, **cap. 6** — *Decision Trees*, secciones *Training and Visualizing* y *Making Predictions*.
- [sklearn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [`DecisionTreeClassifier` API](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeClassifier.html)
- [Graphviz](https://graphviz.org/) — para `export_graphviz` + `dot`.

<a id="t-episodio"></a>

## Episodio

Una partida desde `reset` hasta el final.

Es una partida completa de interacción, desde reset hasta que termina. En Gymnasium puede terminar porque se alcanzó un estado final, marcado como terminated, o porque se cortó por un límite externo como el tiempo, marcado como truncated. La distinción importa al calcular objetivos: tras un corte todavía había valor futuro. Los episodios sirven para medir el retorno y comparar policies.

**Cuidado:** Un solo episodio es muy ruidoso: promediá varios y usá distintas semillas.

**Clases:** [Clase 161 — RL: aprendizaje por recompensa, Gymnasium (Farama)](../../classes/parte-2-deep-learning/161-rl-aprendizaje-por-recompensa-openai-gymnasium/README.md)

**Términos asociados:** [Entorno](e.md#t-entorno) · [Retorno](r.md#t-retorno) · [Recompensa](r.md#t-recompensa)

**Fuentes de la clase 161:**

- Géron, **cap. 18** — *Reinforcement Learning*.
- Sutton & Barto (2018), *Reinforcement Learning: An Introduction* (2nd ed.) — biblia del RL.
- [Gymnasium docs](https://gymnasium.farama.org/).
- [Stable-Baselines3 docs](https://stable-baselines3.readthedocs.io/).

<a id="t-epoca"></a>

## Época

Una pasada completa por los datos de entrenamiento.

Es el nombre en español de un epoch: una recorrida completa por los datos de entrenamiento. Permite organizar el entrenamiento iterativo, medir la validación a intervalos regulares y decidir cuándo detenerse. Dentro de una época puede haber muchas actualizaciones, una por lote. No existe una cantidad correcta universal: depende de los datos, el modelo y la tasa de aprendizaje, y conviene guiarse por las curvas.

**Clases:** [Clase 074 — Early stopping](../../classes/parte-1-machine-learning-clasico/074-early-stopping/README.md)

**Términos asociados:** [Epoch](e.md#t-epoch) · [Mejor época](m.md#t-mejorepoca) · [Paciencia](p.md#t-paciencia) · [Early stopping](e.md#t-earlystopping)

**Fuentes de la clase 074:**

- Géron, A. (2022). *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3ª ed.), cap. 4, sección "Early Stopping".
- scikit-learn docs: [`SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html) (parámetros `early_stopping`, `validation_fraction`, `n_iter_no_change`, `tol`).
- Prechelt, L. (1998). *Early Stopping — But When?* en *Neural Networks: Tricks of the Trade*.

<a id="t-epoch"></a>

## Epoch

Una pasada completa sobre el dataset. En SGD, una epoch = `m` updates. En mini-batch con batch_size `b`, una epoch = `m/b` updates.

Sirve de unidad para contar cuánto entrenaste: una vuelta completa por las muestras de entrenamiento. La cantidad de actualizaciones por vuelta depende del tamaño de lote, y el último puede quedar incompleto. Registrá las métricas de entrenamiento y validación al terminar cada una para decidir cuándo parar. Más vueltas permiten ajustar mejor, pero pueden llevar al sobreajuste. Comparar épocas entre distintos tamaños de lote no equivale a comparar actualizaciones.

**Clases:** [Clase 070 — Gradient Descent: batch, stochastic, mini-batch](../../classes/parte-1-machine-learning-clasico/070-gradient-descent-batch-stochastic-mini-batch/README.md) · [Clase 115 — Learning rate scheduling](../../classes/parte-2-deep-learning/115-learning-rate-scheduling/README.md) · [Clase 121 — Custom training loops (+ PyTorch & PyTorch Lightning)](../../classes/parte-2-deep-learning/121-custom-training-loops/README.md)

**Términos asociados:** [Época](e.md#t-epoca) · [Mini-batch Gradient Descent](m.md#t-minibatchgradientdescent) · [Mejor época](m.md#t-mejorepoca) · [Paciencia](p.md#t-paciencia)

**Contenidos asociados:** Gradiente de la MSE y regla de update `θ := θ - η·∇`; Batch GD: usa todo el dataset por step; Stochastic GD: 1 muestra por step; Mini-batch GD: lotes de 32–256; Learning rate `η` y learning schedule; Feature scaling como prerrequisito; `SGDRegressor` de sklearn

**Fuentes de la clase 070:**

- Géron, **cap. 4** — *Training Models*, sección "Gradient Descent".
- [scikit-learn — `SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html)
- [scikit-learn — Stochastic Gradient Descent user guide](https://scikit-learn.org/1.8/modules/sgd.html)
- [Sebastian Ruder — *An overview of gradient descent optimization algorithms*](https://www.ruder.io/optimizing-gradient-descent/)

<a id="t-eps"></a>

## `eps`

Radio de la vecindad alrededor de cada punto.

El parámetro eps fija el tamaño de la vecindad alrededor de cada punto en DBSCAN. Dos puntos se consideran vecinos si su distancia no supera ese valor. A partir de esos vecindarios se decide qué zonas son densas y cómo se conectan. Elegilo mirando las distancias reales de tus datos, por ejemplo con un gráfico de distancia al k-ésimo vecino, y ajustalo junto con min_samples.

**Cuidado:** Cambios pequeños pueden unir o partir grupos; revisá varios valores antes de confiar en uno.

**Clases:** [Clase 096 — DBSCAN](../../classes/parte-1-machine-learning-clasico/096-dbscan/README.md)

**Términos asociados:** [`eps` (epsilon)](e.md#t-epsepsilon) · [Core](c.md#t-core) · [DBSCAN](d.md#t-dbscan) · [`min_samples`](m.md#t-minsamples)

**Contenidos asociados:** Intuición de densidad vs centroides; Hiperparámetros `eps` y `min_samples`; Core / border / noise points; k-distance plot para elegir `eps`; Etiqueta `-1` y detección de outliers; Limitaciones: densidad uniforme, curse of dimensionality; HDBSCAN como evolución

**Fuentes de la clase 096:**

- Géron, **cap. 9** § "DBSCAN".
- [scikit-learn DBSCAN user guide](https://scikit-learn.org/1.8/modules/clustering.html#dbscan)
- [HDBSCAN docs](https://hdbscan.readthedocs.io/) (scikit-learn ya incluye `sklearn.cluster.HDBSCAN`)
- Ester et al. (1996), *A Density-Based Algorithm for Discovering Clusters in Large Spatial Databases with Noise* — paper original.

<a id="t-epsepsilon"></a>

## `eps` (epsilon)

Radio de la vecindad alrededor de cada punto. Define qué se considera "cerca". Es el hiperparámetro más sensible — un cambio chico colapsa o explota los clusters.

Es el radio que DBSCAN usa para decidir qué puntos son vecinos. Si es muy chico, casi todo queda como ruido o en fragmentos; si es muy grande, grupos distintos se unen. Para orientarte, calculá la distancia de cada punto a su vecino número k, ordená esos valores y buscá el codo de la curva. Después probá valores alrededor. Estandarizá antes, porque el radio se mide en las unidades de los datos.

**Cuidado:** Un valor que sirvió en un dataset no se puede trasladar a otro con distinta escala.

**Clases:** [Clase 096 — DBSCAN](../../classes/parte-1-machine-learning-clasico/096-dbscan/README.md)

**Términos asociados:** [`eps`](e.md#t-eps) · [`min_samples`](m.md#t-minsamples) · [DBSCAN](d.md#t-dbscan) · [Bandwidth](b.md#t-bandwidth)

**Contenidos asociados:** Intuición de densidad vs centroides; Hiperparámetros `eps` y `min_samples`; Core / border / noise points; k-distance plot para elegir `eps`; Etiqueta `-1` y detección de outliers; Limitaciones: densidad uniforme, curse of dimensionality; HDBSCAN como evolución

**Fuentes de la clase 096:**

- Géron, **cap. 9** § "DBSCAN".
- [scikit-learn DBSCAN user guide](https://scikit-learn.org/1.8/modules/clustering.html#dbscan)
- [HDBSCAN docs](https://hdbscan.readthedocs.io/) (scikit-learn ya incluye `sklearn.cluster.HDBSCAN`)
- Ester et al. (1996), *A Density-Based Algorithm for Discovering Clusters in Large Spatial Databases with Noise* — paper original.

<a id="t-erroranalysisloop"></a>

## Error analysis loop

Ciclo `train → confusion matrix → top-k confusiones → inspeccionar ejemplos → hipótesis (modelo/dato/feature) → intervenir → repetir`. Convierte el debugging de ML de arte a proceso.

Reemplaza el probar cosas al azar por mejoras guiadas por evidencia. Entrenás, mirás la matriz de confusión, elegís las confusiones más relevantes, inspeccionás ejemplos, formulás una hipótesis, hacés un cambio y volvés a medir. Usalo una vez que tengas una línea base funcionando. Cambiá pocas cosas por vuelta para saber qué produjo el efecto, y reservá datos de prueba que no intervengan en el ciclo.

**Clases:** [Clase 068 — Análisis de errores](../../classes/parte-1-machine-learning-clasico/068-analisis-de-errores/README.md)

**Términos asociados:** [Top-k confusiones](t.md#t-topkconfusiones) · [Hard examples](h.md#t-hardexamples) · [Confusion matrix](c.md#t-confusionmatrix) · [Iteración](i.md#t-iteracion)

**Contenidos asociados:** Confusion matrix cruda vs normalizada por fila; Off-diagonals: qué clase se confunde con cuál; Inspección visual de hard examples; Slice analysis (error por subgrupo); Data-centric AI: cuándo arreglar datos; Error analysis loop

**Fuentes de la clase 068:**

- Géron, *Hands-On ML*, **cap. 3** § "Error Analysis".
- Andrew Ng — [A Chat with Andrew on MLOps: From Model-centric to Data-centric AI](https://www.youtube.com/watch?v=06-AZXmwHjo).
- [scikit-learn — `confusion_matrix` y `ConfusionMatrixDisplay`](https://scikit-learn.org/1.8/modules/model_evaluation.html#confusion-matrix).
- [scikit-learn — `cross_val_predict`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_predict.html).

<a id="t-errordecv"></a>

## Error de CV

Promedio del error sobre filas que cada modelo no vio.

Es el promedio de los errores obtenidos en validación cruzada, donde cada medición usa filas que ese modelo no vio al ajustarse. Es una estimación más estable que una sola partición y sirve para comparar alternativas. Acompañalo con la dispersión entre folds. El preprocesamiento debe estar dentro del pipeline. Tras elegir el mejor entre muchos, ese valor tiende a ser optimista, por eso se conserva un test aparte.

**Ejemplo:** `-cross_val_score(pipe, X, y, cv=10, scoring="neg_root_mean_squared_error").mean()`

**Cuidado:** Los modelos de cada ronda se entrenan con menos datos que el final.

**Clases:** [Clase 056 — Selección y entrenamiento de modelo](../../classes/parte-1-machine-learning-clasico/056-seleccion-y-entrenamiento-de-modelo/README.md)

**Términos asociados:** [Error de train](e.md#t-errordetrain) · [Cross-validation (CV)](c.md#t-crossvalidationcv) · [Folds pareados](f.md#t-foldspareados) · [Test](t.md#t-test)

**Contenidos asociados:** Entrenar baseline `LinearRegression` y medir RMSE en train; `DecisionTreeRegressor` con RMSE = 0 en train; `cross_val_score(..., cv=10, scoring='neg_root_mean_squared_error')`; `RandomForestRegressor` y comparación con los anteriores; `learning_curve` — train vs validation score vs tamaño de muestra; `validation_curve` — score vs un hiperparámetro; Decidir cuándo pasar a HPO vs cuándo seguir feature-engineering

**Fuentes de la clase 056:**

- Géron, **cap. 2** § *Select and Train a Model* + § *Better Evaluation Using Cross-Validation*.
- [sklearn `cross_val_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_score.html)
- [sklearn `learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html)
- [sklearn Scoring parameter](https://scikit-learn.org/1.8/modules/model_evaluation.html#scoring-parameter)
- [Model Cards for Model Reporting (Mitchell et al., 2019)](https://arxiv.org/abs/1810.03993)

<a id="t-errordeentrenamiento"></a>

## Error de entrenamiento

Cuánto se equivoca el modelo en los datos que usó para aprender.

Indica cuánto logra ajustarse el modelo a los ejemplos que usó para aprender. Si es alto, probablemente el modelo es demasiado simple, falta información o no se entrenó bien. Compararlo con el de validación permite diagnosticar sobreajuste o subajuste. No lo uses para anunciar cuán bien funcionará con datos nuevos, porque un modelo muy flexible puede memorizar y llevarlo casi a cero.

**Clases:** [Clase 072 — Curvas de aprendizaje y bias-variance tradeoff](../../classes/parte-1-machine-learning-clasico/072-curvas-de-aprendizaje-bias-variance/README.md)

**Términos asociados:** [Error de validación](e.md#t-errordevalidacion) · [Brecha (*gap*)](b.md#t-brechagap) · [Underfitting](u.md#t-underfitting) · [Overfitting](o.md#t-overfitting)

**Fuentes de la clase 072:**

- Géron, A. *Hands-On Machine Learning*, 3ª ed., **cap. 4 — "Learning Curves"** y **cap. 7 — "Bias/Variance Tradeoff"**.
- scikit-learn user guide: [Validation curves: plotting scores to evaluate models](https://scikit-learn.org/1.8/modules/learning_curve.html).
- API: [`sklearn.model_selection.learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html).

<a id="t-errordereconstruccion"></a>

## Error de reconstrucción

Cuánto difiere la salida de lo que debía reconstruir.

Es cuánto difiere la salida de un autoencoder de lo que debía reconstruir, medido por ejemplo con error cuadrático o entropía cruzada. Es la pérdida que guía el entrenamiento y también sirve como puntaje de rareza: lo que se parece poco a los datos aprendidos suele reconstruirse peor. Usalo para detectar anomalías, eligiendo el umbral con datos de validación según el costo de cada tipo de error.

**Cuidado:** Una anomalía puede reconstruirse bien si la red es muy capaz; y reconstruir bien no implica saber generar.

**Clases:** [Clase 156 — Autoencoders: undercomplete, stacked, denoising, sparse](../../classes/parte-2-deep-learning/156-autoencoders-undercomplete-stacked-denoising-sparse/README.md)

**Términos asociados:** [Código o latente](c.md#t-codigoolatente) · [Corrupción](c.md#t-corrupcion) · [VAE](v.md#t-vae)

**Fuentes de la clase 156:**

- Géron, **cap. 17** — *Autoencoders*.
- Vincent et al. (2008), *Extracting and Composing Robust Features with Denoising Autoencoders*.
- He et al. (2022), *Masked Autoencoders Are Scalable Vision Learners (MAE)*, CVPR.

<a id="t-errordetrain"></a>

## Error de train

Error sobre las mismas filas usadas para ajustar.

Es cuánto se equivoca el modelo en los mismos datos con que se ajustó. Sirve para saber si logra capturar patrones: si ya es alto, probablemente subajusta. Pero por sí solo no indica cómo funcionará con casos nuevos, y en modelos muy flexibles puede ser casi nulo por memorización. Leelo siempre junto al error de validación o de validación cruzada.

**Ejemplo:** `root_mean_squared_error(y_train, modelo.predict(X_train))`

**Cuidado:** No lo uses para elegir entre modelos.

**Clases:** [Clase 056 — Selección y entrenamiento de modelo](../../classes/parte-1-machine-learning-clasico/056-seleccion-y-entrenamiento-de-modelo/README.md)

**Términos asociados:** [Error de CV](e.md#t-errordecv) · [Overfitting](o.md#t-overfitting) · [Underfitting](u.md#t-underfitting) · [Generalization gap](g.md#t-generalizationgap)

**Contenidos asociados:** Entrenar baseline `LinearRegression` y medir RMSE en train; `DecisionTreeRegressor` con RMSE = 0 en train; `cross_val_score(..., cv=10, scoring='neg_root_mean_squared_error')`; `RandomForestRegressor` y comparación con los anteriores; `learning_curve` — train vs validation score vs tamaño de muestra; `validation_curve` — score vs un hiperparámetro; Decidir cuándo pasar a HPO vs cuándo seguir feature-engineering

**Fuentes de la clase 056:**

- Géron, **cap. 2** § *Select and Train a Model* + § *Better Evaluation Using Cross-Validation*.
- [sklearn `cross_val_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_score.html)
- [sklearn `learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html)
- [sklearn Scoring parameter](https://scikit-learn.org/1.8/modules/model_evaluation.html#scoring-parameter)
- [Model Cards for Model Reporting (Mitchell et al., 2019)](https://arxiv.org/abs/1810.03993)

<a id="t-errordevalidacion"></a>

## Error de validación

Cuánto se equivoca en datos que no vio.

Estima cómo se comportará el modelo con datos que no usó para ajustar sus parámetros. Se calcula sobre una partición apartada o mediante validación cruzada, y guía la elección de modelos e hiperparámetros. Usalo durante el desarrollo. Como tomás decisiones mirándolo muchas veces, termina siendo algo optimista, y por eso conviene reservar un conjunto de prueba para la evaluación final.

**Clases:** [Clase 072 — Curvas de aprendizaje y bias-variance tradeoff](../../classes/parte-1-machine-learning-clasico/072-curvas-de-aprendizaje-bias-variance/README.md)

**Términos asociados:** [Error de entrenamiento](e.md#t-errordeentrenamiento) · [Brecha (*gap*)](b.md#t-brechagap) · [Validación](v.md#t-validacion) · [Hold-out](h.md#t-holdout)

**Fuentes de la clase 072:**

- Géron, A. *Hands-On Machine Learning*, 3ª ed., **cap. 4 — "Learning Curves"** y **cap. 7 — "Bias/Variance Tradeoff"**.
- scikit-learn user guide: [Validation curves: plotting scores to evaluate models](https://scikit-learn.org/1.8/modules/learning_curve.html).
- API: [`sklearn.model_selection.learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html).

<a id="t-errorestandar"></a>

## Error estándar

Cuánto variaría la media si repitieras el muestreo: `s/√n`.

Es cuánto variaría la media muestral si repitieras el muestreo muchas veces; se estima como el desvío de la muestra dividido por la raíz de n. Resume la precisión del promedio y es la unidad en que se mide la diferencia en un test t. También permite construir intervalos de confianza. Disminuye al juntar más datos, pero lentamente, al ritmo de esa raíz.

**Cuidado:** No es el desvío estándar: este describe la dispersión de los datos, no la incertidumbre de la media.

**Clases:** [Clase 176 — Test t (una muestra, dos muestras, pareado)](../../classes/parte-3-estadistica-inferencial/176-test-t-una-muestra-dos-muestras-pareado/README.md)

**Términos asociados:** [Estadístico `t`](e.md#t-estadisticot) · [Media muestral](m.md#t-mediamuestral) · [Error estándar (SE)](e.md#t-errorestandarse) · [Margen de error](m.md#t-margendeerror)

**Fuentes de la clase 176:**

- ISLP, **cap. 13** — *Multiple Testing*, intro al p-value.
- Bruce & Bruce, **cap. 3** — *Statistical Experiments and Significance Testing*.
- Delacre, Lakens & Leys (2017), *Why Psychologists Should by Default Use Welch's t-test*, IRSP.
- Cohen, J. (1988), *Statistical Power Analysis for the Behavioral Sciences* — referencia canónica de effect size.
- [pingouin docs](https://pingouin-stats.org/) — Vallat, R. (2018), *Pingouin: statistics in Python*, JOSS.
- [`scipy.stats.ttest_ind`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ttest_ind.html) — atención a `equal_var` y `alternative`.

<a id="t-errorestandarse"></a>

## Error estándar (SE)

Cuánto variaría el estimador si repitieras el muestreo.

Es el desvío de un estimador a través de repeticiones hipotéticas del muestreo: cuánto cambiaría el resultado solo por azar. Tiene fórmulas para casos como la media o una proporción, y puede aproximarse con bootstrap cuando no las hay. Usalo para expresar precisión y construir intervalos. En los casos habituales disminuye con la raíz del tamaño de muestra. Informalo junto a la estimación.

**Cuidado:** No incluye sesgos de medición o selección, y se subestima si ignorás la dependencia entre datos.

**Clases:** [Clase 182 — Intervalos de confianza](../../classes/parte-3-estadistica-inferencial/182-intervalos-de-confianza/README.md)

**Términos asociados:** [Error estándar](e.md#t-errorestandar) · [Margen de error](m.md#t-margendeerror) · [Estimador](e.md#t-estimador) · [Jackknife](j.md#t-jackknife)

**Fuentes de la clase 182:**

- ISLP, **cap. 5** — *Resampling Methods*.
- Bruce & Bruce, **cap. 2** — *Confidence Intervals*.
- Agresti, A. & Coull, B. (1998), *Approximate is Better than 'Exact' for Interval Estimation of Binomial Proportions*, American Statistician.
- Brown, Cai & DasGupta (2001), *Interval Estimation for a Binomial Proportion*, Statistical Science — review de métodos.
- [`statsmodels.stats.proportion.proportion_confint`](https://www.statsmodels.org/v0.14.6/generated/statsmodels.stats.proportion.proportion_confint.html).
- [`scipy.stats.bootstrap`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bootstrap.html) — API moderna.

<a id="t-errorrateporclase"></a>

## Error rate por clase

`1 - recall_i`. Útil para rankear clases por dificultad. Una clase con 60% recall en un modelo de 95% accuracy global es un problema invisible al accuracy.

Señala qué categorías le cuestan más al modelo aunque el resultado global sea bueno. Para cada clase real calculás la proporción de sus ejemplos que se predijeron mal, es decir uno menos el recall, y las ordenás. Usalo para priorizar recolección de datos o mejoras. No dice con qué se confunden, para eso mirá la matriz, ni considera cuántas alarmas falsas recibe cada clase.

**Clases:** [Clase 068 — Análisis de errores](../../classes/parte-1-machine-learning-clasico/068-analisis-de-errores/README.md)

**Términos asociados:** [Recall](r.md#t-recall) · [Confusion matrix normalizada por fila](c.md#t-confusionmatrixnormalizadaporfila) · [Soporte](s.md#t-soporte) · [Top-k confusiones](t.md#t-topkconfusiones)

**Contenidos asociados:** Confusion matrix cruda vs normalizada por fila; Off-diagonals: qué clase se confunde con cuál; Inspección visual de hard examples; Slice analysis (error por subgrupo); Data-centric AI: cuándo arreglar datos; Error analysis loop

**Fuentes de la clase 068:**

- Géron, *Hands-On ML*, **cap. 3** § "Error Analysis".
- Andrew Ng — [A Chat with Andrew on MLOps: From Model-centric to Data-centric AI](https://www.youtube.com/watch?v=06-AZXmwHjo).
- [scikit-learn — `confusion_matrix` y `ConfusionMatrixDisplay`](https://scikit-learn.org/1.8/modules/model_evaluation.html#confusion-matrix).
- [scikit-learn — `cross_val_predict`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_predict.html).

<a id="t-errortd"></a>

## Error TD (`δ`)

Diferencia entre el objetivo nuevo y lo que estimabas antes.

Es la diferencia entre el objetivo nuevo, formado por la recompensa observada más el valor descontado del siguiente estado, y lo que estimabas antes. Indica en qué dirección y cuánto corregir. Permite aprender paso a paso sin esperar el final del episodio, usando unas estimaciones para mejorar otras. Es el núcleo de TD, Q-learning y muchos métodos actor-critic. Es la señal que mueve las estimaciones.

**Ejemplo:** Si el resultado fue mejor de lo previsto, el error es positivo y la estimación sube.

**Cuidado:** En un estado terminal no se suma valor futuro; un corte por tiempo no es lo mismo.

**Clases:** [Clase 164 — TD Learning, Q-Learning, Deep Q-Networks](../../classes/parte-2-deep-learning/164-td-learning-q-learning-deep-q-networks/README.md)

**Términos asociados:** [`Q(s,a)`](q.md#t-qsa) · [`V(s)`](v.md#t-vs) · [Critic](c.md#t-critic) · [Replay buffer](r.md#t-replaybuffer)

**Fuentes de la clase 164:**

- Géron, **cap. 18** — *Q-Learning* y *Deep Q-Learning*.
- Watkins (1989), *Learning from Delayed Rewards* (PhD thesis).
- Mnih et al. (2015), *Human-level control through deep reinforcement learning*, Nature — DQN paper.
- van Hasselt et al. (2016), *Deep Reinforcement Learning with Double Q-learning*.

<a id="t-errorbar"></a>

## Errorbar

Barra + línea vertical/horizontal indicando incertidumbre (std, IC95%). Sin esto, las barras mienten visualmente.

Agrega a un punto o barra un segmento que comunica variabilidad o incertidumbre. Ayuda a no leer diferencias pequeñas como si fueran seguras. El segmento puede representar desvío estándar, error estándar o intervalo de confianza, que significan cosas distintas, así que tenés que declararlo en el gráfico o su descripción. Se crea con errorbar o con el argumento yerr. Informá también cuántas observaciones hay detrás.

**Ejemplo:** Mostrar la media de cada tratamiento con su intervalo de confianza.

**Cuidado:** Que dos intervalos se solapen no demuestra por sí solo que no haya diferencia.

**Clases:** [Clase 036 — Matplotlib: line, scatter, bar, histogram, boxplot](../../classes/parte-0-prerrequisitos/036-matplotlib-line-scatter-bar-histogram-boxplot/README.md)

**Términos asociados:** [Error estándar](e.md#t-errorestandar) · [Desviación estándar](d.md#t-desviacionestandar) · [Bar / barh](b.md#t-barbarh) · [Margen de error](m.md#t-margendeerror)

**Contenidos asociados:** Line: tendencias y series temporales; Scatter: relación entre dos variables; Bar y barh: categóricas; Histogram: distribución de una continua; Boxplot: distribución resumida + outliers; Errorbar y fill_between

**Fuentes de la clase 036:**

- VanderPlas, **cap. 4** §§ 4.2-4.5.
- [matplotlib gallery](https://matplotlib.org/3.10.8/gallery/index.html)

<a id="t-escalas"></a>

## Escala (`s`)

Cuánto vale, en unidades reales, un salto de 1 entre enteros.

En cuantización, es el número que indica cuánto vale en unidades reales un salto de uno entre enteros. Junto con el zero point permite recuperar el valor aproximado: la escala multiplicada por la diferencia entre el entero y el zero point. Se calcula a partir del rango de los datos que querés representar, observado en los pesos o en datos de calibración.

**Cuidado:** Un valor atípico amplía el rango, agranda la escala y quita precisión al resto.

**Clases:** [Clase 169 — TF Lite (mobile/embedded)](../../classes/parte-2-deep-learning/169-tf-lite-mobile-embedded/README.md)

**Términos asociados:** [Zero point (`z`)](z.md#t-zeropointz) · [Cuantización](c.md#t-cuantizacion) · [Edge](e.md#t-edge)

**Fuentes de la clase 169:**

- Géron, **cap. 19** — *Deploying a Model to a Mobile or Embedded Device*.
- [TensorFlow Lite (LiteRT) docs](https://ai.google.dev/edge/litert).
- [ONNX Runtime Mobile](https://onnxruntime.ai/docs/tutorials/mobile/).
- [CoreML Tools](https://coremltools.readme.io/).

<a id="t-escalalog"></a>

## Escala log

Escala donde distancias iguales significan multiplicar por lo mismo.

Distribuye el eje según órdenes de magnitud: la distancia entre uno y diez es igual a la que hay entre diez y cien. Permite ver juntos valores muy pequeños y muy grandes, y muestra el crecimiento exponencial como una recta cuando se aplica al eje vertical. Se activa con set_xscale o set_yscale. Avisalo en el gráfico para que no se lea como lineal.

**Ejemplo:** Comparar tiempos de ejecución que van de milisegundos a minutos.

**Cuidado:** No admite cero ni negativos en la escala log común; para eso existe symlog.

**Clases:** [Clase 038 — Matplotlib: legends, colorbars, ticks, anotaciones](../../classes/parte-0-prerrequisitos/038-matplotlib-legends-colorbars-ticks-anotaciones/README.md)

**Términos asociados:** [Tick](t.md#t-tick) · [Tick / TickFormatter](t.md#t-ticktickformatter) · [Log-uniforme](l.md#t-loguniforme) · [Log-odds](l.md#t-logodds)

**Contenidos asociados:** Legend con bbox_to_anchor; Colorbar con label y ticks discretos; Tick formatters: percent, scientific, custom; `ax.annotate` con flecha; `axhline` / `axvline` / `axhspan`; Log scale: `ax.set_yscale('log')`

**Fuentes de la clase 038:**

- VanderPlas, **cap. 4** §§ 4.7-4.9.
- [matplotlib text and annotations](https://matplotlib.org/3.10.8/users/explain/text/annotations.html)

<a id="t-escalamel"></a>

## Escala mel

Escala de frecuencias inspirada en cómo oímos.

El oído distingue mejor diferencias entre sonidos graves que entre agudos. La escala mel redistribuye las frecuencias para reflejarlo: da más resolución a las bajas y agrupa más las altas. Aplicada a un espectrograma mediante un banco de filtros, produce el espectrograma mel, más compacto y habitual como entrada de modelos de habla como Whisper. Usá la misma configuración con la que se entrenó el modelo.

**Cuidado:** Es una aproximación a la percepción, y cambiar la cantidad de bandas altera la entrada que espera la red.

**Clases:** [Clase 147 — Whisper: ASR, transcripción, traducción de audio](../../classes/parte-2-deep-learning/147-whisper-asr-audio-transcripcion-traduccion/README.md)

**Términos asociados:** [Espectrograma](e.md#t-espectrograma) · [Frecuencia de muestreo](f.md#t-frecuenciademuestreo) · [ASR](a.md#t-asr)

**Fuentes de la clase 147:**

- Radford et al. (2022), *Robust Speech Recognition via Large-Scale Weak Supervision*, OpenAI.
- [Whisper repo](https://github.com/openai/whisper).
- [Distil-Whisper](https://github.com/huggingface/distil-whisper).
- [Insanely Fast Whisper](https://github.com/Vaibhavs10/insanely-fast-whisper).

<a id="t-escalar"></a>

## Escalar

Un número suelto.

Es un único valor, sin dimensiones, a diferencia de un vector o una matriz. En NumPy, al operar un escalar con un array, se aplica a todos los elementos gracias al broadcasting. También es lo que obtenés al reducir un array completo, como al sumar todo. Reconocer si una operación devuelve un escalar o un array evita errores al encadenar cálculos o usar condiciones.

**Ejemplo:** En `precios * 1.1`, el número 1.1 es el escalar aplicado a cada precio.

**Cuidado:** Confundir un escalar con un array de un solo elemento, que sí tiene dimensiones.

**Clases:** [Clase 017 — NumPy: broadcasting](../../classes/parte-0-prerrequisitos/017-numpy-broadcasting/README.md)

**Términos asociados:** [Broadcasting](b.md#t-broadcasting) · [Array (`ndarray`)](a.md#t-arrayndarray) · [Agregación](a.md#t-agregacion)

**Contenidos asociados:** Las 3 reglas; Vector + matriz; `np.newaxis` / `None`; Caso canónico: centrar/escalar; Outer product sin loop; ValueError común: "operands could not be broadcast together"

**Fuentes de la clase 017:**

- VanderPlas, **cap. 2** § 2.5 *Broadcasting*.
- [NumPy broadcasting docs](https://numpy.org/doc/2.4/user/basics.broadcasting.html)

<a id="t-espaciodebusqueda"></a>

## Espacio de búsqueda

Los valores permitidos.

Es el conjunto de valores que la búsqueda de hiperparámetros tiene permitido probar: rangos, opciones y dependencias. Define dónde se puede encontrar una buena configuración y cuánto cuesta explorarla. En Keras Tuner se declara con el objeto hp. Empezá con rangos razonables, centrados en lo que más influye, como la tasa de aprendizaje, y revisalos si los mejores resultados caen en los bordes.

**Ejemplo:** Podés permitir entre una y tres capas ocultas y elegir la tasa de aprendizaje en escala logarítmica.

**Cuidado:** Un espacio enorme con pocas pruebas queda muy mal explorado.

**Clases:** [Clase 105 — Keras Tuner (+ Optuna, Ray Tune)](../../classes/parte-2-deep-learning/105-keras-tuner/README.md)

**Términos asociados:** [Log-uniforme](l.md#t-loguniforme) · [Successive halving](s.md#t-successivehalving) · [Hyperparameter](h.md#t-hyperparameter) · [Trial](t.md#t-trial)

**Fuentes de la clase 105:**

- Géron, **cap. 10** — *Fine-Tuning Neural Network Hyperparameters*.
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
- Li et al. (2017), *Hyperband*, JMLR.
- Akiba et al. (2019), *Optuna: A Next-Generation Hyperparameter Optimization Framework*, KDD.
- Liaw et al. (2018), *Tune: A Research Platform for Distributed Model Selection and Training*.
- [Keras Tuner docs](https://keras.io/keras_tuner/), [Optuna docs](https://optuna.org/), [Ray Tune docs](https://docs.ray.io/en/releases-2.57.0/tune/index.html).

<a id="t-espectrograma"></a>

## Espectrograma

Energía de cada frecuencia a lo largo del tiempo.

La forma de onda muestra amplitud en el tiempo, pero no deja ver bien qué frecuencias hay. El espectrograma divide el audio en ventanas cortas, calcula la energía de cada frecuencia en cada una y las ordena en una imagen de tiempo contra frecuencia. Es una entrada habitual en modelos de habla. El tamaño de ventana implica un compromiso entre precisión temporal y de frecuencia.

**Cuidado:** Al quedarse con la energía se descarta la fase, así que no se reconstruye el audio de forma directa.

**Clases:** [Clase 147 — Whisper: ASR, transcripción, traducción de audio](../../classes/parte-2-deep-learning/147-whisper-asr-audio-transcripcion-traduccion/README.md)

**Términos asociados:** [Escala mel](e.md#t-escalamel) · [Frecuencia de muestreo](f.md#t-frecuenciademuestreo) · [ASR](a.md#t-asr) · [Chunk](c.md#t-chunk)

**Fuentes de la clase 147:**

- Radford et al. (2022), *Robust Speech Recognition via Large-Scale Weak Supervision*, OpenAI.
- [Whisper repo](https://github.com/openai/whisper).
- [Distil-Whisper](https://github.com/huggingface/distil-whisper).
- [Insanely Fast Whisper](https://github.com/Vaibhavs10/insanely-fast-whisper).

<a id="t-esperadoe"></a>

## Esperado (`E`)

Lo que contarías en promedio si `H₀` fuera cierta.

Es el conteo que verías en promedio en una celda si la hipótesis nula fuera cierta. En un test de independencia se calcula como el total de la fila por el total de la columna, dividido por el total general; en bondad de ajuste, como la proporción teórica por n. La validez de la aproximación chi-cuadrado depende de que estos valores no sean demasiado chicos.

**Cuidado:** Puede tener decimales; con esperados bajos usá Fisher o simulación.

**Clases:** [Clase 178 — Test chi-cuadrado de independencia y bondad de ajuste](../../classes/parte-3-estadistica-inferencial/178-test-chi-cuadrado-de-independencia-y-bondad-de-ajuste/README.md)

**Términos asociados:** [Observado (`O`)](o.md#t-observadoo) · [χ²](simbolos.md#t-χ²) · [Tabla de contingencia](t.md#t-tabladecontingencia)

**Contenidos asociados:** Tablas de contingencia; Estadístico χ² = Σ (O - E)² / E; Grados de libertad `(r-1)·(c-1)`; Supuesto de E ≥ 5 (Cochran); Fisher exact para 2×2 con n chico; Cramér's V; Bondad de ajuste vs independencia

**Fuentes de la clase 178:**

- ISLP, **cap. 4** — *Classification*, parte sobre datos categóricos.
- Bruce & Bruce, **cap. 3** — sección *Chi-Square Test*.
- Cochran, W.G. (1954), *Some Methods for Strengthening the Common χ² Tests*, Biometrics.
- [`scipy.stats.chi2_contingency`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi2_contingency.html) y [`fisher_exact`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisher_exact.html).
- [pingouin.chi2_independence](https://pingouin-stats.org/generated/pingouin.chi2_independence.html) — reporta Cramér's V automáticamente.

<a id="t-esquema"></a>

## Esquema

Descripción de los campos válidos de entrada y salida.

Es el contrato que describe qué campos, tipos y restricciones debe tener un dato. En una API con FastAPI se declara con modelos de Pydantic: valida la entrada antes de que llegue al modelo, informa qué campo falla y documenta el servicio. También da forma a la respuesta. Usalo en toda frontera entre sistemas. Por defecto Pydantic convierte tipos cuando puede; existe un modo estricto para rechazarlo.

**Ejemplo:** Exigir exactamente cuatro medidas positivas para predecir sobre Iris.

**Cuidado:** Valida forma y rangos, no unidades ni significado: una respuesta 200 puede ser absurda.

**Clases:** [Clase 199 — APIs con FastAPI sirviendo modelos](../../classes/parte-4-mlops/199-apis-con-fastapi-sirviendo-modelos/README.md)

**Términos asociados:** [422](simbolos.md#t-422) · [Contrato de la API](c.md#t-contratodelaapi) · [Expectativa](e.md#t-expectativa) · [Schema](s.md#t-schema)

**Contenidos asociados:** ASGI vs WSGI: por qué FastAPI no es Flask; Pydantic v2: validación + serialización; Lifespan: cargar modelo 1 vez; Sync vs async para predict; Batching: `/predict-batch`; Observabilidad: `/health`, `/metrics`, logs estructurados

**Fuentes de la clase 199:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 11**.
- [FastAPI docs](https://fastapi.tiangolo.com/) — *Tutorial* y *Advanced User Guide*.
- [Pydantic v2 migration guide](https://docs.pydantic.dev/2.12/migration/) — qué cambió desde v1.
- [Locust](https://locust.io/) — loadtest distribuido en Python.
- [NVIDIA Triton](https://github.com/triton-inference-server/server) — alternativa para producción seria.

<a id="t-estadisticas"></a>

## Estadísticas

Mínimo, máximo y cantidad de nulos de cada bloque.

En Parquet son metadatos que resumen cada columna dentro de cada bloque: mínimo, máximo y cantidad de nulos. El motor los consulta antes de leer y descarta los bloques que no pueden contener filas que cumplan el filtro, sin descomprimirlos. Son más útiles cuando los datos están ordenados por la columna consultada, porque cada bloque cubre un rango estrecho. Se guardan junto con el archivo.

**Ejemplo:** Si un bloque tiene máximo menor al valor buscado, se saltea.

**Cuidado:** Permiten descartar, no garantizan que el bloque leído contenga coincidencias.

**Clases:** [Clase 214 — Formatos columnares: Parquet, Avro](../../classes/parte-5-ingenieria-de-datos/214-formatos-columnares-parquet-avro/README.md)

**Términos asociados:** [Row group](r.md#t-rowgroup) · [Predicate pushdown](p.md#t-predicatepushdown) · [Parquet](p.md#t-parquet) · [Particionado](p.md#t-particionado)

**Contenidos asociados:** Row vs columnar; Parquet anatomy: file > row group > column chunk > page; Compresión: snappy, zstd, gzip, lz4; Dictionary encoding, RLE; Avro: schema-first, row-based, compact binary; Schema evolution: forward/backward/full compat

**Fuentes de la clase 214:**

- [Parquet docs](https://parquet.apache.org/docs/) — file format spec.
- [Avro spec](https://avro.apache.org/docs/) — schema language.
- [PyArrow Parquet API](https://arrow.apache.org/docs/python/parquet.html).
- [Apache Iceberg](https://iceberg.apache.org/) — table format moderno.
- [*CSV is dead, long live Parquet* (mejor para 2026)](https://wesmckinney.com/blog/apache-arrow-pandas-internals/).

<a id="t-estadisticasdebatchnorm"></a>

## Estadísticas de BatchNorm

Media y varianza acumuladas que se usan en inferencia.

Durante el entrenamiento BatchNorm usa la media y varianza del lote, pero al predecir puede haber un solo ejemplo. Por eso mantiene promedios móviles de esas cantidades y los usa en inferencia. No se aprenden por gradiente, aunque sí cambian en modo entrenamiento. En transfer learning con datos escasos conviene mantener la base en modo inferencia para no reemplazarlas con estimaciones ruidosas.

**Cuidado:** Si validación difiere mucho de entrenamiento sin otra explicación, revisá estos promedios y el modo de la capa.

**Clases:** [Clase 131 — Transfer learning con CNNs preentrenadas](../../classes/parte-2-deep-learning/131-transfer-learning-con-cnns-preentrenadas/README.md)

**Términos asociados:** [Normalizar](n.md#t-normalizar) · [Modo entrenamiento](m.md#t-modoentrenamiento) · [Congelar](c.md#t-congelar) · [Fine-tuning](f.md#t-finetuning)

**Fuentes de la clase 131:**

- Géron, **cap. 14** — *Using Pretrained Models from Keras*.
- Yosinski et al. (2014), *How transferable are features in deep neural networks?*, NeurIPS.
- Cubuk et al. (2020), *RandAugment*.
- [Keras — Image data preprocessing](https://keras.io/api/data_loading/image/).

<a id="t-estadistico"></a>

## Estadístico

Cualquier número calculado con la muestra: media, mediana, AUC.

Es cualquier número calculado a partir de la muestra: media, mediana, correlación o AUC. Como depende de los datos observados, tiene su propia distribución muestral. Cuando no existe una fórmula cómoda para su incertidumbre, el bootstrap lo recalcula en muchas remuestras; en un test de permutación se compara con los valores que toma al simular la hipótesis nula. Anotá cómo se calculó.

**Cuidado:** No confundas el estadístico calculado con el parámetro de la población que querés conocer.

**Clases:** [Clase 183 — Bootstrap y permutation tests](../../classes/parte-3-estadistica-inferencial/183-bootstrap-y-permutation-tests/README.md)

**Términos asociados:** [Estimador](e.md#t-estimador) · [Remuestra](r.md#t-remuestra) · [Jackknife](j.md#t-jackknife) · [Estadístico `t`](e.md#t-estadisticot)

**Fuentes de la clase 183:**

- ISLP, **cap. 5** — *Resampling Methods*.
- Efron, B. & Tibshirani, R. (1993), *An Introduction to the Bootstrap*, Chapman & Hall.
- Efron, B. (1987), *Better Bootstrap Confidence Intervals*, JASA — paper original de BCa.
- DiCiccio & Efron (1996), *Bootstrap Confidence Intervals*, Statistical Science.
- [`scipy.stats.bootstrap`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bootstrap.html) y [`permutation_test`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.permutation_test.html).
- [arch.bootstrap](https://arch.readthedocs.io/en/latest/bootstrap/bootstrap.html) — block bootstrap para series temporales.

<a id="t-estadisticot"></a>

## Estadístico `t`

La diferencia observada medida en errores estándar.

Es la diferencia observada, respecto del valor que propone la hipótesis nula, medida en errores estándar. Un valor grande en módulo indica que la diferencia es grande comparada con el ruido de muestreo. Se contrasta con la distribución t según los grados de libertad para obtener el p-value. Usalo para comparar medias de una muestra, de dos grupos o de datos pareados.

**Cuidado:** Tiende a crecer con el tamaño de muestra: no mide la importancia práctica del efecto.

**Clases:** [Clase 176 — Test t (una muestra, dos muestras, pareado)](../../classes/parte-3-estadistica-inferencial/176-test-t-una-muestra-dos-muestras-pareado/README.md)

**Términos asociados:** [Error estándar](e.md#t-errorestandar) · [p-value](p.md#t-pvalue) · [Grados de libertad (gl)](g.md#t-gradosdelibertadgl) · [`H₀`](h.md#t-h)

**Fuentes de la clase 176:**

- ISLP, **cap. 13** — *Multiple Testing*, intro al p-value.
- Bruce & Bruce, **cap. 3** — *Statistical Experiments and Significance Testing*.
- Delacre, Lakens & Leys (2017), *Why Psychologists Should by Default Use Welch's t-test*, IRSP.
- Cohen, J. (1988), *Statistical Power Analysis for the Behavioral Sciences* — referencia canónica de effect size.
- [pingouin docs](https://pingouin-stats.org/) — Vallat, R. (2018), *Pingouin: statistics in Python*, JOSS.
- [`scipy.stats.ttest_ind`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ttest_ind.html) — atención a `equal_var` y `alternative`.

<a id="t-estados"></a>

## Estado (`s`)

Lo que el agente observa antes de decidir.

Es la información que el agente observa antes de decidir. En un MDP se supone que el estado es suficiente: conocido el presente, la historia no agrega nada para predecir lo que sigue. Si falta algo, como la velocidad cuando solo ves la posición, la suposición se rompe y conviene incorporarlo o apilar observaciones. Definirlo bien es una de las decisiones principales del modelado.

**Cuidado:** La observación disponible no siempre equivale al estado completo del entorno.

**Clases:** [Clase 162 — Policy gradients](../../classes/parte-2-deep-learning/162-policy-gradients/README.md)

**Términos asociados:** [Policy (`π`)](p.md#t-policy) · [MDP](m.md#t-mdp) · [`V(s)`](v.md#t-vs) · [Observación](o.md#t-observacion)

**Fuentes de la clase 162:**

- Géron, **cap. 18** — *Policy Gradients*.
- Williams (1992), *Simple Statistical Gradient-Following Algorithms (REINFORCE)*.
- Sutton & Barto (2018), cap. 13.

<a id="t-estadodeloptimizador"></a>

## Estado del optimizador

La memoria acumulada, por ejemplo los momentos de Adam.

Es la memoria que el optimizador acumula mientras entrena, como el momento o los promedios de gradientes cuadrados de Adam, junto con el número de paso. Determina cómo serán las próximas actualizaciones. Importa al reanudar: si cargás solo los pesos, esa memoria empieza de cero y la trayectoria puede cambiar bruscamente. Guardalo en tus checkpoints cuando pienses continuar el entrenamiento; para solo predecir no hace falta.

**Cuidado:** Ocupa espacio adicional y puede ser incompatible si cambiás de optimizador o de parámetros.

**Clases:** [Clase 104 — Callbacks, TensorBoard, guardar/restaurar modelos](../../classes/parte-2-deep-learning/104-callbacks-tensorboard-guardar-restaurar-modelos/README.md) · [Clase 114 — Optimizadores modernos: Lion, Sophia, Schedule-Free](../../classes/parte-2-deep-learning/114-optimizadores-modernos-lion-sophia/README.md)

**Términos asociados:** [Checkpoint](c.md#t-checkpoint) · [Optimizador](o.md#t-optimizador) · [Momento](m.md#t-momento) · [Paso adaptativo](p.md#t-pasoadaptativo)

**Fuentes de la clase 104:**

- Géron, **cap. 10** — *Using Callbacks* y *Using TensorBoard*.
- [Keras callbacks](https://keras.io/api/callbacks/).
- [TensorBoard quickstart](https://www.tensorflow.org/tensorboard/get_started).

<a id="t-estadooculto"></a>

## Estado oculto

Vector con el que la red resume lo leído hasta una posición.

Es el vector con el que una red representa lo que sabe hasta cierta posición. En modelos recurrentes se actualiza paso a paso; en un encoder-decoder, los estados del encoder son lo que la atención consulta para decidir en qué partes de la entrada fijarse. No tiene un significado directo componente por componente: sus valores se aprenden para ser útiles a la tarea.

**Cuidado:** Usar solo el último estado como resumen de una entrada larga es una limitación conocida.

**Clases:** [Clase 142 — Mecanismos de atención](../../classes/parte-2-deep-learning/142-mecanismos-de-atencion/README.md)

**Términos asociados:** [Estado oculto (`h_t`)](e.md#t-estadoocultoht) · [Encoder](e.md#t-encoder) · [Query (`Q`)](q.md#t-queryq) · [Embedding](e.md#t-embedding)

**Fuentes de la clase 142:**

- Géron, **cap. 16** — *Attention Mechanisms*.
- Bahdanau, Cho & Bengio (2015), *Neural Machine Translation by Jointly Learning to Align and Translate*, ICLR.
- Luong, Pham & Manning (2015), *Effective Approaches to Attention-based Neural Machine Translation*, EMNLP.
- Vaswani et al. (2017), *Attention Is All You Need*, NeurIPS — paper del Transformer.

<a id="t-estadoocultoht"></a>

## Estado oculto (`h_t`)

Vector de números que resume lo visto hasta el paso `t`.

Una red recurrente necesita recordar lo anterior sin guardar toda la historia. El estado oculto h_t es un vector que se calcula combinando la entrada del paso actual con el estado anterior, mediante pesos que se aprenden. Resume lo visto hasta t y se usa para predecir o para alimentar el paso siguiente. Su tamaño define cuánta información puede conservar. En redes simples, las dependencias lejanas tienden a perderse.

**Cuidado:** Tiene capacidad limitada: no es una copia fiel de todo el pasado.

**Clases:** [Clase 135 — RNNs: neuronas recurrentes, BPTT](../../classes/parte-2-deep-learning/135-rnns-neuronas-recurrentes-bptt/README.md)

**Términos asociados:** [Pesos compartidos](p.md#t-pesoscompartidos) · [BPTT](b.md#t-bptt) · [Hidden state (`h_t`)](h.md#t-hiddenstateht) · [Cell state (`c_t`)](c.md#t-cellstatect) · [Timestep (`t`)](t.md#t-timestept)

**Fuentes de la clase 135:**

- Géron, **cap. 15** — *Recurrent Neural Networks*.
- Pascanu et al. (2013), *On the difficulty of training RNNs*.
- [Keras RNN guide](https://keras.io/guides/working_with_rnns/).

<a id="t-estandarizar"></a>

## Estandarizar

Restar la media y dividir por la desviación estándar.

Pone variables de distintas unidades en una escala comparable. Al restar la media quedan centradas en cero y al dividir por la desviación estándar se expresan en cantidad de desviaciones. Muchos modelos basados en distancias o gradientes lo agradecen. No convierte la distribución en normal. En aprendizaje automático, calculá media y desviación solo con entrenamiento y aplicalas igual al resto.

**Ejemplo:** `(X - X.mean(axis=0)) / X.std(axis=0)` estandariza cada columna.

**Cuidado:** Una columna constante tiene desviación cero y produce valores inválidos.

**Clases:** [Clase 017 — NumPy: broadcasting](../../classes/parte-0-prerrequisitos/017-numpy-broadcasting/README.md)

**Términos asociados:** [Desviación estándar](d.md#t-desviacionestandar) · [Broadcasting](b.md#t-broadcasting) · [Agregación](a.md#t-agregacion)

**Contenidos asociados:** Las 3 reglas; Vector + matriz; `np.newaxis` / `None`; Caso canónico: centrar/escalar; Outer product sin loop; ValueError común: "operands could not be broadcast together"

**Fuentes de la clase 017:**

- VanderPlas, **cap. 2** § 2.5 *Broadcasting*.
- [NumPy broadcasting docs](https://numpy.org/doc/2.4/user/basics.broadcasting.html)

<a id="t-estimador"></a>

## Estimador

La cuenta que hacés con la muestra, como la media `x̄`.

Es la regla de cálculo que aplicás a la muestra para aproximar una cantidad desconocida de la población, como la media muestral para la media poblacional. El número que obtenés es la estimación. Al cambiar la muestra cambia el resultado, así que importan su sesgo y su varianza. Acompañalo con un error estándar o un intervalo. Compará alternativas por cuánto se equivocan en promedio, por ejemplo con simulaciones.

**Cuidado:** Un estimador preciso sobre datos mal muestreados puede estar firmemente equivocado.

**Clases:** [Clase 182 — Intervalos de confianza](../../classes/parte-3-estadistica-inferencial/182-intervalos-de-confianza/README.md)

**Términos asociados:** [Media muestral](m.md#t-mediamuestral) · [Error estándar (SE)](e.md#t-errorestandarse) · [Estadístico](e.md#t-estadistico) · [Cobertura](c.md#t-cobertura)

**Fuentes de la clase 182:**

- ISLP, **cap. 5** — *Resampling Methods*.
- Bruce & Bruce, **cap. 2** — *Confidence Intervals*.
- Agresti, A. & Coull, B. (1998), *Approximate is Better than 'Exact' for Interval Estimation of Binomial Proportions*, American Statistician.
- Brown, Cai & DasGupta (2001), *Interval Estimation for a Binomial Proportion*, Statistical Science — review de métodos.
- [`statsmodels.stats.proportion.proportion_confint`](https://www.statsmodels.org/v0.14.6/generated/statsmodels.stats.proportion.proportion_confint.html).
- [`scipy.stats.bootstrap`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bootstrap.html) — API moderna.

<a id="t-estratificar"></a>

## Estratificar

Separar conservando las proporciones de un grupo.

Es repartir los datos manteniendo en cada parte la proporción de cierto grupo. Sirve para que entrenamiento y evaluación se parezcan en lo que importa, especialmente con clases poco frecuentes o muestras chicas. En scikit-learn usás el parámetro `stratify` o `StratifiedKFold`. Elegí la variable según lo que más afecte al resultado. Si es numérica continua, primero armá tramos con una cantidad razonable de casos.

**Ejemplo:** `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`

**Cuidado:** Estratificar no corrige una muestra que ya representa mal a la población.

**Clases:** [Clase 054 — Proyecto end-to-end: visión, datos, exploración, preparación](../../classes/parte-1-machine-learning-clasico/054-proyecto-end-to-end-vision-datos-exploracion-preparacion/README.md)

**Términos asociados:** [Stratified split](s.md#t-stratifiedsplit) · [Sampling bias](s.md#t-samplingbias) · [Fold](f.md#t-fold)

**Contenidos asociados:** Framing del problema; EDA: describe, hist, corr, geo plot; Stratified split por income bucket; Limpieza: NaN, outliers, tipos; Encoding categórico (`OneHotEncoder`, `OrdinalEncoder`); Scaling (`StandardScaler`, `MinMaxScaler`); Pipelines + `ColumnTransformer`

**Fuentes de la clase 054:**

- Géron, **cap. 2** — *End-to-End Machine Learning Project* (California Housing).
- [sklearn — `Pipeline` y `ColumnTransformer`](https://scikit-learn.org/1.8/modules/compose.html)
- [sklearn — `impute` (`SimpleImputer`, `KNNImputer`, `IterativeImputer`)](https://scikit-learn.org/1.8/modules/impute.html)
- [sklearn — `TargetEncoder`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.TargetEncoder.html)
- [`category_encoders` docs](https://contrib.scikit-learn.org/category_encoders/)
- Rubin, D. B. (1976). *Inference and missing data*. Biometrika.

<a id="t-etiqueta"></a>

## Etiqueta

Nombre que identifica una fila o una columna.

Es el nombre con el que pandas reconoce una fila o columna, independientemente de dónde esté ubicada. Si reordenás o filtrás la tabla, la etiqueta viaja con su dato, y por eso es una referencia más estable que la posición. Se usa con loc y es la base de la alineación entre objetos. En web scraping la misma palabra suele aludir a un tag HTML, que es otra cosa.

**Ejemplo:** Después de ordenar por precio, la fila con etiqueta 3 sigue siendo el mismo producto aunque ahora aparezca primera.

**Cuidado:** No la confundas con la etiqueta de aprendizaje supervisado, que es la variable que un modelo intenta predecir.

**Clases:** [Clase 022 — Pandas: Series y DataFrame](../../classes/parte-0-prerrequisitos/022-pandas-series-y-dataframe/README.md) · [Clase 023 — Pandas: indexación (loc, iloc, at, iat)](../../classes/parte-0-prerrequisitos/023-pandas-indexacion-loc-iloc-at-iat/README.md) · [Clase 048 — Web scraping con BeautifulSoup](../../classes/parte-0-prerrequisitos/048-web-scraping-con-beautifulsoup/README.md)

**Términos asociados:** [`Index`](i.md#t-index) · [`.loc[fila, col]`](simbolos.md#t-locfilacol) · [Posición](p.md#t-posicion) · [Etiqueta (`y`)](e.md#t-etiquetay)

**Contenidos asociados:** Series = ndarray + index; DataFrame = dict de Series alineadas; Construcción desde 5 fuentes; `.loc` vs `.iloc` vs `[]`; Index labels vs posición; `info` y `describe` como first-look

**Fuentes de la clase 022:**

- VanderPlas, **cap. 3** §§ 3.1, 3.2.
- [pandas user guide — DataFrame](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/dsintro.html)
- [Palmer Penguins](https://github.com/allisonhorst/palmerpenguins)
- [Polars user guide](https://docs.pola.rs/)

<a id="t-etiquetay"></a>

## Etiqueta (`y`)

La respuesta que querés predecir.

Es el valor que querés que el modelo aprenda a predecir, también llamado objetivo o target. En aprendizaje supervisado acompaña a cada ejemplo de entrenamiento. Definirla bien es una decisión del problema: qué cuenta como positivo, en qué plazo y medido cómo. Una definición ambigua o sesgada arrastra el error a todo lo demás, y por eso también aparece al analizar el sesgo algorítmico.

**Ejemplo:** Si un cliente canceló o no dentro de un plazo definido.

**Cuidado:** Una etiqueta que refleja decisiones humanas pasadas, como arrestos o contrataciones, puede no medir lo que creés.

**Clases:** [Clase 050 — Panorama del ML: tipos, batch vs online, instance vs model-based](../../classes/parte-1-machine-learning-clasico/050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md) · [Clase 223 — Tipos de sesgo algorítmico y orígenes](../../classes/parte-7-etica-fairness-privacidad/223-tipos-de-sesgo-algoritmico-y-origenes/README.md)

**Términos asociados:** [Feature (`X`)](f.md#t-featurex) · [Aprendizaje supervisado](a.md#t-aprendizajesupervisado) · [Leakage](l.md#t-leakage)

**Contenidos asociados:** Qué es ML (Samuel 1959, Mitchell 1997); Aprendizaje supervisado; Aprendizaje no supervisado; Semi-supervisado y auto-supervisado; Aprendizaje por refuerzo; Batch vs online learning; Instance-based vs model-based

**Fuentes de la clase 050:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed., O'Reilly, 2022), **cap. 1** — *The Machine Learning Landscape*.
- [scikit-learn User Guide — Supervised learning](https://scikit-learn.org/1.8/supervised_learning.html)
- [scikit-learn User Guide — Unsupervised learning](https://scikit-learn.org/1.8/unsupervised_learning.html)
- [scikit-learn — Scaling strategies (out-of-core)](https://scikit-learn.org/1.8/computing/scaling_strategies.html) — base teórica de `partial_fit`.
- Mitchell, T. *Machine Learning* (McGraw-Hill, 1997) — definición clásica de aprendizaje (T, P, E).
- [Distill — *A visual exploration of Gaussian Processes*](https://distill.pub/2019/visual-exploration-gaussian-processes/) — bonus para entender model-based no paramétrico.

<a id="t-etiquetaosalida"></a>

## Etiqueta o salida

Cada pregunta que se responde; una columna de `y`.

Aclara qué es cada cosa que el modelo debe responder. En problemas con varias respuestas, la matriz objetivo tiene una fila por muestra y una columna por pregunta; cada columna es una etiqueta o salida. Distinguilo de las clases, que son los valores posibles dentro de una columna. Identificar bien esa estructura te permite elegir entre clasificación multiclase, multilabel o multioutput y calcular las métricas correctas.

**Clases:** [Clase 067 — Clasificación multiclase, multilabel, multioutput](../../classes/parte-1-machine-learning-clasico/067-clasificacion-multiclase-multilabel-multioutput/README.md)

**Términos asociados:** [Clasificación multilabel](c.md#t-clasificacionmultilabel) · [Clasificación multioutput](c.md#t-clasificacionmultioutput) · [Etiqueta (`y`)](e.md#t-etiquetay)

**Contenidos asociados:** Multiclase: definición y clasificadores nativos; `OneVsRestClassifier` (OvR); `OneVsOneClassifier` (OvO); Multilabel: `y` es matriz binaria K-dim; Métricas multilabel: hamming loss, macro/micro F1; Multioutput: `MultiOutputClassifier` / `MultiOutputRegressor`

**Fuentes de la clase 067:**

- Géron, **cap. 3** § *Multiclass / Multilabel / Multioutput Classification*.
- [sklearn — Multiclass and multioutput algorithms](https://scikit-learn.org/1.8/modules/multiclass.html)
- [sklearn — `MultiOutputClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.multioutput.MultiOutputClassifier.html)
- [sklearn — Métricas de clasificación (`hamming_loss`, `f1_score`)](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)

<a id="t-etiquetayolo"></a>

## Etiqueta YOLO

Una línea por objeto: clase y caja normalizada.

Es el formato de anotación que espera el entrenamiento de detección: un archivo de texto por imagen, con una línea por objeto que indica el índice de clase y la caja como centro, ancho y alto. Las coordenadas van normalizadas por el tamaño de la imagen, entre cero y uno. El orden de las clases debe coincidir con la lista de nombres del archivo de configuración del dataset.

**Ejemplo:** Una línea contiene la clase seguida de centro horizontal, centro vertical, ancho y alto.

**Cuidado:** Escribir píxeles absolutos en lugar de valores normalizados es un error frecuente.

**Clases:** [Clase 134 — YOLOv11 práctico: detección, segmentación, pose, tracking](../../classes/parte-2-deep-learning/134-yolov11-deteccion-segmentacion-practica/README.md)

**Términos asociados:** [Bounding box](b.md#t-boundingbox) · [YOLO11](y.md#t-yolo11) · [`imgsz`](i.md#t-imgsz) · [Schema](s.md#t-schema)

**Fuentes de la clase 134:**

- [Ultralytics YOLOv11](https://docs.ultralytics.com/).
- Redmon et al. (2016), *You Only Look Once* — paper original.
- [Roboflow Universe](https://universe.roboflow.com/) — datasets pre-anotados.

<a id="t-eval"></a>

## `eval`

Calcula una expresión escrita como texto.

Calcula una fórmula escrita en texto sobre las columnas de una tabla. Puede devolver una Series o crear una columna si la cadena incluye una asignación. Resulta práctico para cálculos aritméticos largos y legibles. Para lógica con métodos complejos o funciones propias, el código Python habitual es más claro y flexible. Sirve para expresar el cálculo con los nombres de columna, sin repetir la variable de la tabla.

**Ejemplo:** Calcular un margen restando la columna de costo a la de ingreso.

**Cuidado:** El eval incorporado de Python ejecuta código arbitrario y es peligroso con entradas externas; no los mezcles.

**Clases:** [Clase 032 — Pandas: eval y query](../../classes/parte-0-prerrequisitos/032-pandas-eval-y-query/README.md)

**Términos asociados:** [`df.eval()`](d.md#t-dfeval) · [Expresión](e.md#t-expresion) · [`numexpr`](n.md#t-numexpr)

**Contenidos asociados:** `df.query` — sintaxis tipo SQL; `df.eval` — expresiones aritméticas; Variables locales con `@`; `numexpr` para speedup; Trade-off: legibilidad vs introspección IDE

**Fuentes de la clase 032:**

- VanderPlas, **cap. 3** § 3.13.
- [pandas eval/query docs](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/enhancingperf.html)
- [`numexpr` project](https://numexpr.readthedocs.io/)

<a id="t-evaluacionperezosa"></a>

## Evaluación perezosa

Nada se calcula hasta que alguien pide el siguiente elemento.

Permite trabajar con datos que no entran en memoria. Al definir las transformaciones no se ejecuta nada: solo se describe la receta. Los elementos se leen y procesan cuando el consumidor los pide, uno o un lote por vez. Además, la librería puede ver la cadena completa y organizarla mejor. Aparece en tf.data, en los generadores de Python y en motores de dataframes como Polars.

**Cuidado:** Los errores pueden aparecer recién al iterar y no en la línea donde definiste la transformación.

**Clases:** [Clase 124 — tf.data API](../../classes/parte-2-deep-learning/124-tf-data-api/README.md)

**Términos asociados:** [Lazy](l.md#t-lazy) · [Pipeline de datos](p.md#t-pipelinededatos) · [Generador](g.md#t-generador) · [Perezoso](p.md#t-perezoso)

**Fuentes de la clase 124:**

- Géron, **cap. 13** — *The Data API*.
- [TF — tf.data: Build TensorFlow input pipelines](https://www.tensorflow.org/guide/data).
- [TF — Better performance with the tf.data API](https://www.tensorflow.org/guide/data_performance).

<a id="t-evaluation"></a>

## Evaluation

Fase 5. ¿El modelo cumple los **business success criteria** definidos en fase 1? No solo accuracy — costo del falso positivo, latencia, fairness, interpretabilidad. Entregable: decisión go/no-go.

Responde si el modelo sirve para lo que se pidió, más allá de su puntaje técnico. Revisás los criterios de éxito del negocio, el costo de cada tipo de error, la latencia, el trato a distintos grupos, la interpretabilidad y si quedó algo sin revisar en el proceso. Termina en una decisión de avanzar, iterar o abandonar. Hacela con quienes asumirán las consecuencias, antes de desplegar.

**Clases:** [Clase 061 — CRISP-DM como framework metodológico](../../classes/parte-1-machine-learning-clasico/061-crisp-dm-como-framework-metodologico/README.md)

**Términos asociados:** [Business success criteria](b.md#t-businesssuccesscriteria) · [Modeling](m.md#t-modeling) · [Iteración](i.md#t-iteracion) · [Criterio de éxito de negocio](c.md#t-criteriodeexitodenegocio)

**Contenidos asociados:** Business Understanding; Data Understanding; Data Preparation; Modeling; Evaluation; Deployment; Iteración + comparación TDSP / ML lifecycle

**Fuentes de la clase 061:**

- [CRISP-DM 1.0 step-by-step data mining guide](https://www.kde.cs.uni-kassel.de/wp-content/uploads/lehre/ws2012-13/kdd/files/CRISPWP-0800.pdf)
- Géron, **cap. 2** *End-to-End Machine Learning Project*.
- [Microsoft Team Data Science Process (TDSP)](https://learn.microsoft.com/en-us/azure/architecture/data-science-process/overview)
- [Google ML Lifecycle / MLOps levels](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)

<a id="t-eventloop"></a>

## Event loop

El coordinador que decide qué coroutine avanza.

Es el mecanismo de `asyncio` que lleva la cuenta de las tareas y decide cuál continúa. Cuando una llega a un `await` que todavía no está listo, el loop pasa a otra, y la reanuda cuando su operación termina. Así un único hilo atiende muchas esperas. En un script lo iniciás con `asyncio.run`. En Jupyter ya hay uno funcionando, por lo que se usa `await` directamente.

**Ejemplo:** `asyncio.run(main())`

**Cuidado:** Llamar a `asyncio.run` desde un loop activo lanza un error; y un cálculo largo bloquea a todas las tareas.

**Clases:** [Clase 049 — async / httpx / aiohttp para data scientists](../../classes/parte-0-prerrequisitos/049-async-httpx-aiohttp-para-data-scientists/README.md)

**Términos asociados:** [Coroutine](c.md#t-coroutine) · [`await`](a.md#t-await) · [Concurrencia](c.md#t-concurrencia)

**Fuentes de la clase 049:**

- [httpx docs](https://www.python-httpx.org/)
- [asyncio docs](https://docs.python.org/3.12/library/asyncio.html)
- [aiohttp docs](https://docs.aiohttp.org/)
- Beazley, D. *Python Concurrency from the Ground Up* (PyCon 2015).
- [tenacity](https://tenacity.readthedocs.io/) para retries.

<a id="t-eventstudy"></a>

## Event study

El efecto estimado período por período.

Es un análisis que estima el efecto período por período alrededor del momento del tratamiento, respecto de un período de referencia. Muestra si el efecto aparece de inmediato, crece o se apaga, y si ya había diferencias antes. Usalo junto con difference-in-differences. Coeficientes previos cercanos a cero hacen más creíble el supuesto de tendencias paralelas. Acompañá el gráfico con los intervalos de cada período.

**Cuidado:** No ver pre-tendencias puede deberse a poco poder, y la adopción escalonada exige métodos apropiados.

**Clases:** [Clase 190 — Uplift modeling, DiD (difference-in-differences)](../../classes/parte-3-estadistica-inferencial/190-uplift-modeling-did-difference-in-differences/README.md)

**Términos asociados:** [DiD](d.md#t-did) · [Parallel trends](p.md#t-paralleltrends) · [Contrafactual](c.md#t-contrafactual)

**Fuentes de la clase 190:**

- Angrist & Pischke (2009), *Mostly Harmless Econometrics*, cap. 5 (DiD).
- Künzel, Sekhon, Bickel & Yu (2019), *Metalearners for estimating heterogeneous treatment effects using ML*, PNAS.
- Abadie, Diamond & Hainmueller (2010), *Synthetic Control Methods*, JASA.
- Callaway & Sant'Anna (2021), *Difference-in-Differences with Multiple Time Periods*, J. of Econometrics.
- Gutierrez & Gerardy (2017), *Causal Inference and Uplift Modeling*, JMLR Workshop.
- [econml](https://econml.azurewebsites.net/), [causalml](https://github.com/uber/causalml) (Uber), [pysyncon](https://github.com/sdfordham/pysyncon), [SparseSC](https://github.com/microsoft/SparseSC).

<a id="t-evento"></a>

## Evento

Un hecho con hora: «el usuario 7 hizo clic».

Es el registro de algo que ocurrió en un momento dado, con los datos necesarios para entenderlo. En streaming se publican a medida que suceden y los consumidores reaccionan en segundos. Conviene distinguir la hora en que ocurrió de la hora en que llegó, porque pueden venir desordenados o tarde. Incluí un identificador único para poder descartar duplicados. Es la unidad básica del flujo.

**Ejemplo:** Un usuario hizo clic en un producto a determinada hora.

**Cuidado:** Dos eventos distintos pueden compartir usuario y hora: no uses eso como identificador.

**Clases:** [Clase 213 — Streaming intro: Kafka, Kinesis](../../classes/parte-5-ingenieria-de-datos/213-streaming-intro-kafka-kinesis/README.md)

**Términos asociados:** [Topic y partición](t.md#t-topicyparticion) · [Offset](o.md#t-offset) · [Idempotente](i.md#t-idempotente)

**Contenidos asociados:** Batch vs streaming — el espectro real; Kafka model: topic, partition, offset; Producer: keys, acks, idempotence; Consumer groups + rebalancing; Delivery semantics: at-most/at-least/exactly-once; Kinesis comparison

**Fuentes de la clase 213:**

- Narkhede, Shapira, Palino *Kafka: The Definitive Guide* (O'Reilly, 2ª ed., 2021).
- [Kafka docs](https://kafka.apache.org/documentation/) — *Quickstart*, *Producer/Consumer configs*.
- [Confluent Cloud free tier](https://www.confluent.io/confluent-cloud/tryfree/).
- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 7**.
- [Awesome Kafka](https://github.com/monksy/awesome-kafka).

<a id="t-evidencia"></a>

## Evidencia

Algo que el lector puede verificar: código, métrica, enlace.

Es todo lo que permite a quien lee comprobar una afirmación en vez de creerla: código que corre, métricas con baseline y forma de evaluación, enlaces que responden o una demo. En un portafolio distingue un trabajo real de una lista de tecnologías. Conviene generar las cifras desde el código para que no se desactualicen y declarar también las limitaciones.

**Ejemplo:** Informar la métrica del modelo junto a la del baseline y el comando que las produce.

**Cuidado:** Un control automático verifica secciones y enlaces locales, no que el argumento sea bueno.

**Clases:** [Clase 232 — Portafolio público en GitHub Pages y presentación](../../classes/parte-8-capstones/232-portafolio-publico-en-github-pages-y-presentacion/README.md)

**Términos asociados:** [Portafolio](p.md#t-portafolio) · [Baseline](b.md#t-baseline) · [Demo](d.md#t-demo) · [Manifiesto](m.md#t-manifiesto)

**Contenidos asociados:** **README pulido** por proyecto; **Demos hosted** (Streamlit/HF Spaces); **Blog técnico** (1 post por capstone); **Presentación (deck 10-15 slides)**; **Video demo (2-3 min)**; **CV técnico (1 página)**

**Fuentes de la clase 232:**

- Chip Huyen, *How to build a data science portfolio* — [huyenchip.com](https://huyenchip.com/).
- Eugene Yan, *What I learned from looking at 200 ML portfolios* — [eugeneyan.com](https://eugeneyan.com/).
- [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) — documentación oficial.
- [Quarto](https://quarto.org/) — sitio oficial, especialmente *Websites* y *Blogs*.
- [HuggingFace Spaces](https://huggingface.co/spaces) — hosting gratis para demos.
- Mitchell, M. et al. *Model Cards for Model Reporting* (FAT* 2019) — [arxiv:1810.03993](https://arxiv.org/abs/1810.03993).

<a id="t-excepcion"></a>

## Excepción

Objeto que se 'lanza' (`raise`) cuando algo anómalo ocurre. Sube por el stack hasta que un `except` lo captura, o termina el programa. Todas heredan de `BaseException`; las que debes capturar heredan de `Exception`.

Separa el camino normal del manejo de problemas, sin tener que devolver códigos de error y revisarlos a cada paso. Cuando algo no puede continuar, se lanza un objeto que describe el fallo; Python va saliendo de las funciones hasta encontrar quien sepa tratarlo. Si nadie lo hace, el programa termina mostrando el traceback. Usalas para situaciones que impiden cumplir la tarea, y capturá solo donde puedas hacer algo útil.

**Ejemplo:** Convertir `"abc"` con `int` lanza `ValueError`.

**Cuidado:** Ocultar la excepción sin registrar nada: el error sigue, pero ya no lo ves.

**Clases:** [Clase 009 — Manejo de excepciones y context managers](../../classes/parte-0-prerrequisitos/009-manejo-de-excepciones-y-context-managers/README.md)

**Términos asociados:** [Lanzar (`raise`)](l.md#t-lanzarraise) · [Capturar (`except`)](c.md#t-capturarexcept) · [Traceback](t.md#t-traceback) · [Jerarquía de excepciones](j.md#t-jerarquiadeexcepciones)

**Contenidos asociados:** Jerarquía de excepciones built-in; `try/except/else/finally`; Capturar específico, no genérico; Excepciones propias; Context managers: protocolo `__enter__`/`__exit__`; `@contextmanager` de `contextlib`

**Fuentes de la clase 009:**

- [Python Tutorial — Errors and Exceptions](https://docs.python.org/3.12/tutorial/errors.html)
- Ramalho, *Fluent Python* 2e — cap. 18 *Context Managers and else Blocks*.
- [`contextlib` docs](https://docs.python.org/3.12/library/contextlib.html)

<a id="t-excepcionpropiacustom"></a>

## Excepción propia (custom)

Subclase de `Exception` (o subclase específica). Permite tipificar errores de tu dominio (`class DatasetCorruptoError(Exception): ...`) en vez de strings. El caller puede `except DatasetCorruptoError` con precisión.

Le da nombre propio a un problema de tu dominio para que quien llama pueda distinguirlo de errores genéricos. Se define como una clase que hereda de `Exception` u otra más específica, y puede guardar datos útiles sobre el fallo. Creala cuando alguien vaya a reaccionar distinto ante ese caso. Si una excepción incorporada ya lo describe bien, usala. Al convertir un error en el tuyo, `raise ... from` conserva la causa.

**Ejemplo:** `class EsquemaInvalidoError(ValueError)` señala que un archivo no trae las columnas esperadas.

**Cuidado:** Crear muchas clases que nadie captura de forma distinta.

**Clases:** [Clase 009 — Manejo de excepciones y context managers](../../classes/parte-0-prerrequisitos/009-manejo-de-excepciones-y-context-managers/README.md)

**Términos asociados:** [Excepción](e.md#t-excepcion) · [Jerarquía de excepciones](j.md#t-jerarquiadeexcepciones) · [Lanzar (`raise`)](l.md#t-lanzarraise) · [Clase](c.md#t-clase)

**Contenidos asociados:** Jerarquía de excepciones built-in; `try/except/else/finally`; Capturar específico, no genérico; Excepciones propias; Context managers: protocolo `__enter__`/`__exit__`; `@contextmanager` de `contextlib`

**Fuentes de la clase 009:**

- [Python Tutorial — Errors and Exceptions](https://docs.python.org/3.12/tutorial/errors.html)
- Ramalho, *Fluent Python* 2e — cap. 18 *Context Managers and else Blocks*.
- [`contextlib` docs](https://docs.python.org/3.12/library/contextlib.html)

<a id="t-executionprovider"></a>

## Execution provider

Componente que ejecuta operaciones en un hardware concreto.

Es el componente de ONNX Runtime que ejecuta operaciones en un hardware o librería concretos, como CPU, CUDA o TensorRT. Indicás una lista por prioridad y el runtime asigna cada parte del grafo al primero que pueda ejecutarla, dejando el resto para los siguientes. Esto permite usar el mismo modelo en máquinas distintas. Elegilo según el equipo de destino. Después confirmá cuál quedó activo.

**Cuidado:** Las operaciones no soportadas caen a otro provider y las copias entre dispositivos pueden anular la ganancia.

**Clases:** [Clase 167 — ONNX y ONNX Runtime: portabilidad e inference optimizada](../../classes/parte-2-deep-learning/167-onnx-onnx-runtime-portabilidad/README.md)

**Términos asociados:** [ONNX Runtime](o.md#t-onnxruntime) · [ONNX](o.md#t-onnx) · [GPU](g.md#t-gpu)

**Fuentes de la clase 167:**

- [ONNX](https://onnx.ai/).
- [ONNX Runtime](https://onnxruntime.ai/).
- [ONNX Runtime Mobile](https://onnxruntime.ai/docs/tutorials/mobile/).
- [ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai).

<a id="t-exemplar"></a>

## Exemplar

Fila real elegida como representante de su grupo.

Un exemplar es una observación real elegida para representar a su grupo. A diferencia de un centroide, que es un promedio y puede no existir, el exemplar se puede mostrar y examinar tal cual. Affinity Propagation los descubre mediante el intercambio de mensajes y asigna los demás puntos a ellos. Es útil para resumir colecciones, por ejemplo eligiendo documentos o imágenes típicas, y para explicar cada grupo con un caso concreto.

**Ejemplo:** En un conjunto de reseñas, el exemplar de un grupo es una reseña concreta que lo representa.

**Cuidado:** Un representante no muestra toda la variedad interna de su grupo.

**Clases:** [Clase 097 — Agglomerative, BIRCH, Mean Shift, Affinity Propagation, Spectral](../../classes/parte-1-machine-learning-clasico/097-clustering-agglomerative-birch-mean-shift-affinity-propagation-spectra/README.md)

**Términos asociados:** [Affinity Propagation](a.md#t-affinitypropagation) · [Centroide](c.md#t-centroide) · [Cluster](c.md#t-cluster)

**Contenidos asociados:** **Agglomerative**; **BIRCH**; **Mean Shift**; **Affinity Propagation**; **Spectral**

**Fuentes de la clase 097:**

- Géron, *Hands-On ML*, **cap. 9** § *Other Clustering Algorithms*.
- [scikit-learn — Clustering overview (tabla comparativa)](https://scikit-learn.org/1.8/modules/clustering.html#overview-of-clustering-methods)
- [scipy `linkage` + `dendrogram`](https://docs.scipy.org/doc/scipy-1.18.0/reference/cluster.hierarchy.html)
- [Frey & Dueck (2007) — Affinity Propagation paper](https://www.science.org/doi/10.1126/science.1136800)
- [von Luxburg (2007) — A Tutorial on Spectral Clustering](https://arxiv.org/abs/0711.0189)

<a id="t-expectativa"></a>

## Expectativa

Una afirmación comprobable sobre los datos.

Es una regla sobre los datos escrita de forma que una máquina pueda verificarla: que un identificador sea único, que una edad esté en un rango o que una columna no tenga nulos. Atrapa datos rotos que un modelo aceptaría sin quejarse. Los límites salen primero del conocimiento del dominio y después del historial. Usalas en cada carga, informando cuántas filas incumplen.

**Ejemplo:** El país debe pertenecer a un conjunto conocido de códigos.

**Cuidado:** Cumplir las expectativas no prueba que los datos sean correctos, solo que respondieron bien lo preguntado.

**Clases:** [Clase 206 — Testing de datos: Great Expectations, Deequ](../../classes/parte-4-mlops/206-testing-de-datos-great-expectations-deequ/README.md)

**Términos asociados:** [Suite](s.md#t-suite) · [Lote](l.md#t-lote) · [Severidad](s.md#t-severidad) · [Gate](g.md#t-gate) · [Esquema](e.md#t-esquema)

**Contenidos asociados:** Por qué unit tests no alcanzan en data pipelines; Expectation Suite: schema + business rules; Profiling automático; Data Docs: docs ejecutables; Checkpoints e integración con pipelines; Deequ para Spark scale

**Fuentes de la clase 206:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 4** — *Training Data*.
- [Great Expectations docs](https://docs.greatexpectations.io/docs/) — 1.x es la versión actual (rompió compat con 0.x).
- [Pandera docs](https://pandera.readthedocs.io/) — schema validation for pandas/polars.
- [PyDeequ](https://github.com/awslabs/python-deequ) — Spark-scale data testing.
- Schelter et al. *Automating large-scale data quality verification* (VLDB 2018) — paper de Deequ.

<a id="t-explicacionglobal"></a>

## Explicación global

El resumen de muchas explicaciones locales.

Una explicación global describe cómo se comporta el modelo en conjunto: qué columnas pesan más y en qué dirección suelen empujar. Con SHAP se arma resumiendo muchas explicaciones locales, por ejemplo promediando el valor absoluto de las contribuciones o graficándolas todas juntas. Usala para auditar, comunicar y detectar dependencias sospechosas antes de desplegar. Complementala mirando casos individuales, porque el resumen puede ocultar comportamientos distintos entre grupos.

**Cuidado:** Promediar contribuciones con signo puede cancelar efectos opuestos y hacer parecer irrelevante una columna.

**Clases:** [Clase 087 — SHAP en profundidad: TreeExplainer, KernelExplainer, DeepExplainer](../../classes/parte-1-machine-learning-clasico/087-shap-en-profundidad-treeexplainer-deepexplainer/README.md) · [Clase 205 — Interpretabilidad: SHAP, LIME, PDP, ICE](../../classes/parte-4-mlops/205-interpretabilidad-shap-lime-pdp-ice/README.md)

**Términos asociados:** [Explicación local](e.md#t-explicacionlocal) · [Importancia](i.md#t-importancia) · [Valor de Shapley (`φ`)](v.md#t-valordeshapley) · [Permutación](p.md#t-permutacion)

**Fuentes de la clase 087:**

- Lundberg & Lee (2017), *A Unified Approach to Interpreting Model Predictions*, NeurIPS.
- Lundberg et al. (2020), *From local explanations to global understanding with explainable AI for trees*, Nature Machine Intelligence.
- [SHAP docs](https://shap.readthedocs.io/).
- Molnar, C. *Interpretable Machine Learning* — cap. SHAP.

<a id="t-explicacionlocal"></a>

## Explicación local

La de una predicción concreta.

Una explicación local responde por qué el modelo produjo una salida determinada para un caso concreto. Con SHAP muestra cuánto empujó cada columna desde la predicción base hasta el valor final, y se puede ver en un gráfico de cascada. Usala para revisar errores puntuales, justificar una decisión ante quien la recibe o detectar que el modelo se apoya en algo indebido. Para entender el comportamiento general necesitás juntar muchas.

**Cuidado:** No extrapoles lo que explica un caso al resto de la población.

**Clases:** [Clase 087 — SHAP en profundidad: TreeExplainer, KernelExplainer, DeepExplainer](../../classes/parte-1-machine-learning-clasico/087-shap-en-profundidad-treeexplainer-deepexplainer/README.md) · [Clase 205 — Interpretabilidad: SHAP, LIME, PDP, ICE](../../classes/parte-4-mlops/205-interpretabilidad-shap-lime-pdp-ice/README.md)

**Términos asociados:** [Explicación global](e.md#t-explicacionglobal) · [Valor de Shapley (`φ`)](v.md#t-valordeshapley) · [Predicción base](p.md#t-prediccionbase)

**Fuentes de la clase 087:**

- Lundberg & Lee (2017), *A Unified Approach to Interpreting Model Predictions*, NeurIPS.
- Lundberg et al. (2020), *From local explanations to global understanding with explainable AI for trees*, Nature Machine Intelligence.
- [SHAP docs](https://shap.readthedocs.io/).
- Molnar, C. *Interpretable Machine Learning* — cap. SHAP.

<a id="t-explicito"></a>

## Explícito

El usuario pone una nota.

Es el feedback que la persona entrega a propósito como opinión: estrellas, puntajes o me gusta y no me gusta. Es claro sobre cuánto gustó algo y permite predecir notas y medir el error. Su problema es que escasea y no es una muestra neutral, porque se opina sobre lo que se eligió y a menudo solo ante experiencias marcadas. Librerías como Surprise se orientan a este caso.

**Ejemplo:** Calificar una película con estrellas.

**Cuidado:** Predecir bien notas no garantiza una buena lista de recomendaciones.

**Clases:** [Clase 222 — Librerías: LightFM, Implicit, Surprise](../../classes/parte-6-sistemas-de-recomendacion/222-librerias-lightfm-implicit-surprise/README.md)

**Términos asociados:** [Implícito](i.md#t-implicito) · [Feedback implícito](f.md#t-feedbackimplicito) · [RMSE](r.md#t-rmse)

**Contenidos asociados:** Surprise: explicit, didáctica; Implicit: ALS/BPR Cython; LightFM: CF + features; TF Recommenders + Spotlight; Spark `pyspark.ml.recommendation.ALS`; Vector DBs (FAISS, Milvus, Pinecone)

**Fuentes de la clase 222:**

- [Surprise docs](https://surprise.readthedocs.io/).
- [Implicit docs](https://implicit.readthedocs.io/) + [GitHub](https://github.com/benfred/implicit).
- [LightFM docs](https://making.lyst.com/lightfm/docs/home.html).
- [TensorFlow Recommenders](https://www.tensorflow.org/recommenders) — two-tower + ranking.
- [FAISS docs](https://github.com/facebookresearch/faiss) — vector similarity search.

<a id="t-explosioncombinatoria"></a>

## Explosión combinatoria

La cantidad de features generadas es `C(n+d, d) = (n+d)! / (n! d!)`. Con `n=10` y `d=5`: 3003 features. Con `n=100` y `d=3`: 176851. Escala feo.

Advierte que combinar variables multiplica las columnas muchísimo más rápido de lo que parece. Al subir el grado o la cantidad de entradas, crecen la memoria, el tiempo y el riesgo de sobreajuste, y puede haber más parámetros que muestras. Calculá la dimensión antes de transformar. Para controlarla, limitá el grado, elegí interacciones con criterio, usá regularización o considerá métodos con kernel y árboles.

**Clases:** [Clase 071 — Regresión polinomial](../../classes/parte-1-machine-learning-clasico/071-regresion-polinomial/README.md)

**Términos asociados:** [`PolynomialFeatures`](p.md#t-polynomialfeatures) · [`degree`](d.md#t-degree) · [Maldición de la dimensionalidad](m.md#t-maldiciondeladimensionalidad) · [Kernel trick](k.md#t-kerneltrick)

**Contenidos asociados:** Modelo lineal sobre features no lineales; `PolynomialFeatures(degree, include_bias, interaction_only)`; Combinatoria de features: `C(n+d, d)`; Overfitting con grado alto; Validación con train/test split; Interaction-only vs full polynomial

**Fuentes de la clase 071:**

- Géron, **cap. 4** § *Polynomial Regression* y § *Learning Curves*.
- [sklearn `PolynomialFeatures`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.PolynomialFeatures.html)
- [sklearn user guide § Polynomial regression](https://scikit-learn.org/1.8/modules/linear_model.html#polynomial-regression-extending-linear-models-with-basis-functions)

<a id="t-exportar"></a>

## Exportar

Convertir el modelo a otro formato de ejecución.

El modelo entrenado en una librería no siempre es lo más conveniente para ejecutarlo en producción. Exportar lo convierte a otro formato, como ONNX, TensorRT o TensorFlow Lite, que puede correr en otros entornos o aprovechar optimizaciones del hardware. Usalo al llevar el modelo a un servidor, móvil o navegador. Después compará salidas, precisión y latencia con el original, porque la conversión puede introducir diferencias.

**Cuidado:** No todas las operaciones se convierten, y el preprocesamiento puede quedar afuera del archivo exportado.

**Clases:** [Clase 134 — YOLOv11 práctico: detección, segmentación, pose, tracking](../../classes/parte-2-deep-learning/134-yolov11-deteccion-segmentacion-practica/README.md)

**Términos asociados:** [ONNX](o.md#t-onnx) · [SavedModel](s.md#t-savedmodel) · [Cuantización](c.md#t-cuantizacion) · [Train-serve skew](t.md#t-trainserveskew)

**Fuentes de la clase 134:**

- [Ultralytics YOLOv11](https://docs.ultralytics.com/).
- Redmon et al. (2016), *You Only Look Once* — paper original.
- [Roboflow Universe](https://universe.roboflow.com/) — datasets pre-anotados.

<a id="t-expresion"></a>

## Expresión

Un cálculo escrito, como `precio * cantidad`.

Es la descripción de un cálculo a partir de columnas, constantes y operadores. En pandas puede escribirse como cadena para eval; en Polars es un objeto, construido con col y métodos, que describe qué hacer y se ejecuta dentro de un contexto. Separar la descripción de la ejecución permite combinar expresiones, reutilizarlas y que el motor las optimice. Pensala como una receta que todavía no se cocinó.

**Ejemplo:** La expresión precio por cantidad con un alias define una columna de importe.

**Cuidado:** En Polars, crear una expresión no calcula nada hasta usarla en un contexto.

**Clases:** [Clase 032 — Pandas: eval y query](../../classes/parte-0-prerrequisitos/032-pandas-eval-y-query/README.md) · [Clase 033 — Polars: DataFrames modernos](../../classes/parte-0-prerrequisitos/033-polars-dataframes-modernos/README.md) · [Clase 211 — Polars como alternativa moderna](../../classes/parte-5-ingenieria-de-datos/211-polars-como-alternativa-moderna/README.md)

**Términos asociados:** [Contexto](c.md#t-contexto) · [`eval`](e.md#t-eval) · [Lazy](l.md#t-lazy) · [`df.eval()`](d.md#t-dfeval)

**Contenidos asociados:** `df.query` — sintaxis tipo SQL; `df.eval` — expresiones aritméticas; Variables locales con `@`; `numexpr` para speedup; Trade-off: legibilidad vs introspección IDE

**Fuentes de la clase 032:**

- VanderPlas, **cap. 3** § 3.13.
- [pandas eval/query docs](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/enhancingperf.html)
- [`numexpr` project](https://numexpr.readthedocs.io/)

<a id="t-extratrees"></a>

## Extra Trees

Además sortea el umbral de cada columna candidata.

Extra Trees es un ensamble de árboles que lleva la aleatoriedad un paso más allá que Random Forest. En cada nodo sortea columnas candidatas y además sortea un umbral para cada una, en lugar de buscar el mejor; después se queda con el corte más conveniente entre esos. Así entrena más rápido y diversifica los árboles, a cambio de algo más de sesgo. Probalo como alternativa al bosque aleatorio y compará en validación.

**Cuidado:** En scikit-learn, por defecto no usa bootstrap, por lo que no hay OOB salvo que lo actives.

**Clases:** [Clase 085 — Random Forests y Extra Trees](../../classes/parte-1-machine-learning-clasico/085-random-forests-y-extra-trees/README.md)

**Términos asociados:** [Random Forest](r.md#t-randomforest) · [`max_features`](m.md#t-maxfeatures) · [Diversidad](d.md#t-diversidad) · [Ensemble](e.md#t-ensemble)

**Fuentes de la clase 085:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3ra ed.), **cap. 7 — Ensemble Learning and Random Forests**, sección "Random Forests".
- Breiman, L. (2001). *Random Forests*. Machine Learning, 45(1), 5–32.
- Geurts, P., Ernst, D., & Wehenkel, L. (2006). *Extremely Randomized Trees*. Machine Learning, 63(1), 3–42.
- Documentación scikit-learn: [`RandomForestClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.RandomForestClassifier.html) y [`ExtraTreesClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.ExtraTreesClassifier.html).

<a id="t-extrapolar"></a>

## Extrapolar

Predecir fuera del rango visto al entrenar.

Extrapolar es predecir para entradas que quedan fuera del rango observado al entrenar. Es riesgoso porque no hay evidencia de cómo se comporta la relación allí. Los árboles y bosques repiten valores aprendidos en el borde, así que no pueden continuar una tendencia creciente. Un modelo lineal sí la prolonga, aunque nada asegura que sea correcta. Antes de confiar en una predicción, compará la entrada con los rangos de entrenamiento.

**Ejemplo:** Un árbol entrenado con ventas de ciertos años no proyectará por sí solo un crecimiento para años posteriores.

**Cuidado:** Una buena métrica en validación aleatoria no dice nada sobre el desempeño fuera de rango.

**Clases:** [Clase 082 — Regresión con árboles](../../classes/parte-1-machine-learning-clasico/082-regresion-con-arboles/README.md)

**Términos asociados:** [Función escalonada](f.md#t-funcionescalonada) · [Regresión](r.md#t-regresion) · [Hoja de regresión](h.md#t-hojaderegresion) · [Drift](d.md#t-drift)

**Fuentes de la clase 082:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow*, 3ra ed., **cap. 6 — sección "Regression"**.
- scikit-learn: [`DecisionTreeRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeRegressor.html).
- scikit-learn user guide: [Decision Trees — Regression](https://scikit-learn.org/1.8/modules/tree.html#regression).
