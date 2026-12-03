# Glosario — D

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-ddecohen"></a>

## `d` de Cohen

Diferencia de medias medida en desvíos combinados.

Es la diferencia entre las medias de dos grupos dividida por el desvío combinado. Dice a cuántos desvíos de distancia están, sin depender de las unidades originales, lo que permite comparar variables o estudios. Usala con datos numéricos razonablemente simétricos y dispersiones parecidas. Aclará qué grupo restaste a cuál e incluí un intervalo. Los umbrales habituales para llamarla chica o grande son apenas orientativos y dependen del dominio.

**Ejemplo:** Un valor de 0,5 indica que las medias están separadas por medio desvío.

**Cuidado:** Es sensible a atípicos y asimetría; con muestras chicas tiende a sobreestimar en magnitud.

**Clases:** [Clase 177 — Effect size dedicado: Cohen's d, Hedges' g, Cliff's δ con pingouin](../../classes/parte-3-estadistica-inferencial/177-effect-size-cohen-d-hedges-g-cliff-delta-pingouin/README.md)

**Términos asociados:** [`g` de Hedges](g.md#t-gdehedges) · [Desvío combinado](d.md#t-desviocombinado) · [δ de Cliff](simbolos.md#t-decliff) · [Tamaño del efecto](t.md#t-tamanodelefecto)

**Fuentes de la clase 177:**

- Cohen (1988), *Statistical Power Analysis for the Behavioral Sciences*.
- Lakens (2013), *Calculating and reporting effect sizes to facilitate cumulative science*, Frontiers in Psychology.
- Romano et al. (2006), *Cliff's δ interpretation*.
- [pingouin docs](https://pingouin-stats.org/).
- APA Publication Manual 7th ed.

<a id="t-dag"></a>

## DAG

Dibujo de flechas «esto causa aquello», sin ciclos.

Sigla de directed acyclic graph: un grafo de flechas dirigidas sin ciclos. En causalidad, cada flecha dice que algo causa otra cosa y permite decidir qué variables conviene controlar y cuáles no. En ingeniería de datos y MLOps representa tareas y sus dependencias, para ejecutarlas en un orden válido. Dibujalo antes de modelar o de programar el pipeline. Hacelo con alguien que conozca el dominio.

**Cuidado:** En causalidad, las flechas ausentes son supuestos fuertes y el grafo no se demuestra solo con los datos.

**Clases:** [Clase 188 — Inferencia causal: DAGs, confounders, instrumentos](../../classes/parte-3-estadistica-inferencial/188-inferencia-causal-dags-confounders-instrumentos/README.md) · [Clase 203 — Reentrenamiento programado](../../classes/parte-4-mlops/203-reentrenamiento-programado/README.md) · [Clase 208 — Pipelines ETL/ELT con Airflow](../../classes/parte-5-ingenieria-de-datos/208-pipelines-etl-elt-con-airflow/README.md)

**Términos asociados:** [Confounder](c.md#t-confounder) · [Collider](c.md#t-collider) · [Mediador](m.md#t-mediador) · [Workflow](w.md#t-workflow)

**Fuentes de la clase 188:**

- Pearl, J. (2018), *The Book of Why* — intuición sin matemática pesada.
- Pearl, J., Glymour, M. & Jewell, N. (2016), *Causal Inference in Statistics: A Primer* — el libro técnico corto.
- Hernán, M. & Robins, J. (2024), *Causal Inference: What If*. [Libro gratuito](https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/).
- Chernozhukov et al. (2018), *Double/Debiased Machine Learning for Treatment and Structural Parameters*, Econometrics Journal.
- [doubleml docs](https://docs.doubleml.org/) (Python + R).
- [EconML docs](https://econml.azurewebsites.net/) — Microsoft Research.
- [DoWhy](https://www.pywhy.org/dowhy/) — framework de identificación + estimación + refutación.

<a id="t-datadrift"></a>

## Data drift

Cambia la distribución de las entradas `X`.

Describe que los datos que recibe el modelo ya no se parecen a los de antes, por ejemplo porque llegó un público nuevo o cambió un sensor. Se detecta comparando las distribuciones de cada entrada contra la referencia, sin esperar las etiquetas. Revisalo como alerta temprana en cualquier modelo desplegado. Antes de reentrenar, descartá que el origen sea un error en el flujo de datos, como una unidad cambiada o una columna vacía.

**Clases:** [Clase 059 — Launch, monitoreo y mantenimiento de modelos](../../classes/parte-1-machine-learning-clasico/059-launch-monitoreo-y-mantenimiento/README.md) · [Clase 202 — Monitoreo: data drift, model drift, alertas](../../classes/parte-4-mlops/202-monitoreo-data-drift-model-drift-alertas/README.md)

**Términos asociados:** [Data drift (covariate shift)](d.md#t-datadriftcovariateshift) · [Concept drift](c.md#t-conceptdrift) · [Referencia](r.md#t-referencia) · [Retraining trigger](r.md#t-retrainingtrigger)

**Contenidos asociados:** Pipeline de deploy: `joblib.dump`, contenedor, endpoint; Data drift (inputs cambian) vs. model drift (performance baja); Métricas de drift: PSI, KS-test, distancia de Wasserstein; Retraining: calendario, trigger por drift, trigger por KPI; Estrategias de release: shadow, canary, A/B; Alertas y observabilidad; Model Cards y Datasheets; Governance y rollback

**Fuentes de la clase 059:**

- Géron, **cap. 2** § *Launch, Monitor, and Maintain Your System*.
- Mitchell et al. (2019). [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993). FAT* 2019.
- Gebru et al. (2018). [*Datasheets for Datasets*](https://arxiv.org/abs/1803.09010).
- [HuggingFace Model Cards guide](https://huggingface.co/docs/hub/model-cards).
- [Google `model-card-toolkit`](https://github.com/tensorflow/model-card-toolkit).
- [EU AI Act — documentación técnica (Anexo IV)](https://artificialintelligenceact.eu/).

<a id="t-datadriftcovariateshift"></a>

## Data drift (covariate shift)

La distribución de los *inputs* `X` cambia, aunque la relación `X→y` siga estable. Se detecta sin necesidad de labels — comparás la distribución de cada feature en producción vs. la del set de entrenamiento (PSI, KS).

Resuelve el problema de enterarte de que el modelo está operando sobre datos distintos a los que conoció, incluso antes de tener etiquetas reales. Comparás, variable por variable, la distribución actual de las entradas contra una de referencia usando medidas como PSI o la prueba KS. Usalo como monitoreo continuo en producción, sobre todo cuando las etiquetas tardan semanas en llegar. Un cambio detectado no prueba que el modelo rinda peor: te indica dónde investigar.

**Cuidado:** Con muestras muy grandes la prueba KS marca como significativas diferencias sin importancia práctica.

**Clases:** [Clase 059 — Launch, monitoreo y mantenimiento de modelos](../../classes/parte-1-machine-learning-clasico/059-launch-monitoreo-y-mantenimiento/README.md)

**Términos asociados:** [Referencia](r.md#t-referencia) · [PSI](p.md#t-psi) · [Concept drift](c.md#t-conceptdrift) · [Retraining trigger](r.md#t-retrainingtrigger)

**Contenidos asociados:** Pipeline de deploy: `joblib.dump`, contenedor, endpoint; Data drift (inputs cambian) vs. model drift (performance baja); Métricas de drift: PSI, KS-test, distancia de Wasserstein; Retraining: calendario, trigger por drift, trigger por KPI; Estrategias de release: shadow, canary, A/B; Alertas y observabilidad; Model Cards y Datasheets; Governance y rollback

**Fuentes de la clase 059:**

- Géron, **cap. 2** § *Launch, Monitor, and Maintain Your System*.
- Mitchell et al. (2019). [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993). FAT* 2019.
- Gebru et al. (2018). [*Datasheets for Datasets*](https://arxiv.org/abs/1803.09010).
- [HuggingFace Model Cards guide](https://huggingface.co/docs/hub/model-cards).
- [Google `model-card-toolkit`](https://github.com/tensorflow/model-card-toolkit).
- [EU AI Act — documentación técnica (Anexo IV)](https://artificialintelligenceact.eu/).

<a id="t-datapreparation"></a>

## Data Preparation

Fase 3. Limpieza, integración, formateo, feature engineering, splits (train/val/test). Suele consumir el 60–80% del proyecto. Entregable: dataset final modelable + script reproducible.

Transforma datos crudos en la tabla que un algoritmo puede aprender. Incluye limpiar errores, unir fuentes, tratar faltantes, codificar categorías, crear variables y separar entrenamiento, validación y prueba. Dejalo como código reproducible, no como ediciones manuales, porque vas a repetirlo muchas veces y también en producción. Suele llevarse gran parte del esfuerzo del proyecto. Volvés a esta fase cuando el modelado muestra que hace falta otra representación.

**Cuidado:** Separá los conjuntos antes de ajustar transformaciones que aprenden de los datos, para evitar leakage.

**Clases:** [Clase 061 — CRISP-DM como framework metodológico](../../classes/parte-1-machine-learning-clasico/061-crisp-dm-como-framework-metodologico/README.md)

**Términos asociados:** [Data Understanding](d.md#t-dataunderstanding) · [Modeling](m.md#t-modeling) · [Feature engineering](f.md#t-featureengineering) · [Leakage](l.md#t-leakage)

**Contenidos asociados:** Business Understanding; Data Understanding; Data Preparation; Modeling; Evaluation; Deployment; Iteración + comparación TDSP / ML lifecycle

**Fuentes de la clase 061:**

- [CRISP-DM 1.0 step-by-step data mining guide](https://www.kde.cs.uni-kassel.de/wp-content/uploads/lehre/ws2012-13/kdd/files/CRISPWP-0800.pdf)
- Géron, **cap. 2** *End-to-End Machine Learning Project*.
- [Microsoft Team Data Science Process (TDSP)](https://learn.microsoft.com/en-us/azure/architecture/data-science-process/overview)
- [Google ML Lifecycle / MLOps levels](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)

<a id="t-datasnoopingbias"></a>

## Data snooping bias

Mirar el test set para tomar decisiones de modelado (qué features incluir, qué hiperparámetros probar). Inflás artificialmente la performance reportada porque el "test" ya contaminó tus elecciones. **Regla**: separá test al inicio y no lo toques hasta el final.

Ocurre cuando mirás el conjunto de prueba, o información suya, y eso influye en tus decisiones de modelado. Aunque nunca entrenes con él, terminás eligiendo lo que le favorece y el resultado reportado queda optimista. Se evita apartando el test al principio y haciendo exploración, selección de variables y ajuste solo con entrenamiento y validación. Si ya lo usaste para decidir, necesitás datos nuevos para una estimación limpia.

**Ejemplo:** Cambiar variables varias veces hasta que mejore el puntaje de test.

**Cuidado:** También se produce al explorar todo el dataset antes de separar.

**Clases:** [Clase 051 — Desafíos del ML: overfitting, underfitting, datos insuficientes](../../classes/parte-1-machine-learning-clasico/051-desafios-del-ml-overfitting-underfitting-datos-insuficientes/README.md)

**Términos asociados:** [Test](t.md#t-test) · [Target leakage](t.md#t-targetleakage) · [Validación](v.md#t-validacion) · [Train / validation / test split](t.md#t-trainvalidationtestsplit)

**Contenidos asociados:** Datos insuficientes; Datos no representativos (sampling bias); Datos de mala calidad (outliers, NaN, ruido); Features irrelevantes / feature engineering; Overfitting; Underfitting; Regularización (L1/L2, early stopping, dropout)

**Fuentes de la clase 051:**

- Géron, **cap. 1** § "Main challenges of machine learning" y § "Testing and validating".
- [sklearn — Validation curves](https://scikit-learn.org/1.8/modules/learning_curve.html)
- [sklearn — Underfitting vs. overfitting](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_underfitting_overfitting.html)
- Banko & Brill (2001), *Scaling to very very large corpora for natural language disambiguation*.
- Halevy, Norvig & Pereira (2009), *The Unreasonable Effectiveness of Data*.

<a id="t-dataunderstanding"></a>

## Data Understanding

Fase 2. Recolectar datos, describirlos, explorarlos (EDA), verificar calidad. Entregable: reporte de calidad y primeras hipótesis. Si los datos no alcanzan, se vuelve a Business Understanding a renegociar scope.

Antes de modelar tenés que saber si los datos disponibles permiten responder la pregunta. Los recolectás, describís columnas y volúmenes, explorás distribuciones y relaciones, y revisás faltantes, duplicados, errores y sesgos de recolección. El resultado es un informe de calidad con hipótesis iniciales. Usá esta fase para descubrir temprano que falta una variable clave o que la etiqueta no mide lo que creías, y renegociar el alcance antes de invertir más.

**Clases:** [Clase 061 — CRISP-DM como framework metodológico](../../classes/parte-1-machine-learning-clasico/061-crisp-dm-como-framework-metodologico/README.md)

**Términos asociados:** [Business Understanding](b.md#t-businessunderstanding) · [Data Preparation](d.md#t-datapreparation) · [EDA](e.md#t-eda) · [CRISP-DM](c.md#t-crispdm)

**Contenidos asociados:** Business Understanding; Data Understanding; Data Preparation; Modeling; Evaluation; Deployment; Iteración + comparación TDSP / ML lifecycle

**Fuentes de la clase 061:**

- [CRISP-DM 1.0 step-by-step data mining guide](https://www.kde.cs.uni-kassel.de/wp-content/uploads/lehre/ws2012-13/kdd/files/CRISPWP-0800.pdf)
- Géron, **cap. 2** *End-to-End Machine Learning Project*.
- [Microsoft Team Data Science Process (TDSP)](https://learn.microsoft.com/en-us/azure/architecture/data-science-process/overview)
- [Google ML Lifecycle / MLOps levels](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)

<a id="t-datacentricai"></a>

## Data-centric AI

Paradigma (Andrew Ng) que pone el foco en mejorar la calidad y consistencia de los datos en vez de iterar modelos. Mucho del *error analysis* es la herramienta operacional del data-centric.

Propone que, cuando el modelo se estanca, mejorar los datos puede rendir más que cambiar la arquitectura. Se trata de trabajar sistemáticamente sobre etiquetas inconsistentes, definiciones ambiguas, casos poco representados y errores de recolección, manteniendo el modelo relativamente estable para medir el efecto. Usá este enfoque cuando el análisis de errores apunta a problemas en los ejemplos. No descarta mejorar modelos: ordena dónde conviene invertir según la evidencia.

**Clases:** [Clase 068 — Análisis de errores](../../classes/parte-1-machine-learning-clasico/068-analisis-de-errores/README.md)

**Términos asociados:** [Error analysis loop](e.md#t-erroranalysisloop) · [Hard examples](h.md#t-hardexamples) · [Slice analysis](s.md#t-sliceanalysis) · [Feature engineering](f.md#t-featureengineering)

**Contenidos asociados:** Confusion matrix cruda vs normalizada por fila; Off-diagonals: qué clase se confunde con cuál; Inspección visual de hard examples; Slice analysis (error por subgrupo); Data-centric AI: cuándo arreglar datos; Error analysis loop

**Fuentes de la clase 068:**

- Géron, *Hands-On ML*, **cap. 3** § "Error Analysis".
- Andrew Ng — [A Chat with Andrew on MLOps: From Model-centric to Data-centric AI](https://www.youtube.com/watch?v=06-AZXmwHjo).
- [scikit-learn — `confusion_matrix` y `ConfusionMatrixDisplay`](https://scikit-learn.org/1.8/modules/model_evaluation.html#confusion-matrix).
- [scikit-learn — `cross_val_predict`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_predict.html).

<a id="t-dataframe"></a>

## `DataFrame`

Estructura 2D = dict de Series que **comparten el mismo index**. Cada columna puede tener su propio dtype (a diferencia de un ndarray). `df['col']` devuelve Series.

Es la tabla de pandas, pensada para datos con columnas de tipos distintos, como texto, números y fechas en un mismo conjunto. Todas las columnas comparten el index, que identifica las filas. Sobre él filtrás, agrupás, unís y resumís. Al pedir una columna obtenés una Series, y al pedir una lista de columnas obtenés otro DataFrame. Usalo para datos tabulares; para cómputo numérico homogéneo puro, un array de NumPy suele ser más directo.

**Ejemplo:** Una tabla de pedidos con columnas de cliente, fecha e importe es un DataFrame típico.

**Cuidado:** Corchetes simples devuelven Series y corchetes dobles devuelven DataFrame, y eso cambia qué métodos tenés.

**Clases:** [Clase 022 — Pandas: Series y DataFrame](../../classes/parte-0-prerrequisitos/022-pandas-series-y-dataframe/README.md)

**Términos asociados:** [`Series`](s.md#t-series) · [`Index`](i.md#t-index) · [`dtype` en pandas](d.md#t-dtypeenpandas) · [`ndarray`](n.md#t-ndarray)

**Contenidos asociados:** Series = ndarray + index; DataFrame = dict de Series alineadas; Construcción desde 5 fuentes; `.loc` vs `.iloc` vs `[]`; Index labels vs posición; `info` y `describe` como first-look

**Fuentes de la clase 022:**

- VanderPlas, **cap. 3** §§ 3.1, 3.2.
- [pandas user guide — DataFrame](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/dsintro.html)
- [Palmer Penguins](https://github.com/allisonhorst/palmerpenguins)
- [Polars user guide](https://docs.pola.rs/)

<a id="t-dataloader"></a>

## `DataLoader`

Objeto que entrega los datos en lotes.

Separa la lectura de datos de la lógica de entrenamiento. Recibe un dataset que sabe devolver un ejemplo y entrega lotes, con opción de mezclar el orden y cargar en paralelo mediante procesos auxiliares. Así el bucle solo itera sobre lotes. Es la forma habitual de alimentar un modelo en PyTorch. Si la GPU queda esperando, revisá la cantidad de workers y la memoria fijada, midiendo el efecto en tu equipo.

**Cuidado:** Más workers no siempre es mejor: consumen memoria y tienen costo de arranque.

**Clases:** [Clase 122 — PyTorch fundamentos: tensores, autograd, nn.Module](../../classes/parte-2-deep-learning/122-pytorch-fundamentos-tensores-autograd/README.md)

**Términos asociados:** [Lote (batch)](l.md#t-lotebatch) · [Pipeline de datos](p.md#t-pipelinededatos) · [Prefetch](p.md#t-prefetch) · [Cuello de botella](c.md#t-cuellodebotella)

**Fuentes de la clase 122:**

- [PyTorch tutorials](https://pytorch.org/tutorials/).
- Howard & Gugger, *Deep Learning for Coders with fastai & PyTorch*.
- Paszke et al. (2019), *PyTorch: An Imperative Style, High-Performance Deep Learning Library*, NeurIPS.

<a id="t-datasetsvecinos"></a>

## Datasets vecinos

Dos bases que difieren en los datos de una sola persona.

Es la idea sobre la que se define la privacidad diferencial: dos bases iguales salvo por los datos de una persona. La garantía exige que cualquier resultado tenga probabilidades parecidas con una u otra. Vecino puede significar agregar o quitar a alguien, o reemplazarlo, y la elección cambia la sensibilidad. Declarala siempre junto con la unidad que se protege. Sin esa definición, la garantía es ambigua.

**Ejemplo:** En un histograma, quitar a alguien cambia un bin; reemplazarlo puede cambiar dos.

**Cuidado:** Si una persona aporta muchas filas, proteger una fila no es proteger a la persona.

**Clases:** [Clase 225 — Privacidad diferencial: intro](../../classes/parte-7-etica-fairness-privacidad/225-privacidad-diferencial-intro/README.md)

**Términos asociados:** [Sensibilidad (`Δf`)](s.md#t-sensibilidadf) · [`ε` (épsilon)](simbolos.md#t-epsilon) · [Ruido de Laplace](r.md#t-ruidodelaplace) · [Presupuesto](p.md#t-presupuesto)

**Contenidos asociados:** Anonimización falla (Netflix Prize, AOL search logs); Definición (ε, δ)-DP y datasets vecinos; Sensibilidad `Δf`; Mecanismos Laplace y Gaussiano; Composición y post-processing; DP-SGD (Abadi 2016)

**Fuentes de la clase 225:**

- Dwork, McSherry, Nissim, Smith. [*Calibrating Noise to Sensitivity in Private Data Analysis*](https://link.springer.com/chapter/10.1007/11681878_14) (TCC 2006) — el paper original que define DP.
- Dwork, C., Roth, A. [*The Algorithmic Foundations of Differential Privacy*](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf) (Foundations and Trends, 2014) — el libro de referencia.
- Abadi et al. [*Deep Learning with Differential Privacy*](https://arxiv.org/abs/1607.00133) (CCS 2016) — DP-SGD + moments accountant.
- [Opacus](https://opacus.ai/) — DP-SGD en PyTorch (Meta).
- [TensorFlow Privacy](https://github.com/tensorflow/privacy) — DP-SGD en TF/Keras (Google).
- [IBM diffprivlib](https://github.com/IBM/differential-privacy-library) — mecanismos básicos sklearn-compatible.

<a id="t-datetimeindex"></a>

## `DatetimeIndex`

Un índice formado por instantes.

Es un índice cuyas etiquetas son instantes. Convierte una tabla en una serie temporal con la que podés cortar por períodos, remuestrear, usar ventanas definidas por duración y alinear fuentes por fecha. Se obtiene al fijar como índice una columna ya convertida a fecha. Ordenarlo y revisar duplicados o saltos evita sorpresas en los cálculos. Es el punto de partida típico antes de analizar tendencias.

**Ejemplo:** Con fechas como índice, pedir un año devuelve todas sus filas.

**Cuidado:** Que sea un índice de fechas no garantiza una frecuencia regular ni que no falten días.

**Clases:** [Clase 031 — Pandas: series de tiempo, resampling, rolling](../../classes/parte-0-prerrequisitos/031-pandas-series-de-tiempo-resampling-rolling/README.md)

**Términos asociados:** [`Timestamp`](t.md#t-timestamp) · [`Timestamp` / `DatetimeIndex`](t.md#t-timestampdatetimeindex) · [Resampling](r.md#t-resampling) · [Frecuencia](f.md#t-frecuencia)

**Contenidos asociados:** `pd.to_datetime` con errors='coerce'; DatetimeIndex y slicing por fecha; Resampling: 'D', 'W', 'ME', 'QE', 'YE', 'h'; Rolling windows; `shift` y `diff`; Timezones: localize → convert

**Fuentes de la clase 031:**

- VanderPlas, **cap. 3** § 3.12.
- [pandas Time Series user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/timeseries.html)

<a id="t-datofaltante"></a>

## Dato faltante

Un valor que debería estar y no está.

Es una celda sin información donde se esperaba un valor, ya sea por errores de captura, preguntas sin responder, uniones sin coincidencia o fallas de sensores. Afecta promedios, conteos y modelos, a veces sin aviso. El primer paso es medir cuántos hay por columna con isna y sum, y revisar si se concentran en ciertos grupos. Recién después decidís entre conservar, eliminar o imputar.

**Ejemplo:** Una unión por la izquierda deja huecos en las columnas derechas de los clientes sin compras.

**Cuidado:** Valores centinela como menos 999 o un texto vacío también son faltantes disfrazados que isna no detecta.

**Clases:** [Clase 025 — Pandas: datos faltantes](../../classes/parte-0-prerrequisitos/025-pandas-datos-faltantes/README.md)

**Términos asociados:** [`NaN`](n.md#t-nan) · [Imputación](i.md#t-imputacion) · [MCAR / MAR / MNAR](m.md#t-mcarmarmnar) · [LEFT JOIN](l.md#t-leftjoin)

**Contenidos asociados:** Tipos de missing en pandas: NaN, None, NaT, pd.NA; Detección: `isna`, `notna`, `isna().sum()`; `dropna`: how='any'/'all', thresh, subset; `fillna`: escalar, dict, ffill, bfill, interpolate; Dtypes nullable: Int64, Float64, boolean; `was_missing` como feature

**Fuentes de la clase 025:**

- VanderPlas, **cap. 3** § 3.5.
- [pandas — Missing data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/missing_data.html)
- [pandas nullable Integer dtypes](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/integer_na.html)

<a id="t-datopersonal"></a>

## Dato personal

Información sobre una persona identificada o identificable.

En el GDPR es cualquier información sobre una persona identificada o que se puede identificar, directa o indirectamente. Incluye identificadores en línea y combinaciones de campos que permiten reconocer a alguien. Identificarlos es el primer paso para saber qué obligaciones aplican, incluso en desarrollo o prototipos. Quitar nombres o reemplazarlos por un código no los vuelve anónimos. Ante la duda, tratalo como personal.

**Ejemplo:** Una dirección IP asociada a la actividad de alguien.

**Cuidado:** Lo seudonimizado sigue siendo dato personal. Esto es orientación didáctica, no asesoría legal.

**Clases:** [Clase 227 — GDPR y AI Act (EU)](../../classes/parte-7-etica-fairness-privacidad/227-gdpr-y-ai-act-eu/README.md)

**Términos asociados:** [Responsable](r.md#t-responsable) · [Encargado](e.md#t-encargado) · [Base legal](b.md#t-baselegal) · [DPIA](d.md#t-dpia)

**Contenidos asociados:** Bases legales (Art. 6) y categorías especiales (Art. 9) GDPR; Derechos del titular (acceso, supresión, portabilidad, Art. 22); DPIA (Art. 35) — Data Protection Impact Assessment; AI Act: pirámide de riesgo; Sistemas de alto riesgo (Anexo III); GPAI y modelos fundacionales

**Fuentes de la clase 227:**

- [Reglamento UE 2016/679 (GDPR) — texto consolidado en EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679/oj).
- [Reglamento UE 2024/1689 (AI Act) — texto consolidado en EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj).
- [European Data Protection Board — guidelines y decisiones](https://www.edpb.europa.eu/).
- [Council of Europe Framework Convention on AI (2024)](https://www.coe.int/en/web/artificial-intelligence/the-framework-convention-on-artificial-intelligence) — primer tratado internacional vinculante sobre IA.
- Wachter, S., Mittelstadt, B., Floridi, L. *Why a Right to Explanation of Automated Decision-Making Does Not Exist in the General Data Protection Regulation* (IDPL, 2017). <https://academic.oup.com/idpl/article/7/2/76/3860948>.
- Mitchell, M. et al. *Model Cards for Model Reporting* (FAT* 2019) — base de la model card que implementamos.

<a id="t-datoscrudos"></a>

## Datos crudos

Los datos tal como llegaron.

Son el punto de partida que querés poder consultar siempre: la exportación, el archivo descargado o la respuesta original, con errores y todo. Se conservan sin modificar porque cualquier limpieza implica decisiones que quizá tengas que revisar. El procesamiento se hace con código que lee el original y escribe archivos nuevos. Así podés rehacer todo desde cero y auditar cómo cambió cada valor. Si pesan mucho o son sensibles, no los subas a git.

**Ejemplo:** Guardás la exportación de ventas tal como llegó y creás aparte la versión sin duplicados.

**Cuidado:** Abrirlos en una planilla y guardar encima puede cambiar formatos de fechas o códigos sin que lo notes.

**Clases:** [Clase 004 — Estructura reproducible de proyecto (cookiecutter-data-science)](../../classes/parte-0-prerrequisitos/004-estructura-reproducible-de-proyecto-cookiecutter-data-science/README.md)

**Términos asociados:** [CCDS (cookiecutter-data-science)](c.md#t-ccdscookiecutterdatascience) · [Pipeline](p.md#t-pipeline) · [Reproducible](r.md#t-reproducible)

**Contenidos asociados:** Estructura CCDS v2; `data/raw` es sagrado; `notebooks/` vs `src/`; `pyproject.toml` como fuente de verdad de deps; `Makefile` como interfaz; Olores típicos

**Fuentes de la clase 004:**

- [cookiecutter-data-science v2 docs](https://cookiecutter-data-science.drivendata.org/)
- Sculley et al., [*Hidden Technical Debt in ML Systems*](https://papers.nips.cc/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html) (NeurIPS 2015).
- [Palmer Penguins dataset](https://github.com/allisonhorst/palmerpenguins)
- [pytest docs](https://docs.pytest.org/)

<a id="t-dbscan"></a>

## DBSCAN

Algoritmo de clustering basado en densidad. Agrupa puntos que están densamente conectados y marca como ruido los que quedan en regiones de baja densidad. **No requiere `k`**. Con índice espacial y pocas dimensiones suele rondar `O(n log n)`; en el peor caso es `O(n²)`.

DBSCAN agrupa zonas densas de puntos y separa como ruido los que quedan aislados. Parte de puntos con suficientes vecinos dentro de un radio y expande el grupo a través de ellos. No necesita que indiques la cantidad de grupos y encuentra formas irregulares. Usalo con datos de pocas dimensiones donde la densidad tenga sentido. Estandarizá y ajustá eps y min_samples observando la estabilidad del resultado.

**Ejemplo:** Puede separar dos formas de media luna entrelazadas, algo que K-Means no logra.

**Cuidado:** Sufre cuando los grupos tienen densidades muy distintas, porque usa un único radio.

**Clases:** [Clase 096 — DBSCAN](../../classes/parte-1-machine-learning-clasico/096-dbscan/README.md)

**Términos asociados:** [`eps` (epsilon)](e.md#t-epsepsilon) · [`min_samples`](m.md#t-minsamples) · [Core point](c.md#t-corepoint) · [Noise point (outlier)](n.md#t-noisepointoutlier)

**Contenidos asociados:** Intuición de densidad vs centroides; Hiperparámetros `eps` y `min_samples`; Core / border / noise points; k-distance plot para elegir `eps`; Etiqueta `-1` y detección de outliers; Limitaciones: densidad uniforme, curse of dimensionality; HDBSCAN como evolución

**Fuentes de la clase 096:**

- Géron, **cap. 9** § "DBSCAN".
- [scikit-learn DBSCAN user guide](https://scikit-learn.org/1.8/modules/clustering.html#dbscan)
- [HDBSCAN docs](https://hdbscan.readthedocs.io/) (scikit-learn ya incluye `sklearn.cluster.HDBSCAN`)
- Ester et al. (1996), *A Density-Based Algorithm for Discovering Clusters in Large Spatial Databases with Noise* — paper original.

<a id="t-ddp"></a>

## DDP

Entrenamiento distribuido con una copia del modelo por dispositivo.

Cuando un solo dispositivo es lento, DistributedDataParallel reparte el trabajo: cada proceso tiene una copia del modelo en su GPU y recibe una porción distinta de los datos. Tras calcular gradientes, se promedian entre todos, de modo que las copias se actualizan igual y siguen sincronizadas. Usalo al escalar a varias GPU o máquinas. El lote efectivo crece con la cantidad de dispositivos, y eso puede pedir reajustar la tasa de aprendizaje.

**Cuidado:** En notebooks no funciona igual que en un script; Lightning ofrece una estrategia específica o conviene usar un archivo .py.

**Clases:** [Clase 123 — PyTorch Lightning: Trainer, callbacks, distributed](../../classes/parte-2-deep-learning/123-pytorch-lightning-trainer-distribuido/README.md)

**Términos asociados:** [All-reduce](a.md#t-allreduce) · [Batch global](b.md#t-batchglobal) · [Batch por réplica](b.md#t-batchporreplica) · [Speedup](s.md#t-speedup)

**Fuentes de la clase 123:**

- [Lightning docs](https://lightning.ai/docs/pytorch/2.5.6/).
- Falcon et al. (2019), *PyTorch Lightning*.
- W&B: <https://wandb.ai/>.

<a id="t-decisionboundaryaxisaligned"></a>

## Decision boundary axis-aligned

Cada split parte el espacio con un hiperplano **ortogonal a un eje** (`x_k = t_k`). La frontera resultante es una unión de rectángulos. Por eso un árbol no puede aprender una diagonal de forma compacta — necesita escaleras.

Describe la forma de las fronteras que puede dibujar un árbol. Como cada corte compara una sola columna contra un umbral, la línea que separa es siempre perpendicular a ese eje, y al encadenar cortes el espacio queda dividido en rectángulos. Entenderlo te explica cuándo un árbol va a sufrir: si la separación real es diagonal, la aproxima con una escalera de muchos cortes. En esos casos podés crear una columna que combine las originales, rotar los datos o probar un modelo lineal.

**Ejemplo:** Para separar puntos según si x1 es mayor que x2, agregar la columna x1 menos x2 permite resolverlo con un solo corte.

**Cuidado:** Los árboles son sensibles a rotaciones: girar un poco los datos puede cambiar mucho la estructura aprendida.

**Clases:** [Clase 080 — Árboles de decisión: entrenamiento, visualización, CART](../../classes/parte-1-machine-learning-clasico/080-arboles-de-decision-entrenamiento-visualizacion-cart/README.md)

**Términos asociados:** [CART](c.md#t-cart) · [Nodo](n.md#t-nodo) · [Función escalonada](f.md#t-funcionescalonada) · [Componente principal](c.md#t-componenteprincipal)

**Contenidos asociados:** `DecisionTreeClassifier` API; Algoritmo CART; Criterio Gini vs Entropy; Visualización: `plot_tree` y Graphviz; Interpretación de nodos; Decision boundary axis-aligned

**Fuentes de la clase 080:**

- Géron, **cap. 6** — *Decision Trees*, secciones *Training and Visualizing* y *Making Predictions*.
- [sklearn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [`DecisionTreeClassifier` API](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeClassifier.html)
- [Graphviz](https://graphviz.org/) — para `export_graphviz` + `dot`.

<a id="t-decisionfunctionx"></a>

## `decision_function(X)`

Devuelve el **score crudo** (en un modelo lineal, `w·x + b`: proporcional a la distancia firmada al hiperplano, no igual salvo que `‖w‖ = 1`), no la clase. Score > 0 → clase positiva, score < 0 → negativa. Es lo que vas a necesitar después para mover el umbral y construir curvas PR/ROC.

Te da la información que se pierde cuando solo pedís la clase: cuánto se inclina el modelo por la positiva. En modelos lineales es la suma ponderada de las entradas más el sesgo, proporcional a la distancia al hiperplano. Aplicando tu propio corte sobre ese número cambiás el equilibrio entre precision y recall, y podés construir curvas PR y ROC. No es una probabilidad ni tiene un rango fijo.

**Cuidado:** El corte en cero es solo el predeterminado; no suele ser el mejor para tus costos.

**Clases:** [Clase 062 — Clasificación binaria con MNIST](../../classes/parte-1-machine-learning-clasico/062-clasificacion-binaria-con-mnist/README.md) · [Clase 065 — Precision/Recall tradeoff](../../classes/parte-1-machine-learning-clasico/065-precision-recall-tradeoff/README.md)

**Términos asociados:** [Score](s.md#t-score) · [Umbral](u.md#t-umbral) · [Threshold de decisión](t.md#t-thresholddedecision) · [`cross_val_predict(..., method='decision_function')`](c.md#t-crossvalpredictmethoddecisionfunction)

**Contenidos asociados:** `fetch_openml('mnist_784')`; Target binario 5 vs no-5; `SGDClassifier(random_state=42)`; `cross_val_score` + `StratifiedKFold`; Accuracy paradox; `predict` vs `decision_function` vs `predict_proba`

**Fuentes de la clase 062:**

- Géron, **cap. 3** § "Training a Binary Classifier" y "Measuring Accuracy Using Cross-Validation".
- [sklearn `SGDClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDClassifier.html)
- [sklearn `fetch_openml`](https://scikit-learn.org/1.8/modules/generated/sklearn.datasets.fetch_openml.html)
- [sklearn `StratifiedKFold`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.StratifiedKFold.html)

<a id="t-decode"></a>

## Decode

Generar un token por paso.

Es la fase en que el LLM genera la respuesta, un token por paso: cada token nuevo depende del anterior, así que dentro de un mismo pedido no se puede paralelizar. Usa la KV cache para no recalcular el contexto y por eso suele estar limitada por la lectura de memoria más que por el cómputo. Entenderla sirve para explicar por qué la respuesta sale de a poco y por qué agrupar varios usuarios aprovecha mejor la GPU en esta etapa.

**Cuidado:** Una respuesta larga ocupa memoria de cache durante más tiempo y reduce la concurrencia posible.

**Clases:** [Clase 151 — vLLM y TGI: serving de LLMs en producción](../../classes/parte-2-deep-learning/151-vllm-tgi-serving-llm-produccion/README.md)

**Términos asociados:** [Prefill](p.md#t-prefill) · [Batching](b.md#t-batching) · [Throughput](t.md#t-throughput)

**Fuentes de la clase 151:**

- Kwon et al. (2023), *Efficient Memory Management for LLM Serving with PagedAttention*, SOSP.
- [vLLM docs](https://docs.vllm.ai/).
- [TGI docs](https://huggingface.co/docs/text-generation-inference).
- [Outlines (structured output)](https://github.com/outlines-dev/outlines).

<a id="t-decoder"></a>

## Decoder

Genera la oración destino token por token.

Es la parte que genera la salida paso a paso. Parte de la representación de la entrada y de los tokens ya producidos, calcula puntajes para el siguiente, elige uno y repite hasta un marcador de fin o un límite. En Transformers usa una máscara causal para no mirar el futuro. Los modelos solo decoder, como los de la familia GPT, se usan para generación.

**Cuidado:** Al entrenar puede recibir los tokens correctos, pero al predecir depende de los suyos y los errores se arrastran.

**Clases:** [Clase 141 — Encoder-Decoder para traducción](../../classes/parte-2-deep-learning/141-encoder-decoder-para-traduccion/README.md) · [Clase 156 — Autoencoders: undercomplete, stacked, denoising, sparse](../../classes/parte-2-deep-learning/156-autoencoders-undercomplete-stacked-denoising-sparse/README.md)

**Términos asociados:** [Encoder](e.md#t-encoder) · [Teacher forcing](t.md#t-teacherforcing) · [Greedy / beam search](g.md#t-greedybeamsearch) · [Causal](c.md#t-causal)

**Fuentes de la clase 141:**

- Géron, **cap. 16** — *Encoder-Decoder Network for Neural Machine Translation*.
- Sutskever, Vinyals & Le (2014), *Sequence to Sequence Learning with Neural Networks*, NeurIPS.
- Cho et al. (2014), *Learning Phrase Representations using RNN Encoder-Decoder*.
- Papineni et al. (2002), *BLEU*, ACL.

<a id="t-decoderdemascaras"></a>

## Decoder de máscaras

Parte liviana que combina embedding y prompt.

Es la parte liviana de Segment Anything: toma el embedding de la imagen y la codificación del prompt y produce una o varias máscaras con puntajes de calidad. Como es rápido, podés cambiar el punto o la caja y obtener respuesta sin reprocesar la imagen. Cuando la indicación es ambigua puede ofrecer varias opciones, por ejemplo una parte o el objeto completo, y vos o tu código eligen.

**Cuidado:** El puntaje más alto no garantiza que sea la máscara que buscabas; revisá o agregá más puntos.

**Clases:** [Clase 133 — Segment Anything (SAM / SAM 2): foundation model para segmentación](../../classes/parte-2-deep-learning/133-segment-anything-sam-sam2/README.md)

**Términos asociados:** [Encoder de imagen](e.md#t-encoderdeimagen) · [Prompt](p.md#t-prompt) · [Zero-shot](z.md#t-zeroshot) · [IoU](i.md#t-iou)

**Fuentes de la clase 133:**

- Kirillov et al. (2023), *Segment Anything*, ICCV.
- Ravi et al. (2024), *SAM 2: Segment Anything in Images and Videos*.
- [Segment Anything project](https://segment-anything.com/).
- [Grounded-SAM](https://github.com/IDEA-Research/Grounded-Segment-Anything).

<a id="t-decorador"></a>

## Decorador

Función que recibe función y retorna función (típicamente envuelta). Sintaxis: `@dec` antes de `def`. Implementado típicamente con closure + `@functools.wraps` para preservar metadata original.

Sirve para agregar la misma conducta a varias funciones, como medir tiempos, registrar llamadas o reintentar, sin copiar código dentro de cada una. Al escribir `@dec` sobre una función, Python la pasa a `dec` y asigna el nombre al resultado. Normalmente ese resultado es un envoltorio que hace algo antes o después y llama a la original. Usalo para tareas transversales; mantenelo simple para no ocultar lo que pasa.

**Ejemplo:** Un decorador `@medir_tiempo` informa cuánto tardó cada función marcada.

**Cuidado:** Olvidar devolver el resultado dentro del envoltorio: la función decorada pasa a devolver `None`.

**Clases:** [Clase 008 — Funciones: args, kwargs, lambdas, closures](../../classes/parte-0-prerrequisitos/008-funciones-args-kwargs-lambdas-closures/README.md)

**Términos asociados:** [Closure](c.md#t-closure) · [First-class object](f.md#t-firstclassobject) · [`*args` / `**kwargs`](simbolos.md#t-argskwargs) · [Función](f.md#t-funcion)

**Contenidos asociados:** Argumentos: posicional, keyword, default; `*args` y `**kwargs`; Keyword-only con `*` separador; Funciones como objetos; Lambdas: dónde sí y dónde no; Closures: capturando scope

**Fuentes de la clase 008:**

- Ramalho, *Fluent Python* 2e — caps. 7 y 9.
- [Python docs — More on Defining Functions](https://docs.python.org/3.12/tutorial/controlflow.html#more-on-defining-functions)
- [PEP 3102 — Keyword-Only Arguments](https://peps.python.org/pep-3102/)

<a id="t-degree"></a>

## `degree`

Grado máximo del polinomio. Grado 1 no transforma (más bias). Grado 2–3 cubre la mayoría de curvaturas suaves. Grado ≥10 casi siempre es overfit.

Regula cuánta flexibilidad agregás al expandir las variables. Un valor mayor genera potencias y productos de orden superior, con lo que la curva puede adaptarse a formas más complejas y también al ruido. Elegilo comparando error de entrenamiento y validación, empezando por valores bajos. Fuera del rango observado, los polinomios de grado alto suelen comportarse de manera extrema, así que no confíes en sus extrapolaciones.

**Clases:** [Clase 071 — Regresión polinomial](../../classes/parte-1-machine-learning-clasico/071-regresion-polinomial/README.md)

**Términos asociados:** [`PolynomialFeatures`](p.md#t-polynomialfeatures) · [Grado](g.md#t-grado) · [Overfitting](o.md#t-overfitting) · [Validation curve](v.md#t-validationcurve)

**Contenidos asociados:** Modelo lineal sobre features no lineales; `PolynomialFeatures(degree, include_bias, interaction_only)`; Combinatoria de features: `C(n+d, d)`; Overfitting con grado alto; Validación con train/test split; Interaction-only vs full polynomial

**Fuentes de la clase 071:**

- Géron, **cap. 4** § *Polynomial Regression* y § *Learning Curves*.
- [sklearn `PolynomialFeatures`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.PolynomialFeatures.html)
- [sklearn user guide § Polynomial regression](https://scikit-learn.org/1.8/modules/linear_model.html#polynomial-regression-extending-linear-models-with-basis-functions)

<a id="t-demo"></a>

## Demo

Versión que se puede probar sin instalar nada.

Es una versión usable de un proyecto que alguien puede probar desde el navegador sin preparar un entorno. Muestra el comportamiento mejor que una descripción. Elegí el proyecto que se explica solo, ofrecé ejemplos cargados y aclará los límites. Los hostings gratuitos pueden suspender aplicaciones sin tráfico, así que avisá que la primera carga tarda y probá el enlace antes de compartirlo.

**Ejemplo:** Una aplicación de Streamlit con entradas de ejemplo.

**Cuidado:** Una demo rota da peor impresión que no tenerla.

**Clases:** [Clase 232 — Portafolio público en GitHub Pages y presentación](../../classes/parte-8-capstones/232-portafolio-publico-en-github-pages-y-presentacion/README.md)

**Términos asociados:** [Portafolio](p.md#t-portafolio) · [Despliegue](d.md#t-despliegue) · [Evidencia](e.md#t-evidencia) · [Cold start](c.md#t-coldstart)

**Contenidos asociados:** **README pulido** por proyecto; **Demos hosted** (Streamlit/HF Spaces); **Blog técnico** (1 post por capstone); **Presentación (deck 10-15 slides)**; **Video demo (2-3 min)**; **CV técnico (1 página)**

**Fuentes de la clase 232:**

- Chip Huyen, *How to build a data science portfolio* — [huyenchip.com](https://huyenchip.com/).
- Eugene Yan, *What I learned from looking at 200 ML portfolios* — [eugeneyan.com](https://eugeneyan.com/).
- [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) — documentación oficial.
- [Quarto](https://quarto.org/) — sitio oficial, especialmente *Websites* y *Blogs*.
- [HuggingFace Spaces](https://huggingface.co/spaces) — hosting gratis para demos.
- Mitchell, M. et al. *Model Cards for Model Reporting* (FAT* 2019) — [arxiv:1810.03993](https://arxiv.org/abs/1810.03993).

<a id="t-dendrograma"></a>

## Dendrograma

Diagrama de árbol invertido que muestra el orden y la altura (= distancia entre clusters fusionados) de cada merge. Cortar con una línea horizontal a altura `h` da los clusters resultantes. Se grafica con `scipy.cluster.hierarchy.dendrogram(Z)` donde `Z = linkage(X, method='ward')`.

Es un diagrama en forma de árbol que muestra en qué orden y a qué distancia se fusionaron los grupos del clustering jerárquico. La altura de cada unión indica cuán distintos eran. Al trazar un corte horizontal, cada rama atravesada corresponde a un cluster. Sirve para explorar cuántos grupos tienen sentido: los saltos grandes de altura sugieren separaciones naturales. En Python podés usar linkage y dendrogram de SciPy.

**Cuidado:** El orden horizontal de las hojas no indica cercanía; con muchas filas conviene truncarlo.

**Clases:** [Clase 097 — Agglomerative, BIRCH, Mean Shift, Affinity Propagation, Spectral](../../classes/parte-1-machine-learning-clasico/097-clustering-agglomerative-birch-mean-shift-affinity-propagation-spectra/README.md)

**Términos asociados:** [Clustering aglomerativo (jerárquico)](c.md#t-clusteringaglomerativojerarquico) · [Linkage](l.md#t-linkage) · [Cluster](c.md#t-cluster)

**Contenidos asociados:** **Agglomerative**; **BIRCH**; **Mean Shift**; **Affinity Propagation**; **Spectral**

**Fuentes de la clase 097:**

- Géron, *Hands-On ML*, **cap. 9** § *Other Clustering Algorithms*.
- [scikit-learn — Clustering overview (tabla comparativa)](https://scikit-learn.org/1.8/modules/clustering.html#overview-of-clustering-methods)
- [scipy `linkage` + `dendrogram`](https://docs.scipy.org/doc/scipy-1.18.0/reference/cluster.hierarchy.html)
- [Frey & Dueck (2007) — Affinity Propagation paper](https://www.science.org/doi/10.1126/science.1136800)
- [von Luxburg (2007) — A Tutorial on Spectral Clustering](https://arxiv.org/abs/0711.0189)

<a id="t-densityreachable"></a>

## Density-reachable

Relación que conecta dos puntos vía una cadena de core points. Es la definición formal de "pertenecer al mismo cluster" en DBSCAN.

La alcanzabilidad por densidad formaliza cómo DBSCAN conecta puntos. Un punto es alcanzable desde un core si hay una cadena de pasos, cada uno dentro del radio eps, que avanza a través de puntos centrales; solo el final puede no serlo. Esto permite grupos con formas curvas o alargadas, porque no se exige que todos estén cerca de un centro. La relación no siempre es simétrica cuando interviene un punto de borde.

**Cuidado:** Para definir pertenencia al mismo grupo se usa la conexión por densidad: dos puntos alcanzables desde un mismo core.

**Clases:** [Clase 096 — DBSCAN](../../classes/parte-1-machine-learning-clasico/096-dbscan/README.md)

**Términos asociados:** [Core point](c.md#t-corepoint) · [Border point](b.md#t-borderpoint) · [DBSCAN](d.md#t-dbscan) · [`eps` (epsilon)](e.md#t-epsepsilon)

**Contenidos asociados:** Intuición de densidad vs centroides; Hiperparámetros `eps` y `min_samples`; Core / border / noise points; k-distance plot para elegir `eps`; Etiqueta `-1` y detección de outliers; Limitaciones: densidad uniforme, curse of dimensionality; HDBSCAN como evolución

**Fuentes de la clase 096:**

- Géron, **cap. 9** § "DBSCAN".
- [scikit-learn DBSCAN user guide](https://scikit-learn.org/1.8/modules/clustering.html#dbscan)
- [HDBSCAN docs](https://hdbscan.readthedocs.io/) (scikit-learn ya incluye `sklearn.cluster.HDBSCAN`)
- Ester et al. (1996), *A Density-Based Algorithm for Discovering Clusters in Large Spatial Databases with Noise* — paper original.

<a id="t-deployment"></a>

## Deployment

Proceso de exponer un modelo entrenado como servicio consumible (REST, batch, edge). Incluye serialización del artefacto (`joblib`, `pickle`, ONNX), versionado y contenedorización.

Es llevar un modelo entrenado a donde otros puedan usarlo: un servicio en línea, un proceso por lotes o un dispositivo. Implica empaquetar el modelo con su preprocesamiento, fijar versiones, validar entradas, medir latencia y errores, y poder volver atrás. Elegí la modalidad según cuándo se necesitan las predicciones: si pueden esperar, un proceso por lotes es más simple. El trabajo continúa con monitoreo y reentrenamiento.

**Ejemplo:** Servir un pipeline guardado detrás de un endpoint, dentro de un contenedor.

**Cuidado:** Que el servicio responda no significa que las predicciones sigan siendo buenas.

**Clases:** [Clase 059 — Launch, monitoreo y mantenimiento de modelos](../../classes/parte-1-machine-learning-clasico/059-launch-monitoreo-y-mantenimiento/README.md) · [Clase 061 — CRISP-DM como framework metodológico](../../classes/parte-1-machine-learning-clasico/061-crisp-dm-como-framework-metodologico/README.md) · [Clase 200 — Kubernetes para servir modelos a escala](../../classes/parte-4-mlops/200-kubernetes-para-servir-modelos-a-escala/README.md)

**Términos asociados:** [`joblib.dump` / `joblib.load`](j.md#t-joblibdumpjoblibload) · [Endpoint](e.md#t-endpoint) · [Model card](m.md#t-modelcard) · [Concept drift](c.md#t-conceptdrift)

**Contenidos asociados:** Pipeline de deploy: `joblib.dump`, contenedor, endpoint; Data drift (inputs cambian) vs. model drift (performance baja); Métricas de drift: PSI, KS-test, distancia de Wasserstein; Retraining: calendario, trigger por drift, trigger por KPI; Estrategias de release: shadow, canary, A/B; Alertas y observabilidad; Model Cards y Datasheets; Governance y rollback

**Fuentes de la clase 059:**

- Géron, **cap. 2** § *Launch, Monitor, and Maintain Your System*.
- Mitchell et al. (2019). [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993). FAT* 2019.
- Gebru et al. (2018). [*Datasheets for Datasets*](https://arxiv.org/abs/1803.09010).
- [HuggingFace Model Cards guide](https://huggingface.co/docs/hub/model-cards).
- [Google `model-card-toolkit`](https://github.com/tensorflow/model-card-toolkit).
- [EU AI Act — documentación técnica (Anexo IV)](https://artificialintelligenceact.eu/).

<a id="t-depthwiseseparable"></a>

## Depthwise-separable

Primero filtrar cada canal, después mezclar canales.

Una convolución común mezcla a la vez espacio y canales, con un costo alto. La separable en profundidad lo hace en dos pasos: primero aplica un filtro espacial a cada canal por separado y luego usa convoluciones de uno por uno para combinar canales. Reduce bastante las operaciones y los parámetros. Es la base de MobileNet y Xception, útil cuando tenés restricciones de cómputo, como en móviles.

**Cuidado:** Menos operaciones no siempre significa menor latencia; medí en el dispositivo de destino.

**Clases:** [Clase 130 — Arquitecturas CNN: LeNet, AlexNet, VGG, GoogLeNet, ResNet, Xception, SENet, EfficientNet, ConvNeXt](../../classes/parte-2-deep-learning/130-arquitecturas-cnn-lenet-alexnet-vgg-googlenet-resnet-xception-senet-ef/README.md)

**Términos asociados:** [Filtro (kernel)](f.md#t-filtrokernel) · [Canal](c.md#t-canal) · [Bottleneck](b.md#t-bottleneck) · [Arquitectura](a.md#t-arquitectura)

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

<a id="t-derivada"></a>

## Derivada

Cuánto cambia el costo si movés un poquito un parámetro, y en qué dirección.

Responde hacia dónde conviene mover un parámetro para bajar el costo. Es la tasa de cambio instantánea: positiva significa que al aumentar el parámetro sube el costo, negativa que baja, y su magnitud indica la sensibilidad local. Los algoritmos de optimización la usan para actualizar pesos. Vale solo cerca del punto actual, por eso se avanza de a pasos moderados y se vuelve a calcular.

**Clases:** [Clase 070 — Gradient Descent: batch, stochastic, mini-batch](../../classes/parte-1-machine-learning-clasico/070-gradient-descent-batch-stochastic-mini-batch/README.md)

**Términos asociados:** [Gradiente](g.md#t-gradiente) · [Gradiente `∇MSE(θ)`](g.md#t-gradientemse) · [Learning rate `η` (eta)](l.md#t-learningrateeta) · [Backpropagation](b.md#t-backpropagation)

**Contenidos asociados:** Gradiente de la MSE y regla de update `θ := θ - η·∇`; Batch GD: usa todo el dataset por step; Stochastic GD: 1 muestra por step; Mini-batch GD: lotes de 32–256; Learning rate `η` y learning schedule; Feature scaling como prerrequisito; `SGDRegressor` de sklearn

**Fuentes de la clase 070:**

- Géron, **cap. 4** — *Training Models*, sección "Gradient Descent".
- [scikit-learn — `SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html)
- [scikit-learn — Stochastic Gradient Descent user guide](https://scikit-learn.org/1.8/modules/sgd.html)
- [Sebastian Ruder — *An overview of gradient descent optimization algorithms*](https://www.ruder.io/optimizing-gradient-descent/)

<a id="t-derivadaopendiente"></a>

## Derivada o pendiente

Cuánto cambia la salida al mover `z`; de ella depende el gradiente.

Mide cuánto responde la salida de una función cuando movés un poco su entrada. En una red importa porque backpropagation multiplica las pendientes de cada capa para saber cuánto corregir cada peso. Si la pendiente de la activación es chica en muchas capas, el producto se vuelve casi cero y las primeras capas dejan de aprender. Por eso, al comparar activaciones como ReLU, GELU o sigmoide, no alcanza con mirar la forma de la curva: tenés que mirar también su derivada.

**Clases:** [Clase 109 — Activaciones: ReLU, ELU, GELU, Swish, Mish](../../classes/parte-2-deep-learning/109-activaciones-relu-elu-gelu-swish-mish/README.md)

**Términos asociados:** [Preactivación (`z`)](p.md#t-preactivacionz) · [Saturar](s.md#t-saturar) · [Gradiente (`g`)](g.md#t-gradienteg) · [Derivada](d.md#t-derivada)

**Fuentes de la clase 109:**

- Géron, **cap. 11** — *Better Activation Functions*.
- Krizhevsky et al. (2012), *AlexNet* — ReLU al mainstream.
- Clevert et al. (2015), *ELU*, ICLR.
- Hendrycks & Gimpel (2016), *Gaussian Error Linear Units (GELUs)*.
- Ramachandran et al. (2017), *Searching for Activation Functions*, ICLR — Swish.
- Misra (2019), *Mish: A Self Regularized Non-Monotonic Activation Function*.

<a id="t-desactualizado"></a>

## Desactualizado

El asset se calculó con una versión vieja de sus entradas o de su código.

Marca que un dato guardado ya no corresponde a la definición vigente: cambiaron sus entradas o el código que lo calcula desde la última materialización. El estado se propaga aguas abajo, a todo lo que depende de él, pero no hacia arriba. Permite recalcular solo lo necesario. En Dagster declarar una versión de código ayuda a detectar cambios de lógica.

**Ejemplo:** Cambiar la regla del promedio deja viejos el promedio y el reporte, no los precios.

**Cuidado:** No implica que el número vaya a ser distinto, sino que se calculó con otra definición.

**Clases:** [Clase 209 — Pipelines con Prefect o Dagster](../../classes/parte-5-ingenieria-de-datos/209-pipelines-con-prefect-o-dagster/README.md)

**Términos asociados:** [Asset (Dagster)](a.md#t-assetdagster) · [Materializar](m.md#t-materializar) · [Stage](s.md#t-stage) · [Hash](h.md#t-hash)

**Contenidos asociados:** Prefect 3: flows, tasks, deployments; Work pools + workers; Dagster: asset-oriented vs task-oriented; Software-defined assets (SDA); Scheduling: cron, interval, event-driven; Cuándo migrar de Airflow

**Fuentes de la clase 209:**

- [Prefect 3 docs](https://docs.prefect.io/) — empezar por *Quickstart*.
- [Dagster docs](https://docs.dagster.io/) — *Concepts → Assets*.
- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 8**.
- [*Prefect vs Airflow* (Prefect, 2024)](https://www.prefect.io/blog/airflow-vs-prefect) — sesgado pero útil.
- [`dagster-dbt` integration](https://docs.dagster.io/integrations/dbt) — el combo más usado.

<a id="t-despliegue"></a>

## Despliegue

Publicar el sitio en una dirección.

Es el paso que pone algo a disposición de sus usuarios en una dirección accesible: en un portafolio, publicar el sitio; en ML, también poner el modelo a servir. Conviene que sea un procedimiento repetible, idealmente automatizado, y verificar después lo publicado. Empezá con una versión mínima de una sola página y mejorala. En servicios, planificá además cómo volver atrás.

**Ejemplo:** Publicar la documentación en GitHub Pages con mkdocs gh-deploy.

**Cuidado:** Revisá secretos y datos antes: borrar un archivo después no limpia el historial.

**Clases:** [Clase 232 — Portafolio público en GitHub Pages y presentación](../../classes/parte-8-capstones/232-portafolio-publico-en-github-pages-y-presentacion/README.md)

**Términos asociados:** [Sitio estático](s.md#t-sitioestatico) · [Portafolio](p.md#t-portafolio) · [Deployment](d.md#t-deployment) · [CD](c.md#t-cd) · [Rollback](r.md#t-rollback)

**Contenidos asociados:** **README pulido** por proyecto; **Demos hosted** (Streamlit/HF Spaces); **Blog técnico** (1 post por capstone); **Presentación (deck 10-15 slides)**; **Video demo (2-3 min)**; **CV técnico (1 página)**

**Fuentes de la clase 232:**

- Chip Huyen, *How to build a data science portfolio* — [huyenchip.com](https://huyenchip.com/).
- Eugene Yan, *What I learned from looking at 200 ML portfolios* — [eugeneyan.com](https://eugeneyan.com/).
- [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) — documentación oficial.
- [Quarto](https://quarto.org/) — sitio oficial, especialmente *Websites* y *Blogs*.
- [HuggingFace Spaces](https://huggingface.co/spaces) — hosting gratis para demos.
- Mitchell, M. et al. *Model Cards for Model Reporting* (FAT* 2019) — [arxiv:1810.03993](https://arxiv.org/abs/1810.03993).

<a id="t-desviacionestandar"></a>

## Desviación estándar

Cuánto se alejan, típicamente, los datos de su promedio.

Mide la dispersión: dos grupos con igual promedio pueden ser muy distintos en cuánto varían. Se calcula con las distancias al promedio elevadas al cuadrado, promediadas, y después la raíz, por lo que queda en las mismas unidades que los datos. NumPy divide por n por defecto; para estimar desde una muestra suele usarse `ddof=1`. Es sensible a valores extremos.

**Ejemplo:** Dos cursos promedian lo mismo, pero uno tiene notas muy parejas y otro muy dispares.

**Cuidado:** pandas usa `ddof=1` por defecto y NumPy `ddof=0`, por eso pueden no coincidir.

**Clases:** [Clase 016 — NumPy: agregaciones](../../classes/parte-0-prerrequisitos/016-numpy-agregaciones/README.md)

**Términos asociados:** [Agregación](a.md#t-agregacion) · [Estandarizar](e.md#t-estandarizar) · [Mediana](m.md#t-mediana)

**Contenidos asociados:** Reducciones básicas; Eje: el bug más común; Variantes NaN-aware; Acumulativas; argmin/argmax; `all` y `any`

**Fuentes de la clase 016:**

- VanderPlas, **cap. 2** § 2.4.
- [NumPy statistics functions](https://numpy.org/doc/2.4/reference/routines.statistics.html)

<a id="t-desviocombinado"></a>

## Desvío combinado

Un desvío promedio de los dos grupos, ponderado por sus tamaños.

Es un desvío estándar común a dos grupos, obtenido promediando sus varianzas ponderadas por los grados de libertad y sacando la raíz. Se usa como unidad para estandarizar la diferencia de medias en la d de Cohen. Tiene sentido cuando es razonable pensar que ambos grupos tienen una dispersión parecida, porque combina las dos en una sola estimación. Informá cuál usaste.

**Cuidado:** Si las varianzas son muy distintas, la unidad pierde significado: considerá otra estandarización e informala.

**Clases:** [Clase 177 — Effect size dedicado: Cohen's d, Hedges' g, Cliff's δ con pingouin](../../classes/parte-3-estadistica-inferencial/177-effect-size-cohen-d-hedges-g-cliff-delta-pingouin/README.md)

**Términos asociados:** [`d` de Cohen](d.md#t-ddecohen) · [`g` de Hedges](g.md#t-gdehedges) · [Tamaño del efecto](t.md#t-tamanodelefecto)

**Fuentes de la clase 177:**

- Cohen (1988), *Statistical Power Analysis for the Behavioral Sciences*.
- Lakens (2013), *Calculating and reporting effect sizes to facilitate cumulative science*, Frontiers in Psychology.
- Romano et al. (2006), *Cliff's δ interpretation*.
- [pingouin docs](https://pingouin-stats.org/).
- APA Publication Manual 7th ed.

<a id="t-desvioestandar"></a>

## Desvío estándar

La raíz cuadrada de la varianza.

El desvío estándar mide cuánto se dispersan los valores alrededor de su media, en las mismas unidades que los datos. Es la raíz cuadrada de la varianza. Se usa para estandarizar columnas, describir variabilidad y, en redes, fijar la escala de los pesos iniciales para que las señales no crezcan ni se apaguen. Un valor pequeño indica datos concentrados; uno grande, más extendidos.

**Ejemplo:** Los valores 4, 4 y 4 tienen desvío estándar cero.

**Cuidado:** Es sensible a valores extremos, y NumPy y pandas usan por defecto divisores distintos al calcularlo.

**Clases:** [Clase 108 — Inicialización (Glorot, He)](../../classes/parte-2-deep-learning/108-inicializacion-glorot-he/README.md)

**Términos asociados:** [Desviación estándar](d.md#t-desviacionestandar) · [Inicialización](i.md#t-inicializacion) · [Estandarizar](e.md#t-estandarizar) · [Varianza](v.md#t-varianza)

**Fuentes de la clase 108:**

- Géron, **cap. 11** — *Glorot and He Initialization*.
- Glorot & Bengio (2010), *Understanding the difficulty of training deep feedforward neural networks*, AISTATS.
- He, Zhang, Ren & Sun (2015), *Delving Deep into Rectifiers*, ICCV — paper original de He init.
- [Keras initializers](https://keras.io/api/layers/initializers/).

<a id="t-determinismo"></a>

## Determinismo

Mismas entradas y ambiente producen la misma salida.

Es la propiedad de producir la misma salida con las mismas entradas y el mismo ambiente. En ML hay que controlar semillas, orden de datos, paralelismo y operaciones numéricas, porque sumar en otro orden cambia redondeos. Es muy útil para depurar y auditar. Lograr igualdad bit a bit entre hardware distinto puede costar mucho o no ser posible; ahí conviene una tolerancia justificada.

**Ejemplo:** Con suma en coma flotante, cambiar la agrupación puede alterar el resultado.

**Cuidado:** Un resultado reproducible puede estar igualmente mal, por ejemplo con fuga de datos.

**Clases:** [Clase 228 — Reproducibilidad: seeds, lock files, versionado de datasets](../../classes/parte-7-etica-fairness-privacidad/228-reproducibilidad-seeds-lock-files-versionado-de-datasets/README.md)

**Términos asociados:** [Seed (semilla)](s.md#t-seedsemilla) · [Lock file](l.md#t-lockfile) · [Manifiesto](m.md#t-manifiesto) · [Reproducible](r.md#t-reproducible)

**Contenidos asociados:** Fuentes de no-determinismo; Seeds en stack Python; Lock files vs requirements; Ambiente reproducible; Versionado de datasets; Documentación: datasheets + model cards

**Fuentes de la clase 228:**

- Pineau, J. et al. [*Improving Reproducibility in Machine Learning Research*](https://arxiv.org/abs/2003.12206) (JMLR 2021) — el NeurIPS Reproducibility Checklist.
- Gebru, T. et al. [*Datasheets for Datasets*](https://arxiv.org/abs/1803.09010) (CACM 2021).
- Mitchell, M. et al. [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993) (FAT* 2019).
- Hutson, M. *Artificial intelligence faces reproducibility crisis* (Science, 2018).
- [PyTorch Reproducibility notes](https://pytorch.org/docs/2.13/notes/randomness.html) — qué controla cada flag.
- [DVC docs](https://dvc.org/doc) · [uv (lock files modernos)](https://docs.astral.sh/uv/).

<a id="t-dfeval"></a>

## `df.eval()`

Evalúa expresiones aritméticas: `df.eval('total = precio * cantidad')`. Con `inplace=True` añade la columna al DF.

Evalúa una expresión aritmética o lógica escrita como texto usando las columnas como variables. Puede devolver el resultado o definir una columna nueva mediante una asignación dentro de la cadena. Sin inplace devuelve una tabla nueva con la columna agregada. Ayuda a la legibilidad en fórmulas largas y, en datos grandes, puede aprovechar numexpr. Para tablas chicas no esperes mejoras de velocidad.

**Ejemplo:** Definir total como precio por cantidad en una sola instrucción.

**Cuidado:** No es el eval de Python: admite una sintaxis restringida, pero igual no conviene alimentarlo con texto no confiable.

**Clases:** [Clase 032 — Pandas: eval y query](../../classes/parte-0-prerrequisitos/032-pandas-eval-y-query/README.md)

**Términos asociados:** [`eval`](e.md#t-eval) · [`df.query()`](d.md#t-dfquery) · [`numexpr`](n.md#t-numexpr) · [Expresión](e.md#t-expresion)

**Contenidos asociados:** `df.query` — sintaxis tipo SQL; `df.eval` — expresiones aritméticas; Variables locales con `@`; `numexpr` para speedup; Trade-off: legibilidad vs introspección IDE

**Fuentes de la clase 032:**

- VanderPlas, **cap. 3** § 3.13.
- [pandas eval/query docs](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/enhancingperf.html)
- [`numexpr` project](https://numexpr.readthedocs.io/)

<a id="t-dfmapantesapplymap"></a>

## `df.map` (antes `applymap`)

Aplica función a **cada celda** del DataFrame (elementwise). Lento; usa solo cuando vectorización no aplica. `applymap` está deprecated en pandas 2.1+.

Aplica una función a cada celda de un DataFrame, de a una por vez. Sirve para formateos o limpiezas genéricas que deben afectar a todos los valores por igual. Desde pandas 2.1 el método se llama map y el nombre applymap quedó obsoleto. Como llama a Python una vez por celda, no conviene en tablas grandes si la misma tarea puede expresarse con operaciones sobre columnas completas.

**Ejemplo:** Dar formato de texto con dos decimales a todas las celdas antes de mostrar una tabla.

**Cuidado:** DataFrame.map trabaja celda por celda, mientras apply trabaja por columna o fila entera.

**Clases:** [Clase 024 — Pandas: operaciones y alineación](../../classes/parte-0-prerrequisitos/024-pandas-operaciones-y-alineacion/README.md)

**Términos asociados:** [`map` (Series)](m.md#t-mapseries) · [`apply`](a.md#t-apply) · [Operación vectorizada](o.md#t-operacionvectorizada)

**Contenidos asociados:** Alineación automática por index; `fill_value` para operaciones; `apply` axis=0 vs axis=1; `map` para Series con dict; `df.map` (era `applymap`) — elementwise; Vectorización > apply

**Fuentes de la clase 024:**

- VanderPlas, **cap. 3** § 3.4.
- [pandas — apply, map](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/basics.html#function-application)

<a id="t-dfquery"></a>

## `df.query()`

Filtro como string tipo SQL: `df.query('precio > 100 and categoria == "A"')`. Más legible que máscara booleana compuesta cuando hay >2 condiciones.

Permite filtrar filas escribiendo la condición como texto, con nombres de columnas y operadores como and u or. Reduce la repetición del nombre de la tabla y los paréntesis de las máscaras compuestas. Resulta cómodo en cadenas de métodos. Los nombres de columnas con espacios van entre acentos graves, y las variables externas se anteponen con arroba. Elegilo cuando la condición se lea mejor como frase.

**Ejemplo:** Filtrar productos caros de una categoría con una sola expresión legible.

**Cuidado:** No construyas la cadena concatenando entradas de usuarios, porque se evalúa como expresión.

**Clases:** [Clase 032 — Pandas: eval y query](../../classes/parte-0-prerrequisitos/032-pandas-eval-y-query/README.md)

**Términos asociados:** [`query`](q.md#t-query) · [Variables locales (`@var`)](v.md#t-variableslocalesvar) · [Máscara booleana](m.md#t-mascarabooleana) · [`numexpr`](n.md#t-numexpr)

**Contenidos asociados:** `df.query` — sintaxis tipo SQL; `df.eval` — expresiones aritméticas; Variables locales con `@`; `numexpr` para speedup; Trade-off: legibilidad vs introspección IDE

**Fuentes de la clase 032:**

- VanderPlas, **cap. 3** § 3.13.
- [pandas eval/query docs](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/enhancingperf.html)
- [`numexpr` project](https://numexpr.readthedocs.io/)

<a id="t-diagonaldeazar"></a>

## Diagonal de azar

Línea y = x. Representa un clasificador que adivina al azar. Toda curva ROC útil va por encima de esta diagonal.

Es la referencia visual de un clasificador sin información: sea cual sea el umbral, marca la misma proporción de positivos que de negativos, así que ambas tasas coinciden. Compará tu curva ROC contra ella para ver cuánto aporta el modelo. Si queda por debajo, algo está ordenando al revés, y conviene revisar el signo del puntaje, la columna de probabilidad usada y la codificación de las etiquetas.

**Clases:** [Clase 066 — Curva ROC y AUC](../../classes/parte-1-machine-learning-clasico/066-curva-roc-y-auc/README.md)

**Términos asociados:** [Curva ROC](c.md#t-curvaroc) · [AUC (Area Under the Curve)](a.md#t-aucareaunderthecurve) · [Baseline trivial (dummy classifier)](b.md#t-baselinetrivialdummyclassifier)

**Contenidos asociados:** TPR (recall) y FPR; Curva ROC con `roc_curve`; AUC con `roc_auc_score`; Diagonal de azar y modelo perfecto; ROC vs Precision-Recall; Comparación de modelos

**Fuentes de la clase 066:**

- Géron, **cap. 3** § *The ROC Curve* y § *Precision/Recall Trade-off*.
- [scikit-learn — `roc_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_curve.html)
- [scikit-learn — `roc_auc_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_auc_score.html)
- [scikit-learn — *Precision-Recall vs ROC*](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)
- Saito & Rehmsmeier (2015), *The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets*.

<a id="t-dictconfig"></a>

## `dictConfig`

Forma declarativa de configurar logging desde un dict (o YAML/JSON). Más mantenible que llamadas `basicConfig`/`addHandler` dispersas. Convención: una sola llamada en el entrypoint.

Reúne toda la configuración de logging en una sola estructura: formatters, handlers, loggers y niveles, conectados por nombre. Es más fácil de leer y cambiar que varias llamadas repartidas, y puede cargarse desde un archivo. Se aplica una vez, al inicio del programa, con `logging.config.dictConfig`. Conviene cuando tenés más de un destino o reglas distintas por módulo; para un script simple, `basicConfig` alcanza.

**Ejemplo:** Un diccionario define un handler de consola y otro de archivo, y asigna ambos al logger raíz.

**Cuidado:** Dejar el valor por defecto de `disable_existing_loggers` puede silenciar loggers creados antes.

**Clases:** [Clase 012 — Logging](../../classes/parte-0-prerrequisitos/012-logging/README.md)

**Términos asociados:** [Logger](l.md#t-logger) · [Handler](h.md#t-handler) · [Formatter](f.md#t-formatter)

**Contenidos asociados:** `print` vs `logging`; Niveles: DEBUG/INFO/WARNING/ERROR/CRITICAL; Logger jerárquico por módulo; Handlers: consola, archivo, rotating; Formatters; `logging.basicConfig` y sus límites

**Fuentes de la clase 012:**

- [Logging HOWTO](https://docs.python.org/3.12/howto/logging.html)
- [Logging Cookbook](https://docs.python.org/3.12/howto/logging-cookbook.html)
- [`logging.config` — dictConfig](https://docs.python.org/3.12/library/logging.config.html)

<a id="t-did"></a>

## DiD

Diferencia de dos cambios: el del grupo tratado menos el del control.

Difference-in-differences estima un efecto comparando dos cambios: cuánto varió el grupo tratado entre antes y después, menos cuánto varió el control. Así descuenta las diferencias fijas entre grupos y las tendencias comunes a ambos. Usalo cuando una política o un cambio alcanza a unos y no a otros, y tenés datos previos y posteriores de los dos. Mirá las series antes de estimar.

**Ejemplo:** Una función lanzada solo en una región, comparada con otra donde no se lanzó.

**Cuidado:** Depende de tendencias paralelas; las adopciones en momentos distintos requieren estimadores adecuados.

**Clases:** [Clase 190 — Uplift modeling, DiD (difference-in-differences)](../../classes/parte-3-estadistica-inferencial/190-uplift-modeling-did-difference-in-differences/README.md)

**Términos asociados:** [Parallel trends](p.md#t-paralleltrends) · [Event study](e.md#t-eventstudy) · [Contrafactual](c.md#t-contrafactual) · [ATE](a.md#t-ate)

**Fuentes de la clase 190:**

- Angrist & Pischke (2009), *Mostly Harmless Econometrics*, cap. 5 (DiD).
- Künzel, Sekhon, Bickel & Yu (2019), *Metalearners for estimating heterogeneous treatment effects using ML*, PNAS.
- Abadie, Diamond & Hainmueller (2010), *Synthetic Control Methods*, JASA.
- Callaway & Sant'Anna (2021), *Difference-in-Differences with Multiple Time Periods*, J. of Econometrics.
- Gutierrez & Gerardy (2017), *Causal Inference and Uplift Modeling*, JMLR Workshop.
- [econml](https://econml.azurewebsites.net/), [causalml](https://github.com/uber/causalml) (Uber), [pysyncon](https://github.com/sdfordham/pysyncon), [SparseSC](https://github.com/microsoft/SparseSC).

<a id="t-digest"></a>

## Digest

Huella que identifica exactamente una imagen.

Identifica de forma exacta una imagen de contenedor mediante una huella calculada sobre su contenido. A diferencia de una etiqueta como latest, que puede volver a apuntar a otra cosa, el digest siempre se refiere a lo mismo. Usalo en producción y en la imagen base cuando necesités reproducibilidad y saber con precisión qué se desplegó. Las etiquetas siguen siendo útiles para que las personas lean versiones.

**Ejemplo:** Una referencia de la forma nombre@sha256 seguida de la huella.

**Cuidado:** Fijar por digest también congela parches de seguridad: hay que actualizarlo a propósito.

**Clases:** [Clase 198 — Docker para empaquetar modelos](../../classes/parte-4-mlops/198-docker-para-empaquetar-modelos/README.md)

**Términos asociados:** [Hash](h.md#t-hash) · [Imagen](i.md#t-imagen) · [Reproducible](r.md#t-reproducible)

**Contenidos asociados:** Imagen, capa, container, registry; Dockerfile: `FROM`, `COPY`, `RUN`, `CMD`, `ENTRYPOINT`; Layer caching: orden de instrucciones; Multi-stage build; Imágenes base: `python:slim` vs `distroless` vs `alpine`; Security: non-root user, secrets via env/mount

**Fuentes de la clase 198:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 11** — *Model Deployment and Prediction Service*.
- [Docker official docs](https://docs.docker.com/) — *Best practices for writing Dockerfiles*.
- [Dive](https://github.com/wagoodman/dive) — TUI para inspeccionar capas y eficiencia.
- [Docker Scout](https://docs.docker.com/scout/) / [Trivy](https://github.com/aquasecurity/trivy) — vulnerability scanning.
- [`distroless`](https://github.com/GoogleContainerTools/distroless) — imágenes mínimas de Google.

<a id="t-dilataciond"></a>

## Dilatación (`d`)

Separación entre las entradas que mira el filtro.

Para ver contextos largos con convoluciones comunes necesitarías muchas capas o filtros enormes. La dilatación separa las entradas que mira el filtro: con d igual a dos toma una posición sí y otra no. Así el campo receptivo se amplía sin sumar parámetros. Si se duplica en cada capa, como en WaveNet, crece muy rápido con la profundidad. Verificá que el campo final cubra las dependencias que te interesan.

**Ejemplo:** Un filtro de ancho dos con dilatación cuatro mira la posición actual y la que está cuatro pasos antes.

**Clases:** [Clase 138 — 1D CNNs y WaveNet](../../classes/parte-2-deep-learning/138-1d-cnns-y-wavenet/README.md)

**Términos asociados:** [Causal](c.md#t-causal) · [Conv1D](c.md#t-conv1d) · [Campo receptivo](c.md#t-camporeceptivo)

**Fuentes de la clase 138:**

- Géron, **cap. 15** — *Using 1D Convolutional Layers* + *WaveNet*.
- van den Oord et al. (2016), *WaveNet*.
- Bai et al. (2018), *An Empirical Evaluation of Generic Convolutional and Recurrent Networks for Sequence Modeling*.

<a id="t-dimension"></a>

## Dimensión

El contexto: quién, qué, cuándo, dónde.

En modelado dimensional es la tabla que describe el contexto de los hechos: cliente, producto, fecha o tienda. Sus columnas sirven para filtrar y agrupar los reportes. En un esquema estrella se deja desnormalizada para simplificar consultas; en copo de nieve se separan jerarquías en más tablas. Cuando sus atributos cambian, hay que decidir si se sobrescribe o se guarda historia.

**Ejemplo:** La ficha del cliente con ciudad y segmento.

**Cuidado:** No confundir con la dimensión de un vector o de un espacio de datos.

**Clases:** [Clase 215 — Modelado dimensional: star/snowflake schemas](../../classes/parte-5-ingenieria-de-datos/215-modelado-dimensional-star-snowflake-schemas/README.md)

**Términos asociados:** [Hecho (*fact*)](h.md#t-hechofact) · [SCD](s.md#t-scd) · [Clave subrogada](c.md#t-clavesubrogada) · [Grano](g.md#t-grano)

**Contenidos asociados:** Star schema: fact + dims; Snowflake schema: dims normalizadas; Surrogate keys vs natural keys; Slowly Changing Dimensions (SCD 1/2/3); Date dimension; Granularidad de la fact

**Fuentes de la clase 215:**

- Kimball, R. & Ross, M. *The Data Warehouse Toolkit* (Wiley, 3ª ed., 2013) — la biblia del modelado dimensional.
- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 8**.
- [dbt docs](https://docs.getdbt.com/) — el ecosistema moderno.
- [The Open Source Data Stack Conference](https://www.coalesce.io/) — talks de Kimball moderno con DuckDB/dbt.
- [`dim_date` SQL generator](https://github.com/calogica/dbt-date) — dbt package listo para usar.

<a id="t-dimensiond"></a>

## Dimensión (`d`)

Cantidad de columnas que describen cada fila.

La dimensión es la cantidad de columnas o coordenadas que describen cada fila, y suele escribirse d. Cada columna agrega un eje al espacio donde viven los datos. Importa porque condiciona el costo de cómputo, la cantidad de muestras necesaria y el comportamiento de las distancias. Revisala después del preprocesamiento: codificar categorías o vectorizar texto puede multiplicarla. Si es muy grande en relación con las filas, considerá regularizar o reducir.

**Ejemplo:** Un dataset con edad, ingreso y antigüedad como columnas tiene d igual a 3.

**Cuidado:** No la confundas con la cantidad de filas ni con la dimensión intrínseca.

**Clases:** [Clase 091 — La maldición de la dimensionalidad](../../classes/parte-1-machine-learning-clasico/091-maldicion-de-la-dimensionalidad/README.md)

**Términos asociados:** [Dimensión intrínseca](d.md#t-dimensionintrinseca) · [Maldición de la dimensionalidad](m.md#t-maldiciondeladimensionalidad) · [Feature](f.md#t-feature) · [`shape`](s.md#t-shape)

**Contenidos asociados:** Intuición geométrica: hipercubo y volumen del borde; Sparsity exponencial; Concentración de la medida; Distancia euclidiana pierde sentido; Hubness; Manifold hypothesis; Implicaciones prácticas para ML

**Fuentes de la clase 091:**

- Géron, **cap. 8** § *The Curse of Dimensionality* y § *Main Approaches for Dimensionality Reduction*.
- Bellman, R. (1961). *Adaptive Control Processes: A Guided Tour* — origen del término.
- Beyer, K. et al. (1999). *When Is "Nearest Neighbor" Meaningful?* — paper clásico sobre concentración de distancias.
- Radovanović, M. (2010). *Hubs in space: Popular nearest neighbors in high-dimensional data* — fenómeno de hubness.
- [scikit-learn — Manifold learning](https://scikit-learn.org/1.8/modules/manifold.html)

<a id="t-dimensionintrinseca"></a>

## Dimensión intrínseca

Cantidad mínima de variables latentes necesarias para representar los datos sin pérdida apreciable. MNIST tiene `d=784` features (28×28 pixels) pero dimensión intrínseca estimada ~10–15.

Es la cantidad mínima aproximada de variables necesarias para describir la variación real de los datos, que puede ser mucho menor que el número de columnas. Sirve para orientar cuántas dimensiones conservar al comprimir y para estimar cuán difícil es el problema. Se puede explorar mirando la varianza explicada de PCA, el error de reconstrucción o estimadores basados en vecinos. Cada método da una aproximación distinta, así que interpretala como orientación.

**Ejemplo:** Puntos sobre una curva dibujada en tres dimensiones tienen una dimensión intrínseca igual a uno.

**Cuidado:** Con estructuras curvas, PCA suele sugerir más dimensiones de las realmente necesarias.

**Clases:** [Clase 091 — La maldición de la dimensionalidad](../../classes/parte-1-machine-learning-clasico/091-maldicion-de-la-dimensionalidad/README.md)

**Términos asociados:** [Manifold hypothesis](m.md#t-manifoldhypothesis) · [Varianza explicada](v.md#t-varianzaexplicada) · [Dimensión (`d`)](d.md#t-dimensiond) · [Variedad (*manifold*)](v.md#t-variedadmanifold)

**Contenidos asociados:** Intuición geométrica: hipercubo y volumen del borde; Sparsity exponencial; Concentración de la medida; Distancia euclidiana pierde sentido; Hubness; Manifold hypothesis; Implicaciones prácticas para ML

**Fuentes de la clase 091:**

- Géron, **cap. 8** § *The Curse of Dimensionality* y § *Main Approaches for Dimensionality Reduction*.
- Bellman, R. (1961). *Adaptive Control Processes: A Guided Tour* — origen del término.
- Beyer, K. et al. (1999). *When Is "Nearest Neighbor" Meaningful?* — paper clásico sobre concentración de distancias.
- Radovanović, M. (2010). *Hubs in space: Popular nearest neighbors in high-dimensional data* — fenómeno de hubness.
- [scikit-learn — Manifold learning](https://scikit-learn.org/1.8/modules/manifold.html)

<a id="t-direccionaldir"></a>

## Direccional (DIR)

Un cambio con sentido conocido no debe mover la salida al revés.

Verifica que ante un cambio con efecto conocido la salida no se mueva en sentido contrario. Modificás una variable en una dirección y comparás las dos predicciones del mismo modelo, sin necesitar etiquetas. Usala cuando el conocimiento del dominio impone una tendencia clara. Antes de declarar un error, confirmá que la relación sea realmente monótona, porque algunas tienen forma de U o dependen del resto de las variables.

**Ejemplo:** Con lo demás igual, subir el ingreso no debería bajar el puntaje de crédito.

**Clases:** [Clase 207 — Testing de modelos: invariance + behavioral tests](../../classes/parte-4-mlops/207-testing-de-modelos-invariance-behavioral-tests/README.md)

**Términos asociados:** [MFT](m.md#t-mft) · [Invarianza (INV)](i.md#t-invarianzainv) · [Tasa de falla](t.md#t-tasadefalla) · [PDP / ICE](p.md#t-pdpice)

**Contenidos asociados:** Accuracy ≠ corrección — los 3 tipos de test; Invariance tests; Directional tests; MFT (Minimum Functionality); Slice-based testing; Integración con CI

**Fuentes de la clase 207:**

- Ribeiro, M. et al. *Beyond Accuracy: Behavioral Testing of NLP Models with CheckList* (ACL 2020) — el paper que estableció el vocabulario.
- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 9** — *Continual Learning and Test in Production*.
- [Deepchecks docs](https://docs.deepchecks.com/) — suites para tabular/vision/NLP.
- [CheckList GitHub](https://github.com/marcotcr/checklist) — framework de Ribeiro.
- [promptfoo](https://www.promptfoo.dev/) / [LangSmith](https://www.langchain.com/langsmith) — equivalente para LLMs.

<a id="t-directoriodetrabajocwd"></a>

## Directorio de trabajo (cwd)

La carpeta desde la que está corriendo el programa.

Es el lugar desde el cual se interpretan las rutas relativas. Normalmente es la carpeta desde donde lanzaste el comando, no necesariamente donde está tu código; editores y notebooks pueden fijar otro. Cuando aparece un archivo no encontrado que sí existe, imprimí `Path.cwd()` antes de buscar otras causas. Evitá cambiarlo desde el programa si podés construir rutas explícitas. Revisarlo a tiempo ahorra mucha búsqueda.

**Ejemplo:** Ejecutás `python scripts/carga.py` desde la raíz: el directorio de trabajo es la raíz, no `scripts`.

**Cuidado:** Confundirlo con la carpeta que contiene el script.

**Clases:** [Clase 011 — pathlib, lectura y escritura de archivos](../../classes/parte-0-prerrequisitos/011-pathlib-lectura-y-escritura-de-archivos/README.md)

**Términos asociados:** [Ruta relativa](r.md#t-rutarelativa) · [`Path.cwd()` vs `Path(__file__).parent`](p.md#t-pathcwdvspathfileparent) · [Terminal](t.md#t-terminal)

**Contenidos asociados:** `Path` vs strings; Operador `/` para componer; `read_text` / `write_text` / `read_bytes`; `glob` y `rglob`; `mkdir(parents=True, exist_ok=True)`; `Path(__file__).parent` y `resolve()`

**Fuentes de la clase 011:**

- [`pathlib` docs](https://docs.python.org/3.12/library/pathlib.html)
- [PEP 428 — Object-oriented filesystem paths](https://peps.python.org/pep-0428/)
- [Apache Arrow / Parquet](https://arrow.apache.org/docs/python/parquet.html)

<a id="t-discriminacion"></a>

## Discriminación

Capacidad de poner a los positivos por encima de los negativos (AUC).

Es la capacidad del modelo de distinguir positivos de negativos, dándoles puntajes más altos a los primeros. Suele medirse con AUC. Es lo que importa cuando solo necesitás ordenar o priorizar casos. Difiere de la calibración: podés ordenar perfectamente con probabilidades muy desacertadas. Evaluá ambas cuando las usarás para decidir. En este contexto la palabra no se refiere al trato injusto hacia personas.

**Clases:** [Clase 076 — Calibración de probabilidades: Platt, isotonic, temperature scaling](../../classes/parte-1-machine-learning-clasico/076-calibracion-de-probabilidades-platt-isotonic/README.md)

**Términos asociados:** [AUC (Area Under the Curve)](a.md#t-aucareaunderthecurve) · [Calibrado](c.md#t-calibrado) · [Curva ROC](c.md#t-curvaroc) · [Brier](b.md#t-brier)

**Fuentes de la clase 076:**

- Platt (1999), *Probabilistic Outputs for Support Vector Machines*.
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML.
- Guo et al. (2017), *On Calibration of Modern Neural Networks*, ICML.
- [sklearn calibration docs](https://scikit-learn.org/1.8/modules/calibration.html).

<a id="t-discriminadord"></a>

## Discriminador `D`

Estima la probabilidad de que una muestra sea real.

Es la red de una GAN que estima la probabilidad de que una muestra sea real y no fabricada por el generador. Funciona como una función de pérdida aprendida que cambia durante el entrenamiento: aprende a distinguir y, con sus gradientes, guía al generador. Se entrena como un clasificador binario con ejemplos reales y generados. Al terminar, normalmente se descarta y se usa solo el generador.

**Cuidado:** Si se vuelve mucho más fuerte que el generador, los gradientes útiles pueden desaparecer o el entrenamiento desestabilizarse.

**Clases:** [Clase 158 — GANs: DCGAN, Progressive GAN, StyleGAN](../../classes/parte-2-deep-learning/158-gans-dcgan-progressive-gan-stylegan/README.md)

**Términos asociados:** [Generador `G`](g.md#t-generadorg) · [Entrenamiento alternado](e.md#t-entrenamientoalternado) · [Pérdida no saturante](p.md#t-perdidanosaturante)

**Fuentes de la clase 158:**

- Géron, **cap. 17** — *Generative Adversarial Networks*.
- Goodfellow et al. (2014), *Generative Adversarial Networks*, NeurIPS.
- Radford et al. (2015), *DCGAN*, ICLR.
- Karras et al. (2018), *Progressive Growing of GANs*, ICLR.
- Karras et al. (2019, 2020, 2021), *StyleGAN1/2/3*, NeurIPS/CVPR.
- Gulrajani et al. (2017), *WGAN-GP*, NeurIPS.

<a id="t-distanciaeuclidea"></a>

## Distancia euclídea

La línea recta entre dos puntos.

Es la longitud del segmento recto que une dos puntos del espacio original. Es la referencia habitual para decidir cercanía y la usan PCA, MDS clásico y muchos algoritmos. Su limitación aparece cuando los datos viven sobre una superficie curva: dos puntos pueden estar cerca en línea recta y muy lejos si hay que recorrer la superficie. En esos casos conviene considerar la distancia geodésica que aproxima Isomap.

**Ejemplo:** Dos puntos en vueltas consecutivas de un rollo suizo están cerca en línea recta, pero lejos siguiendo la hoja.

**Cuidado:** Depende de la escala de cada columna.

**Clases:** [Clase 094 — MDS, Isomap, t-SNE, UMAP, LDA](../../classes/parte-1-machine-learning-clasico/094-mds-isomap-t-sne-umap-lda/README.md)

**Términos asociados:** [Distancia geodésica](d.md#t-distanciageodesica) · [Distancia euclidiana](d.md#t-distanciaeuclidiana) · [Variedad (*manifold*)](v.md#t-variedadmanifold)

**Fuentes de la clase 094:**

- Géron, *Hands-On ML*, cap. 8 — "Other Dimensionality Reduction Techniques".
- McInnes, Healy & Melville (2018). *UMAP: Uniform Manifold Approximation and Projection*. arXiv:1802.03426.
- van der Maaten & Hinton (2008). *Visualizing Data using t-SNE*. JMLR.
- Documentación: <https://umap-learn.readthedocs.io/> · <https://scikit-learn.org/1.8/modules/manifold.html>

<a id="t-distanciaeuclidiana"></a>

## Distancia euclidiana

Raíz de la suma de las diferencias al cuadrado, columna por columna.

Es la distancia en línea recta entre dos filas vistas como puntos. Se calcula restando columna por columna, elevando al cuadrado, sumando y tomando la raíz. La usan kNN, K-Means y muchos otros métodos para decidir qué se parece a qué. Funciona bien cuando las columnas son numéricas, comparables y relevantes. Antes de usarla estandarizá, porque una columna en una escala grande puede dominar todo el resultado.

**Ejemplo:** Entre los puntos (0, 0) y (3, 4) la distancia es 5.

**Cuidado:** Pierde utilidad con muchas columnas irrelevantes y no tiene sentido natural con categorías codificadas como números arbitrarios.

**Clases:** [Clase 091 — La maldición de la dimensionalidad](../../classes/parte-1-machine-learning-clasico/091-maldicion-de-la-dimensionalidad/README.md)

**Términos asociados:** [Vecino más cercano](v.md#t-vecinomascercano) · [Feature scaling](f.md#t-featurescaling) · [Distancia euclidiana en alta dimensión](d.md#t-distanciaeuclidianaenaltadimension) · [Distancia euclídea](d.md#t-distanciaeuclidea)

**Contenidos asociados:** Intuición geométrica: hipercubo y volumen del borde; Sparsity exponencial; Concentración de la medida; Distancia euclidiana pierde sentido; Hubness; Manifold hypothesis; Implicaciones prácticas para ML

**Fuentes de la clase 091:**

- Géron, **cap. 8** § *The Curse of Dimensionality* y § *Main Approaches for Dimensionality Reduction*.
- Bellman, R. (1961). *Adaptive Control Processes: A Guided Tour* — origen del término.
- Beyer, K. et al. (1999). *When Is "Nearest Neighbor" Meaningful?* — paper clásico sobre concentración de distancias.
- Radovanović, M. (2010). *Hubs in space: Popular nearest neighbors in high-dimensional data* — fenómeno de hubness.
- [scikit-learn — Manifold learning](https://scikit-learn.org/1.8/modules/manifold.html)

<a id="t-distanciaeuclidianaenaltadimension"></a>

## Distancia euclidiana en alta dimensión

Pierde poder discriminativo porque acumula varianza por cada feature irrelevante. Alternativas: distancia coseno (escala-invariante), Mahalanobis (decorrela), o reducir antes con PCA.

La distancia euclidiana suma diferencias de todas las columnas, así que cuando hay muchas irrelevantes su ruido puede tapar a las que importan. Además las distancias se parecen cada vez más. Antes de usar métodos de vecinos, estandarizá, quitá columnas sin señal y considerá reducir dimensiones con PCA. Según el tipo de dato, la similitud coseno o la distancia de Mahalanobis pueden representar mejor la cercanía. Elegí comparando el desempeño en la tarea.

**Cuidado:** Cambiar de métrica no elimina por sí solo la maldición de la dimensionalidad.

**Clases:** [Clase 091 — La maldición de la dimensionalidad](../../classes/parte-1-machine-learning-clasico/091-maldicion-de-la-dimensionalidad/README.md)

**Términos asociados:** [Concentración de la medida](c.md#t-concentraciondelamedida) · [Distancia euclidiana](d.md#t-distanciaeuclidiana) · [Componente principal](c.md#t-componenteprincipal) · [Similitud coseno](s.md#t-similitudcoseno)

**Contenidos asociados:** Intuición geométrica: hipercubo y volumen del borde; Sparsity exponencial; Concentración de la medida; Distancia euclidiana pierde sentido; Hubness; Manifold hypothesis; Implicaciones prácticas para ML

**Fuentes de la clase 091:**

- Géron, **cap. 8** § *The Curse of Dimensionality* y § *Main Approaches for Dimensionality Reduction*.
- Bellman, R. (1961). *Adaptive Control Processes: A Guided Tour* — origen del término.
- Beyer, K. et al. (1999). *When Is "Nearest Neighbor" Meaningful?* — paper clásico sobre concentración de distancias.
- Radovanović, M. (2010). *Hubs in space: Popular nearest neighbors in high-dimensional data* — fenómeno de hubness.
- [scikit-learn — Manifold learning](https://scikit-learn.org/1.8/modules/manifold.html)

<a id="t-distanciageodesica"></a>

## Distancia geodésica

El camino más corto sin salirse de la superficie de datos.

Es la longitud del camino más corto entre dos puntos sin salirse de la superficie que forman los datos. Como esa superficie no se conoce, Isomap la aproxima conectando cada punto con sus vecinos y sumando las distancias a lo largo del camino más corto en ese grafo. Luego busca coordenadas que respeten esas distancias. Usala cuando la estructura sea curva y la línea recta confunda zonas lejanas.

**Cuidado:** Un solo enlace que salte entre dos partes de la superficie, por ruido o demasiados vecinos, distorsiona muchas distancias.

**Clases:** [Clase 094 — MDS, Isomap, t-SNE, UMAP, LDA](../../classes/parte-1-machine-learning-clasico/094-mds-isomap-t-sne-umap-lda/README.md)

**Términos asociados:** [Distancia euclídea](d.md#t-distanciaeuclidea) · [Vecinos](v.md#t-vecinos) · [Variedad (*manifold*)](v.md#t-variedadmanifold) · [Embedding](e.md#t-embedding)

**Fuentes de la clase 094:**

- Géron, *Hands-On ML*, cap. 8 — "Other Dimensionality Reduction Techniques".
- McInnes, Healy & Melville (2018). *UMAP: Uniform Manifold Approximation and Projection*. arXiv:1802.03426.
- van der Maaten & Hinton (2008). *Visualizing Data using t-SNE*. JMLR.
- Documentación: <https://umap-learn.readthedocs.io/> · <https://scikit-learn.org/1.8/modules/manifold.html>

<a id="t-distribucion"></a>

## Distribución

La regla que dice qué valores son más o menos probables.

Responde qué valores puede tomar una cantidad incierta y con qué probabilidad o densidad. Resumir datos solo con un promedio oculta si son simétricos, tienen colas largas o varios grupos; mirar la distribución lo revela. En la práctica la explorás con histogramas, boxplots o curvas de densidad, y la usás como modelo para simular o hacer inferencia. Cada familia teórica tiene parámetros que cambian su centro, dispersión y forma.

**Ejemplo:** Dos conjuntos de salarios con igual media pueden diferir mucho si uno tiene una cola larga hacia arriba.

**Cuidado:** La distribución teórica es un supuesto; que tus datos la sigan hay que comprobarlo, no darlo por hecho.

**Clases:** [Clase 021 — NumPy: aleatoriedad y semillas](../../classes/parte-0-prerrequisitos/021-numpy-aleatoriedad-y-semillas/README.md)

**Términos asociados:** [Histogram](h.md#t-histogram) · [Distribuciones continuas comunes](d.md#t-distribucionescontinuascomunes) · [Distribuciones discretas](d.md#t-distribucionesdiscretas) · [Muestra](m.md#t-muestra)

**Contenidos asociados:** `np.random.default_rng(seed)`; Distribuciones continuas: uniform, normal, exponential, gamma, beta; Distribuciones discretas: integers, binomial, poisson; `permutation` y `choice`; Reproducibilidad: por qué importa; Múltiples generadores independientes

**Fuentes de la clase 021:**

- [NumPy `random.Generator`](https://numpy.org/doc/2.4/reference/random/generator.html)
- [NEP 19 — Random number generator policy](https://numpy.org/neps/nep-0019-rng-policy.html)
- Press et al., *Numerical Recipes* 3e — cap. 7 *Random Numbers*.

<a id="t-distribucionescontinuascomunes"></a>

## Distribuciones continuas comunes

`uniform(lo, hi)`, `normal(μ, σ)`, `exponential(scale)`, `gamma(shape, scale)`, `beta(a, b)`. Cada una con parámetros que controlan ubicación y dispersión.

Cada distribución modela una forma distinta de incertidumbre sobre valores continuos. La uniforme reparte parejo en un intervalo; la normal concentra alrededor de una media; la exponencial describe tiempos de espera entre eventos; la gamma extiende esa idea a valores positivos asimétricos; la beta vive entre cero y uno y sirve para proporciones. Elegirla bien importa cuando simulás datos, definís priors o probás cómo se comporta un método bajo supuestos conocidos.

**Ejemplo:** Para simular una tasa de conversión incierta, una beta es natural porque nunca sale del intervalo entre cero y uno.

**Cuidado:** La exponencial y la gamma de NumPy se parametrizan con scale, que es la inversa de la tasa.

**Clases:** [Clase 021 — NumPy: aleatoriedad y semillas](../../classes/parte-0-prerrequisitos/021-numpy-aleatoriedad-y-semillas/README.md)

**Términos asociados:** [Distribución](d.md#t-distribucion) · [Distribuciones discretas](d.md#t-distribucionesdiscretas) · [PMF / PDF](p.md#t-pmfpdf) · [Prior](p.md#t-prior)

**Contenidos asociados:** `np.random.default_rng(seed)`; Distribuciones continuas: uniform, normal, exponential, gamma, beta; Distribuciones discretas: integers, binomial, poisson; `permutation` y `choice`; Reproducibilidad: por qué importa; Múltiples generadores independientes

**Fuentes de la clase 021:**

- [NumPy `random.Generator`](https://numpy.org/doc/2.4/reference/random/generator.html)
- [NEP 19 — Random number generator policy](https://numpy.org/neps/nep-0019-rng-policy.html)
- Press et al., *Numerical Recipes* 3e — cap. 7 *Random Numbers*.

<a id="t-distribucionesdiscretas"></a>

## Distribuciones discretas

`integers(lo, hi)` (uniforme discreto), `binomial(n, p)` (éxitos en n trials), `poisson(λ)` (eventos en intervalo).

Describen resultados que se cuentan en lugar de medirse. Con integers sorteás enteros equiprobables dentro de un rango; binomial cuenta cuántos éxitos hay en una cantidad fija de intentos independientes con igual probabilidad; Poisson cuenta eventos en un intervalo cuando ocurren de forma independiente a un ritmo medio constante. Sirven para simular clics, fallas, llegadas o índices aleatorios, y para razonar sobre la variabilidad esperable de un conteo.

**Ejemplo:** La cantidad de compras entre un número fijo de visitantes independientes se puede simular con una binomial.

**Cuidado:** El límite superior de integers queda excluido salvo que indiques endpoint igual a True.

**Clases:** [Clase 021 — NumPy: aleatoriedad y semillas](../../classes/parte-0-prerrequisitos/021-numpy-aleatoriedad-y-semillas/README.md)

**Términos asociados:** [Distribución](d.md#t-distribucion) · [Distribuciones continuas comunes](d.md#t-distribucionescontinuascomunes) · [PMF / PDF](p.md#t-pmfpdf) · [Variable aleatoria](v.md#t-variablealeatoria)

**Contenidos asociados:** `np.random.default_rng(seed)`; Distribuciones continuas: uniform, normal, exponential, gamma, beta; Distribuciones discretas: integers, binomial, poisson; `permutation` y `choice`; Reproducibilidad: por qué importa; Múltiples generadores independientes

**Fuentes de la clase 021:**

- [NumPy `random.Generator`](https://numpy.org/doc/2.4/reference/random/generator.html)
- [NEP 19 — Random number generator policy](https://numpy.org/neps/nep-0019-rng-policy.html)
- Press et al., *Numerical Recipes* 3e — cap. 7 *Random Numbers*.

<a id="t-divergencia"></a>

## Divergencia

La simulación del recorrido se rompió numéricamente.

Es una alarma del muestreador HMC. Al simular la trayectoria en pasos discretos, la energía debería conservarse aproximadamente; cuando el error se dispara, la trayectoria se rompió, normalmente en zonas de curvatura muy marcada como el cuello de un embudo. Esas regiones quedan submuestreadas, de modo que las conclusiones pueden estar sesgadas. Ante divergencias, reparametrizá, revisá los priors y probá subir target_accept. No las descartes como un aviso menor.

**Cuidado:** Tener cero divergencias tampoco garantiza un muestreo correcto: revisá R-hat, trazas y tamaño efectivo.

**Clases:** [Clase 193 — Stack bayesiano moderno: PyMC v5, NumPyro, ArviZ](../../classes/parte-3-estadistica-inferencial/193-pymc-v5-numpyro-arviz-stack-bayesiano/README.md)

**Términos asociados:** [HMC / NUTS](h.md#t-hmcnuts) · [Embudo](e.md#t-embudo) · [No centrada](n.md#t-nocentrada) · [R-hat](r.md#t-rhat)

**Fuentes de la clase 193:**

- Salvatier, Wiecki & Fonnesbeck (2016), *PyMC3* — original paper.
- Phan, Pradhan & Jankowiak (2019), *NumPyro*.
- Vehtari et al. (2017), *Practical Bayesian model evaluation using leave-one-out cross-validation and WAIC*.
- McElreath (2020), *Statistical Rethinking* — best book intro bayesiano.

<a id="t-diversidad"></a>

## Diversidad

Que los modelos no se equivoquen en las mismas filas.

En un ensamble, diversidad significa que los modelos no fallan en las mismas filas. Es lo que hace útil combinarlos: si todos cometen el mismo error, el promedio lo repite. Podés generarla usando algoritmos distintos, muestras distintas de filas, subconjuntos de columnas o aleatoriedad en los cortes. Al diseñar un ensamble, no mires solo la precisión individual; revisá también cuán parecidas son sus predicciones o sus errores en validación.

**Cuidado:** Más diversidad no ayuda si se logra empeorando mucho a cada modelo.

**Clases:** [Clase 083 — Voting classifiers: hard y soft](../../classes/parte-1-machine-learning-clasico/083-voting-classifiers-hard-soft/README.md)

**Términos asociados:** [Correlación `ρ`](c.md#t-correlacion) · [Ensemble](e.md#t-ensemble) · [`max_features`](m.md#t-maxfeatures) · [Bagging](b.md#t-bagging)

**Fuentes de la clase 083:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3ª ed.), cap. 7 — sección "Voting Classifiers".
- scikit-learn — [`VotingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.VotingClassifier.html).
- scikit-learn — [Ensemble methods: voting classifier](https://scikit-learn.org/1.8/modules/ensemble.html#voting-classifier).

<a id="t-documento"></a>

## Documento

Un registro con forma de diccionario, que puede anidar listas y diccionarios.

Es un registro con estructura de diccionario: pares de campo y valor, donde un valor puede ser otro diccionario o una lista. Permite representar en una sola pieza algo que en tablas requeriría varias uniones. En MongoDB cada uno tiene un identificador y puede diferir de sus vecinos en los campos que trae. Al consultarlo, accedés a lo anidado con notación de punto. Diseñalo pensando en cómo lo vas a leer.

**Ejemplo:** `{"cliente": "Ana", "direccion": {"ciudad": "Talca"}, "pedidos": []}`

**Cuidado:** Antes de acceder a un campo, considerá que puede no existir; usá `get` en Python.

**Clases:** [Clase 046 — NoSQL: MongoDB con pymongo](../../classes/parte-0-prerrequisitos/046-nosql-mongodb-con-pymongo/README.md)

**Términos asociados:** [Documento (`dict` BSON)](d.md#t-documentodictbson) · [Colección](c.md#t-coleccion) · [`_id`](i.md#t-id) · [JSON](j.md#t-json)

**Contenidos asociados:** SQL vs NoSQL — cuándo cada uno; Modelo documento: collections + docs JSON; pymongo: connect, insert_one, find, update_one; Operadores de query: $gt/$lt/$in/$regex; Aggregation pipeline; Cuándo NO usar Mongo

**Fuentes de la clase 046:**

- [pymongo docs](https://pymongo.readthedocs.io/)
- [MongoDB query operators](https://www.mongodb.com/docs/manual/reference/operator/query/)
- [mongomock](https://github.com/mongomock/mongomock)
- Bradshaw, *MongoDB: The Definitive Guide* 3e, cap. 1.

<a id="t-documentodictbson"></a>

## Documento (`dict` BSON)

Unidad de almacenamiento. JSON con tipos extra (Date, ObjectId, Decimal128). Puede contener arrays y sub-documentos anidados.

Es la unidad que se guarda en MongoDB. Desde Python la escribís como un diccionario y el driver la convierte a BSON, un formato binario parecido a JSON con tipos adicionales como fechas, identificadores y decimales exactos. Puede anidar subdocumentos y listas, lo que permite leer de una vez datos que van juntos. Usá anidamiento para lo que pertenece a la entidad y referencias para lo que crece sin límite o se comparte.

**Ejemplo:** `{"nombre": "silla", "creado": datetime.now(timezone.utc), "stock": {"central": 3}}`

**Cuidado:** Hay un tamaño máximo por documento, así que no acumules listas indefinidas.

**Clases:** [Clase 046 — NoSQL: MongoDB con pymongo](../../classes/parte-0-prerrequisitos/046-nosql-mongodb-con-pymongo/README.md)

**Términos asociados:** [Documento](d.md#t-documento) · [`_id`](i.md#t-id) · [Collection](c.md#t-collection) · [NoSQL documento](n.md#t-nosqldocumento)

**Contenidos asociados:** SQL vs NoSQL — cuándo cada uno; Modelo documento: collections + docs JSON; pymongo: connect, insert_one, find, update_one; Operadores de query: $gt/$lt/$in/$regex; Aggregation pipeline; Cuándo NO usar Mongo

**Fuentes de la clase 046:**

- [pymongo docs](https://pymongo.readthedocs.io/)
- [MongoDB query operators](https://www.mongodb.com/docs/manual/reference/operator/query/)
- [mongomock](https://github.com/mongomock/mongomock)
- Bradshaw, *MongoDB: The Definitive Guide* 3e, cap. 1.

<a id="t-domdocumentobjectmodel"></a>

## DOM (Document Object Model)

Representación en árbol del HTML. Cada tag es un nodo; tiene padre, hermanos, hijos. BeautifulSoup navega este árbol con `.parent`, `.next_sibling`, `.find_all`, etc.

Es la representación de un documento como árbol de nodos: cada etiqueta cuelga de otra y puede tener hijos, hermanos, atributos y texto. Esa estructura permite localizar datos por su posición y relaciones, por ejemplo la celda junto a un encabezado. El navegador la construye y JavaScript puede modificarla; BeautifulSoup arma un árbol propio solo con el HTML que le das. Por eso lo que ves en el inspector puede no coincidir con lo descargado.

**Ejemplo:** `soup.select_one("h2").parent` sube al contenedor del título.

**Cuidado:** Entre hermanos puede haber nodos de texto en blanco.

**Clases:** [Clase 048 — Web scraping con BeautifulSoup](../../classes/parte-0-prerrequisitos/048-web-scraping-con-beautifulsoup/README.md)

**Términos asociados:** [HTML](h.md#t-html) · [Parser](p.md#t-parser) · [BeautifulSoup](b.md#t-beautifulsoup) · [JS rendering](j.md#t-jsrendering)

**Contenidos asociados:** HTTP → HTML → parser tree; BeautifulSoup: find vs select; Extracción de texto y atributos; Páginas dinámicas (JS) — `requests` no las renderiza; robots.txt — qué dice y por qué respetar; Ética: ToS, rate limiting, datos personales

**Fuentes de la clase 048:**

- Mitchell, *Web Scraping with Python* 2e, caps. 1-3.
- [BeautifulSoup docs](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [quotes.toscrape.com](https://quotes.toscrape.com/) (sitio para practicar)
- [Google — robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

<a id="t-donantes"></a>

## Donantes

Unidades sin intervención que sirven de materia prima.

Son la materia prima del control sintético: unidades parecidas a la tratada que no recibieron la intervención. El optimizador les asigna pesos para que su mezcla copie el pasado de la unidad tratada. Elegirlos bien es clave, porque deben tener un comportamiento comparable y no haber sufrido la política ni un shock propio durante el período. Además, su cantidad limita la inferencia: con pocos donantes, la prueba de placebos no puede producir un p-valor muy chico aunque el efecto sea claro.

**Ejemplo:** Con 8 donantes y la tratada, el menor p de permutación posible es 1/9.

**Cuidado:** Sacá del grupo a los donantes afectados directa o indirectamente por la intervención.

**Clases:** [Clase 191 — Synthetic Control Method dedicado (pysyncon, SparseSC)](../../classes/parte-3-estadistica-inferencial/191-synthetic-control-method-pysyncon/README.md)

**Términos asociados:** [Control sintético](c.md#t-controlsintetico) · [Unidad tratada](u.md#t-unidadtratada) · [Placebo](p.md#t-placebo) · [Combinación convexa](c.md#t-combinacionconvexa)

**Fuentes de la clase 191:**

- Abadie, Diamond & Hainmueller (2010), *Synthetic Control Methods for Comparative Case Studies*, JASA.
- Doudchenko & Imbens (2016), *Balancing, Regression, Difference-in-Differences and Synthetic Control Methods*.
- Arkhangelsky et al. (2021), *Synthetic Difference-in-Differences*, AER.
- [pysyncon](https://github.com/sdfordham/pysyncon).
- [SparseSC (Microsoft)](https://github.com/microsoft/SparseSC).
- Google CausalImpact (R / Python ports).

<a id="t-dpia"></a>

## DPIA

Evaluación previa de riesgos para las personas.

La evaluación de impacto en protección de datos analiza, antes de empezar, qué riesgos puede causar un tratamiento a las personas y cómo reducirlos. El GDPR la exige cuando es probable un riesgo alto, como en ciertos usos de perfiles automatizados o datos sensibles a gran escala. Describe finalidad, necesidad, riesgos y medidas, y conviene revisarla cuando cambia el sistema.

**Ejemplo:** Evaluar un sistema que ordena candidatos a un empleo antes de construirlo.

**Cuidado:** No es un trámite posterior ni un certificado de cumplimiento.

**Clases:** [Clase 227 — GDPR y AI Act (EU)](../../classes/parte-7-etica-fairness-privacidad/227-gdpr-y-ai-act-eu/README.md)

**Términos asociados:** [Dato personal](d.md#t-datopersonal) · [Base legal](b.md#t-baselegal) · [Responsable](r.md#t-responsable)

**Contenidos asociados:** Bases legales (Art. 6) y categorías especiales (Art. 9) GDPR; Derechos del titular (acceso, supresión, portabilidad, Art. 22); DPIA (Art. 35) — Data Protection Impact Assessment; AI Act: pirámide de riesgo; Sistemas de alto riesgo (Anexo III); GPAI y modelos fundacionales

**Fuentes de la clase 227:**

- [Reglamento UE 2016/679 (GDPR) — texto consolidado en EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679/oj).
- [Reglamento UE 2024/1689 (AI Act) — texto consolidado en EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj).
- [European Data Protection Board — guidelines y decisiones](https://www.edpb.europa.eu/).
- [Council of Europe Framework Convention on AI (2024)](https://www.coe.int/en/web/artificial-intelligence/the-framework-convention-on-artificial-intelligence) — primer tratado internacional vinculante sobre IA.
- Wachter, S., Mittelstadt, B., Floridi, L. *Why a Right to Explanation of Automated Decision-Making Does Not Exist in the General Data Protection Regulation* (IDPL, 2017). <https://academic.oup.com/idpl/article/7/2/76/3860948>.
- Mitchell, M. et al. *Model Cards for Model Reporting* (FAT* 2019) — base de la model card que implementamos.

<a id="t-dpo"></a>

## DPO

Entrenar con pares «preferida» y «rechazada».

Direct Preference Optimization alinea un modelo usando pares de respuestas a un mismo prompt, una preferida y otra rechazada. En lugar de entrenar un modelo de recompensa y luego hacer refuerzo, ajusta directamente la política para dar más probabilidad a la preferida, sin alejarse demasiado de un modelo de referencia. Es más simple que RLHF clásico. Conviene aplicarlo sobre un modelo que ya pasó por SFT.

**Cuidado:** Aprende los sesgos de las preferencias, como favorecer respuestas largas.

**Clases:** [Clase 148 — LLMs aplicados: fine-tuning, prompting (+ LoRA / QLoRA, DPO, vLLM)](../../classes/parte-2-deep-learning/148-llms-aplicados-fine-tuning-prompting/README.md)

**Términos asociados:** [Preferencia](p.md#t-preferencia) · [Modelo de referencia](m.md#t-modelodereferencia) · [`β`](simbolos.md#t-`β`) · [SFT](s.md#t-sft) · [Reward model](r.md#t-rewardmodel)

**Fuentes de la clase 148:**

- Hu et al. (2021), *LoRA: Low-Rank Adaptation of Large Language Models*, ICLR.
- Dettmers et al. (2023), *QLoRA: Efficient Finetuning of Quantized LLMs*, NeurIPS.
- Rafailov et al. (2023), *Direct Preference Optimization*, NeurIPS.
- Kwon et al. (2023), *Efficient Memory Management for LLM Serving with PagedAttention*, SOSP.
- [PEFT docs](https://huggingface.co/docs/peft), [TRL docs](https://huggingface.co/docs/trl), [vLLM docs](https://docs.vllm.ai/).

<a id="t-drift"></a>

## Drift

Cambio, con el tiempo, en los datos o en la relación entre `X` e `y`.

Describe que el mundo cambia mientras el modelo sigue igual. Puede moverse la distribución de las entradas, o puede cambiar la relación entre ellas y la respuesta. El efecto posible es que predicciones antes buenas se degraden. Se vigila comparando distribuciones recientes con las de referencia y midiendo desempeño cuando llegan las etiquetas reales. Ante una señal, primero descartá errores de datos y después evaluá reentrenar o rediseñar.

**Ejemplo:** Un modelo de demanda entrenado antes de un cambio fuerte en los hábitos de compra.

**Cuidado:** Un cambio en las entradas no siempre empeora el modelo, y un cambio de relación puede no verse en ellas.

**Clases:** [Clase 050 — Panorama del ML: tipos, batch vs online, instance vs model-based](../../classes/parte-1-machine-learning-clasico/050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md)

**Términos asociados:** [Concept drift](c.md#t-conceptdrift) · [Batch learning (offline)](b.md#t-batchlearningoffline) · [Deployment](d.md#t-deployment)

**Contenidos asociados:** Qué es ML (Samuel 1959, Mitchell 1997); Aprendizaje supervisado; Aprendizaje no supervisado; Semi-supervisado y auto-supervisado; Aprendizaje por refuerzo; Batch vs online learning; Instance-based vs model-based

**Fuentes de la clase 050:**

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed., O'Reilly, 2022), **cap. 1** — *The Machine Learning Landscape*.
- [scikit-learn User Guide — Supervised learning](https://scikit-learn.org/1.8/supervised_learning.html)
- [scikit-learn User Guide — Unsupervised learning](https://scikit-learn.org/1.8/unsupervised_learning.html)
- [scikit-learn — Scaling strategies (out-of-core)](https://scikit-learn.org/1.8/computing/scaling_strategies.html) — base teórica de `partial_fit`.
- Mitchell, T. *Machine Learning* (McGraw-Hill, 1997) — definición clásica de aprendizaje (T, P, E).
- [Distill — *A visual exploration of Gaussian Processes*](https://distill.pub/2019/visual-exploration-gaussian-processes/) — bonus para entender model-based no paramétrico.

<a id="t-driver"></a>

## Driver

Código que permite a Python hablar con una base concreta.

Es la pieza que traduce las llamadas de Python al protocolo que entiende una base específica. Sin él, tu código no puede conectarse. SQLite se usa con el módulo `sqlite3` incluido; otras bases requieren instalar el suyo. Muchos siguen una interfaz común, la DB-API, con conexiones y cursores, así que el estilo se repite. Cuando una conexión falla al importar o al interpretar la URL, revisá que el driver correcto esté instalado en tu entorno.

**Ejemplo:** `sqlite3` para SQLite y `psycopg` para PostgreSQL.

**Cuidado:** El estilo de los marcadores de parámetros cambia entre drivers.

**Clases:** [Clase 045 — SQL desde Python: sqlite3, SQLAlchemy, DuckDB](../../classes/parte-0-prerrequisitos/045-sql-desde-python-sqlite3-sqlalchemy-duckdb/README.md)

**Términos asociados:** [Conexión](c.md#t-conexion) · [Cursor](c.md#t-cursor) · [SQLAlchemy](s.md#t-sqlalchemy) · [`sqlite3` (stdlib)](s.md#t-sqlite3stdlib)

**Contenidos asociados:** `sqlite3` stdlib: connect, cursor, fetchall; Placeholders `?` y `:nombre`; SQLAlchemy `create_engine('postgresql://...')`; `pd.read_sql` y `df.to_sql`; DuckDB: SQL sobre DataFrames y archivos; Cuándo cada uno

**Fuentes de la clase 045:**

- [Python `sqlite3` docs](https://docs.python.org/3.12/library/sqlite3.html)
- [SQLAlchemy tutorial](https://docs.sqlalchemy.org/en/20/tutorial/)
- [DuckDB Python API](https://duckdb.org/docs/api/python/overview)
- [OWASP — SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

<a id="t-dropout"></a>

## Dropout

Apagar activaciones al azar durante el entrenamiento.

Reduce el sobreajuste impidiendo que la red dependa demasiado de unas pocas activaciones. Durante el entrenamiento apaga al azar una fracción de ellas en cada pasada y reescala las restantes para mantener la magnitud esperada. En inferencia se usa la red completa. Es útil sobre todo en capas densas cuando hay brecha entre entrenamiento y validación. La probabilidad de apagado es un hiperparámetro que conviene validar.

**Cuidado:** Si queda activo al predecir, las respuestas cambian entre ejecuciones; eso solo se hace a propósito, como en MC Dropout.

**Clases:** [Clase 116 — Regularización: L1/L2, dropout, max-norm, MC dropout (+ Stochastic Depth, DropPath)](../../classes/parte-2-deep-learning/116-regularizacion-l1-l2-dropout-max-norm-mc-dropout/README.md)

**Términos asociados:** [Regularización](r.md#t-regularizacion) · [Modo entrenamiento](m.md#t-modoentrenamiento) · [Incertidumbre](i.md#t-incertidumbre) · [Stochastic Depth](s.md#t-stochasticdepth)

**Fuentes de la clase 116:**

- Géron, **cap. 11** — *Regularization Using Dropout*.
- Srivastava et al. (2014), *Dropout*, JMLR.
- Gal & Ghahramani (2016), *Dropout as a Bayesian Approximation*, ICML — MC dropout.
- Huang et al. (2016), *Deep Networks with Stochastic Depth*, ECCV.
- Fan et al. (2020), *Reducing Transformer Depth on Demand with Structured Dropout (LayerDrop)*.
- [Keras — capas de regularización](https://keras.io/api/layers/regularization_layers/).

<a id="t-droppath"></a>

## DropPath

La misma operación, nombre habitual en Transformers.

Es el nombre con el que suele aparecer Stochastic Depth en Transformers y bibliotecas como timm. Durante el entrenamiento anula al azar la salida de una rama residual, como la de atención o la de la red feed-forward, y deja pasar la entrada por el atajo. En implementaciones habituales la decisión es por ejemplo y se aplica una máscara con reescalado. En inferencia no descarta nada. Sirve contra el sobreajuste en modelos profundos.

**Cuidado:** Aplicado con máscara por ejemplo, la rama se calcula igual y no ahorra tiempo.

**Clases:** [Clase 117 — Regularización moderna: Stochastic Depth, DropPath, LayerDrop](../../classes/parte-2-deep-learning/117-stochastic-depth-droppath-layerdrop/README.md)

**Términos asociados:** [Stochastic Depth](s.md#t-stochasticdepth) · [`p`](p.md#t-p) · [LayerDrop](l.md#t-layerdrop) · [FFN](f.md#t-ffn)

**Fuentes de la clase 117:**

- Huang et al. (2016), *Deep Networks with Stochastic Depth*, ECCV.
- Fan et al. (2020), *Reducing Transformer Depth on Demand with Structured Dropout (LayerDrop)*, ICLR.
- Touvron et al. (2021), *DeiT* — stochastic depth en ViT.
- [timm DropPath](https://timm.fast.ai/).

<a id="t-dtype"></a>

## `dtype`

Tipo de elemento del array: `int8/16/32/64`, `uint8` (imágenes RGB), `float32/64`, `bool`, `complex64/128`. Determina memoria por elemento (`itemsize`) y precisión/rango.

Indica cómo interpretar los bytes de cada elemento y cuántos ocupa. De él dependen el rango de enteros representables, la precisión decimal y la memoria total. NumPy lo infiere al crear el array, pero podés fijarlo o convertir con `astype`. Elegí uno suficiente para tus valores y reducí solo si la memoria importa. Los enteros de tamaño fijo pueden dar la vuelta al desbordarse sin una excepción.

**Ejemplo:** Un array `uint8` guarda valores de 0 a 255, común en píxeles.

**Cuidado:** Asignar un decimal a un array entero recorta la parte fraccionaria.

**Clases:** [Clase 014 — NumPy: tipos, creación, atributos](../../classes/parte-0-prerrequisitos/014-numpy-tipos-creacion-atributos/README.md) · [Clase 015 — NumPy: ufuncs y vectorización](../../classes/parte-0-prerrequisitos/015-numpy-ufuncs-y-vectorizacion/README.md) · [Clase 022 — Pandas: Series y DataFrame](../../classes/parte-0-prerrequisitos/022-pandas-series-y-dataframe/README.md) · [Clase 118 — TensorFlow: tensores, variables, operaciones](../../classes/parte-2-deep-learning/118-tensorflow-tensores-variables-operaciones/README.md)

**Términos asociados:** [`ndarray`](n.md#t-ndarray) · [Byte](b.md#t-byte) · [Promoción de tipo](p.md#t-promociondetipo) · [`inf` / `nan`](i.md#t-infnan)

**Contenidos asociados:** `ndarray`: memoria contigua + dtype fijo; Creación: `array`, `zeros`, `arange`, `linspace`; `dtype`: int8/16/32/64, float32/64, bool; Atributos: shape, dtype, ndim, size, nbytes; `astype` y promoción de tipos; `random` moderno: `default_rng(seed)`

**Fuentes de la clase 014:**

- VanderPlas, **cap. 2**, §§ 2.1–2.2 *Understanding Data Types* + *The Basics of NumPy Arrays*.
- [NumPy user guide — Array creation](https://numpy.org/doc/2.4/user/basics.creation.html)
- [NumPy dtypes](https://numpy.org/doc/2.4/reference/arrays.dtypes.html)
- [`Generator` random API](https://numpy.org/doc/2.4/reference/random/generator.html)

<a id="t-dtypestringnullable"></a>

## dtype `'string'` (nullable)

Dtype nullable para texto: usa `pd.NA`. En pandas 3 el texto se infiere por defecto como `str`, que marca faltantes con `NaN`.

Es un tipo dedicado a texto que marca los faltantes con pd.NA y deja claro que la columna no mezcla otros objetos, como sí permite object. Los métodos de texto devuelven además tipos nullable coherentes. Se solicita con astype o convert_dtypes. En pandas 3 la inferencia por defecto produce el tipo str, parecido en uso pero que representa los faltantes con NaN.

**Ejemplo:** Convertir una columna de códigos postales a string para conservarlos como texto.

**Cuidado:** El tipo string con pd.NA y el str por defecto de pandas 3 no se comportan igual ante faltantes.

**Clases:** [Clase 030 — Pandas: operaciones vectorizadas sobre strings](../../classes/parte-0-prerrequisitos/030-pandas-operaciones-vectorizadas-sobre-strings/README.md)

**Términos asociados:** [`pd.NA`](p.md#t-pdna) · [`dtype` en pandas](d.md#t-dtypeenpandas) · [Accessor `.str`](a.md#t-accessorstr)

**Contenidos asociados:** Accessor `.str`; Casos típicos: lower, strip, replace, contains; Regex con `.str.extract` y grupos nombrados; `.str.split(expand=True)` → DataFrame; `dtype='string'` (nullable) vs object; `Categorical` para baja cardinalidad

**Fuentes de la clase 030:**

- VanderPlas, **cap. 3** § 3.11.
- [pandas Text data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/text.html)
- [pandas Categorical](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/categorical.html)
- [Python `re` HOWTO](https://docs.python.org/3.12/howto/regex.html)

<a id="t-dtypeenpandas"></a>

## `dtype` en pandas

Cada columna tiene su dtype. Tipos clásicos: `int64`, `float64`, `bool`, `str` (texto; default desde pandas 3), `object` (mixto). Modernos (NA-aware): `Int64`, `Float64`, `boolean`, `string`, `category`.

El dtype define cómo se guarda cada columna y qué operaciones tienen sentido. Importa para la memoria, la velocidad y la corrección: un número leído como texto no se suma bien y una fecha como cadena no permite agrupar por mes. Revisá df.dtypes al cargar datos y convertí con astype, to_numeric o to_datetime. Los tipos nullable permiten enteros o booleanos con faltantes sin transformar la columna a decimal.

**Ejemplo:** Una columna de enteros clásica con un dato faltante pasa a float64; con el dtype Int64 sigue siendo entera.

**Cuidado:** Int64 con mayúscula e int64 con minúscula son tipos distintos, y object suele esconder mezclas no deseadas.

**Clases:** [Clase 022 — Pandas: Series y DataFrame](../../classes/parte-0-prerrequisitos/022-pandas-series-y-dataframe/README.md)

**Términos asociados:** [`dtype`](d.md#t-dtype) · [`pd.NA`](p.md#t-pdna) · [`Categorical`](c.md#t-categorical) · [dtype `'string'` (nullable)](d.md#t-dtypestringnullable)

**Contenidos asociados:** Series = ndarray + index; DataFrame = dict de Series alineadas; Construcción desde 5 fuentes; `.loc` vs `.iloc` vs `[]`; Index labels vs posición; `info` y `describe` como first-look

**Fuentes de la clase 022:**

- VanderPlas, **cap. 3** §§ 3.1, 3.2.
- [pandas user guide — DataFrame](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/dsintro.html)
- [Palmer Penguins](https://github.com/allisonhorst/palmerpenguins)
- [Polars user guide](https://docs.pola.rs/)

<a id="t-dualencoder"></a>

## Dual encoder

Un codificador de imágenes y otro de texto, separados.

Es una arquitectura con dos redes separadas, una para imágenes y otra para texto, que proyectan a un mismo espacio. Como cada una procesa su entrada sin ver la otra, podés calcular y guardar una vez los embeddings de una colección y, al llegar una consulta, solo codificarla y comparar. Eso la hace eficiente para búsqueda a gran escala. CLIP sigue este diseño.

**Cuidado:** Al no haber interacción entre las entradas durante la codificación, puede perder relaciones finas, como quién hace qué.

**Clases:** [Clase 146 — CLIP, SigLIP: multimodal embeddings (visión + texto)](../../classes/parte-2-deep-learning/146-clip-siglip-multimodal-embeddings/README.md)

**Términos asociados:** [Embedding multimodal](e.md#t-embeddingmultimodal) · [Aprendizaje contrastivo](a.md#t-aprendizajecontrastivo) · [Cosine similarity](c.md#t-cosinesimilarity) · [Encoder de imagen](e.md#t-encoderdeimagen)

**Fuentes de la clase 146:**

- Radford et al. (2021), *CLIP*, ICML.
- Zhai et al. (2023), *Sigmoid Loss for Language Image Pre-Training (SigLIP)*, ICCV.
- [OpenCLIP](https://github.com/mlfoundations/open_clip).
- [LAION-5B](https://laion.ai/) — dataset abierto.

<a id="t-duckdb"></a>

## DuckDB

Una base de datos SQL que corre dentro de tu programa.

Es un motor SQL analítico embebido: se instala como librería y corre en el mismo proceso, sin servidor que administrar. Puede consultar archivos Parquet y CSV directamente y también DataFrames en memoria. Su ejecución columnar lo hace apropiado para agregaciones y uniones sobre volúmenes medianos o grandes en una sola máquina. No está pensado como base transaccional con muchos escritores concurrentes.

**Ejemplo:** Hacer un GROUP BY directamente sobre un archivo Parquet desde un script de Python.

**Cuidado:** Que no tenga servidor no significa que no persista: puede trabajar en memoria o sobre un archivo.

**Clases:** [Clase 034 — Parquet, Arrow, PyArrow, DuckDB](../../classes/parte-0-prerrequisitos/034-parquet-arrow-pyarrow-duckdb/README.md) · [Clase 043 — SQL fundamental: SELECT, WHERE, JOIN, GROUP BY, HAVING](../../classes/parte-0-prerrequisitos/043-sql-fundamental-select-where-join-group-by-having/README.md) · [Clase 045 — SQL desde Python: sqlite3, SQLAlchemy, DuckDB](../../classes/parte-0-prerrequisitos/045-sql-desde-python-sqlite3-sqlalchemy-duckdb/README.md)

**Términos asociados:** [SQL (Structured Query Language)](s.md#t-sqlstructuredquerylanguage) · [`sqlite3` (stdlib)](s.md#t-sqlite3stdlib) · [OLAP](o.md#t-olap) · [Parquet](p.md#t-parquet)

**Fuentes de la clase 034:**

- [Apache Arrow project](https://arrow.apache.org/)
- [Apache Parquet docs](https://parquet.apache.org/)
- [DuckDB docs](https://duckdb.org/docs/)
- McKinney (2017 blog), *Apache Arrow and the "10 Things I Hate About pandas"*.
