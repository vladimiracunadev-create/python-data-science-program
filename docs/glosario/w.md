# Glosario — W

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-w"></a>

## `W`

Suma de rangos de las diferencias de un mismo signo.

Es el estadístico del test de Wilcoxon de rangos con signo para datos pareados. Se calcula la diferencia de cada par, se ordenan las diferencias por valor absoluto y se suman los rangos de las que tienen un mismo signo. Si no hubiera desplazamiento, las sumas de ambos signos serían parecidas. Usalo como alternativa al test t pareado. Mirá las diferencias antes.

**Cuidado:** Supone diferencias simétricas; los ceros y empates se tratan según la opción elegida y las librerías pueden informar sumas distintas.

**Clases:** [Clase 180 — Tests no paramétricos: Mann-Whitney, Wilcoxon, Kruskal-Wallis](../../classes/parte-3-estadistica-inferencial/180-tests-no-parametricos-mann-whitney-wilcoxon-kruskal-wallis/README.md)

**Términos asociados:** [Rango](r.md#t-rango) · [`U`](u.md#t-u) · [Rank-biserial](r.md#t-rankbiserial) · [Estadístico `t`](e.md#t-estadisticot)

**Contenidos asociados:** Mann-Whitney U (Wilcoxon rank-sum); Wilcoxon signed-rank; Kruskal-Wallis H; Dunn's test (post-hoc); Cliff's δ / rank-biserial r

**Fuentes de la clase 180:**

- Bruce & Bruce, **cap. 3** — *Resampling and Non-parametric Tests*.
- Conover, W.J. (1999), *Practical Nonparametric Statistics* (3rd ed.) — referencia canónica.
- Romano et al. (2006) — interpretación de Cliff's δ.
- [`scipy.stats.mannwhitneyu`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mannwhitneyu.html), [`wilcoxon`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wilcoxon.html), [`kruskal`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kruskal.html).
- [scikit-posthocs](https://scikit-posthocs.readthedocs.io/) — Dunn, Conover, Nemenyi.

<a id="t-waicloo"></a>

## WAIC / LOO

Estimaciones de qué tan bien predice el modelo datos nuevos.

Permiten comparar modelos bayesianos por su capacidad de predecir, y no solo de ajustar lo visto. WAIC toma la densidad predictiva de cada dato y resta una penalización según cuánto varía entre muestras del posterior. LOO busca estimar qué pasaría dejando afuera un dato por vez, con una aproximación eficiente. En la escala elpd, más alto es mejor. Usalos con los mismos datos para todos los modelos y mirá el error estándar de la diferencia.

**Cuidado:** Si la diferencia es chica frente a su error estándar, los modelos no se distinguen: preferí el más simple.

**Clases:** [Clase 193 — Stack bayesiano moderno: PyMC v5, NumPyro, ArviZ](../../classes/parte-3-estadistica-inferencial/193-pymc-v5-numpyro-arviz-stack-bayesiano/README.md)

**Términos asociados:** [Posterior predictive](p.md#t-posteriorpredictive) · [Validación](v.md#t-validacion) · [Cross-validation (CV)](c.md#t-crossvalidationcv) · [Error estándar](e.md#t-errorestandar)

**Fuentes de la clase 193:**

- Salvatier, Wiecki & Fonnesbeck (2016), *PyMC3* — original paper.
- Phan, Pradhan & Jankowiak (2019), *NumPyro*.
- Vehtari et al. (2017), *Practical Bayesian model evaluation using leave-one-out cross-validation and WAIC*.
- McElreath (2020), *Statistical Rethinking* — best book intro bayesiano.

<a id="t-walkforward"></a>

## Walk-forward

Entrenar con el pasado, evaluar el tramo siguiente, avanzar y repetir.

Evalúa un pronóstico como se usará en la realidad: entrenás con lo ocurrido hasta cierto momento, predecís el tramo siguiente, avanzás el corte y repetís. Así obtenés varias mediciones sin usar el futuro para predecir el pasado. La ventana de entrenamiento puede crecer o ser de largo fijo. En scikit-learn `TimeSeriesSplit` ofrece esta lógica por filas. Hacé coincidir el tramo de prueba con el horizonte real.

**Ejemplo:** `TimeSeriesSplit(n_splits=3, test_size=2, gap=2)`

**Cuidado:** `TimeSeriesSplit` cuenta filas, no fechas; ordená antes y cuidá huecos o varias series juntas.

**Clases:** [Clase 053 — Validación temporal: TimeSeriesSplit, walk-forward, blocking](../../classes/parte-1-machine-learning-clasico/053-validacion-temporal-timeseries-walk-forward/README.md)

**Términos asociados:** [Serie temporal](s.md#t-serietemporal) · [Gap](g.md#t-gap) · [Horizonte](h.md#t-horizonte) · [Leak temporal](l.md#t-leaktemporal)

**Fuentes de la clase 053:**

- Bergmeir & Benítez (2012), *On the use of cross-validation for time series predictor evaluation*.
- López de Prado (2018), *Advances in Financial Machine Learning*, cap. 7.
- [`sklearn.model_selection.TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html).
- Hyndman & Athanasopoulos, *Forecasting: Principles and Practice*.

<a id="t-warmup"></a>

## Warmup

Tramo inicial en el que `η` sube de a poco.

Al inicio los pesos y las estadísticas del optimizador todavía son inestables, y un paso grande puede hacer divergir el entrenamiento. El warmup arranca con una tasa de aprendizaje muy baja y la sube gradualmente hasta el valor objetivo durante los primeros steps; después sigue el schedule principal. Es muy usado al entrenar o ajustar Transformers y con lotes grandes. Su duración es un hiperparámetro que conviene expresar en steps.

**Cuidado:** Si el warmup es demasiado largo respecto del total, casi no entrenás con la tasa objetivo.

**Clases:** [Clase 115 — Learning rate scheduling](../../classes/parte-2-deep-learning/115-learning-rate-scheduling/README.md) · [Clase 170 — TensorFlow.js (navegador)](../../classes/parte-2-deep-learning/170-tensorflow-js-navegador/README.md)

**Términos asociados:** [Schedule](s.md#t-schedule) · [Step](s.md#t-step) · [Learning rate `η` (eta)](l.md#t-learningrateeta) · [Batch global](b.md#t-batchglobal)

**Fuentes de la clase 115:**

- Géron, **cap. 11** — *Learning Rate Scheduling*.
- Loshchilov & Hutter (2017), *SGDR: Stochastic Gradient Descent with Warm Restarts*, ICLR.
- Smith (2018), *Super-Convergence: Very Fast Training of Neural Networks Using Large Learning Rates*.
- [Keras LR schedules](https://keras.io/api/optimizers/learning_rate_schedules/).

<a id="t-wasmissingflag"></a>

## `was_missing` flag

Columna booleana adicional que registra qué filas tenían missing antes de imputar. Permite al modelo usar el hecho de que faltaba como feature (a veces es informativo).

Al imputar se borra la huella de qué valores eran originales. Esta columna booleana la conserva: indica en cada fila si el dato faltaba. A veces la ausencia misma informa algo, como un cliente que no completó un campo, y el modelo puede aprovecharlo. También sirve para auditar cuánto de un resultado descansa en datos rellenados. Creala antes de imputar, porque después ya no podés reconstruirla.

**Ejemplo:** Antes de rellenar la edad, generás una columna a partir de isna sobre esa variable.

**Cuidado:** Que el indicador resulte predictivo puede deberse a un proceso de registro que cambie en producción.

**Clases:** [Clase 025 — Pandas: datos faltantes](../../classes/parte-0-prerrequisitos/025-pandas-datos-faltantes/README.md)

**Términos asociados:** [Indicador](i.md#t-indicador) · [Imputación](i.md#t-imputacion) · [MCAR / MAR / MNAR](m.md#t-mcarmarmnar) · [Feature engineering](f.md#t-featureengineering)

**Contenidos asociados:** Tipos de missing en pandas: NaN, None, NaT, pd.NA; Detección: `isna`, `notna`, `isna().sum()`; `dropna`: how='any'/'all', thresh, subset; `fillna`: escalar, dict, ffill, bfill, interpolate; Dtypes nullable: Int64, Float64, boolean; `was_missing` como feature

**Fuentes de la clase 025:**

- VanderPlas, **cap. 3** § 3.5.
- [pandas — Missing data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/missing_data.html)
- [pandas nullable Integer dtypes](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/integer_na.html)

<a id="t-webscraping"></a>

## Web scraping

Extracción programática de datos de páginas HTML cuando no hay API. Pipeline típico: descargar HTML con `requests`, parsear con `BeautifulSoup`, extraer con selectores.

Sirve para obtener datos que están publicados en páginas web pero no se ofrecen por una API ni como descarga. El programa descarga el HTML, lo convierte en un árbol y extrae los elementos buscados con selectores. Usalo como último recurso: primero buscá una API o un archivo oficial. Revisá términos de uso y `robots.txt`, espaciá los pedidos y guardá lo descargado. Es frágil, porque un cambio de diseño puede romper la extracción.

**Ejemplo:** `soup = BeautifulSoup(r.text, "html.parser")` y `soup.select(".precio")`

**Cuidado:** Verificá que no estés recolectando datos personales sin base para hacerlo.

**Clases:** [Clase 048 — Web scraping con BeautifulSoup](../../classes/parte-0-prerrequisitos/048-web-scraping-con-beautifulsoup/README.md)

**Términos asociados:** [BeautifulSoup](b.md#t-beautifulsoup) · [`robots.txt`](r.md#t-robotstxt) · [CSS selector](c.md#t-cssselector) · [JS rendering](j.md#t-jsrendering)

**Contenidos asociados:** HTTP → HTML → parser tree; BeautifulSoup: find vs select; Extracción de texto y atributos; Páginas dinámicas (JS) — `requests` no las renderiza; robots.txt — qué dice y por qué respetar; Ética: ToS, rate limiting, datos personales

**Fuentes de la clase 048:**

- Mitchell, *Web Scraping with Python* 2e, caps. 1-3.
- [BeautifulSoup docs](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [quotes.toscrape.com](https://quotes.toscrape.com/) (sitio para practicar)
- [Google — robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

<a id="t-weightdecay"></a>

## Weight decay

Encoger un poco los pesos en cada paso.

Combate el sobreajuste evitando que los pesos crezcan sin necesidad: en cada paso los encoge una fracción pequeña, además de aplicar la actualización del gradiente. En SGD simple equivale a una penalización L2, pero en optimizadores adaptativos no es lo mismo; por eso AdamW lo aplica separado del gradiente. Lo usás como regularización habitual y ajustás su intensidad junto con la tasa de aprendizaje.

**Cuidado:** No sumes weight decay en AdamW y penalización L2 en las capas sin querer: estarías regularizando dos veces.

**Clases:** [Clase 113 — Optimizadores: Momentum, Nesterov, AdaGrad, RMSProp, Adam, AdamW (+ Lion, Sophia)](../../classes/parte-2-deep-learning/113-optimizadores-momentum-nesterov-adagrad-rmsprop-adam-adamw/README.md) · [Clase 114 — Optimizadores modernos: Lion, Sophia, Schedule-Free](../../classes/parte-2-deep-learning/114-optimizadores-modernos-lion-sophia/README.md)

**Términos asociados:** [L2 (Ridge)](l.md#t-l2ridge) · [Regularización](r.md#t-regularizacion) · [Optimizador](o.md#t-optimizador) · [Norma de un vector](n.md#t-normadeunvector)

**Fuentes de la clase 113:**

- Géron, **cap. 11** — *Faster Optimizers*.
- Kingma & Ba (2014), *Adam*, ICLR.
- Loshchilov & Hutter (2019), *Decoupled Weight Decay Regularization (AdamW)*, ICLR.
- Chen et al. (2023), *Symbolic Discovery of Optimization Algorithms (Lion)*, NeurIPS.
- Liu et al. (2023), *Sophia: A Scalable Stochastic Second-order Optimizer*.
- [Keras optimizers](https://keras.io/api/optimizers/).

<a id="t-wer"></a>

## WER

Errores de palabras dividido por las palabras de referencia.

Word Error Rate mide la calidad de una transcripción: suma las palabras sustituidas, omitidas e insertadas necesarias para igualar la referencia y divide por la cantidad de palabras de la referencia. Cuanto más bajo, mejor. Sirve para comparar modelos sobre los mismos audios. Definí antes cómo normalizar mayúsculas, puntuación y números, porque eso cambia mucho el valor. Revisá también ejemplos concretos.

**Ejemplo:** Con una referencia de diez palabras y una sustitución como único error, el WER es 0,1.

**Cuidado:** Puede superar uno si hay muchas inserciones y no distingue errores graves de triviales.

**Clases:** [Clase 147 — Whisper: ASR, transcripción, traducción de audio](../../classes/parte-2-deep-learning/147-whisper-asr-audio-transcripcion-traduccion/README.md)

**Términos asociados:** [ASR](a.md#t-asr) · [BLEU](b.md#t-bleu) · [SRT](s.md#t-srt)

**Fuentes de la clase 147:**

- Radford et al. (2022), *Robust Speech Recognition via Large-Scale Weak Supervision*, OpenAI.
- [Whisper repo](https://github.com/openai/whisper).
- [Distil-Whisper](https://github.com/huggingface/distil-whisper).
- [Insanely Fast Whisper](https://github.com/Vaibhavs10/insanely-fast-whisper).

<a id="t-windowfunction"></a>

## Window function

Agregación que **no colapsa filas** — añade el resultado por fila. Sintaxis: `FUNC() OVER (PARTITION BY col ORDER BY col2)`. Ejemplos: `ROW_NUMBER`, `RANK`, `LAG`, `LEAD`, `SUM() OVER (...)`.

Resuelve el caso en que querés un cálculo de grupo sin perder el detalle: el total del cliente al lado de cada orden, un ranking o un acumulado. La función mira un conjunto de filas relacionadas, definido en `OVER`, y escribe el resultado en cada fila. `PARTITION BY` separa grupos y `ORDER BY` fija la secuencia. Usala para comparaciones entre una fila y su contexto. Si solo necesitás el resumen por grupo, `GROUP BY` es más simple.

**Ejemplo:** `SELECT *, ROW_NUMBER() OVER (PARTITION BY cliente_id ORDER BY fecha) AS n FROM ordenes`

**Cuidado:** No se pueden filtrar en `WHERE`; envolvé la consulta en una CTE y filtrá afuera.

**Clases:** [Clase 044 — SQL avanzado: CTEs, window functions, subqueries correlacionadas](../../classes/parte-0-prerrequisitos/044-sql-avanzado-ctes-window-functions-subqueries-correlacionadas/README.md)

**Términos asociados:** [`OVER`](o.md#t-over) · [Ventana](v.md#t-ventana) · [`PARTITION BY` vs `GROUP BY`](p.md#t-partitionbyvsgroupby) · [`LAG` / `LEAD`](l.md#t-laglead)

**Contenidos asociados:** CTEs: `WITH name AS (...)`; Múltiples CTEs encadenadas; Recursive CTEs; Window functions: `OVER (PARTITION BY ... ORDER BY ...)`; `ROW_NUMBER`, `RANK`, `DENSE_RANK`; `LAG`, `LEAD`: comparar con fila anterior/siguiente; Subqueries correlacionadas

**Fuentes de la clase 044:**

- Tanimura, *SQL for Data Scientists*, caps. 4-5.
- [PostgreSQL window functions tutorial](https://www.postgresql.org/docs/current/tutorial-window.html)
- [Modern SQL — CTEs](https://modern-sql.com/feature/with)

<a id="t-wireframe"></a>

## Wireframe

La superficie dibujada solo con su "alambrado".

Es el modo de mostrar una superficie dibujando únicamente su armazón de líneas. Permite entender la forma y a la vez entrever lo que queda detrás. Resulta práctico para exploraciones rápidas o para superponer datos. Si las líneas son demasiado densas, se pierde la transparencia que lo hace útil. Es útil como boceto de la forma. Decidí siempre según lo que quieras comunicar.

**Cuidado:** No elimina la ambigüedad de profundidad: al no haber caras, a veces cuesta saber qué está adelante.

**Clases:** [Clase 040 — Matplotlib: 3D plotting](../../classes/parte-0-prerrequisitos/040-matplotlib-3d-plotting/README.md)

**Términos asociados:** [`plot_wireframe(X, Y, Z)`](p.md#t-plotwireframexyz) · [Superficie](s.md#t-superficie) · [Oclusión](o.md#t-oclusion)

**Contenidos asociados:** `projection='3d'`; Scatter 3D con codificación por color; `plot_surface` para z = f(x, y); `plot_wireframe` y `contour3D`; `view_init`: rotar interactivo; Cuándo NO usar 3D

**Fuentes de la clase 040:**

- VanderPlas, **cap. 4** § 4.12.
- [matplotlib mplot3d tutorial](https://matplotlib.org/3.10.8/users/explain/toolkits/mplot3d.html)

<a id="t-workerpool"></a>

## Worker pool

Grupo de máquinas iguales con un rol dentro del trabajo.

Es un grupo de máquinas iguales que cumplen un rol dentro de un trabajo de entrenamiento. En Vertex AI describís cada pool con su tipo de máquina, aceleradores, cantidad de réplicas y contenedor. Separar pools permite distinguir, por ejemplo, la máquina coordinadora del resto de los trabajadores. Usá más de una máquina solo si tu código implementa entrenamiento distribuido. Probá primero con una sola máquina.

**Cuidado:** Pedir varias máquinas no paraleliza por sí solo y multiplica el costo.

**Clases:** [Clase 174 — Entrenamiento a escala con Vertex AI](../../classes/parte-2-deep-learning/174-entrenamiento-a-escala-con-vertex-ai/README.md)

**Términos asociados:** [Custom job](c.md#t-customjob) · [Contenedor](c.md#t-contenedor) · [Spot](s.md#t-spot) · [All-reduce](a.md#t-allreduce)

**Fuentes de la clase 174:**

- Géron, **cap. 19** — *Running Large Training Jobs on Vertex AI*.
- [Vertex AI Training docs](https://cloud.google.com/vertex-ai/docs/training/overview).
- [SageMaker Training](https://docs.aws.amazon.com/sagemaker/latest/dg/how-it-works-training.html).
- [Modal](https://modal.com/), [Together AI](https://www.together.ai/), [RunPod](https://www.runpod.io/).

<a id="t-workflow"></a>

## Workflow

Secuencia de pasos que definís vos en el código.

Es una secuencia de pasos que definís vos en el código: qué se ejecuta, en qué orden y bajo qué condiciones. En aplicaciones con LLM, el modelo cumple tareas dentro de pasos ya trazados, a diferencia de un agente, que elige el camino. En integración continua, es el archivo que describe qué correr ante cada cambio. Usalo cuando el proceso es conocido, porque es más predecible, barato y fácil de probar y depurar.

**Cuidado:** No agregues autonomía si una cadena fija de pasos resuelve el problema.

**Clases:** [Clase 154 — Agentes: tool use, ReAct, multi-agent](../../classes/parte-2-deep-learning/154-agentes-tool-use-react-multi-agent/README.md) · [Clase 197 — CI/CD para ML con GitHub Actions](../../classes/parte-4-mlops/197-ci-cd-para-ml-con-github-actions/README.md)

**Términos asociados:** [Agente](a.md#t-agente) · [ReAct](r.md#t-react) · [`max_iterations`](m.md#t-maxiterations)

**Fuentes de la clase 154:**

- Yao et al. (2023), *ReAct: Synergizing Reasoning and Acting*, ICLR.
- Schick et al. (2023), *Toolformer*, NeurIPS.
- Anthropic (2024), *Building Effective Agents* — patterns guide.
- [LangGraph docs](https://langchain-ai.github.io/langgraph/), [CrewAI](https://www.crewai.com/), [AutoGen](https://microsoft.github.io/autogen/).

<a id="t-workingtreestagingreporemote"></a>

## Working tree / Staging / Repo / Remote

Las 4 zonas: working tree (lo que editas) → staging area (lo preparado con `git add`) → repo local (lo commiteado) → remote (GitHub/GitLab). Cada `git` mueve cosas entre estas 4 zonas.

Este mapa explica por qué guardar un archivo no alcanza para compartirlo. Editás en el working tree; con `git add` elegís qué entra en la próxima foto; con `git commit` la registrás en tu repositorio; con `git push` la enviás al remoto. En sentido inverso, `git fetch` trae novedades sin tocar tus archivos y `git pull` además las integra. Cuando algo no aparece donde esperás, `git status` te ayuda a ubicar en qué zona quedó.

**Ejemplo:** Editaste dos archivos pero agregás solo uno: el commit incluye únicamente ese.

**Cuidado:** Modificar un archivo después de `git add` y olvidar agregarlo de nuevo: se commitea la versión anterior.

**Clases:** [Clase 003 — Git y GitHub para data scientists](../../classes/parte-0-prerrequisitos/003-git-y-github-para-data-scientists/README.md)

**Términos asociados:** [Staging](s.md#t-staging) · [Commit](c.md#t-commit) · [Remoto](r.md#t-remoto) · [Repositorio](r.md#t-repositorio)

**Contenidos asociados:** Modelo de git: working tree → staging → repo → remote; Commits atómicos + mensajes convencionales; Branches y merge vs rebase; `.gitignore` para data science; Conflictos: anatomía y resolución; Pull Requests + review en GitHub; `git reflog` — la red de seguridad

**Fuentes de la clase 003:**

- [Pro Git book](https://git-scm.com/book) — cap. 2 *Git Basics*, cap. 3 *Branching*.
- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub CLI manual](https://cli.github.com/manual/)

<a id="t-workspace"></a>

## Workspace

Concepto de VS Code = una carpeta (o conjunto de carpetas) con configuración asociada en `.vscode/settings.json`. La configuración del workspace **override** a la del usuario. Característica: pones `.vscode/` en git para que todos los colaboradores hereden la misma config.

Le da a VS Code un contexto de proyecto: qué carpetas están abiertas y qué ajustes valen solo para ellas. Así un proyecto puede usar un formateador o una configuración de pruebas distinta sin tocar tus preferencias generales. Los ajustes compartidos suelen vivir en `.vscode/`. Abrí la carpeta raíz del proyecto, no un archivo suelto, para que detecte bien el entorno y las rutas. Versioná solo lo que le sirva a todo el equipo.

**Ejemplo:** El archivo `.vscode/settings.json` activa el formateo al guardar para ese proyecto.

**Cuidado:** Subir rutas propias de tu máquina dentro de la configuración compartida.

**Clases:** [Clase 005 — VS Code / Cursor para Python y Jupyter](../../classes/parte-0-prerrequisitos/005-vs-code-cursor-para-python-y-jupyter/README.md)

**Términos asociados:** [Editor](e.md#t-editor) · [Intérprete Python](i.md#t-interpretepython) · [`launch.json`](l.md#t-launchjson)

**Contenidos asociados:** Selección de intérprete por workspace; Debugger gráfico vs `print`; Notebooks nativos en VS Code; ruff = linter + formatter en uno; Tests integrados (`pytest`); Extensiones esenciales; Cursor: cuándo sí

**Fuentes de la clase 005:**

- [VS Code Python docs](https://code.visualstudio.com/docs/python/python-tutorial)
- [VS Code Jupyter docs](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)
- [ruff docs](https://docs.astral.sh/ruff/)
- [Cursor docs](https://docs.cursor.com/)
