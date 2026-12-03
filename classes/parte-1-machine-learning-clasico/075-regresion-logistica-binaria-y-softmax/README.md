# Clase 075 — Regresión logística binaria y softmax

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 4**. ⏱️ Duración estimada: **70 min**.
>
> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno entienda la regresión logística como modelo lineal para clasificación: cómo la sigmoide convierte un score lineal en probabilidad, por qué se entrena minimizando **log-loss** (cross-entropy), y cómo se generaliza a multiclase con **softmax**. Además, que sepa diagnosticar si las probabilidades que devuelve un clasificador están **bien calibradas** y cómo corregirlas si no.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Derivar la sigmoide** σ(z) = 1/(1+e^-z) como puente entre score lineal y probabilidad, y explicar por qué no se usa MSE en clasificación.
2. **Entrenar `LogisticRegression`** binaria de sklearn, interpretar coeficientes como log-odds y la frontera de decisión.
3. **Extender a multiclase** con softmax (el comportamiento de `LogisticRegression` con `lbfgs`) y diferenciarlo de one-vs-rest (`OneVsRestClassifier`).
4. **Evaluar con log-loss y Brier score**, no solo accuracy.
5. **Diagnosticar y corregir calibración** con `calibration_curve` y `CalibratedClassifierCV` (Platt / isotonic).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Sigmoide y log-odds | Conecta regresión lineal con probabilidad acotada en [0,1]. |
| 2 | Log-loss (cross-entropy binaria) | Función de costo convexa, derivable, penaliza confianza errada. |
| 3 | Regularización (`C`, `penalty`) | sklearn regulariza por default — `C=1/λ`. |
| 4 | Softmax para multiclase | Generaliza sigmoide a K clases con probabilidades que suman 1. |
| 5 | Softmax vs one-vs-rest | El primero es un único modelo multinomial; el segundo entrena K binarios independientes. |
| 6 | Predict_proba y calibración | El score no siempre es probabilidad confiable. |

## 📌 Versión profundizada — 2026

El tema moderno que antes vivía como complemento dentro de esta clase ahora tiene su(s) clase(s) propia(s) con patrón completo, ejercicios y homework:

- 👉 [Clase 076 — Calibración de probabilidades: Platt, isotonic, temperature scaling](../076-calibracion-de-probabilidades-platt-isotonic/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Score (`z`) | Suma ponderada `w·x + b`; puede ser cualquier número. |
| Sigmoide | Función que lleva `z` al intervalo entre 0 y 1. |
| *Odds* | Probabilidad de que sí dividida por la de que no. |
| Log-loss | Castigo según la probabilidad que le diste a la respuesta correcta. |
| Softmax | Convierte varios scores en probabilidades que suman 1. |
| Umbral | Probabilidad a partir de la cual decidís «clase 1». |

**Recorrido de la lección:** el problema → la analogía → sigmoide y pérdida a mano → entrenamiento desde cero → `LogisticRegression` → softmax → diagnóstico → práctica.

### 1. El problema

Querés predecir sí o no: ¿es maligno?, ¿va a cancelar? Una recta puede devolver `−3` o `7`, que no sirven como probabilidad. Además, una decisión suele necesitar saber **cuán seguro** está el modelo, no solo la etiqueta.

### 2. La intuición

Pensá en una balanza. Cada feature pone peso a un lado o al otro, y `z` es la inclinación total. La sigmoide traduce inclinación a confianza: balanza equilibrada es `0.5`; muy inclinada se acerca a `0` o `1`, sin llegar nunca.

### 3. Un ejemplo que se puede hacer a mano

Modelo con una feature: `z = 2·x − 4`, y `p = 1 / (1 + e^(−z))`.

| `x` | `z` | `p` | Pérdida si `y = 1` | Pérdida si `y = 0` |
|---|---|---|---|---|
| 1 | −2 | 0.119 | 2.127 | 0.127 |
| 2 | 0 | 0.500 | 0.693 | 0.693 |
| 3 | 2 | 0.881 | 0.127 | 2.127 |

La pérdida es `−log(p)` si la respuesta era `1`, y `−log(1 − p)` si era `0`. Acertar con confianza cuesta poco; equivocarse con confianza cuesta caro. Decir `0.99` cuando era `0` cuesta `4.6`.

![Curva sigmoide con los tres puntos del ejemplo y curvas de pérdida para cada clase](img/sigmoide-perdida.svg)

**Cómo leer el coeficiente.** Los *odds* son `p / (1 − p) = e^z`. Al subir `x` en una unidad, `z` sube `2` y los odds se multiplican por `e² ≈ 7.39`. Se multiplican los odds, **no** la probabilidad.

La frontera con umbral `0.5` está en `z = 0`, o sea `x = 2`. Es lineal: la curva en S está en la probabilidad, no en la frontera.

### 4. Entrenar desde cero

No hay fórmula directa, así que usamos gradient descent (**clase 070**). Para log-loss el gradiente queda con una forma conocida: `(1/m)·Xᵀ(p − y)`, es decir, error por feature.

```python
import numpy as np

def sigmoide(z):
    return 1 / (1 + np.exp(-z))

x = np.array([0.0, 1.0, 1.5, 2.5, 3.0, 4.0])
y = np.array([0, 0, 1, 0, 1, 1])           # clases mezcladas en el medio
X = np.c_[np.ones_like(x), x]              # columna de unos para el intercepto

w = np.zeros(2)
for paso in range(5000):
    p = sigmoide(X @ w)
    w -= 0.2 * X.T @ (p - y) / len(y)      # mismo patrón que en regresión

p = sigmoide(X @ w)
perdida = -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))
print("w =", w.round(2), "frontera en x =", round(float(-w[0] / w[1]), 2))
print("log-loss =", round(float(perdida), 3))
```

La frontera queda en `x = 2`, por la simetría de los datos. Si las dos clases estuvieran perfectamente separadas y no regularizaras, los pesos crecerían sin límite: siempre se podría bajar un poco más la pérdida volviéndose más seguro.

### 5. Con scikit-learn

```python
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, log_loss
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

datos = load_breast_cancer()
X_tr, X_te, y_tr, y_te = train_test_split(
    datos.data, datos.target, test_size=0.25, random_state=42,
    stratify=datos.target)

for C in (0.001, 1, 100):                       # C chico = más regularización
    modelo = make_pipeline(StandardScaler(),
                           LogisticRegression(C=C, max_iter=10_000))
    p = modelo.fit(X_tr, y_tr).predict_proba(X_te)
    print(C, "accuracy", round(float(accuracy_score(y_te, modelo.predict(X_te))), 3),
          "log-loss", round(float(log_loss(y_te, p)), 3))
```

| `C` | Accuracy | Log-loss |
|---|---|---|
| 0.001 | 0.916 | 0.378 |
| 1 | 0.986 | 0.068 |
| 100 | 0.944 | 0.232 |

Con `C` muy chico los pesos quedan aplastados y las probabilidades, tímidas. Con `C` muy grande el modelo se confía de más. `C` es la **inversa** de la fuerza de regularización, y se elige con validación cruzada sobre train; esta tabla sobre test es solo para mostrar el efecto.

En este dataset la clase `1` significa **benigno**. Mirá siempre `target_names` antes de interpretar signos.

### 6. Más de dos clases: softmax

Ahora cada clase tiene su score. Con scores `[2, 1, 0]`:

1. Exponenciar: `[7.389, 2.718, 1.000]`.
2. Sumar: `11.107`.
3. Dividir: `[0.665, 0.245, 0.090]`.

![Scores de tres clases convertidos en probabilidades con softmax](img/softmax.svg)

Sumar la misma constante a todos los scores no cambia nada: importan las **diferencias**. Con dos clases, softmax equivale a la sigmoide de la resta de scores. La pérdida es `−log` de la probabilidad de la clase correcta: si era la primera, `−log(0.665) = 0.408`.

```python
from sklearn.datasets import load_iris
from sklearn.multiclass import OneVsRestClassifier

z = np.array([2.0, 1.0, 0.0])
e = np.exp(z - z.max())                     # restar el máximo evita desbordes
print((e / e.sum()).round(3))

X_i, y_i = load_iris(return_X_y=True)
softmax = LogisticRegression(max_iter=1000).fit(X_i, y_i)   # multinomial
ovr = OneVsRestClassifier(LogisticRegression(max_iter=1000)).fit(X_i, y_i)
print(softmax.predict_proba(X_i[[70]]).round(3))
print(ovr.predict_proba(X_i[[70]]).round(3))
```

**Atención con la versión:** el parámetro `multi_class`, que vas a ver en tutoriales anteriores, ya no existe en scikit-learn 1.8. Con `lbfgs` y tres clases o más, `LogisticRegression` usa softmax; para *one-vs-rest* se envuelve en `OneVsRestClassifier`.

Softmax es para clases **excluyentes**. Si un ejemplo puede tener varias etiquetas a la vez, usá una sigmoide por etiqueta.

### Diagnóstico y cuándo usarlo

- **`ConvergenceWarning`:** escalá y subí `max_iter`.
- **Mala en train y en validación:** la frontera lineal no alcanza; agregá features o cambiá de modelo.
- **Accuracy alta pero no detecta la clase rara:** mirá recall y precisión, y ajustá el umbral (**clase 065**).
- **Log-loss alto con accuracy aceptable:** hay errores muy confiados o probabilidades mal calibradas.

Es un excelente primer clasificador: rápido, interpretable y con probabilidades a menudo razonables, aunque no garantizadas. En la **clase 076** se mide justamente si ese «70 %» es de verdad un 70 %.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Si `z = 0`, ¿cuánto vale `p` y cuánto la pérdida?
2. Un coeficiente vale `0.69`. ¿Qué les pasa a los odds al subir esa feature en 1?
3. ¿Qué devuelve softmax con scores `[5, 5]`?
4. ¿Cambiar el umbral de `0.5` a `0.2` reentrena el modelo?

**Respuestas**

1. `p = 0.5`; pérdida `0.693` para cualquiera de las dos clases.
2. Se multiplican por `e^0.69 ≈ 2`, con el resto de las features fijas.
3. `[0.5, 0.5]`.
4. No: solo cambia la decisión tomada sobre las mismas probabilidades.

### Ideas para llevarte

- Logística es un score lineal pasado por una sigmoide.
- Log-loss castiga fuerte la seguridad equivocada.
- Los coeficientes actúan sobre log-odds, no sobre probabilidades.
- Softmax reparte una unidad de probabilidad entre clases excluyentes.
- `C` chico significa regularizar más.

## 📖 Definiciones y características

**Sigmoide σ(z)**
: Función `1/(1+exp(-z))` que mapea ℝ → (0,1). Su inverso es el **logit** `log(p/(1-p))`. La regresión logística modela `logit(p) = w·x + b` (linealidad en los log-odds).

**Log-loss (cross-entropy binaria)**
: `-[y·log(p) + (1-y)·log(1-p)]`. Función de costo convexa de la logística. Penaliza fuerte la confianza alta cuando te equivocás (predecir 0.99 y que sea 0 cuesta ~4.6).

**Softmax**
: Generalización de la sigmoide a K clases: `softmax(z_k) = exp(z_k) / Σ exp(z_j)`. Probabilidades positivas que suman 1. Es la activación final de logística multinomial y de la última capa en clasificadores neuronales.

**Cross-entropy categórica**
: Generalización del log-loss a K clases: `-Σ_k y_k · log(p_k)` con `y` one-hot. Pareja natural de softmax.

**Calibración**
: Propiedad de que `P(y=1 | ŷ=p) ≈ p` para todo `p`. Un modelo calibrado al 0.7 acierta como positivo el 70% de las veces que dice "0.7".

**Reliability diagram**
: Gráfico de fracción observada de positivos vs score promedio en bins. Diagonal = perfecto. Curva en S (sigmoide) = probabilidades apretadas hacia el centro (falta de confianza), típica de SVM, boosting y a veces Random Forest; S invertida = sobre-confianza.

**Brier score**
: `mean((p - y)^2)`. MSE entre probabilidades y labels 0/1. Resume calibración + discriminación en un escalar. Menor = mejor.

**`CalibratedClassifierCV`**
: Wrapper de sklearn que envuelve un clasificador base y calibra sus probabilidades vía cross-validation interno. Métodos: `'sigmoid'` (Platt) o `'isotonic'`.

## 📂 Dataset / recursos

- **Iris** (3 clases) para softmax — `sklearn.datasets.load_iris()`.
- **Breast cancer Wisconsin** (binario) para logística y calibración — `load_breast_cancer()`.
- Sintético desbalanceado con `make_classification(weights=[0.9, 0.1])` para visualizar mis-calibración de un `RandomForest`.

## 🧪 Ejercicios

**1.** **Logística binaria desde cero.** Entrená `LogisticRegression()` sobre breast cancer. Reportá accuracy, log-loss y matriz de confusión. Imprimí los 5 coeficientes con mayor `|w|` e interpretá uno como odds-ratio (`exp(w)`).

**2.** **Frontera de decisión.** Con 2 features de iris (solo 2 clases primero), graficá la frontera lineal de la logística y los puntos. Cambiá `C` entre 0.01 y 100 y observá cómo la frontera se vuelve más/menos rígida.

**3.** **Softmax sobre iris.** `LogisticRegression(solver='lbfgs')`. Comparalo con `OneVsRestClassifier(LogisticRegression())` en `log_loss` y accuracy. Imprimí `predict_proba` de 3 muestras y verificá que sumen 1.

**4.** **Reliability diagram de un RandomForest.** Entrená `RandomForestClassifier(n_estimators=100)` sobre el dataset sintético desbalanceado. Computá `calibration_curve` con `n_bins=10` y graficá vs diagonal. Reportá Brier score.

**5.** **Calibrar con `CalibratedClassifierCV`.** Sobre el mismo RF: aplicá `method='sigmoid'` y `method='isotonic'` (cv=5). Re-graficá los tres reliability diagrams (RF crudo, +Platt, +isotonic) y compará Brier scores. Reportá cuál calibra mejor y por qué te parece.

## 📝 Homework verificable

Notebook que sobre `make_classification(n_samples=20000, weights=[0.9, 0.1], random_state=42)`: (a) entrena `LogisticRegression` y `RandomForestClassifier`; (b) reporta accuracy, log-loss y Brier score de ambos en test; (c) grafica reliability diagram de ambos en la misma figura; (d) calibra el RF con `CalibratedClassifierCV(method='isotonic', cv=5)` y reporta el nuevo Brier; (e) escribe 2-3 líneas interpretando: ¿quedó el RF mejor calibrado que la logística cruda?

**Criterio de aceptación:** Brier score del RF calibrado debe ser **menor** que el del RF crudo. El reliability diagram del calibrado debe estar visiblemente más cerca de la diagonal.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Usar `predict_proba` directamente para tomar decisiones con costos asimétricos sin verificar calibración | Asumir que el score es probabilidad. **Fix**: graficá `calibration_curve` primero. Si no cae sobre la diagonal, envolvelo en `CalibratedClassifierCV`. |
| `ConvergenceWarning: lbfgs failed to converge` en logística | Features sin escalar o `max_iter` bajo. **Fix**: `StandardScaler` en pipeline + `max_iter=1000`. |
| Coeficientes enormes con `C` muy alto en datos casi-separables | Sin regularización, la logística diverge cuando las clases son linealmente separables. **Fix**: dejá `C` razonable (1.0 default) o aumentá regularización. |
| Log-loss distinto con one-vs-rest en multiclase | OvR entrena K binarios independientes: sus probabilidades se renormalizan para que sumen 1. **Fix**: si las clases son excluyentes, compará con `LogisticRegression` (softmax). |
| Calibrar sobre el mismo set de entrenamiento del clasificador base | Leakage — los scores ya están sobreajustados. **Fix**: `CalibratedClassifierCV` con `cv=5` lo maneja interno; si calibrás a mano, usá un **set separado** (train / calib / test). |

## ❓ Preguntas frecuentes

**❓ ¿Por qué log-loss y no MSE para clasificación?**

Con MSE sobre una sigmoide la superficie de costo es **no convexa** (varios mínimos locales) y los gradientes se saturan en los extremos. Log-loss + sigmoide da costo convexo y gradientes limpios (`p - y`).

**❓ ¿Platt o isotonic?**

**Platt** si tenés ~1000 ejemplos de calibración y la curva de mis-calibración parece sigmoidea (típico SVM, NN pequeñas). **Isotonic** si tenés ~10k+ y/o la mis-calibración no es monótona-sigmoidea (RF, boosting). Regla práctica: probá ambos en validación y quedate con el de menor Brier.

**❓ ¿`predict_proba` de `LogisticRegression` está calibrado?**

**Generalmente sí**, porque la logística optimiza log-loss directamente — sus probabilidades suelen ser razonables. Igual chequealo con `calibration_curve` antes de usarlas para decisiones críticas; regularización fuerte (`C` chico) puede sub-confiar el output.

**❓ ¿Softmax y sigmoide son lo mismo en binario?**

Equivalentes: softmax con K=2 colapsa a sigmoide. En sklearn, con 2 clases `LogisticRegression` ajusta el modelo binario con sigmoide.

**❓ ¿Calibrar afecta el accuracy o solo las probabilidades?**

La función de Platt o isotónica es monótona, pero eso no garantiza métricas idénticas: la isotónica crea empates (puede mover el AUC), `CalibratedClassifierCV` con `cv=5` promedia varios modelos y el accuracy con umbral 0.5 puede cambiar. El objetivo es mejorar log-loss y Brier; medilo.

## 🔗 Referencias

- Géron, **cap. 4** § *Logistic Regression* y § *Softmax Regression*.
- [sklearn — Probability calibration](https://scikit-learn.org/1.8/modules/calibration.html)
- [sklearn — `LogisticRegression`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LogisticRegression.html)
- Niculescu-Mizil & Caruana (2005), *Predicting Good Probabilities With Supervised Learning*, ICML — paper canónico sobre Platt vs isotonic en RF, SVM, boosting, NB.
- Guo et al. (2017), *On Calibration of Modern Neural Networks* — temperature scaling.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-075-regresion-logistica-binaria-y-softmax-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-075-regresion-logistica-binaria-y-softmax-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 076 — Calibración de probabilidades: Platt, isotonic, temperature scaling](../076-calibracion-de-probabilidades-platt-isotonic/README.md)
