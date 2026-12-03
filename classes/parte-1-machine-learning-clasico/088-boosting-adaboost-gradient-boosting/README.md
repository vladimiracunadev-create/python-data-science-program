# Clase 088 — Boosting: AdaBoost y Gradient Boosting

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 7**. ⏱️ Duración estimada: **70 min**.

> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Entender la idea de **boosting** como combinación secuencial de aprendices débiles, dominar los dos enfoques clásicos —**AdaBoost** (reponderar errores) y **Gradient Boosting** (ajustar al residuo)— y saber tunear `learning_rate`, `n_estimators` y aplicar **early stopping** con `staged_predict`.

## 📚 Resultados de aprendizaje

Al terminar la clase vas a poder:

1. Explicar la diferencia conceptual entre **bagging** (paralelo, varianza) y **boosting** (secuencial, sesgo).
2. Entrenar un `AdaBoostClassifier` y un `GradientBoostingClassifier` de scikit-learn, leyendo correctamente sus hiperparámetros.
3. Entender por qué `learning_rate` y `n_estimators` se mueven en sentidos opuestos (shrinkage).
4. Implementar **early stopping** en boosting usando `staged_predict` sobre un set de validación.
5. Decidir cuándo conviene AdaBoost, cuándo Gradient Boosting clásico y cuándo saltar directo a las librerías de la 089.

## 🗺️ Temas

- Intuición: muchos clasificadores débiles → uno fuerte.
- **AdaBoost**: peso a las muestras mal clasificadas; `SAMME` (la variante `SAMME.R` fue retirada de las versiones recientes de scikit-learn).
- **Gradient Boosting**: cada árbol ajusta el **residuo** (gradiente de la loss) del ensemble previo.
- Hiperparámetros clave: `n_estimators`, `learning_rate`, `max_depth`, `subsample` (stochastic gradient boosting).
- `staged_predict` / `staged_predict_proba`: predicciones intermedias para early stopping.
- Curvas de error vs. número de estimadores: detectar el "codo".
- Limitaciones: entrenamiento secuencial (no se paraleliza tan bien como bagging).

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Modelo débil | Uno simple que acierta poco más que adivinando, como un árbol de una sola pregunta. |
| Secuencial | Cada modelo se entrena después de ver los errores de los anteriores. |
| Peso de una fila | Cuánta atención le presta el siguiente modelo. |
| Residuo | Valor real menos predicción actual. |
| `learning_rate` | Fracción de cada corrección que realmente se aplica. |
| Early stopping | Quedarse con la cantidad de árboles donde el error de validación fue mínimo. |

**Recorrido de la lección:** la idea → AdaBoost a mano → gradient boosting a mano → código desde cero → cuándo parar → diagnóstico y práctica.

### 1. El problema y la intuición

En bagging y random forest los árboles se entrenan por separado y se promedian: eso calma la varianza. Pero si cada modelo es demasiado simple, promediar muchos parecidos no lo vuelve mucho más capaz.

Boosting hace otra cosa. Pensá en preparar un examen: hacés una prueba, mirás **en qué fallaste** y estudiás justo eso; después repetís. Cada ronda es un modelo chico dedicado a lo que el conjunto todavía no resuelve.

### 2. AdaBoost: subir el peso de los errores

Cinco filas empiezan con peso `0.2` cada una. El primer *stump* (árbol de una pregunta) falla en una sola.

1. **Error ponderado:** `ε = 0.2`.
2. **Voz del modelo:** `α = ½·ln((1 − ε)/ε) = ½·ln(4) = 0.693`. Cuanto menor el error, más pesa su voto.
3. **Repesar:** la fila fallada se multiplica por `e^α = 2` y las acertadas por `e^−α = 0.5`: quedan `0.4` y `0.1, 0.1, 0.1, 0.1`.
4. **Normalizar** para que sumen 1: la fallada pasa a **0.5** y cada una de las otras a **0.125**.

El siguiente stump ve que esa única fila vale tanto como las otras cuatro juntas. La predicción final es un voto ponderado por `α`. Esta es la versión binaria clásica; sklearn usa SAMME, cuya escala de `α` difiere en un factor 2.

![Pesos de cinco filas antes y después de una ronda de AdaBoost](img/pesos-adaboost.svg)

### 3. Gradient boosting: predecir lo que falta

Datos: `x = [1, 2, 3, 4]`, `y = [2, 4, 9, 13]`.

1. **Punto de partida:** el promedio, `7`, para todas las filas.
2. **Residuos:** `y − 7 = [−5, −3, 2, 6]`.
3. **Árbol chico sobre los residuos:** la pregunta `x ≤ 2.5` produce las hojas `−4` y `+4`.
4. **Actualizar** con `learning_rate = 0.5`: la predicción pasa a `[5, 5, 9, 9]`.
5. **Nuevos residuos:** `[−3, −1, 0, 4]`. El error cuadrático medio bajó de 18.5 a 6.5.

El árbol siguiente aprende esos residuos. Se llama *gradient* porque, con error cuadrático, el residuo es (salvo una constante) el gradiente negativo de la pérdida: es el descenso por gradiente de la clase 070, pero cada paso es un árbol. Con otra pérdida cambia lo que persigue cada árbol, no el esquema.

### 4. Desde cero y contra sklearn

```python
import numpy as np
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.tree import DecisionTreeRegressor

X = np.array([[1.0], [2.0], [3.0], [4.0]])
y = np.array([2.0, 4.0, 9.0, 13.0])

pred = np.full(4, y.mean())                      # arranque: el promedio
for ronda in range(1, 4):
    residuo = y - pred                           # lo que falta explicar
    arbol = DecisionTreeRegressor(max_depth=1, random_state=0).fit(X, residuo)
    pred += 0.5 * arbol.predict(X)               # aplicar solo una parte
    print(ronda, pred.round(3), "MSE:", round(float(np.mean((y - pred) ** 2)), 3))

gb = GradientBoostingRegressor(n_estimators=3, learning_rate=0.5,
                               max_depth=1, random_state=0).fit(X, y)
print("sklearn:", gb.predict(X).round(3))
```

![Predicciones de gradient boosting con 1, 3 y 30 árboles sobre los cuatro puntos](img/etapas.svg)

Las tres rondas manuales coinciden con sklearn. Con más árboles la escalera se acerca a los puntos; con suficientes, también perseguiría el ruido.

### 5. Cuándo parar

A diferencia de un random forest, agregar árboles en boosting **puede empeorar** el resultado. `staged_predict_proba` entrega las predicciones después de cada árbol sin reentrenar.

```python
from sklearn.datasets import make_moons
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import log_loss
from sklearn.model_selection import train_test_split

X, y = make_moons(600, noise=0.3, random_state=42)
X_resto, X_test, y_resto, y_test = train_test_split(X, y, test_size=1 / 3, random_state=42)
X_tr, X_val, y_tr, y_val = train_test_split(X_resto, y_resto, test_size=0.25, random_state=42)

for lr in (1.0, 0.1):
    m = GradientBoostingClassifier(n_estimators=500, learning_rate=lr,
                                   random_state=42).fit(X_tr, y_tr)
    perdida = [log_loss(y_val, p) for p in m.staged_predict_proba(X_val)]
    mejor = int(np.argmin(perdida)) + 1
    print(f"lr={lr}: mejor n={mejor}, val={perdida[mejor - 1]:.3f}, con 500={perdida[-1]:.3f}")
```

![Pérdida de validación según la cantidad de árboles para dos learning rates](img/early-stopping.svg)

Con `learning_rate = 1.0` el mínimo aparece en 4 árboles y a los 500 la pérdida sube de 0.295 a 1.548. Con `0.1` el mínimo llega en 78 árboles, es algo mejor (0.269) y el deterioro es más lento. Pasos chicos piden más árboles.

La cantidad se elige con **validación**; el test queda para el final. Si usás el test para elegir `n`, el número que informes saldrá optimista. Por eso el homework separa una validación dentro de train.

También podés pedirle a sklearn que pare solo, con `n_iter_no_change` y `validation_fraction`.

### 6. Diagnóstico, cuándo usarlo y qué sigue

| Síntoma | Qué probar |
|---|---|
| Error de train casi cero y validación que sube | Menos árboles, `learning_rate` menor, árboles menos profundos. |
| Train y validación altos | Más árboles o `max_depth` mayor: todavía falta capacidad. |
| AdaBoost empeora con datos mal etiquetados | Insiste en las filas imposibles; probá gradient boosting con más regularización. |
| Resultado inestable entre particiones | `subsample` menor que 1 y validación cruzada. |

Boosting suele rendir muy bien en datos tabulares. No es la primera opción si necesitás un modelo que se lea de un vistazo o un entrenamiento que se paralelice por árbol. La **clase 089** presenta XGBoost, LightGBM y CatBoost: la misma idea, con mucha más ingeniería.

### Practicá antes de los ejercicios

1. Real 10, predicción actual 6. ¿Qué intenta predecir el próximo árbol con error cuadrático?
2. Si ese árbol acierta el residuo y `learning_rate = 0.1`, ¿cuál es la nueva predicción?
3. En AdaBoost binario, ¿qué `α` recibe un modelo con error 0.5?
4. ¿Por qué no se pueden entrenar los árboles de boosting todos a la vez?

**Respuestas**

1. El residuo, 4.
2. `6 + 0.1·4 = 6.4`.
3. Cero: es como tirar una moneda, no vota.
4. Porque cada uno necesita las predicciones acumuladas de los anteriores.

### Ideas para llevarte

- Bagging promedia modelos independientes; boosting encadena correcciones.
- AdaBoost cambia los pesos de las filas; gradient boosting cambia el objetivo.
- `learning_rate` y número de árboles se ajustan juntos.
- Early stopping se decide con validación, no con test.

## 📖 Definiciones y características

- **Boosting**: meta-algoritmo que entrena modelos en **serie**, donde cada uno corrige los errores del anterior. Reduce sesgo (a diferencia del bagging, que reduce varianza).
- **AdaBoost (Adaptive Boosting)**: en cada iteración aumenta el peso de las muestras mal clasificadas y entrena un nuevo weak learner sobre la distribución reponderada. La predicción final es un voto ponderado.
- **Gradient Boosting**: en cada iteración entrena un árbol nuevo para predecir el **residuo** (gradiente negativo de la loss) del ensemble actual. Generaliza AdaBoost a cualquier función de pérdida diferenciable.
- **learning_rate (η)**: factor de **shrinkage** que escala la contribución de cada árbol nuevo. Valores chicos (0.01–0.1) regularizan; obligan a usar más `n_estimators`.
- **n_estimators**: cantidad de aprendices débiles. En boosting puede haber **sobreajuste** si crece demasiado (a diferencia de Random Forest).
- **Weak learner**: modelo apenas mejor que el azar. En sklearn, por defecto, un árbol de profundidad 1 (decision stump) para AdaBoost y profundidad 3 para Gradient Boosting.
- **Residuo**: diferencia entre el target real y la predicción acumulada del ensemble; lo que falta por explicar.
- **staged_predict**: iterador que devuelve la predicción del ensemble usando 1, 2, … N estimadores. Sirve para graficar la curva de error y detectar el número óptimo.
- **Shrinkage**: técnica de regularización que multiplica cada contribución por `learning_rate < 1`; baja el riesgo de overfitting al costo de más iteraciones.

## 📂 Dataset / recursos

- `sklearn.datasets.make_moons(n_samples=500, noise=0.30, random_state=42)` para la parte visual.
- `sklearn.datasets.load_breast_cancer()` para comparar AdaBoost vs. Gradient Boosting en un problema real.
- `sklearn.ensemble.AdaBoostClassifier`, `GradientBoostingClassifier`, `GradientBoostingRegressor`.
- Géron, cap. 7, sección **"Boosting"** (AdaBoost + Gradient Boosting + Early Stopping).

## 🧪 Ejercicios

1. **AdaBoost desde cero conceptual**: entrená un `AdaBoostClassifier(n_estimators=200, learning_rate=0.5)` sobre `make_moons`. Graficá la frontera de decisión con 1, 10, 50 y 200 estimadores.
2. **Gradient Boosting paso a paso**: usá `GradientBoostingRegressor(max_depth=2, n_estimators=3, learning_rate=1.0)` sobre datos sintéticos `y = x² + ruido`. Mostrá las predicciones intermedias entrenando 3 árboles a mano sobre residuos sucesivos y verificá que coinciden con el ensemble.
3. **Trade-off learning_rate ↔ n_estimators**: compará `(lr=1.0, n=50)` vs. `(lr=0.1, n=500)` vs. `(lr=0.01, n=5000)` en `breast_cancer`. Reportá accuracy y tiempo de fit.
4. **Early stopping con staged_predict**: entrená `GradientBoostingClassifier(n_estimators=500, learning_rate=0.05)` y, usando `staged_predict` sobre validación, encontrá el `n_estimators` óptimo. Reentrená con ese valor.
5. **Stochastic Gradient Boosting**: agregale `subsample=0.5` al modelo de (4). ¿Mejora la generalización? ¿Por qué?

## 📝 Homework verificable

Sobre `load_breast_cancer()` con `train_test_split(test_size=0.2, random_state=42, stratify=y)`:

1. Entrené `AdaBoostClassifier(n_estimators=200, learning_rate=0.5, random_state=42)` y `GradientBoostingClassifier(n_estimators=200, learning_rate=0.1, max_depth=3, random_state=42)`.
2. Para el Gradient Boosting, encontrá el `best_n` separando una validación dentro de train (`test_size=0.2, random_state=42, stratify=y_train`) y usando `staged_predict_proba` con `log_loss` sobre ella; después reentrená con todo train. El test se usa solo al final.
3. Reportá accuracy de los tres modelos (AdaBoost, GB completo, GB con `best_n`).

**Criterio de aprobación**: `accuracy ≥ 0.92` en test para el GB con early stopping y `best_n < 200` (debe recortar de verdad).

## ⚠️ Errores comunes

1. **Subir `n_estimators` sin bajar `learning_rate`**: termina sobreajustando feo. Si subís uno, bajá el otro.
2. **Usar árboles profundos en AdaBoost**: el algoritmo asume **weak learners**. Stumps (`max_depth=1`) suelen funcionar mejor que árboles grandes.
3. **Comparar boosting con random forest a igualdad de `n_estimators`**: no son comparables; en boosting cada árbol depende del anterior.
4. **Olvidar `random_state`**: tanto AdaBoost como Gradient Boosting son deterministas dado el seed, pero al cambiar la versión de sklearn los defaults se mueven.
5. **No escalar… no hace falta**: los métodos basados en árboles no necesitan escalado. El error inverso (escalar de más por las dudas) infla el pipeline sin beneficio.

## ❓ Preguntas frecuentes

1. **¿AdaBoost o Gradient Boosting?** En la práctica, Gradient Boosting gana casi siempre en tabular: es más flexible (cualquier loss), maneja mejor el ruido y tiene early stopping natural. AdaBoost queda como curiosidad histórica y para casos muy específicos con pocos features.
2. **¿learning_rate alto o bajo?** Bajo (0.05–0.1) con muchos estimadores **regulariza mejor** y suele dar el mejor test score, a costa de tiempo de entrenamiento. Alto (0.5–1.0) entrena rápido pero sobreajusta.
3. **¿Cuántos `n_estimators` poner?** Empezá con 500–1000 y dejá que **early stopping** lo recorte. No es como Random Forest, acá "más" no es siempre mejor.
4. **¿Por qué `staged_predict` y no `validation_fraction` directamente?** `GradientBoostingClassifier` ya trae `n_iter_no_change` y `validation_fraction` desde sklearn 0.20; `staged_predict` te sirve para **graficar** la curva y entender qué pasa, no solo para parar.
5. **¿Es paralelizable?** No de forma trivial: cada árbol depende del anterior. Por eso XGBoost / LightGBM / CatBoost (clase 089) usan trucos a nivel de **construcción de cada árbol** para acelerar.

## 🔗 Referencias

- Géron, **Hands-On Machine Learning**, 3ra ed., cap. 7 — "Ensemble Learning and Random Forests", sección **Boosting**.
- scikit-learn user guide: [Ensemble methods → Boosting](https://scikit-learn.org/1.8/modules/ensemble.html#adaboost).
- Friedman, J. (2001). *Greedy Function Approximation: A Gradient Boosting Machine*. Annals of Statistics.
- Freund & Schapire (1997). *A Decision-Theoretic Generalization of On-Line Learning and an Application to Boosting*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-088-boosting-adaboost-gradient-boosting-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-088-boosting-adaboost-gradient-boosting-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 089 — XGBoost, LightGBM y CatBoost](../089-xgboost-lightgbm-catboost/README.md)
