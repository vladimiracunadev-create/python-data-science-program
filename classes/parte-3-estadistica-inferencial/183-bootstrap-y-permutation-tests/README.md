# Clase 183 — Bootstrap y permutation tests

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: ISLP, **cap. 5** *Resampling Methods* + Efron & Tibshirani, *An Introduction to the Bootstrap*. ⏱️ Duración estimada: **85 min**.

> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Sustituir los supuestos paramétricos (normalidad, homocedasticidad, fórmulas cerradas) por **resampling**: el **bootstrap** estima la distribución muestral de cualquier estadístico re-muestreando *con reemplazo*, y los **permutation tests** calculan un p-value re-mezclando etiquetas de tratamiento. Aprender a usar las APIs modernas de scipy (`bootstrap` ≥ 1.7, `permutation_test` ≥ 1.8) y a interpretar las tres variantes de IC bootstrap (percentil, basic, **BCa**).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Implementar bootstrap a mano: `B` resamples con reemplazo del mismo tamaño que la muestra original, calcular el estadístico en cada uno, sacar cuantiles α/2 y 1-α/2.
- Usar `scipy.stats.bootstrap(data, statistic, n_resamples=9_999, method='BCa')` y entender por qué BCa corrige sesgo y asimetría.
- Diseñar un permutation test bilateral con `scipy.stats.permutation_test((a, b), statistic, n_resamples=10_000, alternative='two-sided')`.
- Saber cuándo usar bootstrap (IC de estadísticos no estándar: mediana, R², AUC) vs permutación (p-value de comparación entre grupos sin supuestos).
- Reconocer las limitaciones del bootstrap (muestra muy chica n<20, dependencia temporal — usar block bootstrap).

## 🗺️ Temas

- Intuición del bootstrap: "tratá la muestra como si fuera la población y resampleá".
- Tres intervalos bootstrap: **percentile**, **basic** (reflejado), **BCa** (bias-corrected + accelerated).
- ¿Cuántos resamples? `B = 10_000` para IC95 % (los percentiles 2.5 y 97.5 se estabilizan).
- Permutation test: intercambiar etiquetas de tratamiento bajo `H₀` de "no diferencia".
- Diferencia conceptual: bootstrap estima **variabilidad** del estadístico; permutación produce un **p-value exacto** condicional a los datos.
- Block bootstrap para series temporales (preserva autocorrelación).
- **Complemento moderno**: APIs `scipy.stats.bootstrap` y `permutation_test` (`bootstrap` desde scipy 1.7, `permutation_test` desde 1.8), vectorizadas y con BCa por default.


## 📌 Versión profundizada — 2026

El tema moderno que vivía como complemento dentro de esta clase ahora tiene clase propia dedicada con patrón completo, ejercicios y homework:

- 👉 [Clase 184 — BCa bootstrap y APIs modernas de scipy](../184-bca-bootstrap-scipy-permutation-test-moderno/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Estadístico | Cualquier número calculado con la muestra: media, mediana, AUC. |
| Remuestra | Muestra nueva sacada de tus propios datos. |
| Con reemplazo | Cada dato vuelve a la bolsa, así que puede repetirse. |
| Permutación | Volver a repartir las etiquetas de grupo sin cambiar los valores. |
| p-value | Qué tan raro sería un resultado así si no hubiera efecto. |

**Recorrido de la lección:** el problema → bootstrap → permutaciones a mano → scipy → diferencias entre ambos → diagnóstico → práctica.

### 1. El problema

Para la media existe una fórmula del error estándar. Para la mediana, el percentil 90 o el AUC, la fórmula es incómoda o exige supuestos difíciles de defender. El remuestreo reemplaza la deducción matemática por repetición en la computadora.

### 2. La intuición

No podés volver a la población, pero tu muestra es el mejor retrato que tenés de ella. El **bootstrap** trata ese retrato como si fuera la población y saca muestras de él para ver cuánto se mueve el estadístico.

La **permutación** responde otra pregunta. Si el tratamiento no hace nada, las etiquetas «A» y «B» son adornos intercambiables: mezclarlas debería producir diferencias parecidas a la observada.

### 3. Bootstrap, paso a paso

Datos: `[2, 3, 5, 8, 12]`, media 6.

1. Sacá 5 valores **con reemplazo**.
2. Calculá la media de esa remuestra.
3. Repetí miles de veces.
4. El desvío de esas medias estima el error estándar; sus cuantiles 2.5 % y 97.5 % forman el intervalo percentil.

```python
import numpy as np
from itertools import combinations

muestra = np.array([2.0, 3.0, 5.0, 8.0, 12.0])
rng = np.random.default_rng(0)
for i in range(3):
    r = rng.choice(muestra, size=len(muestra), replace=True)   # con reemplazo
    print(r, r.mean())
```

Las tres primeras remuestras fueron `[12, 8, 5, 3, 3]` (media 6.2), `[2, 2, 2, 2, 12]` (4.0) y `[8, 12, 5, 8, 12]` (9.0). Hay repetidos y ausentes: esa es la fuente de variación. Sin reemplazo siempre obtendrías los mismos cinco datos y la misma media.

```python
boot = rng.choice(muestra, size=(10_000, len(muestra))).mean(axis=1)
print(round(float(muestra.mean()), 2), round(float(boot.std()), 3))
print(np.round(np.quantile(boot, [0.025, 0.975]), 2))   # percentil
```

La salida: media 6.0, error estándar 1.622 e intervalo de 3.0 a 9.4.

![Histograma de diez mil medias bootstrap con los cortes del intervalo percentil](img/distribucion-bootstrap.svg)

El intervalo no es exactamente simétrico alrededor de 6 (baja 3.0 y sube 3.4): refleja la forma de los datos. Con solo 5 observaciones esto sirve para entender el mecanismo, no para confiar en el resultado: la muestra es un retrato demasiado pobre.

**¿Cuántas remuestras?** Más remuestras reducen el ruido de la simulación, pero **no agregan información**. Diez mil remuestras de 5 datos siguen siendo 5 datos.

### 4. Permutación, a mano

Grupo A: `[12, 14, 15]`. Grupo B: `[8, 9, 11]`. La diferencia de medias es `13.667 − 9.333 = 4.333`.

Si no hay efecto, cualquier trío de los 6 valores pudo haber sido «A». Hay 20 tríos posibles, y los podemos recorrer todos:

```python
a, b = np.array([12.0, 14.0, 15.0]), np.array([8.0, 9.0, 11.0])
juntos = np.concatenate([a, b])
observado = a.mean() - b.mean()
difs = []
for idx in combinations(range(6), 3):             # las 20 formas de etiquetar
    grupo_a = juntos[list(idx)]
    resto = np.delete(juntos, list(idx))
    difs.append(grupo_a.mean() - resto.mean())
difs = np.array(difs)
extremos = np.sum(np.abs(difs) >= abs(observado) - 1e-9)   # tolerancia numérica
print(len(difs), round(float(observado), 3), int(extremos), float(extremos / len(difs)))
```

![Las veinte diferencias posibles de medias, con las dos más extremas en rojo](img/permutaciones.svg)

Solo 2 de las 20 diferencias son tan extremas como la observada (esa y su opuesta): `p = 2/20 = 0.10`. Aunque los grupos no se solapan, con 3 datos por lado el p-value no puede bajar de 0.10 en un test bilateral. El tamaño de muestra limita la evidencia posible.

La misma cuenta con scipy:

```python
from scipy import stats

def diferencia(x, y, axis=-1):
    return x.mean(axis=axis) - y.mean(axis=axis)

res = stats.permutation_test((a, b), diferencia, vectorized=True,
                             n_resamples=np.inf, alternative="two-sided")
print(round(float(res.pvalue), 3), len(res.null_distribution))
```

Devuelve `p = 0.1` sobre 20 permutaciones. Con `n_resamples=np.inf` las recorre todas. Con grupos grandes eso es imposible y se sortean, por ejemplo, 9 999; entonces se usa `(extremos + 1) / (n_resamples + 1)`, que cuenta el reparto observado como uno más y evita informar `p = 0`. Scipy calcula el bilateral como el doble de la cola más chica; en distribuciones asimétricas puede diferir de contar valores absolutos.

### 5. No son lo mismo

| | Bootstrap | Permutación |
|---|---|---|
| Pregunta | ¿Cuán precisa es mi estimación? | ¿El resultado es compatible con «no hay efecto»? |
| Cómo remuestrea | Con reemplazo, dentro de cada grupo | Reparte etiquetas, sin reemplazo |
| Entrega | Intervalo y error estándar | p-value |
| Supuesto central | La muestra representa a la población | Etiquetas intercambiables bajo la hipótesis nula |

«Sin supuestos» es una exageración. La permutación contrasta que las observaciones sean intercambiables entre grupos; si los grupos tienen varianzas muy distintas y tamaños desiguales, el p-value de una diferencia de medias no habla solo de las medias.

### 6. Diagnóstico y cuándo no usarlo

- **Resultados que cambian entre corridas:** fijá el generador y subí `n_resamples`.
- **Datos agrupados o temporales:** remuestreá la unidad correcta (usuarios completos, bloques de tiempo). Remuestrear filas sueltas suele dar intervalos demasiado angostos.
- **Datos pareados:** mantené los pares juntos (`paired=True` en `bootstrap`, `permutation_type="samples"` en `permutation_test`).
- **Máximos y percentiles extremos:** el bootstrap común funciona mal; las remuestras no pueden inventar valores que no viste.
- **Histograma bootstrap con pocos picos:** señal de que la muestra es chica o el estadístico es discreto, como la mediana.

La decisión práctica: si querés saber **cuánto**, informá un intervalo; si querés saber **si hay algo**, la permutación ayuda. En un informe conviene incluir ambos y nunca el p-value solo.

El intervalo percentil es el más simple, pero puede quedarse corto en distribuciones asimétricas. En la **clase 184** se ajusta con BCa.

### Practicá antes de los ejercicios

1. ¿Qué pasa si remuestreás sin reemplazo muestras del mismo tamaño?
2. Con grupos de 4 y 4, ¿cuántas formas de repartir las etiquetas hay?
3. Sorteás 9 999 permutaciones y ninguna es tan extrema (test de una cola). ¿Qué p informás?
4. Tenés 200 filas de 20 usuarios. ¿Qué remuestreás?

**Respuestas**

1. Obtenés siempre los mismos datos reordenados: el estadístico no varía.
2. `C(8, 4) = 70`.
3. `1 / 10 000 = 0.0001`, no cero.
4. Los 20 usuarios, con todas sus filas.

### Ideas para llevarte

- Bootstrap mide precisión; permutación contrasta una hipótesis nula.
- Más remuestras no son más datos.
- La unidad que se remuestrea debe respetar cómo se generaron los datos.
- El remuestreo tiene supuestos: representatividad e intercambiabilidad.

## 📖 Definiciones y características

- **Bootstrap (Efron 1979)**: re-muestreo con reemplazo de la muestra original, del mismo tamaño `n`. Cada resample produce un valor del estadístico; el conjunto aproxima la distribución muestral.
- **B (número de resamples)**: 1 000 alcanza para SE; **10 000** para IC95 %; 100 000 para colas o p-values pequeños.
- **Percentile IC**: cuantiles `(α/2, 1-α/2)` de la distribución bootstrap.
- **Basic IC**: `(2·θ̂ - q_{1-α/2}, 2·θ̂ - q_{α/2})`. Refleja respecto al estimador puntual.
- **BCa IC**: percentile ajustado por sesgo (`z₀`) y aceleración (`a`). Default moderno.
- **Permutation test**: bajo `H₀` de no efecto, las etiquetas son intercambiables. Re-mezclar las etiquetas y recalcular el estadístico genera la distribución exacta bajo `H₀`.
- **p-value de permutación**: `(# permutations con |stat| ≥ |stat_obs| + 1) / (n_resamples + 1)`. El `+1` cuenta la asignación observada como una permutación más y evita `p=0`.
- **Block bootstrap**: para series temporales, resamplea bloques contiguos en vez de observaciones individuales. Preserva autocorrelación.

## 📂 Dataset / recursos

- `seaborn.load_dataset('diamonds')`: bootstrap del **mediana del precio** por `cut`.
- Modelos: AUC de un clasificador entrenado — IC bootstrap sobre la AUC en test.
- Librerías: `scipy.stats` (≥ 1.8), `numpy`, `sklearn`.

## 🧪 Ejercicios

1. **Bootstrap a mano**: para `tips.tip`, hacé `B=10_000` resamples con `rng.choice(x, size=len(x), replace=True)`, calculá la media, sacá los cuantiles 2.5 y 97.5. Verificá contra `scipy.stats.bootstrap(..., method='percentile')`.
2. **BCa vs percentile**: con datos lognormales `rng.lognormal(0, 1, 50)`, calculá IC de la mediana con `method='percentile'` y con `method='BCa'`. Comprobá que BCa es asimétrico hacia la cola derecha (refleja la asimetría real).
3. **IC para AUC**: entrenar un `LogisticRegression` en breast cancer, calcular AUC en test. Bootstrap `n_resamples=2_000` sobre `(y_true_test, y_proba_test)` con un statistic que devuelva `roc_auc_score`. Reportar IC95 % BCa.
4. **Permutation test bilateral**: con `tips.tip` por `sex`, ejecutá `scipy.stats.permutation_test` y comparalo con el `mannwhitneyu` de la Clase 180.
5. **Cobertura**: simulá 1 000 datasets de `Exp(1)` con `n=25`. Para cada uno, calculá IC95 % de la mediana con BCa y con percentile. Contá la cobertura empírica. Compará cuál queda más cerca de 95 %; con la mediana la diferencia puede ser mínima.

## 📝 Homework verificable

Sobre `diamonds`:

1. Bootstrap BCa (B=10 000) para la **mediana** de `price` global.
2. Bootstrap BCa para la **diferencia de medianas** entre `cut='Ideal'` y `cut='Fair'`.
3. Permutation test sobre la misma diferencia, p-value.
4. Reportar mediana ± IC95 % BCa por categoría de `cut` (un gráfico con 5 puntos + bigotes).
5. Conclusión en 4 líneas: relacionar el p-value de permutación con el hecho de que el IC de la diferencia no incluye 0.

**Criterio de aceptación**: la diferencia de medianas (Fair − Ideal) tiene IC95 % BCa positivo (Ideal < Fair en precio mediano, contraintuitivo — los diamantes Fair son más grandes), `p` por permutación < 0.001, y la conclusión menciona que IC y p coinciden cualitativamente.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Bootstrap con `n_resamples=100` y conclusiones | Demasiado poco para IC. **Fix**: 10 000 mínimo para IC95 %. |
| Aplico bootstrap a una serie temporal sin block | Asume independencia → IC demasiado angosto. **Fix**: `arch.bootstrap.MovingBlockBootstrap` o stationary bootstrap. |
| Reporto `p=0` en un permutation test | Significa que ninguna permutación produjo un estadístico tan extremo. **Fix**: reportar `p < 1/(n_resamples+1)`. |
| Uso bootstrap para n=8 | Sesga el SE hacia abajo. **Fix**: bootstrap funciona razonable con `n ≥ 20-30`; con menos, IC paramétrico (t) o métodos exactos. |
| Bootstrap del R² da IC negativo | Pasa cuando hay un mal fit; significa que el modelo es peor que la media. **Fix**: revisar el modelo, no el bootstrap. |

## ❓ Preguntas frecuentes

**❓ ¿Bootstrap o cross-validation?**

Distintos objetivos. CV estima el **error de generalización** de un modelo. Bootstrap estima la **variabilidad de un estimador** (cualquiera). Para "qué tan bueno es mi modelo en datos nuevos", CV. Para "qué IC tiene el AUC reportado", bootstrap.

**❓ ¿Por qué BCa no es siempre el default?**

Porque requiere jackknife (n recálculos del estadístico), lo cual es caro para modelos costosos. Para estadísticos baratos (media, mediana), siempre BCa. Para estadísticos caros (AUC de un modelo), percentile o basic puede ser un compromiso aceptable.

**❓ ¿Permutation test es exacto?**

Es **exacto condicional a los datos observados**: si hicieras todas las permutaciones (no una muestra de 10 000), el p-value sería exacto. Con 10 000 permutaciones, el SE del p-value es pequeño (≈ √(p(1-p)/n)).

**❓ ¿Bootstrap funciona para cualquier estadístico?**

No para todos. Falla con estadísticos no suaves (máximo, percentiles extremos en datasets chicos). En esos casos, *subsampling* o *jackknife* son alternativas. Para estadísticos suaves (media, mediana, percentiles centrales, regresión), funciona excelente.

**❓ ¿Y el out-of-bag de Random Forest es bootstrap?**

Sí — Random Forest hace bootstrap sobre filas para cada árbol, y las muestras **no incluidas** (out-of-bag, ≈ 37 % por árbol) se usan para estimar error sin necesidad de CV. Es bootstrap aplicado a ensembles.

## 🔗 Referencias

- ISLP, **cap. 5** — *Resampling Methods*.
- Efron, B. & Tibshirani, R. (1993), *An Introduction to the Bootstrap*, Chapman & Hall.
- Efron, B. (1987), *Better Bootstrap Confidence Intervals*, JASA — paper original de BCa.
- DiCiccio & Efron (1996), *Bootstrap Confidence Intervals*, Statistical Science.
- [`scipy.stats.bootstrap`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bootstrap.html) y [`permutation_test`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.permutation_test.html).
- [arch.bootstrap](https://arch.readthedocs.io/en/latest/bootstrap/bootstrap.html) — block bootstrap para series temporales.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-183-bootstrap-y-permutation-tests-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-183-bootstrap-y-permutation-tests-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 184 — BCa bootstrap y APIs modernas de scipy](../184-bca-bootstrap-scipy-permutation-test-moderno/README.md)
