# Clase 053 — Validación temporal: TimeSeriesSplit, walk-forward, blocking

> Parte: **1 — Machine Learning Clásico** · Fuente: Bergmeir & Benítez (2012) + sklearn TimeSeriesSplit docs. ⏱️ Duración estimada: **70 min**.
> 🎚️ **Nivel:** Básico-Intermedio

## 🎯 Objetivo

Aplicar **validación correcta para series temporales** — donde KFold y `train_test_split` aleatorio causan **leakage del futuro al pasado** y métricas infladas. Cubrir `TimeSeriesSplit`, **walk-forward validation** (rolling y expanding), **blocking** para datos con dependencias intra-cluster, **purged + embargoed CV** (López de Prado, finanzas).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Aplicar `sklearn.model_selection.TimeSeriesSplit(n_splits, max_train_size, test_size, gap)`.
- Implementar **walk-forward** rolling (ventana fija) y **expanding** (acumulativo).
- Detectar leakage cuando KFold se usa sobre datos temporales.
- Aplicar **purged + embargoed K-Fold** para evitar leakage por etiquetas que se superponen en el tiempo.
- Reportar métricas multi-fold con dispersión (no solo promedio).

## 🗺️ Temas

- ¿Por qué KFold falla en series? Aleatorización mezcla pasado y futuro.
- `TimeSeriesSplit`: split secuencial, train siempre antes que test.
- Expanding vs rolling window.
- `gap` (embargo) cuando las etiquetas se superponen o se conocen con demora.
- Purged CV (López de Prado): elimina overlap entre train y test.
- CombinatorialPurgedKFold para backtesting.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Serie temporal | Datos ordenados en el tiempo, donde el orden importa. |
| Horizonte | Cuántos pasos hacia adelante querés predecir. |
| Lag | El valor de la serie algunos pasos atrás. |
| Walk-forward | Entrenar con el pasado, evaluar el tramo siguiente, avanzar y repetir. |
| Gap | Filas que se dejan sin usar entre train y test. |
| MAE | Promedio de los errores en valor absoluto. |

**Recorrido de la lección:** el problema → ejemplo a mano → KFold vs TimeSeriesSplit → variantes de walk-forward → leakage en features → diagnóstico → práctica.

### 1. El problema

En producción siempre estás parado en "hoy": conocés el pasado y querés el futuro. Si la validación baraja las filas, el modelo entrena con el miércoles y el viernes y se lo evalúa en el jueves. Eso es **rellenar un hueco** (interpolar), una tarea mucho más fácil que adelantarse (extrapolar).

La intuición: reconstruir una escena que falta en una película es fácil si viste la anterior y la siguiente; adivinar cómo sigue es otra cosa.

### 2. Un ejemplo a mano

La serie es `10, 20, 30, 40, 50` y el "modelo" predice con el promedio de los dos vecinos temporales conocidos o, si no hay uno posterior, con el último valor conocido.

- **Con huecos** (test = 30; train incluye 20 y 40): predice `(20 + 40) / 2 = 30`. Error **0**.
- **Hacia adelante** (train = 10, 20, 30; test = 40 y 50): predice 30 para ambos. Errores 10 y 20; MAE **15**.

Los datos y el método son los mismos. Cambió la pregunta que se le hizo.

### 3. La diferencia en código

Serie sintética con tendencia, ciclo y ruido, usando como única feature el número de día:

```python
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import KFold, TimeSeriesSplit, cross_val_score

rng = np.random.default_rng(42)
t = np.arange(300)
y = 0.5 * t + 10 * np.sin(2 * np.pi * t / 50) + rng.normal(0, 3, 300)  # tendencia + ciclo + ruido
X = t.reshape(-1, 1)

modelo = RandomForestRegressor(n_estimators=100, random_state=42)
for nombre, cv in [("KFold barajado", KFold(5, shuffle=True, random_state=42)),
                   ("TimeSeriesSplit", TimeSeriesSplit(5))]:
    mae = -cross_val_score(modelo, X, y, cv=cv, scoring="neg_mean_absolute_error")
    print(f"{nombre:16s} MAE {mae.mean():5.2f}  por fold {mae.round(1)}")
```

![Esquema de qué días entrenan y cuáles evalúan en KFold barajado y en TimeSeriesSplit](img/kfold-vs-temporal.svg)

KFold barajado informa un MAE de 2.60; `TimeSeriesSplit`, 14.93. El segundo es la medida pertinente si el modelo se va a usar para pronosticar.

![Predicción de un random forest en el último tramo: la serie sigue subiendo y el bosque no supera lo que vio](img/extrapolacion.svg)

La figura muestra la causa: un random forest predice promediando valores de `y` vistos en train, así que no puede continuar una tendencia por encima de ellos. KFold ocultaba esa limitación porque casi todos los días de test tenían vecinos en train. La solución no es solo cambiar el validador: también conviene modelar la tendencia (por ejemplo, prediciendo diferencias).

La brecha entre 2.60 y 14.93 no es una constante: con una serie estable y sin dependencia entre errores, puede ser pequeña.

### 4. Expanding, rolling y gap

```python
serie = np.arange(12)
for nombre, cv in [("expanding", TimeSeriesSplit(n_splits=3, test_size=2)),
                   ("rolling", TimeSeriesSplit(n_splits=3, test_size=2, max_train_size=4)),
                   ("con gap", TimeSeriesSplit(n_splits=3, test_size=2, gap=2))]:
    print(nombre)
    for train, test in cv.split(serie):
        print("   train", train.tolist(), " test", test.tolist())
```

| Variante | Qué entrena | Cuándo conviene |
|---|---|---|
| Expanding | Toda la historia disponible | La dinámica es estable |
| Rolling (`max_train_size`) | Solo las últimas N filas | El comportamiento cambia y lo viejo estorba |
| Con `gap` | Deja filas entre train y test | La etiqueta tarda en conocerse |

En la salida con `gap=2`, el primer train llega hasta la posición 3 y el test empieza en la 6: las posiciones 4 y 5 no se usan. `TimeSeriesSplit` cuenta **filas**, no días: ordená antes, y si faltan fechas o hay varias filas por día, revisá los cortes a mano.

**¿Cuánto gap?** Pensá qué se sabe el día de la predicción. Si la etiqueta es "ventas de los próximos 7 días", las etiquetas de las últimas filas del train todavía no se completaron e invaden el test: ahí hace falta. Usar `lag_1` para predecir mañana, en cambio, no es leakage por sí solo: ese valor ya existe. El gap sale del horizonte y de la demora de las etiquetas, no del lag más largo.

Esa misma idea, quitar del train las filas cuya etiqueta se superpone con el test, es el **purging**. El **embargo** descarta además un tramo posterior al test cuando el esquema también entrena con datos posteriores. El **blocking** mantiene juntos tramos completos para que filas muy parecidas no queden de ambos lados.

### 5. El leakage que se esconde en las features

El validador puede estar bien y las columnas, mal:

```python
import pandas as pd

ventas = pd.Series([10, 20, 30, 40, 50])
tabla = pd.DataFrame({
    "ventas": ventas,
    "lag_1": ventas.shift(1),                        # ayer: disponible al predecir
    "media_mal": ventas.rolling(2).mean(),           # incluye el valor de HOY
    "media_bien": ventas.shift(1).rolling(2).mean(), # solo el pasado
})
print(tabla)
```

En la posición 2, `media_mal` vale 25 porque promedia 20 y 30, y 30 es justamente lo que querés predecir. `media_bien` vale 15: promedia 10 y 20. La regla es `shift` **antes** de `rolling`. `min_periods` no arregla esto: solo dice cuántos valores hacen falta para devolver un resultado.

### 6. Diagnóstico y cuándo usarlo

- **Error de CV mucho menor que en producción:** buscá barajado, features con el presente o futuro, y escalado ajustado con toda la serie.
- **Error que crece en los folds recientes:** posible cambio de régimen; probá rolling.
- **Primer fold mucho peor:** tiene poco historial.
- **Folds muy dispares:** informá cada uno, además de media y desvío.

Usá validación temporal cuando vas a predecir hacia adelante. Si las filas son intercambiables y la fecha es irrelevante, KFold sigue siendo válido. El test final debe ser el tramo **más reciente**, apartado antes de empezar.

En la **clase 054** armamos un proyecto completo; la misma pregunta (¿qué información habrá al predecir?) guía su preparación de datos.

### Practicá antes de los ejercicios

1. Con 12 filas, `n_splits=3` y `test_size=2`, ¿qué posiciones evalúa el primer fold?
2. ¿Por qué `rolling(7).mean()` sin `shift` es un problema si el objetivo es el valor de hoy?
3. Las etiquetas se confirman 30 días después. ¿Qué cambiás en la validación?
4. ¿Alcanza con `TimeSeriesSplit` si escalaste la serie completa antes?

**Respuestas**

1. Las posiciones 6 y 7.
2. La ventana incluye el valor de hoy, que es la respuesta.
3. Dejás un gap acorde a esos 30 días (traducido a número de filas).
4. No: el escalador ya usó estadísticas del futuro; ponelo en un `Pipeline`.

### Ideas para llevarte

- La validación debe imitar cómo se va a usar el modelo.
- Barajar convierte un pronóstico en relleno de huecos.
- Las features también pueden mirar el futuro.
- El gap depende de cuándo se conoce cada dato.
- Mirá el resultado fold por fold, no solo el promedio.

## 📖 Definiciones y características

- **`TimeSeriesSplit(n_splits=5)`**: hace N cortes secuenciales; en cada uno el test es el tramo siguiente al train, que por defecto crece en cada corte.
- **Walk-forward expanding**: train crece, test va avanzando.
- **Walk-forward rolling**: train tiene tamaño fijo, ventana se mueve.
- **Embargo / `gap`**: número de samples ignoradas entre train y test — evita leakage cuando las etiquetas del final del train todavía no se conocen al predecir.
- **Purged CV**: elimina del train cualquier sample cuyo target overlapped con el test.

## 📂 Dataset / recursos

- Serie temporal sintética o `seaborn.load_dataset('flights')`.
- Librerías: `scikit-learn`, `pandas`, `mlxtend` (alternativa con más options).

## 🧪 Ejercicios

1. **TSSplit vs KFold leak**: con serie sintética con tendencia, comparar score CV con KFold aleatorio vs TimeSeriesSplit. KFold infla.
2. **Walk-forward expanding**: `tscv = TimeSeriesSplit(n_splits=5)`. Iterar y reportar score por fold.
3. **Rolling window**: con `max_train_size=100`, simular walk-forward de window fijo.
4. **`gap`**: definí como objetivo la suma de los próximos 7 valores y compará `gap=0` con `gap=6`, que descarta las etiquetas del train que invaden el test.
5. **Score con dispersión**: reportar `mean ± std` de RMSE por fold, no solo mean.

## 📝 Homework verificable

Forecasting con XGBoost en serie de retail:

1. Feature engineering: lags 1, 7, 30 + rolling mean.
2. CV con TimeSeriesSplit(5, gap=30).
3. Reportar RMSE por fold + global.
4. Comparar contra KFold ingenuo — mostrar inflación.

**Criterio de aceptación**: se informan ambos RMSE por fold y global, y se explica la diferencia; la estimación temporal se contrasta con un test final posterior.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Métrica CV mucho mejor que producción | KFold sobre temporal. **Fix**: TimeSeriesSplit. |
| Etiquetas a futuro (o con demora) y CV sin gap | Leak. **Fix**: `gap` acorde al horizonte y a la demora de la etiqueta. |
| `n_splits` muy alto con serie corta | Folds muy chicos. **Fix**: 3-5 folds. |
| Reportar solo `mean` | Variabilidad oculta. **Fix**: `mean ± std`. |
| Rolling con `max_train_size` mal calibrado | Train muy chico → ruido. **Fix**: ≥ 1 ciclo estacional. |

## ❓ Preguntas frecuentes

**❓ Expanding o rolling?**

Expanding usa toda la historia (más data); rolling refleja "olvido" si crees que la dinámica cambia. Probá ambos.

**❓ TimeSeriesSplit con feature engineering sobre toda la serie?**

Puede haber leak. **Fix**: calculá lags y ventanas solo con el pasado (`shift(1)` antes de `rolling`); `min_periods` no alcanza.

**❓ Para crypto / trading?**

Purged + embargoed (López de Prado *Advances in Financial Machine Learning*).

**❓ Hyperparameter tuning con TimeSeriesSplit?**

GridSearchCV con `cv=TimeSeriesSplit(5)`. Funciona idéntico.

**❓ Nested CV?**

Recomendado para tuning + evaluation honesta. Outer TSSplit para reportar, inner para tunear.

## 🔗 Referencias

- Bergmeir & Benítez (2012), *On the use of cross-validation for time series predictor evaluation*.
- López de Prado (2018), *Advances in Financial Machine Learning*, cap. 7.
- [`sklearn.model_selection.TimeSeriesSplit`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.TimeSeriesSplit.html).
- Hyndman & Athanasopoulos, *Forecasting: Principles and Practice*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-053-validacion-temporal-timeseries-walk-forward-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-053-validacion-temporal-timeseries-walk-forward-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 054 — Proyecto end-to-end: visión, datos, exploración, preparación](../054-proyecto-end-to-end-vision-datos-exploracion-preparacion/README.md)
