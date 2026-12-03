# Parte 3 — Estadística Inferencial y Causal

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏮️ Parte anterior](../parte-2-deep-learning/README.md) · [⏭️ Parte siguiente](../parte-4-mlops/README.md)

**19 clases** · ~6 semanas (puede intercalarse con Parte 1) · ✅ Contenido completo (expansión 2026: effect size, BCa bootstrap, CUPED+sequential, DoubleML, Synthetic Controls, PyMC v5/NumPyro/ArviZ)

**Fuente principal:** **ISLP** ([*Statistical Learning with Python*](https://www.statlearning.com/)) — rigor matemático en tests, intervalos y diseño experimental. Complementado con **Bruce & Bruce** (*Practical Statistics for Data Scientists*, 2ª ed.), **Pearl** (*Book of Why*) para causalidad e **Imbens & Rubin** para inferencia causal moderna.

Cada clase tiene su `README.md` con objetivo, resultados de aprendizaje verificables, dataset recomendado, 5 ejercicios y homework con criterio de aceptación. Todas las 19 clases incluyen las tres secciones del patrón pedagógico v2.2.0:

- **📖 Definiciones y características** — términos técnicos con explicación y características clave.
- **⚠️ Errores comunes** — tabla de síntomas/mensajes con causa y solución concretas (las trampas que vienen de Parte 1 + las propias de inferencia).
- **❓ Preguntas frecuentes** — FAQs auténticas que aparecen al estudiar cada tema.

**📌 Cobertura moderna (audit 2026) — 6 clases dedicadas:**

Todos los temas modernos ahora son clases independientes con patrón completo + ejercicios + homework:

- Clase **177** → Effect size dedicado (Cohen's d, Hedges' g, Cliff's δ, CLES) con pingouin.
- Clase **184** → BCa bootstrap y APIs modernas de scipy (`scipy.stats.bootstrap`, `permutation_test`).
- Clase **186** → CUPED, sequential testing y always-valid p-values (Deng 2013, Howard 2021).
- Clase **189** → DoubleML / EconML para ATE/CATE con ML como nuisance (Chernozhukov 2018).
- Clase **191** → Synthetic Control Method dedicado (pysyncon, SparseSC, Synthetic DiD).
- Clase **193** → Stack bayesiano moderno: PyMC v5, NumPyro, ArviZ.

---

## 🎯 ¿De qué trata esta parte?

La parte que separa al data scientist del "sklearn user". Cubre **inferencia estadística** (tests, intervalos, bootstrap), **diseño de experimentos** (A/B testing real, no solo `p < 0.05`) e **inferencia causal** (DAGs, confounders, instrumentos, DiD, uplift) — herramientas que se usan a diario para responder preguntas tipo "¿esto que cambiamos en el producto realmente movió la métrica?" o "¿este coeficiente significa lo que creo que significa?".

Se intercala bien con la Parte 1 porque la mayoría de los problemas de evaluación de modelos (comparar dos clasificadores, decidir si una mejora es real) son problemas estadísticos disfrazados. Incluye una introducción a estadística bayesiana con PyMC para abrir la puerta a inferencia con incertidumbre explícita.

## 🧩 Problemas que resuelve

- Decidir si una diferencia observada es estadísticamente significativa o ruido.
- Diseñar un A/B test con tamaño de muestra y poder estadístico correctos, no a ojo.
- Aplicar el test correcto según los supuestos del dato (paramétrico vs no paramétrico, pareado vs independiente).
- Corregir comparaciones múltiples (Bonferroni, FDR) para no inflar el falso positivo.
- Estimar incertidumbre con bootstrap cuando los supuestos clásicos no aplican.
- Identificar confounders en un DAG y elegir la estrategia causal correcta (control, IV, DiD, uplift).
- Hacer una inferencia bayesiana básica con MCMC en PyMC.

## 🎓 Resultados de aprendizaje

Al finalizar esta parte, el estudiante podrá:

- Diseñar y analizar un A/B test end-to-end, incluyendo poder estadístico y corrección por múltiples métricas.
- Aplicar bootstrap para construir intervalos de confianza no paramétricos sobre cualquier estimador.
- Dibujar el DAG de un problema de negocio y justificar qué variables controlar.
- Implementar un modelo bayesiano simple en PyMC e interpretar el posterior.

## 🧭 Antes de empezar

**¿Qué es esto, en una frase?** Estadística inferencial es sacar conclusiones sobre muchos mirando solo a algunos, diciendo cuánto podés equivocarte; la inferencia causal pregunta además si una cosa **provocó** la otra.

Pensá en un botón nuevo de una tienda web. Con el botón viejo compraron 50 de cada 1000 visitas y con el nuevo, 58. ¿Es mejor el nuevo, o salió así por azar? ¿Y si además lo vieron sobre todo clientes frecuentes? Esta parte da herramientas para responder las dos dudas.

**Vocabulario mínimo**

| Término | Significado | En el ejemplo |
|---|---|---|
| Población | Todo aquello sobre lo que querés concluir | Todas las visitas futuras |
| Muestra | La parte que observás | Las visitas del experimento |
| Hipótesis nula | El supuesto de que no hay diferencia | Ambos botones convierten igual |
| p-value | Qué tan raro sería un resultado así si la nula fuera cierta | No es la probabilidad de que la nula sea cierta |
| Intervalo de confianza | Rango de valores compatibles con los datos | Cuánto podría subir la conversión |
| Effect size | Tamaño de la diferencia | Si la mejora importa para el negocio |
| Confounder | Algo que influye en la causa y en el efecto | Ser cliente frecuente |

**Qué conviene traer:** Python, NumPy y pandas ([Parte 0](../parte-0-prerrequisitos/README.md)). Ayuda haber visto la evaluación de modelos de la [Parte 1](../parte-1-machine-learning-clasico/README.md).

### De una pregunta a una decisión

![Ciclo: pregunta, diseño, datos, estimación y decisión](img/ciclo.svg)

Un análisis no arregla un mal diseño. Decidir la métrica y la cantidad de datos antes de mirar evita acomodar la historia al resultado.

### Qué método mirar primero

![Mapa de decisión entre pruebas clásicas, remuestreo, experimentos, causalidad y enfoque bayesiano](img/mapa-metodos.svg)

## 🗺️ Recorrido clase por clase

![Los cinco bloques de la Parte 3 y sus clases](img/recorrido.svg)

Los bloques están en orden de dependencia. En cada clase se indica **qué pregunta responde**.

### Bloque 1 · Azar y pruebas clásicas

Primero hay que saber cómo se comporta el azar, para reconocer cuándo un resultado se sale de lo esperable.

| Clase | Qué vas a entender |
|---|---|
| [**175** Distribuciones](175-distribuciones-normal-binomial-poisson-exponencial/README.md) | ¿Qué forma tiene el azar? Normal, binomial, Poisson y exponencial, el teorema central del límite y cómo comprobar el ajuste. |
| [**176** Test t](176-test-t-una-muestra-dos-muestras-pareado/README.md) | ¿Difieren dos promedios? Variantes de una muestra, independientes y pareada. |
| [**177** Effect size](177-effect-size-cohen-d-hedges-g-cliff-delta-pingouin/README.md) | ¿Cuán grande es la diferencia? Medidas que el p-value no entrega. |
| [**178** Chi-cuadrado](178-test-chi-cuadrado-de-independencia-y-bondad-de-ajuste/README.md) | ¿Se relacionan dos categorías, o los conteos siguen lo esperado? |
| [**179** ANOVA](179-anova-one-way-two-way/README.md) | ¿Y con tres o más grupos o dos factores? Compara medias y luego identifica cuáles difieren. |
| [**180** Tests no paramétricos](180-tests-no-parametricos-mann-whitney-wilcoxon-kruskal-wallis/README.md) | ¿Y si los datos son muy asimétricos u ordinales? Alternativas basadas en rangos. |
| [**181** Comparaciones múltiples](181-correccion-de-comparaciones-multiples-bonferroni-fdr/README.md) | ¿Qué pasa si pruebo muchas cosas? Aparecen hallazgos falsos; Bonferroni, Holm y FDR los controlan. |

### Bloque 2 · Cuánta incertidumbre hay

Un número solo no basta: hace falta saber cuánto podría cambiar con otra muestra.

| Clase | Qué vas a entender |
|---|---|
| [**182** Intervalos de confianza](182-intervalos-de-confianza/README.md) | ¿Entre qué valores está la media o la proporción? Cómo construirlos y qué **no** significan. |
| [**183** Bootstrap y permutación](183-bootstrap-y-permutation-tests/README.md) | ¿Y si no hay fórmula? Se remuestrean los datos o se mezclan las etiquetas. |
| [**184** BCa y scipy moderno](184-bca-bootstrap-scipy-permutation-test-moderno/README.md) | ¿Cómo corregir el sesgo y la asimetría del bootstrap simple? |

### Bloque 3 · Experimentos

Asignar al azar es la forma más directa de saber si un cambio causó un efecto.

| Clase | Qué vas a entender |
|---|---|
| [**185** A/B testing](185-a-b-testing-tamano-de-muestra-poder-estadistico/README.md) | ¿Cuántos usuarios necesito? Poder, tamaño de muestra y el riesgo de mirar antes de tiempo. |
| [**186** CUPED y pruebas secuenciales](186-cuped-sequential-testing-always-valid-p-values/README.md) | ¿Puedo terminar antes sin engañarme? Menos varianza y métodos válidos al mirar varias veces. |
| [**187** Diseño experimental](187-diseno-experimental/README.md) | ¿Y si un A/B simple no sirve? Bloques, factoriales, cruzados, switchback y clusters. |

### Bloque 4 · Causalidad cuando el azar no alcanza

Con datos observados las conclusiones dependen de supuestos. La clave es escribirlos y revisarlos.

| Clase | Qué vas a entender |
|---|---|
| [**188** DAGs e instrumentos](188-inferencia-causal-dags-confounders-instrumentos/README.md) | ¿Qué variables debo controlar y cuáles no? Confounders, colliders, mediadores e instrumentos. |
| [**189** DoubleML y EconML](189-doubleml-econml-ml-para-causalidad/README.md) | ¿Cómo estimar efectos con muchas variables y relaciones complejas, y ver si cambian entre personas? |
| [**190** Uplift y DiD](190-uplift-modeling-did-difference-in-differences/README.md) | ¿A quién conviene tratar? Y, con datos antes y después, ¿cuánto cambió respecto de un grupo de comparación? |
| [**191** Control sintético](191-synthetic-control-method-pysyncon/README.md) | ¿Y si solo una ciudad o país recibió la medida? Se construye una comparación combinando otras unidades. |

### Bloque 5 · Enfoque bayesiano

En vez de un sí o no, se actualiza una creencia sobre el parámetro con los datos.

| Clase | Qué vas a entender |
|---|---|
| [**192** Introducción bayesiana](192-bayes-intro-priors-posterior-mcmc-con-pymc/README.md) | ¿Cómo se combinan prior y datos? Posterior, muestreo MCMC y un primer modelo en PyMC. |
| [**193** PyMC, NumPyro y ArviZ](193-pymc-v5-numpyro-arviz-stack-bayesiano/README.md) | ¿Cómo escalar y diagnosticar? Modelos jerárquicos, convergencia y comparación de modelos. |

### Cómo saber que podés avanzar

- Explicás un p-value sin decir que es la probabilidad de que la hipótesis sea cierta.
- Informás tamaño del efecto e intervalo, no solo «significativo».
- Calculás el tamaño de muestra antes de lanzar un experimento.
- Dibujás un DAG y justificás qué variables controlar y qué supuestos quedan sin comprobar.

## 📚 Índice de clases (19)

- [175 — Distribuciones: normal, binomial, Poisson, exponencial](175-distribuciones-normal-binomial-poisson-exponencial/README.md)
- [176 — Test t (una muestra, dos muestras, pareado)](176-test-t-una-muestra-dos-muestras-pareado/README.md)
- [177 — Effect size dedicado: Cohen's d, Hedges' g, Cliff's δ con pingouin](177-effect-size-cohen-d-hedges-g-cliff-delta-pingouin/README.md)
- [178 — Test chi-cuadrado de independencia y bondad de ajuste](178-test-chi-cuadrado-de-independencia-y-bondad-de-ajuste/README.md)
- [179 — ANOVA (one-way, two-way)](179-anova-one-way-two-way/README.md)
- [180 — Tests no paramétricos: Mann-Whitney, Wilcoxon, Kruskal-Wallis](180-tests-no-parametricos-mann-whitney-wilcoxon-kruskal-wallis/README.md)
- [181 — Corrección de comparaciones múltiples (Bonferroni, FDR)](181-correccion-de-comparaciones-multiples-bonferroni-fdr/README.md)
- [182 — Intervalos de confianza](182-intervalos-de-confianza/README.md)
- [183 — Bootstrap y permutation tests](183-bootstrap-y-permutation-tests/README.md)
- [184 — BCa bootstrap y APIs modernas de scipy](184-bca-bootstrap-scipy-permutation-test-moderno/README.md)
- [185 — A/B testing: tamaño de muestra, poder estadístico](185-a-b-testing-tamano-de-muestra-poder-estadistico/README.md)
- [186 — CUPED, sequential testing, always-valid p-values](186-cuped-sequential-testing-always-valid-p-values/README.md)
- [187 — Diseño experimental](187-diseno-experimental/README.md)
- [188 — Inferencia causal: DAGs, confounders, instrumentos](188-inferencia-causal-dags-confounders-instrumentos/README.md)
- [189 — DoubleML / EconML: Machine Learning para causalidad](189-doubleml-econml-ml-para-causalidad/README.md)
- [190 — Uplift modeling, DiD (difference-in-differences)](190-uplift-modeling-did-difference-in-differences/README.md)
- [191 — Synthetic Control Method dedicado (pysyncon, SparseSC)](191-synthetic-control-method-pysyncon/README.md)
- [192 — Bayes intro: priors, posterior, MCMC con PyMC](192-bayes-intro-priors-posterior-mcmc-con-pymc/README.md)
- [193 — Stack bayesiano moderno: PyMC v5, NumPyro, ArviZ](193-pymc-v5-numpyro-arviz-stack-bayesiano/README.md)

## 📥 Material descargable — parte completa

Materiales consolidados con TODAS las clases de esta parte (útiles para revisar offline o imprimir el bloque entero):

- 📄 [Guía PDF — parte completa](../../docs/pdfs/parts/parte-3-estadistica-inferencial-completa.pdf) — todas las clases concatenadas con headings demoteados.
- 🎞️ [Presentación PPTX — parte completa](../../docs/presentaciones/parts/parte-3-estadistica-inferencial-completa.pptx) — portada + TOC + slides de cada clase.

---

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏮️ Parte anterior](../parte-2-deep-learning/README.md) · [⏭️ Parte siguiente](../parte-4-mlops/README.md)
