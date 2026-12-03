# Clase 177 — Effect size dedicado: Cohen's d, Hedges' g, Cliff's δ con pingouin

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: Cohen (1988) + Lakens (2013) + Vallat (2018) pingouin. ⏱️ Duración estimada: **75 min**.

> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Dominar **effect size** —la métrica que el p-value no responde: "cuán grande es la diferencia"—. Cubrir 6 medidas: **Cohen's d** (means, varianzas similares), **Hedges' g** (bias-corrected para n chico), **Glass's Δ** (varianza del control como denominador), **Cliff's δ** (no paramétrico), **r de correlación**, **odds ratio**. Aplicar con `pingouin` en una sola llamada. Reportar correctamente: APA 7 lo exige.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Calcular Cohen's d a mano y con `pingouin.compute_effsize`.
- Aplicar la corrección de Hedges (recomendada cuando n < 50/grupo).
- Interpretar magnitudes (Cohen 1988): 0.2 / 0.5 / 0.8 = small / medium / large.
- Calcular Cliff's δ para datos ordinales / muy asimétricos.
- Reportar effect size con IC95 % bootstrap.
- Diseñar tabla APA-7 con `mean ± SD`, `Cohen's d [95% CI]`, `t`, `p`.

## 🗺️ Temas

- Cohen's d: `(x̄₁ - x̄₂) / s_pooled`.
- Hedges' g: `d · (1 - 3/(4·gl - 1))`.
- Glass's Δ: usar `s_control` como denominator. Útil cuando control y treatment tienen varianza distinta.
- Cliff's δ: probabilistic dominance.
- Effect size para correlación: r (= Pearson) o R².
- Effect size para chi-cuadrado: Cramér's V, phi.
- IC95 % de effect size: bootstrap o fórmulas paramétricas.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Tamaño del efecto | Cuán grande es una diferencia, más allá de cuántos datos juntaste. |
| Desvío combinado | Un desvío promedio de los dos grupos, ponderado por sus tamaños. |
| `d` de Cohen | Diferencia de medias medida en desvíos combinados. |
| `g` de Hedges | `d` corregido por su sesgo en muestras chicas. |
| δ de Cliff | Cuánto más seguido un grupo le gana al otro, par a par. |

**Recorrido de la lección:** el problema → medir en desvíos → cálculo a mano → código → interpretación → intervalo → práctica.

### 1. El problema

Un test dice que dos versiones difieren con `p < 0.001`. ¿Es una mejora enorme o una milésima? El p-value mezcla el tamaño de la diferencia con la cantidad de datos. Para decidir necesitás separar las dos cosas.

### 2. La intuición

Que una persona mida 5 cm más que otra significa algo distinto según cuánto varíen las estaturas del grupo. `d` usa el desvío como regla: "la diferencia equivale a medio desvío". Así se pueden comparar escalas distintas. δ de Cliff usa otra regla: enfrentás cada persona de un grupo con cada una del otro y contás quién gana.

### 3. Un ejemplo a mano

Control `A = [2, 4, 6]`, tratamiento `B = [5, 7, 9]`.

1. Medias: 4 y 7; diferencia 3.
2. Varianzas muestrales: 4 y 4; desvío combinado `√4 = 2`.
3. `d = 3 / 2 = 1.5`.
4. Corrección de Hedges con `gl = 4`: `1 − 3/(4·4 − 1) = 0.8`; `g = 1.2`.
5. Cliff: de los 9 pares `(b, a)`, `b` gana en 8 y pierde en 1 (`5 < 6`). `δ = (8 − 1)/9 = 0.778`.

La proporción de pares ganados por B, `8/9 = 0.889`, es el *common language effect size* cuando no hay empates; por eso `δ = 2·0.889 − 1`.

### 4. El mismo ejemplo en código

Escribimos las fórmulas con NumPy para ver cada pieza; `pingouin` ofrece funciones hechas para varias de ellas.

```python
import numpy as np

def cohen_d(x, y):
    nx, ny = len(x), len(y)
    sp2 = ((nx - 1) * np.var(x, ddof=1) + (ny - 1) * np.var(y, ddof=1)) / (nx + ny - 2)
    return (np.mean(x) - np.mean(y)) / np.sqrt(sp2)

def cliff_delta(x, y):
    signos = np.sign(np.subtract.outer(x, y))    # +1 gana x, -1 gana y, 0 empate
    return signos.mean()

A = np.array([2, 4, 6])
B = np.array([5, 7, 9])
d = cohen_d(B, A)
g = d * (1 - 3 / (4 * (len(A) + len(B) - 2) - 1))
print(round(d, 3), round(g, 3), round(cliff_delta(B, A), 3))
```

El orden de los argumentos fija el signo: acá positivo significa que B es mayor.

### 5. Qué significa un `d`

Si ambas poblaciones son normales con igual desvío, cada `d` se traduce en probabilidades:

```python
from scipy import stats

for d_teo in [0.2, 0.5, 0.8]:
    u3 = stats.norm.cdf(d_teo)                  # supera la mediana del control
    cles = stats.norm.cdf(d_teo / np.sqrt(2))   # gana en un par al azar
    print(d_teo, round(u3, 3), round(cles, 3))
```

| `d` | Tratados que superan la mediana del control | Probabilidad de ganar un par |
|---|---|---|
| 0.2 | 57.9 % | 55.6 % |
| 0.5 | 69.1 % | 63.8 % |
| 0.8 | 78.8 % | 71.4 % |

![Dos curvas normales separadas por d igual a 0,2 y 0,8](img/solapamiento.svg)

Incluso con un efecto "grande" las curvas se superponen mucho: un promedio mayor no dice que cada individuo mejore.

### 6. Con pocos datos, el intervalo manda

El **bootstrap** repite el cálculo sobre muestras tomadas con reposición de tus propios datos. El rango central de esos valores muestra la incertidumbre (se estudia en la clase 183).

```python
rng = np.random.default_rng(42)
control = rng.normal(100, 15, 25)
trat = rng.normal(108, 15, 25)

boot = [cohen_d(rng.choice(trat, 25), rng.choice(control, 25)) for _ in range(5000)]
bajo, alto = np.percentile(boot, [2.5, 97.5])
print(round(cohen_d(trat, control), 2), round(bajo, 2), round(alto, 2))
```

Con 25 por grupo se obtiene `d = 1.03` e intervalo `[0.52, 1.59]`: compatible tanto con un efecto mediano como con uno enorme. El efecto con el que se generaron los datos es `8/15 = 0.53`, así que la estimación puntual salió casi al doble. Informar solo "1.03" ocultaría esa incertidumbre.

![Intervalo aproximado de d para 25, 100 y 400 observaciones por grupo](img/ic-efecto.svg)

La figura usa la fórmula aproximada del error estándar de `d` para un efecto de 0.5: al cuadruplicar los datos, el intervalo se reduce más o menos a la mitad.

### 7. Diagnóstico, cuándo usar cada uno y qué sigue

1. **¿Hay outliers o escala ordinal?** Usá δ de Cliff.
2. **¿Los desvíos difieren mucho?** El desvío combinado es poco representativo; Glass divide por el del control.
3. **¿El diseño es pareado?** Hay varias definiciones de `d` pareado; decí cuál usaste.
4. **¿El negocio no entiende "0.3 desvíos"?** Agregá la diferencia en unidades originales.

Las etiquetas 0.2, 0.5 y 0.8 son orientativas. En la **clase 178** pasamos a variables categóricas, donde una medida de efecto es la V de Cramér.

### Practicá antes de los ejercicios

1. Si multiplicás todos los datos por 100, ¿cambia `d`?
2. ¿Qué vale δ si todos los de B superan a todos los de A?
3. Con 10.000 por grupo, ¿difieren mucho `d` y `g`?
4. ¿`d = 0.05` con `p < 0.001` es contradictorio?

**Respuestas**

1. No: diferencia y desvío se escalan igual.
2. `δ = 1` (en el orden B contra A).
3. No: el factor de corrección es prácticamente 1.
4. No: una muestra grande permite detectar un efecto muy chico.

### Ideas para llevarte

- El p-value habla de evidencia; el efecto, de magnitud.
- Indicá siempre qué medida y qué orden de grupos usaste.
- Un efecto sin intervalo está incompleto.
- δ de Cliff depende solo del orden de los datos.

## 📖 Definiciones y características

- **Cohen's d**: estándar para 2 grupos independientes.
- **`s_pooled`**: `sqrt(((n1-1)·s1² + (n2-1)·s2²) / (n1+n2-2))`.
- **Hedges' g**: corrección para muestras chicas; siempre menor que d en valor absoluto.
- **Cliff's δ**: en `[-1, 1]`. Interpretación Romano (2006): < 0.147 negligible, < 0.33 small, < 0.474 medium, ≥ 0.474 large.
- **CLES (Common Language Effect Size)**: P(rand X > rand Y). Más interpretable para no-técnicos.

## 📂 Dataset / recursos

- `seaborn.load_dataset('tips')`.
- Librerías: `pingouin`, `scipy.stats`, `numpy`.

## 🧪 Ejercicios

1. **Cohen's d a mano**: para `tip` por `sex`, calcular manualmente con `s_pooled`.
2. **`pingouin.compute_effsize`**: verificar contra cálculo manual. Probar `eftype='cohen' | 'hedges' | 'glass' | 'CLES'`.
3. **Hedges' g**: con n=10 por grupo, ver diferencia entre d y g (Hedges < d).
4. **Cliff's δ**: para datos Likert ordinales o muy asimétricos, calcular y interpretar.
5. **Effect size + IC**: bootstrap del Cohen's d → IC95 %.

## 📝 Homework verificable

Análisis estadístico riguroso de `tips`:

1. Comparar `tip` por `time` (Lunch/Dinner) y por `day`.
2. Reportar Cohen's d (o Hedges' g si n < 30) con IC95 % bootstrap.
3. Para `day` (4 niveles), reportar partial η² del ANOVA.
4. Conclusión APA-7 estilo: "M ± SD, t(df) = X, p = Y, d [95% CI]".

**Criterio de aceptación**: tabla bien formada con todas las columnas; conclusión no usa solo p-value.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Reportar solo `p < 0.05` | Mala práctica desde 1999. **Fix**: agregar effect size con IC. |
| Cohen's d sobre datos muy asimétricos | Sesgado. **Fix**: Cliff's δ. |
| Mismo Cohen's d en 2 estudios sin contexto | Magnitudes 0.2/0.5/0.8 son orientativas — depende del dominio. **Fix**: comparar contra meta-analyses del campo. |
| Effect size sin IC | Incompleto. **Fix**: bootstrap CI. |
| Confundir d con η² | Distintos rangos y significados. **Fix**: d para 2 grupos, η² para ANOVA. |

## ❓ Preguntas frecuentes

**❓ Cohen's d o Hedges' g?**

Hedges siempre si n < 50/grupo. Para n grande son indistinguibles.

**❓ Magnitudes 0.2/0.5/0.8 son universales?**

No. Son orientación. En medicina pueden ser muy distintas. Reporte tu d, dejá que el lector compare con su literatura.

**❓ CLES interpretable?**

Sí — "65 % chance que una persona random del grupo A tenga mayor valor que una random del B". Comunicable a no-técnicos.

**❓ Effect size para A/B testing?**

Sí — Cohen's h para proporciones, Cohen's d para continuous. Ver clase 185.

**❓ Effect size negativo?**

Solo indica dirección. La magnitud `|d|` es lo que se interpreta.

## 🔗 Referencias

- Cohen (1988), *Statistical Power Analysis for the Behavioral Sciences*.
- Lakens (2013), *Calculating and reporting effect sizes to facilitate cumulative science*, Frontiers in Psychology.
- Romano et al. (2006), *Cliff's δ interpretation*.
- [pingouin docs](https://pingouin-stats.org/).
- APA Publication Manual 7th ed.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-177-effect-size-cohen-d-hedges-g-cliff-delta-pingouin-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-177-effect-size-cohen-d-hedges-g-cliff-delta-pingouin-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 178 — Test chi-cuadrado de independencia y bondad de ajuste](../178-test-chi-cuadrado-de-independencia-y-bondad-de-ajuste/README.md)
