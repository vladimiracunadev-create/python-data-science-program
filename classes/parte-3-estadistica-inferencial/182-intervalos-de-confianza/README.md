# Clase 182 — Intervalos de confianza

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: ISLP, **cap. 5** + Bruce & Bruce, **cap. 2** *Confidence Intervals*. ⏱️ Duración estimada: **70 min**.

> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Construir e interpretar correctamente intervalos de confianza para **media** (t-based, z-based, bootstrap) y **proporción** (Wald, Wilson, Clopper-Pearson), entendiendo que un IC95 % **NO** significa "95 % de probabilidad de que el parámetro caiga en el intervalo" sino "si repitiéramos el experimento muchas veces, el 95 % de los intervalos construidos contendrían el parámetro". Saber elegir el método según `n` y la métrica.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Construir un IC para la media usando la distribución t: `x̄ ± t_{α/2, n-1} · (s/√n)` con `scipy.stats.t.interval`.
- Construir un IC para la proporción con tres métodos y entender cuándo cada uno falla (Wald falla con `p` cerca de 0/1; Wilson y Clopper-Pearson son robustos).
- Usar `scipy.stats.bootstrap` (≥ 1.7) para IC sin supuestos paramétricos (anticipa Clase 183).
- Interpretar correctamente la frase "intervalo de confianza al 95 %" (es una propiedad del **procedimiento**, no del intervalo específico).
- Relacionar IC y test de hipótesis: si el IC95 % de la diferencia **no incluye 0**, el test bilateral al α=5 % rechaza `H₀`.

## 🗺️ Temas

- IC para la media (varianza desconocida): t de Student con `n-1` gl.
- IC para la media (varianza conocida o n grande): z.
- IC para proporción: Wald (`p̂ ± z·√(p̂(1-p̂)/n)`) vs **Wilson score** (recomendado por Agresti & Coull 1998) vs Clopper-Pearson (exacto, conservador).
- IC bootstrap percentil (anticipa Clase 183).
- IC del *odds ratio*, riesgo relativo (medicina/epidemiología).
- Margen de error (ME = `z·SE`) y cómo determina `n`.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Parámetro | El valor real de la población que querés conocer y no ves. |
| Estimador | La cuenta que hacés con la muestra, como la media `x̄`. |
| Error estándar (SE) | Cuánto variaría el estimador si repitieras el muestreo. |
| Cobertura | Fracción de las repeticiones en que el intervalo atrapa el parámetro. |
| Margen de error | La mitad del ancho de un intervalo simétrico. |

**Recorrido de la lección:** el problema → la intuición → un intervalo a mano → qué significa «95 %» → proporciones → diagnóstico → práctica.

### 1. El problema

Medís 5 tiempos de entrega y el promedio es 11 minutos. Con otras 5 entregas habrías obtenido otro número. Informar solo «11» esconde esa variación: quien decide no sabe si el valor real podría ser 10.9 o 13. Un intervalo de confianza acompaña la estimación con una medida de su precisión.

### 2. La intuición

Pensá en lanzar aros a una estaca que no ves. La estaca (el parámetro) está quieta; lo que cambia de un tiro a otro es el aro (el intervalo). Un procedimiento «al 95 %» es un lanzador que acierta, a la larga, 95 de cada 100 tiros. Después de un tiro concreto, el aro rodea la estaca o no la rodea: no sabés cuál de los dos casos te tocó.

### 3. El mecanismo, a mano

Datos: `[8, 10, 11, 12, 14]`.

1. **Media:** `x̄ = 55 / 5 = 11`.
2. **Desvío muestral:** las distancias a la media son `−3, −1, 0, 1, 3`; sus cuadrados suman 20. Dividido `n − 1 = 4` da 5, así que `s = √5 = 2.236`.
3. **Error estándar:** `s / √n = 2.236 / 2.236 = 1.0`.
4. **Multiplicador:** con 4 grados de libertad, `t = 2.776` (con la normal sería 1.96).
5. **Intervalo:** `11 ± 2.776 · 1.0 = [8.224, 13.776]`.

¿Por qué `t` y no 1.96? Porque `s` también se estimó con 5 datos y puede quedar corto. Las colas más anchas de la t compensan esa incertidumbre extra.

```python
import numpy as np
from scipy import stats

x = np.array([8.0, 10.0, 11.0, 12.0, 14.0])
n, media, s = len(x), x.mean(), x.std(ddof=1)     # ddof=1: estimamos sigma
se = s / np.sqrt(n)
t_crit = stats.t.ppf(0.975, df=n - 1)             # 2.5 % en cada cola
print(round(float(media), 2), round(float(s), 3), round(float(se), 3), round(float(t_crit), 3))
print(np.round([media - t_crit * se, media + t_crit * se], 3))
```

La salida es `11.0 2.236 1.0 2.776` y el intervalo `[8.224, 13.776]`.

Este intervalo supone observaciones independientes y datos aproximadamente normales, o una muestra lo bastante grande para que la media lo sea.

### 4. Qué significa «95 %»

![Sesenta intervalos de confianza de muestras distintas; los que no contienen la media real están en rojo](img/cobertura-intervalos.svg)

En la figura conocemos la verdad (`μ = 50`) porque los datos son simulados. De 60 intervalos, 4 no la contienen. Con 95 % de cobertura se esperan 3 fallos en promedio; ver 4 es normal. En un estudio real tenés **un solo** intervalo y no sabés de qué color sería.

Tres lecturas que **no** son correctas:

- «Hay 95 % de probabilidad de que `μ` esté en este intervalo». En el marco frecuentista `μ` no es aleatorio.
- «El 95 % de los datos cae en el intervalo». Eso se parece a un intervalo de predicción, bastante más ancho.
- «Si repito el estudio, la nueva media caerá aquí con 95 % de probabilidad».

El ancho depende de tres cosas: baja al crecer `n` (como `1/√n`, así que la mitad del ancho cuesta unas cuatro veces más datos), sube con la dispersión y sube si pedís más confianza.

### 5. Proporciones: donde la fórmula simple falla

Observás 1 éxito en 100 intentos. El intervalo de Wald es `p̂ ± 1.96·√(p̂(1−p̂)/n)`; a mano, `0.01 ± 0.0195`, o sea que el límite inferior sería negativo. `statsmodels` lo **recorta a 0**, por lo que no vas a ver el número negativo, pero el problema sigue ahí.

```python
from statsmodels.stats.proportion import proportion_confint

for metodo in ("normal", "wilson", "beta"):       # Wald, Wilson, Clopper-Pearson
    bajo, alto = proportion_confint(1, 100, method=metodo)
    print(metodo, round(float(bajo), 4), round(float(alto), 4))
```

| Método | Intervalo para 1 de 100 |
|---|---|
| Wald (`normal`) | 0.0 a 0.0295 |
| Wilson | 0.0018 a 0.0545 |
| Clopper-Pearson (`beta`) | 0.0003 a 0.0545 |

Wald está centrado en `p̂` y es simétrico (salvo por el recorte). Wilson y Clopper-Pearson se estiran hacia arriba, porque con tan pocos éxitos hay más margen para que el valor real sea mayor que menor.

La prueba importante no es un caso, sino la cobertura en muchos:

```python
rng = np.random.default_rng(42)
n, p, reps = 100, 0.03, 20_000
exitos = rng.binomial(n, p, size=reps)            # 20 000 encuestas repetidas
for metodo in ("normal", "wilson", "beta"):
    bajo, alto = proportion_confint(exitos, n, method=metodo)
    cubre = np.mean((bajo <= p) & (p <= alto))    # cuántos atrapan el valor real
    print(metodo, round(float(cubre), 3), round(float(np.mean(alto - bajo)), 4))
```

![Cobertura real de Wald, Wilson y Clopper-Pearson con p igual a 0.03 y n igual a 100](img/cobertura-proporcion.svg)

| Método | Cobertura real | Ancho medio |
|---|---|---|
| Wald | 0.802 | 0.0591 |
| Wilson | 0.969 | 0.0723 |
| Clopper-Pearson | 0.988 | 0.0765 |

Wald promete 95 % y entrega 80 %: es angosto porque exagera su precisión. Clopper-Pearson cumple de sobra, a costa de ancho. Wilson queda en el medio. Estas cifras valen para `p = 0.03` y `n = 100`; la cobertura de los métodos para proporciones oscila al cambiar `n` y `p`.

### 6. Diagnóstico y cuándo usar cada cosa

- **Media, datos razonables:** intervalo t.
- **Proporción:** Wilson por defecto; Clopper-Pearson si necesitás cobertura de al menos la nominal.
- **Mediana, percentiles u otro estadístico sin fórmula cómoda:** bootstrap.
- **Datos dependientes** (series, varios registros por usuario): las fórmulas anteriores suelen dar intervalos demasiado angostos.
- **Muestra sesgada:** ningún intervalo lo arregla. Mide el azar del muestreo, no los errores de diseño.

Para comparar dos grupos, construí el intervalo de la **diferencia**. Mirar si dos intervalos separados se tocan no equivale a ese cálculo.

En la **clase 183** vas a construir intervalos sin fórmula, remuestreando los propios datos.

### Practicá antes de los ejercicios

1. Con `x̄ = 20`, `s = 6` y `n = 36`, ¿cuál es el SE y el margen aproximado al 95 %?
2. Querés un intervalo la mitad de ancho. ¿Cuántos datos necesitás?
3. ¿Qué es aleatorio en un intervalo de confianza?
4. Observás 0 errores en 50 pruebas. ¿Por qué Wald es inútil aquí?

**Respuestas**

1. SE `= 6/6 = 1`; el margen es cercano a 2 (`t` apenas mayor que 1.96).
2. Alrededor de cuatro veces más.
3. Sus extremos, que cambian con cada muestra; el parámetro es fijo.
4. Con `p̂ = 0` su ancho es cero: afirma certeza total con solo 50 pruebas.

### Ideas para llevarte

- Una estimación sin intervalo está incompleta.
- El 95 % describe el procedimiento, no un intervalo en particular.
- La precisión mejora con la raíz de `n`.
- En proporciones chicas, evitá Wald.
- Un intervalo angosto no corrige un muestreo sesgado.

## 📖 Definiciones y características

- **Intervalo de confianza (IC) al `1-α`**: par `(L, U)` calculado a partir de la muestra tal que, sobre repeticiones del experimento, `P(L ≤ θ ≤ U) = 1-α`. El parámetro `θ` es fijo (no aleatorio); lo aleatorio son `L` y `U`.
- **Cobertura nominal vs real**: la cobertura "nominal" es 95 %; la "real" depende del método y la distribución. Wald infla error con `n` chico o `p` extrema.
- **Standard error (SE)** de la media: `s / √n`. Se reduce con `√n` — para reducir el SE a la mitad necesitás 4× la muestra.
- **t-distribution**: para IC de la media cuando estimás σ. Tiene colas más anchas que la normal, lo que **infla** correctamente el IC con n chico.
- **Wilson score interval**: usa la fórmula `(p̂ + z²/(2n) ± z·√(p̂(1-p̂)/n + z²/(4n²))) / (1 + z²/n)`. Mantiene cobertura ≈ nominal incluso con `p̂` cerca de 0 o 1.
- **Clopper-Pearson**: intervalo exacto basado en la distribución binomial. Garantiza cobertura ≥ nominal (puede ser conservador).
- **Bootstrap percentile interval**: cuantiles `α/2` y `1-α/2` de la distribución bootstrap del estadístico. No requiere supuestos paramétricos.
- **Margen de error (ME)**: mitad del ancho del IC. Para `n` requerido al planificar un estudio: `n = (z·σ/ME)²`.

## 📂 Dataset / recursos

- `seaborn.load_dataset('tips')`: IC de la propina media.
- Encuesta sintética: simular `n=500` respuestas binarias con `p=0.03` (proporción chica → Wald falla).
- Librerías: `scipy.stats`, `statsmodels.stats.proportion`, `pingouin`.

## 🧪 Ejercicios

1. **IC t para la media**: con `tips.total_bill`, calculá el IC95 % con `scipy.stats.t.interval(0.95, n-1, loc=mean, scale=sem)`. Verificá contra `pingouin.compute_bootci`.
2. **IC para proporción extrema**: con `rng.binomial(1, 0.03, 100)` (proporción de eventos raros), calculá IC con `statsmodels.stats.proportion.proportion_confint(count, n, method='normal')` (Wald), `'wilson'` y `'beta'` (Clopper-Pearson). Observá que la fórmula de Wald puede dar un límite inferior negativo (¡imposible!; `statsmodels` lo recorta a 0) y que los otros dos no tienen ese problema.
3. **Cobertura empírica**: simulá 5 000 muestras de tamaño 30 de `N(50, 10)`. Para cada una, construí IC95 % t. Contá qué % contiene `μ=50`. Debería ser ≈ 95 %.
4. **Bootstrap IC**: con `tips.total_bill`, aplicá `scipy.stats.bootstrap((tips.total_bill,), statistic=np.mean, n_resamples=10_000, method='percentile')`. Compará con el IC t.
5. **Sample size**: querés estimar una proporción con margen de error de ±2 %, asumiendo `p̂ ≈ 0.5` (peor caso). Calculá el `n` requerido para 95 % de confianza.

## 📝 Homework verificable

Diseñar un estudio para estimar la proporción de clientes satisfechos en una tienda:

1. Determinar `n` requerido para margen de error ±3 % con 95 % de confianza asumiendo `p̂ ≈ 0.5`.
2. Simular el experimento con esa `n` y `p_verdadera=0.78`.
3. Construir los 3 IC (Wald, Wilson, Clopper-Pearson) y comparar anchos.
4. En 3 líneas: justificar cuál reportarías y por qué.

**Criterio de aceptación**: `n ≈ 1068`. Los 3 IC deberían contener `0.78` (con alguna semilla puede que no: la cobertura es 95 %, no 100 %). La justificación debe mencionar que Wilson tiene buen comportamiento general (cobertura ≈ nominal con menos ancho que Clopper-Pearson) y es el recomendado actual.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| "Hay 95 % de probabilidad de que `μ` esté entre 18.5 y 21.3" | Interpretación frecuentista incorrecta. **Fix**: "Estoy 95 % confiado de que el procedimiento captura `μ`" o pasar a interpretación bayesiana (Clase 192, donde sí podés decir "P(μ ∈ [L,U] | datos) = 0.95"). |
| Wald da IC con límite negativo para proporción | Pasa con `p̂` cerca de 0/1 o `n` chico. **Fix**: Wilson o Clopper-Pearson. |
| IC del 95 % se interpreta como "el dato cae ahí el 95 % de las veces" | No, eso sería un **intervalo de predicción** (mucho más ancho). El IC es para el **parámetro**, no para observaciones futuras. |
| Construyo IC asumiendo normalidad con n=8 y datos asimétricos | `t.interval` requiere normalidad o `n` grande. **Fix**: bootstrap (Clase 183). |
| Comparo dos IC: "se solapan, no hay diferencia" | Solapamiento de ICs **no implica** p > 0.05. Pueden solaparse y aún así rechazar la igualdad. **Fix**: testear la diferencia directamente (IC de `μ_a - μ_b`). |

## ❓ Preguntas frecuentes

**❓ ¿Por qué a veces uso z y a veces t?**

z cuando conocés σ poblacional (raro) o `n ≥ 30` (TCL hace que la diferencia sea trivial). t cuando estimás σ con la muestra y `n` es chico. En la práctica moderna, **siempre t** (con `n` grande coincide con z, así que no perdés nada).

**❓ ¿Wilson o Clopper-Pearson para proporciones?**

**Wilson** por default (Agresti & Coull 1998, Brown et al. 2001 lo recomiendan). Clopper-Pearson si necesitás garantizar cobertura ≥ nominal (FDA, ensayos clínicos).

**❓ ¿Bootstrap siempre es mejor?**

No siempre. Si tus supuestos paramétricos se cumplen, t-based es más eficiente (intervalos un poco más cortos). Bootstrap brilla con `n` chico no normal, estadísticos no estándar (mediana, percentil, R²), o estimadores complejos donde no hay fórmula cerrada.

**❓ ¿IC95 % es siempre simétrico?**

Para la media t-based, sí. Para proporciones y bootstrap, **no** — sobre todo cerca de los bordes. Eso es una característica, no un bug: refleja la asimetría real de la distribución muestral.

**❓ ¿Cómo le explico el IC al cliente sin entrar en frecuentismo?**

"Si repitiéramos el experimento muchas veces con muestras del mismo tamaño, el 95 % de los rangos que produciríamos contendrían el valor real. Este rango es uno de esos 95 % en promedio." O directamente: "el valor real está plausiblemente entre L y U; rangos más angostos requieren más datos".

## 🔗 Referencias

- ISLP, **cap. 5** — *Resampling Methods*.
- Bruce & Bruce, **cap. 2** — *Confidence Intervals*.
- Agresti, A. & Coull, B. (1998), *Approximate is Better than 'Exact' for Interval Estimation of Binomial Proportions*, American Statistician.
- Brown, Cai & DasGupta (2001), *Interval Estimation for a Binomial Proportion*, Statistical Science — review de métodos.
- [`statsmodels.stats.proportion.proportion_confint`](https://www.statsmodels.org/v0.14.6/generated/statsmodels.stats.proportion.proportion_confint.html).
- [`scipy.stats.bootstrap`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bootstrap.html) — API moderna.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-182-intervalos-de-confianza-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-182-intervalos-de-confianza-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 183 — Bootstrap y permutation tests](../183-bootstrap-y-permutation-tests/README.md)
