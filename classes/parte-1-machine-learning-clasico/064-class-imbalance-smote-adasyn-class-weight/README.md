# Clase 064 — Class imbalance: SMOTE, ADASYN, class_weight, threshold tuning

> Parte: **1 — Machine Learning Clásico** · Fuente: Chawla et al. (2002) SMOTE + He et al. (2008) ADASYN + [imbalanced-learn](https://imbalanced-learn.org/) docs. ⏱️ Duración estimada: **80 min**.
> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Tratar **datasets desbalanceados** —fraude (1 % positivo), churn (5 %), enfermedades raras—. Las trampas son sutiles: accuracy puede ser 99 % con un clasificador trivial. Cubrir las 4 estrategias estándar: **class_weight**, **threshold tuning**, **oversampling (SMOTE, ADASYN)**, **undersampling (Tomek, ENN)**. Y la decisión clave: ¿qué métrica reportar? (F1, PR-AUC, MCC, no accuracy).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Detectar imbalance: `value_counts(normalize=True)`. Decidir si > 10:1 amerita tratamiento.
- Aplicar `class_weight='balanced'` o pesos custom en sklearn.
- Aplicar **threshold tuning**: optimizar el umbral de decisión sobre la curva PR según la métrica del negocio.
- Usar **SMOTE** (synthetic minority over-sampling) de `imbalanced-learn`: `SMOTE(k_neighbors=5).fit_resample(X, y)`.
- Combinar oversampling + undersampling (SMOTETomek, SMOTEENN).
- Reportar **PR-AUC** y **MCC** (Matthews Correlation Coefficient) en lugar de accuracy.

## 🗺️ Temas

- Imbalance ratio: >10:1 problemático.
- Métricas: precision, recall, F1, F-beta, PR-AUC, MCC.
- class_weight: penalizar más errores en minoría durante training.
- Threshold tuning: mover el umbral fuera del 0.5 default.
- SMOTE: interpola entre vecinos de la minoría.
- ADASYN: como SMOTE pero con más densidad en zonas "difíciles".
- Tomek links / ENN: remueve borderline de la mayoría.
- imbalanced-learn pipelines.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Clase minoritaria | La que aparece poco y casi siempre es la que importa (fraude, enfermedad). |
| Prevalencia | Fracción de positivos en los datos. |
| Peso de clase | Cuánto "cuesta" equivocarse en una muestra de esa clase durante el entrenamiento. |
| Umbral | Probabilidad a partir de la cual decís "positivo". |
| Oversampling | Agregar filas de la clase minoritaria al conjunto de entrenamiento. |
| MCC | Correlación entre la etiqueta real y la predicha, de −1 a 1; usa las cuatro celdas de la matriz de confusión. |

**Recorrido de la lección:** el problema → la intuición → métricas a mano → tres remedios (pesos, umbral, SMOTE) → diagnóstico → práctica.

### 1. El problema

Un modelo se entrena para equivocarse poco **en promedio**. Si de cada 100 transacciones 95 son legítimas, equivocarse en las 5 raras sale barato, y el modelo aprende a ser muy prudente antes de decir "fraude".

### 2. La intuición

Pensá en un guardia que revisa 1.000 bolsos y solo 50 traen algo prohibido. Si deja pasar todos, "acierta" el 95 % de las veces y no sirve para nada. Hay tres formas de corregirlo:

- Decirle que dejar pasar un prohibido es mucho más grave (**pesos de clase**).
- Pedirle que revise ante una sospecha menor (**bajar el umbral**).
- Mostrarle más ejemplos de bolsos prohibidos durante la capacitación (**oversampling**).

Las tres empujan en la misma dirección: más positivos detectados, a cambio de más falsas alarmas.

### 3. Un ejemplo a mano

Tenés 1.000 casos con 50 positivos. Dos modelos:

| Modelo | TP | FP | FN | TN | Accuracy | Precision | Recall |
|---|---|---|---|---|---|---|---|
| "Nunca hay fraude" | 0 | 0 | 50 | 950 | 0.95 | — (no predice positivos) | 0.00 |
| Detector | 40 | 60 | 10 | 890 | 0.93 | 0.40 | 0.80 |

El detector tiene **menos** accuracy y es muchísimo más útil. `F1 = 2·0.40·0.80 / (0.40 + 0.80) = 0.53`.

Con `class_weight='balanced'`, sklearn asigna a cada clase el peso `m / (K · m_clase)`. Acá: positivos `1000 / (2·50) = 10`, negativos `1000 / (2·950) = 0.53`. Un error en un positivo pesa 19 veces más que uno en un negativo.

### 4. El mismo problema en código

Datos sintéticos con cerca de 5 % de positivos. El split es **estratificado** para que train y test conserven esa proporción.

```python
import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (average_precision_score, f1_score, matthews_corrcoef,
                             precision_score, recall_score)
from sklearn.model_selection import train_test_split

X, y = make_classification(n_samples=4000, n_features=2, n_informative=2, n_redundant=0,
                           n_clusters_per_class=1, weights=[0.95], class_sep=1.0,
                           flip_y=0.01, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, stratify=y, test_size=0.25, random_state=42)

def informe(nombre, pred):
    print(f"{nombre:9s} acc={np.mean(pred == y_test):.3f} "
          f"P={precision_score(y_test, pred, zero_division=0):.2f} "
          f"R={recall_score(y_test, pred):.2f} F1={f1_score(y_test, pred):.2f} "
          f"MCC={matthews_corrcoef(y_test, pred):.2f}")

print("positivos en test:", y_test.sum(), "de", len(y_test))
informe("trivial", np.zeros_like(y_test))        # la vara mínima a superar
for nombre, peso in [("base", None), ("balanced", "balanced")]:
    modelo = LogisticRegression(class_weight=peso).fit(X_train, y_train)
    informe(nombre, modelo.predict(X_test))
    proba = modelo.predict_proba(X_test)[:, 1]
    print("   PR-AUC (AP) =", round(average_precision_score(y_test, proba), 2))
```

En test hay 53 positivos entre 1.000 filas. Esto es lo que sale:

| Modelo | Accuracy | Precision | Recall | F1 | MCC | AP |
|---|---|---|---|---|---|---|
| trivial | 0.947 | 0.00 | 0.00 | 0.00 | 0.00 | — |
| base | 0.958 | 0.76 | 0.30 | 0.43 | 0.46 | 0.56 |
| balanced | 0.868 | 0.25 | 0.77 | 0.38 | 0.39 | 0.54 |

Leelo con cuidado: `balanced` sube el recall de 0.30 a 0.77, pero la precision se derrumba, y F1 y MCC **bajan**. El AP casi no cambia: el modelo ordena los casos de forma muy parecida, solo decide distinto dónde cortar. Pesar clases no es magia; es útil si perder un positivo cuesta mucho más que una falsa alarma.

### 5. Mover el umbral

`predict` corta en 0.5. Podés elegir otro corte, pero en un conjunto de **validación**, nunca mirando el test.

![Precision, recall y F1 según el umbral en el conjunto de validación](img/umbral.svg)

```python
X_fit, X_val, y_fit, y_val = train_test_split(
    X_train, y_train, stratify=y_train, test_size=0.25, random_state=0)
modelo = LogisticRegression().fit(X_fit, y_fit)
p_val = modelo.predict_proba(X_val)[:, 1]

umbrales = np.linspace(0.01, 0.99, 99)
mejor = umbrales[np.argmax([f1_score(y_val, p_val >= t) for t in umbrales])]
print("umbral elegido:", round(mejor, 2))
informe("umbral", modelo.predict_proba(X_test)[:, 1] >= mejor)
```

El umbral elegido es 0.32 y en test da precision 0.52, recall 0.43 y F1 0.47. La mejora sobre el F1 base (0.43) es modesta, y es lo honesto: el umbral no agrega información, solo reparte distinto los errores. Si tu negocio prioriza recall, optimizá F2 o un costo explícito en lugar de F1.

### 6. SMOTE por dentro

SMOTE inventa positivos nuevos: toma un positivo, elige al azar uno de sus `k` vecinos **de la misma clase** y crea un punto en el segmento que los une: `nuevo = x + u·(vecino − x)`, con `u` entre 0 y 1. Con `x = (1, 2)`, vecino `(3, 6)` y `u = 0.25`, sale `(1.5, 3.0)`.

![Puntos originales de la minoría y puntos sintéticos creados por interpolación](img/smote.svg)

La librería habitual es `imbalanced-learn` (este bloque no se ejecuta acá):

```text
from imblearn.over_sampling import SMOTE
from imblearn.pipeline import Pipeline
pipe = Pipeline([("smote", SMOTE()), ("clf", LogisticRegression())])
```

La idea se puede programar con NumPy y `NearestNeighbors`:

```python
from sklearn.neighbors import NearestNeighbors

def smote(X_min, n_nuevos, k=5, seed=0):
    rng = np.random.default_rng(seed)
    vecinos = NearestNeighbors(n_neighbors=k + 1).fit(X_min).kneighbors(
        X_min, return_distance=False)[:, 1:]          # sin contarse a sí mismo
    i = rng.integers(len(X_min), size=n_nuevos)       # punto de partida
    j = vecinos[i, rng.integers(k, size=n_nuevos)]    # uno de sus vecinos
    return X_min[i] + rng.random((n_nuevos, 1)) * (X_min[j] - X_min[i])

X_min = X_train[y_train == 1]
nuevos = smote(X_min, (y_train == 0).sum() - len(X_min))   # solo con train
modelo = LogisticRegression().fit(np.r_[X_train, nuevos],
                                  np.r_[y_train, np.ones(len(nuevos))])
print(len(X_min), "positivos reales +", len(nuevos), "sintéticos")
informe("smote", modelo.predict(X_test))
```

Con 160 positivos reales y 2.680 sintéticos el resultado (P 0.25, R 0.77) es casi igual al de `balanced`. En este modelo lineal, agregar puntos de la minoría y pesarla más tuvieron un efecto muy parecido. **ADASYN** usa la misma interpolación, pero genera más puntos a partir de los positivos rodeados de más negativos.

El orden importa: primero se separa, después se remuestrea **solo el train**. En validación cruzada, el remuestreo va dentro de cada fold.

### 7. Diagnóstico, cuándo usarlo y qué sigue

- **Accuracy alta y recall casi nulo:** compará siempre con el modelo trivial.
- **AP bajo con cualquier remedio:** probablemente falte señal (features, datos); el problema no es solo el desbalance.
- **Probabilidades infladas** después de pesar o remuestrear: ya no representan la prevalencia real. Si las necesitás como riesgo, calibralas (clase 076).
- **Desbalance, pero el modelo base ya separa bien:** no remuestrees; elegí el umbral.

En la **clase 065** se estudia en detalle lo que acá apareció una y otra vez: el intercambio entre precision y recall al mover el umbral.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con 2 % de positivos, ¿qué accuracy tiene el modelo que siempre dice "negativo"?
2. Con 900 negativos y 100 positivos, ¿qué peso le da `balanced` a cada clase?
3. ¿Por qué está mal aplicar SMOTE antes del split?
4. Un remedio sube el recall y deja el AP casi igual. ¿Qué cambió?

**Respuestas**

1. 0.98.
2. Positivos `1000 / (2·100) = 5`; negativos `1000 / (2·900) ≈ 0.56`.
3. Los sintéticos mezclan información de filas que luego quedan en test, y filas inventadas terminan evaluando el modelo.
4. Sobre todo el punto de operación, no la capacidad de ordenar los casos.

### Ideas para llevarte

- Accuracy no sirve sola cuando una clase es rara.
- Pesos, umbral y oversampling intercambian falsos negativos por falsos positivos.
- Probá primero lo simple: umbral y `class_weight`.
- Todo remuestreo y toda elección de umbral se hacen sin tocar el test.

## 📖 Definiciones y características

- **Class imbalance**: una clase mucho más frecuente que otra(s).
- **class_weight='balanced'**: pesos automáticos inversamente proporcionales a frecuencia.
- **SMOTE**: para cada sample minoritario, crear sintéticos en línea recta a sus k vecinos.
- **ADASYN**: SMOTE adaptativo — genera más cerca de la frontera de decisión.
- **PR-AUC**: área bajo Precision-Recall curve. Más informativa que ROC-AUC cuando hay imbalance fuerte.
- **MCC**: `(TP*TN - FP*FN) / sqrt(...)`. Único valor en [-1, 1]. Robusto a imbalance.
- **Threshold tuning**: elegir el cutoff `p > τ → predict 1` que maximiza la métrica de negocio.

## 📂 Dataset / recursos

- Credit Card Fraud Detection (Kaggle / OpenML, alrededor de 0.17 % positivo). Verificá el nombre o ID exacto antes de usar `fetch_openml`.
- Librerías: `imbalanced-learn` (`pip install imbalanced-learn`), `scikit-learn`.

## 🧪 Ejercicios

1. **Baseline sin tratamiento**: `LogisticRegression` en creditcardfraud. Accuracy alto, recall pésimo.
2. **class_weight**: `LogisticRegression(class_weight='balanced')`. Recall sube, precision baja.
3. **Threshold tuning**: con probabilidades de predict_proba, barrer thresholds y plotear F1 vs threshold. Elegir el óptimo.
4. **SMOTE**: `from imblearn.over_sampling import SMOTE; X_res, y_res = SMOTE().fit_resample(X_train, y_train)`. Entrenar y evaluar.
5. **Pipeline imblearn**: `Pipeline([('smote', SMOTE()), ('clf', LogisticRegression())])`. Importante: SMOTE solo se aplica en train (imblearn pipeline lo maneja).

## 📝 Homework verificable

Sobre creditcardfraud:

1. 4 modelos: baseline, class_weight, SMOTE, SMOTETomek.
2. Reportar precision, recall, F1, PR-AUC y MCC para cada uno.
3. Curva PR de los 4 lado a lado.
4. Threshold tuning sobre el mejor para maximizar F2 (favorece recall).

**Criterio de aceptación**: compará F1 y PR-AUC de cada tratamiento contra el baseline y justificá cuál elegís, incluso si ninguno lo mejora.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Accuracy 99.5 % en fraude con clasificador trivial | Reporta accuracy en imbalance. **Fix**: usar PR-AUC, F1, MCC. |
| SMOTE aplicado antes de split | Leakage: samples sintéticos derivados de test entran en train. **Fix**: SMOTE solo en train, dentro del pipeline imblearn. |
| Threshold default 0.5 con probabilidades calibradas raras | Subóptimo. **Fix**: tunear sobre val. |
| SMOTE con features categóricas codificadas one-hot | Interpola entre 0/1, sin sentido. **Fix**: `SMOTENC` (handles cat). |
| Oversampling para clase de 0.1 % a 50/50 | Excesivo. **Fix**: ratio 1:3 o 1:5 suele ser suficiente. |

## ❓ Preguntas frecuentes

**❓ class_weight o SMOTE?**

class_weight es más simple y barato. SMOTE puede ayudar en casos extremos o con árboles/ensembles. Probá ambos.

**❓ ¿Cuándo PR-AUC vs ROC-AUC?**

PR-AUC cuando imbalance fuerte (>10:1) — más sensible. ROC-AUC para casos balanceados o solo para comparar relativamente.

**❓ ¿MCC vs F1?**

MCC usa las cuatro celdas y no cambia si intercambiás cuál clase llamás positiva. F1 ignora los verdaderos negativos y sí depende de esa elección. En fraude o medicina conviene informar ambos.

**❓ ¿SMOTE con DL?**

Menos común — DL prefiere ajustar la loss (focal loss, weighted CE).

**❓ ¿Undersampling pierde información?**

Sí. Por eso es un last resort. SMOTE/oversampling sintético suele ser mejor.

## 🔗 Referencias

- Chawla et al. (2002), *SMOTE*, JAIR.
- He et al. (2008), *ADASYN*, IJCNN.
- Saito & Rehmsmeier (2015), *The Precision-Recall Plot Is More Informative than the ROC Plot*, PLOS ONE.
- [imbalanced-learn docs](https://imbalanced-learn.org/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-064-class-imbalance-smote-adasyn-class-weight-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-064-class-imbalance-smote-adasyn-class-weight-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 065 — Precision/Recall tradeoff](../065-precision-recall-tradeoff/README.md)
