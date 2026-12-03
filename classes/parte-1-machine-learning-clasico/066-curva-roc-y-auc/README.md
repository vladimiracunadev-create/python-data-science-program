# Clase 066 — Curva ROC y AUC

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 3** § *The ROC Curve*.
> ⏱️ Duración estimada: **50 min**.
> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno entienda qué mide la curva ROC, calcule el AUC con scikit-learn y sepa decidir cuándo ROC es la métrica adecuada y cuándo conviene usar Precision-Recall — sobre todo en datasets desbalanceados, donde un ROC alto puede convivir con una precision baja.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Construir** la curva ROC con `roc_curve` graficando TPR vs FPR a distintos umbrales.
2. **Calcular el AUC** con `roc_auc_score` e interpretar el valor (0.5 = azar, 1.0 = perfecto).
3. **Comparar dos clasificadores** superponiendo sus curvas ROC y eligiendo por AUC.
4. **Decidir ROC vs PR** según la prevalencia de la clase positiva.
5. **Evitar la trampa del desbalance**: reconocer cuándo un AUC alto esconde mala precisión.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | TPR (recall) y FPR | Los dos ejes de ROC; entender qué se gana y qué se paga al mover el umbral. |
| 2 | Curva ROC con `roc_curve` | Visualiza el trade-off completo, no un punto. |
| 3 | AUC con `roc_auc_score` | Resumen escalar e independiente del umbral. |
| 4 | Diagonal de azar y modelo perfecto | Referencias visuales obligatorias. |
| 5 | ROC vs Precision-Recall | En clases desbalanceadas, ROC pinta lindo y PR no perdona. |
| 6 | Comparación de modelos | Cómo elegir entre clasificadores con AUC + curva. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| TPR (recall) | De los positivos reales, qué fracción marqué. |
| FPR | De los negativos reales, qué fracción marqué por error. |
| Curva ROC | Todos los pares (FPR, TPR) que se obtienen al mover el umbral. |
| AUC | Área bajo la curva ROC, entre 0 y 1. |
| Prevalencia | Fracción de positivos. |

**Recorrido de la lección:** el problema → la intuición → la curva a mano → qué significa el AUC → código → el efecto del desbalance → diagnóstico → práctica.

### 1. El problema

Querés comparar dos modelos, pero precision y recall dependen del umbral: uno puede ganar con un corte y perder con otro. Hace falta mirar **todos los cortes a la vez**.

### 2. La intuición

Imaginá que ordenás a todos los pacientes del más sospechoso al menos sospechoso. Bajás por la lista y, cada vez que encontrás un enfermo, la curva **sube**; cada vez que encontrás un sano, **avanza a la derecha**. Un buen orden sube mucho antes de avanzar.

![Distribución de scores de dos clases y la curva ROC que resulta al mover el umbral](img/scores-y-roc.svg)

Cuanto menos se superponen las dos campanas, más se acerca la curva a la esquina superior izquierda. La diagonal es lo que logra, en promedio, un orden al azar.

### 3. La curva a mano

Diez casos de mayor a menor score (los mismos de la clase 065): 5 positivos (`P`) y 5 negativos (`N`).

| Score | 3 | 2 | 1.5 | 1 | 0.6 | 0.2 | −0.5 | −1 | −2 | −3 |
|---|---|---|---|---|---|---|---|---|---|---|
| Real | P | P | P | N | P | N | P | N | N | N |

Cada `P` sube `1/5 = 0.2`; cada `N` avanza `1/5 = 0.2` a la derecha.

1. Tres `P` seguidos: llegás a `(FPR 0, TPR 0.6)`.
2. Un `N`: `(0.2, 0.6)`. Un `P`: `(0.2, 0.8)`.
3. Un `N`: `(0.4, 0.8)`. Un `P`: `(0.4, 1.0)`.
4. Tres `N`: terminás en `(1, 1)`.

El área es la suma de las columnas: `0.2·0.6 + 0.2·0.8 + 0.6·1.0 = 0.88`.

**Segunda forma de calcularlo.** Formá todas las parejas (un positivo, un negativo): son `5·5 = 25`. Contá en cuántas el positivo tiene más score: 22. `22 / 25 = 0.88`. Eso es el AUC: la probabilidad de que un positivo al azar quede por encima de un negativo al azar (un empate cuenta medio).

```python
import numpy as np
from sklearn.metrics import roc_auc_score

s = np.array([3, 2, 1.5, 1, 0.6, 0.2, -0.5, -1, -2, -3])
y = np.array([1, 1, 1, 0, 1, 0, 1, 0, 0, 0])

pares = (s[y == 1][:, None] > s[y == 0][None, :])   # cada positivo contra cada negativo
print(pares.sum(), "de", pares.size, "->", pares.mean())
print("sklearn:", round(roc_auc_score(y, s), 2))
print("scores x100 + 7:", round(roc_auc_score(y, 100 * s + 7), 2))
```

El último resultado es igual: al AUC solo le importa el **orden**. Por eso sirve con probabilidades o con `decision_function`, y por eso **no dice nada sobre la calibración**.

### 4. Leer un punto de la curva

`roc_curve` devuelve tres arrays: FPR, TPR y el umbral de cada punto. Generamos scores sintéticos: 20.000 negativos centrados en 0 y 1.000 positivos centrados en 2.

```python
from sklearn.metrics import roc_curve

rng = np.random.default_rng(42)
s_neg = rng.normal(0, 1, 20000)
s_pos = rng.normal(2, 1, 1000)
s = np.r_[s_neg, s_pos]
y = np.r_[np.zeros(20000), np.ones(1000)]

fpr, tpr, umbrales = roc_curve(y, s)
i = np.argmax(tpr >= 0.80)                  # primer umbral que logra 80 % de recall
print("AUC:", round(roc_auc_score(y, s), 3))
print("umbral", round(umbrales[i], 2), "TPR", round(tpr[i], 3), "FPR", round(fpr[i], 3))

j = np.argmax(tpr - fpr)                    # índice de Youden
print("Youden: umbral", round(umbrales[j], 2), "TPR", round(tpr[j], 2), "FPR", round(fpr[j], 2))
```

El índice de Youden trata igual a una unidad de TPR y a una de FPR. Es un criterio razonable si no tenés costos; si los tenés, usá los costos.

### 5. Por qué el desbalance cambia la historia

TPR se calcula solo con positivos y FPR solo con negativos. Si multiplicás la cantidad de negativos sin cambiar cómo puntúa el modelo, la curva ROC esperada **es la misma**. La precision no.

A mano, con TPR 0.80, FPR 0.05 y 100 positivos:

| Negativos | TP | FP | Precision |
|---|---|---|---|
| 100 | 80 | 5 | 0.94 |
| 10.000 | 80 | 500 | 0.14 |

![La curva ROC casi no cambia con la prevalencia y la curva precision-recall sí](img/roc-vs-pr.svg)

```python
from sklearn.metrics import average_precision_score

for n_neg in [1000, 20000]:                 # mismos positivos, más negativos
    s = np.r_[s_neg[:n_neg], s_pos]
    y = np.r_[np.zeros(n_neg), np.ones(1000)]
    print(f"prevalencia {y.mean():.3f}  AUC {roc_auc_score(y, s):.3f}  "
          f"AP {average_precision_score(y, s):.3f}")
```

El AUC casi no se mueve y el AP cae claramente al bajar la prevalencia de 0.5 a 0.048. La curva ROC no miente: responde otra pregunta. Si lo que te importa es cuántas alarmas son verdaderas, mirá la curva precision-recall.

### 6. Diagnóstico, cuándo usarlo y qué sigue

- **AUC cercano a 0.5:** el score no ordena; revisá features y etiquetas.
- **AUC muy por debajo de 0.5:** sospechá un error de signo, de columna de `predict_proba` o de codificación de etiquetas. Encontralo antes de "invertir y seguir".
- **AUC sospechosamente cercano a 1:** buscá fuga de datos.
- **Dos curvas que se cruzan:** el ganador depende de la zona en la que vas a operar; el área sola no alcanza.

Usá ROC AUC para comparar la capacidad de ordenar, sobre todo si te importan ambas clases. Complementala con AP cuando los positivos sean raros. Para desplegar, igual tenés que fijar un umbral.

En la **clase 067** dejamos el caso binario: más de dos clases, varias etiquetas y varias salidas.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Qué punto de la curva ROC corresponde a marcar **todo** como positivo?
2. Si todos los positivos tienen más score que todos los negativos, ¿cuánto vale el AUC?
3. Aplicás una sigmoide a los scores. ¿Cambia el AUC?
4. Con FPR 0.01 y un millón de negativos, ¿cuántas falsas alarmas hay?

**Respuestas**

1. `(1, 1)`.
2. 1.0.
3. No: la sigmoide es creciente y conserva el orden (salvo redondeos que generen empates).
4. 10.000, aunque 0.01 parezca poco.

### Ideas para llevarte

- La curva ROC resume todos los umbrales.
- El AUC mide orden, no calibración.
- La prevalencia no mueve la ROC esperada, pero sí la precision.
- Antes de desplegar, mirá el punto de operación en cantidades absolutas.

## 📖 Definiciones y características

**TPR (True Positive Rate / Recall / Sensibilidad)**
: Proporción de positivos reales correctamente detectados. `TPR = TP / (TP + FN)`. Es el eje Y de ROC.

**FPR (False Positive Rate)**
: Proporción de negativos reales clasificados erróneamente como positivos. `FPR = FP / (FP + TN) = 1 - especificidad`. Es el eje X de ROC.

**Curva ROC (Receiver Operating Characteristic)**
: Gráfico de TPR vs FPR barriendo todos los umbrales de decisión. Cada punto es un umbral. Cuanto más cerca del vértice superior izquierdo, mejor.

**AUC (Area Under the Curve)**
: Área bajo la curva ROC. Probabilidad de que el modelo asigne mayor score a un positivo aleatorio que a un negativo aleatorio. `0.5` = azar, `1.0` = perfecto, `<0.5` = ordena peor que el azar (revisá signo, columna y etiquetas).

**Diagonal de azar**
: Línea y = x. Representa un clasificador que adivina al azar. Toda curva ROC útil va por encima de esta diagonal.

**Curva Precision-Recall (PR)**
: Alternativa a ROC para clases desbalanceadas. Grafica precision vs recall. No incluye TN, por lo que es insensible al inflado por la clase mayoritaria.

**ROC vs PR — regla práctica**
: Usá **ROC** cuando las clases están balanceadas o te importan ambas por igual. Usá **PR** cuando la clase positiva es rara (fraude, enfermedad, clicks) y los falsos positivos en una clase abundante distorsionan el FPR.

## 📂 Dataset / recursos

- `sklearn.datasets.fetch_openml('mnist_784')` con el clasificador binario "es un 5" (Géron cap. 3), naturalmente desbalanceado (~10% positivos).
- Opcional: dataset sintético desbalanceado vía `make_classification(weights=[0.99, 0.01])` para ver el contraste ROC vs PR en extremo.

## 🧪 Ejercicios

**1.** **Scores y curva ROC.** Entrená un `SGDClassifier` sobre "es un 5", obtené scores con `cross_val_predict(..., method='decision_function')` y graficá la curva ROC con `roc_curve`.

**2.** **AUC.** Calculá `roc_auc_score(y_true, y_scores)`. Interpretá el valor en una línea.

**3.** **Comparar dos modelos.** Entrená un `RandomForestClassifier` (usá `predict_proba`, columna 1) y superponé ambas curvas ROC en un mismo plot. Elegí el mejor por AUC.

**4.** **ROC vs PR en desbalance.** Generá `make_classification(weights=[0.99, 0.01], n_samples=10_000)`, entrená un modelo decente y graficá lado a lado curva ROC y curva PR (`precision_recall_curve`). Mostrá cómo ROC sigue "linda" mientras PR revela la pobreza real.

**5.** **Punto operativo.** Sobre la curva ROC del ejercicio 1, encontrá el umbral que maximiza `TPR - FPR` (índice de Youden) y reportá precision y recall en ese punto.

## 📝 Homework verificable

Notebook con dataset "es un 5" de MNIST: (a) entrenar SGD y RandomForest; (b) graficar ambas ROC superpuestas con AUC en la leyenda; (c) graficar las dos curvas PR con `average_precision_score` en la leyenda; (d) tabla final con AUC y AP por modelo; (e) párrafo de 3-4 líneas eligiendo el ganador y justificando con qué métrica decidiste y por qué (pista: prevalencia ≈ 10%).

**Criterio de aceptación:** El notebook corre end-to-end. Ambas curvas en un mismo eje. La conclusión menciona explícitamente el desbalance y por qué PR/AP puede ser preferible a ROC/AUC.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| AUC = 0.99 pero la precision real es 0.10 | Clase muy desbalanceada — el FPR sigue bajo porque los TN son enormes, pero la precisión sufre. **Fix**: reportá también AP (`average_precision_score`) y mirá la curva PR. |
| `roc_auc_score` lanza `ValueError: y should be a 1d array` | Le pasaste `predict_proba` entero (matriz N×2) en lugar de la columna de la clase positiva. **Fix**: `model.predict_proba(X)[:, 1]`. |
| Curva ROC "escalonada" rara con `predict` | Estás pasando etiquetas duras (0/1) en lugar de scores continuos. **Fix**: `decision_function` o `predict_proba`. |
| AUC < 0.5 | El modelo está invertido o pasaste la columna 0 de `predict_proba`. **Fix**: usá columna 1, si sigue <0.5, revisá la codificación de etiquetas y el pipeline antes de invertir nada. |
| Comparo modelos solo por AUC y elijo mal | AUC promedia sobre todos los umbrales, incluso los que nunca vas a usar. **Fix**: definí umbral operativo (p.ej. recall ≥ 0.9) y compará precision en ese punto, no solo AUC. |

## ❓ Preguntas frecuentes

**❓ ¿ROC o Precision-Recall?**

Si la clase positiva es **rara** (<10-20%) o te importa específicamente cómo te va con los positivos, usá **PR**. ROC incluye TN en el denominador del FPR y con muchos TN el FPR queda artificialmente bajo aunque la precision sea malísima. En clases balanceadas o cuando importan ambas clases por igual, ROC está bien.

**❓ ¿Qué AUC se considera "bueno"?**

Depende del dominio. Regla gruesa: `0.5` azar, `0.7` aceptable, `0.8` bueno, `0.9+` excelente, `1.0` sospechá data leakage. En medicina o fraude a veces `0.95` es lo mínimo aceptable.

**❓ ¿Puedo usar AUC con multiclase?**

Sí: `roc_auc_score(..., multi_class='ovr')` (one-vs-rest) o `'ovo'` (one-vs-one). Pero para multiclase suele ser más informativo mirar la matriz de confusión y métricas por clase.

**❓ ¿`decision_function` o `predict_proba`?**

Da igual para ROC/AUC — ROC depende del **orden** de los scores, no de su escala. `decision_function` devuelve scores no calibrados (puede ser negativo), `predict_proba` devuelve probabilidades en `[0, 1]`. Si tu modelo no tiene `predict_proba` (como `SGDClassifier` default), usá `decision_function`.

**❓ ¿Cómo elijo el umbral final si AUC es independiente del umbral?**

AUC sirve para **comparar modelos**. Para deployar tenés que elegir umbral según el costo de FP vs FN en tu dominio. Métodos: índice de Youden (`max(TPR - FPR)`), restricción tipo "recall ≥ 0.95 y maximizá precision", o análisis de costo explícito.

## 🔗 Referencias

- Géron, **cap. 3** § *The ROC Curve* y § *Precision/Recall Trade-off*.
- [scikit-learn — `roc_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_curve.html)
- [scikit-learn — `roc_auc_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.roc_auc_score.html)
- [scikit-learn — *Precision-Recall vs ROC*](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_precision_recall.html)
- Saito & Rehmsmeier (2015), *The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-066-curva-roc-y-auc-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-066-curva-roc-y-auc-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 067 — Clasificación multiclase, multilabel, multioutput](../067-clasificacion-multiclase-multilabel-multioutput/README.md)
