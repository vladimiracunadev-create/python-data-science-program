# Clase 068 — Análisis de errores

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 3** § *Error Analysis*. ⏱️ Duración estimada: **60 min**.
>
> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno deje de mirar el accuracy global y empiece a auditar **dónde** se equivoca un clasificador: confusion matrix normalizada por fila, pares de clases confundidas, inspección visual de ejemplos mal clasificados, y el loop de *error analysis* como puerta de entrada al *data-centric AI* (mejorar datos, no solo modelos).

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Construir y normalizar** una confusion matrix por fila (recall por clase) y leerla sin confundir filas con columnas.
2. **Identificar pares de clases confundidas** ordenando los off-diagonals normalizados de mayor a menor.
3. **Inspeccionar visualmente** ejemplos mal clasificados (hard examples) para formular hipótesis de causa raíz.
4. **Decidir** si la próxima iteración mejora el modelo (features, regularización, capacidad) o mejora los datos (relabel, augmentación, balancear).
5. **Ejecutar el error analysis loop**: entrenar → matriz → slices → hipótesis → fix → re-entrenar.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Confusion matrix cruda vs normalizada por fila | Sin normalizar, las clases mayoritarias tapan todo. |
| 2 | Off-diagonals: qué clase se confunde con cuál | El error no es uniforme; suele haber 2-3 pares dominantes. |
| 3 | Inspección visual de hard examples | Te dice si es ruido de label, ambigüedad real o falta de capacidad. |
| 4 | Slice analysis (error por subgrupo) | Accuracy global oculta sesgos por subpoblación. |
| 5 | Data-centric AI: cuándo arreglar datos | Más barato y efectivo que tunear hiperparámetros. |
| 6 | Error analysis loop | Workflow iterativo y reproducible. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Matriz de confusión | Tabla de conteos: filas = clase real, columnas = clase predicha. |
| Normalizar por fila | Dividir cada fila por su total, para leer fracciones de cada clase real. |
| Slice | Subconjunto de los datos definido por una característica. |
| Hard example | Caso que el modelo falla o resuelve con muchas dudas. |
| Predicción out-of-fold | Predicción hecha por un modelo que no entrenó con esa fila. |

**Recorrido de la lección:** el problema → la intuición → una matriz a mano → matriz real → ranking de confusiones → inspección y slices → qué cambiar → práctica.

### 1. El problema

"92 % de accuracy" no te dice qué arreglar. Puede ser un error repartido parejo o una sola clase que anda mal. Son dos problemas distintos con soluciones distintas.

### 2. La intuición

Un médico no dice "el paciente está al 92 %": busca **dónde** duele. El análisis de errores es la historia clínica del modelo: ubicar, mirar de cerca, proponer una causa y probar un tratamiento.

![Ciclo de análisis de errores: medir, ubicar, inspeccionar, formular una hipótesis e intervenir](img/ciclo.svg)

### 3. Una matriz a mano

Tres clases con distinto tamaño:

| Real \ Predicho | A | B | C | Total |
|---|---|---|---|---|
| A | 900 | 50 | 50 | 1000 |
| B | 10 | 80 | 10 | 100 |
| C | 2 | 8 | 10 | 20 |

El accuracy es `(900 + 80 + 10) / 1120 = 0.88`. Ahora dividí cada fila por su total:

| Real \ Predicho | A | B | C |
|---|---|---|---|
| A | 0.90 | 0.05 | 0.05 |
| B | 0.10 | 0.80 | 0.10 |
| C | 0.10 | 0.40 | 0.50 |

Aparece lo escondido: **C solo se reconoce la mitad de las veces**, y el 40 % de las veces se toma por B. En conteos, ese error son 8 casos, menos que los 50 de A hacia B. Las dos vistas importan: la fracción dice qué clase está peor; el conteo, cuántos casos podrías recuperar.

La diagonal normalizada es el **recall** por clase. Si dividieras por columna, la diagonal sería la precision.

### 4. Una matriz real

Dígitos 8×8 con regresión logística. Usamos `cross_val_predict` para que cada fila tenga una predicción honesta.

```python
import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import cross_val_predict

X, y = load_digits(return_X_y=True)
X = X / 16
modelo = LogisticRegression(C=0.1, max_iter=3000)
proba = cross_val_predict(modelo, X, y, cv=5, method="predict_proba")
pred = proba.argmax(axis=1)

cm = confusion_matrix(y, pred)
cm_norm = cm / cm.sum(axis=1, keepdims=True)     # cada fila suma 1
print("accuracy:", round(np.mean(pred == y), 3), "errores:", np.sum(pred != y))
print("recall por clase:", np.diag(cm_norm).round(2))
```

El accuracy es 0.919 (146 errores), pero el recall por clase va de 0.79 (el 8) a 0.98 (el 0).

Para ver los errores, se pone la diagonal en cero **en una copia** (después de esto las filas ya no suman 1):

```python
errores = cm_norm.copy()
np.fill_diagonal(errores, 0)
for k in np.argsort(errores, axis=None)[::-1][:5]:
    i, j = np.unravel_index(k, errores.shape)
    print(f"real={i} -> pred={j}: {errores[i, j]:.1%} ({cm[i, j]} de {cm[i].sum()})")
```

![Mapa de calor de los errores normalizados por fila en los dígitos](img/matriz-errores.svg)

Encabeza `8 → 1` con 11.5 % (20 de 174), seguido de `1 → 9` con 7.1 %. La confusión no es simétrica: `8 → 1` es mucho más frecuente que `1 → 8`.

### 5. Mirar los casos y cortar en slices

El ranking dice dónde mirar; no dice por qué. Hay que **ver los ejemplos**. Este bloque dibuja con caracteres dos ochos que el modelo tomó por unos:

```python
for idx in np.where((y == 8) & (pred == 1))[0][:2]:
    print(f"fila {idx}: real=8 pred=1 confianza={proba[idx, 1]:.2f}")
    for renglon in X[idx].reshape(8, 8):
        print("".join(" .:#"[min(int(v * 4), 3)] for v in renglon))
```

Preguntate frente a cada uno: ¿yo lo reconocería? ¿La etiqueta está bien? ¿Se parece a lo que hay en el entrenamiento?

Después, probá una hipótesis con un slice. Por ejemplo: "las imágenes con poca tinta se fallan más".

```python
tinta = X.sum(axis=1)
grupo = np.digitize(tinta, np.quantile(tinta, [1 / 3, 2 / 3]))
for g, nombre in enumerate(["poca tinta", "media", "mucha tinta"]):
    m = grupo == g
    print(f"{nombre:12s} n={m.sum()} accuracy={np.mean(pred[m] == y[m]):.3f}")

confianza = proba.max(axis=1)
print("confianza mediana, aciertos:", round(np.median(confianza[pred == y]), 2))
print("confianza mediana, errores: ", round(np.median(confianza[pred != y]), 2))
```

Con poca tinta el accuracy es 0.895 y con mucha 0.939. Es una **pista**, no una causa probada: la tinta puede estar mezclada con la clase (algunos dígitos usan más trazo que otros). Para separarlo, repetí el slice dentro de una sola clase.

Además, el modelo duda más cuando falla (confianza mediana 0.40 frente a 0.80). Eso permite mandar a revisión humana los casos de baja confianza. Los errores con **alta** confianza son de los primeros que conviene mirar: pueden revelar etiquetas dudosas o un patrón mal aprendido.

### 6. De la hipótesis a la acción

| Lo que ves en los ejemplos | Hipótesis | Qué probar |
|---|---|---|
| Ni vos podés decidir | Ambigüedad real | Aceptar un margen de error o derivar a revisión |
| La etiqueta está mal | Ruido de etiqueta | Reetiquetar con un criterio escrito |
| Pocos ejemplos parecidos en train | Falta de datos | Recolectar o aumentar ese tipo de caso |
| Es obvio para vos | El modelo o las features no alcanzan | Mejores features o un modelo más flexible |

Cambiá **una cosa por vez** y volvé a medir la matriz completa: mejorar `8 → 1` puede empeorar `1 → 8`. No hay un porcentaje universal de problemas "de datos" o "de modelo": lo dicen tus ejemplos.

**Cuidado con el test.** Si decidís cambios mirando errores del test, deja de ser una evaluación independiente. Analizá en validación o con out-of-fold.

En la **clase 069** empieza la regresión: ahí el error ya no es "clase equivocada", sino una distancia que se puede medir.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. En la matriz a mano, ¿cuál es la precision de B?
2. ¿Qué eje usás en `sum` para normalizar por fila?
3. Un slice tiene 5 casos y 60 % de accuracy. ¿Qué tan seguro estás?
4. ¿Por qué no conviene analizar errores sobre el train?

**Respuestas**

1. `80 / (50 + 80 + 8) = 0.58`.
2. `axis=1`.
3. Poco: un solo caso cambia el resultado en 20 puntos.
4. El modelo ya vio esas filas y los errores aparecen disminuidos.

### Ideas para llevarte

- El accuracy dice cuánto; la matriz dice dónde.
- Mirá fracciones y conteos.
- Antes de cambiar el modelo, mirá ejemplos reales.
- Un slice sugiere hipótesis; no las demuestra.

## 📖 Definiciones y características

**Confusion matrix normalizada por fila**
: Matriz donde `C[i,j] = P(predicho=j | real=i)`. La diagonal es el recall por clase; los off-diagonals son la distribución de errores condicional al label real. **Siempre dividí por la suma de fila**, no por el total: lo que querés ver es "del total de los `i` verdaderos, qué fracción cayó en `j`".

**Error rate por clase**
: `1 - recall_i`. Útil para rankear clases por dificultad. Una clase con 60% recall en un modelo de 95% accuracy global es un problema invisible al accuracy.

**Hard examples**
: Instancias mal clasificadas con alta confianza, o cerca del borde de decisión. Inspeccionarlas a mano (50-100 alcanza) ayuda a descubrir causas raíz: labels equivocados, imágenes borrosas, ambigüedad ontológica, dominio fuera de distribución.

**Slice analysis**
: Computar métricas no en el set completo sino en subconjuntos definidos por una variable (edad, región, tipo de cámara, longitud del texto). Detecta sesgos que el promedio entierra.

**Data-centric AI**
: Paradigma (Andrew Ng) que pone el foco en mejorar la calidad y consistencia de los datos en vez de iterar modelos. Mucho del *error analysis* es la herramienta operacional del data-centric.

**Error analysis loop**
: Ciclo `train → confusion matrix → top-k confusiones → inspeccionar ejemplos → hipótesis (modelo/dato/feature) → intervenir → repetir`. Convierte el debugging de ML de arte a proceso.

**Top-k confusiones**
: Los `k` pares `(i, j)` con `i != j` ordenados por `C_norm[i,j]` descendente. Son la lista priorizada de qué atacar primero.

## 📂 Dataset / recursos

**MNIST** (`sklearn.datasets.fetch_openml('mnist_784')` o `keras.datasets.mnist`). Es el ejemplo canónico de Géron cap. 3: 10 clases, errores no uniformes (los 4↔9, 3↔5, 7↔9 son los pares clásicos que aparecen en cualquier modelo decente). Alternativa más densa: **Fashion-MNIST** (shirt vs t-shirt vs pullover es un caos pedagógicamente útil).

## 🧪 Ejercicios

**1.** **Matriz cruda y normalizada.** Entrená un `SGDClassifier` sobre MNIST. Calculá `confusion_matrix(y_true, y_pred)` y normalizá por fila (`cm / cm.sum(axis=1, keepdims=True)`). Plotealá con `plt.matshow` y poné ceros en la diagonal para que los errores se vean.

**2.** **Top-5 confusiones.** Del array normalizado, extraé los 5 pares `(i, j)` con mayor valor off-diagonal. Imprimí `"real=i → pred=j: XX%"`.

**3.** **Galería de errores.** Para el par `(real, pred)` peor del ejercicio 2, mostrá una grilla 5×5 de imágenes mal clasificadas. Anotá si te parecen ambiguas, mal labeladas o claramente del label real.

**4.** **Slice por grosor de trazo.** Calculá la suma de píxeles por imagen como proxy de "grosor". Dividí el test set en terciles y reportá accuracy por tercil. ¿El modelo es peor con dígitos finos o gruesos?

**5.** **Intervención data-centric.** Tomá el par confundido del ejercicio 2. Augmentá el set de entrenamiento solo con esa clase (shifts de 1px) y re-entrená. Reportá el cambio en el recall de esa clase y el accuracy global.

## 📝 Homework verificable

Notebook con MNIST que entregue: (a) confusion matrix normalizada por fila como heatmap; (b) tabla con los **3 pares de clases más confundidos** y su porcentaje; (c) grilla de **16 ejemplos mal clasificados** del par peor, con título `real=X pred=Y`; (d) tabla de **accuracy por slice** según una variable derivada (intensidad media, posición del centro de masa, lo que elijas); (e) **un párrafo de hipótesis**: ¿el error es de modelo o de datos? ¿qué probarías en la siguiente iteración?

**Criterio de aceptación:** Las filas de la matriz normalizada suman 1 (antes de poner la diagonal en cero). El top-3 de confusiones está justificado numéricamente. La galería muestra ejemplos reales del par identificado. La hipótesis distingue explícitamente "mejoro modelo" vs "mejoro datos".

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| La matriz "se ve toda igual" / no se distinguen errores | No normalizaste, o no pusiste ceros en la diagonal. **Fix**: `cm_norm = cm / cm.sum(axis=1, keepdims=True); np.fill_diagonal(cm_norm, 0)` antes de plotear. |
| Normalicé por columna y los números no cierran con el recall | Normalización por columna te da **precision** condicional, no recall. **Fix**: para recall por clase normalizá por fila (`axis=1`). |
| Hago error analysis sobre el train set | Te miente: el modelo memorizó. **Fix**: siempre sobre validation/test set, idealmente con `cross_val_predict` para usar todo el train sin leakage. |
| "Tuneo hiperparámetros 3 días y no mejora" | Probablemente el techo es la calidad del label, no el modelo. **Fix**: inspeccioná 100 errores a mano antes de tocar hiperparámetros otra vez. |
| Reporto solo accuracy global | Esconde clases minoritarias y subgrupos. **Fix**: reportá siempre recall/precision por clase + al menos un slice relevante al dominio. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo mejoro el modelo y cuándo mejoro los datos?**

Heurística operativa: si los ejemplos mal clasificados **te confunden a vos también** (ambiguos, mal labelados, fuera de dominio) → **datos** (relabel, limpiar, augmentar, recolectar más de esa clase). Si los errores son **obvios para un humano** pero el modelo los falla sistemáticamente → **modelo** (más capacidad, mejores features, menos regularización). La proporción entre problemas de datos y de modelo cambia según el proyecto; el enfoque data-centric que impulsa Ng recuerda revisar primero los datos.

**❓ ¿Por fila o por columna se normaliza?**

**Por fila** (`axis=1`) para análisis de errores estándar: te da `P(pred | real)` = distribución de errores condicional a la verdad. **Por columna** sirve para diagnosticar precision (cuando el modelo dice `j`, ¿qué tan seguido es realmente `j`?). Géron usa por fila en cap. 3.

**❓ ¿Cuántos ejemplos mal clasificados hay que mirar?**

**50 a 100** suele alcanzar para ver patrones. Más allá tenés rendimientos decrecientes. Lo importante es que estén estratificados por el par de confusión que te interesa, no muestreados al azar.

**❓ ¿`cross_val_predict` o un split fijo?**

`cross_val_predict` te da predicciones out-of-fold para todo el train set sin leakage, ideal para análisis de errores con N moderado. Para producción usá un test set holdout fijo.

**❓ ¿Esto reemplaza el ROC/PR curve?**

No. Las curvas ROC/PR son para **threshold tuning** y comparación de modelos a nivel agregado. El error analysis es para **debugging cualitativo y priorización**. Son complementarias.

## 🔗 Referencias

- Géron, *Hands-On ML*, **cap. 3** § "Error Analysis".
- Andrew Ng — [A Chat with Andrew on MLOps: From Model-centric to Data-centric AI](https://www.youtube.com/watch?v=06-AZXmwHjo).
- [scikit-learn — `confusion_matrix` y `ConfusionMatrixDisplay`](https://scikit-learn.org/1.8/modules/model_evaluation.html#confusion-matrix).
- [scikit-learn — `cross_val_predict`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_predict.html).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-068-analisis-de-errores-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-068-analisis-de-errores-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 069 — Regresión lineal: ecuación normal vs gradient descent](../069-regresion-lineal-ecuacion-normal-vs-gradient-descent/README.md)
