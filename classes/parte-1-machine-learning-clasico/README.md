# Parte 1 — Machine Learning Clásico

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏮️ Parte anterior](../parte-0-prerrequisitos/README.md) · [⏭️ Parte siguiente](../parte-2-deep-learning/README.md)

**50 clases** · ~11 semanas · ✅ Contenido completo

**Fuente principal:** **Géron** ([*Hands-On Machine Learning*, 3ª ed.](https://www.oreilly.com/library/view/hands-on-machine-learning/9781098125967/)) — estructura completa de los capítulos 1–9. Para boosting moderno (clase 088): docs oficiales de XGBoost / LightGBM / CatBoost.

Cada clase tiene su `README.md` con objetivo, resultados de aprendizaje verificables, dataset recomendado, 5 ejercicios y homework con criterio de aceptación. Todas las 50 clases incluyen las tres secciones del patrón pedagógico v2.2.0:

- **📖 Definiciones y características** — términos técnicos con explicación y características clave.
- **⚠️ Errores comunes** — tabla de síntomas/mensajes con causa y solución concretas.
- **❓ Preguntas frecuentes** — FAQs auténticas que aparecen al estudiar cada tema.

**📌 Cobertura moderna (audit 2026) — 7 clases dedicadas:**

Todos los temas modernos antes vivían como "complementos" dentro de clases originales; con la expansión 2026 cada uno es su clase propia con patrón completo + ejercicios + homework:

- Clase **053** → Validación temporal: TimeSeriesSplit, walk-forward, blocking.
- Clase **055** → Feature Engineering avanzado: target encoding (CV) + MICE imputation.
- Clase **058** → Optuna y HPO bayesiano dedicado (TPE, Hyperband, multi-objective).
- Clase **060** → Model Cards y Responsible ML (Mitchell 2018, EU AI Act, NIST AI RMF).
- Clase **064** → Class imbalance: SMOTE, ADASYN, class_weight, threshold tuning (PR-AUC, MCC).
- Clase **076** → Calibración de probabilidades (Platt, isotonic, temperature scaling, ECE, Brier).
- Clase **087** → SHAP en profundidad (TreeExplainer, KernelExplainer, DeepExplainer).

---

## 🎯 ¿De qué trata esta parte?

El **70 % del trabajo real de un data scientist** ocurre acá: regresión, clasificación, árboles, ensembles, reducción de dimensionalidad y clustering — sobre datos tabulares, con scikit-learn. Es la parte que más empleabilidad da, porque la mayoría de los problemas de negocio se resuelven con un Random Forest o un XGBoost bien evaluado, **no** con una red neuronal.

El recorrido sigue *Hands-On ML* de Géron: arranca con un proyecto end-to-end (CRISP-DM) que atraviesa todo el ciclo (exploración → preparación → modelo → evaluación → tuning → deployment), y luego desmenuza cada familia de modelos con la matemática suficiente para elegir bien hiperparámetros, no solo para usar `.fit()`. Incluye una unidad fuerte de **métricas** (confusion matrix, ROC, precision/recall tradeoff) porque elegir mal la métrica es la causa #1 de modelos que "funcionan en validación y mueren en producción".

## 🧩 Problemas que resuelve

- Plantear un problema de ML desde cero: entender el negocio, definir métrica, dividir train/test sin leakage.
- Construir pipelines completos de preprocesamiento + modelo que se puedan serializar y reusar.
- Elegir entre regresión lineal, logística, SVM, árboles o ensembles con criterio (no por moda).
- Diagnosticar overfitting/underfitting con curvas de aprendizaje y aplicar la regularización correcta.
- Hacer hyperparameter tuning eficiente (Grid Search, Randomized Search) sin sobreajustar al test set.
- Reducir dimensionalidad para visualizar (t-SNE, UMAP) o para acelerar entrenamiento (PCA).
- Detectar anomalías en datasets sin etiquetas (Isolation Forest, LOF, One-Class SVM).

## 🎓 Resultados de aprendizaje

Al finalizar esta parte, el estudiante podrá:

- Llevar un problema tabular nuevo desde dataset crudo hasta modelo evaluado en menos de un día de trabajo.
- Justificar por escrito por qué se eligió un modelo sobre otro (interpretabilidad, datos, métrica, latencia).
- Construir un ensemble (bagging, boosting o stacking) y explicar la mejora sobre el baseline.
- Aplicar correctamente PCA / t-SNE / UMAP para EDA y para preprocesamiento.
- Identificar y corregir las 5 causas más comunes de data leakage.

## 🧭 Antes de empezar

**¿Qué es esto, en una frase?** Machine learning clásico es lograr que un programa aprenda una regla a partir de ejemplos en forma de tabla, en lugar de escribir la regla a mano.

Pensá en estimar el precio de una casa. Podrías escribir reglas (`si tiene 3 dormitorios, sumar…`), pero serían cientos y quedarían viejas. En su lugar, le mostrás al modelo miles de casas con su precio y él ajusta la regla. El resto de la parte responde tres preguntas: **qué regla puede aprender cada modelo**, **cómo saber si la aprendió bien** y **qué hacer cuando no**.

**Vocabulario mínimo**

| Término | Significado | En el ejemplo |
|---|---|---|
| Instancia | Una fila | Una casa |
| Feature | Columna que se usa para predecir | Superficie, barrio |
| Etiqueta o target | Lo que se quiere predecir | Precio |
| Entrenar | Ajustar el modelo con ejemplos | `fit` |
| Generalizar | Acertar con datos nunca vistos | Casas nuevas |
| Overfitting | Memorizar los ejemplos y fallar con los nuevos | Aprender direcciones de memoria |

**Qué conviene traer:** Python, NumPy, pandas y gráficos básicos ([Parte 0](../parte-0-prerrequisitos/README.md)).

### El ciclo de trabajo

![Ciclo de un proyecto: problema, datos, preparación, modelo y evaluación](img/ciclo.svg)

El modelo es solo uno de los cinco pasos. Cuando un resultado es malo, la causa suele estar antes: en la pregunta, en los datos o en cómo se separaron.

### Qué técnica mirar primero

![Mapa de decisión entre regresión, clasificación, clustering y reducción de dimensionalidad](img/mapa-tecnicas.svg)

## 🗺️ Recorrido clase por clase

![Los ocho bloques de la Parte 1 y sus clases](img/recorrido.svg)

Los bloques están en orden de dependencia. En cada clase se indica **qué pregunta responde**.

### Bloque 1 · El proyecto de punta a punta

Antes de estudiar algoritmos hay que saber medir sin engañarse. Este bloque arma el método que usarás en todos los siguientes.

| Clase | Qué vas a entender |
|---|---|
| [**050** Panorama del ML](050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md) | ¿Qué tipos de aprendizaje existen? Ordena el campo según haya o no etiquetas, si se entrena de una vez o a medida que llegan datos, y si el modelo guarda ejemplos o abstrae una regla. |
| [**051** Desafíos del ML](051-desafios-del-ml-overfitting-underfitting-datos-insuficientes/README.md) | ¿Por qué fallan los proyectos? Presenta datos escasos, no representativos o sucios, features inútiles, overfitting y underfitting, con el remedio de cada uno. |
| [**052** Testing y validación](052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem/README.md) | ¿Cómo sé que funcionará con datos nuevos? Separa train, validación y test, e introduce validación cruzada. Es la base de todo lo que viene. |
| [**053** Validación temporal](053-validacion-temporal-timeseries-walk-forward/README.md) | ¿Y si los datos tienen fecha? Mezclar filas al azar dejaría que el modelo mire el futuro; se valida avanzando en el tiempo. |
| [**054** Proyecto: datos y preparación](054-proyecto-end-to-end-vision-datos-exploracion-preparacion/README.md) | ¿Cómo se pasa de un problema de negocio a una tabla lista? Exploración, separación estratificada, limpieza, codificación y pipelines. |
| [**055** Feature engineering avanzado](055-feature-engineering-avanzado-target-encoding-mice/README.md) | ¿Cómo aprovechar mejor las columnas? Target encoding e imputación que usa las demás variables, cuidando la fuga de información. |
| [**056** Selección de modelo](056-seleccion-y-entrenamiento-de-modelo/README.md) | ¿Con cuál sigo? Compara varios modelos simples con validación cruzada y curvas antes de afinar ninguno. |
| [**057** Grid y randomized search](057-fine-tuning-grid-search-randomized-search/README.md) | ¿Cómo ajusto hiperparámetros sin probar a ojo? Búsquedas sistemáticas dentro de un pipeline. |
| [**058** Optuna](058-optuna-bayesian-hpo-dedicado/README.md) | ¿Y si cada prueba es cara? La búsqueda usa los resultados anteriores para elegir la siguiente y corta pronto las malas. |
| [**059** Lanzamiento y monitoreo](059-launch-monitoreo-y-mantenimiento/README.md) | ¿Qué pasa después de entrenar? Los datos cambian: se despliega, se vigila el drift y se reentrena. |
| [**060** Model Cards](060-model-cards-y-responsible-ml/README.md) | ¿Cómo explico a otros qué hace y qué no hace el modelo? Documentación de uso previsto, métricas, límites y riesgos. |
| [**061** CRISP-DM](061-crisp-dm-como-framework-metodologico/README.md) | ¿Cómo organizo el proyecto completo? Seis fases iterativas que dan nombre al ciclo que ya practicaste. |

### Bloque 2 · Clasificar y medir bien

Aquí la respuesta es una categoría. La idea central: **el porcentaje de aciertos por sí solo puede engañar**. Si el 99 % de las transacciones son legítimas, decir siempre «legítima» acierta el 99 % y no sirve.

| Clase | Qué vas a entender |
|---|---|
| [**062** Clasificación binaria](062-clasificacion-binaria-con-mnist/README.md) | ¿Es un 5 o no? Primer clasificador sobre imágenes de dígitos y primera sorpresa con la accuracy. |
| [**063** Matriz de confusión](063-metricas-confusion-matrix-precision-recall-f1/README.md) | ¿Qué tipo de error cometo? Distingue falsos positivos de falsos negativos y define precision, recall y F1. |
| [**064** Clases desbalanceadas](064-class-imbalance-smote-adasyn-class-weight/README.md) | ¿Qué hago si lo importante es rarísimo? Pesos por clase, remuestreo y cambio de umbral. |
| [**065** Precision frente a recall](065-precision-recall-tradeoff/README.md) | ¿Dónde pongo el umbral? Subir una métrica suele bajar la otra; la elección depende del costo de cada error. |
| [**066** ROC y AUC](066-curva-roc-y-auc/README.md) | ¿Qué tan bien ordena el modelo, sin fijar umbral? Y cuándo conviene la curva precision-recall. |
| [**067** Multiclase y multilabel](067-clasificacion-multiclase-multilabel-multioutput/README.md) | ¿Y si hay más de dos respuestas, o varias a la vez? |
| [**068** Análisis de errores](068-analisis-de-errores/README.md) | ¿Dónde falla exactamente? Mirar los errores indica si mejorar los datos o el modelo. |

### Bloque 3 · Modelos lineales

La familia más simple e interpretable, y el lugar donde aparecen ideas que vuelven en deep learning: función de costo, gradiente y regularización.

| Clase | Qué vas a entender |
|---|---|
| [**069** Regresión lineal](069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md) | ¿Cómo se ajusta una recta? Define el error cuadrático y compara la solución exacta con la iterativa. |
| [**070** Gradient descent](070-gradient-descent-batch-stochastic-mini-batch/README.md) | ¿Cómo se llega al mínimo paso a paso? Learning rate, tamaño de lote, escalado y diagnóstico. |
| [**071** Regresión polinomial](071-regresion-polinomial/README.md) | ¿Y si la relación es curva? Se agregan potencias como columnas nuevas, con riesgo de sobreajuste. |
| [**072** Curvas de aprendizaje](072-curvas-de-aprendizaje-bias-variance/README.md) | ¿Me faltan datos o capacidad? Distingue sesgo de varianza mirando dos curvas. |
| [**073** Regularización](073-regularizacion-ridge-lasso-elastic-net/README.md) | ¿Cómo frenar el sobreajuste? Penaliza coeficientes grandes: Ridge los achica, Lasso puede anularlos. |
| [**074** Early stopping](074-early-stopping/README.md) | ¿Cuándo dejo de entrenar? Cuando el error de validación deja de mejorar. |
| [**075** Regresión logística](075-regresion-logistica-binaria-y-softmax/README.md) | ¿Cómo obtengo probabilidades? Una combinación lineal pasa por la sigmoide o softmax. |
| [**076** Calibración](076-calibracion-de-probabilidades-platt-isotonic/README.md) | Si el modelo dice 70 %, ¿ocurre 7 de cada 10 veces? Cómo medirlo y corregirlo. |

### Bloque 4 · Máquinas de vectores de soporte

En vez de solo separar las clases, se busca la separación **más ancha** posible.

| Clase | Qué vas a entender |
|---|---|
| [**077** SVM lineal](077-svm-lineal/README.md) | ¿Cuál de las rectas que separan es la mejor? La de mayor margen, tolerando algunos errores según `C`. |
| [**078** SVM con kernel](078-svm-no-lineal-kernel-polinomial-rbf/README.md) | ¿Y si ninguna recta sirve? El kernel compara puntos como si estuvieran en un espacio más amplio. |
| [**079** SVM para regresión](079-svm-para-regresion/README.md) | ¿Sirve para predecir números? Ajusta un tubo e ignora los errores pequeños. |

### Bloque 5 · Árboles de decisión

Modelos que preguntan en cadena («¿superficie mayor que 80?»). No necesitan escalado y se pueden leer, pero memorizan con facilidad.

| Clase | Qué vas a entender |
|---|---|
| [**080** Árboles y CART](080-arboles-de-decision-entrenamiento-visualizacion-cart/README.md) | ¿Cómo elige cada pregunta? Busca el corte que deja grupos más puros. |
| [**081** Regularización de árboles](081-regularizacion-de-arboles/README.md) | ¿Cómo evitar que memorice? Limitar profundidad y hojas, o podar después. |
| [**082** Regresión con árboles](082-regresion-con-arboles/README.md) | ¿Cómo predice números? Con un valor constante por hoja; por eso no extrapola. |

### Bloque 6 · Ensembles

Combinar muchos modelos. Hay dos estrategias: entrenarlos **en paralelo** y promediar, para estabilizar; o **en secuencia**, para que cada uno corrija al anterior.

| Clase | Qué vas a entender |
|---|---|
| [**083** Voting](083-voting-classifiers-hard-soft/README.md) | ¿Y si junto modelos distintos? Voto por mayoría o promedio de probabilidades. |
| [**084** Bagging y pasting](084-bagging-y-pasting/README.md) | ¿Cómo obtener variedad con un solo algoritmo? Entrenando con muestras distintas. |
| [**085** Random Forest](085-random-forests-y-extra-trees/README.md) | ¿Cómo lograr árboles menos parecidos? Sorteando también columnas en cada corte. |
| [**086** Importancia de features](086-feature-importance/README.md) | ¿Qué columnas usa el modelo? Dos formas de medirlo y sus sesgos. |
| [**087** SHAP](087-shap-en-profundidad-treeexplainer-deepexplainer/README.md) | ¿Por qué predijo esto para este caso? Reparte la predicción entre las features. |
| [**088** Boosting](088-boosting-adaboost-gradient-boosting/README.md) | ¿Cómo corregir errores en cadena? AdaBoost repondera; gradient boosting ajusta lo que falta. |
| [**089** XGBoost, LightGBM, CatBoost](089-xgboost-lightgbm-catboost/README.md) | ¿Qué librería usar? Diferencias de crecimiento, categóricas y velocidad. |
| [**090** Stacking](090-stacking/README.md) | ¿Puede un modelo aprender a combinar a otros? Sí, usando predicciones hechas sobre datos no vistos. |

### Bloque 7 · Reducir dimensiones

Con muchas columnas los datos quedan dispersos y las distancias pierden significado. Se busca representarlos con menos.

| Clase | Qué vas a entender |
|---|---|
| [**091** Maldición de la dimensionalidad](091-maldicion-de-la-dimensionalidad/README.md) | ¿Por qué más columnas puede ser peor? Muestra la dispersión que motiva el bloque. |
| [**092** PCA](092-pca-proyeccion-varianza-explicada-incremental-randomized-kernel/README.md) | ¿Qué direcciones conservan más variación? Proyecta sobre ellas. |
| [**093** LLE](093-lle/README.md) | ¿Y si los datos están sobre una superficie curva? Conserva las relaciones entre vecinos. |
| [**094** MDS, Isomap, t-SNE, UMAP, LDA](094-mds-isomap-t-sne-umap-lda/README.md) | ¿Qué método elijo? Depende de qué quieras preservar; en general son para explorar, no para leer distancias literalmente. |

### Bloque 8 · Aprender sin etiquetas

No hay respuesta correcta que copiar: se buscan grupos o rarezas, y evaluar exige criterio propio.

| Clase | Qué vas a entender |
|---|---|
| [**095** K-Means](095-clustering-k-means-seleccion-de-k-mini-batch/README.md) | ¿Cómo agrupo en `k` grupos? Alterna asignar puntos y mover centros. |
| [**096** DBSCAN](096-dbscan/README.md) | ¿Y si los grupos tienen formas irregulares? Agrupa por densidad y marca ruido. |
| [**097** Otros algoritmos de clustering](097-clustering-agglomerative-birch-mean-shift-affinity-propagation-spectra/README.md) | ¿Qué más hay? Jerárquico, BIRCH, Mean Shift, Affinity Propagation y espectral. |
| [**098** Mezclas gaussianas](098-gaussian-mixture-models/README.md) | ¿Puede un punto pertenecer parcialmente a varios grupos? Sí, con probabilidades. |
| [**099** Detección de anomalías](099-deteccion-de-anomalias-isolation-forest-lof-one-class-svm/README.md) | ¿Qué punto no se parece al resto? Isolation Forest, LOF y One-Class SVM. |

### Cómo saber que podés avanzar

- Explicás por qué se separa un test set y qué es la fuga de información.
- Elegís una métrica y justificás la elección según el costo de cada error.
- Mirando el error de entrenamiento y el de validación, decís si hay overfitting o underfitting.
- Construís un pipeline que prepara, entrena y evalúa sin pasos manuales.

## 📚 Índice de clases (50)

- [050 — Panorama del ML: tipos, batch vs online, instance vs model-based](050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md)
- [051 — Desafíos del ML: overfitting, underfitting, datos insuficientes](051-desafios-del-ml-overfitting-underfitting-datos-insuficientes/README.md)
- [052 — Testing, validación, hyperparameter tuning, no free lunch theorem](052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem/README.md)
- [053 — Validación temporal: TimeSeriesSplit, walk-forward, blocking](053-validacion-temporal-timeseries-walk-forward/README.md)
- [054 — Proyecto end-to-end: visión, datos, exploración, preparación](054-proyecto-end-to-end-vision-datos-exploracion-preparacion/README.md)
- [055 — Feature Engineering avanzado: target encoding + MICE imputation](055-feature-engineering-avanzado-target-encoding-mice/README.md)
- [056 — Selección y entrenamiento de modelo](056-seleccion-y-entrenamiento-de-modelo/README.md)
- [057 — Fine-tuning: grid search y randomized search](057-fine-tuning-grid-search-randomized-search/README.md)
- [058 — Optuna y HPO bayesiano dedicado](058-optuna-bayesian-hpo-dedicado/README.md)
- [059 — Launch, monitoreo y mantenimiento de modelos](059-launch-monitoreo-y-mantenimiento/README.md)
- [060 — Model Cards y Responsible ML](060-model-cards-y-responsible-ml/README.md)
- [061 — CRISP-DM como framework metodológico](061-crisp-dm-como-framework-metodologico/README.md)
- [062 — Clasificación binaria con MNIST](062-clasificacion-binaria-con-mnist/README.md)
- [063 — Métricas: confusion matrix, precision, recall, F1](063-metricas-confusion-matrix-precision-recall-f1/README.md)
- [064 — Class imbalance: SMOTE, ADASYN, class_weight, threshold tuning](064-class-imbalance-smote-adasyn-class-weight/README.md)
- [065 — Precision/Recall tradeoff](065-precision-recall-tradeoff/README.md)
- [066 — Curva ROC y AUC](066-curva-roc-y-auc/README.md)
- [067 — Clasificación multiclase, multilabel, multioutput](067-clasificacion-multiclase-multilabel-multioutput/README.md)
- [068 — Análisis de errores](068-analisis-de-errores/README.md)
- [069 — Regresión lineal: ecuación normal vs gradient descent](069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md)
- [070 — Gradient Descent: batch, stochastic, mini-batch](070-gradient-descent-batch-stochastic-mini-batch/README.md)
- [071 — Regresión polinomial](071-regresion-polinomial/README.md)
- [072 — Curvas de aprendizaje y bias-variance tradeoff](072-curvas-de-aprendizaje-bias-variance/README.md)
- [073 — Regularización: Ridge, Lasso, Elastic Net](073-regularizacion-ridge-lasso-elastic-net/README.md)
- [074 — Early stopping](074-early-stopping/README.md)
- [075 — Regresión logística binaria y softmax](075-regresion-logistica-binaria-y-softmax/README.md)
- [076 — Calibración de probabilidades: Platt, isotonic, temperature scaling](076-calibracion-de-probabilidades-platt-isotonic/README.md)
- [077 — SVM lineal](077-svm-lineal/README.md)
- [078 — SVM no lineal: kernel polinomial y RBF](078-svm-no-lineal-kernel-polinomial-rbf/README.md)
- [079 — SVM para regresión (SVR)](079-svm-para-regresion/README.md)
- [080 — Árboles de decisión: entrenamiento, visualización, CART](080-arboles-de-decision-entrenamiento-visualizacion-cart/README.md)
- [081 — Regularización de árboles](081-regularizacion-de-arboles/README.md)
- [082 — Regresión con árboles](082-regresion-con-arboles/README.md)
- [083 — Voting classifiers: hard y soft](083-voting-classifiers-hard-soft/README.md)
- [084 — Bagging y pasting](084-bagging-y-pasting/README.md)
- [085 — Random Forests y Extra Trees](085-random-forests-y-extra-trees/README.md)
- [086 — Feature importance](086-feature-importance/README.md)
- [087 — SHAP en profundidad: TreeExplainer, KernelExplainer, DeepExplainer](087-shap-en-profundidad-treeexplainer-deepexplainer/README.md)
- [088 — Boosting: AdaBoost y Gradient Boosting](088-boosting-adaboost-gradient-boosting/README.md)
- [089 — XGBoost, LightGBM y CatBoost](089-xgboost-lightgbm-catboost/README.md)
- [090 — Stacking (stacked generalization)](090-stacking/README.md)
- [091 — La maldición de la dimensionalidad](091-maldicion-de-la-dimensionalidad/README.md)
- [092 — PCA: proyección, varianza explicada, incremental, randomized, kernel](092-pca-proyeccion-varianza-explicada-incremental-randomized-kernel/README.md)
- [093 — LLE (Locally Linear Embedding)](093-lle/README.md)
- [094 — MDS, Isomap, t-SNE, UMAP, LDA](094-mds-isomap-t-sne-umap-lda/README.md)
- [095 — Clustering K-Means: selección de K, MiniBatch](095-clustering-k-means-seleccion-de-k-mini-batch/README.md)
- [096 — DBSCAN](096-dbscan/README.md)
- [097 — Agglomerative, BIRCH, Mean Shift, Affinity Propagation, Spectral](097-clustering-agglomerative-birch-mean-shift-affinity-propagation-spectra/README.md)
- [098 — Gaussian Mixture Models](098-gaussian-mixture-models/README.md)
- [099 — Detección de anomalías: Isolation Forest, LOF, One-Class SVM](099-deteccion-de-anomalias-isolation-forest-lof-one-class-svm/README.md)

## 📥 Material descargable — parte completa

Materiales consolidados con TODAS las clases de esta parte (útiles para revisar offline o imprimir el bloque entero):

- 📄 [Guía PDF — parte completa](../../docs/pdfs/parts/parte-1-machine-learning-clasico-completa.pdf) — todas las clases concatenadas con headings demoteados.
- 🎞️ [Presentación PPTX — parte completa](../../docs/presentaciones/parts/parte-1-machine-learning-clasico-completa.pptx) — portada + TOC + slides de cada clase.

---

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏮️ Parte anterior](../parte-0-prerrequisitos/README.md) · [⏭️ Parte siguiente](../parte-2-deep-learning/README.md)
