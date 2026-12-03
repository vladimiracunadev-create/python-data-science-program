# Clase 076 — Calibración de probabilidades: Platt, isotonic, temperature scaling

> Parte: **1 — Machine Learning Clásico** · Fuente: Platt (1999) + Niculescu-Mizil & Caruana (2005) + Guo et al. (2017). ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Saber cuándo las **probabilidades** que devuelve `predict_proba` son **calibradas** — es decir, si el modelo dice "70 %" para un grupo, ¿realmente el 70 % es positivo? Modelos como Random Forest y SVM suelen estar mal calibrados; XGBoost mejor. Aplicar **Platt scaling** (sigmoid) y **isotonic regression** para corregir. Evaluar con **Brier score**, **ECE (Expected Calibration Error)** y **reliability diagrams**.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Generar un **reliability diagram**: agrupar predicciones por bin de probabilidad y plotear "predicho vs real".
- Calcular **Brier score** = `mean((p - y)²)`. Más bajo = mejor; mezcla calibración y discriminación.
- Calcular **ECE**: `Σ (n_b/N) · |acc_b - conf_b|`.
- Aplicar `sklearn.calibration.CalibratedClassifierCV(estimator, method='sigmoid' | 'isotonic', cv=5)`.
- Decidir: Platt cuando muestra chica (n < 1000), isotonic cuando hay datos.

## 🗺️ Temas

- ¿Por qué importa? Decisiones que dependen de threshold ≠ 0.5 requieren probs reales.
- Reliability diagram: predicción vs frecuencia real.
- Platt scaling: ajustar `σ(A·logit + B)` con MLE sobre val set.
- Isotonic regression: monótono pero más flexible (puede sobreajustar).
- Temperature scaling: solo divide logits por T aprendido — para multiclase, eficiente.
- Modelos típicamente calibrados (logistic regression) vs no (RF, SVM).

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Calibrado | Entre los casos con «70 %», cerca del 70 % resultan positivos. |
| Discriminación | Capacidad de poner a los positivos por encima de los negativos (AUC). |
| *Bin* | Grupo de predicciones con probabilidades parecidas. |
| Brier | Promedio de `(p − y)²`; menor es mejor. |
| ECE | Brecha promedio, por bin, entre lo prometido y lo observado. |
| Calibrador | Segundo modelo que corrige las probabilidades del primero. |

**Recorrido de la lección:** el problema → la analogía → ECE y Brier a mano → medir un modelo → corregirlo → cuando no conviene → diagnóstico → práctica.

### 1. El problema

Un modelo puede ordenar muy bien los casos y aun así mentir con los números. Si decidís «llamo al cliente cuando el riesgo supera 20 %», o calculás una pérdida esperada multiplicando probabilidad por monto, necesitás que `0.2` signifique de verdad uno de cada cinco.

### 2. La intuición

Un meteorólogo está calibrado si, de todos los días en que anunció 70 % de lluvia, llovió en cerca de 7 de cada 10. No hace falta que acierte cada día. Pero alguien que anuncia siempre la frecuencia anual de lluvias también estaría calibrado, y sería inútil: calibración **no es** capacidad de distinguir.

### 3. Un ejemplo que se puede hacer a mano

Hay 100 predicciones en dos grupos:

| Grupo | Casos | Probabilidad media | Fracción real de positivos | Brecha |
|---|---|---|---|---|
| Bajo | 60 | 0.20 | 0.30 | 0.10 |
| Alto | 40 | 0.90 | 0.70 | 0.20 |

El ECE pondera cada brecha por el tamaño del grupo: `0.6·0.10 + 0.4·0.20 = 0.14`. El modelo se queda corto abajo y se pasa arriba.

El Brier se calcula caso por caso. Con `p = [0.9, 0.8, 0.3]` e `y = [1, 0, 0]`: `(0.01 + 0.64 + 0.09) / 3 = 0.247`.

El Brier mezcla calibración y discriminación: puede mejorar por cualquiera de las dos. El ECE depende de cuántos bins elijas y es ruidoso en bins con pocos casos. Mirá varias señales, no una sola.

### 4. Medir un modelo

Usamos Naive Bayes con features redundantes: supone que son independientes, cuenta la misma evidencia varias veces y se vuelve demasiado seguro.

```python
import numpy as np
from sklearn.datasets import make_classification
from sklearn.metrics import brier_score_loss, log_loss, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB

X, y = make_classification(n_samples=20_000, n_features=20, n_informative=2,
                           n_redundant=10, random_state=42)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, train_size=4000, random_state=42)

def ece(y_real, p, bins=10):
    grupo = np.minimum((p * bins).astype(int), bins - 1)   # p = 1 va al último
    total = 0.0
    for k in np.unique(grupo):
        m = grupo == k
        total += m.mean() * abs(y_real[m].mean() - p[m].mean())
    return float(total)

def informe(nombre, modelo):
    p = modelo.fit(X_tr, y_tr).predict_proba(X_te)[:, 1]
    print(f"{nombre:12s} Brier {brier_score_loss(y_te, p):.4f}  ECE {ece(y_te, p):.4f}  "
          f"log-loss {log_loss(y_te, p):.3f}  AUC {roc_auc_score(y_te, p):.4f}")

informe("NB crudo", GaussianNB())
```

![Diagramas de confiabilidad de Naive Bayes crudo, con Platt y con isotónica](img/confiabilidad.svg)

En el diagrama, la diagonal es la calibración perfecta. Un punto **debajo** significa que el modelo prometió más de lo que pasó; **encima**, que se quedó corto. Fijate que con Platt los bins centrales siguen lejos de la diagonal aunque el ECE baje mucho: el ECE pondera por cantidad de casos y el dibujo muestra todos los bins del mismo tamaño.

### 5. Corregir sin hacer trampa

El calibrador aprende de pares (score del modelo, respuesta real). Esos scores tienen que salir de datos que el modelo **no usó** para entrenar. `CalibratedClassifierCV` lo resuelve con folds: entrena en unos y calibra en el que quedó afuera. Con `cv=5` termina promediando cinco parejas de modelo y calibrador.

- **Platt (`sigmoid`):** ajusta una S con dos parámetros, `1 / (1 + e^(A·s + B))`, sobre el score `s`. Poca flexibilidad, pocos datos necesarios.
- **Isotónica:** una función no decreciente, sin forma fijada de antemano. Corrige formas más variadas, pero con pocos datos sigue el ruido.
- **Temperatura:** divide los logits por un único número `T`. `T > 1` suaviza la confianza. Está disponible en scikit-learn 1.8.

```python
from sklearn.calibration import CalibratedClassifierCV

for metodo in ("sigmoid", "isotonic", "temperature"):
    informe(metodo, CalibratedClassifierCV(GaussianNB(), method=metodo, cv=5))
```

| Modelo | Brier | ECE | Log-loss | AUC |
|---|---|---|---|---|
| Crudo | 0.1338 | 0.1253 | 0.893 | 0.9270 |
| Platt | 0.1205 | 0.0302 | 0.399 | 0.9271 |
| Isotónica | 0.1069 | 0.0143 | 0.367 | 0.9268 |
| Temperatura | 0.1072 | 0.0187 | 0.346 | 0.9271 |

El ECE y el log-loss bajan mucho; el AUC casi no cambia. No es exactamente igual porque la isotónica produce empates y porque se promedian cinco modelos.

![Curvas de corrección aprendidas por Platt e isotónica sobre la probabilidad cruda](img/mapas.svg)

Esta segunda figura muestra la **función de corrección**: entra la probabilidad cruda, sale la corregida. Se ajustó en un conjunto aparte, para poder dibujar una sola curva de cada tipo; ahí Platt usa la probabilidad cruda como score.

### 6. Calibrar no siempre mejora

Probá con un Random Forest sobre los mismos datos:

```python
from sklearn.ensemble import RandomForestClassifier

bosque = RandomForestClassifier(random_state=42)
informe("RF crudo", bosque)
informe("RF sigmoid", CalibratedClassifierCV(bosque, method="sigmoid", cv=5))
informe("RF isotonic", CalibratedClassifierCV(bosque, method="isotonic", cv=5))
```

Acá el bosque crudo ya tiene ECE `0.0085`. Con Platt sube a `0.0241`, y la isotónica queda en `0.0097`: ninguna mejora el ECE, aunque sí baja el log-loss. La fama de un algoritmo no reemplaza la medición. «Random Forest está mal calibrado» es una tendencia, no una ley.

### Diagnóstico y cuándo usarlo

- **Curva en forma de S:** Platt se ajusta bien si es la forma que su sigmoide puede corregir. Si no, probá isotónica.
- **Puntos que saltan sin patrón:** bins con pocos casos; usá menos bins o `strategy="quantile"`.
- **Calibraba bien y dejó de hacerlo:** pudo cambiar la población o la proporción de la clase; monitoreá y recalibrá.
- **Entrenaste con SMOTE o rebalanceo:** las probabilidades reflejan la proporción artificial. Calibrá con datos de la proporción real.

Vale la pena cuando el número se usa como probabilidad: costos, riesgo, priorización con capacidad. Si solo necesitás ordenar casos, calibrar aporta poco. Elegí el método con validación, no con el test.

En la **clase 077** aparecen las SVM, que devuelven un score relacionado con la distancia a la frontera y **no** una probabilidad: calibrar es la forma de obtenerla.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. De 200 casos con `p ≈ 0.8`, hubo 120 positivos. ¿El modelo se pasa o se queda corto?
2. ¿Un modelo que predice siempre la prevalencia puede tener ECE casi cero?
3. ¿Por qué no calibrar con los mismos datos de entrenamiento?
4. Tenés 300 ejemplos para calibrar. ¿Qué método probás primero?

**Respuestas**

1. Se pasa: se observó `0.6`, no `0.8`.
2. Sí, y aun así no distingue nada: su AUC es `0.5`.
3. El modelo se ve más seguro y acertado sobre lo que ya vio, y el calibrador aprendería una corrección sesgada.
4. Uno de pocos parámetros, como Platt. Y verificalo contra no calibrar.

### Ideas para llevarte

- Ordenar bien y estimar bien son cualidades distintas.
- Mirá juntos el diagrama, el Brier o log-loss, y el ECE.
- El calibrador necesita datos que el modelo no vio.
- Calibrar puede empeorar: compará siempre contra el modelo crudo.

## 📖 Definiciones y características

- **Calibración**: `P(y=1 | p̂=p) = p` para todo p.
- **Reliability diagram**: histograma de calibración.
- **Brier score**: `(1/N) Σ (p_i - y_i)²`. Combina calibración y discriminación.
- **ECE**: weighted gap entre confidence y accuracy por bin.
- **Platt**: sigmoid-fit; parametric, 2 params (A, B). Bueno con n chico.
- **Isotonic**: monotonic non-parametric; flexible pero needs más data.
- **Temperature scaling**: `softmax(z / T)` con T learnable. Para multiclase.

## 📂 Dataset / recursos

- `fetch_openml('credit-g')` o `load_breast_cancer`.
- Librerías: `sklearn.calibration`, `matplotlib`.

## 🧪 Ejercicios

1. **Reliability diagram**: entrenar RandomForest, generar `predict_proba`, bin en 10 grupos, plotear curva calibration vs `y=x`. Suele desviar.
2. **Brier + ECE**: implementar ambas y comparar entre RF (mala calibración) y LogReg (buena).
3. **CalibratedClassifierCV**: `CalibratedClassifierCV(RF, method='sigmoid', cv=5).fit(X, y)`. Re-evaluar Brier.
4. **Isotonic vs Platt**: comparar ambos sobre el mismo modelo. Probá con `n=10_000` y con `n=300`, y compará: con pocos datos la isotónica tiene más riesgo de sobreajustar.
5. **Threshold tuning post-calibración**: con probs calibradas, F1 vs threshold es más interpretable.

## 📝 Homework verificable

Sobre credit-g:

1. RandomForest + reliability diagram + Brier + ECE.
2. Calibrar con Platt y con isotonic (CV).
3. Comparar Brier/ECE pre y post.
4. Reliability diagrams superpuestos.

**Criterio de aceptación**: se informan Brier y ECE antes y después, y se justifica con ellos si conviene calibrar (puede que no mejore).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Calibrar sobre train (overfit) | Leak. **Fix**: usar CV o held-out calibration set. |
| Isotonic con < 500 ejemplos por clase | Overfit. **Fix**: Platt. |
| Reportar accuracy post-calibración como métrica de calibración | No mide calibración. **Fix**: Brier o ECE. |
| Asumir LogReg está calibrado siempre | Con regularización fuerte o features extrañas puede no estarlo. **Fix**: verificar. |
| Calibración en multiclase con sigmoid | `CalibratedClassifierCV` calibra cada clase contra el resto y renormaliza. **Alternativa**: `method='temperature'`, con un único parámetro. |

## ❓ Preguntas frecuentes

**❓ ¿Calibración cambia accuracy?**

Puede cambiar un poco. La isotónica crea empates, `cv=5` promedia modelos y en multiclase puede cambiar el argmax. Compará el accuracy antes y después.

**❓ ¿Cuándo importa?**

Cuando hacés decisiones threshold ≠ 0.5 (e.g., "alertar si P > 0.8"), reportes de "confianza" al usuario, ensemble por probabilidades.

**❓ ¿RF tan mal calibrado?**

Sí, hacia probs intermedias (0.2-0.8). Boosting (XGBoost) suele estar mejor.

**❓ ¿DL necesita calibración?**

Sí — DL modernos tienden a sobre-confiar. Temperature scaling (Guo 2017) es el estándar.

**❓ ¿En producción cómo monitoreo calibración?**

Logueá `(prob_predicha, y_real)`. Cada N días, calculá Brier y ECE. Si drift, re-calibrar.

## 🔗 Referencias

- Platt (1999), *Probabilistic Outputs for Support Vector Machines*.
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML.
- Guo et al. (2017), *On Calibration of Modern Neural Networks*, ICML.
- [sklearn calibration docs](https://scikit-learn.org/1.8/modules/calibration.html).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-076-calibracion-de-probabilidades-platt-isotonic-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-076-calibracion-de-probabilidades-platt-isotonic-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 077 — SVM lineal](../077-svm-lineal/README.md)
