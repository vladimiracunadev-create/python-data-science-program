# Clase 185 — A/B testing: tamaño de muestra, poder estadístico

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: Bruce & Bruce, **cap. 3** *A/B Testing* + Kohavi, Tang & Xu, *Trustworthy Online Controlled Experiments* (2020). ⏱️ Duración estimada: **90 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Diseñar y analizar un **A/B test** end-to-end: definir hipótesis y métrica primaria, calcular **tamaño de muestra** con el poder estadístico deseado, randomizar correctamente, analizar resultados sin **peeking** y reportar con effect size + IC. Conocer tres herramientas modernas que reducen muestra requerida o eliminan el problema de peeking: **CUPED**, **sequential testing (always-valid p-values)** y **A/B bayesiano**.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Calcular `n` requerido con `statsmodels.stats.power.TTestIndPower` o `NormalIndPower` para una **MDE** (minimum detectable effect) dada, α y poder.
- Implementar el análisis: t-test (continua) o z-test de proporciones (binaria), con effect size + IC95 %.
- Identificar y evitar 5 errores clásicos: peeking, p-hacking, no estratificación, SRM (sample ratio mismatch), Simpson's paradox.
- Aplicar **CUPED** para reducir varianza usando una covariable pre-experimento.
- Diseñar un test secuencial con **always-valid p-values** (Howard et al. 2021) o GST (group sequential testing) que permita parar antes sin inflar α.
- Comparar A/B clásico (frecuentista) con A/B **bayesiano** (PyMC o `bayesab`) y entender ventajas (interpretación directa, parar cuando alcance precisión).

## 🗺️ Temas

- Hipótesis nula vs alternativa en A/B; métrica primaria, guardrails (no degradar latencia, error rate).
- Poder estadístico: `P(rechazar H₀ | H₁ verdadera)`. Convención: 80 %.
- Sample size: depende de α (0.05), poder (0.8), σ y MDE.
- Aleatorización a nivel correcto (usuario vs sesión vs request).
- **Peeking problem**: mirar el resultado intermedio e inflar α.
- **SRM (Sample Ratio Mismatch)**: si el ratio observado A/B se aleja del esperado 50/50, hay bug de asignación.
- **Simpson's paradox**: la tendencia global se invierte al estratificar.
- **Complemento moderno**: CUPED, sequential testing, A/B bayesiano.

## 📌 Versión profundizada — 2026

El tema moderno que antes vivía como complemento dentro de esta clase ahora tiene su(s) clase(s) propia(s) con patrón completo, ejercicios y homework:

- 👉 [Clase 186 — CUPED, sequential testing, always-valid p-values](../186-cuped-sequential-testing-always-valid-p-values/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Control (A) y variante (B) | Los dos grupos asignados al azar. |
| α | Probabilidad de declarar un efecto cuando no existe. |
| Poder (`1 − β`) | Probabilidad de detectar un efecto que sí existe, de un tamaño dado. |
| MDE | El efecto más chico que te interesa detectar. |
| SRM | El reparto observado no coincide con el planificado. |

**Recorrido de la lección:** el problema → intuición → tamaño de muestra a mano → análisis → controles de calidad → peeking → práctica.

### 1. El problema

Cambiás un botón y la conversión sube. ¿Fue el botón, el día de la semana o el azar? La asignación aleatoria separa el cambio de lo demás; el tamaño de muestra decide si el ruido te dejará verlo.

### 2. La intuición

Es como buscar una voz en una habitación con ruido. Una voz fuerte (efecto grande) se oye enseguida; un susurro (efecto chico) exige escuchar mucho tiempo. Antes de empezar tenés que decidir qué volumen mínimo te importa.

### 3. Cuántos usuarios, a mano

Base 10 %, querés detectar que suba a 12 % (2 puntos), con α = 0.05 bilateral y poder 0.80.

1. Multiplicadores: `z_α = 1.96`, `z_β = 0.842`. Suma: 2.802; al cuadrado, 7.85.
2. Varianza: `0.10·0.90 + 0.12·0.88 = 0.1956`.
3. Efecto al cuadrado: `0.02² = 0.0004`.
4. `n = 7.85 · 0.1956 / 0.0004 ≈ 3 839` **por grupo**.

```python
import numpy as np
from scipy import stats

alfa, poder = 0.05, 0.80
za, zb = stats.norm.ppf(1 - alfa / 2), stats.norm.ppf(poder)
print(round(float(za), 3), round(float(zb), 3))
for delta in (0.04, 0.02, 0.01):                  # efecto mínimo sobre una base de 10 %
    var = 0.10 * 0.90 + (0.10 + delta) * (0.90 - delta)   # varianza de ambos brazos
    print(delta, int(np.ceil((za + zb) ** 2 * var / delta**2)))
```

![Usuarios necesarios por grupo según el efecto mínimo detectable](img/muestra-vs-mde.svg)

| Efecto mínimo | Usuarios por grupo |
|---|---|
| 4 puntos | 1 033 |
| 2 puntos | 3 839 |
| 1 punto | 14 749 |

Reducir el efecto a la mitad cuesta casi **cuatro veces** más usuarios, porque el efecto está al cuadrado. Otras fórmulas (como la de `statsmodels` con `proportion_effectsize`) dan valores muy cercanos, no idénticos.

El MDE no es el efecto que esperás observar: es el más chico que justificaría actuar. Con el MDE y el tráfico diario sale la duración; redondeala a semanas completas para cubrir días hábiles y fines de semana.

### 4. El análisis

Corriste hasta 3 839 por grupo: A tuvo 384 conversiones y B 457.

```python
from statsmodels.stats.proportion import proportions_ztest, confint_proportions_2indep

n = 3839
conv_a, conv_b = 384, 457                         # resultado observado
z, p = proportions_ztest([conv_b, conv_a], [n, n])
ic = confint_proportions_2indep(conv_b, n, conv_a, n, method="wald")
print(round(float(z), 2), round(float(p), 4))
print(round((conv_b - conv_a) / n, 3), np.round(ic, 3))
```

Salida: `z = 2.67`, `p = 0.0076`, diferencia 0.019 e intervalo de 0.005 a 0.033.

Cómo se informa: «B convirtió 1.9 puntos más (IC 95 %: 0.5 a 3.3)». El intervalo es lo que sirve para decidir: el efecto real podría ser de medio punto, quizá insuficiente para pagar el costo del cambio. Significativo no es lo mismo que valioso.

Si el p-value hubiera sido alto, tampoco habrías demostrado que no hay efecto: mirá si el intervalo todavía admite efectos relevantes.

### 5. Antes de mirar la métrica: SRM

Esperás un reparto 50/50. Un test chi-cuadrado sobre los **conteos de usuarios** detecta desvíos:

```python
def srm(a, b):                                    # ¿el reparto es 50/50?
    return float(stats.chisquare([a, b]).pvalue)

print(round(srm(5000, 5100), 2), round(srm(50000, 51000), 4))
```

Con 5 000 contra 5 100, `p = 0.32`: compatible con el azar. Con 50 000 contra 51 000, la misma proporción da `p = 0.0017`: hay algo que revisar (redirecciones, bots, registros perdidos). Si hay SRM, los grupos pueden no ser comparables y la métrica no es confiable.

### 6. El problema de mirar antes (peeking)

Simulemos un test **A/A**, donde no hay ningún efecto, con 10 miradas:

```python
rng = np.random.default_rng(1)
R, miradas, paso = 20_000, 10, 500
a = rng.binomial(paso, 0.10, (R, miradas)).cumsum(axis=1)   # A/A: sin efecto
b = rng.binomial(paso, 0.10, (R, miradas)).cumsum(axis=1)
n_acum = paso * np.arange(1, miradas + 1)
pool = (a + b) / (2 * n_acum)
z = (b - a) / n_acum / np.sqrt(2 * pool * (1 - pool) / n_acum)
rechaza = np.abs(z) > 1.96
print(round(float(rechaza[:, -1].mean()), 3), round(float(rechaza.any(axis=1).mean()), 3))
```

Mirando solo al final, la tasa de falsos positivos es 0.05. Frenando la primera vez que `p < 0.05`, sube a **0.192**.

![Tasa de falsos positivos creciendo con el número de miradas](img/peeking.svg)

Cada mirada es otra oportunidad de que el ruido cruce el umbral. Las soluciones: fijar `n` y esperar, o usar un método secuencial (clase 186).

### Diagnóstico y cuándo no hacer un A/B

- **Aleatorizás por usuario y contás sesiones:** las observaciones no son independientes. Analizá en la unidad asignada.
- **El efecto se apaga con los días:** posible efecto novedad.
- **Muchas métricas y segmentos:** elegí una métrica primaria antes; el resto es exploración (clase 181).
- **Métricas de guarda:** latencia, errores o cancelaciones no deberían empeorar.
- **Poco tráfico, sin forma de aleatorizar o con usuarios que se influyen:** el A/B simple no es la herramienta (clases 187 y 191).

No calcules el «poder observado» con el efecto que obtuviste: es una transformación del p-value y no agrega información. El poder se planifica antes.

### Practicá antes de los ejercicios

1. Si el MDE baja de 2 a 1 punto, ¿cuánto crece aproximadamente `n`?
2. ¿Un `p = 0.30` prueba que B es igual a A?
3. Asignaste 50/50 y tenés 50 000 contra 51 000. ¿Qué hacés?
4. Al tercer día de un test planificado para 14, `p = 0.03`. ¿Parás?

**Respuestas**

1. Casi cuatro veces (de 3 839 a 14 749).
2. No: puede faltar muestra. Revisá el intervalo.
3. Investigar la asignación antes de interpretar la métrica.
4. No, salvo que hayas planificado un procedimiento secuencial.

### Ideas para llevarte

- MDE, α y poder se fijan antes de empezar.
- Efectos chicos cuestan muestras enormes.
- Informá diferencia e intervalo, no solo p.
- Revisá el SRM antes que cualquier resultado.
- Mirar y frenar sin corrección infla los falsos positivos.

## 📖 Definiciones y características

- **MDE (Minimum Detectable Effect)**: el efecto más chico que considerás relevante de detectar. Lo elegís *antes* del experimento.
- **Poder estadístico (1-β)**: probabilidad de detectar el MDE si es real. Convención: 0.80.
- **α**: error tipo I. Para A/B testing, 0.05 es estándar; 0.01 para decisiones críticas.
- **SRM (Sample Ratio Mismatch)**: cuando el ratio de asignación observado se desvía significativamente del esperado. Indica bug en la randomización. Test: chi² sobre conteos A vs B.
- **Stratificación**: balancear covariables (país, plataforma) entre A y B para evitar Simpson's paradox.
- **CUPED**: reducción de varianza usando covariable pre.
- **Always-valid p-value**: válido bajo cualquier tiempo de parada; permite peeking sin inflación de α.
- **Novelty effect**: los usuarios reaccionan al cambio en sí, no al diseño. Confirma con análisis por cohortes/tiempo.

## 📂 Dataset / recursos

- Simular A/B: `rng.binomial(1, 0.10, n)` vs `rng.binomial(1, 0.12, n)` → MDE de 2 pp absoluto.
- Para CUPED: simular `X` (pre) y `Y = 0.5*X + ε + δ·tratamiento`.
- Librerías: `statsmodels.stats.power`, `scipy.stats`, `confseq`, `pingouin`.

## 🧪 Ejercicios

1. **Sample size**: querés detectar un uplift de tasa de conversión de 10 % → 11 % con poder 0.8 y α=0.05. Usá `statsmodels.stats.proportion.samplesize_proportions_2indep_onetail` o `power.NormalIndPower().solve_power`. ¿Cuánto necesitás por grupo?
2. **Análisis clásico**: simulá el experimento (n=8 000 por grupo, p_A=0.10, p_B=0.108), aplicá z-test de proporciones, reportá p, IC95 % de la diferencia y poder para el efecto planificado (no el observado).
3. **CUPED**: simulá `X = rng.normal(50, 10, 2000)` y `Y = X + ε + 2·tratamiento` con `ε ~ N(0,5)`. Calculá `n` requerido con y sin CUPED para detectar el efecto de 2.
4. **Peeking simulado**: bajo `H₀` verdadera, simulá 1 000 experimentos donde "parás temprano" si `p < 0.05` mirando cada 100 obs hasta 5 000. Mostrá cómo el α real se infla (con 50 miradas, a ≈ 0.33).
5. **A/B bayesiano**: con A=(1000, 80), B=(1000, 100), calculá `P(p_B > p_A)` con priors Beta(1,1). Interpretá.

## 📝 Homework verificable

Diseñar y analizar un A/B test simulado:

1. Calcular `n` por grupo para MDE=1 pp absoluto, baseline 10 %, α=0.05, poder=0.8.
2. Simular el experimento con `n` calculado y true uplift de 1.2 pp.
3. Reportar: z-test (p, IC), Cohen's h (effect size para proporciones), análisis bayesiano (`P(B > A)`, expected uplift).
4. Repetir simulando peeking cada 1 000 obs sin corrección → mostrar inflación de α.
5. Concluir en 4 líneas: recomendación para producción (frecuentista clásico vs bayesiano vs always-valid).

**Criterio de aceptación**: `n ≈ 14 800` por grupo. Con esa potencia, lo habitual (no garantizado) es que el z-test rechace `H₀` con `p < 0.05` y que `P(B > A)` supere 0.95; y el ejercicio de peeking debe mostrar α real entre 0.20 y 0.30.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Paré temprano cuando vi `p < 0.05` | Peeking → α inflado. **Fix**: pre-registrar fecha de fin o usar sequential testing (GST / mSPRT). |
| El test A/B muestra `p < 0.05` pero el negocio no replica al lanzar | Novelty effect, sesgo de selección, no estratificación, period heterogeneity. **Fix**: hold-out validation post-launch + análisis por cohorte. |
| Conteos A vs B son 48/52 con n=10⁶ y "es casualidad" | SRM serio. **Fix**: chi² sobre conteos; si `p < 0.001`, parar y revisar la randomización (bot traffic, cookie loss, infra). |
| Resultado positivo global, negativo por cada segmento | Simpson's paradox por estratificación dispar. **Fix**: análisis estratificado o regresión con interacciones. |
| Reporto `p < 0.05` sin effect size ni IC | Inutilizable para decisión de negocio. **Fix**: Cohen's d/h + IC + el poder planificado (el calculado con el efecto observado no aporta). |

## ❓ Preguntas frecuentes

**❓ ¿Cuánto dura un A/B test?**

Hasta alcanzar el `n` calculado **y** cubrir al menos un ciclo completo del negocio (típicamente 1-2 semanas para capturar weekday/weekend effects, holidays, etc.). Parar antes solo con sequential testing válido.

**❓ ¿Si mi MDE es muy chico, qué hago?**

Necesitás más muestra (∝ 1/MDE²). Si no podés conseguirla: (a) usá CUPED para reducir varianza, (b) re-evaluá si ese MDE realmente importa para el negocio (un 0.5 % de uplift puede no compensar el costo de desplegar).

**❓ ¿A/B bayesiano necesita pre-registro?**

Conceptualmente menos: la decisión bayesiana (`P(B > A) > threshold`) es coherente con cualquier tiempo de parada *si el prior es honesto* (eso no controla la tasa de falsos positivos frecuentista). En práctica industrial igual conviene pre-registrar el threshold para evitar racionalizaciones.

**❓ ¿Aleatorizo a nivel de usuario o de sesión?**

A nivel de **unidad de tratamiento**: si el cambio afecta al usuario (ej.: redesign de homepage), por usuario. Si es un cambio que el usuario puede experimentar múltiples veces sin "aprenderlo" (ej.: ranking de búsqueda), por sesión o request — pero con cuidado por correlación intra-usuario.

**❓ ¿Qué hago si `n` calculado es prohibitivo?**

Opciones: (a) aumentar MDE (¿es realista el efecto que esperás?), (b) reducir varianza con CUPED, (c) reducir α a 0.10 si el costo de un falso positivo es bajo, (d) hacer un quasi-experiment con synthetic controls (Clase 191).

## 🔗 Referencias

- Bruce & Bruce, **cap. 3** — *A/B Testing*.
- Kohavi, R., Tang, D. & Xu, Y. (2020), *Trustworthy Online Controlled Experiments*, Cambridge University Press — la biblia industrial.
- Deng, A. et al. (2013), *Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data*, WSDM (CUPED original).
- Howard, Ramdas, McAuliffe & Sekhon (2021), *Time-Uniform, Nonparametric, Nonasymptotic Confidence Sequences*, Annals of Statistics.
- [`statsmodels.stats.power`](https://www.statsmodels.org/v0.14.6/stats.html#power-and-sample-size-calculations).
- [confseq](https://github.com/gostevehoward/confseq) — always-valid CIs.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-185-a-b-testing-tamano-de-muestra-poder-estadistico-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-185-a-b-testing-tamano-de-muestra-poder-estadistico-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 186 — CUPED, sequential testing, always-valid p-values](../186-cuped-sequential-testing-always-valid-p-values/README.md)
