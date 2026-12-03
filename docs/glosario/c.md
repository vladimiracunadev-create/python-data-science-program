# Glosario — C

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-c"></a>

## `C`

Precio de cada violación del margen.

Controla en un SVM cuánto importa respetar los datos frente a mantener ancha la franja. Un valor alto castiga fuerte cada violación y tiende a un margen angosto que sigue de cerca el entrenamiento; uno bajo tolera más errores y produce una solución más suave. Buscalo en escala logarítmica con validación cruzada, junto con gamma si usás RBF. Su efecto depende de la escala de las variables.

**Clases:** [Clase 077 — SVM lineal](../../classes/parte-1-machine-learning-clasico/077-svm-lineal/README.md) · [Clase 078 — SVM no lineal: kernel polinomial y RBF](../../classes/parte-1-machine-learning-clasico/078-svm-no-lineal-kernel-polinomial-rbf/README.md) · [Clase 079 — SVM para regresión (SVR)](../../classes/parte-1-machine-learning-clasico/079-svm-para-regresion/README.md)

**Términos asociados:** [`C` (regularización)](c.md#t-cregularizacion) · [Margen](m.md#t-margen) · [`gamma` (γ)](g.md#t-gamma) · [Hinge loss](h.md#t-hingeloss)

**Fuentes de la clase 077:**

- Géron, A. *Hands-On Machine Learning*, 3ra ed., **cap. 5 — "Support Vector Machines"**, sección *"Linear SVM Classification"*.
- scikit-learn user guide: [1.4. Support Vector Machines](https://scikit-learn.org/1.8/modules/svm.html).
- API: [`sklearn.svm.LinearSVC`](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.LinearSVC.html).

<a id="t-cregularizacion"></a>

## `C` (regularización)

Inverso del parámetro de regularización L2. **C alto** → poca tolerancia a violaciones del margen → margen estrecho, posible overfit. **C bajo** → margen amplio, más violaciones permitidas, modelo más simple.

Es el parámetro con que scikit-learn regula en SVM el compromiso entre error y simplicidad, y funciona al revés de alpha: subirlo significa regularizar menos. Con valores altos el modelo intenta acertar más puntos de entrenamiento; con bajos prioriza un margen amplio. Ajustalo en escala logarítmica con validación cruzada. Un valor óptimo no se traslada entre datos, kernels o escalas de variables distintas.

**Clases:** [Clase 078 — SVM no lineal: kernel polinomial y RBF](../../classes/parte-1-machine-learning-clasico/078-svm-no-lineal-kernel-polinomial-rbf/README.md)

**Términos asociados:** [`C`](c.md#t-c) · [`alpha`](a.md#t-alpha) · [Regularizar](r.md#t-regularizar) · [Margen](m.md#t-margen)

**Contenidos asociados:** Datos no linealmente separables (moons, circles); Polynomial features manuales vs kernel trick; Kernel polinomial: `degree`, `coef0`, `gamma`; Kernel RBF (Gaussian): `gamma` como inverso del ancho; `C` (regularización) × `gamma` (forma); Complejidad O(n²)–O(n³) y `LinearSVC` / `SGDClassifier` para N grande

**Fuentes de la clase 078:**

- Géron, **cap. 5** — *Nonlinear SVM Classification* y *The Kernel Trick*.
- [sklearn — SVC](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.SVC.html)
- [sklearn — RBF kernel intuition](https://scikit-learn.org/1.8/auto_examples/svm/plot_rbf_parameters.html)
- [sklearn — Kernel approximation (Nystroem)](https://scikit-learn.org/1.8/modules/kernel_approximation.html)

<a id="t-cabeza"></a>

## Cabeza

Las capas finales, propias de tu tarea.

Cuando reutilizás una red preentrenada, sus capas iniciales ya saben extraer características generales, pero su salida responde a la tarea original. La cabeza es la parte final que reemplazás por capas nuevas, con la cantidad de salidas y la activación que tu problema necesita. Suele entrenarse primero con la base congelada, porque arranca con pesos aleatorios. Después podés decidir si descongelar parte de la base para ajustar mejor.

**Ejemplo:** Para clasificar tus propias categorías, quitás el clasificador original y agregás una capa densa nueva.

**Cuidado:** No la confundas con las cabezas de atención de un Transformer.

**Clases:** [Clase 112 — Transfer learning, unsupervised pretraining](../../classes/parte-2-deep-learning/112-transfer-learning-unsupervised-pretraining/README.md) · [Clase 131 — Transfer learning con CNNs preentrenadas](../../classes/parte-2-deep-learning/131-transfer-learning-con-cnns-preentrenadas/README.md) · [Clase 231 — Capstone 3: visión por computadora con transfer learning](../../classes/parte-8-capstones/231-capstone-3-vision-por-computadora-con-transfer-learning/README.md)

**Términos asociados:** [Head](h.md#t-head) · [Base](b.md#t-base) · [Congelar](c.md#t-congelar) · [Fine-tuning](f.md#t-finetuning) · [Cabeza (head)](c.md#t-cabezahead)

**Fuentes de la clase 112:**

- Géron, **cap. 11** — *Reusing Pretrained Layers*.
- [Keras Applications](https://keras.io/api/applications/) — catálogo de modelos preentrenados.
- Pan & Yang (2010), *A Survey on Transfer Learning*, IEEE TKDE.
- Chen et al. (2020), *A Simple Framework for Contrastive Learning of Visual Representations (SimCLR)*, ICML.
- He et al. (2022), *Masked Autoencoders Are Scalable Vision Learners (MAE)*, CVPR.

<a id="t-cabezahead"></a>

## Cabeza (head)

Una salida propia que parte de un tronco común.

Una cabeza es la parte final de una red dedicada a una salida específica, que parte de un tronco compartido. Permite resolver varias tareas con una misma representación o reemplazar la salida de un modelo preentrenado por una adecuada a tu problema. Cada una tiene su activación y su pérdida, que se pueden ponderar. Usalas cuando las tareas compartan información útil.

**Ejemplo:** Un modelo de imágenes puede tener una cabeza que clasifique el objeto y otra que estime su posición.

**Cuidado:** Si las tareas compiten o sus pérdidas tienen escalas muy distintas, una puede dominar el entrenamiento.

**Clases:** [Clase 103 — Keras Functional API y Subclassing](../../classes/parte-2-deep-learning/103-keras-functional-api-y-subclassing/README.md)

**Términos asociados:** [Cabeza](c.md#t-cabeza) · [Grafo](g.md#t-grafo) · [Fine-tuning](f.md#t-finetuning) · [Congelar](c.md#t-congelar)

**Fuentes de la clase 103:**

- Géron, **cap. 10** — *The Functional API* y *The Subclassing API*.
- Cheng et al. (2016), *Wide & Deep Learning for Recommender Systems*, DLRS.
- [Keras — The Functional API](https://keras.io/guides/functional_api/).
- [Keras — Making new layers and models via subclassing](https://keras.io/guides/making_new_layers_and_models_via_subclassing/).

<a id="t-cache"></a>

## Cache

Guardar un resultado para no volver a calcularlo.

Evita repetir trabajo caro: la primera vez calculás el resultado y lo guardás, y las siguientes lo leés. En un pipeline de datos permite no volver a leer y decodificar en cada época; en otros contextos conserva consultas o respuestas ya obtenidas. Conviene cuando el cálculo se repite y el resultado cabe en memoria o disco. Hay que decidir cuándo deja de ser válido.

**Cuidado:** No caches transformaciones aleatorias, como augmentation: repetirías siempre la misma variante.

**Clases:** [Clase 124 — tf.data API](../../classes/parte-2-deep-learning/124-tf-data-api/README.md) · [Clase 194 — Versionado de datos con DVC](../../classes/parte-4-mlops/194-versionado-de-datos-con-dvc/README.md) · [Clase 198 — Docker para empaquetar modelos](../../classes/parte-4-mlops/198-docker-para-empaquetar-modelos/README.md)

**Términos asociados:** [Pipeline de datos](p.md#t-pipelinededatos) · [Prefetch](p.md#t-prefetch) · [KV cache](k.md#t-kvcache) · [Augmentation](a.md#t-augmentation)

**Fuentes de la clase 124:**

- Géron, **cap. 13** — *The Data API*.
- [TF — tf.data: Build TensorFlow input pipelines](https://www.tensorflow.org/guide/data).
- [TF — Better performance with the tf.data API](https://www.tensorflow.org/guide/data_performance).

<a id="t-calibracion"></a>

## Calibración

Propiedad de que `P(y=1 | ŷ=p) ≈ p` para todo `p`. Un modelo calibrado al 0.7 acierta como positivo el 70% de las veces que dice "0.7".

Importa cuando vas a usar la probabilidad, no solo el orden, por ejemplo para calcular un costo esperado. Un modelo está calibrado si entre los casos a los que asigna cierta probabilidad, esa proporción resulta positiva. Se revisa en datos no usados para entrenar, con diagramas de confiabilidad, Brier o ECE, y puede corregirse con Platt o isotónica. Volvé a verificarla si cambia la población.

**Clases:** [Clase 075 — Regresión logística binaria y softmax](../../classes/parte-1-machine-learning-clasico/075-regresion-logistica-binaria-y-softmax/README.md) · [Clase 083 — Voting classifiers: hard y soft](../../classes/parte-1-machine-learning-clasico/083-voting-classifiers-hard-soft/README.md) · [Clase 169 — TF Lite (mobile/embedded)](../../classes/parte-2-deep-learning/169-tf-lite-mobile-embedded/README.md) · [Clase 224 — Métricas de fairness: demographic parity, equalized odds, calibration](../../classes/parte-7-etica-fairness-privacidad/224-metricas-de-fairness-demographic-parity-equalized-odds-calibration/README.md)

**Términos asociados:** [Reliability diagram](r.md#t-reliabilitydiagram) · [Brier score](b.md#t-brierscore) · [`CalibratedClassifierCV`](c.md#t-calibratedclassifiercv) · [Discriminación](d.md#t-discriminacion)

**Contenidos asociados:** Sigmoide y log-odds; Log-loss (cross-entropy binaria); Regularización (`C`, `penalty`); Softmax para multiclase; Softmax vs one-vs-rest; Predict_proba y calibración

**Fuentes de la clase 075:**

- Géron, **cap. 4** § *Logistic Regression* y § *Softmax Regression*.
- [sklearn — Probability calibration](https://scikit-learn.org/1.8/modules/calibration.html)
- [sklearn — `LogisticRegression`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LogisticRegression.html)
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML — paper canónico sobre Platt vs isotonic en RF, SVM, boosting, NB.
- Guo et al. (2017), *On Calibration of Modern Neural Networks* — temperature scaling.

<a id="t-calibrado"></a>

## Calibrado

Entre los casos con «70 %», cerca del 70 % resultan positivos.

Describe un modelo cuyas probabilidades se corresponden con las frecuencias observadas: de todos los casos con una probabilidad dada, aproximadamente esa fracción resulta positiva. Lo necesitás para decidir con costos, comunicar riesgo o comparar casos entre sistemas. Se comprueba con datos separados. La calibración es una propiedad de grupos, no una garantía sobre cada individuo, y un modelo calibrado puede discriminar poco si siempre predice la prevalencia.

**Clases:** [Clase 076 — Calibración de probabilidades: Platt, isotonic, temperature scaling](../../classes/parte-1-machine-learning-clasico/076-calibracion-de-probabilidades-platt-isotonic/README.md)

**Términos asociados:** [Calibración](c.md#t-calibracion) · [Discriminación](d.md#t-discriminacion) · [ECE](e.md#t-ece) · [Reliability diagram](r.md#t-reliabilitydiagram)

**Fuentes de la clase 076:**

- Platt (1999), *Probabilistic Outputs for Support Vector Machines*.
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML.
- Guo et al. (2017), *On Calibration of Modern Neural Networks*, ICML.
- [sklearn calibration docs](https://scikit-learn.org/1.8/modules/calibration.html).

<a id="t-calibrador"></a>

## Calibrador

Segundo modelo que corrige las probabilidades del primero.

Arregla las probabilidades sin volver a entrenar el modelo principal. Es una función pequeña que recibe sus puntajes y aprende, con datos no usados en ese entrenamiento, qué probabilidad corresponde a cada uno. Puede ser una sigmoide o una regresión isotónica. Usalo cuando el diagrama muestra desvíos sistemáticos. Como es monótono, mantiene en general el orden, aunque la isotónica puede crear empates.

**Cuidado:** Ajustarlo con los mismos datos de entrenamiento produce correcciones engañosas.

**Clases:** [Clase 076 — Calibración de probabilidades: Platt, isotonic, temperature scaling](../../classes/parte-1-machine-learning-clasico/076-calibracion-de-probabilidades-platt-isotonic/README.md)

**Términos asociados:** [`CalibratedClassifierCV`](c.md#t-calibratedclassifiercv) · [Calibración](c.md#t-calibracion) · [Sigmoide](s.md#t-sigmoide) · [Reliability diagram](r.md#t-reliabilitydiagram)

**Fuentes de la clase 076:**

- Platt (1999), *Probabilistic Outputs for Support Vector Machines*.
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML.
- Guo et al. (2017), *On Calibration of Modern Neural Networks*, ICML.
- [sklearn calibration docs](https://scikit-learn.org/1.8/modules/calibration.html).

<a id="t-calibratedclassifiercv"></a>

## `CalibratedClassifierCV`

Wrapper de sklearn que envuelve un clasificador base y calibra sus probabilidades vía cross-validation interno. Métodos: `'sigmoid'` (Platt) o `'isotonic'`.

Corrige las probabilidades de un clasificador sin que programes la validación. Ajusta el modelo y aprende, sobre datos apartados en cada fold, una función que transforma sus puntajes: sigmoide, con pocos parámetros, o isotónica, más flexible. Usalo cuando el orden es bueno pero las probabilidades no. La isotónica necesita más datos porque puede sobreajustar. Evaluá el resultado con una prueba separada y revisá la curva de confiabilidad.

**Clases:** [Clase 075 — Regresión logística binaria y softmax](../../classes/parte-1-machine-learning-clasico/075-regresion-logistica-binaria-y-softmax/README.md)

**Términos asociados:** [Calibrador](c.md#t-calibrador) · [Calibración](c.md#t-calibracion) · [Reliability diagram](r.md#t-reliabilitydiagram) · [Sigmoide σ(z)](s.md#t-sigmoidez)

**Contenidos asociados:** Sigmoide y log-odds; Log-loss (cross-entropy binaria); Regularización (`C`, `penalty`); Softmax para multiclase; Softmax vs one-vs-rest; Predict_proba y calibración

**Fuentes de la clase 075:**

- Géron, **cap. 4** § *Logistic Regression* y § *Softmax Regression*.
- [sklearn — Probability calibration](https://scikit-learn.org/1.8/modules/calibration.html)
- [sklearn — `LogisticRegression`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LogisticRegression.html)
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML — paper canónico sobre Platt vs isotonic en RF, SVM, boosting, NB.
- Guo et al. (2017), *On Calibration of Modern Neural Networks* — temperature scaling.

<a id="t-callback"></a>

## Callback

Una función que le entregás a otra para que ella la llame.

Permite que un código general delegue una parte específica en vos. Pasás la función sin llamarla y quien la recibe decide cuándo ejecutarla y con qué datos. Así `sorted` puede ordenar por cualquier criterio, o un entrenamiento puede avisarte al terminar cada vuelta. Usalos cuando querés personalizar un proceso sin modificar su implementación. Revisá qué argumentos va a entregar para que tu función los acepte.

**Ejemplo:** En `sorted(palabras, key=len)`, `len` es el callback que calcula el criterio.

**Cuidado:** Pasar el resultado de ejecutar la función en vez de la función misma.

**Clases:** [Clase 008 — Funciones: args, kwargs, lambdas, closures](../../classes/parte-0-prerrequisitos/008-funciones-args-kwargs-lambdas-closures/README.md) · [Clase 104 — Callbacks, TensorBoard, guardar/restaurar modelos](../../classes/parte-2-deep-learning/104-callbacks-tensorboard-guardar-restaurar-modelos/README.md) · [Clase 123 — PyTorch Lightning: Trainer, callbacks, distributed](../../classes/parte-2-deep-learning/123-pytorch-lightning-trainer-distribuido/README.md)

**Términos asociados:** [First-class object](f.md#t-firstclassobject) · [Lambda](l.md#t-lambda) · [Función](f.md#t-funcion)

**Contenidos asociados:** Argumentos: posicional, keyword, default; `*args` y `**kwargs`; Keyword-only con `*` separador; Funciones como objetos; Lambdas: dónde sí y dónde no; Closures: capturando scope

**Fuentes de la clase 008:**

- Ramalho, *Fluent Python* 2e — caps. 7 y 9.
- [Python docs — More on Defining Functions](https://docs.python.org/3.12/tutorial/controlflow.html#more-on-defining-functions)
- [PEP 3102 — Keyword-Only Arguments](https://peps.python.org/pep-3102/)

<a id="t-camporeceptivo"></a>

## Campo receptivo

Zona de la imagen original que influye en una salida.

Indica qué parte de la entrada original puede influir en una activación determinada. En la primera convolución es el tamaño del filtro; al apilar capas, aplicar strides, pooling o dilataciones, crece. Importa porque una salida no puede usar información que queda fuera de su campo: para reconocer objetos grandes o dependencias largas necesitás que sea suficiente. Calculalo al diseñar una arquitectura o al elegir dilataciones.

**Ejemplo:** Dos convoluciones consecutivas de tres por tres con stride uno cubren una zona de cinco por cinco.

**Cuidado:** El campo teórico puede ser mayor que la zona que efectivamente pesa en la salida.

**Clases:** [Clase 128 — Capas convolucionales, filtros, feature maps](../../classes/parte-2-deep-learning/128-capas-convolucionales-filtros-feature-maps/README.md) · [Clase 138 — 1D CNNs y WaveNet](../../classes/parte-2-deep-learning/138-1d-cnns-y-wavenet/README.md)

**Términos asociados:** [Filtro (kernel)](f.md#t-filtrokernel) · [Stride](s.md#t-stride) · [Dilatación (`d`)](d.md#t-dilataciond) · [Pooling](p.md#t-pooling)

**Fuentes de la clase 128:**

- Géron, **cap. 14** — *Deep Computer Vision Using Convolutional Neural Networks*.
- LeCun et al. (1998), *Gradient-based learning applied to document recognition* — LeNet, paper canónico.
- [Keras Conv2D](https://keras.io/api/layers/convolution_layers/convolution2d/).
- [CS231n CNN notes](https://cs231n.github.io/convolutional-networks/) — referencia clásica de Stanford.

<a id="t-canal"></a>

## Canal

Una "capa" de la imagen: 1 en gris, 3 en RGB.

Una imagen no es solo alto por ancho: cada posición puede tener varios valores. Un canal es una de esas capas: una imagen en escala de grises tiene uno y una RGB tiene tres. Dentro de una red convolucional, cada filtro produce un canal nuevo, llamado mapa de características, así que la profundidad suele crecer mientras el tamaño espacial disminuye. Revisá el orden de dimensiones que espera tu librería.

**Cuidado:** Keras suele poner los canales al final y PyTorch antes del alto y el ancho.

**Clases:** [Clase 128 — Capas convolucionales, filtros, feature maps](../../classes/parte-2-deep-learning/128-capas-convolucionales-filtros-feature-maps/README.md)

**Términos asociados:** [Filtro (kernel)](f.md#t-filtrokernel) · [Pooling](p.md#t-pooling) · [Tensor](t.md#t-tensor) · [`shape`](s.md#t-shape)

**Fuentes de la clase 128:**

- Géron, **cap. 14** — *Deep Computer Vision Using Convolutional Neural Networks*.
- LeCun et al. (1998), *Gradient-based learning applied to document recognition* — LeNet, paper canónico.
- [Keras Conv2D](https://keras.io/api/layers/convolution_layers/convolution2d/).
- [CS231n CNN notes](https://cs231n.github.io/convolutional-networks/) — referencia clásica de Stanford.

<a id="t-canary"></a>

## Canary

Una fracción chica de usuarios recibe de verdad el modelo nuevo.

Limita el daño al estrenar un modelo: una fracción pequeña de usuarios recibe de verdad sus respuestas mientras el resto sigue con el actual. Se observan métricas de guarda y de negocio y, si todo va bien, se amplía por escalones; si no, se vuelve atrás según reglas definidas antes. La asignación debe ser estable. Con poco tráfico sirve para detectar fallas gruesas, no mejoras finas.

**Cuidado:** Calculá cuántos datos necesitás y no frenes apenas un p-valor parezca significativo.

**Clases:** [Clase 204 — Shadow deployment y canary releases](../../classes/parte-4-mlops/204-shadow-deployment-y-canary-releases/README.md)

**Términos asociados:** [Shadow](s.md#t-shadow) · [Asignación estable](a.md#t-asignacionestable) · [Rollback](r.md#t-rollback) · [Poder estadístico](p.md#t-poderestadistico) · [A/B test](a.md#t-abtest)

**Contenidos asociados:** Shadow vs canary vs blue-green vs A/B; Implementación: app-level vs infra-level; Métrica de "salud" del canary; Rollback automático; Análisis de shadow data; A/B test riguroso

**Fuentes de la clase 204:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 11** — *Model Deployment* y *Continuous Delivery*.
- Fowler, M. — [*CanaryRelease*](https://martinfowler.com/bliki/CanaryRelease.html) y [*BlueGreenDeployment*](https://martinfowler.com/bliki/BlueGreenDeployment.html).
- [Istio Traffic Splitting tutorial](https://istio.io/latest/docs/tasks/traffic-management/traffic-shifting/).
- Kohavi, R. et al. *Trustworthy Online Controlled Experiments* (Cambridge, 2020) — la biblia del A/B test.
- [LaunchDarkly](https://launchdarkly.com/) / [Unleash](https://www.getunleash.io/) — feature flags as a service.

<a id="t-candidato"></a>

## Candidato

Una combinación concreta de hiperparámetros.

Es una combinación específica de valores que la búsqueda va a evaluar. Con validación cruzada, cada candidato se entrena una vez por fold, de modo que el costo total depende de la cantidad de candidatos y de folds. Pensar en estos términos ayuda a presupuestar antes de lanzar una búsqueda. En una grilla se enumeran todos; en una búsqueda aleatoria se muestrea una cantidad fija.

**Ejemplo:** Una profundidad concreta junto con una cantidad concreta de árboles es un candidato.

**Cuidado:** Sumar un hiperparámetro a una grilla multiplica los candidatos.

**Clases:** [Clase 057 — Fine-tuning: grid search y randomized search](../../classes/parte-1-machine-learning-clasico/057-fine-tuning-grid-search-randomized-search/README.md)

**Términos asociados:** [Trial](t.md#t-trial) · [Hiperparámetro](h.md#t-hiperparametro) · [`GridSearchCV(estimator, param_grid, cv, scoring, n_jobs)`](g.md#t-gridsearchcvestimatorparamgridcvscoringnjobs) · [Score de CV](s.md#t-scoredecv)

**Contenidos asociados:** Hiperparámetros vs parámetros; `param_grid` y `scoring`; `cv` y `n_jobs=-1`; `GridSearchCV`; `RandomizedSearchCV` con distribuciones (`randint`, `loguniform`); Pipelines + HPO con sintaxis `step__hparam`; Inspeccionar `cv_results_`

**Fuentes de la clase 057:**

- Géron, **cap. 2** § *Fine-Tune Your Model*.
- [sklearn — `GridSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.GridSearchCV.html)
- [sklearn — `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.RandomizedSearchCV.html)
- [sklearn — Successive Halving (experimental)](https://scikit-learn.org/1.8/modules/grid_search.html#successive-halving-user-guide)
- [Optuna docs](https://optuna.readthedocs.io/) — TPE, pruners, dashboard.
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.

<a id="t-capa"></a>

## Capa

Un bloque que multiplica por pesos `W`, suma un sesgo y aplica una activación.

Una capa es un bloque de cálculo de la red que transforma lo que recibe. En el caso denso multiplica por una matriz de pesos, suma sesgos y aplica una activación. Encadenar capas permite construir representaciones cada vez más elaboradas. También afecta cómo se propagan las señales y los gradientes: al multiplicarse efectos a través de muchas capas, pueden reducirse o crecer demasiado, por eso importan inicialización, activación y normalización.

**Cuidado:** No toda capa tiene pesos: algunas solo transforman o regularizan.

**Clases:** [Clase 107 — Vanishing/exploding gradients](../../classes/parte-2-deep-learning/107-vanishing-exploding-gradients/README.md) · [Clase 119 — Losses, métricas, capas, modelos custom](../../classes/parte-2-deep-learning/119-losses-metricas-capas-modelos-custom/README.md) · [Clase 198 — Docker para empaquetar modelos](../../classes/parte-4-mlops/198-docker-para-empaquetar-modelos/README.md)

**Términos asociados:** [Capa densa](c.md#t-capadensa) · [Activación](a.md#t-activacion) · [Backpropagation](b.md#t-backpropagation) · [Inicialización](i.md#t-inicializacion)

**Fuentes de la clase 107:**

- Géron, **cap. 11** — *Training Deep Neural Networks*.
- Hochreiter (1991), thesis — primera descripción del vanishing gradient.
- Bengio, Simard & Frasconi (1994), *Learning Long-Term Dependencies with Gradient Descent is Difficult*.
- Glorot & Bengio (2010), *Understanding the difficulty of training deep feedforward neural networks*, AISTATS.

<a id="t-capadensa"></a>

## Capa densa

Conecta cada entrada con cada neurona.

En una capa densa cada neurona recibe todas las entradas de la capa anterior. Calcula combinaciones ponderadas más un sesgo y suele aplicar una activación. Es el bloque general para datos tabulares y para las partes finales de muchas redes. En Keras es Dense y definís cuántas unidades tiene. Su cantidad de parámetros crece con entradas por neuronas, así que en imágenes grandes conviene usar antes capas que aprovechen la estructura.

**Ejemplo:** Una capa densa de 10 neuronas con 4 entradas tiene 50 parámetros: 40 pesos y 10 sesgos.

**Cuidado:** No aprovecha por sí sola el orden o la posición de las entradas.

**Clases:** [Clase 102 — Keras Sequential API](../../classes/parte-2-deep-learning/102-keras-sequential-api/README.md)

**Términos asociados:** [Neurona](n.md#t-neurona) · [Capa oculta](c.md#t-capaoculta) · [Peso (`w`) y sesgo (`b`)](p.md#t-pesowysesgob) · [Capa](c.md#t-capa)

**Fuentes de la clase 102:**

- Géron, **cap. 10** — *The Sequential API*.
- [Keras — The Sequential model](https://keras.io/guides/sequential_model/).
- [Keras 3 release notes](https://keras.io/keras_3/).

<a id="t-capaoculta"></a>

## Capa oculta

Capa entre las entradas y la salida.

Es una capa situada entre las entradas y la salida, cuyos valores no se observan como datos ni como respuesta final. Cada una construye representaciones a partir de la anterior, lo que permite a la red aprender combinaciones no lineales. Más neuronas o capas aumentan la capacidad y también el costo y el riesgo de sobreajuste o dificultades de entrenamiento. Empezá con una arquitectura modesta y agrandala según la validación.

**Cuidado:** Sin activación no lineal, agregar capas ocultas no aumenta la expresividad.

**Clases:** [Clase 100 — Perceptrón, MLP y backpropagation](../../classes/parte-2-deep-learning/100-perceptron-mlp-y-backpropagation/README.md)

**Términos asociados:** [Neurona](n.md#t-neurona) · [Activación](a.md#t-activacion) · [Capa densa](c.md#t-capadensa) · [Capacidad](c.md#t-capacidad)

**Contenidos asociados:** Perceptrón clásico (Rosenblatt 1957); El problema XOR; MLP: input → hidden → output; Activación no lineal; Backpropagation (Rumelhart, Hinton & Williams 1986); Autograd / autodiff

**Fuentes de la clase 100:**

- Géron, **cap. 10** — *Introduction to Artificial Neural Networks with Keras*.
- Rumelhart, Hinton & Williams (1986), *Learning representations by back-propagating errors*, Nature — paper original de backprop.
- Goodfellow, Bengio & Courville (2016), *Deep Learning*, cap. 6 (online: <https://www.deeplearningbook.org/>).
- 3Blue1Brown — serie "But what is a neural network?" (4 videos, intuición visual de backprop).
- [Keras docs — Sequential model](https://keras.io/guides/sequential_model/).

<a id="t-capacidad"></a>

## Capacidad

Cuán complicadas pueden ser las formas que el modelo dibuja.

Es la variedad de formas que un modelo puede representar. Una recta tiene poca; un árbol profundo o una red grande, mucha. Más capacidad permite captar relaciones complejas, pero también memorizar ruido si faltan datos. La controlás con la familia de modelo, sus hiperparámetros y la regularización. Elegila con validación: si ambos errores son altos probablemente falte capacidad, y si hay una brecha grande probablemente sobre.

**Ejemplo:** Aumentar el grado de un polinomio permite curvas más complicadas.

**Cuidado:** La cantidad de parámetros no resume por sí sola la capacidad efectiva.

**Clases:** [Clase 051 — Desafíos del ML: overfitting, underfitting, datos insuficientes](../../classes/parte-1-machine-learning-clasico/051-desafios-del-ml-overfitting-underfitting-datos-insuficientes/README.md)

**Términos asociados:** [Overfitting](o.md#t-overfitting) · [Underfitting](u.md#t-underfitting) · [Regularización](r.md#t-regularizacion) · [Validation curve](v.md#t-validationcurve)

**Contenidos asociados:** Datos insuficientes; Datos no representativos (sampling bias); Datos de mala calidad (outliers, NaN, ruido); Features irrelevantes / feature engineering; Overfitting; Underfitting; Regularización (L1/L2, early stopping, dropout)

**Fuentes de la clase 051:**

- Géron, **cap. 1** § "Main challenges of machine learning" y § "Testing and validating".
- [sklearn — Validation curves](https://scikit-learn.org/1.8/modules/learning_curve.html)
- [sklearn — Underfitting vs. overfitting](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_underfitting_overfitting.html)
- Banko & Brill (2001), *Scaling to very very large corpora for natural language disambiguation*.
- Halevy, Norvig & Pereira (2009), *The Unreasonable Effectiveness of Data*.

<a id="t-capturarexcept"></a>

## Capturar (`except`)

Recibir el aviso y decidir qué hacer.

Permite que un fallo previsto no detenga todo el programa. El bloque `except` se ejecuta solo si dentro del `try` ocurre una excepción compatible, y con `as e` podés leer sus detalles. Capturá cuando tengas una respuesta concreta: reintentar, usar un valor alternativo, informar al usuario o registrar y volver a lanzar. Si no sabés qué hacer, es mejor dejar que suba.

**Ejemplo:** Al leer varias filas, atrapás `ValueError`, registrás la inválida y seguís con las demás.

**Cuidado:** `except Exception: pass` esconde errores de programación y deja resultados incompletos.

**Clases:** [Clase 009 — Manejo de excepciones y context managers](../../classes/parte-0-prerrequisitos/009-manejo-de-excepciones-y-context-managers/README.md)

**Términos asociados:** [Excepción](e.md#t-excepcion) · [`try/except/else/finally`](t.md#t-tryexceptelsefinally) · [Lanzar (`raise`)](l.md#t-lanzarraise) · [Log](l.md#t-log)

**Contenidos asociados:** Jerarquía de excepciones built-in; `try/except/else/finally`; Capturar específico, no genérico; Excepciones propias; Context managers: protocolo `__enter__`/`__exit__`; `@contextmanager` de `contextlib`

**Fuentes de la clase 009:**

- [Python Tutorial — Errors and Exceptions](https://docs.python.org/3.12/tutorial/errors.html)
- Ramalho, *Fluent Python* 2e — cap. 18 *Context Managers and else Blocks*.
- [`contextlib` docs](https://docs.python.org/3.12/library/contextlib.html)

<a id="t-cardinalidad"></a>

## Cardinalidad

Cómo se repite la clave en cada lado: uno a uno, uno a muchos...

Describe cuántas veces puede repetirse la clave de cada lado de una relación: uno a uno, uno a muchos, muchos a uno o muchos a muchos. Conocerla anticipa cuántas filas producirá una unión. La palabra también se usa para contar valores distintos de una columna, lo que decide si conviene un tipo categórico o qué codificación aplicar antes de modelar.

**Ejemplo:** Un cliente con varios pedidos es una relación uno a muchos.

**Cuidado:** Distinguí los dos sentidos: cardinalidad de una relación y cardinalidad como cantidad de categorías únicas.

**Clases:** [Clase 027 — Pandas: concat, merge, join](../../classes/parte-0-prerrequisitos/027-pandas-concat-merge-join/README.md) · [Clase 030 — Pandas: operaciones vectorizadas sobre strings](../../classes/parte-0-prerrequisitos/030-pandas-operaciones-vectorizadas-sobre-strings/README.md) · [Clase 055 — Feature Engineering avanzado: target encoding + MICE imputation](../../classes/parte-1-machine-learning-clasico/055-feature-engineering-avanzado-target-encoding-mice/README.md)

**Términos asociados:** [`validate`](v.md#t-validate) · [Clave](c.md#t-clave) · [`Categorical`](c.md#t-categorical) · [Target encoding](t.md#t-targetencoding)

**Contenidos asociados:** `concat` axis=0 (filas) vs axis=1 (columnas); `merge` how='inner'/'left'/'right'/'outer'; `on` vs `left_on`/`right_on`; `validate` para evitar duplicación; `indicator=True` para auditar; `df.join` por index

**Fuentes de la clase 027:**

- VanderPlas, **cap. 3** §§ 3.7-3.8.
- [pandas Merge user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/merging.html)

<a id="t-cart"></a>

## CART

Algoritmo que arma el árbol cortando de a dos ramas.

CART es el algoritmo con el que scikit-learn construye árboles de clasificación y regresión. Resuelve cómo armar reglas a partir de datos: en cada nodo prueba columnas y umbrales, elige el corte binario que más reduce la impureza o el error, y repite el proceso en cada hijo hasta cumplir un criterio de parada. Usalo cuando necesites un modelo interpretable, que no exige escalar las columnas y capta relaciones no lineales, o como pieza de bosques y boosting.

**Cuidado:** Un árbol solo es inestable: cambios chicos en los datos pueden producir reglas muy distintas.

**Clases:** [Clase 080 — Árboles de decisión: entrenamiento, visualización, CART](../../classes/parte-1-machine-learning-clasico/080-arboles-de-decision-entrenamiento-visualizacion-cart/README.md)

**Términos asociados:** [Voraz (*greedy*)](v.md#t-vorazgreedy) · [Gini](g.md#t-gini) · [Nodo](n.md#t-nodo) · [Random Forest](r.md#t-randomforest)

**Contenidos asociados:** `DecisionTreeClassifier` API; Algoritmo CART; Criterio Gini vs Entropy; Visualización: `plot_tree` y Graphviz; Interpretación de nodos; Decision boundary axis-aligned

**Fuentes de la clase 080:**

- Géron, **cap. 6** — *Decision Trees*, secciones *Training and Visualizing* y *Making Predictions*.
- [sklearn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [`DecisionTreeClassifier` API](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeClassifier.html)
- [Graphviz](https://graphviz.org/) — para `export_graphviz` + `dot`.

<a id="t-cartclassificationandregressiontrees"></a>

## CART (Classification And Regression Trees)

Algoritmo que entrena árboles **binarios** (cada split tiene exactamente 2 hijos). Greedy: en cada nodo elige el par `(feature k, threshold t_k)` que minimiza el costo `J = (m_left/m) · G_left + (m_right/m) · G_right`. No vuelve atrás (no es óptimo global).

Construye reglas de decisión legibles para clasificar o predecir números. En cada nodo prueba variables y cortes, elige el que mejor reduce la impureza o el error y repite en los dos grupos resultantes. Usalo para capturar no linealidades e interacciones sin escalar variables, y como base de Random Forest y boosting. Un árbol sin límites tiende a memorizar y cambia mucho con los datos, así que controlá su tamaño.

**Clases:** [Clase 080 — Árboles de decisión: entrenamiento, visualización, CART](../../classes/parte-1-machine-learning-clasico/080-arboles-de-decision-entrenamiento-visualizacion-cart/README.md)

**Términos asociados:** [Impureza Gini](i.md#t-impurezagini) · [`max_depth`](m.md#t-maxdepth) · [Voraz (*greedy*)](v.md#t-vorazgreedy) · [Random Forest](r.md#t-randomforest)

**Contenidos asociados:** `DecisionTreeClassifier` API; Algoritmo CART; Criterio Gini vs Entropy; Visualización: `plot_tree` y Graphviz; Interpretación de nodos; Decision boundary axis-aligned

**Fuentes de la clase 080:**

- Géron, **cap. 6** — *Decision Trees*, secciones *Training and Visualizing* y *Making Predictions*.
- [sklearn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [`DecisionTreeClassifier` API](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeClassifier.html)
- [Graphviz](https://graphviz.org/) — para `export_graphviz` + `dot`.

<a id="t-cascada"></a>

## Cascada

Un modelo preselecciona y otro reordena.

Es una arquitectura en etapas: un primer recomendador, rápido, selecciona candidatos de todo el catálogo y un segundo, más preciso o con otra señal, los reordena. Permite gastar cómputo caro solo en pocos elementos. Su límite es que la segunda etapa no recupera lo que la primera descartó, así que conviene medir el recall de candidatos y sumar fuentes para ítems nuevos.

**Ejemplo:** El filtrado colaborativo propone y el contenido reordena.

**Clases:** [Clase 219 — Recomendadores híbridos](../../classes/parte-6-sistemas-de-recomendacion/219-recomendadores-hibridos/README.md)

**Términos asociados:** [Retrieval](r.md#t-retrieval) · [Re-ranking](r.md#t-reranking) · [Híbrido](h.md#t-hibrido) · [Ítem frío](i.md#t-itemfrio)

**Contenidos asociados:** 7 patrones de Burke (2002); Weighted hybrid: `α × CF + (1-α) × CB`; Switching: cold-start triage; LightFM: hybrid aprendido; Tuning `α` por segmento; Two-tower modelo (concept)

**Fuentes de la clase 219:**

- Burke, R. *Hybrid Recommender Systems: Survey and Experiments* (UMUAI 2002) — los 7 patrones canónicos.
- Kula, M. *Metadata Embeddings for User and Item Cold-start Recommendations* (DLRS 2015) — LightFM paper.
- [LightFM docs](https://making.lyst.com/lightfm/docs/home.html).
- [TensorFlow Recommenders](https://www.tensorflow.org/recommenders) — two-tower moderno.
- Aggarwal **cap. 6** — *Ensemble-Based and Hybrid Recommender Systems*.

<a id="t-catalogo"></a>

## Catálogo

Colección de datasets con nombre que se pueden pedir.

Un catálogo reúne datasets identificados por nombre, con una forma uniforme de pedirlos. En TensorFlow Datasets podés cargar uno con tfds.load y obtener datos e información sin escribir vos la descarga y el parseo. Facilita experimentar y reproducir comparaciones entre proyectos. Antes de usar un dataset, revisá su documentación, licencia, particiones y posibles sesgos, porque estar en el catálogo no garantiza que sirva para tu caso.

**Cuidado:** Algunos datasets son muy grandes y ocupan mucho disco al prepararse.

**Clases:** [Clase 127 — TensorFlow Datasets (TFDS)](../../classes/parte-2-deep-learning/127-tensorflow-datasets-tfds/README.md)

**Términos asociados:** [Builder](b.md#t-builder) · [Split](s.md#t-split) · [Metadata](m.md#t-metadata) · [Versión](v.md#t-version)

**Fuentes de la clase 127:**

- Géron, **cap. 13** — *The TensorFlow Datasets (TFDS) Project*.
- [TFDS catalog](https://www.tensorflow.org/datasets/catalog/overview).
- [Hugging Face datasets](https://huggingface.co/docs/datasets/).

<a id="t-cate"></a>

## CATE

Efecto promedio para quienes tienen características `X = x`.

Sigla de conditional average treatment effect: el efecto promedio para quienes tienen determinadas características. Sirve para saber para quién funciona mejor una intervención y para personalizar decisiones. Se estima con meta-learners, DoubleML o causal forests, bajo los mismos supuestos causales que el efecto promedio. Informalo con intervalos y validalo fuera de la muestra de entrenamiento. Sirve para priorizar a quién tratar.

**Cuidado:** Es un promedio de un grupo, no el efecto individual observado; en subgrupos chicos puede ser muy ruidoso.

**Clases:** [Clase 189 — DoubleML / EconML: Machine Learning para causalidad](../../classes/parte-3-estadistica-inferencial/189-doubleml-econml-ml-para-causalidad/README.md)

**Términos asociados:** [ATE](a.md#t-ate) · [Uplift](u.md#t-uplift) · [Nuisance](n.md#t-nuisance) · [Interacción](i.md#t-interaccion)

**Fuentes de la clase 189:**

- Chernozhukov, Chetverikov, Demirer et al. (2018), *Double/Debiased Machine Learning*, Econometrics Journal.
- Athey & Wager (2019), *Estimating Treatment Effects with Causal Forests*.
- Imbens (2020), *Potential Outcome and Directed Acyclic Graph Approaches to Causality*.
- [DoubleML docs](https://docs.doubleml.org/), [EconML docs](https://econml.azurewebsites.net/).

<a id="t-categorical"></a>

## `Categorical`

Dtype para columnas con cardinalidad baja (pocos valores únicos). Almacena cada valor como entero + diccionario. **Ahorra ~10× memoria** y acelera groupby/sort.

Cuando una columna repite pocos valores muchas veces, guardar cada texto completo desperdicia memoria. El tipo categórico almacena la lista de categorías una vez y un código entero por fila. Además permite definir un orden lógico, como bajo, medio y alto, que se respeta al ordenar. El ahorro depende de cuántos valores únicos haya; medilo con memory_usage. Es una buena opción para etiquetas estables y conocidas de antemano.

**Ejemplo:** Una columna de país en millones de filas con pocos países distintos es buen candidato.

**Cuidado:** Asignar un valor que no está en las categorías da error, y con cardinalidad alta puede no ahorrar nada.

**Clases:** [Clase 030 — Pandas: operaciones vectorizadas sobre strings](../../classes/parte-0-prerrequisitos/030-pandas-operaciones-vectorizadas-sobre-strings/README.md)

**Términos asociados:** [Cardinalidad](c.md#t-cardinalidad) · [`dtype` en pandas](d.md#t-dtypeenpandas) · [One-hot](o.md#t-onehot) · [Variable categórica](v.md#t-variablecategorica)

**Contenidos asociados:** Accessor `.str`; Casos típicos: lower, strip, replace, contains; Regex con `.str.extract` y grupos nombrados; `.str.split(expand=True)` → DataFrame; `dtype='string'` (nullable) vs object; `Categorical` para baja cardinalidad

**Fuentes de la clase 030:**

- VanderPlas, **cap. 3** § 3.11.
- [pandas Text data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/text.html)
- [pandas Categorical](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/categorical.html)
- [Python `re` HOWTO](https://docs.python.org/3.12/howto/regex.html)

<a id="t-causal"></a>

## Causal

La salida en `t` usa solo entradas hasta `t`.

Un modelo causal respeta la flecha del tiempo: la salida en la posición t depende solo de entradas hasta t. Es indispensable cuando vas a predecir sin conocer el futuro, como en forecasting o generación de texto. En convoluciones se logra rellenando solo a la izquierda, y en atención con una máscara que bloquea posiciones posteriores. Si se viola, la validación parece excelente y producción falla.

**Cuidado:** Esta causalidad es temporal; no tiene que ver con inferir causas y efectos.

**Clases:** [Clase 138 — 1D CNNs y WaveNet](../../classes/parte-2-deep-learning/138-1d-cnns-y-wavenet/README.md)

**Términos asociados:** [Conv1D](c.md#t-conv1d) · [Forecasting](f.md#t-forecasting) · [Dilatación (`d`)](d.md#t-dilataciond) · [`attention_mask`](a.md#t-attentionmask)

**Fuentes de la clase 138:**

- Géron, **cap. 15** — *Using 1D Convolutional Layers* + *WaveNet*.
- van den Oord et al. (2016), *WaveNet*.
- Bai et al. (2018), *An Empirical Evaluation of Generic Convolutional and Recurrent Networks for Sequence Modeling*.

<a id="t-cb"></a>

## CB

Content-based: usa atributos.

La recomendación basada en contenido compara los atributos de los ítems con lo que le gustó a cada persona. No necesita que otros hayan interactuado, así que puede sugerir un ítem recién publicado y explicar por qué. Usala cuando hay buenas descripciones o catálogos que cambian rápido. Depende de la calidad de los atributos, tiende a repetir temas y no resuelve al usuario sin historial.

**Cuidado:** La sigla CB acá significa content-based.

**Clases:** [Clase 219 — Recomendadores híbridos](../../classes/parte-6-sistemas-de-recomendacion/219-recomendadores-hibridos/README.md)

**Términos asociados:** [CF](c.md#t-cf) · [Híbrido](h.md#t-hibrido) · [Perfil de ítem](p.md#t-perfildeitem) · [Perfil de usuario](p.md#t-perfildeusuario) · [Sobreespecialización](s.md#t-sobreespecializacion)

**Contenidos asociados:** 7 patrones de Burke (2002); Weighted hybrid: `α × CF + (1-α) × CB`; Switching: cold-start triage; LightFM: hybrid aprendido; Tuning `α` por segmento; Two-tower modelo (concept)

**Fuentes de la clase 219:**

- Burke, R. *Hybrid Recommender Systems: Survey and Experiments* (UMUAI 2002) — los 7 patrones canónicos.
- Kula, M. *Metadata Embeddings for User and Item Cold-start Recommendations* (DLRS 2015) — LightFM paper.
- [LightFM docs](https://making.lyst.com/lightfm/docs/home.html).
- [TensorFlow Recommenders](https://www.tensorflow.org/recommenders) — two-tower moderno.
- Aggarwal **cap. 6** — *Ensemble-Based and Hybrid Recommender Systems*.

<a id="t-ccdscookiecutterdatascience"></a>

## CCDS (cookiecutter-data-science)

Plantilla específica para proyectos de DS, v2 (2023+). Separa `data/raw`, `data/interim`, `data/processed`, `src/`, `notebooks/`, `reports/`, `docs/`. Es **convención**, no dogma.

Ataca el desorden típico de los proyectos de datos, donde conviven notebooks sueltos y archivos sin saber cuál es el original. Propone una estructura en la que los datos crudos no se tocan, los intermedios y procesados se generan con código y la lógica reutilizable vive en un paquete. Cualquiera que conozca la convención sabe dónde buscar. Usala como punto de partida en proyectos que vayan a crecer o compartirse, y adaptala si algo no aporta.

**Ejemplo:** Un script lee de `data/raw` y escribe el resultado limpio en `data/processed`.

**Cuidado:** Editar a mano un archivo dentro de `data/raw`, con lo que se pierde el rastro del origen.

**Clases:** [Clase 004 — Estructura reproducible de proyecto (cookiecutter-data-science)](../../classes/parte-0-prerrequisitos/004-estructura-reproducible-de-proyecto-cookiecutter-data-science/README.md)

**Términos asociados:** [Cookiecutter](c.md#t-cookiecutter) · [Datos crudos](d.md#t-datoscrudos) · [Pipeline](p.md#t-pipeline) · [Editable install (`pip install -e .`)](e.md#t-editableinstallpipinstalle)

**Contenidos asociados:** Estructura CCDS v2; `data/raw` es sagrado; `notebooks/` vs `src/`; `pyproject.toml` como fuente de verdad de deps; `Makefile` como interfaz; Olores típicos

**Fuentes de la clase 004:**

- [cookiecutter-data-science v2 docs](https://cookiecutter-data-science.drivendata.org/)
- Sculley et al., [*Hidden Technical Debt in ML Systems*](https://papers.nips.cc/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html) (NeurIPS 2015).
- [Palmer Penguins dataset](https://github.com/allisonhorst/palmerpenguins)
- [pytest docs](https://docs.pytest.org/)

<a id="t-ccpalpha"></a>

## `ccp_alpha`

Precio que se cobra por cada hoja al podar.

Es el precio que le cobrás al árbol por cada hoja cuando lo podás. Si una rama mejora el ajuste menos de lo que cuesta mantener sus hojas, se elimina. Con valor cero no hay poda; a medida que sube, el árbol queda más chico y simple. Sirve para regular complejidad con un solo número en lugar de combinar varios límites. Elegilo probando los candidatos que devuelve cost_complexity_pruning_path y quedándote con el que mejor valida.

**Cuidado:** El valor adecuado depende de cada dataset; no conviene reutilizar uno de otro problema.

**Clases:** [Clase 081 — Regularización de árboles](../../classes/parte-1-machine-learning-clasico/081-regularizacion-de-arboles/README.md)

**Términos asociados:** [`ccp_alpha` (cost-complexity pruning)](c.md#t-ccpalphacostcomplexitypruning) · [Post-poda](p.md#t-postpoda) · [Hoja](h.md#t-hoja) · [Validación cruzada (CV)](v.md#t-validacioncruzadacv)

**Contenidos asociados:** Árboles sin regularizar = overfitting garantizado; `max_depth` y `max_leaf_nodes`; `min_samples_split` / `min_samples_leaf`; `max_features`; `ccp_alpha` (cost-complexity pruning); Pre-pruning vs post-pruning

**Fuentes de la clase 081:**

- Géron, **cap. 6** § "Regularization Hyperparameters".
- [scikit-learn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [scikit-learn — Post pruning decision trees with cost complexity pruning](https://scikit-learn.org/1.8/auto_examples/tree/plot_cost_complexity_pruning.html)
- Breiman, Friedman, Olshen & Stone (1984), *Classification and Regression Trees* — el paper original de CART y cost-complexity pruning.

<a id="t-ccpalphacostcomplexitypruning"></a>

## `ccp_alpha` (cost-complexity pruning)

Hiperparámetro `α ≥ 0` que penaliza la complejidad del árbol al podar. Se minimiza `R(T) + α·|T|` donde `|T|` = nº de hojas. `α=0` no poda; `α` grande poda agresivo. Se elige con `cost_complexity_pruning_path()` + CV.

Permite podar un árbol después de hacerlo crecer, cobrando un costo por su tamaño. Se busca el subárbol que minimiza el error medido por las impurezas de las hojas más alfa por la cantidad de hojas. Una rama se conserva solo si la mejora que aporta compensa las hojas que agrega. Con alfa cero no se poda y al aumentarlo el árbol se achica. Usalo cuando quieras una poda con fundamento: obtené los alfas candidatos con cost_complexity_pruning_path y elegí uno con validación cruzada.

**Cuidado:** No elijas alfa mirando el conjunto de test, porque esa evaluación dejaría de ser imparcial.

**Clases:** [Clase 081 — Regularización de árboles](../../classes/parte-1-machine-learning-clasico/081-regularizacion-de-arboles/README.md)

**Términos asociados:** [Post-pruning](p.md#t-postpruning) · [`ccp_alpha`](c.md#t-ccpalpha) · [Validación cruzada (CV)](v.md#t-validacioncruzadacv) · [Sobreajuste](s.md#t-sobreajuste)

**Contenidos asociados:** Árboles sin regularizar = overfitting garantizado; `max_depth` y `max_leaf_nodes`; `min_samples_split` / `min_samples_leaf`; `max_features`; `ccp_alpha` (cost-complexity pruning); Pre-pruning vs post-pruning

**Fuentes de la clase 081:**

- Géron, **cap. 6** § "Regularization Hyperparameters".
- [scikit-learn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [scikit-learn — Post pruning decision trees with cost complexity pruning](https://scikit-learn.org/1.8/auto_examples/tree/plot_cost_complexity_pruning.html)
- Breiman, Friedman, Olshen & Stone (1984), *Classification and Regression Trees* — el paper original de CART y cost-complexity pruning.

<a id="t-cd"></a>

## CD

Llevar automáticamente lo verificado a un entorno.

Es la continuación automática de la integración: lo que pasó las verificaciones se entrega o despliega en un entorno siguiendo pasos repetibles, sin copias manuales. La sigla puede referirse a entrega continua, que deja el paquete listo para publicar con aprobación, o a despliegue continuo, que publica solo. Conviene cuando publicás seguido y podés volver atrás. En modelos suele combinarse con comparaciones contra el actual y liberaciones graduales.

**Cuidado:** No automatices la publicación si un error es caro y difícil de revertir.

**Clases:** [Clase 197 — CI/CD para ML con GitHub Actions](../../classes/parte-4-mlops/197-ci-cd-para-ml-con-github-actions/README.md)

**Términos asociados:** [CI](c.md#t-ci) · [Gate](g.md#t-gate) · [Canary](c.md#t-canary) · [Rollback](r.md#t-rollback) · [Deployment](d.md#t-deployment)

**Contenidos asociados:** Anatomía de un workflow: triggers, jobs, steps, runners; Matrix builds (`strategy.matrix`); Caché de pip + datasets pesados; CML: reportar métricas en PR; OIDC para deploy (sin secret long-lived); Branch protection + required status checks

**Fuentes de la clase 197:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 10** — *Infrastructure and Tooling*.
- [GitHub Actions docs](https://docs.github.com/en/actions) — empezar por *Quickstart* y *Workflow syntax*.
- [CML.dev](https://cml.dev/) — Continuous Machine Learning de Iterative.ai.
- [Configuring OIDC with AWS](https://docs.github.com/en/actions/deployment/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services) — deploy sin claves.
- [`awesome-actions`](https://github.com/sdras/awesome-actions) — actions útiles del marketplace.

<a id="t-cdf"></a>

## CDF

Probabilidad de obtener un valor menor o igual que `x`.

Sigla en inglés de función de distribución acumulada: da la probabilidad de obtener un valor menor o igual que x. Existe para variables discretas y continuas, nunca decrece y va de cero a uno. Con ella calculás probabilidades de intervalos restando dos valores, y su inversa entrega cuantiles. Usala para preguntas como la chance de no superar cierto tiempo de espera.

**Cuidado:** En variables discretas, distinguir menor de menor o igual cambia el resultado.

**Clases:** [Clase 175 — Distribuciones: normal, binomial, Poisson, exponencial](../../classes/parte-3-estadistica-inferencial/175-distribuciones-normal-binomial-poisson-exponencial/README.md)

**Términos asociados:** [PMF / PDF](p.md#t-pmfpdf) · [Variable aleatoria](v.md#t-variablealeatoria) · [Percentile](p.md#t-percentile)

**Contenidos asociados:** Distribución normal `N(μ, σ²)`; Distribución binomial `Bin(n, p)`; Distribución de Poisson `Poi(λ)`; Distribución exponencial `Exp(λ)`; Teorema Central del Límite (TCL); Verificación empírica: Q-Q plot + KS test

**Fuentes de la clase 175:**

- ISLP (James et al.), **cap. 2** — *Statistical Learning*, sección sobre distribuciones.
- Bruce, P. & Bruce, A. *Practical Statistics for Data Scientists* (2ª ed., O'Reilly), **cap. 2** *Data and Sampling Distributions*.
- [scipy.stats reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html) — objetos `norm`, `binom`, `poisson`, `expon`.
- [`numpy.random.Generator`](https://numpy.org/doc/2.4/reference/random/generator.html) — API moderna recomendada desde NumPy 1.17.
- 3Blue1Brown — *Why π appears in the normal distribution* (intuición visual del TCL).

<a id="t-celda"></a>

## Celda

Un bloque que se ejecuta de una vez.

Divide un notebook en partes que podés ejecutar y revisar por separado. Las de código se envían al kernel y muestran su salida debajo; las de texto en Markdown sirven para explicar. Como las variables persisten, una celda puede usar lo definido en otra ya ejecutada. Hacé celdas con un propósito claro, como cargar, limpiar o graficar, para repetir solo lo necesario. El número entre corchetes indica el orden real de ejecución.

**Ejemplo:** Una celda lee el archivo, que tarda, y otra aparte prueba distintos gráficos sin releerlo.

**Cuidado:** Asumir que se ejecutan en el orden en que aparecen en pantalla.

**Clases:** [Clase 002 — Jupyter y JupyterLab — kernels, magics, debugging, profiling](../../classes/parte-0-prerrequisitos/002-jupyter-y-jupyterlab-kernels-magics-debugging-profiling/README.md)

**Términos asociados:** [Notebook](n.md#t-notebook) · [Kernel](k.md#t-kernel) · [Magic](m.md#t-magic)

**Contenidos asociados:** Kernel ↔ frontend ↔ servidor; Modo comando vs modo edición + atajos; Magics line (`%`) vs cell (`%%`); `%timeit` y `%%time`; `%debug` + pdb; `%prun` y `%lprun`; Registro de kernels por venv

**Fuentes de la clase 002:**

- VanderPlas, **cap. 1** — *IPython: Beyond Normal Python*.
- [IPython magics reference](https://ipython.readthedocs.io/en/9.12.0/interactive/magics.html)
- [JupyterLab user guide](https://jupyterlab.readthedocs.io/)

<a id="t-cellstatect"></a>

## Cell state (`c_t`)

La memoria que se transporta de paso en paso.

Las redes recurrentes simples olvidan rápido. La LSTM agrega un estado de celda c_t, una vía de memoria que se transporta de paso en paso y se modifica con operaciones controladas por compuertas: qué olvidar y qué agregar. Como la actualización es principalmente aditiva, el gradiente viaja mejor a través de muchos pasos. Es la diferencia central con GRU, que combina todo en un único estado.

**Cuidado:** No es lo mismo que la salida visible de la celda, que es el estado oculto.

**Clases:** [Clase 137 — LSTM, GRU](../../classes/parte-2-deep-learning/137-lstm-gru/README.md)

**Términos asociados:** [Hidden state (`h_t`)](h.md#t-hiddenstateht) · [Gate (compuerta)](g.md#t-gatecompuerta) · [Sigmoid (`σ`)](s.md#t-sigmoid) · [BPTT](b.md#t-bptt)

**Fuentes de la clase 137:**

- Géron, **cap. 15** — *Tackling Short-Term Memory Problems*.
- Hochreiter & Schmidhuber (1997), *Long Short-Term Memory*, Neural Computation.
- Cho et al. (2014), *Learning Phrase Representations using RNN Encoder–Decoder (GRU)*, EMNLP.
- Chung et al. (2014), *Empirical Evaluation of Gated Recurrent Neural Networks*.

<a id="t-centroide"></a>

## Centroide

El promedio de las filas de un grupo.

El centroide es el punto promedio de las filas de un grupo, calculado columna por columna. En K-Means representa al cluster: cada fila se asigna al centroide más cercano, luego los centroides se recalculan y se repite hasta estabilizarse. Es útil para describir cómo es el miembro típico de cada grupo y asignar casos nuevos. Si escalaste los datos, revertí la transformación para interpretarlo en sus unidades originales.

**Ejemplo:** El centroide de los puntos (1, 2) y (3, 6) es (2, 4).

**Cuidado:** No tiene por qué ser una fila real y los valores atípicos pueden desplazarlo.

**Clases:** [Clase 095 — Clustering K-Means: selección de K, MiniBatch](../../classes/parte-1-machine-learning-clasico/095-clustering-k-means-seleccion-de-k-mini-batch/README.md)

**Términos asociados:** [Cluster](c.md#t-cluster) · [Inercia](i.md#t-inercia) · [Exemplar](e.md#t-exemplar) · [`n_init`](n.md#t-ninit)

**Fuentes de la clase 095:**

- Géron, A. *Hands-On Machine Learning* (3ra ed.), cap. 9 — sección "K-Means".
- scikit-learn user guide: [Clustering — K-Means](https://scikit-learn.org/1.8/modules/clustering.html#k-means).
- Arthur, D. & Vassilvitskii, S. (2007). *k-means++: The Advantages of Careful Seeding*.
- Sculley, D. (2010). *Web-Scale K-Means Clustering* (paper original de MiniBatchKMeans).

<a id="t-cf"></a>

## CF

Filtrado colaborativo: usa interacciones.

El filtrado colaborativo recomienda usando el patrón de quién consumió qué, sin necesitar describir los ítems. Puede buscar vecinos entre usuarios o ítems, o factorizar la matriz. Capta gustos que los atributos no reflejan y funciona muy bien con historial suficiente. Su punto débil son los usuarios e ítems nuevos, sin interacciones, y la tendencia a favorecer lo popular. Ahí se combina con métodos por contenido.

**Ejemplo:** Quienes vieron lo mismo que vos también vieron otra cosa.

**Clases:** [Clase 219 — Recomendadores híbridos](../../classes/parte-6-sistemas-de-recomendacion/219-recomendadores-hibridos/README.md)

**Términos asociados:** [CB](c.md#t-cb) · [Híbrido](h.md#t-hibrido) · [Matriz usuario-ítem (`R`)](m.md#t-matrizusuarioitemr) · [ALS](a.md#t-als) · [Ítem frío](i.md#t-itemfrio)

**Contenidos asociados:** 7 patrones de Burke (2002); Weighted hybrid: `α × CF + (1-α) × CB`; Switching: cold-start triage; LightFM: hybrid aprendido; Tuning `α` por segmento; Two-tower modelo (concept)

**Fuentes de la clase 219:**

- Burke, R. *Hybrid Recommender Systems: Survey and Experiments* (UMUAI 2002) — los 7 patrones canónicos.
- Kula, M. *Metadata Embeddings for User and Item Cold-start Recommendations* (DLRS 2015) — LightFM paper.
- [LightFM docs](https://making.lyst.com/lightfm/docs/home.html).
- [TensorFlow Recommenders](https://www.tensorflow.org/recommenders) — two-tower moderno.
- Aggarwal **cap. 6** — *Ensemble-Based and Hybrid Recommender Systems*.

<a id="t-cfg"></a>

## CFG

Mezcla de predicciones con y sin condición.

Sigla de classifier-free guidance: en cada paso de difusión se calculan una predicción con el prompt y otra sin condición, y se extrapola desde la segunda hacia la primera. Así se refuerza la obediencia al texto sin entrenar un clasificador aparte. Una escala mayor sigue más el prompt, pero reduce variedad y puede saturar o deformar la imagen. Ajustala probando con la misma semilla.

**Cuidado:** Duplica en la práctica las predicciones por paso, y el rango razonable depende del modelo.

**Clases:** [Clase 159 — Modelos de difusión (+ Stable Diffusion XL, ControlNet, LCM)](../../classes/parte-2-deep-learning/159-modelos-de-difusion-ddpm-score-based/README.md)

**Términos asociados:** [`guidance_scale`](g.md#t-guidancescale) · [Text encoder](t.md#t-textencoder) · [U-Net](u.md#t-unet) · [Proceso reverse](p.md#t-procesoreverse)

**Fuentes de la clase 159:**

- Géron, **cap. 17** — *Diffusion Models*.
- Ho, Jain & Abbeel (2020), *Denoising Diffusion Probabilistic Models*, NeurIPS.
- Rombach et al. (2022), *Stable Diffusion*, CVPR.
- Zhang, Rao & Agrawala (2023), *ControlNet*, ICCV.
- Luo et al. (2023), *Latent Consistency Models*.
- [diffusers docs](https://huggingface.co/docs/diffusers).

<a id="t-challenger"></a>

## Challenger

El candidato recién entrenado que quiere reemplazarlo.

Es el modelo candidato, recién entrenado, que busca reemplazar al de producción. Separa el acto de entrenar del de publicar: un reentrenamiento automático genera candidatos, pero cada uno debe ganar una comparación justa antes de usarse. Esa comparación se hace con datos que no participaron en su entrenamiento y con un margen que evite cambios por ruido. Después conviene probarlo con tráfico real mediante shadow o canary.

**Ejemplo:** Se promueve si supera al actual por más del margen acordado.

**Cuidado:** Ganar offline no asegura que funcione bien con usuarios reales.

**Clases:** [Clase 203 — Reentrenamiento programado](../../classes/parte-4-mlops/203-reentrenamiento-programado/README.md)

**Términos asociados:** [Champion](c.md#t-champion) · [Gate](g.md#t-gate) · [Shadow](s.md#t-shadow) · [Canary](c.md#t-canary)

**Contenidos asociados:** Triggers: schedule vs drift vs degradation; DAG = grafo de tareas con deps; Champion-challenger; Idempotencia; Online vs continual training; Catastrophic forgetting

**Fuentes de la clase 203:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 9** — *Continual Learning and Test in Production*.
- [Airflow docs](https://airflow.apache.org/docs/apache-airflow/3.3.1/) — DAGs y operators.
- [Prefect docs](https://docs.prefect.io/) — flows modernos.
- Kirkpatrick et al. *Overcoming catastrophic forgetting in neural networks* (PNAS, 2017) — EWC.
- [SageMaker Pipelines](https://docs.aws.amazon.com/sagemaker/latest/dg/pipelines.html) — equivalente managed AWS.

<a id="t-champion"></a>

## Champion

El modelo que hoy responde en producción.

Es el modelo que está respondiendo en producción y la vara que cualquier reemplazo debe superar. Nombrarlo explícitamente permite promover con reglas: el candidato se evalúa contra él sobre los mismos datos recientes y solo lo reemplaza si mejora más que un margen. También conviene conservar la versión anterior para volver atrás. En un registro de modelos suele representarse con un alias.

**Cuidado:** No compares contra la métrica que obtuvo cuando se creó: volvé a medirlo sobre los datos actuales.

**Clases:** [Clase 203 — Reentrenamiento programado](../../classes/parte-4-mlops/203-reentrenamiento-programado/README.md)

**Términos asociados:** [Challenger](c.md#t-challenger) · [Alias](a.md#t-alias) · [Gate](g.md#t-gate) · [Shadow](s.md#t-shadow) · [Canary](c.md#t-canary)

**Contenidos asociados:** Triggers: schedule vs drift vs degradation; DAG = grafo de tareas con deps; Champion-challenger; Idempotencia; Online vs continual training; Catastrophic forgetting

**Fuentes de la clase 203:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 9** — *Continual Learning and Test in Production*.
- [Airflow docs](https://airflow.apache.org/docs/apache-airflow/3.3.1/) — DAGs y operators.
- [Prefect docs](https://docs.prefect.io/) — flows modernos.
- Kirkpatrick et al. *Overcoming catastrophic forgetting in neural networks* (PNAS, 2017) — EWC.
- [SageMaker Pipelines](https://docs.aws.amazon.com/sagemaker/latest/dg/pipelines.html) — equivalente managed AWS.

<a id="t-checkpoint"></a>

## Checkpoint

Una copia guardada del estado.

Un checkpoint es una copia guardada del estado del entrenamiento en un momento dado. Permite recuperar el mejor modelo o continuar después de una interrupción. Puede incluir solo los pesos o también el optimizador, la época y otra información necesaria. En Keras se automatiza con ModelCheckpoint. Guardalos periódicamente en entrenamientos largos y decidí según una métrica de validación cuál conservar como mejor.

**Cuidado:** Guardar solo los pesos no basta para reanudar exactamente igual un entrenamiento.

**Clases:** [Clase 104 — Callbacks, TensorBoard, guardar/restaurar modelos](../../classes/parte-2-deep-learning/104-callbacks-tensorboard-guardar-restaurar-modelos/README.md) · [Clase 123 — PyTorch Lightning: Trainer, callbacks, distributed](../../classes/parte-2-deep-learning/123-pytorch-lightning-trainer-distribuido/README.md) · [Clase 145 — Hugging Face Transformers (uso práctico)](../../classes/parte-2-deep-learning/145-hugging-face-transformers-uso-practico/README.md) · [Clase 174 — Entrenamiento a escala con Vertex AI](../../classes/parte-2-deep-learning/174-entrenamiento-a-escala-con-vertex-ai/README.md)

**Términos asociados:** [Estado del optimizador](e.md#t-estadodeloptimizador) · [Hook](h.md#t-hook) · [Snapshot](s.md#t-snapshot) · [Early stopping](e.md#t-earlystopping)

**Fuentes de la clase 104:**

- Géron, **cap. 10** — *Using Callbacks* y *Using TensorBoard*.
- [Keras callbacks](https://keras.io/api/callbacks/).
- [TensorBoard quickstart](https://www.tensorflow.org/tensorboard/get_started).

<a id="t-checksumcrc"></a>

## Checksum (CRC)

Número de control para detectar datos dañados.

Los archivos pueden dañarse al copiarse, transferirse o guardarse. Un checksum CRC es un número calculado a partir de los bytes; al leer se vuelve a calcular y se compara. Si no coinciden, los datos cambiaron y el lector puede fallar en lugar de usar información corrupta. TFRecord lo incluye en cada registro. Detecta errores accidentales de manera eficiente. Si aparece, volvé a generar o descargar el archivo.

**Cuidado:** No protege contra modificaciones maliciosas; para eso se usan hashes criptográficos o firmas.

**Clases:** [Clase 125 — TFRecord](../../classes/parte-2-deep-learning/125-tfrecord/README.md)

**Términos asociados:** [Registro](r.md#t-registro) · [Hash](h.md#t-hash) · [Serializar](s.md#t-serializar)

**Fuentes de la clase 125:**

- Géron, **cap. 13** — *The TFRecord Format*.
- [TF — TFRecord and tf.train.Example](https://www.tensorflow.org/tutorials/load_data/tfrecord).
- [WebDataset](https://github.com/webdataset/webdataset) — alternativa PyTorch.
- [Hugging Face datasets](https://huggingface.co/docs/datasets/) — alternativa moderna multi-framework.

<a id="t-choropleth"></a>

## Choropleth

Mapa de calor por región: color de cada polígono representa un valor (PIB, población, casos). Requiere las formas: un GeoJSON propio o, en plotly, las de países ya incluidas.

Sirve para mostrar cómo varía un valor entre territorios, pintando cada región con un color proporcional. Necesitás dos cosas: la geometría de las regiones y una tabla con un identificador que coincida con ella. La herramienta une ambas y aplica una escala de color. Usalo cuando la pregunta es por zonas, no por puntos exactos. Conviene mostrar tasas o proporciones en lugar de conteos, porque los conteos suelen reflejar solo dónde vive más gente. Para ubicaciones individuales usá marcadores.

**Ejemplo:** Casos por cada habitante de un país, unidos por su código ISO-3.

**Cuidado:** Las regiones grandes dominan la vista aunque pesen poco en los datos.

**Clases:** [Clase 042 — Visualización geográfica (Plotly / folium)](../../classes/parte-0-prerrequisitos/042-visualizacion-geografica-plotly-folium/README.md)

**Términos asociados:** [GeoJSON](g.md#t-geojson) · [ISO-3](i.md#t-iso3) · [plotly geo](p.md#t-plotlygeo) · [folium](f.md#t-folium)

**Contenidos asociados:** Sistemas de coordenadas: lat/lng; folium: mapa + markers + popups; folium choropleth con GeoJSON; plotly choropleth y scatter_geo; Tile providers (OSM, CartoDB); Cuándo geopandas

**Fuentes de la clase 042:**

- [folium docs](https://python-visualization.github.io/folium/)
- [plotly choropleth docs](https://plotly.com/python/choropleth-maps/)
- [Natural Earth GeoJSON](https://datahub.io/core/geo-countries)

<a id="t-chunk"></a>

## Chunk

Ventana de audio que se procesa de una vez.

Es un tramo en que se divide algo demasiado largo para procesarlo de una vez. En Whisper, el audio se trabaja en ventanas de hasta 30 segundos, por lo que las grabaciones largas se parten, a veces con solapamiento, y luego se unen los textos. En sistemas de recuperación, los documentos se fragmentan igual antes de calcular embeddings. El tamaño equilibra contexto, memoria y precisión.

**Cuidado:** Cortar en medio de una palabra o idea degrada el resultado; el solapamiento ayuda.

**Clases:** [Clase 147 — Whisper: ASR, transcripción, traducción de audio](../../classes/parte-2-deep-learning/147-whisper-asr-audio-transcripcion-traduccion/README.md) · [Clase 152 — RAG básico y embeddings (+ hybrid search, re-ranking, MCP)](../../classes/parte-2-deep-learning/152-rag-basico-y-embeddings/README.md)

**Términos asociados:** [ASR](a.md#t-asr) · [Frecuencia de muestreo](f.md#t-frecuenciademuestreo) · [SRT](s.md#t-srt) · [Re-ranking](r.md#t-reranking)

**Fuentes de la clase 147:**

- Radford et al. (2022), *Robust Speech Recognition via Large-Scale Weak Supervision*, OpenAI.
- [Whisper repo](https://github.com/openai/whisper).
- [Distil-Whisper](https://github.com/huggingface/distil-whisper).
- [Insanely Fast Whisper](https://github.com/Vaibhavs10/insanely-fast-whisper).

<a id="t-ci"></a>

## CI

Verificar automáticamente cada cambio antes de integrarlo.

La integración continua evita que un cambio rompa algo sin que nadie lo note. Cada vez que se propone código, un servidor lo ejecuta en un entorno limpio: revisión de estilo, tests y, en ML, comprobaciones sobre datos y desempeño del modelo. Si algo falla, el cambio queda marcado. Usala en cualquier proyecto compartido o que se despliegue, poniendo primero lo barato para fallar rápido.

**Ejemplo:** Un workflow de GitHub Actions que corre lint y tests en cada pull request.

**Cuidado:** Si el check no es obligatorio en la rama, se puede integrar igual.

**Clases:** [Clase 197 — CI/CD para ML con GitHub Actions](../../classes/parte-4-mlops/197-ci-cd-para-ml-con-github-actions/README.md)

**Términos asociados:** [CD](c.md#t-cd) · [Job](j.md#t-job) · [Gate](g.md#t-gate) · [Código de salida](c.md#t-codigodesalida)

**Contenidos asociados:** Anatomía de un workflow: triggers, jobs, steps, runners; Matrix builds (`strategy.matrix`); Caché de pip + datasets pesados; CML: reportar métricas en PR; OIDC para deploy (sin secret long-lived); Branch protection + required status checks

**Fuentes de la clase 197:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 10** — *Infrastructure and Tooling*.
- [GitHub Actions docs](https://docs.github.com/en/actions) — empezar por *Quickstart* y *Workflow syntax*.
- [CML.dev](https://cml.dev/) — Continuous Machine Learning de Iterative.ai.
- [Configuring OIDC with AWS](https://docs.github.com/en/actions/deployment/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services) — deploy sin claves.
- [`awesome-actions`](https://github.com/sdras/awesome-actions) — actions útiles del marketplace.

<a id="t-ciclodecolores"></a>

## Ciclo de colores

La lista de colores que se reparte entre las series.

Es la secuencia que matplotlib usa para asignar colores automáticamente a cada nueva serie de un mismo eje. Cuando se acaba, vuelve a empezar. Se configura con el parámetro axes.prop_cycle. Elegir un ciclo con colores bien distinguibles, y combinarlo con tipos de línea o marcadores, mejora la accesibilidad. Podés pedir un color específico con el argumento color cuando una categoría deba mantenerse constante en todo un informe.

**Ejemplo:** La segunda línea que dibujás toma el siguiente color de la lista.

**Cuidado:** Con más series que colores aparecen repetidos; además una categoría puede cambiar de color entre gráficos si cambia el orden.

**Clases:** [Clase 039 — Matplotlib: stylesheets](../../classes/parte-0-prerrequisitos/039-matplotlib-stylesheets/README.md)

**Términos asociados:** [Colormap](c.md#t-colormap) · [`rcParams`](r.md#t-rcparams) · [Leyenda](l.md#t-leyenda) · [Luminancia](l.md#t-luminancia)

**Contenidos asociados:** `plt.style.available`; `plt.style.use(...)` global; `with plt.style.context(...)`; Archivo `.mplstyle` propio; Stylesheets comunes; rcParams override puntual

**Fuentes de la clase 039:**

- VanderPlas, **cap. 4** § 4.11.
- [matplotlib stylesheets gallery](https://matplotlib.org/3.10.8/gallery/style_sheets/style_sheets_reference.html)

<a id="t-clase"></a>

## Clase

El molde que describe qué datos y acciones tiene un tipo de objeto.

Es la forma de definir tus propios tipos. Describe qué datos va a tener cada objeto y qué acciones puede realizar, y funciona como plantilla para crear muchos. Se declara con la palabra `class`. Conviene cuando varios datos viajan siempre juntos y hay operaciones propias sobre ellos. No es obligatorio usar clases para todo: un programa simple puede resolverse bien con funciones y estructuras incorporadas.

**Ejemplo:** Una clase `Cuenta` guarda un saldo y ofrece métodos para depositar y retirar.

**Cuidado:** Confundir la plantilla con un objeto creado a partir de ella.

**Clases:** [Clase 010 — OOP básico, dataclasses, herencia](../../classes/parte-0-prerrequisitos/010-oop-basico-dataclasses-herencia/README.md) · [Clase 067 — Clasificación multiclase, multilabel, multioutput](../../classes/parte-1-machine-learning-clasico/067-clasificacion-multiclase-multilabel-multioutput/README.md)

**Términos asociados:** [Instancia](i.md#t-instancia) · [Atributo](a.md#t-atributo) · [Método](m.md#t-metodo) · [Clase / instancia](c.md#t-claseinstancia)

**Contenidos asociados:** Clase mínima: `__init__` + atributos + métodos; `@dataclass(frozen=True)`; Herencia + `super()`; Composición > herencia; Métodos dunder; `dataclass` vs `NamedTuple` vs `TypedDict`

**Fuentes de la clase 010:**

- Ramalho, *Fluent Python* 2e — caps. 5, 11, 14.
- [`dataclasses` docs](https://docs.python.org/3.12/library/dataclasses.html)
- [Python Tutorial — Classes](https://docs.python.org/3.12/tutorial/classes.html)

<a id="t-claseinstancia"></a>

## Clase / instancia

Una **clase** es una plantilla (`class Punto:`); una **instancia** es un objeto concreto (`p = Punto(3, 4)`). `__init__` se llama al crear la instancia. `self` es la convención para referirse a la instancia dentro de los métodos.

Sirve para agrupar datos y las operaciones que les corresponden. La clase define una sola vez cómo son y qué saben hacer; cada instancia tiene sus propios valores. Al llamar la clase, `__init__` inicializa el objeto nuevo, y `self` permite referirse a él desde los métodos. Usalas cuando tenés estado y comportamiento que van juntos. Para transformar datos sin estado, una función suele bastar.

**Ejemplo:** `Punto(3, 4)` y `Punto(0, 1)` son dos instancias de la misma clase con coordenadas distintas.

**Cuidado:** Definir una lista como atributo de clase: la comparten todas las instancias.

**Clases:** [Clase 010 — OOP básico, dataclasses, herencia](../../classes/parte-0-prerrequisitos/010-oop-basico-dataclasses-herencia/README.md)

**Términos asociados:** [Clase](c.md#t-clase) · [Instancia](i.md#t-instancia) · [Atributo](a.md#t-atributo) · [Método](m.md#t-metodo)

**Contenidos asociados:** Clase mínima: `__init__` + atributos + métodos; `@dataclass(frozen=True)`; Herencia + `super()`; Composición > herencia; Métodos dunder; `dataclass` vs `NamedTuple` vs `TypedDict`

**Fuentes de la clase 010:**

- Ramalho, *Fluent Python* 2e — caps. 5, 11, 14.
- [`dataclasses` docs](https://docs.python.org/3.12/library/dataclasses.html)
- [Python Tutorial — Classes](https://docs.python.org/3.12/tutorial/classes.html)

<a id="t-claseminoritaria"></a>

## Clase minoritaria

La que aparece poco y casi siempre es la que importa (fraude, enfermedad).

Nombrarla ayuda a recordar que lo escaso suele ser lo que querés detectar y lo que menos pesa al entrenar y al promediar. Un modelo puede ignorarla y aun así mostrar un accuracy alto. Ante este escenario usá particiones estratificadas, métricas como precision, recall o average precision y, si hace falta, pesos de clase, remuestreo o ajuste del umbral. Más que la proporción, suele limitar la poca cantidad absoluta de ejemplos.

**Clases:** [Clase 064 — Class imbalance: SMOTE, ADASYN, class_weight, threshold tuning](../../classes/parte-1-machine-learning-clasico/064-class-imbalance-smote-adasyn-class-weight/README.md)

**Términos asociados:** [Prevalencia](p.md#t-prevalencia) · [Oversampling](o.md#t-oversampling) · [Peso de clase](p.md#t-pesodeclase) · [`StratifiedKFold`](s.md#t-stratifiedkfold)

**Fuentes de la clase 064:**

- Chawla et al. (2002), *SMOTE*, JAIR.
- He et al. (2008), *ADASYN*, IJCNN.
- Saito & Rehmsmeier (2015), *The Precision-Recall Plot Is More Informative than the ROC Plot*, PLOS ONE.
- [imbalanced-learn docs](https://imbalanced-learn.org/).

<a id="t-clasepositiva"></a>

## Clase positiva

Lo que buscás detectar: acá, "es un 5".

Fijar cuál clase es la positiva ordena todo el vocabulario de evaluación: qué cuenta como acierto, falsa alarma o caso perdido, y a qué se refieren precision y recall. Normalmente es lo que querés detectar, no lo deseable en sentido cotidiano: una enfermedad puede ser la positiva. Declarala explícitamente al comenzar y verificá cómo la codifica tu librería, ya que invertirla cambia el significado de las métricas.

**Clases:** [Clase 062 — Clasificación binaria con MNIST](../../classes/parte-1-machine-learning-clasico/062-clasificacion-binaria-con-mnist/README.md)

**Términos asociados:** [Clasificación binaria](c.md#t-clasificacionbinaria) · [TP / FP / TN / FN](t.md#t-tpfptnfn) · [Precision](p.md#t-precision) · [Recall](r.md#t-recall)

**Contenidos asociados:** `fetch_openml('mnist_784')`; Target binario 5 vs no-5; `SGDClassifier(random_state=42)`; `cross_val_score` + `StratifiedKFold`; Accuracy paradox; `predict` vs `decision_function` vs `predict_proba`

**Fuentes de la clase 062:**

- Géron, **cap. 3** § "Training a Binary Classifier" y "Measuring Accuracy Using Cross-Validation".
- [sklearn `SGDClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDClassifier.html)
- [sklearn `fetch_openml`](https://scikit-learn.org/1.8/modules/generated/sklearn.datasets.fetch_openml.html)
- [sklearn `StratifiedKFold`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.StratifiedKFold.html)

<a id="t-clasificacionbinaria"></a>

## Clasificación binaria

Responder una pregunta de sí o no.

Es la forma de plantear decisiones de dos respuestas, como fraude o no fraude. El modelo aprende de ejemplos etiquetados, produce normalmente un puntaje o una probabilidad y un umbral lo convierte en una de las dos clases. Usala cuando la acción depende de una pregunta de sí o no. Definí cuál es la clase positiva y cuánto cuesta cada error, porque de eso dependen las métricas y el corte.

**Clases:** [Clase 062 — Clasificación binaria con MNIST](../../classes/parte-1-machine-learning-clasico/062-clasificacion-binaria-con-mnist/README.md)

**Términos asociados:** [Clase positiva](c.md#t-clasepositiva) · [Score](s.md#t-score) · [Umbral](u.md#t-umbral) · [Confusion matrix](c.md#t-confusionmatrix)

**Contenidos asociados:** `fetch_openml('mnist_784')`; Target binario 5 vs no-5; `SGDClassifier(random_state=42)`; `cross_val_score` + `StratifiedKFold`; Accuracy paradox; `predict` vs `decision_function` vs `predict_proba`

**Fuentes de la clase 062:**

- Géron, **cap. 3** § "Training a Binary Classifier" y "Measuring Accuracy Using Cross-Validation".
- [sklearn `SGDClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDClassifier.html)
- [sklearn `fetch_openml`](https://scikit-learn.org/1.8/modules/generated/sklearn.datasets.fetch_openml.html)
- [sklearn `StratifiedKFold`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.StratifiedKFold.html)

<a id="t-clasificacionmulticlase"></a>

## Clasificación multiclase

Una sola etiqueta por muestra pero con K>2 valores posibles (ej.: dígitos 0–9). `y` es vector 1D de enteros. Algunos clasificadores la soportan nativamente (`RandomForest`, `GaussianNB`, `SGDClassifier`); `LogisticRegression` también maneja K clases de forma nativa. Otros se basan en problemas binarios: `SVC` aplica OvO por dentro y `LinearSVC` usa OvR.

Sirve cuando hay que elegir exactamente una categoría entre más de dos, como reconocer qué dígito aparece. El modelo calcula un puntaje o probabilidad por clase y se queda con la mayor. Algunos algoritmos lo hacen de forma nativa y otros combinan varios clasificadores binarios. Usala solo si las categorías son excluyentes; cuando una muestra puede tener varias a la vez, corresponde multilabel. Evaluá con la matriz de confusión y métricas por clase.

**Clases:** [Clase 067 — Clasificación multiclase, multilabel, multioutput](../../classes/parte-1-machine-learning-clasico/067-clasificacion-multiclase-multilabel-multioutput/README.md)

**Términos asociados:** [One-vs-Rest (OvR / OvA)](o.md#t-onevsrestovrova) · [One-vs-One (OvO)](o.md#t-onevsoneovo) · [Softmax](s.md#t-softmax) · [Clasificación multilabel](c.md#t-clasificacionmultilabel)

**Contenidos asociados:** Multiclase: definición y clasificadores nativos; `OneVsRestClassifier` (OvR); `OneVsOneClassifier` (OvO); Multilabel: `y` es matriz binaria K-dim; Métricas multilabel: hamming loss, macro/micro F1; Multioutput: `MultiOutputClassifier` / `MultiOutputRegressor`

**Fuentes de la clase 067:**

- Géron, **cap. 3** § *Multiclass / Multilabel / Multioutput Classification*.
- [sklearn — Multiclass and multioutput algorithms](https://scikit-learn.org/1.8/modules/multiclass.html)
- [sklearn — `MultiOutputClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.multioutput.MultiOutputClassifier.html)
- [sklearn — Métricas de clasificación (`hamming_loss`, `f1_score`)](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)

<a id="t-clasificacionmultilabel"></a>

## Clasificación multilabel

Cada muestra puede pertenecer a **varias clases simultáneamente**. `y` es matriz binaria `(n_samples, n_labels)` con 0/1 por etiqueta. Ejemplo: una foto puede tener `['perro', 'aire libre', 'soleado']` a la vez. `KNeighborsClassifier`, `RandomForestClassifier` y `DecisionTreeClassifier` lo soportan nativamente.

Cubre los casos donde las categorías no se excluyen: una noticia puede tratar de economía y de salud a la vez. La salida es un vector de indicadores, uno por etiqueta, y cada uno se decide por separado o modelando sus relaciones. Usala para etiquetado de contenido o detección de varios atributos. Evaluá por etiqueta y con métricas como Hamming loss, porque exigir acertar el conjunto completo es muy estricto.

**Clases:** [Clase 067 — Clasificación multiclase, multilabel, multioutput](../../classes/parte-1-machine-learning-clasico/067-clasificacion-multiclase-multilabel-multioutput/README.md)

**Términos asociados:** [Clasificación multioutput](c.md#t-clasificacionmultioutput) · [Hamming loss](h.md#t-hammingloss) · [Etiqueta o salida](e.md#t-etiquetaosalida) · [`MultiOutputClassifier`](m.md#t-multioutputclassifier)

**Contenidos asociados:** Multiclase: definición y clasificadores nativos; `OneVsRestClassifier` (OvR); `OneVsOneClassifier` (OvO); Multilabel: `y` es matriz binaria K-dim; Métricas multilabel: hamming loss, macro/micro F1; Multioutput: `MultiOutputClassifier` / `MultiOutputRegressor`

**Fuentes de la clase 067:**

- Géron, **cap. 3** § *Multiclass / Multilabel / Multioutput Classification*.
- [sklearn — Multiclass and multioutput algorithms](https://scikit-learn.org/1.8/modules/multiclass.html)
- [sklearn — `MultiOutputClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.multioutput.MultiOutputClassifier.html)
- [sklearn — Métricas de clasificación (`hamming_loss`, `f1_score`)](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)

<a id="t-clasificacionmultioutput"></a>

## Clasificación multioutput

Generalización: cada muestra tiene **varias salidas y cada salida es a su vez multiclase** (no binaria como en multilabel). Ejemplo típico de Géron: denoising de imagen — cada píxel es una "salida" con 256 valores posibles. Se resuelve con `MultiOutputClassifier(base_estimator)`.

Sirve cuando por cada muestra tenés que predecir varias salidas y cada una puede tomar más de dos valores. Es el caso de limpiar ruido de una imagen, donde cada píxel es una salida con su propia intensidad. Podés usar modelos que lo soportan nativamente o entrenar uno por salida con un envoltorio. Elegila cuando las salidas comparten entradas. Evaluá cada una y también el resultado conjunto, según cómo se vaya a usar.

**Clases:** [Clase 067 — Clasificación multiclase, multilabel, multioutput](../../classes/parte-1-machine-learning-clasico/067-clasificacion-multiclase-multilabel-multioutput/README.md)

**Términos asociados:** [Clasificación multilabel](c.md#t-clasificacionmultilabel) · [`MultiOutputClassifier`](m.md#t-multioutputclassifier) · [Etiqueta o salida](e.md#t-etiquetaosalida) · [Clasificación multiclase](c.md#t-clasificacionmulticlase)

**Contenidos asociados:** Multiclase: definición y clasificadores nativos; `OneVsRestClassifier` (OvR); `OneVsOneClassifier` (OvO); Multilabel: `y` es matriz binaria K-dim; Métricas multilabel: hamming loss, macro/micro F1; Multioutput: `MultiOutputClassifier` / `MultiOutputRegressor`

**Fuentes de la clase 067:**

- Géron, **cap. 3** § *Multiclass / Multilabel / Multioutput Classification*.
- [sklearn — Multiclass and multioutput algorithms](https://scikit-learn.org/1.8/modules/multiclass.html)
- [sklearn — `MultiOutputClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.multioutput.MultiOutputClassifier.html)
- [sklearn — Métricas de clasificación (`hamming_loss`, `f1_score`)](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)

<a id="t-classweight"></a>

## `class_weight`

Hiperparámetro de varios clasificadores de sklearn (no de todos: `KNeighborsClassifier`, por ejemplo, no lo tiene). `'balanced'` calcula pesos inversamente proporcionales a la frecuencia. También acepta dict `{0: 1, 1: 10}` para control manual. Modifica la función de pérdida, no el dataset.

Ayuda a que el entrenamiento no ignore la clase poco frecuente. Multiplica la penalización de los errores según la clase, de modo que equivocarse en una cueste más al ajustar el modelo, sin agregar ni quitar filas. Con balanced los pesos son inversos a la frecuencia; con un diccionario los definís según costos. Probalo ante desbalance y evaluá con validación: suele subir el recall y bajar la precision.

**Cuidado:** Las probabilidades pueden quedar distorsionadas; si las vas a usar como tales, verificá la calibración.

**Clases:** [Clase 063 — Métricas: confusion matrix, precision, recall, F1](../../classes/parte-1-machine-learning-clasico/063-metricas-confusion-matrix-precision-recall-f1/README.md)

**Términos asociados:** [Peso de clase](p.md#t-pesodeclase) · [Clase minoritaria](c.md#t-claseminoritaria) · [Oversampling](o.md#t-oversampling) · [Umbral](u.md#t-umbral)

**Contenidos asociados:** Confusion matrix (TP/FP/TN/FN); Precision = TP / (TP+FP); Recall = TP / (TP+FN); F1 y F-beta; `classification_report` y macro/weighted avg; Accuracy y por qué falla con clases desbalanceadas; Class imbalance: class_weight, SMOTE, threshold tuning

**Fuentes de la clase 063:**

- Géron, **cap. 3** — *Performance Measures*, *Confusion Matrix*, *Precision and Recall*, *The Precision/Recall Trade-off*.
- [scikit-learn — Classification metrics](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)
- [imbalanced-learn — User guide](https://imbalanced-learn.org/0.14/user_guide.html)
- [imbalanced-learn — SMOTE](https://imbalanced-learn.org/0.14/references/generated/imblearn.over_sampling.SMOTE.html)
- Chawla et al. (2002), *SMOTE: Synthetic Minority Over-sampling Technique*, JAIR 16.

<a id="t-clave"></a>

## Clave

Columna que permite reconocer la misma entidad en dos tablas.

Es la columna, o combinación de columnas, que permite decir que dos filas de tablas distintas hablan de lo mismo. De su calidad depende toda la unión. Conviene que sea estable, del mismo tipo en ambos lados y única en la tabla que describe la entidad. Antes de unir, limpiá espacios y formatos y buscá duplicados y faltantes. Si no existe una única columna confiable, combiná varias.

**Ejemplo:** El identificador de cliente presente en pedidos y en clientes actúa como clave.

**Cuidado:** Un nombre de persona suele ser mala clave: se repite y se escribe de varias maneras.

**Clases:** [Clase 027 — Pandas: concat, merge, join](../../classes/parte-0-prerrequisitos/027-pandas-concat-merge-join/README.md)

**Términos asociados:** [Join](j.md#t-join) · [Cardinalidad](c.md#t-cardinalidad) · [Clave primaria (`id`)](c.md#t-claveprimariaid) · [Clave foránea (`cliente_id`)](c.md#t-claveforaneaclienteid)

**Contenidos asociados:** `concat` axis=0 (filas) vs axis=1 (columnas); `merge` how='inner'/'left'/'right'/'outer'; `on` vs `left_on`/`right_on`; `validate` para evitar duplicación; `indicator=True` para auditar; `df.join` por index

**Fuentes de la clase 027:**

- VanderPlas, **cap. 3** §§ 3.7-3.8.
- [pandas Merge user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/merging.html)

<a id="t-claveforaneaclienteid"></a>

## Clave foránea (`cliente_id`)

Columna que apunta al `id` de otra tabla.

Es la columna que conecta tablas: guarda en cada orden el identificador del cliente correspondiente, en lugar de copiar todos sus datos. Así la información del cliente vive en un solo lugar. Al consultar, la unís con `JOIN` sobre esa igualdad. Si se declara como restricción, la base puede impedir referencias a registros inexistentes. Usala siempre que haya una relación entre entidades, y revisá cuántas filas quedan sin pareja antes de elegir entre un `JOIN` interno y uno izquierdo.

**Ejemplo:** `SELECT * FROM ordenes o JOIN clientes c ON o.cliente_id = c.id`

**Cuidado:** En SQLite la verificación de claves foráneas debe activarse con `PRAGMA foreign_keys = ON`.

**Clases:** [Clase 043 — SQL fundamental: SELECT, WHERE, JOIN, GROUP BY, HAVING](../../classes/parte-0-prerrequisitos/043-sql-fundamental-select-where-join-group-by-having/README.md)

**Términos asociados:** [Clave primaria (`id`)](c.md#t-claveprimariaid) · [Tabla](t.md#t-tabla) · [Fila](f.md#t-fila)

**Contenidos asociados:** SELECT, FROM, WHERE; Operadores WHERE; JOINs (inner/left/right/full); GROUP BY + agregadas; HAVING vs WHERE; ORDER BY, LIMIT, OFFSET; Orden lógico ≠ orden escrito

**Fuentes de la clase 043:**

- Tanimura, *SQL for Data Scientists*, caps. 1-3.
- [SQLite SELECT docs](https://www.sqlite.org/lang_select.html)
- [DuckDB docs](https://duckdb.org/docs/)

<a id="t-claveprimariaid"></a>

## Clave primaria (`id`)

Columna que identifica cada fila sin repetirse.

Resuelve la necesidad de señalar una fila concreta sin ambigüedad. Es una columna, o combinación de columnas, cuyo valor no se repite ni debe quedar vacío; la base rechaza inserciones que violen esa unicidad y suele indexarla para buscar rápido. Es el punto al que apuntan las claves foráneas de otras tablas. Usá un identificador estable y sin significado de negocio cuando los datos naturales, como un nombre o un correo, puedan cambiar o repetirse.

**Ejemplo:** `CREATE TABLE clientes (id INTEGER PRIMARY KEY, nombre TEXT)`

**Cuidado:** Si una tabla cargada desde archivos no declara la clave, comprobá la unicidad vos mismo antes de unir.

**Clases:** [Clase 043 — SQL fundamental: SELECT, WHERE, JOIN, GROUP BY, HAVING](../../classes/parte-0-prerrequisitos/043-sql-fundamental-select-where-join-group-by-having/README.md)

**Términos asociados:** [Clave foránea (`cliente_id`)](c.md#t-claveforaneaclienteid) · [Tabla](t.md#t-tabla) · [Fila](f.md#t-fila) · [`_id`](i.md#t-id)

**Contenidos asociados:** SELECT, FROM, WHERE; Operadores WHERE; JOINs (inner/left/right/full); GROUP BY + agregadas; HAVING vs WHERE; ORDER BY, LIMIT, OFFSET; Orden lógico ≠ orden escrito

**Fuentes de la clase 043:**

- Tanimura, *SQL for Data Scientists*, caps. 1-3.
- [SQLite SELECT docs](https://www.sqlite.org/lang_select.html)
- [DuckDB docs](https://duckdb.org/docs/)

<a id="t-clavesubrogada"></a>

## Clave subrogada

Identificador propio del warehouse para una fila de dimensión.

Es un identificador artificial que el warehouse asigna a cada fila de una dimensión, distinto del identificador del sistema de origen. Permite que una misma persona o producto tenga varias versiones en el tiempo, cada una con su clave, y que cada hecho apunte a la vigente cuando ocurrió. También aísla el modelo de cambios en los sistemas fuente. Es necesaria en dimensiones con historia de tipo 2.

**Ejemplo:** Un cliente que se muda tiene dos filas con distinta clave y el mismo id de negocio.

**Cuidado:** Unir solo por el id de negocio duplica los hechos.

**Clases:** [Clase 215 — Modelado dimensional: star/snowflake schemas](../../classes/parte-5-ingenieria-de-datos/215-modelado-dimensional-star-snowflake-schemas/README.md)

**Términos asociados:** [SCD](s.md#t-scd) · [Dimensión](d.md#t-dimension) · [Hecho (*fact*)](h.md#t-hechofact) · [Clave primaria (`id`)](c.md#t-claveprimariaid)

**Contenidos asociados:** Star schema: fact + dims; Snowflake schema: dims normalizadas; Surrogate keys vs natural keys; Slowly Changing Dimensions (SCD 1/2/3); Date dimension; Granularidad de la fact

**Fuentes de la clase 215:**

- Kimball, R. & Ross, M. *The Data Warehouse Toolkit* (Wiley, 3ª ed., 2013) — la biblia del modelado dimensional.
- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 8**.
- [dbt docs](https://docs.getdbt.com/) — el ecosistema moderno.
- [The Open Source Data Stack Conference](https://www.coalesce.io/) — talks de Kimball moderno con DuckDB/dbt.
- [`dim_date` SQL generator](https://github.com/calogica/dbt-date) — dbt package listo para usar.

<a id="t-client"></a>

## Client

Componente del host que mantiene la conexión con un server.

En MCP es el componente interno del host que mantiene la conexión con un server en particular. Negocia las capacidades al iniciar, pregunta qué herramientas y recursos existen, envía los pedidos y devuelve las respuestas. Así cada integración queda aislada y el host puede hablar con muchos servers de la misma manera. Lo implementás o lo configurás cuando querés que tu aplicación use herramientas publicadas por terceros sin escribir un adaptador distinto para cada una.

**Cuidado:** Cada cliente se conecta con un solo server; para varios servers el host crea varios clientes.

**Clases:** [Clase 153 — MCP (Model Context Protocol): herramientas y datos para LLMs](../../classes/parte-2-deep-learning/153-mcp-model-context-protocol/README.md)

**Términos asociados:** [Host](h.md#t-host) · [Server](s.md#t-server) · [JSON-RPC](j.md#t-jsonrpc) · [Tool](t.md#t-tool)

**Fuentes de la clase 153:**

- [MCP spec](https://modelcontextprotocol.io/).
- [MCP servers official repo](https://github.com/modelcontextprotocol/servers).
- [fastmcp](https://github.com/jlowin/fastmcp).
- Anthropic blog (Nov 2024), *Introducing the Model Context Protocol*.

<a id="t-clientside"></a>

## Client-side

El cálculo ocurre en la máquina del usuario, dentro del navegador.

Significa que el cálculo ocurre en la máquina del usuario, dentro del navegador, y no en tu servidor. Con TensorFlow.js el modelo se descarga y la inferencia corre localmente, así los datos no necesitan salir del equipo y no pagás cómputo por predicción. Usalo para modelos livianos e interacción inmediata. El usuario paga la descarga, y el rendimiento depende de su dispositivo.

**Cuidado:** Todo lo que mandás al navegador es público: no incluyas secretos ni modelos que no puedas compartir.

**Clases:** [Clase 170 — TensorFlow.js (navegador)](../../classes/parte-2-deep-learning/170-tensorflow-js-navegador/README.md)

**Términos asociados:** [Backend de TF.js](b.md#t-backenddetfjs) · [`model.json`](m.md#t-modeljson) · [Edge](e.md#t-edge)

**Fuentes de la clase 170:**

- Géron, **cap. 19** — *Running a Model in a Web Page*.
- [TensorFlow.js docs](https://www.tensorflow.org/js).
- [transformers.js](https://huggingface.co/docs/transformers.js).
- [ONNX Runtime Web](https://onnxruntime.ai/docs/tutorials/web/).
- [MLC WebLLM](https://webllm.mlc.ai/).

<a id="t-cliente"></a>

## Cliente

Quien guarda sus datos y entrena en su casa: un teléfono o un hospital.

En aprendizaje federado es cada participante que conserva sus datos y entrena una copia del modelo localmente, como un teléfono o un hospital. Envía actualizaciones o pesos, no los registros crudos. Suelen diferir en cantidad de datos, distribución, capacidad y disponibilidad, lo que afecta al modelo común. Conviene revisar resultados por cliente y quiénes quedan fuera por conectarse poco. Es el dueño local del dato.

**Cuidado:** No enviar datos crudos no garantiza privacidad: las actualizaciones pueden revelarlos.

**Clases:** [Clase 226 — Federated learning: intro](../../classes/parte-7-etica-fairness-privacidad/226-federated-learning-intro/README.md)

**Términos asociados:** [Servidor](s.md#t-servidor) · [Ronda](r.md#t-ronda) · [FedAvg](f.md#t-fedavg) · [Non-IID](n.md#t-noniid) · [Fuga de gradiente](f.md#t-fugadegradiente)

**Contenidos asociados:** Setup FL: server + clientes + rondas; FedAvg: muestreo, local epochs, agregación ponderada; Cross-device vs cross-silo; Heterogeneidad: non-IID + system + partial; Ataques: model poisoning, gradient leakage (DLG); Defensas: secure aggregation, DP, Krum/Median

**Fuentes de la clase 226:**

- McMahan, B., Moore, E., Ramage, D., Hampson, S., Arcas, B. *Communication-Efficient Learning of Deep Networks from Decentralized Data* (AISTATS 2017) — el paper original de FedAvg: <https://arxiv.org/abs/1602.05629>.
- Kairouz, P. et al. *Advances and Open Problems in Federated Learning* (FnTML 2021) — survey canónico, 50+ autores: <https://arxiv.org/abs/1912.04977>.
- Zhu, L., Liu, Z., Han, S. *Deep Leakage from Gradients* (NeurIPS 2019) — el ataque de reconstrucción desde gradientes: <https://arxiv.org/abs/1906.08935>.
- Bonawitz, K. et al. *Practical Secure Aggregation for Privacy-Preserving Machine Learning* (CCS 2017) — el protocolo de Google.
- [Flower framework](https://flower.dev/) — librería FL agnóstica al framework ML.
- Li, T., Sahu, A., Talwalkar, A., Smith, V. *Federated Learning: Challenges, Methods, and Future Directions* (IEEE Signal Processing, 2020).

<a id="t-clipping"></a>

## Clipping

Recortar el gradiente antes de usarlo.

Protege el entrenamiento de gradientes enormes, que provocan saltos bruscos o pérdidas en NaN. Antes de que el optimizador aplique la actualización, se recortan los gradientes: por valor, limitando cada componente, o por norma, reescalando el vector completo si supera un umbral. El recorte por norma conserva la dirección. Es especialmente útil en redes recurrentes y modelos grandes. Elegí el umbral observando las normas reales durante el entrenamiento.

**Cuidado:** No corrige una tasa de aprendizaje mal elegida; si el problema persiste, revisá el learning rate.

**Clases:** [Clase 111 — Gradient clipping](../../classes/parte-2-deep-learning/111-gradient-clipping/README.md)

**Términos asociados:** [Umbral (`c`)](u.md#t-umbralc) · [Norma de un vector](n.md#t-normadeunvector) · [Gradiente (`g`)](g.md#t-gradienteg) · [BPTT](b.md#t-bptt)

**Fuentes de la clase 111:**

- Géron, **cap. 11** — *Gradient Clipping*.
- Pascanu, Mikolov & Bengio (2013), *On the difficulty of training recurrent neural networks*, ICML.
- [`tf.clip_by_global_norm`](https://www.tensorflow.org/api_docs/python/tf/clip_by_global_norm).
- [Keras Optimizer base — `clipnorm`/`clipvalue`/`global_clipnorm`](https://keras.io/api/optimizers/).

<a id="t-closure"></a>

## Closure

Función que **captura variables** del scope donde fue definida y las mantiene vivas aunque ese scope termine. Base mental de los decoradores. Para *modificar* la variable capturada, usa `nonlocal`.

Permite que una función recuerde datos sin usar variables globales ni escribir una clase. Cuando una función interna usa nombres de la externa y se devuelve, esos nombres siguen disponibles para ella. Sirve para fabricar funciones configuradas y es el mecanismo habitual detrás de los decoradores. Lo capturado es la variable, no una foto de su valor. Para reasignarla desde adentro hace falta `nonlocal`.

**Ejemplo:** `crear_multiplicador(3)` devuelve una función que siempre multiplica por 3.

**Cuidado:** Reasignar la variable externa sin `nonlocal` puede terminar en `UnboundLocalError`.

**Clases:** [Clase 008 — Funciones: args, kwargs, lambdas, closures](../../classes/parte-0-prerrequisitos/008-funciones-args-kwargs-lambdas-closures/README.md)

**Términos asociados:** [Decorador](d.md#t-decorador) · [Función](f.md#t-funcion) · [First-class object](f.md#t-firstclassobject) · [Lambda](l.md#t-lambda)

**Contenidos asociados:** Argumentos: posicional, keyword, default; `*args` y `**kwargs`; Keyword-only con `*` separador; Funciones como objetos; Lambdas: dónde sí y dónde no; Closures: capturando scope

**Fuentes de la clase 008:**

- Ramalho, *Fluent Python* 2e — caps. 7 y 9.
- [Python docs — More on Defining Functions](https://docs.python.org/3.12/tutorial/controlflow.html#more-on-defining-functions)
- [PEP 3102 — Keyword-Only Arguments](https://peps.python.org/pep-3102/)

<a id="t-cluster"></a>

## Cluster

Grupo de filas parecidas, descubierto sin etiquetas.

Un cluster es un grupo de filas que se parecen entre sí más que a las demás, encontrado sin usar etiquetas. Agrupar sirve para explorar datos, segmentar clientes, resumir o detectar casos aislados. Qué significa parecerse depende del algoritmo, de la métrica y de la escala de las columnas, por eso distintos métodos pueden entregar grupos diferentes. Después de obtenerlos, describí cada uno y verificá que tenga sentido y utilidad.

**Cuidado:** Un algoritmo puede devolver grupos incluso en datos sin estructura real.

**Clases:** [Clase 095 — Clustering K-Means: selección de K, MiniBatch](../../classes/parte-1-machine-learning-clasico/095-clustering-k-means-seleccion-de-k-mini-batch/README.md) · [Clase 187 — Diseño experimental](../../classes/parte-3-estadistica-inferencial/187-diseno-experimental/README.md)

**Términos asociados:** [Centroide](c.md#t-centroide) · [Inercia](i.md#t-inercia) · [Silhouette](s.md#t-silhouette) · [DBSCAN](d.md#t-dbscan)

**Fuentes de la clase 095:**

- Géron, A. *Hands-On Machine Learning* (3ra ed.), cap. 9 — sección "K-Means".
- scikit-learn user guide: [Clustering — K-Means](https://scikit-learn.org/1.8/modules/clustering.html#k-means).
- Arthur, D. & Vassilvitskii, S. (2007). *k-means++: The Advantages of Careful Seeding*.
- Sculley, D. (2010). *Web-Scale K-Means Clustering* (paper original de MiniBatchKMeans).

<a id="t-clustering"></a>

## Clustering

Mantener cerca las filas con valores parecidos.

En un warehouse es mantener físicamente cercanas las filas con valores parecidos en ciertas columnas, para que el motor pueda saltear bloques al filtrar o unir por ellas. Complementa al particionado y sirve para columnas con muchos valores distintos, como un identificador de cliente. Usalo en tablas grandes con patrones de consulta estables. Acá no tiene que ver con el clustering de aprendizaje no supervisado, que descubre grupos.

**Ejemplo:** Particionar por fecha y agrupar físicamente por usuario.

**Clases:** [Clase 212 — Data warehouses: BigQuery, Snowflake, DuckDB](../../classes/parte-5-ingenieria-de-datos/212-data-warehouses-bigquery-snowflake-duckdb/README.md)

**Términos asociados:** [Particionado](p.md#t-particionado) · [Estadísticas](e.md#t-estadisticas) · [Predicate pushdown](p.md#t-predicatepushdown) · [OLAP](o.md#t-olap)

**Contenidos asociados:** Compute/storage separation; Particionado vs clustering; BigQuery: SQL standard + UDF + ML; Snowflake: virtual warehouses, time travel, data sharing; DuckDB: el DW que entra en `pip install`; Costo: cómo NO gastar miles

**Fuentes de la clase 212:**

- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 6** (storage) y **9** (queries).
- [BigQuery docs](https://cloud.google.com/bigquery/docs) — empezar por *Quickstarts*.
- [Snowflake docs](https://docs.snowflake.com/) — *Quickstarts* + *Cost optimization*.
- [DuckDB docs](https://duckdb.org/docs/) + [MotherDuck](https://motherduck.com/) (DuckDB managed).
- *Designing Data-Intensive Applications* (Kleppmann, 2017) — fundamentos OLAP.

<a id="t-clusteringaglomerativojerarquico"></a>

## Clustering aglomerativo (jerárquico)

Algoritmo bottom-up: arranca con cada punto como su propio cluster y en cada paso fusiona los dos clusters más cercanos hasta llegar a uno solo. Produce una **jerarquía completa** que se visualiza como dendrograma. En sklearn: `AgglomerativeClustering(n_clusters=k)` o `distance_threshold=d` (entonces `n_clusters=None`).

Construye grupos de abajo hacia arriba: cada punto empieza solo y en cada paso se fusionan los dos grupos más cercanos según el criterio de linkage. El historial completo forma una jerarquía que podés ver en un dendrograma y cortar a distintos niveles. Usalo cuando no sepas de antemano cuántos grupos hay o te interesen relaciones entre subgrupos, en datasets de tamaño moderado.

**Cuidado:** Una fusión nunca se deshace, y el costo en memoria y tiempo limita su uso con muchas filas.

**Clases:** [Clase 097 — Agglomerative, BIRCH, Mean Shift, Affinity Propagation, Spectral](../../classes/parte-1-machine-learning-clasico/097-clustering-agglomerative-birch-mean-shift-affinity-propagation-spectra/README.md)

**Términos asociados:** [Linkage](l.md#t-linkage) · [Dendrograma](d.md#t-dendrograma) · [Cluster](c.md#t-cluster) · [BIRCH (Balanced Iterative Reducing and Clustering using Hierarchies)](b.md#t-birchbalancediterativereducingandclusteringusinghierarchies)

**Contenidos asociados:** **Agglomerative**; **BIRCH**; **Mean Shift**; **Affinity Propagation**; **Spectral**

**Fuentes de la clase 097:**

- Géron, *Hands-On ML*, **cap. 9** § *Other Clustering Algorithms*.
- [scikit-learn — Clustering overview (tabla comparativa)](https://scikit-learn.org/1.8/modules/clustering.html#overview-of-clustering-methods)
- [scipy `linkage` + `dendrogram`](https://docs.scipy.org/doc/scipy-1.18.0/reference/cluster.hierarchy.html)
- [Frey & Dueck (2007) — Affinity Propagation paper](https://www.science.org/doi/10.1126/science.1136800)
- [von Luxburg (2007) — A Tutorial on Spectral Clustering](https://arxiv.org/abs/0711.0189)

<a id="t-coalicion"></a>

## Coalición

Un subconjunto de columnas que se consideran "conocidas".

En SHAP, una coalición es un subconjunto de columnas que se consideran conocidas mientras las demás se tratan como desconocidas. Permite medir el aporte de una columna: se compara la salida esperada con la coalición con y sin ella. Como ese aporte depende de qué otras ya estaban, se promedia sobre muchas coaliciones. La cantidad posible crece exponencialmente con las columnas, por eso en la práctica se usan algoritmos específicos para árboles o aproximaciones.

**Cuidado:** La forma de simular las columnas desconocidas influye en el resultado, sobre todo si están correlacionadas.

**Clases:** [Clase 087 — SHAP en profundidad: TreeExplainer, KernelExplainer, DeepExplainer](../../classes/parte-1-machine-learning-clasico/087-shap-en-profundidad-treeexplainer-deepexplainer/README.md)

**Términos asociados:** [Valor de Shapley (`φ`)](v.md#t-valordeshapley) · [Predicción base](p.md#t-prediccionbase) · [Explicación local](e.md#t-explicacionlocal)

**Fuentes de la clase 087:**

- Lundberg & Lee (2017), *A Unified Approach to Interpreting Model Predictions*, NeurIPS.
- Lundberg et al. (2020), *From local explanations to global understanding with explainable AI for trees*, Nature Machine Intelligence.
- [SHAP docs](https://shap.readthedocs.io/).
- Molnar, C. *Interpretable Machine Learning* — cap. SHAP.

<a id="t-cobertura"></a>

## Cobertura

Fracción de las repeticiones en que el intervalo atrapa el parámetro.

Es la fracción de las repeticiones del muestreo en que un método de intervalo contiene el parámetro verdadero. Un intervalo de confianza del 95 % promete esa proporción a largo plazo si se cumplen sus supuestos. Podés comprobarla por simulación, generando datos con un valor conocido y contando aciertos. Usala para comparar métodos, como Wald frente a Wilson. Es la garantía que importa.

**Cuidado:** No es la probabilidad de que un intervalo ya calculado contenga el parámetro.

**Clases:** [Clase 182 — Intervalos de confianza](../../classes/parte-3-estadistica-inferencial/182-intervalos-de-confianza/README.md)

**Términos asociados:** [Margen de error](m.md#t-margendeerror) · [Estimador](e.md#t-estimador) · [Percentile](p.md#t-percentile) · [Error estándar (SE)](e.md#t-errorestandarse)

**Fuentes de la clase 182:**

- ISLP, **cap. 5** — *Resampling Methods*.
- Bruce & Bruce, **cap. 2** — *Confidence Intervals*.
- Agresti, A. & Coull, B. (1998), *Approximate is Better than 'Exact' for Interval Estimation of Binomial Proportions*, American Statistician.
- Brown, Cai & DasGupta (2001), *Interval Estimation for a Binomial Proportion*, Statistical Science — review de métodos.
- [`statsmodels.stats.proportion.proportion_confint`](https://www.statsmodels.org/v0.14.6/generated/statsmodels.stats.proportion.proportion_confint.html).
- [`scipy.stats.bootstrap`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bootstrap.html) — API moderna.

<a id="t-codificacion"></a>

## Codificación

La regla para convertir texto en bytes; usá `utf-8`.

Los archivos guardan bytes, no letras: hace falta una regla que diga qué bytes representan cada carácter. Si escribís con una y leés con otra, aparecen símbolos raros o un error de decodificación, sobre todo con acentos y eñes. UTF-8 cubre prácticamente cualquier idioma y es la elección habitual. Indicala explícitamente al leer y escribir. Si un archivo ajeno falla, averiguá con qué codificación se generó.

**Ejemplo:** `open("datos.csv", encoding="utf-8")` lee correctamente un texto guardado en UTF-8.

**Cuidado:** Usar `errors="ignore"` para callar el problema y perder caracteres.

**Clases:** [Clase 011 — pathlib, lectura y escritura de archivos](../../classes/parte-0-prerrequisitos/011-pathlib-lectura-y-escritura-de-archivos/README.md)

**Términos asociados:** [`read_text` / `write_text`](r.md#t-readtextwritetext) · [Byte](b.md#t-byte)

**Contenidos asociados:** `Path` vs strings; Operador `/` para componer; `read_text` / `write_text` / `read_bytes`; `glob` y `rglob`; `mkdir(parents=True, exist_ok=True)`; `Path(__file__).parent` y `resolve()`

**Fuentes de la clase 011:**

- [`pathlib` docs](https://docs.python.org/3.12/library/pathlib.html)
- [PEP 428 — Object-oriented filesystem paths](https://peps.python.org/pep-0428/)
- [Apache Arrow / Parquet](https://arrow.apache.org/docs/python/parquet.html)

<a id="t-codigodesalida"></a>

## Código de salida

`0` es éxito; cualquier otro número marca el paso como fallido.

Es el número que un programa devuelve al terminar y la forma en que scripts, CI y orquestadores saben si salió bien. Cero significa éxito y cualquier otro valor, fallo. En una compuerta de calidad, el script evalúa las métricas y termina con un valor distinto de cero para bloquear el avance, aunque no haya ocurrido ninguna excepción. En Python se fija con sys.exit.

**Ejemplo:** El job falla cuando src/gate.py termina con 1.

**Cuidado:** Imprimir un mensaje de error no alcanza: si el proceso termina en cero, el paso figura como exitoso.

**Clases:** [Clase 197 — CI/CD para ML con GitHub Actions](../../classes/parte-4-mlops/197-ci-cd-para-ml-con-github-actions/README.md)

**Términos asociados:** [Gate](g.md#t-gate) · [CI](c.md#t-ci) · [Job](j.md#t-job)

**Contenidos asociados:** Anatomía de un workflow: triggers, jobs, steps, runners; Matrix builds (`strategy.matrix`); Caché de pip + datasets pesados; CML: reportar métricas en PR; OIDC para deploy (sin secret long-lived); Branch protection + required status checks

**Fuentes de la clase 197:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 10** — *Infrastructure and Tooling*.
- [GitHub Actions docs](https://docs.github.com/en/actions) — empezar por *Quickstart* y *Workflow syntax*.
- [CML.dev](https://cml.dev/) — Continuous Machine Learning de Iterative.ai.
- [Configuring OIDC with AWS](https://docs.github.com/en/actions/deployment/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services) — deploy sin claves.
- [`awesome-actions`](https://github.com/sdras/awesome-actions) — actions útiles del marketplace.

<a id="t-codigoolatente"></a>

## Código o latente

La representación intermedia.

Es la representación intermedia de un autoencoder: lo que produce el encoder y a partir de lo cual el decoder reconstruye. Al limitar su tamaño o penalizar sus activaciones, la red se ve obligada a conservar lo esencial en vez de copiar la entrada. Usalo como representación comprimida para visualizar, buscar similitudes o alimentar otro modelo. Un autoencoder lineal con error cuadrático recupera el mismo subespacio que PCA.

**Cuidado:** Si es demasiado grande y no hay otra restricción, la red puede aprender a copiar sin descubrir estructura.

**Clases:** [Clase 156 — Autoencoders: undercomplete, stacked, denoising, sparse](../../classes/parte-2-deep-learning/156-autoencoders-undercomplete-stacked-denoising-sparse/README.md)

**Términos asociados:** [Error de reconstrucción](e.md#t-errordereconstruccion) · [Corrupción](c.md#t-corrupcion) · [Latente `z`](l.md#t-latentez) · [VAE](v.md#t-vae)

**Fuentes de la clase 156:**

- Géron, **cap. 17** — *Autoencoders*.
- Vincent et al. (2008), *Extracting and Composing Robust Features with Denoising Autoencoders*.
- He et al. (2022), *Masked Autoencoders Are Scalable Vision Learners (MAE)*, CVPR.

<a id="t-coef"></a>

## `coef_`

Array con los pesos aprendidos, una entrada por feature. Su signo y magnitud son interpretables **solo si las features están en la misma escala** (de ahí la importancia de `StandardScaler` previo).

Guarda lo que el modelo lineal aprendió sobre cada variable, en el mismo orden de las columnas de entrada. Cada valor indica cuánto cambia la salida lineal al aumentar una unidad esa variable manteniendo las demás. Consultalo para interpretar o depurar. Para comparar magnitudes entre variables necesitás escalas comparables, y con colinealidad los signos pueden ser inestables. Un coeficiente describe una asociación, no demuestra causalidad.

**Clases:** [Clase 069 — Regresión lineal: ecuación normal vs gradient descent](../../classes/parte-1-machine-learning-clasico/069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md)

**Términos asociados:** [Coeficiente](c.md#t-coeficiente) · [Intercepto (`θ₀`)](i.md#t-intercepto) · [`StandardScaler`](s.md#t-standardscaler) · [Colinealidad](c.md#t-colinealidad)

**Contenidos asociados:** Hipótesis lineal y notación vectorial; MSE como función de costo; Ecuación normal (forma cerrada); Pseudoinversa SVD; Gradient descent (intuición); Complejidad computacional

**Fuentes de la clase 069:**

- Géron, **cap. 4** § *Linear Regression*, *The Normal Equation*, *Computational Complexity*.
- [sklearn LinearRegression](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LinearRegression.html)
- [NumPy `linalg.pinv`](https://numpy.org/doc/2.4/reference/generated/numpy.linalg.pinv.html)
- [Wikipedia — Moore-Penrose pseudoinverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse)

<a id="t-coeficiente"></a>

## Coeficiente

Cuánto cambia la predicción al subir una feature en una unidad.

Es el número que un modelo lineal multiplica por cada variable y que resume su aporte. Indica cuánto cambia la salida lineal al subir una unidad esa variable con las demás fijas. Usalo para interpretar y revisar si el signo tiene sentido. Depende de las unidades, de qué otras variables incluiste y de la regularización. En regresión logística el cambio se da sobre los log-odds, no directamente sobre la probabilidad.

**Clases:** [Clase 073 — Regularización: Ridge, Lasso, Elastic Net](../../classes/parte-1-machine-learning-clasico/073-regularizacion-ridge-lasso-elastic-net/README.md)

**Términos asociados:** [`coef_`](c.md#t-coef) · [Pendiente (`θ₁`)](p.md#t-pendiente) · [Intercepto (`θ₀`)](i.md#t-intercepto) · [Colinealidad](c.md#t-colinealidad)

**Fuentes de la clase 073:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3.ª ed.), **cap. 4** — sección "Regularized Linear Models".
- scikit-learn — [Linear Models: Ridge, Lasso, Elastic Net](https://scikit-learn.org/1.8/modules/linear_model.html#ridge-regression).
- Hastie, Tibshirani, Friedman — *The Elements of Statistical Learning*, cap. 3.4 (Shrinkage Methods).
- Zou & Hastie (2005), "Regularization and variable selection via the elastic net".

<a id="t-coldstart"></a>

## Cold start

Espera extra del primer pedido de una instancia nueva: arrancar y cargar el modelo. (En recomendadores el término significa otra cosa: falta de historial; clase 221.)

En serving es la demora extra del pedido que obliga a crear una instancia: arrancar el entorno, importar librerías y cargar el modelo. Se reduce achicando el paquete, cargando fuera del handler o manteniendo instancias preparadas. En recomendadores el mismo nombre designa otro problema: usuarios, ítems o sistemas nuevos sin interacciones, para los que se recurre a popularidad, contenido, preguntas iniciales o exploración.

**Ejemplo:** Si cargar tarda 3 s y predecir 100 ms, el primer pedido ronda 3,1 s y el siguiente 100 ms.

**Cuidado:** Fijate en qué sentido se usa el término: latencia de infraestructura o falta de historial.

**Clases:** [Clase 201 — Serverless ML: AWS Lambda, GCP Cloud Functions](../../classes/parte-4-mlops/201-serverless-ml-aws-lambda-gcp-cloud-functions/README.md) · [Clase 221 — Cold-start problem](../../classes/parte-6-sistemas-de-recomendacion/221-cold-start-problem/README.md)

**Términos asociados:** [Función serverless](f.md#t-funcionserverless) · [Ítem frío](i.md#t-itemfrio) · [Onboarding](o.md#t-onboarding) · [Bandit](b.md#t-bandit) · [Fold-in](f.md#t-foldin)

**Contenidos asociados:** Modelo de ejecución: scale-to-zero, request-per-instance; Cold start vs warm; Package formats: ZIP (≤250 MB) vs Container (≤10 GB); Cost model: invocations + GB-seconds; Provisioned concurrency / min-instances; Cuándo NO usar serverless

**Fuentes de la clase 201:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 11**.
- [AWS Lambda container images for Python](https://docs.aws.amazon.com/lambda/latest/dg/python-image.html).
- [Lambda SnapStart for Python](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html).
- [Cloud Functions 2nd gen](https://cloud.google.com/functions/docs/2nd-gen/overview).
- [Modal](https://modal.com/) — serverless con GPU para ML.

<a id="t-coleccion"></a>

## Colección

Un grupo de documentos, parecido a una tabla sin columnas fijas.

Es el agrupador de documentos dentro de una base documental. Cumple un rol parecido al de una tabla, aunque no obliga a que todos tengan los mismos campos. Sirve para organizar entidades del mismo tipo, como usuarios o eventos, y es sobre ella que se consulta, se actualiza y se crean índices. En MongoDB suele crearse sola al insertar el primer documento. Mantené nombres y campos consistentes para que los filtros sean predecibles.

**Ejemplo:** `db.usuarios.count_documents({})`

**Cuidado:** Mezclar entidades distintas en una misma colección complica consultas e índices.

**Clases:** [Clase 046 — NoSQL: MongoDB con pymongo](../../classes/parte-0-prerrequisitos/046-nosql-mongodb-con-pymongo/README.md)

**Términos asociados:** [Collection](c.md#t-collection) · [Documento](d.md#t-documento) · [Filtro](f.md#t-filtro)

**Contenidos asociados:** SQL vs NoSQL — cuándo cada uno; Modelo documento: collections + docs JSON; pymongo: connect, insert_one, find, update_one; Operadores de query: $gt/$lt/$in/$regex; Aggregation pipeline; Cuándo NO usar Mongo

**Fuentes de la clase 046:**

- [pymongo docs](https://pymongo.readthedocs.io/)
- [MongoDB query operators](https://www.mongodb.com/docs/manual/reference/operator/query/)
- [mongomock](https://github.com/mongomock/mongomock)
- Bradshaw, *MongoDB: The Definitive Guide* 3e, cap. 1.

<a id="t-colinealidad"></a>

## Colinealidad

Una columna se puede reconstruir a partir de otras.

Ocurre cuando unas variables repiten información que otras ya contienen, de forma exacta o aproximada. El modelo no puede decidir cómo repartir el efecto, y los coeficientes se vuelven inestables aunque las predicciones sigan siendo parecidas. Detectala con correlaciones, el rango de la matriz o el factor de inflación de la varianza. Para tratarla podés quitar o combinar columnas, o usar regularización, especialmente si vas a interpretar pesos.

**Clases:** [Clase 069 — Regresión lineal: ecuación normal vs gradient descent](../../classes/parte-1-machine-learning-clasico/069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md)

**Términos asociados:** [Pseudoinversa de Moore-Penrose ($X^+$)](p.md#t-pseudoinversademoorepenrosex) · [`coef_`](c.md#t-coef) · [L2 (Ridge)](l.md#t-l2ridge) · [Ecuación normal](e.md#t-ecuacionnormal)

**Contenidos asociados:** Hipótesis lineal y notación vectorial; MSE como función de costo; Ecuación normal (forma cerrada); Pseudoinversa SVD; Gradient descent (intuición); Complejidad computacional

**Fuentes de la clase 069:**

- Géron, **cap. 4** § *Linear Regression*, *The Normal Equation*, *Computational Complexity*.
- [sklearn LinearRegression](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LinearRegression.html)
- [NumPy `linalg.pinv`](https://numpy.org/doc/2.4/reference/generated/numpy.linalg.pinv.html)
- [Wikipedia — Moore-Penrose pseudoinverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse)

<a id="t-colision"></a>

## Colisión

Dos categorías distintas que caen en el mismo casillero.

Cuando se codifican categorías con hashing, cada valor se asigna a uno de un número fijo de casilleros sin mantener vocabulario. Si dos categorías distintas caen en el mismo, hay colisión y el modelo no puede diferenciarlas por ese campo. Más casilleros reducen su frecuencia a costa de más memoria. El hashing conviene con cardinalidades altas o categorías que aparecen continuamente, si podés tolerar algunas mezclas.

**Cuidado:** Son inevitables cuando hay más categorías posibles que casilleros disponibles.

**Clases:** [Clase 126 — Keras preprocessing layers](../../classes/parte-2-deep-learning/126-keras-preprocessing-layers/README.md)

**Términos asociados:** [Hash](h.md#t-hash) · [OOV](o.md#t-oov) · [Vocabulario](v.md#t-vocabulario) · [One-hot](o.md#t-onehot)

**Fuentes de la clase 126:**

- Géron, **cap. 13** — *Preprocessing Data with Keras Preprocessing Layers*.
- [Keras — Preprocessing layers](https://keras.io/api/layers/preprocessing_layers/).
- [Keras — Working with preprocessing layers](https://keras.io/guides/preprocessing_layers/).

<a id="t-collect"></a>

## `collect()`

La orden que ejecuta un plan lazy.

Es la llamada que le dice a Polars que optimice y ejecute el plan armado sobre un LazyFrame, devolviendo un DataFrame real. Hasta ese momento no se procesaron los datos de la consulta. Conviene dejarla al final, para que el optimizador vea todos los pasos. Antes podés inspeccionar el plan con explain. El nombre resume la idea de juntar el resultado recién cuando hace falta.

**Ejemplo:** Encadenás lectura diferida, filtro y resumen, y recién al final llamás a collect.

**Cuidado:** Llamarla en medio y volver a lazy corta oportunidades de optimización; además el resultado debe caber en memoria salvo que uses ejecución por flujo.

**Clases:** [Clase 033 — Polars: DataFrames modernos](../../classes/parte-0-prerrequisitos/033-polars-dataframes-modernos/README.md)

**Términos asociados:** [Lazy](l.md#t-lazy) · [Eager](e.md#t-eager) · [Contexto](c.md#t-contexto)

**Fuentes de la clase 033:**

- [Polars User Guide](https://docs.pola.rs/)
- [Polars Cookbook](https://docs.pola.rs/user-guide/expressions/)
- McKinney (2017 blog), *Apache Arrow and the "10 Things I Hate About pandas"*.
- Comparativa: <https://h2oai.github.io/db-benchmark/> — Polars consistentemente top.

<a id="t-collection"></a>

## Collection

Equivalente a una tabla en SQL, pero sin schema fijo. Contiene documentos del mismo "tipo" lógico (productos, usuarios, eventos).

Es el contenedor donde MongoDB guarda documentos, el papel que en SQL cumple una tabla, pero sin exigir las mismas columnas a todos. En `pymongo` accedés a ella desde la base y llamás métodos como `insert_one`, `find`, `update_one` o `delete_one`. Conviene que cada una reúna un mismo tipo lógico de entidad y crear índices para los campos que consultás seguido. Si necesitás imponer forma, MongoDB permite reglas de validación.

**Ejemplo:** `productos = db["productos"]` y `productos.insert_one({"nombre": "silla"})`

**Cuidado:** Un nombre mal escrito no falla: apunta a otra colección, vacía.

**Clases:** [Clase 046 — NoSQL: MongoDB con pymongo](../../classes/parte-0-prerrequisitos/046-nosql-mongodb-con-pymongo/README.md)

**Términos asociados:** [Colección](c.md#t-coleccion) · [Documento](d.md#t-documento) · [Documento (`dict` BSON)](d.md#t-documentodictbson) · [Filtro](f.md#t-filtro)

**Contenidos asociados:** SQL vs NoSQL — cuándo cada uno; Modelo documento: collections + docs JSON; pymongo: connect, insert_one, find, update_one; Operadores de query: $gt/$lt/$in/$regex; Aggregation pipeline; Cuándo NO usar Mongo

**Fuentes de la clase 046:**

- [pymongo docs](https://pymongo.readthedocs.io/)
- [MongoDB query operators](https://www.mongodb.com/docs/manual/reference/operator/query/)
- [mongomock](https://github.com/mongomock/mongomock)
- Bradshaw, *MongoDB: The Definitive Guide* 3e, cap. 1.

<a id="t-collider"></a>

## Collider

Variable en la que chocan dos flechas.

Es una variable en la que chocan dos flechas, es decir, causada por otras dos. Por sí solo ese camino no transmite asociación, pero si controlás el collider o filtrás por él, abrís una relación espuria entre sus causas. Reconocerlo evita agregar controles dañinos o trabajar con muestras seleccionadas que fabrican correlaciones donde no había ninguna. El DAG ayuda a detectarlo.

**Ejemplo:** Mirando solo a quienes fueron admitidos, dos méritos que influyen en la admisión pueden parecer relacionados negativamente.

**Cuidado:** Más variables de control no siempre es mejor.

**Clases:** [Clase 188 — Inferencia causal: DAGs, confounders, instrumentos](../../classes/parte-3-estadistica-inferencial/188-inferencia-causal-dags-confounders-instrumentos/README.md)

**Términos asociados:** [Confounder](c.md#t-confounder) · [Mediador](m.md#t-mediador) · [DAG](d.md#t-dag)

**Fuentes de la clase 188:**

- Pearl, J. (2018), *The Book of Why* — intuición sin matemática pesada.
- Pearl, J., Glymour, M. & Jewell, N. (2016), *Causal Inference in Statistics: A Primer* — el libro técnico corto.
- Hernán, M. & Robins, J. (2024), *Causal Inference: What If*. [Libro gratuito](https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/).
- Chernozhukov et al. (2018), *Double/Debiased Machine Learning for Treatment and Structural Parameters*, Econometrics Journal.
- [doubleml docs](https://docs.doubleml.org/) (Python + R).
- [EconML docs](https://econml.azurewebsites.net/) — Microsoft Research.
- [DoWhy](https://www.pywhy.org/dowhy/) — framework de identificación + estimación + refutación.

<a id="t-colorbar"></a>

## Colorbar

Escala de color para plots con codificación continua (`scatter(c=valor)`, `imshow`). Indica cómo se mapean valores a colores. **Siempre etiqueta** con `cbar.set_label(...)`.

Es la guía que traduce colores a valores cuando el color codifica una magnitud continua. Se crea a partir del objeto que devuelve scatter, imshow o contourf y se asocia a uno o varios ejes. Sin ella, el lector no puede saber qué significa cada tono. Rotulala con la variable y sus unidades, y usá límites comunes si comparás paneles.

**Ejemplo:** Un mapa de calor de temperaturas con su barra rotulada.

**Cuidado:** Si cada panel tiene su propia escala, colores iguales pueden representar valores distintos.

**Clases:** [Clase 038 — Matplotlib: legends, colorbars, ticks, anotaciones](../../classes/parte-0-prerrequisitos/038-matplotlib-legends-colorbars-ticks-anotaciones/README.md)

**Términos asociados:** [Colormap](c.md#t-colormap) · [Scatter](s.md#t-scatter) · [Leyenda](l.md#t-leyenda) · [Heatmap de pivot](h.md#t-heatmapdepivot)

**Contenidos asociados:** Legend con bbox_to_anchor; Colorbar con label y ticks discretos; Tick formatters: percent, scientific, custom; `ax.annotate` con flecha; `axhline` / `axvline` / `axhspan`; Log scale: `ax.set_yscale('log')`

**Fuentes de la clase 038:**

- VanderPlas, **cap. 4** §§ 4.7-4.9.
- [matplotlib text and annotations](https://matplotlib.org/3.10.8/users/explain/text/annotations.html)

<a id="t-colormap"></a>

## Colormap

La paleta que asigna un color a cada valor entre 0 y 1.

Es la función que convierte un valor normalizado en un color. Las paletas secuenciales sirven para magnitudes que van de menos a más, las divergentes para desvíos respecto de un centro y las cualitativas para categorías. Las perceptualmente uniformes, como viridis, hacen que cambios iguales en los datos se vean parecidos. Elegir bien evita crear bordes o contrastes ficticios. En matplotlib se elige con el argumento cmap.

**Ejemplo:** Usar una paleta divergente centrada en cero para correlaciones.

**Cuidado:** Las paletas tipo arcoíris pueden sugerir saltos que no existen en los datos.

**Clases:** [Clase 038 — Matplotlib: legends, colorbars, ticks, anotaciones](../../classes/parte-0-prerrequisitos/038-matplotlib-legends-colorbars-ticks-anotaciones/README.md)

**Términos asociados:** [Colorbar](c.md#t-colorbar) · [Luminancia](l.md#t-luminancia) · [Ciclo de colores](c.md#t-ciclodecolores) · [Heatmap de pivot](h.md#t-heatmapdepivot)

**Contenidos asociados:** Legend con bbox_to_anchor; Colorbar con label y ticks discretos; Tick formatters: percent, scientific, custom; `ax.annotate` con flecha; `axhline` / `axvline` / `axhspan`; Log scale: `ax.set_yscale('log')`

**Fuentes de la clase 038:**

- VanderPlas, **cap. 4** §§ 4.7-4.9.
- [matplotlib text and annotations](https://matplotlib.org/3.10.8/users/explain/text/annotations.html)

<a id="t-columntransformer"></a>

## `ColumnTransformer`

Aplica transformadores distintos a subconjuntos de columnas (numéricas → scaler, categóricas → encoder) y concatena el resultado. Es el pegamento entre EDA y modelo.

Permite tratar cada tipo de columna como corresponde dentro de un mismo paso: imputar y escalar las numéricas, codificar las categóricas, y unir los resultados. Lo definís con una lista de nombre, transformador y columnas, y normalmente lo ponés como primer paso de un pipeline. Así el mismo tratamiento se repite en validación y producción. Revisá qué ocurre con las columnas no mencionadas, que por defecto se descartan.

**Ejemplo:** `ColumnTransformer([("num", StandardScaler(), num_cols), ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols)])`

**Cuidado:** Si esperabas conservar el resto, indicá `remainder="passthrough"`.

**Clases:** [Clase 054 — Proyecto end-to-end: visión, datos, exploración, preparación](../../classes/parte-1-machine-learning-clasico/054-proyecto-end-to-end-vision-datos-exploracion-preparacion/README.md)

**Términos asociados:** [`Pipeline` (sklearn)](p.md#t-pipelinesklearn) · [`OneHotEncoder`](o.md#t-onehotencoder) · [`StandardScaler`](s.md#t-standardscaler) · [`SimpleImputer`](s.md#t-simpleimputer)

**Contenidos asociados:** Framing del problema; EDA: describe, hist, corr, geo plot; Stratified split por income bucket; Limpieza: NaN, outliers, tipos; Encoding categórico (`OneHotEncoder`, `OrdinalEncoder`); Scaling (`StandardScaler`, `MinMaxScaler`); Pipelines + `ColumnTransformer`

**Fuentes de la clase 054:**

- Géron, **cap. 2** — *End-to-End Machine Learning Project* (California Housing).
- [sklearn — `Pipeline` y `ColumnTransformer`](https://scikit-learn.org/1.8/modules/compose.html)
- [sklearn — `impute` (`SimpleImputer`, `KNNImputer`, `IterativeImputer`)](https://scikit-learn.org/1.8/modules/impute.html)
- [sklearn — `TargetEncoder`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.TargetEncoder.html)
- [`category_encoders` docs](https://contrib.scikit-learn.org/category_encoders/)
- Rubin, D. B. (1976). *Inference and missing data*. Biometrika.

<a id="t-combinacionconvexa"></a>

## Combinación convexa

Pesos no negativos que suman 1.

Es la restricción que impide que el control sintético invente comparaciones extrañas. Cada donante recibe un peso mayor o igual que cero y todos los pesos suman uno, así que el resultado siempre queda dentro del rango de los valores de los donantes: se interpola, no se extrapola. Además hace los pesos fáciles de leer como proporciones de una mezcla. La contracara es que si la unidad tratada está por encima o por debajo de todos los donantes, ninguna mezcla la alcanza y el mal ajuste previo lo revela.

**Ejemplo:** Si dos donantes valen 10 y 20 y la tratada 13, los pesos son 0,7 y 0,3.

**Cuidado:** Con donantes muy parecidos, varias mezclas ajustan casi igual; no leas cada peso como una verdad.

**Clases:** [Clase 191 — Synthetic Control Method dedicado (pysyncon, SparseSC)](../../classes/parte-3-estadistica-inferencial/191-synthetic-control-method-pysyncon/README.md)

**Términos asociados:** [Control sintético](c.md#t-controlsintetico) · [Donantes](d.md#t-donantes) · [RMSPE](r.md#t-rmspe)

**Fuentes de la clase 191:**

- Abadie, Diamond & Hainmueller (2010), *Synthetic Control Methods for Comparative Case Studies*, JASA.
- Doudchenko & Imbens (2016), *Balancing, Regression, Difference-in-Differences and Synthetic Control Methods*.
- Arkhangelsky et al. (2021), *Synthetic Difference-in-Differences*, AER.
- [pysyncon](https://github.com/sdfordham/pysyncon).
- [SparseSC (Microsoft)](https://github.com/microsoft/SparseSC).
- Google CausalImpact (R / Python ports).

<a id="t-commit"></a>

## Commit

Snapshot inmutable del estado del repo en un momento. Tiene SHA-1, padre(s), autor, fecha, mensaje. Característica: **atómico** — debería poder revertirse solo sin romper nada.

Es el punto de guardado con sentido de tu proyecto. Registra el estado de los archivos preparados, quién lo hizo, cuándo, un mensaje y el commit anterior, formando una cadena que podés recorrer. Hacé uno cada vez que completás un cambio coherente, no al final del día con todo mezclado. Un buen mensaje explica la intención, y un commit pequeño facilita revisar, encontrar dónde apareció un error y revertirlo.

**Ejemplo:** Corregís el cálculo de una métrica y lo registrás aparte de los cambios de formato.

**Cuidado:** Creer que un commit ya está respaldado en GitHub; hasta hacer `git push` existe solo en tu máquina.

**Clases:** [Clase 003 — Git y GitHub para data scientists](../../classes/parte-0-prerrequisitos/003-git-y-github-para-data-scientists/README.md) · [Clase 213 — Streaming intro: Kafka, Kinesis](../../classes/parte-5-ingenieria-de-datos/213-streaming-intro-kafka-kinesis/README.md)

**Términos asociados:** [Staging](s.md#t-staging) · [Conventional Commits](c.md#t-conventionalcommits) · [Repositorio (repo)](r.md#t-repositoriorepo) · [Remoto](r.md#t-remoto)

**Contenidos asociados:** Modelo de git: working tree → staging → repo → remote; Commits atómicos + mensajes convencionales; Branches y merge vs rebase; `.gitignore` para data science; Conflictos: anatomía y resolución; Pull Requests + review en GitHub; `git reflog` — la red de seguridad

**Fuentes de la clase 003:**

- [Pro Git book](https://git-scm.com/book) — cap. 2 *Git Basics*, cap. 3 *Branching*.
- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub CLI manual](https://cli.github.com/manual/)

<a id="t-compilar"></a>

## Compilar

Declarar optimizador, pérdida y métricas.

En Keras, compilar es declarar cómo se va a entrenar el modelo antes de llamar a fit: el optimizador que actualiza los parámetros, la pérdida que se minimiza y las métricas que querés observar. Separa la definición de la arquitectura de la forma de aprender. Verificá que la pérdida coincida con la salida y el formato de las etiquetas. Volvé a compilar si cambiás qué capas están congeladas.

**Ejemplo:** Para clases enteras excluyentes se usa sparse_categorical_crossentropy; para etiquetas one-hot, categorical_crossentropy.

**Cuidado:** No convierte el código en un ejecutable ni entrena el modelo.

**Clases:** [Clase 102 — Keras Sequential API](../../classes/parte-2-deep-learning/102-keras-sequential-api/README.md)

**Términos asociados:** [Optimizador](o.md#t-optimizador) · [Pérdida](p.md#t-perdida) · [Métrica](m.md#t-metrica) · [Capa densa](c.md#t-capadensa)

**Fuentes de la clase 102:**

- Géron, **cap. 10** — *The Sequential API*.
- [Keras — The Sequential model](https://keras.io/guides/sequential_model/).
- [Keras 3 release notes](https://keras.io/keras_3/).

<a id="t-complejidadon3"></a>

## Complejidad $O(n^3)$

Invertir $X^T X$ cuesta entre $O(n^{2.4})$ y $O(n^3)$ según el algoritmo. Con $n = 100$ features va instantáneo; con $n = 100{,}000$ es inviable. La SVD cuesta del orden de $O(mn^2)$ cuando $m \geq n$. **En $m$ (muestras) la ecuación normal es lineal**, así que escala bien en filas, mal en columnas.

Describe cómo crece el costo al resolver sistemas del tamaño de la cantidad de variables: si la multiplicás por diez, el trabajo de invertir puede aumentar alrededor de mil veces. Sirve para anticipar cuándo la solución cerrada deja de ser práctica. Con muchas columnas, considerá métodos iterativos como gradient descent. La cantidad de filas también cuesta, al armar o descomponer la matriz, aunque su crecimiento es mucho más suave.

**Clases:** [Clase 069 — Regresión lineal: ecuación normal vs gradient descent](../../classes/parte-1-machine-learning-clasico/069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md)

**Términos asociados:** [Ecuación normal](e.md#t-ecuacionnormal) · [Gradient descent (intuición)](g.md#t-gradientdescentintuicion) · [SVD (Singular Value Decomposition)](s.md#t-svdsingularvaluedecomposition)

**Contenidos asociados:** Hipótesis lineal y notación vectorial; MSE como función de costo; Ecuación normal (forma cerrada); Pseudoinversa SVD; Gradient descent (intuición); Complejidad computacional

**Fuentes de la clase 069:**

- Géron, **cap. 4** § *Linear Regression*, *The Normal Equation*, *Computational Complexity*.
- [sklearn LinearRegression](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LinearRegression.html)
- [NumPy `linalg.pinv`](https://numpy.org/doc/2.4/reference/generated/numpy.linalg.pinv.html)
- [Wikipedia — Moore-Penrose pseudoinverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse)

<a id="t-complejidadonon"></a>

## Complejidad O(n²)–O(n³)

`SVC` resuelve un QP cuadrático sobre los `n` ejemplos. En la práctica, libsvm escala **entre O(n²) y O(n³)** según la fracción de support vectors. Para >50k–100k filas: usar `LinearSVC` (si es lineal) o `SGDClassifier(loss='hinge')`.

Anticipa que entrenar un SVM con kernel se vuelve rápidamente costoso al sumar filas: duplicar las muestras puede multiplicar el tiempo entre cuatro y ocho veces aproximadamente. Depende además de cuántos vectores soporte resulten, la caché y los hiperparámetros. Tenelo presente antes de lanzar una búsqueda grande. Con muchos datos, usá LinearSVC, SGDClassifier o una aproximación del kernel, y probá primero en submuestras.

**Clases:** [Clase 078 — SVM no lineal: kernel polinomial y RBF](../../classes/parte-1-machine-learning-clasico/078-svm-no-lineal-kernel-polinomial-rbf/README.md)

**Términos asociados:** [Kernel trick](k.md#t-kerneltrick) · [Vector soporte](v.md#t-vectorsoporte) · [`SGDClassifier`](s.md#t-sgdclassifier) · [Complejidad $O(n^3)$](c.md#t-complejidadon3)

**Contenidos asociados:** Datos no linealmente separables (moons, circles); Polynomial features manuales vs kernel trick; Kernel polinomial: `degree`, `coef0`, `gamma`; Kernel RBF (Gaussian): `gamma` como inverso del ancho; `C` (regularización) × `gamma` (forma); Complejidad O(n²)–O(n³) y `LinearSVC` / `SGDClassifier` para N grande

**Fuentes de la clase 078:**

- Géron, **cap. 5** — *Nonlinear SVM Classification* y *The Kernel Trick*.
- [sklearn — SVC](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.SVC.html)
- [sklearn — RBF kernel intuition](https://scikit-learn.org/1.8/auto_examples/svm/plot_rbf_parameters.html)
- [sklearn — Kernel approximation (Nystroem)](https://scikit-learn.org/1.8/modules/kernel_approximation.html)

<a id="t-componente"></a>

## Componente

Una de las campanas gaussianas de la mezcla.

En un modelo de mezcla gaussiana, un componente es una de las distribuciones con forma de campana que juntas describen los datos. Tiene su media, que ubica el centro, su covarianza, que define la forma, y un peso, que indica qué proporción explica. El modelo estima todos con el algoritmo EM. Elegí la cantidad comparando criterios como BIC o AIC y verificando que los grupos resultantes tengan sentido.

**Cuidado:** Un componente no siempre equivale a un grupo real: una población asimétrica puede requerir varios.

**Clases:** [Clase 098 — Gaussian Mixture Models](../../classes/parte-1-machine-learning-clasico/098-gaussian-mixture-models/README.md)

**Términos asociados:** [Peso (`π`)](p.md#t-peso) · [Covarianza](c.md#t-covarianza) · [Responsabilidad](r.md#t-responsabilidad) · [BIC / AIC](b.md#t-bicaic)

**Fuentes de la clase 098:**

- Géron, *Hands-On ML* (3ª ed.), cap. 9 § "Gaussian Mixtures".
- scikit-learn — [Gaussian Mixture Models](https://scikit-learn.org/1.8/modules/mixture.html).
- scikit-learn — [`GaussianMixture`](https://scikit-learn.org/1.8/modules/generated/sklearn.mixture.GaussianMixture.html) y [`BayesianGaussianMixture`](https://scikit-learn.org/1.8/modules/generated/sklearn.mixture.BayesianGaussianMixture.html).
- Bishop, *Pattern Recognition and Machine Learning*, cap. 9 (EM y mixtures).

<a id="t-componenteprincipal"></a>

## Componente principal

Una dirección nueva, mezcla de las columnas originales.

Un componente principal es una dirección nueva, formada como combinación de las columnas originales, que PCA elige para conservar la mayor variación posible. El primero capta la dirección de mayor dispersión; cada siguiente es perpendicular a los anteriores y capta lo máximo de lo que queda. Sirven para comprimir, visualizar o eliminar redundancia. Estandarizá antes si las columnas tienen unidades distintas, y mirá los pesos para interpretar qué mezcla cada componente.

**Cuidado:** Mayor varianza no significa mayor utilidad para predecir la etiqueta.

**Clases:** [Clase 092 — PCA: proyección, varianza explicada, incremental, randomized, kernel](../../classes/parte-1-machine-learning-clasico/092-pca-proyeccion-varianza-explicada-incremental-randomized-kernel/README.md)

**Términos asociados:** [Proyectar](p.md#t-proyectar) · [Varianza explicada](v.md#t-varianzaexplicada) · [Reconstrucción](r.md#t-reconstruccion) · [Estandarizar](e.md#t-estandarizar)

**Fuentes de la clase 092:**

- Géron, A. *Hands-On Machine Learning*, 3ª ed., **cap. 8 — Dimensionality Reduction**, secciones "PCA", "Randomized PCA", "Incremental PCA", "Kernel PCA".
- scikit-learn user guide: <https://scikit-learn.org/1.8/modules/decomposition.html#pca>
- Halko, Martinsson & Tropp (2011), *Finding structure with randomness* — paper original de Randomized SVD.
- Schölkopf, Smola & Müller (1998), *Nonlinear component analysis as a kernel eigenvalue problem*.

<a id="t-composicion"></a>

## Composición

"B *tiene un* A" (atributo) en vez de "B *es un* A" (herencia). Generalmente preferible: menos acoplamiento, sin problemas de herencia múltiple/diamante.

Construye objetos complejos juntando piezas más simples. En lugar de heredar, una clase guarda otra como atributo y le delega trabajo. Eso permite cambiar una pieza, por ejemplo la fuente de datos, sin crear una jerarquía de subclases, y probar cada parte por separado. Preferila cuando la relación es de uso o pertenencia. La herencia sigue siendo razonable cuando hay una especialización clara.

**Ejemplo:** Un objeto `Reporte` recibe un `exportador` y le pide que guarde el archivo.

**Cuidado:** Heredar de una clase solo para usar uno de sus métodos y arrastrar todo lo demás.

**Clases:** [Clase 010 — OOP básico, dataclasses, herencia](../../classes/parte-0-prerrequisitos/010-oop-basico-dataclasses-herencia/README.md)

**Términos asociados:** [Herencia](h.md#t-herencia) · [Atributo](a.md#t-atributo) · [Polimorfismo](p.md#t-polimorfismo)

**Contenidos asociados:** Clase mínima: `__init__` + atributos + métodos; `@dataclass(frozen=True)`; Herencia + `super()`; Composición > herencia; Métodos dunder; `dataclass` vs `NamedTuple` vs `TypedDict`

**Fuentes de la clase 010:**

- Ramalho, *Fluent Python* 2e — caps. 5, 11, 14.
- [`dataclasses` docs](https://docs.python.org/3.12/library/dataclasses.html)
- [Python Tutorial — Classes](https://docs.python.org/3.12/tutorial/classes.html)

<a id="t-comprehension"></a>

## Comprehension

Forma corta de construir una colección a partir de un iterable.

Es una forma declarativa de decir qué colección querés, en lugar de describir paso a paso cómo llenarla. Hay versiones para listas, diccionarios y conjuntos según los delimitadores que uses. Todas combinan una expresión, un recorrido y, si hace falta, un filtro. Conviene cuando la regla entra cómoda en una lectura. Si tenés que releerla varias veces, pasala a un bucle con nombres intermedios.

**Ejemplo:** `{nombre: len(nombre) for nombre in nombres}` crea un diccionario con el largo de cada nombre.

**Cuidado:** Usar una comprehension solo para provocar efectos, como imprimir, y descartar la lista.

**Clases:** [Clase 007 — Comprehensions y generadores](../../classes/parte-0-prerrequisitos/007-comprehensions-y-generadores/README.md)

**Términos asociados:** [List comprehension](l.md#t-listcomprehension) · [Generator expression](g.md#t-generatorexpression) · [Iterable](i.md#t-iterable)

**Contenidos asociados:** List comprehension: `[expr for x in xs if cond]`; Dict/set comprehensions; Generator expressions: `(expr for x in xs)`; Funciones generadoras con `yield`; `itertools` — la caja de herramientas; Comprehension vs loop: cuándo NO

**Fuentes de la clase 007:**

- Ramalho, *Fluent Python* 2e — caps. 2 y 17.
- [PEP 202 — List Comprehensions](https://peps.python.org/pep-0202/)
- [PEP 255 — Simple Generators](https://peps.python.org/pep-0255/)
- [`itertools` docs](https://docs.python.org/3.12/library/itertools.html)

<a id="t-conreemplazo"></a>

## Con reemplazo

Cada dato vuelve a la bolsa, así que puede repetirse.

Significa que cada dato extraído vuelve al conjunto antes del siguiente sorteo, así que puede salir repetido mientras otros quedan afuera. Es lo que hace que las remuestras bootstrap difieran entre sí aunque tengan el tamaño de la original. Si sacaras todos los datos sin reemplazo, solo cambiarías el orden y estadísticos como la media darían siempre igual. Es la base del remuestreo bootstrap.

**Cuidado:** En los tests de permutación, en cambio, se reordenan las etiquetas sin reemplazo.

**Clases:** [Clase 183 — Bootstrap y permutation tests](../../classes/parte-3-estadistica-inferencial/183-bootstrap-y-permutation-tests/README.md)

**Términos asociados:** [Remuestra](r.md#t-remuestra) · [Estadístico](e.md#t-estadistico) · [Percentile](p.md#t-percentile)

**Fuentes de la clase 183:**

- ISLP, **cap. 5** — *Resampling Methods*.
- Efron, B. & Tibshirani, R. (1993), *An Introduction to the Bootstrap*, Chapman & Hall.
- Efron, B. (1987), *Better Bootstrap Confidence Intervals*, JASA — paper original de BCa.
- DiCiccio & Efron (1996), *Bootstrap Confidence Intervals*, Statistical Science.
- [`scipy.stats.bootstrap`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bootstrap.html) y [`permutation_test`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.permutation_test.html).
- [arch.bootstrap](https://arch.readthedocs.io/en/latest/bootstrap/bootstrap.html) — block bootstrap para series temporales.

<a id="t-concat"></a>

## `concat`

Apila DataFrames por filas (`axis=0`, default) o columnas (`axis=1`). Alinea por el otro eje. No requiere key; es apilamiento puro.

Junta varios objetos de pandas a lo largo de un eje. Por filas sirve para acumular lotes con la misma estructura, como archivos mensuales; por columnas, para poner lado a lado datos que comparten index. En el otro eje alinea por etiqueta, no por posición. Conviene reunir todas las partes en una lista y concatenar una sola vez, en vez de ir pegando dentro de un bucle.

**Ejemplo:** Unir los archivos de enero y febrero en una sola tabla de ventas.

**Cuidado:** Se pueden repetir etiquetas del index; usá ignore_index si no tienen significado, y recordá que columnas con nombres distintos generan huecos.

**Clases:** [Clase 027 — Pandas: concat, merge, join](../../classes/parte-0-prerrequisitos/027-pandas-concat-merge-join/README.md)

**Términos asociados:** [Concatenar](c.md#t-concatenar) · [`merge` (SQL-style join)](m.md#t-mergesqlstylejoin) · [Alineación automática](a.md#t-alineacionautomatica)

**Contenidos asociados:** `concat` axis=0 (filas) vs axis=1 (columnas); `merge` how='inner'/'left'/'right'/'outer'; `on` vs `left_on`/`right_on`; `validate` para evitar duplicación; `indicator=True` para auditar; `df.join` por index

**Fuentes de la clase 027:**

- VanderPlas, **cap. 3** §§ 3.7-3.8.
- [pandas Merge user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/merging.html)

<a id="t-concatenar"></a>

## Concatenar

Pegar tablas una debajo de otra o una al lado de otra.

Es pegar tablas sin buscar relaciones entre registros mediante una clave: se apilan filas o se agregan columnas. Corresponde cuando las partes son trozos de un mismo conjunto, por ejemplo la misma planilla de distintos períodos. En pandas se hace con concat. Si lo que querés es completar cada registro con atributos de otra entidad, necesitás una unión. Verificá después que el total de filas sea el esperado.

**Ejemplo:** Apilar las encuestas de dos sedes que tienen las mismas columnas.

**Cuidado:** Al pegar columnas, las filas se emparejan por index y no necesariamente por orden.

**Clases:** [Clase 027 — Pandas: concat, merge, join](../../classes/parte-0-prerrequisitos/027-pandas-concat-merge-join/README.md)

**Términos asociados:** [`concat`](c.md#t-concat) · [Join](j.md#t-join) · [Alineación](a.md#t-alineacion)

**Contenidos asociados:** `concat` axis=0 (filas) vs axis=1 (columnas); `merge` how='inner'/'left'/'right'/'outer'; `on` vs `left_on`/`right_on`; `validate` para evitar duplicación; `indicator=True` para auditar; `df.join` por index

**Fuentes de la clase 027:**

- VanderPlas, **cap. 3** §§ 3.7-3.8.
- [pandas Merge user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/merging.html)

<a id="t-concentraciondelamedida"></a>

## Concentración de la medida

En distribuciones de alta dimensión (uniforme, gaussiana), la distancia entre dos puntos aleatorios se concentra fuertemente alrededor de su media. Formalmente, `Var(||X-Y||) / E[||X-Y||]^2 → 0` cuando `d → ∞`. Resultado: `d_min ≈ d_max`, y la noción de "más cercano" se vuelve ruido.

Es el fenómeno por el cual, en muchas distribuciones de alta dimensión, las distancias entre puntos aleatorios se agrupan alrededor de un valor típico. La diferencia relativa entre el vecino más cercano y el más lejano se achica, y elegir al más próximo aporta menos información. Afecta a kNN, clustering y búsquedas por similitud. Revisalo midiendo el contraste de distancias en tus datos antes de confiar en un método basado en cercanía.

**Cuidado:** El resultado depende de supuestos, como dimensiones poco dependientes; datos con fuerte estructura pueden conservar contraste.

**Clases:** [Clase 091 — La maldición de la dimensionalidad](../../classes/parte-1-machine-learning-clasico/091-maldicion-de-la-dimensionalidad/README.md)

**Términos asociados:** [Contraste](c.md#t-contraste) · [Distancia euclidiana en alta dimensión](d.md#t-distanciaeuclidianaenaltadimension) · [Hubness](h.md#t-hubness) · [Maldición de la dimensionalidad](m.md#t-maldiciondeladimensionalidad)

**Contenidos asociados:** Intuición geométrica: hipercubo y volumen del borde; Sparsity exponencial; Concentración de la medida; Distancia euclidiana pierde sentido; Hubness; Manifold hypothesis; Implicaciones prácticas para ML

**Fuentes de la clase 091:**

- Géron, **cap. 8** § *The Curse of Dimensionality* y § *Main Approaches for Dimensionality Reduction*.
- Bellman, R. (1961). *Adaptive Control Processes: A Guided Tour* — origen del término.
- Beyer, K. et al. (1999). *When Is "Nearest Neighbor" Meaningful?* — paper clásico sobre concentración de distancias.
- Radovanović, M. (2010). *Hubs in space: Popular nearest neighbors in high-dimensional data* — fenómeno de hubness.
- [scikit-learn — Manifold learning](https://scikit-learn.org/1.8/modules/manifold.html)

<a id="t-conceptdrift"></a>

## Concept drift

La relación entre `X` e `y` cambia con el tiempo. Ejemplo: hábitos de compra post-pandemia. Es una causa de *model drift* (caída de la performance), que se detecta midiendo accuracy/AUC sobre una ventana móvil con labels reales (cuando llegan).

Ocurre cuando cambia la relación entre las entradas y el objetivo: los mismos datos ya implican un resultado distinto. El modelo, aprendido con la relación anterior, puede perder desempeño aunque las entradas luzcan iguales. Para confirmarlo necesitás etiquetas reales recientes y medir sobre ventanas de tiempo. Como las etiquetas pueden tardar, se vigilan también señales indirectas. La respuesta suele ser reentrenar con datos recientes o revisar variables y definición del objetivo.

**Ejemplo:** Hábitos de compra que cambian tras un acontecimiento como la pandemia.

**Cuidado:** Una caída puede deberse a un error del flujo de datos y no a este cambio.

**Clases:** [Clase 059 — Launch, monitoreo y mantenimiento de modelos](../../classes/parte-1-machine-learning-clasico/059-launch-monitoreo-y-mantenimiento/README.md) · [Clase 202 — Monitoreo: data drift, model drift, alertas](../../classes/parte-4-mlops/202-monitoreo-data-drift-model-drift-alertas/README.md)

**Términos asociados:** [Drift](d.md#t-drift) · [Deployment](d.md#t-deployment) · [Batch learning (offline)](b.md#t-batchlearningoffline) · [Online learning (incremental)](o.md#t-onlinelearningincremental)

**Contenidos asociados:** Pipeline de deploy: `joblib.dump`, contenedor, endpoint; Data drift (inputs cambian) vs. model drift (performance baja); Métricas de drift: PSI, KS-test, distancia de Wasserstein; Retraining: calendario, trigger por drift, trigger por KPI; Estrategias de release: shadow, canary, A/B; Alertas y observabilidad; Model Cards y Datasheets; Governance y rollback

**Fuentes de la clase 059:**

- Géron, **cap. 2** § *Launch, Monitor, and Maintain Your System*.
- Mitchell et al. (2019). [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993). FAT* 2019.
- Gebru et al. (2018). [*Datasheets for Datasets*](https://arxiv.org/abs/1803.09010).
- [HuggingFace Model Cards guide](https://huggingface.co/docs/hub/model-cards).
- [Google `model-card-toolkit`](https://github.com/tensorflow/model-card-toolkit).
- [EU AI Act — documentación técnica (Anexo IV)](https://artificialintelligenceact.eu/).

<a id="t-concurrencia"></a>

## Concurrencia

Varias tareas en curso a la vez, turnándose.

Significa tener varias tareas avanzando durante el mismo período, alternando entre ellas, sin que necesariamente se ejecuten en el mismo instante. Rinde cuando la mayor parte del tiempo se va esperando, como al pedir muchas URLs: las esperas se solapan. En Python se logra con `asyncio` o hilos. Para cálculo pesado se busca paralelismo con procesos. En servicios serverless, el término también describe cuántas ejecuciones simultáneas hay y suele tener un límite.

**Ejemplo:** Lanzar varios pedidos con `gather` en lugar de esperarlos de a uno.

**Cuidado:** Sin un límite podés saturar el servicio al que llamás o agotar tu cuota.

**Clases:** [Clase 049 — async / httpx / aiohttp para data scientists](../../classes/parte-0-prerrequisitos/049-async-httpx-aiohttp-para-data-scientists/README.md) · [Clase 201 — Serverless ML: AWS Lambda, GCP Cloud Functions](../../classes/parte-4-mlops/201-serverless-ml-aws-lambda-gcp-cloud-functions/README.md)

**Términos asociados:** [Coroutine](c.md#t-coroutine) · [Semáforo](s.md#t-semaforo) · [I/O](i.md#t-io) · [Event loop](e.md#t-eventloop)

**Fuentes de la clase 049:**

- [httpx docs](https://www.python-httpx.org/)
- [asyncio docs](https://docs.python.org/3.12/library/asyncio.html)
- [aiohttp docs](https://docs.aiohttp.org/)
- Beazley, D. *Python Concurrency from the Ground Up* (PyCon 2015).
- [tenacity](https://tenacity.readthedocs.io/) para retries.

<a id="t-condamamba"></a>

## `conda` / `mamba`

Gestor multilenguaje (no solo Python). Maneja también dependencias **binarias C/C++/CUDA** (PyTorch+GPU, geopandas, rdkit). Más pesado pero imprescindible para esos casos. `mamba` es conda en C++ (más rápido).

Resuelve un problema que `pip` no siempre cubre: instalar, además de código Python, bibliotecas compiladas y herramientas de otros lenguajes que ciertos paquetes necesitan. Conda descarga paquetes desde canales y calcula un conjunto de versiones compatibles dentro de un entorno propio. `mamba` ofrece los mismos comandos con una resolución más rápida. Conviene cuando hay dependencias binarias delicadas, como soporte de GPU o librerías geoespaciales; para proyectos simples, `venv` o `uv` suelen bastar.

**Ejemplo:** Un proyecto con datos geoespaciales crea un entorno conda para obtener `geopandas` y sus bibliotecas nativas juntas.

**Cuidado:** Mezclar `conda install` y `pip install` sin orden puede dejar el entorno inconsistente.

**Clases:** [Clase 001 — Instalación de Python 3.12+ y entornos virtuales (venv, uv, conda)](../../classes/parte-0-prerrequisitos/001-instalacion-de-python-3-12-y-entornos-virtuales-venv-uv-conda/README.md)

**Términos asociados:** [Entorno virtual (venv)](e.md#t-entornovirtualvenv) · [`pip`](p.md#t-pip) · [Paquete](p.md#t-paquete) · [`uv` (Astral)](u.md#t-uvastral)

**Contenidos asociados:** Qué es Python "del sistema" y por qué no tocarlo; Instaladores oficiales vs. `pyenv` / `mise`; `venv` (stdlib); `uv` (Astral); `conda` / `mamba`; `requirements.txt` vs `pyproject.toml` vs `environment.yml`; El bug más común: "pip install funciona pero `import` falla"

**Fuentes de la clase 001:**

- VanderPlas, *Python Data Science Handbook*, **Preface § "Installation Considerations"**.
- [PEP 405](https://peps.python.org/pep-0405/) — `venv` (especificación oficial).
- [Astral uv — Getting started](https://docs.astral.sh/uv/getting-started/).
- [Conda vs pip vs venv](https://www.anaconda.com/blog/understanding-conda-and-pip) — comparación oficial.

<a id="t-condicion"></a>

## Condición

Expresión que decide si un bloque se ejecuta.

Es lo que permite que un programa tome decisiones. Python evalúa la expresión y, según resulte verdadera o falsa, ejecuta un bloque u otro con `if`, `elif` y `else`, o repite con `while`. Se arma con comparaciones y con `and`, `or` y `not`. Ordená las ramas de lo más específico a lo general, porque solo corre la primera que se cumple dentro de la misma cadena.

**Ejemplo:** `if nota >= 4:` ejecuta el mensaje de aprobado solo cuando se cumple.

**Cuidado:** Escribir `=` en lugar de `==` al comparar.

**Clases:** [Clase 006 — Python: tipos, estructuras, control de flujo](../../classes/parte-0-prerrequisitos/006-python-tipos-estructuras-control-de-flujo/README.md)

**Términos asociados:** [Truthy / Falsy](t.md#t-truthyfalsy) · [Variable](v.md#t-variable) · [List comprehension](l.md#t-listcomprehension)

**Contenidos asociados:** Mutables vs inmutables; list, tuple, set, dict — cuándo cada uno; Iteración: for, enumerate, zip; Unpacking y starred expressions; Truthiness y operadores `and`/`or`; Default mutables: el clásico

**Fuentes de la clase 006:**

- [Python Tutorial — Data Structures](https://docs.python.org/3.12/tutorial/datastructures.html)
- Ramalho, *Fluent Python* 2e — cap. 1 *The Python Data Model*.
- [Python Tutorial — Control flow](https://docs.python.org/3.12/tutorial/controlflow.html)

<a id="t-condiciondemercer"></a>

## Condición de Mercer

Para que una función `K` sea un kernel válido, su matriz de Gram `[K(xᵢ, xⱼ)]` debe ser **semidefinida positiva** para cualquier conjunto finito de puntos. RBF, polinomial y lineal la cumplen; sigmoid solo bajo ciertos parámetros.

Garantiza que una función de similitud se comporte como un producto interno en algún espacio, que es lo que justifica el truco del kernel. En la práctica se pide que la matriz de similitudes entre cualquier conjunto de puntos sea simétrica y semidefinida positiva. Tenela en cuenta si diseñás un kernel propio: sin ella el problema del SVM puede dejar de ser convexo y los resultados perder fundamento.

**Clases:** [Clase 078 — SVM no lineal: kernel polinomial y RBF](../../classes/parte-1-machine-learning-clasico/078-svm-no-lineal-kernel-polinomial-rbf/README.md)

**Términos asociados:** [Kernel trick](k.md#t-kerneltrick) · [Kernel `K(x, z)`](k.md#t-kernelkxz) · [Kernel sigmoid](k.md#t-kernelsigmoid) · [Feature map `φ`](f.md#t-featuremap)

**Contenidos asociados:** Datos no linealmente separables (moons, circles); Polynomial features manuales vs kernel trick; Kernel polinomial: `degree`, `coef0`, `gamma`; Kernel RBF (Gaussian): `gamma` como inverso del ancho; `C` (regularización) × `gamma` (forma); Complejidad O(n²)–O(n³) y `LinearSVC` / `SGDClassifier` para N grande

**Fuentes de la clase 078:**

- Géron, **cap. 5** — *Nonlinear SVM Classification* y *The Kernel Trick*.
- [sklearn — SVC](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.SVC.html)
- [sklearn — RBF kernel intuition](https://scikit-learn.org/1.8/auto_examples/svm/plot_rbf_parameters.html)
- [sklearn — Kernel approximation (Nystroem)](https://scikit-learn.org/1.8/modules/kernel_approximation.html)

<a id="t-conexion"></a>

## Conexión

El canal abierto con la base.

Es la sesión abierta entre tu programa y la base. Por ella viajan las consultas y los resultados, y en ella se controlan las transacciones con `commit` y `rollback`. Abrirla tiene un costo y consume recursos, por lo que conviene reutilizarla para un conjunto de operaciones y cerrarla al terminar. En aplicaciones, un engine o un pool las administra por vos. Si los cambios no aparecen desde otro programa, revisá que hayas confirmado.

**Ejemplo:** `con = sqlite3.connect("datos.db")` y al final `con.close()`

**Cuidado:** Dejar conexiones abiertas puede bloquear la base o agotar el límite del servidor.

**Clases:** [Clase 045 — SQL desde Python: sqlite3, SQLAlchemy, DuckDB](../../classes/parte-0-prerrequisitos/045-sql-desde-python-sqlite3-sqlalchemy-duckdb/README.md)

**Términos asociados:** [Cursor](c.md#t-cursor) · [Transacción](t.md#t-transaccion) · [Engine](e.md#t-engine) · [Driver](d.md#t-driver)

**Contenidos asociados:** `sqlite3` stdlib: connect, cursor, fetchall; Placeholders `?` y `:nombre`; SQLAlchemy `create_engine('postgresql://...')`; `pd.read_sql` y `df.to_sql`; DuckDB: SQL sobre DataFrames y archivos; Cuándo cada uno

**Fuentes de la clase 045:**

- [Python `sqlite3` docs](https://docs.python.org/3.12/library/sqlite3.html)
- [SQLAlchemy tutorial](https://docs.sqlalchemy.org/en/20/tutorial/)
- [DuckDB Python API](https://duckdb.org/docs/api/python/overview)
- [OWASP — SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

<a id="t-conexionresidual"></a>

## Conexión residual

Atajo que suma la entrada a la salida del bloque.

Es un atajo que suma la entrada de un bloque a su salida. Permite que la información y el gradiente atraviesen la red sin depender de todas las transformaciones, lo que hace entrenables modelos muy profundos. El bloque aprende solo la diferencia que conviene agregar. La usan ResNet y las subcapas de los Transformers. Cuando las formas no coinciden, se proyecta la entrada antes de sumar.

**Cuidado:** Sumar no es concatenar: la suma conserva la dimensión y exige formas compatibles.

**Clases:** [Clase 130 — Arquitecturas CNN: LeNet, AlexNet, VGG, GoogLeNet, ResNet, Xception, SENet, EfficientNet, ConvNeXt](../../classes/parte-2-deep-learning/130-arquitecturas-cnn-lenet-alexnet-vgg-googlenet-resnet-xception-senet-ef/README.md) · [Clase 143 — Transformers: arquitectura, BERT, GPT (+ Flash Attention, RoPE, GQA)](../../classes/parte-2-deep-learning/143-transformers-arquitectura-bert-gpt/README.md)

**Términos asociados:** [Bloque residual](b.md#t-bloqueresidual) · [Skip connection](s.md#t-skipconnection) · [Stochastic Depth](s.md#t-stochasticdepth) · [LayerNorm](l.md#t-layernorm)

**Fuentes de la clase 130:**

- Géron, **cap. 14** — *CNN Architectures*.
- Krizhevsky et al. (2012), *AlexNet*, NeurIPS.
- Simonyan & Zisserman (2014), *VGG*.
- Szegedy et al. (2015), *Inception (GoogLeNet)*, CVPR.
- He et al. (2015), *Deep Residual Learning (ResNet)*, CVPR.
- Chollet (2017), *Xception*.
- Hu et al. (2018), *Squeeze-and-Excitation Networks*, CVPR.
- Tan & Le (2019), *EfficientNet*, ICML.
- Liu et al. (2022), *A ConvNet for the 2020s (ConvNeXt)*, CVPR.

<a id="t-confianzac"></a>

## Confianza (`c`)

Cuánto pesa cada celda en el error.

En ALS implícito separa qué se prefiere de cuánto creerlo. Cada celda tiene una preferencia, uno si hubo interacción y cero si no, y un peso de confianza que crece con la intensidad, típicamente uno más alfa por la cantidad. Los errores en celdas con mucha evidencia pesan más, mientras las vacías cuentan como una señal débil. El parámetro alfa se ajusta por validación.

**Ejemplo:** Con alfa 40 y una interacción, la celda pesa 41 frente a 1 de una vacía.

**Clases:** [Clase 217 — Factorización de matrices: SVD, ALS](../../classes/parte-6-sistemas-de-recomendacion/217-factorizacion-de-matrices-svd-als/README.md)

**Términos asociados:** [ALS](a.md#t-als) · [Feedback implícito](f.md#t-feedbackimplicito) · [`P` y `Q`](p.md#t-pyq)

**Contenidos asociados:** Modelo latente: factores escondidos; SVD vs SVD truncado vs ALS; Biases: `μ`, `b_u`, `b_i`; Implicit feedback + confidence; Regularización L2; Cold-start parcial: con biases

**Fuentes de la clase 217:**

- Koren, Y., Bell, R., Volinsky, C. *Matrix Factorization Techniques for Recommender Systems* (IEEE Computer, 2009) — el clásico Netflix Prize.
- Hu, Y., Koren, Y., Volinsky, C. *Collaborative Filtering for Implicit Feedback Datasets* (ICDM 2008) — implicit ALS.
- [`implicit` library](https://implicit.readthedocs.io/) — ALS + BPR en Cython.
- [Funk SVD blog (Simon Funk, 2006)](https://sifter.org/~simon/journal/20061211.html) — el blog que cambió la historia.
- *Recommender Systems: An Introduction* (Jannach et al., 2010).

<a id="t-confounder"></a>

## Confounder

Variable que causa a la vez `T` e `Y`.

Es una variable que causa a la vez el tratamiento y el resultado, y por eso crea una asociación que puede confundirse con un efecto. Se controla ajustando por ella o estratificando, y la aleatorización del tratamiento corta su influencia sobre la asignación. Identificalos con conocimiento del dominio y un DAG antes de elegir variables de control. Hacelo antes de mirar coeficientes.

**Ejemplo:** La temporada puede influir tanto en la publicidad como en las ventas.

**Cuidado:** Solo podés ajustar por los que medís; los ocultos siguen sesgando aunque el modelo prediga muy bien.

**Clases:** [Clase 188 — Inferencia causal: DAGs, confounders, instrumentos](../../classes/parte-3-estadistica-inferencial/188-inferencia-causal-dags-confounders-instrumentos/README.md)

**Términos asociados:** [Collider](c.md#t-collider) · [Mediador](m.md#t-mediador) · [DAG](d.md#t-dag) · [Instrumento](i.md#t-instrumento)

**Fuentes de la clase 188:**

- Pearl, J. (2018), *The Book of Why* — intuición sin matemática pesada.
- Pearl, J., Glymour, M. & Jewell, N. (2016), *Causal Inference in Statistics: A Primer* — el libro técnico corto.
- Hernán, M. & Robins, J. (2024), *Causal Inference: What If*. [Libro gratuito](https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/).
- Chernozhukov et al. (2018), *Double/Debiased Machine Learning for Treatment and Structural Parameters*, Econometrics Journal.
- [doubleml docs](https://docs.doubleml.org/) (Python + R).
- [EconML docs](https://econml.azurewebsites.net/) — Microsoft Research.
- [DoWhy](https://www.pywhy.org/dowhy/) — framework de identificación + estimación + refutación.

<a id="t-confusionmatrix"></a>

## Confusion matrix

Tabla 2×2 (o k×k en multiclase) con counts de cada combinación (real, predicho). En sklearn las filas son la clase real y las columnas la predicha: `[[TN, FP], [FN, TP]]`.

Muestra en qué se equivoca un clasificador, algo que un único porcentaje oculta. Es una tabla de conteos que cruza la clase real con la predicha: la diagonal son los aciertos y el resto indica qué se confunde con qué. Usala siempre al evaluar, tanto en problemas binarios como multiclase. Con clases de tamaños muy distintos, normalizá por fila para comparar proporciones. Confirmá la orientación y el orden de las etiquetas.

**Clases:** [Clase 063 — Métricas: confusion matrix, precision, recall, F1](../../classes/parte-1-machine-learning-clasico/063-metricas-confusion-matrix-precision-recall-f1/README.md)

**Términos asociados:** [TP / FP / TN / FN](t.md#t-tpfptnfn) · [Matriz de confusión](m.md#t-matrizdeconfusion) · [Confusion matrix normalizada por fila](c.md#t-confusionmatrixnormalizadaporfila) · [Accuracy](a.md#t-accuracy)

**Contenidos asociados:** Confusion matrix (TP/FP/TN/FN); Precision = TP / (TP+FP); Recall = TP / (TP+FN); F1 y F-beta; `classification_report` y macro/weighted avg; Accuracy y por qué falla con clases desbalanceadas; Class imbalance: class_weight, SMOTE, threshold tuning

**Fuentes de la clase 063:**

- Géron, **cap. 3** — *Performance Measures*, *Confusion Matrix*, *Precision and Recall*, *The Precision/Recall Trade-off*.
- [scikit-learn — Classification metrics](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)
- [imbalanced-learn — User guide](https://imbalanced-learn.org/0.14/user_guide.html)
- [imbalanced-learn — SMOTE](https://imbalanced-learn.org/0.14/references/generated/imblearn.over_sampling.SMOTE.html)
- Chawla et al. (2002), *SMOTE: Synthetic Minority Over-sampling Technique*, JAIR 16.

<a id="t-confusionmatrixnormalizadaporfila"></a>

## Confusion matrix normalizada por fila

Matriz donde `C[i,j] = P(predicho=j | real=i)`. La diagonal es el recall por clase; los off-diagonals son la distribución de errores condicional al label real. **Siempre dividí por la suma de fila**, no por el total: lo que querés ver es "del total de los `i` verdaderos, qué fracción cayó en `j`".

Permite comparar errores entre clases de distinto tamaño. Cada celda se divide por el total de su fila, así muestra, de los ejemplos de una clase real, qué fracción terminó en cada predicción; la diagonal es el recall. Usala para encontrar confusiones sistemáticas que los conteos brutos esconden bajo las clases grandes. En scikit-learn se obtiene con normalize igual a true. Mirá también los conteos para no sobreinterpretar clases diminutas.

**Clases:** [Clase 068 — Análisis de errores](../../classes/parte-1-machine-learning-clasico/068-analisis-de-errores/README.md)

**Términos asociados:** [Normalizar por fila](n.md#t-normalizarporfila) · [Matriz de confusión](m.md#t-matrizdeconfusion) · [Top-k confusiones](t.md#t-topkconfusiones) · [Error rate por clase](e.md#t-errorrateporclase)

**Contenidos asociados:** Confusion matrix cruda vs normalizada por fila; Off-diagonals: qué clase se confunde con cuál; Inspección visual de hard examples; Slice analysis (error por subgrupo); Data-centric AI: cuándo arreglar datos; Error analysis loop

**Fuentes de la clase 068:**

- Géron, *Hands-On ML*, **cap. 3** § "Error Analysis".
- Andrew Ng — [A Chat with Andrew on MLOps: From Model-centric to Data-centric AI](https://www.youtube.com/watch?v=06-AZXmwHjo).
- [scikit-learn — `confusion_matrix` y `ConfusionMatrixDisplay`](https://scikit-learn.org/1.8/modules/model_evaluation.html#confusion-matrix).
- [scikit-learn — `cross_val_predict`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_predict.html).

<a id="t-congelar"></a>

## Congelar

No actualizar esos pesos durante el entrenamiento.

Marca ciertos pesos como no entrenables: se usan en el cálculo hacia adelante, pero el optimizador no los modifica. Sirve para conservar lo aprendido en el preentrenamiento, reducir el costo de cada paso y evitar que una cabeza nueva, todavía aleatoria, arruine la base con gradientes grandes. Es la primera etapa habitual del transfer learning, sobre todo con pocos datos. Luego podés descongelar algunas capas para hacer fine-tuning.

**Cuidado:** En Keras tenés que recompilar después de cambiar trainable; y revisá cómo queda BatchNorm al descongelar.

**Clases:** [Clase 112 — Transfer learning, unsupervised pretraining](../../classes/parte-2-deep-learning/112-transfer-learning-unsupervised-pretraining/README.md) · [Clase 131 — Transfer learning con CNNs preentrenadas](../../classes/parte-2-deep-learning/131-transfer-learning-con-cnns-preentrenadas/README.md) · [Clase 149 — LoRA / QLoRA: fine-tuning eficiente de LLMs](../../classes/parte-2-deep-learning/149-lora-qlora-fine-tuning-eficiente/README.md) · [Clase 231 — Capstone 3: visión por computadora con transfer learning](../../classes/parte-8-capstones/231-capstone-3-vision-por-computadora-con-transfer-learning/README.md)

**Términos asociados:** [Fine-tuning](f.md#t-finetuning) · [Cabeza](c.md#t-cabeza) · [Base](b.md#t-base) · [Estadísticas de BatchNorm](e.md#t-estadisticasdebatchnorm)

**Fuentes de la clase 112:**

- Géron, **cap. 11** — *Reusing Pretrained Layers*.
- [Keras Applications](https://keras.io/api/applications/) — catálogo de modelos preentrenados.
- Pan & Yang (2010), *A Survey on Transfer Learning*, IEEE TKDE.
- Chen et al. (2020), *A Simple Framework for Contrastive Learning of Visual Representations (SimCLR)*, ICML.
- He et al. (2022), *Masked Autoencoders Are Scalable Vision Learners (MAE)*, CVPR.

<a id="t-constrainedlayouttrue"></a>

## `constrained_layout=True`

Algoritmo moderno (no es el default: hay que activarlo) que ajusta spacing automáticamente. Maneja colorbars, leyendas externas, suptitle sin overlap. Recomendado sobre `tight_layout()`.

Activa un motor que calcula el espacio de cada elemento para que títulos, etiquetas, leyendas y barras de color no se pisen. Se pide al crear la figura. En versiones actuales también puede escribirse como layout igual a constrained. Evita ajustar márgenes a mano y funciona bien con grillas complejas. No lo combines con otras llamadas de ajuste como tight_layout.

**Cuidado:** No está activado por defecto, y si el contenido no entra puede advertir y dejar el diseño sin ajustar.

**Clases:** [Clase 037 — Matplotlib: subplots y gridspec](../../classes/parte-0-prerrequisitos/037-matplotlib-subplots-y-gridspec/README.md)

**Términos asociados:** [Layout](l.md#t-layout) · [`GridSpec`](g.md#t-gridspec) · [Colorbar](c.md#t-colorbar) · [`plt.subplots(n, m)`](p.md#t-pltsubplotsnm)

**Contenidos asociados:** `plt.subplots(nrows, ncols)`; Iterar con `.flat`; `sharex`/`sharey`; `GridSpec` para layouts irregulares; `constrained_layout` vs `tight_layout`; `add_subplot` con posiciones custom

**Fuentes de la clase 037:**

- VanderPlas, **cap. 4** § 4.6.
- [GridSpec tutorial](https://matplotlib.org/3.10.8/users/explain/axes/arranging_axes.html)

<a id="t-contaminacion"></a>

## Contaminación

Las preguntas del test estaban en los datos de entrenamiento.

Ocurre cuando las preguntas de un test, o textos muy parecidos, estaban en los datos con que se entrenó el modelo. El puntaje entonces refleja memoria y no capacidad de generalizar. Se sospecha ante resultados llamativamente altos y se investiga revisando solapamientos, fechas de corte o probando variantes nuevas de las preguntas. Prevenila con un conjunto de evaluación propio, privado y renovado.

**Cuidado:** En modelos con datos de entrenamiento no publicados es difícil descartarla.

**Clases:** [Clase 155 — LLM Evaluation: MMLU, MT-Bench, LLM-as-judge, evals propios](../../classes/parte-2-deep-learning/155-llm-evaluation-mmlu-mtbench-llm-as-judge/README.md)

**Términos asociados:** [Benchmark](b.md#t-benchmark) · [MCQ](m.md#t-mcq) · [Juez](j.md#t-juez)

**Fuentes de la clase 155:**

- Hendrycks et al. (2021), *MMLU*, ICLR.
- Zheng et al. (2023), *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*, NeurIPS.
- [LM Evaluation Harness](https://github.com/EleutherAI/lm-evaluation-harness).
- [LMSys Arena](https://chat.lmsys.org/).
- [Inspect AI](https://inspect.ai-safety-institute.org.uk/) — UK AISI eval framework.

<a id="t-contamination"></a>

## `contamination`

Hiperparámetro que indica la **fracción esperada de anomalías** en los datos (entre 0 y 0.5, o `'auto'`). Define el umbral del score. Si te equivocás mucho, calibrá con `score_samples` y elegí el umbral a mano.

Le dice al detector qué fracción de casos esperás que sea anómala, y con eso se fija el umbral que separa normales de atípicos. No cambia la idea de qué es raro, sino cuántos casos se marcan. Usalo cuando tengas una estimación razonable o una capacidad limitada de revisión. Si no la tenés, trabajá con los puntajes continuos y elegí el corte según costos y revisión de ejemplos.

**Ejemplo:** Con contamination igual a 0,01 se marca alrededor del uno por ciento de los datos de ajuste.

**Cuidado:** Si lo ponés mal, vas a generar muchas falsas alarmas o perder casos.

**Clases:** [Clase 099 — Detección de anomalías: Isolation Forest, LOF, One-Class SVM](../../classes/parte-1-machine-learning-clasico/099-deteccion-de-anomalias-isolation-forest-lof-one-class-svm/README.md)

**Términos asociados:** [`score_samples(X)`](s.md#t-scoresamplesx) · [Anomaly / outlier detection](a.md#t-anomalyoutlierdetection) · [Isolation Forest](i.md#t-isolationforest) · [Umbral](u.md#t-umbral)

**Contenidos asociados:** Outlier vs novelty detection; Isolation Forest; Local Outlier Factor (LOF); One-Class SVM; Elliptic Envelope; `score_samples` y umbrales; Evaluación sin labels

**Fuentes de la clase 099:**

- Géron, **cap. 9** § *Anomaly Detection*.
- [sklearn — Novelty and Outlier Detection](https://scikit-learn.org/1.8/modules/outlier_detection.html)
- [sklearn — IsolationForest](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.IsolationForest.html)
- [sklearn — LocalOutlierFactor](https://scikit-learn.org/1.8/modules/generated/sklearn.neighbors.LocalOutlierFactor.html)
- Liu, Ting & Zhou (2008), *Isolation Forest*, ICDM.

<a id="t-contenedor"></a>

## Contenedor

Paquete con tu código y sus dependencias.

Es un paquete que reúne tu código y sus dependencias para ejecutarlo igual en distintas máquinas. Comparte el núcleo del sistema anfitrión, por eso es más liviano que una máquina virtual. Se arranca a partir de una imagen, definida por ejemplo con un Dockerfile. Usalo para entrenar en la nube, desplegar servicios o reproducir un entorno sin instalar todo a mano.

**Cuidado:** Los cambios dentro del contenedor no persisten solos; fijá versiones y no metas credenciales en la imagen.

**Clases:** [Clase 174 — Entrenamiento a escala con Vertex AI](../../classes/parte-2-deep-learning/174-entrenamiento-a-escala-con-vertex-ai/README.md) · [Clase 198 — Docker para empaquetar modelos](../../classes/parte-4-mlops/198-docker-para-empaquetar-modelos/README.md)

**Términos asociados:** [Custom job](c.md#t-customjob) · [Worker pool](w.md#t-workerpool) · [Servir](s.md#t-servir)

**Fuentes de la clase 174:**

- Géron, **cap. 19** — *Running Large Training Jobs on Vertex AI*.
- [Vertex AI Training docs](https://cloud.google.com/vertex-ai/docs/training/overview).
- [SageMaker Training](https://docs.aws.amazon.com/sagemaker/latest/dg/how-it-works-training.html).
- [Modal](https://modal.com/), [Together AI](https://www.together.ai/), [RunPod](https://www.runpod.io/).

<a id="t-contextmanager"></a>

## Context manager

Objeto con `__enter__` y `__exit__` que se usa con `with`. Garantiza setup/teardown (abrir/cerrar archivo, conectar/desconectar BD, lock/unlock). El `__exit__` corre incluso si hay excepción.

Garantiza que lo que se abre se cierre, aun cuando algo falla en el medio. Al entrar en `with` se prepara el recurso y al salir, normalmente o por una excepción, se ejecuta la limpieza. Evita archivos abiertos, bloqueos sin liberar o transacciones a medias. Usalo siempre que un objeto lo ofrezca. También podés crear uno propio con una clase o con `contextlib.contextmanager`. Cada recurso define qué hace exactamente al salir.

**Ejemplo:** `with open("datos.csv") as f:` cierra el archivo al terminar el bloque.

**Cuidado:** Suponer que todo `with` cierra: en `sqlite3`, la conexión como contexto maneja la transacción, no el cierre.

**Clases:** [Clase 009 — Manejo de excepciones y context managers](../../classes/parte-0-prerrequisitos/009-manejo-de-excepciones-y-context-managers/README.md) · [Clase 039 — Matplotlib: stylesheets](../../classes/parte-0-prerrequisitos/039-matplotlib-stylesheets/README.md)

**Términos asociados:** [`try/except/else/finally`](t.md#t-tryexceptelsefinally) · [Excepción](e.md#t-excepcion) · [Método dunder ("magic method")](m.md#t-metododundermagicmethod)

**Contenidos asociados:** Jerarquía de excepciones built-in; `try/except/else/finally`; Capturar específico, no genérico; Excepciones propias; Context managers: protocolo `__enter__`/`__exit__`; `@contextmanager` de `contextlib`

**Fuentes de la clase 009:**

- [Python Tutorial — Errors and Exceptions](https://docs.python.org/3.12/tutorial/errors.html)
- Ramalho, *Fluent Python* 2e — cap. 18 *Context Managers and else Blocks*.
- [`contextlib` docs](https://docs.python.org/3.12/library/contextlib.html)

<a id="t-contexto"></a>

## Contexto

La operación que ejecuta la receta: `select`, `filter`, `with_columns`, `agg`.

En Polars, una expresión describe un cálculo y el contexto determina cómo se aplica: select elige y calcula columnas, with_columns agrega o reemplaza conservando las demás, filter retiene filas según un booleano y agg resume dentro de group_by. La misma expresión puede producir resultados distintos según dónde la pongas. Entender esa separación es la clave para leer y escribir consultas en Polars.

**Ejemplo:** Una suma dentro de agg da un total por grupo; en select, un total de toda la columna.

**Cuidado:** No tiene que ver con los context managers de Python ni con el contexto de un modelo de lenguaje.

**Clases:** [Clase 033 — Polars: DataFrames modernos](../../classes/parte-0-prerrequisitos/033-polars-dataframes-modernos/README.md)

**Términos asociados:** [Expresión](e.md#t-expresion) · [Lazy](l.md#t-lazy) · [Eager](e.md#t-eager) · [`collect()`](c.md#t-collect)

**Fuentes de la clase 033:**

- [Polars User Guide](https://docs.pola.rs/)
- [Polars Cookbook](https://docs.pola.rs/user-guide/expressions/)
- McKinney (2017 blog), *Apache Arrow and the "10 Things I Hate About pandas"*.
- Comparativa: <https://h2oai.github.io/db-benchmark/> — Polars consistentemente top.

<a id="t-contextodebuild"></a>

## Contexto de build

Carpeta que se envía al constructor; de ahí salen los `COPY`.

Es la carpeta que le pasás a docker build, habitualmente el punto final del comando. Todo su contenido queda disponible para el constructor, y las rutas de COPY se interpretan desde ahí, no desde la ubicación del Dockerfile. Un contexto con datos, historial de git o entornos virtuales vuelve lenta la construcción y puede meter archivos sensibles en la imagen. Un archivo .dockerignore excluye lo que no hace falta.

**Cuidado:** Si COPY no encuentra un archivo, comprobá que esté dentro de la carpeta pasada como contexto.

**Clases:** [Clase 198 — Docker para empaquetar modelos](../../classes/parte-4-mlops/198-docker-para-empaquetar-modelos/README.md)

**Términos asociados:** [Imagen](i.md#t-imagen) · [Contenedor](c.md#t-contenedor) · [Digest](d.md#t-digest)

**Contenidos asociados:** Imagen, capa, container, registry; Dockerfile: `FROM`, `COPY`, `RUN`, `CMD`, `ENTRYPOINT`; Layer caching: orden de instrucciones; Multi-stage build; Imágenes base: `python:slim` vs `distroless` vs `alpine`; Security: non-root user, secrets via env/mount

**Fuentes de la clase 198:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 11** — *Model Deployment and Prediction Service*.
- [Docker official docs](https://docs.docker.com/) — *Best practices for writing Dockerfiles*.
- [Dive](https://github.com/wagoodman/dive) — TUI para inspeccionar capas y eficiencia.
- [Docker Scout](https://docs.docker.com/scout/) / [Trivy](https://github.com/aquasecurity/trivy) — vulnerability scanning.
- [`distroless`](https://github.com/GoogleContainerTools/distroless) — imágenes mínimas de Google.

<a id="t-contingencia"></a>

## Contingencia

Cuántas veces aparece cada combinación de dos categorías.

Es la tabla de frecuencias conjuntas de dos categorías: cada celda indica cuántos casos tienen a la vez ese par de valores. Permite ver si la distribución de una variable cambia según la otra. Es el punto de partida para proporciones condicionales y para la prueba chi cuadrado. En pandas se arma con crosstab. Revisá que cada celda tenga suficientes casos antes de comparar.

**Ejemplo:** Cuántas personas de cada ciudad prefieren cada medio de pago.

**Cuidado:** Observar una asociación en la tabla no prueba que una variable cause la otra.

**Clases:** [Clase 029 — Pandas: pivot tables y crosstab](../../classes/parte-0-prerrequisitos/029-pandas-pivot-tables-y-crosstab/README.md)

**Términos asociados:** [`crosstab`](c.md#t-crosstab) · [Tabla de contingencia](t.md#t-tabladecontingencia) · [χ²](simbolos.md#t-χ²) · [Confounder](c.md#t-confounder)

**Contenidos asociados:** `pivot` vs `pivot_table`; Parámetros: index, columns, values, aggfunc; `margins=True`: totales; `crosstab`: tabla de contingencia; `normalize` en crosstab; Pivot → heatmap

**Fuentes de la clase 029:**

- VanderPlas, **cap. 3** § 3.10.
- [pandas Pivot guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/reshaping.html)

<a id="t-contorno"></a>

## Contorno

Línea que une puntos de igual altura.

Une los puntos del plano donde una función vale lo mismo, como las curvas de nivel de un mapa topográfico. Permite representar una tercera variable sin recurrir a 3D y sin oclusión. Curvas juntas indican cambios rápidos. En matplotlib se usa contour para líneas y contourf para zonas rellenas. También sirve para ver trayectorias de optimización. Se puede rotular cada curva con clabel.

**Ejemplo:** Mostrar sobre las curvas de una función de costo el recorrido del descenso por gradiente.

**Cuidado:** La separación visual depende de los niveles elegidos; revisá sus valores.

**Clases:** [Clase 040 — Matplotlib: 3D plotting](../../classes/parte-0-prerrequisitos/040-matplotlib-3d-plotting/README.md)

**Términos asociados:** [Superficie](s.md#t-superficie) · [Malla (*mesh*)](m.md#t-mallamesh) · [Gradient descent (intuición)](g.md#t-gradientdescentintuicion) · [Oclusión](o.md#t-oclusion)

**Contenidos asociados:** `projection='3d'`; Scatter 3D con codificación por color; `plot_surface` para z = f(x, y); `plot_wireframe` y `contour3D`; `view_init`: rotar interactivo; Cuándo NO usar 3D

**Fuentes de la clase 040:**

- VanderPlas, **cap. 4** § 4.12.
- [matplotlib mplot3d tutorial](https://matplotlib.org/3.10.8/users/explain/toolkits/mplot3d.html)

<a id="t-contrafactual"></a>

## Contrafactual

Lo que habría pasado y no se puede observar.

Es lo que habría pasado si la misma unidad hubiera recibido otra opción, algo que no se puede observar. Es el problema central de la inferencia causal: el efecto compara lo ocurrido con ese mundo alternativo. Experimentos, grupos de control, difference-in-differences o controles sintéticos son formas de aproximarlo, generalmente en promedio y bajo ciertos supuestos. Preguntate siempre contra qué estás comparando.

**Cuidado:** El antes de una unidad no es automáticamente su contrafactual, porque otras cosas también cambian.

**Clases:** [Clase 190 — Uplift modeling, DiD (difference-in-differences)](../../classes/parte-3-estadistica-inferencial/190-uplift-modeling-did-difference-in-differences/README.md)

**Términos asociados:** [DiD](d.md#t-did) · [ATE](a.md#t-ate) · [Parallel trends](p.md#t-paralleltrends) · [Resultado (`Y`)](r.md#t-resultadoy)

**Fuentes de la clase 190:**

- Angrist & Pischke (2009), *Mostly Harmless Econometrics*, cap. 5 (DiD).
- Künzel, Sekhon, Bickel & Yu (2019), *Metalearners for estimating heterogeneous treatment effects using ML*, PNAS.
- Abadie, Diamond & Hainmueller (2010), *Synthetic Control Methods*, JASA.
- Callaway & Sant'Anna (2021), *Difference-in-Differences with Multiple Time Periods*, J. of Econometrics.
- Gutierrez & Gerardy (2017), *Causal Inference and Uplift Modeling*, JMLR Workshop.
- [econml](https://econml.azurewebsites.net/), [causalml](https://github.com/uber/causalml) (Uber), [pysyncon](https://github.com/sdfordham/pysyncon), [SparseSC](https://github.com/microsoft/SparseSC).

<a id="t-contraste"></a>

## Contraste

Cuánto más lejos está el punto más lejano que el más cercano, en proporción.

El contraste de distancias mide cuánto más lejos está el punto más lejano que el más cercano, en relación con este último. Sirve para diagnosticar si la noción de vecindad todavía distingue algo. Si es alto, hay vecinos claramente próximos; si se acerca a cero, todos quedan casi a la misma distancia y los métodos de cercanía se vuelven poco informativos. Calculalo en tus datos al probar distintas cantidades de columnas o métricas.

**Ejemplo:** Si el más cercano está a 2 y el más lejano a 10, el contraste es 4.

**Cuidado:** Un contraste alto no garantiza que los vecinos compartan la etiqueta que te interesa.

**Clases:** [Clase 091 — La maldición de la dimensionalidad](../../classes/parte-1-machine-learning-clasico/091-maldicion-de-la-dimensionalidad/README.md)

**Términos asociados:** [Concentración de la medida](c.md#t-concentraciondelamedida) · [Vecino más cercano](v.md#t-vecinomascercano) · [Distancia euclidiana](d.md#t-distanciaeuclidiana) · [Maldición de la dimensionalidad](m.md#t-maldiciondeladimensionalidad)

**Contenidos asociados:** Intuición geométrica: hipercubo y volumen del borde; Sparsity exponencial; Concentración de la medida; Distancia euclidiana pierde sentido; Hubness; Manifold hypothesis; Implicaciones prácticas para ML

**Fuentes de la clase 091:**

- Géron, **cap. 8** § *The Curse of Dimensionality* y § *Main Approaches for Dimensionality Reduction*.
- Bellman, R. (1961). *Adaptive Control Processes: A Guided Tour* — origen del término.
- Beyer, K. et al. (1999). *When Is "Nearest Neighbor" Meaningful?* — paper clásico sobre concentración de distancias.
- Radovanović, M. (2010). *Hubs in space: Popular nearest neighbors in high-dimensional data* — fenómeno de hubness.
- [scikit-learn — Manifold learning](https://scikit-learn.org/1.8/modules/manifold.html)

<a id="t-contratodelaapi"></a>

## Contrato de la API

Qué campos, tipos y rangos acepta el servicio.

Es el acuerdo sobre qué se puede enviar a un servicio y qué devuelve: campos, tipos, rangos y errores. Permite que otros equipos lo consuman sin conocer el modelo y evita que entradas imposibles lleguen a predecir. En FastAPI se expresa con esquemas de Pydantic y se documenta solo. Probalo en CI con casos válidos e inválidos y versioná los cambios incompatibles.

**Ejemplo:** Una entrada válida responde 200 y una inválida 422.

**Clases:** [Clase 229 — Capstone 1: problema tabular end-to-end (EDA, modelo, API, dashboard)](../../classes/parte-8-capstones/229-capstone-1-problema-tabular-end-to-end-eda-modelo-api-dashboard/README.md)

**Términos asociados:** [Esquema](e.md#t-esquema) · [422](simbolos.md#t-422) · [Schema evolution](s.md#t-schemaevolution) · [Endpoint](e.md#t-endpoint)

**Contenidos asociados:** EDA; Feature engineering; Modelo + tuning; Tracking + Model Card; API FastAPI; Dashboard + CI

**Fuentes de la clase 229:**

- Huyen, C. *Designing Machine Learning Systems* (O'Reilly, 2022) — caps. 4 (Training Data), 5 (Feature Engineering), 7 (Model Deployment).
- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow*, 3ª ed. (O'Reilly, 2022) — caps. 2-3, el end-to-end project canónico.
- [MLflow Tracking](https://mlflow.org/docs/2.19.0/tracking.html) — runs, params, metrics, artifacts.
- [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) — Pydantic v2 + OpenAPI auto.
- [Streamlit docs](https://docs.streamlit.io/) — `cache_resource`, `cache_data`, layout.
- Mitchell, M. et al. [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993) (FAT* 2019) — el template oficial.

<a id="t-controlayvarianteb"></a>

## Control (A) y variante (B)

Los dos grupos asignados al azar.

Son los dos grupos de un experimento asignados al azar: el control recibe lo actual y la variante, el cambio que querés evaluar. La aleatorización equilibra en promedio las características, observadas o no, de modo que una diferencia puede atribuirse al cambio. Definí de antemano la unidad de asignación, la métrica principal y la duración del experimento. Sin eso, el análisis posterior no lo arregla.

**Cuidado:** Si un grupo influye en el otro o el reparto falla, la comparación deja de ser confiable.

**Clases:** [Clase 185 — A/B testing: tamaño de muestra, poder estadístico](../../classes/parte-3-estadistica-inferencial/185-a-b-testing-tamano-de-muestra-poder-estadistico/README.md)

**Términos asociados:** [α](simbolos.md#t-α) · [MDE](m.md#t-mde) · [SRM](s.md#t-srm) · [Poder (`1 − β`)](p.md#t-poder1)

**Fuentes de la clase 185:**

- Bruce & Bruce, **cap. 3** — *A/B Testing*.
- Kohavi, R., Tang, D. & Xu, Y. (2020), *Trustworthy Online Controlled Experiments*, Cambridge University Press — la biblia industrial.
- Deng, A. et al. (2013), *Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data*, WSDM (CUPED original).
- Howard, Ramdas, McAuliffe & Sekhon (2021), *Time-Uniform, Nonparametric, Nonasymptotic Confidence Sequences*, Annals of Statistics.
- [`statsmodels.stats.power`](https://www.statsmodels.org/v0.14.6/stats.html#power-and-sample-size-calculations).
- [confseq](https://github.com/gostevehoward/confseq) — always-valid CIs.

<a id="t-controlsintetico"></a>

## Control sintético

Promedio ponderado de donantes que imita a la tratada antes del cambio.

Resuelve la evaluación de una intervención sobre una sola unidad, cuando elegir a ojo la más parecida permitiría escoger la respuesta deseada. Busca pesos para varias unidades sin intervención de modo que su promedio reproduzca la trayectoria de la tratada antes del cambio. Esa mezcla, proyectada hacia adelante, hace de contrafactual, y la brecha posterior es el efecto estimado. Usalo con una o pocas unidades tratadas y un historial largo; con muchas unidades, DiD suele ser más directo.

**Cuidado:** Si el ajuste previo es malo, no interpretes la brecha posterior.

**Clases:** [Clase 191 — Synthetic Control Method dedicado (pysyncon, SparseSC)](../../classes/parte-3-estadistica-inferencial/191-synthetic-control-method-pysyncon/README.md)

**Términos asociados:** [Donantes](d.md#t-donantes) · [Combinación convexa](c.md#t-combinacionconvexa) · [RMSPE](r.md#t-rmspe) · [Placebo](p.md#t-placebo) · [DiD](d.md#t-did)

**Fuentes de la clase 191:**

- Abadie, Diamond & Hainmueller (2010), *Synthetic Control Methods for Comparative Case Studies*, JASA.
- Doudchenko & Imbens (2016), *Balancing, Regression, Difference-in-Differences and Synthetic Control Methods*.
- Arkhangelsky et al. (2021), *Synthetic Difference-in-Differences*, AER.
- [pysyncon](https://github.com/sdfordham/pysyncon).
- [SparseSC (Microsoft)](https://github.com/microsoft/SparseSC).
- Google CausalImpact (R / Python ports).

<a id="t-controlnet"></a>

## ControlNet

Rama que agrega una guía espacial.

Es una rama adicional que se acopla a un modelo de difusión para guiarlo con una imagen de referencia espacial: bordes, pose, profundidad o segmentación. El texto describe qué querés y ControlNet fija dónde va cada cosa. Conserva el modelo base congelado y entrena una copia que le inyecta correcciones. Usalo cuando la composición importa; para ajustar el estilo suele alcanzar un LoRA.

**Cuidado:** El tipo de control y el modelo base tienen que ser compatibles, y una escala baja hace que casi no se note.

**Clases:** [Clase 160 — Stable Diffusion XL + ControlNet en profundidad](../../classes/parte-2-deep-learning/160-stable-diffusion-xl-controlnet/README.md)

**Términos asociados:** [U-Net](u.md#t-unet) · [Text encoder](t.md#t-textencoder) · [`guidance_scale`](g.md#t-guidancescale) · [CFG](c.md#t-cfg)

**Fuentes de la clase 160:**

- Podell et al. (2023), *SDXL*.
- Zhang et al. (2023), *ControlNet*, ICCV.
- [diffusers docs](https://huggingface.co/docs/diffusers).
- [Flux (Black Forest Labs)](https://blackforestlabs.ai/).
- [CivitAI](https://civitai.com/) — comunidad LoRA/checkpoints.

<a id="t-conv1d"></a>

## Conv1D

Un filtro que se desliza a lo largo de la secuencia.

Es una convolución a lo largo de un solo eje: un filtro de ancho fijo se desliza por la secuencia y combina posiciones vecinas con todas sus características. Detecta patrones locales y, a diferencia de una red recurrente, puede calcular muchas posiciones en paralelo. Apiladas y con dilataciones cubren contextos largos. Sirve para series, audio y texto. Revisá el modo de padding según si podés mirar el futuro.

**Cuidado:** Con padding same, la salida en un paso usa entradas posteriores; para forecasting usá causal.

**Clases:** [Clase 138 — 1D CNNs y WaveNet](../../classes/parte-2-deep-learning/138-1d-cnns-y-wavenet/README.md)

**Términos asociados:** [Causal](c.md#t-causal) · [Dilatación (`d`)](d.md#t-dilataciond) · [Filtro (kernel)](f.md#t-filtrokernel) · [Campo receptivo](c.md#t-camporeceptivo)

**Fuentes de la clase 138:**

- Géron, **cap. 15** — *Using 1D Convolutional Layers* + *WaveNet*.
- van den Oord et al. (2016), *WaveNet*.
- Bai et al. (2018), *An Empirical Evaluation of Generic Convolutional and Recurrent Networks for Sequence Modeling*.

<a id="t-conventionalcommits"></a>

## Conventional Commits

Convención que prescribe `tipo(scope): descripción`. Tipos: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `perf`, `style`. Beneficio: changelogs y semver automáticos.

Cuando los mensajes son libres, la historia se vuelve difícil de leer y de automatizar. Esta convención pide empezar con un tipo, opcionalmente un alcance, y una descripción breve. Así se distingue de un vistazo una función nueva de una corrección o un cambio de documentación, y existen herramientas que usan eso para armar changelogs y decidir versiones. Conviene en proyectos colaborativos o con publicaciones periódicas. Exige acuerdo del equipo, porque git no la impone.

**Ejemplo:** `fix(carga): manejar archivos vacíos` indica una corrección en la parte de carga de datos.

**Cuidado:** Etiquetar todo como `chore` y perder la información que la convención buscaba aportar.

**Clases:** [Clase 003 — Git y GitHub para data scientists](../../classes/parte-0-prerrequisitos/003-git-y-github-para-data-scientists/README.md)

**Términos asociados:** [Commit](c.md#t-commit) · [Repositorio (repo)](r.md#t-repositoriorepo)

**Contenidos asociados:** Modelo de git: working tree → staging → repo → remote; Commits atómicos + mensajes convencionales; Branches y merge vs rebase; `.gitignore` para data science; Conflictos: anatomía y resolución; Pull Requests + review en GitHub; `git reflog` — la red de seguridad

**Fuentes de la clase 003:**

- [Pro Git book](https://git-scm.com/book) — cap. 2 *Git Basics*, cap. 3 *Branching*.
- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub CLI manual](https://cli.github.com/manual/)

<a id="t-cookiecutter"></a>

## Cookiecutter

Generador de proyectos a partir de plantillas. Tomas una plantilla (URL de un repo), respondes 3-5 preguntas y obtienes un proyecto con estructura pre-armada. Característica: genera la estructura inicial — la plantilla no sabe ni le importa el contenido futuro del proyecto.

Evita crear a mano, una y otra vez, las mismas carpetas y archivos iniciales. Toma una plantilla, te hace preguntas como el nombre del proyecto y genera una copia con esas respuestas aplicadas en nombres y contenidos. Es útil cuando un equipo quiere que todos los proyectos arranquen igual. La generación ocurre al comienzo: si luego cambia la plantilla, tu proyecto no se actualiza solo. Revisá de dónde viene antes de usarla, porque puede ejecutar código.

**Ejemplo:** Generás un proyecto nuevo y ya aparece con carpetas para datos, código y reportes.

**Cuidado:** Conservar carpetas vacías que nunca vas a usar solo porque la plantilla las creó.

**Clases:** [Clase 004 — Estructura reproducible de proyecto (cookiecutter-data-science)](../../classes/parte-0-prerrequisitos/004-estructura-reproducible-de-proyecto-cookiecutter-data-science/README.md)

**Términos asociados:** [CCDS (cookiecutter-data-science)](c.md#t-ccdscookiecutterdatascience) · [`pyproject.toml`](p.md#t-pyprojecttoml) · [Reproducible](r.md#t-reproducible)

**Contenidos asociados:** Estructura CCDS v2; `data/raw` es sagrado; `notebooks/` vs `src/`; `pyproject.toml` como fuente de verdad de deps; `Makefile` como interfaz; Olores típicos

**Fuentes de la clase 004:**

- [cookiecutter-data-science v2 docs](https://cookiecutter-data-science.drivendata.org/)
- Sculley et al., [*Hidden Technical Debt in ML Systems*](https://papers.nips.cc/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html) (NeurIPS 2015).
- [Palmer Penguins dataset](https://github.com/allisonhorst/palmerpenguins)
- [pytest docs](https://docs.pytest.org/)

<a id="t-coordenadasgeograficaslatlng"></a>

## Coordenadas geográficas (lat, lng)

**Latitud** (-90 a 90): N/S del ecuador. **Longitud** (-180 a 180): E/W de Greenwich. Convención y orden varía: folium `[lat, lng]`, GeoJSON `[lng, lat]` — fuente clásica de bugs.

Permiten ubicar cualquier punto de la Tierra con dos números. La latitud mide cuánto al norte o al sur del ecuador está, y la longitud cuánto al este o al oeste de Greenwich. Son el insumo básico de cualquier mapa de puntos. El problema práctico es que las herramientas no coinciden en el orden: folium espera primero latitud y GeoJSON escribe primero longitud. Antes de graficar, revisá los nombres de las columnas y verificá con un lugar conocido que caiga donde corresponde.

**Ejemplo:** En folium se escribe `location=[lat, lng]`; en GeoJSON el par va como `[lng, lat]`.

**Cuidado:** Si los puntos aparecen en el mar o en otro continente, una causa frecuente es que estén invertidos.

**Clases:** [Clase 042 — Visualización geográfica (Plotly / folium)](../../classes/parte-0-prerrequisitos/042-visualizacion-geografica-plotly-folium/README.md)

**Términos asociados:** [Latitud](l.md#t-latitud) · [Longitud](l.md#t-longitud) · [GeoJSON](g.md#t-geojson) · [folium](f.md#t-folium)

**Contenidos asociados:** Sistemas de coordenadas: lat/lng; folium: mapa + markers + popups; folium choropleth con GeoJSON; plotly choropleth y scatter_geo; Tile providers (OSM, CartoDB); Cuándo geopandas

**Fuentes de la clase 042:**

- [folium docs](https://python-visualization.github.io/folium/)
- [plotly choropleth docs](https://plotly.com/python/choropleth-maps/)
- [Natural Earth GeoJSON](https://datahub.io/core/geo-countries)

<a id="t-copia"></a>

## Copia

Datos nuevos e independientes.

Garantiza independencia: podés modificarla sin afectar el origen. Cuesta memoria y tiempo proporcionales al tamaño, así que conviene hacerla cuando de verdad necesitás conservar ambos. En NumPy se pide con `copy()`, y las máscaras y el indexado con listas ya devuelven una. En colecciones de Python, la copia común es superficial y comparte los objetos anidados. Preguntate primero si vas a escribir.

**Ejemplo:** `b = a.copy()` permite limpiar `b` dejando `a` intacto.

**Cuidado:** Escribir `b = a` no copia nada.

**Clases:** [Clase 018 — NumPy: boolean masks y fancy indexing](../../classes/parte-0-prerrequisitos/018-numpy-boolean-masks-y-fancy-indexing/README.md)

**Términos asociados:** [Vista](v.md#t-vista) · [Vista (view) vs copia (copy)](v.md#t-vistaviewvscopiacopy) · [Mutable](m.md#t-mutable)

**Contenidos asociados:** Comparaciones elementwise → arrays bool; `np.count_nonzero`, `np.sum` sobre bool; Combinar máscaras con `&`, `|`, `~`; Fancy indexing con array de índices; Vista vs copia; `np.where(cond)` (sin alternativas)

**Fuentes de la clase 018:**

- VanderPlas, **cap. 2** §§ 2.6, 2.7.
- [NumPy indexing user guide](https://numpy.org/doc/2.4/user/basics.indexing.html)

<a id="t-core"></a>

## Core

Punto en zona densa; puede extender el grupo.

Un punto core es el que está en una zona suficientemente poblada: reúne la cantidad mínima de puntos dentro de su radio. Es capaz de extender el grupo, porque sus vecinos se suman y, si también son core, aportan los suyos. Gracias a esto DBSCAN sigue la forma de las zonas densas sin suponer círculos. Si casi ningún punto resulta core, probablemente el radio sea chico o el mínimo muy exigente.

**Cuidado:** La condición depende de la métrica y de la escala usadas.

**Clases:** [Clase 096 — DBSCAN](../../classes/parte-1-machine-learning-clasico/096-dbscan/README.md)

**Términos asociados:** [Core point](c.md#t-corepoint) · [Border](b.md#t-border) · [`eps`](e.md#t-eps) · [DBSCAN](d.md#t-dbscan)

**Contenidos asociados:** Intuición de densidad vs centroides; Hiperparámetros `eps` y `min_samples`; Core / border / noise points; k-distance plot para elegir `eps`; Etiqueta `-1` y detección de outliers; Limitaciones: densidad uniforme, curse of dimensionality; HDBSCAN como evolución

**Fuentes de la clase 096:**

- Géron, **cap. 9** § "DBSCAN".
- [scikit-learn DBSCAN user guide](https://scikit-learn.org/1.8/modules/clustering.html#dbscan)
- [HDBSCAN docs](https://hdbscan.readthedocs.io/) (scikit-learn ya incluye `sklearn.cluster.HDBSCAN`)
- Ester et al. (1996), *A Density-Based Algorithm for Discovering Clusters in Large Spatial Databases with Noise* — paper original.

<a id="t-corepoint"></a>

## Core point

Punto con al menos `min_samples` vecinos dentro de `eps`. Es el "núcleo" desde el cual crece el cluster.

Un core point es un punto en una zona densa: tiene al menos min_samples puntos, contándose a sí mismo, dentro de su radio eps. Es desde donde DBSCAN hace crecer los grupos: todo lo que cae en su vecindad se incorpora, y si alguno de esos también es central, la expansión continúa. Identificarlos ayuda a distinguir el interior sólido de un cluster de su borde. En scikit-learn sus índices están en core_sample_indices_.

**Cuidado:** Ser core depende por completo de eps y min_samples; no es una propiedad fija del dato.

**Clases:** [Clase 096 — DBSCAN](../../classes/parte-1-machine-learning-clasico/096-dbscan/README.md)

**Términos asociados:** [Border point](b.md#t-borderpoint) · [Noise point (outlier)](n.md#t-noisepointoutlier) · [Density-reachable](d.md#t-densityreachable) · [`min_samples`](m.md#t-minsamples)

**Contenidos asociados:** Intuición de densidad vs centroides; Hiperparámetros `eps` y `min_samples`; Core / border / noise points; k-distance plot para elegir `eps`; Etiqueta `-1` y detección de outliers; Limitaciones: densidad uniforme, curse of dimensionality; HDBSCAN como evolución

**Fuentes de la clase 096:**

- Géron, **cap. 9** § "DBSCAN".
- [scikit-learn DBSCAN user guide](https://scikit-learn.org/1.8/modules/clustering.html#dbscan)
- [HDBSCAN docs](https://hdbscan.readthedocs.io/) (scikit-learn ya incluye `sklearn.cluster.HDBSCAN`)
- Ester et al. (1996), *A Density-Based Algorithm for Discovering Clusters in Large Spatial Databases with Noise* — paper original.

<a id="t-coroutine"></a>

## Coroutine

Función definida con `async def`, que puede pausarse y seguir después.

Es una función que puede suspenderse mientras espera y retomar después donde quedó. Se define con `async def`; llamarla no ejecuta su cuerpo, solo crea un objeto que hay que esperar con `await` o programar en el event loop. Sirve para tener muchas esperas de red en curso con un solo hilo. Usalas cuando el trabajo está dominado por I/O. Para cálculo intensivo no aceleran nada.

**Ejemplo:** `async def traer(c, url): return await c.get(url)`

**Cuidado:** Olvidar el `await` deja la operación sin ejecutar y produce una advertencia.

**Clases:** [Clase 049 — async / httpx / aiohttp para data scientists](../../classes/parte-0-prerrequisitos/049-async-httpx-aiohttp-para-data-scientists/README.md)

**Términos asociados:** [`await`](a.md#t-await) · [Event loop](e.md#t-eventloop) · [Concurrencia](c.md#t-concurrencia) · [I/O](i.md#t-io)

**Fuentes de la clase 049:**

- [httpx docs](https://www.python-httpx.org/)
- [asyncio docs](https://docs.python.org/3.12/library/asyncio.html)
- [aiohttp docs](https://docs.aiohttp.org/)
- Beazley, D. *Python Concurrency from the Ground Up* (PyCon 2015).
- [tenacity](https://tenacity.readthedocs.io/) para retries.

<a id="t-correlacion"></a>

## Correlación `ρ`

Cuánto se parecen entre sí las respuestas de dos modelos.

En ensambles, la correlación rho indica cuánto se parecen las respuestas o errores de dos modelos. Importa porque determina cuánto puede ayudar promediar: si están muy correlacionados, fallan juntos y la varianza del promedio baja poco aunque agregues muchos. Random Forest la reduce sorteando filas y columnas. Revisala cuando sumar modelos ya no mejore, y buscá más variedad en datos, columnas o algoritmos sin deteriorar demasiado a cada integrante.

**Cuidado:** La correlación entre modelos no es lo mismo que la correlación entre columnas del dataset.

**Clases:** [Clase 084 — Bagging y pasting](../../classes/parte-1-machine-learning-clasico/084-bagging-y-pasting/README.md) · [Clase 085 — Random Forests y Extra Trees](../../classes/parte-1-machine-learning-clasico/085-random-forests-y-extra-trees/README.md)

**Términos asociados:** [Diversidad](d.md#t-diversidad) · [`max_features`](m.md#t-maxfeatures) · [Random Forest](r.md#t-randomforest) · [Ensemble](e.md#t-ensemble)

**Contenidos asociados:** Bagging (bootstrap aggregating); Pasting; `BaggingClassifier` API; OOB evaluation; Random patches; Random subspaces; Paralelización con `n_jobs=-1`

**Fuentes de la clase 084:**

- Géron, *Hands-On ML*, **cap. 7** § "Bagging and Pasting", "Out-of-Bag Evaluation", "Random Patches and Random Subspaces".
- [sklearn `BaggingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.BaggingClassifier.html)
- [sklearn user guide — Bagging](https://scikit-learn.org/1.8/modules/ensemble.html#bagging)
- Breiman, L. (1996). *Bagging predictors*. Machine Learning, 24(2).

<a id="t-correlacionada"></a>

## Correlacionada

Subquery que usa columnas de la consulta de afuera.

Describe a una subconsulta que no puede ejecutarse sola porque usa columnas de la consulta que la contiene. Eso permite expresar condiciones propias de cada fila, como si existe alguna orden de este cliente. El motor la evalúa conceptualmente por cada fila externa, aunque puede optimizarla. Usala cuando la lógica fila a fila sea la forma más clara, en particular con `EXISTS` o `NOT EXISTS`. Una prueba rápida para reconocerla: si copiás solo la parte interna y falla, probablemente esté correlacionada.

**Ejemplo:** `SELECT * FROM clientes c WHERE EXISTS (SELECT 1 FROM ordenes o WHERE o.cliente_id = c.id)`

**Cuidado:** Sin índices adecuados puede volverse lenta.

**Clases:** [Clase 044 — SQL avanzado: CTEs, window functions, subqueries correlacionadas](../../classes/parte-0-prerrequisitos/044-sql-avanzado-ctes-window-functions-subqueries-correlacionadas/README.md)

**Términos asociados:** [Subquery correlacionada](s.md#t-subquerycorrelacionada) · [Subquery](s.md#t-subquery)

**Contenidos asociados:** CTEs: `WITH name AS (...)`; Múltiples CTEs encadenadas; Recursive CTEs; Window functions: `OVER (PARTITION BY ... ORDER BY ...)`; `ROW_NUMBER`, `RANK`, `DENSE_RANK`; `LAG`, `LEAD`: comparar con fila anterior/siguiente; Subqueries correlacionadas

**Fuentes de la clase 044:**

- Tanimura, *SQL for Data Scientists*, caps. 4-5.
- [PostgreSQL window functions tutorial](https://www.postgresql.org/docs/current/tutorial-window.html)
- [Modern SQL — CTEs](https://modern-sql.com/feature/with)

<a id="t-corrupcion"></a>

## Corrupción

Daño agregado a propósito a la entrada.

Es el daño que se agrega a propósito a la entrada, como ruido o píxeles borrados, mientras se le pide a la red recuperar el original limpio. Así se impide que aprenda la copia trivial y se la fuerza a captar relaciones entre las variables. Es la base del denoising autoencoder. Usala cuando querés representaciones robustas o limpiar señales; el tipo de daño conviene que se parezca al que esperás encontrar.

**Cuidado:** El objetivo de la pérdida es la entrada limpia, no la dañada.

**Clases:** [Clase 156 — Autoencoders: undercomplete, stacked, denoising, sparse](../../classes/parte-2-deep-learning/156-autoencoders-undercomplete-stacked-denoising-sparse/README.md)

**Términos asociados:** [Código o latente](c.md#t-codigoolatente) · [Error de reconstrucción](e.md#t-errordereconstruccion) · [Proceso forward](p.md#t-procesoforward)

**Fuentes de la clase 156:**

- Géron, **cap. 17** — *Autoencoders*.
- Vincent et al. (2008), *Extracting and Composing Robust Features with Denoising Autoencoders*.
- He et al. (2022), *Masked Autoencoders Are Scalable Vision Learners (MAE)*, CVPR.

<a id="t-coseno"></a>

## Coseno

Parecido entre dos vectores según su ángulo.

Mide el parecido entre dos vectores según el ángulo que forman: es su producto punto dividido por el producto de sus longitudes. Como ignora la magnitud, un texto largo y uno corto con las mismas proporciones se consideran similares. Es común en recomendadores y búsqueda por texto. Si los vectores ya tienen norma uno, equivale al producto punto, lo que permite cálculos muy rápidos.

**Ejemplo:** Con columnas binarias, es usuarios en común sobre la raíz del producto de usuarios de cada ítem.

**Cuidado:** Con muy pocas coincidencias puede dar valores altos poco confiables.

**Clases:** [Clase 218 — Content-based filtering](../../classes/parte-6-sistemas-de-recomendacion/218-content-based-filtering/README.md)

**Términos asociados:** [Similitud coseno](s.md#t-similitudcoseno) · [Similitud](s.md#t-similitud) · [Norma](n.md#t-norma) · [Producto punto](p.md#t-productopunto) · [TF-IDF](t.md#t-tfidf)

**Contenidos asociados:** TF-IDF + cosine similarity; One-hot vs multi-hot features categóricas; User profile como media ponderada; Embeddings semánticos (sentence-transformers); FAISS para top-N rápido; Hybrid con CF (Clase 219)

**Fuentes de la clase 218:**

- Aggarwal, C. *Recommender Systems: The Textbook* (Springer, 2016), **cap. 4** — *Content-Based Recommender Systems*.
- [sklearn TfidfVectorizer](https://scikit-learn.org/1.8/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html).
- [`sentence-transformers`](https://www.sbert.net/) — modelo pre-entrenados.
- [FAISS](https://github.com/facebookresearch/faiss) — similarity search.
- Carbonell & Goldstein, *The Use of MMR, Diversity-Based Reranking for Reordering Documents* (1998) — para combatir filter bubble.

<a id="t-cosinesimilarity"></a>

## Cosine similarity

Parecido entre las direcciones de dos vectores.

Mide cuánto apuntan dos vectores en la misma dirección, sin importar su longitud: es el producto punto dividido por el producto de las normas. Va de menos uno a uno. Se usa para comparar embeddings en búsqueda semántica y modelos como CLIP. Si normalizás los vectores a norma uno, coincide con el producto punto, que es barato de calcular a gran escala.

**Ejemplo:** Dos vectores con igual dirección tienen similitud uno aunque uno sea más largo.

**Cuidado:** El valor no es una probabilidad y los umbrales dependen del modelo.

**Clases:** [Clase 146 — CLIP, SigLIP: multimodal embeddings (visión + texto)](../../classes/parte-2-deep-learning/146-clip-siglip-multimodal-embeddings/README.md)

**Términos asociados:** [Similitud coseno](s.md#t-similitudcoseno) · [Coseno](c.md#t-coseno) · [Norma de un vector](n.md#t-normadeunvector) · [Embedding multimodal](e.md#t-embeddingmultimodal)

**Fuentes de la clase 146:**

- Radford et al. (2021), *CLIP*, ICML.
- Zhai et al. (2023), *Sigmoid Loss for Language Image Pre-Training (SigLIP)*, ICCV.
- [OpenCLIP](https://github.com/mlfoundations/open_clip).
- [LAION-5B](https://laion.ai/) — dataset abierto.

<a id="t-costomse"></a>

## Costo (MSE)

Promedio de los errores al cuadrado: cuanto más bajo, mejor.

Es el número que el entrenamiento de una regresión intenta bajar: el promedio de los errores elevados al cuadrado. Calcularlo en cada iteración te permite ver si el algoritmo avanza, se estanca o diverge. Usalo cuando los errores grandes deben pesar más. Un costo bajo en entrenamiento no garantiza buenas predicciones nuevas, así que seguí también el de validación, en la misma escala del objetivo.

**Clases:** [Clase 070 — Gradient Descent: batch, stochastic, mini-batch](../../classes/parte-1-machine-learning-clasico/070-gradient-descent-batch-stochastic-mini-batch/README.md)

**Términos asociados:** [MSE](m.md#t-mse) · [MSE (Mean Squared Error)](m.md#t-msemeansquarederror) · [Gradiente `∇MSE(θ)`](g.md#t-gradientemse) · [Error de validación](e.md#t-errordevalidacion)

**Contenidos asociados:** Gradiente de la MSE y regla de update `θ := θ - η·∇`; Batch GD: usa todo el dataset por step; Stochastic GD: 1 muestra por step; Mini-batch GD: lotes de 32–256; Learning rate `η` y learning schedule; Feature scaling como prerrequisito; `SGDRegressor` de sklearn

**Fuentes de la clase 070:**

- Géron, **cap. 4** — *Training Models*, sección "Gradient Descent".
- [scikit-learn — `SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html)
- [scikit-learn — Stochastic Gradient Descent user guide](https://scikit-learn.org/1.8/modules/sgd.html)
- [Sebastian Ruder — *An overview of gradient descent optimization algorithms*](https://www.ruder.io/optimizing-gradient-descent/)

<a id="t-covariableprevia"></a>

## Covariable previa

Algo medido **antes** del experimento, como el gasto del mes anterior.

Es una variable medida antes del experimento, como el gasto del mes anterior. Como el tratamiento no pudo modificarla, puede usarse para explicar parte de la variación entre usuarios y así estimar el efecto con más precisión. Elegí una muy correlacionada con la métrica, disponible para la mayoría de las unidades, y definila de antemano. Es el insumo principal de la técnica CUPED.

**Cuidado:** Usar algo medido después de la asignación puede sesgar el efecto; contemplá además a los usuarios sin historial.

**Clases:** [Clase 186 — CUPED, sequential testing, always-valid p-values](../../classes/parte-3-estadistica-inferencial/186-cuped-sequential-testing-always-valid-p-values/README.md)

**Términos asociados:** [CUPED](c.md#t-cuped) · [MDE](m.md#t-mde) · [Suma de cuadrados dentro](s.md#t-sumadecuadradosdentro)

**Fuentes de la clase 186:**

- Deng, Xu, Kohavi & Walker (2013), *Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data*, WSDM.
- Howard, Ramdas, McAuliffe & Sekhon (2021), *Time-uniform, nonparametric, nonasymptotic confidence sequences*, Annals of Statistics.
- Kohavi, Tang & Xu (2020), *Trustworthy Online Controlled Experiments*, Cambridge.
- [confseq](https://github.com/gostevehoward/confseq).

<a id="t-covarianza"></a>

## Covarianza

Tamaño, estiramiento e inclinación de una componente.

La covarianza de un componente describe su tamaño, cuánto se estira en cada dirección y cómo se inclina. Gracias a ella una mezcla gaussiana puede representar grupos elípticos y no solo redondos. En scikit-learn, covariance_type permite elegir entre full, tied, diag y spherical, desde formas libres hasta muy restringidas. Usá opciones más simples cuando haya pocos datos o muchas columnas, y compará con BIC.

**Cuidado:** Una covarianza libre en alta dimensión requiere muchos parámetros y puede volverse singular; reg_covar ayuda.

**Clases:** [Clase 098 — Gaussian Mixture Models](../../classes/parte-1-machine-learning-clasico/098-gaussian-mixture-models/README.md)

**Términos asociados:** [Componente](c.md#t-componente) · [Peso (`π`)](p.md#t-peso) · [BIC / AIC](b.md#t-bicaic) · [Desvío estándar](d.md#t-desvioestandar)

**Fuentes de la clase 098:**

- Géron, *Hands-On ML* (3ª ed.), cap. 9 § "Gaussian Mixtures".
- scikit-learn — [Gaussian Mixture Models](https://scikit-learn.org/1.8/modules/mixture.html).
- scikit-learn — [`GaussianMixture`](https://scikit-learn.org/1.8/modules/generated/sklearn.mixture.GaussianMixture.html) y [`BayesianGaussianMixture`](https://scikit-learn.org/1.8/modules/generated/sklearn.mixture.BayesianGaussianMixture.html).
- Bishop, *Pattern Recognition and Machine Learning*, cap. 9 (EM y mixtures).

<a id="t-crispdm"></a>

## CRISP-DM

Un mapa de seis fases para proyectos de datos.

Da un orden compartido a proyectos de datos que, sin guía, saltan directo al algoritmo. Propone seis fases: comprensión del negocio, comprensión de los datos, preparación, modelado, evaluación y despliegue, con idas y vueltas entre ellas. Usalo como mapa para planificar, definir entregables y comunicar avance a gente no técnica. No prescribe herramientas ni detalla la operación continua de modelos, que conviene complementar con prácticas de MLOps.

**Clases:** [Clase 061 — CRISP-DM como framework metodológico](../../classes/parte-1-machine-learning-clasico/061-crisp-dm-como-framework-metodologico/README.md)

**Términos asociados:** [Business Understanding](b.md#t-businessunderstanding) · [Iteración](i.md#t-iteracion) · [Entregable](e.md#t-entregable) · [Deployment](d.md#t-deployment)

**Contenidos asociados:** Business Understanding; Data Understanding; Data Preparation; Modeling; Evaluation; Deployment; Iteración + comparación TDSP / ML lifecycle

**Fuentes de la clase 061:**

- [CRISP-DM 1.0 step-by-step data mining guide](https://www.kde.cs.uni-kassel.de/wp-content/uploads/lehre/ws2012-13/kdd/files/CRISPWP-0800.pdf)
- Géron, **cap. 2** *End-to-End Machine Learning Project*.
- [Microsoft Team Data Science Process (TDSP)](https://learn.microsoft.com/en-us/azure/architecture/data-science-process/overview)
- [Google ML Lifecycle / MLOps levels](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)

<a id="t-criteriodeexitodenegocio"></a>

## Criterio de éxito de negocio

Qué tiene que lograr la solución para la organización.

Expresa en el idioma de la organización qué debe lograrse para que el proyecto valga la pena, por ejemplo reducir bajas de clientes o ahorrar horas de revisión. Acordalo al inicio, con un indicador, un valor objetivo y una forma de medirlo. Sirve para priorizar, elegir métricas técnicas coherentes y decidir si se despliega. Si nadie puede definirlo, conviene aclarar el problema antes de seguir.

**Clases:** [Clase 061 — CRISP-DM como framework metodológico](../../classes/parte-1-machine-learning-clasico/061-crisp-dm-como-framework-metodologico/README.md)

**Términos asociados:** [Business success criteria](b.md#t-businesssuccesscriteria) · [Métrica técnica](m.md#t-metricatecnica) · [Business Understanding](b.md#t-businessunderstanding)

**Contenidos asociados:** Business Understanding; Data Understanding; Data Preparation; Modeling; Evaluation; Deployment; Iteración + comparación TDSP / ML lifecycle

**Fuentes de la clase 061:**

- [CRISP-DM 1.0 step-by-step data mining guide](https://www.kde.cs.uni-kassel.de/wp-content/uploads/lehre/ws2012-13/kdd/files/CRISPWP-0800.pdf)
- Géron, **cap. 2** *End-to-End Machine Learning Project*.
- [Microsoft Team Data Science Process (TDSP)](https://learn.microsoft.com/en-us/azure/architecture/data-science-process/overview)
- [Google ML Lifecycle / MLOps levels](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)

<a id="t-criterion"></a>

## `criterion`

Hiperparámetro de sklearn: `'gini'` (default), `'entropy'` o `'log_loss'` (las dos últimas son equivalentes). Define la función de impureza que minimiza CART al elegir splits.

Es el hiperparámetro de los árboles de scikit-learn que define con qué función se juzga la calidad de cada corte. En clasificación podés elegir gini, que es el valor por defecto, o entropy. En cada nodo el algoritmo prueba columnas y umbrales y se queda con el que más reduce la impureza medida con esa función. Usalo como ajuste secundario: antes conviene regular la profundidad y el mínimo de muestras por hoja, que suelen cambiar mucho más el resultado que el criterio elegido.

**Cuidado:** Los árboles de regresión usan otros criterios, como el error cuadrático; gini y entropy no aplican ahí.

**Clases:** [Clase 080 — Árboles de decisión: entrenamiento, visualización, CART](../../classes/parte-1-machine-learning-clasico/080-arboles-de-decision-entrenamiento-visualizacion-cart/README.md)

**Términos asociados:** [Gini](g.md#t-gini) · [Entropía (information gain)](e.md#t-entropiainformationgain) · [CART](c.md#t-cart) · [Impureza](i.md#t-impureza)

**Contenidos asociados:** `DecisionTreeClassifier` API; Algoritmo CART; Criterio Gini vs Entropy; Visualización: `plot_tree` y Graphviz; Interpretación de nodos; Decision boundary axis-aligned

**Fuentes de la clase 080:**

- Géron, **cap. 6** — *Decision Trees*, secciones *Training and Visualizing* y *Making Predictions*.
- [sklearn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [`DecisionTreeClassifier` API](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeClassifier.html)
- [Graphviz](https://graphviz.org/) — para `export_graphviz` + `dot`.

<a id="t-critic"></a>

## Critic

La red que estima cuánto vale un estado o una acción.

Es la red que estima cuánto vale un estado, o una acción en un estado. No decide: aporta la referencia para juzgar las decisiones del actor y calcular la ventaja. Se entrena como una regresión contra objetivos construidos con recompensas observadas y estimaciones futuras. Usarlo reduce la varianza respecto de REINFORCE, a cambio de introducir algo de sesgo en la señal de aprendizaje.

**Cuidado:** Las escalas de recompensa muy variables dificultan su aprendizaje.

**Clases:** [Clase 165 — RL moderno: A3C, PPO, SAC (vista general)](../../classes/parte-2-deep-learning/165-rl-moderno-a3c-ppo-sac-vista-general/README.md)

**Términos asociados:** [Actor](a.md#t-actor) · [Advantage (`A`)](a.md#t-advantagea) · [`V(s)`](v.md#t-vs) · [Error TD (`δ`)](e.md#t-errortd)

**Fuentes de la clase 165:**

- Mnih et al. (2016), *Asynchronous Methods for Deep Reinforcement Learning (A3C)*, ICML.
- Schulman et al. (2017), *PPO*.
- Haarnoja et al. (2018), *Soft Actor-Critic*, ICML.
- [Stable-Baselines3 docs](https://stable-baselines3.readthedocs.io/).
- Sutton & Barto, capítulos avanzados.

<a id="t-crossfitting"></a>

## Cross fitting

Codificar cada fila con estadísticas de **otras** filas.

Evita que una fila se beneficie de su propia respuesta. Se divide el entrenamiento en folds y lo que corresponde a cada uno se calcula, o se predice, con un ajuste hecho en los demás. En target encoding produce codificaciones sin la respuesta de la propia fila. En métodos como DoubleML, se usa para estimar los modelos auxiliares con datos distintos de aquellos donde se aplican y reducir el sesgo por sobreajuste.

**Ejemplo:** `TargetEncoder.fit_transform` de scikit-learn lo aplica internamente.

**Cuidado:** En ese transformador `fit(X, y).transform(X)` no equivale a `fit_transform(X, y)`, y en datos temporales hay que respetar el orden.

**Clases:** [Clase 055 — Feature Engineering avanzado: target encoding + MICE imputation](../../classes/parte-1-machine-learning-clasico/055-feature-engineering-avanzado-target-encoding-mice/README.md) · [Clase 189 — DoubleML / EconML: Machine Learning para causalidad](../../classes/parte-3-estadistica-inferencial/189-doubleml-econml-ml-para-causalidad/README.md)

**Términos asociados:** [Target encoding](t.md#t-targetencoding) · [Fold](f.md#t-fold) · [Target leakage](t.md#t-targetleakage) · [Smoothing](s.md#t-smoothing)

**Fuentes de la clase 055:**

- Micci-Barreca (2001), *A Preprocessing Scheme for High-Cardinality Categorical Attributes*.
- Van Buuren (2018), *Flexible Imputation of Missing Data* (libro gratuito).
- [category_encoders docs](https://contrib.scikit-learn.org/category_encoders/).
- [`sklearn IterativeImputer`](https://scikit-learn.org/1.8/modules/generated/sklearn.impute.IterativeImputer.html).

<a id="t-crossentropycategorica"></a>

## Cross-entropy categórica

Generalización del log-loss a K clases: `-Σ_k y_k · log(p_k)` con `y` one-hot. Pareja natural de softmax.

Mide qué tan mal asigna probabilidades un clasificador de varias clases. Con la etiqueta en formato one-hot, equivale a tomar menos el logaritmo de la probabilidad dada a la clase correcta, y promediar entre muestras. Usala junto a softmax para entrenar. En algunas librerías existe una variante que recibe la clase como entero y otra que recibe logits; verificá cuál usás para no aplicar softmax dos veces.

**Clases:** [Clase 075 — Regresión logística binaria y softmax](../../classes/parte-1-machine-learning-clasico/075-regresion-logistica-binaria-y-softmax/README.md)

**Términos asociados:** [Softmax](s.md#t-softmax) · [Log-loss (cross-entropy binaria)](l.md#t-loglosscrossentropybinaria) · [Logits](l.md#t-logits) · [One-hot](o.md#t-onehot)

**Contenidos asociados:** Sigmoide y log-odds; Log-loss (cross-entropy binaria); Regularización (`C`, `penalty`); Softmax para multiclase; Softmax vs one-vs-rest; Predict_proba y calibración

**Fuentes de la clase 075:**

- Géron, **cap. 4** § *Logistic Regression* y § *Softmax Regression*.
- [sklearn — Probability calibration](https://scikit-learn.org/1.8/modules/calibration.html)
- [sklearn — `LogisticRegression`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LogisticRegression.html)
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML — paper canónico sobre Platt vs isotonic en RF, SVM, boosting, NB.
- Guo et al. (2017), *On Calibration of Modern Neural Networks* — temperature scaling.

<a id="t-crossvalidationcv"></a>

## Cross-validation (CV)

Estimar generalización promediando K mediciones rotando qué fold es val. Reduce varianza vs un hold-out único. Costo: K veces más entrenamientos.

Reduce la dependencia de una sola partición. Los datos de desarrollo se dividen en K partes; en cada ronda una evalúa y las demás entrenan, y al final promediás y mirás la dispersión. Aprovecha mejor datos escasos, a cambio de entrenar K veces. Elegí el esquema según los datos: estratificado, por grupos o temporal. El preprocesamiento debe ir dentro del pipeline para ajustarse en cada ronda solo con entrenamiento.

**Ejemplo:** `cross_val_score(pipe, X_train, y_train, cv=5)`

**Cuidado:** Los puntajes de los folds no son independientes entre sí; su desvío no equivale a un intervalo de confianza exacto.

**Clases:** [Clase 052 — Testing, validación, hyperparameter tuning, no free lunch theorem](../../classes/parte-1-machine-learning-clasico/052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem/README.md)

**Términos asociados:** [Fold](f.md#t-fold) · [Hold-out](h.md#t-holdout) · [`Pipeline` (sklearn)](p.md#t-pipelinesklearn) · [Score de CV](s.md#t-scoredecv)

**Contenidos asociados:** Train / validation / test split; `KFold` y `StratifiedKFold`; `cross_val_score` y `cross_validate`; `GridSearchCV` vs `RandomizedSearchCV`; Pipeline + CV (evitar leakage del scaler); No free lunch theorem

**Fuentes de la clase 052:**

- Géron, *Hands-On ML*, **cap. 2** — End-to-End ML Project (sección "Better Evaluation Using Cross-Validation").
- [sklearn — Cross-validation user guide](https://scikit-learn.org/1.8/modules/cross_validation.html)
- [sklearn — `TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
- [sklearn — `GridSearchCV` / `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/grid_search.html)
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
- Wolpert (1996), *The Lack of A Priori Distinctions Between Learning Algorithms*.

<a id="t-crossvalpredictmethoddecisionfunction"></a>

## `cross_val_predict(..., method='decision_function')`

Variante de `cross_val_predict` que devuelve scores crudos en vez de labels. Imprescindible para construir la curva PR sin leakage.

Obtiene para cada fila de entrenamiento un puntaje producido por un modelo que no la usó al ajustar. Divide los datos en folds, entrena con el resto y predice el excluido. Con esos puntajes podés construir curvas y elegir umbrales sin la ventaja engañosa de evaluar sobre lo memorizado. Usala con estimadores que tengan decision_function; en otros pedí predict_proba. El resultado mezcla varios modelos, no describe uno solo.

**Clases:** [Clase 065 — Precision/Recall tradeoff](../../classes/parte-1-machine-learning-clasico/065-precision-recall-tradeoff/README.md)

**Términos asociados:** [Predicción out-of-fold](p.md#t-prediccionoutoffold) · [`decision_function(X)`](d.md#t-decisionfunctionx) · [`precision_recall_curve(y_true, scores)`](p.md#t-precisionrecallcurveytruescores) · [Leakage](l.md#t-leakage)

**Contenidos asociados:** Threshold de decisión: el default `0` no es sagrado; `decision_function` vs `predict_proba` vs `predict`; `precision_recall_curve`; Elegir threshold según restricción de negocio; `average_precision_score` (AP); Cuándo PR > ROC

**Fuentes de la clase 065:**

- Géron, **cap. 3** § *Precision/Recall Tradeoff* y § *The ROC Curve*.
- [scikit-learn — `precision_recall_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.precision_recall_curve.html)
- [scikit-learn — `average_precision_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.average_precision_score.html)
- [scikit-learn — Precision-Recall example](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)

<a id="t-crossvalscoreclfxycv3scoringaccuracy"></a>

## `cross_val_score(clf, X, y, cv=3, scoring='accuracy')`

Entrena y evalúa `clf` en `cv` folds y devuelve un array de `cv` scores. Por default usa `StratifiedKFold` cuando la tarea es clasificación.

Estima el desempeño sin depender de una sola partición afortunada. La función clona el estimador, lo entrena con una parte de los datos, lo evalúa en la restante y repite según cv, devolviendo un puntaje por vuelta. Mirá tanto el promedio como la dispersión. Usala para comparar modelos antes de tocar el conjunto de prueba. Pasale un Pipeline completo, para que el preprocesamiento se ajuste solo con los datos de entrenamiento de cada vuelta.

**Clases:** [Clase 062 — Clasificación binaria con MNIST](../../classes/parte-1-machine-learning-clasico/062-clasificacion-binaria-con-mnist/README.md)

**Términos asociados:** [`StratifiedKFold`](s.md#t-stratifiedkfold) · [Cross-validation (CV)](c.md#t-crossvalidationcv) · [`Pipeline` (sklearn)](p.md#t-pipelinesklearn) · [`scoring`](s.md#t-scoring)

**Contenidos asociados:** `fetch_openml('mnist_784')`; Target binario 5 vs no-5; `SGDClassifier(random_state=42)`; `cross_val_score` + `StratifiedKFold`; Accuracy paradox; `predict` vs `decision_function` vs `predict_proba`

**Fuentes de la clase 062:**

- Géron, **cap. 3** § "Training a Binary Classifier" y "Measuring Accuracy Using Cross-Validation".
- [sklearn `SGDClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDClassifier.html)
- [sklearn `fetch_openml`](https://scikit-learn.org/1.8/modules/generated/sklearn.datasets.fetch_openml.html)
- [sklearn `StratifiedKFold`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.StratifiedKFold.html)

<a id="t-crossvalscoreestimatorxycvscoring"></a>

## `cross_val_score(estimator, X, y, cv, scoring)`

Parte los datos en `cv` folds disjuntos; entrena `cv` veces, cada vez con todos menos uno, evalúa en el que quedó afuera y devuelve un array de scores. En sklearn, **scoring siempre es "más alto es mejor"** — por eso para RMSE se usa `neg_root_mean_squared_error` (negado) y después se invierte el signo.

Es la función de scikit-learn para obtener puntajes de validación cruzada en una línea. Clona el estimador, lo ajusta en cada ronda con los folds de entrenamiento, lo evalúa en el fold restante y devuelve un arreglo. Pasale un pipeline completo. Los puntajes siguen la regla de que más alto es mejor, así que los errores aparecen negados. Si necesitás varias métricas, tiempos o puntaje de entrenamiento, usá `cross_validate`.

**Ejemplo:** `-cross_val_score(pipe, X, y, cv=5, scoring="neg_root_mean_squared_error")`

**Cuidado:** No deja el modelo ajustado para usar; después hay que llamar `fit`.

**Clases:** [Clase 056 — Selección y entrenamiento de modelo](../../classes/parte-1-machine-learning-clasico/056-seleccion-y-entrenamiento-de-modelo/README.md)

**Términos asociados:** [Cross-validation (CV)](c.md#t-crossvalidationcv) · [`scoring`](s.md#t-scoring) · [Fold](f.md#t-fold) · [Error de CV](e.md#t-errordecv)

**Contenidos asociados:** Entrenar baseline `LinearRegression` y medir RMSE en train; `DecisionTreeRegressor` con RMSE = 0 en train; `cross_val_score(..., cv=10, scoring='neg_root_mean_squared_error')`; `RandomForestRegressor` y comparación con los anteriores; `learning_curve` — train vs validation score vs tamaño de muestra; `validation_curve` — score vs un hiperparámetro; Decidir cuándo pasar a HPO vs cuándo seguir feature-engineering

**Fuentes de la clase 056:**

- Géron, **cap. 2** § *Select and Train a Model* + § *Better Evaluation Using Cross-Validation*.
- [sklearn `cross_val_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_score.html)
- [sklearn `learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html)
- [sklearn Scoring parameter](https://scikit-learn.org/1.8/modules/model_evaluation.html#scoring-parameter)
- [Model Cards for Model Reporting (Mitchell et al., 2019)](https://arxiv.org/abs/1810.03993)

<a id="t-crosstab"></a>

## `crosstab`

Tabla de contingencia entre 2 categóricas: counts cruzados. Con `normalize='index'`/`'columns'`/`'all'` muestra proporciones.

Cuenta cuántas observaciones caen en cada combinación de dos variables categóricas. Sirve para explorar asociaciones y preparar pruebas de independencia. Con normalize convertís conteos en proporciones: por fila respondés cómo se reparte cada categoría de las filas, por columna lo mismo para las columnas, y con all la participación sobre el total. Mirá también los conteos para no sobreinterpretar porcentajes.

**Ejemplo:** Cruzar plan contratado con estado de baja para ver la proporción de bajas por plan.

**Cuidado:** Normalizar por filas o columnas cambia la pregunta que responde la tabla.

**Clases:** [Clase 029 — Pandas: pivot tables y crosstab](../../classes/parte-0-prerrequisitos/029-pandas-pivot-tables-y-crosstab/README.md)

**Términos asociados:** [Contingencia](c.md#t-contingencia) · [Tabla de contingencia](t.md#t-tabladecontingencia) · [`pivot_table`](p.md#t-pivottable) · [V de Cramér](v.md#t-vdecramer)

**Contenidos asociados:** `pivot` vs `pivot_table`; Parámetros: index, columns, values, aggfunc; `margins=True`: totales; `crosstab`: tabla de contingencia; `normalize` en crosstab; Pivot → heatmap

**Fuentes de la clase 029:**

- VanderPlas, **cap. 3** § 3.10.
- [pandas Pivot guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/reshaping.html)

<a id="t-cssselector"></a>

## CSS selector

Sintaxis para localizar elementos: `'.class'`, `'#id'`, `'tag'`, `'parent > child'`, `'tag[attr=val]'`. Usados con `soup.select(...)`. Más expresivos que `find_all`.

Es la misma sintaxis que usan las hojas de estilo para apuntar a elementos, aprovechada para extraer datos. Con punto buscás por clase, con numeral por identificador, y podés combinar etiqueta, atributos y relaciones de parentesco. Permite expresar en una línea lo que con búsquedas encadenadas sería más largo. Probalo primero en las herramientas de desarrollo del navegador. Preferí atributos estables a rutas muy largas que dependen del diseño.

**Ejemplo:** `soup.select("div.producto > span.precio")`

**Cuidado:** Las clases generadas automáticamente pueden cambiar con cada publicación del sitio.

**Clases:** [Clase 048 — Web scraping con BeautifulSoup](../../classes/parte-0-prerrequisitos/048-web-scraping-con-beautifulsoup/README.md)

**Términos asociados:** [Selector CSS](s.md#t-selectorcss) · [BeautifulSoup](b.md#t-beautifulsoup) · [DOM (Document Object Model)](d.md#t-domdocumentobjectmodel)

**Contenidos asociados:** HTTP → HTML → parser tree; BeautifulSoup: find vs select; Extracción de texto y atributos; Páginas dinámicas (JS) — `requests` no las renderiza; robots.txt — qué dice y por qué respetar; Ética: ToS, rate limiting, datos personales

**Fuentes de la clase 048:**

- Mitchell, *Web Scraping with Python* 2e, caps. 1-3.
- [BeautifulSoup docs](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [quotes.toscrape.com](https://quotes.toscrape.com/) (sitio para practicar)
- [Google — robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

<a id="t-cte"></a>

## CTE

Una subquery con nombre, declarada antes con `WITH`.

Es una forma de darle nombre a una subconsulta antes de usarla. En lugar de leer paréntesis anidados de adentro hacia afuera, escribís los pasos en orden con `WITH` y después la consulta principal. Resuelve sobre todo un problema de legibilidad y mantenimiento. Usala cuando la consulta tiene varias etapas, o para filtrar el resultado de una función de ventana. Existe solo mientras se ejecuta la sentencia que la declara.

**Ejemplo:** `WITH r AS (SELECT *, RANK() OVER (ORDER BY monto DESC) AS p FROM ordenes) SELECT * FROM r WHERE p <= 3`

**Cuidado:** Nombrarlas `a`, `b` o `c` desperdicia su principal ventaja.

**Clases:** [Clase 044 — SQL avanzado: CTEs, window functions, subqueries correlacionadas](../../classes/parte-0-prerrequisitos/044-sql-avanzado-ctes-window-functions-subqueries-correlacionadas/README.md)

**Términos asociados:** [CTE (Common Table Expression)](c.md#t-ctecommontableexpression) · [Subquery](s.md#t-subquery) · [Recursive CTE](r.md#t-recursivecte) · [Window function](w.md#t-windowfunction)

**Contenidos asociados:** CTEs: `WITH name AS (...)`; Múltiples CTEs encadenadas; Recursive CTEs; Window functions: `OVER (PARTITION BY ... ORDER BY ...)`; `ROW_NUMBER`, `RANK`, `DENSE_RANK`; `LAG`, `LEAD`: comparar con fila anterior/siguiente; Subqueries correlacionadas

**Fuentes de la clase 044:**

- Tanimura, *SQL for Data Scientists*, caps. 4-5.
- [PostgreSQL window functions tutorial](https://www.postgresql.org/docs/current/tutorial-window.html)
- [Modern SQL — CTEs](https://modern-sql.com/feature/with)

<a id="t-ctecommontableexpression"></a>

## CTE (Common Table Expression)

Vista temporal dentro de una query con `WITH nombre AS (...)`. Descompone queries complejas en pasos legibles. Puedes encadenar múltiples: `WITH a AS (...), b AS (...) SELECT ...`.

Resuelve las consultas anidadas difíciles de leer. Con `WITH` le ponés nombre a un resultado intermedio y lo usás después como si fuera una tabla, dentro de esa misma sentencia. Podés encadenar varios pasos separados por comas, donde cada uno parte del anterior. Usalas para separar filtrado, agregación y cruce, y para probar cada etapa por separado. No guardan datos ni quedan disponibles en otras consultas; si necesitás reutilizarlas, creá una vista o una tabla.

**Ejemplo:** `WITH totales AS (SELECT cliente_id, SUM(monto) AS total FROM ordenes GROUP BY cliente_id) SELECT * FROM totales ORDER BY total DESC`

**Cuidado:** No supongas que mejoran el rendimiento; según el motor pueden calcularse de nuevo o materializarse.

**Clases:** [Clase 044 — SQL avanzado: CTEs, window functions, subqueries correlacionadas](../../classes/parte-0-prerrequisitos/044-sql-avanzado-ctes-window-functions-subqueries-correlacionadas/README.md)

**Términos asociados:** [CTE](c.md#t-cte) · [Subquery](s.md#t-subquery) · [Recursive CTE](r.md#t-recursivecte)

**Contenidos asociados:** CTEs: `WITH name AS (...)`; Múltiples CTEs encadenadas; Recursive CTEs; Window functions: `OVER (PARTITION BY ... ORDER BY ...)`; `ROW_NUMBER`, `RANK`, `DENSE_RANK`; `LAG`, `LEAD`: comparar con fila anterior/siguiente; Subqueries correlacionadas

**Fuentes de la clase 044:**

- Tanimura, *SQL for Data Scientists*, caps. 4-5.
- [PostgreSQL window functions tutorial](https://www.postgresql.org/docs/current/tutorial-window.html)
- [Modern SQL — CTEs](https://modern-sql.com/feature/with)

<a id="t-cuantilp10p90"></a>

## Cuantil P10 / P90

Valores bajo los cuales debería caer el real el 10 % / 90 % de las veces.

Permiten pronosticar un rango en lugar de un único número. El P10 es un valor por debajo del cual se espera que caiga lo observado cerca del 10 % de las veces, y el P90 cerca del 90 %; juntos forman un intervalo central de 80 %. Sirven para decidir con riesgo asimétrico, como inventario. Se entrenan con pérdida pinball y se verifica la cobertura observada.

**Ejemplo:** Si el real es 20 y el P90 estimado 18, la pérdida pinball es 1,8.

**Cuidado:** Sin medir cobertura no sabés cuánto confiar en el intervalo.

**Clases:** [Clase 230 — Capstone 2: NLP o series de tiempo end-to-end](../../classes/parte-8-capstones/230-capstone-2-nlp-o-series-de-tiempo-end-to-end/README.md)

**Términos asociados:** [`percentile` / `quantile`](p.md#t-percentilequantile) · [Backtesting](b.md#t-backtesting) · [Cobertura](c.md#t-cobertura) · [Horizonte](h.md#t-horizonte)

**Contenidos asociados:** Definición + dataset + Model Card v0; EDA específico del dominio; Split honesto + baselines; Modelo moderno + MLflow tracking; Backtesting + intervalos; Empaquetado + endpoint + drift

**Fuentes de la clase 230:**

- Hyndman, R., Athanasopoulos, G. *Forecasting: Principles and Practice* (3ª ed., 2021) — https://otexts.com/fpp3/
- Hugging Face NLP course — https://huggingface.co/learn/nlp-course
- Hvitfeldt, E., Silge, J. *Supervised ML for Text Analysis* (2021) — https://smltar.com/ (R, conceptos aplican)
- Statsforecast docs — https://nixtlaverse.nixtla.io/statsforecast/index.html
- Darts (forecasting deep + clásico) — https://unit8co.github.io/darts/
- Mitchell, M. et al. *Model Cards for Model Reporting* (FAT* 2019).

<a id="t-cuantizacion"></a>

## Cuantización

Representar números con menos bits, por ejemplo enteros de 8.

Representa los números de un modelo con menos bits, por ejemplo enteros de 8 en lugar de flotantes de 32. Reduce tamaño y memoria y puede acelerar la inferencia si el hardware lo aprovecha. Se aplica solo a los pesos o también a las activaciones, en cuyo caso se suele calibrar con datos representativos. Usala en dispositivos limitados o para abaratar el serving.

**Cuidado:** Introduce error de redondeo: medí la métrica del modelo convertido, no supongas que se mantiene.

**Clases:** [Clase 167 — ONNX y ONNX Runtime: portabilidad e inference optimizada](../../classes/parte-2-deep-learning/167-onnx-onnx-runtime-portabilidad/README.md)

**Términos asociados:** [Escala (`s`)](e.md#t-escalas) · [Zero point (`z`)](z.md#t-zeropointz) · [Edge](e.md#t-edge) · [ONNX](o.md#t-onnx)

**Fuentes de la clase 167:**

- [ONNX](https://onnx.ai/).
- [ONNX Runtime](https://onnxruntime.ai/).
- [ONNX Runtime Mobile](https://onnxruntime.ai/docs/tutorials/mobile/).
- [ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai).

<a id="t-cuantizar"></a>

## Cuantizar

Guardar cada peso con menos bits, aceptando un error de redondeo.

Los pesos ocupan mucha memoria cuando se guardan con precisión completa. Cuantizar los representa con menos bits, como 8 o 4, usando escalas para aproximar los valores originales. Reduce memoria y, según el hardware, acelera la inferencia, a cambio de un error de redondeo. Es útil para correr modelos grandes en GPU limitadas o en móviles. Siempre compará la calidad contra el modelo original.

**Cuidado:** Menos bits no garantiza mayor velocidad, y la pérdida de calidad varía según el caso.

**Clases:** [Clase 149 — LoRA / QLoRA: fine-tuning eficiente de LLMs](../../classes/parte-2-deep-learning/149-lora-qlora-fine-tuning-eficiente/README.md) · [Clase 169 — TF Lite (mobile/embedded)](../../classes/parte-2-deep-learning/169-tf-lite-mobile-embedded/README.md)

**Términos asociados:** [Cuantización](c.md#t-cuantizacion) · [VRAM](v.md#t-vram) · [LoRA](l.md#t-lora) · [Escala (`s`)](e.md#t-escalas) · [Zero point (`z`)](z.md#t-zeropointz)

**Fuentes de la clase 149:**

- Hu et al. (2021), *LoRA*, ICLR.
- Dettmers et al. (2023), *QLoRA*, NeurIPS.
- [PEFT docs](https://huggingface.co/docs/peft).
- [TRL docs](https://huggingface.co/docs/trl).

<a id="t-cuartil"></a>

## Cuartil

Corte que divide los datos ordenados en cuartos (Q1, mediana, Q3).

Son los cortes que dividen los datos ordenados en cuatro partes con proporciones similares. El primero deja por debajo cerca de un cuarto, el segundo es la mediana y el tercero deja cerca de tres cuartos. Describen posición y dispersión sin depender tanto de valores extremos como la media. Se calculan con quantile y sostienen el boxplot. Son un caso particular de los percentiles.

**Ejemplo:** Saber que un valor supera Q3 indica que está en el cuarto más alto.

**Cuidado:** Distintas librerías interpolan de formas diferentes y pueden dar cifras ligeramente distintas en muestras chicas.

**Clases:** [Clase 036 — Matplotlib: line, scatter, bar, histogram, boxplot](../../classes/parte-0-prerrequisitos/036-matplotlib-line-scatter-bar-histogram-boxplot/README.md)

**Términos asociados:** [IQR](i.md#t-iqr) · [Mediana](m.md#t-mediana) · [`percentile` / `quantile`](p.md#t-percentilequantile) · [Boxplot](b.md#t-boxplot)

**Contenidos asociados:** Line: tendencias y series temporales; Scatter: relación entre dos variables; Bar y barh: categóricas; Histogram: distribución de una continua; Boxplot: distribución resumida + outliers; Errorbar y fill_between

**Fuentes de la clase 036:**

- VanderPlas, **cap. 4** §§ 4.2-4.5.
- [matplotlib gallery](https://matplotlib.org/3.10.8/gallery/index.html)

<a id="t-cuellodebotella"></a>

## Cuello de botella

La etapa que limita la velocidad del conjunto.

En una cadena de etapas, el ritmo total lo marca la más lenta. Optimizar otra cosa casi no cambia el tiempo final. En entrenamiento puede ser la lectura de disco, el preprocesamiento en CPU, la transferencia a la GPU o el cómputo mismo. Antes de cambiar código, medí con un profiler o cronometrando cada etapa por separado. Cuando lo resolvés, aparece el siguiente, así que volvé a medir.

**Ejemplo:** Una GPU con baja utilización durante el entrenamiento suele indicar que los datos llegan tarde.

**Clases:** [Clase 124 — tf.data API](../../classes/parte-2-deep-learning/124-tf-data-api/README.md) · [Clase 156 — Autoencoders: undercomplete, stacked, denoising, sparse](../../classes/parte-2-deep-learning/156-autoencoders-undercomplete-stacked-denoising-sparse/README.md) · [Clase 171 — Aceleración con GPU](../../classes/parte-2-deep-learning/171-aceleracion-con-gpu/README.md)

**Términos asociados:** [Profiling](p.md#t-profiling) · [Prefetch](p.md#t-prefetch) · [Pipeline de datos](p.md#t-pipelinededatos) · [Throughput](t.md#t-throughput)

**Fuentes de la clase 124:**

- Géron, **cap. 13** — *The Data API*.
- [TF — tf.data: Build TensorFlow input pipelines](https://www.tensorflow.org/guide/data).
- [TF — Better performance with the tf.data API](https://www.tensorflow.org/guide/data_performance).

<a id="t-cuped"></a>

## CUPED

Restar de la métrica la parte que esa covariable ya explicaba.

Es una técnica de reducción de varianza para experimentos: resta de la métrica la parte que una covariable previa ya explicaba, usando un coeficiente estimado y la covariable centrada en su media. Después se comparan los grupos sobre la métrica ajustada. Con menos ruido, alcanzás igual poder con menos datos. La ganancia depende del cuadrado de la correlación entre covariable y métrica.

**Cuidado:** Sin correlación no ayuda, y la covariable no debe estar afectada por el tratamiento.

**Clases:** [Clase 186 — CUPED, sequential testing, always-valid p-values](../../classes/parte-3-estadistica-inferencial/186-cuped-sequential-testing-always-valid-p-values/README.md)

**Términos asociados:** [Covariable previa](c.md#t-covariableprevia) · [MDE](m.md#t-mde) · [Poder (`1 − β`)](p.md#t-poder1) · [Control (A) y variante (B)](c.md#t-controlayvarianteb)

**Fuentes de la clase 186:**

- Deng, Xu, Kohavi & Walker (2013), *Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data*, WSDM.
- Howard, Ramdas, McAuliffe & Sekhon (2021), *Time-uniform, nonparametric, nonasymptotic confidence sequences*, Annals of Statistics.
- Kohavi, Tang & Xu (2020), *Trustworthy Online Controlled Experiments*, Cambridge.
- [confseq](https://github.com/gostevehoward/confseq).

<a id="t-cursor"></a>

## Cursor

El objeto que ejecuta una consulta y entrega sus filas.

Es el objeto intermedio con el que enviás una sentencia y recorrés sus resultados. Lo obtenés desde la conexión, llamás a `execute` y después leés con `fetchone`, `fetchmany` o `fetchall`, o lo recorrés en un bucle. Para resultados grandes conviene iterar o leer por bloques en lugar de cargar todo. Para insertar muchas filas existe `executemany`. Una vez consumidas las filas, no vuelven a entregarse salvo que ejecutes otra vez.

**Ejemplo:** `cur = con.cursor()`, luego `cur.execute("SELECT nombre FROM clientes")` y `for fila in cur: ...`

**Cuidado:** Llamar dos veces seguidas a `fetchall` devuelve una lista vacía la segunda.

**Clases:** [Clase 045 — SQL desde Python: sqlite3, SQLAlchemy, DuckDB](../../classes/parte-0-prerrequisitos/045-sql-desde-python-sqlite3-sqlalchemy-duckdb/README.md)

**Términos asociados:** [Conexión](c.md#t-conexion) · [Driver](d.md#t-driver) · [`sqlite3` (stdlib)](s.md#t-sqlite3stdlib) · [Parameterized query (`?` o `:name`)](p.md#t-parameterizedqueryoname)

**Contenidos asociados:** `sqlite3` stdlib: connect, cursor, fetchall; Placeholders `?` y `:nombre`; SQLAlchemy `create_engine('postgresql://...')`; `pd.read_sql` y `df.to_sql`; DuckDB: SQL sobre DataFrames y archivos; Cuándo cada uno

**Fuentes de la clase 045:**

- [Python `sqlite3` docs](https://docs.python.org/3.12/library/sqlite3.html)
- [SQLAlchemy tutorial](https://docs.sqlalchemy.org/en/20/tutorial/)
- [DuckDB Python API](https://duckdb.org/docs/api/python/overview)
- [OWASP — SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

<a id="t-curvaprecisionrecallpr"></a>

## Curva Precision-Recall (PR)

Alternativa a ROC para clases desbalanceadas. Grafica precision vs recall. No incluye TN, por lo que es insensible al inflado por la clase mayoritaria.

Muestra qué precision conservás a medida que exigís encontrar más positivos. Cada punto corresponde a un umbral. Como ignora los verdaderos negativos, refleja claramente el peso de las falsas alarmas cuando la clase positiva es rara. Usala en fraude, enfermedades o búsqueda de documentos para elegir un punto operativo. La línea de azar se ubica en la prevalencia, por lo que las curvas de poblaciones distintas no son directamente comparables.

**Clases:** [Clase 066 — Curva ROC y AUC](../../classes/parte-1-machine-learning-clasico/066-curva-roc-y-auc/README.md)

**Términos asociados:** [Average precision (AP)](a.md#t-averageprecisionap) · [ROC vs PR — regla práctica](r.md#t-rocvsprreglapractica) · [Prevalencia](p.md#t-prevalencia) · [`precision_recall_curve(y_true, scores)`](p.md#t-precisionrecallcurveytruescores)

**Contenidos asociados:** TPR (recall) y FPR; Curva ROC con `roc_curve`; AUC con `roc_auc_score`; Diagonal de azar y modelo perfecto; ROC vs Precision-Recall; Comparación de modelos

**Fuentes de la clase 066:**

- Géron, **cap. 3** § *The ROC Curve* y § *Precision/Recall Trade-off*.
- [scikit-learn — `roc_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_curve.html)
- [scikit-learn — `roc_auc_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_auc_score.html)
- [scikit-learn — *Precision-Recall vs ROC*](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)
- Saito & Rehmsmeier (2015), *The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets*.

<a id="t-curvaqini"></a>

## Curva Qini

Ganancia incremental al tratar primero a quienes el modelo ordena arriba.

Sirve para evaluar si un modelo de uplift ordena bien a las personas, algo que el AUC no mide porque solo mira quién compra. Ordenás el conjunto de prueba por uplift predicho, tomás fracciones crecientes desde arriba y en cada una comparás las conversiones de tratados y controles, ajustando por el tamaño de cada grupo. La curva muestra cuánto ganás según a cuántos trates, y se compara contra un orden al azar. Usala para decidir qué modelo emplear y hasta qué proporción de la base conviene llegar.

**Cuidado:** La versión clásica corrige los controles por el cociente de tamaños; la curva de uplift usa otra escala. Aclará cuál calculás.

**Clases:** [Clase 190 — Uplift modeling, DiD (difference-in-differences)](../../classes/parte-3-estadistica-inferencial/190-uplift-modeling-did-difference-in-differences/README.md)

**Términos asociados:** [T-learner](t.md#t-tlearner) · [Uplift](u.md#t-uplift) · [Control (A) y variante (B)](c.md#t-controlayvarianteb)

**Fuentes de la clase 190:**

- Angrist & Pischke (2009), *Mostly Harmless Econometrics*, cap. 5 (DiD).
- Künzel, Sekhon, Bickel & Yu (2019), *Metalearners for estimating heterogeneous treatment effects using ML*, PNAS.
- Abadie, Diamond & Hainmueller (2010), *Synthetic Control Methods*, JASA.
- Callaway & Sant'Anna (2021), *Difference-in-Differences with Multiple Time Periods*, J. of Econometrics.
- Gutierrez & Gerardy (2017), *Causal Inference and Uplift Modeling*, JMLR Workshop.
- [econml](https://econml.azurewebsites.net/), [causalml](https://github.com/uber/causalml) (Uber), [pysyncon](https://github.com/sdfordham/pysyncon), [SparseSC](https://github.com/microsoft/SparseSC).

<a id="t-curvaroc"></a>

## Curva ROC

Todos los pares (FPR, TPR) que se obtienen al mover el umbral.

Reúne en un gráfico todas las combinaciones de detección y falsas alarmas que un puntaje permite. Cada vez que movés el umbral obtenés un par de tasas, y al unirlos se forma la curva. Mientras más se acerque a la esquina superior izquierda, mejor separa. Usala para elegir el punto de operación o comparar modelos. Construila con puntajes o probabilidades; con clases ya decididas perdés casi todos los puntos.

**Clases:** [Clase 066 — Curva ROC y AUC](../../classes/parte-1-machine-learning-clasico/066-curva-roc-y-auc/README.md)

**Términos asociados:** [Curva ROC (Receiver Operating Characteristic)](c.md#t-curvarocreceiveroperatingcharacteristic) · [AUC (Area Under the Curve)](a.md#t-aucareaunderthecurve) · [TPR (recall)](t.md#t-tprrecall) · [FPR](f.md#t-fpr)

**Contenidos asociados:** TPR (recall) y FPR; Curva ROC con `roc_curve`; AUC con `roc_auc_score`; Diagonal de azar y modelo perfecto; ROC vs Precision-Recall; Comparación de modelos

**Fuentes de la clase 066:**

- Géron, **cap. 3** § *The ROC Curve* y § *Precision/Recall Trade-off*.
- [scikit-learn — `roc_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_curve.html)
- [scikit-learn — `roc_auc_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_auc_score.html)
- [scikit-learn — *Precision-Recall vs ROC*](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)
- Saito & Rehmsmeier (2015), *The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets*.

<a id="t-curvarocreceiveroperatingcharacteristic"></a>

## Curva ROC (Receiver Operating Characteristic)

Gráfico de TPR vs FPR barriendo todos los umbrales de decisión. Cada punto es un umbral. Cuanto más cerca del vértice superior izquierdo, mejor.

Permite evaluar un clasificador sin casarte con un umbral. Al barrer todos los cortes, dibuja la tasa de detección contra la tasa de falsas alarmas, y muestra qué intercambios son posibles. Usala para comparar la capacidad de ordenar casos y para elegir un punto de operación según costos. Con positivos muy raros puede lucir optimista, porque muchas falsas alarmas apenas mueven el FPR: complementala con la curva PR.

**Clases:** [Clase 066 — Curva ROC y AUC](../../classes/parte-1-machine-learning-clasico/066-curva-roc-y-auc/README.md)

**Términos asociados:** [Curva ROC](c.md#t-curvaroc) · [AUC (Area Under the Curve)](a.md#t-aucareaunderthecurve) · [Diagonal de azar](d.md#t-diagonaldeazar) · [Curva Precision-Recall (PR)](c.md#t-curvaprecisionrecallpr)

**Contenidos asociados:** TPR (recall) y FPR; Curva ROC con `roc_curve`; AUC con `roc_auc_score`; Diagonal de azar y modelo perfecto; ROC vs Precision-Recall; Comparación de modelos

**Fuentes de la clase 066:**

- Géron, **cap. 3** § *The ROC Curve* y § *Precision/Recall Trade-off*.
- [scikit-learn — `roc_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_curve.html)
- [scikit-learn — `roc_auc_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_auc_score.html)
- [scikit-learn — *Precision-Recall vs ROC*](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)
- Saito & Rehmsmeier (2015), *The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets*.

<a id="t-customjob"></a>

## Custom job

Pedido para que la nube ejecute tu código en las máquinas que describas.

Es un pedido a la nube para que ejecute tu código en las máquinas que describas, normalmente empaquetado en un contenedor o script, y libere los recursos al terminar. Resuelve entrenar fuera de tu equipo, con más hardware y sin administrar servidores. Definís tipo y cantidad de máquinas, imagen y argumentos. Probá primero en chico y estimá el costo antes de lanzar.

**Cuidado:** Los archivos locales de la máquina se pierden: guardá checkpoints y resultados en almacenamiento persistente.

**Clases:** [Clase 174 — Entrenamiento a escala con Vertex AI](../../classes/parte-2-deep-learning/174-entrenamiento-a-escala-con-vertex-ai/README.md)

**Términos asociados:** [Contenedor](c.md#t-contenedor) · [Worker pool](w.md#t-workerpool) · [Spot](s.md#t-spot) · [Servicio administrado](s.md#t-servicioadministrado)

**Fuentes de la clase 174:**

- Géron, **cap. 19** — *Running Large Training Jobs on Vertex AI*.
- [Vertex AI Training docs](https://cloud.google.com/vertex-ai/docs/training/overview).
- [SageMaker Training](https://docs.aws.amazon.com/sagemaker/latest/dg/how-it-works-training.html).
- [Modal](https://modal.com/), [Together AI](https://www.together.ai/), [RunPod](https://www.runpod.io/).

<a id="t-cvenstacking"></a>

## `cv` en stacking

Número de folds para generar las predicciones OOF. Default 5. Más folds → menos varianza en las features del blender, pero más costo (cada base se entrena `cv` veces).

Es el argumento que define cómo se parten los datos para producir las predicciones out-of-fold que alimentan al meta-modelo. Con más pliegues, cada modelo auxiliar entrena con más datos y esas predicciones se parecen más a las del modelo final, pero hay que ajustar más veces. Cinco es el valor por defecto y un punto de partida razonable. Podés pasar un divisor estratificado, agrupado o propio cuando los datos lo exijan.

**Cuidado:** Este cv no evalúa el stacking completo: para eso necesitás un test o una validación externa.

**Clases:** [Clase 090 — Stacking (stacked generalization)](../../classes/parte-1-machine-learning-clasico/090-stacking/README.md)

**Términos asociados:** [Out-of-fold predictions (OOF)](o.md#t-outoffoldpredictionsoof) · [`StackingClassifier` / `StackingRegressor`](s.md#t-stackingclassifierstackingregressor) · [`StratifiedKFold`](s.md#t-stratifiedkfold) · [Validación cruzada (CV)](v.md#t-validacioncruzadacv)

**Contenidos asociados:** Idea: ensamble de dos niveles; Base learners heterogéneos; Meta-modelo (blender); Out-of-fold predictions; `StackingClassifier` / `StackingRegressor`; `passthrough`; Costo y cuándo conviene

**Fuentes de la clase 090:**

- Géron, **cap. 7** § *Stacking*.
- Wolpert, D. (1992). *Stacked Generalization*. Neural Networks 5(2).
- [sklearn `StackingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingClassifier.html)
- [sklearn `StackingRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingRegressor.html)
- [sklearn user guide — Stacked generalization](https://scikit-learn.org/1.8/modules/ensemble.html#stacked-generalization)

<a id="t-cvresults"></a>

## `cv_results_`

Dict-of-arrays con todos los trials: parámetros, score de cada fold (`split0_test_score`, …), su media y desvío entre folds (`mean_test_score`, `std_test_score`) y tiempos. Lo cargás en un DataFrame para decidir si refinar.

Es el registro completo de una búsqueda: por cada combinación incluye sus parámetros, el puntaje de cada fold, el promedio, el desvío, la posición en el ranking y los tiempos. Convertido en DataFrame permite ver qué hiperparámetros influyen, si las diferencias superan la variación entre folds y dónde conviene refinar. No te quedes solo con el ganador. Pedí puntajes de entrenamiento si querés diagnosticar sobreajuste.

**Ejemplo:** `pd.DataFrame(busqueda.cv_results_).sort_values("rank_test_score")`

**Cuidado:** Las columnas con `test` se refieren a los folds de validación, no a tu conjunto de prueba.

**Clases:** [Clase 057 — Fine-tuning: grid search y randomized search](../../classes/parte-1-machine-learning-clasico/057-fine-tuning-grid-search-randomized-search/README.md)

**Términos asociados:** [`best_params_`](b.md#t-bestparams) · [Score de CV](s.md#t-scoredecv) · [`GridSearchCV(estimator, param_grid, cv, scoring, n_jobs)`](g.md#t-gridsearchcvestimatorparamgridcvscoringnjobs) · [Fold](f.md#t-fold)

**Contenidos asociados:** Hiperparámetros vs parámetros; `param_grid` y `scoring`; `cv` y `n_jobs=-1`; `GridSearchCV`; `RandomizedSearchCV` con distribuciones (`randint`, `loguniform`); Pipelines + HPO con sintaxis `step__hparam`; Inspeccionar `cv_results_`

**Fuentes de la clase 057:**

- Géron, **cap. 2** § *Fine-Tune Your Model*.
- [sklearn — `GridSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.GridSearchCV.html)
- [sklearn — `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.RandomizedSearchCV.html)
- [sklearn — Successive Halving (experimental)](https://scikit-learn.org/1.8/modules/grid_search.html#successive-halving-user-guide)
- [Optuna docs](https://optuna.readthedocs.io/) — TPE, pruners, dashboard.
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
