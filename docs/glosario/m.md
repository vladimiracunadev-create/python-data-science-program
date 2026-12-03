# Glosario — M

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-macrovsmicroaveraging"></a>

## Macro vs micro averaging

**Macro** = promedio simple de la métrica calculada por clase (cada clase pesa igual; bueno con desbalance si querés tratar todas las clases por igual). **Micro** = suma global de TP/FP/FN y luego cálculo (cada **muestra** pesa igual; bueno cuando importa el volumen total).

Define cómo convertir métricas de varias clases en un único número, y la elección cambia la conclusión. Macro calcula la métrica de cada clase y las promedia por igual, de modo que las raras pesan tanto como las frecuentes. Micro suma primero los aciertos y errores de todas y después calcula, dando más influencia a las clases abundantes. Elegí según qué querés proteger e informá también los valores por clase.

**Cuidado:** En multiclase de una sola etiqueta, precision, recall y F1 micro coinciden con accuracy.

**Clases:** [Clase 067 — Clasificación multiclase, multilabel, multioutput](../../classes/parte-1-machine-learning-clasico/067-clasificacion-multiclase-multilabel-multioutput/README.md)

**Términos asociados:** [Clasificación multiclase](c.md#t-clasificacionmulticlase) · [Soporte](s.md#t-soporte) · [Clase minoritaria](c.md#t-claseminoritaria) · [Hamming loss](h.md#t-hammingloss)

**Contenidos asociados:** Multiclase: definición y clasificadores nativos; `OneVsRestClassifier` (OvR); `OneVsOneClassifier` (OvO); Multilabel: `y` es matriz binaria K-dim; Métricas multilabel: hamming loss, macro/micro F1; Multioutput: `MultiOutputClassifier` / `MultiOutputRegressor`

**Fuentes de la clase 067:**

- Géron, **cap. 3** § *Multiclass / Multilabel / Multioutput Classification*.
- [sklearn — Multiclass and multioutput algorithms](https://scikit-learn.org/1.8/modules/multiclass.html)
- [sklearn — `MultiOutputClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.multioutput.MultiOutputClassifier.html)
- [sklearn — Métricas de clasificación (`hamming_loss`, `f1_score`)](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)

<a id="t-mae"></a>

## MAE

Promedio de los errores en valor absoluto.

El error absoluto medio promedia cuánto se alejan las predicciones de los valores reales, sin importar el signo. Queda en las unidades del objetivo y es fácil de explicar. A diferencia de RMSE, no amplifica los errores grandes, por lo que es menos sensible a atípicos. Usalo cuando el costo del error crece de forma proporcional. Compará contra una referencia simple sobre el mismo período o partición.

**Ejemplo:** `mean_absolute_error(y_val, pred)`

**Cuidado:** No muestra si el modelo sobreestima o subestima de forma sistemática; mirá también los residuos.

**Clases:** [Clase 053 — Validación temporal: TimeSeriesSplit, walk-forward, blocking](../../classes/parte-1-machine-learning-clasico/053-validacion-temporal-timeseries-walk-forward/README.md)

**Términos asociados:** [RMSE](r.md#t-rmse) · [Métrica vs función de costo](m.md#t-metricavsfunciondecosto) · [Baseline](b.md#t-baseline)

**Fuentes de la clase 053:**

- Bergmeir & Benítez (2012), *On the use of cross-validation for time series predictor evaluation*.
- López de Prado (2018), *Advances in Financial Machine Learning*, cap. 7.
- [`sklearn.model_selection.TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html).
- Hyndman & Athanasopoulos, *Forecasting: Principles and Practice*.

<a id="t-magic"></a>

## Magic

Comando especial de IPython, no de Python. Empieza con `%` (afecta una línea) o `%%` (afecta la celda entera). Ejemplos: `%timeit`, `%matplotlib inline`, `%%time`, `%debug`. No funcionan fuera de IPython/Jupyter.

Son atajos que IPython agrega para tareas del trabajo interactivo que Python por sí solo no resuelve con una línea: medir tiempos, configurar gráficos, depurar o recargar módulos. El prefijo `%` actúa sobre una línea y `%%` sobre la celda completa, y en ese caso va en la primera línea. Usalos mientras explorás en notebooks. Si el código va a terminar en un script, reemplazalos por Python estándar, porque ahí no existen.

**Ejemplo:** `%load_ext autoreload` seguido de `%autoreload 2` recarga tus módulos cuando los editás.

**Cuidado:** Copiar un notebook a un `.py` con magics adentro produce un error de sintaxis.

**Clases:** [Clase 002 — Jupyter y JupyterLab — kernels, magics, debugging, profiling](../../classes/parte-0-prerrequisitos/002-jupyter-y-jupyterlab-kernels-magics-debugging-profiling/README.md)

**Términos asociados:** [Notebook](n.md#t-notebook) · [`%timeit` vs `%%time`](simbolos.md#t-timeitvstime) · [pdb / `%debug`](p.md#t-pdbdebug) · [Celda](c.md#t-celda)

**Contenidos asociados:** Kernel ↔ frontend ↔ servidor; Modo comando vs modo edición + atajos; Magics line (`%`) vs cell (`%%`); `%timeit` y `%%time`; `%debug` + pdb; `%prun` y `%lprun`; Registro de kernels por venv

**Fuentes de la clase 002:**

- VanderPlas, **cap. 1** — *IPython: Beyond Normal Python*.
- [IPython magics reference](https://ipython.readthedocs.io/en/9.12.0/interactive/magics.html)
- [JupyterLab user guide](https://jupyterlab.readthedocs.io/)

<a id="t-makefile"></a>

## `Makefile`

Archivo con "recetas" nombradas (`make data`, `make train`). Escrito en tabs (no espacios), las dependencias se declaran arriba (`target: dep1 dep2`). En proyectos DS funciona como interfaz humana a comandos típicos.

Resuelve el olvido de comandos largos y del orden en que se ejecutan. Escribís objetivos con nombre, sus dependencias y las órdenes que los construyen; después alcanza con `make` y el nombre. Make puede saltear un objetivo basado en archivos si ya está actualizado respecto de sus dependencias. Usalo como índice de las tareas del proyecto, como preparar datos, entrenar o probar. En Windows normalmente hay que instalar Make aparte.

**Ejemplo:** Un objetivo `train` depende de `data`, así que primero prepara los datos y luego entrena.

**Cuidado:** Indentar las órdenes con espacios en lugar de tabulaciones provoca un error de separador.

**Clases:** [Clase 004 — Estructura reproducible de proyecto (cookiecutter-data-science)](../../classes/parte-0-prerrequisitos/004-estructura-reproducible-de-proyecto-cookiecutter-data-science/README.md)

**Términos asociados:** [Pipeline](p.md#t-pipeline) · [Terminal](t.md#t-terminal) · [Reproducible](r.md#t-reproducible)

**Contenidos asociados:** Estructura CCDS v2; `data/raw` es sagrado; `notebooks/` vs `src/`; `pyproject.toml` como fuente de verdad de deps; `Makefile` como interfaz; Olores típicos

**Fuentes de la clase 004:**

- [cookiecutter-data-science v2 docs](https://cookiecutter-data-science.drivendata.org/)
- Sculley et al., [*Hidden Technical Debt in ML Systems*](https://papers.nips.cc/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html) (NeurIPS 2015).
- [Palmer Penguins dataset](https://github.com/allisonhorst/palmerpenguins)
- [pytest docs](https://docs.pytest.org/)

<a id="t-maldiciondeladimensionalidad"></a>

## Maldición de la dimensionalidad

Conjunto de fenómenos contraintuitivos que aparecen al crecer la cantidad de features: el espacio se vuelve mayormente vacío, las distancias se igualan, y la cantidad de datos necesaria para densidad constante crece exponencialmente en `d`. Acuñada por Bellman (1961).

Reúne los problemas que aparecen cuando crece la cantidad de columnas: el espacio se vuelve enorme y casi vacío, las distancias tienden a parecerse y hacen falta muchísimos más datos para cubrirlo. Afecta especialmente a métodos basados en vecindad o densidad, como kNN o DBSCAN. Para mitigarla podés eliminar columnas irrelevantes, reducir dimensionalidad, regularizar o conseguir más datos. Tenela presente cuando agregar variables empeore el desempeño en validación.

**Cuidado:** Muchas columnas no son un problema automático: importa cuánta estructura tienen los datos y qué modelo usás.

**Clases:** [Clase 091 — La maldición de la dimensionalidad](../../classes/parte-1-machine-learning-clasico/091-maldicion-de-la-dimensionalidad/README.md)

**Términos asociados:** [Sparsity exponencial](s.md#t-sparsityexponencial) · [Concentración de la medida](c.md#t-concentraciondelamedida) · [Manifold hypothesis](m.md#t-manifoldhypothesis) · [Dimensión intrínseca](d.md#t-dimensionintrinseca)

**Contenidos asociados:** Intuición geométrica: hipercubo y volumen del borde; Sparsity exponencial; Concentración de la medida; Distancia euclidiana pierde sentido; Hubness; Manifold hypothesis; Implicaciones prácticas para ML

**Fuentes de la clase 091:**

- Géron, **cap. 8** § *The Curse of Dimensionality* y § *Main Approaches for Dimensionality Reduction*.
- Bellman, R. (1961). *Adaptive Control Processes: A Guided Tour* — origen del término.
- Beyer, K. et al. (1999). *When Is "Nearest Neighbor" Meaningful?* — paper clásico sobre concentración de distancias.
- Radovanović, M. (2010). *Hubs in space: Popular nearest neighbors in high-dimensional data* — fenómeno de hubness.
- [scikit-learn — Manifold learning](https://scikit-learn.org/1.8/modules/manifold.html)

<a id="t-mallamesh"></a>

## Malla (*mesh*)

Tabla de puntos que combina cada `x` con cada `y`.

Es el conjunto de pares formados al combinar todos los valores de un eje con todos los del otro. Se crea con np.meshgrid, que devuelve dos matrices con las coordenadas. Al evaluar una función sobre ellas obtenés la altura en cada punto. Se usa en superficies, contornos y para visualizar fronteras de decisión. Es el paso previo a evaluar la función.

**Ejemplo:** Con tres valores de x y dos de y, la malla tiene seis puntos.

**Cuidado:** Una malla muy fina crece con el producto de las dimensiones y puede consumir mucha memoria.

**Clases:** [Clase 040 — Matplotlib: 3D plotting](../../classes/parte-0-prerrequisitos/040-matplotlib-3d-plotting/README.md)

**Términos asociados:** [`plot_surface(X, Y, Z)`](p.md#t-plotsurfacexyz) · [Superficie](s.md#t-superficie) · [Contorno](c.md#t-contorno) · [Broadcasting](b.md#t-broadcasting)

**Contenidos asociados:** `projection='3d'`; Scatter 3D con codificación por color; `plot_surface` para z = f(x, y); `plot_wireframe` y `contour3D`; `view_init`: rotar interactivo; Cuándo NO usar 3D

**Fuentes de la clase 040:**

- VanderPlas, **cap. 4** § 4.12.
- [matplotlib mplot3d tutorial](https://matplotlib.org/3.10.8/users/explain/toolkits/mplot3d.html)

<a id="t-manifiesto"></a>

## Manifiesto

Ficha que registra con qué se produjo un resultado.

Registra con qué se produjo un resultado para poder explicarlo y repetirlo: commit y cambios sin guardar, hash y ubicación de los datos, versiones, semillas, parámetros, hardware y métricas. Generalo automáticamente en cada corrida que importe. Cuando dos resultados difieren, comparar manifiestos permite encontrar qué cambió. Es el complemento del lock file, que solo cubre dependencias. Guardalo junto al resultado que describe.

**Cuidado:** Nunca incluyas contraseñas ni datos personales.

**Clases:** [Clase 228 — Reproducibilidad: seeds, lock files, versionado de datasets](../../classes/parte-7-etica-fairness-privacidad/228-reproducibilidad-seeds-lock-files-versionado-de-datasets/README.md)

**Términos asociados:** [Hash](h.md#t-hash) · [Lock file](l.md#t-lockfile) · [Determinismo](d.md#t-determinismo) · [Run](r.md#t-run) · [Model card](m.md#t-modelcard)

**Contenidos asociados:** Fuentes de no-determinismo; Seeds en stack Python; Lock files vs requirements; Ambiente reproducible; Versionado de datasets; Documentación: datasheets + model cards

**Fuentes de la clase 228:**

- Pineau, J. et al. [*Improving Reproducibility in Machine Learning Research*](https://arxiv.org/abs/2003.12206) (JMLR 2021) — el NeurIPS Reproducibility Checklist.
- Gebru, T. et al. [*Datasheets for Datasets*](https://arxiv.org/abs/1803.09010) (CACM 2021).
- Mitchell, M. et al. [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993) (FAT* 2019).
- Hutson, M. *Artificial intelligence faces reproducibility crisis* (Science, 2018).
- [PyTorch Reproducibility notes](https://pytorch.org/docs/2.13/notes/randomness.html) — qué controla cada flag.
- [DVC docs](https://dvc.org/doc) · [uv (lock files modernos)](https://docs.astral.sh/uv/).

<a id="t-manifoldhypothesis"></a>

## Manifold hypothesis

Suposición de que los datos reales de alta dimensión (imágenes, texto, audio) no llenan el espacio ambiente sino que viven en un subespacio (manifold) de dimensión intrínseca mucho menor. Justifica PCA, autoencoders, t-SNE, UMAP. Sin esta hipótesis, reducir dimensionalidad sería destruir información.

Es el supuesto de que los datos de muchas columnas no se reparten por todo el espacio, sino cerca de una superficie de muchas menos dimensiones. Eso explica por qué se puede aprender de imágenes, texto o audio y por qué reducir dimensionalidad puede conservar lo esencial. Métodos como autoencoders, Isomap o UMAP buscan esa estructura, que puede ser curva; PCA solo la capta bien si es aproximadamente plana.

**Ejemplo:** Las fotos de un objeto al girarlo cambian muchos píxeles, pero dependen de pocos factores como el ángulo.

**Cuidado:** Es una hipótesis: comprobá cuánta información perdés al reducir en tu propio caso.

**Clases:** [Clase 091 — La maldición de la dimensionalidad](../../classes/parte-1-machine-learning-clasico/091-maldicion-de-la-dimensionalidad/README.md)

**Términos asociados:** [Variedad (*manifold*)](v.md#t-variedadmanifold) · [Dimensión intrínseca](d.md#t-dimensionintrinseca) · [Embedding](e.md#t-embedding) · [Componente principal](c.md#t-componenteprincipal)

**Contenidos asociados:** Intuición geométrica: hipercubo y volumen del borde; Sparsity exponencial; Concentración de la medida; Distancia euclidiana pierde sentido; Hubness; Manifold hypothesis; Implicaciones prácticas para ML

**Fuentes de la clase 091:**

- Géron, **cap. 8** § *The Curse of Dimensionality* y § *Main Approaches for Dimensionality Reduction*.
- Bellman, R. (1961). *Adaptive Control Processes: A Guided Tour* — origen del término.
- Beyer, K. et al. (1999). *When Is "Nearest Neighbor" Meaningful?* — paper clásico sobre concentración de distancias.
- Radovanović, M. (2010). *Hubs in space: Popular nearest neighbors in high-dimensional data* — fenómeno de hubness.
- [scikit-learn — Manifold learning](https://scikit-learn.org/1.8/modules/manifold.html)

<a id="t-map"></a>

## `map`

Transforma elemento por elemento.

Es la operación que toma cada elemento y devuelve su equivalente transformado, sin cambiar la cantidad ni el orden. La transformación puede ser una función o una correspondencia escrita en un diccionario. En pandas existe para Series y, desde la versión 2.1, para DataFrames celda a celda. Es una buena opción para traducir categorías o normalizar valores sueltos cuando no hay un método vectorizado específico.

**Ejemplo:** Reemplazar las letras de una calificación por puntajes usando un diccionario.

**Cuidado:** No es lo mismo que el map incorporado de Python, que devuelve un iterador perezoso; y no sirve para reducir muchos valores a uno.

**Clases:** [Clase 024 — Pandas: operaciones y alineación](../../classes/parte-0-prerrequisitos/024-pandas-operaciones-y-alineacion/README.md)

**Términos asociados:** [`map` (Series)](m.md#t-mapseries) · [`df.map` (antes `applymap`)](d.md#t-dfmapantesapplymap) · [`apply`](a.md#t-apply)

**Contenidos asociados:** Alineación automática por index; `fill_value` para operaciones; `apply` axis=0 vs axis=1; `map` para Series con dict; `df.map` (era `applymap`) — elementwise; Vectorización > apply

**Fuentes de la clase 024:**

- VanderPlas, **cap. 3** § 3.4.
- [pandas — apply, map](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/basics.html#function-application)

<a id="t-mapseries"></a>

## `map` (Series)

Aplica función o **dict** a cada elemento. Útil para recodificación rápida: `s.map({'A': 1, 'B': 2})`. Su API es más acotada que la de `apply`.

Transforma cada valor de una Series con una función, un diccionario u otra Series que actúa como tabla de búsqueda. Es ideal para recodificar categorías o traducir códigos a nombres. Conserva el index y devuelve una Series del mismo largo. Para operaciones que ya tienen versión vectorizada, esa suele ser mejor opción. Con diccionarios conviene verificar que todas las categorías estén cubiertas.

**Ejemplo:** Convertir códigos de región en sus nombres completos con un diccionario.

**Cuidado:** Los valores que no aparecen en el diccionario se convierten en NaN, no se dejan como estaban.

**Clases:** [Clase 024 — Pandas: operaciones y alineación](../../classes/parte-0-prerrequisitos/024-pandas-operaciones-y-alineacion/README.md)

**Términos asociados:** [`map`](m.md#t-map) · [`apply`](a.md#t-apply) · [`df.map` (antes `applymap`)](d.md#t-dfmapantesapplymap) · [`NaN`](n.md#t-nan)

**Contenidos asociados:** Alineación automática por index; `fill_value` para operaciones; `apply` axis=0 vs axis=1; `map` para Series con dict; `df.map` (era `applymap`) — elementwise; Vectorización > apply

**Fuentes de la clase 024:**

- VanderPlas, **cap. 3** § 3.4.
- [pandas — apply, map](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/basics.html#function-application)

<a id="t-margen"></a>

## Margen

La franja entre `f = −1` y `f = +1`.

Le pide a un SVM no solo separar, sino hacerlo con holgura. Es la franja alrededor de la frontera entre los niveles menos uno y uno, y su ancho es inversamente proporcional a la norma de los pesos. Al maximizarla se busca una separación más robusta. En datos reales se permiten violaciones, controladas por C. Escalá las variables, porque el ancho depende de las distancias.

**Clases:** [Clase 077 — SVM lineal](../../classes/parte-1-machine-learning-clasico/077-svm-lineal/README.md)

**Términos asociados:** [`C`](c.md#t-c) · [Vector soporte](v.md#t-vectorsoporte) · [Hinge loss](h.md#t-hingeloss) · [Hiperplano](h.md#t-hiperplano)

**Fuentes de la clase 077:**

- Géron, A. *Hands-On Machine Learning*, 3ra ed., **cap. 5 — "Support Vector Machines"**, sección *"Linear SVM Classification"*.
- scikit-learn user guide: [1.4. Support Vector Machines](https://scikit-learn.org/1.8/modules/svm.html).
- API: [`sklearn.svm.LinearSVC`](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.LinearSVC.html).

<a id="t-margendeerror"></a>

## Margen de error

La mitad del ancho de un intervalo simétrico.

Es la mitad del ancho de un intervalo simétrico: lo que sumás y restás a la estimación. Suele ser un valor crítico multiplicado por el error estándar. Crece si pedís más confianza y disminuye con más datos, aproximadamente con la raíz de n. Usalo para comunicar precisión o para planificar cuántas observaciones necesitás antes de recolectarlas. Informá siempre el nivel de confianza usado.

**Cuidado:** Solo refleja error de muestreo, no sesgos; y los intervalos asimétricos no se resumen bien con un único margen.

**Clases:** [Clase 182 — Intervalos de confianza](../../classes/parte-3-estadistica-inferencial/182-intervalos-de-confianza/README.md)

**Términos asociados:** [Error estándar (SE)](e.md#t-errorestandarse) · [Cobertura](c.md#t-cobertura) · [MDE](m.md#t-mde)

**Fuentes de la clase 182:**

- ISLP, **cap. 5** — *Resampling Methods*.
- Bruce & Bruce, **cap. 2** — *Confidence Intervals*.
- Agresti, A. & Coull, B. (1998), *Approximate is Better than 'Exact' for Interval Estimation of Binomial Proportions*, American Statistician.
- Brown, Cai & DasGupta (2001), *Interval Estimation for a Binomial Proportion*, Statistical Science — review de métodos.
- [`statsmodels.stats.proportion.proportion_confint`](https://www.statsmodels.org/v0.14.6/generated/statsmodels.stats.proportion.proportion_confint.html).
- [`scipy.stats.bootstrap`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bootstrap.html) — API moderna.

<a id="t-marginstrue"></a>

## `margins=True`

Añade fila/columna de totales al pivot (se llama "All"; se cambia con `margins_name`). Útil para verificar manualmente y para reportes ejecutivos.

Añade a una tabla dinámica o cruzada una fila y una columna de resumen general. Permite chequear que las celdas sean coherentes con el total y entrega reportes más completos. El resumen se calcula con la misma función de agregación sobre los datos subyacentes. El nombre por defecto es All y se cambia con margins_name. Quitá esos totales antes de graficar.

**Ejemplo:** Ver junto a las ventas por región y mes el total de cada región.

**Cuidado:** Con media como función, el margen es la media general de los datos, no la media simple de las celdas.

**Clases:** [Clase 029 — Pandas: pivot tables y crosstab](../../classes/parte-0-prerrequisitos/029-pandas-pivot-tables-y-crosstab/README.md)

**Términos asociados:** [`pivot_table`](p.md#t-pivottable) · [`crosstab`](c.md#t-crosstab) · [`aggfunc`](a.md#t-aggfunc)

**Contenidos asociados:** `pivot` vs `pivot_table`; Parámetros: index, columns, values, aggfunc; `margins=True`: totales; `crosstab`: tabla de contingencia; `normalize` en crosstab; Pivot → heatmap

**Fuentes de la clase 029:**

- VanderPlas, **cap. 3** § 3.10.
- [pandas Pivot guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/reshaping.html)

<a id="t-mascara"></a>

## Máscara

Tabla de `True`/`False` que señala dónde falta algo.

En datos, es una estructura de verdaderos y falsos con la misma forma que aquello que describe, y sirve para seleccionar, contar o modificar posiciones. Con isna señala los faltantes y sumarla los cuenta. La idea reaparece en visión, donde una máscara de segmentación marca qué píxeles pertenecen a un objeto, y en atención, donde indica qué posiciones no deben considerarse, por ejemplo el relleno o los tokens futuros.

**Ejemplo:** Sumar df.isna() devuelve la cantidad de huecos de cada columna.

**Cuidado:** La convención de qué significa verdadero cambia entre librerías de atención; revisá la documentación antes de pasarla.

**Clases:** [Clase 025 — Pandas: datos faltantes](../../classes/parte-0-prerrequisitos/025-pandas-datos-faltantes/README.md) · [Clase 132 — Localización, detección, segmentación (+ DETR, Segment Anything, YOLOv11)](../../classes/parte-2-deep-learning/132-localizacion-deteccion-yolo-faster-r-cnn-segmentacion-semantica/README.md) · [Clase 133 — Segment Anything (SAM / SAM 2): foundation model para segmentación](../../classes/parte-2-deep-learning/133-segment-anything-sam-sam2/README.md) · [Clase 142 — Mecanismos de atención](../../classes/parte-2-deep-learning/142-mecanismos-de-atencion/README.md)

**Términos asociados:** [Máscara booleana](m.md#t-mascarabooleana) · [Boolean mask](b.md#t-booleanmask) · [Padding y máscara](p.md#t-paddingymascara) · [Decoder de máscaras](d.md#t-decoderdemascaras)

**Contenidos asociados:** Tipos de missing en pandas: NaN, None, NaT, pd.NA; Detección: `isna`, `notna`, `isna().sum()`; `dropna`: how='any'/'all', thresh, subset; `fillna`: escalar, dict, ffill, bfill, interpolate; Dtypes nullable: Int64, Float64, boolean; `was_missing` como feature

**Fuentes de la clase 025:**

- VanderPlas, **cap. 3** § 3.5.
- [pandas — Missing data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/missing_data.html)
- [pandas nullable Integer dtypes](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/integer_na.html)

<a id="t-mascarabooleana"></a>

## Máscara booleana

Array de `True`/`False` que indica qué elementos tomar.

Es como una plantilla que marca qué posiciones te interesan. Suele nacer de una comparación y tener la misma forma que los datos que filtra. Podés guardarla con un nombre, combinarla con otras y reutilizarla en arrays alineados. Además, como verdadero cuenta como uno, sumarla dice cuántos cumplen y promediarla qué proporción. Usarlas con nombres descriptivos hace que un filtro se lea casi como una frase.

**Ejemplo:** `aprobados = notas >= 4` y luego `aprobados.sum()` cuenta cuántos hay.

**Cuidado:** Usar una máscara de una forma incompatible produce `IndexError`.

**Clases:** [Clase 018 — NumPy: boolean masks y fancy indexing](../../classes/parte-0-prerrequisitos/018-numpy-boolean-masks-y-fancy-indexing/README.md) · [Clase 023 — Pandas: indexación (loc, iloc, at, iat)](../../classes/parte-0-prerrequisitos/023-pandas-indexacion-loc-iloc-at-iat/README.md) · [Clase 032 — Pandas: eval y query](../../classes/parte-0-prerrequisitos/032-pandas-eval-y-query/README.md)

**Términos asociados:** [Boolean mask](b.md#t-booleanmask) · [Operadores bitwise vs lógicos](o.md#t-operadoresbitwisevslogicos) · [Índice](i.md#t-indice)

**Contenidos asociados:** Comparaciones elementwise → arrays bool; `np.count_nonzero`, `np.sum` sobre bool; Combinar máscaras con `&`, `|`, `~`; Fancy indexing con array de índices; Vista vs copia; `np.where(cond)` (sin alternativas)

**Fuentes de la clase 018:**

- VanderPlas, **cap. 2** §§ 2.6, 2.7.
- [NumPy indexing user guide](https://numpy.org/doc/2.4/user/basics.indexing.html)

<a id="t-materializar"></a>

## Materializar

Ejecutar el código que produce un asset.

En Dagster es ejecutar la función de un asset para producir o actualizar el dato y registrar que ocurrió. Se puede hacer a pedido, por horario o mediante condiciones de automatización, y solo para lo que haga falta. En feature stores la palabra también se usa para copiar los valores recientes al almacén en línea. En ambos casos significa convertir una definición en datos concretos y disponibles.

**Ejemplo:** Si cambia la fórmula de un promedio, materializás ese asset y los que dependen de él.

**Cuidado:** Definir un asset no lo actualiza solo: alguien o una regla debe materializarlo.

**Clases:** [Clase 209 — Pipelines con Prefect o Dagster](../../classes/parte-5-ingenieria-de-datos/209-pipelines-con-prefect-o-dagster/README.md)

**Términos asociados:** [Asset (Dagster)](a.md#t-assetdagster) · [Desactualizado](d.md#t-desactualizado) · [Online store](o.md#t-onlinestore)

**Contenidos asociados:** Prefect 3: flows, tasks, deployments; Work pools + workers; Dagster: asset-oriented vs task-oriented; Software-defined assets (SDA); Scheduling: cron, interval, event-driven; Cuándo migrar de Airflow

**Fuentes de la clase 209:**

- [Prefect 3 docs](https://docs.prefect.io/) — empezar por *Quickstart*.
- [Dagster docs](https://docs.dagster.io/) — *Concepts → Assets*.
- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 8**.
- [*Prefect vs Airflow* (Prefect, 2024)](https://www.prefect.io/blog/airflow-vs-prefect) — sesgado pero útil.
- [`dagster-dbt` integration](https://docs.dagster.io/integrations/dbt) — el combo más usado.

<a id="t-matriz"></a>

## Matriz

Una tabla de números con filas y columnas.

Sirve para guardar muchos vectores juntos y operarlos de una sola vez. En ciencia de datos lo habitual es que cada fila sea una observación y cada columna una variable. También representa transformaciones: multiplicar una matriz por un vector produce otro vector. En NumPy es un array de dos dimensiones, y el atributo shape te dice cuántas filas y columnas tiene. La vas a usar en regresión, redes neuronales y sistemas de recomendación.

**Ejemplo:** Una matriz de usuarios por ítems guarda en cada celda la valoración que un usuario le dio a un ítem.

**Cuidado:** El operador asterisco multiplica elemento a elemento; el producto matricial se escribe con arroba.

**Clases:** [Clase 020 — NumPy: álgebra lineal con numpy.linalg](../../classes/parte-0-prerrequisitos/020-numpy-algebra-lineal-con-numpy-linalg/README.md)

**Términos asociados:** [Vector](v.md#t-vector) · [Transpuesta (`.T`)](t.md#t-transpuestat) · [Inversa](i.md#t-inversa) · [Producto punto vs producto matricial](p.md#t-productopuntovsproductomatricial)

**Contenidos asociados:** `@` operador (PEP 465): multiplicación matricial; Producto punto vs producto matricial; Resolver sistemas: `solve` vs `inv`; Norma, det, rank, trace; SVD — la factorización universal; Eigen

**Fuentes de la clase 020:**

- VanderPlas cap. 2 (overview NumPy).
- [`numpy.linalg` reference](https://numpy.org/doc/2.4/reference/routines.linalg.html)
- [PEP 465 — `@` operator](https://peps.python.org/pep-0465/)
- Trefethen & Bau, *Numerical Linear Algebra* (1997) — fondo matemático.

<a id="t-matrizdeconfusion"></a>

## Matriz de confusión

Tabla de conteos: filas = clase real, columnas = clase predicha.

Es la tabla que muestra cuántas veces cada clase real fue predicha como cada clase posible. Leyendo por filas ves qué pasó con los ejemplos de una categoría; los aciertos están en la diagonal. Usala como primer diagnóstico de cualquier clasificador, para saber qué pares se confunden. Cuando las clases tienen tamaños distintos, complementá los conteos con la versión normalizada, y verificá que filas y columnas tengan el orden que suponés.

**Clases:** [Clase 068 — Análisis de errores](../../classes/parte-1-machine-learning-clasico/068-analisis-de-errores/README.md)

**Términos asociados:** [Confusion matrix](c.md#t-confusionmatrix) · [Normalizar por fila](n.md#t-normalizarporfila) · [Confusion matrix normalizada por fila](c.md#t-confusionmatrixnormalizadaporfila) · [TP / FP / TN / FN](t.md#t-tpfptnfn)

**Contenidos asociados:** Confusion matrix cruda vs normalizada por fila; Off-diagonals: qué clase se confunde con cuál; Inspección visual de hard examples; Slice analysis (error por subgrupo); Data-centric AI: cuándo arreglar datos; Error analysis loop

**Fuentes de la clase 068:**

- Géron, *Hands-On ML*, **cap. 3** § "Error Analysis".
- Andrew Ng — [A Chat with Andrew on MLOps: From Model-centric to Data-centric AI](https://www.youtube.com/watch?v=06-AZXmwHjo).
- [scikit-learn — `confusion_matrix` y `ConfusionMatrixDisplay`](https://scikit-learn.org/1.8/modules/model_evaluation.html#confusion-matrix).
- [scikit-learn — `cross_val_predict`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_predict.html).

<a id="t-matrizdedisenox"></a>

## Matriz de diseño (`X`)

Los datos, con una primera columna de unos para el intercepto.

Organiza las variables en la forma que usa el álgebra de la regresión: una fila por observación y una columna por variable, más una columna de unos cuando se quiere estimar el intercepto. Así todas las predicciones salen de un solo producto de matriz por vector. Usá este concepto al implementar la ecuación normal o gradient descent. En scikit-learn no agregues la columna de unos si fit_intercept está activo.

**Clases:** [Clase 069 — Regresión lineal: ecuación normal vs gradient descent](../../classes/parte-1-machine-learning-clasico/069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md)

**Términos asociados:** [Hipótesis lineal](h.md#t-hipotesislineal) · [Ecuación normal](e.md#t-ecuacionnormal) · [`fit_intercept=True`](f.md#t-fitintercepttrue) · [Colinealidad](c.md#t-colinealidad)

**Contenidos asociados:** Hipótesis lineal y notación vectorial; MSE como función de costo; Ecuación normal (forma cerrada); Pseudoinversa SVD; Gradient descent (intuición); Complejidad computacional

**Fuentes de la clase 069:**

- Géron, **cap. 4** § *Linear Regression*, *The Normal Equation*, *Computational Complexity*.
- [sklearn LinearRegression](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LinearRegression.html)
- [NumPy `linalg.pinv`](https://numpy.org/doc/2.4/reference/generated/numpy.linalg.pinv.html)
- [Wikipedia — Moore-Penrose pseudoinverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse)

<a id="t-matrizusuarioitemr"></a>

## Matriz usuario-ítem (`R`)

Tabla con un usuario por fila y un ítem por columna.

Es la representación básica de un recomendador colaborativo: filas para usuarios, columnas para ítems y en cada celda la nota o señal de interacción. La enorme mayoría queda vacía, así que se guarda en formato disperso. Recomendar consiste en puntuar las celdas que el usuario todavía no consumió. Con feedback implícito, un cero significa desconocido, no rechazo. De ella parten vecinos y factorización.

**Ejemplo:** Un 1 donde alguien vio una película.

**Cuidado:** Convertirla a matriz densa puede agotar la memoria.

**Clases:** [Clase 216 — Filtrado colaborativo: user-based e item-based](../../classes/parte-6-sistemas-de-recomendacion/216-filtrado-colaborativo-user-based-e-item-based/README.md)

**Términos asociados:** [Feedback implícito](f.md#t-feedbackimplicito) · [Similitud](s.md#t-similitud) · [Factor latente](f.md#t-factorlatente) · [Top-N](t.md#t-topn)

**Contenidos asociados:** Matriz usuario-item: dense vs sparse; Similitud coseno, Pearson, Jaccard; User-based kNN; Item-based kNN; Implicit vs explicit feedback; Mean centering

**Fuentes de la clase 216:**

- Aggarwal, C. *Recommender Systems: The Textbook* (Springer, 2016), **cap. 2** — *Neighborhood-Based Collaborative Filtering*.
- Linden, G., Smith, B., York, J. *Amazon.com Recommendations: Item-to-Item Collaborative Filtering* (IEEE Internet Computing, 2003) — el paper fundacional.
- [MovieLens datasets](https://grouplens.org/datasets/movielens/).
- [`sklearn.metrics.pairwise.cosine_similarity`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html) — con `dense_output=False` para sparse.
- *Programming Collective Intelligence* (Segaran, 2007) — introducción accesible.

<a id="t-maxpooling"></a>

## Max pooling

El resumen es el máximo.

Es el pooling que se queda con el valor más alto de cada ventana. La intuición: si un filtro detectó con fuerza un patrón en algún punto de la zona, eso importa más que su posición exacta. Reduce la resolución, conserva las respuestas intensas y no agrega parámetros. Es una elección habitual entre bloques de una CNN clásica, a menudo con ventana y stride de dos.

**Ejemplo:** En una ventana con valores 1, 7, 2 y 3, la salida es 7.

**Clases:** [Clase 129 — Pooling](../../classes/parte-2-deep-learning/129-pooling/README.md)

**Términos asociados:** [Pooling](p.md#t-pooling) · [Average pooling](a.md#t-averagepooling) · [Invariancia](i.md#t-invariancia) · [Filtro (kernel)](f.md#t-filtrokernel)

**Fuentes de la clase 129:**

- Géron, **cap. 14** — *Pooling Layers*.
- [Keras MaxPooling2D](https://keras.io/api/layers/pooling_layers/max_pooling2d/).
- Springenberg et al. (2015), *Striving for Simplicity: The All Convolutional Net* — argumenta eliminar pool intermedio.

<a id="t-maxdepth"></a>

## `max_depth`

Profundidad máxima del árbol. Default `None` (crece hasta hojas puras → overfit). Valor típico: 3–10. El hiperparámetro más impactante y barato de tunear.

Es el hiperparámetro que fija cuántos niveles puede tener un árbol. Resuelve el crecimiento sin control: con el valor por defecto None, el árbol sigue hasta lograr hojas puras o hasta que lo frene otra restricción, y tiende a memorizar. Al fijar un tope, solo sobreviven las preguntas más cercanas a la raíz, que son las que organizan los grupos más grandes. Es barato y muy influyente, así que conviene ajustarlo primero, comparando varios valores con validación cruzada.

**Ejemplo:** Podés probar con GridSearchCV valores entre 3 y 10 y mirar dónde deja de mejorar la validación.

**Cuidado:** En bosques aleatorios los árboles profundos son normales; no copies sin probar los topes de un árbol individual.

**Clases:** [Clase 081 — Regularización de árboles](../../classes/parte-1-machine-learning-clasico/081-regularizacion-de-arboles/README.md)

**Términos asociados:** [Profundidad (`max_depth`)](p.md#t-profundidadmaxdepth) · [`min_samples_leaf`](m.md#t-minsamplesleaf) · [`max_leaf_nodes`](m.md#t-maxleafnodes) · [Pre-pruning](p.md#t-prepruning)

**Contenidos asociados:** Árboles sin regularizar = overfitting garantizado; `max_depth` y `max_leaf_nodes`; `min_samples_split` / `min_samples_leaf`; `max_features`; `ccp_alpha` (cost-complexity pruning); Pre-pruning vs post-pruning

**Fuentes de la clase 081:**

- Géron, **cap. 6** § "Regularization Hyperparameters".
- [scikit-learn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [scikit-learn — Post pruning decision trees with cost complexity pruning](https://scikit-learn.org/1.8/auto_examples/tree/plot_cost_complexity_pruning.html)
- Breiman, Friedman, Olshen & Stone (1984), *Classification and Regression Trees* — el paper original de CART y cost-complexity pruning.

<a id="t-maxfeatures"></a>

## `max_features`

Cantidad de features consideradas en cada split. Default = todas. Bajarlo (`sqrt`, `log2`) introduce aleatoriedad, reduce varianza y acelera el fit. Es la idea base de Random Forest.

Indica cuántas columnas se consideran al buscar cada corte. Por defecto un árbol individual mira todas. Si lo bajás, en cada nodo se sortea un subconjunto y el mejor corte se elige solo entre esas candidatas. Eso hace que los árboles de un ensamble sean distintos entre sí, porque una columna muy fuerte ya no domina todos los primeros cortes, y además acelera el entrenamiento. Es la idea central de Random Forest; ajustalo cuando busques reducir la correlación entre árboles.

**Ejemplo:** Valores habituales a probar son sqrt y log2.

**Cuidado:** En un árbol solo, restringir columnas puede empeorar el resultado; su beneficio aparece al promediar muchos.

**Clases:** [Clase 081 — Regularización de árboles](../../classes/parte-1-machine-learning-clasico/081-regularizacion-de-arboles/README.md) · [Clase 085 — Random Forests y Extra Trees](../../classes/parte-1-machine-learning-clasico/085-random-forests-y-extra-trees/README.md)

**Términos asociados:** [Random Forest](r.md#t-randomforest) · [Correlación `ρ`](c.md#t-correlacion) · [Diversidad](d.md#t-diversidad) · [Extra Trees](e.md#t-extratrees)

**Contenidos asociados:** Árboles sin regularizar = overfitting garantizado; `max_depth` y `max_leaf_nodes`; `min_samples_split` / `min_samples_leaf`; `max_features`; `ccp_alpha` (cost-complexity pruning); Pre-pruning vs post-pruning

**Fuentes de la clase 081:**

- Géron, **cap. 6** § "Regularization Hyperparameters".
- [scikit-learn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [scikit-learn — Post pruning decision trees with cost complexity pruning](https://scikit-learn.org/1.8/auto_examples/tree/plot_cost_complexity_pruning.html)
- Breiman, Friedman, Olshen & Stone (1984), *Classification and Regression Trees* — el paper original de CART y cost-complexity pruning.

<a id="t-maxiterations"></a>

## `max_iterations`

Tope de vueltas del loop.

Es el tope de vueltas que puede dar el loop de un agente. Evita que el modelo repita llamadas sin avanzar y acumule costo y demora. Tu programa cuenta las iteraciones y, al llegar al límite, corta y devuelve un resultado parcial o un aviso. Definilo siempre, junto con límites de tiempo y gasto. Elegilo mirando cuántos pasos necesitan las tareas que sí terminan bien en tus registros.

**Cuidado:** Muy bajo corta tareas legítimas; llegar al tope debe informarse como falla, no como éxito.

**Clases:** [Clase 154 — Agentes: tool use, ReAct, multi-agent](../../classes/parte-2-deep-learning/154-agentes-tool-use-react-multi-agent/README.md)

**Términos asociados:** [Agente](a.md#t-agente) · [ReAct](r.md#t-react) · [Workflow](w.md#t-workflow)

**Fuentes de la clase 154:**

- Yao et al. (2023), *ReAct: Synergizing Reasoning and Acting*, ICLR.
- Schick et al. (2023), *Toolformer*, NeurIPS.
- Anthropic (2024), *Building Effective Agents* — patterns guide.
- [LangGraph docs](https://langchain-ai.github.io/langgraph/), [CrewAI](https://www.crewai.com/), [AutoGen](https://microsoft.github.io/autogen/).

<a id="t-maxleafnodes"></a>

## `max_leaf_nodes`

Tope absoluto de hojas. El árbol crece en best-first (mejor reducción de impureza primero) hasta alcanzarlo. Limita el tamaño como `max_depth`, pero no es equivalente: controla el número de hojas, no la profundidad, y el árbol puede crecer desbalanceado.

Pone un tope a la cantidad total de hojas del árbol y así controla su complejidad de manera más flexible que la profundidad. Cuando lo fijás, el árbol crece primero por donde hay mayor reducción de impureza, no nivel por nivel, hasta alcanzar el límite. El resultado puede ser desbalanceado: una rama muy desarrollada y otra corta. Usalo cuando quieras un modelo con una cantidad acotada de reglas, fácil de explicar, o como alternativa a max_depth en la búsqueda de hiperparámetros.

**Cuidado:** Si combinás tope de hojas y de profundidad, puede que uno de los dos nunca llegue a actuar.

**Clases:** [Clase 081 — Regularización de árboles](../../classes/parte-1-machine-learning-clasico/081-regularizacion-de-arboles/README.md)

**Términos asociados:** [`max_depth`](m.md#t-maxdepth) · [Leaf-wise](l.md#t-leafwise) · [Pre-pruning](p.md#t-prepruning) · [Hoja](h.md#t-hoja)

**Contenidos asociados:** Árboles sin regularizar = overfitting garantizado; `max_depth` y `max_leaf_nodes`; `min_samples_split` / `min_samples_leaf`; `max_features`; `ccp_alpha` (cost-complexity pruning); Pre-pruning vs post-pruning

**Fuentes de la clase 081:**

- Géron, **cap. 6** § "Regularization Hyperparameters".
- [scikit-learn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [scikit-learn — Post pruning decision trees with cost complexity pruning](https://scikit-learn.org/1.8/auto_examples/tree/plot_cost_complexity_pruning.html)
- Breiman, Friedman, Olshen & Stone (1984), *Classification and Regression Trees* — el paper original de CART y cost-complexity pruning.

<a id="t-mcarmarmnar"></a>

## MCAR / MAR / MNAR

**MCAR** (Missing Completely At Random): missing es aleatorio. **MAR** (Missing At Random): missing depende de variables observadas. **MNAR** (Missing Not At Random): depende del propio valor missing (peor caso).

Clasifica por qué faltan los datos, algo que determina qué podés hacer sin sesgar. Si el hueco no depende de nada, eliminar filas solo pierde precisión. Si depende de variables que sí observás, podés imputar condicionando en ellas. Si depende del valor que falta, los datos disponibles no alcanzan para corregirlo y necesitás supuestos, información externa o análisis de sensibilidad. Pensá en el mecanismo de recolección antes de elegir estrategia.

**Ejemplo:** Si quienes tienen ingresos altos evitan declararlos por esa razón, el faltante es MNAR.

**Cuidado:** MAR no significa completamente al azar, y los datos observados por sí solos no permiten distinguirlo con certeza de MNAR.

**Clases:** [Clase 025 — Pandas: datos faltantes](../../classes/parte-0-prerrequisitos/025-pandas-datos-faltantes/README.md)

**Términos asociados:** [Dato faltante](d.md#t-datofaltante) · [Imputación](i.md#t-imputacion) · [`was_missing` flag](w.md#t-wasmissingflag) · [Sampling bias](s.md#t-samplingbias)

**Contenidos asociados:** Tipos de missing en pandas: NaN, None, NaT, pd.NA; Detección: `isna`, `notna`, `isna().sum()`; `dropna`: how='any'/'all', thresh, subset; `fillna`: escalar, dict, ffill, bfill, interpolate; Dtypes nullable: Int64, Float64, boolean; `was_missing` como feature

**Fuentes de la clase 025:**

- VanderPlas, **cap. 3** § 3.5.
- [pandas — Missing data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/missing_data.html)
- [pandas nullable Integer dtypes](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/integer_na.html)

<a id="t-mcc"></a>

## MCC

Correlación entre la etiqueta real y la predicha, de −1 a 1; usa las cuatro celdas de la matriz de confusión.

Resume la matriz de confusión en un número que solo es alto si el modelo funciona bien en ambas clases, por lo que resulta útil con desbalance. Es una correlación entre realidad y predicción: uno es acierto perfecto, cero equivale a no tener relación y menos uno a desacuerdo total. Usalo para comparar clasificadores con un umbral fijo. No refleja costos distintos por error, y conviene acompañarlo con precision y recall.

**Clases:** [Clase 064 — Class imbalance: SMOTE, ADASYN, class_weight, threshold tuning](../../classes/parte-1-machine-learning-clasico/064-class-imbalance-smote-adasyn-class-weight/README.md)

**Términos asociados:** [Confusion matrix](c.md#t-confusionmatrix) · [TP / FP / TN / FN](t.md#t-tpfptnfn) · [Accuracy](a.md#t-accuracy) · [Clase minoritaria](c.md#t-claseminoritaria)

**Fuentes de la clase 064:**

- Chawla et al. (2002), *SMOTE*, JAIR.
- He et al. (2008), *ADASYN*, IJCNN.
- Saito & Rehmsmeier (2015), *The Precision-Recall Plot Is More Informative than the ROC Plot*, PLOS ONE.
- [imbalanced-learn docs](https://imbalanced-learn.org/).

<a id="t-mcmc"></a>

## MCMC

Método que produce muestras del posterior caminando por él.

Resuelve el caso en que el posterior no tiene fórmula porque la integral del denominador no se puede calcular. Construye una cadena que recorre el espacio de parámetros y visita cada zona en proporción a su probabilidad; como solo compara cocientes, no necesita esa constante. Metropolis es la versión simple y NUTS, la que PyMC usa por defecto para parámetros continuos. Se descartan los primeros pasos y se revisan varias cadenas, trazas y diagnósticos antes de usar las muestras.

**Ejemplo:** Si el posterior actual vale 0,4 y el propuesto 0,1, Metropolis acepta con probabilidad 0,25.

**Cuidado:** Las muestras consecutivas están correlacionadas: mirá el tamaño efectivo, no solo la cantidad.

**Clases:** [Clase 192 — Bayes intro: priors, posterior, MCMC con PyMC](../../classes/parte-3-estadistica-inferencial/192-bayes-intro-priors-posterior-mcmc-con-pymc/README.md)

**Términos asociados:** [Posterior](p.md#t-posterior) · [R-hat](r.md#t-rhat) · [HMC / NUTS](h.md#t-hmcnuts) · [VI](v.md#t-vi) · [Divergencia](d.md#t-divergencia)

**Fuentes de la clase 192:**

- McElreath, R. (2020), *Statistical Rethinking* (2ª ed.), CRC Press — el mejor libro para empezar.
- Gelman et al. (2013), *Bayesian Data Analysis* (3ª ed.) — la referencia técnica completa.
- Martin, O. (2024), *Bayesian Modeling and Computation in Python* — Python-first, con PyMC v5.
- [PyMC v5 docs](https://www.pymc.io/) — sección *Introductory Overview*.
- [NumPyro docs](https://num.pyro.ai/) — JAX-based.
- [ArviZ docs](https://arviz-devs.github.io/arviz/) — diagnóstico backend-agnóstico.
- Hoffman & Gelman (2014), *The No-U-Turn Sampler*, JMLR — paper de NUTS.

<a id="t-mcq"></a>

## MCQ

Pregunta de opción múltiple; se corrige sin opinión.

Sigla de multiple choice question: pregunta de opción múltiple donde el modelo elige una alternativa. Permite corregir de forma automática y exacta, sin juicios subjetivos, así que es barata y reproducible. Es el formato de MMLU. Usala para medir conocimiento o clasificación. No muestra si el modelo sabe redactar una buena respuesta abierta, sostener una conversación o escribir código que funcione.

**Cuidado:** Considerá el acierto al azar y el efecto del orden de las opciones al interpretar el puntaje.

**Clases:** [Clase 155 — LLM Evaluation: MMLU, MT-Bench, LLM-as-judge, evals propios](../../classes/parte-2-deep-learning/155-llm-evaluation-mmlu-mtbench-llm-as-judge/README.md)

**Términos asociados:** [Benchmark](b.md#t-benchmark) · [Juez](j.md#t-juez) · [Contaminación](c.md#t-contaminacion)

**Fuentes de la clase 155:**

- Hendrycks et al. (2021), *MMLU*, ICLR.
- Zheng et al. (2023), *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*, NeurIPS.
- [LM Evaluation Harness](https://github.com/EleutherAI/lm-evaluation-harness).
- [LMSys Arena](https://chat.lmsys.org/).
- [Inspect AI](https://inspect.ai-safety-institute.org.uk/) — UK AISI eval framework.

<a id="t-mde"></a>

## MDE

El efecto más chico que te interesa detectar.

Sigla de minimum detectable effect: el efecto más chico que te interesa detectar con el poder y el alfa elegidos. Une la decisión de negocio con el tamaño de muestra: pedir detectar un efecto de la mitad de tamaño requiere aproximadamente cuatro veces más datos. Fijalo antes, pensando qué mejora justificaría actuar, y aclará si es absoluto o relativo. Registralo en el plan.

**Cuidado:** No es el efecto que esperás obtener ni un límite por debajo del cual nunca saldrá significativo.

**Clases:** [Clase 185 — A/B testing: tamaño de muestra, poder estadístico](../../classes/parte-3-estadistica-inferencial/185-a-b-testing-tamano-de-muestra-poder-estadistico/README.md)

**Términos asociados:** [Poder (`1 − β`)](p.md#t-poder1) · [α](simbolos.md#t-α) · [CUPED](c.md#t-cuped) · [Margen de error](m.md#t-margendeerror)

**Fuentes de la clase 185:**

- Bruce & Bruce, **cap. 3** — *A/B Testing*.
- Kohavi, R., Tang, D. & Xu, Y. (2020), *Trustworthy Online Controlled Experiments*, Cambridge University Press — la biblia industrial.
- Deng, A. et al. (2013), *Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data*, WSDM (CUPED original).
- Howard, Ramdas, McAuliffe & Sekhon (2021), *Time-Uniform, Nonparametric, Nonasymptotic Confidence Sequences*, Annals of Statistics.
- [`statsmodels.stats.power`](https://www.statsmodels.org/v0.14.6/stats.html#power-and-sample-size-calculations).
- [confseq](https://github.com/gostevehoward/confseq) — always-valid CIs.

<a id="t-mdi"></a>

## MDI

Importancia calculada con las bajadas de impureza durante el entrenamiento.

MDI, disminución media de impureza, es la importancia que traen los árboles y bosques en feature_importances_. Suma, para cada columna, cuánto bajó la impureza en los cortes que la usaron, ponderando por las muestras afectadas, y promedia entre árboles. Sale casi gratis al terminar de entrenar, así que sirve como primera mirada. Para decisiones importantes contrastala con importancia por permutación calculada sobre datos de validación.

**Cuidado:** Favorece columnas con muchos valores posibles y, al calcularse con entrenamiento, puede premiar ruido memorizado.

**Clases:** [Clase 086 — Feature importance](../../classes/parte-1-machine-learning-clasico/086-feature-importance/README.md)

**Términos asociados:** [Importancia](i.md#t-importancia) · [Permutación](p.md#t-permutacion) · [Impureza](i.md#t-impureza) · [Random Forest](r.md#t-randomforest)

**Fuentes de la clase 086:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed.), cap. 7 "Ensemble Learning and Random Forests" — sección "Feature Importance".
- scikit-learn docs: [Permutation feature importance](https://scikit-learn.org/1.8/modules/permutation_importance.html) y [`partial_dependence`](https://scikit-learn.org/1.8/modules/partial_dependence.html).
- SHAP docs: <https://shap.readthedocs.io/> — Lundberg & Lee (2017), *A Unified Approach to Interpreting Model Predictions*, NeurIPS.
- LIME paper: Ribeiro, Singh & Guestrin (2016), *"Why Should I Trust You?": Explaining the Predictions of Any Classifier*, KDD. Repo: <https://github.com/marcotcr/lime>.
- Molnar, C. *Interpretable Machine Learning* (libro online gratuito): <https://christophm.github.io/interpretable-ml-book/>.

<a id="t-mdp"></a>

## MDP

Descripción de un problema de decisión: estados, acciones, probabilidades, recompensas y descuento.

Sigla de Markov Decision Process: la descripción formal de un problema de decisiones secuenciales mediante estados, acciones, probabilidades de transición, recompensas y un factor de descuento. Supone que el futuro depende solo del estado y la acción actuales. Si conocés sus reglas, podés resolverlo con iteración de valor o de policy; si no, aprendés de la experiencia con métodos como Q-learning.

**Cuidado:** Si el estado omite información relevante, la propiedad de Markov no se cumple y las soluciones pueden ser malas.

**Clases:** [Clase 163 — Markov Decision Processes](../../classes/parte-2-deep-learning/163-markov-decision-processes/README.md)

**Términos asociados:** [Estado (`s`)](e.md#t-estados) · [`P(s'∣s,a)`](p.md#t-pssa) · [`V(s)`](v.md#t-vs) · [`Q(s,a)`](q.md#t-qsa) · [`γ`](simbolos.md#t-`γ`)

**Fuentes de la clase 163:**

- Géron, **cap. 18** — *Markov Decision Processes*.
- Sutton & Barto, cap. 3-4.
- Bellman (1957), *Dynamic Programming*.

<a id="t-meanshift"></a>

## Mean Shift

Algoritmo basado en densidad. Cada punto "trepa" iterativamente hacia el modo (máximo local) de la densidad estimada con una ventana plana (en scikit-learn) de radio `bandwidth`. Puntos que convergen al mismo modo forman un cluster. No requiere k. Sensible al `bandwidth`: chico → muchos clusters chiquitos; grande → todo un cluster. `sklearn.cluster.estimate_bandwidth(X)` da un valor de arranque razonable.

Mean Shift busca las zonas de mayor densidad sin que indiques cuántos grupos hay. Desde cada posición inicial calcula el promedio de los puntos dentro de una ventana y se desplaza hacia él, repitiendo hasta llegar a un máximo local. Los puntos que convergen al mismo máximo forman un cluster. Usalo en datasets chicos y de pocas dimensiones cuando esperes varios focos de densidad; el parámetro decisivo es bandwidth.

**Cuidado:** Es costoso con muchas filas y muy sensible al tamaño de la ventana.

**Clases:** [Clase 097 — Agglomerative, BIRCH, Mean Shift, Affinity Propagation, Spectral](../../classes/parte-1-machine-learning-clasico/097-clustering-agglomerative-birch-mean-shift-affinity-propagation-spectra/README.md)

**Términos asociados:** [Bandwidth](b.md#t-bandwidth) · [DBSCAN](d.md#t-dbscan) · [Cluster](c.md#t-cluster) · [Centroide](c.md#t-centroide)

**Contenidos asociados:** **Agglomerative**; **BIRCH**; **Mean Shift**; **Affinity Propagation**; **Spectral**

**Fuentes de la clase 097:**

- Géron, *Hands-On ML*, **cap. 9** § *Other Clustering Algorithms*.
- [scikit-learn — Clustering overview (tabla comparativa)](https://scikit-learn.org/1.8/modules/clustering.html#overview-of-clustering-methods)
- [scipy `linkage` + `dendrogram`](https://docs.scipy.org/doc/scipy-1.18.0/reference/cluster.hierarchy.html)
- [Frey & Dueck (2007) — Affinity Propagation paper](https://www.science.org/doi/10.1126/science.1136800)
- [von Luxburg (2007) — A Tutorial on Spectral Clustering](https://arxiv.org/abs/0711.0189)

<a id="t-mediamuestral"></a>

## Media muestral

El promedio de las observaciones que juntaste.

Es el promedio de las observaciones que juntaste y estima la media de la población. Como depende de qué datos salieron, también es una variable aleatoria, y su variabilidad se resume con el error estándar. El teorema central del límite explica por qué, bajo ciertas condiciones como varianza finita, su distribución se acerca a una normal al crecer la muestra.

**Cuidado:** Es sensible a valores extremos y no corrige un muestreo sesgado.

**Clases:** [Clase 175 — Distribuciones: normal, binomial, Poisson, exponencial](../../classes/parte-3-estadistica-inferencial/175-distribuciones-normal-binomial-poisson-exponencial/README.md)

**Términos asociados:** [Error estándar](e.md#t-errorestandar) · [Estimador](e.md#t-estimador) · [Variable aleatoria](v.md#t-variablealeatoria)

**Contenidos asociados:** Distribución normal `N(μ, σ²)`; Distribución binomial `Bin(n, p)`; Distribución de Poisson `Poi(λ)`; Distribución exponencial `Exp(λ)`; Teorema Central del Límite (TCL); Verificación empírica: Q-Q plot + KS test

**Fuentes de la clase 175:**

- ISLP (James et al.), **cap. 2** — *Statistical Learning*, sección sobre distribuciones.
- Bruce, P. & Bruce, A. *Practical Statistics for Data Scientists* (2ª ed., O'Reilly), **cap. 2** *Data and Sampling Distributions*.
- [scipy.stats reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html) — objetos `norm`, `binom`, `poisson`, `expon`.
- [`numpy.random.Generator`](https://numpy.org/doc/2.4/reference/random/generator.html) — API moderna recomendada desde NumPy 1.17.
- 3Blue1Brown — *Why π appears in the normal distribution* (intuición visual del TCL).

<a id="t-mediador"></a>

## Mediador

Variable en el camino entre `T` e `Y`.

Es una variable que está en el camino causal entre tratamiento y resultado: el tratamiento la cambia y ella cambia el resultado. Si querés el efecto total, no la controles, porque bloquearías parte de lo que buscás medir. Estudiarla sirve para entender el mecanismo, mediante un análisis de mediación que requiere supuestos adicionales a los del efecto total. Decidí primero qué efecto querés.

**Ejemplo:** Un anuncio aumenta las visitas al sitio y esas visitas aumentan las compras.

**Cuidado:** Controlarlo puede además introducir sesgo si hay causas ocultas del mediador y del resultado.

**Clases:** [Clase 188 — Inferencia causal: DAGs, confounders, instrumentos](../../classes/parte-3-estadistica-inferencial/188-inferencia-causal-dags-confounders-instrumentos/README.md)

**Términos asociados:** [Confounder](c.md#t-confounder) · [Collider](c.md#t-collider) · [DAG](d.md#t-dag)

**Fuentes de la clase 188:**

- Pearl, J. (2018), *The Book of Why* — intuición sin matemática pesada.
- Pearl, J., Glymour, M. & Jewell, N. (2016), *Causal Inference in Statistics: A Primer* — el libro técnico corto.
- Hernán, M. & Robins, J. (2024), *Causal Inference: What If*. [Libro gratuito](https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/).
- Chernozhukov et al. (2018), *Double/Debiased Machine Learning for Treatment and Structural Parameters*, Econometrics Journal.
- [doubleml docs](https://docs.doubleml.org/) (Python + R).
- [EconML docs](https://econml.azurewebsites.net/) — Microsoft Research.
- [DoWhy](https://www.pywhy.org/dowhy/) — framework de identificación + estimación + refutación.

<a id="t-mediana"></a>

## Mediana

El valor del medio cuando los datos están ordenados.

Es una medida del centro que se mantiene estable aunque haya valores muy extremos. Se ordenan los datos y se toma el del medio; si la cantidad es par, se promedian los dos centrales. Conviene para variables muy asimétricas, como ingresos o tiempos de espera. Compararla con el promedio da una pista: si difieren mucho, probablemente haya asimetría o valores atípicos.

**Ejemplo:** En `[1, 2, 100]` la mediana es 2, mientras el promedio queda muy por encima.

**Cuidado:** Tomar el elemento central sin ordenar antes.

**Clases:** [Clase 016 — NumPy: agregaciones](../../classes/parte-0-prerrequisitos/016-numpy-agregaciones/README.md)

**Términos asociados:** [`percentile` / `quantile`](p.md#t-percentilequantile) · [Agregación](a.md#t-agregacion) · [Desviación estándar](d.md#t-desviacionestandar)

**Contenidos asociados:** Reducciones básicas; Eje: el bug más común; Variantes NaN-aware; Acumulativas; argmin/argmax; `all` y `any`

**Fuentes de la clase 016:**

- VanderPlas, **cap. 2** § 2.4.
- [NumPy statistics functions](https://numpy.org/doc/2.4/reference/routines.statistics.html)

<a id="t-mejorepoca"></a>

## Mejor época

La época con menor error de validación vista.

Identifica el momento del entrenamiento en que el modelo parecía generalizar mejor: la vuelta con menor error de validación observado. Al usar parada temprana, guardás los pesos de ese punto y no necesariamente los últimos. Registrá su número para entender cuánto entrenar y detectar sobreajuste posterior. Con validación ruidosa puede deberse en parte a la suerte, así que confirmá el resultado final en datos de prueba separados.

**Clases:** [Clase 074 — Early stopping](../../classes/parte-1-machine-learning-clasico/074-early-stopping/README.md)

**Términos asociados:** [Snapshot](s.md#t-snapshot) · [Paciencia](p.md#t-paciencia) · [Early stopping](e.md#t-earlystopping) · [Época](e.md#t-epoca)

**Fuentes de la clase 074:**

- Géron, A. (2022). *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3ª ed.), cap. 4, sección "Early Stopping".
- scikit-learn docs: [`SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html) (parámetros `early_stopping`, `validation_fraction`, `n_iter_no_change`, `tol`).
- Prechelt, L. (1998). *Early Stopping — But When?* en *Neural Networks: Tricks of the Trade*.

<a id="t-mergesqlstylejoin"></a>

## `merge` (SQL-style join)

Combina dos DataFrames por una **key** común. `how='inner'/'left'/'right'/'outer'/'cross'` controla qué filas se conservan.

Reúne información repartida en tablas que se relacionan por una o más columnas, como pedidos y clientes. El parámetro how decide qué filas sobreviven y on, o left_on y right_on, indican las claves. Antes de unir, revisá tipos, duplicados y faltantes en las claves. Después, compará la cantidad de filas con lo esperado. validate e indicator ayudan a automatizar esos controles.

**Ejemplo:** Agregar a cada pedido la ciudad del cliente uniendo por el identificador de cliente.

**Cuidado:** Una clave repetida en ambos lados genera todas las combinaciones y puede inflar totales sin ningún error.

**Clases:** [Clase 027 — Pandas: concat, merge, join](../../classes/parte-0-prerrequisitos/027-pandas-concat-merge-join/README.md)

**Términos asociados:** [Join](j.md#t-join) · [INNER JOIN](i.md#t-innerjoin) · [LEFT JOIN](l.md#t-leftjoin) · [`validate`](v.md#t-validate) · [Cardinalidad](c.md#t-cardinalidad)

**Contenidos asociados:** `concat` axis=0 (filas) vs axis=1 (columnas); `merge` how='inner'/'left'/'right'/'outer'; `on` vs `left_on`/`right_on`; `validate` para evitar duplicación; `indicator=True` para auditar; `df.join` por index

**Fuentes de la clase 027:**

- VanderPlas, **cap. 3** §§ 3.7-3.8.
- [pandas Merge user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/merging.html)

<a id="t-mergevsrebase"></a>

## Merge vs Rebase

**Merge** crea un commit nuevo que junta dos historias (preserva ambas). **Rebase** reescribe los commits de tu rama encima de otra (historia lineal pero modificada). Característica clave: **nunca rebases ramas compartidas** — reescribir SHAs rompe a tus compañeros.

Los dos integran trabajo que avanzó por caminos separados. Merge une las historias y, cuando divergieron, crea un commit con dos padres; conserva lo que realmente ocurrió. Rebase vuelve a aplicar tus commits sobre una base más nueva, creando commits distintos y una línea más limpia. Usá rebase para ordenar trabajo propio que todavía no compartiste, y merge para integrar ramas que otras personas usan. En ambos casos pueden aparecer conflictos que resolvés a mano.

**Ejemplo:** Antes de abrir un pull request, hacés rebase de tu rama local sobre `main` actualizado.

**Cuidado:** Hacer rebase de una rama compartida y forzar el push puede dejar a tus colegas con historias incompatibles.

**Clases:** [Clase 003 — Git y GitHub para data scientists](../../classes/parte-0-prerrequisitos/003-git-y-github-para-data-scientists/README.md)

**Términos asociados:** [Branch (rama)](b.md#t-branchrama) · [Commit](c.md#t-commit) · [Remoto](r.md#t-remoto)

**Contenidos asociados:** Modelo de git: working tree → staging → repo → remote; Commits atómicos + mensajes convencionales; Branches y merge vs rebase; `.gitignore` para data science; Conflictos: anatomía y resolución; Pull Requests + review en GitHub; `git reflog` — la red de seguridad

**Fuentes de la clase 003:**

- [Pro Git book](https://git-scm.com/book) — cap. 2 *Git Basics*, cap. 3 *Branching*.
- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub CLI manual](https://cli.github.com/manual/)

<a id="t-metafeature"></a>

## Meta-feature

La predicción de un modelo base usada como columna.

Una meta-feature es una columna construida con la predicción de un modelo base y que se entrega a otro modelo. Puede ser una clase, un número o una probabilidad por clase. Así el meta-modelo trabaja con las opiniones de los integrantes en lugar de, o además de, los datos crudos. Usá probabilidades o puntajes cuando estén disponibles, porque conservan más información que la etiqueta, y generalas siempre de forma out-of-fold.

**Ejemplo:** Con tres modelos en un problema binario podés tener tres columnas, cada una con la probabilidad de la clase positiva según un modelo.

**Clases:** [Clase 090 — Stacking (stacked generalization)](../../classes/parte-1-machine-learning-clasico/090-stacking/README.md)

**Términos asociados:** [Meta-modelo](m.md#t-metamodelo) · [Out-of-fold (OOF)](o.md#t-outoffoldoof) · [Stacking (stacked generalization)](s.md#t-stackingstackedgeneralization) · [`passthrough=True`](p.md#t-passthroughtrue)

**Contenidos asociados:** Idea: ensamble de dos niveles; Base learners heterogéneos; Meta-modelo (blender); Out-of-fold predictions; `StackingClassifier` / `StackingRegressor`; `passthrough`; Costo y cuándo conviene

**Fuentes de la clase 090:**

- Géron, **cap. 7** § *Stacking*.
- Wolpert, D. (1992). *Stacked Generalization*. Neural Networks 5(2).
- [sklearn `StackingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingClassifier.html)
- [sklearn `StackingRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingRegressor.html)
- [sklearn user guide — Stacked generalization](https://scikit-learn.org/1.8/modules/ensemble.html#stacked-generalization)

<a id="t-metamodelo"></a>

## Meta-modelo

El que aprende a combinar esas opiniones.

Es un modelo que aprende a partir de las salidas de otros modelos. En stacking toma sus opiniones como columnas y descubre cómo combinarlas: cuánto pesar cada una y cómo corregir errores sistemáticos. Evita tener que fijar esos pesos a mano. Conviene que sea sencillo, como una regresión logística o lineal regularizada, y que se entrene con predicciones sobre filas que los modelos base no habían visto.

**Cuidado:** Si recibe predicciones calculadas sobre el entrenamiento de cada base, premiará al que más memorizó.

**Clases:** [Clase 090 — Stacking (stacked generalization)](../../classes/parte-1-machine-learning-clasico/090-stacking/README.md)

**Términos asociados:** [Meta-modelo / blender (nivel 1)](m.md#t-metamodeloblendernivel1) · [Meta-feature](m.md#t-metafeature) · [Out-of-fold (OOF)](o.md#t-outoffoldoof) · [Stacking (stacked generalization)](s.md#t-stackingstackedgeneralization)

**Contenidos asociados:** Idea: ensamble de dos niveles; Base learners heterogéneos; Meta-modelo (blender); Out-of-fold predictions; `StackingClassifier` / `StackingRegressor`; `passthrough`; Costo y cuándo conviene

**Fuentes de la clase 090:**

- Géron, **cap. 7** § *Stacking*.
- Wolpert, D. (1992). *Stacked Generalization*. Neural Networks 5(2).
- [sklearn `StackingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingClassifier.html)
- [sklearn `StackingRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingRegressor.html)
- [sklearn user guide — Stacked generalization](https://scikit-learn.org/1.8/modules/ensemble.html#stacked-generalization)

<a id="t-metamodeloblendernivel1"></a>

## Meta-modelo / blender (nivel 1)

Modelo que toma como input las predicciones de los base learners y produce la predicción final. Suele ser **simple** (LogisticRegression, Ridge) porque su input ya es altamente predictivo y un modelo complejo overfitearía.

El meta-modelo o blender es el segundo nivel del stacking: recibe las predicciones de los modelos base y produce la respuesta final. Aprende qué modelo es más confiable y cómo compensar sus errores. Como sus entradas ya contienen mucha señal y suelen estar correlacionadas, normalmente alcanza con algo simple y regularizado, como regresión logística o Ridge. Entrenalo siempre con predicciones out-of-fold, para que aprenda cómo se comportan los modelos sobre datos no vistos.

**Cuidado:** Un blender muy flexible puede sobreajustar esas pocas meta-features.

**Clases:** [Clase 090 — Stacking (stacked generalization)](../../classes/parte-1-machine-learning-clasico/090-stacking/README.md)

**Términos asociados:** [Meta-modelo](m.md#t-metamodelo) · [Meta-feature](m.md#t-metafeature) · [Out-of-fold predictions (OOF)](o.md#t-outoffoldpredictionsoof) · [Regularización](r.md#t-regularizacion)

**Contenidos asociados:** Idea: ensamble de dos niveles; Base learners heterogéneos; Meta-modelo (blender); Out-of-fold predictions; `StackingClassifier` / `StackingRegressor`; `passthrough`; Costo y cuándo conviene

**Fuentes de la clase 090:**

- Géron, **cap. 7** § *Stacking*.
- Wolpert, D. (1992). *Stacked Generalization*. Neural Networks 5(2).
- [sklearn `StackingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingClassifier.html)
- [sklearn `StackingRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingRegressor.html)
- [sklearn user guide — Stacked generalization](https://scikit-learn.org/1.8/modules/ensemble.html#stacked-generalization)

<a id="t-metadata"></a>

## Metadata

Información sobre el dataset: tamaños, formas, clases.

Es la información que describe un dataset sin ser los ejemplos mismos: cuántos hay en cada partición, la forma y el tipo de cada característica, los nombres de las clases, la procedencia. En TensorFlow Datasets se obtiene pidiendo la información junto con los datos. Sirve para construir la capa de salida correcta, calcular steps por época y traducir índices a etiquetas sin escribir esos valores a mano.

**Clases:** [Clase 127 — TensorFlow Datasets (TFDS)](../../classes/parte-2-deep-learning/127-tensorflow-datasets-tfds/README.md)

**Términos asociados:** [Catálogo](c.md#t-catalogo) · [Split](s.md#t-split) · [Schema](s.md#t-schema) · [Versión](v.md#t-version)

**Fuentes de la clase 127:**

- Géron, **cap. 13** — *The TensorFlow Datasets (TFDS) Project*.
- [TFDS catalog](https://www.tensorflow.org/datasets/catalog/overview).
- [Hugging Face datasets](https://huggingface.co/docs/datasets/).

<a id="t-metodo"></a>

## Método

Una función que pertenece a la clase (`alumno.promedio()`).

Reúne el comportamiento junto a los datos que usa. Es una función definida dentro de la clase y, al llamarla desde una instancia, Python le entrega ese objeto como primer argumento, que por convención se llama `self`. Así puede leer o actualizar sus atributos. Creá métodos para acciones propias del objeto; una operación que no usa su estado quizá quede mejor como función suelta.

**Ejemplo:** `cuenta.depositar(monto)` actualiza el saldo de esa cuenta.

**Cuidado:** Olvidar `self` en la definición produce un error confuso sobre la cantidad de argumentos.

**Clases:** [Clase 010 — OOP básico, dataclasses, herencia](../../classes/parte-0-prerrequisitos/010-oop-basico-dataclasses-herencia/README.md)

**Términos asociados:** [Función](f.md#t-funcion) · [Clase](c.md#t-clase) · [Atributo](a.md#t-atributo) · [Método dunder ("magic method")](m.md#t-metododundermagicmethod)

**Contenidos asociados:** Clase mínima: `__init__` + atributos + métodos; `@dataclass(frozen=True)`; Herencia + `super()`; Composición > herencia; Métodos dunder; `dataclass` vs `NamedTuple` vs `TypedDict`

**Fuentes de la clase 010:**

- Ramalho, *Fluent Python* 2e — caps. 5, 11, 14.
- [`dataclasses` docs](https://docs.python.org/3.12/library/dataclasses.html)
- [Python Tutorial — Classes](https://docs.python.org/3.12/tutorial/classes.html)

<a id="t-metododundermagicmethod"></a>

## Método dunder ("magic method")

Método con doble underscore (`__init__`, `__repr__`, `__eq__`, `__lt__`, `__len__`, `__iter__`, `__add__`). Python los invoca implícitamente con sintaxis especial (`len(obj)` → `obj.__len__()`).

Hacen que tus objetos funcionen con la sintaxis habitual de Python. Si definís `__len__`, tu objeto responde a `len`; con `__repr__` se muestra de forma útil al depurar; con `__eq__` controlás qué significa ser igual. No suele hacer falta llamarlos directamente. Implementá solo los que tengan un significado natural para tu clase. `dataclass` puede generar varios de los más comunes por vos.

**Ejemplo:** Definir `__repr__` hace que imprimir una lista de tus objetos muestre sus datos.

**Cuidado:** Redefinir `__eq__` sin `__hash__` deja las instancias como no hashables.

**Clases:** [Clase 010 — OOP básico, dataclasses, herencia](../../classes/parte-0-prerrequisitos/010-oop-basico-dataclasses-herencia/README.md)

**Términos asociados:** [Clase](c.md#t-clase) · [`@dataclass`](simbolos.md#t-dataclass) · [Hashable](h.md#t-hashable) · [Context manager](c.md#t-contextmanager)

**Contenidos asociados:** Clase mínima: `__init__` + atributos + métodos; `@dataclass(frozen=True)`; Herencia + `super()`; Composición > herencia; Métodos dunder; `dataclass` vs `NamedTuple` vs `TypedDict`

**Fuentes de la clase 010:**

- Ramalho, *Fluent Python* 2e — caps. 5, 11, 14.
- [`dataclasses` docs](https://docs.python.org/3.12/library/dataclasses.html)
- [Python Tutorial — Classes](https://docs.python.org/3.12/tutorial/classes.html)

<a id="t-metodosupervisado"></a>

## Método supervisado

Usa las etiquetas `y`; LDA lo es, y los demás se usan aquí sin ellas.

Un método supervisado usa las etiquetas para aprender. En reducción de dimensionalidad, LDA busca direcciones que separen bien las clases, mientras PCA, MDS, Isomap o t-SNE se usan aquí sin mirarlas. Aprovechar la etiqueta puede dar representaciones más útiles para clasificar, pero requiere datos etiquetados y un ajuste cuidadoso. Entrená la transformación solo con el conjunto de entrenamiento, dentro del pipeline.

**Ejemplo:** LDA proyecta flores etiquetadas por especie buscando que las especies queden lo más separadas posible.

**Cuidado:** Ajustar LDA con todos los datos antes de partirlos filtra las etiquetas de test. LDA genera como máximo una dimensión menos que la cantidad de clases.

**Clases:** [Clase 094 — MDS, Isomap, t-SNE, UMAP, LDA](../../classes/parte-1-machine-learning-clasico/094-mds-isomap-t-sne-umap-lda/README.md)

**Términos asociados:** [Aprendizaje supervisado](a.md#t-aprendizajesupervisado) · [Aprendizaje no supervisado](a.md#t-aprendizajenosupervisado) · [Etiqueta (`y`)](e.md#t-etiquetay) · [Leakage](l.md#t-leakage)

**Fuentes de la clase 094:**

- Géron, *Hands-On ML*, cap. 8 — "Other Dimensionality Reduction Techniques".
- McInnes, Healy & Melville (2018). *UMAP: Uniform Manifold Approximation and Projection*. arXiv:1802.03426.
- van der Maaten & Hinton (2008). *Visualizing Data using t-SNE*. JMLR.
- Documentación: <https://umap-learn.readthedocs.io/> · <https://scikit-learn.org/1.8/modules/manifold.html>

<a id="t-metrica"></a>

## Métrica

El número que leés vos (accuracy, MAE); no guía el gradiente.

Una métrica es el número que usás para juzgar el desempeño en términos comprensibles, como accuracy o error absoluto medio. A diferencia de la pérdida, normalmente no guía los gradientes. Elegila según qué errores importan y comparala contra un modelo base simple. En Keras la declarás al compilar para verla durante el entrenamiento, y los callbacks pueden usarla para decidir cuándo guardar o detenerse.

**Cuidado:** Con clases desbalanceadas, una accuracy alta puede ocultar que casi nunca detectás la clase rara.

**Clases:** [Clase 101 — Regresión y clasificación con MLP](../../classes/parte-2-deep-learning/101-regresion-y-clasificacion-con-mlp/README.md) · [Clase 119 — Losses, métricas, capas, modelos custom](../../classes/parte-2-deep-learning/119-losses-metricas-capas-modelos-custom/README.md) · [Clase 195 — Versionado de modelos y experimentos con MLflow](../../classes/parte-4-mlops/195-versionado-de-modelos-y-experimentos-con-mlflow/README.md)

**Términos asociados:** [Pérdida](p.md#t-perdida) · [Accuracy](a.md#t-accuracy) · [MAE](m.md#t-mae) · [Métrica vs función de costo](m.md#t-metricavsfunciondecosto)

**Fuentes de la clase 101:**

- Géron, **cap. 10** — *Building an Image Classifier Using the Sequential API* y *Building a Regression MLP*.
- [Keras docs — Training & evaluation](https://keras.io/guides/training_with_built_in_methods/).
- [Keras docs — Callbacks API](https://keras.io/api/callbacks/).
- Glorot & Bengio (2010), *Understanding the difficulty of training deep feedforward neural networks*.

<a id="t-metricatecnica"></a>

## Métrica técnica

Qué tan bien predice el modelo.

Permite comparar modelos de forma rápida y repetible, midiendo la calidad de sus predicciones: accuracy, F1, RMSE u otras según la tarea. La calculás en datos que el modelo no usó para aprender. Elegila de modo que refleje el costo de los errores que le importan al negocio, y acompañala con un modelo base para interpretar el número. Es un medio: no demuestra por sí sola que haya beneficio real.

**Clases:** [Clase 061 — CRISP-DM como framework metodológico](../../classes/parte-1-machine-learning-clasico/061-crisp-dm-como-framework-metodologico/README.md)

**Términos asociados:** [Criterio de éxito de negocio](c.md#t-criteriodeexitodenegocio) · [Accuracy](a.md#t-accuracy) · [RMSE](r.md#t-rmse) · [Baseline](b.md#t-baseline)

**Contenidos asociados:** Business Understanding; Data Understanding; Data Preparation; Modeling; Evaluation; Deployment; Iteración + comparación TDSP / ML lifecycle

**Fuentes de la clase 061:**

- [CRISP-DM 1.0 step-by-step data mining guide](https://www.kde.cs.uni-kassel.de/wp-content/uploads/lehre/ws2012-13/kdd/files/CRISPWP-0800.pdf)
- Géron, **cap. 2** *End-to-End Machine Learning Project*.
- [Microsoft Team Data Science Process (TDSP)](https://learn.microsoft.com/en-us/azure/architecture/data-science-process/overview)
- [Google ML Lifecycle / MLOps levels](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)

<a id="t-metricavsfunciondecosto"></a>

## Métrica vs función de costo

La **métrica** la elige el negocio (RMSE en dólares, recall en fraude); la **función de costo** la usa el optimizador internamente (puede ser distinta — MSE para entrenar, RMSE para reportar).

Distingue dos cosas que a menudo se confunden. La métrica expresa qué significa hacerlo bien para el problema y se reporta a las personas. La función de costo es lo que el algoritmo minimiza al ajustar, elegida también por su conveniencia matemática. Pueden coincidir o no. Definí primero la métrica según el costo real de los errores y usala para comparar modelos; si hay mucha distancia con la función de costo, considerá cambiarla o ajustar el umbral.

**Ejemplo:** Entrenar un clasificador con pérdida logística y elegirlo según recall.

**Cuidado:** Que baje el costo no garantiza que mejore la métrica.

**Clases:** [Clase 054 — Proyecto end-to-end: visión, datos, exploración, preparación](../../classes/parte-1-machine-learning-clasico/054-proyecto-end-to-end-vision-datos-exploracion-preparacion/README.md)

**Términos asociados:** [RMSE](r.md#t-rmse) · [MAE](m.md#t-mae) · [`scoring`](s.md#t-scoring) · [Framing](f.md#t-framing)

**Contenidos asociados:** Framing del problema; EDA: describe, hist, corr, geo plot; Stratified split por income bucket; Limpieza: NaN, outliers, tipos; Encoding categórico (`OneHotEncoder`, `OrdinalEncoder`); Scaling (`StandardScaler`, `MinMaxScaler`); Pipelines + `ColumnTransformer`

**Fuentes de la clase 054:**

- Géron, **cap. 2** — *End-to-End Machine Learning Project* (California Housing).
- [sklearn — `Pipeline` y `ColumnTransformer`](https://scikit-learn.org/1.8/modules/compose.html)
- [sklearn — `impute` (`SimpleImputer`, `KNNImputer`, `IterativeImputer`)](https://scikit-learn.org/1.8/modules/impute.html)
- [sklearn — `TargetEncoder`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.TargetEncoder.html)
- [`category_encoders` docs](https://contrib.scikit-learn.org/category_encoders/)
- Rubin, D. B. (1976). *Inference and missing data*. Biometrika.

<a id="t-mft"></a>

## MFT

Casos obvios que el modelo tiene que acertar.

La prueba de funcionalidad mínima verifica capacidades básicas que el modelo no puede fallar. Construís casos pequeños y claros cuya respuesta correcta conocés, y exigís una tasa de acierto definida de antemano. Funciona como un test unitario de comportamiento y complementa la accuracy promedio, que puede ocultar errores en situaciones elementales. Sumá como casos nuevos los errores que descubras en producción.

**Ejemplo:** Una reseña evidentemente negativa debe clasificarse como negativa.

**Cuidado:** Solo cubre lo que imaginaste: pasar no garantiza buen desempeño con datos reales.

**Clases:** [Clase 207 — Testing de modelos: invariance + behavioral tests](../../classes/parte-4-mlops/207-testing-de-modelos-invariance-behavioral-tests/README.md)

**Términos asociados:** [Invarianza (INV)](i.md#t-invarianzainv) · [Direccional (DIR)](d.md#t-direccionaldir) · [Tasa de falla](t.md#t-tasadefalla) · [Slice](s.md#t-slice)

**Contenidos asociados:** Accuracy ≠ corrección — los 3 tipos de test; Invariance tests; Directional tests; MFT (Minimum Functionality); Slice-based testing; Integración con CI

**Fuentes de la clase 207:**

- Ribeiro, M. et al. *Beyond Accuracy: Behavioral Testing of NLP Models with CheckList* (ACL 2020) — el paper que estableció el vocabulario.
- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 9** — *Continual Learning and Test in Production*.
- [Deepchecks docs](https://docs.deepchecks.com/) — suites para tabular/vision/NLP.
- [CheckList GitHub](https://github.com/marcotcr/checklist) — framework de Ribeiro.
- [promptfoo](https://www.promptfoo.dev/) / [LangSmith](https://www.langchain.com/langsmith) — equivalente para LLMs.

<a id="t-mhagqamqa"></a>

## MHA / GQA / MQA

Una KV head por query head / una por grupo / una sola.

Son formas de repartir las cabezas de atención. En MHA, cada cabeza de query tiene su propia cabeza de keys y values. En MQA, todas comparten una sola. GQA es intermedia: grupos de queries comparten una. Menos cabezas KV reducen la memoria de la caché y el tráfico al generar, con posible costo en calidad. GQA se usa mucho porque ofrece un compromiso entre ambos extremos.

**Cuidado:** Es una decisión de arquitectura tomada al entrenar, no un ajuste que cambies libremente al servir.

**Clases:** [Clase 144 — Flash Attention v2/v3, RoPE, GQA: el motor de los LLMs modernos](../../classes/parte-2-deep-learning/144-flash-attention-rope-gqa-llm-engines/README.md)

**Términos asociados:** [KV cache](k.md#t-kvcache) · [Query (`Q`)](q.md#t-queryq) · [Key (`K`)](k.md#t-keyk) · [FlashAttention](f.md#t-flashattention)

**Fuentes de la clase 144:**

- Dao et al. (2022, 2023, 2024), *FlashAttention v1/v2/v3*.
- Su et al. (2021), *RoFormer: Enhanced Transformer with Rotary Position Embedding*.
- Ainslie et al. (2023), *GQA: Training Generalized Multi-Query Transformer Models*.
- Touvron et al. (2023), *Llama 2*.

<a id="t-minsamples"></a>

## `min_samples`

Cantidad mínima de puntos (incluyendo el propio) dentro de `eps` para que un punto se considere **core**. Reglas orientativas para empezar: `dim + 1` como piso o `2 * dim`; típicamente 4–10 para 2D.

Es la cantidad de puntos, incluido el propio, que debe haber dentro del radio para que un punto sea central en DBSCAN. Regula cuán densa tiene que ser una zona para iniciar o extender un grupo. Valores mayores exigen más evidencia, descartan más puntos como ruido y evitan que cadenas finas unan clusters. Aumentalo con datos ruidosos o de más dimensiones, y ajustalo junto con eps.

**Cuidado:** Si superás el tamaño típico de los grupos pequeños, estos pueden desaparecer como ruido.

**Clases:** [Clase 096 — DBSCAN](../../classes/parte-1-machine-learning-clasico/096-dbscan/README.md)

**Términos asociados:** [`eps` (epsilon)](e.md#t-epsepsilon) · [Core point](c.md#t-corepoint) · [DBSCAN](d.md#t-dbscan) · [Noise point (outlier)](n.md#t-noisepointoutlier)

**Contenidos asociados:** Intuición de densidad vs centroides; Hiperparámetros `eps` y `min_samples`; Core / border / noise points; k-distance plot para elegir `eps`; Etiqueta `-1` y detección de outliers; Limitaciones: densidad uniforme, curse of dimensionality; HDBSCAN como evolución

**Fuentes de la clase 096:**

- Géron, **cap. 9** § "DBSCAN".
- [scikit-learn DBSCAN user guide](https://scikit-learn.org/1.8/modules/clustering.html#dbscan)
- [HDBSCAN docs](https://hdbscan.readthedocs.io/) (scikit-learn ya incluye `sklearn.cluster.HDBSCAN`)
- Ester et al. (1996), *A Density-Based Algorithm for Discovering Clusters in Large Spatial Databases with Noise* — paper original.

<a id="t-minsamplesleaf"></a>

## `min_samples_leaf`

Mínimo de muestras que debe quedar en **cada hoja resultante** del split. Default 1 (hojas con 1 sample → memorización). Subirlo a 5–20 suaviza la frontera.

Establece cuántas muestras, como mínimo, tienen que quedar en cada hoja después de un corte. Evita que el árbol aísle casos individuales para acertarlos de memoria. Cualquier corte que dejaría un hijo por debajo del mínimo se descarta. El efecto es una frontera más suave en clasificación y predicciones menos extremas en regresión. Es especialmente útil cuando querés probabilidades más estables, porque cada una se calcula sobre un grupo con cierto tamaño. Ajustalo con validación cruzada.

**Cuidado:** Con clases muy desbalanceadas, un mínimo alto puede impedir que el árbol aísle la clase minoritaria.

**Clases:** [Clase 081 — Regularización de árboles](../../classes/parte-1-machine-learning-clasico/081-regularizacion-de-arboles/README.md)

**Términos asociados:** [`min_samples_split`](m.md#t-minsamplessplit) · [`max_depth`](m.md#t-maxdepth) · [Hoja (leaf)](h.md#t-hojaleaf) · [Sobreajuste](s.md#t-sobreajuste)

**Contenidos asociados:** Árboles sin regularizar = overfitting garantizado; `max_depth` y `max_leaf_nodes`; `min_samples_split` / `min_samples_leaf`; `max_features`; `ccp_alpha` (cost-complexity pruning); Pre-pruning vs post-pruning

**Fuentes de la clase 081:**

- Géron, **cap. 6** § "Regularization Hyperparameters".
- [scikit-learn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [scikit-learn — Post pruning decision trees with cost complexity pruning](https://scikit-learn.org/1.8/auto_examples/tree/plot_cost_complexity_pruning.html)
- Breiman, Friedman, Olshen & Stone (1984), *Classification and Regression Trees* — el paper original de CART y cost-complexity pruning.

<a id="t-minsamplessplit"></a>

## `min_samples_split`

Mínimo de muestras que un nodo necesita para ser **candidato a split**. Default 2 (cualquier nodo se parte). Subirlo (ej. 20) bloquea splits sobre muestras chicas, que suelen ser ruido.

Define cuántas muestras necesita un nodo para que el árbol intente dividirlo. Sirve para evitar reglas construidas sobre grupos diminutos, donde cualquier diferencia puede ser casualidad. Si el nodo tiene menos muestras que el mínimo, queda como hoja. Con el valor por defecto, dos, casi cualquier nodo se puede partir. Subilo cuando veas ramas muy específicas o sobreajuste, y buscá el valor con validación cruzada junto con los otros límites del árbol.

**Cuidado:** No controla el tamaño de los hijos: un nodo grande puede partirse dejando una hoja con una sola muestra. Para eso está min_samples_leaf.

**Clases:** [Clase 081 — Regularización de árboles](../../classes/parte-1-machine-learning-clasico/081-regularizacion-de-arboles/README.md)

**Términos asociados:** [`min_samples_leaf`](m.md#t-minsamplesleaf) · [`max_depth`](m.md#t-maxdepth) · [Pre-pruning](p.md#t-prepruning) · [Sobreajuste](s.md#t-sobreajuste)

**Contenidos asociados:** Árboles sin regularizar = overfitting garantizado; `max_depth` y `max_leaf_nodes`; `min_samples_split` / `min_samples_leaf`; `max_features`; `ccp_alpha` (cost-complexity pruning); Pre-pruning vs post-pruning

**Fuentes de la clase 081:**

- Géron, **cap. 6** § "Regularization Hyperparameters".
- [scikit-learn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [scikit-learn — Post pruning decision trees with cost complexity pruning](https://scikit-learn.org/1.8/auto_examples/tree/plot_cost_complexity_pruning.html)
- Breiman, Friedman, Olshen & Stone (1984), *Classification and Regression Trees* — el paper original de CART y cost-complexity pruning.

<a id="t-minibatchgradientdescent"></a>

## Mini-batch Gradient Descent

Usa lotes de tamaño `b` (típicamente 32, 64, 128, 256). Combina lo mejor: vectorizable (rápido en GPU), menos ruidoso que SGD, mucho más liviano que BGD. Es el estándar de facto en deep learning.

Busca un punto medio entre usar todos los datos y usar uno solo. En cada paso toma un lote pequeño, promedia su gradiente y actualiza. Aprovecha el cálculo vectorizado y reduce el ruido respecto de una muestra individual, sin necesitar todo en memoria. Es la opción habitual al entrenar redes neuronales. El tamaño de lote interactúa con la tasa de aprendizaje y la memoria disponible, así que ajustalos juntos.

**Clases:** [Clase 070 — Gradient Descent: batch, stochastic, mini-batch](../../classes/parte-1-machine-learning-clasico/070-gradient-descent-batch-stochastic-mini-batch/README.md)

**Términos asociados:** [Batch Gradient Descent (BGD)](b.md#t-batchgradientdescentbgd) · [Stochastic Gradient Descent (SGD)](s.md#t-stochasticgradientdescentsgd) · [Epoch](e.md#t-epoch) · [Learning rate `η` (eta)](l.md#t-learningrateeta)

**Contenidos asociados:** Gradiente de la MSE y regla de update `θ := θ - η·∇`; Batch GD: usa todo el dataset por step; Stochastic GD: 1 muestra por step; Mini-batch GD: lotes de 32–256; Learning rate `η` y learning schedule; Feature scaling como prerrequisito; `SGDRegressor` de sklearn

**Fuentes de la clase 070:**

- Géron, **cap. 4** — *Training Models*, sección "Gradient Descent".
- [scikit-learn — `SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html)
- [scikit-learn — Stochastic Gradient Descent user guide](https://scikit-learn.org/1.8/modules/sgd.html)
- [Sebastian Ruder — *An overview of gradient descent optimization algorithms*](https://www.ruder.io/optimizing-gradient-descent/)

<a id="t-miradalook"></a>

## Mirada (look)

Cada vez que analizás datos parciales con posibilidad de frenar.

Es cada análisis de datos parciales en el que podrías decidir frenar el experimento. Si en cada mirada usás el umbral habitual, las oportunidades de equivocarte se acumulan y suben los falsos positivos. Los diseños secuenciales planifican las miradas, o cómo ir gastando alfa en ellas, con umbrales ajustados. Usalos cuando terminar antes tiene valor real. Fijá el plan antes.

**Cuidado:** Cortar temprano también tiende a sobreestimar el efecto observado.

**Clases:** [Clase 186 — CUPED, sequential testing, always-valid p-values](../../classes/parte-3-estadistica-inferencial/186-cuped-sequential-testing-always-valid-p-values/README.md)

**Términos asociados:** [Frontera](f.md#t-frontera) · [p-value siempre válido](p.md#t-pvaluesiemprevalido) · [α](simbolos.md#t-α) · [Falso positivo](f.md#t-falsopositivo)

**Fuentes de la clase 186:**

- Deng, Xu, Kohavi & Walker (2013), *Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data*, WSDM.
- Howard, Ramdas, McAuliffe & Sekhon (2021), *Time-uniform, nonparametric, nonasymptotic confidence sequences*, Annals of Statistics.
- Kohavi, Tang & Xu (2020), *Trustworthy Online Controlled Experiments*, Cambridge.
- [confseq](https://github.com/gostevehoward/confseq).

<a id="t-mnist"></a>

## MNIST

Dataset de 70.000 imágenes de dígitos manuscritos (0-9), 28×28 píxeles en escala de grises, aplanadas a vectores de 784 features. Split convencional: 60k train + 10k test, ya barajado. Es el "hello world" de ML — chico, limpio, sin sorpresas.

Ofrece un problema de clasificación de imágenes ya limpio, para que puedas concentrarte en aprender métodos y no en conseguir datos. Son dígitos manuscritos pequeños en escala de grises, cada uno aplanado como un vector de píxeles con su etiqueta, con una partición convencional de entrenamiento y prueba. Usalo para aprender, probar que un pipeline funciona o comparar ideas básicas. Un buen resultado acá no anticipa desempeño en imágenes reales más difíciles.

**Clases:** [Clase 062 — Clasificación binaria con MNIST](../../classes/parte-1-machine-learning-clasico/062-clasificacion-binaria-con-mnist/README.md)

**Términos asociados:** [Clasificación binaria](c.md#t-clasificacionbinaria) · [Clasificación multiclase](c.md#t-clasificacionmulticlase) · [`SGDClassifier`](s.md#t-sgdclassifier) · [Confusion matrix](c.md#t-confusionmatrix)

**Contenidos asociados:** `fetch_openml('mnist_784')`; Target binario 5 vs no-5; `SGDClassifier(random_state=42)`; `cross_val_score` + `StratifiedKFold`; Accuracy paradox; `predict` vs `decision_function` vs `predict_proba`

**Fuentes de la clase 062:**

- Géron, **cap. 3** § "Training a Binary Classifier" y "Measuring Accuracy Using Cross-Validation".
- [sklearn `SGDClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDClassifier.html)
- [sklearn `fetch_openml`](https://scikit-learn.org/1.8/modules/generated/sklearn.datasets.fetch_openml.html)
- [sklearn `StratifiedKFold`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.StratifiedKFold.html)

<a id="t-modecollapse"></a>

## Mode collapse

`G` produce poca variedad.

Es la falla en la que el generador de una GAN produce poca variedad: descubre unas pocas salidas que engañan al discriminador y las repite, ignorando otras zonas de los datos. Se detecta mirando muchas muestras juntas o midiendo qué clases aparecen. Se combate con pérdidas como WGAN-GP, ajustando el equilibrio entre redes o cambiando la arquitectura. Revisalo siempre, porque imágenes individuales muy buenas pueden esconderlo.

**Ejemplo:** Un generador de dígitos que casi solo dibuja un mismo número.

**Cuidado:** La pérdida puede verse estable mientras la diversidad se derrumba.

**Clases:** [Clase 158 — GANs: DCGAN, Progressive GAN, StyleGAN](../../classes/parte-2-deep-learning/158-gans-dcgan-progressive-gan-stylegan/README.md)

**Términos asociados:** [Generador `G`](g.md#t-generadorg) · [Discriminador `D`](d.md#t-discriminadord) · [FID](f.md#t-fid)

**Fuentes de la clase 158:**

- Géron, **cap. 17** — *Generative Adversarial Networks*.
- Goodfellow et al. (2014), *Generative Adversarial Networks*, NeurIPS.
- Radford et al. (2015), *DCGAN*, ICLR.
- Karras et al. (2018), *Progressive Growing of GANs*, ICLR.
- Karras et al. (2019, 2020, 2021), *StyleGAN1/2/3*, NeurIPS/CVPR.
- Gulrajani et al. (2017), *WGAN-GP*, NeurIPS.

<a id="t-modelcard"></a>

## Model card

Documento corto (markdown, una página) que registra: dataset, features, modelo, métricas en CV, hiperparámetros, fecha, supuestos y limitaciones. Práctica de Google/Hugging Face. Te salva cuando volvés al proyecto 3 meses después.

Es una ficha que acompaña al modelo y explica qué hace, con qué datos se entrenó, cómo se evaluó, para qué usos sirve y dónde falla. Resuelve la pérdida de contexto: otras personas, y vos más adelante, pueden decidir si aplicarlo. Escribila al entrenar y actualizala con cada versión. Incluí resultados por subgrupos cuando el impacto lo justifique, límites conocidos y responsables.

**Ejemplo:** Un archivo markdown junto al artefacto con datos, métricas, supuestos y limitaciones.

**Cuidado:** Una ficha desactualizada o que solo muestra lo favorable genera falsa confianza.

**Clases:** [Clase 056 — Selección y entrenamiento de modelo](../../classes/parte-1-machine-learning-clasico/056-seleccion-y-entrenamiento-de-modelo/README.md) · [Clase 059 — Launch, monitoreo y mantenimiento de modelos](../../classes/parte-1-machine-learning-clasico/059-launch-monitoreo-y-mantenimiento/README.md) · [Clase 060 — Model Cards y Responsible ML](../../classes/parte-1-machine-learning-clasico/060-model-cards-y-responsible-ml/README.md)

**Términos asociados:** [Deployment](d.md#t-deployment) · [`joblib.dump` / `joblib.load`](j.md#t-joblibdumpjoblibload) · [Sampling bias](s.md#t-samplingbias) · [Concept drift](c.md#t-conceptdrift)

**Contenidos asociados:** Entrenar baseline `LinearRegression` y medir RMSE en train; `DecisionTreeRegressor` con RMSE = 0 en train; `cross_val_score(..., cv=10, scoring='neg_root_mean_squared_error')`; `RandomForestRegressor` y comparación con los anteriores; `learning_curve` — train vs validation score vs tamaño de muestra; `validation_curve` — score vs un hiperparámetro; Decidir cuándo pasar a HPO vs cuándo seguir feature-engineering

**Fuentes de la clase 056:**

- Géron, **cap. 2** § *Select and Train a Model* + § *Better Evaluation Using Cross-Validation*.
- [sklearn `cross_val_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_score.html)
- [sklearn `learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html)
- [sklearn Scoring parameter](https://scikit-learn.org/1.8/modules/model_evaluation.html#scoring-parameter)
- [Model Cards for Model Reporting (Mitchell et al., 2019)](https://arxiv.org/abs/1810.03993)

<a id="t-modelregistry"></a>

## Model Registry

Catálogo de modelos con sus versiones.

Es un catálogo central de modelos con sus versiones y metadatos. Resuelve saber qué modelo está en producción, de dónde salió y cuál era el anterior. Se registra cada versión y después se despliega desde allí; registrar no implica estar sirviendo, son pasos distintos. Usalo cuando hay más de un modelo, varias personas trabajando o necesidad de auditar y volver atrás.

**Cuidado:** Sin guardar datos, código y métricas asociados, el registro es solo una lista de archivos.

**Clases:** [Clase 168 — Despliegue en Vertex AI](../../classes/parte-2-deep-learning/168-despliegue-en-vertex-ai/README.md)

**Términos asociados:** [Servicio administrado](s.md#t-servicioadministrado) · [SavedModel](s.md#t-savedmodel) · [Traffic split](t.md#t-trafficsplit) · [Réplica](r.md#t-replica)

**Fuentes de la clase 168:**

- Géron, **cap. 19** — *Deploying a Model to Vertex AI*.
- [Vertex AI docs](https://cloud.google.com/vertex-ai/docs).
- [SageMaker docs](https://docs.aws.amazon.com/sagemaker/).
- [Modal](https://modal.com/), [Replicate](https://replicate.com/).

<a id="t-modelbasedlearning"></a>

## Model-based learning

Se asume una forma funcional (lineal, árbol, red neuronal) con parámetros `θ`, y se ajustan los `θ` minimizando una función de costo sobre el train set. Una vez entrenado, podés tirar el dataset: el modelo es autocontenido. Ejemplos: regresión lineal/logística, random forest, redes neuronales.

Consiste en suponer una forma para la relación entre entradas y salida y ajustar sus parámetros minimizando una función de costo. Después, para predecir, usás el modelo ajustado sin consultar los ejemplos originales. Incluye regresiones, árboles y redes neuronales. La predicción suele ser eficiente y el resultado compacto. La elección de la forma define qué patrones puede capturar: demasiado rígida subajusta y demasiado flexible puede memorizar.

**Ejemplo:** Una regresión lineal guarda un coeficiente por característica y un intercepto.

**Cuidado:** Conservá datos y código para poder auditar y reentrenar, aunque el modelo no los necesite al predecir.

**Clases:** [Clase 050 — Panorama del ML: tipos, batch vs online, instance vs model-based](../../classes/parte-1-machine-learning-clasico/050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md)

**Términos asociados:** [Instance-based learning](i.md#t-instancebasedlearning) · [Entrenar (`fit`)](e.md#t-entrenarfit) · [Capacidad](c.md#t-capacidad) · [Métrica vs función de costo](m.md#t-metricavsfunciondecosto)

**Contenidos asociados:** Qué es ML (Samuel 1959, Mitchell 1997); Aprendizaje supervisado; Aprendizaje no supervisado; Semi-supervisado y auto-supervisado; Aprendizaje por refuerzo; Batch vs online learning; Instance-based vs model-based

**Fuentes de la clase 050:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed., O'Reilly, 2022), **cap. 1** — *The Machine Learning Landscape*.
- [scikit-learn User Guide — Supervised learning](https://scikit-learn.org/1.8/supervised_learning.html)
- [scikit-learn User Guide — Unsupervised learning](https://scikit-learn.org/1.8/unsupervised_learning.html)
- [scikit-learn — Scaling strategies (out-of-core)](https://scikit-learn.org/1.8/computing/scaling_strategies.html) — base teórica de `partial_fit`.
- Mitchell, T. *Machine Learning* (McGraw-Hill, 1997) — definición clásica de aprendizaje (T, P, E).
- [Distill — *A visual exploration of Gaussian Processes*](https://distill.pub/2019/visual-exploration-gaussian-processes/) — bonus para entender model-based no paramétrico.

<a id="t-modeljson"></a>

## `model.json`

Archivo con la arquitectura y la lista de archivos de pesos.

Es el archivo principal de un modelo de TensorFlow.js: describe la arquitectura y lista los archivos binarios donde están los pesos. El navegador lo descarga primero y después busca esos fragmentos. Se genera con el conversor o al guardar desde la librería. Tenés que servirlo por HTTP junto con sus pesos, y conviene cachearlos para no descargarlos en cada visita.

**Cuidado:** Mover o renombrar los archivos de pesos sin actualizar las rutas rompe la carga.

**Clases:** [Clase 170 — TensorFlow.js (navegador)](../../classes/parte-2-deep-learning/170-tensorflow-js-navegador/README.md)

**Términos asociados:** [Client-side](c.md#t-clientside) · [Backend de TF.js](b.md#t-backenddetfjs) · [SavedModel](s.md#t-savedmodel)

**Fuentes de la clase 170:**

- Géron, **cap. 19** — *Running a Model in a Web Page*.
- [TensorFlow.js docs](https://www.tensorflow.org/js).
- [transformers.js](https://huggingface.co/docs/transformers.js).
- [ONNX Runtime Web](https://onnxruntime.ai/docs/tutorials/web/).
- [MLC WebLLM](https://webllm.mlc.ai/).

<a id="t-modeling"></a>

## Modeling

Fase 4. Selección de técnicas, diseño de test, entrenamiento, tuning. Entregable: modelos candidatos con métricas técnicas. Si el modelo requiere otro formato de datos, se vuelve a Data Preparation.

Es la fase donde buscás un algoritmo que capture la relación presente en los datos preparados. Elegís técnicas candidatas, definís cómo vas a probarlas, entrenás, ajustás hiperparámetros y comparás con una métrica técnica contra un modelo base. Empezá por opciones simples y sumá complejidad solo si aporta. El resultado son candidatos documentados, todavía no una decisión: eso se resuelve al evaluarlos contra los criterios del negocio.

**Clases:** [Clase 061 — CRISP-DM como framework metodológico](../../classes/parte-1-machine-learning-clasico/061-crisp-dm-como-framework-metodologico/README.md)

**Términos asociados:** [Data Preparation](d.md#t-datapreparation) · [Evaluation](e.md#t-evaluation) · [Baseline](b.md#t-baseline) · [Métrica técnica](m.md#t-metricatecnica)

**Contenidos asociados:** Business Understanding; Data Understanding; Data Preparation; Modeling; Evaluation; Deployment; Iteración + comparación TDSP / ML lifecycle

**Fuentes de la clase 061:**

- [CRISP-DM 1.0 step-by-step data mining guide](https://www.kde.cs.uni-kassel.de/wp-content/uploads/lehre/ws2012-13/kdd/files/CRISPWP-0800.pdf)
- Géron, **cap. 2** *End-to-End Machine Learning Project*.
- [Microsoft Team Data Science Process (TDSP)](https://learn.microsoft.com/en-us/azure/architecture/data-science-process/overview)
- [Google ML Lifecycle / MLOps levels](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)

<a id="t-modelobase"></a>

## Modelo base

Cada integrante del ensemble.

Es cada uno de los modelos que integran un ensamble. Puede ser del mismo tipo, como los árboles de un bosque, o de familias distintas, como en voting y stacking. Cada uno produce su predicción y el ensamble decide cómo combinarlas. Lo que conviene que aporte depende del método: en bagging, modelos flexibles cuya variabilidad se promedia; en boosting, modelos simples que corrigen de a poco. Elegilos pensando en la calidad individual y en que se equivoquen distinto.

**Cuidado:** Un modelo base muy malo puede perjudicar la combinación, sobre todo cuando todos pesan igual.

**Clases:** [Clase 083 — Voting classifiers: hard y soft](../../classes/parte-1-machine-learning-clasico/083-voting-classifiers-hard-soft/README.md) · [Clase 090 — Stacking (stacked generalization)](../../classes/parte-1-machine-learning-clasico/090-stacking/README.md) · [Clase 112 — Transfer learning, unsupervised pretraining](../../classes/parte-2-deep-learning/112-transfer-learning-unsupervised-pretraining/README.md)

**Términos asociados:** [Ensemble](e.md#t-ensemble) · [Modelo débil](m.md#t-modelodebil) · [Diversidad](d.md#t-diversidad) · [Base learners (nivel 0)](b.md#t-baselearnersnivel0)

**Fuentes de la clase 083:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3ª ed.), cap. 7 — sección "Voting Classifiers".
- scikit-learn — [`VotingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.VotingClassifier.html).
- scikit-learn — [Ensemble methods: voting classifier](https://scikit-learn.org/1.8/modules/ensemble.html#voting-classifier).

<a id="t-modelodereferencia"></a>

## Modelo de referencia

Copia congelada del modelo tras SFT.

Es una copia congelada del modelo tal como quedó después del ajuste supervisado. Durante DPO sirve de ancla: se compara cuánta probabilidad asigna a cada respuesta frente al modelo que se está entrenando, y eso limita cuánto puede alejarse. Así se evita degradar habilidades al perseguir las preferencias. Ocupa memoria adicional; con LoRA puede obtenerse desactivando el adaptador, sin duplicar la base.

**Cuidado:** No debe actualizarse con los gradientes del entrenamiento.

**Clases:** [Clase 150 — DPO y RLHF: alineamiento de LLMs](../../classes/parte-2-deep-learning/150-dpo-rlhf-alineamiento-de-llms/README.md)

**Términos asociados:** [DPO](d.md#t-dpo) · [`β`](simbolos.md#t-`β`) · [KL](k.md#t-kl) · [SFT](s.md#t-sft) · [Adapter](a.md#t-adapter)

**Fuentes de la clase 150:**

- Ouyang et al. (2022), *Training language models to follow instructions with human feedback (InstructGPT)*, NeurIPS.
- Rafailov et al. (2023), *Direct Preference Optimization*, NeurIPS.
- Ethayarajh et al. (2024), *KTO*, NeurIPS.
- Hong et al. (2024), *ORPO*.
- [TRL docs](https://huggingface.co/docs/trl).

<a id="t-modelodebil"></a>

## Modelo débil

Uno simple que acierta poco más que adivinando, como un árbol de una sola pregunta.

Un modelo débil es uno muy simple que acierta apenas mejor que adivinar. El boosting se basa en que muchos de ellos, entrenados en cadena y bien combinados, pueden formar un modelo muy preciso. El ejemplo típico es un árbol de una sola pregunta. Cada nuevo integrante se concentra en lo que todavía falla. Usar modelos débiles permite avanzar de a pasos pequeños y controlar la complejidad con la cantidad de iteraciones.

**Ejemplo:** Un tocón de decisión, un árbol de profundidad uno, es el modelo base clásico de AdaBoost.

**Cuidado:** Con modelos base demasiado complejos, el boosting puede sobreajustar muy rápido.

**Clases:** [Clase 088 — Boosting: AdaBoost y Gradient Boosting](../../classes/parte-1-machine-learning-clasico/088-boosting-adaboost-gradient-boosting/README.md)

**Términos asociados:** [Secuencial](s.md#t-secuencial) · [Peso de una fila](p.md#t-pesodeunafila) · [`learning_rate`](l.md#t-learningrate) · [Modelo base](m.md#t-modelobase)

**Fuentes de la clase 088:**

- Géron, **Hands-On Machine Learning**, 3ra ed., cap. 7 — "Ensemble Learning and Random Forests", sección **Boosting**.
- scikit-learn user guide: [Ensemble methods → Boosting](https://scikit-learn.org/1.8/modules/ensemble.html#adaboost).
- Friedman, J. (2001). *Greedy Function Approximation: A Gradient Boosting Machine*. Annals of Statistics.
- Freund & Schapire (1997). *A Decision-Theoretic Generalization of On-Line Learning and an Application to Boosting*.

<a id="t-modelojerarquico"></a>

## Modelo jerárquico

Los parámetros de cada grupo salen de una distribución común.

Resuelve el dilema entre estimar cada grupo por separado, que es ruidoso con pocos datos, y juntar todo, que borra las diferencias. Cada grupo tiene su parámetro, pero todos provienen de una distribución común cuya media y dispersión también se aprenden. Así los grupos con poca información se acercan al conjunto y los que tienen mucha mantienen su valor. Usalo con datos agrupados, como tiendas, escuelas o días. Su costo es una geometría difícil de muestrear.

**Ejemplo:** Los efectos de cada día de la semana salen de una distribución normal compartida.

**Cuidado:** Cuando la dispersión entre grupos es chica puede aparecer un embudo y haber divergencias.

**Clases:** [Clase 193 — Stack bayesiano moderno: PyMC v5, NumPyro, ArviZ](../../classes/parte-3-estadistica-inferencial/193-pymc-v5-numpyro-arviz-stack-bayesiano/README.md)

**Términos asociados:** [Embudo](e.md#t-embudo) · [No centrada](n.md#t-nocentrada) · [Prior](p.md#t-prior) · [Shrinkage](s.md#t-shrinkage) · [Divergencia](d.md#t-divergencia)

**Fuentes de la clase 193:**

- Salvatier, Wiecki & Fonnesbeck (2016), *PyMC3* — original paper.
- Phan, Pradhan & Jankowiak (2019), *NumPyro*.
- Vehtari et al. (2017), *Practical Bayesian model evaluation using leave-one-out cross-validation and WAIC*.
- McElreath (2020), *Statistical Rethinking* — best book intro bayesiano.

<a id="t-modelolinealsobrefeaturesnolineales"></a>

## Modelo lineal sobre features no lineales

Ajustar `y = w₀ + w₁x + w₂x²` es resolver un problema **lineal** en `(w₀, w₁, w₂)` aunque la curva en `x` sea una parábola. Por eso `LinearRegression` basta tras transformar.

Aclara por qué un algoritmo lineal puede dibujar curvas: la linealidad se refiere a los parámetros, no necesariamente a la variable original. Transformás la entrada en nuevas columnas, como su cuadrado o su logaritmo, y ajustás una suma ponderada de ellas. Así conservás el cálculo simple de la regresión. Usalo cuando conocés una forma plausible. La elección de transformaciones determina qué patrones puede representar.

**Clases:** [Clase 071 — Regresión polinomial](../../classes/parte-1-machine-learning-clasico/071-regresion-polinomial/README.md)

**Términos asociados:** [`PolynomialFeatures`](p.md#t-polynomialfeatures) · [Feature map `φ`](f.md#t-featuremap) · [Hipótesis lineal](h.md#t-hipotesislineal)

**Contenidos asociados:** Modelo lineal sobre features no lineales; `PolynomialFeatures(degree, include_bias, interaction_only)`; Combinatoria de features: `C(n+d, d)`; Overfitting con grado alto; Validación con train/test split; Interaction-only vs full polynomial

**Fuentes de la clase 071:**

- Géron, **cap. 4** § *Polynomial Regression* y § *Learning Curves*.
- [sklearn `PolynomialFeatures`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.PolynomialFeatures.html)
- [sklearn user guide § Polynomial regression](https://scikit-learn.org/1.8/modules/linear_model.html#polynomial-regression-extending-linear-models-with-basis-functions)

<a id="t-modoentrenamiento"></a>

## Modo entrenamiento

Estado en el que capas como Dropout o BatchNorm se comportan distinto que al predecir.

Algunas capas no deben comportarse igual al aprender que al predecir. En modo entrenamiento, Dropout apaga activaciones y BatchNorm usa las estadísticas del lote y actualiza sus promedios; en evaluación, Dropout se desactiva y BatchNorm usa los promedios acumulados. En PyTorch se alterna con model.train() y model.eval(); en Keras, con el argumento training. Verificalo siempre que escribas el bucle a mano.

**Cuidado:** Evaluar en modo entrenamiento distorsiona las métricas; y eval no desactiva el cálculo de gradientes.

**Clases:** [Clase 121 — Custom training loops (+ PyTorch & PyTorch Lightning)](../../classes/parte-2-deep-learning/121-custom-training-loops/README.md)

**Términos asociados:** [Dropout](d.md#t-dropout) · [Estadísticas de BatchNorm](e.md#t-estadisticasdebatchnorm) · [Inferencia](i.md#t-inferencia) · [Forward](f.md#t-forward)

**Fuentes de la clase 121:**

- Géron, **cap. 12** — *Custom Training Loops*.
- [PyTorch tutorials](https://pytorch.org/tutorials/).
- [PyTorch Lightning docs](https://lightning.ai/docs/pytorch/2.5.6/).
- Falcon et al. (2019), *PyTorch Lightning*.
- [Hugging Face — Trainer (built on Lightning concepts)](https://huggingface.co/docs/transformers/v5.15.1/en/trainer).

<a id="t-modulo"></a>

## Módulo

Archivo `.py` que se puede importar.

Permite repartir un programa en archivos con responsabilidades claras y reutilizar funciones sin copiarlas. Al escribir `import`, Python busca el módulo, ejecuta su contenido la primera vez y guarda el resultado para las siguientes. Creá uno cuando varias partes necesitan la misma lógica o un notebook se vuelve demasiado largo. El bloque `if __name__ == "__main__":` separa lo que corre al ejecutar el archivo de lo que solo se define al importarlo.

**Ejemplo:** Ponés `limpiar_fechas` en `limpieza.py` y la importás desde dos notebooks.

**Cuidado:** Nombrar tu archivo igual que una librería, como `random.py`, y tapar la original.

**Clases:** [Clase 004 — Estructura reproducible de proyecto (cookiecutter-data-science)](../../classes/parte-0-prerrequisitos/004-estructura-reproducible-de-proyecto-cookiecutter-data-science/README.md)

**Términos asociados:** [Paquete](p.md#t-paquete) · [Editable install (`pip install -e .`)](e.md#t-editableinstallpipinstalle) · [Función](f.md#t-funcion)

**Contenidos asociados:** Estructura CCDS v2; `data/raw` es sagrado; `notebooks/` vs `src/`; `pyproject.toml` como fuente de verdad de deps; `Makefile` como interfaz; Olores típicos

**Fuentes de la clase 004:**

- [cookiecutter-data-science v2 docs](https://cookiecutter-data-science.drivendata.org/)
- Sculley et al., [*Hidden Technical Debt in ML Systems*](https://papers.nips.cc/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html) (NeurIPS 2015).
- [Palmer Penguins dataset](https://github.com/allisonhorst/palmerpenguins)
- [pytest docs](https://docs.pytest.org/)

<a id="t-momento"></a>

## Momento

Un acumulado de gradientes pasados.

El descenso por gradiente puro zigzaguea en valles alargados y avanza lento donde la pendiente es suave. El momento guarda un acumulado de gradientes anteriores y usa ese acumulado para moverse: las direcciones consistentes se refuerzan y las oscilaciones se cancelan entre sí. Funciona como una pelota que toma inercia. Lo usás con SGD, y Adam incorpora una idea similar como primer momento. Su coeficiente controla cuánta historia se conserva.

**Cuidado:** Demasiada inercia puede hacer que te pases del mínimo; vigilá la combinación con la tasa de aprendizaje.

**Clases:** [Clase 113 — Optimizadores: Momentum, Nesterov, AdaGrad, RMSProp, Adam, AdamW (+ Lion, Sophia)](../../classes/parte-2-deep-learning/113-optimizadores-momentum-nesterov-adagrad-rmsprop-adam-adamw/README.md)

**Términos asociados:** [Momentum (`m`)](m.md#t-momentumm) · [Optimizador](o.md#t-optimizador) · [Gradiente (`g`)](g.md#t-gradienteg) · [Paso adaptativo](p.md#t-pasoadaptativo)

**Fuentes de la clase 113:**

- Géron, **cap. 11** — *Faster Optimizers*.
- Kingma & Ba (2014), *Adam*, ICLR.
- Loshchilov & Hutter (2019), *Decoupled Weight Decay Regularization (AdamW)*, ICLR.
- Chen et al. (2023), *Symbolic Discovery of Optimization Algorithms (Lion)*, NeurIPS.
- Liu et al. (2023), *Sophia: A Scalable Stochastic Second-order Optimizer*.
- [Keras optimizers](https://keras.io/api/optimizers/).

<a id="t-momentumm"></a>

## Momentum (`m`)

Promedio móvil de gradientes pasados.

Es la variable donde el optimizador guarda la inercia: un promedio móvil exponencial de los gradientes pasados. En cada paso mezcla el valor anterior de m con el gradiente nuevo, según un coeficiente que define cuánto pesa la historia. La actualización usa m en vez del gradiente crudo, lo que suaviza el ruido de los lotes. En Adam se llama primer momento, y en Lion se combina con el gradiente antes de tomar el signo.

**Cuidado:** Es parte del estado del optimizador: si reanudás sin guardarlo, el entrenamiento no continúa igual.

**Clases:** [Clase 114 — Optimizadores modernos: Lion, Sophia, Schedule-Free](../../classes/parte-2-deep-learning/114-optimizadores-modernos-lion-sophia/README.md)

**Términos asociados:** [Momento](m.md#t-momento) · [Gradiente (`g`)](g.md#t-gradienteg) · [Optimizador](o.md#t-optimizador) · [Estado del optimizador](e.md#t-estadodeloptimizador)

**Fuentes de la clase 114:**

- Chen et al. (2023), *Symbolic Discovery of Optimization Algorithms (Lion)*, NeurIPS.
- Liu et al. (2023), *Sophia: A Scalable Stochastic Second-order Optimizer*.
- Defazio et al. (2024), *The Road Less Scheduled (Schedule-Free)*.
- [schedulefree](https://github.com/facebookresearch/schedule_free).

<a id="t-mse"></a>

## MSE

Promedio de los residuos al cuadrado.

Resume en un número el tamaño de los errores de una regresión, promediando sus cuadrados. Es útil como función de entrenamiento y para comparar modelos sobre el mismo objetivo. Penaliza fuertemente los errores grandes, algo deseable o no según tu problema. Como queda en unidades al cuadrado, para comunicarlo suele usarse su raíz, RMSE. No compares valores entre objetivos con escalas distintas.

**Clases:** [Clase 069 — Regresión lineal: ecuación normal vs gradient descent](../../classes/parte-1-machine-learning-clasico/069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md)

**Términos asociados:** [MSE (Mean Squared Error)](m.md#t-msemeansquarederror) · [RMSE](r.md#t-rmse) · [Residuo](r.md#t-residuo) · [MAE](m.md#t-mae)

**Contenidos asociados:** Hipótesis lineal y notación vectorial; MSE como función de costo; Ecuación normal (forma cerrada); Pseudoinversa SVD; Gradient descent (intuición); Complejidad computacional

**Fuentes de la clase 069:**

- Géron, **cap. 4** § *Linear Regression*, *The Normal Equation*, *Computational Complexity*.
- [sklearn LinearRegression](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LinearRegression.html)
- [NumPy `linalg.pinv`](https://numpy.org/doc/2.4/reference/generated/numpy.linalg.pinv.html)
- [Wikipedia — Moore-Penrose pseudoinverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse)

<a id="t-msemeansquarederror"></a>

## MSE (Mean Squared Error)

Costo $\text{MSE}(\theta) = \frac{1}{m} \sum_{i=1}^{m} (\theta^T x^{(i)} - y^{(i)})^2$. Se elige porque es **convexa** (un único mínimo global), **diferenciable** en todo el dominio y **penaliza más** errores grandes. RMSE es la raíz, en unidades del target.

Da una función concreta que minimizar para ajustar una regresión. Promedia los cuadrados de las diferencias entre predicción y valor real; al elevar al cuadrado, los signos no se cancelan y los errores grandes pesan mucho más. En modelos lineales es convexa y fácil de derivar. Usalo cuando equivocarse mucho es desproporcionadamente grave. Con valores atípicos influyentes, considerá MAE o una pérdida robusta, e informá RMSE para leer en unidades originales.

**Clases:** [Clase 069 — Regresión lineal: ecuación normal vs gradient descent](../../classes/parte-1-machine-learning-clasico/069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md)

**Términos asociados:** [MSE](m.md#t-mse) · [RMSE](r.md#t-rmse) · [MAE](m.md#t-mae) · [Ecuación normal](e.md#t-ecuacionnormal)

**Contenidos asociados:** Hipótesis lineal y notación vectorial; MSE como función de costo; Ecuación normal (forma cerrada); Pseudoinversa SVD; Gradient descent (intuición); Complejidad computacional

**Fuentes de la clase 069:**

- Géron, **cap. 4** § *Linear Regression*, *The Normal Equation*, *Computational Complexity*.
- [sklearn LinearRegression](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LinearRegression.html)
- [NumPy `linalg.pinv`](https://numpy.org/doc/2.4/reference/generated/numpy.linalg.pinv.html)
- [Wikipedia — Moore-Penrose pseudoinverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse)

<a id="t-msedeunnodo"></a>

## MSE de un nodo

Promedio de las distancias al cuadrado respecto de esa media.

Mide cuán dispersos están los valores objetivo dentro de un nodo de regresión. Se calcula como el promedio de las diferencias al cuadrado entre cada valor y la media del nodo, que es justamente lo que la hoja predeciría. El árbol evalúa cada corte posible y elige el que deja hijos con menor MSE ponderado por su tamaño. Cumple el mismo papel que Gini en clasificación. Al elevar al cuadrado, los errores grandes pesan mucho.

**Cuidado:** Los valores atípicos pueden arrastrar los cortes; si molestan, considerá un criterio basado en error absoluto.

**Clases:** [Clase 082 — Regresión con árboles](../../classes/parte-1-machine-learning-clasico/082-regresion-con-arboles/README.md)

**Términos asociados:** [Hoja de regresión](h.md#t-hojaderegresion) · [Regresión](r.md#t-regresion) · [Impureza](i.md#t-impureza) · [MSE (Mean Squared Error)](m.md#t-msemeansquarederror)

**Fuentes de la clase 082:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow*, 3ra ed., **cap. 6 — sección "Regression"**.
- scikit-learn: [`DecisionTreeRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeRegressor.html).
- scikit-learn user guide: [Decision Trees — Regression](https://scikit-learn.org/1.8/modules/tree.html#regression).

<a id="t-muestra"></a>

## Muestra

Un subconjunto de datos observados.

Casi nunca podés observar a toda la población, así que trabajás con una parte y sacás conclusiones sobre el total. La calidad de esas conclusiones depende de cómo se eligieron los casos: un sorteo aleatorio evita sesgos sistemáticos, mientras que quedarte con lo que tenés a mano puede distorsionar. El tamaño influye en la precisión de las estimaciones. En pandas y NumPy podés extraer muestras con sample o choice, con o sin reemplazo.

**Ejemplo:** Encuestar solo a usuarios activos no representa a quienes ya abandonaron el servicio.

**Cuidado:** Una muestra muy grande pero sesgada sigue siendo sesgada.

**Clases:** [Clase 021 — NumPy: aleatoriedad y semillas](../../classes/parte-0-prerrequisitos/021-numpy-aleatoriedad-y-semillas/README.md)

**Términos asociados:** [Bootstrap](b.md#t-bootstrap) · [Sampling bias](s.md#t-samplingbias) · [Error estándar](e.md#t-errorestandar) · [Distribución](d.md#t-distribucion)

**Contenidos asociados:** `np.random.default_rng(seed)`; Distribuciones continuas: uniform, normal, exponential, gamma, beta; Distribuciones discretas: integers, binomial, poisson; `permutation` y `choice`; Reproducibilidad: por qué importa; Múltiples generadores independientes

**Fuentes de la clase 021:**

- [NumPy `random.Generator`](https://numpy.org/doc/2.4/reference/random/generator.html)
- [NEP 19 — Random number generator policy](https://numpy.org/neps/nep-0019-rng-policy.html)
- Press et al., *Numerical Recipes* 3e — cap. 7 *Random Numbers*.

<a id="t-multiindex"></a>

## `MultiIndex`

Índice jerárquico con N niveles. Cada fila identificada por tupla de N labels (`('España', 2024)`). Útil cuando los datos tienen estructura natural (país→ciudad, año→mes).

Representa datos con varias dimensiones de identificación en una tabla de dos ejes. Cada fila o columna se nombra con una combinación de etiquetas ordenadas por niveles. Facilita seleccionar bloques enteros, agrupar por nivel y reorganizar con stack y unstack. Aparece solo al agrupar o pivotar por varias claves. Si complica el código o la exportación, podés aplanarlo con reset_index y trabajar con columnas comunes.

**Ejemplo:** Ventas identificadas por país y año permiten pedir todos los años de un país con una sola etiqueta.

**Cuidado:** Los cortes por rango sobre varios niveles pueden fallar si el índice no está ordenado; aplicá sort_index.

**Clases:** [Clase 026 — Pandas: MultiIndex](../../classes/parte-0-prerrequisitos/026-pandas-multiindex/README.md)

**Términos asociados:** [Nivel (level)](n.md#t-nivellevel) · [`stack` / `unstack`](s.md#t-stackunstack) · [`xs` (cross-section)](x.md#t-xscrosssection) · [Aplanar (flatten)](a.md#t-aplanarflatten)

**Contenidos asociados:** MultiIndex: motivación; Construcción: tuples, arrays, from_product; Indexación: tuple selector; `stack` / `unstack` — pivot rápido; groupby + multiindex resultado; Cuándo aplanar

**Fuentes de la clase 026:**

- VanderPlas, **cap. 3** § 3.6.
- [pandas MultiIndex user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/advanced.html)

<a id="t-multioutputclassifier"></a>

## `MultiOutputClassifier`

Wrapper de sklearn que entrena **un clasificador independiente por columna de salida**. No modela correlaciones entre salidas (para eso existe `ClassifierChain`). Trivial: `MultiOutputClassifier(RandomForestClassifier()).fit(X, Y)`.

Extiende un clasificador de una salida a varias columnas objetivo sin escribir el bucle vos. Clona el estimador y ajusta una copia independiente para cada columna usando las mismas entradas. Usalo cuando el algoritmo elegido no soporta múltiples salidas de forma nativa. Es simple y paralelizable, pero ignora las relaciones entre etiquetas; si una ayuda a predecir otra, probá ClassifierChain. El costo crece con la cantidad de salidas.

**Clases:** [Clase 067 — Clasificación multiclase, multilabel, multioutput](../../classes/parte-1-machine-learning-clasico/067-clasificacion-multiclase-multilabel-multioutput/README.md)

**Términos asociados:** [Clasificación multioutput](c.md#t-clasificacionmultioutput) · [Clasificación multilabel](c.md#t-clasificacionmultilabel) · [Etiqueta o salida](e.md#t-etiquetaosalida)

**Contenidos asociados:** Multiclase: definición y clasificadores nativos; `OneVsRestClassifier` (OvR); `OneVsOneClassifier` (OvO); Multilabel: `y` es matriz binaria K-dim; Métricas multilabel: hamming loss, macro/micro F1; Multioutput: `MultiOutputClassifier` / `MultiOutputRegressor`

**Fuentes de la clase 067:**

- Géron, **cap. 3** § *Multiclass / Multilabel / Multioutput Classification*.
- [sklearn — Multiclass and multioutput algorithms](https://scikit-learn.org/1.8/modules/multiclass.html)
- [sklearn — `MultiOutputClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.multioutput.MultiOutputClassifier.html)
- [sklearn — Métricas de clasificación (`hamming_loss`, `f1_score`)](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)

<a id="t-mutable"></a>

## Mutable

Objeto cuyo estado puede modificarse después de crearlo (`list`, `dict`, `set`, `bytearray`). Consecuencia: si dos variables apuntan al mismo objeto mutable, cambiar una cambia la otra (alias).

Importa porque en Python las variables son nombres que apuntan a objetos. Si un objeto admite cambios, cualquier nombre que lo referencia ve la modificación, también dentro de una función que lo recibió. Esto permite actualizar estructuras grandes sin copiarlas, pero puede sorprender. Usá mutables cuando la colección tiene que crecer o cambiar, y hacé una copia explícita si querés conservar el original. Una copia superficial no duplica los objetos anidados.

**Ejemplo:** Con `b = a` y luego `b.append(4)`, la lista `a` también muestra el 4.

**Cuidado:** Usar una lista como valor por defecto de un parámetro: se comparte entre llamadas.

**Clases:** [Clase 006 — Python: tipos, estructuras, control de flujo](../../classes/parte-0-prerrequisitos/006-python-tipos-estructuras-control-de-flujo/README.md)

**Términos asociados:** [Inmutable](i.md#t-inmutable) · [Variable](v.md#t-variable) · [Objeto](o.md#t-objeto) · [Hashable](h.md#t-hashable)

**Contenidos asociados:** Mutables vs inmutables; list, tuple, set, dict — cuándo cada uno; Iteración: for, enumerate, zip; Unpacking y starred expressions; Truthiness y operadores `and`/`or`; Default mutables: el clásico

**Fuentes de la clase 006:**

- [Python Tutorial — Data Structures](https://docs.python.org/3.12/tutorial/datastructures.html)
- Ramalho, *Fluent Python* 2e — cap. 1 *The Python Data Model*.
- [Python Tutorial — Control flow](https://docs.python.org/3.12/tutorial/controlflow.html)

<a id="t-mypy"></a>

## mypy

Static type checker oficial. Lee tu código, sigue las anotaciones, reporta inconsistencias antes de ejecutar. Modo `--strict` lo hace exigente; recomendado para librerías.

Encuentra errores de tipos sin ejecutar el programa: pasar un texto donde va un número, olvidar que algo puede ser `None` o llamar un método inexistente. Lee las anotaciones y razona sobre cómo fluyen los valores. Conviene en código compartido o que va a mantenerse. Podés adoptarlo de a poco, módulo por módulo, y endurecer reglas después. No reemplaza las pruebas, porque no verifica que la lógica sea correcta.

**Ejemplo:** `mypy src/` avisa que una función que declara devolver `int` puede devolver `None`.

**Cuidado:** Las funciones sin anotaciones se revisan muy poco con la configuración por defecto.

**Clases:** [Clase 013 — Type hints y mypy](../../classes/parte-0-prerrequisitos/013-type-hints-y-mypy/README.md)

**Términos asociados:** [Verificación estática](v.md#t-verificacionestatica) · [Type hint](t.md#t-typehint) · [Type hint (annotation)](t.md#t-typehintannotation) · [Linter](l.md#t-linter)

**Contenidos asociados:** Sintaxis básica: `x: int`, `-> bool`; Tipos compuestos modernos (3.9+): `list[int]`; `Optional[X]` y `X; `Literal`, `TypedDict`, `Protocol`; `mypy`: instalar y correr; `reveal_type(x)` y `# type: ignore`; Cuándo SÍ y cuándo NO

**Fuentes de la clase 013:**

- Ramalho, *Fluent Python* 2e — cap. 8.
- [`typing` docs](https://docs.python.org/3.12/library/typing.html)
- [mypy docs](https://mypy.readthedocs.io/)
- [PEP 484 — Type Hints](https://peps.python.org/pep-0484/)
- [PEP 604 — `X | Y` syntax](https://peps.python.org/pep-0604/)
