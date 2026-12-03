# Clase 230 — Capstone 2: NLP o series de tiempo end-to-end

> Parte: **8 — Capstones** · Fuente: Hyndman & Athanasopoulos, [*Forecasting: Principles and Practice* (3ª ed.)](https://otexts.com/fpp3/) + Hugging Face [NLP course](https://huggingface.co/learn/nlp-course). ⏱️ Duración estimada: **180 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Entregar un segundo capstone end-to-end eligiendo **una de dos ramas**: (A) **NLP** — clasificación de texto / NER / RAG con transformers y endpoint FastAPI, o (B) **series de tiempo** — forecasting con baselines + modelos modernos, backtesting honesto e intervalos de predicción. En ambas ramas: tracking con MLflow, contenedorización con Docker, reproducibilidad con `uv` lock + seeds, Model Card, y discusión de drift (texto o forecast).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Elegir entre **NLP** o **series de tiempo** según interés/dominio y justificar la decisión en el README del proyecto.
- Construir un pipeline reproducible con **split honesto** (estratificado en NLP, temporal sin shuffle en series).
- Reportar métricas del dominio: **F1/accuracy + slice analysis** (NLP) o **sMAPE/MASE + pinball loss** (series).
- Servir el modelo en un endpoint **FastAPI** dockerizado, con MLflow tracking del entrenamiento.
- Detectar **drift** (Evidently text drift en NLP; KS sobre residuos en series) y documentarlo en la Model Card.

## 🗺️ Fases del capstone

| # | Fase | Entregable |
|---|---|---|
| 1 | Definición + dataset + Model Card v0 | `README.md` del proyecto con problema, métrica primaria y rama elegida. |
| 2 | EDA específico del dominio | NLP: distribución de longitudes, balance de clases, idioma. Series: STL, ACF/PACF, estacionariedad. |
| 3 | Split honesto + baselines | NLP: TF-IDF + Logistic / clase mayoritaria. Series: naive, seasonal naive, ETS, SARIMA. |
| 4 | Modelo moderno + MLflow tracking | NLP: fine-tune DistilBERT o sentence-transformers / RAG con FAISS. Series: NeuralProphet / Darts / Statsforecast (N-BEATS opcional). |
| 5 | Backtesting + intervalos | NLP: slice analysis (longitud, idioma, clase). Series: expanding window + cuantiles P10/P90. |
| 6 | Empaquetado + endpoint + drift | Docker + FastAPI (`/predict` o `/forecast`) + reporte de drift + Model Card final. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Horizonte | Cuántos pasos hacia adelante pronosticás. |
| Backtesting | Repetir el pronóstico desde varios momentos del pasado. |
| Naive estacional | Predecir el valor del mismo momento del ciclo anterior (p. ej., el mismo día de la semana pasada). |
| Cuantil P10 / P90 | Valores bajo los cuales debería caer el real el 10 % / 90 % de las veces. |
| Slice | Subconjunto donde medís por separado. |

**Recorrido de la lección:** elegir rama → fases → series de punta a punta → texto mínimo → calidad → errores.

### 1. El problema y la intuición

En series y en texto es fácil obtener un número que engaña. Es como estudiar con el examen resuelto al lado: si el modelo ve el futuro, o si el test repite las frases del train, la nota no dice nada sobre lo que pasará después.

### 2. Cómo planificar

Elegí **una** rama según los datos que puedas conseguir, no según la moda:

| Pregunta | Rama NLP | Rama series |
|---|---|---|
| ¿Qué es una fila? | Un texto con etiqueta | Un valor en una fecha |
| ¿Cómo separo? | Estratificado y sin textos repetidos | Por tiempo |
| ¿Contra qué comparo? | TF-IDF + logística | Naive estacional |
| ¿Dónde se rompe? | Negaciones, textos largos, otro idioma | Cambios de nivel, feriados |

Fijá además, **antes** de modelar, para qué se usa la salida, cada cuánto se actualiza y, en series, el horizonte.

### 3. Fases y decisiones

![Backtesting con ventana que crece: cada fila entrena con el pasado y evalúa los 14 días siguientes](img/backtesting.svg)

El orden es: definición → EDA → separación y baselines → modelo → intervalos o slices → endpoint. No pases al modelo moderno sin tener los baselines funcionando con el mismo evaluador.

### 4. Un ejemplo a mano

Valores reales `[10, 12]` y pronóstico `[11, 15]`: los errores son 1 y 3, y el MAE es 2. Si en train el naive estacional se equivocó 4 en promedio, `MASE = 2 / 4 = 0.5`.

Cuidado: la escala del MASE sale del **entrenamiento**. Que sea menor que 1 no garantiza ganarle al naive estacional en el período evaluado, y que sea mayor no implica perder. Compará siempre los dos en las mismas ventanas.

### 5. Proyecto mínimo ejecutable (series)

```python
import numpy as np
from sklearn.linear_model import Ridge

rng = np.random.default_rng(7)
t = np.arange(730)                                       # dos años diarios sintéticos
semana = np.array([0, 2, 3, 4, 8, 15, 11])[t % 7]
y = 100 + 0.05 * t + semana + rng.normal(0, 3, len(t))
H = 14                                                   # horizonte: dos semanas

def naive(hist):
    return np.repeat(hist[-1], H)

def naive_estacional(hist):
    return np.resize(hist[-7:], H)                       # repite la última semana

def ridge_con_lags(hist):
    lags = [1, 7, 14]
    X = np.array([[hist[i - k] for k in lags] for i in range(14, len(hist))])
    modelo = Ridge(alpha=1.0).fit(X, hist[14:])
    serie = list(hist)
    for _ in range(H):                                   # recursivo: usa sus propias predicciones
        serie.append(modelo.predict([[serie[-k] for k in lags]])[0])
    return np.array(serie[-H:])
```

```python
def mase(real, pred, hist):
    escala = np.mean(np.abs(hist[7:] - hist[:-7]))       # error del naive estacional en train
    return np.mean(np.abs(real - pred)) / escala

def smape(real, pred):
    return np.mean(2 * np.abs(real - pred) / (np.abs(real) + np.abs(pred)))

cortes = [len(y) - H * k for k in range(8, 0, -1)]       # 8 ventanas que avanzan en el tiempo
modelos = {"naive": naive, "estacional": naive_estacional, "ridge": ridge_con_lags}
errores = {}
for nombre, f in modelos.items():
    m, s = [], []
    for c in cortes:
        hist, real = y[:c], y[c:c + H]                   # nunca se mira el futuro
        pred = f(hist)
        m.append(mase(real, pred, hist))
        s.append(smape(real, pred))
    errores[nombre] = m
    print(f"{nombre:10s} MASE={np.mean(m):.3f} sMAPE={100 * np.mean(s):.2f} %")
```

Ridge queda en MASE 1.048: mayor que 1 y, aun así, mejor que el naive estacional medido en las mismas ventanas (1.089). La ventaja es chica; antes de elegirlo, preguntate si justifica mantenerlo. Con el criterio «MASE < 1.0» del homework, este modelo no aprobaría.

Ahora los intervalos. El margen se calibra con los errores de las primeras ventanas y se evalúa en las posteriores:

```python
def pinball(real, q, tau):
    d = real - q
    return float(np.mean(np.maximum(tau * d, (tau - 1) * d)))

# Calibración: residuos de las primeras 4 ventanas. Evaluación: las 4 siguientes.
residuos = np.concatenate([y[c:c + H] - ridge_con_lags(y[:c]) for c in cortes[:4]])
q10, q90 = np.quantile(residuos, [0.1, 0.9])
reales = np.concatenate([y[c:c + H] for c in cortes[4:]])
preds = np.concatenate([ridge_con_lags(y[:c]) for c in cortes[4:]])
cobertura = np.mean((reales >= preds + q10) & (reales <= preds + q90))
print(f"margen: {q10:.2f} a {q90:+.2f}")
print(f"cobertura={cobertura:.2f} (objetivo 0.80)")
print(f"pinball P10={pinball(reales, preds + q10, 0.1):.3f} P90={pinball(reales, preds + q90, 0.9):.3f}")
```

![Valores reales de las últimas cuatro ventanas junto al pronóstico y su banda P10 a P90](img/intervalos.svg)

La banda debía cubrir el 80 % y cubrió el 75 % de 56 días. Con tan pocos puntos, y errores que pueden estar relacionados entre sí, no alcanza para afirmar que está mal calibrada; se informa y se vigila.

### 6. La rama NLP en chico

Frases sintéticas, para mostrar por qué existen los slices:

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import f1_score
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression

cosas = ["producto", "envío", "servicio", "precio", "empaque"]
buenas = ["excelente", "bueno", "rápido", "genial"]
malas = ["pésimo", "malo", "lento", "horrible"]
def frases(adjetivos, plantilla):
    return [plantilla.format(c, a) for c in cosas for a in adjetivos]

train = frases(buenas, "el {} fue {}") + frases(malas, "el {} fue {}")
y_train = [1] * 20 + [0] * 20
simples = frases(buenas, "{}: {}") + frases(malas, "{}: {}")
negadas = frases(buenas, "el {} no fue {}") + frases(malas, "el {} no fue {}")

clf = make_pipeline(TfidfVectorizer(), LogisticRegression()).fit(train, y_train)
print("simples F1 =", round(f1_score(y_train, clf.predict(simples), average="macro"), 2))
etiq_neg = [0] * 20 + [1] * 20                           # «no fue bueno» es negativo
print("negadas F1 =", round(f1_score(etiq_neg, clf.predict(negadas), average="macro"), 2))
```

F1 1.0 en frases simples y 0.0 en las negadas: el modelo suma pesos de palabras y no aprendió que «no» invierte el sentido, porque nunca lo vio. Un promedio de ambos grupos escondería el problema. Con datos reales los números no serán tan extremos.

### 7. Criterios de calidad

- Los baselines y el modelo pasan por el **mismo** evaluador.
- Se reporta el error por ventana, horizonte o slice, además del promedio.
- Los intervalos informan su cobertura observada.
- El endpoint rechaza entradas imposibles (horizonte negativo, texto vacío).
- La Model Card dice cuándo reentrenar.

### 8. Diagnóstico, cuándo usarlo y qué sigue

| Señal | Qué revisar primero |
|---|---|
| El error casi desaparece | Una feature usa el valor que querés predecir. |
| El error crece con el horizonte | Es habitual al pronosticar en forma recursiva; informalo por horizonte. |
| Cobertura muy baja | Residuos medidos sobre train, o de un período más tranquilo. |
| Buen F1 y quejas | Slices que no mediste. |

Si el naive estacional ya cumple el objetivo del negocio, usalo. Si necesitás explicar causas, un pronóstico no alcanza. En la **clase 231** pasás a imágenes, donde en lugar de crear las features reutilizás las de un modelo preentrenado.

### Practicá antes de los ejercicios

1. ¿Por qué no se mezclan las filas de una serie?
2. Real 20, cuantil P90 estimado 18. ¿Cuál es la pinball loss?
3. Tu MASE es 0.9 y el del naive estacional es 0.8 en las mismas ventanas. ¿Quién gana?
4. ¿Por qué un lag de 1 obliga a pronosticar en forma recursiva a 14 días?

**Respuestas**

1. Porque el modelo entrenaría con datos posteriores a los que predice.
2. `0.9 · (20 − 18) = 1.8`.
3. El naive estacional: su error es menor.
4. Porque para el día 2 hace falta el valor del día 1, que todavía no existe.

### Ideas para llevarte

- La separación debe imitar el momento de uso.
- El baseline define si hay proyecto.
- Un intervalo sin cobertura medida no dice cuánto confiar.
- Los slices muestran lo que el promedio tapa.

## 📖 Definiciones y características

- **sMAPE** (symmetric MAPE): `mean(2·|y−ŷ| / (|y|+|ŷ|))`. Acotada en [0, 2], no estalla cuando `y=0` (a diferencia de MAPE).
- **MASE** (Mean Absolute Scaled Error): error escalado por el error del **naive estacional in-sample**. `MASE<1` ⇒ error menor que el del naive estacional **in-sample** (no garantiza ganarle en el test); comparable entre series de distinta escala.
- **Pinball loss** (quantile loss): `max(τ·(y−ŷ), (τ−1)·(y−ŷ))`. Loss correcta para **predicción de cuantiles** (intervalos P10/P90).
- **Backtesting expanding window**: `train[0:T₀] → predict[T₀:T₀+h]`, luego `train[0:T₀+h] → predict[...]`, etc. No re-mezcla; respeta el orden temporal.
- **Slice analysis (NLP)**: medir métricas por subconjunto (longitud del texto, idioma, clase) — un F1 global de 0.92 puede esconder F1=0.40 en textos largos.
- **Fine-tuning ligero**: entrenar solo la cabeza (head) de un transformer pre-entrenado o aplicar **LoRA** (adapters de bajo rango) → 10–100× menos parámetros entrenables.
- **RAG (Retrieval-Augmented Generation)**: embeddings → vector index (FAISS) → recuperar top-k → LLM responde con contexto. Reduce alucinaciones, no requiere fine-tuning.
- **Drift de forecast**: residuos `y−ŷ` cuya distribución cambia en el tiempo — señal de que el modelo necesita re-entrenamiento.

## 📂 Dataset / recursos

- **Rama A — NLP**: IMDB reviews (50K, binario), AG News (120K, 4 clases), o reseñas de Yelp en español. Para RAG: Wikipedia dump pequeño o docs internos.
- **Rama B — Series**: M5 (Walmart, jerárquica), electricity load (UCI), o clima diario (NOAA). Mínimo 2 años con estacionalidad clara.
- Stack común: `uv` (Parte 7), Docker, MLflow, FastAPI, Evidently. NLP extra: `transformers`, `datasets`, `sentence-transformers`, `faiss-cpu`. Series extra: `statsmodels`, `statsforecast`, `darts` o `neuralprophet`.

## 🧪 Ejercicios

1. **Definición**: escribir el problema en 5 líneas (qué se predice, para qué, métrica primaria, baseline aceptable, costo de errar). Elegir rama A o B.
2. **EDA del dominio**: rama A → distribuciones de longitud y balance de clases por idioma; rama B → STL + ACF/PACF + test de estacionariedad ADF.
3. **Baselines**: rama A → TF-IDF + LogisticRegression; rama B → naive + seasonal naive + ETS. Loggear todo a MLflow.
4. **Modelo moderno**: rama A → fine-tune DistilBERT 2 epochs con `transformers.Trainer`; rama B → SARIMA o NeuralProphet con backtesting expanding window 5 folds.
5. **Endpoint + drift**: FastAPI con `/predict` (NLP) o `/forecast?horizon=14` (series), dockerizado. Reporte de drift entre primera y segunda mitad del test (Evidently o KS test manual).

## 📝 Homework verificable

Repositorio con:

1. `README.md` del proyecto con problema, rama elegida (A o B), métrica primaria y resultado.
2. Notebook de EDA + entrenamiento con seeds fijas (42) y MLflow tracking visible (screenshot o `mlruns/` versionado).
3. `Dockerfile` + `compose.yml` que levanten FastAPI + MLflow UI con un solo `docker compose up`.
4. Endpoint funcional: `curl -X POST localhost:8000/predict` (NLP) o `curl localhost:8000/forecast?horizon=14` (series) devuelve JSON válido.
5. **Model Card** (1 página) con métricas globales y por slice/horizonte, datos de entrenamiento, sesgos conocidos, y plan de monitoreo de drift.

**Criterio de aceptación**: el modelo moderno supera al mejor baseline en la métrica primaria (NLP: ≥ +3 puntos de F1; series: MASE < 1.0 y sMAPE menor que seasonal naive), el endpoint responde en <500 ms, y la Model Card identifica al menos un slice/horizonte donde el modelo es débil.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| sMAPE = 200% en algunos puntos | `y=0` con `ŷ>0`. Es el máximo de la métrica y un ε no lo evita. **Fix**: con ceros frecuentes, usar MAE o MASE. |
| Modelo de forecast "perfecto" en test | Hiciste `train_test_split` con `shuffle=True`. **Fix**: split temporal: `train = df[:T₀]`, `test = df[T₀:]`. Nunca shuffle en series. |
| `transformers` no carga pesos en Docker | Falta caché o no hay internet. **Fix**: descargar pesos en build (`RUN python -c "from transformers import ..."`) o montar volumen `~/.cache/huggingface`. |
| F1 global alto pero el cliente reclama | No hiciste slice analysis. **Fix**: reportar F1 por longitud/idioma/clase; un slice débil explica las quejas. |
| Intervalos P10/P90 cubren <50% del test | Modelo subestima la varianza. **Fix**: calibrar con conformal prediction o usar quantile regression con pinball loss directo. |
| `OOM` al fine-tunear DistilBERT en CPU | Batch size demasiado grande. **Fix**: `per_device_train_batch_size=8`, `gradient_accumulation_steps=4`, o usar adapters/LoRA. |

## ❓ Preguntas frecuentes

**❓ ¿NLP o series? ¿Cuál es más fácil?**

Series suele ser más rápido de prototipar (statsforecast entrena SARIMA sobre miles de series en minutos, sin GPU). NLP con transformers requiere GPU para fine-tuning serio, o aceptar fine-tuning lento en CPU con DistilBERT y `max_length=128`.

**❓ ¿Puedo usar GPT-4/Claude vía API en vez de fine-tunear?**

Sí — es válido como baseline en RAG o clasificación zero-shot, pero el capstone pide al menos **un modelo propio entrenado y versionado en MLflow**. La llamada a API puede ser el comparativo.

**❓ ¿Por qué MASE además de sMAPE?**

Porque MASE es **comparable entre series** (escala-invariante vs el naive estacional). Si reportás solo sMAPE, no podés saber si 12% es bueno o malo sin contexto. MASE < 1 ⇒ error menor que el del naive estacional in-sample; para saber si le gana en el test, medí los dos en las mismas ventanas.

**❓ ¿FastAPI o BentoML?**

FastAPI por default (ya cubierto en Parte 4). BentoML si necesitás batch inference automática, model registry integrado, o despliegue a SageMaker/Vertex con menos código.

**❓ ¿La Model Card es realmente necesaria?**

Sí — Mitchell et al. (Google, 2019) la propusieron por una razón: sin ella, nadie sabe qué slices son débiles ni cuándo el modelo se rompe. Es lo primero que un evaluador externo (o auditor) pide.

## 🔗 Referencias

- Hyndman, R., Athanasopoulos, G. *Forecasting: Principles and Practice* (3ª ed., 2021) — https://otexts.com/fpp3/
- Hugging Face NLP course — https://huggingface.co/learn/nlp-course
- Hvitfeldt, E., Silge, J. *Supervised ML for Text Analysis* (2021) — https://smltar.com/ (R, conceptos aplican)
- Statsforecast docs — https://nixtlaverse.nixtla.io/statsforecast/index.html
- Darts (forecasting deep + clásico) — https://unit8co.github.io/darts/
- Mitchell, M. et al. *Model Cards for Model Reporting* (FAT* 2019).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-230-capstone-2-nlp-o-series-de-tiempo-end-to-end-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-230-capstone-2-nlp-o-series-de-tiempo-end-to-end-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 231 — Capstone 3: visión por computadora con transfer learning](../231-capstone-3-vision-por-computadora-con-transfer-learning/README.md)
