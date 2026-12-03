# Clase 090 — Stacking (stacked generalization)

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 7**. ⏱️ Duración estimada: **60 min**.

> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno combine modelos heterogéneos vía **stacking**: entrenar varios modelos base, generar predicciones out-of-fold, y entrenar un meta-modelo (**blender**) sobre esas predicciones — todo con `StackingClassifier` / `StackingRegressor` de sklearn, sin leakage.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Explicar la idea de stacking** como ensamble donde un meta-modelo aprende a combinar las predicciones de los base learners.
2. **Construir un `StackingClassifier`** con varios estimadores base y un blender (típicamente regresión logística).
3. **Justificar las predicciones out-of-fold (CV interna)** como mecanismo para evitar que el blender vea predicciones in-sample.
4. **Comparar stacking contra voting** y contra un solo modelo bien tuneado, en accuracy y costo computacional.
5. **Usar `passthrough=True`** para que el blender vea también las features originales, no solo las predicciones de los base.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Idea: ensamble de dos niveles | El meta-modelo aprende los errores correlacionados entre base learners. |
| 2 | Base learners heterogéneos | Diversidad reduce varianza del ensamble. |
| 3 | Meta-modelo (blender) | Suele ser simple (logística, lineal) para no overfitear. |
| 4 | Out-of-fold predictions | Sin esto hay leakage: el blender ve scores in-sample. |
| 5 | `StackingClassifier` / `StackingRegressor` | API sklearn que hace el CV interno por vos. |
| 6 | `passthrough` | Concatenar features originales al input del blender. |
| 7 | Costo y cuándo conviene | N entrenamientos × K folds — caro, no siempre paga. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Modelo base | Uno de los modelos que opinan sobre los datos originales. |
| Meta-modelo | El que aprende a combinar esas opiniones. |
| Meta-feature | La predicción de un modelo base usada como columna. |
| Fold | Una de las partes en que se divide el entrenamiento. |
| Out-of-fold (OOF) | Predicción hecha por un modelo que no vio esa fila. |
| Leakage | Usar en el entrenamiento información que no vas a tener al predecir. |

**Recorrido de la lección:** la idea → un ejemplo a mano → por qué OOF → comprobar la fuga → la API de sklearn → diagnóstico y práctica.

### 1. El problema y la intuición

Tenés un random forest, una SVM y un kNN con resultados parecidos, pero se equivocan en filas distintas. El voting de la clase 083 les da el mismo peso a todos, o pesos que elegís vos.

Stacking nombra un **director** que escucha a los especialistas y aprende, mirando casos resueltos, a quién creerle más. En su versión básica, el director no vuelve a estudiar el caso desde cero: recibe las opiniones.

### 2. Un ejemplo a mano

Dos modelos base dan la probabilidad de la clase 1. Un meta-modelo logístico ya entrenado usa `z = −3 + 4·p_A + 2·p_B` y `p = 1 / (1 + e^−z)`.

| Caso | `p_A` | `p_B` | Promedio | `z` | Stacking |
|---|---|---|---|---|---|
| 1 | 0.9 | 0.3 | 0.60 | 1.2 | 0.77 |
| 2 | 0.3 | 0.9 | 0.60 | 0.0 | 0.50 |

El promedio no distingue los casos. El meta-modelo sí, porque le da a A el doble de peso. Los coeficientes de este ejemplo son inventados para hacer la cuenta; en la práctica se aprenden de los datos.

### 3. De dónde salen las meta-features

El meta-modelo necesita ejemplos de "esto dijeron los modelos y esto pasó". Si les preguntamos sobre filas que ya estudiaron, responden de memoria. La solución es rotar:

![Cinco folds: cada fila es predicha por un modelo que no la usó para entrenar](img/oof.svg)

1. Dividí train en 5 partes.
2. Entrená cada modelo base con 4 y predecí la restante.
3. Repetí hasta que cada fila tenga una predicción OOF.
4. Entrená el meta-modelo con esas predicciones.
5. Reentrená cada base con **todo** train, para usarlos al predecir datos nuevos.

### 4. La fuga, comprobada

Combinamos un árbol sin límite (memoriza) con una regresión logística. Construimos el meta-modelo de las dos maneras.

```python
import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict, train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = make_classification(3000, 20, n_informative=10, random_state=42)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, random_state=42)
bases = [DecisionTreeClassifier(random_state=42), LogisticRegression()]

dentro = np.column_stack([m.fit(X_tr, y_tr).predict_proba(X_tr)[:, 1] for m in bases])
oof = np.column_stack([cross_val_predict(m, X_tr, y_tr, cv=5, method="predict_proba")[:, 1]
                       for m in bases])
test = np.column_stack([m.fit(X_tr, y_tr).predict_proba(X_te)[:, 1] for m in bases])

for nombre, Z in [("in-sample", dentro), ("out-of-fold", oof)]:
    meta = LogisticRegression().fit(Z, y_tr)
    print(nombre, "coef:", meta.coef_[0].round(2),
          "train:", round(meta.score(Z, y_tr), 3), "test:", round(meta.score(test, y_te), 3))
```

![Coeficientes del meta-modelo entrenado con predicciones in-sample y out-of-fold](img/fuga.svg)

Con predicciones in-sample, el árbol parece perfecto: recibe coeficiente 8.84 contra 2.04, el meta-modelo marca 1.0 en train y cae a 0.837 en test. Con OOF, el orden se invierte (2.07 el árbol, 4.75 la logística) y el test sube a 0.869. El 1.0 era una ilusión.

### 5. La API de sklearn

`StackingClassifier` hace los cinco pasos. Los modelos sensibles a la escala van dentro de un pipeline, así el escalador se ajusta en cada fold.

```python
from sklearn.ensemble import RandomForestClassifier, StackingClassifier, VotingClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

estimadores = [
    ("rf", RandomForestClassifier(n_estimators=100, random_state=42)),
    ("svc", make_pipeline(StandardScaler(), SVC(random_state=42))),
    ("knn", make_pipeline(StandardScaler(), KNeighborsClassifier(15))),
]
stack = StackingClassifier(estimadores, final_estimator=LogisticRegression(), cv=5)
voto = VotingClassifier(estimadores, voting="hard")

for nombre, modelo in estimadores + [("voting", voto), ("stacking", stack)]:
    print(nombre, round(modelo.fit(X_tr, y_tr).score(X_te, y_te), 3))
print(stack.stack_method_)
```

`stack_method_` muestra qué usa de cada base: `predict_proba` si existe y, si no, `decision_function`. Por eso la SVM funciona acá sin `probability=True`.

En esta corrida stacking y voting empatan en 0.933, apenas por encima de la SVM (0.931). Mirá la tabla con criterio: es **una sola partición**. Diferencias de pocas milésimas pueden cambiar de signo con otra semilla; para decidir, usá validación cruzada por fuera del stacking e informá la dispersión.

Con `passthrough=True` el meta-modelo recibe además las columnas originales. Gana información, pero también más formas de sobreajustar y sensibilidad a la escala de esas columnas.

El costo es real: con `cv=5`, cada base se entrena 6 veces (5 para OOF y 1 final).

### 6. Diagnóstico, cuándo usarlo y qué sigue

| Síntoma | Qué revisar |
|---|---|
| Train casi perfecto y test mucho peor | Meta-features in-sample o preprocesamiento ajustado fuera del fold. |
| No mejora al mejor modelo base | Los modelos se equivocan igual; sumá diversidad o quedate con el mejor. |
| Datos temporales con resultados demasiado buenos | La validación mezcla pasado y futuro; hace falta un esquema temporal propio. |
| Predicción demasiado lenta | Quitá bases que aportan poco. |

Usalo cuando una mejora pequeña vale el costo y la complejidad. No lo uses si tenés que explicar el modelo en dos frases o hay muy pocos datos. En la **clase 091** cambiamos de problema: qué pasa cuando el número de columnas crece demasiado.

### Practicá antes de los ejercicios

1. Con 3 modelos base y problema binario, ¿cuántas meta-features hay sin `passthrough`?
2. Con `cv=10`, ¿cuántas veces se entrena cada base?
3. ¿Por qué las predicciones OOF son más honestas?
4. ¿Para qué se reentrenan las bases con todo train?

**Respuestas**

1. Tres: una columna por modelo.
2. Once: diez para OOF y una final.
3. Porque cada fila la predice un modelo que no la vio.
4. Para que al predecir datos nuevos aprovechen todos los ejemplos disponibles.

### Ideas para llevarte

- Stacking aprende la regla de combinación.
- El meta-modelo debe entrenarse con predicciones OOF.
- La diversidad de errores importa más que la cantidad de modelos.
- Un meta-modelo simple es un buen punto de partida.

## 📖 Definiciones y características

**Stacking (stacked generalization)**
: Técnica de ensamble donde se entrenan **M modelos base** sobre el train set; sus predicciones (out-of-fold) se usan como features para entrenar un **meta-modelo** que aprende a combinarlas. Introducido por Wolpert (1992).

**Base learners (nivel 0)**
: Los modelos individuales del ensamble. Conviene que sean **heterogéneos** (p. ej. RandomForest + SVM + KNN) — si todos cometen los mismos errores, stackearlos no agrega información.

**Meta-modelo / blender (nivel 1)**
: Modelo que toma como input las predicciones de los base learners y produce la predicción final. Suele ser **simple** (LogisticRegression, Ridge) porque su input ya es altamente predictivo y un modelo complejo overfitearía.

**`StackingClassifier` / `StackingRegressor`**
: Implementación de sklearn (`sklearn.ensemble`). API: `StackingClassifier(estimators=[(nombre, modelo), ...], final_estimator=Logistic(), cv=5)`. Internamente entrena los base con CV para generar predicciones out-of-fold, después reentrena cada base sobre todo el train, y entrena el blender sobre las predicciones OOF.

**Out-of-fold predictions (OOF)**
: Para cada fila del train, su predicción del base learner se genera cuando esa fila estuvo en el **fold de validación** (no en el de entrenamiento). Esto garantiza que el blender ve predicciones generadas por un modelo que no vio esa fila — evita el leakage.

**`cv` en stacking**
: Número de folds para generar las predicciones OOF. Default 5. Más folds → menos varianza en las features del blender, pero más costo (cada base se entrena `cv` veces).

**`passthrough=True`**
: Concatena las **features originales `X`** al input del blender, junto con las predicciones de los base. El blender puede así aprovechar tanto los meta-features como las features crudas. Útil cuando los base learners no capturan toda la señal.

**Stacking vs voting**
: Voting (hard/soft) **promedia** o **vota** las predicciones de los base con pesos fijos. Stacking **aprende los pesos** (y combinaciones no lineales) vía el blender. Más expresivo pero más caro y más propenso a overfit si el blender es complejo.

## 📂 Dataset / recursos

`load_breast_cancer` o `make_classification(n_samples=2000)` de sklearn — suficiente para mostrar el patrón sin tiempos largos de CV.

## 🧪 Ejercicios

**1.** **Stacking básico.** Construí un `StackingClassifier` con tres base learners (RandomForest, SVC con `probability=True`, KNN) y `LogisticRegression` como blender. Reportá accuracy con `cross_val_score(cv=5)`.

**2.** **Comparación contra base learners solos.** Evaluá los tres base learners individualmente con el mismo CV. ¿El stacking supera al mejor solo? ¿Por cuánto?

**3.** **`passthrough=True`.** Repetí el ejercicio 1 con `passthrough=True`. ¿Mejora la accuracy? Pensá por qué (el blender ve features originales además de las predicciones).

**4.** **Variando `cv`.** Probá `cv=3`, `cv=5`, `cv=10` en el stacking. Mirá accuracy y tiempo de entrenamiento. Trade-off típico.

**5.** **Stacking vs Voting.** Entrená un `VotingClassifier(voting='soft')` con los mismos tres base. Compará accuracy contra stacking. Discutí costo computacional.

## 📝 Homework verificable

Notebook con `make_classification(n_samples=3000, n_features=20, n_informative=10, random_state=42)`: (a) entrenar 3 base learners individuales y reportar CV-accuracy; (b) entrenar `StackingClassifier` con esos 3 + `LogisticRegression` blender; (c) repetir con `passthrough=True`; (d) entrenar `VotingClassifier(voting='soft')` con los mismos base; (e) tabla comparativa final con accuracy, std y tiempo de entrenamiento.

**Criterio de aceptación:** El stacking iguala o supera al mejor base learner individual. La tabla comparativa muestra los 5 modelos (3 base + stacking + voting) con accuracy media ± std y tiempo.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| El stacking da peor que el mejor base learner solo | Base learners poco diversos (todos árboles, p. ej.) o blender overfitea. **Fix**: usá modelos heterogéneos y un blender simple (logística con regularización). |
| Blender entrenado sobre las mismas predicciones que vio el base → **leakage** | Pasaste predicciones in-sample al blender en vez de OOF. **Fix**: usá `StackingClassifier` (hace el CV interno) o, si lo armás manual, `cross_val_predict` para generar las predicciones del blender. |
| `SVC` sin `predict_proba` dentro de `StackingClassifier` | No es un error: con `stack_method='auto'` usa `decision_function`. `SVC(probability=True)` solo hace falta si querés probabilidades, y es más lento. |
| Stacking tarda 10× más que un solo modelo | Es esperable: `M base × K folds + 1 blender`. **Fix**: bajá `cv`, usá `n_jobs=-1`, o evaluá si el upside en accuracy justifica el costo. |
| `passthrough=True` empeora el resultado | El blender se confunde con muchas features irrelevantes. **Fix**: dejá `passthrough=False` (default) o usá un blender con regularización fuerte (Ridge, Lasso). |

## ❓ Preguntas frecuentes

**❓ ¿Stacking vs voting — cuándo cuál?**

**Voting** si querés algo rápido, simple y los base learners son razonablemente parejos: promedia probas (soft) o vota clases (hard) con pesos fijos. **Stacking** si tenés tiempo de CV y los base learners cometen errores **distintos** — el blender aprende a explotar esa diversidad. La mejora de accuracy, si aparece, suele ser modesta y cuesta bastante más cómputo: medila en tus datos.

**❓ ¿Qué modelo conviene como blender?**

Algo **simple y regularizado**: `LogisticRegression` (clasificación) o `Ridge` (regresión) son la elección estándar. Modelos complejos (RandomForest, XGBoost) como blender suelen overfitear las M predicciones OOF.

**❓ ¿Cuántos base learners?**

3-5 está bien. Más allá, la ganancia marginal cae rápido y el costo escala lineal. Lo importante es que sean **heterogéneos** (familias distintas), no que sean muchos.

**❓ ¿Puedo apilar stackings (multinivel)?**

Técnicamente sí (Kaggle lo hace), pero la ganancia marginal vs costo es brutal y el riesgo de overfit explota. Para producción: un solo nivel de stacking es el sweet spot.

**❓ ¿Sirve stacking si tengo poca data?**

Mal. Con N chico, las predicciones OOF tienen mucha varianza y el blender no encuentra señal estable. Bajo ese régimen, un modelo solo bien tuneado o un VotingClassifier suelen ganarle.

## 🔗 Referencias

- Géron, **cap. 7** § *Stacking*.
- Wolpert, D. (1992). *Stacked Generalization*. Neural Networks 5(2).
- [sklearn `StackingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingClassifier.html)
- [sklearn `StackingRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.StackingRegressor.html)
- [sklearn user guide — Stacked generalization](https://scikit-learn.org/1.8/modules/ensemble.html#stacked-generalization)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-090-stacking-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-090-stacking-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 091 — La maldición de la dimensionalidad](../091-maldicion-de-la-dimensionalidad/README.md)
