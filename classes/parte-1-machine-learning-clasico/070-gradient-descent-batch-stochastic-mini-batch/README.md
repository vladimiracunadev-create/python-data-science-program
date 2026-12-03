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

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Parámetro (`θ`) | Número que el modelo **aprende**, por ejemplo la pendiente de una recta. |
| Hiperparámetro | Número que **elegís vos** antes de entrenar, por ejemplo `η`. |
| Costo (MSE) | Promedio de los errores al cuadrado: cuanto más bajo, mejor. |
| Derivada | Cuánto cambia el costo si movés un poquito un parámetro, y en qué dirección. |
| Gradiente | La lista de derivadas, una por parámetro. |

**Recorrido de la lección:** el problema → un parámetro → el learning rate → dos parámetros → variantes por tamaño de lote → escalado → diagnóstico → práctica.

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

**¿De dónde sale la fórmula del gradiente?** El costo es `MSE(θ) = (1/m)·Σ (θ·x − y)²`. Al derivar respecto de `θ` aparecen tres piezas:

- El `2` baja del cuadrado.
- `(θ·x − y)` es el error: cuanto más grande, más fuerte la corrección.
- La `x` que multiplica indica cuánto influye `θ` en esa predicción. Con `x = 0`, ese dato no puede opinar sobre `θ`.

El signo da la dirección: gradiente negativo, `θ` sube; gradiente positivo, `θ` baja. Por eso la regla **resta**: `θ ← θ − η·gradiente`.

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

### Con dos parámetros: lo mismo, dos veces

Ahora `ŷ = θ₀ + θ₁·x`, con `x = [1, 2, 3]` e `y = [5, 7, 9]` (la respuesta es `θ₀ = 3`, `θ₁ = 2`). Cada parámetro tiene su propia derivada:

- `∂/∂θ₀ = (2/m)·Σ error`
- `∂/∂θ₁ = (2/m)·Σ (error · x)`

Partiendo de `(0, 0)`, los errores son `[−5, −7, −9]`, las derivadas `−14` y `−30.67`, y con `η = 0.1` se llega a `(1.40, 3.07)`.

| Iteración | `θ₀` | `θ₁` | Costo |
|---|---|---|---|
| 1 | 1.40 | 3.07 | 1.04 |
| 2 | 1.29 | 2.71 | 0.42 |
| 3 | 1.35 | 2.73 | 0.39 |
| 10 | 1.61 | 2.61 | 0.28 |
| 50 | 2.47 | 2.23 | 0.04 |
| 200 | 2.99 | 2.01 | 0.00003 |

Mirá lo que pasa: el costo cae muchísimo en los primeros pasos y después avanza lento. Los dos parámetros están **acoplados** (si sube la pendiente, el intercepto óptimo baja), y eso crea un valle estrecho que cuesta recorrer.

Escrito con matrices, el código sirve para cualquier cantidad de columnas:

```python
import numpy as np

x = np.array([1.0, 2.0, 3.0])
y = np.array([5.0, 7.0, 9.0])
X = np.c_[np.ones_like(x), x]          # primera columna de unos para θ0

theta = np.zeros(2)
for iteracion in range(200):
    error = X @ theta - y
    gradiente = 2 / len(y) * X.T @ error
    theta -= 0.1 * gradiente

print(theta.round(2))                  # [2.99 2.01]
```

### 6. Batch, stochastic y mini-batch: cuántos datos mirar antes de cada paso

El ejemplo usó **todos** los datos en cada paso. Con millones de filas, eso significa recorrer millones de filas para moverse una sola vez. La alternativa es estimar la pendiente con una parte de los datos: la estimación es menos exacta, pero mucho más barata.

![Trayectorias de batch, mini-batch y stochastic gradient descent](img/variantes-gd.svg)

La figura usa 200 datos sintéticos (`y = 4 + 3x + ruido`):

- **Batch** va derecho, pero cada paso lee las 200 filas.
- **Stochastic** hace 200 actualizaciones leyendo los datos una sola vez; se acerca rápido y después sigue rebotando alrededor de la solución.
- **Mini-batch** queda en el medio: camino casi recto y pasos baratos.

El rebote de stochastic no es un error del código: cada fila "opina" distinto sobre hacia dónde bajar. Se reduce achicando `η` a medida que avanza el entrenamiento (el *learning schedule*).

**Tres palabras que se confunden.** Una *iteración* es una actualización de parámetros; una *epoch* es una pasada por todos los datos; el *batch size* es cuántas filas usa cada actualización. Con 100.000 filas:

| Variante | Batch size | Actualizaciones por epoch |
|---|---|---|
| Batch | 100.000 | 1 |
| Mini-batch | 32 | 3.125 |
| Stochastic | 1 | 100.000 |

Mini-batch desde cero son dos bucles:

```python
import numpy as np

rng = np.random.default_rng(42)
x = rng.standard_normal(200)
y = 4 + 3 * x + rng.standard_normal(200)
X = np.c_[np.ones_like(x), x]

theta = np.zeros(2)
batch_size = 20
for epoch in range(20):
    orden = rng.permutation(len(y))              # mezclar en cada epoch
    for inicio in range(0, len(y), batch_size):
        idx = orden[inicio:inicio + batch_size]  # un lote
        gradiente = 2 / len(idx) * X[idx].T @ (X[idx] @ theta - y[idx])
        eta = 5 / (50 + epoch * 10 + inicio / batch_size)   # learning schedule
        theta -= eta * gradiente

print(theta.round(2))   # cerca de [4, 3]
```

Con `batch_size = 200` es batch; con `1`, stochastic. Se **mezclan** las filas porque, si vinieran ordenadas (por fecha o por clase), cada lote empujaría en una dirección sesgada.

El *learning schedule* empieza con pasos grandes para avanzar y los achica para asentarse. Achicarlos demasiado rápido congela el modelo antes de llegar.

### Escalado: el requisito que más se olvida

Dos columnas: una entre 0 y 1, otra entre 0 y 10. El costo se curva mucho más en una dirección que en la otra y sus curvas de nivel son elipses alargadas. Un único `η` tiene que ser chico para no divergir en la dirección empinada, y entonces avanza muy lento en la plana.

![Curvas de nivel y trayectoria de gradient descent sin escalar y con escalado](img/escalado.svg)

En este ejemplo, con el `η` seguro de cada caso, sin escalar hacen falta **358 pasos** y escalando **1**. El caso escalado es tan extremo porque las dos columnas casi no están correlacionadas; con datos reales la mejora suele ser menor.

Cuando la diferencia de escala es mayor, directamente falla:

```python
import numpy as np
from sklearn.linear_model import SGDRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(42)
X = np.c_[rng.uniform(0, 1, 1000), rng.uniform(0, 1000, 1000)]
y = 5 + 3 * X[:, 0] + 0.02 * X[:, 1] + rng.normal(0, 0.5, 1000)

sin_escalar = SGDRegressor(random_state=42).fit(X, y)
con_escalado = make_pipeline(StandardScaler(), SGDRegressor(random_state=42)).fit(X, y)

print(sin_escalar.score(X, y))    # un R² enormemente negativo: divergió
print(con_escalado.score(X, y))   # ≈ 0.99
```

El `Pipeline` garantiza además que el escalador se ajuste solo con los datos de entrenamiento.

### Diagnóstico: mirar la curva antes de tocar nada

![Curvas de costo adecuada, lenta y divergente](img/diagnostico.svg)

1. **¿El costo sube o aparece `nan`?** Bajá `η` unas diez veces y revisá el escalado.
2. **¿Baja, pero sigue cayendo al terminar?** Subí `η` o dale más epochs.
3. **¿Baja y después oscila?** Es ruido de los lotes chicos: usá un schedule o un lote mayor.
4. **¿Se estabiliza en un valor alto?** El optimizador quizá ya hizo su trabajo y el problema es el modelo (demasiado simple) o los datos.

### 7. Cuándo usarlo y qué sigue

- Si los datos entran en memoria y las columnas son pocas, `LinearRegression` es más simple y no requiere ajustar `η`.
- Si hay muchísimas filas, llegan de a poco o el modelo no tiene solución cerrada, usá gradient descent.
- En la **clase 071** se agregan términos polinomiales. Eso crea columnas con escalas muy distintas, así que el escalado visto acá vuelve a ser necesario.

> **Comprobá que entendiste:** si el costo sube en cada iteración, ¿qué cambiás primero y por qué?

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. En el ejemplo de un parámetro, si partís de `θ = 4`, ¿el gradiente es positivo o negativo?
2. Con 6.400 filas, `batch_size = 64` y 5 epochs, ¿cuántas actualizaciones hay?
3. ¿Por qué el test set no debe usarse para calcular la media del escalador?
4. Tu curva de costo baja muy suave y a las 1.000 iteraciones sigue bajando. ¿Qué probás?

**Respuestas**

1. Positivo: las predicciones se pasan, así que `θ` tiene que bajar.
2. `6400 / 64 = 100` por epoch; en total, **500**.
3. Porque metería información del test en el entrenamiento (*data leakage*) y la evaluación saldría optimista.
4. Un `η` mayor (revisando que no diverja) y confirmar que las features estén escaladas.

### Ideas para llevarte

- Gradient descent repite: predecir, medir, derivar, corregir.
- `η` controla el tamaño del paso; su valor útil depende de la escala de los datos.
- El tamaño del lote cambia costo por paso por ruido.
- Escalar no es un detalle: puede decidir si el entrenamiento converge.
- La curva de costo es tu instrumento de diagnóstico.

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
