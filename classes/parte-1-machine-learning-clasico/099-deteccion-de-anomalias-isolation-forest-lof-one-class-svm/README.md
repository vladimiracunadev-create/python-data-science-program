# Clase 099 — Detección de anomalías: Isolation Forest, LOF, One-Class SVM

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 9** + sklearn outlier detection. ⏱️ Duración estimada: **70 min**.

> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno detecte puntos anómalos (fraude, fallas, outliers) en datos sin etiquetas, eligiendo entre **Isolation Forest**, **LOF**, **One-Class SVM** y **Elliptic Envelope** según la geometría del problema, y entendiendo la diferencia entre *outlier detection* (entrenar con datos sucios) y *novelty detection* (entrenar limpio, predecir sobre nuevos).

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Distinguir** outlier detection vs novelty detection y elegir el algoritmo acorde.
2. **Entrenar `IsolationForest`** y ajustar el hiperparámetro `contamination`.
3. **Usar `LocalOutlierFactor`** en modo `novelty=False` (fit_predict) y `novelty=True` (predict).
4. **Aplicar `OneClassSVM`** y `EllipticEnvelope`, reconociendo sus supuestos (kernel, gaussianidad).
5. **Evaluar** detectores de anomalías con `score_samples`, ROC-AUC y reglas de negocio (top-k).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Outlier vs novelty detection | Define cómo se entrena y qué se predice. |
| 2 | Isolation Forest | Default sólido en alta dimensión, escala bien. |
| 3 | Local Outlier Factor (LOF) | Detecta anomalías locales por densidad. |
| 4 | One-Class SVM | Frontera no lineal con kernel RBF; sensible a escala. |
| 5 | Elliptic Envelope | Asume distribución gaussiana; útil en datos limpios. |
| 6 | `score_samples` y umbrales | Salida continua > etiqueta binaria. |
| 7 | Evaluación sin labels | Top-k, inspección manual, ROC si hay ground truth parcial. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Outlier detection | Buscar raros dentro de los mismos datos con los que ajustás. |
| Novelty detection | Aprender de datos limpios y juzgar datos nuevos. |
| Puntaje de anomalía | Número que ordena las filas de más a menos sospechosas. |
| `contamination` | Fracción de filas que decidís marcar. |
| Precision@k | De las `k` primeras de la lista, qué fracción eran anomalías. |

**Recorrido de la lección:** el problema → aislar con cortes → cuatro ideas de rareza → comparación → umbral → *novelty* → práctica.

### 1. El problema

Fraudes, fallas de sensores o intrusiones son pocos, cambian con el tiempo y muchas veces no vienen etiquetados. En lugar de aprender "cómo es un fraude", se aprende cómo se ve lo habitual y se ordena lo que se aparta.

### 2. La intuición: el juego de las preguntas

Para identificar a una persona muy distinta del resto alcanza una pregunta ("¿mide más de 2 metros?"). Para separar a una persona común hacen falta muchas. **Isolation Forest** hace cortes al azar y cuenta cuántos necesita para dejar solo a cada punto: pocos cortes, sospechoso.

### 3. Un ejemplo para hacer a mano

Valores `1, 2, 3, 4, 20`. Un corte se elige al azar entre el mínimo (1) y el máximo (20), un tramo de largo 19.

- Para aislar `20` en el primer corte, este debe caer entre 4 y 20: probabilidad `16/19 = 0.84`.
- Para aislar `1`, debe caer entre 1 y 2: `1/19 = 0.05`.

![En una recta, la mayoría de los cortes al azar separa el valor 20 del resto](img/aislamiento.svg)

```python
import numpy as np

rng = np.random.default_rng(0)
valores = np.array([1, 2, 3, 4, 20])
cortes = rng.uniform(valores.min(), valores.max(), 100_000)

aisla_20 = np.mean(cortes > 4)     # el 20 queda solo a la derecha
aisla_1 = np.mean(cortes < 2)      # el 1 queda solo a la izquierda
print(round(float(aisla_20), 2), round(float(aisla_1), 2))
```

Un bosque repite esto con muchos árboles y promedia la profundidad.

### 4. Cuatro formas de decir "raro"

| Método | Raro es... |
|---|---|
| Isolation Forest | lo que se aísla con pocos cortes |
| LOF | lo que está en un lugar mucho menos denso que sus vecinos |
| One-Class SVM | lo que cae fuera de una frontera aprendida |
| Elliptic Envelope | lo que está lejos del centro de una gran elipse |

Armamos un caso con dos grupos normales de densidad distinta, 20 puntos dispersos al azar que etiquetamos como anomalías y **una anomalía local**: un punto cerca del grupo apretado, pero fuera de él.

```python
from sklearn.covariance import EllipticEnvelope
from sklearn.ensemble import IsolationForest
from sklearn.metrics import roc_auc_score
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler
from sklearn.svm import OneClassSVM

rng = np.random.default_rng(42)
normales = np.vstack([rng.normal([0, 0], 0.3, (200, 2)),
                      rng.normal([6, 6], 1.5, (200, 2))])
dispersas = rng.uniform(-4, 11, (20, 2))
local = np.array([[1.4, 1.4]])
X = np.vstack([normales, dispersas, local])
y = np.r_[np.zeros(400), np.ones(21)]          # solo para evaluar, no para ajustar
Z = StandardScaler().fit_transform(X)

# En todos los casos dejamos: puntaje más alto = más anómalo
puntajes = {
    "Isolation Forest": -IsolationForest(random_state=42).fit(X).score_samples(X),
    "LOF": -LocalOutlierFactor(n_neighbors=20).fit(X).negative_outlier_factor_,
    "One-Class SVM": -OneClassSVM(nu=0.05).fit(Z).score_samples(Z),
    "Elliptic Envelope": -EllipticEnvelope(random_state=42).fit(X).score_samples(X),
}
for nombre, s in puntajes.items():
    orden = np.argsort(-s)
    print(nombre, "AUC", round(float(roc_auc_score(y, s)), 2),
          "precision@21", round(float(y[orden[:21]].mean()), 2),
          "puesto del local", list(orden).index(420) + 1)
```

| Método | AUC | Precision@21 | Puesto de la anomalía local |
|---|---|---|---|
| Isolation Forest | 0.93 | 0.57 | 16 |
| LOF | 0.87 | 0.43 | 3 |
| One-Class SVM | 0.73 | 0.52 | 251 |
| Elliptic Envelope | 0.77 | 0.33 | 221 |

![Los 21 puntos más sospechosos según Isolation Forest y según LOF](img/quien-marca-que.svg)

No hay ganador absoluto: Isolation Forest ordena mejor el conjunto, LOF destaca la anomalía local y la elipse única no representa dos grupos. Algunos puntos "dispersos" pueden caer por azar cerca de zonas normales, donde ningún detector tiene cómo distinguirlos. Estos números son de **este** ejemplo y con parámetros casi por defecto, no un ranking de algoritmos.

### 5. El umbral es una decisión

El puntaje ordena; `contamination` decide dónde cortar.

```python
for c in (0.02, 0.05, 0.10):
    marcas = IsolationForest(contamination=c, random_state=42).fit_predict(X)
    detectadas = int(((marcas == -1) & (y == 1)).sum())
    print(c, "marcadas:", int((marcas == -1).sum()), "anomalías reales:", detectadas)
```

Subir `contamination` marca más filas: puede recuperar más anomalías y también genera más falsas alarmas. El valor depende de cuántos casos puede revisar tu equipo y de cuánto cuesta cada error.

![Distribución de puntajes de Isolation Forest y umbral para marcar el 5 por ciento](img/umbral.svg)

Cuidado con los signos en scikit-learn: en `score_samples`, **más bajo es más anómalo**; por eso arriba los negamos.

### 6. Novelty: entrenar limpio

```python
detector = LocalOutlierFactor(n_neighbors=20, novelty=True).fit(normales)
nuevos = np.array([[0.1, -0.1], [1.6, 1.6]])
print(detector.predict(nuevos))        # 1 normal, -1 novedad
```

La salida es `[ 1 -1]`. Con `novelty=True` aplicá `predict` a datos **nuevos**, no a los de entrenamiento. Si tu conjunto "limpio" trae fraudes, el detector puede aprenderlos como normales.

### Diagnóstico y cuándo usar cada uno

- **Marca un grupo legítimo entero:** es minoritario, no necesariamente anómalo; revisá segmentos.
- **One-Class SVM inestable:** escalá y ajustá `nu` y `gamma`.
- **LOF cambia mucho:** probá varios `n_neighbors`.
- **Las alertas crecen con el tiempo:** puede haber cambiado la distribución normal.

Empezá con Isolation Forest, sumá LOF si la rareza depende del contexto local y usá Elliptic Envelope solo con una nube aproximadamente elíptica. Sin etiquetas, revisá a mano la parte alta de la lista. Acá cierra la Parte 1; la **clase 100** abre deep learning con el perceptrón y la retropropagación.

### Practicá antes de los ejercicios

1. ¿Un camino corto en Isolation Forest indica rareza o normalidad?
2. Con 10.000 filas y `contamination=0.01`, ¿cuántas se marcan aproximadamente?
3. De las 20 primeras alertas, 8 son reales. ¿Cuál es la precision@20?
4. ¿Por qué un punto puede ser raro localmente y no globalmente?

**Respuestas**

1. Rareza.
2. Unas 100.
3. `8/20 = 0.40`.
4. Porque está lejos respecto de la densidad de sus vecinos, aunque no lo esté respecto del dataset entero.

### Ideas para llevarte

- "Anómalo" depende de la definición que use el detector.
- Separá el puntaje (orden) del umbral (decisión).
- *Outlier* y *novelty* son problemas distintos.
- Una alerta es una pista para investigar, no una prueba.

## 📖 Definiciones y características

**Anomaly / outlier detection**
: Tarea no supervisada de identificar instancias que difieren significativamente de la mayoría. Entrena sobre un dataset **contaminado** (con algunas anomalías) y las marca dentro del mismo dataset. Salida sklearn: `+1` (inlier) / `-1` (outlier).

**Novelty detection**
: Variante donde el entrenamiento se hace sobre datos **limpios** (solo inliers), y luego en inferencia se predice si nuevos puntos son normales o novedosos. `LocalOutlierFactor(novelty=True)` y `OneClassSVM` operan en este modo.

**Isolation Forest**
: Ensemble de árboles que aíslan puntos eligiendo features y splits al azar. Las anomalías quedan aisladas con **menos splits** (path corto). Escala bien a alta dimensión y N grande. Default recomendado.

**`contamination`**
: Hiperparámetro que indica la **fracción esperada de anomalías** en los datos (entre 0 y 0.5, o `'auto'`). Define el umbral del score. Si te equivocás mucho, calibrá con `score_samples` y elegí el umbral a mano.

**Local Outlier Factor (LOF)**
: Compara la densidad local de un punto con la de sus k vecinos. Si la densidad es mucho menor que la de sus vecinos, es outlier. Bueno para anomalías **locales** (un punto raro dentro de un cluster). No escala bien a N muy grande.

**One-Class SVM**
: Aprende una frontera (típicamente con kernel RBF) que envuelve la región "normal" del espacio. Sensible a escala (estandarizar siempre) y al hiperparámetro `nu` (cota superior de la fracción de outliers). Lento en N grande; preferir `SGDOneClassSVM` para datasets grandes.

**Elliptic Envelope**
: Ajusta una **gaussiana robusta** a los datos y marca como outliers los puntos fuera de un elipsoide de confianza. Asume distribución unimodal aproximadamente gaussiana — si los datos son multimodales o tienen estructura compleja, falla.

**`score_samples(X)`**
: Devuelve un score continuo de "normalidad" por instancia (más alto = más normal). Útil para rankear top-k anomalías o elegir el umbral a mano en lugar de confiar en `contamination`.

## 📂 Dataset / recursos

Sintético con `make_blobs` + outliers uniformes inyectados, o `sklearn.datasets.fetch_kddcup99` (detección de intrusiones, real y con labels para evaluar).

## 🧪 Ejercicios

**1.** **Isolation Forest baseline.** Generá 2 blobs + 5% de outliers uniformes. Ajustá `IsolationForest(contamination=0.05)`. Plot 2D con inliers vs outliers detectados.

**2.** **LOF local.** Usá el mismo dataset pero metiendo un outlier *dentro* de uno de los blobs (anomalía local). Comparar Isolation Forest vs `LocalOutlierFactor(n_neighbors=20)`: ¿cuál lo agarra?

**3.** **One-Class SVM con escalado.** Entrená `OneClassSVM(kernel='rbf', nu=0.05)` con y sin `StandardScaler`. Comparar fronteras de decisión.

**4.** **Top-k con `score_samples`.** Usá `score_samples` de Isolation Forest, ordená ascendente, y devolvé los 10 puntos más anómalos. Inspeccionálos visualmente.

**5.** **Evaluación con labels.** Sobre `fetch_kddcup99` (subset), entrená Isolation Forest sin usar labels. Después calculá ROC-AUC contra las labels reales (`normal.` vs ataque). Reportá AUC.

## 📝 Homework verificable

Notebook con dataset de transacciones sintéticas (montos, hora, comercio): (a) inyectar 2% de transacciones anómalas (montos extremos, horarios raros); (b) entrenar Isolation Forest, LOF y One-Class SVM; (c) generar tabla comparativa con precision@k=20, recall y tiempo de entrenamiento; (d) elegir el ganador y justificar.

**Criterio de aceptación:** los tres modelos están entrenados sobre los mismos datos escalados, la tabla compara las 3 métricas, y la justificación menciona supuestos (densidad local vs global, escalabilidad).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `LocalOutlierFactor` no tiene `predict` | Por default `novelty=False` y solo expone `fit_predict`. **Fix**: `LocalOutlierFactor(novelty=True)` si querés `predict` sobre nuevos datos. |
| One-Class SVM marca todo como outlier (o todo inlier) | Datos sin escalar — el kernel RBF es ultra sensible a escala. **Fix**: `StandardScaler` antes, y tunear `nu` y `gamma`. |
| `IsolationForest` con `contamination` muy off | Si la fracción real difiere mucho del valor seteado, el umbral queda mal. **Fix**: usá `score_samples` y elegí el umbral mirando la distribución de scores. |
| Elliptic Envelope falla con datos multimodales | Asume una sola gaussiana. **Fix**: cambiá a Isolation Forest o LOF si hay múltiples clusters. |
| Evaluar con accuracy sobre clases desbalanceadas (99% normal) | El modelo "todo normal" da 99% accuracy y no detecta nada. **Fix**: usá ROC-AUC, PR-AUC o precision@k. |

## ❓ Preguntas frecuentes

**❓ ¿Isolation Forest, LOF o One-Class SVM?**

**Isolation Forest** primero, casi siempre: escala bien, pocos hiperparámetros, robusto en alta dimensión. **LOF** si sospechás anomalías **locales** (raros dentro de un cluster denso). **One-Class SVM** si el dataset es chico/mediano y la frontera "normal" es claramente no lineal — pero estandarizá sí o sí. **Elliptic Envelope** solo si los datos son unimodales y aproximadamente gaussianos.

**❓ ¿Cómo elijo `contamination`?**

Si conocés la prevalencia esperada (ej. 1% de fraude), poné ese valor. Si no, dejá `'auto'` y después calibrá mirando la distribución de `score_samples` — buscá un quiebre natural en el histograma.

**❓ ¿Necesito escalar las features?**

Para One-Class SVM y LOF, **sí** (ambos usan distancias). Para Isolation Forest, **no es estrictamente necesario** porque parte features con splits — pero no hace daño.

**❓ ¿Sirve para series de tiempo?**

No directamente — estos modelos asumen i.i.d. Para series, mirá descomposición + residuos, ARIMA, Prophet, o modelos específicos como `PyOD` con ventanas deslizantes.

**❓ ¿Cómo evalúo si no tengo labels?**

Inspección manual del top-k con `score_samples`. Si hay labels parciales o un sample anotado, ROC-AUC y precision@k. Sin nada de eso, sanity check: ¿los outliers detectados tienen sentido para el negocio?

## 🔗 Referencias

- Géron, **cap. 9** § *Anomaly Detection*.
- [sklearn — Novelty and Outlier Detection](https://scikit-learn.org/1.8/modules/outlier_detection.html)
- [sklearn — IsolationForest](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.IsolationForest.html)
- [sklearn — LocalOutlierFactor](https://scikit-learn.org/1.8/modules/generated/sklearn.neighbors.LocalOutlierFactor.html)
- Liu, Ting & Zhou (2008), *Isolation Forest*, ICDM.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-099-deteccion-de-anomalias-isolation-forest-lof-one-class-svm-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-099-deteccion-de-anomalias-isolation-forest-lof-one-class-svm-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 100 — Perceptrón, MLP y backpropagation](../../parte-2-deep-learning/100-perceptron-mlp-y-backpropagation/README.md)
