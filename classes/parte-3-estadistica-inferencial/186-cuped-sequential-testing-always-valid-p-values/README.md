# Clase 186 — CUPED, sequential testing, always-valid p-values

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: Deng et al. (2013) CUPED + Howard et al. (2021) always-valid + Kohavi et al. (2020). ⏱️ Duración estimada: **85 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Aplicar las **3 técnicas modernas** que la industria (Microsoft, Netflix, Booking, Spotify) usa para hacer A/B testing más eficientemente: **CUPED** (variance reduction con covariable pre-experiment), **Sequential Testing** (mirar el resultado durante el experimento sin inflar α), y **always-valid p-values / confidence sequences** (Howard et al. 2021, decisión correcta en cualquier momento).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Implementar CUPED: ajustar `Y_cuped = Y - θ·(X - E[X])` con `θ = Cov(Y,X)/Var(X)`.
- Calcular la reducción de varianza esperada: `1 - ρ²`.
- Configurar **Group Sequential Testing** con O'Brien-Fleming boundaries.
- Aplicar **always-valid CIs** con la librería `confseq`.
- Decidir entre frequentist clásico, GST, y mSPRT según contexto.

## 🗺️ Temas

- CUPED math: θ óptimo minimiza varianza.
- Implementación: con `Y_pre` (mismo usuario en período previo) o `X` (covariable).
- GST: K looks, boundaries pre-definidas.
- O'Brien-Fleming (gasta poco α al principio) vs Pocock (constante).
- mSPRT: ratio test que provee p-value válido siempre.
- Confidence sequences: IC válido en cualquier t.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Covariable previa | Algo medido **antes** del experimento, como el gasto del mes anterior. |
| CUPED | Restar de la métrica la parte que esa covariable ya explicaba. |
| Mirada (look) | Cada vez que analizás datos parciales con posibilidad de frenar. |
| Frontera | Valor que debe superar `z` para declarar un efecto en una mirada. |
| p-value siempre válido | Un p-value que sigue siendo correcto aunque frenes cuando quieras. |

**Recorrido de la lección:** dos problemas → CUPED a mano → CUPED simulado → fronteras secuenciales → p-values siempre válidos → elección → práctica.

### 1. Dos problemas

Los experimentos tardan (hay mucho ruido entre usuarios) y la gente quiere mirar antes (y eso infla α, como viste en la clase 185). CUPED ataca el primero; los métodos secuenciales, el segundo.

### 2. La intuición

Para saber si un plan de entrenamiento mejora tiempos, comparar corredores sin más es ruidoso: unos ya eran rápidos. Si conocés su marca anterior, podés descontarla y mirar cuánto cambió cada uno respecto de lo esperable.

### 3. CUPED a mano

`X` (gasto previo) `= [2, 4, 6, 8]`, `Y` (gasto durante) `= [3, 6, 7, 10]`.

1. `θ = Cov(X, Y) / Var(X) = 1.1`.
2. `Y_cuped = Y − θ·(X − media(X))`, con media 5.
3. Para el primer usuario: `3 − 1.1·(2 − 5) = 6.3`.
4. Queda `[6.3, 7.1, 5.9, 6.7]`.

```python
import numpy as np

x = np.array([2.0, 4.0, 6.0, 8.0])                # gasto previo
y = np.array([3.0, 6.0, 7.0, 10.0])               # gasto durante el test
theta = np.cov(x, y)[0, 1] / np.var(x, ddof=1)
y_cuped = y - theta * (x - x.mean())
print(round(float(theta), 3), y_cuped.round(2))
print(round(float(y.var(ddof=1)), 3), round(float(y_cuped.var(ddof=1)), 3))
```

La varianza pasa de 8.333 a 0.267 y la media sigue siendo 6.5. Cuatro puntos casi alineados exageran la mejora; la regla general es que queda una fracción `1 − ρ²` de la varianza, donde `ρ` es la correlación. Sirve igual si `ρ` es negativa; casi no sirve si es cercana a cero.

### 4. CUPED en un experimento

```python
rng = np.random.default_rng(7)
n = 2000
pre = rng.normal(50, 10, 2 * n)
trat = np.repeat([0, 1], n)
post = pre + rng.normal(0, 5, 2 * n) + 1.0 * trat
th = np.cov(pre, post)[0, 1] / pre.var(ddof=1)
ajustada = post - th * (pre - pre.mean())         # theta común a ambos grupos
for nombre, m in (("sin ajustar", post), ("CUPED", ajustada)):
    dif = m[trat == 1].mean() - m[trat == 0].mean()
    ee = np.sqrt(m[trat == 1].var(ddof=1) / n + m[trat == 0].var(ddof=1) / n)
    print(nombre, round(float(dif), 3), round(float(ee), 3))
print(round(float(np.corrcoef(pre, post)[0, 1] ** 2), 3))
```

![Métrica sin ajustar y ajustada frente a la covariable previa](img/cuped.svg)

El efecto real simulado es 1.0.

| Análisis | Diferencia estimada | Error estándar |
|---|---|---|
| Sin ajustar | 1.327 | 0.35 |
| CUPED | 0.88 | 0.155 |

La estimación ajustada no queda siempre más cerca en una corrida concreta, pero varía mucho menos entre corridas. Con `ρ² = 0.802`, la varianza queda en torno a una quinta parte: para la misma precisión se necesita aproximadamente esa fracción de muestra.

Dos condiciones: `X` debe medirse **antes** de la asignación (si el tratamiento la modifica, el ajuste puede borrar parte del efecto) y `θ` se calcula con ambos grupos juntos.

### 5. Group sequential: repartir α entre miradas

Si usás 1.96 en 5 miradas, el error total no es 5 %. Hay que exigir más. Dos esquemas clásicos:

- **Pocock:** la misma frontera en todas las miradas.
- **O'Brien-Fleming:** muy exigente al principio y cercana a 1.96 al final.

```python
R, K, m = 40_000, 5, 200                          # 5 miradas, datos sin efecto
sumas = rng.normal(0, np.sqrt(m), (R, K)).cumsum(axis=1)
z = sumas / np.sqrt(m * np.arange(1, K + 1))
t = np.arange(1, K + 1) / K                       # fracción de información
c_obf = np.quantile(np.max(np.abs(z) * np.sqrt(t), axis=1), 0.95)
c_poc = np.quantile(np.max(np.abs(z), axis=1), 0.95)
print(round(float((np.abs(z) > 1.96).any(axis=1).mean()), 3))
print(round(float(c_poc), 2), (c_obf / np.sqrt(t)).round(2))
```

El uso ingenuo de 1.96 da 0.142 de falsos positivos. Las fronteras que lo devuelven a 0.05, halladas por simulación, son 2.42 (Pocock, constante) y `4.53, 3.2, 2.62, 2.27, 2.03` (O'Brien-Fleming).

![Fronteras de O'Brien-Fleming, Pocock y el umbral ingenuo en cinco miradas](img/fronteras-secuenciales.svg)

Ejemplo de decisión: en la segunda mirada obtenés `z = 2.8`. Con Pocock frenás; con O'Brien-Fleming seguís, porque pide 3.2. El esquema se elige antes. Para producción usá una librería especializada, que además admite miradas desiguales.

### 6. Siempre válido: mirar cuando quieras

El **mSPRT** compara cuánto explican los datos la hipótesis «no hay efecto» frente a una mezcla de efectos posibles. Para observaciones normales con desvío `σ` conocido, efecto supuesto `~ N(0, τ²)` y suma acumulada `S` tras `n` observaciones:

`razón = √(σ²/(σ² + nτ²)) · exp(τ²S² / (2σ²(σ² + nτ²)))`

El p-value es el mínimo histórico de `1/razón` (con tope 1). El ejemplo usa una sola serie, por ejemplo diferencias entre pares.

```python
def p_siempre_valido(suma, n, sigma=1.0, tau=0.2):
    """mSPRT normal: razón de mezcla con efecto ~ N(0, tau^2)."""
    v = sigma**2 + n * tau**2
    razon = np.sqrt(sigma**2 / v) * np.exp(tau**2 * suma**2 / (2 * sigma**2 * v))
    p = np.minimum(1.0, 1.0 / razon)
    return np.minimum.accumulate(p, axis=-1)      # nunca vuelve a subir

largo = 1000
nulos = rng.normal(0, 1, (4000, largo)).cumsum(axis=1)
nn = np.arange(1, largo + 1)
print(round(float((p_siempre_valido(nulos, nn)[:, -1] < 0.05).mean()), 3))
print(round(float((np.abs(nulos / np.sqrt(nn))[:, 19:] > 1.96).any(axis=1).mean()), 3))
con_efecto = rng.normal(0.2, 1, (4000, largo)).cumsum(axis=1)
cruza = p_siempre_valido(con_efecto, nn) < 0.05
print(round(float(cruza[:, -1].mean()), 3), int(np.median(cruza.argmax(axis=1)[cruza[:, -1]] + 1)))
```

Con 1 000 miradas posibles y sin efecto, el mSPRT rechaza en 0.028 de los casos (la garantía es **como máximo** 0.05). El uso ingenuo de 1.96, mirando desde la observación 20, rechaza en 0.407. Con un efecto real de 0.2 desvíos, el mSPRT lo detecta en prácticamente todas las repeticiones antes de las 1 000 observaciones; la observación mediana en que cruza es la 192.

Esa flexibilidad cuesta potencia: si frenaras obligatoriamente en el `n` de un test fijo, detectarías menos. Y quien frena temprano suele sobrestimar el tamaño del efecto. La *confidence sequence* es la versión en intervalo de la misma idea. La librería `confseq` implementa secuencias de confianza; no se ejecuta en esta lección.

### Qué elegir y cómo diagnosticar

| Situación | Opción |
|---|---|
| Hay una covariable previa bien correlacionada | CUPED |
| Pocas miradas programadas | Group sequential |
| Monitoreo continuo | mSPRT o confidence sequences |
| Se puede esperar sin costo | `n` fijo |

- CUPED casi no reduce el error: la correlación es baja o hay muchos usuarios sin historia.
- La diferencia ajustada cambia mucho respecto de la cruda: revisá que `X` sea anterior al experimento y el SRM.
- No corras un A/B clásico y decidas el método secuencial después de ver los datos.

En la **clase 187** vas a diseñar experimentos con varios factores o con unidades que se influyen.

### Practicá antes de los ejercicios

1. Con `ρ = 0.5`, ¿qué fracción de varianza queda?
2. ¿Sirven como covariable los clics hechos durante el experimento?
3. ¿Qué esquema pide más evidencia en la primera mirada?
4. ¿Un p-value siempre válido es gratis?

**Respuestas**

1. `1 − 0.25 = 0.75`.
2. No: el tratamiento puede afectarlos.
3. O'Brien-Fleming.
4. No: a cambio de mirar libremente se pierde potencia para un mismo `n`.

### Ideas para llevarte

- CUPED reduce ruido usando solo información previa.
- La ganancia depende de `ρ²`.
- Mirar varias veces exige reglas definidas de antemano.
- Los métodos siempre válidos controlan α a cambio de potencia.

## 📖 Definiciones y características

- **CUPED**: Controlled-experiment Using Pre-Experiment Data.
- **Variance reduction**: nuevo `Var(Y_cuped) = Var(Y) · (1 - ρ²)`.
- **Sequential testing**: tomar decisión antes de N planificado.
- **GST**: predefine K mira-instantes, pasa α budget según schedule.
- **Always-valid p-value**: válido bajo cualquier optional stopping rule.
- **`confseq` library**: implementación de Howard et al.

## 📂 Dataset / recursos

- Simulación A/B con `numpy.random.default_rng`.
- Librerías: `numpy`, `scipy`, `confseq` (`pip install confseq`).

## 🧪 Ejercicios

1. **CUPED implementation**: simular `X_pre, Y_post = α·X_pre + tratamiento + ε`. Calcular θ. Comparar Var(Y) vs Var(Y_cuped).
2. **Variance reduction**: con ρ=0.7, calcular reducción esperada (= 51 %); verificar con simulación.
3. **Peeking inflado**: bajo H₀, simular 1000 experimentos con 5 looks naïve, contar % de rejects. Debería ser ≈ 14 % (con looks equiespaciados).
4. **O'Brien-Fleming**: implementar boundaries con `rpy2 + gsDesign` (o aproximación). Verificar α controlled.
5. **Always-valid CI**: `confseq.bounds.normal_log_mixture_bound` sobre stream simulado. Plotear CI a lo largo del tiempo.

## 📝 Homework verificable

Comparar 4 enfoques sobre simulación A/B realista:

1. Frequentist clásico (fixed N).
2. CUPED + frequentist.
3. Naïve peeking cada 1k samples (α inflated).
4. Always-valid (confseq).

Reportar para cada uno: tipo I error (bajo H₀), poder (bajo H₁), promedio sample size hasta decisión.

**Criterio de aceptación**: CUPED reduce sample requerido ~30 % con poder igual; naïve peeking infla α a 0.15-0.25; always-valid mantiene α ≤ 0.05 a costa de más muestra o menos poder.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| CUPED reduce varianza solo si ρ ≠ 0 | Si X no correlaciona, no ayuda. **Fix**: elegir buena covariable. |
| Peeking sin corrección | α inflado. **Fix**: GST o always-valid. |
| GST con boundaries mal calibradas | Engineers re-implementan mal. **Fix**: librería oficial (`gsDesign` en R, mejor que reinventar). |
| Always-valid muy conservador con pocos samples | Inherente. **Fix**: aceptarlo o usar GST. |
| Reportar GST como "p-value normal" | Distinto significado. **Fix**: documentar que es GST. |

## ❓ Preguntas frecuentes

**❓ CUPED siempre vale la pena?**

Sí, si tenés X correlated y es free de computar. Microsoft reporta 50 % menos samples en muchos casos.

**❓ GST o always-valid?**

GST: K looks fijos, simple, comunidad estadística. Always-valid: mirá cuando querás, más conservador. Para casos modernos (peeking continuo), always-valid.

**❓ Implementations open source?**

- GST: `gsDesign` (R), `pyabtest` o reimplementación.
- Always-valid: `confseq` (Python), `cpsequential` (R).

**❓ Bayesian A/B con stopping?**

También válido para optional stopping, pero requiere prior honesto. Decisión: `P(B > A | data) > 0.95`.

**❓ Industria realmente lo usa?**

Sí: Microsoft (CUPED), Netflix (sequential), Optimizely (always-valid). Buscar "Trustworthy Online Controlled Experiments" book.

## 🔗 Referencias

- Deng, Xu, Kohavi & Walker (2013), *Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data*, WSDM.
- Howard, Ramdas, McAuliffe & Sekhon (2021), *Time-uniform, nonparametric, nonasymptotic confidence sequences*, Annals of Statistics.
- Kohavi, Tang & Xu (2020), *Trustworthy Online Controlled Experiments*, Cambridge.
- [confseq](https://github.com/gostevehoward/confseq).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-186-cuped-sequential-testing-always-valid-p-values-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-186-cuped-sequential-testing-always-valid-p-values-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 187 — Diseño experimental](../187-diseno-experimental/README.md)
