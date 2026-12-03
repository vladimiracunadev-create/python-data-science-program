# Clase 069 — Regresión lineal: ecuación normal vs gradient descent

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 4** § *Linear Regression*. ⏱️ Duración estimada: **60 min**.
>
> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno entienda regresión lineal desde adentro: la hipótesis $\hat{y} = \theta^T x$, por qué se usa **MSE** como costo, las **dos formas** de resolverla (ecuación normal cerrada vs gradient descent iterativo), y cuándo conviene cada una según el tamaño del dataset y la cantidad de features.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Escribir la hipótesis lineal** $\hat{y} = \theta_0 + \theta_1 x_1 + \dots + \theta_n x_n$ en forma matricial $X\theta$.
2. **Derivar la ecuación normal** $\theta = (X^T X)^{-1} X^T y$ y resolverla con NumPy.
3. **Usar `LinearRegression` de sklearn** y entender que internamente usa pseudoinversa SVD (más estable que la ecuación normal).
4. **Comparar complejidad**: ecuación normal $O(n^3)$ en features vs gradient descent $O(mn)$ por iteración.
5. **Justificar la elección** entre forma cerrada y GD según $n$ features y $m$ muestras.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Hipótesis lineal y notación vectorial | Base de todo modelo lineal (incluso logística y SVM lineal). |
| 2 | MSE como función de costo | Convexa, derivable, mínimo global garantizado. |
| 3 | Ecuación normal (forma cerrada) | Solución exacta en un solo paso. |
| 4 | Pseudoinversa SVD | Lo que sklearn usa por debajo — funciona aunque $X^T X$ sea singular. |
| 5 | Gradient descent (intuición) | Cuando $n$ es grande, la ecuación normal no escala. |
| 6 | Complejidad computacional | $O(n^3)$ vs $O(mn)$ por iteración — define el límite práctico. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Intercepto (`θ₀`) | Valor predicho cuando todas las features valen 0. |
| Pendiente (`θ₁`) | Cuánto cambia la predicción al subir la feature en 1. |
| Residuo | Diferencia entre lo predicho y lo real. |
| MSE | Promedio de los residuos al cuadrado. |
| Matriz de diseño (`X`) | Los datos, con una primera columna de unos para el intercepto. |
| Colinealidad | Una columna se puede reconstruir a partir de otras. |

**Recorrido de la lección:** el problema → la intuición → la ecuación normal a mano → código → gradient descent → costos → cuando la inversa falla → diagnóstico → práctica.

### 1. El problema

Tenés puntos que siguen aproximadamente una recta y querés **la mejor**. Para decir "mejor" hace falta una regla: la de mínimos cuadrados elige la recta con menor MSE.

### 2. La intuición

Imaginá que cada punto está atado a la recta con un resorte vertical. La energía de un resorte crece con el cuadrado de su estiramiento. La recta se acomoda donde la energía total es mínima, y un punto muy alejado tira muchísimo.

![Tres puntos, la recta de mínimos cuadrados y sus residuos verticales](img/residuos.svg)

### 3. La ecuación normal, a mano

Datos: `x = [1, 2, 3]`, `y = [2, 3, 5]`. La fórmula sale de igualar a cero el gradiente del MSE:

`XᵀX·θ = Xᵀy`

1. `X` tiene una columna de unos y otra con `x`.
2. `XᵀX = [[3, 6], [6, 14]]` (cantidad de filas, suma de `x`, suma de `x²`).
3. `Xᵀy = [10, 23]` (suma de `y`, suma de `x·y`).
4. Hay que resolver `3θ₀ + 6θ₁ = 10` y `6θ₀ + 14θ₁ = 23`.
5. Restando dos veces la primera a la segunda queda `2θ₁ = 3`, así que `θ₁ = 1.5` y `θ₀ = 1/3`.

Las predicciones son `1.83, 3.33, 4.83`, los residuos `−0.17, 0.33, −0.17` y el MSE `0.056`. Ninguna otra recta logra menos.

### 4. En código: tres caminos, un resultado

```python
import numpy as np
from sklearn.linear_model import LinearRegression

x = np.array([1.0, 2.0, 3.0])
y = np.array([2.0, 3.0, 5.0])
X = np.c_[np.ones_like(x), x]                  # columna de unos + feature

theta = np.linalg.solve(X.T @ X, X.T @ y)      # resolver, sin invertir
print("ecuación normal:", theta.round(3))
print("lstsq:          ", np.linalg.lstsq(X, y, rcond=None)[0].round(3))
skl = LinearRegression().fit(x[:, None], y)    # él maneja el intercepto
print("sklearn:        ", round(skl.intercept_, 3), skl.coef_.round(3))
print("MSE:", round(np.mean((X @ theta - y) ** 2), 4))
```

Usamos `solve` en lugar de `inv`: resuelve el sistema directamente, con menos cuentas y menos error de redondeo. `lstsq` (y `LinearRegression` con datos densos) no forma `XᵀX`: trabaja sobre `X` con una descomposición en valores singulares.

¿Por qué evitar `XᵀX`? El **número de condición** mide cuánto se pueden amplificar los errores, y al formar el producto se eleva al cuadrado.

### 5. El otro camino: gradient descent

En vez de resolver de un golpe, partís de `θ = (0, 0)` y repetís `θ ← θ − η·(2/m)·Xᵀ(Xθ − y)`. En los tres puntos, con `η = 0.1`, el primer paso lleva a `(0.67, 1.53)`.

Con 100 datos sintéticos (`y = 4 + 3x + ruido`):

```python
rng = np.random.default_rng(42)
x = 2 * rng.random(100)
y = 4 + 3 * x + rng.standard_normal(100)
X = np.c_[np.ones(100), x]

exacta = np.linalg.solve(X.T @ X, X.T @ y)
print("exacta:", exacta.round(4))

theta = np.zeros(2)
for paso in range(1, 1001):
    theta -= 0.1 * 2 / len(y) * X.T @ (X @ theta - y)
    if paso in (10, 100, 500, 1000):
        print(paso, theta.round(4))

print("condición de X:", round(np.linalg.cond(X), 1),
      " de XᵀX:", round(np.linalg.cond(X.T @ X), 1))
```

La solución exacta es `(3.9487, 3.0383)`: cerca de `(4, 3)` pero no igual, porque hay ruido. Gradient descent llega a `(3.9079, 3.0743)` en 100 pasos y coincide a cuatro decimales a los 1.000.

![Distancia entre gradient descent y la solución exacta a lo largo de las iteraciones](img/convergencia.svg)

### 6. Cuánto cuesta cada uno

Con `m` filas y `n` columnas:

| Método | Costo aproximado | Nota |
|---|---|---|
| Ecuación normal | `O(m·n²)` para armar `XᵀX` + `O(n³)` para resolver | Sin hiperparámetros |
| Mínimos cuadrados por SVD | `O(m·n²)` si `m ≥ n` | Más estable |
| Batch GD | `O(m·n)` **por iteración** | El total depende de las iteraciones |

Duplicar las filas duplica aproximadamente el costo que depende de `m`. Duplicar las columnas multiplica la parte cúbica por 8 y la parte `m·n²` por 4. Por eso al medir tiempos no siempre vas a ver una curva cúbica: depende de `m`, de `n` y de la biblioteca de álgebra.

### 7. Cuando la inversa no existe

Si agregás una columna que es el doble de otra, hay **infinitas** soluciones con el mismo error.

```python
X_col = np.c_[X, 2 * x]                         # tercera columna = 2 * segunda
print("columnas:", X_col.shape[1], "rango:", np.linalg.matrix_rank(X_col))
theta_col = np.linalg.pinv(X_col) @ y
print(theta_col.round(3))
print("pendiente efectiva:", round(theta_col[1] + 2 * theta_col[2], 4))
```

El rango es 2 con 3 columnas. `pinv` elige, entre todas las soluciones, la de **menor norma**: reparte `0.608` y `1.215`, que combinados dan la misma pendiente de 3.038. Las predicciones están bien; los coeficientes por separado **no se pueden interpretar**.

### 8. Diagnóstico, cuándo usarlo y qué sigue

- **Residuos con forma de curva:** la relación no es lineal (clase 071).
- **Residuos que se abren como un embudo:** la varianza no es constante; probá transformar `y`.
- **Un punto arrastra la recta:** revisá outliers o usá una pérdida robusta.
- **Coeficientes enormes o inestables:** colinealidad; regularizá (clase 073).
- **Gradient descent diverge:** bajá `η` y escalá las features.

Con datos densos que entran en memoria y pocas columnas, usá `LinearRegression`. Con muchísimas columnas, o datos que no entran en memoria o llegan de a poco, usá métodos iterativos. No hay un número mágico que separe los casos: medí. En la **clase 070** se estudia gradient descent a fondo.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con la recta `ŷ = 1/3 + 1.5x`, ¿qué predecís para `x = 4`?
2. Un residuo pasa de 1 a 3. ¿Cuánto crece su aporte al error cuadrático?
3. ¿Qué pasa si te olvidás la columna de unos en la ecuación normal?
4. ¿Escalar las features cambia las predicciones de la solución exacta?

**Respuestas**

1. `0.33 + 6 = 6.33`.
2. De 1 a 9: nueve veces.
3. La recta queda obligada a pasar por el origen.
4. No (salvo redondeo) en mínimos cuadrados sin regularización y con intercepto; cambian los coeficientes.

### Ideas para llevarte

- "Mejor recta" significa menor suma de residuos al cuadrado.
- La solución cerrada y gradient descent buscan el mismo mínimo.
- En la práctica no hace falta invertir `XᵀX`: se usa `lstsq` o `solve`.
- Con colinealidad las predicciones pueden ser buenas y los coeficientes no decir nada.

## 📖 Definiciones y características

**Hipótesis lineal**
: Predicción $\hat{y} = \theta_0 + \theta_1 x_1 + \dots + \theta_n x_n = \theta^T x$ (agregando $x_0 = 1$ para absorber el bias). En forma matricial sobre todo el dataset: $\hat{y} = X\theta$, donde $X$ tiene shape $(m, n+1)$.

**MSE (Mean Squared Error)**
: Costo $\text{MSE}(\theta) = \frac{1}{m} \sum_{i=1}^{m} (\theta^T x^{(i)} - y^{(i)})^2$. Se elige porque es **convexa** (un único mínimo global), **diferenciable** en todo el dominio y **penaliza más** errores grandes. RMSE es la raíz, en unidades del target.

**Ecuación normal**
: Solución cerrada que sale de igualar el gradiente del MSE a cero: $\hat{\theta} = (X^T X)^{-1} X^T y$. Da el óptimo exacto sin iteraciones. Requiere invertir una matriz $(n+1) \times (n+1)$.

**Pseudoinversa de Moore-Penrose ($X^+$)**
: Generalización de la inversa que **siempre existe**, incluso si $X^T X$ es singular (features colineales) o no cuadrada. Se computa vía SVD: $X = U \Sigma V^T \Rightarrow X^+ = V \Sigma^+ U^T$. Sklearn, con datos densos, usa `scipy.linalg.lstsq` (basado en SVD) — más estable numéricamente que invertir $X^T X$.

**Complejidad $O(n^3)$**
: Invertir $X^T X$ cuesta entre $O(n^{2.4})$ y $O(n^3)$ según el algoritmo. Con $n = 100$ features va instantáneo; con $n = 100{,}000$ es inviable. La SVD cuesta del orden de $O(mn^2)$ cuando $m \geq n$. **En $m$ (muestras) la ecuación normal es lineal**, así que escala bien en filas, mal en columnas.

**Gradient descent (intuición)**
: Algoritmo iterativo: arrancás con $\theta$ random y vas restando $\eta \cdot \nabla_\theta \text{MSE}(\theta)$ hasta converger. Cada paso cuesta $O(mn)$ (batch) — mucho menos que invertir cuando $n$ es grande. La tasa de aprendizaje $\eta$ es el hiperparámetro crítico.

**`LinearRegression` (sklearn)**
: Estimador en `sklearn.linear_model`. **No usa ecuación normal** — usa `scipy.linalg.lstsq` (pseudoinversa SVD). Sin hiperparámetros relevantes salvo `fit_intercept`. Atributos post-fit: `coef_` (los $\theta_1 \dots \theta_n$) e `intercept_` ($\theta_0$).

**`fit_intercept=True`**
: Agrega automáticamente la columna de unos. Si tus features ya están centradas en cero (mean=0), podés ponerlo en `False`. Default `True` — dejalo así salvo que sepas lo que hacés.

**`coef_`**
: Array con los pesos aprendidos, una entrada por feature. Su signo y magnitud son interpretables **solo si las features están en la misma escala** (de ahí la importancia de `StandardScaler` previo).

## 📂 Dataset / recursos

Dataset sintético generado con NumPy: $y = 4 + 3x + \text{ruido gaussiano}$, $m = 100$ muestras. Permite comparar el $\theta$ recuperado con el verdadero $[4, 3]$.

## 🧪 Ejercicios

**1.** **Hipótesis a mano.** Generá $X$ sintético ($m=100$, $n=1$) con $y = 4 + 3x + \mathcal{N}(0, 1)$. Resolvé $\hat{\theta}$ con la ecuación normal usando solo NumPy (`np.linalg.inv`, `@`). Verificá que $\hat{\theta} \approx [4, 3]$.

**2.** **Pseudoinversa.** Repetí el ejercicio 1 con `np.linalg.pinv(X_b) @ y`. Compará el resultado con la ecuación normal — deberían dar lo mismo en este caso bien-condicionado.

**3.** **sklearn.** Ajustá `LinearRegression` al mismo dataset. Verificá que `lin_reg.intercept_` ≈ 4 y `lin_reg.coef_` ≈ [3]. Predecí en $x = [[0], [2]]$.

**4.** **Caso singular.** Construí $X$ con dos features colineales ($x_2 = 2 x_1$). Intentá la ecuación normal — `np.linalg.inv` tira `LinAlgError` o devuelve basura. Usá `np.linalg.pinv` y observá que sí funciona (distribuye el peso entre las dos features).

**5.** **Complejidad empírica.** Cronometrá `LinearRegression().fit(X, y)` con $n = 100, 1000, 10000$ features (y $m$ fijo). Usá $m$ fijo mayor que el máximo $n$ si la memoria alcanza (o reducí los $n$), graficá el tiempo en escala log-log y compará la pendiente con la teoría: no esperes necesariamente un crecimiento cúbico.

## 📝 Homework verificable

Notebook con dataset California Housing (`sklearn.datasets.fetch_california_housing`): (a) split 80/20 con `random_state=42`; (b) ajustar `LinearRegression`; (c) reportar $R^2$ y RMSE en test; (d) imprimir `coef_` mapeado a nombres de feature; (e) resolver manualmente la ecuación normal en los datos escalados y verificar que da los mismos coeficientes que sklearn (módulo escalado del intercept).

**Criterio de aceptación:** RMSE en test < 0.75 (en unidades de la variable target). Los coeficientes manuales coinciden con `sklearn` con tolerancia 1e-6.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `LinAlgError: Singular matrix` al hacer `np.linalg.inv(X.T @ X)` | Features colineales o $m < n$. **Fix**: usá `np.linalg.pinv` (pseudoinversa SVD) — siempre funciona. Sklearn ya lo hace internamente. |
| `coef_` enormes y de signo contrario a lo esperado | Features no escaladas y multicolinealidad. **Fix**: `StandardScaler` antes de fit, o usá regresión regularizada (Ridge/Lasso, clase 073). |
| Olvido de la columna de unos en la ecuación normal manual | Resolvés sin intercept y el modelo pasa por el origen. **Fix**: `X_b = np.c_[np.ones((m, 1)), X]` antes de la ecuación normal. |
| `LinearRegression` da resultado distinto al ecuación normal manual | Olvidaste agregar la columna de unos en una y en la otra no. Sklearn lo agrega solo si `fit_intercept=True`. **Fix**: alineá las dos formas (con o sin intercept en ambas). |
| "Mi modelo lineal tarda horas con 50k features" | Ecuación normal $O(n^3)$ no escala. **Fix**: cambiá a `SGDRegressor` (gradient descent estocástico) — $O(mn)$ por epoch. Esto se ve en la clase 070. |

## ❓ Preguntas frecuentes

**❓ ¿Sklearn usa la ecuación normal por dentro?**

No. Usa `scipy.linalg.lstsq`, que internamente factoriza con SVD (pseudoinversa). Es **más estable numéricamente** que $(X^T X)^{-1} X^T y$ y funciona aunque la matriz sea singular o rectangular.

**❓ ¿Por qué MSE y no MAE como costo?**

MSE es **diferenciable** en todo el dominio (MAE no lo es en cero) y **convexa**, así que el mínimo es único y se llega con gradient descent sin sustos. MAE es más robusto a outliers pero requiere métodos no-suaves (programación lineal o subgradiente).

**❓ ¿Cuándo elijo ecuación normal vs gradient descent?**

Regla práctica: **n < ~10,000 features → ecuación normal/SVD** (un shot, sin tunear hiperparámetros). **n >> 10,000 o no entra en RAM → gradient descent** (típicamente SGD). En $m$ (muestras) ambos escalan bien, así que millones de filas con pocas columnas → ecuación normal sin drama.

**❓ ¿Necesito escalar features para regresión lineal?**

Para que el modelo **funcione**, no — la ecuación normal da exactamente la misma predicción con o sin escalado. Para **interpretar `coef_`** (comparar importancia entre features), sí. Para **gradient descent**, sí o sí (sin escalar la convergencia es lentísima).

**❓ ¿Qué pasa si tengo más features que muestras ($n > m$)?**

$X^T X$ es singular → la ecuación normal falla. La pseudoinversa SVD devuelve la solución de **norma mínima** entre las infinitas posibles, pero el modelo va a sobreajustar feísimo. **Fix real**: regularización (Ridge/Lasso, clase 073) o reducción de dimensionalidad.

## 🔗 Referencias

- Géron, **cap. 4** § *Linear Regression*, *The Normal Equation*, *Computational Complexity*.
- [sklearn LinearRegression](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.LinearRegression.html)
- [NumPy `linalg.pinv`](https://numpy.org/doc/2.4/reference/generated/numpy.linalg.pinv.html)
- [Wikipedia — Moore-Penrose pseudoinverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-069-regresion-lineal-ecuacion-normal-vs-gradient-descent-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-069-regresion-lineal-ecuacion-normal-vs-gradient-descent-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 070 — Gradient Descent: batch, stochastic, mini-batch](../070-gradient-descent-batch-stochastic-mini-batch/README.md)
