# Glosario — K

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-kde"></a>

## KDE

Curva suave que estima la forma de una distribución.

La estimación de densidad por kernel resuelve una limitación del histograma, cuya forma depende de dónde caen los cortes de las barras. En su lugar coloca una pequeña campana sobre cada dato y las suma, obteniendo una curva continua. El ancho de esas campanas controla el suavizado: angosto muestra detalles y ruido, ancho aplana picos. En seaborn se usa con `kdeplot` o con `kde=True` en `histplot`. Sirve para comparar la forma de distribuciones entre grupos, sobre todo con datos suficientes y de naturaleza continua.

**Ejemplo:** `sns.kdeplot(df, x="masa", hue="especie", bw_adjust=1)`

**Cuidado:** La curva puede extenderse a valores imposibles, como negativos, y ocultar saltos o repeticiones.

**Clases:** [Clase 041 — Seaborn: distribuciones, relaciones, categóricas, facetas](../../classes/parte-0-prerrequisitos/041-seaborn-distribuciones-relaciones-categoricas-facetas/README.md)

**Términos asociados:** [`pairplot`](p.md#t-pairplot) · [`hue`](h.md#t-hue) · [Figure-level](f.md#t-figurelevel)

**Contenidos asociados:** seaborn vs matplotlib; Figure-level (`displot`, `relplot`, `catplot`) vs axes-level (`histplot`, `scatterplot`, `boxplot`); `hue`, `style`, `size`; Facetas con `col`, `row`; `pairplot` para EDA; Themes y paletas

**Fuentes de la clase 041:**

- VanderPlas, **cap. 4** § 4.13.
- [seaborn user guide](https://seaborn.pydata.org/tutorial.html)
- Waskom, [seaborn paper (JOSS, 2021)](https://joss.theoj.org/papers/10.21105/joss.03021)

<a id="t-kernel"></a>

## Kernel

Proceso Python (u otro lenguaje) que ejecuta el código de las celdas. Vive separado del frontend; si lo matas, pierdes el estado en memoria pero los archivos siguen intactos. Cada notebook se asocia a UN kernel, normalmente el del venv del proyecto.

Separa quien muestra el notebook de quien hace los cálculos. Cuando ejecutás una celda, la interfaz envía el código al kernel, que lo corre y devuelve la salida; las variables quedan en su memoria hasta que lo reiniciás. Eso permite trabajar por pasos sin recargar datos cada vez. Reinicialo cuando el estado se vuelva confuso, y elegí el kernel del entorno de tu proyecto para que encuentre los paquetes correctos.

**Ejemplo:** Cargás un CSV en una celda y varias celdas después seguís usando esa variable sin volver a leerlo.

**Cuidado:** Borrar una celda no borra las variables que ya creó; reiniciar y ejecutar todo revela esas dependencias ocultas.

**Clases:** [Clase 002 — Jupyter y JupyterLab — kernels, magics, debugging, profiling](../../classes/parte-0-prerrequisitos/002-jupyter-y-jupyterlab-kernels-magics-debugging-profiling/README.md) · [Clase 092 — PCA: proyección, varianza explicada, incremental, randomized, kernel](../../classes/parte-1-machine-learning-clasico/092-pca-proyeccion-varianza-explicada-incremental-randomized-kernel/README.md)

**Términos asociados:** [Notebook](n.md#t-notebook) · [Celda](c.md#t-celda) · [Frontend](f.md#t-frontend) · [Intérprete Python](i.md#t-interpretepython)

**Contenidos asociados:** Kernel ↔ frontend ↔ servidor; Modo comando vs modo edición + atajos; Magics line (`%`) vs cell (`%%`); `%timeit` y `%%time`; `%debug` + pdb; `%prun` y `%lprun`; Registro de kernels por venv

**Fuentes de la clase 002:**

- VanderPlas, **cap. 1** — *IPython: Beyond Normal Python*.
- [IPython magics reference](https://ipython.readthedocs.io/en/9.12.0/interactive/magics.html)
- [JupyterLab user guide](https://jupyterlab.readthedocs.io/)

<a id="t-kernelkxz"></a>

## Kernel `K(x, z)`

Número que equivale al producto interno de `φ(x)` y `φ(z)`.

Es una función que recibe dos muestras originales y devuelve un número equivalente al producto interno de sus versiones transformadas. Puede leerse como una medida de similitud. Permite que algoritmos como SVM trabajen en espacios muy grandes sin construirlos. Elegí el kernel según la estructura esperada y validalo. No cualquier medida de parecido sirve: tiene que cumplir la condición que asegura ese espacio.

**Clases:** [Clase 078 — SVM no lineal: kernel polinomial y RBF](../../classes/parte-1-machine-learning-clasico/078-svm-no-lineal-kernel-polinomial-rbf/README.md)

**Términos asociados:** [Kernel trick](k.md#t-kerneltrick) · [Feature map `φ`](f.md#t-featuremap) · [Condición de Mercer](c.md#t-condiciondemercer) · [Kernel RBF (Gaussian)](k.md#t-kernelrbfgaussian)

**Contenidos asociados:** Datos no linealmente separables (moons, circles); Polynomial features manuales vs kernel trick; Kernel polinomial: `degree`, `coef0`, `gamma`; Kernel RBF (Gaussian): `gamma` como inverso del ancho; `C` (regularización) × `gamma` (forma); Complejidad O(n²)–O(n³) y `LinearSVC` / `SGDClassifier` para N grande

**Fuentes de la clase 078:**

- Géron, **cap. 5** — *Nonlinear SVM Classification* y *The Kernel Trick*.
- [sklearn — SVC](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.SVC.html)
- [sklearn — RBF kernel intuition](https://scikit-learn.org/1.8/auto_examples/svm/plot_rbf_parameters.html)
- [sklearn — Kernel approximation (Nystroem)](https://scikit-learn.org/1.8/modules/kernel_approximation.html)

<a id="t-kernelpolinomial"></a>

## Kernel polinomial

`K(x, x') = (γ · x·x' + coef0)^degree`. Captura interacciones hasta orden `degree`. `coef0` controla el peso de los términos de orden alto vs bajo. Típicamente `degree=2` o `3`; más alto suele overfittear.

Captura interacciones entre variables sin generar explícitamente las columnas polinómicas. Calcula el producto interno, lo multiplica por gamma, suma coef0 y eleva el resultado al grado elegido. Usalo cuando esperás relaciones de ese tipo y el conjunto no es muy grande. Tiene varios hiperparámetros que conviene ajustar por validación. Con grados altos puede sobreajustar o volverse numéricamente inestable, sobre todo si no escalaste.

**Clases:** [Clase 078 — SVM no lineal: kernel polinomial y RBF](../../classes/parte-1-machine-learning-clasico/078-svm-no-lineal-kernel-polinomial-rbf/README.md)

**Términos asociados:** [Kernel trick](k.md#t-kerneltrick) · [`degree`](d.md#t-degree) · [`PolynomialFeatures`](p.md#t-polynomialfeatures) · [Kernel RBF (Gaussian)](k.md#t-kernelrbfgaussian)

**Contenidos asociados:** Datos no linealmente separables (moons, circles); Polynomial features manuales vs kernel trick; Kernel polinomial: `degree`, `coef0`, `gamma`; Kernel RBF (Gaussian): `gamma` como inverso del ancho; `C` (regularización) × `gamma` (forma); Complejidad O(n²)–O(n³) y `LinearSVC` / `SGDClassifier` para N grande

**Fuentes de la clase 078:**

- Géron, **cap. 5** — *Nonlinear SVM Classification* y *The Kernel Trick*.
- [sklearn — SVC](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.SVC.html)
- [sklearn — RBF kernel intuition](https://scikit-learn.org/1.8/auto_examples/svm/plot_rbf_parameters.html)
- [sklearn — Kernel approximation (Nystroem)](https://scikit-learn.org/1.8/modules/kernel_approximation.html)

<a id="t-kernelrbfgaussian"></a>

## Kernel RBF (Gaussian)

`K(x, x') = exp(-γ · ||x - x'||²)`. Mide similitud por distancia: 1 si `x = x'`, → 0 cuando se alejan. Equivale a un feature map infinito-dimensional. Default razonable cuando no sabés qué kernel usar.

Mide cuán parecidos son dos puntos según su distancia: vale uno si coinciden y cae hacia cero al alejarse. En un SVM, cada vector soporte influye en su vecindario, lo que permite fronteras muy flexibles. Es una buena primera opción cuando la relación no es lineal y los datos no son enormes. Escalá las variables y ajustá gamma y C juntos mediante validación cruzada.

**Clases:** [Clase 078 — SVM no lineal: kernel polinomial y RBF](../../classes/parte-1-machine-learning-clasico/078-svm-no-lineal-kernel-polinomial-rbf/README.md)

**Términos asociados:** [RBF](r.md#t-rbf) · [`gamma` (γ)](g.md#t-gamma) · [`C`](c.md#t-c) · [Kernel trick](k.md#t-kerneltrick)

**Contenidos asociados:** Datos no linealmente separables (moons, circles); Polynomial features manuales vs kernel trick; Kernel polinomial: `degree`, `coef0`, `gamma`; Kernel RBF (Gaussian): `gamma` como inverso del ancho; `C` (regularización) × `gamma` (forma); Complejidad O(n²)–O(n³) y `LinearSVC` / `SGDClassifier` para N grande

**Fuentes de la clase 078:**

- Géron, **cap. 5** — *Nonlinear SVM Classification* y *The Kernel Trick*.
- [sklearn — SVC](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.SVC.html)
- [sklearn — RBF kernel intuition](https://scikit-learn.org/1.8/auto_examples/svm/plot_rbf_parameters.html)
- [sklearn — Kernel approximation (Nystroem)](https://scikit-learn.org/1.8/modules/kernel_approximation.html)

<a id="t-kernelsigmoid"></a>

## Kernel sigmoid

`K(x, x') = tanh(γ · x·x' + coef0)`. Rara vez supera a RBF en la práctica; se mantiene por razones históricas (similitud con redes neuronales).

Es una similitud basada en aplicar tangente hiperbólica al producto interno escalado más una constante. Recuerda a la activación de una neurona, de ahí su interés histórico. Podés probarlo como alternativa en una búsqueda de kernels, aunque en la práctica rara vez es la primera elección. No cumple la condición de Mercer para cualquier valor de sus parámetros, por lo que la optimización puede perder sus garantías habituales.

**Clases:** [Clase 078 — SVM no lineal: kernel polinomial y RBF](../../classes/parte-1-machine-learning-clasico/078-svm-no-lineal-kernel-polinomial-rbf/README.md)

**Términos asociados:** [Condición de Mercer](c.md#t-condiciondemercer) · [Kernel RBF (Gaussian)](k.md#t-kernelrbfgaussian) · [Kernel polinomial](k.md#t-kernelpolinomial) · [Kernel trick](k.md#t-kerneltrick)

**Contenidos asociados:** Datos no linealmente separables (moons, circles); Polynomial features manuales vs kernel trick; Kernel polinomial: `degree`, `coef0`, `gamma`; Kernel RBF (Gaussian): `gamma` como inverso del ancho; `C` (regularización) × `gamma` (forma); Complejidad O(n²)–O(n³) y `LinearSVC` / `SGDClassifier` para N grande

**Fuentes de la clase 078:**

- Géron, **cap. 5** — *Nonlinear SVM Classification* y *The Kernel Trick*.
- [sklearn — SVC](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.SVC.html)
- [sklearn — RBF kernel intuition](https://scikit-learn.org/1.8/auto_examples/svm/plot_rbf_parameters.html)
- [sklearn — Kernel approximation (Nystroem)](https://scikit-learn.org/1.8/modules/kernel_approximation.html)

<a id="t-kerneltrick"></a>

## Kernel trick

Truco matemático que reemplaza el producto interno `φ(x)·φ(x')` en el espacio expandido por una función `K(x, x')` calculable directamente en el espacio original. Permite trabajar en espacios de dimensión infinita (RBF) sin materializarlos. Requisito: `K` debe ser definida positiva (**condición de Mercer**).

Permite obtener fronteras curvas sin construir las columnas nuevas. Muchos algoritmos solo necesitan productos internos entre pares de muestras; el truco reemplaza cada uno por una función que equivale a calcularlo en un espacio transformado. Así un SVM lineal en ese espacio se ve no lineal en el original. Usalo con conjuntos pequeños o medianos. El costo crece rápido con las muestras porque hay que comparar pares.

**Clases:** [Clase 078 — SVM no lineal: kernel polinomial y RBF](../../classes/parte-1-machine-learning-clasico/078-svm-no-lineal-kernel-polinomial-rbf/README.md)

**Términos asociados:** [Kernel `K(x, z)`](k.md#t-kernelkxz) · [Feature map `φ`](f.md#t-featuremap) · [Kernel RBF (Gaussian)](k.md#t-kernelrbfgaussian) · [Condición de Mercer](c.md#t-condiciondemercer)

**Contenidos asociados:** Datos no linealmente separables (moons, circles); Polynomial features manuales vs kernel trick; Kernel polinomial: `degree`, `coef0`, `gamma`; Kernel RBF (Gaussian): `gamma` como inverso del ancho; `C` (regularización) × `gamma` (forma); Complejidad O(n²)–O(n³) y `LinearSVC` / `SGDClassifier` para N grande

**Fuentes de la clase 078:**

- Géron, **cap. 5** — *Nonlinear SVM Classification* y *The Kernel Trick*.
- [sklearn — SVC](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.SVC.html)
- [sklearn — RBF kernel intuition](https://scikit-learn.org/1.8/auto_examples/svm/plot_rbf_parameters.html)
- [sklearn — Kernel approximation (Nystroem)](https://scikit-learn.org/1.8/modules/kernel_approximation.html)

<a id="t-keyk"></a>

## Key (`K`)

Vector con el que cada elemento se compara contra la query.

La key es el vector con el que cada elemento se presenta para ser comparado. El producto punto entre la query de una posición y las keys de las demás da puntajes de afinidad, que después de escalar y pasar por softmax indican cuánto atender a cada una. Se obtiene con una proyección aprendida distinta de la de query y value. En generación, las keys anteriores pueden guardarse en caché.

**Cuidado:** Las posiciones de relleno o futuras deben enmascararse antes de softmax.

**Clases:** [Clase 142 — Mecanismos de atención](../../classes/parte-2-deep-learning/142-mecanismos-de-atencion/README.md)

**Términos asociados:** [Query (`Q`)](q.md#t-queryq) · [Value (`V`)](v.md#t-valuev) · [KV cache](k.md#t-kvcache) · [`attention_mask`](a.md#t-attentionmask)

**Fuentes de la clase 142:**

- Géron, **cap. 16** — *Attention Mechanisms*.
- Bahdanau, Cho & Bengio (2015), *Neural Machine Translation by Jointly Learning to Align and Translate*, ICLR.
- Luong, Pham & Manning (2015), *Effective Approaches to Attention-based Neural Machine Translation*, EMNLP.
- Vaswani et al. (2017), *Attention Is All You Need*, NeurIPS — paper del Transformer.

<a id="t-keywordonlyargument"></a>

## Keyword-only argument

Argumento que solo puede pasarse nombrado: declarado después de `*` o `*args` en la signatura. `def f(a, *, b)` obliga a `f(1, b=2)`. Mejora legibilidad en APIs con muchos params.

Evita llamadas ambiguas como una fila de valores `True` y `False` sin explicación. Al poner un `*` solo en la definición, los parámetros que siguen se deben pasar con su nombre. La llamada se lee mejor y podés reordenar o agregar opciones con menos riesgo de romper código. Usalo para banderas y ajustes opcionales, y dejá posicionales los datos principales cuyo orden resulta evidente.

**Ejemplo:** Con `def cargar(ruta, *, validar=True)`, se llama `cargar("a.csv", validar=False)`.

**Cuidado:** Pasarlo por posición produce `TypeError` por exceso de argumentos posicionales.

**Clases:** [Clase 008 — Funciones: args, kwargs, lambdas, closures](../../classes/parte-0-prerrequisitos/008-funciones-args-kwargs-lambdas-closures/README.md)

**Términos asociados:** [Parámetro](p.md#t-parametro) · [Argumento](a.md#t-argumento) · [`*args` / `**kwargs`](simbolos.md#t-argskwargs)

**Contenidos asociados:** Argumentos: posicional, keyword, default; `*args` y `**kwargs`; Keyword-only con `*` separador; Funciones como objetos; Lambdas: dónde sí y dónde no; Closures: capturando scope

**Fuentes de la clase 008:**

- Ramalho, *Fluent Python* 2e — caps. 7 y 9.
- [Python docs — More on Defining Functions](https://docs.python.org/3.12/tutorial/controlflow.html#more-on-defining-functions)
- [PEP 3102 — Keyword-Only Arguments](https://peps.python.org/pep-3102/)

<a id="t-kl"></a>

## KL

Cuánto se alejó una distribución de otra (0 = iguales).

La divergencia de Kullback-Leibler mide cuánto difiere una distribución de otra de referencia: es cero cuando son iguales y crece al separarse. En alineamiento se usa para que la política no se aleje demasiado del modelo de referencia; en autoencoders variacionales, para acercar la distribución latente al prior. La encontrás como término de la pérdida, ponderado por un coeficiente. Ese peso se ajusta.

**Cuidado:** No es simétrica ni una distancia en sentido estricto: el orden de las distribuciones importa.

**Clases:** [Clase 150 — DPO y RLHF: alineamiento de LLMs](../../classes/parte-2-deep-learning/150-dpo-rlhf-alineamiento-de-llms/README.md) · [Clase 157 — Variational Autoencoders (VAE)](../../classes/parte-2-deep-learning/157-variational-autoencoders-vae/README.md)

**Términos asociados:** [`β`](simbolos.md#t-`β`) · [Modelo de referencia](m.md#t-modelodereferencia) · [ELBO](e.md#t-elbo) · [Prior `p(z)`](p.md#t-priorpz)

**Fuentes de la clase 150:**

- Ouyang et al. (2022), *Training language models to follow instructions with human feedback (InstructGPT)*, NeurIPS.
- Rafailov et al. (2023), *Direct Preference Optimization*, NeurIPS.
- Ethayarajh et al. (2024), *KTO*, NeurIPS.
- Hong et al. (2024), *ORPO*.
- [TRL docs](https://huggingface.co/docs/trl).

<a id="t-kvcache"></a>

## KV cache

`K` y `V` de tokens anteriores, guardados para no recalcularlos.

Al generar token por token, las keys y values de los tokens anteriores no cambian. Guardarlos evita recalcularlos: en cada paso solo se computan los del token nuevo y su query se compara con todo lo almacenado. Acelera mucho la generación a cambio de memoria, que crece con el largo y la cantidad de solicitudes simultáneas. Administrarla bien es central en motores como vLLM.

**Cuidado:** La caché puede agotar la VRAM con contextos largos o mucha concurrencia.

**Clases:** [Clase 144 — Flash Attention v2/v3, RoPE, GQA: el motor de los LLMs modernos](../../classes/parte-2-deep-learning/144-flash-attention-rope-gqa-llm-engines/README.md) · [Clase 151 — vLLM y TGI: serving de LLMs en producción](../../classes/parte-2-deep-learning/151-vllm-tgi-serving-llm-produccion/README.md)

**Términos asociados:** [Key (`K`)](k.md#t-keyk) · [Value (`V`)](v.md#t-valuev) · [Prefill y decode](p.md#t-prefillydecode) · [MHA / GQA / MQA](m.md#t-mhagqamqa) · [VRAM](v.md#t-vram)

**Fuentes de la clase 144:**

- Dao et al. (2022, 2023, 2024), *FlashAttention v1/v2/v3*.
- Su et al. (2021), *RoFormer: Enhanced Transformer with Rotary Position Embedding*.
- Ainslie et al. (2023), *GQA: Training Generalized Multi-Query Transformer Models*.
- Touvron et al. (2023), *Llama 2*.
