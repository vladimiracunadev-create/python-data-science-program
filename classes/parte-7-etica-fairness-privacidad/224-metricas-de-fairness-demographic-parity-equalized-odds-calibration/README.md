# Clase 224 — Métricas de fairness: demographic parity, equalized odds, calibration

> Parte: **7 — Ética, Fairness y Privacidad** · Fuente: Barocas, Hardt, Narayanan — [*Fairness and Machine Learning*](https://fairmlbook.org/) **cap. 3** + Hardt, Price, Srebro (NeurIPS 2016) [*Equality of Opportunity in Supervised Learning*](https://arxiv.org/abs/1610.02413). ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Pasar de "el modelo es injusto" a **medirlo con un número**. Implementar las tres familias de métricas grupales que dominan la literatura — **demographic parity**, **equalized odds**, **calibration** — sobre un dataset binario con atributo protegido, y demostrar **numéricamente** el teorema de imposibilidad de Kleinberg-Mullainathan-Raghavan / Chouldechova (2017): salvo casos triviales, **no se pueden satisfacer las tres a la vez**.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Calcular **demographic parity gap** = |P(Ŷ=1|A=0) − P(Ŷ=1|A=1)| sobre predicciones de cualquier clasificador binario.
- Calcular **equal opportunity** (TPR por grupo) y **equalized odds** (TPR y FPR por grupo) — *Hardt, Price, Srebro 2016*.
- Verificar **calibración por grupo** con reliability curves: P(Y=1|Ŝ=s, A=a) debe ser igual entre grupos para un mismo score s.
- Demostrar el **teorema de imposibilidad**: ajustar threshold por grupo para forzar demographic parity rompe la paridad predictiva (PPV por grupo); la calibración del score no cambia al mover umbrales.
- Aplicar **mitigación post-processing** con thresholds por grupo (Hardt 2016) y reportar el trade-off accuracy vs fairness gap.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Atributo protegido A y notación Y / Ŷ / Ŝ | Sin notación común no se discute fairness; A puede ser género, raza, edad, código postal proxy. |
| 2 | Demographic parity (statistical parity) | La métrica más antigua (regla del 80%, US EEOC); ignora el ground truth. |
| 3 | Equal opportunity y equalized odds (Hardt 2016) | Condicionan en Y — corrigen el defecto de DP cuando las base-rates difieren. |
| 4 | Calibration por grupo (Chouldechova 2017) | El score debe significar lo mismo en cada grupo; lo que reclamó ProPublica vs COMPAS. |
| 5 | Teorema de imposibilidad (KMR / Chouldechova 2017) | Si las base-rates difieren, DP + equalized odds + calibration son **mutuamente incompatibles**. |
| 6 | Post-processing: threshold por grupo | Mitigación más simple; revela explícitamente el trade-off. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| `Y`, `Ŷ`, `Ŝ` | Lo que pasó, lo que decide el modelo y el score que produce. |
| Tasa base | Proporción de positivos reales en un grupo. |
| Tasa de selección | Proporción a la que el modelo le dice que sí. |
| TPR / FPR | De los positivos (o negativos) reales, qué fracción recibe un sí. |
| PPV | De quienes recibieron un sí, qué fracción era positiva. |
| Calibración | Entre quienes tienen score 0.7, cerca del 70% resulta positivo. |

**Recorrido de la lección:** el problema → tres preguntas → cuentas a mano → código → paridad forzada → cómo elegir.

### 1. El problema

"El modelo es injusto" no se puede verificar. "A un grupo le aprobamos 75% y al otro 26%" sí. Pero hay varias formas razonables de comparar, y pueden contradecirse.

### 2. La intuición

Imaginá dos filas para entrar a un curso. Podés pedir que entre la **misma proporción** de cada fila (paridad demográfica); que, entre quienes lo aprobarían, entre la misma proporción (igualdad de oportunidades); o que la nota de admisión **signifique lo mismo** en las dos filas (calibración). Son tres promesas distintas.

### 3. Cuentas a mano

| Grupo | Personas | Positivos reales | Sí del modelo | Aciertos entre los sí |
|---|---|---|---|---|
| A | 100 | 60 | 50 | 40 |
| B | 100 | 40 | 25 | 20 |

1. Selección: A `50/100 = 0.50`, B `25/100 = 0.25`. Brecha 0.25; razón `0.25/0.50 = 0.50`.
2. TPR: A `40/60 = 0.67`, B `20/40 = 0.50`.
3. FPR: A `10/40 = 0.25`, B `5/60 = 0.08`.
4. PPV: A `40/50 = 0.80`, B `20/25 = 0.80`.

El PPV es idéntico y todo lo demás difiere. Según qué número mires, el modelo parece parejo o no.

Un detalle de nombres: **paridad predictiva** compara el PPV de la decisión; **calibración** compara, para cada valor del score, la fracción real de positivos. Están emparentadas, pero no son lo mismo.

La razón de selección se compara a veces con 0.8 (regla de los cuatro quintos, usada en Estados Unidos en selección de personal). Es una señal de alerta orientativa, no un aprobado legal: confirmá en la fuente oficial qué aplica a tu caso.

### 4. Un score calibrado

En esta simulación el score **es** la probabilidad verdadera, así que no hay error de estimación que culpar. Los grupos solo difieren en cómo se reparten sus probabilidades y, por eso, en sus tasas base.

```python
import numpy as np

rng = np.random.default_rng(42)
n = 20_000
a = rng.integers(0, 2, n)
# score = probabilidad VERDADERA: calibrado por construcción en los dos grupos
s = np.where(a == 0, rng.beta(6, 4, n), rng.beta(4, 6, n))
y = (rng.random(n) < s).astype(int)

def metricas(pred):
    out = []
    for g in (0, 1):
        m = a == g
        out.append((pred[m].mean(), pred[m & (y == 1)].mean(), pred[m & (y == 0)].mean(), y[m & pred].mean()))
    return out

def mostrar(nombre, pred):
    print(f"{nombre}: accuracy {(pred == y).mean():.3f}")
    for g, (sel, tpr, fpr, ppv) in enumerate(metricas(pred)):
        print(f"  A={g} selección {sel:.3f} | TPR {tpr:.3f} | FPR {fpr:.3f} | PPV {ppv:.3f}")

print("tasa base:", round(float(y[a == 0].mean()), 3), round(float(y[a == 1].mean()), 3))
mostrar("umbral único 0.5", s >= 0.5)
```

Con tasas base de 0.606 y 0.410, un umbral único de 0.5 da:

| Grupo | Selección | TPR | FPR | PPV |
|---|---|---|---|---|
| A=0 | 0.752 | 0.833 | 0.627 | 0.671 |
| A=1 | 0.257 | 0.377 | 0.174 | 0.601 |

![Curvas de calibración de los dos grupos, ambas cerca de la diagonal salvo en un extremo con pocos casos](img/calibracion.svg)

Los scores están calibrados y aun así la selección, el TPR y el FPR difieren mucho.

### 5. Forzar paridad demográfica

Elegimos un umbral por grupo para que ambos tengan la misma tasa de selección.

```python
# umbral propio para que cada grupo tenga la misma tasa de selección
objetivo = (s >= 0.5).mean()
t = np.array([np.quantile(s[a == g], 1 - objetivo) for g in (0, 1)])
print("umbrales:", t.round(3))
mostrar("paridad demográfica", s >= t[a])
```

Los umbrales quedan en 0.606 y 0.391. La selección se iguala en 0.506 y las brechas de TPR (0.606 contra 0.654) y FPR (0.353 contra 0.404) se achican mucho. A cambio, la accuracy baja de 0.647 a 0.621 y el PPV queda más separado: 0.725 contra 0.530.

![Comparación de selección, TPR y PPV por grupo con umbral único y con paridad](img/umbrales.svg)

Un punto que se confunde seguido: mover umbrales **no cambia la calibración del score**, porque el score es el mismo. Lo que cambia es la decisión y, con ella, el PPV. Se puede comprobar:

```python
for g in (0, 1):
    banda = (a == g) & (s >= 0.6) & (s < 0.7)
    print(f"A={g}: entre los scores 0.6-0.7 la fracción real de positivos es {y[banda].mean():.3f}")
```

Las dos fracciones (0.664 y 0.662) siguen coincidiendo. En el ejercicio 4, entonces, mostrá el cambio en PPV por grupo; la curva de calibración del mismo score sale igual antes y después. Lo mismo vale para la columna `calibration_gap` del homework cuando los tres modelos comparten score.

### 6. Por qué no se puede todo

Para cada grupo, estas cantidades están atadas por una identidad:

`FPR = [p / (1 − p)] · [(1 − PPV) / PPV] · TPR`, donde `p` es la tasa base.

Si dos grupos tienen igual PPV e igual TPR (mayor que cero), un PPV menor que 1 y distinto `p`, el FPR **tiene** que diferir. En la tabla a mano, para A es `1.5 · 0.25 · 0.67 = 0.25`. El resultado de Kleinberg y colegas es la versión para scores: calibración y equilibrio de errores solo conviven en casos especiales (tasas base iguales o predicción perfecta).

### 7. Cómo elegir y qué vigilar

- Empezá por el daño: si lo grave es negar algo a quien lo merecía, mirá TPR; si es marcar a quien no correspondía, FPR.
- Reportá siempre el conteo por grupo. Una brecha medida sobre pocas filas puede ser ruido.
- Elegí umbrales en validación y medí en test. Acá no se separó porque conocemos las probabilidades verdaderas y buscamos solo ilustrar.
- Usar umbrales distintos por grupo puede no estar permitido en tu dominio: consultalo antes de desplegarlo.
- Si `Y` está sesgada (clase 223), todas las métricas que dependen de `Y` heredan el sesgo.

Estas métricas sirven para auditar grupos. No demuestran que una decisión sea justa para una persona concreta.

**Puente:** medir exige acceder a datos sensibles. La clase 225 muestra cómo publicar estadísticas limitando lo que revelan de cada persona.

### Practicá antes de los ejercicios

1. **Selección de 0.30 y 0.45: ¿cuál es la razón?**
   Respuesta: `0.30/0.45 = 0.67`, por debajo de la referencia orientativa de 0.8.
2. **¿Equalized odds exige igual PPV?**
   Respuesta: no. Exige igual TPR e igual FPR.
3. **¿Puede un score calibrado dar brechas grandes de TPR?**
   Respuesta: sí; en la simulación son 0.833 contra 0.377.
4. **¿Qué cambia al mover un umbral: el score o la decisión?**
   Respuesta: solo la decisión.

### Ideas para llevarte

- Cada métrica responde una pregunta distinta; nombrala antes de calcularla.
- Calibración, paridad predictiva y equalized odds no son sinónimos.
- Con tasas base distintas hay que priorizar, y esa decisión se documenta.
- La elección depende del daño y del contexto, no solo de la matemática.

## 📖 Definiciones y características

- **Atributo protegido** `A`: variable demográfica sensible (sexo, raza, edad). En la práctica nunca está sola — hay **proxies** (zip code, nombre, historial).
- **Demographic parity (DP)**: `P(Ŷ=1 | A=0) = P(Ŷ=1 | A=1)`. Métrica: `DP_gap = |selection_rate(A=0) − selection_rate(A=1)|`. **Regla del 80%**: ratio ≥ 0.8 como señal orientativa usada en Estados Unidos (no es un aprobado legal; confirmalo en la fuente oficial).
- **Equal opportunity**: `P(Ŷ=1 | Y=1, A=0) = P(Ŷ=1 | Y=1, A=1)`. O sea, **TPR igual**. Solo a los positivos reales se les exige misma tasa de aceptación.
- **Equalized odds** (Hardt-Price-Srebro 2016): equal opportunity **+ FPR igual**. `EO_gap = max(|TPR_diff|, |FPR_diff|)`.
- **Calibration** (emparentada con predictive parity, que compara PPV; Chouldechova 2017): `P(Y=1 | Ŝ=s, A=a)` es igual entre grupos para todo score s. Un score 0.7 significa "70% chance" tanto para A=0 como para A=1.
- **Impossibility theorem** (Kleinberg-Mullainathan-Raghavan 2017 + Chouldechova 2017): si `P(Y=1|A=0) ≠ P(Y=1|A=1)` (base rates diferentes) y el clasificador no es perfecto, **no existe** clasificador que sea simultáneamente calibrado por grupo y con equalized odds. Es matemático, no técnico — no se resuelve con más datos.
- **Accuracy-fairness trade-off**: forzar una paridad sobre un clasificador óptimo de Bayes no puede subir la accuracy y, con tasas base distintas, suele **bajarla**. La pregunta política es cuánta accuracy estamos dispuestos a sacrificar.
- **Tooling**: [`fairlearn`](https://fairlearn.org/) (Microsoft) — `MetricFrame`, `ThresholdOptimizer`. [`aif360`](https://aif360.res.ibm.com/) (IBM) — 70+ métricas y mitigadores. Ambas open source.

## 📂 Dataset / recursos

- **Dataset notebook**: sintético binario con un atributo protegido `A∈{0,1}` y base rates diferentes (60% vs 40%) — necesario para que el teorema de imposibilidad se active.
- **Dataset real recomendado para tarea**: [Adult / Census Income](https://archive.ics.uci.edu/dataset/2/adult) (UCI) con `sex` como atributo protegido, o [COMPAS](https://github.com/propublica/compas-analysis) (ProPublica) con `race`.
- Librerías: `numpy`, `pandas`, `scikit-learn`. Opcional: `fairlearn`.

## 🧪 Ejercicios

1. **Selection rate por grupo**: entrenar `LogisticRegression` baseline. Calcular `P(Ŷ=1|A=0)` y `P(Ŷ=1|A=1)` y el `DP_gap`. ¿Cumple regla del 80%?
2. **TPR y FPR por grupo**: armar `confusion_matrix` separada por grupo. Calcular `equal_opportunity_gap = |TPR_0 − TPR_1|` y `equalized_odds_gap = max(|TPR_diff|, |FPR_diff|)`.
3. **Calibration curves por grupo**: binning de scores en 10 bins. Para cada bin y cada grupo, graficar `mean(y_true) vs mean(y_score)`. ¿Las curvas coinciden?
4. **Romper calibración**: ajustar threshold por grupo (`t_0`, `t_1`) tal que se cumpla DP exacta. Recalcular el PPV por grupo y comparar la brecha (la calibración del score no cambia). (Demostración numérica del teorema.)
5. **Post-processing Hardt**: buscar `(t_0, t_1)` que **minimicen** `equalized_odds_gap` y reportar el costo en accuracy global. Tabla: baseline vs DP-fixed vs EO-fixed.

## 📝 Homework verificable

Notebook con:

1. Cargar **Adult Census** (UCI). Atributo protegido: `sex`. Target: `income > 50K`.
2. Entrenar baseline `LogisticRegression` + reportar accuracy, AUC.
3. Calcular las tres métricas: `DP_gap`, `equal_opportunity_gap`, `equalized_odds_gap` y **calibration_gap** (max |calibration(A=0) − calibration(A=1)| sobre bins).
4. Implementar post-processing con threshold por grupo que minimice `EO_gap` sujeto a `accuracy_drop ≤ 3pp`.
5. Tabla final: 3 modelos (baseline, DP-mitigated, EO-mitigated) × 5 métricas (accuracy, AUC, DP_gap, EO_gap, calibration_gap). Discutir cuál elegirías y **por qué** — no hay respuesta universal.

**Criterio de aceptación**: las 4 métricas implementadas a mano (no llamando a `fairlearn`), el `EO_gap` mitigado < 0.05, y un párrafo justificando la elección de métrica en función del **dominio de aplicación** (crédito vs admisión universitaria vs medicina).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `DP_gap = 0` pero el modelo es claramente injusto | DP ignora el ground truth — si las base rates difieren, forzar DP puede empeorar la utilidad para el grupo desfavorecido. **Fix**: reportar también equal opportunity. |
| Calibration "perfecta" pero TPR diferente entre grupos | Es el resultado natural cuando las base rates difieren — el teorema de imposibilidad en acción. **Fix**: documentar el trade-off explícitamente, no esconderlo. |
| Quitar el atributo protegido del input "soluciona" el problema | **Fairness through unawareness** — no funciona: zip code, nombre, historial son **proxies**. **Fix**: medir igual con A presente. |
| Threshold único 0.5 para todos los grupos | Asume que los scores significan lo mismo en cada grupo. **Fix**: medir calibración antes de asumirlo. |
| Usar accuracy global para comparar fairness | Accuracy global puede subir y empeorar al grupo minoritario simultáneamente (Simpson). **Fix**: reportar accuracy **por grupo**. |
| `MetricFrame` de fairlearn devuelve `nan` | Algún grupo tiene 0 positivos predichos o 0 reales. **Fix**: filtrar splits estratificados; revisar tamaño mínimo por grupo (>30). |

## ❓ Preguntas frecuentes

**❓ ¿Cuál de las tres métricas uso?**

Depende del **dominio**. Crédito o contratación: **equal opportunity** (no negarle empleo a quien sí calificaría). Justicia penal / riesgo de reincidencia: **calibration** o **FPR equal**, que con tasas base distintas chocan entre sí (el debate ProPublica vs COMPAS giró exactamente sobre cuál priorizar). Publicidad: **DP** suele alcanzar. Pero la elección es **política, no técnica**.

**❓ ¿Demographic parity no es siempre lo que queremos?**

No. Si la base rate real difiere entre grupos (ej. distribución de ingresos), DP puede forzar al modelo a aceptar candidatos peores de un grupo y rechazar mejores de otro. **Equal opportunity** suele ser más defendible.

**❓ ¿El teorema de imposibilidad significa que fairness es imposible?**

No — significa que no se pueden satisfacer las **tres simultáneamente** cuando las base rates difieren. Hay que **elegir** cuál priorizar, y documentarlo. El paper de Chouldechova (2017) es lectura obligada.

**❓ ¿`fairlearn` o `aif360`?**

`fairlearn` para empezar (API más limpia, integrada con sklearn). `aif360` cuando se necesite catálogo amplio de mitigadores (pre/in/post-processing) y métricas exóticas. Ninguna sustituye entender las definiciones.

**❓ ¿Y la fairness individual?**

Otra familia (Dwork et al. 2012): "individuos similares deben recibir predicciones similares". Más difícil de operacionalizar (requiere métrica de similaridad justificable) y queda fuera del alcance de esta clase. El programa no la desarrolla en las clases siguientes.

## 🔗 Referencias

- Hardt, M., Price, E., Srebro, N. *Equality of Opportunity in Supervised Learning*, NeurIPS 2016. https://arxiv.org/abs/1610.02413
- Chouldechova, A. *Fair prediction with disparate impact: A study of bias in recidivism prediction instruments*, Big Data 2017. https://arxiv.org/abs/1610.07524
- Kleinberg, J., Mullainathan, S., Raghavan, M. *Inherent Trade-Offs in the Fair Determination of Risk Scores*, ITCS 2017. https://arxiv.org/abs/1609.05807
- Barocas, S., Hardt, M., Narayanan, A. *Fairness and Machine Learning* (fairmlbook.org), **cap. 3** — *Classification*.
- [`fairlearn` documentation](https://fairlearn.org/) — Microsoft, MIT license.
- [`AIF360` documentation](https://aif360.res.ibm.com/) — IBM, Apache 2.0.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-224-metricas-de-fairness-demographic-parity-equalized-odds-calibration-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-224-metricas-de-fairness-demographic-parity-equalized-odds-calibration-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 225 — Privacidad diferencial: intro](../225-privacidad-diferencial-intro/README.md)
