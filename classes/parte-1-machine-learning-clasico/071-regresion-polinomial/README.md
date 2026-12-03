# Clase 071 — Regresión polinomial

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 4** § *Polynomial Regression*. ⏱️ Duración estimada: **50 min**.
>
> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno ajuste modelos lineales a relaciones no lineales usando `PolynomialFeatures` de scikit-learn, entienda la combinatoria de features que esto genera, y reconozca el riesgo de overfitting cuando el grado crece.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Transformar features** con `PolynomialFeatures(degree=d)` y entender qué columnas produce.
2. **Ajustar un `LinearRegression`** sobre features polinómicas y graficar la curva resultante.
3. **Calcular** cuántas features genera grado `d` con `n` variables originales (combinatoria con repetición).
4. **Diagnosticar overfitting** comparando RMSE en train vs test al subir el grado.
5. **Decidir** cuándo usar `interaction_only=True` vs incluir potencias.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Modelo lineal sobre features no lineales | Linealidad es en los **coeficientes**, no en los inputs. |
| 2 | `PolynomialFeatures(degree, include_bias, interaction_only)` | API para expandir el feature space. |
| 3 | Combinatoria de features: `C(n+d, d)` | Explosión cuadrática/cúbica con `n` features de entrada. |
| 4 | Overfitting con grado alto | Curva oscila para pasar por todos los puntos de train. |
| 5 | Validación con train/test split | Sin split, grado alto siempre "gana" en train. |
| 6 | Interaction-only vs full polynomial | Cuándo importan las potencias y cuándo solo los productos cruzados. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Grado | Mayor exponente total que permitís al combinar features. |
| Término de interacción | Producto de features distintas, como `x₁·x₂`. |
| Underfitting | El modelo es demasiado rígido y falla incluso en train. |
| Overfitting | El modelo copia el ruido del train y empeora con datos nuevos. |
| Validación | Datos reservados para elegir hiperparámetros, como el grado. |

**Recorrido de la lección:** el problema → la intuición → la expansión a mano → código → elegir el grado → cuántas columnas se generan → diagnóstico → práctica.

### 1. El problema

Una recta no puede seguir una curva. Pero no hace falta cambiar de algoritmo: alcanza con **darle columnas nuevas** calculadas a partir de las originales.

### 2. La intuición

Es como tener solo una regla y querer dibujar una parábola. En lugar de doblar la regla, deformás el papel: si los ejes son `x`, `x²` e `y`, los puntos de una parábola caen sobre un plano, y un modelo lineal sabe ajustar planos.

El modelo `ŷ = θ₀ + θ₁x + θ₂x²` es curvo en `x`, pero **lineal en los parámetros** `θ`, que es lo que se aprende.

### 3. La expansión a mano

Con `x = [1, 2, 3]` y grado 2 se agrega la columna `x²`:

| `x` | `x²` | `y` |
|---|---|---|
| 1 | 1 | 2 |
| 2 | 4 | 5 |
| 3 | 9 | 10 |

Acá `y = x² + 1`: el modelo lineal sobre las dos columnas la resuelve con `θ₀ = 1`, `θ₁ = 0`, `θ₂ = 1`. Con una recta sola era imposible.

Para dos features `(x₁, x₂) = (2, 3)` y grado 2, las columnas (sin la de unos) valen `2, 3, 4, 6, 9`: las originales, `x₁²`, `x₁x₂` y `x₂²`.

```python
import numpy as np
from sklearn.preprocessing import PolynomialFeatures

expansion = PolynomialFeatures(degree=2, include_bias=False)
print(expansion.fit_transform([[2, 3]]))
print(expansion.get_feature_names_out(["x1", "x2"]))
solo = PolynomialFeatures(degree=2, include_bias=False, interaction_only=True)
print(solo.fit_transform([[2, 3]]))            # sin los cuadrados
```

`include_bias=False` evita la columna de unos, porque `LinearRegression` ya ajusta el intercepto.

### 4. Ajustar y comparar contra la verdad

Generamos 100 datos con una regla conocida: `y = 0.5x² + x + 2 + ruido` (ruido con desvío 1).

```python
from sklearn.linear_model import LinearRegression
from sklearn.metrics import root_mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(42)
x = rng.uniform(-3, 3, 100)
y = 0.5 * x**2 + x + 2 + rng.standard_normal(100)
X = x[:, None]
X_tr, X_val, y_tr, y_val = train_test_split(X, y, test_size=0.3, random_state=42)

m = make_pipeline(PolynomialFeatures(2, include_bias=False), LinearRegression()).fit(X_tr, y_tr)
print("coeficientes:", m[-1].coef_.round(2), "intercepto:", round(m[-1].intercept_, 2))
```

Salen `1.05` para `x`, `0.51` para `x²` e intercepto `2.05`: muy cerca de `1`, `0.5` y `2`. El `Pipeline` garantiza que la misma transformación se aplique al predecir.

![Ajustes de grado 1, 2 y 15 sobre los mismos datos de entrenamiento](img/ajustes.svg)

### 5. Elegir el grado

El error de train no puede subir en teoría al agregar grados, porque cada modelo contiene a los anteriores. No sirve para elegir. Se mira un conjunto de **validación**.

```python
for grado in [1, 2, 3, 5, 8, 10, 15]:
    m = make_pipeline(PolynomialFeatures(grado, include_bias=False),
                      StandardScaler(), LinearRegression()).fit(X_tr, y_tr)
    print(f"grado {grado:2d}  train {root_mean_squared_error(y_tr, m.predict(X_tr)):.3f}"
          f"  validación {root_mean_squared_error(y_val, m.predict(X_val)):.3f}")
```

| Grado | RMSE train | RMSE validación |
|---|---|---|
| 1 | 1.614 | 1.220 |
| 2 | 1.002 | 0.955 |
| 3 | 0.991 | 0.916 |
| 5 | 0.983 | 0.930 |
| 10 | 0.929 | 1.022 |
| 15 | 0.882 | 1.099 |

![RMSE de entrenamiento y de validación según el grado del polinomio](img/error-por-grado.svg)

Mirá bien la tabla:

- Grado 1 es **underfitting**: error alto.
- De grado 2 a 8 la validación casi no se mueve. El mínimo es el grado 3, con 0.916 contra 0.955 del grado 2, una diferencia pequeña con solo 30 filas de validación.
- Desde grado 9 la validación empeora mientras train sigue bajando: **overfitting**.

Ante resultados parecidos, quedate con el modelo **más simple**. Acá además sabés que la verdad es de grado 2. Que validación sea menor que train en algunos grados no es un error: con pocas filas, el azar del reparto pesa. Para una elección más estable usá validación cruzada, y dejá un test aparte para la cifra final.

¿Y el escalado? Con `x` en `[−3, 3]`, `x¹⁵` llega a valores de millones. `StandardScaler` **después** de la expansión pone las columnas en escalas comparables y ayuda al cálculo numérico. Sin regularización no cambia en teoría las predicciones; con Ridge o gradient descent sí es decisivo. No elimina la correlación entre potencias.

### 6. Cuántas columnas aparecen

Con `n` features y grado `d` salen `C(n + d, d)` columnas contando la de unos.

```python
from math import comb

for n, d in [(2, 2), (3, 4), (10, 5), (100, 3), (50, 10)]:
    print(f"n={n:3d} d={d:2d} -> {comb(n + d, d):,}")
```

Da 6, 35, 3.003, 176.851 y, para 50 features con grado 10, más de **75 mil millones**. Expandir "por las dudas" no es una opción.

### 7. Diagnóstico, cuándo usarlo y qué sigue

- **Residuos con forma de curva:** falta grado o falta otra feature.
- **La curva se dispara en los extremos:** típico de grados altos. Fuera del rango de entrenamiento un polinomio puede extrapolar muy mal.
- **Train mucho mejor que validación:** bajá el grado, juntá datos o regularizá.
- **Muchas features:** probá solo interacciones elegidas, o modelos que no necesiten expandir (árboles, kernels).

En la **clase 072** las curvas de aprendizaje formalizan underfitting y overfitting, y en la **073** la regularización permite controlar polinomios grandes.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Qué columnas genera `[a, b]` con grado 2 e `interaction_only=True`, sin bias?
2. ¿Por qué `y = θ₀ + θ₁x²` sigue siendo un modelo lineal?
3. Train baja y validación sube al pasar de grado 4 a 12. ¿Qué está pasando?
4. ¿Cuántas columnas dan 4 features con grado 2, sin la de unos?

**Respuestas**

1. `a`, `b` y `a·b`.
2. Porque la predicción es una suma ponderada: es lineal en los parámetros.
3. Overfitting.
4. `C(6, 2) − 1 = 14`.

### Ideas para llevarte

- Un modelo lineal puede dibujar curvas si le das las columnas adecuadas.
- El grado se elige con validación, nunca con el error de train.
- Ante un empate práctico, ganá simplicidad.
- La cantidad de columnas explota con `n` y `d`.
- No confíes en un polinomio fuera del rango que vio.

## 📖 Definiciones y características

**`PolynomialFeatures`**
: Transformer de `sklearn.preprocessing` que genera todas las combinaciones polinómicas de las features de entrada hasta grado `degree`. Para `x` con grado 2: `[1, x, x²]`. Para `[x₁, x₂]` grado 2: `[1, x₁, x₂, x₁², x₁x₂, x₂²]`.

**`degree`**
: Grado máximo del polinomio. Grado 1 no transforma (más bias). Grado 2–3 cubre la mayoría de curvaturas suaves. Grado ≥10 casi siempre es overfit.

**`interaction_only=True`**
: Genera solo productos cruzados entre features distintas, sin potencias (`x₁², x₂²` quedan fuera). Útil cuando el efecto no lineal viene de interacciones, no de curvatura individual.

**`include_bias=True`** (default)
: Agrega columna de 1's. Conviene ponerlo en `False` si después usás `LinearRegression` (que ya tiene `fit_intercept=True`) para no duplicar.

**Explosión combinatoria**
: La cantidad de features generadas es `C(n+d, d) = (n+d)! / (n! d!)`. Con `n=10` y `d=5`: 3003 features. Con `n=100` y `d=3`: 176851. Escala feo.

**Generalización**
: Capacidad del modelo de funcionar en datos no vistos. Subir grado mejora train pero llega un punto donde test empeora — es el síntoma clásico de overfitting.

**Modelo lineal sobre features no lineales**
: Ajustar `y = w₀ + w₁x + w₂x²` es resolver un problema **lineal** en `(w₀, w₁, w₂)` aunque la curva en `x` sea una parábola. Por eso `LinearRegression` basta tras transformar.

## 📂 Dataset / recursos

Sintético: `y = 0.5 x² + x + 2 + ruido_gaussiano`, con `x ∈ [-3, 3]`, `n=100`. Ideal para visualizar curva ajustada y comparar grados.

## 🧪 Ejercicios

**1.** **Generar dataset cuadrático.** `x = np.linspace(-3, 3, 100)` + ruido. Graficar scatter.

**2.** **Ajustar grado 2.** `PolynomialFeatures(degree=2, include_bias=False)` + `LinearRegression`. Imprimir `coef_` e `intercept_` y compararlos con los del DGP (0.5, 1, 2).

**3.** **Grafo de curvas.** Ajustar grados 1, 2, 5, 30 sobre el mismo dataset y plotear las 4 curvas superpuestas al scatter. Observar oscilaciones en grado 30.

**4.** **Curva train/test vs grado.** Para grado 1 a 20, calcular RMSE en train y en test. Graficar ambas curvas en función del grado. Identificar el punto donde test empieza a subir.

**5.** **Combinatoria.** Con `n_features=3` de entrada, contar columnas que devuelve `PolynomialFeatures(degree=4, include_bias=False)`. Verificar con la fórmula `C(n+d, d) - 1`.

## 📝 Homework verificable

Notebook con: (a) dataset sintético `y = sin(x) + ruido` en `x ∈ [0, 2π]`; (b) ajustar polinomios de grado 1 a 15; (c) split 80/20; (d) graficar RMSE train vs test por grado; (e) reportar el grado óptimo según test; (f) graficar curva del grado óptimo encima del scatter.

**Criterio de aceptación:** Se informa el grado con menor RMSE de test y se discute si la ventaja sobre grados más simples es relevante (el valor depende del ruido, el tamaño y la semilla). La curva train no debería subir al agregar grados, salvo error numérico; la de test no siempre dibuja una U clara.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `LinearRegression` da `coef_` con 2 columnas de bias | Dejaste `include_bias=True` y `LinearRegression(fit_intercept=True)`. **Fix**: poné `include_bias=False` en `PolynomialFeatures`. |
| RMSE train baja pero test explota al subir grado | Overfitting clásico. **Fix**: bajá el grado, o pasá a Ridge/Lasso (clase 073). |
| `MemoryError` con grado 10 y 50 features | Combinatoria: `C(60, 10) ≈ 75.000 millones`. **Fix**: reducí `degree`, o usá `interaction_only=True`, o seleccioná features antes. |
| Coeficientes enormes (1e8) con grado alto | Síntoma de overfitting + colinealidad entre potencias. **Fix**: escalá con `StandardScaler` **antes** de `PolynomialFeatures` o usá regularización. |
| Olvidaste transformar el test set | Aplicaste `.fit_transform` en train y `.fit_transform` en test (en lugar de `.transform`). **Fix**: `fit` solo en train, `transform` en test. Mejor: usá `Pipeline`. |

## ❓ Preguntas frecuentes

**❓ ¿`PolynomialFeatures` es un modelo no lineal?**

No. Es una **transformación** del input. El modelo (`LinearRegression`) sigue siendo lineal en los coeficientes. Lo que es no lineal es la relación entre `x` original e `y`.

**❓ ¿Qué grado elegir por default?**

Empezá con 2. Si el residual muestra patrón curvo, subí a 3. Más allá de 4–5 rara vez es necesario en problemas reales — si lo necesitás, probablemente quieras un modelo no lineal (árboles, kernel) en vez de subir grado.

**❓ ¿Cuándo `interaction_only=True`?**

Cuando sabés (o sospechás) que el efecto no lineal viene de **combinaciones** entre features (ej: `precio × cantidad`), no de curvatura individual de cada una. Reduce muchísimo la cantidad de columnas.

**❓ ¿Por qué siempre escalar antes de `PolynomialFeatures`?**

Porque `x²` y `x³` agrandan rangos: si `x ∈ [0, 1000]`, entonces `x³ ∈ [0, 1e9]`. Eso degrada el condicionamiento numérico y mata cualquier regularización posterior. Escalá primero con `StandardScaler`.

**❓ ¿Cómo se relaciona esto con la clase 072?**

Polinomial es el ejemplo canónico de modelo con **alto bias** en grado bajo y **alta varianza** en grado alto. La 072 formaliza ese trade-off con curvas de aprendizaje.

## 🔗 Referencias

- Géron, **cap. 4** § *Polynomial Regression* y § *Learning Curves*.
- [sklearn `PolynomialFeatures`](https://scikit-learn.org/1.8/modules/generated/sklearn.preprocessing.PolynomialFeatures.html)
- [sklearn user guide § Polynomial regression](https://scikit-learn.org/1.8/modules/linear_model.html#polynomial-regression-extending-linear-models-with-basis-functions)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-071-regresion-polinomial-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-071-regresion-polinomial-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 072 — Curvas de aprendizaje y bias-variance tradeoff](../072-curvas-de-aprendizaje-bias-variance/README.md)
