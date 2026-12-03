# Clase 082 — Regresión con árboles

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 6**. ⏱️ Duración estimada: **45 min**.
>
> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Entrenar árboles de decisión para problemas de regresión con `DecisionTreeRegressor`, entender por qué sus predicciones son **escalonadas** (constantes por hoja) y reconocer su incapacidad para **extrapolar** fuera del rango de entrenamiento.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el estudiante podrá:

- Ajustar un `DecisionTreeRegressor` de scikit-learn y predecir sobre datos nuevos.
- Explicar cómo el criterio **MSE** (squared error) decide los splits en regresión.
- Visualizar la predicción escalonada del árbol contra el target real en 1D.
- Identificar el problema de **no-extrapolación** y contrastarlo con regresión lineal.
- Regular `max_depth` / `min_samples_leaf` para balancear bias y varianza.

## 🗺️ Temas

- `DecisionTreeRegressor`: API e hiperparámetros principales.
- Criterio de split: `squared_error` (MSE) y `friedman_mse`.
- Predicción como **media del target** dentro de cada hoja → función escalonada.
- Sobreajuste con árboles profundos y regularización vía `max_depth`, `min_samples_leaf`, `min_samples_split`.
- Limitación clave: el árbol **no extrapola** — predice el último valor visto en los extremos.
- Comparación rápida con regresión lineal en datos con tendencia.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Regresión | Predecir un número. |
| Hoja de regresión | Responde con el promedio de sus filas de entrenamiento. |
| MSE de un nodo | Promedio de las distancias al cuadrado respecto de esa media. |
| Función escalonada | Constante por tramos, con saltos. |
| Extrapolar | Predecir fuera del rango visto al entrenar. |

**Recorrido de la lección:** el problema → un corte a mano → la escalera → sobreajuste → extrapolación → diagnóstico → práctica.

### 1. El problema

El árbol de clasificación responde una categoría. Ahora querés un número, como un precio o una demanda, y la relación puede tener saltos y curvas que una recta no sigue.

### 2. La intuición

Para tasar una casa, buscás casas parecidas y promediás sus precios. El árbol define qué significa «parecida» mediante preguntas, y cada hoja es un grupo con su promedio.

### 3. Un corte hecho a mano

`x = [1, 2, 3, 4, 5, 6]`, `y = [2, 3, 2, 8, 9, 10]`. La media general es 5.67 y el MSE respecto de ella es 11.56. Para cada corte se calcula la media de cada lado y el MSE ponderado:

| Corte | Media izquierda | Media derecha | MSE ponderado |
|---|---|---|---|
| `x ≤ 2.5` | 2.50 | 7.25 | 6.54 |
| `x ≤ 3.5` | 2.33 | 9.00 | **0.44** |
| `x ≤ 4.5` | 3.75 | 9.50 | 4.21 |

Veamos el ganador. A la izquierda quedan `2, 3, 2`: su MSE es 0.222. A la derecha, `8, 9, 10`: 0.667. Ponderado: `0.5·0.222 + 0.5·0.667 = 0.44`. Es la receta de la clase 080, cambiando Gini por MSE.

![Los seis datos, el mejor corte y la media que predice cada lado](img/corte-mse.svg)

### 4. La escalera

```python
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

rng = np.random.default_rng(42)
x = np.sort(rng.uniform(-3, 3, 200))
y = np.sin(x) + rng.normal(0, 0.2, 200)      # ruido con varianza 0.04
X_train, X_test, y_train, y_test = train_test_split(
    x.reshape(-1, 1), y, test_size=0.3, random_state=42)

for d in [1, 2, 4, 8, None]:
    t = DecisionTreeRegressor(max_depth=d, random_state=42).fit(X_train, y_train)
    mse_train = np.mean((t.predict(X_train) - y_train) ** 2)
    mse_test = np.mean((t.predict(X_test) - y_test) ** 2)
    print(f"depth={d} hojas={t.get_n_leaves():>3} train={mse_train:.3f} test={mse_test:.3f}")
```

| `max_depth` | Hojas | MSE train | MSE test |
|---|---|---|---|
| 1 | 2 | 0.123 | 0.114 |
| 2 | 4 | 0.085 | 0.062 |
| 4 | 16 | 0.032 | 0.053 |
| 8 | 92 | 0.007 | 0.084 |
| sin límite | 140 | 0.000 | 0.088 |

Sin límite hay una hoja por cada una de las 140 filas: el error de entrenamiento es cero porque copió el ruido. El test se usa acá para mostrar el fenómeno; para elegir la profundidad, usá validación cruzada.

![Predicciones escalonadas de un árbol de profundidad dos y otro sin límite](img/escalera.svg)

### 5. Fuera del rango, el árbol se queda quieto

Ahora la relación es una recta, `y = 3x + ruido`, observada entre 0 y 10.

```python
from sklearn.linear_model import LinearRegression

rng = np.random.default_rng(0)
x2 = rng.uniform(0, 10, 200).reshape(-1, 1)
y2 = 3 * x2[:, 0] + rng.normal(0, 1, 200)
arbol = DecisionTreeRegressor(max_depth=4, random_state=42).fit(x2, y2)
recta = LinearRegression().fit(x2, y2)

consulta = [[5], [10], [15], [20]]
print("árbol:", arbol.predict(consulta).round(1))
print("recta:", recta.predict(consulta).round(1))
print("máximo de y en train:", y2.max().round(1))
```

En `x = 10`, 15 y 20 el árbol devuelve 29.0: las tres consultas caen en la última hoja. La recta sigue subiendo, hasta 59.5. Como la predicción es un promedio de objetivos vistos, el árbol tampoco puede superar el máximo de entrenamiento (31.4).

![Árbol y regresión lineal más allá del rango de entrenamiento](img/extrapolacion.svg)

La recta acierta acá porque la tendencia real continúa. Fuera del rango, ningún modelo tiene datos que confirmen su suposición.

### 6. Diagnóstico y cuándo usarlo

| Lo que ves | Causa probable | Qué hacer |
|---|---|---|
| MSE train cero, test alto | Hojas de una fila | Subir `min_samples_leaf`. |
| Escalones muy anchos | Árbol demasiado corto | Permitir más profundidad. |
| Predicciones planas en producción | Entradas fuera de rango | Vigilar rangos; modelar la tendencia. |
| Hojas arrastradas por valores enormes | La media es sensible | Probar `criterion="absolute_error"`. |

Mirá también los residuos contra cada columna: si dentro de los escalones queda una pendiente clara, falta resolución o conviene otro modelo.

Usalo para relaciones con umbrales e interacciones dentro de un rango conocido, y como pieza de ensembles. No lo uses solo para pronosticar una serie con tendencia ni si necesitás una respuesta suave.

Un árbol aislado cambia mucho con los datos. En la **clase 083** empezamos a combinar modelos.

### Practicá antes de los ejercicios

1. Una hoja tiene objetivos 4, 6 y 11. ¿Qué predice con `squared_error`?
2. Con `max_depth=2`, ¿cuántos valores distintos puede devolver como máximo?
3. Entrenás con objetivos entre 10 y 50. ¿Puede predecir 60?
4. ¿Por qué un MSE de entrenamiento igual a cero no es una buena noticia con datos ruidosos?

**Respuestas**

1. `(4 + 6 + 11) / 3 = 7`.
2. Cuatro, uno por hoja.
3. No: todo promedio de esos valores queda entre 10 y 50.
4. Porque significa que reprodujo también el ruido, que no se repite.

### Ideas para llevarte

- Cada hoja predice una media.
- El corte elegido es el que deja grupos de valores más parecidos.
- La función resultante es una escalera.
- Fuera del rango, la predicción se vuelve constante.
- La profundidad se elige con validación.

## 📖 Definiciones y características

- **`DecisionTreeRegressor`**: variante de árbol que en cada hoja predice un **escalar** (la media del target de las muestras que cayeron ahí), no una clase.
- **`squared_error` (MSE)**: criterio por defecto; en cada split elige el corte que minimiza la suma ponderada de varianzas en los hijos. Es el análogo de Gini/entropía pero para regresión.
- **`friedman_mse`**: variante de MSE que ajusta una mejora propuesta por Friedman; suele dar splits levemente distintos, útil con boosting.
- **Predicción escalonada (step prediction)**: como cada hoja devuelve una constante, la función `ŷ(x)` es **piecewise constant**. En 1D se ve como una escalera, nunca como una curva suave.
- **No extrapolación**: fuera del rango `[min(x_train), max(x_train)]` el árbol devuelve la constante de la hoja del extremo. No hay pendiente, no hay tendencia: lineal con `slope = 0` afuera.
- **Regularización**: `max_depth` limita profundidad, `min_samples_leaf` exige un mínimo de muestras por hoja (suaviza); sin estos límites el árbol llega a MSE = 0 en train (una hoja por muestra) y sobreajusta.
- **Sensibilidad a rotaciones**: igual que en clasificación, los splits son axis-aligned; si la relación es diagonal, el árbol necesita muchos cortes para aproximarla.

## 📂 Dataset / recursos

- Dataset sintético 1D: `x = np.linspace(-3, 3, 200)`, `y = np.sin(x) + ruido_gaussiano(0, 0.1)` — sirve para ver la escalera y la no-extrapolación.
- Alternativa real: `sklearn.datasets.fetch_california_housing` (regresión, 8 features) para evaluar con `cross_val_score`.
- Géron, *Hands-On ML*, cap. 6, sección **"Regression"** (incluye figura 6-5 con la predicción escalonada).

## 🧪 Ejercicios

1. **Ajuste básico**: generá los datos `sin(x) + ruido`, entrená `DecisionTreeRegressor(max_depth=2)` y `max_depth=5`, y graficá ambas predicciones sobre los puntos. Observá las escaleras.
2. **MSE en train vs test**: hacé `train_test_split(test_size=0.3)`, calculá `mean_squared_error` en train y test para `max_depth ∈ {1, 2, 4, 8, None}`. ¿Dónde empieza el sobreajuste?
3. **No extrapolación**: predecí con el modelo entrenado sobre `x_new = np.linspace(-5, 5, 200)` (rango más ancho que el train). Graficá: vas a ver mesetas planas en los extremos.
4. **Árbol vs lineal**: entrená `LinearRegression` sobre los mismos datos. Comparalo con el árbol fuera del rango de entrenamiento. ¿Cuál extrapola "bien" y por qué?
5. **California Housing**: corré `cross_val_score(DecisionTreeRegressor(max_depth=6), X, y, scoring='neg_mean_squared_error', cv=5)` y compará contra `max_depth=None`.

## 📝 Homework verificable

Entregar un script `tarea_082.py` que:

1. Genere `y = 0.5 * x + sin(x) + ruido` con `x` en `[0, 10]`.
2. Entrene `DecisionTreeRegressor(max_depth=4, random_state=42)` y `LinearRegression`.
3. Prediga sobre `x_new` en `[0, 15]` (excede el rango de train).
4. Imprima el MSE en test (dentro del rango) y el valor predicho por el árbol en `x=15`.

**Criterio de aceptación**: el script corre sin error, el MSE del árbol en test es menor al de la lineal **dentro del rango**, y la predicción del árbol en `x=15` es **idéntica** a su predicción en `x=10` (demuestra no-extrapolación).

## ⚠️ Errores comunes

- **Esperar una curva suave**: el árbol nunca produce una recta ni una curva — siempre escalones. Si necesitás suavidad, usá regresión lineal, polinómica o un ensamble como Gradient Boosting.
- **Olvidar regularizar**: dejar `max_depth=None` con pocos datos da MSE = 0 en train y MSE altísimo en test. Siempre validar con CV.
- **Usar el árbol para forecasting con tendencia**: si la serie tiene drift, el árbol queda clavado en el último valor del rango de train. Para tendencia, primero diferenciar o usar otro modelo.
- **Confundir el criterio**: `criterion='gini'` es para clasificación; en regresión usá `squared_error` o `absolute_error` (este último es más robusto a outliers pero más lento).
- **Comparar MSE entre datasets**: el MSE no es adimensional. Para comparar entre problemas usá R² o RMSE relativo al desvío del target.

## ❓ Preguntas frecuentes

- **¿Árbol o regresión lineal?** Si la relación es **monótona y aproximadamente lineal** y querés extrapolar, lineal. Si hay **no-linealidades, interacciones y umbrales** y trabajás **dentro del rango de entrenamiento**, árbol (o mejor: un ensamble).
- **¿Por qué la predicción es constante por tramos?** Porque cada hoja almacena un único número (la media del target del subconjunto que cayó ahí). Toda muestra que termine en esa hoja recibe el mismo valor.
- **¿Puedo usar `absolute_error` en lugar de MSE?** Sí, optimiza la **mediana** por hoja en vez de la media; es más robusto a outliers pero entrena más lento y suele dar splits distintos.
- **¿Cómo elijo `max_depth`?** Con validación cruzada sobre una grilla pequeña (`[2, 4, 6, 8, 10, None]`). En general entre 4 y 10 alcanza para la mayoría de datasets tabulares.
- **¿Sirve un solo árbol en producción?** Casi nunca. Su varianza es alta. En la práctica se usa como bloque base de **Random Forest** o **Gradient Boosting** (próximas clases).

## 🔗 Referencias

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow*, 3ra ed., **cap. 6 — sección "Regression"**.
- scikit-learn: [`DecisionTreeRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeRegressor.html).
- scikit-learn user guide: [Decision Trees — Regression](https://scikit-learn.org/1.8/modules/tree.html#regression).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-082-regresion-con-arboles-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-082-regresion-con-arboles-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 083 — Voting classifiers: hard y soft](../083-voting-classifiers-hard-soft/README.md)
