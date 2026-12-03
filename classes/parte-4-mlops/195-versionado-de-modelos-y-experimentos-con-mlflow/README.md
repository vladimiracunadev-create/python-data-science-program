# Clase 195 — Versionado de modelos y experimentos con MLflow

> Parte: **4 — MLOps** · Fuente: Huyen, *Designing Machine Learning Systems* **cap. 6 + 11** + [docs MLflow 2.x](https://mlflow.org/docs/2.19.0/). ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Trackear experimentos de ML (parámetros, métricas, artefactos, código) con **MLflow Tracking**, registrar modelos en el **Model Registry** con stages (`None → Staging → Production → Archived`), y entender la diferencia conceptual con DVC: **DVC versiona el pipeline; MLflow versiona los runs**.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Levantar un servidor MLflow local (`mlflow ui` o `mlflow server`) y logear runs con `mlflow.start_run()` + `log_param`/`log_metric`/`log_artifact`.
- Usar **autolog** (`mlflow.sklearn.autolog()`) para que params/metrics se capturen sin código boilerplate.
- Registrar un modelo en el Model Registry (`mlflow.register_model`) y transicionarlo de `Staging` a `Production` con la API o la UI.
- Cargar un modelo registrado en producción con `mlflow.pyfunc.load_model("models:/MiModelo/Production")`.
- Configurar un **backend store** (PostgreSQL) y un **artifact store** (S3) para uso en equipo.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Tracking server: backend store + artifact store | Dónde van los metadatos vs los blobs (modelos, plots). |
| 2 | Runs, experiments, tags | Unidad atómica + agrupación + búsqueda. |
| 3 | `log_param`, `log_metric`, `log_artifact`, `log_model` | Las 4 primitivas. |
| 4 | Autolog por framework (sklearn, PyTorch, XGBoost, LightGBM) | Cero boilerplate cuando funciona — y sus límites. |
| 5 | Model Registry + stages | El camino entre "entrené esto" y "esto sirve la API". |
| 6 | MLflow Models flavor (`pyfunc`, `sklearn`, `pytorch`, ...) | Un mismo modelo se puede cargar en N runtimes. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Run | Una corrida de entrenamiento con todo lo que se anotó de ella. |
| Parámetro | Lo que elegiste antes de entrenar, por ejemplo `max_depth`. |
| Métrica | Lo que mediste después, por ejemplo el RMSE de validación. |
| Artefacto | Archivo producido por la corrida: modelo, gráfico, reporte. |
| Alias | Etiqueta móvil, como `champion`, que apunta a una versión del modelo. |

**Recorrido de la lección:** el problema → la intuición → un tracker mínimo → comparar corridas → registro y alias → MLflow real → práctica.

### 1. El problema

Probaste doce combinaciones. Los resultados quedaron en celdas del notebook, algunas ya sobrescritas, y hay archivos `modelo_final.pkl` y `modelo_final_v2.pkl`. Nadie puede decir con qué parámetros se entrenó el que está en producción.

### 2. La intuición

Es el cuaderno de laboratorio. Cada experimento ocupa una página con fecha, condiciones, resultado y la muestra guardada. El **registro de modelos** es la vitrina: algunas páginas se promueven y un cartel dice cuál está en uso.

### 3. El mecanismo paso a paso

1. **Abrir un run** y darle un identificador.
2. **Anotar parámetros** antes de entrenar.
3. **Entrenar y anotar métricas.**
4. **Guardar el modelo** como artefacto del run.
5. **Buscar** el mejor run según una métrica elegida de antemano.
6. **Registrar** ese modelo como versión y mover el alias.

Esto es un tracker en memoria sobre el dataset de diabetes incluido en `scikit-learn`.

```python
import hashlib
import pickle
from sklearn.datasets import load_diabetes
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import root_mean_squared_error
from sklearn.model_selection import train_test_split

X, y = load_diabetes(return_X_y=True)
X_tr, X_va, y_tr, y_va = train_test_split(X, y, random_state=42)
runs = []

for depth in (2, 4, None):
    params = {"max_depth": depth, "n_estimators": 100, "random_state": 42}
    modelo = RandomForestRegressor(**params).fit(X_tr, y_tr)
    runs.append({
        "run_id": f"run-{len(runs) + 1}",
        "params": params,
        "metrics": {
            "rmse_train": root_mean_squared_error(y_tr, modelo.predict(X_tr)),
            "rmse_val": root_mean_squared_error(y_va, modelo.predict(X_va)),
        },
        "tags": {"data_md5": hashlib.md5(X_tr.tobytes()).hexdigest()[:8]},
        "artifact": pickle.dumps(modelo),
    })

for r in runs:
    m = r["metrics"]
    print(r["run_id"], r["params"]["max_depth"],
          round(m["rmse_train"], 2), round(m["rmse_val"], 2))
```

| Run | `max_depth` | RMSE train | RMSE validación |
|---|---|---|---|
| run-1 | 2 | 55.19 | 54.00 |
| run-2 | 4 | 45.20 | 53.15 |
| run-3 | sin límite | 21.90 | 54.86 |

![RMSE de entrenamiento y de validación de los tres runs](img/runs.svg)

Si ordenaras por entrenamiento ganaría `run-3`, que sobreajusta. En validación gana `run-2`. Las diferencias de validación son de menos de 2 puntos sobre 53: con otra partición el orden podría cambiar. El tracker conserva los números; **interpretarlos** sigue siendo tu trabajo. Y como acá se eligió mirando validación, hace falta un test aparte para informar el resultado final.

### 4. El registro: versiones y alias

El registro separa "qué versiones existen" de "cuál se usa". El servicio pide `champion` y nunca menciona un número de versión.

```python
versiones = {}                     # numero -> run_id
alias = {}                         # nombre -> numero

def registrar(run):
    numero = len(versiones) + 1
    versiones[numero] = run["run_id"]
    return numero

def cargar(nombre):
    run_id = versiones[alias[nombre]]
    run = next(r for r in runs if r["run_id"] == run_id)
    return run_id, pickle.loads(run["artifact"])

alias["champion"] = registrar(runs[0])             # primera versión en uso
mejor = min(runs, key=lambda r: r["metrics"]["rmse_val"])
nueva = registrar(mejor)
print("antes:", cargar("champion")[0])
alias["champion"] = nueva                          # promover
print("después:", cargar("champion")[0])
alias["champion"] = 1                              # volver atrás
print("rollback:", cargar("champion")[0])
```

La salida es `run-1`, `run-2`, `run-1`. Promover y deshacer son cambios de un puntero: no se reentrena nada.

![El alias champion pasa de la versión 1 a la versión 2 sin cambiar el código del servicio](img/alias-registro.svg)

Un detalle de seguridad: `pickle.loads` puede ejecutar código al cargar. Solo cargá artefactos de un registro que controlás.

### 5. Cómo se ve con MLflow

Este bloque no se ejecuta acá porque MLflow no está instalado.

```text
import mlflow
from mlflow import MlflowClient

mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("diabetes")

with mlflow.start_run():
    mlflow.log_params(params)
    mlflow.log_metric("rmse_val", rmse_val)
    info = mlflow.sklearn.log_model(modelo, "model")

version = mlflow.register_model(info.model_uri, "diabetes-rf")
MlflowClient().set_registered_model_alias("diabetes-rf", "champion", version.version)
servido = mlflow.pyfunc.load_model("models:/diabetes-rf@champion")
```

Los **stages** (`Staging`, `Production`) que aparecen en los objetivos y ejercicios están marcados como obsoletos desde MLflow 2.9. En proyectos nuevos usá alias, como arriba.

### 6. Diagnóstico y cuándo usarlo

1. **No aparecen los runs:** el script y la interfaz apuntan a almacenes distintos. Compará la URI de ambos.
2. **Dos runs "iguales" dan distinto:** compará el hash de datos, la semilla y las versiones de librerías.
3. **El mejor run no se puede cargar:** se anotaron métricas pero no se guardó el modelo.
4. **La métrica no es comparable:** cambió la partición de validación entre corridas.

Usalo en cuanto compares más de un puñado de corridas o alguien más deba reproducirlas. Para un análisis único que no se va a desplegar, una tabla basta. MLflow no reemplaza a DVC: puede anotar qué datos usaste, pero no es un almacén de versiones de tus datasets.

En la **clase 196** vas a ver cómo asegurar que las features con las que entrenaste sean las mismas que recibe el modelo al servir.

> **Comprobá que entendiste:** ¿por qué conviene que el servicio cargue un alias y no un número de versión?

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿`max_depth` es parámetro o métrica? ¿Y el RMSE de validación?
2. ¿Qué run habrías elegido mirando solo entrenamiento y por qué es mala idea?
3. ¿Qué cambia en el registro al hacer rollback?
4. ¿Para qué sirve anotar el hash de los datos en el run?

**Respuestas**

1. `max_depth` es parámetro; el RMSE es métrica.
2. `run-3` (21.90), pero es el peor en validación.
3. Solo a qué versión apunta el alias.
4. Para saber si dos runs usaron los mismos datos antes de comparar sus métricas.

### Ideas para llevarte

- Un run reúne parámetros, métricas, artefacto y contexto.
- Se compara con la misma partición y la misma métrica.
- El registro separa versiones guardadas de versión en uso.
- Los alias permiten promover y volver atrás sin tocar código.
- Cargar un pickle es ejecutar código: cuidá de dónde viene.

## 📖 Definiciones y características

- **MLflow Tracking**: API + UI para registrar **runs** (params, metrics, artifacts, código source). Cada run pertenece a un **experiment** (agrupación lógica, ej. "fraud-detection-v2").
- **Backend store**: dónde se guardan los **metadatos** del run (params, metrics, tags). Opciones: filesystem (default `./mlruns`), SQLite, PostgreSQL, MySQL. Para equipo: Postgres.
- **Artifact store**: dónde se guardan los **blobs** (modelos, plots, datasets exportados). Opciones: filesystem local, S3, GCS, Azure Blob, HDFS. Para equipo: S3/GCS.
- **Run**: ejecución atómica de un experimento. Tiene un `run_id` (UUID), `start_time`, `end_time`, `status`, y N params/metrics/tags/artifacts.
- **Autolog**: hook que intercepta llamadas al framework (sklearn, XGBoost, PyTorch Lightning, …) y registra params/metrics sin código. Activar con `mlflow.<framework>.autolog()` antes del `.fit()`.
- **Model Registry**: catálogo central de modelos versionados. Cada modelo registrado tiene **versiones** (v1, v2, …), cada versión tiene un **stage** (`None`/`Staging`/`Production`/`Archived`) y aliases (desde MLflow 2.5+: `@champion`, `@challenger`).
- **MLflow Models**: formato estándar para guardar un modelo. Define un `MLmodel` YAML con uno o más **flavors** (sklearn, pyfunc, pytorch). `pyfunc` es el flavor universal — cualquier modelo se sirve como `predict(input_df)`.

## 📂 Dataset / recursos

- **Dataset**: California Housing (`sklearn.datasets.fetch_california_housing`) — 20 640 filas, regresión, sin problemas de PII.
- **Backend local**: SQLite (`mlflow server --backend-store-uri sqlite:///mlflow.db`).
- **Artifact local**: `./mlruns/artifacts`.
- Librerías: `mlflow>=2.10`, `scikit-learn`, `xgboost`.

## 🧪 Ejercicios

1. **Tracking manual**: entrená un `LinearRegression` y un `RandomForestRegressor` sobre California Housing. Para cada uno, abrí un run y logueá `n_estimators` (si aplica), `max_depth`, `rmse_train`, `rmse_test`. Comparalos en la UI (`mlflow ui --port 5000`).
2. **Autolog**: repetí el ejercicio anterior con `mlflow.sklearn.autolog()` y verificá que params + metrics + el modelo entero quedaron registrados sin código extra.
3. **Sweep de hiperparámetros**: corré 10 runs variando `max_depth ∈ {3, 5, 10, 15, 20}` y `n_estimators ∈ {50, 200}`. Usá `mlflow.search_runs()` para encontrar el mejor por `rmse_test`.
4. **Registry**: registrá el mejor modelo (`mlflow.register_model(model_uri, "housing-rf")`). Transicionalo a `Staging`, después a `Production` desde la API (`MlflowClient.transition_model_version_stage`).
5. **Carga en "producción"**: en una celda nueva, simulá un servicio que carga el modelo `Production` y predice una fila: `model = mlflow.pyfunc.load_model("models:/housing-rf/Production"); model.predict(X_one)`.

## 📝 Homework verificable

Notebook + carpeta `mlruns/` que contenga:

1. ≥ 10 runs en un experimento llamado `homework-195`.
2. Cada run con al menos `model_type`, `rmse_test`, `r2_test`, y el modelo logueado (`mlflow.sklearn.log_model`).
3. Un modelo registrado como `housing-best` con al menos una versión en stage `Production`.
4. Una celda final que carga `models:/housing-best/Production` y predice sobre 5 filas de test.

**Criterio de aceptación**: `mlflow.search_runs(experiment_names=["homework-195"], order_by=["metrics.rmse_test ASC"])` devuelve la fila top, y su `run_id` coincide con la versión `Production` del modelo registrado.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Los runs van a `./mlruns` y no aparecen en la UI | La UI está leyendo otro `--backend-store-uri`. **Fix**: lanzá `mlflow ui` desde el mismo directorio que el script, o explicitamente `mlflow ui --backend-store-uri ./mlruns`. |
| `mlflow.sklearn.autolog()` no registra el modelo | Suele pasar si se llama después del `.fit()`, con `log_models=False` o con una versión de scikit-learn no soportada. **Fix**: llamá a autolog antes de entrenar (si no hay run activo, MLflow crea uno). |
| `ConnectionRefusedError` contra el tracking server | El `MLFLOW_TRACKING_URI` apunta a un server que no está corriendo. **Fix**: chequeá `echo $MLFLOW_TRACKING_URI`. Si no querés server: `unset` esa variable, MLflow usa filesystem local. |
| Artefactos vacíos en la UI cuando uso S3 | El cliente no tiene credenciales AWS. **Fix**: `aws sts get-caller-identity` desde donde corre el script. Configurar `~/.aws/credentials` o variables `AWS_ACCESS_KEY_ID`/`AWS_SECRET_ACCESS_KEY`. |
| `RestException: RESOURCE_ALREADY_EXISTS` al crear el modelo registrado | `create_registered_model` falla si el nombre existe. **Fix**: usá `mlflow.register_model(model_uri, name)`, que agrega una versión nueva. Si querés borrar: `MlflowClient().delete_registered_model(name)` (cuidado: irreversible). |
| El stage `Production` está deprecated en logs | Desde MLflow 2.9+ se recomienda **aliases** (`@champion`) sobre stages. Stages siguen funcionando, pero migrar a `set_registered_model_alias(name, "champion", version)`. |

## ❓ Preguntas frecuentes

**❓ ¿MLflow vs Weights & Biases vs Neptune?**

MLflow es **open-source, self-hosted**, y el estándar de facto en empresas que no quieren un SaaS externo. W&B y Neptune tienen mejores UIs y features colaborativos (reports, sweeps integrados), pero son SaaS con costo por usuario. Para aprender y para deploys self-hosted: MLflow. Para equipos de research grandes con presupuesto: W&B.

**❓ ¿MLflow vs DVC?**

Resuelven cosas distintas. **DVC** (Clase 194): versionado de datos + pipeline reproducible (vive en el repo git). **MLflow**: tracking de runs + model registry (vive en un server). Se usan **juntos**: el `dvc.yaml` define cómo correr el pipeline; dentro del script, MLflow logea cada run.

**❓ ¿Debo usar `mlflow server` o `mlflow ui`?**

`mlflow ui` es el atajo para uso local. `mlflow server` permite configurar host, backend store y artifact store para que otros procesos o máquinas registren runs por su **API REST**. Para equipo: `server`. Para vos solo: `ui` alcanza.

**❓ ¿`pyfunc` o el flavor nativo (`sklearn`, `pytorch`)?**

Si vas a cargar el modelo desde Python y usar features específicas (acceso a `.coef_`, `.feature_importances_`): flavor nativo. Si vas a servirlo detrás de una API REST o desde otro lenguaje: `pyfunc` — abstrae todo a `predict(DataFrame) → array`.

**❓ ¿Qué pasa si pierdo `mlflow.db`?**

Perdés metadatos (params, metrics, run history). Los artefactos sobreviven si están en S3. **Backup**: `pg_dump` si usás Postgres, o copiar `mlflow.db` si SQLite. En producción: backend Postgres con backups gestionados por la nube.

**❓ ¿Cómo versionar el código junto al run?**

MLflow puede registrar el commit git (tag `mlflow.source.git.commit`) si corrés un script desde un repo y tiene GitPython disponible. Ese tag no avisa si hay cambios sin commitear: comprobalo vos. Política sana: el CI registra runs solo desde commits firmados.

## 🔗 Referencias

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 6** (experimentos) y **cap. 11** (model serving).
- [MLflow Docs](https://mlflow.org/docs/2.19.0/) — Tracking + Model Registry + Models.
- [`mlflow.sklearn.autolog`](https://mlflow.org/docs/2.19.0/python_api/mlflow.sklearn.html#mlflow.sklearn.autolog) — qué se captura automáticamente.
- [MLflow Model Registry](https://mlflow.org/docs/2.19.0/model-registry.html) — stages, aliases (2.5+), webhooks.
- [Comparativa MLflow vs W&B vs Neptune (2024)](https://neptune.ai/blog/mlflow-vs-wandb-vs-neptune) — tomar con grano de sal (parte interesada).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-195-versionado-de-modelos-y-experimentos-con-mlflow-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-195-versionado-de-modelos-y-experimentos-con-mlflow-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 196 — Feature stores (Feast)](../196-feature-stores-feast/README.md)
