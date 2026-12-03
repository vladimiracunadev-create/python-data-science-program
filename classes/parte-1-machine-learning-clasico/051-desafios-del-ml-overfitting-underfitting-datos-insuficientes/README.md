# Clase 051 — Desafíos del ML: overfitting, underfitting, datos insuficientes

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 1**. ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Básico-Intermedio

---

## 🎯 Objetivo

Que el alumno identifique los seis problemas que hacen fracasar un proyecto de ML — datos insuficientes, no representativos, de mala calidad, features irrelevantes, overfitting y underfitting — y sepa qué herramienta aplicar a cada uno (más datos, mejor muestreo, limpieza, feature engineering, regularización, o un modelo más expresivo). El eje conceptual es el **bias-variance tradeoff** y la intuición de que "el modelo memorizó vs. generalizó".

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Distinguir overfitting de underfitting** mirando la brecha entre error de entrenamiento y error de validación.
2. **Diagnosticar** cuál de los seis desafíos de Géron está rompiendo un pipeline concreto.
3. **Aplicar regularización** (L1/L2, reducir capacidad del modelo, más datos) como contramedida al overfitting.
4. **Detectar sampling bias y data snooping bias** antes de medir performance.
5. **Justificar** cuándo "más datos" puede ganarle a "modelo más complejo" (Banko & Brill 2001 / "The Unreasonable Effectiveness of Data").

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Datos insuficientes | Hasta el algoritmo más simple necesita volumen para generalizar. |
| 2 | Datos no representativos (sampling bias) | Si el train no se parece al deploy, el modelo falla en producción. |
| 3 | Datos de mala calidad (outliers, NaN, ruido) | Garbage in, garbage out. La limpieza es 60% del trabajo. |
| 4 | Features irrelevantes / feature engineering | Modelos buenos con features malos pierden contra lineales con features pensados. |
| 5 | Overfitting | El modelo aprendió el ruido del train. Bajo bias, alta variance. |
| 6 | Underfitting | El modelo es demasiado rígido para captar la señal. Alto bias, baja variance. |
| 7 | Regularización (L1/L2, early stopping, dropout) | Solución estándar al overfitting cuando no se puede agregar más datos. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Señal | La relación real que querés aprender. |
| Ruido | La parte de `y` que las features no explican. |
| Capacidad | Cuán complicadas pueden ser las formas que el modelo dibuja. |
| Validación | Datos que no se usan para ajustar y sirven para comparar opciones. |
| RMSE | Tamaño típico del error, en las unidades de `y`; más bajo es mejor. |
| Regularización | Penalizar la complejidad para que el modelo no persiga el ruido. |

**Recorrido de la lección:** el problema → analogía → ejemplo a mano → tres capacidades → más datos → regularización → diagnóstico → práctica.

### 1. El problema

Un proyecto puede fallar por los **datos** (pocos, no representativos, con errores, o con features que no informan) o por el **modelo** (demasiado flexible o demasiado rígido). El síntoma suele ser el mismo, "predice mal", pero el remedio es distinto. Si no diagnosticás primero, podés pasar semanas juntando datos para un problema que no se arregla con datos.

### 2. La intuición

Tres estudiantes preparan un examen con una guía de ejercicios resueltos:

- Uno aprende solo "la respuesta suele ser positiva": falla en la guía y en el examen (**underfitting**).
- Otro memoriza cada respuesta, incluidas las erratas: perfecto en la guía, mal en el examen (**overfitting**).
- El tercero aprende el método: comete algún error en ambos, pero parecido.

### 3. Un ejemplo a mano

Tres datos de entrenamiento: `(1, 1)`, `(2, 2)`, `(3, 2)`.

| Modelo | Predicción en 1, 2, 3 | MSE de train | Predicción en `x = 4` |
|---|---|---|---|
| Recta `ŷ = 0.5x + 0.667` | 1.17, 1.67, 2.17 | 0.056 | 2.67 |
| Parábola `ŷ = −0.5x² + 2.5x − 1` | 1, 2, 2 | 0 | 1 |

La parábola pasa exactamente por los tres puntos. Si el cuarto dato real resulta ser `(4, 3)`, la recta se equivoca por 0.33 y la parábola por 2. Un error de train igual a cero no certificaba nada. (Con otro cuarto dato podría ganar la parábola: por eso se mide con varios datos nuevos, no con uno.)

### 4. Tres capacidades sobre los mismos datos

Generamos `y = sin(x) + ruido`, con 30 filas para entrenar y 1.000 nuevas para validar. El grado del polinomio controla la capacidad.

```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import root_mean_squared_error as rmse
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

def datos(n, semilla):
    rng = np.random.default_rng(semilla)
    x = rng.uniform(-3, 3, (n, 1))
    return x, np.sin(x[:, 0]) + rng.normal(0, 0.3, n)   # señal + ruido (desvío 0.3)

def modelo(grado):
    return make_pipeline(PolynomialFeatures(grado, include_bias=False),
                         StandardScaler(), LinearRegression())

X_tr, y_tr = datos(30, 1)
X_val, y_val = datos(1000, 2)    # datos nuevos del mismo fenómeno

for grado in (1, 3, 15):
    m = modelo(grado).fit(X_tr, y_tr)
    print(f"grado {grado:2d}  train {rmse(y_tr, m.predict(X_tr)):.2f}  "
          f"validación {rmse(y_val, m.predict(X_val)):.2f}")
```

![Ajustes polinomiales de grado 1, 3 y 15 sobre 30 puntos: la recta no capta la curva, el grado 3 sí y el grado 15 oscila](img/capacidad.svg)

| Grado | RMSE train | RMSE validación | Diagnóstico |
|---|---|---|---|
| 1 | 0.46 | 0.51 | Los dos altos y parecidos: underfitting |
| 3 | 0.25 | 0.30 | Los dos bajos y cercanos: buen ajuste |
| 15 | 0.19 | 10.19 | Train bajísimo y validación disparada: overfitting |

El ruido tiene desvío 0.3: esperar un error en datos nuevos mucho menor que eso no tiene sentido. El grado 15 consigue 0.19 en train justamente porque copia parte del ruido. El error de train, solo, nunca delata el problema: en teoría no empeora al subir el grado.

**Bias y variance** son los nombres de estas dos fallas: el grado 1 se equivoca de forma sistemática (bias alto); el grado 15 cambia muchísimo según qué 30 puntos le tocaron (variance alta). En error cuadrático, el error esperado es `bias² + variance + ruido irreducible`.

### 5. Qué hacen más datos

El mismo grado 15, sin tocar nada, con más filas:

```python
for n in (30, 100, 1000):
    X_n, y_n = datos(n, 1)
    m = modelo(15).fit(X_n, y_n)
    print(f"n={n:4d}  train {rmse(y_n, m.predict(X_n)):.2f}  "
          f"validación {rmse(y_val, m.predict(X_val)):.2f}")
```

![Error de train y de validación del polinomio de grado 15 a medida que crece la cantidad de filas](img/mas-datos.svg)

La validación pasa de 10.19 a 0.44 y a 0.30, mientras el error de train **sube** de 0.19 a 0.31: con más puntos ya no puede memorizarlos. Más datos ataca la variance. Al grado 1, en cambio, no lo salvan: una recta sigue siendo recta con un millón de filas.

### 6. Regularizar sin conseguir más datos

`Ridge` agrega al costo `alpha` por la suma de los coeficientes al cuadrado. Se escala antes para que la penalización sea comparable entre columnas.

```python
from sklearn.linear_model import Ridge

for alpha in (0.0001, 0.01, 1, 100):
    m = make_pipeline(PolynomialFeatures(15, include_bias=False),
                      StandardScaler(), Ridge(alpha=alpha)).fit(X_tr, y_tr)
    print(f"alpha={alpha:<7}  train {rmse(y_tr, m.predict(X_tr)):.2f}  "
          f"validación {rmse(y_val, m.predict(X_val)):.2f}")
```

| `alpha` | Train | Validación | Lectura |
|---|---|---|---|
| 0.0001 | 0.21 | 0.54 | Casi sin freno |
| 0.01 | 0.23 | 0.33 | Buen equilibrio |
| 1 | 0.26 | 0.36 | Algo rígido |
| 100 | 0.64 | 0.68 | Demasiado freno: underfitting |

Regularizar no es "cuanto más, mejor". `alpha` es un hiperparámetro y se elige con validación, nunca con el test. Como acá usamos la validación para elegir, para reportar un número final haría falta un test aparte.

### 7. Diagnóstico y cuándo usar cada remedio

| Lo que ves | Probá | No sirve |
|---|---|---|
| Train alto y validación alta | Mejores features, más capacidad, menos regularización | Solo juntar filas |
| Train bajo y validación alta | Más datos, regularizar, simplificar | Subir capacidad |
| Bien en validación, mal en producción | Revisar representatividad, drift y leakage | Seguir ajustando sobre la misma muestra |
| Todo mal con cualquier modelo | Revisar etiquetas, errores y si las features informan | Cambiar de algoritmo una y otra vez |

Los problemas de datos se detectan mirándolos: contá faltantes, revisá rangos imposibles y compará la distribución de entrenamiento con la de uso real. Una muestra sesgada **no** se corrige agrandándola con el mismo sesgo.

En la **clase 052** formalizamos cómo separar y rotar los datos para medir todo esto sin engañarnos.

### Practicá antes de los ejercicios

1. Un modelo tiene accuracy 0.62 en train y 0.61 en validación, y el objetivo es 0.90. ¿Qué falla es más probable?
2. En la tabla de grados, ¿por qué no elegís el grado 15 si tiene el menor error de train?
3. Entrenaste solo con clientes de una ciudad y desplegás en todo el país. ¿Duplicar los datos de esa ciudad ayuda?
4. Con `alpha = 100`, ¿qué le pasó a los coeficientes?

**Respuestas**

1. Underfitting, o features que no informan.
2. Porque lo que importa es el error en datos nuevos: 10.19.
3. No: reduce el ruido de la estimación, pero la muestra sigue sin representar al país.
4. Quedaron muy encogidos hacia cero, y el modelo ya no puede seguir la curva.

### Ideas para llevarte

- Compará siempre train contra validación.
- Overfitting es memorizar ruido; underfitting es no poder seguir la señal.
- Más datos ayuda contra la variance, no contra el bias.
- Regularizar cambia un poco de bias por menos variance, en la dosis justa.
- Ningún modelo compensa datos que no representan el problema.

## 📖 Definiciones y características

**Overfitting**
: El modelo performa muy bien en train y mal en test. Memorizó ejemplos en vez de extraer patrones. Síntoma típico: `train_score ≫ test_score`. Causas: modelo demasiado complejo, pocas observaciones, ruido en los labels. Fixes: más datos, regularización, reducir capacidad, early stopping.

**Underfitting**
: El modelo es demasiado simple para la estructura del dato. Performa mal tanto en train como en test. Síntoma: ambos scores bajos y parecidos. Fix: modelo más expresivo, más features, menos regularización, o aceptar que la señal no está.

**Regularización**
: Restricción explícita sobre los parámetros del modelo para que no se ajuste al ruido. En lineales: penalizar la norma de los coeficientes (`Ridge` = L2, `Lasso` = L1). En árboles: limitar profundidad. En redes: dropout, weight decay. Controla la **variance** a costa de aceptar algo más de **bias**.

**Bias-variance tradeoff**
: Descomposición del error de generalización en tres términos: `error = bias² + variance + irreducible_noise`. **Bias** = error por supuestos del modelo (un lineal sobre una curva). **Variance** = sensibilidad a la muestra de entrenamiento (cambias el train un poco y el modelo cambia mucho). Reducir uno suele subir el otro — el arte del ML es encontrar el sweet spot.

**Sampling bias**
: La muestra de entrenamiento no es representativa de la población. Caso clásico: encuesta Literary Digest 1936, predijo Landon ganador porque encuestaron a suscriptores con teléfono (sesgo socioeconómico). En ML moderno: entrenar reconocimiento facial con caras mayormente blancas y desplegarlo global.

**Data snooping bias**
: Mirar el test set para tomar decisiones de modelado (qué features incluir, qué hiperparámetros probar). Inflás artificialmente la performance reportada porque el "test" ya contaminó tus elecciones. **Regla**: separá test al inicio y no lo toques hasta el final.

**Feature engineering**
: Proceso de construir features informativos a partir del raw data. Incluye selección (descartar irrelevantes), extracción (combinar features existentes), y creación (`fecha → día_de_semana, es_finde, mes`). Históricamente, **más palanca que cambiar de modelo**.

## 📂 Dataset / recursos

Demos sintéticas con `sklearn.datasets.make_regression` y `make_classification` para visualizar curvas de aprendizaje (train vs. validation a medida que crece N) y curvas de validación (score vs. hiperparámetro de capacidad). No hace falta dataset externo — la clase es conceptual + diagnóstica.

## 🧪 Ejercicios

**1.** **Diagnóstico visual.** Generá un dataset con `make_regression(n_samples=50, n_features=1, noise=20)`. Ajustá `PolynomialFeatures(degree=15) + LinearRegression`. Compará `train_score` y `test_score`. ¿Es overfitting o underfitting? Repetí con `degree=1` sobre datos no lineales.

**2.** **Learning curve.** Usá `sklearn.model_selection.learning_curve` sobre un dataset. Plotea train_score y val_score vs. tamaño del train. Identificá: (a) si la brecha se cierra con más datos → vale la pena conseguir más, (b) si las dos convergen bajo → modelo demasiado simple.

**3.** **Ridge vs. Lasso.** Sobre el mismo dataset polinomial del ej. 1, ajustá `Ridge(alpha=...)` para `alpha ∈ [0.001, 0.01, 0.1, 1, 10, 100]`. Plotea `train_score` y `test_score` vs. `alpha` (curva de validación). Encontrá el sweet spot.

**4.** **Sampling bias simulado.** Generá un dataset clasificación binaria balanceado (`n_samples=10000`). Entrená un modelo con un train **sesgado** (90% clase 0, 10% clase 1) y testealo en un test balanceado. Reportá accuracy global y por clase. ¿Qué te dice el accuracy global solo?

**5.** **Feature engineering manual.** Para un dataset `(fecha_timestamp, monto)`, predecí `monto` (a) usando solo `timestamp` como número, (b) extrayendo `día_semana`, `mes`, `es_finde`. Compará R² — la diferencia es el valor de feature engineering.

## 📝 Homework verificable

Notebook que tome `sklearn.datasets.fetch_california_housing`, entrene **tres** modelos: (a) `LinearRegression` baseline, (b) `LinearRegression` sobre `PolynomialFeatures(degree=3)` sin regularizar, (c) `Ridge(alpha=10)` sobre las mismas polynomial features. Para cada uno reportá `train_R²` y `test_R²` con `train_test_split(random_state=42)`. Plotea las tres barras lado a lado.

**Criterio de aceptación:** El modelo (b) debe mostrar overfitting evidente (train alto, test bajo o negativo). El modelo (c) debe tener `test_R²` mejor que (b) y `train_R²` menor que (b) — evidencia de que la regularización trabajó. El test set se separa al principio y **no** se usa para tunear `alpha` (eso va por CV en el train).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `train_score = 0.99`, `test_score = 0.40` | Overfitting clásico. **Fix**: regularizá (`Ridge`/`Lasso`), reducí capacidad del modelo, o conseguí más datos. |
| Ambos scores bajos (`0.30` train, `0.28` test) | Underfitting. **Fix**: modelo más expresivo, más features, o aceptá que no hay señal con esos features. |
| Reportás `accuracy=0.95` en clases desbalanceadas (95/5) | El modelo predice siempre la mayoritaria. **Fix**: mirá `precision`, `recall`, `f1` por clase o `balanced_accuracy_score`. |
| Tuneás `alpha` mirando el test set | Data snooping. El test ya no es test. **Fix**: usá `cross_val_score` sobre el train, dejá el test intocado hasta el final. |
| `Ridge` no cambia nada vs. `LinearRegression` | No escalaste los features. Ridge penaliza la norma → features con escalas distintas la rompen. **Fix**: `StandardScaler` antes de `Ridge`/`Lasso`. |

## ❓ Preguntas frecuentes

**❓ ¿Más datos o modelo más complejo?**

Depende del diagnóstico: más datos ayuda contra el overfitting, no contra el underfitting. Banko & Brill (2001) mostraron que algoritmos mediocres con mucho dato superan a algoritmos sofisticados con poco. Ese resultado viene de una tarea de lenguaje con corpus enormes; no lo tomes como regla general.

**❓ ¿`Ridge` o `Lasso`?**

**`Ridge`** (L2) si querés conservar todos los features y solo bajarles la magnitud. **`Lasso`** (L1) si querés selección automática — fuerza coeficientes a 0 exactos. `ElasticNet` mezcla las dos.

**❓ ¿Cómo sé si tengo "datos insuficientes"?**

Plotea la learning curve. Si `val_score` sigue subiendo cuando agregás más train → te faltan datos. Si ya hizo plateau → el cuello de botella es otro (modelo, features, ruido).

**❓ ¿El test set se puede usar más de una vez?**

**No** para tomar decisiones. Sí al final, para reportar performance. Si tunear hiperparámetros y elegir features mirando el test, ese número deja de ser un estimador honesto. Para tuning usá CV sobre el train o un validation set aparte.

**❓ ¿Overfitting siempre es malo?**

Casi siempre. La excepción rara: cuando deploy y train son el **mismo** universo cerrado (overfitting a una tabla fija que nunca crece). En ML real, donde llegan datos nuevos, overfitting = modelo frágil que falla en producción.

## 🔗 Referencias

- Géron, **cap. 1** § "Main challenges of machine learning" y § "Testing and validating".
- [sklearn — Validation curves](https://scikit-learn.org/1.8/modules/learning_curve.html)
- [sklearn — Underfitting vs. overfitting](https://scikit-learn.org/1.8/auto_examples/model_selection/plot_underfitting_overfitting.html)
- Banko & Brill (2001), *Scaling to very very large corpora for natural language disambiguation*.
- Halevy, Norvig & Pereira (2009), *The Unreasonable Effectiveness of Data*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-051-desafios-del-ml-overfitting-underfitting-datos-insuficientes-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-051-desafios-del-ml-overfitting-underfitting-datos-insuficientes-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 052 — Testing, validación, hyperparameter tuning, no free lunch theorem](../052-testing-validacion-hyperparameter-tuning-no-free-lunch-theorem/README.md)
