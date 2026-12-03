# Clase 079 — SVM para regresión (SVR)

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 5**. ⏱️ Duración estimada: **50 min**.
>
> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Aplicar Support Vector Machines al problema de regresión: entender el truco del *epsilon-insensitive loss* (ajustar dentro de un tubo de tolerancia en vez de minimizar el error puntual), entrenar `LinearSVR` y `SVR` con kernel, y elegir cuándo conviene SVR sobre regresión lineal clásica.

## 📚 Resultados de aprendizaje

Al finalizar la clase, vas a poder:

- Explicar la lógica de SVR: con un tubo de ancho fijo por ε, buscar una función lo más plana posible que deje la mayoría de los puntos dentro.
- Entrenar un `LinearSVR` y un `SVR(kernel="rbf")` de scikit-learn con sus hiperparámetros (`epsilon`, `C`, `gamma`).
- Interpretar el efecto de `epsilon` (ancho del tubo) y `C` (penalización por puntos fuera del tubo) en el bias-variance trade-off.
- Comparar SVR vs `LinearRegression` / `Ridge` en un dataset con outliers.
- Justificar cuándo SVR escala mal (`SVR` es O(m²–m³)) y conviene `LinearSVR` u otro modelo.

## 🗺️ Temas

1. De SVM clasificación a SVM regresión: invertir el objetivo.
2. *Epsilon-insensitive loss*: errores menores a ε no se penalizan.
3. `LinearSVR`: caso lineal, escala bien (O(m)).
4. `SVR` con kernel RBF: regresión no lineal, costo cuadrático.
5. Hiperparámetros clave: `epsilon`, `C`, `gamma`, `kernel`.
6. Robustez frente a outliers comparada con OLS.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Residuo | Diferencia entre el valor real y el predicho. |
| Tubo `ε` | Franja de `±ε` alrededor de la predicción donde el error se perdona. |
| Pérdida `ε`-insensible | `max(0, abs(residuo) − ε)`: solo cobra lo que sobresale del tubo. |
| Vector de soporte | Fila que queda sobre el borde del tubo o fuera de él, y define la solución. |
| `C` | Cuánto pesan los errores frente a la sencillez del modelo. |
| `gamma` | Alcance de cada fila en el kernel RBF: alto significa muy local. |

**Recorrido de la lección:** el problema → el tubo → las cuentas a mano → outliers → kernel y `ε` → diagnóstico → práctica.

### 1. El problema

La regresión por mínimos cuadrados eleva cada error al cuadrado. Un error de 10 pesa cien veces más que uno de 1, así que unas pocas filas raras pueden arrastrar la recta. Además, a menudo un error pequeño no importa: si estimás tiempos de entrega, equivocarte en un minuto puede dar igual.

SVR (*Support Vector Regression*) incorpora las dos ideas: ignora los errores chicos y cobra los grandes en forma lineal.

### 2. La intuición

Imaginá que tenés que tender un caño de grosor fijo que contenga la mayor cantidad posible de puntos. Los puntos que quedan adentro no te empujan en ninguna dirección. Los que quedan afuera tiran del caño, y tiran con la **misma fuerza**, estén un poco o muy lejos.

En clasificación (clases 077 y 078) se buscaba dejar las filas **fuera** de la calle. En regresión se busca dejarlas **dentro**. El grosor `ε` lo fijás vos: el modelo no lo agranda ni lo achica.

![Recta con su tubo épsilon; los puntos dentro no pagan y el de afuera paga lo que sobresale](img/tubo-epsilon.svg)

### 3. Las cuentas a mano

Supongamos la recta `ŷ = x`, con `ε = 0.5` y cinco filas:

| `x` | `y` | Residuo | Pérdida `ε`-insensible | Error cuadrático |
|---|---|---|---|---|
| 1 | 1.2 | 0.2 | 0 | 0.04 |
| 2 | 1.7 | −0.3 | 0 | 0.09 |
| 3 | 3.0 | 0.0 | 0 | 0.00 |
| 4 | 5.5 | 1.5 | 1.0 | 2.25 |
| 5 | 5.1 | 0.1 | 0 | 0.01 |

Solo la cuarta fila paga. Lo que SVR minimiza, en una dimensión, es:

`½·w² + C · Σ pérdida`

Con `w = 1` y `C = 1` da `0.5 + 1·1.0 = 1.5`. El primer término empuja hacia una función **plana** (pendiente chica); el segundo, hacia respetar los datos. `C` decide cuánto pesa cada uno. Esa es la cuenta para *una* recta candidata: entrenar es buscar la que la hace mínima.

![Comparación de las pérdidas cuadrática, absoluta y épsilon-insensible](img/perdidas.svg)

### 4. Qué pasa con los outliers

Generamos datos con pendiente real 2 y después sumamos 25 a las ocho filas con mayor `x`.

```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.svm import LinearSVR

rng = np.random.default_rng(42)
x = rng.uniform(0, 10, 100)
y = 2 * x + 1 + rng.normal(0, 1, 100)
y_sucio = y.copy()
y_sucio[np.argsort(x)[-8:]] += 25        # 8 % de filas contaminadas
X = x.reshape(-1, 1)

for nombre, objetivo in [("limpio", y), ("con outliers", y_sucio)]:
    ols = LinearRegression().fit(X, objetivo)
    svr = LinearSVR(epsilon=1.0, C=1.0, max_iter=100_000, random_state=42).fit(X, objetivo)
    print(nombre, "pendiente OLS:", round(ols.coef_[0], 2), "SVR:", round(svr.coef_[0], 2))
```

Con datos limpios ambos recuperan una pendiente de 2.01. Con outliers, mínimos cuadrados sube a 3.19 y SVR queda en 2.19. La protección es frente a valores raros en `y`; una fila extrema en `x` todavía puede mover la recta.

### 5. Kernel y efecto de `ε`

Para una relación curva se usa `SVR` con kernel RBF, el mismo truco de la clase 078. Acá `y = sin(x) + ruido`, con desvío del ruido 0.2.

```python
from sklearn.model_selection import train_test_split
from sklearn.svm import SVR

rng = np.random.default_rng(7)
x = np.sort(rng.uniform(-3, 3, 300))
y = np.sin(x) + rng.normal(0, 0.2, 300)
X_train, X_test, y_train, y_test = train_test_split(
    x.reshape(-1, 1), y, test_size=0.3, random_state=42)

for eps in [0.01, 0.1, 0.3, 0.6, 1.5]:
    m = SVR(kernel="rbf", C=10, gamma=0.5, epsilon=eps).fit(X_train, y_train)
    mae = np.mean(np.abs(m.predict(X_test) - y_test))
    print(f"eps={eps:<5} soportes={len(m.support_):>3}  MAE test={mae:.3f}")
```

| `ε` | Vectores de soporte (de 210) | MAE test |
|---|---|---|
| 0.01 | 200 | 0.149 |
| 0.1 | 119 | 0.148 |
| 0.3 | 20 | 0.148 |
| 0.6 | 2 | 0.190 |
| 1.5 | 0 | 0.662 |

![Dos modelos SVR con distinto épsilon sobre una senoide, con sus vectores de soporte marcados](img/epsilon-soportes.svg)

- Con `ε` muy chico, casi todas las filas son vectores de soporte y predecir sale caro.
- Con un `ε` cercano al ruido, quedan muchas menos filas y el error casi no cambia.
- Con `ε` demasiado grande, el tubo traga la señal y el modelo se vuelve plano.

Como `ε` se mide en las **unidades de `y`**, un valor razonable para precios en millones no sirve para temperaturas. Las columnas de `X`, además, tienen que estar en escalas comparables: con varias columnas, usá un `Pipeline` con `StandardScaler`.

### 6. Diagnóstico y cuándo usarlo

| Síntoma | Qué probar |
|---|---|
| Predicción casi constante | Bajar `ε`; subir `C`. |
| Casi todas las filas son soportes | Subir `ε`. |
| Muy bien en train y mal en test | Bajar `gamma` o `C`. |
| Aviso de que no convergió | Escalar y subir `max_iter`. |
| El entrenamiento no termina | Pasar a `LinearSVR` o a una muestra. |

Usalo con datasets chicos o medianos, relaciones no lineales y algunos valores raros en el objetivo. No lo uses si tenés cientos de miles de filas con kernel, o si necesitás intervalos de predicción: SVR devuelve un solo número.

SVR depende de distancias y productos entre filas, por eso es sensible a la escala. En la **clase 080** aparecen los árboles de decisión, que preguntan por una columna a la vez y no necesitan escalado.

### Practicá antes de los ejercicios

1. Con `ε = 0.5`, ¿cuánto paga un residuo de −2? ¿Y uno de 0.4?
2. Si borrás una fila que está estrictamente dentro del tubo y reentrenás, ¿qué pasa con la solución?
3. Multiplicás `y` por 1000 sin tocar `ε` ni `C`. ¿Qué cambia?
4. ¿Por qué subir `ε` suele acelerar las predicciones de un SVR con kernel?

**Respuestas**

1. `2 − 0.5 = 1.5`; el segundo paga 0.
2. En teoría no cambia: no era vector de soporte.
3. El tubo queda mil veces más angosto en términos relativos, y `C` limita cuánto puede crecer la función: hay que reajustar ambos.
4. Porque quedan menos vectores de soporte, y cada predicción se calcula contra ellos.

### Ideas para llevarte

- SVR perdona los errores menores que `ε` y cobra el resto en forma lineal.
- Las filas fuera del tubo o en su borde son las que sostienen el modelo.
- `ε` se elige en las unidades del objetivo.
- Es más resistente que mínimos cuadrados a outliers en `y`, no inmune.
- El kernel da curvas, a cambio de un costo que crece rápido con las filas.

## 📖 Definiciones y características

- **SVR (Support Vector Regression):** algoritmo de regresión que busca una función que se desvíe a lo sumo ε de cada target, manteniéndola lo más "plana" posible (margen máximo).
- **Epsilon-tube (tubo ε):** banda de ancho 2ε alrededor de la predicción donde los errores no cuentan. Solo los puntos fuera del tubo aportan a la pérdida.
- **LinearSVR:** implementación lineal de SVR basada en `liblinear`. Escala linealmente con el tamaño del dataset; no soporta kernels.
- **Kernel SVR:** `SVR` de scikit-learn usa `libsvm`; soporta kernels (`rbf`, `poly`, `sigmoid`) para capturar no linealidad, pero su complejidad es entre O(m²) y O(m³).
- **Hiperparámetro C:** controla la penalización por puntos fuera del tubo. `C` chico → modelo más regularizado (tubo "flexible"); `C` grande → ajuste más estricto.
- **Hiperparámetro epsilon:** define el ancho del tubo de insensibilidad. ε grande → menos vectores de soporte, modelo más simple; ε chico → ajuste más fino, más vectores.
- **Robust regression:** SVR es menos sensible que OLS a outliers porque la pérdida es lineal fuera del tubo (no cuadrática).

## 📂 Dataset / recursos

- **California Housing** (`sklearn.datasets.fetch_california_housing`) para regresión realista.
- Dataset sintético con outliers (`make_regression` + ruido pesado) para mostrar robustez.
- Géron, *Hands-On ML* (3ª ed.), cap. 5, sección "SVM Regression".

## 🧪 Ejercicios

1. **Tubo ε en 2D.** Generá `y = 0.5x + ruido`, entrená `LinearSVR(epsilon=0.5)` y graficá la recta junto al tubo ±ε. Marcá los puntos que quedan sobre el borde o fuera del tubo (`LinearSVR` no expone `support_`: calculalos con los residuos).
2. **Efecto de `epsilon`.** Repetí el ejercicio 1 con ε ∈ {0.1, 0.5, 1.5}. ¿Cómo cambia la cantidad de puntos sobre el borde o fuera del tubo y el MSE en test?
3. **Kernel RBF.** En un dataset no lineal (`y = sin(x) + ruido`), compará `LinearSVR` vs `SVR(kernel="rbf", gamma="scale")`. Reportá MAE y graficá ambas curvas.
4. **Grid search.** Sobre California Housing, hacé `GridSearchCV` con `SVR` variando `C ∈ {0.1, 1, 10}` y `gamma ∈ {"scale", 0.01, 0.1}`. No uses más de 5 000 muestras (cuidado con el costo cuadrático).
5. **Robustez vs OLS.** Inyectá 5% de outliers en un dataset lineal y compará `LinearRegression`, `Ridge` y `LinearSVR`. ¿Cuál degrada menos?

## 📝 Homework verificable

Entregar un script `svr_california.py` que:

1. Cargue California Housing y aplique `StandardScaler` (¡SVR exige escalado!).
2. Entrene `LinearSVR(epsilon=0.5, C=1.0, random_state=42)` y un `SVR(kernel="rbf", C=10, gamma="scale")` sobre un subset de 5 000 muestras.
3. Reporte RMSE en test para ambos modelos.

**Criterio de aceptación:** `LinearSVR` RMSE < 0.85 y `SVR-RBF` RMSE < 0.65 sobre el split de test (`train_test_split(random_state=42, test_size=0.2)`).

## ⚠️ Errores comunes

- **No escalar los features.** SVR es extremadamente sensible a la escala: sin `StandardScaler`, los hiperparámetros pierden sentido y el entrenamiento no converge.
- **Usar `SVR` con kernel sobre datasets grandes.** Para más de ~10 000 muestras, `SVR` se vuelve impracticable. Usá `LinearSVR` o `SGDRegressor(loss="epsilon_insensitive")`.
- **Confundir `epsilon` de SVR con `epsilon` de optimizadores.** Acá ε es el ancho del tubo de tolerancia, no una tolerancia numérica de convergencia.
- **Dejar `C` en el default sin tunear.** El default `C=1.0` rara vez es óptimo; siempre validá con CV.
- **Fijar `dual` sin necesidad.** En `LinearSVR`, `dual` puede cambiar mucho el tiempo según `n_samples` y `n_features`; en scikit-learn 1.8 el default ya es `"auto"`.

## ❓ Preguntas frecuentes

- **¿SVR vs Linear Regression cuándo conviene cuál?** OLS minimiza el error cuadrático medio (sensible a outliers, óptimo si el ruido es gaussiano). SVR ignora errores chicos (dentro del tubo ε) y penaliza linealmente los grandes: más robusto a outliers y suele generalizar mejor con pocos datos ruidosos. Si tu dataset es limpio y grande, OLS/Ridge suele ser más simple y rápido.
- **¿Cómo elijo `epsilon`?** Empezá con una fracción del desvío estándar del target (p. ej. ε ≈ 0.1·σ(y)) y ajustá con CV. Con ε cercano a 0, la pérdida se acerca al error absoluto (no al cuadrático); uno muy grande genera un modelo casi constante.
- **¿SVR devuelve probabilidades o intervalos?** No. SVR predice un valor puntual. Para intervalos de predicción usá *quantile regression*, *conformal prediction* o un modelo bayesiano.
- **¿Por qué SVR con kernel es tan lento?** Calcula la matriz kernel (m × m) y resuelve un QP. La complejidad va de O(m²) a O(m³). Para datasets grandes, `LinearSVR` o `Nystroem` + `LinearSVR` (kernel approximation) son alternativas viables.
- **¿Conviene SVR para deep learning / problemas con millones de muestras?** No. Para esas escalas, gradient boosting (XGBoost, LightGBM) o redes neuronales superan a SVR tanto en performance como en costo.

## 🔗 Referencias

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow* (3ª ed.), O'Reilly, cap. 5 — "SVM Regression".
- Smola, A. & Schölkopf, B. *A Tutorial on Support Vector Regression* (2004).
- scikit-learn docs: [`sklearn.svm.SVR`](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.SVR.html) y [`sklearn.svm.LinearSVR`](https://scikit-learn.org/1.8/modules/generated/sklearn.svm.LinearSVR.html).
- scikit-learn user guide: [Support Vector Machines — Regression](https://scikit-learn.org/1.8/modules/svm.html#regression).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-079-svm-para-regresion-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-079-svm-para-regresion-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 080 — Árboles de decisión: entrenamiento, visualización, CART](../080-arboles-de-decision-entrenamiento-visualizacion-cart/README.md)
