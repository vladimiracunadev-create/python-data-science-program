# Clase 065 — Precision/Recall tradeoff

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 3**. ⏱️ Duración estimada: **50 min**.
> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno entienda que **no se puede maximizar precision y recall al mismo tiempo**: mover el threshold de decisión sube uno y baja el otro. La clase enseña a usar `decision_function` + `precision_recall_curve` para elegir el threshold según el costo del negocio, no según el default de `0`.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Explicar el tradeoff** entre precision y recall en términos del threshold del clasificador.
2. **Obtener scores crudos** con `decision_function(X)` (o `predict_proba`) en vez de quedarse con `predict`.
3. **Calcular la curva** con `precision_recall_curve(y_true, scores)` y graficarla.
4. **Elegir un threshold** que cumpla una restricción del negocio (ej: precision ≥ 90%).
5. **Reportar `average_precision_score`** como métrica resumen única de la curva.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Threshold de decisión: el default `0` no es sagrado | Define cuántos FP y FN tolerás. |
| 2 | `decision_function` vs `predict_proba` vs `predict` | El primero devuelve score crudo, el último ya aplicó threshold. |
| 3 | `precision_recall_curve` | Te da los 3 arrays: precision, recall, thresholds. |
| 4 | Elegir threshold según restricción de negocio | "Precision ≥ 90%" o "Recall ≥ 95%" — depende del costo. |
| 5 | `average_precision_score` (AP) | Resumen escalar del área bajo la curva PR. |
| 6 | Cuándo PR > ROC | Datasets muy desbalanceados (la próxima clase lo cierra). |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Score | Número que el modelo asigna a cada caso: cuanto más alto, más "positivo" le parece. |
| Umbral | Corte sobre el score que convierte el número en una decisión. |
| Precision | De lo que marqué como positivo, qué fracción lo era. |
| Recall | De los positivos que existen, qué fracción encontré. |
| Average precision (AP) | Resumen de la curva precision-recall en un solo número. |

**Recorrido de la lección:** el problema → la intuición → diez casos a mano → la curva en código → elegir el umbral → diagnóstico → práctica.

### 1. El problema

`predict` devuelve "sí" o "no", pero por dentro hay un score continuo y un corte fijo. Ese corte (0 en `decision_function`, 0.5 en la probabilidad de un clasificador binario) no sabe cuánto te cuesta cada tipo de error.

### 2. La intuición

Es una red de pesca. Con la malla ancha (umbral alto) sacás casi solo peces grandes, pero se escapan muchos. Con la malla fina (umbral bajo) no se escapa casi ninguno, pero también juntás basura. Cambiar la malla no mejora tu forma de pescar: solo cambia qué error preferís.

### 3. Diez casos que se siguen a mano

Diez correos ordenados por score. `1` = spam real.

| Score | −3 | −2 | −1 | −0.5 | 0.2 | 0.6 | 1 | 1.5 | 2 | 3 |
|---|---|---|---|---|---|---|---|---|---|---|
| Real | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 1 |

![Diez casos ordenados por score y cuatro umbrales con su precision y recall](img/umbral-diez-casos.svg)

Se predice positivo lo que está **por encima** del umbral. Hay 5 positivos reales.

| Umbral | Marcados | TP | FP | Precision | Recall |
|---|---|---|---|---|---|
| −1 | 7 | 5 | 2 | 5/7 = 0.71 | 5/5 = 1.00 |
| 0 | 6 | 4 | 2 | 4/6 = 0.67 | 4/5 = 0.80 |
| 0.8 | 4 | 3 | 1 | 3/4 = 0.75 | 3/5 = 0.60 |
| 1.2 | 3 | 3 | 0 | 3/3 = 1.00 | 3/5 = 0.60 |

Dos reglas distintas:

- Al subir el umbral, el recall **nunca sube**: solo podés perder positivos.
- La precision **tiende** a subir, pero puede bajar. De −1 a 0 pasó de 0.71 a 0.67, porque el caso que salió de la lista era spam de verdad.

El AP se calcula como `Σ (R_n − R_{n−1})·P_n`: recorre los casos de mayor a menor score y suma la precision cada vez que aparece un positivo nuevo.

```python
import numpy as np
from sklearn.metrics import average_precision_score, precision_score, recall_score

scores = np.array([-3, -2, -1, -0.5, 0.2, 0.6, 1, 1.5, 2, 3])
real = np.array([0, 0, 0, 1, 0, 1, 0, 1, 1, 1])

for umbral in [-1, 0, 0.8, 1.2]:
    pred = scores > umbral
    print(umbral, round(precision_score(real, pred), 2), round(recall_score(real, pred), 2))
print("AP =", round(average_precision_score(real, scores), 3))   # 0.903
```

A mano: los positivos, de mayor a menor score, aparecen con precision `1, 1, 1, 4/5 y 5/7`; cada uno suma 0.2 de recall, así que el AP es su promedio: 0.903.

### 4. La curva completa, sin hacer trampa

Ahora con datos reales incluidos en scikit-learn: los dígitos 8×8, con la tarea "¿es un 5?". Cada score se calcula con un modelo que **no vio** esa fila (`cross_val_predict`).

```python
from sklearn.datasets import load_digits
from sklearn.linear_model import SGDClassifier
from sklearn.metrics import precision_recall_curve
from sklearn.model_selection import cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_digits(return_X_y=True)
y5 = (y == 5)
modelo = make_pipeline(StandardScaler(), SGDClassifier(random_state=42))
s = cross_val_predict(modelo, X, y5, cv=3, method="decision_function")

precisiones, recalls, umbrales = precision_recall_curve(y5, s)
print("prevalencia:", round(y5.mean(), 3))
print("AP:", round(average_precision_score(y5, s), 3))
print("umbral 0 -> P", round(precision_score(y5, s > 0), 3),
      "R", round(recall_score(y5, s > 0), 3))
print("largos:", len(precisiones), len(recalls), len(umbrales))
print("veces que la precision baja al subir el umbral:", (np.diff(precisiones) < 0).sum())
```

La prevalencia es 0.101 y el AP 0.970. Un modelo que ordena al azar tendría un AP cercano a la prevalencia, así que la referencia **no es 0.5**.

![Precision y recall en función del umbral para el detector de cincos](img/precision-recall-umbral.svg)

Los arrays `precisiones` y `recalls` tienen un elemento más que `umbrales`: se agrega el punto final `precision = 1, recall = 0`. Por eso para graficar contra el umbral usás `[:-1]`.

### 5. Elegir el umbral desde el negocio

Supongamos que el requisito es "precision de al menos 0.95". Entre todos los umbrales que lo cumplen, querés el de mayor recall: el primero de la lista.

```python
cumple = precisiones[:-1] >= 0.95
assert cumple.any(), "ningún umbral alcanza la precision pedida"
i = np.argmax(cumple)                 # primer True = umbral más bajo
elegido = umbrales[i]
pred = s >= elegido                   # >= como lo define precision_recall_curve
print(round(elegido, 1), round(precision_score(y5, pred), 3),
      round(recall_score(y5, pred), 3))
```

Sale un umbral de −16.5, con precision 0.953 y recall 0.896. Dos enseñanzas:

- El umbral es **negativo** y está lejos de 0: los scores de `decision_function` no tienen escala fija.
- El corte por defecto daba precision 0.968 y recall 0.835. Como solo pedías 0.95, podías ganar unos seis puntos de recall.

El `assert` importa: si nadie cumple, `np.argmax` de puros `False` devuelve 0 y te quedarías con un umbral que no sirve, sin ningún aviso.

Ojo: el umbral se eligió y se midió sobre las mismas predicciones. Para el número que vas a informar, confirmalo en un test que no participó.

### 6. Diagnóstico y cuándo usarlo

- **El recall cae a pique con poca ganancia de precision:** los scores de ambas clases se superponen; mejorá features o modelo.
- **La curva es muy dentada:** hay pocos positivos y cada uno pesa mucho; desconfiá de los decimales.
- **La precision exigida no se alcanza de forma estable:** no se arregla moviendo el umbral; hace falta mejor señal.
- **No necesitás decidir (solo ordenar una cola de revisión):** usá los scores y revisá de arriba hacia abajo.

`predict_proba` también sirve como score, pero que esté entre 0 y 1 no garantiza que sea una probabilidad bien calibrada (clase 076). En la **clase 066** se mira el mismo barrido de umbrales con otros ejes: la curva ROC.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. En la tabla de diez casos, ¿qué precision y recall da el umbral 2.5?
2. ¿Puede el recall subir al subir el umbral?
3. Un filtro de spam manda a la papelera sin revisión. ¿Qué métrica protegés?
4. Con prevalencia 0.01, ¿un AP de 0.30 es malo?

**Respuestas**

1. Solo queda el caso de score 3, que es positivo: precision 1.00 y recall 0.20.
2. No: el conjunto de marcados solo puede achicarse.
3. La precision, porque un falso positivo es un correo legítimo perdido.
4. Es unas 30 veces mejor que ordenar al azar; si alcanza depende del costo de cada error.

### Ideas para llevarte

- El modelo produce scores; la decisión la ponés vos con el umbral.
- Recall baja de forma monótona; precision no necesariamente.
- El umbral se elige por requisito o costo, no por costumbre.
- Elegí con scores fuera de la muestra y confirmá en un test aparte.

## 📖 Definiciones y características

**`decision_function(X)`**
: Devuelve el **score crudo** del clasificador (en SGD lineal y SVM, proporcional a la distancia firmada a la frontera —en SVM con kernel, en el espacio del kernel—, no la distancia en sí). Valores > threshold → clase positiva. El default de `predict` es threshold = 0.

**Threshold de decisión**
: Punto de corte sobre el score. Subirlo → menos positivos predichos → el recall baja o se mantiene y la precision **tiende** a subir (puede bajar en algún tramo). Bajarlo → el recall sube o se mantiene y la precision tiende a bajar.

**`precision_recall_curve(y_true, scores)`**
: Devuelve `(precisions, recalls, thresholds)` para todos los thresholds posibles. Notar que `precisions` y `recalls` tienen un elemento más que `thresholds` (el extremo donde recall=0).

**`precision_score(y_true, y_pred)`**
: `TP / (TP + FP)`. "De los que predije positivos, cuántos lo eran". Costo de FP alto → maximizar precision.

**`recall_score(y_true, y_pred)`**
: `TP / (TP + FN)`. "De los positivos reales, cuántos encontré". Costo de FN alto (cáncer, fraude) → maximizar recall.

**`average_precision_score(y_true, scores)` (AP)**
: Área bajo la curva precision-recall, calculada como promedio ponderado de precisions en cada threshold. Métrica resumen — mejor que F1 cuando hay desbalance fuerte.

**`cross_val_predict(..., method='decision_function')`**
: Variante de `cross_val_predict` que devuelve scores crudos en vez de labels. Imprescindible para construir la curva PR sin leakage.

## 📂 Dataset / recursos

MNIST (clasificador binario "es el 5 vs no") — mismo dataset que la clase 062. Permite reusar el `SGDClassifier` ya entrenado.

## 🧪 Ejercicios

**1.** **Score crudo.** Entrená `SGDClassifier` sobre MNIST binario "es 5". Para una imagen concreta, llamá `sgd.decision_function([X[0]])` y compará con `sgd.predict([X[0]])`. Mostrá que `predict` es `decision_function > 0`.

**2.** **Curva PR.** Con `cross_val_predict(sgd, X_train, y_train_5, cv=3, method='decision_function')` obtené `y_scores`. Pasalos a `precision_recall_curve` y graficá precision y recall **vs threshold** en el mismo eje.

**3.** **Threshold para precision ≥ 90%.** Encontrá el threshold mínimo que garantice `precision >= 0.90`. Pista: `ok = precisions[:-1] >= 0.90`; comprobá `ok.any()` y usá `thresholds[np.argmax(ok)]` (sin la comprobación, `argmax` devuelve 0 aunque nada cumpla). Aplicalo: `y_pred_90 = (y_scores >= threshold_90)` y verificá precision y recall resultantes.

**4.** **Curva precision vs recall.** Graficá `precision` (eje Y) contra `recall` (eje X) — la forma canónica de la curva PR. Marcá el punto correspondiente al threshold por default (0).

**5.** **Average precision.** Calculá `average_precision_score(y_train_5, y_scores)`. Compará con el F1 que sacaste en la clase 063. ¿Cuál te parece más informativo?

## 📝 Homework verificable

Notebook con MNIST binario (es 5 vs no): (a) entrenar `SGDClassifier`; (b) obtener `y_scores` con `cross_val_predict(method='decision_function')`; (c) graficar las dos curvas (precision/recall vs threshold y precision vs recall); (d) encontrar el threshold que da precision ≥ 90% y reportar el recall en ese punto; (e) reportar `average_precision_score`.

**Criterio de aceptación:** El threshold elegido para precision ≥ 90% verifica esa cota cuando se aplica sobre `y_scores`. Las dos curvas están graficadas con ejes etiquetados.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `precisions` y `thresholds` tienen distinto largo y rompe el plot | Es por diseño: `precision_recall_curve` devuelve `len(thresholds)+1` elementos en precision/recall. **Fix**: graficá `precisions[:-1]` y `recalls[:-1]` contra `thresholds`. |
| Usás `predict` y querés mover el threshold | `predict` ya colapsó el score a label. **Fix**: usá `decision_function` (o `predict_proba`) y aplicá vos el threshold con `(scores >= t)`. |
| Sacaste la curva con `y_pred` en vez de `y_scores` | La curva PR necesita scores continuos, no labels. **Fix**: `cross_val_predict(..., method='decision_function')`. |
| Threshold elegido sobre train, no sobre validación | Overfitting del threshold. **Fix**: elegí threshold con `cross_val_predict` (out-of-fold) o con un split de validación dedicado. |
| Modelos sin `decision_function` (ej: `RandomForestClassifier`) | No todos los estimadores la exponen. **Fix**: usá `predict_proba(X)[:, 1]` como score equivalente. |

## ❓ Preguntas frecuentes

**❓ ¿Precision o recall — cuál priorizo?**

Depende del **costo asimétrico**. Filtro de spam: un FP (mail bueno marcado como spam) cuesta más que un FN → priorizá precision. Detección de cáncer: un FN (cáncer no detectado) cuesta vidas → priorizá recall. No hay respuesta universal, hay análisis de costos.

**❓ ¿`decision_function` o `predict_proba`?**

Son intercambiables a los fines de la curva PR (ambas son scores monótonos). `predict_proba` devuelve valores en [0,1] (más legibles, aunque no necesariamente calibrados); `decision_function` devuelve scores sin acotar. Para `SGDClassifier` usá `decision_function`; para `RandomForestClassifier` usá `predict_proba(X)[:, 1]`.

**❓ ¿Por qué la curva PR tiene esa forma escalonada?**

Cada salto corresponde a un sample que cambia de lado del threshold. Con N muestras hay hasta N thresholds distintos. En datasets chicos se nota más; con 10k+ samples se ve suave.

**❓ ¿F1 o average precision?**

**F1** es a un threshold fijo (típicamente 0.5) — útil cuando el threshold ya está definido. **Average precision** integra sobre todos los thresholds — útil para comparar modelos sin fijar threshold. Para selección de modelo, AP es más informativo.

**❓ ¿Y si la clase positiva es la minoría extrema (<1%)?**

Ahí la curva PR brilla y la ROC puede dar una impresión optimista. Lo cierra la clase 066 (ROC y AUC).

## 🔗 Referencias

- Géron, **cap. 3** § *Precision/Recall Tradeoff* y § *The ROC Curve*.
- [scikit-learn — `precision_recall_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.precision_recall_curve.html)
- [scikit-learn — `average_precision_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.average_precision_score.html)
- [scikit-learn — Precision-Recall example](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-065-precision-recall-tradeoff-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-065-precision-recall-tradeoff-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 066 — Curva ROC y AUC](../066-curva-roc-y-auc/README.md)
