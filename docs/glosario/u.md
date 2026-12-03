# Glosario — U

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-u"></a>

## `U`

Cantidad de pares en que un grupo supera al otro.

Es el estadístico de Mann-Whitney: cuenta los pares, uno de cada grupo, en que un grupo supera al otro, sumando medio por cada empate. Dividido por la cantidad total de pares estima la probabilidad de superioridad. Usalo para comparar dos grupos independientes con datos ordinales o asimétricos, acompañado de un tamaño del efecto que indique la dirección. Reportá ambas cosas juntas.

**Cuidado:** No es en general un test de medianas, y el orden de los grupos cambia qué U se informa.

**Clases:** [Clase 180 — Tests no paramétricos: Mann-Whitney, Wilcoxon, Kruskal-Wallis](../../classes/parte-3-estadistica-inferencial/180-tests-no-parametricos-mann-whitney-wilcoxon-kruskal-wallis/README.md)

**Términos asociados:** [Rango](r.md#t-rango) · [Rank-biserial](r.md#t-rankbiserial) · [δ de Cliff](simbolos.md#t-decliff) · [`W`](w.md#t-w)

**Contenidos asociados:** Mann-Whitney U (Wilcoxon rank-sum); Wilcoxon signed-rank; Kruskal-Wallis H; Dunn's test (post-hoc); Cliff's δ / rank-biserial r

**Fuentes de la clase 180:**

- Bruce & Bruce, **cap. 3** — *Resampling and Non-parametric Tests*.
- Conover, W.J. (1999), *Practical Nonparametric Statistics* (3rd ed.) — referencia canónica.
- Romano et al. (2006) — interpretación de Cliff's δ.
- [`scipy.stats.mannwhitneyu`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mannwhitneyu.html), [`wilcoxon`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wilcoxon.html), [`kruskal`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kruskal.html).
- [scikit-posthocs](https://scikit-posthocs.readthedocs.io/) — Dunn, Conover, Nemenyi.

<a id="t-unet"></a>

## U-Net

Predice el ruido del latente en cada paso.

Es la red que en los modelos de difusión latente predice el ruido presente en cada paso. Reduce la resolución para captar el contexto y la vuelve a aumentar, con conexiones que llevan el detalle de un lado al otro. Recibe el latente ruidoso, el número de paso y la representación del texto, a la que atiende mediante cross-attention. Se ejecuta repetidas veces, así que concentra buena parte del costo.

**Cuidado:** Algunos modelos recientes reemplazan la U-Net por transformers.

**Clases:** [Clase 160 — Stable Diffusion XL + ControlNet en profundidad](../../classes/parte-2-deep-learning/160-stable-diffusion-xl-controlnet/README.md)

**Términos asociados:** [VAE](v.md#t-vae) · [Text encoder](t.md#t-textencoder) · [Proceso reverse](p.md#t-procesoreverse) · [ControlNet](c.md#t-controlnet)

**Fuentes de la clase 160:**

- Podell et al. (2023), *SDXL*.
- Zhang et al. (2023), *ControlNet*, ICCV.
- [diffusers docs](https://huggingface.co/docs/diffusers).
- [Flux (Black Forest Labs)](https://blackforestlabs.ai/).
- [CivitAI](https://civitai.com/) — comunidad LoRA/checkpoints.

<a id="t-ufunc"></a>

## ufunc

Función de NumPy que se aplica a cada elemento sin que escribas un bucle.

Es una función preparada para trabajar sobre arrays enteros: le das el array y opera en cada posición. Eso te ahorra el bucle y resulta mucho más eficiente. También funcionan con dos arrays, combinando elementos que se corresponden, y con un número suelto que se aplica a todos. Muchos operadores como `+` o `>` usan ufuncs por debajo cuando trabajás con NumPy.

**Ejemplo:** `np.exp(x)` devuelve la exponencial de cada elemento de `x`.

**Cuidado:** Usar `math.sqrt` sobre un array de varios elementos produce un error.

**Clases:** [Clase 015 — NumPy: ufuncs y vectorización](../../classes/parte-0-prerrequisitos/015-numpy-ufuncs-y-vectorizacion/README.md)

**Términos asociados:** [Ufunc (universal function)](u.md#t-ufuncuniversalfunction) · [Vectorizar](v.md#t-vectorizar) · [Array (`ndarray`)](a.md#t-arrayndarray)

**Contenidos asociados:** ¿Qué es una ufunc?; Ufuncs unarias y binarias; Operadores → ufuncs; `out=` para in-place; Trampas: overflow, NaN, inf, división por cero; `np.where(cond, a, b)`

**Fuentes de la clase 015:**

- VanderPlas, **cap. 2** § 2.3 *Computation on NumPy Arrays*.
- [NumPy ufuncs reference](https://numpy.org/doc/2.4/reference/ufuncs.html)

<a id="t-ufuncuniversalfunction"></a>

## Ufunc (universal function)

Función NumPy implementada en C que opera **elementwise** y vectorizada (SIMD cuando posible). Características: rápida (10-100× vs Python), broadcasting automático, soporta `out=` para in-place.

Es la herramienta con la que NumPy aplica una operación a cada elemento sin que escribas el bucle. El recorrido ocurre en código compilado, respeta broadcasting y acepta argumentos como `out`. Sumas, exponenciales y comparaciones son ufuncs. Usalas en lugar de funciones del módulo `math` cuando trabajás con arrays. Algunas ofrecen además métodos como `reduce` o `accumulate`. Reconocerlas ayuda a escribir código más rápido.

**Ejemplo:** `np.sqrt(valores)` calcula la raíz de cada elemento.

**Cuidado:** `np.vectorize` permite usar una función propia sobre arrays, pero no la vuelve compilada.

**Clases:** [Clase 015 — NumPy: ufuncs y vectorización](../../classes/parte-0-prerrequisitos/015-numpy-ufuncs-y-vectorizacion/README.md)

**Términos asociados:** [ufunc](u.md#t-ufunc) · [Vectorización](v.md#t-vectorizacion) · [Broadcasting](b.md#t-broadcasting) · [In-place (`out=`)](i.md#t-inplaceout)

**Contenidos asociados:** ¿Qué es una ufunc?; Ufuncs unarias y binarias; Operadores → ufuncs; `out=` para in-place; Trampas: overflow, NaN, inf, división por cero; `np.where(cond, a, b)`

**Fuentes de la clase 015:**

- VanderPlas, **cap. 2** § 2.3 *Computation on NumPy Arrays*.
- [NumPy ufuncs reference](https://numpy.org/doc/2.4/reference/ufuncs.html)

<a id="t-ufuncaware"></a>

## Ufunc-aware

Pandas Series respeta ufuncs NumPy: `np.log(s)`, `np.sqrt(s)` funcionan y **preservan el index**. Ventaja sobre convertir a array y perder labels.

Significa que las funciones universales de NumPy se pueden aplicar directamente a objetos de pandas y el resultado sigue siendo una Series o DataFrame con sus etiquetas. Así obtenés la velocidad del cálculo vectorizado sin perder la identidad de cada fila. Es práctico para transformaciones como logaritmos, raíces o exponenciales. En ufuncs de dos argumentos entre objetos de pandas, además, se respeta la alineación por etiqueta.

**Ejemplo:** Aplicar np.log a una Series de precios devuelve los logaritmos con los mismos nombres de producto.

**Cuidado:** Convertir primero con to_numpy descarta el index, y al reasignar podés cruzar valores sin notarlo.

**Clases:** [Clase 024 — Pandas: operaciones y alineación](../../classes/parte-0-prerrequisitos/024-pandas-operaciones-y-alineacion/README.md)

**Términos asociados:** [ufunc](u.md#t-ufunc) · [Ufunc (universal function)](u.md#t-ufuncuniversalfunction) · [`Series`](s.md#t-series) · [Operación vectorizada](o.md#t-operacionvectorizada)

**Contenidos asociados:** Alineación automática por index; `fill_value` para operaciones; `apply` axis=0 vs axis=1; `map` para Series con dict; `df.map` (era `applymap`) — elementwise; Vectorización > apply

**Fuentes de la clase 024:**

- VanderPlas, **cap. 3** § 3.4.
- [pandas — apply, map](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/basics.html#function-application)

<a id="t-umbral"></a>

## Umbral

El corte que convierte el score en una respuesta.

Separa la estimación del modelo de la decisión que tomás con ella. Todo puntaje igual o mayor al corte se trata como positivo y el resto como negativo. Subirlo hace al sistema más exigente; bajarlo lo hace detectar más a costa de más falsas alarmas. Elegilo con datos de validación según los costos y la capacidad de actuar, no por costumbre, y revisalo si cambia la proporción de casos.

**Cuidado:** Elegir el umbral mirando el conjunto de prueba hace optimista la evaluación.

**Clases:** [Clase 062 — Clasificación binaria con MNIST](../../classes/parte-1-machine-learning-clasico/062-clasificacion-binaria-con-mnist/README.md) · [Clase 064 — Class imbalance: SMOTE, ADASYN, class_weight, threshold tuning](../../classes/parte-1-machine-learning-clasico/064-class-imbalance-smote-adasyn-class-weight/README.md) · [Clase 065 — Precision/Recall tradeoff](../../classes/parte-1-machine-learning-clasico/065-precision-recall-tradeoff/README.md) · [Clase 075 — Regresión logística binaria y softmax](../../classes/parte-1-machine-learning-clasico/075-regresion-logistica-binaria-y-softmax/README.md) · [Clase 229 — Capstone 1: problema tabular end-to-end (EDA, modelo, API, dashboard)](../../classes/parte-8-capstones/229-capstone-1-problema-tabular-end-to-end-eda-modelo-api-dashboard/README.md)

**Términos asociados:** [Threshold de decisión](t.md#t-thresholddedecision) · [Score](s.md#t-score) · [Precision](p.md#t-precision) · [Recall](r.md#t-recall)

**Contenidos asociados:** `fetch_openml('mnist_784')`; Target binario 5 vs no-5; `SGDClassifier(random_state=42)`; `cross_val_score` + `StratifiedKFold`; Accuracy paradox; `predict` vs `decision_function` vs `predict_proba`

**Fuentes de la clase 062:**

- Géron, **cap. 3** § "Training a Binary Classifier" y "Measuring Accuracy Using Cross-Validation".
- [sklearn `SGDClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDClassifier.html)
- [sklearn `fetch_openml`](https://scikit-learn.org/1.8/modules/generated/sklearn.datasets.fetch_openml.html)
- [sklearn `StratifiedKFold`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.StratifiedKFold.html)

<a id="t-umbralc"></a>

## Umbral (`c`)

El tamaño máximo permitido.

Es el límite que activa el recorte de gradientes. Si recortás por norma y la norma del gradiente supera c, se reescala el vector para que quede exactamente en c; si no lo supera, queda igual. En el recorte por valor, c limita cada componente por separado. Un umbral demasiado bajo frena el aprendizaje porque recorta gradientes legítimos, y uno demasiado alto no protege. Conviene mirar la distribución de normas antes de fijarlo.

**Cuidado:** El mismo número significa cosas distintas en recorte por valor y por norma.

**Clases:** [Clase 111 — Gradient clipping](../../classes/parte-2-deep-learning/111-gradient-clipping/README.md)

**Términos asociados:** [Clipping](c.md#t-clipping) · [Norma de un vector](n.md#t-normadeunvector) · [Gradiente (`g`)](g.md#t-gradienteg)

**Fuentes de la clase 111:**

- Géron, **cap. 11** — *Gradient Clipping*.
- Pascanu, Mikolov & Bengio (2013), *On the difficulty of training recurrent neural networks*, ICML.
- [`tf.clip_by_global_norm`](https://www.tensorflow.org/api_docs/python/tf/clip_by_global_norm).
- [Keras Optimizer base — `clipnorm`/`clipvalue`/`global_clipnorm`](https://keras.io/api/optimizers/).

<a id="t-underfitting"></a>

## Underfitting

El modelo es demasiado simple para la estructura del dato. Performa mal tanto en train como en test. Síntoma: ambos scores bajos y parecidos. Fix: modelo más expresivo, más features, menos regularización, o aceptar que la señal no está.

Sucede cuando el modelo no logra capturar el patrón presente en los datos. Rinde mal tanto en entrenamiento como en validación. Las causas habituales son un modelo demasiado rígido, características poco informativas o regularización excesiva. Probá un modelo más expresivo, construí mejores variables o aflojá las restricciones. Compará con un baseline para saber qué es un mal resultado. Puede pasar que simplemente no haya señal suficiente para predecir lo que querés.

**Ejemplo:** Ajustar una recta a una relación claramente curva.

**Cuidado:** Agregar más filas del mismo tipo suele ayudar poco en este caso.

**Clases:** [Clase 051 — Desafíos del ML: overfitting, underfitting, datos insuficientes](../../classes/parte-1-machine-learning-clasico/051-desafios-del-ml-overfitting-underfitting-datos-insuficientes/README.md) · [Clase 071 — Regresión polinomial](../../classes/parte-1-machine-learning-clasico/071-regresion-polinomial/README.md)

**Términos asociados:** [Overfitting](o.md#t-overfitting) · [Capacidad](c.md#t-capacidad) · [Feature engineering](f.md#t-featureengineering) · [Learning curve](l.md#t-learningcurve)

**Contenidos asociados:** Datos insuficientes; Datos no representativos (sampling bias); Datos de mala calidad (outliers, NaN, ruido); Features irrelevantes / feature engineering; Overfitting; Underfitting; Regularización (L1/L2, early stopping, dropout)

**Fuentes de la clase 051:**

- Géron, **cap. 1** § "Main challenges of machine learning" y § "Testing and validating".
- [sklearn — Validation curves](https://scikit-learn.org/1.8/modules/learning_curve.html)
- [sklearn — Underfitting vs. overfitting](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_underfitting_overfitting.html)
- Banko & Brill (2001), *Scaling to very very large corpora for natural language disambiguation*.
- Halevy, Norvig & Pereira (2009), *The Unreasonable Effectiveness of Data*.

<a id="t-underflowoverflow"></a>

## Underflow / overflow

Número demasiado chico (se vuelve 0) o demasiado grande (se vuelve infinito).

Son los dos límites de representar números con pocos bits: en underflow un valor demasiado chico se vuelve cero, y en overflow uno demasiado grande se vuelve infinito. Aparecen sobre todo al entrenar en float16, cuyo rango es reducido, y pueden producir gradientes perdidos o valores NaN. Se mitigan con precisión mixta, loss scaling, pesos maestros en float32 y operaciones numéricamente estables.

**Cuidado:** Un NaN en la pérdida también puede venir de datos malos o de una tasa de aprendizaje alta.

**Clases:** [Clase 171 — Aceleración con GPU](../../classes/parte-2-deep-learning/171-aceleracion-con-gpu/README.md)

**Términos asociados:** [Loss scaling](l.md#t-lossscaling) · [GPU](g.md#t-gpu) · [Cuantización](c.md#t-cuantizacion)

**Fuentes de la clase 171:**

- Géron, **cap. 19** — *Using GPUs to Speed Up Computations*.
- [TF GPU guide](https://www.tensorflow.org/guide/gpu).
- [Mixed precision guide](https://www.tensorflow.org/guide/mixed_precision).
- NVIDIA H100 / Hopper architecture whitepaper.

<a id="t-unidadtratada"></a>

## Unidad tratada

La única que recibió la intervención.

En el método de control sintético es el caso que querés evaluar: una ciudad, una región o un país donde se aplicó una política o un cambio. Como es una sola, no hay réplicas ni un promedio de tratados, y tampoco existe una gemela natural. Por eso se construye una comparación mezclando otras unidades que imiten su trayectoria antes de la intervención. El efecto se estima como la diferencia, después del cambio, entre lo que se observó en ella y lo que muestra la mezcla.

**Ejemplo:** Una ciudad que implementa una política mientras las demás no.

**Cuidado:** Si la política derrama sobre las vecinas, la comparación queda contaminada.

**Clases:** [Clase 191 — Synthetic Control Method dedicado (pysyncon, SparseSC)](../../classes/parte-3-estadistica-inferencial/191-synthetic-control-method-pysyncon/README.md)

**Términos asociados:** [Donantes](d.md#t-donantes) · [Control sintético](c.md#t-controlsintetico) · [Placebo](p.md#t-placebo) · [Contrafactual](c.md#t-contrafactual)

**Fuentes de la clase 191:**

- Abadie, Diamond & Hainmueller (2010), *Synthetic Control Methods for Comparative Case Studies*, JASA.
- Doudchenko & Imbens (2016), *Balancing, Regression, Difference-in-Differences and Synthetic Control Methods*.
- Arkhangelsky et al. (2021), *Synthetic Difference-in-Differences*, AER.
- [pysyncon](https://github.com/sdfordham/pysyncon).
- [SparseSC (Microsoft)](https://github.com/microsoft/SparseSC).
- Google CausalImpact (R / Python ports).

<a id="t-unpacking"></a>

## Unpacking

Sintaxis para asignar múltiples variables desde un iterable (`a, b = (1, 2)` o `a, *resto = [1, 2, 3, 4]`). El `*` captura el resto en una lista. Funciona en for, return, llamadas a funciones (`f(*lista)`, `g(**dict)`).

Evita acceder posición por posición y hace el código más legible. Python recorre el lado derecho y reparte sus elementos entre los nombres de la izquierda; uno con asterisco junta los sobrantes. Es muy común para intercambiar variables, recibir varios valores de una función o recorrer pares. Usalo cuando conocés la forma de los datos. Con diccionarios, `**` reparte claves y valores como argumentos con nombre.

**Ejemplo:** `for nombre, nota in notas.items():` separa cada par en dos variables.

**Cuidado:** Si la cantidad de nombres no coincide con la de elementos y no hay `*`, se lanza `ValueError`.

**Clases:** [Clase 006 — Python: tipos, estructuras, control de flujo](../../classes/parte-0-prerrequisitos/006-python-tipos-estructuras-control-de-flujo/README.md)

**Términos asociados:** [Iterable](i.md#t-iterable) · [`*args` / `**kwargs`](simbolos.md#t-argskwargs) · [Variable](v.md#t-variable)

**Contenidos asociados:** Mutables vs inmutables; list, tuple, set, dict — cuándo cada uno; Iteración: for, enumerate, zip; Unpacking y starred expressions; Truthiness y operadores `and`/`or`; Default mutables: el clásico

**Fuentes de la clase 006:**

- [Python Tutorial — Data Structures](https://docs.python.org/3.12/tutorial/datastructures.html)
- Ramalho, *Fluent Python* 2e — cap. 1 *The Python Data Model*.
- [Python Tutorial — Control flow](https://docs.python.org/3.12/tutorial/controlflow.html)

<a id="t-uplift"></a>

## Uplift

Cuánto cambia la probabilidad de un resultado **por** tratar.

Es cuánto cambia la probabilidad de un resultado a causa de tratar, no cuán probable es el resultado. Sirve para elegir a quién enviar una campaña: conviene quien cambia su conducta gracias a ella, no quien compraría igual. Se aprende idealmente con datos de tratamiento aleatorizado, comparando predicciones con y sin tratar. Se evalúa con curvas Qini o por tramos.

**Cuidado:** No se observa por persona y el AUC de compra no mide su calidad; además puede ser negativo.

**Clases:** [Clase 190 — Uplift modeling, DiD (difference-in-differences)](../../classes/parte-3-estadistica-inferencial/190-uplift-modeling-did-difference-in-differences/README.md)

**Términos asociados:** [CATE](c.md#t-cate) · [ATE](a.md#t-ate) · [Tratamiento (`T`)](t.md#t-tratamientot) · [Control (A) y variante (B)](c.md#t-controlayvarianteb)

**Fuentes de la clase 190:**

- Angrist & Pischke (2009), *Mostly Harmless Econometrics*, cap. 5 (DiD).
- Künzel, Sekhon, Bickel & Yu (2019), *Metalearners for estimating heterogeneous treatment effects using ML*, PNAS.
- Abadie, Diamond & Hainmueller (2010), *Synthetic Control Methods*, JASA.
- Callaway & Sant'Anna (2021), *Difference-in-Differences with Multiple Time Periods*, J. of Econometrics.
- Gutierrez & Gerardy (2017), *Causal Inference and Uplift Modeling*, JMLR Workshop.
- [econml](https://econml.azurewebsites.net/), [causalml](https://github.com/uber/causalml) (Uber), [pysyncon](https://github.com/sdfordham/pysyncon), [SparseSC](https://github.com/microsoft/SparseSC).

<a id="t-uvastral"></a>

## `uv` (Astral)

Reemplazo moderno (2024+) escrito en Rust. Ofrece comandos al estilo de pip y venv (`uv pip`, `uv venv`), con algunas diferencias de comportamiento, y es mucho más rápido (el proyecto anuncia **10–100×** frente a pip). Maneja también versiones de Python (reemplazo de pyenv). API: `uv venv`, `uv pip install`, `uv python install 3.12`.

Es una herramienta de Astral que junta tareas que antes pedían varios programas: crear entornos virtuales, instalar paquetes y descargar versiones de Python. Su atractivo principal es la velocidad, que se nota cuando instalás muchas dependencias o recreás entornos seguido. Sus comandos se parecen a los de `pip`, así que lo aprendido se traslada casi directo. Conviene en proyectos nuevos y en automatizaciones; si tu equipo depende de paquetes de conda con bibliotecas binarias, evaluá si alcanza.

**Ejemplo:** `uv venv` crea el entorno y `uv pip install pandas` instala dentro de él.

**Cuidado:** Suponer que se comporta idéntico a `pip` en todos los casos; la compatibilidad es amplia, no total.

**Clases:** [Clase 001 — Instalación de Python 3.12+ y entornos virtuales (venv, uv, conda)](../../classes/parte-0-prerrequisitos/001-instalacion-de-python-3-12-y-entornos-virtuales-venv-uv-conda/README.md)

**Términos asociados:** [`pip`](p.md#t-pip) · [Entorno virtual (venv)](e.md#t-entornovirtualvenv) · [`conda` / `mamba`](c.md#t-condamamba)

**Contenidos asociados:** Qué es Python "del sistema" y por qué no tocarlo; Instaladores oficiales vs. `pyenv` / `mise`; `venv` (stdlib); `uv` (Astral); `conda` / `mamba`; `requirements.txt` vs `pyproject.toml` vs `environment.yml`; El bug más común: "pip install funciona pero `import` falla"

**Fuentes de la clase 001:**

- VanderPlas, *Python Data Science Handbook*, **Preface § "Installation Considerations"**.
- [PEP 405](https://peps.python.org/pep-0405/) — `venv` (especificación oficial).
- [Astral uv — Getting started](https://docs.astral.sh/uv/getting-started/).
- [Conda vs pip vs venv](https://www.anaconda.com/blog/understanding-conda-and-pip) — comparación oficial.
