# Clase 181 — Corrección de comparaciones múltiples (Bonferroni, FDR)

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: ISLP, **cap. 13** *Multiple Testing* + Benjamini & Hochberg (1995). ⏱️ Duración estimada: **70 min**.

> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Entender por qué hacer 100 tests al α=0.05 produce ≈ 5 falsos positivos esperados aunque todas las `H₀` sean verdaderas, y aplicar las dos familias de corrección: **family-wise error rate (FWER)** con Bonferroni y Holm, y **false discovery rate (FDR)** con Benjamini-Hochberg (BH). Saber elegir entre ambas según el contexto (medicina/seguridad → FWER; screening exploratorio → FDR).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Cuantificar la inflación de α al hacer k tests independientes: `1 - (1-α)^k`.
- Aplicar Bonferroni: `α_corregido = α / m`. Conservador pero simple.
- Aplicar **Holm-Bonferroni** (`statsmodels.stats.multitest.multipletests(..., method='holm')`) — uniformemente más poderoso que Bonferroni.
- Aplicar **Benjamini-Hochberg (BH/FDR)** y entender que controla la **proporción esperada de falsos positivos** entre los rechazos, no el FWER.
- Distinguir **FWER** (P[al menos 1 falso positivo] ≤ α) de **FDR** (E[V/R] ≤ q, donde V son falsos positivos y R rechazos totales).
- Reportar p-values ajustados (`q-values`) y umbrales claros.

## 🗺️ Temas

- El problema: si m=20 tests independientes con `H₀` verdadera y α=0.05, `P(al menos uno rechaza) = 1 - 0.95²⁰ ≈ 64 %`.
- **FWER**: probabilidad de **al menos 1** falso positivo en toda la familia.
- **FDR**: proporción esperada de falsos positivos **entre los rechazos** (no entre todos los tests).
- **Bonferroni**: rechazar si `p_i ≤ α/m`. Garantiza FWER ≤ α.
- **Holm**: ordenar p-values y comparar `p_(i) ≤ α/(m-i+1)`. Uniformemente más poderoso que Bonferroni.
- **Benjamini-Hochberg (BH)**: ordenar `p_(1) ≤ ... ≤ p_(m)`; buscar el mayor `i` con `p_(i) ≤ (i/m)·q` y rechazar todos hasta ese. Controla FDR a nivel `q`.
- Cuándo usar cada uno: FWER si **un** falso positivo es catastrófico (drug approval, security). FDR si esperás muchos descubrimientos verdaderos y querés tolerar algunos falsos (genómica, A/B testing masivo).

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Familia | El conjunto de tests que sostienen una misma conclusión. |
| Falso positivo | Rechazar una `H₀` que era cierta. |
| FWER | Probabilidad de al menos un falso positivo en la familia. |
| FDR | Proporción esperada de falsos entre lo que declarás hallazgo. |
| p ajustado | p-value transformado para compararlo directamente con α o `q`. |

**Recorrido de la lección:** el problema → inflación → tres métodos a mano → código → simulación → elección → práctica.

### 1. El problema

Probás un cambio y mirás 20 métricas. Aunque el cambio no haga nada, cada test al 5 % tiene su oportunidad de "salir". Si son independientes, la probabilidad de al menos un falso positivo es `1 − 0.95²⁰ = 64 %`.

![Probabilidad de al menos un falso positivo según la cantidad de tests, sin corrección y con Bonferroni](img/inflacion.svg)

### 2. La intuición

Comprar un billete de lotería casi nunca da premio; comprar mil, bastante más. Corregir es exigir más a cada billete. **Bonferroni** y **Holm** buscan que casi nunca se cuele ni un falso. **Benjamini-Hochberg** acepta algunos, siempre que en promedio sean una fracción chica de los hallazgos.

### 3. Los tres métodos a mano

Cinco p-values ordenados: `0.001, 0.012, 0.014, 0.039, 0.20`, con `α = q = 0.05`.

| Posición `i` | p | Bonferroni: `α/5` | Holm: `α/(5−i+1)` | BH: `i·q/5` |
|---|---|---|---|---|
| 1 | 0.001 | 0.01 | 0.01 | 0.01 |
| 2 | 0.012 | 0.01 | 0.0125 | 0.02 |
| 3 | 0.014 | 0.01 | 0.0167 | 0.03 |
| 4 | 0.039 | 0.01 | 0.025 | 0.04 |
| 5 | 0.20 | 0.01 | 0.05 | 0.05 |

- **Bonferroni** rechaza solo el primero.
- **Holm** avanza desde el menor y se detiene en el primer fallo (el 0.039): rechaza tres.
- **BH** busca la **mayor** posición que cumple (la 4) y rechaza todas hasta ahí: cuatro.

![p-values ordenados frente a los umbrales de Bonferroni, Holm y Benjamini-Hochberg](img/umbrales.svg)

### 4. El mismo ejemplo en código

```python
import numpy as np
from statsmodels.stats.multitest import multipletests

p = np.array([0.001, 0.012, 0.014, 0.039, 0.20])
for metodo in ["bonferroni", "holm", "fdr_bh"]:
    rechaza, ajustado, _, _ = multipletests(p, alpha=0.05, method=metodo)
    print(f"{metodo:10s}", rechaza.sum(), ajustado.round(4))
```

Un p ajustado menor o igual que 0.05 equivale a rechazar. El arreglo de salida respeta el orden en que entregaste los datos.

### 5. Comprobarlo cuando conocés la verdad

En una simulación sabemos qué hipótesis son falsas. Armamos 900 sin efecto y 100 con efecto, y repetimos 400 veces.

```python
from scipy import stats

nulo = np.r_[np.ones(900, bool), np.zeros(100, bool)]

for metodo in [None, "bonferroni", "holm", "fdr_bh"]:
    rng = np.random.default_rng(42)                 # mismos datos para cada método
    algun_falso, fdr, recall = [], [], []
    for _ in range(400):
        z = rng.normal(np.where(nulo, 0, 3), 1)
        pv = 2 * stats.norm.sf(np.abs(z))
        r = pv < 0.05 if metodo is None else multipletests(pv, method=metodo)[0]
        falsos = (r & nulo).sum()
        algun_falso.append(falsos > 0)
        fdr.append(falsos / max(r.sum(), 1))
        recall.append((r & ~nulo).sum() / 100)
    print(f"{str(metodo):10s} FWER={np.mean(algun_falso):.3f} "
          f"FDR={np.mean(fdr):.3f} recall={np.mean(recall):.3f}")
```

| Método | FWER | FDR | Efectos encontrados |
|---|---|---|---|
| Sin corregir | 1.000 | 0.346 | 84.7 % |
| Bonferroni | 0.058 | 0.004 | 14.5 % |
| Holm | 0.060 | 0.004 | 14.6 % |
| BH | 0.892 | 0.046 | 50.0 % |

El bloque tarda unos segundos. El FWER de Bonferroni sale algo por encima de su cota teórica (`0.9·0.05 = 0.045`) por el azar de simular solo 400 veces.

Sin corregir, cerca de un tercio de los "hallazgos" son falsos. Bonferroni casi no se equivoca, pero pierde la mayoría de los efectos. BH recupera bastante más manteniendo la FDR cerca de `0.9·0.05 = 0.045`; a cambio, casi siempre incluye algún falso.

![Efectos encontrados y proporción de falsos por método en la simulación](img/metodos.svg)

### 6. Elegir antes de mirar

La elección depende del costo de equivocarse y se escribe en el plan de análisis, junto con la lista de tests que forman la familia.

### 7. Diagnóstico, cuándo usar cada uno y qué sigue

1. **¿Un solo falso es grave?** Holm.
2. **¿Es un filtro previo a otra validación?** BH.
3. **¿Dependencia arbitraria entre tests?** `fdr_by`, más conservador.
4. **¿Nada sobrevive?** No cambies de método después de mirar; puede faltar potencia.
5. **¿Dejaste fuera tests que corriste?** La corrección debe contar la familia completa.

La FDR es un promedio: en una corrida concreta la proporción de falsos puede superar `q`. En la **clase 182** pasamos de decidir a estimar con intervalos de confianza.

### Practicá antes de los ejercicios

1. Con `m = 50`, ¿qué umbral usa Bonferroni?
2. ¿Puede Holm rechazar menos que Bonferroni?
3. En BH, ¿un p que supera su propio umbral puede rechazarse?
4. Con FDR 5 % y 200 hallazgos, ¿cuántos falsos esperás aproximadamente como máximo?

**Respuestas**

1. `0.05/50 = 0.001`.
2. No.
3. Sí, si una posición posterior cumple el suyo.
4. Unos 10, como promedio de largo plazo y no como garantía de esa corrida.

### Ideas para llevarte

- Muchos tests sin corregir fabrican hallazgos.
- FWER y FDR controlan cosas distintas.
- Holm mejora a Bonferroni sin supuestos adicionales.
- Definí la familia y el método antes de ver los resultados.

## 📖 Definiciones y características

- **Family-Wise Error Rate (FWER)**: `P(rechazar al menos una H₀ verdadera)`. Sin corrección, crece con m. Bonferroni y Holm lo acotan.
- **False Discovery Rate (FDR)**: `E[V / max(R, 1)]` donde V = falsos positivos, R = total de rechazos. Concepto introducido por Benjamini & Hochberg (1995). Mucho menos restrictivo que FWER.
- **Bonferroni**: divide α por m. Si m=100 y α=0.05, cada test usa α_local=0.0005. Conservador, pierde poder con m grande.
- **Šidák**: `α_corregido = 1 - (1-α)^(1/m)`. Marginalmente menos conservador que Bonferroni; asume independencia.
- **Holm-Bonferroni** (1979): step-down. Ordena p-values, compara el más chico contra α/m, el siguiente contra α/(m-1), etc. Uniformemente mejor que Bonferroni.
- **BH (Benjamini-Hochberg)**: step-up. Ordena, encuentra el mayor `i` tal que `p_(i) ≤ (i/m)·q`, rechaza todos hasta ese. Controla FDR si los tests son independientes o tienen positive regression dependence (BY si la dependencia es arbitraria).
- **q-value**: p-value ajustado bajo FDR. Interpretación: "si rechazo todo con q ≤ 0.05, espero que ≤ 5 % de mis rechazos sean falsos".

## 📂 Dataset / recursos

- **Genómica sintética**: simular m=1000 tests, m₀=950 nulos verdaderos y m₁=50 alternativos. Generar p-values y mostrar comportamiento de cada método.
- A/B testing real: 20 métricas testeadas a la vez → controlar familia.
- Librerías: `statsmodels.stats.multitest`, `pingouin.multicomp`, `scipy.stats`.

## 🧪 Ejercicios

1. **Inflación de α**: simulá 10 000 experimentos. En cada uno, hacé 20 tests con `H₀` verdadera (`scipy.stats.ttest_ind` entre dos grupos `N(0,1)`, n=30). Contá en qué % al menos 1 da p<0.05. Verificá que ≈ 64 %.
2. **Bonferroni**: con un vector `pvals` de 20 p-values, calculá `pvals_adj = np.minimum(pvals * 20, 1)` y compará contra `multipletests(pvals, method='bonferroni')`.
3. **Holm**: `multipletests(pvals, alpha=0.05, method='holm')`. Comparar cuántos rechaza vs Bonferroni con el mismo vector.
4. **BH/FDR**: genera 1000 p-values, 950 de `Uniform(0,1)` y 50 de `Beta(0.2, 50)` (concentrados cerca de 0 — alternativos). Aplicá `multipletests(pvals, alpha=0.05, method='fdr_bh')`. Contá cuántos rechaza y estimá el FDR empírico (rechazos del primer grupo / total rechazos).
5. **Comparación**: mismo vector del ej. 4, aplicar Bonferroni, Holm y BH. Tabla con: # rechazos, % de los 50 verdaderos descubiertos (recall), FDR empírico. Verificá que BH descubre mucho más con FDR controlado.

## 📝 Homework verificable

Sobre un dataset con 30 features y un target binario (ej.: `load_breast_cancer`):

1. Para cada feature, t-test entre la clase 0 y la clase 1.
2. Aplicar tres correcciones: Bonferroni, Holm, BH (q=0.05).
3. Tabla comparativa: # features significativas según cada método.
4. Justificar en 3 líneas qué método elegirías si: (a) vas a publicar los hallazgos en un paper médico, (b) usás esto como screening para una etapa siguiente.

**Criterio de aceptación**: BH debe descubrir más features que Holm, que descubre `≥` que Bonferroni. La justificación debe mencionar que (a) → FWER (Bonferroni/Holm), (b) → FDR (BH).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Hago 50 t-tests sin corrección y reporto los significativos como hallazgos | Cherry-picking estadístico. **Fix**: BH como mínimo. |
| Aplico Bonferroni con m=1000 y no rechaza nada | Demasiado conservador para screening. **Fix**: BH si el contexto admite FDR. |
| Aplico BH a tests no independientes (ej.: features correlacionadas en regresión) | BH clásico asume independencia o PRDS. **Fix**: BY (Benjamini-Yekutieli, `method='fdr_by'`) que tolera dependencia arbitraria — más conservador. |
| Reporto p-value ajustado como "probabilidad de error" | El p-value ajustado sigue siendo un p-value (bajo `H₀`), no `P(H₀\|datos)`. **Fix**: usar lenguaje preciso ("controlando FDR al 5 %"). |
| Decido cuál corrección usar **después** de ver los resultados | También es p-hacking. **Fix**: pre-especificar la corrección. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo Bonferroni y cuándo BH?**

Regla simple: **Bonferroni** cuando el costo de un falso positivo es alto (medicina, seguridad, decisiones binarias). **BH** cuando hacés screening y aceptás cierta proporción de FP entre los hallazgos para no perder verdaderos (genómica, A/B testing masivo, feature selection).

**❓ ¿Por qué Holm es siempre mejor que Bonferroni?**

Porque rechaza al menos los mismos tests y a veces más, sin perder control del FWER. La única razón para usar Bonferroni es simplicidad pedagógica.

**❓ ¿BH controla FDR exactamente al 5 %?**

Controla FDR ≤ `q · (m₀/m)`, donde m₀ es el número de `H₀` verdaderas. En la práctica, m₀ ≤ m, así que `FDR ≤ q`. Cuando muchas hipótesis son falsas (`m₀/m` chico), BH es más conservador de lo que indica `q`.

**❓ ¿Storey's q-value es lo mismo que BH?**

Es una versión adaptativa: estima `π₀ = m₀/m` de los datos y corrige menos cuando hay muchos rechazos esperados. En genómica es estándar; en data science general, BH alcanza.

**❓ ¿Tengo que corregir si los tests son sobre datasets distintos?**

Si forman parte del **mismo objetivo de inferencia** (la misma "familia"), sí. Si son análisis independientes con conclusiones separadas, no. El límite es subjetivo; pre-registrar la familia ayuda.

## 🔗 Referencias

- ISLP, **cap. 13** — *Multiple Testing*.
- Benjamini, Y. & Hochberg, Y. (1995), *Controlling the False Discovery Rate*, JRSS Series B.
- Holm, S. (1979), *A Simple Sequentially Rejective Multiple Test Procedure*, Scandinavian Journal of Statistics.
- [`statsmodels.stats.multitest.multipletests`](https://www.statsmodels.org/v0.14.6/generated/statsmodels.stats.multitest.multipletests.html) — todos los métodos en una sola función.
- Efron, B. (2010), *Large-Scale Inference: Empirical Bayes Methods for Estimation, Testing, and Prediction*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-181-correccion-de-comparaciones-multiples-bonferroni-fdr-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-181-correccion-de-comparaciones-multiples-bonferroni-fdr-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 182 — Intervalos de confianza](../182-intervalos-de-confianza/README.md)
