# Glosario — G

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-gdehedges"></a>

## `g` de Hedges

`d` corregido por su sesgo en muestras chicas.

Es la d de Cohen multiplicada por un factor que corrige su sesgo en muestras chicas. La corrección reduce un poco la magnitud y se vuelve casi imperceptible cuando hay muchos datos. Usala con grupos pequeños o cuando combinás estudios, como en un metaanálisis. Se interpreta igual que la d: como una diferencia de medias medida en desvíos. Aclará cuál informás.

**Cuidado:** Corrige el sesgo por tamaño de muestra, no problemas de asimetría, atípicos o varianzas muy distintas.

**Clases:** [Clase 177 — Effect size dedicado: Cohen's d, Hedges' g, Cliff's δ con pingouin](../../classes/parte-3-estadistica-inferencial/177-effect-size-cohen-d-hedges-g-cliff-delta-pingouin/README.md)

**Términos asociados:** [`d` de Cohen](d.md#t-ddecohen) · [Desvío combinado](d.md#t-desviocombinado) · [Tamaño del efecto](t.md#t-tamanodelefecto)

**Fuentes de la clase 177:**

- Cohen (1988), *Statistical Power Analysis for the Behavioral Sciences*.
- Lakens (2013), *Calculating and reporting effect sizes to facilitate cumulative science*, Frontiers in Psychology.
- Romano et al. (2006), *Cliff's δ interpretation*.
- [pingouin docs](https://pingouin-stats.org/).
- APA Publication Manual 7th ed.

<a id="t-gamma"></a>

## `gamma` (γ)

Inverso del ancho del kernel RBF. **γ alto** → cada punto influye solo en su vecindad inmediata → frontera muy ondulada → **overfitting**. **γ bajo** → influencia amplia → frontera suave → **underfitting**. En sklearn: `gamma='scale'` (default) = `1 / (n_features · X.var())`.

Decide hasta dónde llega la influencia de cada muestra en un kernel RBF. Un valor grande hace que la similitud caiga enseguida, con fronteras muy detalladas que pueden memorizar; uno chico da un alcance amplio y fronteras suaves que pueden quedarse cortas. Buscalo en escala logarítmica junto con C. Como depende de las distancias, escalar las variables cambia qué valores resultan razonables.

**Clases:** [Clase 078 — SVM no lineal: kernel polinomial y RBF](../../classes/parte-1-machine-learning-clasico/078-svm-no-lineal-kernel-polinomial-rbf/README.md) · [Clase 079 — SVM para regresión (SVR)](../../classes/parte-1-machine-learning-clasico/079-svm-para-regresion/README.md)

**Términos asociados:** [Kernel RBF (Gaussian)](k.md#t-kernelrbfgaussian) · [`C`](c.md#t-c) · [Overfitting](o.md#t-overfitting) · [Underfitting](u.md#t-underfitting)

**Contenidos asociados:** Datos no linealmente separables (moons, circles); Polynomial features manuales vs kernel trick; Kernel polinomial: `degree`, `coef0`, `gamma`; Kernel RBF (Gaussian): `gamma` como inverso del ancho; `C` (regularización) × `gamma` (forma); Complejidad O(n²)–O(n³) y `LinearSVC` / `SGDClassifier` para N grande

**Fuentes de la clase 078:**

- Géron, **cap. 5** — *Nonlinear SVM Classification* y *The Kernel Trick*.
- [sklearn — SVC](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.SVC.html)
- [sklearn — RBF kernel intuition](https://scikit-learn.org/1.8/auto_examples/svm/plot_rbf_parameters.html)
- [sklearn — Kernel approximation (Nystroem)](https://scikit-learn.org/1.8/modules/kernel_approximation.html)

<a id="t-gap"></a>

## Gap

Filas que se dejan sin usar entre train y test.

Es un margen que se descarta entre el final del entrenamiento y el comienzo de la prueba. Resuelve el solapamiento: si la etiqueta de una fila depende de valores futuros, las últimas filas de train pueden contener información del período de test. También simula un retraso en la disponibilidad de datos. En `TimeSeriesSplit` se indica con el parámetro `gap`, en cantidad de filas. Su tamaño surge de cómo construiste el objetivo y las variables.

**Ejemplo:** Si el objetivo suma los próximos 7 valores, compará `gap=0` con `gap=6`.

**Cuidado:** No corrige variables que ya miran el futuro.

**Clases:** [Clase 053 — Validación temporal: TimeSeriesSplit, walk-forward, blocking](../../classes/parte-1-machine-learning-clasico/053-validacion-temporal-timeseries-walk-forward/README.md)

**Términos asociados:** [Walk-forward](w.md#t-walkforward) · [Leak temporal](l.md#t-leaktemporal) · [Horizonte](h.md#t-horizonte)

**Fuentes de la clase 053:**

- Bergmeir & Benítez (2012), *On the use of cross-validation for time series predictor evaluation*.
- López de Prado (2018), *Advances in Financial Machine Learning*, cap. 7.
- [`sklearn.model_selection.TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html).
- Hyndman & Athanasopoulos, *Forecasting: Principles and Practice*.

<a id="t-gate"></a>

## Gate

Condición que, si falla, bloquea el avance.

Es la compuerta que decide automáticamente si algo avanza. Compara resultados contra reglas escritas de antemano y, si no se cumplen, detiene el proceso: un cambio de código que empeora el modelo, un candidato que no supera al actual o un lote de datos que viola el contrato. Conviene combinar límites relativos al modelo en producción con mínimos absolutos, y fijar tolerancias según el ruido de la métrica.

**Ejemplo:** Promover solo si el candidato supera al actual por un margen definido, sobre los mismos datos.

**Cuidado:** Probalo rompiendo algo a propósito: una compuerta que nunca falló no demostró que funcione.

**Clases:** [Clase 197 — CI/CD para ML con GitHub Actions](../../classes/parte-4-mlops/197-ci-cd-para-ml-con-github-actions/README.md) · [Clase 203 — Reentrenamiento programado](../../classes/parte-4-mlops/203-reentrenamiento-programado/README.md) · [Clase 206 — Testing de datos: Great Expectations, Deequ](../../classes/parte-4-mlops/206-testing-de-datos-great-expectations-deequ/README.md)

**Términos asociados:** [CI](c.md#t-ci) · [Código de salida](c.md#t-codigodesalida) · [Champion](c.md#t-champion) · [Severidad](s.md#t-severidad) · [Suite](s.md#t-suite)

**Contenidos asociados:** Anatomía de un workflow: triggers, jobs, steps, runners; Matrix builds (`strategy.matrix`); Caché de pip + datasets pesados; CML: reportar métricas en PR; OIDC para deploy (sin secret long-lived); Branch protection + required status checks

**Fuentes de la clase 197:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 10** — *Infrastructure and Tooling*.
- [GitHub Actions docs](https://docs.github.com/en/actions) — empezar por *Quickstart* y *Workflow syntax*.
- [CML.dev](https://cml.dev/) — Continuous Machine Learning de Iterative.ai.
- [Configuring OIDC with AWS](https://docs.github.com/en/actions/deployment/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services) — deploy sin claves.
- [`awesome-actions`](https://github.com/sdras/awesome-actions) — actions útiles del marketplace.

<a id="t-gatecompuerta"></a>

## Gate (compuerta)

Número entre 0 y 1 que decide cuánto dejar pasar.

Es el mecanismo con el que LSTM y GRU deciden qué información conservar. Una compuerta calcula, a partir de la entrada y el estado, un vector de números entre cero y uno con una sigmoide, y lo multiplica elemento a elemento por otro vector: cerca de cero bloquea, cerca de uno deja pasar. Los pesos se aprenden, así la red decide según el contexto cuándo olvidar o actualizar su memoria.

**Cuidado:** Son valores graduales, no interruptores estrictamente abiertos o cerrados.

**Clases:** [Clase 137 — LSTM, GRU](../../classes/parte-2-deep-learning/137-lstm-gru/README.md)

**Términos asociados:** [Sigmoid (`σ`)](s.md#t-sigmoid) · [Cell state (`c_t`)](c.md#t-cellstatect) · [Hidden state (`h_t`)](h.md#t-hiddenstateht)

**Fuentes de la clase 137:**

- Géron, **cap. 15** — *Tackling Short-Term Memory Problems*.
- Hochreiter & Schmidhuber (1997), *Long Short-Term Memory*, Neural Computation.
- Cho et al. (2014), *Learning Phrase Representations using RNN Encoder–Decoder (GRU)*, EMNLP.
- Chung et al. (2014), *Empirical Evaluation of Gated Recurrent Neural Networks*.

<a id="t-gbsegundo"></a>

## GB-segundo

Unidad de cobro: memoria reservada (GB) por tiempo de ejecución (s).

Es la unidad con la que se cobra el cómputo en funciones serverless: la memoria asignada en gigabytes multiplicada por los segundos de ejecución. A eso se suma un cargo por cantidad de pedidos. Sirve para estimar costos y compararlos con un servidor fijo, y muestra que subir memoria o tardar más encarece, aunque en Lambda más memoria también da más CPU y puede acortar la ejecución.

**Ejemplo:** Un millón de pedidos de 80 ms con 0,5 GB consume 40.000 GB-segundos.

**Cuidado:** Las tarifas cambian por región y fecha: consultá la tabla vigente.

**Clases:** [Clase 201 — Serverless ML: AWS Lambda, GCP Cloud Functions](../../classes/parte-4-mlops/201-serverless-ml-aws-lambda-gcp-cloud-functions/README.md)

**Términos asociados:** [Función serverless](f.md#t-funcionserverless) · [Cold start](c.md#t-coldstart)

**Contenidos asociados:** Modelo de ejecución: scale-to-zero, request-per-instance; Cold start vs warm; Package formats: ZIP (≤250 MB) vs Container (≤10 GB); Cost model: invocations + GB-seconds; Provisioned concurrency / min-instances; Cuándo NO usar serverless

**Fuentes de la clase 201:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 11**.
- [AWS Lambda container images for Python](https://docs.aws.amazon.com/lambda/latest/dg/python-image.html).
- [Lambda SnapStart for Python](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html).
- [Cloud Functions 2nd gen](https://cloud.google.com/functions/docs/2nd-gen/overview).
- [Modal](https://modal.com/) — serverless con GPU para ML.

<a id="t-generador"></a>

## Generador

Función con `yield` (o generator expression) que produce un iterador. Cada `yield` pausa la función y emite un valor; al siguiente next() retoma desde ahí. Mantiene el estado local entre llamadas.

Permite producir una secuencia de a poco, sin armarla completa. Al llamar una función con `yield`, no se ejecuta el cuerpo: se obtiene un objeto generador. Cada pedido avanza hasta el siguiente `yield`, entrega el valor y deja la ejecución en pausa con sus variables intactas. Usalo para archivos grandes, flujos de datos o secuencias sin fin, y para encadenar etapas de procesamiento.

**Ejemplo:** Una función que lee un archivo y hace `yield` de cada fila válida.

**Cuidado:** Esperar que un error aparezca al crear el generador; ocurre recién al recorrerlo.

**Clases:** [Clase 007 — Comprehensions y generadores](../../classes/parte-0-prerrequisitos/007-comprehensions-y-generadores/README.md)

**Términos asociados:** [Iterador](i.md#t-iterador) · [Generator expression](g.md#t-generatorexpression) · [Perezoso](p.md#t-perezoso) · [`itertools`](i.md#t-itertools)

**Contenidos asociados:** List comprehension: `[expr for x in xs if cond]`; Dict/set comprehensions; Generator expressions: `(expr for x in xs)`; Funciones generadoras con `yield`; `itertools` — la caja de herramientas; Comprehension vs loop: cuándo NO

**Fuentes de la clase 007:**

- Ramalho, *Fluent Python* 2e — caps. 2 y 17.
- [PEP 202 — List Comprehensions](https://peps.python.org/pep-0202/)
- [PEP 255 — Simple Generators](https://peps.python.org/pep-0255/)
- [`itertools` docs](https://docs.python.org/3.12/library/itertools.html)

<a id="t-generadorrng"></a>

## Generador (`rng`)

El objeto que entrega los números y recuerda por dónde va.

Es el objeto, normalmente llamado rng, al que le pedís números aleatorios. Guarda un estado interno que avanza con cada pedido, por eso dos llamadas seguidas dan valores diferentes aunque la semilla sea una sola. Tener el generador como variable explícita permite saber qué parte del código consume azar y pasar la misma fuente a distintas funciones. Se crea con np.random.default_rng y ofrece métodos para distribuciones, elecciones y permutaciones.

**Ejemplo:** Llamás dos veces a rng.integers y obtenés valores de posiciones sucesivas de la secuencia.

**Cuidado:** Recrear el generador antes de cada sorteo reinicia la secuencia y hace que los resultados se repitan.

**Clases:** [Clase 021 — NumPy: aleatoriedad y semillas](../../classes/parte-0-prerrequisitos/021-numpy-aleatoriedad-y-semillas/README.md)

**Términos asociados:** [`np.random.default_rng(seed)`](n.md#t-nprandomdefaultrngseed) · [Semilla (`seed`)](s.md#t-semillaseed) · [Generador pseudoaleatorio (PRNG)](g.md#t-generadorpseudoaleatorioprng)

**Contenidos asociados:** `np.random.default_rng(seed)`; Distribuciones continuas: uniform, normal, exponential, gamma, beta; Distribuciones discretas: integers, binomial, poisson; `permutation` y `choice`; Reproducibilidad: por qué importa; Múltiples generadores independientes

**Fuentes de la clase 021:**

- [NumPy `random.Generator`](https://numpy.org/doc/2.4/reference/random/generator.html)
- [NEP 19 — Random number generator policy](https://numpy.org/neps/nep-0019-rng-policy.html)
- Press et al., *Numerical Recipes* 3e — cap. 7 *Random Numbers*.

<a id="t-generadorg"></a>

## Generador `G`

Convierte ruido `z` en una muestra.

Es la red de una GAN que transforma ruido aleatorio en una muestra, por ejemplo una imagen. No ve los datos reales directamente: aprende a partir de los gradientes que le llegan a través del discriminador, que le indican cómo parecer más real. Una vez entrenado, generar cuesta una sola pasada por la red. Interesa cuando querés muestreo rápido, a cambio de un entrenamiento delicado.

**Cuidado:** Su pérdida no mide por sí sola la calidad: mirá muestras y diversidad.

**Clases:** [Clase 158 — GANs: DCGAN, Progressive GAN, StyleGAN](../../classes/parte-2-deep-learning/158-gans-dcgan-progressive-gan-stylegan/README.md)

**Términos asociados:** [Discriminador `D`](d.md#t-discriminadord) · [Entrenamiento alternado](e.md#t-entrenamientoalternado) · [Mode collapse](m.md#t-modecollapse) · [Pérdida no saturante](p.md#t-perdidanosaturante)

**Fuentes de la clase 158:**

- Géron, **cap. 17** — *Generative Adversarial Networks*.
- Goodfellow et al. (2014), *Generative Adversarial Networks*, NeurIPS.
- Radford et al. (2015), *DCGAN*, ICLR.
- Karras et al. (2018), *Progressive Growing of GANs*, ICLR.
- Karras et al. (2019, 2020, 2021), *StyleGAN1/2/3*, NeurIPS/CVPR.
- Gulrajani et al. (2017), *WGAN-GP*, NeurIPS.

<a id="t-generadorpseudoaleatorioprng"></a>

## Generador pseudoaleatorio (PRNG)

Algoritmo determinístico que produce secuencia que *parece* aleatoria. Con la misma semilla (seed) produce la misma secuencia → **reproducible**. NumPy usa PCG64 en `default_rng`.

Una computadora necesita producir números que sirvan como azar para simular, barajar datos o inicializar modelos, y a la vez poder repetir el experimento. Un PRNG lo logra con un estado interno que avanza según una regla determinística: cada pedido entrega valores y actualiza el estado. Las propiedades estadísticas imitan al azar, pero la secuencia queda fijada por la semilla. NumPy usa PCG64 al crear un generador con default_rng.

**Cuidado:** No es apto para criptografía ni contraseñas; para eso existe el módulo secrets de Python.

**Clases:** [Clase 021 — NumPy: aleatoriedad y semillas](../../classes/parte-0-prerrequisitos/021-numpy-aleatoriedad-y-semillas/README.md)

**Términos asociados:** [Seed (semilla)](s.md#t-seedsemilla) · [Generador (`rng`)](g.md#t-generadorrng) · [`np.random.default_rng(seed)`](n.md#t-nprandomdefaultrngseed) · [Número pseudoaleatorio](n.md#t-numeropseudoaleatorio)

**Contenidos asociados:** `np.random.default_rng(seed)`; Distribuciones continuas: uniform, normal, exponential, gamma, beta; Distribuciones discretas: integers, binomial, poisson; `permutation` y `choice`; Reproducibilidad: por qué importa; Múltiples generadores independientes

**Fuentes de la clase 021:**

- [NumPy `random.Generator`](https://numpy.org/doc/2.4/reference/random/generator.html)
- [NEP 19 — Random number generator policy](https://numpy.org/neps/nep-0019-rng-policy.html)
- Press et al., *Numerical Recipes* 3e — cap. 7 *Random Numbers*.

<a id="t-generalizacion"></a>

## Generalización

Capacidad del modelo de funcionar bien en datos *nuevos* (no vistos en entrenamiento). Es el objetivo real de ML — no la performance en train. Se mide con un **test set** separado. Falla por dos motivos: *overfitting* (memorizó ruido) o *underfitting* (modelo demasiado simple). Tema central de la clase 051.

Es el verdadero objetivo de un modelo: funcionar bien con casos que no vio. Un buen resultado en entrenamiento no lo garantiza, porque puede deberse a memorizar. Se estima con datos apartados o validación cruzada, que imiten las condiciones de uso. Falla por sobreajuste, por subajuste o porque los datos de producción difieren de los de entrenamiento. Diseñá la separación según el problema: por tiempo si predecís futuro, por grupo si habrá grupos nuevos.

**Ejemplo:** Comparar el error en entrenamiento con el error en validación.

**Cuidado:** Una evaluación con fugas de información exagera la generalización.

**Clases:** [Clase 050 — Panorama del ML: tipos, batch vs online, instance vs model-based](../../classes/parte-1-machine-learning-clasico/050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md) · [Clase 071 — Regresión polinomial](../../classes/parte-1-machine-learning-clasico/071-regresion-polinomial/README.md)

**Términos asociados:** [Overfitting](o.md#t-overfitting) · [Underfitting](u.md#t-underfitting) · [Test](t.md#t-test) · [Cross-validation (CV)](c.md#t-crossvalidationcv)

**Contenidos asociados:** Qué es ML (Samuel 1959, Mitchell 1997); Aprendizaje supervisado; Aprendizaje no supervisado; Semi-supervisado y auto-supervisado; Aprendizaje por refuerzo; Batch vs online learning; Instance-based vs model-based

**Fuentes de la clase 050:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed., O'Reilly, 2022), **cap. 1** — *The Machine Learning Landscape*.
- [scikit-learn User Guide — Supervised learning](https://scikit-learn.org/1.8/supervised_learning.html)
- [scikit-learn User Guide — Unsupervised learning](https://scikit-learn.org/1.8/unsupervised_learning.html)
- [scikit-learn — Scaling strategies (out-of-core)](https://scikit-learn.org/1.8/computing/scaling_strategies.html) — base teórica de `partial_fit`.
- Mitchell, T. *Machine Learning* (McGraw-Hill, 1997) — definición clásica de aprendizaje (T, P, E).
- [Distill — *A visual exploration of Gaussian Processes*](https://distill.pub/2019/visual-exploration-gaussian-processes/) — bonus para entender model-based no paramétrico.

<a id="t-generalizar"></a>

## Generalizar

Acertar en casos que no se usaron para entrenar.

Significa responder bien ante situaciones nuevas del mismo tipo que las usadas para aprender. Es como un alumno que entiende el método y resuelve ejercicios que no vio, en lugar de recordar respuestas. Para comprobarlo hay que reservar datos que no intervengan en el ajuste. Si los casos futuros vienen de otra población o época, un buen resultado de evaluación puede no sostenerse, así que revisá que la muestra sea representativa.

**Ejemplo:** Un detector de spam que reconoce correos no incluidos en su entrenamiento.

**Cuidado:** Medir solo en entrenamiento no dice nada confiable sobre esta capacidad.

**Clases:** [Clase 050 — Panorama del ML: tipos, batch vs online, instance vs model-based](../../classes/parte-1-machine-learning-clasico/050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md)

**Términos asociados:** [Generalización](g.md#t-generalizacion) · [Test](t.md#t-test) · [Overfitting](o.md#t-overfitting) · [Sampling bias](s.md#t-samplingbias)

**Contenidos asociados:** Qué es ML (Samuel 1959, Mitchell 1997); Aprendizaje supervisado; Aprendizaje no supervisado; Semi-supervisado y auto-supervisado; Aprendizaje por refuerzo; Batch vs online learning; Instance-based vs model-based

**Fuentes de la clase 050:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed., O'Reilly, 2022), **cap. 1** — *The Machine Learning Landscape*.
- [scikit-learn User Guide — Supervised learning](https://scikit-learn.org/1.8/supervised_learning.html)
- [scikit-learn User Guide — Unsupervised learning](https://scikit-learn.org/1.8/unsupervised_learning.html)
- [scikit-learn — Scaling strategies (out-of-core)](https://scikit-learn.org/1.8/computing/scaling_strategies.html) — base teórica de `partial_fit`.
- Mitchell, T. *Machine Learning* (McGraw-Hill, 1997) — definición clásica de aprendizaje (T, P, E).
- [Distill — *A visual exploration of Gaussian Processes*](https://distill.pub/2019/visual-exploration-gaussian-processes/) — bonus para entender model-based no paramétrico.

<a id="t-generalizationgap"></a>

## Generalization gap

Diferencia entre score en train y score en val/test. Gap grande = overfitting. Gap chico pero score bajo = underfitting.

Es la distancia entre el rendimiento en entrenamiento y en datos no vistos. Sirve como diagnóstico rápido: una brecha amplia sugiere sobreajuste, y una brecha pequeña con mal rendimiento en ambos sugiere subajuste. Interpretala con la métrica correcta, recordando que en errores menor es mejor y en puntajes mayor es mejor. Compará también con un baseline. Una brecha puede deberse además a que validación y entrenamiento provienen de distribuciones distintas.

**Ejemplo:** Mirar `train_score` y `test_score` al pedir `return_train_score=True` en `cross_validate`.

**Cuidado:** Reducir la brecha no es un fin en sí; importa el rendimiento en datos nuevos.

**Clases:** [Clase 052 — Testing, validación, hyperparameter tuning, no free lunch theorem](../../classes/parte-1-machine-learning-clasico/052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem/README.md)

**Términos asociados:** [Overfitting](o.md#t-overfitting) · [Underfitting](u.md#t-underfitting) · [Learning curve](l.md#t-learningcurve) · [Error de CV](e.md#t-errordecv)

**Contenidos asociados:** Train / validation / test split; `KFold` y `StratifiedKFold`; `cross_val_score` y `cross_validate`; `GridSearchCV` vs `RandomizedSearchCV`; Pipeline + CV (evitar leakage del scaler); No free lunch theorem

**Fuentes de la clase 052:**

- Géron, *Hands-On ML*, **cap. 2** — End-to-End ML Project (sección "Better Evaluation Using Cross-Validation").
- [sklearn — Cross-validation user guide](https://scikit-learn.org/1.8/modules/cross_validation.html)
- [sklearn — `TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
- [sklearn — `GridSearchCV` / `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/grid_search.html)
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
- Wolpert (1996), *The Lack of A Priori Distinctions Between Learning Algorithms*.

<a id="t-generatorrandom"></a>

## `Generator` (random)

API moderno para aleatoriedad: `rng = np.random.default_rng(seed)`. Reemplaza al legacy `np.random.seed()` + funciones globales. Características: PCG64 (mejor algoritmo), múltiples generadores independientes, API consistente.

Es un objeto que produce números pseudoaleatorios y guarda su propio estado. Lo creás con `np.random.default_rng` y le pedís enteros, uniformes, normales o mezclas. Al pasarlo como argumento, cada parte del código sabe de dónde sale su azar, sin depender de un estado global que otros pueden alterar. Usalo en código nuevo y fijá una semilla cuando necesites repetir resultados.

**Ejemplo:** `rng = np.random.default_rng(42)` y `rng.integers(1, 7, size=5)` simula tiradas de un dado.

**Cuidado:** Crear el generador con la misma semilla dentro de un bucle repite siempre los mismos valores.

**Clases:** [Clase 014 — NumPy: tipos, creación, atributos](../../classes/parte-0-prerrequisitos/014-numpy-tipos-creacion-atributos/README.md)

**Términos asociados:** [Semilla](s.md#t-semilla) · [Reproducible](r.md#t-reproducible) · [`ndarray`](n.md#t-ndarray)

**Contenidos asociados:** `ndarray`: memoria contigua + dtype fijo; Creación: `array`, `zeros`, `arange`, `linspace`; `dtype`: int8/16/32/64, float32/64, bool; Atributos: shape, dtype, ndim, size, nbytes; `astype` y promoción de tipos; `random` moderno: `default_rng(seed)`

**Fuentes de la clase 014:**

- VanderPlas, **cap. 2**, §§ 2.1–2.2 *Understanding Data Types* + *The Basics of NumPy Arrays*.
- [NumPy user guide — Array creation](https://numpy.org/doc/2.4/user/basics.creation.html)
- [NumPy dtypes](https://numpy.org/doc/2.4/reference/arrays.dtypes.html)
- [`Generator` random API](https://numpy.org/doc/2.4/reference/random/generator.html)

<a id="t-generatorexpression"></a>

## Generator expression

Lo mismo pero con paréntesis `(expr for x in iterable if cond)`. Devuelve un **generador perezoso**: produce cada valor on-demand, memoria O(1). Solo puedes recorrerlo una vez.

Resuelve el costo de construir una lista grande cuando solo vas a recorrerla una vez. Se escribe como una comprehension con paréntesis, pero no calcula nada de entrada: entrega cada valor cuando alguien lo pide. Es ideal para pasarlo directo a funciones como `sum`, `max` o `any`. Si necesitás indexar, medir el largo o recorrer varias veces, usá una lista.

**Ejemplo:** `sum(len(linea) for linea in archivo)` cuenta caracteres sin guardar todas las líneas.

**Cuidado:** Recorrerlo dos veces: la segunda no devuelve nada y no avisa.

**Clases:** [Clase 007 — Comprehensions y generadores](../../classes/parte-0-prerrequisitos/007-comprehensions-y-generadores/README.md)

**Términos asociados:** [List comprehension](l.md#t-listcomprehension) · [Generador](g.md#t-generador) · [Perezoso](p.md#t-perezoso) · [Iterador](i.md#t-iterador)

**Contenidos asociados:** List comprehension: `[expr for x in xs if cond]`; Dict/set comprehensions; Generator expressions: `(expr for x in xs)`; Funciones generadoras con `yield`; `itertools` — la caja de herramientas; Comprehension vs loop: cuándo NO

**Fuentes de la clase 007:**

- Ramalho, *Fluent Python* 2e — caps. 2 y 17.
- [PEP 202 — List Comprehensions](https://peps.python.org/pep-0202/)
- [PEP 255 — Simple Generators](https://peps.python.org/pep-0255/)
- [`itertools` docs](https://docs.python.org/3.12/library/itertools.html)

<a id="t-geojson"></a>

## GeoJSON

Archivo de texto con puntos, líneas y polígonos.

Resuelve el intercambio de datos con forma geográfica en un formato de texto que entienden muchas herramientas. Es un JSON con una estructura acordada: cada elemento tiene una geometría, como punto, línea o polígono, y un diccionario de propiedades con sus atributos. Lo usás como fuente de las formas en un choropleth o para superponer capas en folium. Antes de unirlo con tu tabla, mirá qué propiedad identifica cada región para que las claves coincidan exactamente.

**Ejemplo:** `folium.GeoJson("regiones.geojson").add_to(mapa)`

**Cuidado:** Las coordenadas van en orden longitud y luego latitud, al revés de lo que espera folium en `location`.

**Clases:** [Clase 042 — Visualización geográfica (Plotly / folium)](../../classes/parte-0-prerrequisitos/042-visualizacion-geografica-plotly-folium/README.md)

**Términos asociados:** [JSON](j.md#t-json) · [Choropleth](c.md#t-choropleth) · [Coordenadas geográficas (lat, lng)](c.md#t-coordenadasgeograficaslatlng) · [geopandas](g.md#t-geopandas)

**Contenidos asociados:** Sistemas de coordenadas: lat/lng; folium: mapa + markers + popups; folium choropleth con GeoJSON; plotly choropleth y scatter_geo; Tile providers (OSM, CartoDB); Cuándo geopandas

**Fuentes de la clase 042:**

- [folium docs](https://python-visualization.github.io/folium/)
- [plotly choropleth docs](https://plotly.com/python/choropleth-maps/)
- [Natural Earth GeoJSON](https://datahub.io/core/geo-countries)

<a id="t-geopandas"></a>

## geopandas

Extensión de pandas con geometrías (Shapely). Para **análisis** espacial (intersection, buffer, dissolve), no solo visualizar. Fuera del scope Parte 0.

Cubre el caso en que no alcanza con dibujar un mapa y hay que calcular con la geometría. Agrega a pandas una columna de formas, basada en Shapely, y operaciones como intersectar capas, crear áreas de influencia, unir regiones o hacer cruces según posición. Usalo para preguntas del tipo qué puntos caen dentro de qué zona o qué se superpone con qué. Si solo querés mostrar puntos o colorear países, folium o plotly son suficientes. La clase lo menciona como camino a seguir, fuera del alcance de los prerrequisitos.

**Cuidado:** Distancias y áreas calculadas en grados no son confiables; primero reproyectá a un sistema en unidades métricas.

**Clases:** [Clase 042 — Visualización geográfica (Plotly / folium)](../../classes/parte-0-prerrequisitos/042-visualizacion-geografica-plotly-folium/README.md)

**Términos asociados:** [GeoJSON](g.md#t-geojson) · [Coordenadas geográficas (lat, lng)](c.md#t-coordenadasgeograficaslatlng) · [Choropleth](c.md#t-choropleth) · [folium](f.md#t-folium)

**Contenidos asociados:** Sistemas de coordenadas: lat/lng; folium: mapa + markers + popups; folium choropleth con GeoJSON; plotly choropleth y scatter_geo; Tile providers (OSM, CartoDB); Cuándo geopandas

**Fuentes de la clase 042:**

- [folium docs](https://python-visualization.github.io/folium/)
- [plotly choropleth docs](https://plotly.com/python/choropleth-maps/)
- [Natural Earth GeoJSON](https://datahub.io/core/geo-countries)

<a id="t-gini"></a>

## Gini

`1 − Σ p²`: vale 0 si hay una sola clase.

El índice de Gini es la medida de impureza que usa CART por defecto. Se calcula como uno menos la suma de las proporciones de cada clase elevadas al cuadrado, y se puede leer como la probabilidad de equivocarte si etiquetaras una fila del nodo al azar según esas proporciones. Vale cero si hay una sola clase. El árbol elige el corte que deja hijos con menor Gini ponderado. Es barato de calcular porque no necesita logaritmos.

**Ejemplo:** Con dos clases repartidas mitad y mitad, Gini vale 0,5; con una sola clase vale 0.

**Cuidado:** No lo confundas con el coeficiente Gini de desigualdad o de ranking: es otra métrica.

**Clases:** [Clase 080 — Árboles de decisión: entrenamiento, visualización, CART](../../classes/parte-1-machine-learning-clasico/080-arboles-de-decision-entrenamiento-visualizacion-cart/README.md)

**Términos asociados:** [Entropía (information gain)](e.md#t-entropiainformationgain) · [Impureza](i.md#t-impureza) · [`criterion`](c.md#t-criterion) · [CART](c.md#t-cart)

**Contenidos asociados:** `DecisionTreeClassifier` API; Algoritmo CART; Criterio Gini vs Entropy; Visualización: `plot_tree` y Graphviz; Interpretación de nodos; Decision boundary axis-aligned

**Fuentes de la clase 080:**

- Géron, **cap. 6** — *Decision Trees*, secciones *Training and Visualizing* y *Making Predictions*.
- [sklearn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [`DecisionTreeClassifier` API](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeClassifier.html)
- [Graphviz](https://graphviz.org/) — para `export_graphviz` + `dot`.

<a id="t-globvsrglob"></a>

## `glob` vs `rglob`

Patrones tipo shell. `glob('*.csv')` busca en el directorio actual (1 nivel). `rglob('*.csv')` busca recursivo (todo el árbol). `**` significa 'cualquier número de directorios'.

Sirven para encontrar archivos por patrón sin conocer sus nombres. `glob` busca según el patrón a partir de una carpeta y, con `*` simple, no baja a subcarpetas. `rglob` recorre todo el árbol. Ambos entregan rutas de a una. Usá el primero cuando sabés dónde están y el segundo cuando pueden estar anidados. Si el orden importa, aplicá `sorted`, porque no conviene depender del orden de entrega.

**Ejemplo:** `sorted(Path("data").rglob("*.csv"))` reúne los CSV de todas las subcarpetas.

**Cuidado:** Una búsqueda recursiva sobre una carpeta enorme puede incluir el entorno virtual y tardar mucho.

**Clases:** [Clase 011 — pathlib, lectura y escritura de archivos](../../classes/parte-0-prerrequisitos/011-pathlib-lectura-y-escritura-de-archivos/README.md)

**Términos asociados:** [Ruta](r.md#t-ruta) · [Generador](g.md#t-generador) · [Ruta relativa](r.md#t-rutarelativa)

**Contenidos asociados:** `Path` vs strings; Operador `/` para componer; `read_text` / `write_text` / `read_bytes`; `glob` y `rglob`; `mkdir(parents=True, exist_ok=True)`; `Path(__file__).parent` y `resolve()`

**Fuentes de la clase 011:**

- [`pathlib` docs](https://docs.python.org/3.12/library/pathlib.html)
- [PEP 428 — Object-oriented filesystem paths](https://peps.python.org/pep-0428/)
- [Apache Arrow / Parquet](https://arrow.apache.org/docs/python/parquet.html)

<a id="t-globalaveragepooling"></a>

## Global average pooling

Un promedio por canal, sobre todo el mapa.

Antes de clasificar hay que convertir los mapas en un vector. Aplanarlos genera muchísimas conexiones; el promedio global reduce cada canal a un único número promediando toda su superficie. El resultado tiene tantas componentes como canales, con muchos menos parámetros en la capa siguiente y menor riesgo de sobreajuste. También permite aceptar distintos tamaños de imagen si el resto de la red lo admite.

**Cuidado:** Descarta dónde ocurrió cada activación; no sirve por sí solo si la tarea necesita localizar.

**Clases:** [Clase 129 — Pooling](../../classes/parte-2-deep-learning/129-pooling/README.md)

**Términos asociados:** [Average pooling](a.md#t-averagepooling) · [Pooling](p.md#t-pooling) · [Canal](c.md#t-canal) · [Cabeza](c.md#t-cabeza)

**Fuentes de la clase 129:**

- Géron, **cap. 14** — *Pooling Layers*.
- [Keras MaxPooling2D](https://keras.io/api/layers/pooling_layers/max_pooling2d/).
- Springenberg et al. (2015), *Striving for Simplicity: The All Convolutional Net* — argumenta eliminar pool intermedio.

<a id="t-governance"></a>

## Governance

Conjunto de políticas: quién aprueba un deploy, cómo se versiona el modelo, cómo se hace rollback, qué se loguea para auditoría. Equivalente del "code review" para modelos.

Responde quién puede cambiar un modelo en producción y cómo se reconstruye lo que pasó. Se concreta en reglas de aprobación, versionado de modelos y datos, procedimiento de vuelta atrás y registro de predicciones y cambios para auditoría. Usala desde el primer despliegue, con un peso proporcional al riesgo: un modelo que decide créditos exige mucho más control que uno que ordena contenido. Sin responsables claros, ante un incidente nadie sabe qué versión respondió.

**Clases:** [Clase 059 — Launch, monitoreo y mantenimiento de modelos](../../classes/parte-1-machine-learning-clasico/059-launch-monitoreo-y-mantenimiento/README.md)

**Términos asociados:** [Rollback](r.md#t-rollback) · [Model Registry](m.md#t-modelregistry) · [Model card](m.md#t-modelcard) · [Producción](p.md#t-produccion)

**Contenidos asociados:** Pipeline de deploy: `joblib.dump`, contenedor, endpoint; Data drift (inputs cambian) vs. model drift (performance baja); Métricas de drift: PSI, KS-test, distancia de Wasserstein; Retraining: calendario, trigger por drift, trigger por KPI; Estrategias de release: shadow, canary, A/B; Alertas y observabilidad; Model Cards y Datasheets; Governance y rollback

**Fuentes de la clase 059:**

- Géron, **cap. 2** § *Launch, Monitor, and Maintain Your System*.
- Mitchell et al. (2019). [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993). FAT* 2019.
- Gebru et al. (2018). [*Datasheets for Datasets*](https://arxiv.org/abs/1803.09010).
- [HuggingFace Model Cards guide](https://huggingface.co/docs/hub/model-cards).
- [Google `model-card-toolkit`](https://github.com/tensorflow/model-card-toolkit).
- [EU AI Act — documentación técnica (Anexo IV)](https://artificialintelligenceact.eu/).

<a id="t-gpu"></a>

## GPU

Procesador con muchas unidades que hacen la misma operación sobre muchos datos.

Es un procesador con muchas unidades que ejecutan la misma operación sobre muchos datos a la vez. Encaja con las multiplicaciones de matrices del deep learning y por eso acelera el entrenamiento y la inferencia. Usala cuando hay suficiente cómputo en paralelo para aprovecharla. Antes de comprar más, medí dónde está el cuello de botella: si la carga de datos no la alimenta, queda esperando.

**Cuidado:** Su memoria es limitada, y en operaciones chicas el costo de transferir datos puede superar la ganancia.

**Clases:** [Clase 171 — Aceleración con GPU](../../classes/parte-2-deep-learning/171-aceleracion-con-gpu/README.md)

**Términos asociados:** [Throughput](t.md#t-throughput) · [Underflow / overflow](u.md#t-underflowoverflow) · [Loss scaling](l.md#t-lossscaling) · [All-reduce](a.md#t-allreduce)

**Fuentes de la clase 171:**

- Géron, **cap. 19** — *Using GPUs to Speed Up Computations*.
- [TF GPU guide](https://www.tensorflow.org/guide/gpu).
- [Mixed precision guide](https://www.tensorflow.org/guide/mixed_precision).
- NVIDIA H100 / Hopper architecture whitepaper.

<a id="t-grad"></a>

## `grad`

Transforma una función escalar en la función de su gradiente.

Es la transformación de JAX que toma una función de salida escalar y devuelve otra que calcula su gradiente, por defecto respecto del primer argumento. Usa diferenciación automática, así que no escribís derivadas a mano ni las aproximás numéricamente. Usala para entrenar con descenso por gradiente. Si además necesitás el valor de la pérdida en la misma llamada, existe value_and_grad.

**Ejemplo:** Aplicada a elevar al cuadrado, entrega una función que devuelve el doble de la entrada.

**Cuidado:** No sirve directamente con salidas vectoriales; para eso están las funciones de jacobiano.

**Clases:** [Clase 173 — JAX y Flax: el stack moderno de Google para DL](../../classes/parte-2-deep-learning/173-jax-flax-fundamentos/README.md)

**Términos asociados:** [`vmap`](v.md#t-vmap) · [`jit`](j.md#t-jit) · [Función pura](f.md#t-funcionpura) · [Transformación](t.md#t-transformacion)

**Fuentes de la clase 173:**

- [JAX docs](https://jax.readthedocs.io/).
- [Flax docs](https://flax.readthedocs.io/).
- [Optax docs](https://optax.readthedocs.io/).
- Bradbury et al. (2018), *JAX: composable transformations of Python+NumPy programs*.
- [MaxText](https://github.com/google/maxtext) — LLM training en JAX.

<a id="t-gradientdescentintuicion"></a>

## Gradient descent (intuición)

Algoritmo iterativo: arrancás con $\theta$ random y vas restando $\eta \cdot \nabla_\theta \text{MSE}(\theta)$ hasta converger. Cada paso cuesta $O(mn)$ (batch) — mucho menos que invertir cuando $n$ es grande. La tasa de aprendizaje $\eta$ es el hiperparámetro crítico.

Sirve para minimizar una función de costo cuando no hay fórmula directa o resulta demasiado cara. Partís de valores iniciales, calculás hacia dónde sube el error y das un paso en sentido contrario, repitiendo hasta que casi no mejora. Se usa desde la regresión hasta las redes neuronales. Escalá las variables y elegí bien la tasa de aprendizaje. En funciones no convexas puede terminar en soluciones que no son el mínimo global.

**Clases:** [Clase 069 — Regresión lineal: ecuación normal vs gradient descent](../../classes/parte-1-machine-learning-clasico/069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md)

**Términos asociados:** [Gradiente `∇MSE(θ)`](g.md#t-gradientemse) · [Learning rate `η` (eta)](l.md#t-learningrateeta) · [Batch Gradient Descent (BGD)](b.md#t-batchgradientdescentbgd) · [Feature scaling](f.md#t-featurescaling)

**Contenidos asociados:** Hipótesis lineal y notación vectorial; MSE como función de costo; Ecuación normal (forma cerrada); Pseudoinversa SVD; Gradient descent (intuición); Complejidad computacional

**Fuentes de la clase 069:**

- Géron, **cap. 4** § *Linear Regression*, *The Normal Equation*, *Computational Complexity*.
- [sklearn LinearRegression](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LinearRegression.html)
- [NumPy `linalg.pinv`](https://numpy.org/doc/2.4/reference/generated/numpy.linalg.pinv.html)
- [Wikipedia — Moore-Penrose pseudoinverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse)

<a id="t-gradiente"></a>

## Gradiente

La lista de derivadas, una por parámetro.

Reúne en un vector las derivadas del costo respecto de todos los parámetros, para actualizarlos a la vez. Apunta en la dirección de mayor aumento local, así que para minimizar te movés al revés, escalado por la tasa de aprendizaje. Es la base del entrenamiento de modelos lineales, boosting y redes neuronales. Un gradiente casi nulo puede indicar un mínimo, pero también una meseta o un punto de silla.

**Clases:** [Clase 070 — Gradient Descent: batch, stochastic, mini-batch](../../classes/parte-1-machine-learning-clasico/070-gradient-descent-batch-stochastic-mini-batch/README.md) · [Clase 100 — Perceptrón, MLP y backpropagation](../../classes/parte-2-deep-learning/100-perceptron-mlp-y-backpropagation/README.md) · [Clase 107 — Vanishing/exploding gradients](../../classes/parte-2-deep-learning/107-vanishing-exploding-gradients/README.md) · [Clase 111 — Gradient clipping](../../classes/parte-2-deep-learning/111-gradient-clipping/README.md)

**Términos asociados:** [Derivada](d.md#t-derivada) · [Gradiente `∇MSE(θ)`](g.md#t-gradientemse) · [Gradient descent (intuición)](g.md#t-gradientdescentintuicion) · [Backpropagation](b.md#t-backpropagation)

**Contenidos asociados:** Gradiente de la MSE y regla de update `θ := θ - η·∇`; Batch GD: usa todo el dataset por step; Stochastic GD: 1 muestra por step; Mini-batch GD: lotes de 32–256; Learning rate `η` y learning schedule; Feature scaling como prerrequisito; `SGDRegressor` de sklearn

**Fuentes de la clase 070:**

- Géron, **cap. 4** — *Training Models*, sección "Gradient Descent".
- [scikit-learn — `SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html)
- [scikit-learn — Stochastic Gradient Descent user guide](https://scikit-learn.org/1.8/modules/sgd.html)
- [Sebastian Ruder — *An overview of gradient descent optimization algorithms*](https://www.ruder.io/optimizing-gradient-descent/)

<a id="t-gradienteg"></a>

## Gradiente (`g`)

Dirección en la que más crece la loss; se camina al revés.

Es el vector de derivadas de la pérdida respecto de cada parámetro. Indica la dirección en la que la pérdida crece más rápido, así que para reducirla te movés en sentido contrario, con un paso controlado por la tasa de aprendizaje. Se calcula con backpropagation, normalmente sobre un lote, por lo que es una estimación ruidosa del gradiente de todo el dataset. Su magnitud sirve para diagnosticar gradientes que explotan o se desvanecen.

**Cuidado:** En PyTorch se acumula entre llamadas a backward: ponelo en cero en cada paso.

**Clases:** [Clase 114 — Optimizadores modernos: Lion, Sophia, Schedule-Free](../../classes/parte-2-deep-learning/114-optimizadores-modernos-lion-sophia/README.md)

**Términos asociados:** [Gradiente](g.md#t-gradiente) · [Backward](b.md#t-backward) · [Optimizador](o.md#t-optimizador) · [Clipping](c.md#t-clipping)

**Fuentes de la clase 114:**

- Chen et al. (2023), *Symbolic Discovery of Optimization Algorithms (Lion)*, NeurIPS.
- Liu et al. (2023), *Sophia: A Scalable Stochastic Second-order Optimizer*.
- Defazio et al. (2024), *The Road Less Scheduled (Schedule-Free)*.
- [schedulefree](https://github.com/facebookresearch/schedule_free).

<a id="t-gradientemse"></a>

## Gradiente `∇MSE(θ)`

Vector de derivadas parciales del costo respecto a cada parámetro. Apunta en la dirección de **máximo crecimiento** del error → restarlo (`-η·∇`) reduce el costo. Para MSE: `∇ = (2/m)·Xᵀ(Xθ - y)`.

Indica cómo corregir los parámetros de una regresión para reducir el error cuadrático. Es un vector con una derivada por parámetro, que se calcula multiplicando los residuos por las variables y promediando, con un factor dos. Apunta hacia donde el costo crece más rápido, por eso el algoritmo avanza en sentido opuesto. Usalo al implementar el entrenamiento a mano, y verificalo con diferencias finitas si dudás del código.

**Clases:** [Clase 070 — Gradient Descent: batch, stochastic, mini-batch](../../classes/parte-1-machine-learning-clasico/070-gradient-descent-batch-stochastic-mini-batch/README.md)

**Términos asociados:** [Gradiente](g.md#t-gradiente) · [Derivada](d.md#t-derivada) · [Gradient descent (intuición)](g.md#t-gradientdescentintuicion) · [Learning rate `η` (eta)](l.md#t-learningrateeta)

**Contenidos asociados:** Gradiente de la MSE y regla de update `θ := θ - η·∇`; Batch GD: usa todo el dataset por step; Stochastic GD: 1 muestra por step; Mini-batch GD: lotes de 32–256; Learning rate `η` y learning schedule; Feature scaling como prerrequisito; `SGDRegressor` de sklearn

**Fuentes de la clase 070:**

- Géron, **cap. 4** — *Training Models*, sección "Gradient Descent".
- [scikit-learn — `SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html)
- [scikit-learn — Stochastic Gradient Descent user guide](https://scikit-learn.org/1.8/modules/sgd.html)
- [Sebastian Ruder — *An overview of gradient descent optimization algorithms*](https://www.ruder.io/optimizing-gradient-descent/)

<a id="t-grado"></a>

## Grado

Mayor exponente total que permitís al combinar features.

Limita cuán complejas pueden ser las combinaciones que creás: es la mayor suma de exponentes permitida en un término. Con grado dos aparecen cuadrados y productos de pares. Es un hiperparámetro que elegís por validación. Uno bajo puede dejar sin capturar la forma real; uno alto puede perseguir el ruido, especialmente con pocos datos. Mirá la brecha entre entrenamiento y validación al compararlos.

**Clases:** [Clase 071 — Regresión polinomial](../../classes/parte-1-machine-learning-clasico/071-regresion-polinomial/README.md)

**Términos asociados:** [`degree`](d.md#t-degree) · [`PolynomialFeatures`](p.md#t-polynomialfeatures) · [Término de interacción](t.md#t-terminodeinteraccion) · [Brecha (*gap*)](b.md#t-brechagap)

**Contenidos asociados:** Modelo lineal sobre features no lineales; `PolynomialFeatures(degree, include_bias, interaction_only)`; Combinatoria de features: `C(n+d, d)`; Overfitting con grado alto; Validación con train/test split; Interaction-only vs full polynomial

**Fuentes de la clase 071:**

- Géron, **cap. 4** § *Polynomial Regression* y § *Learning Curves*.
- [sklearn `PolynomialFeatures`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.PolynomialFeatures.html)
- [sklearn user guide § Polynomial regression](https://scikit-learn.org/1.8/modules/linear_model.html#polynomial-regression-extending-linear-models-with-basis-functions)

<a id="t-gradosdelibertadgl"></a>

## Grados de libertad (gl)

Cuánta información queda para estimar la variabilidad.

Indican cuánta información independiente queda para estimar la variabilidad después de calcular otras cantidades con los mismos datos. En una sola muestra, para el test de la media, son n menos uno. Determinan la forma de las distribuciones t, chi-cuadrado y F: con pocos grados, la t tiene colas más pesadas y exige diferencias mayores. Cada test los calcula a su manera.

**Cuidado:** En Welch pueden no ser enteros, y no siempre equivalen a la cantidad de filas.

**Clases:** [Clase 176 — Test t (una muestra, dos muestras, pareado)](../../classes/parte-3-estadistica-inferencial/176-test-t-una-muestra-dos-muestras-pareado/README.md)

**Términos asociados:** [Estadístico `t`](e.md#t-estadisticot) · [Error estándar](e.md#t-errorestandar) · [`F`](f.md#t-f) · [χ²](simbolos.md#t-χ²)

**Fuentes de la clase 176:**

- ISLP, **cap. 13** — *Multiple Testing*, intro al p-value.
- Bruce & Bruce, **cap. 3** — *Statistical Experiments and Significance Testing*.
- Delacre, Lakens & Leys (2017), *Why Psychologists Should by Default Use Welch's t-test*, IRSP.
- Cohen, J. (1988), *Statistical Power Analysis for the Behavioral Sciences* — referencia canónica de effect size.
- [pingouin docs](https://pingouin-stats.org/) — Vallat, R. (2018), *Pingouin: statistics in Python*, JOSS.
- [`scipy.stats.ttest_ind`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ttest_ind.html) — atención a `equal_var` y `alternative`.

<a id="t-grafo"></a>

## Grafo

Capas conectadas por flechas, sin ciclos.

En la API funcional de Keras, un modelo es un grafo de capas unidas por flechas y sin ciclos. Cada capa recibe tensores y entrega otros, y la información puede bifurcarse y volver a juntarse. Esto permite construir arquitecturas con varias entradas, varias salidas o atajos que una pila secuencial no expresa. Usalo cuando la estructura sea fija pero no lineal; además podés inspeccionarla y guardarla con facilidad.

**Ejemplo:** Dos entradas procesadas por ramas separadas que luego se concatenan forman un grafo.

**Cuidado:** No lo confundas con el grafo de cómputo que genera tf.function, ni con un grafo de similitud.

**Clases:** [Clase 103 — Keras Functional API y Subclassing](../../classes/parte-2-deep-learning/103-keras-functional-api-y-subclassing/README.md) · [Clase 120 — Funciones y grafos (autograph)](../../classes/parte-2-deep-learning/120-funciones-y-grafos-autograph/README.md)

**Términos asociados:** [Tensor simbólico](t.md#t-tensorsimbolico) · [Skip connection](s.md#t-skipconnection) · [Cabeza (head)](c.md#t-cabezahead) · [Subclassing](s.md#t-subclassing)

**Fuentes de la clase 103:**

- Géron, **cap. 10** — *The Functional API* y *The Subclassing API*.
- Cheng et al. (2016), *Wide & Deep Learning for Recommender Systems*, DLRS.
- [Keras — The Functional API](https://keras.io/guides/functional_api/).
- [Keras — Making new layers and models via subclassing](https://keras.io/guides/making_new_layers_and_models_via_subclassing/).

<a id="t-grafodecomputo"></a>

## Grafo de cómputo

Registro de qué operaciones produjeron cada valor.

Para derivar automáticamente una expresión compleja hay que recordar cómo se obtuvo. El grafo de cómputo registra las operaciones como nodos conectados con los valores que consumen y producen. Al retroceder desde la pérdida, cada operación aporta su derivada local y la regla de la cadena las combina. En PyTorch el grafo se construye dinámicamente en cada forward, así que puede cambiar con el flujo de control de tu código.

**Cuidado:** Guardar tensores que conservan el grafo, por ejemplo al acumular la pérdida, consume memoria; extraé el número.

**Clases:** [Clase 122 — PyTorch fundamentos: tensores, autograd, nn.Module](../../classes/parte-2-deep-learning/122-pytorch-fundamentos-tensores-autograd/README.md)

**Términos asociados:** [Autograd](a.md#t-autograd) · [Backward](b.md#t-backward) · [Grafo](g.md#t-grafo) · [Tensor](t.md#t-tensor)

**Fuentes de la clase 122:**

- [PyTorch tutorials](https://pytorch.org/tutorials/).
- Howard & Gugger, *Deep Learning for Coders with fastai & PyTorch*.
- Paszke et al. (2019), *PyTorch: An Imperative Style, High-Performance Deep Learning Library*, NeurIPS.

<a id="t-grafodesimilitud"></a>

## Grafo de similitud

Puntos unidos con los que se les parecen.

Es una red donde cada nodo es un punto y las conexiones unen a los que se parecen, a veces con un peso según la intensidad. Resume la estructura local de los datos: grupos muy conectados por dentro y poco entre sí sugieren clusters. El clustering espectral lo usa para encontrar esas separaciones aunque las formas sean curvas. Podés construirlo con vecinos cercanos o un kernel, y conviene revisar que no quede demasiado fragmentado.

**Cuidado:** Demasiadas conexiones borran la separación entre grupos; muy pocas dejan partes aisladas.

**Clases:** [Clase 097 — Agglomerative, BIRCH, Mean Shift, Affinity Propagation, Spectral](../../classes/parte-1-machine-learning-clasico/097-clustering-agglomerative-birch-mean-shift-affinity-propagation-spectra/README.md)

**Términos asociados:** [Similarity matrix](s.md#t-similaritymatrix) · [Spectral Clustering](s.md#t-spectralclustering) · [Vecinos](v.md#t-vecinos)

**Contenidos asociados:** **Agglomerative**; **BIRCH**; **Mean Shift**; **Affinity Propagation**; **Spectral**

**Fuentes de la clase 097:**

- Géron, *Hands-On ML*, **cap. 9** § *Other Clustering Algorithms*.
- [scikit-learn — Clustering overview (tabla comparativa)](https://scikit-learn.org/1.8/modules/clustering.html#overview-of-clustering-methods)
- [scipy `linkage` + `dendrogram`](https://docs.scipy.org/doc/scipy-1.18.0/reference/cluster.hierarchy.html)
- [Frey & Dueck (2007) — Affinity Propagation paper](https://www.science.org/doi/10.1126/science.1136800)
- [von Luxburg (2007) — A Tutorial on Spectral Clustering](https://arxiv.org/abs/0711.0189)

<a id="t-grano"></a>

## Grano

Qué representa exactamente una fila de la fact.

Es la declaración precisa de qué representa una fila de la tabla de hechos. Se define antes de elegir dimensiones y medidas, porque determina cuáles tienen sentido y cómo se agregan. Mezclar niveles, como pedidos completos y líneas de pedido, provoca dobles conteos. Si necesitás dos niveles, usá dos tablas. Después de cargar, comprobá filas y totales contra el origen.

**Ejemplo:** Una fila por cada línea de pedido.

**Clases:** [Clase 215 — Modelado dimensional: star/snowflake schemas](../../classes/parte-5-ingenieria-de-datos/215-modelado-dimensional-star-snowflake-schemas/README.md)

**Términos asociados:** [Hecho (*fact*)](h.md#t-hechofact) · [Dimensión](d.md#t-dimension) · [Join](j.md#t-join)

**Contenidos asociados:** Star schema: fact + dims; Snowflake schema: dims normalizadas; Surrogate keys vs natural keys; Slowly Changing Dimensions (SCD 1/2/3); Date dimension; Granularidad de la fact

**Fuentes de la clase 215:**

- Kimball, R. & Ross, M. *The Data Warehouse Toolkit* (Wiley, 3ª ed., 2013) — la biblia del modelado dimensional.
- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 8**.
- [dbt docs](https://docs.getdbt.com/) — el ecosistema moderno.
- [The Open Source Data Stack Conference](https://www.coalesce.io/) — talks de Kimball moderno con DuckDB/dbt.
- [`dim_date` SQL generator](https://github.com/calogica/dbt-date) — dbt package listo para usar.

<a id="t-greedybeamsearch"></a>

## Greedy / beam search

Elegir siempre el mejor token, o seguir varios caminos.

Son estrategias para convertir las probabilidades del decoder en una secuencia. Greedy toma en cada paso el token más probable: es rápida, pero una elección temprana puede conducir a una frase peor. Beam search mantiene varios candidatos parciales y se queda con los de mejor puntaje acumulado. Cuesta más y es común en traducción. Para generación abierta suele preferirse el muestreo con temperatura.

**Cuidado:** Ninguna garantiza la mejor secuencia posible, y greedy puede caer en repeticiones.

**Clases:** [Clase 141 — Encoder-Decoder para traducción](../../classes/parte-2-deep-learning/141-encoder-decoder-para-traduccion/README.md)

**Términos asociados:** [Decoder](d.md#t-decoder) · [ε-greedy](simbolos.md#t-greedy) · [Temperatura (`T`)](t.md#t-temperaturat) · [Logits](l.md#t-logits) · [BLEU](b.md#t-bleu)

**Fuentes de la clase 141:**

- Géron, **cap. 16** — *Encoder-Decoder Network for Neural Machine Translation*.
- Sutskever, Vinyals & Le (2014), *Sequence to Sequence Learning with Neural Networks*, NeurIPS.
- Cho et al. (2014), *Learning Phrase Representations using RNN Encoder-Decoder*.
- Papineni et al. (2002), *BLEU*, ACL.

<a id="t-gridsearchcvestimatorparamgridcvscoringnjobs"></a>

## `GridSearchCV(estimator, param_grid, cv, scoring, n_jobs)`

Evalúa el **producto cartesiano** de `param_grid` con CV. Total de fits = ∏ |valores| × `cv`. Determinista y exhaustivo dentro del grid.

Busca hiperparámetros probando todas las combinaciones de una grilla con validación cruzada. Es exhaustivo dentro de lo que definís y fácil de reproducir si el modelo también fija su azar. Conviene con pocos hiperparámetros y valores discretos. El costo crece al multiplicar opciones y folds; `n_jobs` permite paralelizar. Para espacios amplios o continuos, la búsqueda aleatoria suele aprovechar mejor el presupuesto. En un pipeline, los nombres usan doble guion bajo.

**Ejemplo:** `GridSearchCV(pipe, {"mod__alpha": [0.1, 1, 10]}, cv=5, n_jobs=-1)`

**Cuidado:** Si el mejor valor cae en un borde de la grilla, probá ampliarla.

**Clases:** [Clase 057 — Fine-tuning: grid search y randomized search](../../classes/parte-1-machine-learning-clasico/057-fine-tuning-grid-search-randomized-search/README.md)

**Términos asociados:** [`RandomizedSearchCV(estimator, param_distributions, n_iter, cv, scoring)`](r.md#t-randomizedsearchcvestimatorparamdistributionsnitercvscoring) · [`best_params_`](b.md#t-bestparams) · [`cv_results_`](c.md#t-cvresults) · [`refit=True` (default)](r.md#t-refittruedefault)

**Contenidos asociados:** Hiperparámetros vs parámetros; `param_grid` y `scoring`; `cv` y `n_jobs=-1`; `GridSearchCV`; `RandomizedSearchCV` con distribuciones (`randint`, `loguniform`); Pipelines + HPO con sintaxis `step__hparam`; Inspeccionar `cv_results_`

**Fuentes de la clase 057:**

- Géron, **cap. 2** § *Fine-Tune Your Model*.
- [sklearn — `GridSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.GridSearchCV.html)
- [sklearn — `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.RandomizedSearchCV.html)
- [sklearn — Successive Halving (experimental)](https://scikit-learn.org/1.8/modules/grid_search.html#successive-halving-user-guide)
- [Optuna docs](https://optuna.readthedocs.io/) — TPE, pruners, dashboard.
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.

<a id="t-gridspec"></a>

## `GridSpec`

Layout irregular avanzado: define grilla y asigna spans manualmente ("plot grande arriba + 3 pequeños abajo"). Mucho más flexible que `subplots(n, m)`.

Permite diseñar composiciones en las que algunos gráficos ocupan más espacio que otros. Definís una grilla y asignás a cada eje un rango de celdas con la misma notación de slicing de arrays. También se pueden fijar proporciones de anchos y altos. Sirve para tableros con un panel principal y paneles auxiliares. Usalo cuando la composición no sea uniforme. Decidí siempre según lo que quieras comunicar.

**Ejemplo:** Un gráfico grande arriba que ocupa toda la fila y tres pequeños debajo.

**Cuidado:** Definir la grilla no dibuja nada; hay que crear cada eje con add_subplot.

**Clases:** [Clase 037 — Matplotlib: subplots y gridspec](../../classes/parte-0-prerrequisitos/037-matplotlib-subplots-y-gridspec/README.md)

**Términos asociados:** [Grilla](g.md#t-grilla) · [Span](s.md#t-span) · [`add_subplot(spec)`](a.md#t-addsubplotspec) · [`plt.subplots(n, m)`](p.md#t-pltsubplotsnm)

**Contenidos asociados:** `plt.subplots(nrows, ncols)`; Iterar con `.flat`; `sharex`/`sharey`; `GridSpec` para layouts irregulares; `constrained_layout` vs `tight_layout`; `add_subplot` con posiciones custom

**Fuentes de la clase 037:**

- VanderPlas, **cap. 4** § 4.6.
- [GridSpec tutorial](https://matplotlib.org/3.10.8/users/explain/axes/arranging_axes.html)

<a id="t-grilla"></a>

## Grilla

Filas y columnas imaginarias donde se ubican los Axes.

Es la división imaginaria de la figura en filas y columnas que sirve de plantilla para ubicar gráficos. Cada eje puede ocupar una celda o varias. Pensar primero la grilla ayuda a decidir jerarquía: qué panel es el principal y cuáles acompañan. La grilla de líneas de referencia dentro de un gráfico es otra cosa, que se activa con grid.

**Ejemplo:** Un diseño de dos filas y tres columnas tiene seis celdas disponibles.

**Cuidado:** No confundir la grilla de paneles con las líneas guía de un eje.

**Clases:** [Clase 037 — Matplotlib: subplots y gridspec](../../classes/parte-0-prerrequisitos/037-matplotlib-subplots-y-gridspec/README.md)

**Términos asociados:** [`GridSpec`](g.md#t-gridspec) · [Span](s.md#t-span) · [`plt.subplots(n, m)`](p.md#t-pltsubplotsnm)

**Contenidos asociados:** `plt.subplots(nrows, ncols)`; Iterar con `.flat`; `sharex`/`sharey`; `GridSpec` para layouts irregulares; `constrained_layout` vs `tight_layout`; `add_subplot` con posiciones custom

**Fuentes de la clase 037:**

- VanderPlas, **cap. 4** § 4.6.
- [GridSpec tutorial](https://matplotlib.org/3.10.8/users/explain/axes/arranging_axes.html)

<a id="t-groupbyhaving"></a>

## GROUP BY + HAVING

**GROUP BY**: agrupa filas por valor(es). **HAVING**: filtra los **grupos** después de agregar (no se puede con WHERE).

Sirve para responder preguntas por categoría, como cuánto compró cada cliente. `GROUP BY` junta las filas que comparten los valores indicados y las funciones de agregación producen una fila por grupo. `HAVING` filtra después, según el resultado agregado. Usá `WHERE` para descartar filas antes de agrupar, que además reduce el trabajo, y `HAVING` solo para condiciones sobre el grupo. Las columnas seleccionadas deberían estar en el agrupamiento o dentro de una agregación.

**Ejemplo:** `SELECT cliente_id, SUM(monto) FROM ordenes GROUP BY cliente_id HAVING COUNT(*) > 1`

**Cuidado:** Algunos motores, como SQLite, aceptan columnas sueltas y devuelven un valor poco predecible.

**Clases:** [Clase 043 — SQL fundamental: SELECT, WHERE, JOIN, GROUP BY, HAVING](../../classes/parte-0-prerrequisitos/043-sql-fundamental-select-where-join-group-by-having/README.md)

**Términos asociados:** [Funciones de agregación](f.md#t-funcionesdeagregacion) · [Orden lógico vs escrito](o.md#t-ordenlogicovsescrito) · [`PARTITION BY` vs `GROUP BY`](p.md#t-partitionbyvsgroupby)

**Contenidos asociados:** SELECT, FROM, WHERE; Operadores WHERE; JOINs (inner/left/right/full); GROUP BY + agregadas; HAVING vs WHERE; ORDER BY, LIMIT, OFFSET; Orden lógico ≠ orden escrito

**Fuentes de la clase 043:**

- Tanimura, *SQL for Data Scientists*, caps. 1-3.
- [SQLite SELECT docs](https://www.sqlite.org/lang_select.html)
- [DuckDB docs](https://duckdb.org/docs/)

<a id="t-grupo"></a>

## Grupo

Las filas que comparten un valor de la clave.

Es el conjunto de filas que tienen el mismo valor, o la misma combinación de valores, en las columnas usadas para agrupar. Cada grupo se procesa por separado. Mirar su tamaño es clave: un promedio basado en muy pocas filas es mucho menos confiable. Con size podés revisar cuántos casos tiene cada uno antes de comparar resultados. Conocer su composición ayuda a interpretar cada resumen.

**Ejemplo:** Todas las ventas de una misma región forman un grupo al agrupar por región.

**Cuidado:** Variantes de escritura de una categoría crean grupos separados sin que lo busques.

**Clases:** [Clase 028 — Pandas: groupby (split-apply-combine)](../../classes/parte-0-prerrequisitos/028-pandas-groupby-split-apply-combine/README.md)

**Términos asociados:** [Split-apply-combine](s.md#t-splitapplycombine) · [Clave](c.md#t-clave) · [Agregar](a.md#t-agregar)

**Contenidos asociados:** Split-apply-combine: el patrón; `agg` (= aggregate); `transform`; `filter`; `apply`: el más flexible, el más lento; Múltiples columnas de agrupación

**Fuentes de la clase 028:**

- VanderPlas, **cap. 3** § 3.9.
- [pandas groupby user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/groupby.html)
- Wickham, ["The split-apply-combine strategy for data analysis"](https://www.jstatsoft.org/article/view/v040i01) (J Stat Software, 2011).

<a id="t-guidancescale"></a>

## `guidance_scale`

Cuánto se exagera el efecto del prompt.

Es el parámetro de las pipelines de difusión que fija la fuerza de la classifier-free guidance: cuánto se exagera la diferencia entre la predicción con prompt y sin él. Valores mayores siguen más literalmente el texto, pero pueden quemar colores, deformar figuras y reducir la variedad. Ajustalo con la semilla fija para aislar su efecto, partiendo del valor recomendado por el modelo.

**Cuidado:** Los modelos acelerados o destilados suelen requerir valores muy bajos.

**Clases:** [Clase 160 — Stable Diffusion XL + ControlNet en profundidad](../../classes/parte-2-deep-learning/160-stable-diffusion-xl-controlnet/README.md)

**Términos asociados:** [CFG](c.md#t-cfg) · [Text encoder](t.md#t-textencoder) · [ControlNet](c.md#t-controlnet)

**Fuentes de la clase 160:**

- Podell et al. (2023), *SDXL*.
- Zhang et al. (2023), *ControlNet*, ICCV.
- [diffusers docs](https://huggingface.co/docs/diffusers).
- [Flux (Black Forest Labs)](https://blackforestlabs.ai/).
- [CivitAI](https://civitai.com/) — comunidad LoRA/checkpoints.
