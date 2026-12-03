# Clase 063 — Métricas: confusion matrix, precision, recall, F1

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 3**. ⏱️ Duración estimada: **70 min**.
> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno deje de mirar `accuracy` como métrica única y aprenda a leer una **confusion matrix**, a elegir entre **precision**, **recall**, **F1** o **F-beta** según el costo de los errores, y a interpretar `classification_report` clase por clase. En particular, entender por qué en problemas desbalanceados (fraude, churn, diagnóstico) accuracy miente y qué hacer al respecto.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Construir e interpretar** una confusion matrix con `sklearn.metrics.confusion_matrix` identificando TP, FP, TN, FN.
2. **Calcular y comparar** precision, recall, F1 y F-beta a mano y con `precision_score`, `recall_score`, `f1_score`, `fbeta_score`.
3. **Elegir la métrica adecuada** según el costo asimétrico de los errores (FP vs FN) del problema.
4. **Leer `classification_report`** y diferenciar `macro avg` vs `weighted avg` en multiclase.
5. **Diagnosticar class imbalance** y aplicar `class_weight='balanced'`, SMOTE o threshold tuning según corresponda.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Confusion matrix (TP/FP/TN/FN) | Base de toda métrica de clasificación. |
| 2 | Precision = TP / (TP+FP) | Cuán "puras" son las predicciones positivas. |
| 3 | Recall = TP / (TP+FN) | Qué fracción de positivos reales capturo. |
| 4 | F1 y F-beta | Media armónica; F-beta pondera recall (β>1) o precision (β<1). |
| 5 | `classification_report` y macro/weighted avg | Métricas por clase en multiclase. |
| 6 | Accuracy y por qué falla con clases desbalanceadas | Paradoja del 99% inútil. |
| 7 | Class imbalance: class_weight, SMOTE, threshold tuning | Cuándo aplicar cada uno. |

## 📌 Versión profundizada — 2026

El tema moderno que antes vivía como complemento dentro de esta clase ahora tiene su(s) clase(s) propia(s) con patrón completo, ejercicios y homework:

- 👉 [Clase 064 — Class imbalance: SMOTE, ADASYN, class_weight, threshold tuning](../064-class-imbalance-smote-adasyn-class-weight/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| TP | Positivo real que el modelo detectó. |
| FP | Negativo real marcado como positivo: falsa alarma. |
| FN | Positivo real que se escapó. |
| TN | Negativo real dejado como negativo. |
| Soporte | Cuántos casos reales hay de una clase. |

**Recorrido de la lección:** el problema → contar a mano → F1 y F-beta → un caso desbalanceado → promedios → elegir métrica → práctica.

### El problema y la intuición

Un detector de humo puede fallar de dos maneras: sonar sin incendio o callar cuando lo hay. Contar solo "cuántas veces acertó" mezcla dos errores que cuestan muy distinto.

### Una cuenta completa a mano

Hay 100 casos, 10 positivos. El modelo marca 12 como positivos y 8 de ellos lo son.

| | Predicho negativo | Predicho positivo |
|---|---|---|
| **Real negativo** | TN = 86 | FP = 4 |
| **Real positivo** | FN = 2 | TP = 8 |

- **Precision** `= 8 / (8 + 4) = 0.667`: de mis alarmas, cuántas eran ciertas.
- **Recall** `= 8 / (8 + 2) = 0.80`: de los casos reales, cuántos encontré.
- **Accuracy** `= (86 + 8) / 100 = 0.94`.
- **F1** `= 2 · 0.667 · 0.80 / (0.667 + 0.80) = 0.727`.

F1 usa la media armónica para que un valor muy bajo arrastre el resultado. Con precision 1 y recall 0.1, la media común daría 0.55; F1 da 0.18.

**F-beta** permite inclinar la balanza: `(1 + β²)·P·R / (β²·P + R)`. Con `β = 2` se considera al recall el doble de importante (en la fórmula aparece como `β² = 4`). Acá F2 `= 0.769`, más cerca del recall.

![Curvas de F0.5, F1 y F2 al variar el recall con precision fija](img/f-beta.svg)

### Cuando la accuracy engaña

Datos sintéticos con cerca de 3,5 % de positivos:

```python
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score, fbeta_score,
                             precision_score, recall_score)
from sklearn.model_selection import train_test_split

X, y = make_classification(n_samples=20000, n_features=10, n_informative=5,
                           weights=[0.97, 0.03], class_sep=1.0, random_state=42)
X_tr, X_val, y_tr, y_val = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)
print(int(y_val.sum()), len(y_val))

for peso in [None, "balanced"]:                     # "balanced": errar un positivo pesa más
    m = LogisticRegression(max_iter=1000, class_weight=peso).fit(X_tr, y_tr)
    p = m.predict(X_val)
    print(peso, confusion_matrix(y_val, p).ravel())         # TN, FP, FN, TP
    print([round(float(v), 3) for v in (
        accuracy_score(y_val, p), precision_score(y_val, p), recall_score(y_val, p),
        f1_score(y_val, p), fbeta_score(y_val, p, beta=2))])
```

![Matrices de confusión del modelo sin pesos y con class_weight balanced](img/matrices.svg)

Hay 178 positivos entre 5.000. El modelo sin pesos tiene accuracy 0.965 y detecta **1**: recall 0.006. Su precision de 1.0 viene de una única alarma.

Con `class_weight="balanced"` detecta 137 (recall 0.77), pero genera 1.130 falsas alarmas: precision 0.108 y accuracy 0.766. La accuracy bajó y el modelo puede ser mucho más útil, o inmanejable: depende de cuánto cueste revisar cada alarma. `class_weight` no mejora gratis; mueve el equilibrio entre errores.

### Varias clases: macro y weighted

Supongamos una clase común con 90 casos y F1 0.95, y una rara con 10 casos y F1 0.35:

- **Macro:** `(0.95 + 0.35) / 2 = 0.65`. Cada clase pesa igual.
- **Weighted:** `0.9·0.95 + 0.1·0.35 = 0.89`. Cada clase pesa según su soporte.

```python
from sklearn.metrics import classification_report

print(classification_report(y_val, p, digits=3))   # p: el último modelo (balanced)
```

Leé primero las filas por clase y después los promedios.

En la salida, la clase 0 tiene 4.822 casos y la clase 1 solo 178. Por eso el F1 `weighted` (0.839) queda pegado al de la mayoritaria (0.863), mientras el `macro` (0.526) deja ver que la minoritaria apenas llega a 0.190. Ninguno de los dos promedios reemplaza a la fila de la clase que te importa. En un problema binario, informá cuál es la clase positiva: precision y recall cambian por completo si la invertís.

### Cómo elegir

| Si lo más caro es... | Mirá |
|---|---|
| Dejar pasar un positivo | Recall, o F2, con un mínimo de precision |
| Dar una falsa alarma | Precision, o F0.5, con un mínimo de recall |
| Ambos parecidos | F1 |
| Hay costos concretos | El costo total calculado con FP y FN |

F1 no considera los TN y no sabe nada de dinero. Informá siempre también los conteos.

### Diagnóstico y qué sigue

- **Recall cercano a 0 con accuracy alta:** casi no predice positivos.
- **Warning de métrica indefinida:** por ejemplo, precision sin ninguna predicción positiva.
- **Filas y columnas invertidas:** en scikit-learn las filas son lo real.
- **Comparás datasets con distinta proporción de positivos:** la precision cambia con la prevalencia.

Para elegir entre estrategias usá validación y dejá el test para el final. En la **clase 064** se tratan las técnicas para clases desbalanceadas; la **065** estudia el umbral.

### Practicá antes de los ejercicios

1. TP = 30, FP = 10, FN = 20. Calculá precision y recall.
2. ¿Qué F1 corresponde a `P = 0.5` y `R = 0.5`?
3. Un modelo predice todo positivo. ¿Cuánto vale su recall?
4. En un tamizaje donde cada alarma se confirma con otro estudio, ¿qué priorizás?

**Respuestas**

1. `30/40 = 0.75` y `30/50 = 0.60`.
2. **0.5**.
3. **1.0** (si existen positivos); la precision cae a la proporción de positivos.
4. Recall, vigilando que la cantidad de alarmas sea atendible.

### Ideas para llevarte

- Empezá por los cuatro conteos.
- Precision juzga tus alarmas; recall, tu cobertura.
- La métrica se elige por el costo de equivocarse.
- Macro muestra mejor las clases raras que weighted.
- Ganar recall suele costar falsas alarmas.

## 📖 Definiciones y características

**TP / FP / TN / FN**
: **True Positive**: positivo real predicho positivo. **False Positive**: negativo real predicho positivo (error tipo I). **True Negative**: negativo real predicho negativo. **False Negative**: positivo real predicho negativo (error tipo II). Toda métrica binaria se deriva de estos cuatro.

**Confusion matrix**
: Tabla 2×2 (o k×k en multiclase) con counts de cada combinación (real, predicho). En sklearn las filas son la clase real y las columnas la predicha: `[[TN, FP], [FN, TP]]`.

**Precision** = TP / (TP + FP)
: De todo lo que predije positivo, ¿qué fracción acerté? Importa cuando un FP es caro (ej.: bloquear una transacción legítima, marcar email legítimo como spam).

**Recall** (sensitivity, TPR) = TP / (TP + FN)
: De todos los positivos reales, ¿qué fracción detecté? Importa cuando un FN es caro (ej.: no detectar un tumor, dejar pasar un fraude).

**F1** = 2 · (P · R) / (P + R)
: Media armónica de precision y recall. Penaliza fuerte cuando una de las dos es baja. Default razonable cuando no hay preferencia clara entre FP y FN.

**F-beta** = (1 + β²) · (P · R) / (β² · P + R)
: F1 generalizada. **β > 1** pondera más recall (β=2 → recall pesa 4× más que precision). **β < 1** pondera más precision (β=0.5). Útil cuando el costo de FP y FN es asimétrico pero ambos importan.

**Accuracy** = (TP + TN) / (TP + TN + FP + FN)
: Fracción total de aciertos. **Engañosa con clases desbalanceadas**: con 99% negativos, predecir "todo negativo" da 99% accuracy con cero recall. Reservala para problemas balanceados.

**`class_weight`**
: Hiperparámetro de varios clasificadores de sklearn (no de todos: `KNeighborsClassifier`, por ejemplo, no lo tiene). `'balanced'` calcula pesos inversamente proporcionales a la frecuencia. También acepta dict `{0: 1, 1: 10}` para control manual. Modifica la función de pérdida, no el dataset.

## 📂 Dataset / recursos

- **MNIST 5-vs-not-5** (binarizado): clásico de Géron cap. 3. Imbalance ~10% positivo.
- **Credit card fraud** (Kaggle, opcional): ~0.17% positivo, ideal para ver SMOTE en acción.
- Sintético con `make_classification(weights=[0.99, 0.01])` para experimentar sin descargar.

## 🧪 Ejercicios

**1.** **Confusion matrix a mano.** Dado `y_true = [0,1,1,0,1,1,0,0,1,0]` y `y_pred = [0,1,0,0,1,1,1,0,1,0]`: calculá TP/FP/TN/FN, precision, recall y F1 con lápiz y papel. Verificá con `sklearn.metrics`.

**2.** **MNIST 5-detector.** Entrená `SGDClassifier` sobre MNIST binarizado (5 vs no-5). Mostrá confusion matrix con `ConfusionMatrixDisplay` y reportá precision, recall y F1.

**3.** **`classification_report` multiclase.** Sobre MNIST completo (10 clases) con `LogisticRegression`, imprimí `classification_report`. Identificá qué dígito tiene peor recall y por qué (mirá la confusion matrix).

**4.** **Class imbalance con `class_weight`.** Generá un dataset con `make_classification(n_samples=10000, weights=[0.99, 0.01], random_state=42)`. Entrená dos `LogisticRegression`: una sin `class_weight` y otra con `class_weight='balanced'`. Compará recall de la clase minoritaria.

**5.** **SMOTE dentro de Pipeline.** Mismo dataset que el ejercicio 4. Armá un `imblearn.pipeline.Pipeline` con `SMOTE` + `LogisticRegression`, evaluá con `cross_val_score(scoring='f1')` y compará contra `class_weight='balanced'`. Verificá que SMOTE solo se aplica al train fold (leelo en docs).

## 📝 Homework verificable

Notebook sobre el dataset sintético desbalanceado (~1% positivo) que: (a) entrene baseline `LogisticRegression` y reporte confusion matrix + classification_report; (b) repita con `class_weight='balanced'`; (c) arme Pipeline con SMOTE; (d) haga threshold tuning con `precision_recall_curve` sobre val set maximizando F1; (e) tabla comparativa de F1 y recall de la clase minoritaria para las 4 estrategias (baseline, class_weight, SMOTE, threshold tuning).

**Criterio de aceptación:** las 4 estrategias documentadas, F1 de la clase minoritaria del mejor enfoque mayor que el del baseline (comparar valores absolutos: el baseline puede dar 0), y SMOTE aplicado **solo** dentro de Pipeline (chequear en código que no aparece `SMOTE().fit_resample(X, y)` sobre el dataset completo antes del split).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Accuracy 99% pero el modelo "no detecta nada" | Clases desbalanceadas + métrica equivocada. **Fix**: mirá recall y F1 de la clase minoritaria, no accuracy. Usá `class_weight='balanced'` y/o threshold tuning. |
| Aplicar `SMOTE().fit_resample(X, y)` antes del `train_test_split` | **Data leakage**: vecinos sintéticos se construyen viendo el test set. Métricas infladas. **Fix**: SMOTE solo dentro de `imblearn.pipeline.Pipeline`, que lo aplica únicamente al train fold. |
| `precision_score` lanza `UndefinedMetricWarning` con valor 0 | No hubo predicciones positivas (TP+FP=0). **Fix**: bajá el threshold con `predict_proba` o usá `class_weight='balanced'`. El warning indica que el modelo nunca activa esa clase. |
| Confunden ejes de la confusion matrix | En sklearn las **filas son la clase real** y las **columnas la predicha**. **Fix**: `ConfusionMatrixDisplay` lo etiqueta. En papers a veces es al revés — siempre verificá los labels. |
| Usar F1 cuando el costo de FP y FN es muy distinto | F1 trata ambos errores como equivalentes. **Fix**: usá `F-beta` con β>1 si recall importa más (medicina, fraude) o β<1 si precision importa más (spam, alertas). |

## ❓ Preguntas frecuentes

**❓ ¿SMOTE, `class_weight` o threshold tuning?**

Empezá siempre por **`class_weight='balanced'`** — es gratis, no toca el dataset, no genera leakage. Si no alcanza, sumá **threshold tuning** (también gratis, solo cambia el corte sobre `predict_proba`). Recurrí a **SMOTE/ADASYN** cuando los dos anteriores no rinden y sospechás que el modelo no separa bien la frontera de decisión. Ojo: SMOTE no es magia — en datasets tabulares ruidosos a veces empeora.

**❓ ¿Precision o recall?**

Depende del costo asimétrico: si un **FN es caro** (no detectar un cáncer, dejar pasar un fraude) → priorizá **recall**. Si un **FP es caro** (bloquear cliente legítimo, marcar email serio como spam) → priorizá **precision**. Cuando no hay preferencia clara, usá F1.

**❓ ¿`macro avg` o `weighted avg` en multiclase?**

**`macro avg`** = promedio simple por clase (todas pesan igual). Útil cuando te importan todas las clases por igual, incluyendo las raras. **`weighted avg`** = promedio ponderado por soporte (clases mayoritarias pesan más). Útil cuando refleja el costo real del negocio. En problemas desbalanceados **macro avg** es más honesto.

**❓ ¿Por qué F1 es media armónica y no aritmética?**

Porque la armónica **penaliza fuerte los valores bajos**. Si precision=1.0 y recall=0.0, la media aritmética da 0.5 (engañosa); la armónica da 0. F1 te obliga a que **ambas** sean razonables.

**❓ ¿El umbral 0.5 es óptimo?**

Casi nunca — es el default de `predict()` pero no tiene base teórica. Con `precision_recall_curve` sobre un set de validación encontrás el umbral que maximiza F1 (o F-beta, o la métrica de negocio). En problemas desbalanceados moverlo suele dar más mejora que cambiar de modelo.

## 🔗 Referencias

- Géron, **cap. 3** — *Performance Measures*, *Confusion Matrix*, *Precision and Recall*, *The Precision/Recall Trade-off*.
- [scikit-learn — Classification metrics](https://scikit-learn.org/1.8/modules/model_evaluation.html#classification-metrics)
- [imbalanced-learn — User guide](https://imbalanced-learn.org/0.14/user_guide.html)
- [imbalanced-learn — SMOTE](https://imbalanced-learn.org/0.14/references/generated/imblearn.over_sampling.SMOTE.html)
- Chawla et al. (2002), *SMOTE: Synthetic Minority Over-sampling Technique*, JAIR 16.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-063-metricas-confusion-matrix-precision-recall-f1-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-063-metricas-confusion-matrix-precision-recall-f1-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 064 — Class imbalance: SMOTE, ADASYN, class_weight, threshold tuning](../064-class-imbalance-smote-adasyn-class-weight/README.md)
