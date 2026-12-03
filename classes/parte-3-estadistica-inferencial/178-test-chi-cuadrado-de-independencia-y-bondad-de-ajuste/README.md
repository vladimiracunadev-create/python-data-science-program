# Clase 178 — Test chi-cuadrado de independencia y bondad de ajuste

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: ISLP, **cap. 4** + Bruce & Bruce, **cap. 3** *Chi-Square Test*. ⏱️ Duración estimada: **70 min**.

> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Aplicar el test **chi-cuadrado de Pearson** en sus dos formas: (a) **independencia** en una tabla de contingencia de dos variables categóricas, y (b) **bondad de ajuste** entre una distribución observada y una teórica. Reconocer cuándo el test es válido (frecuencias esperadas ≥ 5 por celda) y cuándo hay que recurrir a **Fisher exact** o a la simulación de Monte Carlo.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Construir una tabla de contingencia con `pd.crosstab` y aplicar `scipy.stats.chi2_contingency` interpretando `chi2`, `dof`, `pvalue` y `expected`.
- Verificar el supuesto de **frecuencias esperadas mínimas** (regla de Cochran: ≥ 5 en ≥ 80 % de celdas).
- Decidir entre chi-cuadrado, **Fisher exact** (`scipy.stats.fisher_exact`, tablas 2×2 con conteos chicos) y **chi-cuadrado con simulación** (`method=scipy.stats.MonteCarloMethod()` con `correction=False`).
- Calcular **Cramér's V** como effect size para tablas r×c (análogo al Cohen's d categórico).
- Aplicar bondad de ajuste con `scipy.stats.chisquare` para validar dados, ruedas de roulette o conteos en bins.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Tablas de contingencia | Estructura natural de datos categóricos cruzados. |
| 2 | Estadístico χ² = Σ (O - E)² / E | Lo que mide el test: distancia entre observado y esperado bajo independencia. |
| 3 | Grados de libertad `(r-1)·(c-1)` | Determinan la distribución de referencia. |
| 4 | Supuesto de E ≥ 5 (Cochran) | Si se viola, el p-value asintótico es incorrecto. |
| 5 | Fisher exact para 2×2 con n chico | Alternativa exacta cuando chi² no sirve. |
| 6 | Cramér's V | Effect size — qué tan fuerte es la asociación. |
| 7 | Bondad de ajuste vs independencia | Misma fórmula, distinto problema. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Tabla de contingencia | Conteos de cada combinación de dos categorías. |
| Observado (`O`) | Lo que contaste. |
| Esperado (`E`) | Lo que contarías en promedio si `H₀` fuera cierta. |
| χ² | Suma de las discrepancias `(O − E)² / E`. |
| V de Cramér | Fuerza de la asociación, de 0 a 1. |

**Recorrido de la lección:** el problema → observado contra esperado → cuenta a mano → código → bondad de ajuste → pocos datos → práctica.

### 1. El problema

De 100 personas que vieron el diseño A compraron 30; de 100 que vieron B, 45. Las variables son categorías (diseño, compra). La pregunta es si compra y diseño están relacionados o si una diferencia así aparece fácilmente por azar.

### 2. La intuición

Primero imaginá el mundo donde no hay relación: la tasa global de compra es `75/200 = 37.5 %` y debería repetirse en ambos diseños. Eso da la tabla esperada. Después medís cuánto se aleja tu tabla de ese mundo. Dividir por `E` pone cada desvío en proporción: errar por 7 pesa más si esperabas 10 que si esperabas 1000.

### 3. Cuenta a mano

| | Compra | No compra | Total |
|---|---|---|---|
| A | 30 (E = 37.5) | 70 (E = 62.5) | 100 |
| B | 45 (E = 37.5) | 55 (E = 62.5) | 100 |
| Total | 75 | 125 | 200 |

1. Cada `E = total de fila · total de columna / n`. Para A y compra: `100·75/200 = 37.5`.
2. Cada diferencia vale `±7.5`; su cuadrado, `56.25`.
3. `χ² = 56.25/37.5 + 56.25/62.5 + 56.25/37.5 + 56.25/62.5 = 4.8`.
4. `gl = (2−1)·(2−1) = 1`.
5. `V = √(4.8 / (200·1)) = 0.155`.

![Barras de conteos observados y esperados en las cuatro celdas](img/observado-esperado.svg)

### 4. El mismo ejemplo en código

```python
import numpy as np
from scipy import stats

tabla = np.array([[30, 70], [45, 55]])
sin = stats.chi2_contingency(tabla, correction=False)
con = stats.chi2_contingency(tabla)              # Yates por defecto en 2x2
print(sin.expected_freq)
print(round(sin.statistic, 2), round(sin.pvalue, 4))
print(round(con.statistic, 2), round(con.pvalue, 4))
print(round(np.sqrt(sin.statistic / tabla.sum()), 3))
```

Sin corrección da 4.8 y `p = 0.0285`, como a mano. Con la corrección de Yates da 4.18 y `p = 0.041`. Si tu cuenta no coincide con SciPy en una tabla 2×2, esa es la razón habitual.

El test no dice qué celda explica la diferencia ni en qué dirección: mirá las proporciones (30 % contra 45 %).

### 5. Bondad de ajuste: una sola variable

Acá los esperados no salen de la tabla sino de una teoría, por ejemplo un dado justo.

```python
rng = np.random.default_rng(7)
caras = rng.choice(6, size=600, p=[0.18, 0.16, 0.17, 0.17, 0.16, 0.16])
obs = np.bincount(caras, minlength=6)
res = stats.chisquare(obs, f_exp=np.full(6, 100))
print(obs, round(res.statistic, 2), round(res.pvalue, 3))
```

Los conteos son `[99 96 99 115 101 90]`, con `χ² = 3.44` y `p = 0.632`. El dado simulado **sí** está cargado y aun así no rechazamos al 5 %: 600 tiradas no bastan para detectar con seguridad un sesgo tan chico. No rechazar no prueba que sea justo.

### 6. Cuando las celdas son chicas

El p-value usual aproxima conteos discretos con una curva continua. La aproximación empeora cuando los esperados son bajos.

```python
chica = np.array([[7, 1], [2, 6]])
asint = stats.chi2_contingency(chica, correction=False)
fisher = stats.fisher_exact(chica)
print(asint.expected_freq.min(), round(asint.pvalue, 4), round(fisher.pvalue, 4))

simulado = stats.chi2_contingency(
    chica, correction=False,
    method=stats.MonteCarloMethod(n_resamples=9999, rng=np.random.default_rng(0)))
print(round(simulado.pvalue, 3))
```

El mínimo esperado es 3.5. El chi-cuadrado sin corrección da `p = 0.0117`, Fisher `0.0406` y la simulación `0.043`. Acá la aproximación exagera la evidencia. El argumento `method=` requiere una versión reciente de SciPy y `correction=False`.

![Densidad chi cuadrado con 1 grado de libertad y área de la cola desde 4,8](img/cola-chi2.svg)

La figura corresponde al ejemplo principal: el p-value es el área a la derecha de 4.8.

### 7. Diagnóstico, cuándo usarlo y qué sigue

1. **¿Pasaste porcentajes en vez de conteos?** El resultado no tiene sentido; usá frecuencias.
2. **¿La misma persona aparece en varias celdas?** Falla la independencia; para pares binarios existe McNemar.
3. **¿Hay muchos esperados menores que 5?** Fisher o simulación.
4. **¿`n` enorme?** Mirá V además del p-value.

En la **clase 179** volvemos a variables numéricas, ahora con tres o más grupos.

### Practicá antes de los ejercicios

1. ¿Cuántos gl tiene una tabla 3×4?
2. Si duplicás todos los conteos, ¿qué les pasa a χ² y a V?
3. ¿Qué significa un χ² de 0?
4. En un dado de 6 caras con 60 tiradas, ¿cuál es cada esperado?

**Respuestas**

1. `2·3 = 6`.
2. χ² se duplica y V no cambia (sin corrección).
3. Observados y esperados coinciden exactamente.
4. 10.

### Ideas para llevarte

- El chi-cuadrado compara conteos observados con los que predice `H₀`.
- La validez depende de los esperados, no de los observados.
- p-value y V responden preguntas distintas.
- Las observaciones deben ser independientes.

## 📖 Definiciones y características

- **Tabla de contingencia**: matriz r×c donde `O_{ij}` es la frecuencia observada del cruce (fila i, columna j).
- **Frecuencia esperada bajo independencia**: `E_{ij} = (row_i_total · col_j_total) / n`. Es lo que esperaríamos si las dos variables fueran independientes.
- **Estadístico χ²**: `Σ (O_{ij} - E_{ij})² / E_{ij}`. Sigue χ² con `(r-1)·(c-1)` gl si las E son suficientemente grandes.
- **Test de independencia**: `H₀`: las variables categóricas son independientes. Se aplica a una tabla cruzada de dos variables.
- **Test de bondad de ajuste**: `H₀`: la muestra proviene de una distribución teórica especificada. Las E vienen de la distribución teórica, no del producto de marginales.
- **Cochran's rule**: el test asintótico es válido si **todas las E ≥ 1** y **al menos 80 % de las celdas tienen E ≥ 5**. Si no, usar Fisher (2×2) o Monte Carlo (>2×2).
- **Fisher exact test**: calcula el p-value exacto enumerando todas las tablas con las mismas marginales. Computacionalmente caro para n grande.
- **Cramér's V**: `V = √(χ² / (n · min(r-1, c-1)))`. Va de 0 a 1. Interpretación cualitativa con `min(r-1, c-1) = 1`: 0.1 small, 0.3 medium, 0.5 large (Cohen 1988).
- **Test de homogeneidad**: matemáticamente idéntico al de independencia, pero el diseño muestral es distinto (se fijan los marginales de una variable). El cálculo y la interpretación práctica son los mismos.

## 📂 Dataset / recursos

- `seaborn.load_dataset('titanic')`: cruzar `survived` × `class` o `survived` × `sex`.
- `seaborn.load_dataset('tips')`: `smoker` × `day`.
- Bondad de ajuste: simular tiradas de un dado posiblemente cargado y testear contra distribución uniforme.
- Librerías: `pandas`, `scipy.stats`, `pingouin` (que tiene `pg.chi2_independence` con Cramér's V incluido).

## 🧪 Ejercicios

1. **Tabla cruzada**: `pd.crosstab(titanic.survived, titanic['class'])`. Aplicá `chi2, p, dof, expected = scipy.stats.chi2_contingency(tabla)`. Reportá los cuatro valores e interpretá.
2. **Effect size**: calculá Cramér's V manualmente: `V = sqrt(chi2 / (n * min(r-1, c-1)))`. Verificá contra `pingouin.chi2_independence(titanic, x='survived', y='class')`.
3. **Cochran check**: imprimí la matriz `expected` y contá cuántas celdas tienen `E < 5`. Si supera el 20 %, recalculá con `chi2_contingency(tabla, lambda_='log-likelihood')` (G-test; compará, pero no resuelve el problema de las celdas chicas: para eso usá simulación).
4. **Fisher exact (2×2)**: tomá la subtabla `survived × sex` y aplicá `scipy.stats.fisher_exact(tabla_2x2)`. Comparalo con chi-cuadrado.
5. **Bondad de ajuste**: simulá `rng = np.random.default_rng(7); tiros = rng.choice([1,2,3,4,5,6], size=600, p=[0.18, 0.16, 0.17, 0.17, 0.16, 0.16])`. Hipótesis: el dado es justo (p uniforme). Aplicá `scipy.stats.chisquare(observado, f_exp=esperado)` con `esperado = [100]*6`. ¿Rechazás `H₀`?

## 📝 Homework verificable

Notebook que sobre `titanic`:

1. Cruza `survived × class` y `survived × sex` por separado.
2. Para cada cruce: chi², gl, p-value, Cramér's V.
3. Identifica cuál de los dos tiene **asociación más fuerte** (mayor V) y cuál tiene **evidencia estadística más fuerte** (menor p).
4. En 3 líneas, explica por qué `p` y `V` pueden ordenar distinto cuando `n` cambia entre comparaciones.

**Criterio de aceptación**: ambos tests deben rechazar `H₀` al 5 %; Cramér's V debe ser mayor para `sex` que para `class`; la conclusión debe distinguir tamaño de efecto de evidencia.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `expected` tiene celdas con valores `< 5` y reporto el chi² igual | El p-value asintótico no es confiable. **Fix**: Fisher exact (2×2) o simulación (`method=scipy.stats.MonteCarloMethod()` con `correction=False`). |
| Aplico chi² sobre una columna numérica continua | Chi² es solo para categóricas / conteos. **Fix**: binnear primero (`pd.cut`) o usar Kolmogorov-Smirnov (Clase 175). |
| Confundo "asociación" con "causalidad" porque `p < 0.05` | Chi² detecta dependencia estadística, no relaciones causales. Cualquier confounder puede generarla. **Fix**: ver Clase 188 (DAGs y confounders). |
| Reporto solo `p < 0.05` con `n = 10⁵` y declaro "fuerte asociación" | Con n gigante, asociaciones triviales son significativas. **Fix**: Cramér's V — si V < 0.1, la asociación es débil aunque el p sea minúsculo. |
| Bondad de ajuste con `f_exp` proporcional pero no sumando al total | `chisquare(obs, f_exp)` requiere que `f_exp.sum() == obs.sum()` (frecuencias absolutas). **Fix**: escalar `f_exp = p_teorica * obs.sum()`. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo Fisher exact y cuándo chi-cuadrado?**

Fisher cuando alguna E < 5 en una tabla 2×2. Para tablas mayores, Fisher es costoso; mejor usar Monte Carlo simulation (`scipy.stats.chi2_contingency(..., correction=False, method=scipy.stats.MonteCarloMethod())`, en versiones recientes de SciPy).

**❓ ¿Qué es la corrección de Yates?**

Para tablas 2×2, resta 0.5 al `|O - E|` antes de elevar al cuadrado. Hace el test más conservador. `scipy.stats.chi2_contingency` la aplica por default en 2×2 (`correction=True`). En la práctica, con n moderado, casi no cambia el p-value.

**❓ ¿Por qué `dof = (r-1)·(c-1)`?**

Porque al fijar los totales marginales (r+c-1 restricciones), solo `(r-1)·(c-1)` celdas son libres de variar — las otras quedan determinadas por aritmética.

**❓ ¿G-test es mejor que chi-cuadrado?**

Asintóticamente equivalentes, pero con celdas chicas el G-test no es mejor (suele aproximar peor que Pearson); su ventaja es que se generaliza (es el log-likelihood ratio test). En scipy: `chi2_contingency(tabla, lambda_='log-likelihood')`.

**❓ ¿Puedo usar chi-cuadrado para validar la salida de un modelo de clasificación?**

Sí — `crosstab(y_true, y_pred)` da la **confusion matrix**, y un chi² sobre esa tabla testea si la predicción es independiente de la verdad (`H₀`: clasificador trivial). Pero ojo: prefieres métricas específicas (accuracy, F1, Kappa de Cohen) — chi² no captura el balance de clases.

## 🔗 Referencias

- ISLP, **cap. 4** — *Classification*, parte sobre datos categóricos.
- Bruce & Bruce, **cap. 3** — sección *Chi-Square Test*.
- Cochran, W.G. (1954), *Some Methods for Strengthening the Common χ² Tests*, Biometrics.
- [`scipy.stats.chi2_contingency`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi2_contingency.html) y [`fisher_exact`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisher_exact.html).
- [pingouin.chi2_independence](https://pingouin-stats.org/generated/pingouin.chi2_independence.html) — reporta Cramér's V automáticamente.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-178-test-chi-cuadrado-de-independencia-y-bondad-de-ajuste-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-178-test-chi-cuadrado-de-independencia-y-bondad-de-ajuste-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 179 — ANOVA (one-way, two-way)](../179-anova-one-way-two-way/README.md)
