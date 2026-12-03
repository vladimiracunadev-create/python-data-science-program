# Clase 176 — Test t (una muestra, dos muestras, pareado)

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: ISLP, **cap. 13** + Bruce & Bruce, **cap. 3** *Statistical Experiments and Significance Testing*. ⏱️ Duración estimada: **80 min**.

> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Que el alumno aplique correctamente las tres variantes del test t —**una muestra, dos muestras independientes (Welch por default), pareado**—, distinga **hipótesis nula y alternativa**, lea **p-value e intervalo de confianza** de la salida de `scipy.stats` y `pingouin`, y aprenda a reportar **effect size** (Cohen's d, Hedges' g) junto con el p-value para no caer en la trampa de "significativo pero irrelevante".

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Formular `H₀` y `H₁` (bilateral / unilateral) para un problema concreto y elegir la variante correcta del test t.
- Ejecutar `scipy.stats.ttest_1samp`, `ttest_ind(equal_var=False)` y `ttest_rel`, interpretando el `statistic`, `pvalue` y el atributo `.confidence_interval()` (scipy ≥ 1.10).
- Verificar supuestos: normalidad por grupo (Shapiro / Q-Q plot) o invocar TCL si `n ≥ 30`.
- Decidir entre test **bilateral vs unilateral** sin caer en *p-hacking* (la dirección debe estar fijada antes de mirar los datos).
- Reportar **effect size**: Cohen's `d`, Hedges' `g` corregido para muestras chicas, y su interpretación cualitativa (small/medium/large).

## 🗺️ Temas

- `H₀` / `H₁`, errores tipo I (α) y tipo II (β).
- Test t de una muestra: `t = (x̄ - μ₀) / (s/√n)`, gl `= n - 1`.
- Test t de dos muestras independientes: **Welch** (varianzas distintas, default moderno) vs Student (varianzas iguales — supuesto fuerte, casi nunca correcto).
- Test t pareado (mismo sujeto antes/después).
- p-value: probabilidad bajo `H₀` de observar algo *al menos tan extremo*. NO es `P(H₀ | datos)`.
- Intervalo de confianza al 95 % como complemento del p-value.
- **Complemento moderno**: effect size (Cohen's d, Hedges' g, Cliff's δ) — la pregunta "¿es relevante?" que el p-value no responde.

## 📌 Versión profundizada — 2026

El tema moderno que antes vivía como complemento dentro de esta clase ahora tiene su(s) clase(s) propia(s) con patrón completo, ejercicios y homework:

- 👉 [Clase 177 — Effect size dedicado: Cohen's d, Hedges' g, Cliff's δ con pingouin](../177-effect-size-cohen-d-hedges-g-cliff-delta-pingouin/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| `H₀` | La hipótesis de "no hay diferencia" que ponemos a prueba. |
| Error estándar | Cuánto variaría la media si repitieras el muestreo: `s/√n`. |
| Estadístico `t` | La diferencia observada medida en errores estándar. |
| p-value | Probabilidad, si `H₀` es cierta, de un `t` tan extremo o más. |
| Grados de libertad (gl) | Cuánta información queda para estimar la variabilidad. |

**Recorrido de la lección:** el problema → señal sobre ruido → cálculo a mano → pareado o independiente → relevancia → práctica.

### 1. El problema

El tiempo medio de entrega era 30 minutos y esta semana, con 5 pedidos, dio 33. ¿Empeoró el servicio o es la variación normal? Mirar solo la diferencia no alcanza: 3 minutos son mucho si las entregas casi no varían y poco si varían 20 minutos.

### 2. La intuición

Es como escuchar una voz en una sala. La **señal** es la diferencia de medias; el **ruido** es el error estándar. El test t calcula `señal / ruido`. Una voz en una sala silenciosa se reconoce; la misma voz en un concierto, no. Juntar más datos baja el ruido.

### 3. Un ejemplo a mano

Entregas: `31, 35, 32, 34, 33`. Queremos probar `H₀: μ = 30`.

1. Media: `165 / 5 = 33`.
2. Desvíos: `−2, 2, −1, 1, 0`; la suma de cuadrados es 10.
3. Varianza: `10 / 4 = 2.5`; desvío `s = 1.581`.
4. Error estándar: `1.581 / √5 = 0.707`.
5. `t = (33 − 30) / 0.707 = 4.24`, con `gl = 4`.

Con 4 grados de libertad, el valor crítico bilateral al 5 % es 2.776. Como `4.24 > 2.776`, rechazamos `H₀`.

![Distribución t con 4 grados de libertad, regiones de rechazo y estadístico observado 4,24](img/t-region.svg)

### 4. El mismo ejemplo en código

```python
import numpy as np
from scipy import stats

x = np.array([31, 35, 32, 34, 33])
res = stats.ttest_1samp(x, popmean=30)
ic = res.confidence_interval()                      # IC 95 % de la media
print(round(res.statistic, 3), round(res.pvalue, 4))
print(round(ic.low, 2), round(ic.high, 2))
print(round(stats.t.ppf(0.975, df=4), 3))           # valor crítico
```

El resultado es `t = 4.243`, `p = 0.0132` e IC `[31.04, 34.96]`. El intervalo no contiene 30, la misma conclusión que el p-value, pero además muestra qué medias son compatibles con los datos.

### 5. Independientes o pareados: lo decide el diseño

Medimos la presión de 30 personas antes y después de un fármaco. Cada persona tiene su propio nivel base, y esa variación entre personas es ruido que podemos eliminar restando dentro de cada par.

```python
rng = np.random.default_rng(0)
antes = rng.normal(140, 12, 30)
despues = antes - rng.normal(5, 3, 30)

pareado = stats.ttest_rel(antes, despues)
mal = stats.ttest_ind(antes, despues, equal_var=False)   # ignora el pareo
dif = antes - despues
print(round(dif.mean(), 2), round(dif.std(ddof=1), 2))
print(f"pareado p={pareado.pvalue:.1e}   independiente p={mal.pvalue:.3f}")
```

La diferencia media es 5.83 con desvío 2.86. El test pareado da `p = 5.0e-12`; tratar los grupos como independientes da `p = 0.036`, una evidencia muchísimo más débil. Los datos son los mismos: cambió cuánto ruido se compara con la señal.

![Líneas que unen la presión antes y después de cada persona](img/pareado.svg)

Los niveles de partida están muy dispersos, pero las 30 líneas bajan.

**Welch** (`equal_var=False`) es la elección habitual para dos grupos distintos: estima cada varianza por separado y ajusta los grados de libertad.

### 6. Significativo no es lo mismo que importante

```python
rng = np.random.default_rng(42)
a = rng.normal(100, 15, 10_000)
b = rng.normal(100.5, 15, 10_000)
d = (b.mean() - a.mean()) / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2)
print(f"p={stats.ttest_ind(b, a, equal_var=False).pvalue:.1e}  d={d:.3f}")
```

Sale `p = 6.8e-06` con `d = 0.064`. La muestra grande detecta una diferencia diminuta. En esta corrida la diferencia observada además superó a la real (`d` verdadero `= 0.033`), algo que puede pasar por azar.

### 7. Diagnóstico, cuándo usarlo y qué sigue

1. **¿El mismo sujeto aparece en los dos grupos?** Usá el test pareado.
2. **¿Hay outliers o fuerte asimetría con pocos datos?** Mirá los datos antes; considerá la clase 180 o bootstrap (clase 183).
3. **¿Las observaciones dependen entre sí** (varias compras por cliente)? El error estándar sale demasiado chico; agregá por unidad.
4. **¿Probaste muchas métricas?** Corregí por comparaciones múltiples (clase 181).

No uses este test para más de dos grupos comparándolos de a pares. En la **clase 177** medimos el tamaño del efecto.

### Practicá antes de los ejercicios

1. Si la media y `s` no cambian y `n` se multiplica por 4, ¿qué le pasa a `t`?
2. ¿`p = 0.03` significa que hay 3 % de probabilidad de que `H₀` sea cierta?
3. Un IC 95 % de la diferencia es `[−1, 8]`. ¿Rechazás al 5 %?
4. Comparás las ventas de las mismas 12 tiendas en dos meses. ¿Qué test usás?

**Respuestas**

1. Se duplica, porque el error estándar se reduce a la mitad.
2. No. El p-value se calcula suponiendo que `H₀` es cierta.
3. No, porque contiene el 0; tampoco demuestra que la diferencia sea nula.
4. El pareado, `ttest_rel`.

### Ideas para llevarte

- `t` es diferencia dividida por su incertidumbre.
- El diseño decide si el test es pareado.
- Reportá el intervalo y el tamaño del efecto junto al p-value.
- No rechazar `H₀` no prueba que sea verdadera.
- La dirección de un test unilateral se fija antes de ver los datos.

## 📖 Definiciones y características

- **Hipótesis nula `H₀`**: la afirmación "conservadora" — no hay diferencia, o la diferencia es 0. Se busca **rechazarla**, no probarla.
- **Hipótesis alternativa `H₁`**: lo que querés demostrar. Bilateral (`≠`) o unilateral (`>`, `<`).
- **p-value**: `P(estadístico al menos tan extremo como el observado | H₀ verdadera)`. Si `p < α`, rechazo `H₀`. NO es la probabilidad de que `H₀` sea verdadera.
- **α (alpha)**: probabilidad máxima de error tipo I (rechazar `H₀` siendo verdadera). Convencional: `0.05`. Para problemas críticos: `0.01` o `0.001`.
- **β (beta)**: probabilidad de error tipo II (no rechazar `H₀` siendo falsa). Poder = `1 - β` (Clase 185).
- **Welch's t-test**: variante que no asume varianzas iguales. Es el **default razonable**. `equal_var=True` (Student clásico) es legacy.
- **Test pareado**: cuando cada observación de un grupo tiene su "par" en el otro (mismo paciente antes/después, misma página web con/sin cambio). Reduce varianza al diferenciar dentro del par.
- **Cohen's d**: magnitud estandarizada de la diferencia. `d = 0.2/0.5/0.8` → small/medium/large.
- **`alternative='greater'`**: unilateral derecho. Solo legítimo si la dirección la fijaste **antes** de ver los datos.

## 📂 Dataset / recursos

- `seaborn.load_dataset('tips')`: comparar `tip` entre `sex='Male'` vs `'Female'`, o `time='Lunch'` vs `'Dinner'`.
- Para pareado: simular un dataset *antes/después* con `numpy.random.default_rng` (presión arterial pre/post fármaco).
- Librerías: `scipy.stats`, `pingouin` (`pip install pingouin`), `seaborn`.

## 🧪 Ejercicios

1. **Una muestra**: con `tips.total_bill`, testá `H₀: μ = 20` vs `H₁: μ ≠ 20` con `scipy.stats.ttest_1samp(tips.total_bill, popmean=20)`. Reportá t, p y el IC95 % (`.confidence_interval()`).
2. **Dos muestras (Welch)**: testá si `tip` difiere entre `sex='Male'` y `sex='Female'` con `ttest_ind(equal_var=False)`. Calculá Cohen's d a mano y verificá contra `pingouin.ttest`.
3. **Pareado**: simulá presión arterial antes/después de un fármaco con `rng = np.random.default_rng(0)`: `antes = rng.normal(140, 12, 30)`, `despues = antes - rng.normal(5, 3, 30)`. Aplicá `ttest_rel(antes, despues)` y comparalo contra hacer `ttest_ind` mal (verás cómo el pareado tiene mucho más poder).
4. **Bilateral vs unilateral**: para el ejercicio 2, repetí con `alternative='greater'` y `'less'`. Observá que en la dirección del efecto observado el p-value es la mitad del bilateral, y en la opuesta es `1 - p/2`.
5. **Significativo vs relevante**: generá `grupo_a = rng.normal(100, 15, 10_000)` y `grupo_b = rng.normal(100.5, 15, 10_000)`. Con esos tamaños el test suele dar `p < 0.05` (el valor cambia mucho con la semilla); calculá Cohen's d y discutí en 2 líneas por qué el resultado "no importa".

## 📝 Homework verificable

Sobre `tips`:

1. Hipótesis: la propina promedio es distinta para `time='Lunch'` y `time='Dinner'`.
2. Verificar normalidad de cada grupo con `pingouin.normality` (Shapiro).
3. Ejecutar `pingouin.ttest` y reportar: T, gl, p-value, IC95 %, Cohen's d, power.
4. Una conclusión de 3 líneas que mencione **(a) si rechazás `H₀`, (b) la magnitud del efecto en palabras (small/medium/large), (c) si recomendarías ese hallazgo a un dueño de restaurante**.

**Criterio de aceptación**: el reporte debe incluir effect size y la conclusión no puede limitarse a "p < 0.05". Si Cohen's d es < 0.2, la respuesta a (c) debería ser "no" aunque el p sea bajo.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Aplico `ttest_ind` con `equal_var=True` por costumbre y los grupos tienen `n` muy distintos | Student clásico con varianzas desiguales y `n` desbalanceado **infla el error tipo I**. **Fix**: dejar `equal_var=False` (Welch) por default; ya es lo recomendado en la literatura desde hace décadas. |
| `p < 0.05` con `n = 10⁶` y declaro un hallazgo importante | "Significancia estadística" con muestra gigante captura efectos triviales. **Fix**: reportar Cohen's d y discutir relevancia. |
| Cambio `alternative='greater'` después de ver que `x̄_a > x̄_b` | Eso es **p-hacking**. La dirección se fija con la pregunta de negocio, no con los datos. **Fix**: bilateral por default; unilateral solo si hay un *pre-registro* o lógica de dominio fuerte. |
| Aplico `ttest_ind` a observaciones pareadas (mismo sujeto antes/después) | Pierde poder enormemente y puede dar `p > 0.05` cuando pareado da `p < 0.001`. **Fix**: `ttest_rel` cuando hay pareo natural. |
| El test asume normalidad y mis datos son muy asimétricos con `n=12` | Welch es robusto pero no mágico. **Fix**: `scipy.stats.mannwhitneyu` (Clase 180) o bootstrap (Clase 183). |

## ❓ Preguntas frecuentes

**❓ ¿Welch o Student por default?**

**Welch siempre**. No cuesta nada en poder cuando las varianzas son iguales, y protege contra el caso (muy común) de varianzas distintas. La literatura moderna (Delacre, Lakens & Leys 2017) recomienda abandonar el Student t-test.

**❓ ¿Tengo que testear normalidad antes del t-test?**

No con `n ≥ 30` por grupo (TCL). Con `n` chico y datos visiblemente asimétricos, sí — y si Shapiro rechaza, mejor pasar a bootstrap o Mann-Whitney. Cuidado: con `n` enorme, Shapiro rechaza siempre por desviaciones triviales; mirá Q-Q plot como complemento.

**❓ ¿Qué es `BF10` que reporta pingouin?**

Factor de Bayes contra `H₀`. `BF10 > 3` es evidencia moderada a favor de `H₁`; `> 10` fuerte. No es un p-value: compara cuánto apoyan los datos a cada hipótesis y depende del prior elegido (el enfoque bayesiano se ve en la Clase 192).

**❓ ¿Por qué el IC95 % de la diferencia y el p-value siempre concuerdan?**

Porque son la misma información presentada de otra forma. Si el IC95 % de `μ_a - μ_b` **no incluye 0**, entonces `p < 0.05` (bilateral). Reportar el IC es más informativo: muestra magnitud y dirección.

**❓ Cohen's d me da 0.3, ¿cómo lo explico al cliente?**

"Un efecto pequeño-mediano". Operacionalmente: si dibujás las dos distribuciones, si ambas son normales con igual desvío, el ≈ 62 % de los individuos del grupo tratamiento superan a la mediana del grupo control (vs 50 % bajo `H₀`). Para una conversión, traducilo a "incremento absoluto de X puntos porcentuales".

## 🔗 Referencias

- ISLP, **cap. 13** — *Multiple Testing*, intro al p-value.
- Bruce & Bruce, **cap. 3** — *Statistical Experiments and Significance Testing*.
- Delacre, Lakens & Leys (2017), *Why Psychologists Should by Default Use Welch's t-test*, IRSP.
- Cohen, J. (1988), *Statistical Power Analysis for the Behavioral Sciences* — referencia canónica de effect size.
- [pingouin docs](https://pingouin-stats.org/) — Vallat, R. (2018), *Pingouin: statistics in Python*, JOSS.
- [`scipy.stats.ttest_ind`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.ttest_ind.html) — atención a `equal_var` y `alternative`.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-176-test-t-una-muestra-dos-muestras-pareado-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-176-test-t-una-muestra-dos-muestras-pareado-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 177 — Effect size dedicado: Cohen's d, Hedges' g, Cliff's δ con pingouin](../177-effect-size-cohen-d-hedges-g-cliff-delta-pingouin/README.md)
