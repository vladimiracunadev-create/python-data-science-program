# Clase 193 — Stack bayesiano moderno: PyMC v5, NumPyro, ArviZ

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: [PyMC v5 docs](https://www.pymc.io/) + [NumPyro docs](https://num.pyro.ai/) + [ArviZ docs](https://arviz-devs.github.io/arviz/). ⏱️ Duración estimada: **90 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Aprender el **stack bayesiano moderno post-Theano** —**PyMC v5** (PyTensor), **NumPyro** (JAX), **ArviZ** (visualización backend-agnóstica)— a nivel de poder construir modelos jerárquicos serios, diagnosticar convergencia (`r_hat`, `ess_bulk`, divergences), comparar modelos con **LOO-CV** y **WAIC**, y elegir backend según escala.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Construir modelo jerárquico no-centered en PyMC v5.
- Diagnosticar: `r_hat ≤ 1.01`, `ess_bulk ≥ 400`, divergences = 0.
- Aplicar **non-centered parameterization** para evitar funnel posteriors.
- Comparar modelos con `az.compare({"m1": idata1, "m2": idata2})`.
- Migrar modelo de PyMC a NumPyro y medir si hay speedup en tu caso.
- Aplicar **SVI** (Stochastic Variational Inference) en NumPyro como alternativa rápida a MCMC.

## 🗺️ Temas

- PyMC v5: PyTensor backend, sintaxis estable.
- NumPyro: JAX backend, JIT + autograd + GPU/TPU.
- Centered vs non-centered parametrization.
- Posterior predictive check con ArviZ.
- LOO-CV y WAIC para comparación.
- SVI con `AutoNormal` / `AutoMultivariateNormal`.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Modelo jerárquico | Los parámetros de cada grupo salen de una distribución común. |
| Embudo | Posterior que es ancho en una zona y muy estrecho en otra. |
| HMC / NUTS | Muestreadores que usan el gradiente para moverse lejos. |
| Divergencia | La simulación del recorrido se rompió numéricamente. |
| No centrada | Escribir el parámetro como media más escala por un ruido estándar. |
| WAIC / LOO | Estimaciones de qué tan bien predice el modelo datos nuevos. |
| VI | Aproximar el posterior con una distribución simple, optimizando. |

**Recorrido de la lección:** el problema → reparametrizar → embudo → comparar modelos → aproximación variacional → librerías → práctica.

### 1. El problema

Tenés propinas de cuatro días, y alguno tiene pocos datos. Estimar cada día por separado es ruidoso; juntar todo ignora las diferencias. Un modelo jerárquico queda en el medio: `α_día ~ Normal(μ, τ)`. Si `τ` es chico, los días se parecen y comparten mucha información.

El precio es geométrico: cuando `τ` es muy chico, todos los `α` tienen que estar pegados a `μ`; cuando es grande, pueden dispersarse. La distribución toma forma de embudo, y un mismo tamaño de paso no sirve para la boca y para el cuello.

### 2. Reparametrizar a mano

En vez de muestrear `α` directamente, se muestrea un ruido `z ~ N(0, 1)` y se calcula `α = μ + τ·z`.

Con `μ = 10`, `τ = 2` y `z = 1,5`: `α = 13`. Si `τ` baja a 0,1 con el mismo `z`, `α = 10,15`. El modelo es **el mismo**; cambian las coordenadas en las que camina el muestreador. A priori, `z` no depende de `τ`.

### 3. Ver el embudo

Implementamos HMC con NumPy sobre un caso mínimo, sin datos: `log_tau ~ Normal(0, 1,5)` y `a ~ Normal(0, tau)`. Como conocemos la respuesta, podemos medir cuánto se equivoca cada parametrización.

```python
import numpy as np

# Embudo: log_tau ~ N(0, 1.5) y a ~ N(0, tau)
def logp_centrada(q):
    lt, a = q
    return -lt**2 / 4.5 - lt - a**2 * np.exp(-2 * lt) / 2

def grad_centrada(q):
    lt, a = q
    r = a**2 * np.exp(-2 * lt)
    return np.array([-lt / 2.25 - 1 + r, -a * np.exp(-2 * lt)])

def logp_no_centrada(q):                       # q = (log_tau, z), con a = tau * z
    return -q[0]**2 / 4.5 - q[1]**2 / 2

def grad_no_centrada(q):
    return np.array([-q[0] / 2.25, -q[1]])

def hmc(logp, grad, n=3000, eps=0.2, pasos=15, semilla=0):
    rng = np.random.default_rng(semilla)
    q, muestras, divergencias = np.array([0.0, 0.5]), np.empty((n, 2)), 0
    for i in range(n):
        p = rng.normal(size=2)
        qn, pn = q.copy(), p + eps / 2 * grad(q)          # leapfrog
        for k in range(pasos):
            qn = qn + eps * pn
            pn = pn + (eps if k < pasos - 1 else eps / 2) * grad(qn)
            if not np.isfinite(qn).all() or abs(qn[0]) > 30:
                break
        with np.errstate(all="ignore"):
            error = (logp(q) - p @ p / 2) - (logp(qn) - pn @ pn / 2)
        if not np.isfinite(error) or error > 50:          # la energía explotó
            divergencias += 1
        elif np.log(rng.uniform()) < -error:
            q = qn
        muestras[i] = q
    return muestras, divergencias
```

HMC lanza la posición con una velocidad al azar y simula su trayectoria en pasos (*leapfrog*). La energía debería conservarse; si el error se dispara, se cuenta una divergencia. El umbral de 50 es una elección de este ejemplo.

```python
cen, div_c = hmc(logp_centrada, grad_centrada)
noc, div_n = hmc(logp_no_centrada, grad_no_centrada)
for nombre, m, d in [("centrada", cen, div_c), ("no centrada", noc, div_n)]:
    lt = m[:, 0]
    print(nombre, "| divergencias:", d, "| media:", round(float(lt.mean()), 2),
          "| desvío:", round(float(lt.std()), 2), "| P(log_tau < -2):", round(float((lt < -2).mean()), 3))
print("teórico | media: 0 | desvío: 1.5 | P(log_tau < -2): 0.091")
```

![Muestras del embudo con parametrización centrada y no centrada](img/embudo.svg)

La centrada tiene 208 divergencias en 3000 iteraciones y visita la zona `log_tau < −2` solo en 0,046 de las muestras, cuando lo teórico es 0,091. La no centrada tiene 0 y da 0,09. La zona difícil queda **sub-muestreada**, y por eso las divergencias no son un aviso cosmético.

Con muchos datos por grupo la situación puede invertirse y la centrada muestrear mejor. Probá y diagnosticá.

### 4. Comparar modelos por lo que predicen

**WAIC** toma la densidad predictiva de cada dato y le resta una penalización: cuánto varía su log-likelihood entre muestras del posterior. El resultado (`elpd`) es mejor cuanto más alto. **LOO** persigue lo mismo dejando un dato afuera, con una aproximación eficiente.

```python
from scipy import stats
from scipy.special import logsumexp

rng = np.random.default_rng(3)
x = rng.uniform(-2, 2, 60)
y = 1 + 0.8 * x + rng.normal(0, 1, 60)

def waic(X, S=4000):
    """Regresión con sigma = 1 conocida y prior plano: posterior exacta."""
    cov = np.linalg.inv(X.T @ X)
    betas = rng.multivariate_normal(cov @ X.T @ y, cov, S)
    ll = stats.norm.logpdf(y, betas @ X.T, 1.0)              # (muestras, datos)
    lppd = logsumexp(ll, axis=0) - np.log(S)
    penal = ll.var(axis=0, ddof=1)
    elpd = lppd - penal
    return elpd, penal.sum()

uno = np.ones_like(x)
modelos = {"solo intercepto": np.c_[uno], "lineal": np.c_[uno, x], "grado 5": np.vander(x, 6)}
puntos = {}
for nombre, X in modelos.items():
    puntos[nombre], p = waic(X)
    print(nombre, "| elpd:", round(float(puntos[nombre].sum()), 1), "| p efectivo:", round(float(p), 2))
dif = puntos["lineal"] - puntos["grado 5"]
print("lineal - grado 5:", round(float(dif.sum()), 2), "error estándar:", round(float(np.sqrt(60 * dif.var(ddof=1))), 2))
```

El modelo con solo intercepto queda muy atrás (−129,1 contra −90,3). Entre el lineal y el de grado 5 la diferencia es −1,15 con error estándar 2,91: **no se distinguen**, aunque los datos se generaron con una recta. Ante un empate así, preferí el más simple. En la práctica usá LOO y revisá sus advertencias.

### 5. Variacional: rápido, con un costo

VI busca, dentro de una familia simple, la distribución más cercana al posterior. La opción *mean-field* supone que los parámetros son independientes.

```python
# Aproximación variacional: posterior normal correlacionada contra su mejor normal factorizada
rho = 0.9
cov = np.array([[1, rho], [rho, 1]])
precision = np.linalg.inv(cov)
desvio_vi = 1 / np.sqrt(np.diag(precision))      # óptimo de mean-field para una gaussiana
print("desvío real:", np.sqrt(np.diag(cov)), "desvío mean-field:", desvio_vi.round(3))
```

![Contornos de un posterior correlacionado y de su aproximación mean-field](img/mean-field.svg)

Con correlación 0,9, el desvío real de cada parámetro es 1 y la aproximación informa 0,436: **subestima la incertidumbre**. El cálculo usa la solución exacta para una gaussiana; no se entrenó ningún SVI. Una guía con covarianza completa capturaría este caso.

### 6. Cómo se ve en las librerías

Ninguno de estos bloques se ejecutó.

```text
# PyMC
with pm.Model(coords={"dia": dias}) as jerarquico:
    mu = pm.Normal("mu", 3, 2)
    tau = pm.HalfNormal("tau", 1)
    z = pm.Normal("z", 0, 1, dims="dia")
    alpha = pm.Deterministic("alpha", mu + tau * z, dims="dia")
    beta = pm.Normal("beta", 0, 1)
    sigma = pm.HalfNormal("sigma", 2)
    pm.Normal("tip", alpha[dia_idx] + beta * cuenta, sigma, observed=propina)
    idata = pm.sample(target_accept=0.95)
```

```text
# NumPyro: la misma idea
mcmc = MCMC(NUTS(modelo), num_warmup=1000, num_samples=1000, num_chains=4)
mcmc.run(random.PRNGKey(0), datos)

guia = AutoNormal(modelo)
svi = SVI(modelo, guia, numpyro.optim.Adam(0.01), Trace_ELBO())
resultado = svi.run(random.PRNGKey(1), 5000, datos)
```

La velocidad relativa entre PyMC y NumPyro depende del modelo, los datos y el hardware. Medila en tu caso.

### 7. Diagnóstico y puente

1. **Divergencias:** reparametrizá, revisá priors y subí `target_accept`.
2. **R-hat alto o ESS bajo:** no compares modelos todavía.
3. **VI con intervalos muy angostos:** contrastá con MCMC en una muestra.
4. **Comparación de modelos:** usá los mismos datos y mirá la incertidumbre de la diferencia.

Con esta clase cierra la parte de estadística e inferencia causal. En la **clase 194** empieza MLOps: versionar los datos para que un análisis como estos se pueda reproducir.

> **Comprobá que entendiste:** ¿por qué la parametrización no centrada no cambia el modelo y sí el muestreo?

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con `μ = 5`, `τ = 3` y `z = −1`, ¿cuánto vale `α`?
2. Hay cero divergencias. ¿Está garantizado que el muestreo es correcto?
3. Dos modelos difieren en 1 punto de `elpd` con error estándar 3. ¿Cuál gana?
4. ¿Qué pierde *mean-field*?

**Respuestas**

1. `2`.
2. No: faltan R-hat, ESS, trazas y chequeos predictivos.
3. No hay evidencia suficiente para distinguirlos.
4. Las correlaciones, y con ellas puede subestimar la dispersión.

### Ideas para llevarte

- La jerarquía comparte información entre grupos.
- La forma del posterior decide si el muestreador funciona.
- Las divergencias señalan zonas mal exploradas.
- Comparar modelos incluye la incertidumbre de la diferencia.
- La velocidad de VI se paga con una aproximación.

## 📖 Definiciones y características

- **PyTensor**: sucesor de Theano (desarrollo discontinuado en 2017; PyTensor deriva de él vía Aesara). Backend nativo de PyMC.
- **NumPyro**: probabilistic programming en JAX. suele ser más rápido en CPU (depende del modelo), GPU/TPU nativo.
- **r_hat**: Gelman-Rubin convergence. ≤ 1.01 → OK.
- **ess_bulk / ess_tail**: effective sample size. ≥ 400 bulk para inferencia.
- **Non-centered**: `x = μ + σ·z, z ~ N(0,1)` en vez de `x ~ N(μ, σ)`. Evita funnel.
- **LOO-CV (Vehtari)**: leave-one-out con Pareto smoothed importance sampling.
- **SVI**: aproximación variational; cierra el gap MCMC con velocidad.

## 📂 Dataset / recursos

- `tips` (regresión jerárquica por `day`).
- McElreath's `Howell1` o `chimpanzees` (modelos clásicos).
- Librerías: `pymc` (≥ 5), `numpyro`, `arviz`, `jax`.

## 🧪 Ejercicios

1. **PyMC v5 hierarchical**: tip ~ Normal(α_day + β·bill, σ); α_day ~ Normal(μα, σα).
2. **Non-centered**: re-parametrizar el modelo con `α_day = μα + σα · z_day, z_day ~ N(0,1)`. Comparar divergences.
3. **PPC**: `pm.sample_posterior_predictive` + `az.plot_ppc`. Decidir si modelo razonable.
4. **NumPyro version**: traducir, comparar tiempo.
5. **LOO compare**: 3 modelos (intercepto solo, + slope, + jerárquico). `az.compare`.

## 📝 Homework verificable

Modelo bayesiano completo sobre `tips`:

1. PyMC v5 jerárquico con day como nivel.
2. NumPyro mismo modelo.
3. SVI en NumPyro como alternativa rápida.
4. Comparar 3 enfoques: MCMC PyMC, MCMC NumPyro, SVI NumPyro.
5. `az.plot_trace`, `az.summary`, `az.compare` para 2 variantes del modelo.

**Criterio de aceptación**: convergencia (`r_hat ≤ 1.01`); SVI cierra gap con MCMC en < 30 s; ArviZ plots producidos.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Divergences > 100 | Funnel posterior. **Fix**: non-centered parameterization. |
| `r_hat = 1.3` | No convergió. **Fix**: más tune, target_accept=0.95, mejor init. |
| Prior `Uniform(-1e6, 1e6)` | Plano no es "no informativo". **Fix**: weakly informative (Normal sigma grande). |
| SVI con resultados raros | Posterior multimodal o `AutoNormal` no aplica. **Fix**: `AutoMultivariateNormal` o MCMC. |
| Comparar modelos con DIC | Deprecated. **Fix**: LOO o WAIC. |

## ❓ Preguntas frecuentes

**❓ PyMC v5 o NumPyro?**

PyMC v5 si tu modelo ya está en PyMC3/v4 (migración fácil). NumPyro si necesitás velocidad o GPU/TPU.

**❓ SVI o MCMC?**

MCMC para inferencia rigurosa. SVI para producción donde latencia importa.

**❓ Stan?**

Sí, alternativa madura. `cmdstanpy`. Sintaxis Stan propia. ArviZ integra.

**❓ Edward2 / TFP?**

TensorFlow Probability. Menos comunidad que PyMC/NumPyro. Bueno si ya en TF.

**❓ Modelos jerárquicos cuándo non-centered?**

Casi siempre. Centered solo si hay mucho data por nivel.

## 🔗 Referencias

- Salvatier, Wiecki & Fonnesbeck (2016), *PyMC3* — original paper.
- Phan, Pradhan & Jankowiak (2019), *NumPyro*.
- Vehtari et al. (2017), *Practical Bayesian model evaluation using leave-one-out cross-validation and WAIC*.
- McElreath (2020), *Statistical Rethinking* — best book intro bayesiano.

## ➡️ Siguiente parte

[Clase 194 — Versionado de datos con DVC](../../parte-4-mlops/194-versionado-de-datos-con-dvc/README.md)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-193-pymc-v5-numpyro-arviz-stack-bayesiano-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-193-pymc-v5-numpyro-arviz-stack-bayesiano-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.
