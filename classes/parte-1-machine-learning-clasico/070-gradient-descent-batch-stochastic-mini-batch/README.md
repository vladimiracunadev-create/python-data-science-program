# Clase 070 — Gradient Descent: batch, stochastic, mini-batch

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 4**. ⏱️ Duración estimada: **60 min**.
>
> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno entienda gradient descent como motor de optimización para entrenar modelos lineales cuando la ecuación normal no escala, y sepa elegir entre **batch (BGD)**, **stochastic (SGD)** y **mini-batch GD** según tamaño del dataset, ruido tolerable y costo por iteración. Que además dimensione el rol del **learning rate** y del **feature scaling**, y use `SGDRegressor` de scikit-learn.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Explicar el gradiente** de la MSE en regresión lineal y por qué moverse en `-∇` minimiza el costo.
2. **Diferenciar BGD vs SGD vs mini-batch** en términos de costo por iteración, varianza del paso y memoria.
3. **Diagnosticar la curva de costo** (divergente, oscilante, lenta, suave) e inferir si el `learning_rate` está mal seteado.
4. **Aplicar feature scaling** (`StandardScaler`) antes de cualquier GD y justificar por qué sin escalado SGD diverge o tarda 100×.
5. **Entrenar `SGDRegressor`** con `learning_rate='invscaling'` y comparar coeficientes contra `LinearRegression` (ecuación normal).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Gradiente de la MSE y regla de update `θ := θ - η·∇` | Es el núcleo de todo ML moderno (incluye redes neuronales). |
| 2 | Batch GD: usa todo el dataset por step | Convergencia suave, pero O(m) por iteración → no escala. |
| 3 | Stochastic GD: 1 muestra por step | Muy rápido y escala, pero ruidoso; nunca converge "exacto". |
| 4 | Mini-batch GD: lotes de 32–256 | Equilibrio práctico, aprovecha vectorización / GPU. |
| 5 | Learning rate `η` y learning schedule | Demasiado alto diverge, demasiado bajo no termina. |
| 6 | Feature scaling como prerrequisito | Sin escalar, las curvas de nivel son elipses y GD zigzaguea. |
| 7 | `SGDRegressor` de sklearn | API estándar, soporta `partial_fit` (online learning). |

## 🧠 Explicación paso a paso

### 1. El problema

Entrenar un modelo es buscar los parámetros `θ` que hacen **mínimo** el error. En regresión lineal existe una fórmula directa (la ecuación normal), pero se vuelve cara cuando hay muchas columnas, y la mayoría de los modelos no tiene ninguna fórmula. Necesitamos una forma de **acercarnos** a la solución por pasos.

### 2. La intuición

Imaginá que bajás un cerro con niebla. No ves el valle, pero sí sentís la inclinación bajo tus pies. La estrategia es simple: dar un paso cuesta abajo, volver a medir y repetir.

- El **cerro** es la función de costo (el error para cada valor de `θ`).
- La **inclinación** es el gradiente.
- El **largo del paso** es el learning rate `η`.

### 3. Un ejemplo que se puede hacer a mano

Tres datos: `x = [1, 2, 3]`, `y = [2, 4, 6]`. El modelo es `ŷ = θ·x`; a simple vista, la respuesta es `θ = 2`. Veamos cómo la encuentra el algoritmo partiendo de `θ = 0`.

1. **Predecir:** `ŷ = [0, 0, 0]`.
2. **Medir el error** (`ŷ − y`): `[−2, −4, −6]`. El costo MSE es `(4 + 16 + 36) / 3 = 18.67`.
3. **Calcular el gradiente:** `(2/3)·Σ x·(ŷ − y) = (2/3)·(−2 − 8 − 18) = −18.67`. Es negativo: si `θ` **sube**, el costo **baja**.
4. **Dar el paso** con `η = 0.1`: `θ = 0 − 0.1·(−18.67) = 1.87`.

Con un solo paso el costo cayó de 18.67 a 0.08. Los siguientes valores de `θ` son `1.991`, `1.999` y `2.000`. Los pasos se achican solos porque, cerca del mínimo, la pendiente es casi plana.

### 4. Por qué importa tanto el learning rate

![Tres learning rates sobre la misma curva de costo: lento, convergente y divergente](img/learning-rate.svg)

| `η` | Valores de `θ` en los primeros pasos | Qué pasa |
|---|---|---|
| 0.01 | 0 → 0.19 → 0.36 → 0.51 | Va en la dirección correcta, pero avanza muy poco. |
| 0.10 | 0 → 1.87 → 1.99 → 2.00 | Llega en pocos pasos. |
| 0.23 | 0 → 4.29 → −0.63 → 5.02 | Cada salto cruza el valle y cae más arriba que antes. |

En este ejemplo el límite está en `η ≈ 0.214`. Ese número **depende de la escala de `x`**: si `x` fuera mil veces más grande, el límite sería un millón de veces más chico. Por eso se escalan las features antes de usar gradient descent.

### 5. El mismo ejemplo en código

```python
import numpy as np

x = np.array([1.0, 2.0, 3.0])
y = np.array([2.0, 4.0, 6.0])

theta = 0.0                      # punto de partida
eta = 0.1                        # largo del paso

for paso in range(1, 5):
    error = theta * x - y                    # cuánto me equivoco en cada dato
    gradiente = 2 * np.mean(x * error)       # pendiente del costo en theta
    theta = theta - eta * gradiente          # moverse cuesta abajo
    print(paso, round(theta, 4))
```

Cambiá `eta` a `0.01` y a `0.23` y compará la salida con la tabla.

### 6. Batch, stochastic y mini-batch: cuántos datos mirar antes de cada paso

El ejemplo usó **todos** los datos en cada paso. Con millones de filas, eso significa recorrer millones de filas para moverse una sola vez. La alternativa es estimar la pendiente con una parte de los datos: la estimación es menos exacta, pero mucho más barata.

![Trayectorias de batch, mini-batch y stochastic gradient descent](img/variantes-gd.svg)

La figura usa 200 datos sintéticos (`y = 4 + 3x + ruido`):

- **Batch** va derecho, pero cada paso lee las 200 filas.
- **Stochastic** hace 200 actualizaciones leyendo los datos una sola vez; se acerca rápido y después sigue rebotando alrededor de la solución.
- **Mini-batch** queda en el medio: camino casi recto y pasos baratos.

El rebote de stochastic no es un error del código: cada fila "opina" distinto sobre hacia dónde bajar. Se reduce achicando `η` a medida que avanza el entrenamiento (el *learning schedule*).

### 7. Cuándo usarlo y qué sigue

- Si los datos entran en memoria y las columnas son pocas, `LinearRegression` es más simple y no requiere ajustar `η`.
- Si hay muchísimas filas, llegan de a poco o el modelo no tiene solución cerrada, usá gradient descent.
- En la **clase 071** se agregan términos polinomiales. Eso crea columnas con escalas muy distintas, así que el escalado visto acá vuelve a ser necesario.

> **Comprobá que entendiste:** si el costo sube en cada iteración, ¿qué cambiás primero y por qué?

## 📖 Definiciones y características

**Gradiente `∇MSE(θ)`**
: Vector de derivadas parciales del costo respecto a cada parámetro. Apunta en la dirección de **máximo crecimiento** del error → restarlo (`-η·∇`) reduce el costo. Para MSE: `∇ = (2/m)·Xᵀ(Xθ - y)`.

**Learning rate `η` (eta)**
: Tamaño del paso. Hiperparámetro crítico. Muy alto: el costo diverge o oscila. Muy bajo: tarda eternidades. Valores típicos: `0.001` a `0.1`.

**Batch Gradient Descent (BGD)**
: Cada update usa **todas** las `m` muestras. Costo por iteración O(m·n). Determinista, converge suave al mínimo global (en problemas convexos como MSE). Inviable con `m > 10⁶`.

**Stochastic Gradient Descent (SGD)**
: Cada update usa **una sola** muestra (elegida al azar). Costo O(n) por iteración. Camino ruidoso, "rebota" cerca del mínimo sin asentarse → requiere `learning_schedule` decreciente para que el ruido baje con el tiempo.

**Mini-batch Gradient Descent**
: Usa lotes de tamaño `b` (típicamente 32, 64, 128, 256). Combina lo mejor: vectorizable (rápido en GPU), menos ruidoso que SGD, mucho más liviano que BGD. Es el estándar de facto en deep learning.

**Epoch**
: Una pasada completa sobre el dataset. En SGD, una epoch = `m` updates. En mini-batch con batch_size `b`, una epoch = `m/b` updates.

**Learning schedule**
: Función que **baja `η` con el tiempo**. Patrón común: `η_t = η₀ / (1 + decay·t)`. En sklearn: `learning_rate='invscaling'` con `eta0` y `power_t`.

**Feature scaling**
: Llevar las features a escala comparable (`StandardScaler`: media 0, std 1). Sin esto, una feature con valores `[0, 10⁶]` domina el gradiente y otra con `[0, 1]` es invisible → GD zigzaguea por un valle alargado.

## 📂 Dataset / recursos

`sklearn.datasets.fetch_california_housing` (20.640 filas, 8 features, escalas muy distintas → caso ideal para mostrar la necesidad de scaling).

## 🧪 Ejercicios

**1.** **BGD a mano.** Implementá BGD en NumPy para regresión lineal sobre un dataset sintético (`y = 4 + 3x + ruido`). Loopeá 1000 iteraciones con `η=0.1`. Graficá la trayectoria de `θ₀, θ₁` y la curva de costo.

**2.** **SGD a mano.** Mismo dataset. Implementá SGD con `learning_schedule` `η_t = 5 / (50 + t)`. Compará la trayectoria contra BGD: tendría que ser visiblemente más ruidosa pero más rápida en wall-clock.

**3.** **Efecto del learning rate.** Corré BGD con `η ∈ {0.001, 0.01, 0.1, 0.5, 1.0}`. Graficá las 5 curvas de costo en un mismo plot. Identificá cuál diverge y cuál es absurdamente lenta.

**4.** **Scaling sí/no.** Sobre California Housing, entrená `SGDRegressor` (a) sin escalar y (b) con `StandardScaler`. Reportá `n_iter_` y `score` en cada caso. Tiene que haber un orden de magnitud de diferencia.

**5.** **`SGDRegressor` vs `LinearRegression`.** Entrená ambos sobre California Housing escalado. Compará coeficientes y R². Tienen que dar muy parecidos (SGD es aproximación estocástica de la solución cerrada).

## 📝 Homework verificable

Notebook con California Housing: (a) train/test split 80/20; (b) pipeline `StandardScaler` + `SGDRegressor(max_iter=1000, tol=1e-3, learning_rate='invscaling', eta0=0.01)`; (c) reportá R² en test y `n_iter_` real; (d) repetí sin scaler y mostrá que `n_iter_` se dispara o que R² cae; (e) graficá la curva de loss vs epoch usando `partial_fit` en loop manual.

**Criterio de aceptación:** R² test ≥ 0.55 con scaler. Sin scaler, R² baja al menos 0.1 puntos o aparece `ConvergenceWarning`.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `ConvergenceWarning: Maximum number of iteration reached` con SGD | Olvidaste el `StandardScaler`. **Fix**: meté `SGDRegressor` en un `Pipeline` con `StandardScaler` adelante. Sin escalar, SGD necesita 100× más iteraciones (o no converge). |
| El costo **diverge** (sube en lugar de bajar) | `learning_rate` demasiado alto. **Fix**: bajalo un orden de magnitud (`η=0.1 → η=0.01`). Regla: si en las primeras 10 iteraciones el costo crece, ya está mal. |
| SGD nunca "se asienta", el costo oscila para siempre | Falta `learning_schedule` que baje `η` con el tiempo. **Fix**: en sklearn, `learning_rate='invscaling'`. A mano: `η_t = η₀ / (1 + decay·t)`. |
| Coeficientes de `SGDRegressor` distintos a `LinearRegression` | Si entrenaste con datos no escalados, los coeficientes viven en otra escala. **Fix**: escalá siempre antes de comparar. Igual no van a ser idénticos: SGD es estocástico. |
| `partial_fit` parece arrancar de cero en cada llamada | Si reinstanciás el modelo dentro del loop, sí arranca de cero. **Fix**: instanciá `SGDRegressor` **fuera** del loop y llamá `partial_fit` adentro. |

## ❓ Preguntas frecuentes

**❓ ¿BGD, SGD o mini-batch?**

**Mini-batch** en el 90% de los casos. **BGD** solo si el dataset entra cómodo en RAM y `m < ~10⁴`. **SGD puro** (batch_size=1) casi nunca en la práctica — sirve para entender el concepto y para online learning donde llegan muestras una por una. `SGDRegressor` de sklearn internamente puede comportarse como mini-batch dependiendo del solver.

**❓ ¿Por qué `LinearRegression` no usa GD?**

Porque para MSE existe **solución cerrada** (ecuación normal: `θ = (XᵀX)⁻¹Xᵀy`). Es exacta y no tiene hiperparámetros. Pero invertir `XᵀX` es O(n³) en features y O(m·n²) en muestras → con muchas features (n > 10⁴) o `XᵀX` mal condicionada, GD gana.

**❓ ¿Cómo elijo `η`?**

Empezá con `0.01`. Si diverge, dividilo por 10. Si converge pero lento, multiplicalo por 3. Mejor aún: **grid search** sobre `eta0` con cross-validation. En deep learning hay schedulers más sofisticados (Adam, cosine annealing), pero para ML clásico `invscaling` alcanza.

**❓ ¿Qué tamaño de mini-batch uso?**

32, 64, 128 o 256. Potencias de 2 porque la GPU las prefiere. Más chico → más ruido, más updates por epoch. Más grande → más estable, pero menos pasos. 32 es el default histórico (Bengio); 256 es común con datasets grandes.

**❓ ¿`StandardScaler` o `MinMaxScaler` antes de GD?**

**`StandardScaler`** por default — centra en 0 (importante para que el gradiente no tenga sesgo direccional) y normaliza varianza. `MinMaxScaler` lo usás si necesitás un rango acotado (ej. imágenes a `[0,1]`).

## 🔗 Referencias

- Géron, **cap. 4** — *Training Models*, sección "Gradient Descent".
- [scikit-learn — `SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html)
- [scikit-learn — Stochastic Gradient Descent user guide](https://scikit-learn.org/1.8/modules/sgd.html)
- [Sebastian Ruder — *An overview of gradient descent optimization algorithms*](https://www.ruder.io/optimizing-gradient-descent/)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-070-gradient-descent-batch-stochastic-mini-batch-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-070-gradient-descent-batch-stochastic-mini-batch-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 071 — Regresión polinomial](../071-regresion-polinomial/README.md)
