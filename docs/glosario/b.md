# Glosario — B

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-backbone"></a>

## Backbone

La parte del modelo que convierte la imagen en features.

Es la parte principal de una red que transforma la imagen en una representación numérica útil. En transfer learning se toma preentrenado y se le agrega una cabeza nueva para tu tarea; primero se puede congelar y después afinar. Ahorra datos y cómputo cuando lo aprendido guarda relación con el problema. Usá el tamaño de imagen y la normalización que ese modelo declara.

**Cuidado:** La transferencia no siempre ayuda: comparala contra un baseline simple.

**Clases:** [Clase 231 — Capstone 3: visión por computadora con transfer learning](../../classes/parte-8-capstones/231-capstone-3-vision-por-computadora-con-transfer-learning/README.md)

**Términos asociados:** [Cabeza](c.md#t-cabeza) · [Congelar](c.md#t-congelar) · [Fine-tuning](f.md#t-finetuning) · [Base](b.md#t-base) · [Feature](f.md#t-feature)

**Contenidos asociados:** Dataset + EDA; Augmentation; Backbone preentrenado; Fine-tuning progresivo; Evaluación; Serving

**Fuentes de la clase 231:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* 3ª ed. (O'Reilly, 2022), **cap. 14** (CNN) y **15** (transfer learning).
- [timm — PyTorch Image Models](https://huggingface.co/docs/timm/) (Ross Wightman) — 1000+ backbones preentrenados con API única.
- [PyTorch Lightning docs](https://lightning.ai/docs/pytorch/2.5.6/) — el training loop estándar de facto.
- [Albumentations docs](https://albumentations.ai/docs/) — augmentation rápida y composable.
- He, K. et al. *Deep Residual Learning for Image Recognition* (CVPR 2016). <https://arxiv.org/abs/1512.03385>
- Dosovitskiy, A. et al. *An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale* (ICLR 2021, ViT). <https://arxiv.org/abs/2010.11929>

<a id="t-backenddetfjs"></a>

## Backend de TF.js

El motor que hace las cuentas: WebGL, WebGPU, WASM o JavaScript puro (`cpu`).

Es el motor que hace las cuentas en TensorFlow.js: WebGL, WebGPU, WASM o JavaScript puro, llamado cpu. Cada uno tiene distinta velocidad, compatibilidad y costo de inicio. La librería permite consultar y elegir cuál usar, y conviene prever una alternativa si el preferido no está disponible. Probalos en los dispositivos de tu público y hacé una predicción de calentamiento antes de medir.

**Cuidado:** En los backends de GPU hay que liberar tensores, o la memoria se acumula.

**Clases:** [Clase 170 — TensorFlow.js (navegador)](../../classes/parte-2-deep-learning/170-tensorflow-js-navegador/README.md)

**Términos asociados:** [Client-side](c.md#t-clientside) · [`model.json`](m.md#t-modeljson) · [GPU](g.md#t-gpu)

**Fuentes de la clase 170:**

- Géron, **cap. 19** — *Running a Model in a Web Page*.
- [TensorFlow.js docs](https://www.tensorflow.org/js).
- [transformers.js](https://huggingface.co/docs/transformers.js).
- [ONNX Runtime Web](https://onnxruntime.ai/docs/tutorials/web/).
- [MLC WebLLM](https://webllm.mlc.ai/).

<a id="t-backpropagation"></a>

## Backpropagation

Cálculo de gradientes desde la salida hacia la entrada, capa por capa.

Backpropagation calcula cuánto contribuye cada parámetro a la pérdida. Primero se ejecuta la red hacia adelante y luego se aplica la regla de la cadena desde la salida hacia la entrada, reutilizando resultados intermedios para hacerlo de forma eficiente. El optimizador usa esos gradientes para actualizar los pesos. Los frameworks lo automatizan, pero entenderlo ayuda a diagnosticar gradientes que se desvanecen o explotan.

**Cuidado:** Backpropagation calcula gradientes; no actualiza por sí solo los parámetros.

**Clases:** [Clase 107 — Vanishing/exploding gradients](../../classes/parte-2-deep-learning/107-vanishing-exploding-gradients/README.md)

**Términos asociados:** [Backward](b.md#t-backward) · [Gradiente](g.md#t-gradiente) · [Autograd](a.md#t-autograd) · [Optimizador](o.md#t-optimizador)

**Fuentes de la clase 107:**

- Géron, **cap. 11** — *Training Deep Neural Networks*.
- Hochreiter (1991), thesis — primera descripción del vanishing gradient.
- Bengio, Simard & Frasconi (1994), *Learning Long-Term Dependencies with Gradient Descent is Difficult*.
- Glorot & Bengio (2010), *Understanding the difficulty of training deep feedforward neural networks*, AISTATS.

<a id="t-backtesting"></a>

## Backtesting

Repetir el pronóstico desde varios momentos del pasado.

Evalúa un pronóstico simulando cómo habría funcionado en el pasado. Elegís varios momentos de corte, entrenás solo con lo anterior a cada uno, predecís el horizonte siguiente y comparás con lo que ocurrió. Da una idea de la variación entre períodos, no solo de un test afortunado. Usalo en series de tiempo, con el mismo evaluador para modelos y baselines.

**Cuidado:** Nunca mezcles las filas ni uses variables que no estarían disponibles en el momento del corte.

**Clases:** [Clase 230 — Capstone 2: NLP o series de tiempo end-to-end](../../classes/parte-8-capstones/230-capstone-2-nlp-o-series-de-tiempo-end-to-end/README.md)

**Términos asociados:** [Walk-forward](w.md#t-walkforward) · [Naive estacional](n.md#t-naiveestacional) · [Horizonte](h.md#t-horizonte) · [Leak temporal](l.md#t-leaktemporal) · [MAE](m.md#t-mae)

**Contenidos asociados:** Definición + dataset + Model Card v0; EDA específico del dominio; Split honesto + baselines; Modelo moderno + MLflow tracking; Backtesting + intervalos; Empaquetado + endpoint + drift

**Fuentes de la clase 230:**

- Hyndman, R., Athanasopoulos, G. *Forecasting: Principles and Practice* (3ª ed., 2021) — https://otexts.com/fpp3/
- Hugging Face NLP course — https://huggingface.co/learn/nlp-course
- Hvitfeldt, E., Silge, J. *Supervised ML for Text Analysis* (2021) — https://smltar.com/ (R, conceptos aplican)
- Statsforecast docs — https://nixtlaverse.nixtla.io/statsforecast/index.html
- Darts (forecasting deep + clásico) — https://unit8co.github.io/darts/
- Mitchell, M. et al. *Model Cards for Model Reporting* (FAT* 2019).

<a id="t-backward"></a>

## Backward

Calcular cuánto influye cada parámetro en esa pérdida (el gradiente).

Una vez calculada la pérdida, hace falta saber cuánta responsabilidad tiene cada parámetro. El backward recorre el grafo de cómputo en sentido inverso aplicando la regla de la cadena y obtiene el gradiente de la pérdida respecto de cada peso. Todavía no cambia nada: solo calcula. En PyTorch lo dispara loss.backward(), y en TensorFlow se obtiene con GradientTape. Luego el optimizador usa esos gradientes.

**Cuidado:** PyTorch acumula gradientes en cada llamada; limpialos antes del siguiente paso si no querés sumarlos.

**Clases:** [Clase 121 — Custom training loops (+ PyTorch & PyTorch Lightning)](../../classes/parte-2-deep-learning/121-custom-training-loops/README.md)

**Términos asociados:** [Backpropagation](b.md#t-backpropagation) · [Forward](f.md#t-forward) · [Autograd](a.md#t-autograd) · [Optimizer step](o.md#t-optimizerstep)

**Fuentes de la clase 121:**

- Géron, **cap. 12** — *Custom Training Loops*.
- [PyTorch tutorials](https://pytorch.org/tutorials/).
- [PyTorch Lightning docs](https://lightning.ai/docs/pytorch/2.5.6/).
- Falcon et al. (2019), *PyTorch Lightning*.
- [Hugging Face — Trainer (built on Lightning concepts)](https://huggingface.co/docs/transformers/v5.15.1/en/trainer).

<a id="t-bagofwords"></a>

## Bag of words

Contar palabras ignorando el orden.

Es una representación de texto que cuenta cuántas veces aparece cada palabra del vocabulario e ignora el orden. Convierte documentos de distinto largo en vectores del mismo tamaño, que podés usar con un modelo simple. Es rápida, interpretable y una buena línea base para clasificar sentimiento o temas antes de probar redes más complejas. Su límite es que pierde negaciones y relaciones entre palabras.

**Ejemplo:** Las frases el perro mordió al hombre y el hombre mordió al perro quedan con los mismos conteos.

**Clases:** [Clase 140 — Análisis de sentimiento](../../classes/parte-2-deep-learning/140-analisis-de-sentimiento/README.md)

**Términos asociados:** [N-grama](n.md#t-ngrama) · [TF-IDF](t.md#t-tfidf) · [Vocabulario](v.md#t-vocabulario) · [Baseline](b.md#t-baseline)

**Fuentes de la clase 140:**

- Géron, **cap. 16** — *Sentiment Analysis*.
- Maas et al. (2011), *Learning Word Vectors for Sentiment Analysis* — IMDB dataset.
- Pennington et al. (2014), *GloVe*, EMNLP.

<a id="t-bagging"></a>

## Bagging

Entrenar un modelo por muestra bootstrap y combinar las respuestas.

Bagging es entrenar varios modelos sobre muestras bootstrap, sorteadas con reemplazo, y combinar lo que responden. Resuelve la inestabilidad: un modelo muy sensible a los datos cambia bastante de una muestra a otra, y al promediar esas variaciones se suavizan. Cada modelo se entrena por separado, por lo que se puede paralelizar. Usalo cuando un modelo sobreajuste por alta varianza. Es la base de Random Forest, que agrega además un sorteo de columnas.

**Cuidado:** No corrige un modelo que subajusta.

**Clases:** [Clase 084 — Bagging y pasting](../../classes/parte-1-machine-learning-clasico/084-bagging-y-pasting/README.md) · [Clase 085 — Random Forests y Extra Trees](../../classes/parte-1-machine-learning-clasico/085-random-forests-y-extra-trees/README.md)

**Términos asociados:** [Bagging (bootstrap aggregating)](b.md#t-baggingbootstrapaggregating) · [Bootstrap](b.md#t-bootstrap) · [Random Forest](r.md#t-randomforest) · [OOB (*out-of-bag*)](o.md#t-ooboutofbag)

**Contenidos asociados:** Bagging (bootstrap aggregating); Pasting; `BaggingClassifier` API; OOB evaluation; Random patches; Random subspaces; Paralelización con `n_jobs=-1`

**Fuentes de la clase 084:**

- Géron, *Hands-On ML*, **cap. 7** § "Bagging and Pasting", "Out-of-Bag Evaluation", "Random Patches and Random Subspaces".
- [sklearn `BaggingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.BaggingClassifier.html)
- [sklearn user guide — Bagging](https://scikit-learn.org/1.8/modules/ensemble.html#bagging)
- Breiman, L. (1996). *Bagging predictors*. Machine Learning, 24(2).

<a id="t-baggingbootstrapaggregating"></a>

## Bagging (bootstrap aggregating)

Entrenar el mismo algoritmo sobre múltiples muestras **con reemplazo** del training set y agregar predicciones por voto o promedio de probabilidades (clasificación) o promedio (regresión). Reduce varianza sin aumentar bias.

Bagging reduce la inestabilidad de modelos que cambian mucho con los datos. Genera varias muestras del entrenamiento sorteando filas con reemplazo, ajusta el mismo algoritmo en cada una y combina las respuestas por promedio o voto. Como cada modelo ve una versión algo distinta, sus fluctuaciones se compensan parcialmente y baja la varianza, con poco efecto sobre el sesgo. Usalo con modelos de alta varianza, como árboles profundos; además se puede entrenar en paralelo.

**Cuidado:** Con modelos muy estables o con mucho sesgo, la mejora suele ser escasa.

**Clases:** [Clase 084 — Bagging y pasting](../../classes/parte-1-machine-learning-clasico/084-bagging-y-pasting/README.md)

**Términos asociados:** [Pasting](p.md#t-pasting) · [Out-of-bag (OOB) score](o.md#t-outofbagoobscore) · [Random Forest](r.md#t-randomforest) · [Bootstrap](b.md#t-bootstrap)

**Contenidos asociados:** Bagging (bootstrap aggregating); Pasting; `BaggingClassifier` API; OOB evaluation; Random patches; Random subspaces; Paralelización con `n_jobs=-1`

**Fuentes de la clase 084:**

- Géron, *Hands-On ML*, **cap. 7** § "Bagging and Pasting", "Out-of-Bag Evaluation", "Random Patches and Random Subspaces".
- [sklearn `BaggingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.BaggingClassifier.html)
- [sklearn user guide — Bagging](https://scikit-learn.org/1.8/modules/ensemble.html#bagging)
- Breiman, L. (1996). *Bagging predictors*. Machine Learning, 24(2).

<a id="t-baggingclassifier"></a>

## `BaggingClassifier`

Meta-estimador de sklearn. Params clave: `estimator` (base learner), `n_estimators` (cuántos), `max_samples` (tamaño de cada muestra, default 1.0 = igual al training set), `bootstrap=True` (bagging) / `False` (pasting), `oob_score`, `n_jobs`.

Es el meta-estimador de scikit-learn para aplicar bagging o pasting a casi cualquier clasificador. Le pasás el modelo base y la cantidad de copias, y él sortea los datos, entrena cada una y combina las respuestas. Con max_samples definís el tamaño de cada muestra, con bootstrap si hay reemplazo y con oob_score la evaluación out-of-bag. Usalo cuando quieras estabilizar un modelo variable que no tiene un ensamble propio; con n_jobs podés paralelizar.

**Ejemplo:** BaggingClassifier con un árbol como estimator y n_jobs igual a menos uno entrena las copias usando todos los núcleos.

**Cuidado:** Para árboles, RandomForestClassifier agrega sorteo de columnas por nodo y suele ser la opción más directa.

**Clases:** [Clase 084 — Bagging y pasting](../../classes/parte-1-machine-learning-clasico/084-bagging-y-pasting/README.md)

**Términos asociados:** [Bagging (bootstrap aggregating)](b.md#t-baggingbootstrapaggregating) · [Pasting](p.md#t-pasting) · [Out-of-bag (OOB) score](o.md#t-outofbagoobscore) · [`n_estimators`](n.md#t-nestimators)

**Contenidos asociados:** Bagging (bootstrap aggregating); Pasting; `BaggingClassifier` API; OOB evaluation; Random patches; Random subspaces; Paralelización con `n_jobs=-1`

**Fuentes de la clase 084:**

- Géron, *Hands-On ML*, **cap. 7** § "Bagging and Pasting", "Out-of-Bag Evaluation", "Random Patches and Random Subspaces".
- [sklearn `BaggingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.BaggingClassifier.html)
- [sklearn user guide — Bagging](https://scikit-learn.org/1.8/modules/ensemble.html#bagging)
- Breiman, L. (1996). *Bagging predictors*. Machine Learning, 24(2).

<a id="t-bandit"></a>

## Bandit

Método que reparte oportunidades entre explorar y explotar.

Sirve para decidir qué mostrar cuando todavía no se sabe qué funciona. En cada ronda equilibra explorar opciones poco probadas y explotar la que parece mejor, y actualiza sus estimaciones con la respuesta. Epsilon-greedy explora al azar una fracción fija; Thompson sampling sortea según la incertidumbre de cada opción. Usalo para ítems nuevos o decisiones repetidas con respuesta rápida. Aprende mientras atiende.

**Ejemplo:** Thompson mantiene una distribución Beta de la tasa de clics de cada ítem.

**Cuidado:** No explores sin límites donde un error sea costoso o riesgoso.

**Clases:** [Clase 221 — Cold-start problem](../../classes/parte-6-sistemas-de-recomendacion/221-cold-start-problem/README.md)

**Términos asociados:** [Cold start](c.md#t-coldstart) · [Ítem frío](i.md#t-itemfrio) · [A/B test](a.md#t-abtest) · [Prior](p.md#t-prior) · [Posterior](p.md#t-posterior)

**Contenidos asociados:** 3 tipos de cold-start; Popularity fallback; Bayesian shrinkage para popularity; Onboarding: preguntar al user; Content-based para item cold-start; Bandits para explorar

**Fuentes de la clase 221:**

- Schein, A. et al. *Methods and Metrics for Cold-Start Recommendations* (SIGIR 2002).
- Aggarwal *Recommender Systems: The Textbook* (Springer, 2016), **cap. 13** — *Advanced Topics* (incluye cold-start).
- Sutton & Barto, *Reinforcement Learning: An Introduction* (2nd ed., 2018), **cap. 2** — Multi-armed bandits.
- [Vowpal Wabbit contextual bandits](https://vowpalwabbit.org/docs/vowpal_wabbit/python/9.11.2/tutorials/python_Contextual_bandits_and_Vowpal_Wabbit.html).
- *Two Decades of Recommender Systems at Amazon* (Smith & Linden, IEEE, 2017) — perspectiva histórica.

<a id="t-bandwidth"></a>

## Bandwidth

Radio de la ventana en Mean Shift. Análogo conceptual al `eps` de DBSCAN — define qué tan "lejos" mira cada punto para estimar densidad.

Es el radio de la ventana con la que Mean Shift observa la densidad alrededor de una posición. Determina el nivel de detalle: una ventana chica encuentra muchos máximos y grupos pequeños; una grande suaviza las diferencias y los fusiona. scikit-learn ofrece estimate_bandwidth para obtener un valor inicial, que conviene variar y comparar. Como se mide en unidades de distancia, estandarizá las columnas antes.

**Cuidado:** La estimación automática no garantiza grupos útiles y su cálculo escala mal con muchas muestras.

**Clases:** [Clase 097 — Agglomerative, BIRCH, Mean Shift, Affinity Propagation, Spectral](../../classes/parte-1-machine-learning-clasico/097-clustering-agglomerative-birch-mean-shift-affinity-propagation-spectra/README.md)

**Términos asociados:** [Mean Shift](m.md#t-meanshift) · [`eps` (epsilon)](e.md#t-epsepsilon) · [KDE](k.md#t-kde) · [Cluster](c.md#t-cluster)

**Contenidos asociados:** **Agglomerative**; **BIRCH**; **Mean Shift**; **Affinity Propagation**; **Spectral**

**Fuentes de la clase 097:**

- Géron, *Hands-On ML*, **cap. 9** § *Other Clustering Algorithms*.
- [scikit-learn — Clustering overview (tabla comparativa)](https://scikit-learn.org/1.8/modules/clustering.html#overview-of-clustering-methods)
- [scipy `linkage` + `dendrogram`](https://docs.scipy.org/doc/scipy-1.18.0/reference/cluster.hierarchy.html)
- [Frey & Dueck (2007) — Affinity Propagation paper](https://www.science.org/doi/10.1126/science.1136800)
- [von Luxburg (2007) — A Tutorial on Spectral Clustering](https://arxiv.org/abs/0711.0189)

<a id="t-barbarh"></a>

## Bar / barh

Barras para **categóricas**. Vertical (`bar`) si etiquetas son cortas, horizontal (`barh`) si son largas o muchas.

Compara una magnitud entre categorías mediante la longitud de cada barra. Las verticales funcionan con pocos nombres cortos; las horizontales dejan espacio para etiquetas largas y listas extensas. Ordenarlas por valor facilita la lectura, salvo que las categorías tengan un orden propio. El eje de la magnitud debe partir de cero para que las longitudes sean proporcionales. Las barras agrupadas o apiladas permiten una segunda categoría.

**Ejemplo:** Mostrar ventas por producto en barras horizontales ordenadas.

**Cuidado:** Barras que muestran solo promedios ocultan dispersión y tamaño de cada grupo.

**Clases:** [Clase 036 — Matplotlib: line, scatter, bar, histogram, boxplot](../../classes/parte-0-prerrequisitos/036-matplotlib-line-scatter-bar-histogram-boxplot/README.md)

**Términos asociados:** [Errorbar](e.md#t-errorbar) · [Variable categórica](v.md#t-variablecategorica) · [Histogram](h.md#t-histogram)

**Contenidos asociados:** Line: tendencias y series temporales; Scatter: relación entre dos variables; Bar y barh: categóricas; Histogram: distribución de una continua; Boxplot: distribución resumida + outliers; Errorbar y fill_between

**Fuentes de la clase 036:**

- VanderPlas, **cap. 4** §§ 4.2-4.5.
- [matplotlib gallery](https://matplotlib.org/3.10.8/gallery/index.html)

<a id="t-base"></a>

## Base

La red preentrenada sin su clasificador.

En transfer learning, la base es la red preentrenada sin su clasificador original: la parte que convierte imágenes u otros datos en características útiles. Sobre ella colocás una cabeza nueva para tu tarea. Al principio suele congelarse y luego, si hace falta, se descongela parcialmente. En Keras se obtiene, por ejemplo, con include_top en falso. Elegila según su costo y el parecido entre sus datos de origen y los tuyos.

**Cuidado:** Cada familia espera su propio preprocesamiento de entrada.

**Clases:** [Clase 131 — Transfer learning con CNNs preentrenadas](../../classes/parte-2-deep-learning/131-transfer-learning-con-cnns-preentrenadas/README.md)

**Términos asociados:** [Cabeza](c.md#t-cabeza) · [Congelar](c.md#t-congelar) · [Fine-tuning](f.md#t-finetuning) · [Tarea de origen y de destino](t.md#t-tareadeorigenydedestino)

**Fuentes de la clase 131:**

- Géron, **cap. 14** — *Using Pretrained Models from Keras*.
- Yosinski et al. (2014), *How transferable are features in deep neural networks?*, NeurIPS.
- Cubuk et al. (2020), *RandAugment*.
- [Keras — Image data preprocessing](https://keras.io/api/data_loading/image/).

<a id="t-baselearnersnivel0"></a>

## Base learners (nivel 0)

Los modelos individuales del ensamble. Conviene que sean **heterogéneos** (p. ej. RandomForest + SVM + KNN) — si todos cometen los mismos errores, stackearlos no agrega información.

Son los modelos del primer nivel de un stacking, los que miran las columnas originales y producen predicciones. El meta-modelo solo puede aprovechar la información que ellos aportan, así que conviene elegir familias diferentes, como un bosque, una SVM y vecinos cercanos, que fallen de formas distintas. Cada uno debe tener su propio preprocesamiento cuando lo necesite. Evaluá si cada integrante agrega mejora en validación, y quitá los redundantes para ahorrar cómputo.

**Cuidado:** Muchas variantes casi iguales del mismo algoritmo aportan poca información nueva.

**Clases:** [Clase 090 — Stacking (stacked generalization)](../../classes/parte-1-machine-learning-clasico/090-stacking/README.md)

**Términos asociados:** [Modelo base](m.md#t-modelobase) · [Diversidad](d.md#t-diversidad) · [Meta-modelo / blender (nivel 1)](m.md#t-metamodeloblendernivel1) · [Stacking (stacked generalization)](s.md#t-stackingstackedgeneralization)

**Contenidos asociados:** Idea: ensamble de dos niveles; Base learners heterogéneos; Meta-modelo (blender); Out-of-fold predictions; `StackingClassifier` / `StackingRegressor`; `passthrough`; Costo y cuándo conviene

**Fuentes de la clase 090:**

- Géron, **cap. 7** § *Stacking*.
- Wolpert, D. (1992). *Stacked Generalization*. Neural Networks 5(2).
- [sklearn `StackingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingClassifier.html)
- [sklearn `StackingRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingRegressor.html)
- [sklearn user guide — Stacked generalization](https://scikit-learn.org/1.8/modules/ensemble.html#stacked-generalization)

<a id="t-baselegal"></a>

## Base legal

El motivo admitido por la norma que permite el tratamiento.

Es la justificación prevista por la norma sin la cual no se pueden tratar datos personales: por ejemplo consentimiento, contrato, obligación legal o interés legítimo, entre otras. Se elige según la finalidad y antes de empezar. Si la finalidad cambia, hay que revisarla. Las categorías especiales de datos tienen condiciones adicionales. Consultá el texto vigente y buscá asesoramiento para tu caso.

**Cuidado:** El consentimiento debe ser libre, específico, informado y revocable; no sirve una casilla premarcada.

**Clases:** [Clase 227 — GDPR y AI Act (EU)](../../classes/parte-7-etica-fairness-privacidad/227-gdpr-y-ai-act-eu/README.md)

**Términos asociados:** [Dato personal](d.md#t-datopersonal) · [Responsable](r.md#t-responsable) · [DPIA](d.md#t-dpia)

**Contenidos asociados:** Bases legales (Art. 6) y categorías especiales (Art. 9) GDPR; Derechos del titular (acceso, supresión, portabilidad, Art. 22); DPIA (Art. 35) — Data Protection Impact Assessment; AI Act: pirámide de riesgo; Sistemas de alto riesgo (Anexo III); GPAI y modelos fundacionales

**Fuentes de la clase 227:**

- [Reglamento UE 2016/679 (GDPR) — texto consolidado en EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679/oj).
- [Reglamento UE 2024/1689 (AI Act) — texto consolidado en EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj).
- [European Data Protection Board — guidelines y decisiones](https://www.edpb.europa.eu/).
- [Council of Europe Framework Convention on AI (2024)](https://www.coe.int/en/web/artificial-intelligence/the-framework-convention-on-artificial-intelligence) — primer tratado internacional vinculante sobre IA.
- Wachter, S., Mittelstadt, B., Floridi, L. *Why a Right to Explanation of Automated Decision-Making Does Not Exist in the General Data Protection Regulation* (IDPL, 2017). <https://academic.oup.com/idpl/article/7/2/76/3860948>.
- Mitchell, M. et al. *Model Cards for Model Reporting* (FAT* 2019) — base de la model card que implementamos.

<a id="t-baseline"></a>

## Baseline

Referencia simple que cualquier modelo debe superar.

Es la referencia sencilla contra la que juzgás cualquier mejora: predecir el promedio, la clase más frecuente, el último valor de una serie o la regla que hoy usa el negocio. Sin ella, un número de error no dice si es bueno. Definila al comienzo y evaluala igual que a los demás. Si un modelo apenas la supera, preguntate si la ganancia justifica su costo y mantenimiento.

**Ejemplo:** En un pronóstico, repetir el valor del período anterior.

**Cuidado:** Una referencia demasiado débil hace parecer valiosa cualquier alternativa.

**Clases:** [Clase 056 — Selección y entrenamiento de modelo](../../classes/parte-1-machine-learning-clasico/056-seleccion-y-entrenamiento-de-modelo/README.md) · [Clase 062 — Clasificación binaria con MNIST](../../classes/parte-1-machine-learning-clasico/062-clasificacion-binaria-con-mnist/README.md) · [Clase 136 — Forecasting de series con RNN](../../classes/parte-2-deep-learning/136-forecasting-de-series-con-rnn/README.md) · [Clase 229 — Capstone 1: problema tabular end-to-end (EDA, modelo, API, dashboard)](../../classes/parte-8-capstones/229-capstone-1-problema-tabular-end-to-end-eda-modelo-api-dashboard/README.md)

**Términos asociados:** [Baseline model](b.md#t-baselinemodel) · [Métrica vs función de costo](m.md#t-metricavsfunciondecosto) · [Framing](f.md#t-framing)

**Contenidos asociados:** Entrenar baseline `LinearRegression` y medir RMSE en train; `DecisionTreeRegressor` con RMSE = 0 en train; `cross_val_score(..., cv=10, scoring='neg_root_mean_squared_error')`; `RandomForestRegressor` y comparación con los anteriores; `learning_curve` — train vs validation score vs tamaño de muestra; `validation_curve` — score vs un hiperparámetro; Decidir cuándo pasar a HPO vs cuándo seguir feature-engineering

**Fuentes de la clase 056:**

- Géron, **cap. 2** § *Select and Train a Model* + § *Better Evaluation Using Cross-Validation*.
- [sklearn `cross_val_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_score.html)
- [sklearn `learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html)
- [sklearn Scoring parameter](https://scikit-learn.org/1.8/modules/model_evaluation.html#scoring-parameter)
- [Model Cards for Model Reporting (Mitchell et al., 2019)](https://arxiv.org/abs/1810.03993)

<a id="t-baselineb"></a>

## Baseline (`b`)

Referencia que se resta al retorno para medir "mejor o peor de lo habitual".

Es una referencia que se resta al retorno para medir si algo salió mejor o peor de lo habitual. Si todas las recompensas son positivas, sin referencia casi cualquier acción se refuerza; con ella, solo las que superan lo esperado. Mientras no dependa de la acción elegida, no cambia el gradiente esperado y puede reducir su varianza. Un promedio o una estimación del valor del estado son opciones comunes.

**Cuidado:** Un baseline mal estimado puede no reducir el ruido, o incluso aumentarlo.

**Clases:** [Clase 162 — Policy gradients](../../classes/parte-2-deep-learning/162-policy-gradients/README.md)

**Términos asociados:** [Retorno (`G_t`)](r.md#t-retornogt) · [Advantage (`A`)](a.md#t-advantagea) · [Critic](c.md#t-critic) · [`V(s)`](v.md#t-vs)

**Fuentes de la clase 162:**

- Géron, **cap. 18** — *Policy Gradients*.
- Williams (1992), *Simple Statistical Gradient-Following Algorithms (REINFORCE)*.
- Sutton & Barto (2018), cap. 13.

<a id="t-baselinemodel"></a>

## Baseline model

Modelo simple (lineal, árbol corto, dummy) contra el cual se compara cualquier modelo más complejo. Que un Random Forest no le gane a `LinearRegression` es un resultado posible: no prueba por sí solo que fallen las features.

Es un modelo deliberadamente simple que sirve de vara de medida: un predictor trivial, una regresión lineal o un árbol corto. Muestra cuánto aporta la complejidad adicional y ayuda a detectar errores en el proceso. Construilo primero, con el mismo protocolo de evaluación que usarás después. Si un modelo sofisticado no lo supera, revisá datos, variables y ajuste antes de sacar conclusiones, y considerá quedarte con el simple.

**Ejemplo:** `DummyRegressor(strategy="mean")`

**Cuidado:** Compará en las mismas particiones y con la misma métrica.

**Clases:** [Clase 056 — Selección y entrenamiento de modelo](../../classes/parte-1-machine-learning-clasico/056-seleccion-y-entrenamiento-de-modelo/README.md)

**Términos asociados:** [Baseline](b.md#t-baseline) · [Folds pareados](f.md#t-foldspareados) · [No free lunch theorem (Wolpert, 1996)](n.md#t-nofreelunchtheoremwolpert1996)

**Contenidos asociados:** Entrenar baseline `LinearRegression` y medir RMSE en train; `DecisionTreeRegressor` con RMSE = 0 en train; `cross_val_score(..., cv=10, scoring='neg_root_mean_squared_error')`; `RandomForestRegressor` y comparación con los anteriores; `learning_curve` — train vs validation score vs tamaño de muestra; `validation_curve` — score vs un hiperparámetro; Decidir cuándo pasar a HPO vs cuándo seguir feature-engineering

**Fuentes de la clase 056:**

- Géron, **cap. 2** § *Select and Train a Model* + § *Better Evaluation Using Cross-Validation*.
- [sklearn `cross_val_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_score.html)
- [sklearn `learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html)
- [sklearn Scoring parameter](https://scikit-learn.org/1.8/modules/model_evaluation.html#scoring-parameter)
- [Model Cards for Model Reporting (Mitchell et al., 2019)](https://arxiv.org/abs/1810.03993)

<a id="t-baselinetrivialdummyclassifier"></a>

## Baseline trivial (dummy classifier)

Modelo que predice siempre la clase mayoritaria (o aleatorio). Sirve de **piso**: si tu modelo no le gana al dummy, no aprendió. En 5-vs-no-5, el dummy "nunca-5" saca ~91.0% (porque solo ~9.0% de los dígitos son 5).

Sirve para saber si tu modelo aprendió algo o si el número alto viene solo de la distribución de clases. Predice sin mirar las entradas, por ejemplo siempre la clase mayoritaria, y se evalúa con las mismas particiones y métricas que el resto. En scikit-learn es DummyClassifier. Calculalo al comienzo de todo proyecto. Si tu modelo apenas lo supera, revisá los datos, las variables y la métrica elegida.

**Clases:** [Clase 062 — Clasificación binaria con MNIST](../../classes/parte-1-machine-learning-clasico/062-clasificacion-binaria-con-mnist/README.md)

**Términos asociados:** [Accuracy](a.md#t-accuracy) · [Baseline](b.md#t-baseline) · [Clase minoritaria](c.md#t-claseminoritaria) · [Prevalencia](p.md#t-prevalencia)

**Contenidos asociados:** `fetch_openml('mnist_784')`; Target binario 5 vs no-5; `SGDClassifier(random_state=42)`; `cross_val_score` + `StratifiedKFold`; Accuracy paradox; `predict` vs `decision_function` vs `predict_proba`

**Fuentes de la clase 062:**

- Géron, **cap. 3** § "Training a Binary Classifier" y "Measuring Accuracy Using Cross-Validation".
- [sklearn `SGDClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDClassifier.html)
- [sklearn `fetch_openml`](https://scikit-learn.org/1.8/modules/generated/sklearn.datasets.fetch_openml.html)
- [sklearn `StratifiedKFold`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.StratifiedKFold.html)

<a id="t-basic"></a>

## Basic

El percentile reflejado alrededor del estimador.

Es un intervalo bootstrap que refleja el de tipo percentile alrededor del estimador: cada límite se obtiene como dos veces la estimación menos el cuantil del extremo opuesto. La idea es usar la distribución del error bootstrap para imitar la del error real. Es una alternativa disponible en SciPy y sirve para contrastar cuánto dependen tus conclusiones del método. Mirá la distribución antes.

**Cuidado:** Puede producir límites imposibles, como proporciones negativas, y en datos asimétricos moverse en dirección opuesta a BCa.

**Clases:** [Clase 184 — BCa bootstrap y APIs modernas de scipy](../../classes/parte-3-estadistica-inferencial/184-bca-bootstrap-scipy-permutation-test-moderno/README.md)

**Términos asociados:** [Percentile](p.md#t-percentile) · [`z₀`](z.md#t-z) · [Cobertura](c.md#t-cobertura) · [Remuestra](r.md#t-remuestra)

**Fuentes de la clase 184:**

- Efron (1987), *Better Bootstrap Confidence Intervals*, JASA.
- DiCiccio & Efron (1996), *Bootstrap Confidence Intervals*, Statistical Science.
- [`scipy.stats.bootstrap`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bootstrap.html).
- [`scipy.stats.permutation_test`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.permutation_test.html).

<a id="t-batch"></a>

## Batch

Las filas usadas en una actualización.

Un batch es el grupo de filas que el modelo procesa antes de actualizar sus parámetros una vez. Permite entrenar sin cargar todo a la vez y aprovechar el cálculo paralelo. Lotes chicos usan menos memoria y dan gradientes más ruidosos; lotes grandes dan estimaciones más estables pero pueden requerir ajustar la tasa de aprendizaje. Elegí un tamaño que entre en tu hardware y compará en validación.

**Ejemplo:** Con 1000 filas y batch de 100, una época tiene 10 actualizaciones.

**Cuidado:** No confundas batch con época, que es una pasada completa por los datos.

**Clases:** [Clase 102 — Keras Sequential API](../../classes/parte-2-deep-learning/102-keras-sequential-api/README.md) · [Clase 121 — Custom training loops (+ PyTorch & PyTorch Lightning)](../../classes/parte-2-deep-learning/121-custom-training-loops/README.md)

**Términos asociados:** [Mini-batch Gradient Descent](m.md#t-minibatchgradientdescent) · [Epoch](e.md#t-epoch) · [Lote (batch)](l.md#t-lotebatch)

**Fuentes de la clase 102:**

- Géron, **cap. 10** — *The Sequential API*.
- [Keras — The Sequential model](https://keras.io/guides/sequential_model/).
- [Keras 3 release notes](https://keras.io/keras_3/).

<a id="t-batchglobal"></a>

## Batch global

Todos los ejemplos usados en un paso, sumando las réplicas.

Es el total de ejemplos usados en un paso de entrenamiento distribuido, sumando todas las réplicas. Es el que determina el ruido del gradiente y la cantidad de pasos por época. Con paralelismo de datos y partes iguales, promediar los gradientes de las réplicas reproduce el gradiente del lote completo. Aclaralo siempre al configurar o comparar experimentos con distinta cantidad de dispositivos.

**Cuidado:** Al agrandarlo suele hacer falta revisar la tasa de aprendizaje; escalarla linealmente es una heurística, no una garantía.

**Clases:** [Clase 172 — Entrenamiento multi-dispositivo, tf.distribute](../../classes/parte-2-deep-learning/172-entrenamiento-multi-dispositivo-tf-distribute/README.md)

**Términos asociados:** [Batch por réplica](b.md#t-batchporreplica) · [All-reduce](a.md#t-allreduce) · [Speedup](s.md#t-speedup) · [Réplica](r.md#t-replica)

**Fuentes de la clase 172:**

- Géron, **cap. 19** — *Training Models Across Multiple Devices*.
- [tf.distribute guide](https://www.tensorflow.org/guide/distributed_training).
- [PyTorch DDP](https://pytorch.org/docs/2.13/notes/ddp.html), [FSDP](https://pytorch.org/docs/2.13/fsdp.html).
- [DeepSpeed](https://www.deepspeed.ai/).
- Rajbhandari et al. (2020), *ZeRO: Memory Optimizations Toward Training Trillion Parameter Models*.

<a id="t-batchgradientdescentbgd"></a>

## Batch Gradient Descent (BGD)

Cada update usa **todas** las `m` muestras. Costo por iteración O(m·n). Determinista, converge suave al mínimo global (en problemas convexos como MSE). Inviable con `m > 10⁶`.

Calcula cada actualización usando todo el conjunto de entrenamiento, por lo que la dirección del paso es exacta para ese costo y la trayectoria resulta estable. Usalo con datos que entren en memoria y no sean demasiado grandes, o para entender el algoritmo. Cada iteración se vuelve cara al crecer las filas. Con una tasa adecuada y un problema convexo se acerca al mínimo global.

**Clases:** [Clase 070 — Gradient Descent: batch, stochastic, mini-batch](../../classes/parte-1-machine-learning-clasico/070-gradient-descent-batch-stochastic-mini-batch/README.md)

**Términos asociados:** [Stochastic Gradient Descent (SGD)](s.md#t-stochasticgradientdescentsgd) · [Mini-batch Gradient Descent](m.md#t-minibatchgradientdescent) · [Gradient descent (intuición)](g.md#t-gradientdescentintuicion) · [Epoch](e.md#t-epoch)

**Contenidos asociados:** Gradiente de la MSE y regla de update `θ := θ - η·∇`; Batch GD: usa todo el dataset por step; Stochastic GD: 1 muestra por step; Mini-batch GD: lotes de 32–256; Learning rate `η` y learning schedule; Feature scaling como prerrequisito; `SGDRegressor` de sklearn

**Fuentes de la clase 070:**

- Géron, **cap. 4** — *Training Models*, sección "Gradient Descent".
- [scikit-learn — `SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html)
- [scikit-learn — Stochastic Gradient Descent user guide](https://scikit-learn.org/1.8/modules/sgd.html)
- [Sebastian Ruder — *An overview of gradient descent optimization algorithms*](https://www.ruder.io/optimizing-gradient-descent/)

<a id="t-batchlearningoffline"></a>

## Batch learning (offline)

Se entrena con *todo* el dataset de una sola pasada. El modelo queda congelado en producción. Para incorporar datos nuevos hay que reentrenar desde cero. Simple, reproducible, pero pesado si el dataset crece o la distribución cambia.

Es entrenar con el conjunto disponible de una vez y dejar el modelo fijo hasta el próximo reentrenamiento. Es simple de reproducir, evaluar y versionar, y suele ser la opción por defecto. Su límite es que no incorpora datos nuevos por sí solo: si el comportamiento cambia, pierde vigencia. Se resuelve programando reentrenamientos, a veces con una ventana de datos recientes. Usalo cuando los cambios son lentos y el costo de reentrenar es manejable.

**Ejemplo:** Reentrenar cada cierto período un modelo de abandono y validar antes de reemplazarlo.

**Cuidado:** Sin monitoreo, la degradación puede pasar inadvertida.

**Clases:** [Clase 050 — Panorama del ML: tipos, batch vs online, instance vs model-based](../../classes/parte-1-machine-learning-clasico/050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md)

**Términos asociados:** [Online learning (incremental)](o.md#t-onlinelearningincremental) · [Drift](d.md#t-drift) · [Deployment](d.md#t-deployment)

**Contenidos asociados:** Qué es ML (Samuel 1959, Mitchell 1997); Aprendizaje supervisado; Aprendizaje no supervisado; Semi-supervisado y auto-supervisado; Aprendizaje por refuerzo; Batch vs online learning; Instance-based vs model-based

**Fuentes de la clase 050:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed., O'Reilly, 2022), **cap. 1** — *The Machine Learning Landscape*.
- [scikit-learn User Guide — Supervised learning](https://scikit-learn.org/1.8/supervised_learning.html)
- [scikit-learn User Guide — Unsupervised learning](https://scikit-learn.org/1.8/unsupervised_learning.html)
- [scikit-learn — Scaling strategies (out-of-core)](https://scikit-learn.org/1.8/computing/scaling_strategies.html) — base teórica de `partial_fit`.
- Mitchell, T. *Machine Learning* (McGraw-Hill, 1997) — definición clásica de aprendizaje (T, P, E).
- [Distill — *A visual exploration of Gaussian Processes*](https://distill.pub/2019/visual-exploration-gaussian-processes/) — bonus para entender model-based no paramétrico.

<a id="t-batchporreplica"></a>

## Batch por réplica

La porción que le toca a cada dispositivo.

Es la porción del lote global que procesa cada dispositivo: con reparto equitativo, el batch global dividido por la cantidad de réplicas. Es el que limita la memoria de cada GPU y el que ven las operaciones locales, como batch normalization sin sincronizar. Ajustalo para aprovechar el hardware sin quedarte sin memoria, y anotá siempre cuál de los dos tamaños estás informando.

**Cuidado:** Mantenerlo fijo al sumar dispositivos agranda el batch global y cambia el entrenamiento.

**Clases:** [Clase 172 — Entrenamiento multi-dispositivo, tf.distribute](../../classes/parte-2-deep-learning/172-entrenamiento-multi-dispositivo-tf-distribute/README.md)

**Términos asociados:** [Batch global](b.md#t-batchglobal) · [Réplica](r.md#t-replica) · [All-reduce](a.md#t-allreduce)

**Fuentes de la clase 172:**

- Géron, **cap. 19** — *Training Models Across Multiple Devices*.
- [tf.distribute guide](https://www.tensorflow.org/guide/distributed_training).
- [PyTorch DDP](https://pytorch.org/docs/2.13/notes/ddp.html), [FSDP](https://pytorch.org/docs/2.13/fsdp.html).
- [DeepSpeed](https://www.deepspeed.ai/).
- Rajbhandari et al. (2020), *ZeRO: Memory Optimizations Toward Training Trillion Parameter Models*.

<a id="t-batching"></a>

## Batching

Procesar varios pedidos juntos en la GPU.

Consiste en procesar varios pedidos juntos en la GPU para que el hardware no quede ocioso atendiendo uno solo. En el batching estático se espera a completar un grupo y a que todos terminen; en el batching continuo, que usan vLLM y TGI, apenas un pedido termina otro ocupa su lugar en el siguiente paso. Usalo cuando servís a varios usuarios a la vez. En TF Serving, además, se pueden juntar pedidos esperando una ventana corta de tiempo.

**Cuidado:** Agrupar más puede subir el rendimiento total y a la vez empeorar la latencia de cada usuario: medí ambos.

**Clases:** [Clase 151 — vLLM y TGI: serving de LLMs en producción](../../classes/parte-2-deep-learning/151-vllm-tgi-serving-llm-produccion/README.md) · [Clase 166 — TF Serving + gRPC (+ ONNX, TensorRT, vLLM/TGI)](../../classes/parte-2-deep-learning/166-tf-serving-grpc/README.md)

**Términos asociados:** [Throughput](t.md#t-throughput) · [TTFT](t.md#t-ttft) · [Latencia P99](l.md#t-latenciap99) · [Servir](s.md#t-servir)

**Fuentes de la clase 151:**

- Kwon et al. (2023), *Efficient Memory Management for LLM Serving with PagedAttention*, SOSP.
- [vLLM docs](https://docs.vllm.ai/).
- [TGI docs](https://huggingface.co/docs/text-generation-inference).
- [Outlines (structured output)](https://github.com/outlines-dev/outlines).

<a id="t-bearertoken"></a>

## Bearer token

Esquema de auth común: `Authorization: Bearer <token>` header. Token suele ser JWT o opaque string emitido por OAuth/login.

Es una forma habitual de autenticarse en una API: enviás en el encabezado `Authorization` una credencial que el servicio emitió, y quien la porta obtiene el acceso que ella permite. Así no mandás tu contraseña en cada pedido. Puede vencer y suele tener permisos acotados. Usala solo sobre HTTPS, leela desde una variable de entorno y rotala si se expone.

**Ejemplo:** `headers={"Authorization": f"Bearer {os.environ['API_TOKEN']}"}`

**Cuidado:** No la subas al repositorio ni la imprimas en logs o notebooks compartidos.

**Clases:** [Clase 047 — APIs REST con requests](../../classes/parte-0-prerrequisitos/047-apis-rest-con-requests/README.md)

**Términos asociados:** [Request](r.md#t-request) · [`requests`](r.md#t-requests) · [API](a.md#t-api) · [`Session`](s.md#t-session)

**Contenidos asociados:** Métodos HTTP: GET, POST, PUT, DELETE; Status codes: 2xx/3xx/4xx/5xx; Params, headers, body; Autenticación: Bearer token, API key; Paginación: offset/limit, cursor, link header; Rate limiting + retry exponencial; `requests.Session` para reuso

**Fuentes de la clase 047:**

- [requests docs](https://requests.readthedocs.io/)
- [urllib3 Retry](https://urllib3.readthedocs.io/en/2.7.0/reference/urllib3.util.html#urllib3.util.Retry)
- [GitHub REST API](https://docs.github.com/en/rest)
- [HTTP status codes (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [httpx docs](https://www.python-httpx.org/)
- [asyncio + Jupyter (autoawait)](https://ipython.readthedocs.io/en/9.12.0/interactive/autoawait.html)

<a id="t-beautifulsoup"></a>

## BeautifulSoup

Parser HTML tolerante a errores. `soup = BeautifulSoup(html, 'html.parser')`. Permite navegar el árbol y buscar por tag, atributo o selector CSS.

Es una librería que convierte HTML, incluso mal formado, en un árbol que podés recorrer desde Python. Buscás por etiqueta o atributo con `find` y `find_all`, o con selectores CSS mediante `select` y `select_one`, y extraés texto o atributos. No descarga páginas ni ejecuta JavaScript; para eso la combinás con `requests` o con un navegador automatizado. Usala cuando la información ya está presente en el HTML recibido.

**Ejemplo:** `[a.get("href") for a in soup.select("a.producto")]`

**Cuidado:** `find` y `select_one` devuelven `None` si no hay coincidencia; comprobalo antes de usar el resultado.

**Clases:** [Clase 048 — Web scraping con BeautifulSoup](../../classes/parte-0-prerrequisitos/048-web-scraping-con-beautifulsoup/README.md)

**Términos asociados:** [Parser](p.md#t-parser) · [CSS selector](c.md#t-cssselector) · [DOM (Document Object Model)](d.md#t-domdocumentobjectmodel) · [Web scraping](w.md#t-webscraping)

**Contenidos asociados:** HTTP → HTML → parser tree; BeautifulSoup: find vs select; Extracción de texto y atributos; Páginas dinámicas (JS) — `requests` no las renderiza; robots.txt — qué dice y por qué respetar; Ética: ToS, rate limiting, datos personales

**Fuentes de la clase 048:**

- Mitchell, *Web Scraping with Python* 2e, caps. 1-3.
- [BeautifulSoup docs](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [quotes.toscrape.com](https://quotes.toscrape.com/) (sitio para practicar)
- [Google — robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

<a id="t-benchmark"></a>

## Benchmark

Conjunto fijo de preguntas con una regla de corrección.

Es un conjunto fijo de preguntas o tareas con una regla de corrección definida, para comparar modelos en igualdad de condiciones. Funciona porque todos responden lo mismo bajo el mismo protocolo y el resultado se resume en una métrica. MMLU o MT-Bench son ejemplos. Usalo para preseleccionar candidatos y detectar retrocesos; la decisión final tomala con una evaluación propia, hecha con casos de tu aplicación.

**Cuidado:** Un puntaje sin tamaño de muestra, versión y formato de prompt es incompleto, y puede estar inflado por contaminación.

**Clases:** [Clase 155 — LLM Evaluation: MMLU, MT-Bench, LLM-as-judge, evals propios](../../classes/parte-2-deep-learning/155-llm-evaluation-mmlu-mtbench-llm-as-judge/README.md)

**Términos asociados:** [MCQ](m.md#t-mcq) · [Juez](j.md#t-juez) · [Contaminación](c.md#t-contaminacion) · [Pass@k](p.md#t-passk)

**Fuentes de la clase 155:**

- Hendrycks et al. (2021), *MMLU*, ICLR.
- Zheng et al. (2023), *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*, NeurIPS.
- [LM Evaluation Harness](https://github.com/EleutherAI/lm-evaluation-harness).
- [LMSys Arena](https://chat.lmsys.org/).
- [Inspect AI](https://inspect.ai-safety-institute.org.uk/) — UK AISI eval framework.

<a id="t-bestestimator"></a>

## `best_estimator_`

El modelo ya re-entrenado en train completo. Es el que usás para `.predict()` en test.

Es el modelo, o pipeline completo, configurado con la combinación ganadora y reentrenado sobre todos los datos de la búsqueda cuando `refit` está activo. Lo usás para predecir, inspeccionar sus pasos o guardarlo en disco. Evaluá con él el conjunto de prueba una sola vez. Su puntaje de validación durante la búsqueda no es la estimación final, porque participó en la selección.

**Ejemplo:** `modelo = busqueda.best_estimator_` y `joblib.dump(modelo, "modelo.joblib")`

**Cuidado:** Con `refit=False` este atributo no está disponible.

**Clases:** [Clase 057 — Fine-tuning: grid search y randomized search](../../classes/parte-1-machine-learning-clasico/057-fine-tuning-grid-search-randomized-search/README.md)

**Términos asociados:** [`refit=True` (default)](r.md#t-refittruedefault) · [`best_params_`](b.md#t-bestparams) · [`joblib.dump` / `joblib.load`](j.md#t-joblibdumpjoblibload) · [Test](t.md#t-test)

**Contenidos asociados:** Hiperparámetros vs parámetros; `param_grid` y `scoring`; `cv` y `n_jobs=-1`; `GridSearchCV`; `RandomizedSearchCV` con distribuciones (`randint`, `loguniform`); Pipelines + HPO con sintaxis `step__hparam`; Inspeccionar `cv_results_`

**Fuentes de la clase 057:**

- Géron, **cap. 2** § *Fine-Tune Your Model*.
- [sklearn — `GridSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.GridSearchCV.html)
- [sklearn — `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.RandomizedSearchCV.html)
- [sklearn — Successive Halving (experimental)](https://scikit-learn.org/1.8/modules/grid_search.html#successive-halving-user-guide)
- [Optuna docs](https://optuna.readthedocs.io/) — TPE, pruners, dashboard.
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.

<a id="t-bestparams"></a>

## `best_params_`

Dict con la combinación ganadora.

Es el atributo donde las búsquedas de scikit-learn guardan la combinación de hiperparámetros elegida, normalmente la de mejor puntaje medio de validación cruzada. Sirve para registrar qué se eligió, reproducirlo y decidir si hay que ampliar los rangos. Está disponible después de `fit`. Miralo junto con los demás resultados: puede haber otras combinaciones casi iguales pero más simples o rápidas.

**Ejemplo:** `print(busqueda.best_params_)`

**Cuidado:** Mejor significa mejor entre lo probado y según la métrica elegida, no óptimo en general.

**Clases:** [Clase 057 — Fine-tuning: grid search y randomized search](../../classes/parte-1-machine-learning-clasico/057-fine-tuning-grid-search-randomized-search/README.md)

**Términos asociados:** [`best_estimator_`](b.md#t-bestestimator) · [`cv_results_`](c.md#t-cvresults) · [Score de CV](s.md#t-scoredecv) · [Candidato](c.md#t-candidato)

**Contenidos asociados:** Hiperparámetros vs parámetros; `param_grid` y `scoring`; `cv` y `n_jobs=-1`; `GridSearchCV`; `RandomizedSearchCV` con distribuciones (`randint`, `loguniform`); Pipelines + HPO con sintaxis `step__hparam`; Inspeccionar `cv_results_`

**Fuentes de la clase 057:**

- Géron, **cap. 2** § *Fine-Tune Your Model*.
- [sklearn — `GridSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.GridSearchCV.html)
- [sklearn — `RandomizedSearchCV`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.RandomizedSearchCV.html)
- [sklearn — Successive Halving (experimental)](https://scikit-learn.org/1.8/modules/grid_search.html#successive-halving-user-guide)
- [Optuna docs](https://optuna.readthedocs.io/) — TPE, pruners, dashboard.
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.

<a id="t-biasvariancetradeoff"></a>

## Bias-variance tradeoff

Descomposición del error de generalización en tres términos: `error = bias² + variance + irreducible_noise`. **Bias** = error por supuestos del modelo (un lineal sobre una curva). **Variance** = sensibilidad a la muestra de entrenamiento (cambias el train un poco y el modelo cambia mucho). Reducir uno suele subir el otro — el arte del ML es encontrar el sweet spot.

Ayuda a entender de dónde viene el error en datos nuevos. El sesgo surge de supuestos demasiado rígidos; la varianza, de depender mucho de la muestra particular usada para entrenar; y queda un ruido que ningún modelo elimina. Aumentar la complejidad suele bajar el sesgo y subir la varianza. Usalo como guía de diagnóstico para decidir si conviene un modelo más flexible o más restringido. La descomposición clásica se formula para error cuadrático.

**Ejemplo:** Una recta cambia poco entre muestras pero puede errar sistemáticamente; un árbol profundo cambia mucho.

**Cuidado:** No siempre es un intercambio estricto: más datos pueden reducir la varianza sin subir el sesgo.

**Clases:** [Clase 051 — Desafíos del ML: overfitting, underfitting, datos insuficientes](../../classes/parte-1-machine-learning-clasico/051-desafios-del-ml-overfitting-underfitting-datos-insuficientes/README.md)

**Términos asociados:** [Overfitting](o.md#t-overfitting) · [Underfitting](u.md#t-underfitting) · [Regularización](r.md#t-regularizacion) · [Ruido](r.md#t-ruido)

**Contenidos asociados:** Datos insuficientes; Datos no representativos (sampling bias); Datos de mala calidad (outliers, NaN, ruido); Features irrelevantes / feature engineering; Overfitting; Underfitting; Regularización (L1/L2, early stopping, dropout)

**Fuentes de la clase 051:**

- Géron, **cap. 1** § "Main challenges of machine learning" y § "Testing and validating".
- [sklearn — Validation curves](https://scikit-learn.org/1.8/modules/learning_curve.html)
- [sklearn — Underfitting vs. overfitting](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_underfitting_overfitting.html)
- Banko & Brill (2001), *Scaling to very very large corpora for natural language disambiguation*.
- Halevy, Norvig & Pereira (2009), *The Unreasonable Effectiveness of Data*.

<a id="t-bicaic"></a>

## BIC / AIC

Puntajes que premian el ajuste y castigan la complejidad; menor es mejor.

BIC y AIC son criterios para comparar modelos probabilísticos equilibrando ajuste y complejidad. Parten de la verosimilitud y agregan una penalización por cantidad de parámetros; menor es mejor. BIC penaliza más cuando hay muchas muestras y tiende a elegir modelos más simples. En mezclas gaussianas ayudan a escoger la cantidad de componentes y el tipo de covarianza: ajustá varias combinaciones y compará sus valores.

**Cuidado:** Solo tiene sentido comparar valores calculados sobre los mismos datos; el valor aislado no dice si el modelo es bueno.

**Clases:** [Clase 098 — Gaussian Mixture Models](../../classes/parte-1-machine-learning-clasico/098-gaussian-mixture-models/README.md)

**Términos asociados:** [Componente](c.md#t-componente) · [Covarianza](c.md#t-covarianza) · [Log-loss](l.md#t-logloss) · [Regularización](r.md#t-regularizacion)

**Fuentes de la clase 098:**

- Géron, *Hands-On ML* (3ª ed.), cap. 9 § "Gaussian Mixtures".
- scikit-learn — [Gaussian Mixture Models](https://scikit-learn.org/1.8/modules/mixture.html).
- scikit-learn — [`GaussianMixture`](https://scikit-learn.org/1.8/modules/generated/sklearn.mixture.GaussianMixture.html) y [`BayesianGaussianMixture`](https://scikit-learn.org/1.8/modules/generated/sklearn.mixture.BayesianGaussianMixture.html).
- Bishop, *Pattern Recognition and Machine Learning*, cap. 9 (EM y mixtures).

<a id="t-bin"></a>

## Bin

Intervalo de un histograma; se cuenta cuántos datos caen dentro.

Es cada tramo en el que se divide un rango numérico para contar o resumir los casos que caen ahí. En histogramas define la resolución de la figura. En calibración se agrupan predicciones por probabilidad y se compara la probabilidad media de cada tramo con la frecuencia observada. Pueden ser de igual ancho o contener cantidades similares de datos. Probá más de una configuración.

**Ejemplo:** Agrupar edades en tramos de diez años para ver cuántas personas hay en cada uno.

**Cuidado:** Los resultados dependen de los bordes elegidos, y un tramo con pocos casos es muy ruidoso.

**Clases:** [Clase 036 — Matplotlib: line, scatter, bar, histogram, boxplot](../../classes/parte-0-prerrequisitos/036-matplotlib-line-scatter-bar-histogram-boxplot/README.md) · [Clase 076 — Calibración de probabilidades: Platt, isotonic, temperature scaling](../../classes/parte-1-machine-learning-clasico/076-calibracion-de-probabilidades-platt-isotonic/README.md)

**Términos asociados:** [Histogram](h.md#t-histogram) · [Reliability diagram](r.md#t-reliabilitydiagram) · [Calibración](c.md#t-calibracion) · [ECE](e.md#t-ece)

**Contenidos asociados:** Line: tendencias y series temporales; Scatter: relación entre dos variables; Bar y barh: categóricas; Histogram: distribución de una continua; Boxplot: distribución resumida + outliers; Errorbar y fill_between

**Fuentes de la clase 036:**

- VanderPlas, **cap. 4** §§ 4.2-4.5.
- [matplotlib gallery](https://matplotlib.org/3.10.8/gallery/index.html)

<a id="t-birchbalancediterativereducingandclusteringusinghierarchies"></a>

## BIRCH (Balanced Iterative Reducing and Clustering using Hierarchies)

Algoritmo de dos pasos para datasets enormes. (1) Recorre los datos una sola vez construyendo un **CF-tree** (Clustering Feature tree) que comprime puntos en sub-clusters compactos. (2) Aplica un clustering tradicional sobre los sub-clusters. Streaming-friendly (online). Hiperparámetros: `threshold` (radio máximo de un sub-cluster — más chico, más sub-clusters) y `branching_factor` (hijos máximos por nodo).

BIRCH está pensado para agrupar muchos datos sin compararlos todos entre sí. Recorre las filas y las resume en un árbol de subgrupos compactos, guardando estadísticas de cada uno; después puede agrupar esos resúmenes con otro método. Permite aprender por partes con partial_fit. Usalo con datasets grandes de dimensión moderada. El umbral controla cuán ancho puede ser cada subgrupo y branching_factor cuántos hijos admite un nodo.

**Cuidado:** Funciona peor con muchas dimensiones o grupos de formas irregulares, y el orden de llegada puede influir.

**Clases:** [Clase 097 — Agglomerative, BIRCH, Mean Shift, Affinity Propagation, Spectral](../../classes/parte-1-machine-learning-clasico/097-clustering-agglomerative-birch-mean-shift-affinity-propagation-spectra/README.md)

**Términos asociados:** [Clustering aglomerativo (jerárquico)](c.md#t-clusteringaglomerativojerarquico) · [Cluster](c.md#t-cluster) · [Online learning (incremental)](o.md#t-onlinelearningincremental) · [Centroide](c.md#t-centroide)

**Contenidos asociados:** **Agglomerative**; **BIRCH**; **Mean Shift**; **Affinity Propagation**; **Spectral**

**Fuentes de la clase 097:**

- Géron, *Hands-On ML*, **cap. 9** § *Other Clustering Algorithms*.
- [scikit-learn — Clustering overview (tabla comparativa)](https://scikit-learn.org/1.8/modules/clustering.html#overview-of-clustering-methods)
- [scipy `linkage` + `dendrogram`](https://docs.scipy.org/doc/scipy-1.18.0/reference/cluster.hierarchy.html)
- [Frey & Dueck (2007) — Affinity Propagation paper](https://www.science.org/doi/10.1126/science.1136800)
- [von Luxburg (2007) — A Tutorial on Spectral Clustering](https://arxiv.org/abs/0711.0189)

<a id="t-bleu"></a>

## BLEU

Métrica de coincidencia de n-gramas con una referencia.

Es una métrica automática para traducción: mide cuántos n-gramas de la salida coinciden con una o más referencias y penaliza respuestas demasiado cortas. Sirve para comparar sistemas sobre un mismo conjunto de prueba de forma rápida y repetible. No entiende significado: una traducción correcta con otras palabras puede puntuar bajo. Complementala con revisión humana y aplicá la misma tokenización al comparar.

**Cuidado:** Los puntajes calculados con distinta tokenización o referencias no son comparables.

**Clases:** [Clase 141 — Encoder-Decoder para traducción](../../classes/parte-2-deep-learning/141-encoder-decoder-para-traduccion/README.md)

**Términos asociados:** [N-grama](n.md#t-ngrama) · [Decoder](d.md#t-decoder) · [Greedy / beam search](g.md#t-greedybeamsearch) · [WER](w.md#t-wer)

**Fuentes de la clase 141:**

- Géron, **cap. 16** — *Encoder-Decoder Network for Neural Machine Translation*.
- Sutskever, Vinyals & Le (2014), *Sequence to Sequence Learning with Neural Networks*, NeurIPS.
- Cho et al. (2014), *Learning Phrase Representations using RNN Encoder-Decoder*.
- Papineni et al. (2002), *BLEU*, ACL.

<a id="t-bloque"></a>

## Bloque

Grupo de capas que se repite.

Las redes profundas se diseñan repitiendo módulos: un bloque agrupa varias capas, como convolución, normalización y activación, que se usan como unidad. Esto simplifica el diseño y permite escalar la profundidad variando cuántas veces se repite. Los bloques residuales, los de tipo Inception o las capas de un Transformer son ejemplos. Al programar, conviene encapsularlos en una función o clase para reutilizarlos.

**Cuidado:** La misma palabra se usa para otras cosas, como bloques de memoria o de bytes.

**Clases:** [Clase 130 — Arquitecturas CNN: LeNet, AlexNet, VGG, GoogLeNet, ResNet, Xception, SENet, EfficientNet, ConvNeXt](../../classes/parte-2-deep-learning/130-arquitecturas-cnn-lenet-alexnet-vgg-googlenet-resnet-xception-senet-ef/README.md) · [Clase 187 — Diseño experimental](../../classes/parte-3-estadistica-inferencial/187-diseno-experimental/README.md)

**Términos asociados:** [Arquitectura](a.md#t-arquitectura) · [Bloque residual](b.md#t-bloqueresidual) · [Capa](c.md#t-capa) · [Subclassing](s.md#t-subclassing)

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

<a id="t-bloqueresidual"></a>

## Bloque residual

`y = x + b(x)`: la entrada pasa directo y el bloque agrega una corrección.

Al apilar muchas capas, la señal y el gradiente se degradan y entrenar se vuelve difícil. El bloque residual calcula y = x + b(x): la entrada pasa intacta por un atajo y las capas internas solo aprenden una corrección. Si no hace falta corregir, b puede acercarse a cero. El atajo además da un camino directo al gradiente. Es la base de ResNet y de los Transformers.

**Cuidado:** Para sumar, x y b(x) tienen que tener la misma forma; si no, hay que proyectar el atajo.

**Clases:** [Clase 117 — Regularización moderna: Stochastic Depth, DropPath, LayerDrop](../../classes/parte-2-deep-learning/117-stochastic-depth-droppath-layerdrop/README.md)

**Términos asociados:** [Conexión residual](c.md#t-conexionresidual) · [Skip connection](s.md#t-skipconnection) · [Stochastic Depth](s.md#t-stochasticdepth) · [Bottleneck](b.md#t-bottleneck)

**Fuentes de la clase 117:**

- Huang et al. (2016), *Deep Networks with Stochastic Depth*, ECCV.
- Fan et al. (2020), *Reducing Transformer Depth on Demand with Structured Dropout (LayerDrop)*, ICLR.
- Touvron et al. (2021), *DeiT* — stochastic depth en ViT.
- [timm DropPath](https://timm.fast.ai/).

<a id="t-bm25"></a>

## BM25

Puntaje por coincidencia de palabras.

Es una función de ranking léxico: puntúa un documento según las palabras de la consulta que contiene. Premia los términos raros en la colección, hace que repetir una palabra sume cada vez menos y corrige por el largo del documento. No necesita entrenar redes ni calcular embeddings. Usalo como línea de base y para consultas con nombres propios, códigos o siglas, donde la búsqueda densa suele fallar. Combinado con embeddings forma la búsqueda híbrida.

**Ejemplo:** Buscar el código exacto de un error suele resolverse bien por coincidencia de palabras.

**Cuidado:** No reconoce sinónimos ni paráfrasis si no comparten términos.

**Clases:** [Clase 152 — RAG básico y embeddings (+ hybrid search, re-ranking, MCP)](../../classes/parte-2-deep-learning/152-rag-basico-y-embeddings/README.md)

**Términos asociados:** [Similitud coseno](s.md#t-similitudcoseno) · [Re-ranking](r.md#t-reranking) · [Recall@k](r.md#t-recallk)

**Fuentes de la clase 152:**

- Lewis et al. (2020), *Retrieval-Augmented Generation*, NeurIPS — paper original.
- Reimers & Gurevych (2019), *Sentence-BERT*, EMNLP.
- Robertson & Zaragoza (2009), *BM25 and Beyond*.
- Anthropic (2024), *Model Context Protocol* — <https://modelcontextprotocol.io/>.
- [LlamaIndex docs](https://docs.llamaindex.ai/), [LangChain docs](https://docs.langchain.com/).

<a id="t-boilerplate"></a>

## Boilerplate

Código repetido que casi no cambia entre proyectos.

Es el código que repetís casi igual en cada proyecto: el bucle de épocas, mover tensores al dispositivo, poner a cero gradientes, registrar métricas y guardar checkpoints. No aporta nada específico a tu modelo y es un lugar común para errores sutiles. Herramientas como PyTorch Lightning lo encapsulan para que escribas solo la lógica propia. Conviene entender primero el bucle manual, así sabés qué te está automatizando la herramienta.

**Clases:** [Clase 123 — PyTorch Lightning: Trainer, callbacks, distributed](../../classes/parte-2-deep-learning/123-pytorch-lightning-trainer-distribuido/README.md)

**Términos asociados:** [Trainer](t.md#t-trainer) · [Optimizer step](o.md#t-optimizerstep) · [Checkpoint](c.md#t-checkpoint) · [Callback](c.md#t-callback)

**Fuentes de la clase 123:**

- [Lightning docs](https://lightning.ai/docs/pytorch/2.5.6/).
- Falcon et al. (2019), *PyTorch Lightning*.
- W&B: <https://wandb.ai/>.

<a id="t-booleanmask"></a>

## Boolean mask

Array de bools del mismo shape que el original. `arr[mask]` extrae solo los elementos donde mask es True. Devuelve un nuevo array (copia, no vista).

Permite seleccionar datos por condición en lugar de por posición. Una comparación sobre un array produce otro de verdaderos y falsos; al usarlo como índice obtenés solo los que cumplen. Sirve para filtrar, contar o modificar valores. Como la extracción devuelve una copia, para cambiar el original asigná directamente con la máscara a la izquierda del signo igual. Es la base del filtrado.

**Ejemplo:** `temps[temps > 30]` entrega solo las temperaturas que superan 30.

**Cuidado:** Modificar el resultado filtrado y esperar que cambie el array original.

**Clases:** [Clase 018 — NumPy: boolean masks y fancy indexing](../../classes/parte-0-prerrequisitos/018-numpy-boolean-masks-y-fancy-indexing/README.md)

**Términos asociados:** [Máscara booleana](m.md#t-mascarabooleana) · [Copia](c.md#t-copia) · [Operadores bitwise vs lógicos](o.md#t-operadoresbitwisevslogicos)

**Contenidos asociados:** Comparaciones elementwise → arrays bool; `np.count_nonzero`, `np.sum` sobre bool; Combinar máscaras con `&`, `|`, `~`; Fancy indexing con array de índices; Vista vs copia; `np.where(cond)` (sin alternativas)

**Fuentes de la clase 018:**

- VanderPlas, **cap. 2** §§ 2.6, 2.7.
- [NumPy indexing user guide](https://numpy.org/doc/2.4/user/basics.indexing.html)

<a id="t-bootstrap"></a>

## Bootstrap

Técnica: resampleas con reemplazo del sample original B veces, recalculas el estadístico → obtienes distribución empírica del estimador. Sin asumir CLT ni normalidad.

Sirve para estimar cuánto variaría un estadístico si repitieras el muestreo, cuando no hay fórmula cómoda o no querés asumir una forma particular. Tomás tu muestra, sorteás con reemplazo otra del mismo tamaño, calculás el estadístico y repetís muchas veces. La dispersión de esos valores da errores estándar e intervalos. La misma idea de remuestrear alimenta el bagging, donde cada modelo se entrena con una muestra distinta.

**Ejemplo:** Para un intervalo de la mediana de tiempos de entrega, remuestreás las entregas y recalculás la mediana cada vez.

**Cuidado:** No corrige una muestra sesgada ni inventa información. En aprendizaje por refuerzo, bootstrap significa otra cosa: actualizar una estimación usando otra estimación.

**Clases:** [Clase 021 — NumPy: aleatoriedad y semillas](../../classes/parte-0-prerrequisitos/021-numpy-aleatoriedad-y-semillas/README.md) · [Clase 084 — Bagging y pasting](../../classes/parte-1-machine-learning-clasico/084-bagging-y-pasting/README.md) · [Clase 164 — TD Learning, Q-Learning, Deep Q-Networks](../../classes/parte-2-deep-learning/164-td-learning-q-learning-deep-q-networks/README.md)

**Términos asociados:** [Remuestra](r.md#t-remuestra) · [Con reemplazo](c.md#t-conreemplazo) · [Bagging (bootstrap aggregating)](b.md#t-baggingbootstrapaggregating) · [Error estándar](e.md#t-errorestandar) · [Error TD (`δ`)](e.md#t-errortd)

**Contenidos asociados:** `np.random.default_rng(seed)`; Distribuciones continuas: uniform, normal, exponential, gamma, beta; Distribuciones discretas: integers, binomial, poisson; `permutation` y `choice`; Reproducibilidad: por qué importa; Múltiples generadores independientes

**Fuentes de la clase 021:**

- [NumPy `random.Generator`](https://numpy.org/doc/2.4/reference/random/generator.html)
- [NEP 19 — Random number generator policy](https://numpy.org/neps/nep-0019-rng-policy.html)
- Press et al., *Numerical Recipes* 3e — cap. 7 *Random Numbers*.

<a id="t-border"></a>

## Border

Está al alcance de un core, pero no es core.

Un punto de borde está al alcance de un core, pero no tiene vecinos suficientes para serlo. DBSCAN lo incluye en el grupo sin usarlo para seguir creciendo. Sirve para delimitar la periferia: forma parte del cluster por proximidad a su zona densa, no por densidad propia. Si te interesa un núcleo muy confiable, podés analizar por separado los puntos centrales y tratar los de borde con más cautela.

**Cuidado:** No equivale a ruido, que ni siquiera está al alcance de un core.

**Clases:** [Clase 096 — DBSCAN](../../classes/parte-1-machine-learning-clasico/096-dbscan/README.md)

**Términos asociados:** [Border point](b.md#t-borderpoint) · [Core](c.md#t-core) · [`eps`](e.md#t-eps) · [Noise point (outlier)](n.md#t-noisepointoutlier)

**Contenidos asociados:** Intuición de densidad vs centroides; Hiperparámetros `eps` y `min_samples`; Core / border / noise points; k-distance plot para elegir `eps`; Etiqueta `-1` y detección de outliers; Limitaciones: densidad uniforme, curse of dimensionality; HDBSCAN como evolución

**Fuentes de la clase 096:**

- Géron, **cap. 9** § "DBSCAN".
- [scikit-learn DBSCAN user guide](https://scikit-learn.org/1.8/modules/clustering.html#dbscan)
- [HDBSCAN docs](https://hdbscan.readthedocs.io/) (scikit-learn ya incluye `sklearn.cluster.HDBSCAN`)
- Ester et al. (1996), *A Density-Based Algorithm for Discovering Clusters in Large Spatial Databases with Noise* — paper original.

<a id="t-borderpoint"></a>

## Border point

Punto que está dentro del `eps` de un core, pero él mismo no tiene `min_samples` vecinos. Pertenece al cluster pero no propaga.

Un border point está dentro del radio de algún punto central, pero no tiene suficientes vecinos para ser central él mismo. Pertenece al grupo, aunque desde él no se sigue expandiendo. Representa la periferia del cluster y evita que zonas poco densas conecten grupos grandes. Al revisar resultados, muchos puntos de borde pueden indicar límites difusos o parámetros ajustados muy justo.

**Cuidado:** Si queda al alcance de cores de dos grupos distintos, su asignación puede depender del orden de procesamiento.

**Clases:** [Clase 096 — DBSCAN](../../classes/parte-1-machine-learning-clasico/096-dbscan/README.md)

**Términos asociados:** [Core point](c.md#t-corepoint) · [Noise point (outlier)](n.md#t-noisepointoutlier) · [Density-reachable](d.md#t-densityreachable) · [Border](b.md#t-border)

**Contenidos asociados:** Intuición de densidad vs centroides; Hiperparámetros `eps` y `min_samples`; Core / border / noise points; k-distance plot para elegir `eps`; Etiqueta `-1` y detección de outliers; Limitaciones: densidad uniforme, curse of dimensionality; HDBSCAN como evolución

**Fuentes de la clase 096:**

- Géron, **cap. 9** § "DBSCAN".
- [scikit-learn DBSCAN user guide](https://scikit-learn.org/1.8/modules/clustering.html#dbscan)
- [HDBSCAN docs](https://hdbscan.readthedocs.io/) (scikit-learn ya incluye `sklearn.cluster.HDBSCAN`)
- Ester et al. (1996), *A Density-Based Algorithm for Discovering Clusters in Large Spatial Databases with Noise* — paper original.

<a id="t-bottleneck"></a>

## Bottleneck

Bloque que achica canales, opera y vuelve a expandir.

Una convolución sobre muchos canales es cara. El bloque bottleneck primero reduce los canales con convoluciones de uno por uno, hace la operación costosa en ese espacio angosto y vuelve a expandirlos. Así permite redes más profundas con menos cómputo y parámetros. Aparece en las versiones profundas de ResNet. No lo confundas con el cuello de botella de rendimiento de un pipeline, que es la etapa más lenta.

**Cuidado:** Reducir demasiado los canales puede perder información útil.

**Clases:** [Clase 130 — Arquitecturas CNN: LeNet, AlexNet, VGG, GoogLeNet, ResNet, Xception, SENet, EfficientNet, ConvNeXt](../../classes/parte-2-deep-learning/130-arquitecturas-cnn-lenet-alexnet-vgg-googlenet-resnet-xception-senet-ef/README.md)

**Términos asociados:** [Bloque residual](b.md#t-bloqueresidual) · [Depthwise-separable](d.md#t-depthwiseseparable) · [Canal](c.md#t-canal) · [Arquitectura](a.md#t-arquitectura)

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

<a id="t-boundingbox"></a>

## Bounding box

Rectángulo que encierra un objeto.

Para detectar no alcanza con decir qué hay: también hay que decir dónde. La bounding box es un rectángulo que encierra un objeto, descrito por esquinas o por centro, ancho y alto, a veces en píxeles y a veces normalizado. El detector predice cajas junto con clases y puntajes. Es más barata de anotar que una máscara, aunque menos precisa con formas irregulares.

**Cuidado:** Confundir los formatos de coordenadas produce cajas desplazadas sin que aparezca un error.

**Clases:** [Clase 132 — Localización, detección, segmentación (+ DETR, Segment Anything, YOLOv11)](../../classes/parte-2-deep-learning/132-localizacion-deteccion-yolo-faster-r-cnn-segmentacion-semantica/README.md)

**Términos asociados:** [IoU](i.md#t-iou) · [NMS](n.md#t-nms) · [Etiqueta YOLO](e.md#t-etiquetayolo) · [AP y mAP](a.md#t-apymap)

**Fuentes de la clase 132:**

- Géron, **cap. 14** — *Object Detection* y *Semantic Segmentation*.
- Carion et al. (2020), *End-to-End Object Detection with Transformers (DETR)*, ECCV.
- Kirillov et al. (2023), *Segment Anything*, ICCV.
- Ravi et al. (2024), *SAM 2: Segment Anything in Images and Videos*, Meta.
- [Ultralytics YOLOv11 docs](https://docs.ultralytics.com/).
- [Segment Anything project](https://segment-anything.com/).

<a id="t-boxplot"></a>

## Boxplot

Resumen de distribución: mediana (línea), Q1-Q3 (caja), whiskers (1.5×IQR), outliers (puntos). Útil para comparar muchos grupos rápido.

Resume una distribución en pocos elementos: mediana, caja entre el primer y tercer cuartil, bigotes y puntos alejados. Permite comparar muchos grupos en poco espacio. Los bigotes llegan hasta el último dato dentro de una vez y media el rango intercuartílico desde la caja. Cuando importa la forma detallada, complementalo con histogramas o puntos individuales. Mostrá también el tamaño de cada grupo.

**Ejemplo:** Comparar tiempos de entrega entre varias sucursales en una sola figura.

**Cuidado:** No muestra si hay dos picos, y los puntos marcados como atípicos no son necesariamente errores.

**Clases:** [Clase 036 — Matplotlib: line, scatter, bar, histogram, boxplot](../../classes/parte-0-prerrequisitos/036-matplotlib-line-scatter-bar-histogram-boxplot/README.md)

**Términos asociados:** [Cuartil](c.md#t-cuartil) · [IQR](i.md#t-iqr) · [Outlier](o.md#t-outlier) · [Histogram](h.md#t-histogram) · [Mediana](m.md#t-mediana)

**Contenidos asociados:** Line: tendencias y series temporales; Scatter: relación entre dos variables; Bar y barh: categóricas; Histogram: distribución de una continua; Boxplot: distribución resumida + outliers; Errorbar y fill_between

**Fuentes de la clase 036:**

- VanderPlas, **cap. 4** §§ 4.2-4.5.
- [matplotlib gallery](https://matplotlib.org/3.10.8/gallery/index.html)

<a id="t-bpr"></a>

## BPR

Pide que lo visto puntúe más que algo no visto.

El ranking bayesiano personalizado entrena para ordenar y no para predecir notas, lo que encaja con feedback implícito. Toma tripletas de usuario, ítem visto e ítem no visto, y ajusta los vectores para que el primero puntúe más, maximizando el logaritmo de la sigmoide de la diferencia. Los pares mal ordenados reciben correcciones mayores. Se entrena con descenso de gradiente y muestreo de negativos.

**Ejemplo:** Si la diferencia entre puntajes es cero, el tamaño de la corrección es 0,5.

**Cuidado:** El ítem muestreado como negativo puede ser algo que habría gustado.

**Clases:** [Clase 222 — Librerías: LightFM, Implicit, Surprise](../../classes/parte-6-sistemas-de-recomendacion/222-librerias-lightfm-implicit-surprise/README.md)

**Términos asociados:** [Implícito](i.md#t-implicito) · [`P` y `Q`](p.md#t-pyq) · [Top-N](t.md#t-topn) · [Feedback implícito](f.md#t-feedbackimplicito)

**Contenidos asociados:** Surprise: explicit, didáctica; Implicit: ALS/BPR Cython; LightFM: CF + features; TF Recommenders + Spotlight; Spark `pyspark.ml.recommendation.ALS`; Vector DBs (FAISS, Milvus, Pinecone)

**Fuentes de la clase 222:**

- [Surprise docs](https://surprise.readthedocs.io/).
- [Implicit docs](https://implicit.readthedocs.io/) + [GitHub](https://github.com/benfred/implicit).
- [LightFM docs](https://making.lyst.com/lightfm/docs/home.html).
- [TensorFlow Recommenders](https://www.tensorflow.org/recommenders) — two-tower + ranking.
- [FAISS docs](https://github.com/facebookresearch/faiss) — vector similarity search.

<a id="t-bptt"></a>

## BPTT

Backpropagation aplicado a la red "desenrollada" en el tiempo.

Backpropagation Through Time permite entrenar redes recurrentes. Se imagina la red desenrollada: una copia de la celda por cada paso, todas con los mismos pesos, y se propaga el error desde el final hacia atrás. En secuencias largas es costoso en memoria y los gradientes pueden explotar o desvanecerse; por eso se recorta el gradiente, se trunca el número de pasos o se usan celdas con compuertas como LSTM y GRU.

**Cuidado:** Truncar limita hasta dónde el entrenamiento puede aprender dependencias.

**Clases:** [Clase 135 — RNNs: neuronas recurrentes, BPTT](../../classes/parte-2-deep-learning/135-rnns-neuronas-recurrentes-bptt/README.md)

**Términos asociados:** [Backpropagation](b.md#t-backpropagation) · [Pesos compartidos](p.md#t-pesoscompartidos) · [Clipping](c.md#t-clipping) · [Cell state (`c_t`)](c.md#t-cellstatect)

**Fuentes de la clase 135:**

- Géron, **cap. 15** — *Recurrent Neural Networks*.
- Pascanu et al. (2013), *On the difficulty of training RNNs*.
- [Keras RNN guide](https://keras.io/guides/working_with_rnns/).

<a id="t-branchrama"></a>

## Branch (rama)

Puntero móvil a un commit. Mover el puntero es barato. `HEAD` apunta a la rama actual. La rama `main` no es especial; solo es la rama por defecto del proyecto.

Permite desarrollar una idea sin alterar la línea principal. Una rama es solo una referencia a un commit que avanza cuando agregás otros, por eso crearla cuesta casi nada. `HEAD` indica en cuál estás parado. Usá una por tarea o experimento; cuando funciona, la integrás mediante merge o rebase, y si no, la descartás. Mantenerlas cortas reduce conflictos, porque la base cambia menos mientras trabajás.

**Ejemplo:** `git switch -c prueba-nuevo-modelo` crea una rama para experimentar sin tocar `main`.

**Cuidado:** Pensar que una rama es una copia de la carpeta; al cambiar de rama, git actualiza los mismos archivos.

**Clases:** [Clase 003 — Git y GitHub para data scientists](../../classes/parte-0-prerrequisitos/003-git-y-github-para-data-scientists/README.md)

**Términos asociados:** [Rama](r.md#t-rama) · [Commit](c.md#t-commit) · [Merge vs Rebase](m.md#t-mergevsrebase)

**Contenidos asociados:** Modelo de git: working tree → staging → repo → remote; Commits atómicos + mensajes convencionales; Branches y merge vs rebase; `.gitignore` para data science; Conflictos: anatomía y resolución; Pull Requests + review en GitHub; `git reflog` — la red de seguridad

**Fuentes de la clase 003:**

- [Pro Git book](https://git-scm.com/book) — cap. 2 *Git Basics*, cap. 3 *Branching*.
- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub CLI manual](https://cli.github.com/manual/)

<a id="t-breakpoint"></a>

## Breakpoint

Marca en una línea (F9) que pausa la ejecución cuando llega ahí. Permite inspeccionar variables, paso a paso, evaluar expresiones — mil veces más eficiente que `print`.

Detiene el programa justo antes de la línea elegida para que mires qué valores tiene todo en ese momento. Desde la pausa podés avanzar línea por línea, entrar en funciones y evaluar expresiones. Sirve cuando el resultado es incorrecto y no sabés en qué paso se desvió. En un editor se marca al costado del número de línea; en código existe además la función `breakpoint()`, que abre el depurador de consola.

**Ejemplo:** Ponés uno dentro del bucle y observás en qué fila el total toma un valor inesperado.

**Cuidado:** Ejecutar sin modo depuración y creer que el editor ignora la marca.

**Clases:** [Clase 005 — VS Code / Cursor para Python y Jupyter](../../classes/parte-0-prerrequisitos/005-vs-code-cursor-para-python-y-jupyter/README.md)

**Términos asociados:** [pdb / `%debug`](p.md#t-pdbdebug) · [`launch.json`](l.md#t-launchjson) · [Editor](e.md#t-editor)

**Contenidos asociados:** Selección de intérprete por workspace; Debugger gráfico vs `print`; Notebooks nativos en VS Code; ruff = linter + formatter en uno; Tests integrados (`pytest`); Extensiones esenciales; Cursor: cuándo sí

**Fuentes de la clase 005:**

- [VS Code Python docs](https://code.visualstudio.com/docs/python/python-tutorial)
- [VS Code Jupyter docs](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)
- [ruff docs](https://docs.astral.sh/ruff/)
- [Cursor docs](https://docs.cursor.com/)

<a id="t-brechagap"></a>

## Brecha (*gap*)

Validación menos entrenamiento.

Cuantifica cuánto peor le va al modelo fuera de lo que vio. Restás el error de entrenamiento al de validación; una distancia grande suele indicar sobreajuste, y puede reducirse con más datos, regularización o un modelo más simple. Miralo en curvas de aprendizaje junto al nivel absoluto: una brecha chica con ambos errores altos señala subajuste. Una diferencia también puede venir de distribuciones distintas entre particiones.

**Clases:** [Clase 072 — Curvas de aprendizaje y bias-variance tradeoff](../../classes/parte-1-machine-learning-clasico/072-curvas-de-aprendizaje-bias-variance/README.md)

**Términos asociados:** [Error de entrenamiento](e.md#t-errordeentrenamiento) · [Error de validación](e.md#t-errordevalidacion) · [Generalization gap](g.md#t-generalizationgap) · [Learning curve](l.md#t-learningcurve)

**Fuentes de la clase 072:**

- Géron, A. *Hands-On Machine Learning*, 3ª ed., **cap. 4 — "Learning Curves"** y **cap. 7 — "Bias/Variance Tradeoff"**.
- scikit-learn user guide: [Validation curves: plotting scores to evaluate models](https://scikit-learn.org/1.8/modules/learning_curve.html).
- API: [`sklearn.model_selection.learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html).

<a id="t-brier"></a>

## Brier

Promedio de `(p − y)²`; menor es mejor.

Mide la distancia entre las probabilidades predichas y lo que ocurrió, codificado como cero o uno, promediando los cuadrados. Cuanto menor, mejor. Es fácil de calcular y permite comparar antes y después de calibrar sobre el mismo conjunto de prueba. Como mezcla calibración y separación en un número, acompañalo con el diagrama de confiabilidad y el AUC para saber qué cambió.

**Clases:** [Clase 076 — Calibración de probabilidades: Platt, isotonic, temperature scaling](../../classes/parte-1-machine-learning-clasico/076-calibracion-de-probabilidades-platt-isotonic/README.md)

**Términos asociados:** [Brier score](b.md#t-brierscore) · [ECE](e.md#t-ece) · [Discriminación](d.md#t-discriminacion) · [Log-loss](l.md#t-logloss)

**Fuentes de la clase 076:**

- Platt (1999), *Probabilistic Outputs for Support Vector Machines*.
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML.
- Guo et al. (2017), *On Calibration of Modern Neural Networks*, ICML.
- [sklearn calibration docs](https://scikit-learn.org/1.8/modules/calibration.html).

<a id="t-brierscore"></a>

## Brier score

`mean((p - y)^2)`. MSE entre probabilidades y labels 0/1. Resume calibración + discriminación en un escalar. Menor = mejor.

Evalúa probabilidades binarias con el promedio de los cuadrados de la diferencia entre lo predicho y lo ocurrido. Cero es perfecto y menor es mejor. Combina calibración y capacidad de separar, y castiga los errores confiados de manera acotada, a diferencia del log-loss. Usalo para comparar modelos probabilísticos sobre los mismos datos. Su valor depende de la prevalencia, así que compará con una predicción constante.

**Cuidado:** Un Brier menor no garantiza por sí solo una mejor calibración.

**Clases:** [Clase 075 — Regresión logística binaria y softmax](../../classes/parte-1-machine-learning-clasico/075-regresion-logistica-binaria-y-softmax/README.md)

**Términos asociados:** [Brier](b.md#t-brier) · [Calibración](c.md#t-calibracion) · [Log-loss (cross-entropy binaria)](l.md#t-loglosscrossentropybinaria) · [Reliability diagram](r.md#t-reliabilitydiagram)

**Contenidos asociados:** Sigmoide y log-odds; Log-loss (cross-entropy binaria); Regularización (`C`, `penalty`); Softmax para multiclase; Softmax vs one-vs-rest; Predict_proba y calibración

**Fuentes de la clase 075:**

- Géron, **cap. 4** § *Logistic Regression* y § *Softmax Regression*.
- [sklearn — Probability calibration](https://scikit-learn.org/1.8/modules/calibration.html)
- [sklearn — `LogisticRegression`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LogisticRegression.html)
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML — paper canónico sobre Platt vs isotonic en RF, SVM, boosting, NB.
- Guo et al. (2017), *On Calibration of Modern Neural Networks* — temperature scaling.

<a id="t-broadcasting"></a>

## Broadcasting

Mecanismo por el que NumPy opera arrays de shapes distintos **sin copiar memoria**, estirando virtualmente las dimensiones de tamaño 1. Lo que hace posible `X - X.mean(axis=0)` (centrado por columna) en una línea sin loops.

Permite combinar arrays de formas distintas sin repetir datos a mano. NumPy alinea las shapes desde la derecha y, donde una dimensión vale 1 o falta, actúa como si repitiera ese valor. Sirve para sumar un número a todo, restar la media por columna o multiplicar por un factor por fila. Revisá la forma resultante: una operación válida puede no ser la que querías.

**Ejemplo:** Una matriz `(4, 3)` menos un vector `(3,)` resta un valor a cada columna.

**Cuidado:** Aunque no copie las entradas, el resultado puede ser enorme y agotar la memoria.

**Clases:** [Clase 017 — NumPy: broadcasting](../../classes/parte-0-prerrequisitos/017-numpy-broadcasting/README.md) · [Clase 118 — TensorFlow: tensores, variables, operaciones](../../classes/parte-2-deep-learning/118-tensorflow-tensores-variables-operaciones/README.md)

**Términos asociados:** [Regla 1 — padding por la izquierda](r.md#t-regla1paddingporlaizquierda) · [Regla 2 — estirar dim 1](r.md#t-regla2estirardim1) · [Regla 3 — fallo](r.md#t-regla3fallo) · [`np.newaxis` (alias `None`)](n.md#t-npnewaxisaliasnone)

**Contenidos asociados:** Las 3 reglas; Vector + matriz; `np.newaxis` / `None`; Caso canónico: centrar/escalar; Outer product sin loop; ValueError común: "operands could not be broadcast together"

**Fuentes de la clase 017:**

- VanderPlas, **cap. 2** § 2.5 *Broadcasting*.
- [NumPy broadcasting docs](https://numpy.org/doc/2.4/user/basics.broadcasting.html)

<a id="t-buffer"></a>

## Buffer

Espacio temporal que retiene algunos elementos.

Es una zona de espera que desacopla etapas o permite operar sin tener todo el dataset a mano. En el mezclado de tf.data, se llena con una cantidad de elementos, se elige uno al azar y se repone con el siguiente. En prefetch guarda lotes ya preparados. Un buffer más grande mejora la mezcla, pero ocupa más memoria y tarda más en llenarse.

**Cuidado:** Un buffer de shuffle chico sobre datos ordenados por clase apenas los mezcla.

**Clases:** [Clase 124 — tf.data API](../../classes/parte-2-deep-learning/124-tf-data-api/README.md)

**Términos asociados:** [Prefetch](p.md#t-prefetch) · [Pipeline de datos](p.md#t-pipelinededatos) · [Shuffle](s.md#t-shuffle) · [Cache](c.md#t-cache)

**Fuentes de la clase 124:**

- Géron, **cap. 13** — *The Data API*.
- [TF — tf.data: Build TensorFlow input pipelines](https://www.tensorflow.org/guide/data).
- [TF — Better performance with the tf.data API](https://www.tensorflow.org/guide/data_performance).

<a id="t-builder"></a>

## Builder

El objeto que sabe descargar y preparar un dataset.

En TensorFlow Datasets, el builder es el objeto que encapsula todo sobre un dataset: de dónde descargarlo, cómo convertirlo a un formato propio, qué particiones tiene y qué características ofrece. Podés consultar su información antes de bajar nada pesado, preparar los datos y luego leerlos. Usalo en lugar de tfds.load cuando querés controlar esos pasos por separado o crear tu propio dataset reutilizable.

**Cuidado:** La primera preparación puede tardar; luego se reutiliza lo guardado en disco.

**Clases:** [Clase 127 — TensorFlow Datasets (TFDS)](../../classes/parte-2-deep-learning/127-tensorflow-datasets-tfds/README.md)

**Términos asociados:** [Catálogo](c.md#t-catalogo) · [Split](s.md#t-split) · [Metadata](m.md#t-metadata) · [Versión](v.md#t-version)

**Fuentes de la clase 127:**

- Géron, **cap. 13** — *The TensorFlow Datasets (TFDS) Project*.
- [TFDS catalog](https://www.tensorflow.org/datasets/catalog/overview).
- [Hugging Face datasets](https://huggingface.co/docs/datasets/).

<a id="t-businesssuccesscriteria"></a>

## Business success criteria

Métricas en términos del negocio (dinero, conversión, tiempo, NPS) acordadas con stakeholders **antes** de modelar. Distintas de métricas técnicas (accuracy, F1, RMSE). Sin ellas, no hay forma objetiva de cerrar la fase de Evaluation.

Sin una meta acordada, cualquier resultado puede presentarse como éxito o como fracaso. Estos criterios fijan, antes de modelar y junto a los interesados, qué efecto medible en dinero, conversión, tiempo u otro indicador justificará la solución, y en qué plazo. Después, en la evaluación, se contrasta contra ellos. Usalos para conectar la métrica técnica con una decisión real y para saber cuándo dejar de optimizar.

**Cuidado:** Mejorar una métrica técnica no implica que se cumpla el criterio de negocio.

**Clases:** [Clase 061 — CRISP-DM como framework metodológico](../../classes/parte-1-machine-learning-clasico/061-crisp-dm-como-framework-metodologico/README.md)

**Términos asociados:** [Criterio de éxito de negocio](c.md#t-criteriodeexitodenegocio) · [Métrica técnica](m.md#t-metricatecnica) · [Evaluation](e.md#t-evaluation) · [Business Understanding](b.md#t-businessunderstanding)

**Contenidos asociados:** Business Understanding; Data Understanding; Data Preparation; Modeling; Evaluation; Deployment; Iteración + comparación TDSP / ML lifecycle

**Fuentes de la clase 061:**

- [CRISP-DM 1.0 step-by-step data mining guide](https://www.kde.cs.uni-kassel.de/wp-content/uploads/lehre/ws2012-13/kdd/files/CRISPWP-0800.pdf)
- Géron, **cap. 2** *End-to-End Machine Learning Project*.
- [Microsoft Team Data Science Process (TDSP)](https://learn.microsoft.com/en-us/azure/architecture/data-science-process/overview)
- [Google ML Lifecycle / MLOps levels](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)

<a id="t-businessunderstanding"></a>

## Business Understanding

Fase 1. Traduce el problema de negocio a un problema de DS. Entregables: objetivos de negocio, criterios de éxito del negocio (ej. "reducir churn 5pp en 6 meses"), inventario de recursos, plan de proyecto. Sin esto, todo lo demás es ejercicio académico.

Evita construir un modelo excelente para el problema equivocado. En esta fase conversás con quienes toman decisiones, definís el objetivo del negocio, cómo se medirá el éxito, qué recursos y restricciones existen y cómo se traduce todo en una tarea de datos. Hacela antes de tocar datos y volvé a ella cuando lo aprendido después muestre que el alcance no es viable. A veces la conclusión correcta es que no hace falta machine learning.

**Clases:** [Clase 061 — CRISP-DM como framework metodológico](../../classes/parte-1-machine-learning-clasico/061-crisp-dm-como-framework-metodologico/README.md)

**Términos asociados:** [CRISP-DM](c.md#t-crispdm) · [Business success criteria](b.md#t-businesssuccesscriteria) · [Data Understanding](d.md#t-dataunderstanding) · [Entregable](e.md#t-entregable)

**Contenidos asociados:** Business Understanding; Data Understanding; Data Preparation; Modeling; Evaluation; Deployment; Iteración + comparación TDSP / ML lifecycle

**Fuentes de la clase 061:**

- [CRISP-DM 1.0 step-by-step data mining guide](https://www.kde.cs.uni-kassel.de/wp-content/uploads/lehre/ws2012-13/kdd/files/CRISPWP-0800.pdf)
- Géron, **cap. 2** *End-to-End Machine Learning Project*.
- [Microsoft Team Data Science Process (TDSP)](https://learn.microsoft.com/en-us/azure/architecture/data-science-process/overview)
- [Google ML Lifecycle / MLOps levels](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)

<a id="t-busquedabinaria"></a>

## Búsqueda binaria

Encontrar un lugar descartando la mitad en cada paso.

Aprovecha que los datos están ordenados. Mira el elemento del medio, decide en qué mitad puede estar lo buscado y repite sobre esa mitad. Al duplicar los datos solo hace falta aproximadamente un paso más. Usala cuando hacés muchas búsquedas sobre una secuencia ordenada. En Python tenés el módulo `bisect` y en NumPy `searchsorted`. Ordenar solo para una búsqueda no conviene.

**Ejemplo:** Buscar una palabra en un diccionario abriendo por la mitad y descartando el lado que no corresponde.

**Cuidado:** Aplicarla a datos desordenados da resultados incorrectos sin aviso.

**Clases:** [Clase 019 — NumPy: ordenamiento y búsqueda](../../classes/parte-0-prerrequisitos/019-numpy-ordenamiento-y-busqueda/README.md)

**Términos asociados:** [`np.searchsorted`](n.md#t-npsearchsorted) · [Ordenar](o.md#t-ordenar)

**Contenidos asociados:** `np.sort` vs `arr.sort()`; `argsort`: el truco del top-K; Ordenamiento por eje; `np.partition` para top-K; `np.searchsorted` — binaria O(log n); `np.unique`

**Fuentes de la clase 019:**

- VanderPlas, **cap. 2** § 2.8.
- [NumPy sorting reference](https://numpy.org/doc/2.4/reference/routines.sort.html)

<a id="t-byte"></a>

## Byte

La unidad de memoria; son 8 bits.

Es la medida con la que se cuenta cuánta memoria ocupan los datos. Ocho bits permiten representar 256 combinaciones distintas. En arrays, el tipo determina cuántos bytes usa cada elemento, y multiplicando por la cantidad obtenés el tamaño de los datos. Conviene estimarlo antes de cargar o crear algo muy grande. El atributo `nbytes` de un array lo informa directamente.

**Ejemplo:** Un elemento `float64` ocupa 8 bytes y uno `uint8`, 1.

**Cuidado:** Confundir bits con bytes al comparar tamaños.

**Clases:** [Clase 014 — NumPy: tipos, creación, atributos](../../classes/parte-0-prerrequisitos/014-numpy-tipos-creacion-atributos/README.md)

**Términos asociados:** [`dtype`](d.md#t-dtype) · [Codificación](c.md#t-codificacion) · [`ndarray`](n.md#t-ndarray)

**Contenidos asociados:** `ndarray`: memoria contigua + dtype fijo; Creación: `array`, `zeros`, `arange`, `linspace`; `dtype`: int8/16/32/64, float32/64, bool; Atributos: shape, dtype, ndim, size, nbytes; `astype` y promoción de tipos; `random` moderno: `default_rng(seed)`

**Fuentes de la clase 014:**

- VanderPlas, **cap. 2**, §§ 2.1–2.2 *Understanding Data Types* + *The Basics of NumPy Arrays*.
- [NumPy user guide — Array creation](https://numpy.org/doc/2.4/user/basics.creation.html)
- [NumPy dtypes](https://numpy.org/doc/2.4/reference/arrays.dtypes.html)
- [`Generator` random API](https://numpy.org/doc/2.4/reference/random/generator.html)
