# Glosario — R

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-rhat"></a>

## R-hat

Compara cadenas; cerca de 1 indica que no se ven diferencias.

Sirve para detectar que un muestreo MCMC no llegó a mezclarse. Se corren varias cadenas desde puntos distintos y se compara la variabilidad entre ellas con la variabilidad dentro de cada una. Si están explorando la misma distribución, el cociente queda cerca de uno; si cada una sigue en su rincón, se aleja mucho. Revisalo siempre antes de usar resultados; como regla práctica de la clase, un valor mayor que 1,01 es motivo para no confiar.

**Cuidado:** Un valor cercano a uno no demuestra convergencia: solo indica que no encontró señales de problema.

**Clases:** [Clase 192 — Bayes intro: priors, posterior, MCMC con PyMC](../../classes/parte-3-estadistica-inferencial/192-bayes-intro-priors-posterior-mcmc-con-pymc/README.md)

**Términos asociados:** [MCMC](m.md#t-mcmc) · [Divergencia](d.md#t-divergencia) · [Posterior](p.md#t-posterior) · [HMC / NUTS](h.md#t-hmcnuts)

**Fuentes de la clase 192:**

- McElreath, R. (2020), *Statistical Rethinking* (2ª ed.), CRC Press — el mejor libro para empezar.
- Gelman et al. (2013), *Bayesian Data Analysis* (3ª ed.) — la referencia técnica completa.
- Martin, O. (2024), *Bayesian Modeling and Computation in Python* — Python-first, con PyMC v5.
- [PyMC v5 docs](https://www.pymc.io/) — sección *Introductory Overview*.
- [NumPyro docs](https://num.pyro.ai/) — JAX-based.
- [ArviZ docs](https://arviz-devs.github.io/arviz/) — diagnóstico backend-agnóstico.
- Hoffman & Gelman (2014), *The No-U-Turn Sampler*, JMLR — paper de NUTS.

<a id="t-rama"></a>

## Rama

Una etiqueta móvil que apunta a un commit.

Es una línea de trabajo paralela con nombre. Te permite probar un cambio sin arriesgar la versión que funciona. La etiqueta apunta al último commit de esa línea y se mueve sola cuando hacés uno nuevo. Podés saltar entre ramas para atender una urgencia y volver luego a tu experimento. Usalas para cada funcionalidad o corrección, y borralas cuando ya se integraron para que el repositorio siga claro.

**Ejemplo:** Creás una rama para cambiar la limpieza de datos mientras `main` queda intacta.

**Cuidado:** Hacer commits en `main` por no revisar en qué rama estabas.

**Clases:** [Clase 003 — Git y GitHub para data scientists](../../classes/parte-0-prerrequisitos/003-git-y-github-para-data-scientists/README.md)

**Términos asociados:** [Branch (rama)](b.md#t-branchrama) · [Commit](c.md#t-commit) · [Merge vs Rebase](m.md#t-mergevsrebase)

**Contenidos asociados:** Modelo de git: working tree → staging → repo → remote; Commits atómicos + mensajes convencionales; Branches y merge vs rebase; `.gitignore` para data science; Conflictos: anatomía y resolución; Pull Requests + review en GitHub; `git reflog` — la red de seguridad

**Fuentes de la clase 003:**

- [Pro Git book](https://git-scm.com/book) — cap. 2 *Git Basics*, cap. 3 *Branching*.
- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub CLI manual](https://cli.github.com/manual/)

<a id="t-randomforest"></a>

## Random Forest

Bagging de árboles más sorteo de columnas en cada nodo.

Random Forest corrige la inestabilidad de los árboles individuales. Entrena muchos árboles, cada uno sobre una muestra bootstrap, y en cada nodo permite elegir el corte solo entre un subconjunto aleatorio de columnas. Luego promedia las respuestas. Ese doble azar hace que los árboles se parezcan menos y baja la varianza. Es una muy buena opción inicial para datos tabulares: necesita poca preparación, no exige escalado y ofrece estimación OOB e importancias.

**Cuidado:** No extrapola en regresión y su importancia por impureza puede favorecer columnas con muchos valores distintos.

**Clases:** [Clase 085 — Random Forests y Extra Trees](../../classes/parte-1-machine-learning-clasico/085-random-forests-y-extra-trees/README.md)

**Términos asociados:** [Extra Trees](e.md#t-extratrees) · [Bagging](b.md#t-bagging) · [`max_features`](m.md#t-maxfeatures) · [MDI](m.md#t-mdi)

**Fuentes de la clase 085:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3ra ed.), **cap. 7 — Ensemble Learning and Random Forests**, sección "Random Forests".
- Breiman, L. (2001). *Random Forests*. Machine Learning, 45(1), 5–32.
- Geurts, P., Ernst, D., & Wehenkel, L. (2006). *Extremely Randomized Trees*. Machine Learning, 63(1), 3–42.
- Documentación scikit-learn: [`RandomForestClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.RandomForestClassifier.html) y [`ExtraTreesClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.ExtraTreesClassifier.html).

<a id="t-randompatches"></a>

## Random patches

Sampling simultáneo de **instancias y features**. `bootstrap=True, bootstrap_features=True, max_features<1.0`. Útil cuando hay muchas features (imágenes, alta dimensionalidad).

Es una variante de ensamble que sortea a la vez filas y columnas para cada modelo base. Así cada integrante aprende de un recorte distinto del dataset, lo que aumenta la diversidad y reduce el costo de cada ajuste. En BaggingClassifier se controla con max_samples, max_features y las opciones bootstrap y bootstrap_features. Resulta útil cuando hay muchas columnas, como en imágenes u otros datos de alta dimensión, y entrenar cada modelo con todo sería caro.

**Cuidado:** Si recortás demasiado, cada modelo queda con muy poca información y sube el sesgo.

**Clases:** [Clase 084 — Bagging y pasting](../../classes/parte-1-machine-learning-clasico/084-bagging-y-pasting/README.md)

**Términos asociados:** [Random subspaces](r.md#t-randomsubspaces) · [`BaggingClassifier`](b.md#t-baggingclassifier) · [`max_features`](m.md#t-maxfeatures) · [Diversidad](d.md#t-diversidad)

**Contenidos asociados:** Bagging (bootstrap aggregating); Pasting; `BaggingClassifier` API; OOB evaluation; Random patches; Random subspaces; Paralelización con `n_jobs=-1`

**Fuentes de la clase 084:**

- Géron, *Hands-On ML*, **cap. 7** § "Bagging and Pasting", "Out-of-Bag Evaluation", "Random Patches and Random Subspaces".
- [sklearn `BaggingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.BaggingClassifier.html)
- [sklearn user guide — Bagging](https://scikit-learn.org/1.8/modules/ensemble.html#bagging)
- Breiman, L. (1996). *Bagging predictors*. Machine Learning, 24(2).

<a id="t-randomsubspaces"></a>

## Random subspaces

Sampling **solo de features**, manteniendo todas las instancias. `bootstrap=False, max_samples=1.0, bootstrap_features=True, max_features<1.0`.

Consiste en entrenar cada modelo del ensamble con todas las filas pero solo una parte de las columnas. Sirve para que los modelos se apoyen en señales distintas y no dependan siempre de las mismas variables dominantes. En BaggingClassifier se configura sin muestreo de instancias y con max_features menor que el total. Usalo cuando tengas muchas columnas con información redundante. A diferencia de Random Forest, el sorteo se hace una vez por modelo y no en cada nodo.

**Cuidado:** Si pocas columnas concentran toda la señal, varios modelos quedarán sin ellas y rendirán mal.

**Clases:** [Clase 084 — Bagging y pasting](../../classes/parte-1-machine-learning-clasico/084-bagging-y-pasting/README.md)

**Términos asociados:** [Random patches](r.md#t-randompatches) · [`max_features`](m.md#t-maxfeatures) · [Random Forest](r.md#t-randomforest) · [`BaggingClassifier`](b.md#t-baggingclassifier)

**Contenidos asociados:** Bagging (bootstrap aggregating); Pasting; `BaggingClassifier` API; OOB evaluation; Random patches; Random subspaces; Paralelización con `n_jobs=-1`

**Fuentes de la clase 084:**

- Géron, *Hands-On ML*, **cap. 7** § "Bagging and Pasting", "Out-of-Bag Evaluation", "Random Patches and Random Subspaces".
- [sklearn `BaggingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.BaggingClassifier.html)
- [sklearn user guide — Bagging](https://scikit-learn.org/1.8/modules/ensemble.html#bagging)
- Breiman, L. (1996). *Bagging predictors*. Machine Learning, 24(2).

<a id="t-randomizedsearchcvestimatorparamdistributionsnitercvscoring"></a>

## `RandomizedSearchCV(estimator, param_distributions, n_iter, cv, scoring)`

Muestrea `n_iter` combinaciones de las distribuciones. Acepta tanto listas (como grid) como distribuciones scipy (`randint`, `uniform`, `loguniform`). Gana cuando algunos hparams son irrelevantes.

Explora hiperparámetros tomando una cantidad fija de combinaciones al azar, desde listas o distribuciones. Controlás el costo con `n_iter`, sin importar cuán grande sea el espacio. Resulta eficiente cuando solo algunos hiperparámetros influyen mucho, porque prueba más valores distintos de cada uno. Usala en espacios amplios o continuos y fijá `random_state`. Después podés refinar la búsqueda alrededor de las mejores regiones encontradas.

**Ejemplo:** `RandomizedSearchCV(modelo, {"max_depth": randint(2, 20)}, n_iter=10, cv=5, random_state=42)`

**Cuidado:** No garantiza encontrar la mejor combinación posible.

**Clases:** [Clase 057 — Fine-tuning: grid search y randomized search](../../classes/parte-1-machine-learning-clasico/057-fine-tuning-grid-search-randomized-search/README.md)

**Términos asociados:** [`param_distributions`](p.md#t-paramdistributions) · [`GridSearchCV(estimator, param_grid, cv, scoring, n_jobs)`](g.md#t-gridsearchcvestimatorparamgridcvscoringnjobs) · [Candidato](c.md#t-candidato) · [`cv_results_`](c.md#t-cvresults)

**Contenidos asociados:** Hiperparámetros vs parámetros; `param_grid` y `scoring`; `cv` y `n_jobs=-1`; `GridSearchCV`; `RandomizedSearchCV` con distribuciones (`randint`, `loguniform`); Pipelines + HPO con sintaxis `step__hparam`; Inspeccionar `cv_results_`

**Fuentes de la clase 057:**

- Géron, **cap. 2** § *Fine-Tune Your Model*.
- [sklearn — `GridSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.GridSearchCV.html)
- [sklearn — `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.RandomizedSearchCV.html)
- [sklearn — Successive Halving (experimental)](https://scikit-learn.org/1.8/modules/grid_search.html#successive-halving-user-guide)
- [Optuna docs](https://optuna.readthedocs.io/) — TPE, pruners, dashboard.
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.

<a id="t-rango"></a>

## Rango

La posición de un dato al ordenar de menor a mayor.

Es la posición de un dato al ordenar de menor a mayor; los empates reciben habitualmente el promedio de las posiciones que ocupan. Los tests no paramétricos trabajan con rangos para depender del orden y no de las distancias, lo que reduce la influencia de valores extremos. Usalos con datos ordinales o distribuciones muy asimétricas, sabiendo que en ese paso se descartan las magnitudes.

**Ejemplo:** Un máximo enorme queda simplemente como el último puesto.

**Cuidado:** No lo confundas con el rango en el sentido de amplitud entre mínimo y máximo.

**Clases:** [Clase 180 — Tests no paramétricos: Mann-Whitney, Wilcoxon, Kruskal-Wallis](../../classes/parte-3-estadistica-inferencial/180-tests-no-parametricos-mann-whitney-wilcoxon-kruskal-wallis/README.md)

**Términos asociados:** [`U`](u.md#t-u) · [`W`](w.md#t-w) · [Rank-biserial](r.md#t-rankbiserial) · [δ de Cliff](simbolos.md#t-decliff)

**Contenidos asociados:** Mann-Whitney U (Wilcoxon rank-sum); Wilcoxon signed-rank; Kruskal-Wallis H; Dunn's test (post-hoc); Cliff's δ / rank-biserial r

**Fuentes de la clase 180:**

- Bruce & Bruce, **cap. 3** — *Resampling and Non-parametric Tests*.
- Conover, W.J. (1999), *Practical Nonparametric Statistics* (3rd ed.) — referencia canónica.
- Romano et al. (2006) — interpretación de Cliff's δ.
- [`scipy.stats.mannwhitneyu`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mannwhitneyu.html), [`wilcoxon`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wilcoxon.html), [`kruskal`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kruskal.html).
- [scikit-posthocs](https://scikit-posthocs.readthedocs.io/) — Dunn, Conover, Nemenyi.

<a id="t-rangor"></a>

## Rango (`r`)

Ancho del "cuello" por el que pasa la corrección.

En LoRA, el rango r es la dimensión interna de las dos matrices que forman la corrección: el ancho del cuello por donde pasa la información. Un r mayor permite cambios más ricos, pero entrena más parámetros y usa más memoria; uno chico es liviano y puede quedarse corto. No hay un valor universal: elegilo comparando calidad en validación, empezando por valores modestos y subiendo solo si hace falta.

**Cuidado:** Subir el rango no compensa datos de mala calidad y puede facilitar el sobreajuste.

**Clases:** [Clase 149 — LoRA / QLoRA: fine-tuning eficiente de LLMs](../../classes/parte-2-deep-learning/149-lora-qlora-fine-tuning-eficiente/README.md)

**Términos asociados:** [LoRA](l.md#t-lora) · [Adapter](a.md#t-adapter) · [Fine-tuning](f.md#t-finetuning)

**Fuentes de la clase 149:**

- Hu et al. (2021), *LoRA*, ICLR.
- Dettmers et al. (2023), *QLoRA*, NeurIPS.
- [PEFT docs](https://huggingface.co/docs/peft).
- [TRL docs](https://huggingface.co/docs/trl).

<a id="t-rankbiserial"></a>

## Rank-biserial

Tamaño del efecto entre −1 y 1.

Es un tamaño del efecto para tests de rangos, entre -1 y 1: resta a la proporción de evidencia en un sentido la proporción en el contrario. En dos grupos independientes coincide con la delta de Cliff; en datos pareados usa las sumas de rangos con signo. El signo indica la dirección. Reportalo junto al p-value de Mann-Whitney o de Wilcoxon.

**Cuidado:** Aclará el orden de la resta: invertir los grupos cambia el signo.

**Clases:** [Clase 180 — Tests no paramétricos: Mann-Whitney, Wilcoxon, Kruskal-Wallis](../../classes/parte-3-estadistica-inferencial/180-tests-no-parametricos-mann-whitney-wilcoxon-kruskal-wallis/README.md)

**Términos asociados:** [δ de Cliff](simbolos.md#t-decliff) · [`U`](u.md#t-u) · [`W`](w.md#t-w) · [Tamaño del efecto](t.md#t-tamanodelefecto)

**Contenidos asociados:** Mann-Whitney U (Wilcoxon rank-sum); Wilcoxon signed-rank; Kruskal-Wallis H; Dunn's test (post-hoc); Cliff's δ / rank-biserial r

**Fuentes de la clase 180:**

- Bruce & Bruce, **cap. 3** — *Resampling and Non-parametric Tests*.
- Conover, W.J. (1999), *Practical Nonparametric Statistics* (3rd ed.) — referencia canónica.
- Romano et al. (2006) — interpretación de Cliff's δ.
- [`scipy.stats.mannwhitneyu`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mannwhitneyu.html), [`wilcoxon`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wilcoxon.html), [`kruskal`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kruskal.html).
- [scikit-posthocs](https://scikit-posthocs.readthedocs.io/) — Dunn, Conover, Nemenyi.

<a id="t-ratelimiting"></a>

## Rate limiting

Política del servidor: máximo N requests/seg/usuario. Excederlo → 429. **Respétalo** con delays y retries exponenciales.

Es el límite que un servidor pone a la cantidad de pedidos para protegerse y repartir su capacidad. Al excederlo suele responder 429, a veces con el encabezado `Retry-After` que indica cuánto esperar. Tu cliente debe respetarlo: espaciar pedidos, limitar la concurrencia y reintentar con esperas crecientes. Revisá la cuota en la documentación antes de recorrer muchas páginas. Guardar respuestas en caché evita pedir dos veces lo mismo.

**Ejemplo:** `Retry(total=3, backoff_factor=1, status_forcelist=[429, 500, 502, 503])`

**Cuidado:** Insistir sin pausa puede terminar en un bloqueo de tu clave o dirección.

**Clases:** [Clase 047 — APIs REST con requests](../../classes/parte-0-prerrequisitos/047-apis-rest-con-requests/README.md)

**Términos asociados:** [Status code](s.md#t-statuscode) · [Paginación](p.md#t-paginacion) · [Semáforo](s.md#t-semaforo) · [`Session`](s.md#t-session)

**Contenidos asociados:** Métodos HTTP: GET, POST, PUT, DELETE; Status codes: 2xx/3xx/4xx/5xx; Params, headers, body; Autenticación: Bearer token, API key; Paginación: offset/limit, cursor, link header; Rate limiting + retry exponencial; `requests.Session` para reuso

**Fuentes de la clase 047:**

- [requests docs](https://requests.readthedocs.io/)
- [urllib3 Retry](https://urllib3.readthedocs.io/en/2.7.0/reference/urllib3.util.html#urllib3.util.Retry)
- [GitHub REST API](https://docs.github.com/en/rest)
- [HTTP status codes (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [httpx docs](https://www.python-httpx.org/)
- [asyncio + Jupyter (autoawait)](https://ipython.readthedocs.io/en/9.12.0/interactive/autoawait.html)

<a id="t-ratio"></a>

## Ratio

`π_nueva(a∣s) / π_vieja(a∣s)`: cuánto cambió la probabilidad de esa acción.

En PPO es el cociente entre las probabilidades que la policy nueva y la vieja asignan a una acción tomada. Vale uno si no cambió, más de uno si la acción ahora es más probable y menos de uno si lo es menos. Permite reutilizar datos de la policy anterior. PPO recorta este cociente dentro de un margen para quitar el incentivo a alejarse demasiado en una sola actualización.

**Cuidado:** El recorte no garantiza que la policy se mantenga cerca: conviene monitorear la divergencia.

**Clases:** [Clase 165 — RL moderno: A3C, PPO, SAC (vista general)](../../classes/parte-2-deep-learning/165-rl-moderno-a3c-ppo-sac-vista-general/README.md)

**Términos asociados:** [Advantage (`A`)](a.md#t-advantagea) · [Actor](a.md#t-actor) · [Policy (`π`)](p.md#t-policy) · [Entropía](e.md#t-entropia)

**Fuentes de la clase 165:**

- Mnih et al. (2016), *Asynchronous Methods for Deep Reinforcement Learning (A3C)*, ICML.
- Schulman et al. (2017), *PPO*.
- Haarnoja et al. (2018), *Soft Actor-Critic*, ICML.
- [Stable-Baselines3 docs](https://stable-baselines3.readthedocs.io/).
- Sutton & Barto, capítulos avanzados.

<a id="t-rbf"></a>

## RBF

Similitud que cae con la distancia.

Son las siglas de función de base radial: una similitud que depende solo de la distancia entre dos puntos y disminuye al alejarse. La versión gaussiana es el kernel no lineal más usado en SVM. Probala cuando una frontera recta no alcanza. Escalá las variables antes, porque las distancias gobiernan todo, y ajustá gamma para controlar el alcance de cada punto junto con C.

**Clases:** [Clase 078 — SVM no lineal: kernel polinomial y RBF](../../classes/parte-1-machine-learning-clasico/078-svm-no-lineal-kernel-polinomial-rbf/README.md)

**Términos asociados:** [Kernel RBF (Gaussian)](k.md#t-kernelrbfgaussian) · [`gamma` (γ)](g.md#t-gamma) · [Kernel trick](k.md#t-kerneltrick) · [Distancia euclídea](d.md#t-distanciaeuclidea)

**Contenidos asociados:** Datos no linealmente separables (moons, circles); Polynomial features manuales vs kernel trick; Kernel polinomial: `degree`, `coef0`, `gamma`; Kernel RBF (Gaussian): `gamma` como inverso del ancho; `C` (regularización) × `gamma` (forma); Complejidad O(n²)–O(n³) y `LinearSVC` / `SGDClassifier` para N grande

**Fuentes de la clase 078:**

- Géron, **cap. 5** — *Nonlinear SVM Classification* y *The Kernel Trick*.
- [sklearn — SVC](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.SVC.html)
- [sklearn — RBF kernel intuition](https://scikit-learn.org/1.8/auto_examples/svm/plot_rbf_parameters.html)
- [sklearn — Kernel approximation (Nystroem)](https://scikit-learn.org/1.8/modules/kernel_approximation.html)

<a id="t-rcparams"></a>

## `rcParams`

Dict global con defaults de matplotlib: `plt.rcParams['figure.figsize'] = (10, 5)`. Modificar afecta todos los plots subsiguientes hasta reset.

Es la configuración global de matplotlib: un diccionario que define tamaños, fuentes, colores, grillas y muchas otras opciones por defecto. Cambiarlo una vez evita repetir argumentos en cada gráfico y mantiene coherencia visual. Para cambios acotados existe rc_context, y para volver a los valores originales, rcdefaults. Las hojas de estilo son conjuntos de estos mismos parámetros. Consultá una clave para ver su valor actual.

**Ejemplo:** Fijar al inicio del script un tamaño de fuente común para todas las figuras.

**Cuidado:** Un cambio global persiste en la sesión y puede afectar gráficos que no esperabas, algo típico en notebooks.

**Clases:** [Clase 035 — Matplotlib: anatomía figura/axes](../../classes/parte-0-prerrequisitos/035-matplotlib-anatomia-figura-axes/README.md) · [Clase 039 — Matplotlib: stylesheets](../../classes/parte-0-prerrequisitos/039-matplotlib-stylesheets/README.md)

**Términos asociados:** [Stylesheet](s.md#t-stylesheet) · [rcParams override en context](r.md#t-rcparamsoverrideencontext) · [`.mplstyle`](simbolos.md#t-mplstyle)

**Contenidos asociados:** Figure (canvas) → Axes (gráfico) → Artist (elementos); pyplot vs OO API; `fig, ax = plt.subplots()`; `fig.savefig` y formatos; Liberar memoria: `plt.close(fig)`; `plt.rcParams` y stylesheets

**Fuentes de la clase 035:**

- VanderPlas, **cap. 4** § 4.1.
- [matplotlib quick start](https://matplotlib.org/3.10.8/users/explain/quick_start.html)
- [Anatomy of a figure (matplotlib gallery)](https://matplotlib.org/3.10.8/gallery/showcase/anatomy.html)

<a id="t-rcparamsoverrideencontext"></a>

## rcParams override en context

`with plt.rc_context({'figure.figsize': (12, 6)}):` aplica overrides temporales sobre el style activo.

Con rc_context cambiás algunos parámetros durante un bloque y se restauran al terminar. Es la opción más precisa cuando querés conservar el estilo vigente y ajustar un par de cosas para una figura. Evita modificar el estado global y olvidarse de revertirlo. Recibe un diccionario con las claves y valores a modificar, y al salir del bloque todo vuelve como estaba, incluso si ocurrió un error dentro.

**Ejemplo:** Agrandar la fuente únicamente para el gráfico que irá en una diapositiva.

**Cuidado:** Las claves deben ser nombres válidos de rcParams; y la figura tiene que crearse dentro del bloque.

**Clases:** [Clase 039 — Matplotlib: stylesheets](../../classes/parte-0-prerrequisitos/039-matplotlib-stylesheets/README.md)

**Términos asociados:** [`rcParams`](r.md#t-rcparams) · [`plt.style.context(name)`](p.md#t-pltstylecontextname) · [Context manager](c.md#t-contextmanager)

**Contenidos asociados:** `plt.style.available`; `plt.style.use(...)` global; `with plt.style.context(...)`; Archivo `.mplstyle` propio; Stylesheets comunes; rcParams override puntual

**Fuentes de la clase 039:**

- VanderPlas, **cap. 4** § 4.11.
- [matplotlib stylesheets gallery](https://matplotlib.org/3.10.8/gallery/style_sheets/style_sheets_reference.html)

<a id="t-reranking"></a>

## Re-ranking

Reordenar pocos candidatos con un modelo más preciso.

Es una segunda etapa de recuperación: primero un método rápido trae un conjunto de candidatos y después un modelo más preciso, a menudo un cross-encoder que lee consulta y documento juntos, los vuelve a ordenar. Resuelve el compromiso entre velocidad y calidad, porque aplicar el modelo caro a toda la colección sería inviable. Usalo en RAG cuando los fragmentos correctos aparecen entre los candidatos pero no en los primeros puestos.

**Cuidado:** No puede rescatar un documento que la primera etapa no trajo: revisá antes el recall.

**Clases:** [Clase 152 — RAG básico y embeddings (+ hybrid search, re-ranking, MCP)](../../classes/parte-2-deep-learning/152-rag-basico-y-embeddings/README.md)

**Términos asociados:** [BM25](b.md#t-bm25) · [Similitud coseno](s.md#t-similitudcoseno) · [Recall@k](r.md#t-recallk)

**Fuentes de la clase 152:**

- Lewis et al. (2020), *Retrieval-Augmented Generation*, NeurIPS — paper original.
- Reimers & Gurevych (2019), *Sentence-BERT*, EMNLP.
- Robertson & Zaragoza (2009), *BM25 and Beyond*.
- Anthropic (2024), *Model Context Protocol* — <https://modelcontextprotocol.io/>.
- [LlamaIndex docs](https://docs.llamaindex.ai/), [LangChain docs](https://docs.langchain.com/).

<a id="t-react"></a>

## ReAct

Alternar razonamiento, acción y observación.

Es un patrón para agentes que alterna razonamiento, acción y observación: el modelo explica qué necesita, pide una herramienta, lee el resultado y vuelve a razonar hasta responder. Resuelve tareas donde cada paso depende de lo que se descubrió antes. Hoy suele implementarse con las llamadas a herramientas nativas de cada API. Usalo para búsquedas encadenadas o diagnósticos; no hace falta si los pasos son siempre los mismos.

**Cuidado:** El razonamiento escrito no garantiza corrección: verificá acciones y resultados.

**Clases:** [Clase 154 — Agentes: tool use, ReAct, multi-agent](../../classes/parte-2-deep-learning/154-agentes-tool-use-react-multi-agent/README.md)

**Términos asociados:** [Agente](a.md#t-agente) · [Observación](o.md#t-observacion) · [Tool](t.md#t-tool) · [`max_iterations`](m.md#t-maxiterations)

**Fuentes de la clase 154:**

- Yao et al. (2023), *ReAct: Synergizing Reasoning and Acting*, ICLR.
- Schick et al. (2023), *Toolformer*, NeurIPS.
- Anthropic (2024), *Building Effective Agents* — patterns guide.
- [LangGraph docs](https://langchain-ai.github.io/langgraph/), [CrewAI](https://www.crewai.com/), [AutoGen](https://microsoft.github.io/autogen/).

<a id="t-readtextwritetext"></a>

## `read_text` / `write_text`

One-liners para texto: `Path('x.txt').write_text(contenido, encoding='utf-8')`. Para binario: `read_bytes` / `write_bytes`. Para JSON/CSV usa librerías especializadas.

Simplifican el caso más común: leer o escribir un archivo entero. Cada método abre, opera y cierra por vos, sin necesidad de `with`. Indicá siempre la codificación para que el resultado no dependa de la configuración de la máquina. Usalos con archivos que entran cómodos en memoria. Para procesar línea por línea o agregar al final, abrí el archivo con `open`. Escribir reemplaza el contenido anterior.

**Ejemplo:** `texto = Path("notas.txt").read_text(encoding="utf-8")` carga todo el archivo en una cadena.

**Cuidado:** Llamar `write_text` sobre un archivo existente creyendo que agrega al final.

**Clases:** [Clase 011 — pathlib, lectura y escritura de archivos](../../classes/parte-0-prerrequisitos/011-pathlib-lectura-y-escritura-de-archivos/README.md)

**Términos asociados:** [Ruta](r.md#t-ruta) · [Codificación](c.md#t-codificacion) · [Context manager](c.md#t-contextmanager)

**Contenidos asociados:** `Path` vs strings; Operador `/` para componer; `read_text` / `write_text` / `read_bytes`; `glob` y `rglob`; `mkdir(parents=True, exist_ok=True)`; `Path(__file__).parent` y `resolve()`

**Fuentes de la clase 011:**

- [`pathlib` docs](https://docs.python.org/3.12/library/pathlib.html)
- [PEP 428 — Object-oriented filesystem paths](https://peps.python.org/pep-0428/)
- [Apache Arrow / Parquet](https://arrow.apache.org/docs/python/parquet.html)

<a id="t-recall"></a>

## Recall

De los positivos que existen, qué fracción encontré.

Responde cuántos de los casos importantes logró capturar el modelo. Es verdaderos positivos dividido todos los positivos reales. Priorizalo cuando un caso perdido es mucho peor que una falsa alarma, como en un tamizaje de salud. Subís el recall bajando el umbral, normalmente a costa de precision. Fijá junto al negocio el mínimo aceptable y la cantidad de alarmas que el equipo puede atender.

**Clases:** [Clase 065 — Precision/Recall tradeoff](../../classes/parte-1-machine-learning-clasico/065-precision-recall-tradeoff/README.md) · [Clase 220 — Métricas: MAP@k, NDCG, recall@k](../../classes/parte-6-sistemas-de-recomendacion/220-metricas-map-k-ndcg-recall-k/README.md)

**Términos asociados:** [Precision](p.md#t-precision) · [TPR](t.md#t-tpr) · [FN](f.md#t-fn) · [Umbral](u.md#t-umbral)

**Contenidos asociados:** Threshold de decisión: el default `0` no es sagrado; `decision_function` vs `predict_proba` vs `predict`; `precision_recall_curve`; Elegir threshold según restricción de negocio; `average_precision_score` (AP); Cuándo PR > ROC

**Fuentes de la clase 065:**

- Géron, **cap. 3** § *Precision/Recall Tradeoff* y § *The ROC Curve*.
- [scikit-learn — `precision_recall_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.precision_recall_curve.html)
- [scikit-learn — `average_precision_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.average_precision_score.html)
- [scikit-learn — Precision-Recall example](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)

<a id="t-recallk"></a>

## Recall@k

Proporción de documentos relevantes que aparecen entre los `k` primeros.

Mide qué proporción de todos los documentos relevantes de una consulta aparece entre los primeros k resultados. Permite evaluar la recuperación de un RAG por separado de la redacción del LLM. Se calcula con un conjunto de preguntas cuyos documentos correctos marcaste de antemano, y se promedia. Usalo para elegir tamaño de fragmento, modelo de embeddings o búsqueda híbrida, siempre sobre las mismas preguntas.

**Ejemplo:** Si una pregunta tiene dos fragmentos relevantes y entre los k primeros aparece uno, su recall es la mitad.

**Cuidado:** Subir k nunca baja el recall, pero mete más ruido y costo en el contexto; además no dice en qué orden llegaron.

**Clases:** [Clase 152 — RAG básico y embeddings (+ hybrid search, re-ranking, MCP)](../../classes/parte-2-deep-learning/152-rag-basico-y-embeddings/README.md)

**Términos asociados:** [Re-ranking](r.md#t-reranking) · [BM25](b.md#t-bm25) · [Similitud coseno](s.md#t-similitudcoseno)

**Fuentes de la clase 152:**

- Lewis et al. (2020), *Retrieval-Augmented Generation*, NeurIPS — paper original.
- Reimers & Gurevych (2019), *Sentence-BERT*, EMNLP.
- Robertson & Zaragoza (2009), *BM25 and Beyond*.
- Anthropic (2024), *Model Context Protocol* — <https://modelcontextprotocol.io/>.
- [LlamaIndex docs](https://docs.llamaindex.ai/), [LangChain docs](https://docs.langchain.com/).

<a id="t-recallscoreytrueypred"></a>

## `recall_score(y_true, y_pred)`

`TP / (TP + FN)`. "De los positivos reales, cuántos encontré". Costo de FN alto (cáncer, fraude) → maximizar recall.

Calcula en scikit-learn qué proporción de los positivos reales encontró el modelo. Le pasás las etiquetas reales y las clases ya predichas. Usala cuando perder un caso es lo más grave y comparala con la precision, ya que predecir todo como positivo da recall máximo sin utilidad. En multiclase elegí el tipo de promedio según si querés que cada clase o cada muestra pese igual.

**Clases:** [Clase 065 — Precision/Recall tradeoff](../../classes/parte-1-machine-learning-clasico/065-precision-recall-tradeoff/README.md)

**Términos asociados:** [Recall](r.md#t-recall) · [`precision_score(y_true, y_pred)`](p.md#t-precisionscoreytrueypred) · [FN](f.md#t-fn) · [TPR](t.md#t-tpr)

**Contenidos asociados:** Threshold de decisión: el default `0` no es sagrado; `decision_function` vs `predict_proba` vs `predict`; `precision_recall_curve`; Elegir threshold según restricción de negocio; `average_precision_score` (AP); Cuándo PR > ROC

**Fuentes de la clase 065:**

- Géron, **cap. 3** § *Precision/Recall Tradeoff* y § *The ROC Curve*.
- [scikit-learn — `precision_recall_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.precision_recall_curve.html)
- [scikit-learn — `average_precision_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.average_precision_score.html)
- [scikit-learn — Precision-Recall example](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)

<a id="t-recompensa"></a>

## Recompensa

Número que dice cuán bueno fue el paso.

Es el número que el entorno entrega después de una acción y que indica cuán bueno fue ese paso. Es la señal que define el objetivo: el agente intenta maximizar su suma a futuro, no cada valor aislado. Pensala con cuidado cuando formulás un problema de refuerzo. Una recompensa escasa dificulta el aprendizaje, y agregar premios intermedios ayuda pero puede desviar lo que se optimiza.

**Cuidado:** El agente puede explotar atajos que suman puntos sin cumplir lo que vos querías.

**Clases:** [Clase 161 — RL: aprendizaje por recompensa, Gymnasium (Farama)](../../classes/parte-2-deep-learning/161-rl-aprendizaje-por-recompensa-openai-gymnasium/README.md)

**Términos asociados:** [Retorno](r.md#t-retorno) · [Entorno](e.md#t-entorno) · [Episodio](e.md#t-episodio)

**Fuentes de la clase 161:**

- Géron, **cap. 18** — *Reinforcement Learning*.
- Sutton & Barto (2018), *Reinforcement Learning: An Introduction* (2nd ed.) — biblia del RL.
- [Gymnasium docs](https://gymnasium.farama.org/).
- [Stable-Baselines3 docs](https://stable-baselines3.readthedocs.io/).

<a id="t-reconstruccion"></a>

## Reconstrucción

Volver a las columnas originales desde la versión comprimida.

Reconstruir es volver desde la representación comprimida a las columnas originales para ver cuánto se perdió. En PCA se hace con inverse_transform, que combina los componentes conservados y devuelve una aproximación. La diferencia entre original y reconstruido es el error de reconstrucción: útil para elegir cuántos componentes mantener, comprimir o detectar filas que no siguen el patrón habitual. Cuantos más componentes conservás, menor tiende a ser ese error.

**Cuidado:** La información descartada no se recupera; medí el error también en datos que no usaste para ajustar.

**Clases:** [Clase 092 — PCA: proyección, varianza explicada, incremental, randomized, kernel](../../classes/parte-1-machine-learning-clasico/092-pca-proyeccion-varianza-explicada-incremental-randomized-kernel/README.md)

**Términos asociados:** [Varianza explicada](v.md#t-varianzaexplicada) · [Proyectar](p.md#t-proyectar) · [Componente principal](c.md#t-componenteprincipal) · [Error de reconstrucción](e.md#t-errordereconstruccion)

**Fuentes de la clase 092:**

- Géron, A. *Hands-On Machine Learning*, 3ª ed., **cap. 8 — Dimensionality Reduction**, secciones "PCA", "Randomized PCA", "Incremental PCA", "Kernel PCA".
- scikit-learn user guide: <https://scikit-learn.org/1.8/modules/decomposition.html#pca>
- Halko, Martinsson & Tropp (2011), *Finding structure with randomness* — paper original de Randomized SVD.
- Schölkopf, Smola & Müller (1998), *Nonlinear component analysis as a kernel eigenvalue problem*.

<a id="t-recursivecte"></a>

## Recursive CTE

CTE que se referencia a sí misma. Útil para jerarquías (árbol organizacional), grafos, generar series (calendario diario). Sintaxis: `WITH RECURSIVE t AS (caso_base UNION ALL caso_recursivo)`.

Permite recorrer estructuras de profundidad desconocida, como quién reporta a quién o categorías dentro de categorías. Se define con un caso base, que aporta las primeras filas, y una parte recursiva que se une con lo obtenido en el paso anterior, hasta que no aparecen filas nuevas. También sirve para generar secuencias, como un calendario para rellenar días sin datos. Usala cuando un número fijo de `JOIN` no alcanza porque no sabés cuántos niveles hay.

**Ejemplo:** `WITH RECURSIVE n(x) AS (SELECT 1 UNION ALL SELECT x+1 FROM n WHERE x < 10) SELECT x FROM n`

**Cuidado:** Sin condición de corte, o con ciclos en los datos, puede no terminar.

**Clases:** [Clase 044 — SQL avanzado: CTEs, window functions, subqueries correlacionadas](../../classes/parte-0-prerrequisitos/044-sql-avanzado-ctes-window-functions-subqueries-correlacionadas/README.md)

**Términos asociados:** [CTE (Common Table Expression)](c.md#t-ctecommontableexpression) · [CTE](c.md#t-cte) · [Subquery](s.md#t-subquery)

**Contenidos asociados:** CTEs: `WITH name AS (...)`; Múltiples CTEs encadenadas; Recursive CTEs; Window functions: `OVER (PARTITION BY ... ORDER BY ...)`; `ROW_NUMBER`, `RANK`, `DENSE_RANK`; `LAG`, `LEAD`: comparar con fila anterior/siguiente; Subqueries correlacionadas

**Fuentes de la clase 044:**

- Tanimura, *SQL for Data Scientists*, caps. 4-5.
- [PostgreSQL window functions tutorial](https://www.postgresql.org/docs/current/tutorial-window.html)
- [Modern SQL — CTEs](https://modern-sql.com/feature/with)

<a id="t-recurso"></a>

## Recurso

CPU o GPU reservada para un trial.

En una búsqueda distribuida, recurso es la capacidad reservada para ejecutar cada trial, como núcleos de CPU o GPU. Con esa declaración, Ray Tune sabe cuántas pruebas puede correr a la vez sin sobrecargar la máquina o el cluster. Pedí lo que realmente usa tu entrenamiento: reservar de más deja hardware ocioso y reservar de menos provoca competencia o falta de memoria.

**Ejemplo:** Si cada trial reserva media GPU, dos pueden compartir una, siempre que ambos quepan en su memoria.

**Cuidado:** La fracción de GPU organiza la planificación; no limita automáticamente la memoria que usa tu código.

**Clases:** [Clase 106 — Ray Tune: HPO distribuido y a escala](../../classes/parte-2-deep-learning/106-ray-tune-hpo-distribuido/README.md)

**Términos asociados:** [Trainable](t.md#t-trainable) · [Scheduler](s.md#t-scheduler) · [Trial](t.md#t-trial)

**Fuentes de la clase 106:**

- Liaw et al. (2018), *Tune: A Research Platform for Distributed Model Selection and Training*.
- Li et al. (2018), *ASHA*.
- Jaderberg et al. (2017), *Population Based Training*, DeepMind.
- [Ray Tune docs](https://docs.ray.io/en/releases-2.57.0/tune/index.html).

<a id="t-referencia"></a>

## Referencia

Los datos contra los que comparás, normalmente los de entrenamiento.

Para decir que algo cambió necesitás contra qué comparar. La referencia es el conjunto de datos que representa el comportamiento esperado, habitualmente el de entrenamiento, y las métricas de drift miden cuánto se aleja de él lo que llega ahora. Elegila a conciencia y guardala versionada junto al modelo. En dominios con estacionalidad puede convenir comparar contra un período equivalente, porque de lo contrario cada temporada parecería una anomalía.

**Cuidado:** Si la referencia se actualiza sola, un deterioro lento puede pasar inadvertido.

**Clases:** [Clase 059 — Launch, monitoreo y mantenimiento de modelos](../../classes/parte-1-machine-learning-clasico/059-launch-monitoreo-y-mantenimiento/README.md) · [Clase 202 — Monitoreo: data drift, model drift, alertas](../../classes/parte-4-mlops/202-monitoreo-data-drift-model-drift-alertas/README.md)

**Términos asociados:** [Data drift](d.md#t-datadrift) · [Actual](a.md#t-actual) · [PSI](p.md#t-psi) · [Data drift (covariate shift)](d.md#t-datadriftcovariateshift)

**Contenidos asociados:** Pipeline de deploy: `joblib.dump`, contenedor, endpoint; Data drift (inputs cambian) vs. model drift (performance baja); Métricas de drift: PSI, KS-test, distancia de Wasserstein; Retraining: calendario, trigger por drift, trigger por KPI; Estrategias de release: shadow, canary, A/B; Alertas y observabilidad; Model Cards y Datasheets; Governance y rollback

**Fuentes de la clase 059:**

- Géron, **cap. 2** § *Launch, Monitor, and Maintain Your System*.
- Mitchell et al. (2019). [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993). FAT* 2019.
- Gebru et al. (2018). [*Datasheets for Datasets*](https://arxiv.org/abs/1803.09010).
- [HuggingFace Model Cards guide](https://huggingface.co/docs/hub/model-cards).
- [Google `model-card-toolkit`](https://github.com/tensorflow/model-card-toolkit).
- [EU AI Act — documentación técnica (Anexo IV)](https://artificialintelligenceact.eu/).

<a id="t-refittruedefault"></a>

## `refit=True` (default)

Tras encontrar la mejor combinación, re-entrena el estimador sobre **todo** el train set con esos hparams. Por eso `best_estimator_` viene listo para predecir.

Indica que, al terminar la búsqueda, scikit-learn vuelva a entrenar la mejor configuración con todos los datos que le pasaste a `fit`. Los modelos de cada fold solo usaron una parte, así que este paso aprovecha todo el entrenamiento y deja el buscador listo para predecir. Mantenelo activado en el caso normal. Desactivarlo ahorra tiempo si solo querés los resultados. Con varias métricas, hay que decir cuál decide.

**Ejemplo:** `busqueda.fit(X_train, y_train)` y luego `busqueda.predict(X_test)`

**Cuidado:** El reentrenamiento no incluye el test, y no debería incluirlo antes de evaluar.

**Clases:** [Clase 057 — Fine-tuning: grid search y randomized search](../../classes/parte-1-machine-learning-clasico/057-fine-tuning-grid-search-randomized-search/README.md)

**Términos asociados:** [`best_estimator_`](b.md#t-bestestimator) · [`best_params_`](b.md#t-bestparams) · [`GridSearchCV(estimator, param_grid, cv, scoring, n_jobs)`](g.md#t-gridsearchcvestimatorparamgridcvscoringnjobs)

**Contenidos asociados:** Hiperparámetros vs parámetros; `param_grid` y `scoring`; `cv` y `n_jobs=-1`; `GridSearchCV`; `RandomizedSearchCV` con distribuciones (`randint`, `loguniform`); Pipelines + HPO con sintaxis `step__hparam`; Inspeccionar `cv_results_`

**Fuentes de la clase 057:**

- Géron, **cap. 2** § *Fine-Tune Your Model*.
- [sklearn — `GridSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.GridSearchCV.html)
- [sklearn — `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.RandomizedSearchCV.html)
- [sklearn — Successive Halving (experimental)](https://scikit-learn.org/1.8/modules/grid_search.html#successive-halving-user-guide)
- [Optuna docs](https://optuna.readthedocs.io/) — TPE, pruners, dashboard.
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.

<a id="t-regex"></a>

## Regex

Un patrón que describe la forma de un texto.

Es un lenguaje compacto para describir patrones: dígitos, letras, repeticiones, posiciones y grupos. Permite validar formatos, buscar, extraer y reemplazar sin enumerar todos los casos posibles. En pandas lo usan contains, extract y replace. Conviene escribir los patrones como cadenas crudas, probarlos con ejemplos que deben y no deben coincidir, y preferir métodos simples cuando alcanzan. En Python el módulo re ofrece las mismas capacidades.

**Ejemplo:** Un patrón de cuatro dígitos seguidos permite localizar años dentro de un texto.

**Cuidado:** Caracteres como el punto o los paréntesis tienen significado especial y hay que escaparlos para buscarlos literalmente.

**Clases:** [Clase 030 — Pandas: operaciones vectorizadas sobre strings](../../classes/parte-0-prerrequisitos/030-pandas-operaciones-vectorizadas-sobre-strings/README.md)

**Términos asociados:** [`.str.extract(pattern)`](simbolos.md#t-strextractpattern) · [Accessor `.str`](a.md#t-accessorstr) · [String](s.md#t-string)

**Contenidos asociados:** Accessor `.str`; Casos típicos: lower, strip, replace, contains; Regex con `.str.extract` y grupos nombrados; `.str.split(expand=True)` → DataFrame; `dtype='string'` (nullable) vs object; `Categorical` para baja cardinalidad

**Fuentes de la clase 030:**

- VanderPlas, **cap. 3** § 3.11.
- [pandas Text data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/text.html)
- [pandas Categorical](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/categorical.html)
- [Python `re` HOWTO](https://docs.python.org/3.12/howto/regex.html)

<a id="t-registro"></a>

## Registro

Un bloque de bytes dentro del archivo, normalmente un ejemplo.

En un archivo TFRecord, los datos se guardan como una sucesión de registros: bloques de bytes, cada uno con su longitud y controles de integridad. Normalmente cada registro contiene un ejemplo serializado. Esa estructura permite leer secuencialmente grandes volúmenes sin cargar todo el archivo. El registro no describe su contenido: para interpretarlo necesitás conocer cómo fue serializado y qué campos espera el parser.

**Cuidado:** Al estar pensado para lectura secuencial, no sirve para acceder directamente a un ejemplo cualquiera.

**Clases:** [Clase 125 — TFRecord](../../classes/parte-2-deep-learning/125-tfrecord/README.md)

**Términos asociados:** [Serializar](s.md#t-serializar) · [Protobuf](p.md#t-protobuf) · [Checksum (CRC)](c.md#t-checksumcrc) · [Schema](s.md#t-schema) · [Shard](s.md#t-shard)

**Fuentes de la clase 125:**

- Géron, **cap. 13** — *The TFRecord Format*.
- [TF — TFRecord and tf.train.Example](https://www.tensorflow.org/tutorials/load_data/tfrecord).
- [WebDataset](https://github.com/webdataset/webdataset) — alternativa PyTorch.
- [Hugging Face datasets](https://huggingface.co/docs/datasets/) — alternativa moderna multi-framework.

<a id="t-regla1paddingporlaizquierda"></a>

## Regla 1 — padding por la izquierda

Si los arrays tienen distinta cantidad de dimensiones, la shape del menor se rellena con `1`s a la izquierda. `(4,)` operado con `(3, 4)` se trata como `(1, 4)` vs `(3, 4)`.

Es el primer paso para comparar formas con distinta cantidad de dimensiones. A la más corta se le agregan unos al principio hasta igualar el largo, sin cambiar sus datos. Equivale a alinear las shapes por la derecha. Entenderlo explica por qué un vector de una dimensión se comporta como fila al operar con una matriz. Si querías que actúe como columna, tenés que agregar el eje vos.

**Ejemplo:** `(3,)` junto a `(4, 3)` se interpreta como `(1, 3)`.

**Cuidado:** Esperar que NumPy agregue la dimensión a la derecha.

**Clases:** [Clase 017 — NumPy: broadcasting](../../classes/parte-0-prerrequisitos/017-numpy-broadcasting/README.md)

**Términos asociados:** [Broadcasting](b.md#t-broadcasting) · [Regla 2 — estirar dim 1](r.md#t-regla2estirardim1) · [`np.newaxis` (alias `None`)](n.md#t-npnewaxisaliasnone)

**Contenidos asociados:** Las 3 reglas; Vector + matriz; `np.newaxis` / `None`; Caso canónico: centrar/escalar; Outer product sin loop; ValueError común: "operands could not be broadcast together"

**Fuentes de la clase 017:**

- VanderPlas, **cap. 2** § 2.5 *Broadcasting*.
- [NumPy broadcasting docs](https://numpy.org/doc/2.4/user/basics.broadcasting.html)

<a id="t-regla2estirardim1"></a>

## Regla 2 — estirar dim 1

En cada dimensión donde los tamaños difieren, si uno es `1` se estira al otro. `(3, 1)` y `(3, 4)` → ambos `(3, 4)` (la primera se estira en eje 1).

Después de igualar la cantidad de dimensiones, cada par se compara. Si son iguales no pasa nada; si uno es 1, ese único valor se reutiliza a lo largo del tamaño del otro. La repetición es virtual, sin copiar la entrada. Ambos arrays pueden estirarse en ejes diferentes, y así una columna combinada con una fila produce una grilla completa.

**Ejemplo:** `(3, 1)` con `(1, 4)` produce un resultado `(3, 4)`.

**Cuidado:** Obtener una matriz por accidente al sumar una columna con un vector plano.

**Clases:** [Clase 017 — NumPy: broadcasting](../../classes/parte-0-prerrequisitos/017-numpy-broadcasting/README.md)

**Términos asociados:** [Broadcasting](b.md#t-broadcasting) · [Regla 3 — fallo](r.md#t-regla3fallo) · [Outer product vía broadcasting](o.md#t-outerproductviabroadcasting)

**Contenidos asociados:** Las 3 reglas; Vector + matriz; `np.newaxis` / `None`; Caso canónico: centrar/escalar; Outer product sin loop; ValueError común: "operands could not be broadcast together"

**Fuentes de la clase 017:**

- VanderPlas, **cap. 2** § 2.5 *Broadcasting*.
- [NumPy broadcasting docs](https://numpy.org/doc/2.4/user/basics.broadcasting.html)

<a id="t-regla3fallo"></a>

## Regla 3 — fallo

Si en alguna dimensión los tamaños son distintos y **ninguno es 1**, lanza `ValueError: operands could not be broadcast together`. No hay forma de inferir qué hacer.

Es la protección contra combinaciones sin sentido claro. Si en un eje las dos dimensiones son distintas y ninguna vale 1, NumPy no inventa cómo emparejar los elementos y lanza `ValueError`. Cuando aparezca, escribí ambas shapes alineadas por la derecha y buscá el eje que choca. La solución puede ser trasponer, agregar una dimensión o descubrir que los datos no corresponden.

**Ejemplo:** Operar `(3,)` con `(4,)` falla.

**Cuidado:** Usar `reshape` solo para que desaparezca el error puede emparejar datos que no deben ir juntos.

**Clases:** [Clase 017 — NumPy: broadcasting](../../classes/parte-0-prerrequisitos/017-numpy-broadcasting/README.md)

**Términos asociados:** [Broadcasting](b.md#t-broadcasting) · [`shape`](s.md#t-shape) · [Regla 2 — estirar dim 1](r.md#t-regla2estirardim1)

**Contenidos asociados:** Las 3 reglas; Vector + matriz; `np.newaxis` / `None`; Caso canónico: centrar/escalar; Outer product sin loop; ValueError común: "operands could not be broadcast together"

**Fuentes de la clase 017:**

- VanderPlas, **cap. 2** § 2.5 *Broadcasting*.
- [NumPy broadcasting docs](https://numpy.org/doc/2.4/user/basics.broadcasting.html)

<a id="t-regresion"></a>

## Regresión

Predecir un número.

Es el tipo de tarea supervisada en la que querés predecir una cantidad numérica y no una categoría. El modelo aprende la relación entre las columnas de entrada y un valor conocido, y luego estima ese valor para filas nuevas. Se evalúa midiendo cuánto se aleja la predicción de la realidad, por ejemplo con MAE o RMSE. Usala cuando las distancias entre respuestas tienen sentido: equivocarse por poco es mejor que equivocarse por mucho.

**Ejemplo:** Estimar el precio de una vivienda a partir de su superficie y ubicación es un problema de regresión.

**Cuidado:** La regresión logística, pese a su nombre, se usa para clasificar.

**Clases:** [Clase 082 — Regresión con árboles](../../classes/parte-1-machine-learning-clasico/082-regresion-con-arboles/README.md)

**Términos asociados:** [Hoja de regresión](h.md#t-hojaderegresion) · [MSE de un nodo](m.md#t-msedeunnodo) · [RMSE](r.md#t-rmse) · [Extrapolar](e.md#t-extrapolar)

**Fuentes de la clase 082:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow*, 3ra ed., **cap. 6 — sección "Regression"**.
- scikit-learn: [`DecisionTreeRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeRegressor.html).
- scikit-learn user guide: [Decision Trees — Regression](https://scikit-learn.org/1.8/modules/tree.html#regression).

<a id="t-regularizacion"></a>

## Regularización

Restricción explícita sobre los parámetros del modelo para que no se ajuste al ruido. En lineales: penalizar la norma de los coeficientes (`Ridge` = L2, `Lasso` = L1). En árboles: limitar profundidad. En redes: dropout, weight decay. Controla la **variance** a costa de aceptar algo más de **bias**.

Frena la tendencia de un modelo flexible a ajustarse al ruido, imponiendo un costo o un límite a su complejidad. En modelos lineales penaliza el tamaño de los coeficientes, en árboles limita su crecimiento y en redes usa técnicas como dropout. Se acepta un poco más de sesgo a cambio de menor varianza. La intensidad es un hiperparámetro que se elige con validación. En recomendadores evita que los factores memoricen pocas calificaciones.

**Ejemplo:** `Ridge(alpha=1.0)`; en cambio, en `LogisticRegression` un `C` menor regulariza más.

**Cuidado:** Demasiada regularización produce subajuste, y en modelos penalizados conviene escalar las variables.

**Clases:** [Clase 051 — Desafíos del ML: overfitting, underfitting, datos insuficientes](../../classes/parte-1-machine-learning-clasico/051-desafios-del-ml-overfitting-underfitting-datos-insuficientes/README.md) · [Clase 217 — Factorización de matrices: SVD, ALS](../../classes/parte-6-sistemas-de-recomendacion/217-factorizacion-de-matrices-svd-als/README.md)

**Términos asociados:** [Overfitting](o.md#t-overfitting) · [Bias-variance tradeoff](b.md#t-biasvariancetradeoff) · [`StandardScaler`](s.md#t-standardscaler) · [Hiperparámetro](h.md#t-hiperparametro)

**Contenidos asociados:** Datos insuficientes; Datos no representativos (sampling bias); Datos de mala calidad (outliers, NaN, ruido); Features irrelevantes / feature engineering; Overfitting; Underfitting; Regularización (L1/L2, early stopping, dropout)

**Fuentes de la clase 051:**

- Géron, **cap. 1** § "Main challenges of machine learning" y § "Testing and validating".
- [sklearn — Validation curves](https://scikit-learn.org/1.8/modules/learning_curve.html)
- [sklearn — Underfitting vs. overfitting](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_underfitting_overfitting.html)
- Banko & Brill (2001), *Scaling to very very large corpora for natural language disambiguation*.
- Halevy, Norvig & Pereira (2009), *The Unreasonable Effectiveness of Data*.

<a id="t-regularizar"></a>

## Regularizar

Penalizar al modelo por usar coeficientes grandes.

Combate el sobreajuste poniendo un precio a la complejidad. En lugar de minimizar solo el error, el entrenamiento suma una penalización, habitualmente sobre el tamaño de los coeficientes, y así prefiere soluciones más moderadas y estables. Usalo con muchas variables, pocos datos o colinealidad. Su intensidad se elige por validación. Escalá antes las variables para que la penalización las trate de forma comparable.

**Cuidado:** Demasiada regularización produce subajuste.

**Clases:** [Clase 073 — Regularización: Ridge, Lasso, Elastic Net](../../classes/parte-1-machine-learning-clasico/073-regularizacion-ridge-lasso-elastic-net/README.md) · [Clase 081 — Regularización de árboles](../../classes/parte-1-machine-learning-clasico/081-regularizacion-de-arboles/README.md) · [Clase 116 — Regularización: L1/L2, dropout, max-norm, MC dropout (+ Stochastic Depth, DropPath)](../../classes/parte-2-deep-learning/116-regularizacion-l1-l2-dropout-max-norm-mc-dropout/README.md)

**Términos asociados:** [`alpha`](a.md#t-alpha) · [L2 (Ridge)](l.md#t-l2ridge) · [L1 (Lasso)](l.md#t-l1lasso) · [Overfitting](o.md#t-overfitting)

**Fuentes de la clase 073:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3.ª ed.), **cap. 4** — sección "Regularized Linear Models".
- scikit-learn — [Linear Models: Ridge, Lasso, Elastic Net](https://scikit-learn.org/1.8/modules/linear_model.html#ridge-regression).
- Hastie, Tibshirani, Friedman — *The Elements of Statistical Learning*, cap. 3.4 (Shrinkage Methods).
- Zou & Hastie (2005), "Regularization and variable selection via the elastic net".

<a id="t-relevante"></a>

## Relevante

Ítem que de verdad le interesó al usuario en test.

En evaluación de recomendadores es un ítem que cuenta como acierto porque la persona mostró interés en el período de prueba: lo compró, lo vio o lo calificó bien según el criterio elegido. Las métricas como precision, recall o NDCG dependen de esa definición, que hay que fijar antes. Lo no observado se trata como no relevante, aunque quizá habría gustado de haberse mostrado.

**Cuidado:** Cambiar el criterio de relevancia cambia las métricas: documentalo.

**Clases:** [Clase 220 — Métricas: MAP@k, NDCG, recall@k](../../classes/parte-6-sistemas-de-recomendacion/220-metricas-map-k-ndcg-recall-k/README.md)

**Términos asociados:** [`@k`](simbolos.md#t-k) · [AP / MAP](a.md#t-apmap) · [NDCG](n.md#t-ndcg) · [Top-N](t.md#t-topn) · [Hit rate@10](h.md#t-hitrate10)

**Contenidos asociados:** Por qué NO usar RMSE de rating; Precision@k vs recall@k; MAP@k: precision promediada por posición; NDCG@k con descuento `log2(i+1)`; Leave-one-out vs temporal split; Coverage + diversity (beyond accuracy)

**Fuentes de la clase 220:**

- Aggarwal *Recommender Systems: The Textbook* (Springer, 2016), **cap. 7** — *Evaluating Recommender Systems*.
- Järvelin, K. & Kekäläinen, J. *Cumulated Gain-Based Evaluation of IR Techniques* (ACM TOIS 2002) — paper original de NDCG.
- [`recmetrics`](https://github.com/statisticianinstilettos/recmetrics) — libreria con todas implementadas.
- *Beyond accuracy: evaluating recommender systems by coverage and serendipity* (Ge et al., RecSys 2010).

<a id="t-reliabilitydiagram"></a>

## Reliability diagram

Gráfico de fracción observada de positivos vs score promedio en bins. Diagonal = perfecto. Curva en S (sigmoide) = probabilidades apretadas hacia el centro (falta de confianza), típica de SVM, boosting y a veces Random Forest; S invertida = sobre-confianza.

Permite ver si las probabilidades del modelo cumplen lo que prometen. Agrupás las predicciones en intervalos y, para cada uno, graficás la probabilidad media contra la fracción real de positivos. Los puntos sobre la diagonal indican buena calibración; por debajo, el modelo sobrestima la probabilidad positiva, y por encima, la subestima. Usalo antes de tomar decisiones basadas en probabilidades. La forma depende de cuántos intervalos y casos haya.

**Clases:** [Clase 075 — Regresión logística binaria y softmax](../../classes/parte-1-machine-learning-clasico/075-regresion-logistica-binaria-y-softmax/README.md)

**Términos asociados:** [Calibración](c.md#t-calibracion) · [ECE](e.md#t-ece) · [Brier score](b.md#t-brierscore) · [`CalibratedClassifierCV`](c.md#t-calibratedclassifiercv)

**Contenidos asociados:** Sigmoide y log-odds; Log-loss (cross-entropy binaria); Regularización (`C`, `penalty`); Softmax para multiclase; Softmax vs one-vs-rest; Predict_proba y calibración

**Fuentes de la clase 075:**

- Géron, **cap. 4** § *Logistic Regression* y § *Softmax Regression*.
- [sklearn — Probability calibration](https://scikit-learn.org/1.8/modules/calibration.html)
- [sklearn — `LogisticRegression`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LogisticRegression.html)
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML — paper canónico sobre Platt vs isotonic en RF, SVM, boosting, NB.
- Guo et al. (2017), *On Calibration of Modern Neural Networks* — temperature scaling.

<a id="t-remote"></a>

## Remote

Copia compartida del cache de DVC (S3, GCS, un disco de red).

En DVC es el almacenamiento compartido donde se suben las copias de los datos que tu cache local guarda: un bucket S3 o GCS, o un disco de red. Git comparte los punteros y el remote comparte el contenido, de modo que otra persona clona el repositorio y trae los archivos correspondientes. Con dvc push enviás las versiones nuevas y con dvc pull las recuperás. Es indispensable para trabajar en equipo y como respaldo frente a la pérdida del cache.

**Cuidado:** Si un pull falla, revisá que alguien haya hecho el push de datos y que las credenciales sigan vigentes.

**Clases:** [Clase 194 — Versionado de datos con DVC](../../classes/parte-4-mlops/194-versionado-de-datos-con-dvc/README.md)

**Términos asociados:** [Puntero (`.dvc`)](p.md#t-punterodvc) · [Hash](h.md#t-hash) · [Repositorio (repo)](r.md#t-repositoriorepo) · [Remoto](r.md#t-remoto)

**Contenidos asociados:** El problema: git LFS no escala a TB; Modelo mental DVC: pointer en git + blob en remote; `dvc add` vs `dvc.yaml` stages; Remotes (S3, GCS, Azure, SSH, local); `dvc.lock` — el "lockfile" de tu pipeline; `dvc exp` — branching-less experiments

**Fuentes de la clase 194:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 6** — *Model Development and Offline Evaluation*, sección sobre data versioning.
- [DVC 3.x documentation](https://dvc.org/doc) — empezar por *Get Started*.
- [DVC `dvc.yaml` reference](https://dvc.org/doc/user-guide/project-structure/dvcyaml-files) — todos los campos de stage.
- [Iterative Studio](https://studio.iterative.ai) — UI hosted opcional para visualizar pipelines DVC (no requerida, gratis para repos públicos).
- Comparativa práctica DVC vs LFS vs LakeFS: [*Data versioning landscape 2024*](https://lakefs.io/blog/data-version-control/).

<a id="t-remoto"></a>

## Remoto

Otra copia del repositorio, por ejemplo en GitHub.

Sirve para compartir y respaldar el trabajo. Es otro repositorio, normalmente en un servidor, que el tuyo conoce por un nombre como `origin`. Con `push` enviás tus commits y con `fetch` o `pull` recibís los de otras personas. No se sincroniza solo: vos decidís cuándo. Configuralo al colaborar o cuando no querés depender de un único disco. Si el push es rechazado, suele ser porque hay commits que todavía no tenés.

**Ejemplo:** Subís tu rama a GitHub para que otra persona la revise.

**Cuidado:** Creer que borrar o editar algo localmente cambia el remoto sin hacer push.

**Clases:** [Clase 003 — Git y GitHub para data scientists](../../classes/parte-0-prerrequisitos/003-git-y-github-para-data-scientists/README.md)

**Términos asociados:** [Repositorio](r.md#t-repositorio) · [Commit](c.md#t-commit) · [Working tree / Staging / Repo / Remote](w.md#t-workingtreestagingreporemote)

**Contenidos asociados:** Modelo de git: working tree → staging → repo → remote; Commits atómicos + mensajes convencionales; Branches y merge vs rebase; `.gitignore` para data science; Conflictos: anatomía y resolución; Pull Requests + review en GitHub; `git reflog` — la red de seguridad

**Fuentes de la clase 003:**

- [Pro Git book](https://git-scm.com/book) — cap. 2 *Git Basics*, cap. 3 *Branching*.
- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub CLI manual](https://cli.github.com/manual/)

<a id="t-remuestra"></a>

## Remuestra

Muestra nueva sacada de tus propios datos.

Es una muestra nueva sacada de tus propios datos, usada para imitar la variación del muestreo sin recolectar más. En bootstrap tiene el mismo tamaño que la original y se saca con reemplazo; sobre cada una recalculás el estadístico. La colección de resultados permite estimar el error estándar e intervalos. Respetá la unidad y la dependencia con que se generaron los datos.

**Cuidado:** Más remuestras reducen el ruido de la simulación, pero no agregan información.

**Clases:** [Clase 183 — Bootstrap y permutation tests](../../classes/parte-3-estadistica-inferencial/183-bootstrap-y-permutation-tests/README.md)

**Términos asociados:** [Con reemplazo](c.md#t-conreemplazo) · [Estadístico](e.md#t-estadistico) · [Percentile](p.md#t-percentile) · [Jackknife](j.md#t-jackknife)

**Fuentes de la clase 183:**

- ISLP, **cap. 5** — *Resampling Methods*.
- Efron, B. & Tibshirani, R. (1993), *An Introduction to the Bootstrap*, Chapman & Hall.
- Efron, B. (1987), *Better Bootstrap Confidence Intervals*, JASA — paper original de BCa.
- DiCiccio & Efron (1996), *Bootstrap Confidence Intervals*, Statistical Science.
- [`scipy.stats.bootstrap`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bootstrap.html) y [`permutation_test`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.permutation_test.html).
- [arch.bootstrap](https://arch.readthedocs.io/en/latest/bootstrap/bootstrap.html) — block bootstrap para series temporales.

<a id="t-reparametrizacion"></a>

## Reparametrización

Escribir la muestra como `μ + σ·ε`.

Es el truco que permite entrenar un VAE con backpropagation. Muestrear directamente de la distribución del encoder cortaría el camino del gradiente; en cambio se escribe z como la media más la desviación multiplicada por un ruido normal estándar. El azar queda como una entrada externa y los gradientes pasan por la media y la desviación. Usala cuando necesitás derivar a través de un muestreo continuo.

**Cuidado:** No sirve tal cual para variables discretas, que requieren otras técnicas.

**Clases:** [Clase 157 — Variational Autoencoders (VAE)](../../classes/parte-2-deep-learning/157-variational-autoencoders-vae/README.md)

**Términos asociados:** [Latente `z`](l.md#t-latentez) · [Prior `p(z)`](p.md#t-priorpz) · [ELBO](e.md#t-elbo)

**Fuentes de la clase 157:**

- Géron, **cap. 17** — *Variational Autoencoders*.
- Kingma & Welling (2014), *Auto-Encoding Variational Bayes*, ICLR.
- Higgins et al. (2017), *β-VAE*, ICLR.
- van den Oord et al. (2017), *Neural Discrete Representation Learning (VQ-VAE)*, NeurIPS.

<a id="t-replaybuffer"></a>

## Replay buffer

Memoria de transiciones pasadas de la que se sacan lotes al azar.

Es una memoria donde se guardan transiciones pasadas, con estado, acción, recompensa y estado siguiente, de la que se sacan lotes al azar para entrenar. Rompe la correlación entre pasos consecutivos y permite reutilizar cada experiencia varias veces. Es clave en DQN y en métodos off-policy como SAC. Su tamaño equilibra diversidad, memoria disponible y antigüedad de los datos. Revisalo si el aprendizaje se vuelve inestable.

**Cuidado:** No es adecuado sin más para métodos on-policy, que necesitan datos de la policy actual.

**Clases:** [Clase 164 — TD Learning, Q-Learning, Deep Q-Networks](../../classes/parte-2-deep-learning/164-td-learning-q-learning-deep-q-networks/README.md)

**Términos asociados:** [Error TD (`δ`)](e.md#t-errortd) · [`Q(s,a)`](q.md#t-qsa) · [ε-greedy](simbolos.md#t-greedy)

**Fuentes de la clase 164:**

- Géron, **cap. 18** — *Q-Learning* y *Deep Q-Learning*.
- Watkins (1989), *Learning from Delayed Rewards* (PhD thesis).
- Mnih et al. (2015), *Human-level control through deep reinforcement learning*, Nature — DQN paper.
- van Hasselt et al. (2016), *Deep Reinforcement Learning with Double Q-learning*.

<a id="t-replica"></a>

## Réplica

Una copia del modelo corriendo en una máquina.

Es una copia del modelo corriendo en una máquina. Tener varias reparte la carga y evita que la caída de una detenga el servicio; el autoescalado agrega o quita según la demanda dentro de un mínimo y un máximo. En entrenamiento distribuido, el término nombra cada copia que procesa su porción del lote. Calculá cuántas necesitás a partir de la carga y la capacidad medida de una.

**Cuidado:** Más réplicas implican más costo, y arrancar una nueva tarda: contemplalo ante picos.

**Clases:** [Clase 168 — Despliegue en Vertex AI](../../classes/parte-2-deep-learning/168-despliegue-en-vertex-ai/README.md) · [Clase 172 — Entrenamiento multi-dispositivo, tf.distribute](../../classes/parte-2-deep-learning/172-entrenamiento-multi-dispositivo-tf-distribute/README.md)

**Términos asociados:** [Traffic split](t.md#t-trafficsplit) · [Batch por réplica](b.md#t-batchporreplica) · [Throughput](t.md#t-throughput) · [Servicio administrado](s.md#t-servicioadministrado)

**Fuentes de la clase 168:**

- Géron, **cap. 19** — *Deploying a Model to Vertex AI*.
- [Vertex AI docs](https://cloud.google.com/vertex-ai/docs).
- [SageMaker docs](https://docs.aws.amazon.com/sagemaker/).
- [Modal](https://modal.com/), [Replicate](https://replicate.com/).

<a id="t-repositorio"></a>

## Repositorio

Carpeta cuyo historial administra git.

Es tu carpeta de proyecto con memoria. Git recuerda las versiones que fuiste registrando, así que podés ver qué cambió, recuperar algo anterior y colaborar sin mandar archivos con nombres como `final_v2`. No guarda cada tecla: guarda lo que confirmás con un commit. Usalo desde el comienzo de un proyecto, incluso si trabajás solo. Un servicio como GitHub puede alojar otra copia para compartir y respaldar.

**Ejemplo:** Tu carpeta de análisis tiene git y podés comparar el script de hoy con el de la semana pasada.

**Cuidado:** Confundir git, la herramienta, con GitHub, un sitio que aloja repositorios.

**Clases:** [Clase 003 — Git y GitHub para data scientists](../../classes/parte-0-prerrequisitos/003-git-y-github-para-data-scientists/README.md)

**Términos asociados:** [Repositorio (repo)](r.md#t-repositoriorepo) · [Commit](c.md#t-commit) · [Remoto](r.md#t-remoto)

**Contenidos asociados:** Modelo de git: working tree → staging → repo → remote; Commits atómicos + mensajes convencionales; Branches y merge vs rebase; `.gitignore` para data science; Conflictos: anatomía y resolución; Pull Requests + review en GitHub; `git reflog` — la red de seguridad

**Fuentes de la clase 003:**

- [Pro Git book](https://git-scm.com/book) — cap. 2 *Git Basics*, cap. 3 *Branching*.
- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub CLI manual](https://cli.github.com/manual/)

<a id="t-repositoriorepo"></a>

## Repositorio (repo)

Carpeta con un subdirectorio `.git/` que guarda toda la historia. Características: contenido inmutable identificado por SHA-1, ramas son punteros móviles, lo publicado puede quedar copiado en otros clones; en tu clon, el reflog permite recuperar commits por un tiempo limitado.

Resuelve la pregunta de qué cambió, cuándo y quién lo hizo, y permite volver atrás. En `.git/` se almacenan los objetos que describen archivos, árboles de carpetas y commits, identificados por un hash de su contenido. Como cada clon tiene la historia, podés trabajar sin conexión. Creá uno al iniciar cualquier proyecto de código o análisis. Evitá meter datos pesados o secretos: quitarlos después de publicar es mucho más complicado.

**Ejemplo:** `git init` en la carpeta del proyecto crea el `.git/` y a partir de ahí podés registrar cambios.

**Cuidado:** Borrar `.git/` pensando que es basura: se pierde la historia local.

**Clases:** [Clase 003 — Git y GitHub para data scientists](../../classes/parte-0-prerrequisitos/003-git-y-github-para-data-scientists/README.md)

**Términos asociados:** [Repositorio](r.md#t-repositorio) · [Commit](c.md#t-commit) · [Remoto](r.md#t-remoto) · [Branch (rama)](b.md#t-branchrama)

**Contenidos asociados:** Modelo de git: working tree → staging → repo → remote; Commits atómicos + mensajes convencionales; Branches y merge vs rebase; `.gitignore` para data science; Conflictos: anatomía y resolución; Pull Requests + review en GitHub; `git reflog` — la red de seguridad

**Fuentes de la clase 003:**

- [Pro Git book](https://git-scm.com/book) — cap. 2 *Git Basics*, cap. 3 *Branching*.
- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub CLI manual](https://cli.github.com/manual/)

<a id="t-reproducible"></a>

## Reproducible

Otra persona obtiene el mismo resultado siguiendo los pasos.

Es lo que permite confiar en un resultado y retomarlo meses después. Para lograrlo hacen falta el código, las versiones de las dependencias, los datos o su origen, la configuración, los pasos en orden y, si hay azar, las semillas. Buscala en todo análisis que alguien vaya a revisar o usar para decidir. Una buena prueba es clonar el proyecto en una carpeta limpia, seguir las instrucciones y comparar lo obtenido.

**Ejemplo:** Un compañero crea el entorno desde tu archivo de dependencias, ejecuta un comando y obtiene el mismo reporte.

**Cuidado:** Creer que fijar una semilla alcanza; también influyen datos, versiones y a veces el hardware.

**Clases:** [Clase 004 — Estructura reproducible de proyecto (cookiecutter-data-science)](../../classes/parte-0-prerrequisitos/004-estructura-reproducible-de-proyecto-cookiecutter-data-science/README.md)

**Términos asociados:** [Semilla](s.md#t-semilla) · [`requirements.txt` vs `pyproject.toml` vs `environment.yml`](r.md#t-requirementstxtvspyprojecttomlvsenvironmentyml) · [Pipeline](p.md#t-pipeline) · [Datos crudos](d.md#t-datoscrudos)

**Contenidos asociados:** Estructura CCDS v2; `data/raw` es sagrado; `notebooks/` vs `src/`; `pyproject.toml` como fuente de verdad de deps; `Makefile` como interfaz; Olores típicos

**Fuentes de la clase 004:**

- [cookiecutter-data-science v2 docs](https://cookiecutter-data-science.drivendata.org/)
- Sculley et al., [*Hidden Technical Debt in ML Systems*](https://papers.nips.cc/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html) (NeurIPS 2015).
- [Palmer Penguins dataset](https://github.com/allisonhorst/palmerpenguins)
- [pytest docs](https://docs.pytest.org/)

<a id="t-request"></a>

## Request

El pedido: método, URL, encabezados y a veces un cuerpo.

Es el mensaje que tu programa envía al servidor. Incluye el método, que indica la intención; la URL, con sus parámetros; los encabezados, para formato y autenticación; y a veces un cuerpo con datos. Entender estas partes ayuda a depurar: muchos errores vienen de un parámetro mal puesto o un encabezado faltante. En `requests` usás `params` para la URL y `json` para el cuerpo.

**Ejemplo:** `requests.post(url, json={"nombre": "silla"}, headers=headers, timeout=10)`

**Cuidado:** No pongas credenciales en la URL, porque suele quedar registrada.

**Clases:** [Clase 047 — APIs REST con requests](../../classes/parte-0-prerrequisitos/047-apis-rest-con-requests/README.md)

**Términos asociados:** [Response](r.md#t-response) · [Endpoint](e.md#t-endpoint) · [`requests`](r.md#t-requests) · [Bearer token](b.md#t-bearertoken)

**Contenidos asociados:** Métodos HTTP: GET, POST, PUT, DELETE; Status codes: 2xx/3xx/4xx/5xx; Params, headers, body; Autenticación: Bearer token, API key; Paginación: offset/limit, cursor, link header; Rate limiting + retry exponencial; `requests.Session` para reuso

**Fuentes de la clase 047:**

- [requests docs](https://requests.readthedocs.io/)
- [urllib3 Retry](https://urllib3.readthedocs.io/en/2.7.0/reference/urllib3.util.html#urllib3.util.Retry)
- [GitHub REST API](https://docs.github.com/en/rest)
- [HTTP status codes (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [httpx docs](https://www.python-httpx.org/)
- [asyncio + Jupyter (autoawait)](https://ipython.readthedocs.io/en/9.12.0/interactive/autoawait.html)

<a id="t-requests"></a>

## `requests`

Librería Python de facto para hacer HTTP. API simple: `requests.get(url, params=..., headers=..., timeout=...)`. Soporta auth, cookies y sessions; para reintentos automáticos hay que montar un `HTTPAdapter` con `Retry` de `urllib3`.

Es la librería más usada en Python para hacer pedidos HTTP con poco código. Elegís el método, pasás parámetros y encabezados, y recibís un objeto con estado, encabezados y cuerpo, que podés convertir desde JSON. Usala para consumir APIs o descargar páginas en scripts secuenciales. Indicá siempre un `timeout` y comprobá errores con `raise_for_status`. Para reintentos configurás un adaptador con `Retry` en una `Session`; para muchos pedidos concurrentes, mirá `httpx`.

**Ejemplo:** `r = requests.get(url, params={"page": 1}, timeout=10)` y `r.raise_for_status()`

**Cuidado:** Sin `timeout` el programa puede quedar esperando indefinidamente.

**Clases:** [Clase 047 — APIs REST con requests](../../classes/parte-0-prerrequisitos/047-apis-rest-con-requests/README.md)

**Términos asociados:** [`Session`](s.md#t-session) · [Timeout](t.md#t-timeout) · [Status code](s.md#t-statuscode) · [Response](r.md#t-response) · [Request](r.md#t-request)

**Contenidos asociados:** Métodos HTTP: GET, POST, PUT, DELETE; Status codes: 2xx/3xx/4xx/5xx; Params, headers, body; Autenticación: Bearer token, API key; Paginación: offset/limit, cursor, link header; Rate limiting + retry exponencial; `requests.Session` para reuso

**Fuentes de la clase 047:**

- [requests docs](https://requests.readthedocs.io/)
- [urllib3 Retry](https://urllib3.readthedocs.io/en/2.7.0/reference/urllib3.util.html#urllib3.util.Retry)
- [GitHub REST API](https://docs.github.com/en/rest)
- [HTTP status codes (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [httpx docs](https://www.python-httpx.org/)
- [asyncio + Jupyter (autoawait)](https://ipython.readthedocs.io/en/9.12.0/interactive/autoawait.html)

<a id="t-requestslimits"></a>

## `requests` / `limits`

Lo que se reserva y el máximo permitido.

Controlan cuántos recursos usa cada contenedor en Kubernetes. Requests es lo que se reserva y con lo que el planificador decide en qué nodo cabe el pod; limits es el tope. Superar el de CPU frena el proceso y superar el de memoria puede terminarlo. Además, el autoescalado por porcentaje de CPU se calcula sobre lo pedido. Definilos a partir de mediciones del servicio real.

**Cuidado:** Requests demasiado altos dejan pods sin lugar; un límite de memoria bajo produce reinicios por OOMKilled.

**Clases:** [Clase 200 — Kubernetes para servir modelos a escala](../../classes/parte-4-mlops/200-kubernetes-para-servir-modelos-a-escala/README.md)

**Términos asociados:** [Pod](p.md#t-pod) · [HPA](h.md#t-hpa) · [Probe](p.md#t-probe)

**Contenidos asociados:** Pod, Deployment, ReplicaSet, Service; Probes (liveness, readiness, startup); Resources: requests vs limits; HPA: CPU + custom metrics (latency, queue depth); Rolling update + rollback; Ingress + service mesh (mention)

**Fuentes de la clase 200:**

- Burns et al. *Kubernetes: Up and Running* (3ª ed., O'Reilly, 2022).
- [Kubernetes docs](https://kubernetes.io/docs/concepts/) — *Workloads*, *Services*, *Scheduling, Preemption and Eviction*.
- [Probes guide](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/) — patrones correctos.
- [Horizontal Pod Autoscaler walkthrough](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/).
- [Kind quickstart](https://kind.sigs.k8s.io/docs/user/quick-start/) — cluster local en segundos.

<a id="t-requirementstxtvspyprojecttomlvsenvironmentyml"></a>

## `requirements.txt` vs `pyproject.toml` vs `environment.yml`

Tres formatos, tres ecosistemas. `requirements.txt` (pip; sirve como lockfile si fija versiones exactas). `pyproject.toml` (estándar moderno PEP 621, declarativo). `environment.yml` (conda).

Los tres responden la misma pregunta, qué hace falta para ejecutar el proyecto, pero para herramientas distintas. `requirements.txt` es una lista que `pip` instala línea por línea. `pyproject.toml` describe el proyecto como paquete: nombre, dependencias y configuración de herramientas. `environment.yml` define un entorno de conda, incluyendo la versión de Python y los canales. Elegí según el gestor que use tu equipo, y distinguí entre declarar rangos aceptables y fijar versiones exactas para reproducir.

**Ejemplo:** Un repositorio declara dependencias en `pyproject.toml` y además guarda versiones fijadas para repetir la instalación.

**Cuidado:** Creer que un `requirements.txt` sin versiones garantiza el mismo entorno mañana.

**Clases:** [Clase 001 — Instalación de Python 3.12+ y entornos virtuales (venv, uv, conda)](../../classes/parte-0-prerrequisitos/001-instalacion-de-python-3-12-y-entornos-virtuales-venv-uv-conda/README.md)

**Términos asociados:** [`pyproject.toml`](p.md#t-pyprojecttoml) · [`pip`](p.md#t-pip) · [`conda` / `mamba`](c.md#t-condamamba) · [Reproducible](r.md#t-reproducible)

**Contenidos asociados:** Qué es Python "del sistema" y por qué no tocarlo; Instaladores oficiales vs. `pyenv` / `mise`; `venv` (stdlib); `uv` (Astral); `conda` / `mamba`; `requirements.txt` vs `pyproject.toml` vs `environment.yml`; El bug más común: "pip install funciona pero `import` falla"

**Fuentes de la clase 001:**

- VanderPlas, *Python Data Science Handbook*, **Preface § "Installation Considerations"**.
- [PEP 405](https://peps.python.org/pep-0405/) — `venv` (especificación oficial).
- [Astral uv — Getting started](https://docs.astral.sh/uv/getting-started/).
- [Conda vs pip vs venv](https://www.anaconda.com/blog/understanding-conda-and-pip) — comparación oficial.

<a id="t-resampling"></a>

## Resampling

Cambiar la frecuencia de una serie: diaria→mensual, horaria→semanal. Requiere **agregación** (sum, mean, last, ohlc). Códigos: `'D'`, `'W'`, `'ME'` (month-end), `'h'`, `'min'`.

Cambia la granularidad temporal de una serie agrupando por intervalos regulares. Al bajar la frecuencia tenés que decidir cómo resumir, y al subirla aparecen huecos que podés dejar o rellenar. La función depende de la naturaleza de la variable: los flujos como ventas se suman, los niveles como stock suelen tomarse al cierre. Requiere un índice de fechas o indicar la columna.

**Ejemplo:** Pasar ventas diarias a totales mensuales con la frecuencia de fin de mes.

**Cuidado:** Un período incompleto al principio o al final puede parecer una caída que no existe.

**Clases:** [Clase 031 — Pandas: series de tiempo, resampling, rolling](../../classes/parte-0-prerrequisitos/031-pandas-series-de-tiempo-resampling-rolling/README.md)

**Términos asociados:** [Frecuencia](f.md#t-frecuencia) · [`DatetimeIndex`](d.md#t-datetimeindex) · [Rolling window](r.md#t-rollingwindow) · [Agregar](a.md#t-agregar)

**Contenidos asociados:** `pd.to_datetime` con errors='coerce'; DatetimeIndex y slicing por fecha; Resampling: 'D', 'W', 'ME', 'QE', 'YE', 'h'; Rolling windows; `shift` y `diff`; Timezones: localize → convert

**Fuentes de la clase 031:**

- VanderPlas, **cap. 3** § 3.12.
- [pandas Time Series user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/timeseries.html)

<a id="t-residuo"></a>

## Residuo

Diferencia entre lo predicho y lo real.

Muestra cuánto falló el modelo en cada caso y en qué dirección. Es la diferencia entre el valor predicho y el observado; muchas librerías y textos usan la convención inversa, observado menos predicho, así que aclarala. Graficarlos contra las predicciones o variables revela curvas, varianza cambiante o valores atípicos que una métrica promedio oculta. Si ves un patrón, probablemente falta estructura en el modelo o información en las variables.

**Clases:** [Clase 069 — Regresión lineal: ecuación normal vs gradient descent](../../classes/parte-1-machine-learning-clasico/069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md) · [Clase 079 — SVM para regresión (SVR)](../../classes/parte-1-machine-learning-clasico/079-svm-para-regresion/README.md) · [Clase 088 — Boosting: AdaBoost y Gradient Boosting](../../classes/parte-1-machine-learning-clasico/088-boosting-adaboost-gradient-boosting/README.md) · [Clase 189 — DoubleML / EconML: Machine Learning para causalidad](../../classes/parte-3-estadistica-inferencial/189-doubleml-econml-ml-para-causalidad/README.md)

**Términos asociados:** [MSE](m.md#t-mse) · [MSE (Mean Squared Error)](m.md#t-msemeansquarederror) · [Pérdida `ε`-insensible](p.md#t-perdidainsensible)

**Contenidos asociados:** Hipótesis lineal y notación vectorial; MSE como función de costo; Ecuación normal (forma cerrada); Pseudoinversa SVD; Gradient descent (intuición); Complejidad computacional

**Fuentes de la clase 069:**

- Géron, **cap. 4** § *Linear Regression*, *The Normal Equation*, *Computational Complexity*.
- [sklearn LinearRegression](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LinearRegression.html)
- [NumPy `linalg.pinv`](https://numpy.org/doc/2.4/reference/generated/numpy.linalg.pinv.html)
- [Wikipedia — Moore-Penrose pseudoinverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse)

<a id="t-resource"></a>

## Resource

Dato de lectura identificado por una URI.

En MCP es un dato de solo lectura que el server expone identificado por una URI, como un archivo, un registro o un documento. Resuelve cómo darle contexto a la aplicación sin que sea una acción: leer un recurso no debería cambiar nada. El host decide cuándo cargarlo en la conversación. Usalo para información que se consulta, y reservá las herramientas para operaciones que el modelo pide ejecutar con argumentos.

**Cuidado:** Su contenido puede traer instrucciones maliciosas: tratalo como datos, no como órdenes.

**Clases:** [Clase 153 — MCP (Model Context Protocol): herramientas y datos para LLMs](../../classes/parte-2-deep-learning/153-mcp-model-context-protocol/README.md)

**Términos asociados:** [Tool](t.md#t-tool) · [Server](s.md#t-server) · [Client](c.md#t-client) · [Host](h.md#t-host)

**Fuentes de la clase 153:**

- [MCP spec](https://modelcontextprotocol.io/).
- [MCP servers official repo](https://github.com/modelcontextprotocol/servers).
- [fastmcp](https://github.com/jlowin/fastmcp).
- Anthropic blog (Nov 2024), *Introducing the Model Context Protocol*.

<a id="t-responsabilidad"></a>

## Responsabilidad

Probabilidad de que un punto venga de cada componente, según el modelo.

Es la probabilidad, según el modelo ajustado, de que un punto haya sido generado por cada componente de la mezcla. Para cada punto suman uno. Permite una asignación suave: un caso en el límite puede pertenecer en parte a dos grupos, algo que K-Means no expresa. En scikit-learn se obtiene con predict_proba. Usala para identificar asignaciones dudosas antes de tomar decisiones basadas en el grupo asignado.

**Ejemplo:** Un punto con responsabilidades 0,55 y 0,45 está en una zona ambigua.

**Cuidado:** Son probabilidades condicionadas a que el modelo sea adecuado; no miden si el punto es anómalo.

**Clases:** [Clase 098 — Gaussian Mixture Models](../../classes/parte-1-machine-learning-clasico/098-gaussian-mixture-models/README.md)

**Términos asociados:** [Componente](c.md#t-componente) · [Peso (`π`)](p.md#t-peso) · [Covarianza](c.md#t-covarianza) · [Posterior](p.md#t-posterior)

**Fuentes de la clase 098:**

- Géron, *Hands-On ML* (3ª ed.), cap. 9 § "Gaussian Mixtures".
- scikit-learn — [Gaussian Mixture Models](https://scikit-learn.org/1.8/modules/mixture.html).
- scikit-learn — [`GaussianMixture`](https://scikit-learn.org/1.8/modules/generated/sklearn.mixture.GaussianMixture.html) y [`BayesianGaussianMixture`](https://scikit-learn.org/1.8/modules/generated/sklearn.mixture.BayesianGaussianMixture.html).
- Bishop, *Pattern Recognition and Machine Learning*, cap. 9 (EM y mixtures).

<a id="t-responsable"></a>

## Responsable

Quien decide para qué y cómo se tratan los datos.

Según el GDPR es quien decide para qué se tratan los datos personales y con qué medios. Sobre él recae buena parte de las obligaciones: contar con base legal, informar, atender derechos, aplicar medidas y poder demostrarlo. El rol depende de lo que se decide en los hechos, no solo del nombre en un contrato, y puede ser compartido. Definilo antes de empezar un proyecto.

**Ejemplo:** Una empresa que decide usar datos de sus clientes para un modelo.

**Cuidado:** No confundir con el responsable del despliegue del AI Act.

**Clases:** [Clase 227 — GDPR y AI Act (EU)](../../classes/parte-7-etica-fairness-privacidad/227-gdpr-y-ai-act-eu/README.md)

**Términos asociados:** [Encargado](e.md#t-encargado) · [Dato personal](d.md#t-datopersonal) · [Base legal](b.md#t-baselegal) · [Proveedor / responsable del despliegue](p.md#t-proveedorresponsabledeldespliegue)

**Contenidos asociados:** Bases legales (Art. 6) y categorías especiales (Art. 9) GDPR; Derechos del titular (acceso, supresión, portabilidad, Art. 22); DPIA (Art. 35) — Data Protection Impact Assessment; AI Act: pirámide de riesgo; Sistemas de alto riesgo (Anexo III); GPAI y modelos fundacionales

**Fuentes de la clase 227:**

- [Reglamento UE 2016/679 (GDPR) — texto consolidado en EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679/oj).
- [Reglamento UE 2024/1689 (AI Act) — texto consolidado en EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj).
- [European Data Protection Board — guidelines y decisiones](https://www.edpb.europa.eu/).
- [Council of Europe Framework Convention on AI (2024)](https://www.coe.int/en/web/artificial-intelligence/the-framework-convention-on-artificial-intelligence) — primer tratado internacional vinculante sobre IA.
- Wachter, S., Mittelstadt, B., Floridi, L. *Why a Right to Explanation of Automated Decision-Making Does Not Exist in the General Data Protection Regulation* (IDPL, 2017). <https://academic.oup.com/idpl/article/7/2/76/3860948>.
- Mitchell, M. et al. *Model Cards for Model Reporting* (FAT* 2019) — base de la model card que implementamos.

<a id="t-response"></a>

## Response

La respuesta: código de estado, encabezados y cuerpo.

Es lo que devuelve el servidor tras un pedido: un código de estado, encabezados con información como el tipo de contenido, y un cuerpo. En `requests` accedés con `status_code`, `headers`, `text` o `json()`. El orden sensato es verificar el estado, confirmar que el formato sea el esperado y recién entonces leer los datos. Los encabezados también pueden traer pistas sobre cuotas y paginación.

**Ejemplo:** `r.raise_for_status()` y después `datos = r.json()`

**Cuidado:** `json()` falla si el cuerpo no es JSON válido, como una página de error en HTML.

**Clases:** [Clase 047 — APIs REST con requests](../../classes/parte-0-prerrequisitos/047-apis-rest-con-requests/README.md)

**Términos asociados:** [Request](r.md#t-request) · [Status code](s.md#t-statuscode) · [JSON](j.md#t-json)

**Contenidos asociados:** Métodos HTTP: GET, POST, PUT, DELETE; Status codes: 2xx/3xx/4xx/5xx; Params, headers, body; Autenticación: Bearer token, API key; Paginación: offset/limit, cursor, link header; Rate limiting + retry exponencial; `requests.Session` para reuso

**Fuentes de la clase 047:**

- [requests docs](https://requests.readthedocs.io/)
- [urllib3 Retry](https://urllib3.readthedocs.io/en/2.7.0/reference/urllib3.util.html#urllib3.util.Retry)
- [GitHub REST API](https://docs.github.com/en/rest)
- [HTTP status codes (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [httpx docs](https://www.python-httpx.org/)
- [asyncio + Jupyter (autoawait)](https://ipython.readthedocs.io/en/9.12.0/interactive/autoawait.html)

<a id="t-restrepresentationalstatetransfer"></a>

## REST (REpresentational State Transfer)

Estilo arquitectónico para APIs web sobre HTTP. Recursos identificados por URLs, operaciones por verbos HTTP (GET=leer, POST=crear, PUT=update, DELETE=borrar).

Es una manera de organizar servicios web para que clientes distintos puedan usarlos de forma predecible. Cada recurso tiene una dirección y la acción se indica con el método HTTP: leer, crear, actualizar o borrar. La respuesta trae un código de estado y normalmente un cuerpo en JSON. Cada pedido incluye lo necesario para atenderlo, sin que el servidor recuerde el anterior. Como científico de datos lo vas a usar para obtener datos y para exponer modelos.

**Ejemplo:** `GET /productos/7` lee un producto y `DELETE /productos/7` lo elimina.

**Cuidado:** Muchas APIs que se llaman REST no respetan todas las convenciones; leé su documentación.

**Clases:** [Clase 047 — APIs REST con requests](../../classes/parte-0-prerrequisitos/047-apis-rest-con-requests/README.md)

**Términos asociados:** [API](a.md#t-api) · [Endpoint](e.md#t-endpoint) · [Request](r.md#t-request) · [Response](r.md#t-response) · [Status code](s.md#t-statuscode)

**Contenidos asociados:** Métodos HTTP: GET, POST, PUT, DELETE; Status codes: 2xx/3xx/4xx/5xx; Params, headers, body; Autenticación: Bearer token, API key; Paginación: offset/limit, cursor, link header; Rate limiting + retry exponencial; `requests.Session` para reuso

**Fuentes de la clase 047:**

- [requests docs](https://requests.readthedocs.io/)
- [urllib3 Retry](https://urllib3.readthedocs.io/en/2.7.0/reference/urllib3.util.html#urllib3.util.Retry)
- [GitHub REST API](https://docs.github.com/en/rest)
- [HTTP status codes (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [httpx docs](https://www.python-httpx.org/)
- [asyncio + Jupyter (autoawait)](https://ipython.readthedocs.io/en/9.12.0/interactive/autoawait.html)

<a id="t-restgrpc"></a>

## REST / gRPC

Dos formas de pedir: JSON sobre HTTP, o mensajes binarios Protocol Buffers sobre HTTP/2.

Son dos formas de pedirle predicciones a un servidor. REST envía JSON sobre HTTP: es fácil de leer y probar con herramientas comunes. gRPC envía mensajes binarios definidos con Protocol Buffers sobre HTTP/2: son más compactos y tienen tipos estrictos. Usá REST para integrar y depurar con simplicidad, y gRPC cuando el volumen de datos o la latencia lo justifiquen entre servicios propios.

**Cuidado:** La ventaja depende del tamaño de los datos y de la red: medila en tu caso.

**Clases:** [Clase 166 — TF Serving + gRPC (+ ONNX, TensorRT, vLLM/TGI)](../../classes/parte-2-deep-learning/166-tf-serving-grpc/README.md)

**Términos asociados:** [Servir](s.md#t-servir) · [Latencia P99](l.md#t-latenciap99) · [SavedModel](s.md#t-savedmodel) · [JSON-RPC](j.md#t-jsonrpc)

**Fuentes de la clase 166:**

- Géron, **cap. 19** — *Deploying a Model to a Service*.
- [TF Serving docs](https://www.tensorflow.org/tfx/guide/serving).
- [ONNX docs](https://onnx.ai/), [ONNX Runtime](https://onnxruntime.ai/).
- [Triton Inference Server](https://github.com/triton-inference-server/server).
- [vLLM docs](https://docs.vllm.ai/), [TGI docs](https://huggingface.co/docs/text-generation-inference).

<a id="t-resultadoy"></a>

## Resultado (`Y`)

Lo que querés saber si cambia.

Es la variable que querés saber si cambia por el tratamiento, como las compras o la recuperación de un paciente. Definí cómo y en qué plazo se mide antes de analizar, siempre después del tratamiento. Para cada unidad solo observás el resultado bajo lo que realmente recibió; el que habría tenido con la otra opción queda como contrafactual. Anotalo en el plan.

**Cuidado:** Elegir la métrica o el plazo después de ver los datos favorece conclusiones falsas.

**Clases:** [Clase 188 — Inferencia causal: DAGs, confounders, instrumentos](../../classes/parte-3-estadistica-inferencial/188-inferencia-causal-dags-confounders-instrumentos/README.md)

**Términos asociados:** [Tratamiento (`T`)](t.md#t-tratamientot) · [Contrafactual](c.md#t-contrafactual) · [ATE](a.md#t-ate)

**Fuentes de la clase 188:**

- Pearl, J. (2018), *The Book of Why* — intuición sin matemática pesada.
- Pearl, J., Glymour, M. & Jewell, N. (2016), *Causal Inference in Statistics: A Primer* — el libro técnico corto.
- Hernán, M. & Robins, J. (2024), *Causal Inference: What If*. [Libro gratuito](https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/).
- Chernozhukov et al. (2018), *Double/Debiased Machine Learning for Treatment and Structural Parameters*, Econometrics Journal.
- [doubleml docs](https://docs.doubleml.org/) (Python + R).
- [EconML docs](https://econml.azurewebsites.net/) — Microsoft Research.
- [DoWhy](https://www.pywhy.org/dowhy/) — framework de identificación + estimación + refutación.

<a id="t-retorno"></a>

## Retorno

Suma de recompensas futuras, con descuento.

Es la suma de las recompensas futuras, con un descuento que hace pesar menos las más lejanas. Es lo que el agente busca maximizar, porque una acción que no rinde ahora puede habilitar mucho después. Se calcula fácilmente recorriendo el episodio desde el final hacia atrás. Usalo para evaluar una policy; al comparar resultados aclará si informás el retorno descontado o la suma simple.

**Cuidado:** Maximizar la recompensa inmediata puede dar un retorno peor.

**Clases:** [Clase 161 — RL: aprendizaje por recompensa, Gymnasium (Farama)](../../classes/parte-2-deep-learning/161-rl-aprendizaje-por-recompensa-openai-gymnasium/README.md)

**Términos asociados:** [Recompensa](r.md#t-recompensa) · [Retorno (`G_t`)](r.md#t-retornogt) · [`V(s)`](v.md#t-vs) · [`γ`](simbolos.md#t-`γ`)

**Fuentes de la clase 161:**

- Géron, **cap. 18** — *Reinforcement Learning*.
- Sutton & Barto (2018), *Reinforcement Learning: An Introduction* (2nd ed.) — biblia del RL.
- [Gymnasium docs](https://gymnasium.farama.org/).
- [Stable-Baselines3 docs](https://stable-baselines3.readthedocs.io/).

<a id="t-retornogt"></a>

## Retorno (`G_t`)

Suma descontada de recompensas desde el paso `t` hasta el final.

Es la suma descontada de recompensas desde el paso t hasta el final del episodio. En REINFORCE pondera cada acción con lo que ocurrió después de ella, no con lo anterior, que esa acción no pudo causar. Se obtiene recorriendo las recompensas hacia atrás: cada retorno es la recompensa del paso más el siguiente retorno descontado. Usalo cuando entrenás con episodios completos.

**Ejemplo:** Para el último paso, el retorno es solo la última recompensa.

**Cuidado:** Es insesgado pero muy variable; restar un baseline o usar un critic reduce el ruido.

**Clases:** [Clase 162 — Policy gradients](../../classes/parte-2-deep-learning/162-policy-gradients/README.md)

**Términos asociados:** [Retorno](r.md#t-retorno) · [Baseline (`b`)](b.md#t-baselineb) · [Policy (`π`)](p.md#t-policy) · [`γ`](simbolos.md#t-`γ`)

**Fuentes de la clase 162:**

- Géron, **cap. 18** — *Policy Gradients*.
- Williams (1992), *Simple Statistical Gradient-Following Algorithms (REINFORCE)*.
- Sutton & Barto (2018), cap. 13.

<a id="t-retracing"></a>

## Retracing

Construir otro grafo porque cambió la "firma" de los argumentos.

Un grafo trazado vale para una firma de argumentos: tipos, formas y ciertos valores de Python. Si llamás la función con una firma nueva, TensorFlow tiene que volver a trazar y construir otro grafo. Si pasa en casi cada llamada, perdés la ventaja de compilar y hasta podés ir más lento. Se evita pasando tensores en lugar de números de Python, o fijando input_signature con las formas admitidas.

**Cuidado:** Los valores de Python como argumentos son una causa típica de trazados repetidos.

**Clases:** [Clase 120 — Funciones y grafos (autograph)](../../classes/parte-2-deep-learning/120-funciones-y-grafos-autograph/README.md)

**Términos asociados:** [Tracing](t.md#t-tracing) · [AutoGraph](a.md#t-autograph) · [Tensor simbólico](t.md#t-tensorsimbolico) · [`shape`](s.md#t-shape)

**Fuentes de la clase 120:**

- Géron, **cap. 12** — *TF Functions and Graphs*.
- [TF — Better performance with tf.function](https://www.tensorflow.org/guide/function).
- [TF — AutoGraph](https://www.tensorflow.org/guide/autograph).

<a id="t-retrainingtrigger"></a>

## Retraining trigger

Regla que decide cuándo reentrenar. Tres familias: (a) calendario fijo (cada N días), (b) drift detectado (PSI > 0.25), (c) caída de KPI de negocio (conversion baja > X%).

Un modelo envejece, y sin una regla explícita se reentrena tarde o por costumbre. El disparador define de antemano qué condición pone en marcha un nuevo entrenamiento: una fecha, un cambio de distribución en las entradas o una caída del indicador de negocio. El calendario es simple y predecible; el drift anticipa problemas sin etiquetas; el indicador de negocio mide lo que importa, pero llega más tarde. Podés combinarlos según el costo de reentrenar.

**Cuidado:** Reentrenar no garantiza mejorar: validá el modelo nuevo antes de reemplazar al actual.

**Clases:** [Clase 059 — Launch, monitoreo y mantenimiento de modelos](../../classes/parte-1-machine-learning-clasico/059-launch-monitoreo-y-mantenimiento/README.md)

**Términos asociados:** [Data drift](d.md#t-datadrift) · [Concept drift](c.md#t-conceptdrift) · [Governance](g.md#t-governance) · [Champion](c.md#t-champion)

**Contenidos asociados:** Pipeline de deploy: `joblib.dump`, contenedor, endpoint; Data drift (inputs cambian) vs. model drift (performance baja); Métricas de drift: PSI, KS-test, distancia de Wasserstein; Retraining: calendario, trigger por drift, trigger por KPI; Estrategias de release: shadow, canary, A/B; Alertas y observabilidad; Model Cards y Datasheets; Governance y rollback

**Fuentes de la clase 059:**

- Géron, **cap. 2** § *Launch, Monitor, and Maintain Your System*.
- Mitchell et al. (2019). [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993). FAT* 2019.
- Gebru et al. (2018). [*Datasheets for Datasets*](https://arxiv.org/abs/1803.09010).
- [HuggingFace Model Cards guide](https://huggingface.co/docs/hub/model-cards).
- [Google `model-card-toolkit`](https://github.com/tensorflow/model-card-toolkit).
- [EU AI Act — documentación técnica (Anexo IV)](https://artificialintelligenceact.eu/).

<a id="t-retrieval"></a>

## Retrieval

Buscar rápido los candidatos de un catálogo grande.

Es la etapa de recuperación de candidatos: entre un catálogo enorme encuentra en poco tiempo unos cientos de ítems prometedores, normalmente buscando los vectores más cercanos al del usuario o la consulta. Después una etapa de reordenamiento aplica modelos más costosos. Usalo cuando puntuar todo con el modelo completo no es viable. Lo importante acá es el recall: lo que no entra se pierde.

**Cuidado:** Medí cuánto pierde la búsqueda rápida frente a la exacta.

**Clases:** [Clase 222 — Librerías: LightFM, Implicit, Surprise](../../classes/parte-6-sistemas-de-recomendacion/222-librerias-lightfm-implicit-surprise/README.md)

**Términos asociados:** [Índice aproximado](i.md#t-indiceaproximado) · [Cascada](c.md#t-cascada) · [Re-ranking](r.md#t-reranking) · [Recall@k](r.md#t-recallk)

**Contenidos asociados:** Surprise: explicit, didáctica; Implicit: ALS/BPR Cython; LightFM: CF + features; TF Recommenders + Spotlight; Spark `pyspark.ml.recommendation.ALS`; Vector DBs (FAISS, Milvus, Pinecone)

**Fuentes de la clase 222:**

- [Surprise docs](https://surprise.readthedocs.io/).
- [Implicit docs](https://implicit.readthedocs.io/) + [GitHub](https://github.com/benfred/implicit).
- [LightFM docs](https://making.lyst.com/lightfm/docs/home.html).
- [TensorFlow Recommenders](https://www.tensorflow.org/recommenders) — two-tower + ranking.
- [FAISS docs](https://github.com/facebookresearch/faiss) — vector similarity search.

<a id="t-rewardmodel"></a>

## Reward model

Red que pone un puntaje a una respuesta.

Es una red que recibe un prompt y una respuesta y devuelve un puntaje que estima cuánto la preferiría una persona. Se entrena con comparaciones y, en RLHF, guía la optimización de la política mediante refuerzo. Permite evaluar respuestas nuevas sin consultar a un anotador cada vez. DPO evita entrenarlo como paso separado. Revisá periódicamente que sus puntajes sigan reflejando lo que de verdad querés.

**Cuidado:** El modelo optimizado puede explotar sus errores y subir el puntaje sin mejorar: reward hacking.

**Clases:** [Clase 150 — DPO y RLHF: alineamiento de LLMs](../../classes/parte-2-deep-learning/150-dpo-rlhf-alineamiento-de-llms/README.md)

**Términos asociados:** [Preferencia](p.md#t-preferencia) · [DPO](d.md#t-dpo) · [Política (`π`)](p.md#t-politica) · [Recompensa](r.md#t-recompensa)

**Fuentes de la clase 150:**

- Ouyang et al. (2022), *Training language models to follow instructions with human feedback (InstructGPT)*, NeurIPS.
- Rafailov et al. (2023), *Direct Preference Optimization*, NeurIPS.
- Ethayarajh et al. (2024), *KTO*, NeurIPS.
- Hong et al. (2024), *ORPO*.
- [TRL docs](https://huggingface.co/docs/trl).

<a id="t-rmse"></a>

## RMSE

Tamaño típico del error, en las unidades de `y`; más bajo es mejor.

La raíz del error cuadrático medio resume cuánto se equivoca un modelo de regresión. Se elevan las diferencias al cuadrado, se promedian y se saca la raíz, con lo que vuelve a las unidades del objetivo. Al cuadrar, los errores grandes pesan mucho más. Usala cuando esos errores son especialmente costosos. Compará con un baseline y sobre los mismos datos. Si hay atípicos que no querés que dominen, mirá también MAE.

**Ejemplo:** `root_mean_squared_error(y_val, pred)` en scikit-learn.

**Cuidado:** Valores de objetivos con escalas distintas no son comparables entre sí.

**Clases:** [Clase 051 — Desafíos del ML: overfitting, underfitting, datos insuficientes](../../classes/parte-1-machine-learning-clasico/051-desafios-del-ml-overfitting-underfitting-datos-insuficientes/README.md)

**Términos asociados:** [MAE](m.md#t-mae) · [Métrica vs función de costo](m.md#t-metricavsfunciondecosto) · [Baseline](b.md#t-baseline) · [`scoring`](s.md#t-scoring)

**Contenidos asociados:** Datos insuficientes; Datos no representativos (sampling bias); Datos de mala calidad (outliers, NaN, ruido); Features irrelevantes / feature engineering; Overfitting; Underfitting; Regularización (L1/L2, early stopping, dropout)

**Fuentes de la clase 051:**

- Géron, **cap. 1** § "Main challenges of machine learning" y § "Testing and validating".
- [sklearn — Validation curves](https://scikit-learn.org/1.8/modules/learning_curve.html)
- [sklearn — Underfitting vs. overfitting](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_underfitting_overfitting.html)
- Banko & Brill (2001), *Scaling to very very large corpora for natural language disambiguation*.
- Halevy, Norvig & Pereira (2009), *The Unreasonable Effectiveness of Data*.

<a id="t-rmspe"></a>

## RMSPE

Raíz del error cuadrático medio: tamaño típico de la brecha.

Sirve para medir qué tan lejos queda el control sintético de la unidad tratada. Se calcula la brecha en cada período, se eleva al cuadrado, se promedia y se saca la raíz, de modo que queda en las unidades de la variable y castiga más las brechas grandes. Antes de la intervención indica la calidad del ajuste. En las pruebas con placebos se usa la razón entre el valor posterior y el previo, para comparar con justicia unidades que se ajustan mejor o peor.

**Cuidado:** Un RMSPE previo alto significa que los donantes no sirven para reproducir a la tratada.

**Clases:** [Clase 191 — Synthetic Control Method dedicado (pysyncon, SparseSC)](../../classes/parte-3-estadistica-inferencial/191-synthetic-control-method-pysyncon/README.md)

**Términos asociados:** [Control sintético](c.md#t-controlsintetico) · [Placebo](p.md#t-placebo) · [Donantes](d.md#t-donantes) · [RMSE](r.md#t-rmse)

**Fuentes de la clase 191:**

- Abadie, Diamond & Hainmueller (2010), *Synthetic Control Methods for Comparative Case Studies*, JASA.
- Doudchenko & Imbens (2016), *Balancing, Regression, Difference-in-Differences and Synthetic Control Methods*.
- Arkhangelsky et al. (2021), *Synthetic Difference-in-Differences*, AER.
- [pysyncon](https://github.com/sdfordham/pysyncon).
- [SparseSC (Microsoft)](https://github.com/microsoft/SparseSC).
- Google CausalImpact (R / Python ports).

<a id="t-robotstxt"></a>

## `robots.txt`

Archivo en raíz del dominio (`/robots.txt`) que declara qué paths pueden crawlear los bots. Estandarizado en la RFC 9309 (`Crawl-delay` es una extensión no incluida); respetarlo es **legalmente** importante (variable por jurisdicción) y **éticamente** siempre.

Es un archivo público en la raíz de un sitio donde el dueño indica qué rutas pueden o no recorrer los programas automáticos. Antes de hacer scraping, leelo y respetalo; en Python podés interpretarlo con `urllib.robotparser`. No es un mecanismo de seguridad ni concede permiso legal: tenés que revisar además los términos de uso y la normativa aplicable. Que una ruta esté permitida tampoco autoriza a saturar el servidor.

**Ejemplo:** `rp.can_fetch("mi-bot", url)` con un `RobotFileParser`.

**Cuidado:** Los efectos legales dependen de la jurisdicción y del caso; ante dudas, consultá.

**Clases:** [Clase 048 — Web scraping con BeautifulSoup](../../classes/parte-0-prerrequisitos/048-web-scraping-con-beautifulsoup/README.md)

**Términos asociados:** [Web scraping](w.md#t-webscraping) · [Rate limiting](r.md#t-ratelimiting) · [Request](r.md#t-request)

**Contenidos asociados:** HTTP → HTML → parser tree; BeautifulSoup: find vs select; Extracción de texto y atributos; Páginas dinámicas (JS) — `requests` no las renderiza; robots.txt — qué dice y por qué respetar; Ética: ToS, rate limiting, datos personales

**Fuentes de la clase 048:**

- Mitchell, *Web Scraping with Python* 2e, caps. 1-3.
- [BeautifulSoup docs](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [quotes.toscrape.com](https://quotes.toscrape.com/) (sitio para practicar)
- [Google — robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

<a id="t-rocvsprreglapractica"></a>

## ROC vs PR — regla práctica

Usá **ROC** cuando las clases están balanceadas o te importan ambas por igual. Usá **PR** cuando la clase positiva es rara (fraude, enfermedad, clicks) y los falsos positivos en una clase abundante distorsionan el FPR.

Orienta qué curva mirar según lo que querés saber. ROC describe cómo se separan las dos clases mediante tasas por clase; PR se concentra en la calidad y cobertura de las alarmas positivas. Si los positivos son escasos y las falsas alarmas importan, mirá PR; si ambas clases interesan y están parejas, ROC es cómoda. No es excluyente: informar ambas suele aclarar, y la decisión final requiere elegir un umbral.

**Clases:** [Clase 066 — Curva ROC y AUC](../../classes/parte-1-machine-learning-clasico/066-curva-roc-y-auc/README.md)

**Términos asociados:** [Curva ROC (Receiver Operating Characteristic)](c.md#t-curvarocreceiveroperatingcharacteristic) · [Curva Precision-Recall (PR)](c.md#t-curvaprecisionrecallpr) · [Prevalencia](p.md#t-prevalencia) · [Clase minoritaria](c.md#t-claseminoritaria)

**Contenidos asociados:** TPR (recall) y FPR; Curva ROC con `roc_curve`; AUC con `roc_auc_score`; Diagonal de azar y modelo perfecto; ROC vs Precision-Recall; Comparación de modelos

**Fuentes de la clase 066:**

- Géron, **cap. 3** § *The ROC Curve* y § *Precision/Recall Trade-off*.
- [scikit-learn — `roc_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_curve.html)
- [scikit-learn — `roc_auc_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_auc_score.html)
- [scikit-learn — *Precision-Recall vs ROC*](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)
- Saito & Rehmsmeier (2015), *The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets*.

<a id="t-rollback"></a>

## Rollback

Volver a la versión anterior del modelo.

Cuando un despliegue sale mal, lo urgente es dejar de hacer daño, no entender la causa. El rollback devuelve el tráfico a la versión anterior que funcionaba. Para que sea posible tenés que conservar el artefacto previo, su preprocesamiento y su configuración, y haber ensayado el cambio. Usalo ante errores, caídas de métricas o latencia inaceptable, y diagnosticá después con calma. Definí de antemano quién puede ordenarlo y con qué señales.

**Cuidado:** Si cambió el esquema de las entradas, volver atrás solo el modelo puede no alcanzar.

**Clases:** [Clase 059 — Launch, monitoreo y mantenimiento de modelos](../../classes/parte-1-machine-learning-clasico/059-launch-monitoreo-y-mantenimiento/README.md) · [Clase 204 — Shadow deployment y canary releases](../../classes/parte-4-mlops/204-shadow-deployment-y-canary-releases/README.md)

**Términos asociados:** [Governance](g.md#t-governance) · [Canary](c.md#t-canary) · [Model Registry](m.md#t-modelregistry) · [Producción](p.md#t-produccion)

**Contenidos asociados:** Pipeline de deploy: `joblib.dump`, contenedor, endpoint; Data drift (inputs cambian) vs. model drift (performance baja); Métricas de drift: PSI, KS-test, distancia de Wasserstein; Retraining: calendario, trigger por drift, trigger por KPI; Estrategias de release: shadow, canary, A/B; Alertas y observabilidad; Model Cards y Datasheets; Governance y rollback

**Fuentes de la clase 059:**

- Géron, **cap. 2** § *Launch, Monitor, and Maintain Your System*.
- Mitchell et al. (2019). [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993). FAT* 2019.
- Gebru et al. (2018). [*Datasheets for Datasets*](https://arxiv.org/abs/1803.09010).
- [HuggingFace Model Cards guide](https://huggingface.co/docs/hub/model-cards).
- [Google `model-card-toolkit`](https://github.com/tensorflow/model-card-toolkit).
- [EU AI Act — documentación técnica (Anexo IV)](https://artificialintelligenceact.eu/).

<a id="t-rollingwindow"></a>

## Rolling window

Ventana móvil: para cada punto, aplicar función a los últimos N (`.rolling(N).mean()`). Suaviza tendencias, calcula medias móviles.

Calcula una medida sobre un tramo reciente que avanza observación por observación. Suaviza el ruido y muestra la tendencia local, o sigue cómo cambia la variabilidad. La ventana puede definirse como cantidad de filas o como duración si el índice es temporal. Ventanas largas suavizan más pero reaccionan tarde. Al principio hay faltantes hasta juntar los datos mínimos. El argumento min_periods controla ese mínimo.

**Ejemplo:** Una media móvil de siete días atenúa el efecto del día de la semana en datos diarios.

**Cuidado:** La ventana incluye el valor actual; para predecirlo tenés que desplazar con shift antes, o filtrás información.

**Clases:** [Clase 031 — Pandas: series de tiempo, resampling, rolling](../../classes/parte-0-prerrequisitos/031-pandas-series-de-tiempo-resampling-rolling/README.md)

**Términos asociados:** [Ventana móvil](v.md#t-ventanamovil) · [`shift` / `diff` / `pct_change`](s.md#t-shiftdiffpctchange) · [Resampling](r.md#t-resampling) · [Leak temporal](l.md#t-leaktemporal)

**Contenidos asociados:** `pd.to_datetime` con errors='coerce'; DatetimeIndex y slicing por fecha; Resampling: 'D', 'W', 'ME', 'QE', 'YE', 'h'; Rolling windows; `shift` y `diff`; Timezones: localize → convert

**Fuentes de la clase 031:**

- VanderPlas, **cap. 3** § 3.12.
- [pandas Time Series user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/timeseries.html)

<a id="t-ronda"></a>

## Ronda

Enviar el modelo, entrenar localmente y combinar.

Es un ciclo completo del aprendizaje federado: el servidor envía el modelo a un grupo de clientes, cada uno entrena unas épocas con sus datos y devuelve el resultado, que se combina en un modelo nuevo. Se repite muchas veces. La cantidad de clientes y épocas locales equilibra comunicación contra estabilidad. Con datos desiguales, mirá la curva por rondas y no solo el último valor.

**Cuidado:** Demasiadas épocas locales pueden hacer que cada cliente se aleje del objetivo común.

**Clases:** [Clase 226 — Federated learning: intro](../../classes/parte-7-etica-fairness-privacidad/226-federated-learning-intro/README.md)

**Términos asociados:** [Cliente](c.md#t-cliente) · [Servidor](s.md#t-servidor) · [FedAvg](f.md#t-fedavg) · [Non-IID](n.md#t-noniid) · [Epoch](e.md#t-epoch)

**Contenidos asociados:** Setup FL: server + clientes + rondas; FedAvg: muestreo, local epochs, agregación ponderada; Cross-device vs cross-silo; Heterogeneidad: non-IID + system + partial; Ataques: model poisoning, gradient leakage (DLG); Defensas: secure aggregation, DP, Krum/Median

**Fuentes de la clase 226:**

- McMahan, B., Moore, E., Ramage, D., Hampson, S., Arcas, B. *Communication-Efficient Learning of Deep Networks from Decentralized Data* (AISTATS 2017) — el paper original de FedAvg: <https://arxiv.org/abs/1602.05629>.
- Kairouz, P. et al. *Advances and Open Problems in Federated Learning* (FnTML 2021) — survey canónico, 50+ autores: <https://arxiv.org/abs/1912.04977>.
- Zhu, L., Liu, Z., Han, S. *Deep Leakage from Gradients* (NeurIPS 2019) — el ataque de reconstrucción desde gradientes: <https://arxiv.org/abs/1906.08935>.
- Bonawitz, K. et al. *Practical Secure Aggregation for Privacy-Preserving Machine Learning* (CCS 2017) — el protocolo de Google.
- [Flower framework](https://flower.dev/) — librería FL agnóstica al framework ML.
- Li, T., Sahu, A., Talwalkar, A., Smith, V. *Federated Learning: Challenges, Methods, and Future Directions* (IEEE Signal Processing, 2020).

<a id="t-rope"></a>

## RoPE

Codificar la posición rotando pares de componentes de `Q` y `K`.

Rotary Position Embedding incorpora la posición dentro de la atención: rota pares de componentes de cada query y key en un ángulo que depende de dónde está el token. Así el producto punto entre ambas pasa a depender de la distancia relativa. No agrega parámetros que entrenar y es común en modelos de lenguaje modernos. Para extender el contexto más allá del entrenamiento suelen ajustarse sus frecuencias.

**Cuidado:** Extender el largo sin adaptar el modelo puede degradar la calidad.

**Clases:** [Clase 144 — Flash Attention v2/v3, RoPE, GQA: el motor de los LLMs modernos](../../classes/parte-2-deep-learning/144-flash-attention-rope-gqa-llm-engines/README.md)

**Términos asociados:** [Positional encoding](p.md#t-positionalencoding) · [Query (`Q`)](q.md#t-queryq) · [Key (`K`)](k.md#t-keyk)

**Fuentes de la clase 144:**

- Dao et al. (2022, 2023, 2024), *FlashAttention v1/v2/v3*.
- Su et al. (2021), *RoFormer: Enhanced Transformer with Rotary Position Embedding*.
- Ainslie et al. (2023), *GQA: Training Generalized Multi-Query Transformer Models*.
- Touvron et al. (2023), *Llama 2*.

<a id="t-rowgroup"></a>

## Row group

Bloque de filas de un Parquet, con sus columnas separadas.

Es el bloque horizontal en que Parquet divide un archivo; dentro de cada uno los datos se guardan por columna, con sus estadísticas. Permite leer en paralelo y saltear bloques enteros que no pueden cumplir un filtro. Su tamaño es un equilibrio: grupos muy chicos agregan sobrecarga y comprimen peor; muy grandes reducen la capacidad de descartar. En Polars y PyArrow el parámetro se expresa en filas.

**Cuidado:** Si los valores están mezclados, los rangos se solapan y casi no se puede saltear nada.

**Clases:** [Clase 214 — Formatos columnares: Parquet, Avro](../../classes/parte-5-ingenieria-de-datos/214-formatos-columnares-parquet-avro/README.md)

**Términos asociados:** [Estadísticas](e.md#t-estadisticas) · [Predicate pushdown](p.md#t-predicatepushdown) · [Parquet](p.md#t-parquet) · [Almacenamiento columnar](a.md#t-almacenamientocolumnar)

**Contenidos asociados:** Row vs columnar; Parquet anatomy: file > row group > column chunk > page; Compresión: snappy, zstd, gzip, lz4; Dictionary encoding, RLE; Avro: schema-first, row-based, compact binary; Schema evolution: forward/backward/full compat

**Fuentes de la clase 214:**

- [Parquet docs](https://parquet.apache.org/docs/) — file format spec.
- [Avro spec](https://avro.apache.org/docs/) — schema language.
- [PyArrow Parquet API](https://arrow.apache.org/docs/python/parquet.html).
- [Apache Iceberg](https://iceberg.apache.org/) — table format moderno.
- [*CSV is dead, long live Parquet* (mejor para 2026)](https://wesmckinney.com/blog/apache-arrow-pandas-internals/).

<a id="t-ruff"></a>

## ruff

Linter + formatter en un solo binario, escrito en Rust. Reemplaza black + isort + flake8 + (parte de) pylint con un único tool 10–100× más rápido. Config en `[tool.ruff]` de `pyproject.toml`.

Mantiene el código consistente sin discutir detalles a mano. Tiene dos funciones separadas: `ruff check` analiza el código y señala problemas, como imports sin usar, varios corregibles automáticamente; `ruff format` acomoda el estilo. Es muy rápido, así que se puede correr al guardar, antes de commitear y en integración continua. Configurá en el proyecto qué reglas aplicar para que todo el equipo obtenga los mismos avisos. No reemplaza las pruebas ni a un verificador de tipos.

**Ejemplo:** `ruff check .` avisa de un import que quedó sin usar tras un cambio.

**Cuidado:** Pensar que si Ruff no reporta nada el programa es correcto.

**Clases:** [Clase 005 — VS Code / Cursor para Python y Jupyter](../../classes/parte-0-prerrequisitos/005-vs-code-cursor-para-python-y-jupyter/README.md)

**Términos asociados:** [Linter](l.md#t-linter) · [Formateador](f.md#t-formateador) · [`pyproject.toml`](p.md#t-pyprojecttoml) · [mypy](m.md#t-mypy)

**Contenidos asociados:** Selección de intérprete por workspace; Debugger gráfico vs `print`; Notebooks nativos en VS Code; ruff = linter + formatter en uno; Tests integrados (`pytest`); Extensiones esenciales; Cursor: cuándo sí

**Fuentes de la clase 005:**

- [VS Code Python docs](https://code.visualstudio.com/docs/python/python-tutorial)
- [VS Code Jupyter docs](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)
- [ruff docs](https://docs.astral.sh/ruff/)
- [Cursor docs](https://docs.cursor.com/)

<a id="t-ruido"></a>

## Ruido

La parte de `y` que las features no explican.

Es la variación de la respuesta que no se explica con la información disponible: azar, errores de medición, etiquetas equivocadas o factores no registrados. Pone un piso al error alcanzable. Un modelo muy flexible puede intentar ajustarlo y sobreajustar. Mejorar la medición o sumar variables relevantes puede reducir parte de él. En DBSCAN la palabra tiene otro uso: son los puntos que no quedan asignados a ningún cluster.

**Ejemplo:** Dos viviendas con las mismas características registradas que se venden a precios distintos.

**Cuidado:** No consideres error un punto atípico sin investigarlo.

**Clases:** [Clase 051 — Desafíos del ML: overfitting, underfitting, datos insuficientes](../../classes/parte-1-machine-learning-clasico/051-desafios-del-ml-overfitting-underfitting-datos-insuficientes/README.md) · [Clase 096 — DBSCAN](../../classes/parte-1-machine-learning-clasico/096-dbscan/README.md)

**Términos asociados:** [Señal](s.md#t-senal) · [Overfitting](o.md#t-overfitting) · [Bias-variance tradeoff](b.md#t-biasvariancetradeoff)

**Contenidos asociados:** Datos insuficientes; Datos no representativos (sampling bias); Datos de mala calidad (outliers, NaN, ruido); Features irrelevantes / feature engineering; Overfitting; Underfitting; Regularización (L1/L2, early stopping, dropout)

**Fuentes de la clase 051:**

- Géron, **cap. 1** § "Main challenges of machine learning" y § "Testing and validating".
- [sklearn — Validation curves](https://scikit-learn.org/1.8/modules/learning_curve.html)
- [sklearn — Underfitting vs. overfitting](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_underfitting_overfitting.html)
- Banko & Brill (2001), *Scaling to very very large corpora for natural language disambiguation*.
- Halevy, Norvig & Pereira (2009), *The Unreasonable Effectiveness of Data*.

<a id="t-ruidodelaplace"></a>

## Ruido de Laplace

Número aleatorio centrado en cero que se suma al resultado.

Es el mecanismo clásico para publicar un número con privacidad diferencial. Se suma al resultado real un valor aleatorio de la distribución de Laplace, centrado en cero, con escala igual a la sensibilidad dividida por épsilon. Funciona bien en conteos y sumas acotadas sobre grupos grandes; en grupos diminutos el ruido tapa la señal. En producción usá bibliotecas revisadas. A menor épsilon, más ruido.

**Ejemplo:** Un conteo con épsilon 1 recibe ruido de escala 1.

**Cuidado:** Repetir la consulta y promediar elimina el ruido: cada respuesta gasta presupuesto.

**Clases:** [Clase 225 — Privacidad diferencial: intro](../../classes/parte-7-etica-fairness-privacidad/225-privacidad-diferencial-intro/README.md)

**Términos asociados:** [Sensibilidad (`Δf`)](s.md#t-sensibilidadf) · [`ε` (épsilon)](simbolos.md#t-epsilon) · [Presupuesto](p.md#t-presupuesto) · [Datasets vecinos](d.md#t-datasetsvecinos)

**Contenidos asociados:** Anonimización falla (Netflix Prize, AOL search logs); Definición (ε, δ)-DP y datasets vecinos; Sensibilidad `Δf`; Mecanismos Laplace y Gaussiano; Composición y post-processing; DP-SGD (Abadi 2016)

**Fuentes de la clase 225:**

- Dwork, McSherry, Nissim, Smith. [*Calibrating Noise to Sensitivity in Private Data Analysis*](https://link.springer.com/chapter/10.1007/11681878_14) (TCC 2006) — el paper original que define DP.
- Dwork, C., Roth, A. [*The Algorithmic Foundations of Differential Privacy*](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf) (Foundations and Trends, 2014) — el libro de referencia.
- Abadi et al. [*Deep Learning with Differential Privacy*](https://arxiv.org/abs/1607.00133) (CCS 2016) — DP-SGD + moments accountant.
- [Opacus](https://opacus.ai/) — DP-SGD en PyTorch (Meta).
- [TensorFlow Privacy](https://github.com/tensorflow/privacy) — DP-SGD en TF/Keras (Google).
- [IBM diffprivlib](https://github.com/IBM/differential-privacy-library) — mecanismos básicos sklearn-compatible.

<a id="t-ruidoirreducible"></a>

## Ruido irreducible

La parte de `y` que las features no pueden explicar.

Recuerda que existe un límite a lo que cualquier modelo puede acertar con la información disponible. Parte de la variación del objetivo proviene de azar, errores de medición o factores no registrados, y ningún algoritmo la deduce de esas variables. Pensá en él antes de seguir optimizando cuando las mejoras se estancan. Puede reducirse consiguiendo mejores mediciones o variables nuevas, no aumentando la complejidad con las mismas.

**Clases:** [Clase 072 — Curvas de aprendizaje y bias-variance tradeoff](../../classes/parte-1-machine-learning-clasico/072-curvas-de-aprendizaje-bias-variance/README.md)

**Términos asociados:** [Sesgo](s.md#t-sesgo) · [Varianza](v.md#t-varianza) · [Ruido](r.md#t-ruido) · [Bias-variance tradeoff](b.md#t-biasvariancetradeoff)

**Fuentes de la clase 072:**

- Géron, A. *Hands-On Machine Learning*, 3ª ed., **cap. 4 — "Learning Curves"** y **cap. 7 — "Bias/Variance Tradeoff"**.
- scikit-learn user guide: [Validation curves: plotting scores to evaluate models](https://scikit-learn.org/1.8/modules/learning_curve.html).
- API: [`sklearn.model_selection.learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html).

<a id="t-run"></a>

## Run

Una corrida de entrenamiento con todo lo que se anotó de ella.

Es la unidad de registro de un experimento: una ejecución de entrenamiento con sus parámetros, métricas, artefactos y contexto, identificada de forma única. Resuelve el problema de no saber con qué configuración se obtuvo un resultado o un archivo de modelo. En MLflow abrís un run, anotás parámetros antes de entrenar, métricas después y guardás el modelo. Usalo en cuanto compares varias configuraciones o alguien más deba reproducirlas.

**Cuidado:** Para comparar runs, mantené la misma partición de validación y la misma métrica.

**Clases:** [Clase 195 — Versionado de modelos y experimentos con MLflow](../../classes/parte-4-mlops/195-versionado-de-modelos-y-experimentos-con-mlflow/README.md)

**Términos asociados:** [Artefacto](a.md#t-artefacto) · [Alias](a.md#t-alias) · [Model Registry](m.md#t-modelregistry)

**Contenidos asociados:** Tracking server: backend store + artifact store; Runs, experiments, tags; `log_param`, `log_metric`, `log_artifact`, `log_model`; Autolog por framework (sklearn, PyTorch, XGBoost, LightGBM); Model Registry + stages; MLflow Models flavor (`pyfunc`, `sklearn`, `pytorch`, ...)

**Fuentes de la clase 195:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 6** (experimentos) y **cap. 11** (model serving).
- [MLflow Docs](https://mlflow.org/docs/2.19.0/) — Tracking + Model Registry + Models.
- [`mlflow.sklearn.autolog`](https://mlflow.org/docs/2.19.0/python_api/mlflow.sklearn.html#mlflow.sklearn.autolog) — qué se captura automáticamente.
- [MLflow Model Registry](https://mlflow.org/docs/2.19.0/model-registry.html) — stages, aliases (2.5+), webhooks.
- [Comparativa MLflow vs W&B vs Neptune (2024)](https://neptune.ai/blog/mlflow-vs-wandb-vs-neptune) — tomar con grano de sal (parte interesada).

<a id="t-runtime"></a>

## Runtime

El momento en que el programa corre.

Designa lo que ocurre mientras el programa se ejecuta, en contraste con lo que se puede revisar antes. Hay errores que solo aparecen entonces: un archivo que falta, una división por cero, un dato con formato inesperado. Distinguirlo ayuda a entender por qué las anotaciones de tipo no protegen contra entradas incorrectas. Para esos casos hacen falta validaciones, manejo de excepciones y pruebas con datos variados.

**Ejemplo:** El código pasa el verificador, pero falla al abrir un archivo que no existe.

**Cuidado:** La misma palabra también nombra el entorno que ejecuta un programa; mirá el contexto.

**Clases:** [Clase 013 — Type hints y mypy](../../classes/parte-0-prerrequisitos/013-type-hints-y-mypy/README.md)

**Términos asociados:** [Verificación estática](v.md#t-verificacionestatica) · [Excepción](e.md#t-excepcion) · [Type hint](t.md#t-typehint)

**Contenidos asociados:** Sintaxis básica: `x: int`, `-> bool`; Tipos compuestos modernos (3.9+): `list[int]`; `Optional[X]` y `X; `Literal`, `TypedDict`, `Protocol`; `mypy`: instalar y correr; `reveal_type(x)` y `# type: ignore`; Cuándo SÍ y cuándo NO

**Fuentes de la clase 013:**

- Ramalho, *Fluent Python* 2e — cap. 8.
- [`typing` docs](https://docs.python.org/3.12/library/typing.html)
- [mypy docs](https://mypy.readthedocs.io/)
- [PEP 484 — Type Hints](https://peps.python.org/pep-0484/)
- [PEP 604 — `X | Y` syntax](https://peps.python.org/pep-0604/)

<a id="t-ruta"></a>

## Ruta

La dirección de un archivo o carpeta.

Es como le decís al programa dónde está algo en el disco. Se compone de nombres de carpetas separados y, al final, el archivo o carpeta buscada. Los separadores varían entre sistemas, por eso conviene usar `pathlib`, que permite unir partes con `/` y consultar si existe, su extensión o su carpeta contenedora. Puede ser absoluta o relativa. Crear un objeto de ruta no crea el archivo.

**Ejemplo:** `Path("data") / "clientes.csv"` arma la ruta de forma portable.

**Cuidado:** Escribir rutas de Windows con barras invertidas en una cadena normal puede generar secuencias de escape.

**Clases:** [Clase 011 — pathlib, lectura y escritura de archivos](../../classes/parte-0-prerrequisitos/011-pathlib-lectura-y-escritura-de-archivos/README.md)

**Términos asociados:** [Ruta absoluta](r.md#t-rutaabsoluta) · [Ruta relativa](r.md#t-rutarelativa) · [Directorio de trabajo (cwd)](d.md#t-directoriodetrabajocwd)

**Contenidos asociados:** `Path` vs strings; Operador `/` para componer; `read_text` / `write_text` / `read_bytes`; `glob` y `rglob`; `mkdir(parents=True, exist_ok=True)`; `Path(__file__).parent` y `resolve()`

**Fuentes de la clase 011:**

- [`pathlib` docs](https://docs.python.org/3.12/library/pathlib.html)
- [PEP 428 — Object-oriented filesystem paths](https://peps.python.org/pep-0428/)
- [Apache Arrow / Parquet](https://arrow.apache.org/docs/python/parquet.html)

<a id="t-rutaabsoluta"></a>

## Ruta absoluta

Una dirección completa, que no depende del cwd.

Describe la ubicación completa desde la raíz del sistema de archivos, así que apunta al mismo sitio sin importar desde dónde ejecutes. En Windows suele empezar con la letra de unidad y en Linux o macOS con `/`. Es útil para mensajes de error, registros o configuraciones propias de una máquina. En código compartido conviene calcularla a partir de una base en vez de escribirla fija.

**Ejemplo:** `Path("datos.csv").resolve()` devuelve la ubicación completa correspondiente.

**Cuidado:** Que funcione en tu computadora no implica que esa ruta exista en otra.

**Clases:** [Clase 011 — pathlib, lectura y escritura de archivos](../../classes/parte-0-prerrequisitos/011-pathlib-lectura-y-escritura-de-archivos/README.md)

**Términos asociados:** [Ruta](r.md#t-ruta) · [Ruta relativa](r.md#t-rutarelativa) · [Ruta absoluta vs relativa](r.md#t-rutaabsolutavsrelativa)

**Contenidos asociados:** `Path` vs strings; Operador `/` para componer; `read_text` / `write_text` / `read_bytes`; `glob` y `rglob`; `mkdir(parents=True, exist_ok=True)`; `Path(__file__).parent` y `resolve()`

**Fuentes de la clase 011:**

- [`pathlib` docs](https://docs.python.org/3.12/library/pathlib.html)
- [PEP 428 — Object-oriented filesystem paths](https://peps.python.org/pep-0428/)
- [Apache Arrow / Parquet](https://arrow.apache.org/docs/python/parquet.html)

<a id="t-rutaabsolutavsrelativa"></a>

## Ruta absoluta vs relativa

**Absoluta**: empieza desde la raíz (`C:\dev\proyecto\data.csv` o `/home/user/data.csv`). **Relativa**: parte del cwd (`data.csv`). Las rutas relativas dependen de dónde se ejecuta — fuente de bugs.

La diferencia define si tu programa encuentra los archivos cuando cambia el contexto. Una ruta absoluta señala siempre el mismo lugar de una máquina, pero rara vez existe igual en otra. Una relativa se resuelve a partir del directorio de trabajo, así que depende de desde dónde ejecutes. En proyectos compartidos, construí rutas desde una base conocida, como la carpeta del módulo, con `pathlib`, en vez de escribir tu carpeta personal.

**Ejemplo:** `Path("data") / "ventas.csv"` es relativa; llamar `resolve()` muestra a qué ubicación absoluta apunta ahora.

**Cuidado:** Dejar en el código una ruta con tu nombre de usuario.

**Clases:** [Clase 011 — pathlib, lectura y escritura de archivos](../../classes/parte-0-prerrequisitos/011-pathlib-lectura-y-escritura-de-archivos/README.md)

**Términos asociados:** [Ruta absoluta](r.md#t-rutaabsoluta) · [Ruta relativa](r.md#t-rutarelativa) · [Directorio de trabajo (cwd)](d.md#t-directoriodetrabajocwd) · [`Path.cwd()` vs `Path(__file__).parent`](p.md#t-pathcwdvspathfileparent)

**Contenidos asociados:** `Path` vs strings; Operador `/` para componer; `read_text` / `write_text` / `read_bytes`; `glob` y `rglob`; `mkdir(parents=True, exist_ok=True)`; `Path(__file__).parent` y `resolve()`

**Fuentes de la clase 011:**

- [`pathlib` docs](https://docs.python.org/3.12/library/pathlib.html)
- [PEP 428 — Object-oriented filesystem paths](https://peps.python.org/pep-0428/)
- [Apache Arrow / Parquet](https://arrow.apache.org/docs/python/parquet.html)

<a id="t-rutarelativa"></a>

## Ruta relativa

Ubicación escrita a partir de otra carpeta, no desde la raíz de tu disco.

Indica cómo llegar a un archivo partiendo de una carpeta de referencia, por eso es más corta y sigue funcionando si movés el proyecto entero a otro lugar. El riesgo está en cuál es la referencia: normalmente el directorio de trabajo, no la carpeta donde está tu script. Usalas dentro de un proyecto y, cuando el archivo acompaña al código, construí la ruta a partir de la ubicación del propio módulo.

**Ejemplo:** `data/ventas.csv` apunta a la carpeta `data` ubicada dentro del directorio actual.

**Cuidado:** Ejecutar el script desde otra carpeta y obtener `FileNotFoundError` aunque el archivo exista.

**Clases:** [Clase 004 — Estructura reproducible de proyecto (cookiecutter-data-science)](../../classes/parte-0-prerrequisitos/004-estructura-reproducible-de-proyecto-cookiecutter-data-science/README.md) · [Clase 011 — pathlib, lectura y escritura de archivos](../../classes/parte-0-prerrequisitos/011-pathlib-lectura-y-escritura-de-archivos/README.md)

**Términos asociados:** [Ruta absoluta vs relativa](r.md#t-rutaabsolutavsrelativa) · [Directorio de trabajo (cwd)](d.md#t-directoriodetrabajocwd) · [`Path.cwd()` vs `Path(__file__).parent`](p.md#t-pathcwdvspathfileparent)

**Contenidos asociados:** Estructura CCDS v2; `data/raw` es sagrado; `notebooks/` vs `src/`; `pyproject.toml` como fuente de verdad de deps; `Makefile` como interfaz; Olores típicos

**Fuentes de la clase 004:**

- [cookiecutter-data-science v2 docs](https://cookiecutter-data-science.drivendata.org/)
- Sculley et al., [*Hidden Technical Debt in ML Systems*](https://papers.nips.cc/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html) (NeurIPS 2015).
- [Palmer Penguins dataset](https://github.com/allisonhorst/palmerpenguins)
- [pytest docs](https://docs.pytest.org/)
