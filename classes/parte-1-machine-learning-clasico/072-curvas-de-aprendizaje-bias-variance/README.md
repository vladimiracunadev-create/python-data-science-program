# Clase 072 — Curvas de aprendizaje y bias-variance tradeoff

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 4**. ⏱️ Duración estimada: **60 min**.
>
> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Diagnosticar si un modelo sufre de **alto sesgo** o **alta varianza** leyendo curvas de aprendizaje
(`sklearn.model_selection.learning_curve`) y decidir, con criterio, si conviene **conseguir más datos**,
**aumentar la capacidad del modelo** o **regularizar**.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

1. **Graficar** una curva de aprendizaje (RMSE train vs. RMSE validación en función de `train_size`) con `learning_curve`.
2. **Identificar** patrones canónicos: underfitting (curvas altas y juntas) vs. overfitting (gap persistente).
3. **Descomponer** conceptualmente el error esperado en `bias² + variance + irreducible noise`.
4. **Decidir** acción correctiva apropiada: más datos, más capacidad, features nuevas, o regularización.
5. **Justificar** por qué "más datos" no siempre es la solución (caso de high bias).

## 🗺️ Temas

- Curva de aprendizaje: qué se plotea y cómo se lee.
- Patrón de **underfitting**: ambas curvas convergen alto → más datos no ayuda.
- Patrón de **overfitting**: gap grande train/val → más datos sí ayuda, o regularizar.
- Descomposición bias-variance del error de generalización.
- Error **irreducible** (ruido de Bayes): cota inferior inevitable.
- Tradeoff: aumentar capacidad ↓ bias pero ↑ variance.
- Diagnóstico operacional con `learning_curve` y `validation_curve`.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Error de entrenamiento | Cuánto se equivoca el modelo en los datos que usó para aprender. |
| Error de validación | Cuánto se equivoca en datos que no vio. |
| Brecha (*gap*) | Validación menos entrenamiento. |
| Sesgo | Error que persiste aunque promedies muchos modelos: la forma elegida no alcanza. |
| Varianza | Cuánto cambia la predicción si entrenás con otra muestra. |
| Ruido irreducible | La parte de `y` que las features no pueden explicar. |

**Recorrido de la lección:** el problema → la analogía → una cuenta a mano → la curva de aprendizaje en código → sesgo y varianza medidos → diagnóstico → práctica.

### 1. El problema

Tu modelo tiene un RMSE de validación que no te gusta. Hay varias salidas: juntar más datos, usar un modelo más flexible o frenarlo con regularización. Cada una cuesta tiempo, y alguna puede no servir para nada. Un único número de error no dice cuál elegir. Necesitás saber **de qué tipo** es el error.

### 2. La intuición

Pensá en un tirador al blanco. Si todos los tiros caen juntos pero lejos del centro, la mira está corrida: eso es **sesgo**. Si caen desparramados alrededor del centro, el pulso tiembla: eso es **varianza**. Tirar más veces no arregla una mira corrida. Y si además hay viento impredecible, ni el mejor tirador acierta siempre: ese es el **ruido irreducible**.

En la analogía, cada tiro es un modelo entrenado con una muestra distinta de datos.

### 3. Un ejemplo que se puede hacer a mano

El valor verdadero en un punto es `10`. Entrenás tres modelos con tres muestras distintas y predicen `7`, `8` y `9`.

1. **Predicción promedio:** `(7 + 8 + 9) / 3 = 8`.
2. **Sesgo al cuadrado:** `(8 − 10)² = 4`.
3. **Varianza:** `((7 − 8)² + (8 − 8)² + (9 − 8)²) / 3 = 0.67`.
4. **Ruido:** supongamos que la observación real es `10 + ε`, con `Var(ε) = 1`.

El error cuadrático esperado es `4 + 0.67 + 1 = 5.67`. La mayor parte viene del sesgo: promediar más modelos como estos no movería ese `4`.

### 4. La curva de aprendizaje

En la práctica tenés una sola muestra, así que no podés calcular sesgo y varianza de forma directa. Lo que sí podés hacer es entrenar con 20 filas, después con 40, 80, 160 y 240, y anotar los dos errores cada vez. Usamos datos sintéticos cuya verdad conocemos: una parábola más ruido de desvío 1.

```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, learning_curve
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

rng = np.random.default_rng(42)
X = rng.uniform(-3, 3, (300, 1))
y = 0.5 * X[:, 0] ** 2 + X[:, 0] + 2 + rng.normal(0, 1, 300)   # ruido con desvío 1

cv = KFold(5, shuffle=True, random_state=0)
for grado in (1, 2, 10):
    modelo = make_pipeline(PolynomialFeatures(grado, include_bias=False),
                           StandardScaler(), LinearRegression())
    n, train, val = learning_curve(
        modelo, X, y, cv=cv, train_sizes=[20, 40, 80, 160, 240],
        scoring="neg_root_mean_squared_error",   # sklearn maximiza: viene negado
        shuffle=True, random_state=0)            # mezcla antes de recortar
    print("grado", grado)
    print("  train", (-train.mean(axis=1)).round(2))
    print("  val  ", (-val.mean(axis=1)).round(2))
```

![Curvas de aprendizaje de polinomios de grado 1, 2 y 10 con la línea del ruido](img/curvas-aprendizaje.svg)

Cómo leer cada caso, usando los números que imprime el bloque:

- **Grado 1 (subajuste).** Con 240 filas, train da `1.61` y validación `1.62`. Casi no hay brecha, pero ambos están muy por encima del ruido (`1`). Pasar de 80 a 240 filas mejora muy poco.
- **Grado 2 (adecuado).** Termina en `1.01` y `1.02`: pegado al piso de ruido.
- **Grado 10 (sobreajuste con pocos datos).** Con 20 filas, train da `0.75` y validación `137.32`. Con 240, `0.99` y `1.03`. Acá más datos sí cerraron la brecha.

Fijate que el error de entrenamiento del grado 10 **sube** al agregar filas: ajustar casi a medida 20 puntos es mucho más fácil que hacerlo con 240.

El grado 10 no es «malo» en sí mismo: es demasiado flexible **para 20 filas**. Con 240 queda casi igual que el grado 2.

### 5. Medir sesgo y varianza cuando conocés la verdad

Como los datos son sintéticos, podemos hacer lo que en la vida real no se puede: generar 300 muestras de 40 puntos, ajustar un modelo en cada una y mirar cómo se mueven sus predicciones.

```python
def verdad(x):
    return 0.5 * x**2 + x + 2

grilla = np.linspace(-2.5, 2.5, 50)
for grado in (1, 2, 8):
    gen = np.random.default_rng(0)               # las mismas muestras para cada grado
    preds = []
    for _ in range(300):
        x = gen.uniform(-3, 3, 40)
        y_m = verdad(x) + gen.normal(0, 1, 40)
        modelo = np.polynomial.Polynomial.fit(x, y_m, grado, domain=[-3, 3])
        preds.append(modelo(grilla))
    preds = np.array(preds)                      # (300 modelos, 50 puntos)
    sesgo2 = np.mean((preds.mean(axis=0) - verdad(grilla)) ** 2)
    varianza = preds.var(axis=0).mean()
    print(grado, round(float(sesgo2), 3), round(float(varianza), 3))
```

![Predicciones de muchos modelos de grado 1, 2 y 8 comparadas con la función verdadera](img/bias-varianza.svg)

| Grado | Sesgo² | Varianza | Lectura |
|---|---|---|---|
| 1 | 1.081 | 0.156 | Las rectas fallan todas de manera parecida. |
| 2 | 0.000 | 0.063 | Forma correcta y poca dispersión. |
| 8 | 0.002 | 0.290 | En promedio acierta, pero cada modelo individual se mueve más. |

El *tradeoff* es esto: al dar más flexibilidad, el sesgo tiende a bajar y la varianza a subir. No es una balanza exacta: pasar de grado 1 a 2 mejora **las dos cosas**, porque la recta además era inestable al tratar de aproximar una curva.

La fórmula `error = sesgo² + varianza + ruido` vale para el **error cuadrático** promediado sobre muestras. Con RMSE hay que elevar al cuadrado antes de comparar, y en clasificación con accuracy no hay una descomposición tan directa.

### 6. Diagnóstico: qué hacer según lo que ves

| Lo que muestra la curva | Probable problema | Qué probar |
|---|---|---|
| Errores altos, juntos y planos | Sesgo alto | Más capacidad, mejores features, menos regularización |
| Train bajo, validación alta, brecha que se achica | Varianza alta | Más datos, regularización, modelo más simple |
| Brecha grande que no se achica | Varianza o distribuciones distintas | Revisar el split, *leakage* y duplicados |
| Ambos cerca del ruido esperado | Ya rendís lo posible | Parar, o conseguir features nuevas |

Dos precauciones:

1. **«Alto» es relativo.** Necesitás una referencia: un baseline, el desempeño humano o el requisito del negocio. En datos reales no conocés el piso de ruido.
2. **Mirá la dispersión entre folds.** Con pocos datos, dos puntos de la curva pueden diferir solo por azar.

La curva de aprendizaje mueve el **tamaño del entrenamiento**. La curva de validación (`validation_curve`) deja fijo el tamaño y mueve un **hiperparámetro**, por ejemplo el grado. Usá la primera para decidir si conseguir datos y la segunda para elegir complejidad.

**Cuándo no usarla tal cual:** en series de tiempo no podés mezclar filas al azar; usá un split temporal. Y si cada ajuste tarda horas, probá con menos tamaños.

En la **clase 073** aparece una herramienta directa contra la varianza en modelos lineales: la regularización.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Train `0.40` y validación `0.41`, pero necesitás `0.20`. ¿Juntar más filas ayuda?
2. Dos modelos predicen `12` y `8` para un valor verdadero `10`. ¿Cuánto valen el sesgo² y la varianza?
3. ¿Por qué en el ejemplo sintético la validación no baja de forma apreciable de `1`?
4. Con grado 10 y pocas filas, ¿qué dos cosas probarías?

**Respuestas**

1. Probablemente no: las curvas ya están juntas. Hace falta más capacidad o mejores features.
2. El promedio es `10`, así que el sesgo² es `0`; la varianza es `(4 + 4) / 2 = 4`.
3. Porque `1` es el desvío del ruido agregado; en una muestra finita puede dar apenas por debajo por azar.
4. Regularizar o bajar el grado; o conseguir más filas.

### Ideas para llevarte

- Un número de error no dice qué hacer; dos curvas sí orientan.
- Juntas y altas: sesgo. Separadas: varianza.
- Más datos reducen sobre todo la varianza, no el sesgo.
- El ruido pone un piso que ningún modelo cruza de forma sistemática.

## 📖 Definiciones y características

- **Learning curve (curva de aprendizaje)** — gráfico del error de entrenamiento y validación en función del **tamaño del conjunto de entrenamiento**. Permite diagnosticar capacidad vs. datos.
- **Bias (sesgo)** — error por **supuestos erróneos** del modelo (p. ej., asumir lineal lo no-lineal). Modelos con alto sesgo **subajustan**.
- **Variance (varianza)** — sensibilidad del modelo a pequeñas variaciones en los datos de entrenamiento. Modelos con alta varianza **sobreajustan**.
- **Irreducible error** — ruido intrínseco de los datos (`Var(ε)`); ninguna mejora de modelo lo elimina. Es la cota inferior.
- **Diagnóstico high-bias** — train_error alto **y** val_error alto, **ambas curvas convergen** a un valor alto cuando `m` crece. Síntoma: más datos no mueven la aguja.
- **Diagnóstico high-variance** — train_error bajo, val_error notablemente más alto, **gap persistente**. Síntoma: el modelo memoriza; más datos o regularización deberían cerrar el gap.
- **Bias-variance tradeoff** — `E[(y - ŷ)²] = Bias² + Var + σ²`. Reducir uno suele aumentar el otro; el óptimo está en el medio.
- **Capacidad del modelo** — grados de libertad efectivos (grado del polinomio, profundidad del árbol, nº de parámetros). Más capacidad ⇒ menos bias, más variance.

## 📂 Dataset / recursos

- Dataset sintético tipo "noisy quadratic": `y = 0.5·x² + x + 2 + ε` con `np.random.randn`. Permite controlar la
  complejidad real y comparar con polinomios de distinto grado.
- `sklearn.datasets.fetch_california_housing` (subset) para una corrida sobre datos reales.
- API clave: `sklearn.model_selection.learning_curve`, `validation_curve`.

## 🧪 Ejercicios

1. **Curva base.** Generá 200 puntos del dataset cuadrático ruidoso. Ajustá una **regresión lineal** y graficá la curva
   de aprendizaje (train vs. val RMSE). ¿Qué patrón observás?
2. **Aumentar capacidad.** Repetí con `PolynomialFeatures(degree=2)` + `LinearRegression`. Comparalo con `degree=10`.
   Identificá cuál es underfit, cuál fit, cuál overfit.
3. **¿Más datos ayudan?** Para el polinomio de grado 10, extendé el dataset a 2000 puntos y volvé a plotear.
   ¿Se cierra el gap? Cuantificá.
4. **Validation curve.** Usá `validation_curve` para barrer `degree` de 1 a 15 sobre el mismo dataset. Encontrá el
   "sweet spot" donde val_RMSE es mínimo.
5. **Bias-variance empírico.** Entrená 100 modelos `degree=10` sobre bootstraps del dataset y calculá, para una grilla
   de `x` de test, la **varianza** de las predicciones y el **bias²** vs. la función verdadera. Verificá que la suma
   `bias² + var` se acerca al MSE total menos `σ²`.

## 📝 Homework verificable

Sobre el dataset `california_housing`:

1. Entrená `DecisionTreeRegressor(max_depth=d)` para `d ∈ {2, 5, 10, None}`.
2. Para cada uno, generá la curva de aprendizaje con `learning_curve(cv=5, scoring='neg_root_mean_squared_error')`.
3. Clasificá cada modelo como **underfit**, **fit razonable** o **overfit** justificando con el gap final y el nivel
   de error.
4. Recomendá explícitamente, para cada caso, una de tres acciones: `["más datos", "más capacidad", "regularizar/podar"]`.

**Criterio de aceptación:** un `.py` o notebook que, al ejecutarse, imprima una tabla con columnas
`depth | train_rmse_final | val_rmse_final | gap | diagnostico | accion_recomendada` y guarde los 4 gráficos en
`figs/learning_curve_depth_{d}.png`.

## ⚠️ Errores comunes

- **Confundir curva de aprendizaje con validation curve.** La primera varía `m` (tamaño de train); la segunda varía un
  **hiperparámetro**. No son intercambiables.
- **Leer el error de train absoluto como diagnóstico.** Lo relevante es el **gap** y la **tendencia asintótica**, no
  un punto aislado.
- **Recomendar "más datos" frente a high bias.** Si ambas curvas ya convergieron alto, sumar filas no baja el error;
  hay que cambiar el modelo o las features.
- **No promediar sobre CV.** Una sola partición es ruidosa; `learning_curve` ya hace CV interno — usalo.
- **Olvidar el irreducible error.** Apuntar a `val_rmse = 0` es absurdo si `σ` del ruido es positivo; siempre hay piso.

## ❓ Preguntas frecuentes

- **¿Más datos o modelo más complejo?** Mirá el gap. Gap grande con train bajo ⇒ overfit ⇒ más datos o regularización
  ayudan. Gap chico con error alto en ambas ⇒ underfit ⇒ más capacidad o features.
- **¿Cuántos puntos uso para `train_sizes`?** Por defecto se usan 5 tamaños (`np.linspace(0.1, 1.0, 5)`); con 10 la curva se ve con más detalle. Para datasets grandes,
  usá menos puntos pero más espaciados logarítmicamente.
- **¿Por qué el train_error sube al aumentar `m`?** Con pocos datos el modelo memoriza (train_error ≈ 0); al sumar
  filas le cuesta más ajustar todo. Es esperado.
- **¿Sirve para clasificación?** Sí. Usá `scoring='accuracy'` o `'neg_log_loss'`; la interpretación del gap es análoga.
- **¿Bias-variance se mide en la práctica?** Conceptualmente sí (vía bootstrap, como el ejercicio 5), pero en
  producción se usa el diagnóstico cualitativo de la curva — alcanza para decidir el próximo paso.

## 🔗 Referencias

- Géron, A. *Hands-On Machine Learning*, 3ª ed., **cap. 4 — "Learning Curves"** y **cap. 7 — "Bias/Variance Tradeoff"**.
- scikit-learn user guide: [Validation curves: plotting scores to evaluate models](https://scikit-learn.org/1.8/modules/learning_curve.html).
- API: [`sklearn.model_selection.learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-072-curvas-de-aprendizaje-bias-variance-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-072-curvas-de-aprendizaje-bias-variance-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 073 — Regularización: Ridge, Lasso, Elastic Net](../073-regularizacion-ridge-lasso-elastic-net/README.md)
