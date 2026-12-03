# Clase 192 — Bayes intro: priors, posterior, MCMC con PyMC

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: McElreath, *Statistical Rethinking* (2ª ed.) + Gelman et al., *Bayesian Data Analysis* (3ª ed.) + Martin, *Bayesian Modeling and Computation in Python*. ⏱️ Duración estimada: **95 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Entender la **lógica bayesiana** —prior + likelihood → posterior vía teorema de Bayes— y construir un modelo simple end-to-end con **PyMC v5** (regresión bayesiana sobre datos reales), interpretar el posterior con **ArviZ** (trace plots, posterior intervals, posterior predictive checks), y conocer el stack moderno: **PyMC v5** (post-Theano, sobre PyTensor), **NumPyro** (sobre JAX, GPU-friendly) y **ArviZ** (visualización + diagnóstico backend-agnóstico).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Escribir `posterior ∝ likelihood × prior` y aplicarlo a un caso conjugado (Beta-Binomial para una tasa de conversión).
- Construir un modelo lineal bayesiano con `pymc.Model() as m: ...` y muestrearlo con `pm.sample()` (NUTS).
- Inspeccionar trace con `arviz.plot_trace`, diagnosticar convergencia (`r_hat ≤ 1.01`, `ess_bulk ≥ 400`).
- Interpretar **HDI (Highest Density Interval)** como reemplazo del IC clásico — con interpretación directa de probabilidad.
- Hacer **posterior predictive check** (`pm.sample_posterior_predictive`) y entender por qué es la validación bayesiana fundamental.
- Conocer **NumPyro** y cuándo elegirlo sobre PyMC (modelos grandes, GPU/JAX, optimización stocástica via SVI).

## 🗺️ Temas

- Teorema de Bayes: `P(θ|D) = P(D|θ)·P(θ) / P(D)`.
- Conjugados: Beta–Binomial, Gamma–Poisson, Normal–Normal (intuición sin MCMC).
- MCMC: idea — muestrear de una distribución sin computarla analíticamente. NUTS (No U-Turn Sampler).
- HDI vs IC frecuentista: el HDI es interpretado directamente como `P(θ ∈ HDI | datos) = 0.94`.
- Posterior predictive: la distribución de datos *futuros* simulados desde el posterior. Test de modelo.
- Priors: no informativos (Uniform, HalfNormal con scale grande), débilmente informativos (recomendado), informativos (cuando hay expertise).
- **Complemento moderno**: PyMC v5 (PyTensor backend, ya estable post-Theano), NumPyro (JAX, GPU), ArviZ (diagnóstico estándar).


## 📌 Versión profundizada — 2026

El tema moderno que vivía como complemento dentro de esta clase ahora tiene clase propia dedicada con patrón completo, ejercicios y homework:

- 👉 [Clase 193 — Stack bayesiano moderno: PyMC v5, NumPyro, ArviZ](../193-pymc-v5-numpyro-arviz-stack-bayesiano/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Prior | Lo que creés del parámetro antes de ver los datos. |
| Likelihood | Qué tan probables son los datos para cada valor del parámetro. |
| Posterior | Lo que creés después de combinar ambas cosas. |
| MCMC | Método que produce muestras del posterior caminando por él. |
| HDI | El intervalo más corto que contiene cierta probabilidad (si hay un solo pico). |
| R-hat | Compara cadenas; cerca de 1 indica que no se ven diferencias. |
| Posterior predictive | Distribución de datos nuevos según el modelo ya actualizado. |

**Recorrido de la lección:** el problema → Bayes a mano → solución exacta → MCMC → diagnóstico → PyMC → práctica.

### 1. El problema

De 100 visitas, 8 compraron. ¿La tasa real es 8 %? Podría ser 5 % o 12 %. Querés responder «¿qué probabilidad hay de que supere 5 %?», y eso exige una **distribución sobre la tasa**.

La intuición: un detective parte con sospechas, cada pista sube o baja la credibilidad de cada una, y al final reparte su confianza.

### 2. Bayes a mano con dos hipótesis

La tasa solo puede ser 5 % o 10 %, con prior 50 y 50. Observás 10 visitas y 1 compra.

| Tasa | Prior | Likelihood `θ·(1−θ)⁹` | Prior × likelihood | Posterior |
|---|---|---|---|---|
| 0,05 | 0,5 | 0,0315 | 0,0158 | 0,449 |
| 0,10 | 0,5 | 0,0387 | 0,0194 | 0,551 |

El posterior es el producto dividido por la suma de la columna. Un dato escaso mueve poco la creencia.

### 3. El caso con solución exacta: Beta-Binomial

Con un prior `Beta(a, b)` y datos binomiales, el posterior es `Beta(a + éxitos, b + fracasos)`. Con `Beta(1, 1)`, que es uniforme, queda `Beta(9, 93)`.

```python
import numpy as np
from scipy import stats

visitas, conversiones = 100, 8
a, b = 1 + conversiones, 1 + visitas - conversiones     # prior Beta(1, 1)
post = stats.beta(a, b)
print("posterior: Beta", (a, b))
print("media:", round(post.mean(), 4))
print("intervalo 94 % de colas iguales:", np.round(post.ppf([0.03, 0.97]), 4))

colas = np.linspace(0, 0.06, 6001)                      # HDI: el intervalo más corto
anchos = post.ppf(colas + 0.94) - post.ppf(colas)
i = anchos.argmin()
print("HDI 94 %:", np.round(post.ppf([colas[i], colas[i] + 0.94]), 4))
print("P(tasa > 0.05):", round(post.sf(0.05), 3))
```

![Prior uniforme y posterior de la tasa de conversión con su HDI](img/posterior.svg)

La media es 0,0882 y la probabilidad de superar 5 % es 0,934. El HDI de 94 % va de 0,0387 a 0,1409; el intervalo de colas iguales, de 0,0429 a 0,1471. Difieren porque la distribución es asimétrica. Ojo: `ppf(0.03)` y `ppf(0.97)` **no** dan el HDI.

La frase «hay 94 % de probabilidad de que la tasa esté ahí» vale **dado el modelo y el prior**.

### 4. Cuando no hay fórmula: MCMC

En muchos modelos la suma (o integral) del denominador no se puede calcular. **Metropolis** la evita porque solo usa cocientes:

1. Estás en `θ`. Proponés un valor cercano.
2. Si es más probable, vas.
3. Si es menos probable, vas con probabilidad igual al cociente.
4. Anotás dónde quedaste y repetís.

A mano: si el posterior actual vale 0,4 y el propuesto 0,1, aceptás con probabilidad 0,25.

```python
def log_post(theta):
    if not 0 < theta < 1:
        return -np.inf                                  # fuera del soporte
    return conversiones * np.log(theta) + (visitas - conversiones) * np.log1p(-theta)

def metropolis(inicio, paso, n, semilla):
    rng = np.random.default_rng(semilla)
    theta, cadena, aceptados = inicio, np.empty(n), 0
    for i in range(n):
        propuesta = theta + rng.normal(0, paso)
        if np.log(rng.uniform()) < log_post(propuesta) - log_post(theta):
            theta, aceptados = propuesta, aceptados + 1
        cadena[i] = theta
    return cadena, aceptados / n

cadenas = []
for semilla, inicio in enumerate([0.02, 0.2, 0.5, 0.9]):
    cadena, tasa = metropolis(inicio, 0.05, 6000, semilla)
    cadenas.append(cadena[1000:])                       # descartar el calentamiento
    print("inicio", inicio, "aceptación", round(tasa, 2))
cadenas = np.array(cadenas)
print("media MCMC:", round(float(cadenas.mean()), 4))
```

La media de las muestras es 0,0885, muy cerca de la exacta (0,0882). Se descartan los primeros 1000 pasos porque la cadena todavía depende de dónde arrancó.

**NUTS**, el algoritmo que PyMC usa por defecto para parámetros continuos, aplica la misma lógica con propuestas mucho mejores: usa el gradiente para recorrer distancias largas.

### 5. ¿Convergió?

![Primeros pasos de cuatro cadenas que parten de lugares distintos](img/cadenas.svg)

```python
def r_hat(c):
    """Gelman-Rubin con cada cadena partida en dos (versión sin rangos)."""
    mitad = c.shape[1] // 2
    c = np.concatenate([c[:, :mitad], c[:, mitad:2 * mitad]])
    dentro = c.var(axis=1, ddof=1).mean()
    entre = mitad * c.mean(axis=1).var(ddof=1)
    return float(np.sqrt(((mitad - 1) / mitad * dentro + entre / mitad) / dentro))

print("R-hat:", round(r_hat(cadenas), 4))
malas = np.array([metropolis(x, 0.001, 600, k)[0] for k, x in enumerate([0.02, 0.2, 0.5, 0.9])])
print("R-hat con paso diminuto:", round(r_hat(malas), 2))

rng = np.random.default_rng(10)
futuras = rng.binomial(100, rng.choice(cadenas.ravel(), 20_000))   # posterior predictive
print("conversiones en 100 visitas futuras, 94 %:", np.quantile(futuras, [0.03, 0.97]))
```

Con las buenas cadenas, R-hat vale 1,001. Con un paso diminuto da 29,34: cada cadena sigue en su rincón. Un R-hat cercano a 1 **no demuestra** convergencia; solo no encontró señales de problema. Mirá también las trazas y el tamaño efectivo de muestra, porque muestras consecutivas se parecen entre sí. La versión de ArviZ agrega una transformación por rangos.

La última salida es la **posterior predictive**: en 100 visitas futuras, el 94 % central va de 2 a 17 compras. Es más ancha, en proporción, que la incertidumbre sobre la tasa porque suma el azar de las visitas nuevas.

### 6. El mismo modelo en PyMC

No se ejecutó: `pymc` no está instalado.

```text
with pm.Model() as modelo:
    tasa = pm.Beta("tasa", 1, 1)
    pm.Binomial("compras", n=100, p=tasa, observed=8)
    idata = pm.sample(1000, tune=1000, chains=4)
    pm.sample_posterior_predictive(idata, extend_inferencedata=True)
az.summary(idata)
```

### 7. Diagnóstico y cuándo usarlo

1. **¿R-hat mayor que 1,01?** No uses los resultados.
2. **¿Aceptación casi 1 y trazas que avanzan lento?** Paso demasiado chico.
3. **¿Aceptación casi 0 y trazas planas?** Paso demasiado grande.
4. **¿El resultado cambia con otro prior razonable?** Hay pocos datos; informalo.
5. **¿Los datos simulados no se parecen a los reales?** Revisá la likelihood.

Es útil con pocos datos, conocimiento previo o preguntas en términos de probabilidad. Con muchos datos y un modelo simple, el resultado suele parecerse al frecuentista. En la **clase 193** verás qué pasa cuando la geometría del posterior complica el muestreo.

> **Comprobá que entendiste:** ¿por qué Metropolis no necesita el denominador de Bayes?

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Prior `Beta(2, 2)` y 3 éxitos en 10. ¿Cuál es el posterior?
2. El posterior propuesto es el doble del actual (propuesta simétrica). ¿Aceptás?
3. ¿Qué intervalo es más ancho: el de la tasa o el de la proporción en 100 visitas nuevas?
4. Cuatro cadenas se estabilizan en zonas distintas. ¿Promediás?

**Respuestas**

1. `Beta(5, 9)`.
2. Sí, siempre.
3. El predictivo, porque agrega el azar de las observaciones.
4. No: no convergieron y el promedio no representa el posterior.

### Ideas para llevarte

- Posterior es proporcional a prior por likelihood.
- Con conjugados hay fórmula; en general se muestrea.
- Un intervalo de colas iguales no es lo mismo que un HDI.
- Los diagnósticos pueden señalar problemas, no certificar que no existen.
- Predecir datos nuevos incluye dos fuentes de incertidumbre.

## 📖 Definiciones y características

- **Prior** `P(θ)`: creencia sobre el parámetro **antes** de ver los datos.
- **Likelihood** `P(D|θ)`: probabilidad de los datos dado el parámetro (misma que en MLE/frecuentista).
- **Posterior** `P(θ|D)`: creencia sobre el parámetro **después** de los datos. Combina prior + likelihood vía Bayes.
- **MCMC (Markov Chain Monte Carlo)**: técnica de muestreo de distribuciones complejas. NUTS es el algoritmo moderno default (extiende HMC).
- **HDI (Highest Density Interval)**: intervalo de la distribución posterior que contiene la masa de probabilidad especificada Y tiene la mayor densidad. **No confundir con IC** — el HDI **sí** tiene interpretación de probabilidad directa.
- **Posterior predictive distribution**: `P(ỹ | D) = ∫ P(ỹ|θ) · P(θ|D) dθ`. Distribución de datos *nuevos* integrando sobre la incertidumbre del parámetro.
- **`r_hat`**: Gelman-Rubin convergence diagnostic. Compara varianza intra-cadena vs entre-cadenas.
- **ESS (effective sample size)**: número de muestras independientes equivalentes. MCMC produce muestras correlacionadas, así que ESS < N total.
- **Conjugate prior**: prior cuya combinación con un likelihood específico da posterior de la misma familia. Beta-Binomial, Gamma-Poisson, Normal-Normal.
- **SVI (Stochastic Variational Inference)**: aproxima el posterior con una familia paramétrica más simple (ej.: Normal) optimizando ELBO. Muchísimo más rápido que MCMC; menos exacto.

## 📂 Dataset / recursos

- `tips` (regresión bayesiana).
- Tasa de conversión sintética (Beta-Binomial conjugado).
- McElreath's `Howell1` (estatura vs peso) — el ejemplo canónico del libro.
- Librerías: `pymc` (≥ 5), `arviz`, `numpyro`, `seaborn`, `matplotlib`.

## 🧪 Ejercicios

1. **Conjugado a mano**: 100 visitas, 8 conversiones. Prior Beta(1,1). Posterior = Beta(9, 93). Graficá prior y posterior; calculá con `scipy.stats.beta.ppf` el intervalo de colas iguales de 94 % y el HDI (el más corto).
2. **Regresión bayesiana**: ajustá el modelo PyMC del ejemplo sobre `tips`. Reportá `summary` y `plot_trace`. Verificá `r_hat ≤ 1.01`.
3. **Comparación**: compará los coeficientes bayesianos (mean del posterior) con OLS de `statsmodels` sobre el mismo dataset. Con priors débiles, deberían ser casi idénticos.
4. **Posterior predictive check**: ejecutá `sample_posterior_predictive` y `az.plot_ppc`. Discutí si el modelo captura la asimetría de tips (probablemente no — sugerir cambiar a likelihood Gamma o lognormal).
5. **NumPyro**: traducí el modelo a NumPyro, ajustá, convertí con `az.from_numpyro` y verificá que los resultados son equivalentes. Comparar tiempo de ejecución.

## 📝 Homework verificable

Modelo bayesiano jerárquico simple sobre `tips`:

1. Modelar la propina como `tip ~ Normal(α_día + β·total_bill, σ)` donde `α_día` varía por día (efecto aleatorio jerárquico): `α_día ~ Normal(μ_α, σ_α)`.
2. Ajustar con PyMC v5, 4 cadenas, 2 000 muestras.
3. Diagnosticar: `r_hat`, `ess_bulk`, trace plots, divergencias.
4. Reportar HDI 94 % de `β` (efecto del bill sobre tip) y de los 4 `α_día`.
5. Conclusión en 4 líneas: ¿qué día tiene mayor intercepto? ¿Cuán incierto es `β`?

**Criterio de aceptación**: el modelo converge (`r_hat ≤ 1.01` para todos los parámetros), `β` HDI no incluye 0 (efecto positivo claro del bill sobre tip), y la conclusión menciona la jerarquía como ventaja sobre 4 regresiones separadas.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `r_hat = 1.3` y reporto el resultado igual | No convergió. **Fix**: más `tune`, `target_accept=0.95`, re-parametrizar (centered → non-centered), o mejor prior. |
| Prior `Uniform(-10⁶, 10⁶)` "para ser objetivo" | Priors muy planos hacen MCMC inestable y no son realmente "no informativos" en escalas no lineales. **Fix**: priors débilmente informativos (Normal con sigma grande pero finito). |
| Interpreto el HDI como "intervalo de predicción" | El HDI es del parámetro, no de futuras observaciones. **Fix**: para predicción, usar posterior predictive. |
| MCMC se queda atascado con `divergences > 100` | Posterior con geometría difícil (embudos). **Fix**: non-centered parameterization, `target_accept=0.99`. |
| Comparar modelos por DIC | DIC tiene problemas conocidos. **Fix**: usar **LOO-CV** (`az.loo`) o WAIC (`az.waic`) — mejores criterios bayesianos. |

## ❓ Preguntas frecuentes

**❓ ¿Bayes o frecuentista?**

No son enemigos — son herramientas distintas. Bayes brilla con n chico, modelos jerárquicos, interpretación directa de probabilidades. Frecuentista brilla con datasets enormes y modelos simples. Industria moderna: **ambos**, eligiendo por problema.

**❓ ¿Cuánto tarda MCMC?**

Para regresión lineal con 1 000 obs y 3 parámetros: segundos en PyMC v5. Para modelos jerárquicos con 100 grupos: 1-10 min. Para modelos con miles de parámetros: minutos a horas. NumPyro/JAX puede acelerar 10-50×.

**❓ ¿Qué pasa si elijo un prior "malo"?**

Con datos abundantes, el likelihood domina y el posterior es casi insensible al prior. Con datos escasos, el prior importa — y eso es **bueno**, refleja la realidad de que con n=10 no se puede aprender nada sin asumir algo. Hacé **prior predictive check** (`pm.sample_prior_predictive`) para verificar que los priors no generan datos absurdos.

**❓ ¿Variational inference (VI) o MCMC?**

MCMC es **más exacto** asintóticamente; VI es **mucho más rápido**. Para producción con modelos grandes, VI (en NumPyro o Pyro) es la opción. Para inferencia rigurosa, MCMC.

**❓ ¿Cuál es la diferencia con regresión lineal "normal"?**

OLS te da `β̂` puntual + IC frecuentista. Bayes te da **distribución completa de `β`**, lo cual permite responder preguntas como `P(β > 0.5 | datos)`, `P(β ∈ [0.3, 0.7])` directamente — sin pirueta interpretativa.

## 🔗 Referencias

- McElreath, R. (2020), *Statistical Rethinking* (2ª ed.), CRC Press — el mejor libro para empezar.
- Gelman et al. (2013), *Bayesian Data Analysis* (3ª ed.) — la referencia técnica completa.
- Martin, O. (2024), *Bayesian Modeling and Computation in Python* — Python-first, con PyMC v5.
- [PyMC v5 docs](https://www.pymc.io/) — sección *Introductory Overview*.
- [NumPyro docs](https://num.pyro.ai/) — JAX-based.
- [ArviZ docs](https://arviz-devs.github.io/arviz/) — diagnóstico backend-agnóstico.
- Hoffman & Gelman (2014), *The No-U-Turn Sampler*, JMLR — paper de NUTS.

## ➡️ Siguiente clase

[Clase 193 — Stack bayesiano moderno: PyMC v5, NumPyro, ArviZ](../193-pymc-v5-numpyro-arviz-stack-bayesiano/README.md)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-192-bayes-intro-priors-posterior-mcmc-con-pymc-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-192-bayes-intro-priors-posterior-mcmc-con-pymc-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.
