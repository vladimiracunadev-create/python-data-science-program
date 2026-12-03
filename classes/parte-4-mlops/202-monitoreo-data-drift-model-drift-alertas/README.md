# Clase 202 — Monitoreo: data drift, model drift, alertas

> Parte: **4 — MLOps** · Fuente: Huyen **cap. 8** + [Evidently AI docs](https://docs.evidentlyai.com/) + [NannyML](https://nannyml.readthedocs.io/) + Gama et al., *A Survey on Concept Drift Adaptation* (ACM, 2014). ⏱️ Duración estimada: **80 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Detectar antes que el negocio: **(a) data drift** (la distribución de features cambió), **(b) prediction drift** (la distribución de predicciones cambió), **(c) concept drift** (la relación X→y cambió). Configurar alertas que avisen *antes* de que la métrica de negocio caiga, no después.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Distinguir **data drift** (P(X) cambia), **prediction drift** (P(ŷ) cambia), **concept drift** (P(y|X) cambia) y elegir el test correcto para cada uno.
- Detectar drift con tests estadísticos: **PSI** (Population Stability Index), **K-S** (continuas), **chi-cuadrado** (categóricas), **Wasserstein** (más sensible que K-S en colas).
- Usar **Evidently AI** para generar reportes HTML con todos los tests + visualizaciones, y **NannyML** para estimar performance sin labels en producción (CBPE).
- Configurar alertas en Grafana / CloudWatch / Slack vía webhook cuando el drift score supera el umbral.
- Reconocer cuándo el "drift" es ruido (re-test con bonferroni) vs señal (acción).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | 3 tipos de drift y por qué importan distinto | Confundirlos lleva a "rentrenar" sin necesidad. |
| 2 | PSI: umbral 0.1 / 0.2 | El estándar de la industria; simple, interpretable. |
| 3 | K-S, chi-cuadrado, Wasserstein | Tests con propiedades distintas — elegir según feature. |
| 4 | Performance estimation sin labels (CBPE) | Cómo saber si el modelo empeora antes de tener ground truth. |
| 5 | Reference window vs current window | El qué se compara con qué. |
| 6 | Alertas: umbral + cooldown + canal | Sin diseño → alert fatigue. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Referencia | Datos que representan la normalidad, por ejemplo los del entrenamiento. |
| Actual | Datos recientes de producción que querés comparar. |
| Data drift | Cambia la distribución de las entradas, `P(X)`. |
| Concept drift | Cambia la relación entre entradas y respuesta, `P(y dado X)`. |
| PSI | Número que resume cuánto difieren dos repartos en intervalos (bins). |

**Recorrido de la lección:** el problema → PSI a mano → tests en código → el caso que el drift no ve → alertas → diagnóstico → práctica.

### El problema

Un modelo no avisa cuando deja de servir: sigue respondiendo con el mismo formato. Y la respuesta correcta (¿pagó?, ¿compró?) puede llegar semanas después. Mientras tanto solo podés mirar lo que sí tenés: las entradas y las salidas.

Es como un médico sin diagnóstico confirmado: toma la temperatura y la presión. Un valor raro no dice qué pasa, pero sí que conviene mirar.

### PSI a mano

Se parte la variable en bins, se calcula la proporción de cada bin en la referencia (`q`) y en lo actual (`p`) y se suma `(p − q)·ln(p / q)`.

Con tres bins, referencia `[0,5; 0,3; 0,2]` y actual `[0,3; 0,3; 0,4]`:

| Bin | `p − q` | `ln(p / q)` | Producto |
|---|---|---|---|
| bajo | −0,2 | −0,511 | 0,102 |
| medio | 0 | 0 | 0 |
| alto | +0,2 | 0,693 | 0,139 |

PSI = **0,241**. Ningún término es negativo, porque la diferencia y el logaritmo tienen el mismo signo. Con la regla habitual (cortes en 0,1 y 0,2) es un cambio para investigar. Son convenciones, no un test estadístico.

![Proporciones por decil de la referencia y de un lote desplazado, con su PSI](img/psi.svg)

### En código

Los bordes de los bins salen **solo de la referencia**, y los extremos se abren a infinito para no perder ningún valor nuevo.

```python
import numpy as np
from scipy.stats import ks_2samp, wasserstein_distance

def psi(ref, act, bins=10):
    bordes = np.quantile(ref, np.linspace(0, 1, bins + 1))
    bordes[0], bordes[-1] = -np.inf, np.inf
    q = np.histogram(ref, bordes)[0] / len(ref)
    p = np.histogram(act, bordes)[0] / len(act)
    q, p = np.clip(q, 1e-6, None), np.clip(p, 1e-6, None)   # evita ln(0)
    return float(np.sum((p - q) * np.log(p / q)))

rng = np.random.default_rng(42)
ref = rng.normal(0, 1, 50_000)
lotes = {"sin cambio": rng.normal(0, 1, 50_000),
         "media +0.5": rng.normal(0.5, 1, 50_000),
         "media +0.05": rng.normal(0.05, 1, 50_000)}
for nombre, act in lotes.items():
    ks = ks_2samp(ref, act)
    print(f"{nombre:12} PSI={psi(ref, act):.3f} KS={ks.statistic:.3f} "
          f"p={ks.pvalue:.2g} W={wasserstein_distance(ref, act):.3f}")
```

Mirá la tercera fila: el PSI es casi cero y, sin embargo, el p-valor es diminuto. El p-valor responde "¿hay alguna diferencia?" y con muchas filas detecta diferencias mínimas. PSI, el estadístico KS y Wasserstein responden "¿cuán grande es?". Wasserstein queda en las unidades de la variable, así que su umbral depende de cada columna.

### El caso que el drift no ve

Ahora entrenamos un clasificador y probamos dos cambios: en uno se mueven las entradas; en el otro las entradas quedan igual pero **se invierte parte de la regla**.

```python
from sklearn.linear_model import LogisticRegression

def mundo(n, desplazamiento=0.0, signo=1.0, semilla=0):
    g = np.random.default_rng(semilla)
    X = g.normal(desplazamiento, 1, (n, 2))
    margen = signo * X[:, 0] + X[:, 1]
    return X, (margen + g.normal(0, 0.5, n) > 0).astype(int)

X_ref, y_ref = mundo(5000, semilla=1)
modelo = LogisticRegression().fit(X_ref, y_ref)

casos = {"estable": mundo(5000, semilla=2),
         "data drift": mundo(5000, desplazamiento=1.0, semilla=3),
         "concept drift": mundo(5000, signo=-1.0, semilla=4)}
for nombre, (X, y) in casos.items():
    proba = modelo.predict_proba(X)[:, 1]
    estimada = np.mean(np.maximum(proba, 1 - proba))     # idea de CBPE
    print(f"{nombre:13} PSI x0={psi(X_ref[:, 0], X[:, 0]):.3f} "
          f"acc={modelo.score(X, y):.3f} acc estimada={estimada:.3f}")
```

![Accuracy real y estimada sin etiquetas en los escenarios estable, data drift y concept drift](img/tipos-drift.svg)

- Con **data drift** el PSI es enorme y sin embargo el modelo sigue acertando, porque la regla no cambió.
- Con **concept drift** el PSI es casi cero y la accuracy se derrumba.

La columna "acc estimada" es la idea detrás de CBPE: si las probabilidades están calibradas (clase 076), el promedio de la confianza aproxima la accuracy **mientras `P(y dado X)` no cambie**. En el último escenario la relación cambió y la estimación no se enteró: sigue alta aunque la accuracy real cayó. Para detectar un cambio de regla necesitás etiquetas, aunque sean de una muestra.

Un data drift tampoco es siempre inocuo: si los datos se van a una zona donde el modelo aproxima mal, la accuracy puede bajar. El PSI solo mira las entradas.

### Con las herramientas

Evidently no está instalado en este entorno; su API cambió entre versiones, así que fijá la que uses.

```text
from evidently import Report
from evidently.presets import DataDriftPreset

resultado = Report([DataDriftPreset()]).run(current_data=actual, reference_data=referencia)
resultado.save_html("drift.html")
```

### De la medición a la alerta

Una alerta útil necesita umbral, persistencia (varias ventanas seguidas), un tiempo mínimo entre avisos y alguien que sepa qué hacer.

```python
psi_diario = [0.04, 0.31, 0.05, 0.22, 0.27, 0.35, 0.33]
seguidos = 0
for dia, valor in enumerate(psi_diario, 1):
    seguidos = seguidos + 1 if valor > 0.2 else 0
    if seguidos == 3:                    # avisa una vez, al tercer día seguido
        print("alerta el día", dia)
```

El pico aislado del día 2 no avisa. El precio de la persistencia es reaccionar dos días más tarde.

### Diagnóstico, cuándo usarlo y qué sigue

1. **PSI alto en una sola columna:** revisá primero unidades, nulos y cambios en el pipeline.
2. **PSI alto en muchas:** puede haber cambiado la población.
3. **Entradas estables y métrica de negocio cayendo:** sospechá concept drift y conseguí etiquetas.

Con pocos datos por ventana el PSI es ruidoso: agrandá la ventana o usá menos bins. En la **clase 203** estas señales pasan a disparar un reentrenamiento.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Si `p` y `q` son iguales en todos los bins, ¿cuánto vale el PSI?
2. ¿Por qué no recalcular los bordes con los datos actuales?
3. El p-valor de KS es diminuto y el estadístico es 0,02. ¿Reentrenás?
4. ¿Qué tipo de drift no se ve mirando solo las entradas?

**Respuestas**

1. Cero.
2. Los bins se acomodarían al cambio y lo esconderían.
3. No por ese dato solo: la diferencia es chica. Mirá la métrica y el negocio.
4. El concept drift.

### Ideas para llevarte

- El drift de entradas es una pista, no una prueba de que el modelo falle.
- Mirá el tamaño del cambio, no solo la significancia.
- La referencia debe quedar fija mientras viva el modelo.
- Sin etiquetas, un cambio de regla puede pasar inadvertido.
- Una alerta sin acción asociada es ruido.

## 📖 Definiciones y características

- **Data drift** (covariate shift): `P_train(X) ≠ P_prod(X)`. Ej: en training los users tenían 18-65 años, en prod aparecen muchos >70. El modelo todavía es válido si la relación X→y no cambió, pero las predicciones serán menos confiables en zonas no vistas.
- **Prediction drift**: `P_train(ŷ) ≠ P_prod(ŷ)`. La distribución de salidas cambió. A veces es síntoma de data drift, a veces es legítimo (estacionalidad). No siempre malo.
- **Concept drift** (real drift): `P(y|X)` cambió — la relación entre features y target. Ej: durante COVID, "salir a la calle" pasó de actividad normal a anómala. Aún sin data drift, el modelo deja de servir. **Este es el más grave**, y el más difícil de detectar sin labels.
- **PSI** (Population Stability Index): `Σ (p_i - q_i) * ln(p_i / q_i)` sobre bins. Umbrales clásicos: <0.1 estable, 0.1-0.2 cambio menor, >0.2 shift significativo (acción).
- **K-S test** (Kolmogorov-Smirnov): estadístico = `sup|F_ref(x) - F_cur(x)|`. p-value bajo → distros distintas. Sensible al **centro** de la distribución.
- **Chi-cuadrado**: para variables categóricas. Compara frecuencias observadas vs esperadas.
- **Wasserstein distance** (Earth Mover's Distance): "cuánta tierra hay que mover" para transformar una distro en otra. Más sensible que K-S a diferencias en **cola**.
- **Reference window**: muestra del periodo de training (o un slice estable previo).
- **Current window**: muestra del periodo a evaluar (último día, última semana). Tamaño del window afecta sensibilidad (chico → ruidoso, grande → lento).
- **CBPE** (Confidence-Based Performance Estimation, NannyML): estima `accuracy` o `AUC` de producción usando solo las **probabilidades** del modelo (no labels). Asume bien-calibrado.

## 📂 Dataset / recursos

- **Dataset training**: California Housing — usado como **reference**.
- **Dataset "producción"**: California Housing con shift sintético (escalar `MedInc` × 1.5 para simular inflación, o filtrar `HouseAge > 30` para simular nuevo segmento).
- Librerías: `evidently`, `scipy`, `nannyml`, `scikit-learn`.

## 🧪 Ejercicios

1. **PSI manual**: bineá `MedInc` en 10 deciles (con bordes del reference). Calculá `p_ref`, `p_cur` y aplicá la fórmula PSI. Verificá que sin shift PSI < 0.05; con shift × 1.5 PSI > 0.5.
2. **K-S vs Wasserstein**: agregale outliers a 5% de la muestra de producción (multiplicá esos por 100). K-S podría no detectar (la mediana no cambió mucho); Wasserstein sí. Reproducí ambos casos.
3. **Reporte Evidently**: `Report(metrics=[DataDriftPreset()])` sobre `reference vs current`. Guardalo como HTML, abrilo, identificá qué features driftearon y con qué test.
4. **Performance estimada sin labels (CBPE)**: CBPE no detecta concept drift (supone que P(y|X) no cambió). Binarizá el target (California Housing es de regresión) y, con NannyML, fit el estimador sobre reference + predicciones. Aplicalo a current. Compará `estimated_accuracy` vs `actual_accuracy` (calculable porque tenés y en este ejercicio).
5. **Alerta**: escribí un script que (a) calcule PSI por feature, (b) si alguna >0.2 emite un POST a un webhook Slack/Discord, (c) usá cooldown de 4 h con un archivo `last_alert.txt` para evitar spamming.

## 📝 Homework verificable

Sistema de monitoreo que produce:

1. Job diario (Cron / Airflow / GH Actions schedule) que toma el snapshot de producción de las últimas 24 h y lo compara con el reference window.
2. Reporte Evidently HTML guardado en S3 / GCS (timestamped).
3. PSI dashboard en Grafana o Streamlit que muestra evolución por feature en los últimos 30 días.
4. Alerta a Slack si: PSI > 0.2 en cualquier feature, O drift score global > umbral, O CBPE estimated_accuracy cayó >5 puntos.
5. Runbook (`runbook.md`) con 3 escenarios: (a) drift de feature legítimo (cambio negocio) → retrainings, (b) drift por bug en pipeline → fix upstream, (c) concept drift → A/B test modelo nuevo.

**Criterio de aceptación**: simular un shift introducido a propósito (multiplicar feature × 2) dispara la alerta en <24 h. El runbook tiene pasos accionables, no descripciones genéricas.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| PSI = 0.3 pero el modelo sigue bien | Es **data drift sin concept drift** — la distribución cambió pero la relación X→y no. Verificá con un slice de labels. Si métrica de negocio OK: ajustá umbral. |
| Tests dan "drift" en TODO siempre | `n` muy grande → cualquier diferencia es "significativa". **Fix**: usar **effect size** (PSI, Cohen's d) en vez de solo p-value. p<0.05 no implica importancia práctica. |
| Alerta dispara 50 veces / día | Falta cooldown y/o el threshold es muy agresivo. **Fix**: agregar `min_alert_interval=4h`, agregar dedupe por feature, y subir threshold hasta que false positives <10%. |
| Reference window se actualiza cada deploy → drift "siempre 0" | Si el reference cambia con cada release, perdés la noción de drift. **Fix**: reference fija (el training set del modelo en prod) hasta el próximo retraining oficial. |
| Detecto drift pero no sé qué hacer | Falta runbook. **Fix**: para cada feature crítica, documentar: "si esto driftea, posible causa A/B/C, action 1/2/3". |
| CBPE da accuracy muy distinta a la real | El modelo está mal calibrado — CBPE asume probas confiables. **Fix**: calibración (Clase 076), y recordar que CBPE no ve cambios de P(y|X). Para regresión, NannyML ofrece DLE. |

## ❓ Preguntas frecuentes

**❓ ¿Cada cuánto retrainear?**

Hay 3 estrategias: (1) **schedule fijo** (cada lunes) — simple pero ciego. (2) **trigger por drift** (PSI > 0.3) — reactivo. (3) **trigger por performance degradation** (CBPE estima accuracy caída >X%) — mejor. La industria converge a (3) con fallback a (2). Ver Clase 203.

**❓ ¿PSI o KL divergence?**

PSI es simétrica (PSI(A,B) = PSI(B,A)) y robusta; KL no. PSI domina en la industria financiera; ML moderno usa también Wasserstein o Earth Mover's Distance. Para empezar: PSI.

**❓ ¿Mido drift por feature o multivariado?**

Por feature es interpretable ("MedInc driftó"). Multivariado (PCA + drift sobre componentes, o Maximum Mean Discrepancy) capta correlaciones nuevas. Ideal: ambos, pero un drift de feature suele ser suficiente para disparar investigación.

**❓ ¿Cómo evito alertas en feriados/temporadas?**

(1) Reference window por época: comparar diciembre 2026 vs diciembre 2025, no vs julio. (2) Modelar estacionalidad explícitamente (incluir `month`/`day_of_week` como feature). (3) Suprimir alertas en feriados conocidos.

**❓ ¿Evidently vs NannyML vs Whylogs vs Arize?**

**Evidently**: open-source, reportes HTML excelentes. **NannyML**: open-source, especialista en CBPE (estimar performance sin labels). **Whylogs**: librería de profiling minimalista de WhyLabs. **Arize**: SaaS comercial, dashboards e integraciones empresariales. Para empezar: Evidently + NannyML.

**❓ ¿Y si no tengo labels en producción?**

Es lo normal en muchos casos. Estrategias: (1) **CBPE** (NannyML) — estima con probas. (2) **Proxy labels** — métricas de negocio downstream (CTR, conversión). (3) **Active learning** — etiquetar un subset random para validar. (4) **Shadow scoring** — guardás predicciones + features y cuando llegan labels (días después), evaluás.

## 🔗 Referencias

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 8** — *Monitoring*.
- [Evidently AI](https://docs.evidentlyai.com/) — reportes y tests.
- [NannyML](https://nannyml.readthedocs.io/) — CBPE y DLE.
- Gama et al., *A Survey on Concept Drift Adaptation* (ACM Computing Surveys, 2014) — taxonomía clásica.
- [*Monitoring ML Models: Theory* (Tagliabue)](https://www.tecton.ai/blog/monitoring-machine-learning/) — visión práctica.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-202-monitoreo-data-drift-model-drift-alertas-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-202-monitoreo-data-drift-model-drift-alertas-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 203 — Reentrenamiento programado](../203-reentrenamiento-programado/README.md)
