# Clase 229 — Capstone 1: problema tabular end-to-end (EDA, modelo, API, dashboard)

> Parte: **8 — Capstones** · Fuente: integrador de Partes 0-7 + Huyen, C. *Designing Machine Learning Systems* (O'Reilly, 2022) **caps. 4-7** + Géron, A. *Hands-On ML*, 3ª ed. caps. 2-3. ⏱️ Duración estimada: **180 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Integrar en un único proyecto entregable **todo lo aprendido en Partes 0-7**: cargar un dataset tabular real, hacer EDA, construir un pipeline `ColumnTransformer` reproducible, entrenar y tunear un modelo gradient-boosting con **MLflow tracking**, serializar el modelo, exponerlo vía **FastAPI con Pydantic v2**, construir un **dashboard Streamlit con SHAP**, y dejar todo bajo **CI con GitHub Actions**. La entrega debe poder reproducirse desde un clon limpio con `uv sync` y un `docker compose up`.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Diseñar un pipeline ML end-to-end siguiendo el flujo de Huyen (Designing ML Systems): data → features → modelo → tracking → serving → monitoring.
- Tunear un gradient-boosting con **Optuna** (≥50 trials) y loguear cada run en **MLflow** con parámetros, métricas y artefactos.
- Exponer el modelo en **FastAPI** con schemas **Pydantic v2** validados y latencia P95 < 200 ms.
- Construir un **dashboard Streamlit** con explicaciones **SHAP** por predicción + drift monitor (Evidently).
- Publicar una **Model Card** (Mitchell et al. 2019) con uso intencionado, métricas por subgrupo y limitaciones conocidas.

## 🗺️ Fases del capstone

| # | Fase | Duración | Entregable |
|---|---|---|---|
| 1 | EDA | 25 min | `notebooks/01_eda.ipynb` + reporte `ydata-profiling` |
| 2 | Feature engineering | 25 min | `src/features.py` con `ColumnTransformer` reproducible |
| 3 | Modelo + tuning | 40 min | `src/train.py` con Optuna 50 trials + MLflow runs ≥3 |
| 4 | Tracking + Model Card | 20 min | `mlruns/` + `MODEL_CARD.md` |
| 5 | API FastAPI | 35 min | `src/api/main.py` con `/predict`, `/health`, OpenAPI |
| 6 | Dashboard + CI | 35 min | `app.py` Streamlit con SHAP + `.github/workflows/ci.yml` |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Baseline | El modelo más tonto razonable: el piso que hay que superar. |
| Pipeline | Preprocesamiento y modelo unidos en un solo objeto. |
| Fuga (*leakage*) | Información que no vas a tener al predecir y que se cuela al entrenar. |
| Umbral | Probabilidad a partir de la cual actuás. |
| Contrato de la API | Qué campos, tipos y rangos acepta el servicio. |

**Recorrido de la lección:** planificar → fases → decisiones → proyecto mínimo → calidad → errores.

### 1. El problema y la intuición

Un capstone rara vez falla solo por el algoritmo: suele fallar porque las piezas no encajan. Pensalo como construir una casa: primero el plano, después una estructura completa aunque sea chica, y recién al final las terminaciones. Acá la «estructura» es un recorrido de punta a punta (datos → modelo → API) que después mejorás.

### 2. Cómo planificar

Antes de abrir un notebook, escribí en el README cinco líneas:

1. **Decisión:** qué se va a hacer con la predicción (por ejemplo, contactar clientes en riesgo).
2. **Unidad y momento:** qué es una fila y qué se sabe en el instante de predecir.
3. **Métrica:** una principal para comparar modelos y un costo para elegir el umbral.
4. **Baseline y meta:** contra qué comparás.
5. **Alcance:** qué queda afuera.

Un ejemplo a mano de la métrica de negocio: perder un cliente cuesta 5 y contactarlo de más cuesta 1. Si un modelo deja escapar 20 bajas y contacta a 100 clientes que no se iban, cuesta `5·20 + 1·100 = 200`. Otro que deja escapar 50 y molesta a 20 cuesta `5·50 + 1·20 = 270`. Gana el primero, aunque «moleste» más.

### 3. Fases y decisiones

![Seis fases del capstone con su entregable y la vuelta atrás desde la evaluación](img/fases.svg)

Cada fase termina en un archivo que se puede revisar. Las decisiones que conviene dejar escritas:

| Decisión | Opción por defecto | Cuándo cambiarla |
|---|---|---|
| Split | Estratificado | Temporal si hay fechas; por grupo si un cliente se repite. |
| Modelo | Logística y luego boosting | Quedate con el simple si el complejo no gana con claridad. |
| Umbral | El de menor costo en validación | Si hay un cupo fijo, tomá los N de mayor riesgo. |
| Serving | API | Un proceso por lotes si nadie necesita la respuesta al instante. |

### 4. Proyecto mínimo ejecutable

Datos sintéticos de bajas de clientes. Las demás herramientas (Optuna, MLflow, SHAP, Streamlit) se agregan **después** de que esto funcione.

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(42)                      # semilla: mismos datos siempre
n = 3000
df = pd.DataFrame({
    "meses": rng.integers(1, 72, n),
    "cargo": rng.uniform(20, 120, n).round(2),
    "plan": rng.choice(["mensual", "anual"], n, p=[0.6, 0.4]),
})
logit = -0.5 - 0.05 * df["meses"] + 0.03 * df["cargo"] - 1.2 * (df["plan"] == "anual")
y = (rng.random(n) < 1 / (1 + np.exp(-logit))).astype(int)    # 1 = se dio de baja
df.loc[rng.random(n) < 0.05, "cargo"] = np.nan       # faltantes, como en la vida real

# Se separa ANTES de ajustar nada: 60 % train, 20 % validación, 20 % test
X_tmp, X_te, y_tmp, y_te = train_test_split(df, y, test_size=0.2, stratify=y, random_state=0)
X_tr, X_va, y_tr, y_va = train_test_split(X_tmp, y_tmp, test_size=0.25, stratify=y_tmp, random_state=0)
print(len(X_tr), len(X_va), len(X_te), round(float(y.mean()), 3))
```

```python
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

def armar(modelo):
    # El preprocesamiento viaja DENTRO del modelo: se ajusta solo con cada fold de train
    prep = ColumnTransformer([
        ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), ["meses", "cargo"]),
        ("cat", OneHotEncoder(handle_unknown="ignore"), ["plan"]),
    ])
    return make_pipeline(prep, modelo)

candidatos = {
    "baseline": armar(DummyClassifier(strategy="prior")),
    "logistica": armar(LogisticRegression()),
    "boosting": armar(HistGradientBoostingClassifier(max_depth=3, random_state=0)),
}
for nombre, pipe in candidatos.items():
    auc = cross_val_score(pipe, X_tr, y_tr, cv=5, scoring="roc_auc")
    print(f"{nombre:10s} AUC={auc.mean():.3f} ± {auc.std():.3f}")
```

El boosting (0.791) no supera a la logística (0.803). Era esperable: los datos se generaron con una relación lineal en el logit. Con tus datos puede ser al revés; por eso se mide.

```python
from sklearn.metrics import roc_auc_score

modelo = candidatos["logistica"].fit(X_tr, y_tr)
p_va = modelo.predict_proba(X_va)[:, 1]

# Supuesto de negocio: perder un cliente cuesta 5, contactarlo cuesta 1
def costo(y_real, p, umbral):
    avisar = p >= umbral
    return int(5 * np.sum((y_real == 1) & ~avisar) + np.sum((y_real == 0) & avisar))

umbrales = np.arange(0.05, 0.96, 0.05)
costos = [costo(y_va, p_va, u) for u in umbrales]
umbral = float(umbrales[int(np.argmin(costos))])       # se elige en validación
print(f"umbral={umbral:.2f} costo={min(costos)} costo con 0.50={costo(y_va, p_va, 0.5)}")

p_te = modelo.predict_proba(X_te)[:, 1]                # el test se usa una sola vez
print(f"test AUC={roc_auc_score(y_te, p_te):.3f} costo={costo(y_te, p_te, umbral)}")
for plan in ["mensual", "anual"]:                      # métricas por subgrupo
    m = (X_te["plan"] == plan).to_numpy()
    detectados = np.mean(p_te[m & (y_te == 1)] >= umbral)
    print(plan, int(m.sum()), f"bajas={y_te[m].mean():.2f} recall={detectados:.2f}")
```

![Costo total en validación según el umbral de decisión](img/umbral.svg)

Bajar el umbral de 0.50 a 0.20 reduce el costo de validación de 568 a 287, porque dejar escapar una baja es cinco veces más caro. En test el costo es 310. El recall difiere por plan (0.96 contra 0.83): eso va a la Model Card.

Por último, guardar y servir:

```python
import tempfile
from pathlib import Path
from typing import Literal

import joblib
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

with tempfile.TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "modelo.joblib"
    joblib.dump(modelo, ruta)
    cargado = joblib.load(ruta)          # solo cargues archivos propios: joblib ejecuta código

class Cliente(BaseModel):                # el contrato de entrada
    meses: int = Field(ge=0, le=120)
    cargo: float = Field(gt=0)
    plan: Literal["mensual", "anual"]

app = FastAPI()

@app.post("/predict")
def predict(c: Cliente):
    p = float(cargado.predict_proba(pd.DataFrame([c.model_dump()]))[0, 1])
    return {"probability": round(p, 3), "avisar": p >= umbral}

api = TestClient(app)                    # llama a la app en memoria, sin red
bueno = api.post("/predict", json={"meses": 3, "cargo": 95, "plan": "mensual"})
malo = api.post("/predict", json={"meses": -3, "cargo": 95, "plan": "semanal"})
print(bueno.status_code, bueno.json())
print(malo.status_code, [e["loc"][-1] for e in malo.json()["detail"]])
```

La entrada válida responde 200; la inválida, 422, señalando `meses` y `plan`. `TestClient` sirve como base de un test de CI.

### 5. Criterios de calidad

- Un clon limpio llega al mismo resultado con los comandos del README.
- El modelo se compara con un baseline, con la dispersión de la validación cruzada.
- El test se usó una vez, después de fijar modelo y umbral.
- La API rechaza entradas imposibles y hay un test que lo comprueba.
- La latencia se **mide** (P95) en vez de suponerse.
- La Model Card dice dónde funciona peor.

### 6. Diagnóstico, cuándo usarlo y qué sigue

| Señal | Qué revisar primero |
|---|---|
| Métrica casi perfecta | Una columna que se completa después del evento. |
| CV buena y test malo | Split que no imita el uso real, o demasiadas pruebas sobre validación. |
| La API predice distinto que el notebook | Preprocesamiento duplicado a mano en vez de guardar el pipeline. |
| No termina nunca | Estás puliendo una fase antes de cerrar el recorrido completo. |

Esta arquitectura conviene cuando la decisión se repite y alguien consume la predicción. Si es un análisis de una sola vez, un informe alcanza. En la **clase 230** el problema cambia a texto o tiempo, y cambia sobre todo la forma de separar y evaluar.

### Practicá antes de los ejercicios

1. ¿Por qué el imputador va dentro del pipeline?
2. Con costos 5 y 1, un modelo deja escapar 10 bajas y contacta 40 de más. ¿Cuánto cuesta?
3. ¿Qué pasa si elegís el umbral mirando el test?
4. Tenés varias filas por cliente. ¿Sirve un split aleatorio por fila?

**Respuestas**

1. Para que su mediana salga solo del train de cada fold y viaje junto al modelo.
2. `5·10 + 40 = 90`.
3. El costo de test deja de ser una estimación honesta: ya participó en una decisión.
4. No: el mismo cliente quedaría en train y test. Separá por grupo.

### Ideas para llevarte

- Primero el recorrido completo, después la mejora.
- El AUC ordena modelos; el umbral lo decide el costo.
- El pipeline es la unidad que se guarda y se sirve.
- Un modelo simple que empata es una buena noticia.

## 📖 Definiciones y características

- **Stack 2026 recomendado**: `uv` (lock + venv) + `Polars` o `pandas 2.x` + `scikit-learn 1.5+` + `xgboost`/`lightgbm` + `optuna 4.x` + `mlflow 3.x` + `fastapi 0.115+` + `pydantic 2.x` + `streamlit 1.x` + `shap` + `evidently 0.7+` (su API cambió respecto de 0.4) + `docker compose`.
- **Métricas clasificación**: ROC-AUC (ranking), F1 al threshold elegido, log-loss (calibración), Brier score, PR-AUC si hay desbalance >10:1.
- **Métricas regresión**: RMSE, MAE, R², MAPE (cuidado con `y≈0`).
- **Threshold selection**: el modelo devuelve probabilidad; el **threshold** se elige por F1, Youden's J, o coste-beneficio. No usar 0.5 por default.
- **MLflow run**: una ejecución de entrenamiento con `params`, `metrics`, `tags` y `artifacts` (modelo + plots). Optuna integra vía `MLflowCallback` (paquete `optuna-integration`).
- **FastAPI schema**: `BaseModel` Pydantic v2 con `Field(..., ge=0, le=100)` para validar rangos; OpenAPI auto-generado en `/docs`.
- **Streamlit dashboard**: app reactiva en Python puro; cachear cargas pesadas con `@st.cache_resource`.
- **Model Card** (Mitchell 2019): documento corto con uso intencionado, datos de entrenamiento, métricas por subgrupo, consideraciones éticas, limitaciones.
- **CI smoke test**: GitHub Actions corre `pytest` + levanta la API en background + hace `curl /health` → debe responder 200.

## 📂 Dataset / recursos

- **Dataset sugerido** (elegí uno): **UCI Adult** (clasificación binaria, 48K filas, mix num+cat), **Telco Customer Churn** (Kaggle, 7K filas, churn binario), o **Ames House Prices** (Kaggle, 1.5K filas, regresión).
- **Librerías**: `pandas` o `polars`, `scikit-learn`, `xgboost`/`lightgbm`, `optuna`, `mlflow`, `fastapi`, `uvicorn`, `pydantic`, `streamlit`, `shap`, `evidently`, `joblib`, `pytest`, `httpx`.
- **Infra local**: Docker + `compose.yml` con 3 servicios (`mlflow`, `api`, `streamlit`).

## 🧪 Ejercicios

1. **EDA**: cargar dataset, generar `ydata-profiling` HTML, identificar missing, outliers, balance de clases. Documentar 5 hallazgos en `notebooks/01_eda.ipynb`.
2. **Pipeline FE**: armar `ColumnTransformer` con `OneHotEncoder(handle_unknown='ignore')` para cat, `StandardScaler` para num, `SimpleImputer` para missing. Persistir el preprocessor.
3. **Modelo + Optuna**: entrenar baseline (`LogisticRegression`) y challenger (`XGBClassifier`/`LGBMClassifier`). Tunear con Optuna 50 trials maximizando ROC-AUC sobre validación. Loguear cada trial en MLflow.
4. **API**: en `src/api/main.py`, definir `PredictRequest(BaseModel)` con todas las features tipadas y `PredictResponse(BaseModel)` con `probability` y `prediction`. Cargar modelo en `lifespan`. Endpoint `/predict` + `/health`.
5. **Dashboard**: `app.py` Streamlit con (a) form input → llama a la API y muestra predicción, (b) plot SHAP waterfall de la última predicción, (c) Evidently report comparando producción vs training data.

## 📝 Homework verificable

Entregar **un repo público en GitHub** con:

1. Estructura `src/`, `notebooks/`, `tests/`, `MODEL_CARD.md`, `README.md`, `pyproject.toml` lockeado con `uv`.
2. **MLflow tracking** con ≥3 runs registradas (baseline + 2 challengers) y artefactos (modelo, plots de ROC, calibration curve).
3. **FastAPI** con `/predict` y `/health`, schemas Pydantic v2 validados, OpenAPI en `/docs`, latencia P95 < 200 ms medida con `locust` o `httpx`.
4. **Dashboard Streamlit** con SHAP plot por predicción y screenshot en el README.
5. **Model Card** completa (uso intencionado, métricas por subgrupo si aplica, limitaciones).
6. **CI GitHub Actions** corriendo `pytest` + smoke test contra `/health` con la API levantada en el runner. Badge verde en el README.

**Criterio de aceptación**: clonar el repo desde cero → `uv sync` → `docker compose up` → API responde a `/predict` con un request válido → dashboard Streamlit accesible en `localhost:8501` → CI verde en GitHub.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Modelo tunea AUC=0.99 en validación, 0.65 en test | **Data leakage** — features computadas con info del futuro (target encoding sobre todo el dataset, no solo train). **Fix**: hacer `fit` del preprocessor **solo en train**, después `transform` en val/test. |
| ROC-AUC perfecto pero el modelo es inútil | **Target leakage** — alguna feature es proxy directo del target (ej. una fecha de cancelación cuando el target es `churn`). **Fix**: revisar feature importance, descartar las sospechosas. |
| `422 Unprocessable Entity` al llamar `/predict` | El request no cumple el schema: falta un campo, o su tipo o rango no valida. **Fix**: revisar el `detail` de la respuesta; usar `BaseModel` con `Field` y rangos explícitos; mirar `/docs`. |
| Latencia `/predict` > 1 segundo | Cargás el modelo en cada request. **Fix**: cargar en `lifespan` async context, mantener en memoria. Si sigue lento, batch predict o ONNX. |
| Streamlit re-entrena modelo en cada interacción | No cacheaste. **Fix**: `@st.cache_resource` para modelo, `@st.cache_data` para datos. |
| MLflow run sin artefactos, solo métricas | Olvidaste `mlflow.sklearn.log_model(model, name="model")` (en MLflow 2.x el argumento era `artifact_path`). **Fix**: loguear modelo + plots + `requirements.txt` para reproducibilidad total. |

## ❓ Preguntas frecuentes

**❓ ¿XGBoost o LightGBM?**

Cualquiera. LightGBM suele ser 2-5× más rápido en entrenamiento sobre datasets >100K filas; XGBoost tiene mejor soporte en producción legacy. Para el capstone: elegí uno y justificalo en el README.

**❓ ¿Necesito GPU?**

No. Datasets tabulares <1M filas entrenan en CPU en minutos con XGBoost/LGBM. Reservá GPU para deep learning (Parte 7).

**❓ ¿FastAPI o Flask?**

FastAPI. Pydantic v2 da validación automática + OpenAPI gratis + async nativo. Flask sigue siendo válido pero pedís el doble de boilerplate.

**❓ ¿Cómo pruebo la API en CI sin levantar Docker?**

`pytest` + `fastapi.testclient.TestClient(app)` (o `httpx.AsyncClient` con `transport=httpx.ASGITransport(app=app)`) — testea la app FastAPI in-process, sin red. Smoke test real con Docker corre en otro job del workflow.

**❓ ¿La Model Card es opcional?**

No. Es entregable obligatorio. 1-2 páginas Markdown con: propósito, datos, métricas por subgrupo (género/edad/región si aplica), limitaciones conocidas, contacto. Mitchell et al. 2019 tiene el template.

## 🔗 Referencias

- Huyen, C. *Designing Machine Learning Systems* (O'Reilly, 2022) — caps. 4 (Training Data), 5 (Feature Engineering), 7 (Model Deployment).
- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow*, 3ª ed. (O'Reilly, 2022) — caps. 2-3, el end-to-end project canónico.
- [MLflow Tracking](https://mlflow.org/docs/2.19.0/tracking.html) — runs, params, metrics, artifacts.
- [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) — Pydantic v2 + OpenAPI auto.
- [Streamlit docs](https://docs.streamlit.io/) — `cache_resource`, `cache_data`, layout.
- Mitchell, M. et al. [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993) (FAT* 2019) — el template oficial.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-229-capstone-1-problema-tabular-end-to-end-eda-modelo-api-dashboard-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-229-capstone-1-problema-tabular-end-to-end-eda-modelo-api-dashboard-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 230 — Capstone 2: NLP o series de tiempo end-to-end](../230-capstone-2-nlp-o-series-de-tiempo-end-to-end/README.md)
