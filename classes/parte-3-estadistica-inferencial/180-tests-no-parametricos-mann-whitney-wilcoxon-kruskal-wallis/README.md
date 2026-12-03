# Clase 180 — Tests no paramétricos: Mann-Whitney, Wilcoxon, Kruskal-Wallis

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: Bruce & Bruce, **cap. 3** *Resampling and Non-parametric Tests* + Conover, *Practical Nonparametric Statistics*. ⏱️ Duración estimada: **70 min**.

> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Aplicar las tres alternativas no paramétricas más usadas: **Mann-Whitney U** (= dos muestras independientes, análogo a Welch's t), **Wilcoxon signed-rank** (= pareado, análogo a `ttest_rel`) y **Kruskal-Wallis** (= ≥ 3 grupos, análogo a ANOVA one-way). Saber cuándo elegirlos sobre los paramétricos: muestras chicas con datos visiblemente asimétricos, datos ordinales (Likert, ranks), o presencia de outliers extremos.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Reconocer las 3 situaciones en que un test no paramétrico es preferible al paramétrico (n chico + asimetría, ordinal, outliers).
- Aplicar `scipy.stats.mannwhitneyu`, `wilcoxon`, `kruskal` con los argumentos correctos (`alternative`, `method='exact'` vs `'asymptotic'`).
- Interpretar que los no paramétricos testean **distribuciones** (estocásticamente iguales) o **medianas**, no medias.
- Reportar effect size no paramétrico: **rank-biserial correlation** (Mann-Whitney) o **ε² / η²_H** (Kruskal-Wallis).
- Hacer post-hoc no paramétrico tras Kruskal con **Dunn's test** (`scikit-posthocs`) y corrección por múltiples comparaciones.

## 🗺️ Temas

| # | Test | Reemplaza a | Para qué |
|---|---|---|---|
| 1 | Mann-Whitney U (Wilcoxon rank-sum) | `ttest_ind` Welch | 2 grupos independientes |
| 2 | Wilcoxon signed-rank | `ttest_rel` | Pareado / 1 muestra contra mediana |
| 3 | Kruskal-Wallis H | ANOVA one-way | ≥ 3 grupos independientes |
| 4 | Dunn's test (post-hoc) | Tukey HSD | Pares post Kruskal |
| 5 | Cliff's δ / rank-biserial r | Cohen's d | Effect size no paramétrico |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Rango | La posición de un dato al ordenar de menor a mayor. |
| `U` | Cantidad de pares en que un grupo supera al otro. |
| `W` | Suma de rangos de las diferencias de un mismo signo. |
| `H` | Medida de cuánto difieren los rangos medios de varios grupos. |
| Rank-biserial | Tamaño del efecto entre −1 y 1. |

**Recorrido de la lección:** el problema → rangos → `U` a mano → código → robustez → pareado y varios grupos → práctica.

### 1. El problema

Los montos de compra suelen tener unos pocos valores enormes. Un solo cliente puede mover la media y disparar el desvío, y el test t queda dominado por él. Con escalas como "malo, regular, bueno", además, las distancias entre categorías no significan nada fijo.

### 2. La intuición

En una carrera importa en qué puesto llegaste, no por cuántos segundos. Si reemplazás cada dato por su puesto, el valor extremo pasa a ser simplemente "el último": da igual que valga 20 o 20 millones.

### 3. `U` a mano

`A = [3, 5, 8]`, `B = [1, 2, 4]`.

1. Ordenados: `1(B), 2(B), 3(A), 4(B), 5(A), 8(A)`.
2. Rangos de A: 3, 5 y 6; suman 14.
3. `U_A = 14 − 3·4/2 = 8`: de los 9 pares, A gana 8.
4. Rank-biserial (positivo si A es mayor): `2·8/9 − 1 = 0.778`.
5. p exacto bilateral: de las `C(6,3) = 20` formas de repartir los rangos, solo 4 son tan extremas; `p = 4/20 = 0.2`.

Con 3 contra 3, ni un efecto grande alcanza significación.

![Seis observaciones ordenadas por rango y coloreadas según su grupo](img/rangos.svg)

### 4. El mismo ejemplo en código

```python
import numpy as np
from scipy import stats

A = np.array([3, 5, 8])
B = np.array([1, 2, 4])
res = stats.mannwhitneyu(A, B, alternative="two-sided", method="exact")
print(res.statistic, round(res.pvalue, 3))
print(round(2 * res.statistic / (len(A) * len(B)) - 1, 3))
```

`statistic` es la `U` del **primer** argumento. Por eso `2U/(n₁n₂) − 1` es positivo cuando el primer grupo tiende a ser mayor.

### 5. Robustez frente a outliers

```python
rng = np.random.default_rng(1)
control = rng.normal(50, 5, 100)
nuevo = rng.normal(52, 5, 100)
sucio = np.r_[control, [200, 200, 200]]        # tres valores extremos en control

for nombre, c in [("limpio", control), ("con outliers", sucio)]:
    t = stats.ttest_ind(nuevo, c, equal_var=False).pvalue
    u = stats.mannwhitneyu(nuevo, c).pvalue
    print(f"{nombre:13s} t: p={t:.4f}   Mann-Whitney: p={u:.4f}")
```

| Datos | Test t | Mann-Whitney |
|---|---|---|
| Limpios | 0.0027 | 0.0049 |
| Con 3 outliers | 0.3595 | 0.0166 |

Tres filas de 103 esconden la diferencia para el test t. Los rangos se alteran mucho menos. Esto no autoriza a ignorar los outliers: averiguá qué son.

![Media y mediana del grupo control antes y después de agregar tres outliers](img/outliers.svg)

La figura muestra el motivo: la media del control salta por encima de la del grupo nuevo, mientras la mediana casi no se mueve.

### 6. Pareado y tres o más grupos

**Wilcoxon signed-rank** trabaja con las diferencias: ordena sus valores absolutos y suma los rangos según el signo. **Kruskal-Wallis** ordena todos los datos juntos y compara el rango medio de cada grupo.

```python
dif = np.array([4, -1, 6, 3, 5, 2, 7, 8])
w = stats.wilcoxon(dif)
print(w.statistic, round(w.pvalue, 4))

rng = np.random.default_rng(3)
g1, g2, g3 = (rng.lognormal(m, 0.8, 30) for m in [3.0, 3.1, 3.8])
kw = stats.kruskal(g1, g2, g3)
print(round(kw.statistic, 2), f"{kw.pvalue:.1e}")
print([round(float(np.median(g)), 1) for g in [g1, g2, g3]])
```

En las diferencias, la única negativa es la más chica en valor absoluto: `W = 1` y `p = 0.0156`. Kruskal da `H = 8.94` y `p = 0.011`, con medianas 16.8, 24.9 y 38.6. Para saber qué pares difieren hace falta un post-hoc (Dunn) o Mann-Whitney por pares con corrección de Holm (clase 181).

### 7. Diagnóstico, cuándo usarlo y qué sigue

1. **¿Muchos empates?** Usá la versión asintótica o permutaciones.
2. **¿Diferencias pareadas muy asimétricas?** El test de signos supone menos.
3. **¿Te interesa el ingreso total o promedio?** Los rangos no responden eso; usá bootstrap de la media (clase 183).
4. **¿Formas distintas entre grupos?** No lo leas como comparación de medianas.

Con datos normales, el test t aprovecha un poco mejor la información. En la **clase 181** controlamos el error al hacer muchos tests.

### Practicá antes de los ejercicios

1. Si cambiás el 8 de A por 800, ¿cambia `U`?
2. ¿Cuánto vale `U_B` en el ejemplo?
3. ¿Qué test usás para satisfacción 1-5 en tres sucursales independientes?
4. ¿`p = 0.2` con 3 y 3 prueba que los grupos son iguales?

**Respuestas**

1. No: el orden es el mismo.
2. `9 − 8 = 1`.
3. Kruskal-Wallis.
4. No: hay muy pocos datos.

### Ideas para llevarte

- Los rangos conservan el orden y descartan las distancias.
- "No paramétrico" no significa sin supuestos: la independencia sigue.
- Mann-Whitney no es, en general, un test de medianas.
- Acompañalo con un tamaño del efecto y su dirección.

## 📖 Definiciones y características

- **Test no paramétrico**: no asume forma específica de la distribución (no requiere normalidad). Trabaja sobre **rangos** de los datos.
- **Mann-Whitney U**: para cada par `(x_i, y_j)` cuenta cuántas veces `x_i > y_j`. Bajo `H₀` de distribuciones iguales, U tiene distribución conocida. `H₀`: `P(X > Y) = P(X < Y) = 0.5`.
- **Wilcoxon signed-rank**: para datos pareados o una muestra contra mediana hipotética. Calcula la diferencia `d_i`, las rankea por `|d_i|`, suma rangos con signo. Asume **simetría** de la distribución de diferencias.
- **Kruskal-Wallis H**: extiende Mann-Whitney a k grupos. `H = (12 / (n(n+1))) · Σ R_i²/n_i - 3(n+1)`. Bajo `H₀` (todas las distribuciones iguales), `H ~ χ²(k-1)` asintóticamente.
- **Rank-biserial correlation** `r_rb = 2U₁ / (n₁·n₂) - 1`, con `U₁` la U del primer grupo (la que devuelve `mannwhitneyu`): effect size para Mann-Whitney. Va de -1 a 1; positivo si el primer grupo tiende a ser mayor.
- **Cliff's δ**: equivalente, `δ = (#(x_i > y_j) - #(x_i < y_j)) / (n₁·n₂)`. Interpretación de `|δ|`: < 0.147 negligible, < 0.33 small, < 0.474 medium, ≥ 0.474 large (Romano et al. 2006).
- **Dunn's test**: comparaciones pareadas no paramétricas tras Kruskal-Wallis, basadas en la diferencia promedio de rangos. Se ajusta por múltiples tests (Bonferroni, BH).

## 📂 Dataset / recursos

- `seaborn.load_dataset('tips')`: `tip` por `sex` o `day`.
- Datos con outliers: precios de Airbnb (Kaggle) — cola larga a la derecha por mansiones.
- Likert ordinal: simular respuestas 1–5 con `rng.choice([1,2,3,4,5], p=...)`.
- Librerías: `scipy.stats`, `pingouin`, `scikit-posthocs` (`pip install scikit-posthocs`).

## 🧪 Ejercicios

1. **Mann-Whitney**: comparar `tip` entre `sex` con `scipy.stats.mannwhitneyu(a, b, alternative='two-sided')`. Compará el p con el del t-test del ejercicio 2 de la Clase 176. Calculá rank-biserial r.
2. **Wilcoxon signed-rank**: con el dataset simulado de presión arterial antes/después de la Clase 176, aplicá `scipy.stats.wilcoxon(antes, despues)`. Verificá supuesto de simetría con un histograma de las diferencias.
3. **Outliers**: a un dataset normal `rng.normal(50, 5, 100)` agregale 3 outliers de valor 200. Compará Welch's t-test vs Mann-Whitney contra otro grupo normal — el Mann-Whitney es mucho más robusto.
4. **Kruskal-Wallis**: aplicalo a `body_mass_g` por `species` en `penguins`. Comparalo con el ANOVA de la Clase 179.
5. **Post-hoc Dunn**: con `scikit_posthocs.posthoc_dunn(penguins, val_col='body_mass_g', group_col='species', p_adjust='holm')` identificá qué pares difieren.

## 📝 Homework verificable

Tomar el dataset de Airbnb por neighborhood (o un sintético equivalente con cola larga):

1. Verificar normalidad por grupo (Shapiro o KS). Mostrar que se rechaza.
2. Comparar precio entre 4 vecindarios con Kruskal-Wallis.
3. Post-hoc Dunn con corrección Holm.
4. Reportar **mediana ± IQR** por grupo (no `mean ± SD`, que es engañoso con asimetría).
5. Comparar conclusiones con las que daría un ANOVA clásico ingenuo.

**Criterio de aceptación**: el reporte debe usar mediana/IQR (no media/SD), identificar al menos un par significativo tras Dunn-Holm, y explicar en 2 líneas por qué ANOVA sería sospechoso aquí (cola larga inflando la varianza del grupo con outliers).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Aplico Mann-Whitney y reporto "la **media** difiere significativamente" | El test no es sobre medias; es sobre la probabilidad de superioridad. **Fix**: reportar **medianas** y rank-biserial r, o decir "la distribución del grupo A tiende a ser mayor". |
| Aplico Wilcoxon a diferencias muy asimétricas | El signed-rank asume simetría de las diferencias. Si están muy sesgadas, **Fix**: usar test de signos (`scipy.stats.binomtest` sobre la cantidad de positivos vs negativos). |
| Uso Mann-Whitney con n=10⁶ y se vuelve lento | Es O(n log n) por el ranking, pero scipy lo maneja bien. Si lento, considerar permutation_test (Clase 183). |
| Reporto Kruskal-Wallis sin post-hoc y digo "los grupos difieren" | Kruskal solo te dice que **al menos uno** difiere; no cuál. **Fix**: Dunn's test. |
| Aplico no paramétrico "para ir a la segura" cuando tengo n=200 y datos razonablemente simétricos | El t-test tiene **más poder** cuando sus supuestos se cumplen. Cambiar a no paramétrico cuesta ≈ 5-10 % de poder. **Fix**: si los supuestos están razonables, paramétrico es mejor. |

## ❓ Preguntas frecuentes

**❓ ¿Mann-Whitney testea medianas?**

Solo si las distribuciones tienen la misma forma (mismo *shape*, distinto *location*). En general testea `P(X > Y) ≠ 0.5`, que es una afirmación sobre superioridad estocástica, no sobre la mediana per se.

**❓ ¿Wilcoxon o test de signos?**

Wilcoxon usa **magnitud** de las diferencias (rangos) → más poderoso. Test de signos solo usa la dirección (positivo/negativo) → más robusto pero menos poderoso. Si dudás de la simetría, signos.

**❓ ¿Cuánto poder pierdo usando no paramétrico cuando los supuestos se cumplen?**

Para Mann-Whitney vs t-test con datos normales, la **eficiencia asintótica relativa** es 3/π ≈ 0.955 — perdés ≈ 5 % de poder. Si los datos son no normales, podés ganar mucho. Por eso "no paramétrico por default" no es una mala estrategia para n chico.

**❓ ¿`alternative='greater'` significa lo mismo que en t-test?**

Sí, pero referido a la dirección de la dominancia estocástica (no a la media). `alternative='greater'` en Mann-Whitney ↔ "la distribución de X tiende a producir valores mayores que la de Y".

**❓ ¿Qué hago con datos ordinales (Likert 1–5)?**

No paramétrico siempre. Ranks son la operación natural sobre escalas ordinales. Mann-Whitney para 2 grupos, Kruskal-Wallis para ≥ 3.

## 🔗 Referencias

- Bruce & Bruce, **cap. 3** — *Resampling and Non-parametric Tests*.
- Conover, W.J. (1999), *Practical Nonparametric Statistics* (3rd ed.) — referencia canónica.
- Romano et al. (2006) — interpretación de Cliff's δ.
- [`scipy.stats.mannwhitneyu`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.mannwhitneyu.html), [`wilcoxon`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.wilcoxon.html), [`kruskal`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.kruskal.html).
- [scikit-posthocs](https://scikit-posthocs.readthedocs.io/) — Dunn, Conover, Nemenyi.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-180-tests-no-parametricos-mann-whitney-wilcoxon-kruskal-wallis-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-180-tests-no-parametricos-mann-whitney-wilcoxon-kruskal-wallis-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 181 — Corrección de comparaciones múltiples (Bonferroni, FDR)](../181-correccion-de-comparaciones-multiples-bonferroni-fdr/README.md)
