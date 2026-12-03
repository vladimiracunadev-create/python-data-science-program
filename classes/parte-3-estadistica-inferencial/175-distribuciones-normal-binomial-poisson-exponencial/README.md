# Clase 175 — Distribuciones: normal, binomial, Poisson, exponencial

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: ISLP, **cap. 2** + Bruce & Bruce, **cap. 2** *Data and Sampling Distributions*. ⏱️ Duración estimada: **70 min**.

> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Reconocer las cuatro distribuciones de probabilidad que aparecen en el 90 % de los problemas reales de data science —**normal, binomial, Poisson, exponencial**— sabiendo qué fenómeno modela cada una, cuáles son sus parámetros, cómo simularlas con `scipy.stats` / `numpy.random`, y cómo verificar empíricamente si los datos *realmente* siguen esa distribución antes de aplicar un test que la asuma.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Identificar la distribución apropiada para un fenómeno descrito en lenguaje natural (conteos raros → Poisson, éxitos/fracasos → binomial, tiempos entre eventos → exponencial, sumas/promedios → normal por TCL).
- Calcular media, varianza y cuantiles teóricos con `scipy.stats.{norm, binom, poisson, expon}` (`.mean()`, `.var()`, `.ppf()`, `.pdf()`/`.pmf()`).
- Simular muestras con `rng = np.random.default_rng(seed)` y comparar histograma vs PDF/PMF teórica.
- Aplicar un **Q-Q plot** (`scipy.stats.probplot`) y un **Kolmogorov-Smirnov** (`scipy.stats.kstest`) para validar normalidad.
- Reconocer cuándo el **Teorema Central del Límite** justifica usar normal aunque los datos crudos no lo sean.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Distribución normal `N(μ, σ²)` | Base de t-test, ANOVA, intervalos de confianza clásicos. |
| 2 | Distribución binomial `Bin(n, p)` | Conversiones A/B, click-through rate, proporciones. |
| 3 | Distribución de Poisson `Poi(λ)` | Eventos raros por unidad de tiempo/área (fraudes/día, llamados/hora). |
| 4 | Distribución exponencial `Exp(λ)` | Tiempos entre eventos Poisson (churn, time-to-failure). |
| 5 | Teorema Central del Límite (TCL) | Por qué la normal aparece *aunque los datos no sean normales*. |
| 6 | Verificación empírica: Q-Q plot + KS test | Antes de asumir, mirá. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Variable aleatoria | Un número cuyo valor depende del azar, como los llamados de la próxima hora. |
| Parámetro | El número que fija la forma de una distribución (`μ`, `σ`, `n`, `p`, `λ`). |
| PMF / PDF | Probabilidad de cada valor (discreta) o densidad (continua). |
| CDF | Probabilidad de obtener un valor menor o igual que `x`. |
| Media muestral | El promedio de las observaciones que juntaste. |

**Recorrido de la lección:** el problema → qué fenómeno genera cada distribución → cuentas a mano → código → TCL → verificación → práctica.

### 1. El problema

Tenés datos y querés responder "¿qué tan raro es esto?". Con 3 compras en 10 visitas, o 7 fraudes en un día, contar casos pasados no alcanza: algunos resultados casi no aparecen en la historia. Una distribución es un modelo que asigna probabilidades a todos los resultados posibles, incluso los que todavía no viste.

### 2. La intuición

Pensá en cada distribución como la receta de una máquina que genera números:

- **Binomial:** tirás una moneda cargada `n` veces y contás los éxitos.
- **Poisson:** mirás una ventanilla durante una hora y contás cuántas personas llegan.
- **Exponencial:** en la misma ventanilla, cronometrás cuánto pasa entre una persona y la siguiente.
- **Normal:** sumás muchos empujones chicos e independientes, ninguno dominante.

Elegir bien consiste en preguntarse **cómo se generó** el dato, no en mirar cuál curva se parece más.

### 3. Cuentas a mano

**Binomial** con `n = 10` visitas y `p = 0.2` de compra. La probabilidad de exactamente 3 compras es:

1. Maneras de elegir cuáles 3 visitas compran: `C(10, 3) = 120`.
2. Probabilidad de una secuencia concreta: `0.2³ · 0.8⁷ = 0.008 · 0.2097 = 0.001678`.
3. Producto: `120 · 0.001678 = 0.201`.

**Poisson** con `λ = 2` llamados por hora: `P(0) = e⁻² = 0.135`.

**Exponencial** del mismo proceso: la tasa es 2 por hora, así que la espera media es 0.5 horas. Esperar más de una hora es `e^(−2·1) = 0.135`. Es el mismo número, y no por casualidad: "esperar más de una hora" y "cero llamados en esa hora" son el mismo suceso.

![PMF de la binomial con n igual a 10 y p igual a 0,2, y PMF de Poisson con lambda igual a 2](img/pmf-binomial-poisson.svg)

Las dos distribuciones se parecen porque ambas tienen media `np = λ = 2`, pero la binomial no puede pasar de 10 y la Poisson no tiene tope.

### 4. El mismo ejemplo en código

`scipy.stats` define cada distribución como un objeto con métodos comunes. Ojo con la exponencial: pide `scale = 1/λ`, no `λ`.

```python
import numpy as np
from scipy import stats

compras = stats.binom(n=10, p=0.2)
print(round(compras.pmf(3), 3), round(compras.cdf(3), 3))   # exacto 3 / hasta 3

llamados = stats.poisson(mu=2)
espera = stats.expon(scale=1 / 2)                           # scale = 1 / tasa
print(round(llamados.pmf(0), 3), round(espera.sf(1), 3))    # sf = 1 - cdf

# Muchos ensayos y p chica: la binomial se acerca a Poisson
print(round(stats.binom.pmf(2, 1000, 0.002), 4), round(llamados.pmf(2), 4))
```

La normal concentra 68.3 %, 95.4 % y 99.7 % de la probabilidad a menos de 1, 2 y 3 desvíos de la media.

### 5. El Teorema Central del Límite

Partimos de esperas exponenciales, muy asimétricas, y promediamos de a `n`. La asimetría (*skew*) mide cuánto más larga es una cola que la otra; en la normal es 0.

```python
rng = np.random.default_rng(42)
for n in [1, 5, 30, 100]:
    medias = rng.exponential(1, size=(20_000, n)).mean(axis=1)
    print(n, round(medias.mean(), 2), round(medias.std(), 3), round(stats.skew(medias), 2))
```

| `n` | Media | Desvío (`≈ 1/√n`) | Asimetría |
|---|---|---|---|
| 1 | 1.00 | 1.001 | 2.02 |
| 5 | 1.00 | 0.452 | 0.89 |
| 30 | 1.00 | 0.183 | 0.36 |
| 100 | 1.00 | 0.100 | 0.20 |

![Histogramas de promedios de muestras exponenciales de tamaño 1, 5, 30 y 100](img/tcl.svg)

Lo que se acerca a la normal es la **distribución de los promedios**, no los datos. Y con `n = 30` todavía queda asimetría: la regla de 30 es una orientación.

### 6. Verificar antes de asumir

```python
rng = np.random.default_rng(7)
limpio = rng.poisson(4.2, size=10_000)
mezcla = np.r_[limpio, rng.poisson(20, size=500)]      # otra población escondida

for nombre, x in [("limpio", limpio), ("mezcla", mezcla)]:
    print(nombre, round(x.mean(), 2), round(x.var(ddof=1) / x.mean(), 2))
```

En el conteo limpio el cociente varianza/media es 0.98; con apenas un 5 % de otra población salta a 3.23. Eso es sobredispersión, y un modelo Poisson subestimaría los días extremos.

Para variables continuas, mirá primero un Q-Q plot. El test KS supone que los parámetros de la distribución se fijaron **sin mirar los datos**: si los estimás con la misma muestra, su p-value sale demasiado alto. Para normalidad usá `stats.shapiro` o `statsmodels.stats.diagnostic.lilliefors`.

### 7. Diagnóstico y qué sigue

1. **¿La varianza es mucho mayor que la media en un conteo?** Probá binomial negativa.
2. **¿El Q-Q plot se curva en una cola?** La variable es asimétrica; probá en logaritmo.
3. **¿La tasa cambia con la hora o el desgaste?** Poisson y exponencial con `λ` fija no aplican.
4. **¿Los datos están correlacionados en el tiempo o agrupados?** Falla la independencia que suponen estas fórmulas.

En la **clase 176** usamos la distribución de la media para decidir si una diferencia es compatible con el azar.

### Practicá antes de los ejercicios

1. ¿Qué distribución usarías para "cuántos de 50 correos se abren"?
2. Si llegan 6 pedidos por hora, ¿cuál es la espera media entre pedidos?
3. ¿Qué pasa con el desvío de la media si multiplicás `n` por 4?
4. Un conteo tiene media 3 y varianza 12. ¿Es Poisson plausible?

**Respuestas**

1. Binomial con `n = 50`, si los correos son independientes y comparten `p`.
2. `1/6` de hora, es decir 10 minutos.
3. Se divide por 2, porque es `σ/√n`.
4. No: el cociente es 4, hay sobredispersión.

### Ideas para llevarte

- Elegí la distribución por el mecanismo que genera el dato.
- Poisson cuenta eventos y la exponencial mide la espera entre ellos.
- El TCL habla de promedios y necesita varianza finita.
- Comparar varianza con media es un diagnóstico barato y útil.

## 📖 Definiciones y características

- **PDF (Probability Density Function)**: para variables continuas. `f(x)` no es probabilidad; la probabilidad es `∫ f(x) dx` sobre un intervalo. `f(x)` puede ser > 1.
- **PMF (Probability Mass Function)**: para variables discretas. `P(X = k)` directo. Siempre en `[0, 1]`.
- **CDF (Cumulative Distribution Function)** `F(x) = P(X ≤ x)`: en scipy `.cdf()`. Su inversa es `.ppf()` (quantile function), útil para construir intervalos.
- **Normal `N(μ, σ²)`**: simétrica, soporte en `ℝ`. Regla 68-95-99.7 (1σ, 2σ, 3σ). La suma de normales independientes vuelve a ser normal (propiedad que comparten otras familias, como Poisson).
- **Binomial `Bin(n, p)`**: suma de `n` ensayos Bernoulli independientes con éxito `p`. `E[X]=np`, `Var[X]=np(1-p)`. Para `n` grande y `p` no extrema, ≈ `N(np, np(1-p))` — esto es lo que justifica los z-tests de proporciones.
- **Poisson `Poi(λ)`**: conteo de eventos raros independientes en un intervalo fijo. `E[X]=Var[X]=λ` (¡equidispersión!). Si tus datos tienen `Var/Mean ≫ 1`, hay **sobre-dispersión** y Poisson no aplica — considerar binomial negativa.
- **Exponencial `Exp(λ)`**: tiempo entre eventos Poisson. Memoryless: `P(X > s+t | X > s) = P(X > t)`. Por eso modela mal cosas con desgaste (un motor de 10 años no falla igual que uno nuevo).
- **TCL**: si `X_1, …, X_n` son i.i.d. con media `μ` y varianza finita `σ²`, entonces `(X̄ - μ) / (σ/√n) → N(0, 1)` cuando `n → ∞`. Regla práctica: `n ≥ 30` alcanza, salvo distribuciones muy asimétricas.
- **Q-Q plot**: scatter de cuantiles muestrales vs cuantiles teóricos. Si los puntos caen sobre la diagonal, los datos siguen la distribución.

## 📂 Dataset / recursos

- **Conteo de llamados a un call center por hora** (sintético): `rng.poisson(lam=4.2, size=10_000)` → Poisson.
- **Datos reales**: `seaborn.load_dataset('tips')` para chequear normalidad de `total_bill` (no es normal, asimétrico positivo — buen contraejemplo).
- Librerías: `numpy`, `scipy.stats`, `matplotlib`, `seaborn`.

## 🧪 Ejercicios

1. **Simulación y PDF/PMF**: con `rng = np.random.default_rng(42)`, generá 10 000 muestras de cada una de las 4 distribuciones con parámetros razonables. Para cada una: histograma con `density=True` superpuesto con la PDF/PMF teórica de `scipy.stats`.
2. **Cuantiles**: calculá `scipy.stats.norm(loc=100, scale=15).ppf([0.025, 0.5, 0.975])` (IQ test → intervalo que contiene el 95 % de la población; no es un intervalo de confianza) y verificá que el 2.5 % y 97.5 % muestrales de una simulación con `n=100_000` se acerquen.
3. **TCL en acción**: tomá `Exp(λ=1)` (claramente no normal). Generá 5 000 promedios de tamaños `n ∈ {1, 5, 30, 100}` y graficá los 4 histogramas lado a lado. Verificá cómo se va volviendo simétrico y campaniforme.
4. **Q-Q plot**: `scipy.stats.probplot(tips.total_bill, dist='norm', plot=plt)`. Anotá qué muestra el extremo derecho (asimetría positiva → cola larga arriba de la diagonal).
5. **¿Poisson o no?**: con los conteos por hora del dataset sintético, calculá `mean()` y `var()`. Si `var/mean ∈ [0.8, 1.2]`, equidispersión → Poisson plausible. Probá con `lam=4.2` (deberías ver ratio ≈ 1) y con datos contaminados (mezclá con `rng.poisson(20, size=200)` para ver overdispersión).

## 📝 Homework verificable

Notebook que:

1. Carga `tips.total_bill` de seaborn.
2. Genera un Q-Q plot contra `'norm'` y otro contra `'lognorm'`.
3. Aplica `scipy.stats.kstest` contra ambas (estandarizando los datos).
4. Concluye por escrito qué distribución modela mejor `total_bill` y por qué (≤ 3 líneas).

**Criterio de aceptación**: el p-value del KS contra lognormal debe ser **mayor** que contra normal, y la conclusión debe mencionar que `total_bill` está acotado por abajo en 0 y tiene cola derecha — incompatible con normal.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `kstest` da `p=0.0` aunque los datos "se ven normales" | Probablemente no estandarizaste. KS contra `'norm'` por default usa `N(0,1)`. **Fix**: `kstest((x - x.mean())/x.std(ddof=1), 'norm')` — o mejor, usar Shapiro-Wilk (`scipy.stats.shapiro`), porque si `μ` y `σ` se estiman con la misma muestra el p-value del KS sale demasiado alto. |
| Histograma no coincide con la PDF teórica | Olvidaste `density=True` en `plt.hist`. Sin eso, el eje y son frecuencias, no densidad. |
| Aplico Poisson y la varianza es mucho mayor que la media | Sobre-dispersión: hay heterogeneidad oculta (mezcla de poblaciones, exceso de ceros). **Fix**: binomial negativa (`scipy.stats.nbinom`) o un GLM con `statsmodels`. |
| `np.random.seed(42)` no me da resultados reproducibles | Sí reproduce, pero usa un estado global (API *legacy*) que cualquier otra parte del código puede alterar. **Fix**: `rng = np.random.default_rng(42)` y usar `rng.normal(...)`, `rng.binomial(...)`. |
| Asumo normalidad con `n=8` porque "el TCL lo garantiza" | El TCL es asintótico. Con `n` chico y distribución asimétrica, la media muestral sigue siendo no-normal. **Fix**: bootstrap (Clase 183) o test no paramétrico (Clase 180). |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo uso `scipy.stats.norm(loc, scale)` vs `np.random.normal(mu, sigma)`?**

Para **simular** muestras: ambos funcionan, pero `rng = np.random.default_rng(seed); rng.normal(...)` es el patrón moderno reproducible. Para **calcular PDF, CDF, cuantiles**: `scipy.stats.norm`, que es un objeto distribución con todos los métodos.

**❓ ¿Poisson y binomial con `n` grande y `p` chica se parecen?**

Sí: si `n → ∞` y `p → 0` con `np = λ` constante, `Bin(n, p) → Poi(λ)`. Por eso "1 cada 1000" se modela igual con cualquiera de las dos. En la práctica, si `n ≥ 100` y `p ≤ 0.05`, son intercambiables.

**❓ ¿La distribución t-Student es lo mismo que la normal?**

No, pero converge. `t(ν)` con `ν → ∞` tiende a `N(0,1)`. Para `ν ≥ 30` son visualmente idénticas. La diferencia importa en muestras chicas (la t tiene colas más pesadas, lo que produce intervalos de confianza más anchos — correcto cuando estimás σ).

**❓ ¿Mis datos tienen que ser normales para hacer un t-test?**

No exactamente. Lo que tiene que ser ≈ normal es la **distribución muestral de la media**, y por TCL eso pasa con `n ≥ 30` aunque los datos crudos no lo sean. Si `n < 30` y los datos están sesgados, usá bootstrap (Clase 183) o Mann-Whitney (Clase 180).

**❓ ¿Por qué exponencial es "sin memoria"?**

Porque `P(X > s + t | X > s) = P(X > t)`. Aplicado a un servidor que lleva 3 h sin caer: la probabilidad de aguantar otra hora es la misma que la de aguantar una hora desde 0. Para sistemas con desgaste (motores, humanos), usá Weibull o Gamma.

## 🔗 Referencias

- ISLP (James et al.), **cap. 2** — *Statistical Learning*, sección sobre distribuciones.
- Bruce, P. & Bruce, A. *Practical Statistics for Data Scientists* (2ª ed., O'Reilly), **cap. 2** *Data and Sampling Distributions*.
- [scipy.stats reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html) — objetos `norm`, `binom`, `poisson`, `expon`.
- [`numpy.random.Generator`](https://numpy.org/doc/2.4/reference/random/generator.html) — API moderna recomendada desde NumPy 1.17.
- 3Blue1Brown — *Why π appears in the normal distribution* (intuición visual del TCL).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-175-distribuciones-normal-binomial-poisson-exponencial-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-175-distribuciones-normal-binomial-poisson-exponencial-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 176 — Test t (una muestra, dos muestras, pareado)](../176-test-t-una-muestra-dos-muestras-pareado/README.md)
