# Clase 073 — Regularización: Ridge, Lasso, Elastic Net

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 4**. ⏱️ Duración estimada: **70 min**.
>
> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Aprender a controlar el overfitting en modelos lineales mediante regularización **L2 (Ridge)**, **L1 (Lasso)** y su combinación (**Elastic Net**), entendiendo el rol del hiperparámetro **alpha**, la importancia del **scaling**, y cuándo conviene cada variante.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Explicar qué es la regularización y por qué reduce la varianza de un modelo lineal.
- Implementar `Ridge`, `Lasso` y `ElasticNet` de scikit-learn sobre un dataset escalado.
- Tunear `alpha` con `RidgeCV` / `LassoCV` / `ElasticNetCV` y leer los coeficientes resultantes.
- Justificar la elección entre L1, L2 y L1+L2 según el problema (multicolinealidad, sparsity, número de features).
- Diagnosticar por qué Lasso "anula" features y Ridge solo las "encoge".

## 🗺️ Temas

- Sesgo–varianza y motivación de la regularización.
- **Ridge (L2)**: penalización `α · Σβ²`. Encoge coeficientes hacia cero sin anularlos.
- **Lasso (L1)**: penalización `α · Σ|β|`. Produce soluciones **sparse** (selección de features).
- **Elastic Net**: combinación L1+L2 con `l1_ratio`.
- Hiperparámetro **alpha**: efecto en bias/varianza; α=0 ≡ OLS; α→∞ ≡ modelo nulo.
- **Scaling obligatorio** (`StandardScaler`) antes de regularizar.
- Selección de α con CV: `RidgeCV`, `LassoCV`, `ElasticNetCV`.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Coeficiente | Cuánto cambia la predicción al subir una feature en una unidad. |
| Regularizar | Penalizar al modelo por usar coeficientes grandes. |
| `alpha` | Cuánto pesa esa penalización; lo elegís vos. |
| L2 (Ridge) | Penaliza la suma de los coeficientes al cuadrado. |
| L1 (Lasso) | Penaliza la suma de los valores absolutos. |
| *Sparse* | Con muchos coeficientes exactamente en cero. |

**Recorrido de la lección:** el problema → la analogía → un coeficiente a mano → geometría → código → elegir `alpha` → diagnóstico → práctica.

### 1. El problema

Una regresión lineal con muchas columnas y pocas filas tiene libertad de sobra. Puede asignar coeficientes grandes a columnas que solo se parecen a la señal por casualidad, o repartir pesos enormes y opuestos entre dos columnas casi iguales. Ajusta bien el entrenamiento y cambia muchísimo con otra muestra: es la varianza de la **clase 072**.

### 2. La intuición

Imaginá que cada coeficiente se paga. Solo conviene agrandar un coeficiente si la mejora en el error compensa su precio. `alpha` es la tarifa.

- Ridge cobra según el **cuadrado**: reducir un coeficiente grande ahorra mucho; reducir uno diminuto, casi nada. Por eso achica todo, pero en general no llega a cero.
- Lasso cobra una tarifa **pareja por unidad**: si una columna aporta menos que esa tarifa, lo mejor es dejarla en cero.

### 3. Un ejemplo que se puede hacer a mano

Datos: `x = [−1, 0, 1]`, `y = [−2, 0, 2]`. El modelo es `ŷ = θ·x`, y sin penalización la respuesta es `θ = 2`. Necesitás dos sumas: `Σx² = 2` y `Σxy = 4`.

**Ridge** minimiza `Σ(y − θx)² + α·θ²`. Derivando e igualando a cero sale `θ = Σxy / (Σx² + α) = 4 / (2 + α)`.

| `α` | 0 | 2 | 18 |
|---|---|---|---|
| `θ` | 2 | 1 | 0.2 |

Se acerca a cero, pero nunca llega.

**Lasso** en scikit-learn minimiza `(1/(2m))·Σ(y − θx)² + α·|θ|`, con `m = 3` filas. Para un solo coeficiente positivo: `θ = (Σxy/m − α) / (Σx²/m) = (1.333 − α) / 0.667`, y se queda en cero si la resta no es positiva.

| `α` | 0 | 0.333 | 1 | 1.333 o más |
|---|---|---|---|---|
| `θ` | 2 | 1.5 | 0.5 | 0 |

Esa resta es la clave: Lasso descuenta una cantidad fija, y puede agotar el coeficiente.

**Cuidado al comparar:** Ridge **no** divide el error por `m` y Lasso sí (por `2m`). Un mismo `alpha` no significa lo mismo en los dos.

**Elastic Net** mezcla las dos tarifas: `l1_ratio` dice qué proporción es L1. En este ejemplo, `α = 1` y `l1_ratio = 0.5` dan `θ ≈ 0.714`.

```python
import numpy as np
from sklearn.linear_model import ElasticNet, Lasso, Ridge

x = np.array([[-1.0], [0.0], [1.0]])
y = np.array([-2.0, 0.0, 2.0])

print(Ridge(alpha=2).fit(x, y).coef_)                    # 4 / (2 + 2)
print(Lasso(alpha=1 / 3).fit(x, y).coef_)                # descuento chico
print(Lasso(alpha=1.4).fit(x, y).coef_)                  # el descuento lo anula
print(ElasticNet(alpha=1, l1_ratio=0.5).fit(x, y).coef_) # mezcla de ambos
```

### 4. Por qué una anula y la otra no

![Región permitida circular de Ridge y en forma de rombo de Lasso tocando las curvas de nivel del error](img/geometria.svg)

Otra forma de verlo: la penalización limita el modelo a una región alrededor de cero. Las elipses unen coeficientes con igual error, y buscamos la primera elipse que toca la región permitida. El círculo de Ridge es liso: el contacto suele caer con ambos coeficientes distintos de cero. El rombo de Lasso tiene puntas sobre los ejes, y es frecuente tocar justo ahí, donde un coeficiente vale cero. «Frecuente», no «siempre».

### 5. En un problema con 50 columnas

Generamos 200 filas y 50 columnas, de las cuales solo 10 influyen de verdad.

```python
from sklearn.datasets import make_regression
from sklearn.linear_model import LassoCV, LinearRegression, RidgeCV
from sklearn.metrics import root_mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y, verdad = make_regression(n_samples=200, n_features=50, n_informative=10,
                               noise=10, coef=True, random_state=42)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)

modelos = {"OLS": LinearRegression(),
           "Ridge": RidgeCV(alphas=np.logspace(-3, 3, 50)),   # elige alpha en train
           "Lasso": LassoCV(cv=5, random_state=42)}
for nombre, modelo in modelos.items():
    pipe = make_pipeline(StandardScaler(), modelo).fit(X_tr, y_tr)
    rmse = root_mean_squared_error(y_te, pipe.predict(X_te))
    usados = modelo.coef_ != 0
    print(nombre, "RMSE", round(float(rmse), 2), "| usadas", int(usados.sum()),
          "| informativas halladas", int((usados & (verdad != 0)).sum()))
```

| Modelo | RMSE test | Columnas usadas |
|---|---|---|
| OLS | 12.62 | 50 |
| Ridge | 12.59 | 50 |
| Lasso | 11.10 | 30 |

Lasso conserva las 10 informativas, pero también 20 de ruido: descartar columnas no equivale a encontrar «las verdaderas». Ridge casi no mejora sobre OLS: cuando 40 columnas no aportan nada, encoger todas por igual ayuda poco.

![Coeficientes de Ridge y de Lasso a medida que crece alpha](img/caminos.svg)

El gráfico es el **camino de regularización**: a la izquierda, casi sin penalización; a la derecha, todo encogido.

### 6. Elegir `alpha`, diagnosticar y decidir

**Escalá antes.** Si una columna está en metros y la pasás a milímetros, su coeficiente se vuelve mil veces más chico y paga mucho menos, aunque la información sea la misma. `StandardScaler` dentro del `Pipeline` evita esa injusticia. El intercepto no se penaliza.

Un detalle: el `Pipeline` de arriba ajusta el escalador con todo `X_tr` antes de que `RidgeCV` o `LassoCV` hagan sus folds. El test queda limpio; para una validación estricta dentro de cada fold, usá `GridSearchCV` sobre el pipeline completo.

**Elegí por validación cruzada**, con una grilla logarítmica. Después diagnosticá:

- Si el `alpha` elegido cae en un extremo de la grilla, ampliala.
- Si train y validación son malos, `alpha` puede ser demasiado grande.
- Si la brecha es grande, probá un `alpha` mayor.
- Si Lasso cambia de columnas al cambiar la muestra, revisá si hay columnas correlacionadas: no leas la selección como una verdad causal.

**Cuándo usar cada uno.** Ridge es un buen punto de partida si creés que casi todo aporta algo o hay columnas correlacionadas. Lasso sirve si buscás un modelo corto. Elastic Net es útil con grupos correlacionados o más columnas que filas. Ninguno arregla una relación no lineal mal representada.

En la **clase 074** vas a frenar el sobreajuste sin tocar la función de costo: cortando el entrenamiento a tiempo.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. En el ejemplo a mano, ¿cuánto vale `θ` de Ridge con `α = 6`?
2. ¿Y el de Lasso con `α = 2`?
3. ¿Por qué `alpha=1` de Ridge no equivale a `alpha=1` de Lasso?
4. Lasso dejó en cero una columna. ¿Prueba eso que no tiene relación con `y`?

**Respuestas**

1. `4 / (2 + 6) = 0.5`.
2. `0`: el descuento supera a `1.333`.
3. Las penalizaciones son distintas y, además, el término de error está normalizado de otra forma.
4. No. Puede aportar lo mismo que otra columna correlacionada que ya quedó, o muy poco para esa tarifa.

### Ideas para llevarte

- Regularizar acepta un poco de sesgo para ganar estabilidad.
- Ridge encoge; Lasso encoge y puede anular.
- Sin escalado, la penalización depende de las unidades.
- `alpha` se elige con validación, nunca con el test.

## 📖 Definiciones y características

- **Ridge (regresión L2)**: añade `α · Σβ²` a la función de costo. Tiene solución cerrada. No anula coeficientes; los acerca a cero proporcionalmente. Robusto frente a multicolinealidad.
- **Lasso (regresión L1)**: añade `α · Σ|β|`. No tiene solución cerrada (se resuelve con coordinate descent). Produce **soluciones esparsas**: muchos coeficientes quedan exactamente en 0 → hace **selección automática de features**.
- **Elastic Net**: combina L1 y L2: `α · (l1_ratio · Σ|β| + (1 − l1_ratio)/2 · Σβ²)`. Útil cuando hay más features que muestras o features muy correlacionadas (Lasso puro "elige una al azar" del grupo correlacionado).
- **alpha (α)**: fuerza de la regularización. Más alto → más penalización → coeficientes más chicos → más bias, menos varianza. Se tunea por CV.
- **L1 vs L2**: L1 promueve sparsity (esquinas del rombo |β|); L2 promueve coeficientes pequeños y suaves (círculo β²). L1 hace selección, L2 no.
- **Sparsity**: propiedad de un vector de coeficientes con muchos ceros. Útil para interpretabilidad y costo computacional en predicción.
- **RidgeCV / LassoCV / ElasticNetCV**: variantes que internamente buscan `alpha` (y `l1_ratio`) por cross-validation sobre una grilla. Más eficiente que `GridSearchCV` para estos modelos.
- **Scaling**: como la penalización suma cuadrados/absolutos de coeficientes, una feature con escala grande recibe penalización injustamente alta. **Siempre escalar antes**.

## 📂 Dataset / recursos

- Dataset sugerido: `sklearn.datasets.fetch_california_housing` (regresión continua, 8 features con escalas distintas → ideal para mostrar scaling).
- Alternativa sintética: `make_regression(n_features=50, n_informative=10, noise=10)` para ver cómo Lasso anula las 40 no informativas.
- Stack: `numpy`, `pandas`, `scikit-learn` (`Ridge`, `Lasso`, `ElasticNet`, `RidgeCV`, `LassoCV`, `ElasticNetCV`, `StandardScaler`, `Pipeline`).

## 🧪 Ejercicios

1. **OLS baseline**: entrená `LinearRegression` sobre California Housing escalado. Reportá RMSE en train y test. Anotá los coeficientes.
2. **Ridge**: entrená `Ridge(alpha=1.0)` sobre los mismos datos. Compará RMSE y la magnitud de los coeficientes vs OLS.
3. **Lasso**: entrená `Lasso(alpha=0.1)`. Contá cuántos coeficientes quedaron exactamente en 0. Subí `alpha` a 1.0 y a 10.0; observá la sparsity creciente.
4. **Elastic Net**: entrená `ElasticNet(alpha=0.1, l1_ratio=0.5)`. Compará con Ridge y Lasso puros.
5. **Tuning con CV**: usá `RidgeCV(alphas=np.logspace(-3, 3, 50))` y `LassoCV(cv=5)` para encontrar el mejor `alpha`. Graficá el path de coeficientes vs `alpha` (Lasso path).

## 📝 Homework verificable

Sobre `make_regression(n_samples=200, n_features=50, n_informative=10, noise=10, random_state=42)`:

1. Entrená OLS, Ridge, Lasso y Elastic Net (todos con `StandardScaler` en `Pipeline`).
2. Tuneá `alpha` con la variante `*CV` correspondiente.
3. Reportá: RMSE en test (split 80/20, `random_state=42`), número de coeficientes ≠ 0, y top-5 features por |coef| en Lasso.

**Criterio de verificación**: Lasso debe identificar **al menos 8 de las 10 features informativas** (coef ≠ 0) y dejar en 0 al menos 15 de las 40 ruidosas. Compará el RMSE de Ridge y Elastic Net con el de Lasso y explicá las diferencias.

## ⚠️ Errores comunes

1. **No escalar features antes de Ridge/Lasso/Elastic Net**: la penalización castiga a las features de mayor escala. Siempre `StandardScaler` (o equivalente) en un `Pipeline`.
2. **Usar `alpha=0`**: equivale a OLS y además dispara warnings/inestabilidad numérica en Lasso. Si querés OLS, usá `LinearRegression`.
3. **Confundir `alpha` de sklearn con `λ` de la teoría**: cada estimador normaliza distinto el término de error (`Lasso` lo divide por `2n`; `Ridge` no lo divide), así que el mismo `alpha` no es comparable entre Ridge y Lasso.
4. **Tunear `alpha` sobre el test set**: usá CV (`RidgeCV`, `LassoCV`) o `GridSearchCV` sobre train. El test se toca **una sola vez** al final.
5. **Esperar que Ridge haga selección de features**: no las anula, solo las encoge. Si querés sparsity, usá Lasso o Elastic Net.

## ❓ Preguntas frecuentes

1. **¿Ridge, Lasso o Elastic Net?**
   - **Ridge**: pocas features, todas potencialmente relevantes, posible multicolinealidad.
   - **Lasso**: muchas features, sospechás que muchas son irrelevantes, querés un modelo interpretable.
   - **Elastic Net**: muchas features correlacionadas entre sí, o `p > n` (más features que muestras).
2. **¿Por qué Lasso anula coeficientes y Ridge no?**
   Geométricamente, la "bola" de la restricción L1 (rombo) tiene esquinas sobre los ejes; el óptimo bajo restricción cae en una esquina → coeficientes en 0. La bola L2 (círculo) es suave, el óptimo casi nunca cae sobre un eje.
3. **¿Qué pasa si `alpha` es muy grande?**
   Todos los coeficientes se acercan a 0 (Ridge) o se anulan (Lasso) y el modelo predice ~la media de `y`. Underfitting.
4. **¿Cómo elijo el rango de `alpha` para buscar?**
   Una grilla log-espaciada amplia, ej. `np.logspace(-4, 4, 100)`, y luego refinar alrededor del óptimo.
5. **¿Sirve regularización con árboles o solo con modelos lineales?**
   Ridge/Lasso/Elastic Net son específicos de modelos lineales. Los árboles tienen sus propios mecanismos de regularización (`max_depth`, `min_samples_leaf`, `ccp_alpha`).

## 🔗 Referencias

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3.ª ed.), **cap. 4** — sección "Regularized Linear Models".
- scikit-learn — [Linear Models: Ridge, Lasso, Elastic Net](https://scikit-learn.org/1.8/modules/linear_model.html#ridge-regression).
- Hastie, Tibshirani, Friedman — *The Elements of Statistical Learning*, cap. 3.4 (Shrinkage Methods).
- Zou & Hastie (2005), "Regularization and variable selection via the elastic net".

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-073-regularizacion-ridge-lasso-elastic-net-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-073-regularizacion-ridge-lasso-elastic-net-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 074 — Early stopping](../074-early-stopping/README.md)
