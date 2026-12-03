# Clase 203 — Reentrenamiento programado

> Parte: **4 — MLOps** · Fuente: Huyen **cap. 9** + [Airflow docs](https://airflow.apache.org/) + [Prefect docs](https://docs.prefect.io/). ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Convertir el reentrenamiento en un proceso **programado, auditado y reversible**: DAG que cada N horas/días corre `pull-data → validate → train → evaluate → promote-if-better → notify`, con shadow/canary (Clase 204) antes del rollout pleno. Decidir entre **schedule fijo**, **trigger por drift** y **trigger por degradación** según el caso.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Diseñar un DAG (Airflow/Prefect/Dagster) que orqueste el reentrenamiento completo.
- Implementar el patrón **champion-challenger**: el modelo Production sigue sirviendo hasta que el challenger demuestra ser mejor en métricas de validación + en shadow.
- Configurar tres estrategias de trigger: `cron(0 2 * * MON)`, `on_drift > threshold`, `on_performance_degraded`.
- Garantizar **idempotencia** (re-runs no duplican datos) y **observabilidad** (logs estructurados, alertas en fallas).
- Diferenciar **online learning** (modelo actualiza con cada nueva muestra) de **continual training** (re-trainings periódicos).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Triggers: schedule vs drift vs degradation | Sin trigger correcto, retrainings caros sin mejora. |
| 2 | DAG = grafo de tareas con deps | Airflow/Prefect/Dagster son variaciones del mismo concepto. |
| 3 | Champion-challenger | Cómo evitar regresiones en producción. |
| 4 | Idempotencia | Re-runs no deben duplicar/destruir state. |
| 5 | Online vs continual training | Trade-off frescura vs estabilidad. |
| 6 | Catastrophic forgetting | Retraining puede olvidar lo aprendido si data es no-iid. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Champion | El modelo que hoy responde en producción. |
| Challenger | El candidato recién entrenado que quiere reemplazarlo. |
| Gate | Condición que hay que cumplir para avanzar. |
| DAG | Tareas con dependencias entre sí y sin ciclos. |
| Idempotente | Ejecutarlo dos veces deja lo mismo que ejecutarlo una. |

**Recorrido de la lección:** el problema → el gate a mano → simulación → idempotencia → disparadores y orquestador → diagnóstico → práctica.

### El problema

El mundo se mueve y el modelo queda quieto. Reentrenar a mano funciona hasta que alguien se olvida, y reentrenar y publicar sin mirar puede reemplazar un modelo bueno por uno peor. Hace falta un proceso que **entrene solo** pero **promueva con condiciones**.

Es como actualizar la receta de un restaurante: se cocina la versión nueva, se prueba contra la actual y solo entra a la carta si gana.

### El gate a mano

Regla de ejemplo: promover si `métrica_challenger > métrica_champion + 0,005`.

| Champion | Challenger | Diferencia | Decisión |
|---|---|---|---|
| 0,810 | 0,812 | +0,002 | no: la ganancia es menor que el margen |
| 0,810 | 0,824 | +0,014 | sí |
| 0,810 | 0,790 | −0,020 | no |

El margen evita cambiar de modelo por ruido. Los dos se miden sobre **los mismos datos**, que no se usaron para entrenar al candidato. Si compararas contra la métrica que el champion tenía el día que nació, mezclarías el cambio de modelo con el cambio del mundo.

![Flujo de reentrenamiento con validación de datos y gate de promoción](img/flujo.svg)

### Simulación de 12 meses

Creamos datos cuya regla rota poco a poco. Comparamos un modelo que nunca se reentrena con un proceso que cada mes entrena un candidato con datos de dos meses anteriores al de validación, y lo promueve solo si gana en ese mes de validación.

```python
import numpy as np
from sklearn.linear_model import LogisticRegression

def mes(t, n=1000):
    g = np.random.default_rng(100 + t)
    X = g.normal(size=(n, 2))
    angulo = 0.15 * t                              # la regla rota con el tiempo
    margen = np.cos(angulo) * X[:, 0] + np.sin(angulo) * X[:, 1]
    return X, (margen + g.normal(0, 0.3, n) > 0).astype(int)

def entrenar(meses):
    X = np.vstack([mes(t)[0] for t in meses])
    y = np.concatenate([mes(t)[1] for t in meses])
    return LogisticRegression().fit(X, y)

fijo = champion = entrenar([0])
acc_fijo, acc_gate, promovidos = [], [], []
for t in range(2, 14):                             # meses en producción
    candidato = entrenar([max(t - 3, 0), max(t - 2, 0)])
    X_val, y_val = mes(t - 1)                      # no se usó para entrenar
    if candidato.score(X_val, y_val) > champion.score(X_val, y_val) + 0.005:
        champion = candidato
        promovidos.append(t)
    X, y = mes(t)                                  # lo que llega ahora
    acc_fijo.append(fijo.score(X, y))
    acc_gate.append(champion.score(X, y))

print("promociones en los meses:", promovidos)
print("sin reentrenar:", round(acc_fijo[0], 3), "->", round(acc_fijo[-1], 3))
print("con gate:      ", round(acc_gate[0], 3), "->", round(acc_gate[-1], 3))
```

![Accuracy mensual de un modelo fijo frente a reentrenamiento con gate](img/degradacion.svg)

El modelo fijo termina cerca del azar. El que se actualiza aguanta mucho más, aunque **va siempre un poco atrasado**: aprende de meses que ya pasaron. Si en algún mes no hay promoción, también está bien: el gate hizo su trabajo.

### Idempotencia

Los orquestadores reintentan tareas. Si una tarea **agrega** filas, cada reintento las duplica; si **reemplaza** la partición de su fecha, no.

```python
agregando, por_fecha = [], {}

def cargar(fecha, filas):
    agregando.extend(filas)          # mal: acumula
    por_fecha[fecha] = list(filas)   # bien: reemplaza la partición

for _ in range(2):                   # la misma corrida, dos veces
    cargar("2026-03-01", [1, 2, 3])

print(len(agregando), sum(len(v) for v in por_fecha.values()))
```

La fecha debe ser la **de los datos que procesa la corrida**, no `datetime.now()`: así un backfill de marzo escribe en marzo.

### Tres disparadores

- **Calendario:** simple y predecible; puede entrenar sin necesidad.
- **Drift** (clase 202): reacciona a las entradas; que haya drift no implica que el modelo falle.
- **Degradación de la métrica:** el más directo, pero espera a que lleguen las etiquetas.

Se pueden combinar: un calendario como red de seguridad y un disparador por señal para reaccionar antes.

### En un orquestador

Airflow no está instalado acá; este es el esqueleto con la API de Airflow 3, sin ejecutar.

```text
from airflow.sdk import dag, task
import pendulum

@dag(schedule="0 2 * * *", start_date=pendulum.datetime(2026, 1, 1), catchup=False)
def reentrenamiento():
    @task
    def validar(): ...          # clase 206
    @task
    def entrenar(): ...
    @task
    def comparar(): ...         # gate; registra en MLflow (clase 195)

    validar() >> entrenar() >> comparar()

reentrenamiento()
```

### Diagnóstico, cuándo usarlo y qué sigue

- **Nunca promueve:** revisá si el margen es mayor que cualquier mejora posible, o si los datos nuevos traen etiquetas malas.
- **Promueve siempre:** el margen es menor que el ruido, o se evalúa sobre datos de entrenamiento.
- **La métrica oscila:** la ventana puede ser demasiado corta.
- **Cae en grupos o épocas anteriores:** la ventana olvidó historia; mezclá una muestra vieja.

No automatices la publicación si un error es caro y difícil de revertir, o si las etiquetas no son confiables. Un gate offline tampoco prueba que el challenger funcione con tráfico real: eso se mide en la **clase 204** con shadow y canary.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Champion 0,900, challenger 0,904, margen 0,005. ¿Se promueve?
2. ¿Por qué el mes de validación no puede estar en el entrenamiento del candidato?
3. Una tarea falla después de insertar la mitad de las filas y se reintenta. ¿Qué diseño evita duplicados?
4. Las etiquetas llegan a los 60 días. ¿Qué disparador tarda más en reaccionar?

**Respuestas**

1. No: la diferencia es 0,004.
2. La métrica saldría optimista para el challenger.
3. Reemplazar la partición completa dentro de una transacción, o un *upsert* por clave.
4. El de degradación de la métrica.

### Ideas para llevarte

- Automatizar el entrenamiento no es automatizar la promoción.
- Champion y challenger se comparan sobre los mismos datos recientes.
- Toda tarea debe poder repetirse sin daño.
- La ventana equilibra frescura contra memoria.
- Guardá el champion anterior para poder volver.

## 📖 Definiciones y características

- **DAG** (Directed Acyclic Graph): grafo de tareas con dependencias, ejecutable por un scheduler. Airflow popularizó los DAGs definidos en Python; Prefect/Dagster/Mage son alternativas modernas.
- **Champion**: modelo activo en producción (alias `@champion` en MLflow, Clase 195).
- **Challenger**: candidato nuevo entrenado. Promueve a champion solo si pasa todos los gates (validation metric + shadow + canary).
- **Promotion gate**: criterio que debe cumplirse para que el challenger reemplace al champion. Ej: `f1_test > f1_champion + 0.005 AND no_regression_in_protected_slices`.
- **Idempotencia**: re-ejecutar la misma tarea con los mismos inputs produce el mismo output, sin efectos colaterales acumulativos. Implementación típica: usar `execution_date` como key, sobrescribir destino, evitar `INSERT INTO` sin `WHERE NOT EXISTS`.
- **Backfill**: re-ejecutar el DAG para fechas pasadas (Airflow soporta nativo). Útil para corregir bugs o llenar gaps.
- **Online learning**: el modelo actualiza con cada muestra/mini-batch que llega. Funciona bien con SGD-based (LR, RF online, RL). No funciona con XGBoost/RF batch.
- **Continual training**: re-trainings periódicos (cada hora/día/semana) sobre data acumulada. Más común y más simple que online learning.
- **Catastrophic forgetting**: cuando retraining sobre data reciente "olvida" patrones que aprendió antes. Mitigación: incluir data histórica en cada retraining, regularización (EWC en deep learning).

## 📂 Dataset / recursos

- **Pipeline target**: Airflow local (Docker), o Prefect Cloud free tier, o GitHub Actions schedule.
- Librerías: `apache-airflow>=2.9`, `prefect>=3`, `mlflow`, `evidently`.

## 🧪 Ejercicios

1. **DAG mínimo (Airflow o Prefect)**: 5 tareas: `pull_data → validate_data → train → evaluate → promote`. Cada tarea es una función Python. Schedule diario.
2. **Champion-challenger**: en `promote`, comparar challenger.f1 vs champion.f1 (leídos de MLflow). Promover solo si `challenger.f1 > champion.f1 + 0.005`. Sino, logear `[skipped] challenger no es significativamente mejor` y dejar champion intacto.
3. **Idempotencia**: ejecutá el DAG dos veces seguidas para la misma fecha. Verificá que no se duplican filas en `data/processed/`, ni se crean dos registros en MLflow con el mismo `execution_date`.
4. **Trigger por drift**: agregá una tarea inicial `check_drift` que (a) si PSI > 0.2 continúa el DAG, (b) si no, hace `raise AirflowSkipException` (skipea el resto). Resultado: solo se entrena si hay drift.
5. **Backfill**: simulá un bug en la tarea `validate_data` que ya corrió bien por una semana. Fixeá el bug, `airflow backfill create --dag-id mi_dag --from-date X --to-date Y` (Airflow 3; en 2.x era `airflow dags backfill`). Verificá que se re-procesan los días afectados sin duplicar registros downstream.

## 📝 Homework verificable

DAG en producción (o local con docker-compose) que:

1. Corre diariamente a las 02:00 UTC.
2. Pull últimos 30 días de data, valida con Great Expectations (Clase 206) — falla con alert si no pasa.
3. Re-entrena, evalúa contra hold-out + slices de fairness, registra en MLflow.
4. Compara contra champion: promueve a `@challenger` (alias) si métrica supera umbral.
5. Tarea `shadow_test` que durante 24 h compara predicciones challenger vs champion sobre tráfico real (Clase 204).
6. Tarea `promote_champion` (manual o auto) que reemplaza alias `@champion` solo si shadow OK.
7. Alertas Slack en cada falla del DAG + un resumen diario `[OK]` o `[NO TRAIN, no drift]`.

**Criterio de aceptación**: en una semana de operación, el DAG corrió 7 veces, ≥1 promoción real ocurrió, ≥1 skip por no-mejora ocurrió, y ningún re-run duplicó datos.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| DAG corre OK pero modelo no mejora | Probablemente estás re-entrenando solo con data reciente y olvidando histórico. **Fix**: ventana móvil grande (90+ días) o regularización temporal. |
| Re-run del DAG duplica filas en la DB de features | Insert sin idempotencia. **Fix**: `INSERT ... ON CONFLICT DO NOTHING` (Postgres) o `MERGE INTO` (SQL standard), usando `execution_date` como key. |
| Catastrophic forgetting visible: f1 sobre slices viejos cae 10% | El nuevo retraining sobre data fresca borró patrones viejos. **Fix**: incluir muestra de data histórica balanceada, o EWC. |
| Champion-challenger nunca promueve | Umbral muy estricto, o el modelo nuevo no es realmente mejor. **Fix**: investigar si es problema de calibración del umbral, o problema de data (ej. labels noise reciente). |
| DAG falla pero nadie se entera | Sin alerta en `on_failure_callback`. **Fix**: configurar callback Slack/Email. En Airflow: `default_args['on_failure_callback']`. |
| `TaskGroup` con N tareas paralelas satura el worker | Sin paralelismo control. **Fix**: en Airflow, `pool` con N slots; en Prefect, `concurrency_limit`. |
| MLflow runs sin tag de `dag_run_id` | Cuando algo falla, no podés trazar qué corrida del DAG generó el modelo X. **Fix**: `mlflow.set_tag("dag_run_id", context["dag_run"].run_id)`. |

## ❓ Preguntas frecuentes

**❓ ¿Airflow, Prefect, Dagster, Mage, Kubeflow Pipelines?**

**Airflow**: el estándar, máxima madurez, syntax verbosa, multi-cloud. **Prefect 3**: API Python moderna, hybrid execution (workers locales + cloud). **Dagster**: orientado a software-defined assets (data-aware). **Mage**: notebooks-first, UI fuerte. **Kubeflow Pipelines**: K8s-native, orientado a ML específicamente. Para empezar en ML: Prefect o Dagster suelen ser más rápidos que Airflow.

**❓ ¿Cada cuánto retrainear?**

Depende del **drift rate** del dominio: NLP general (cambios estacionales): mensual. Fraud (atacantes adaptativos): diario u online. Recommendation (catalog drift): horario. Empezar conservador y acelerar si las métricas justifican.

**❓ ¿Cuándo NO promover automáticamente?**

(1) Decisiones de alto impacto (préstamos, salud): siempre human-in-the-loop. (2) Cuando el A/B test online no es factible: requerir aprobación manual. (3) Cuando el dataset tiene mucho ruido reciente: filtrar antes de retrainar.

**❓ ¿`schedule` o trigger por evento?**

Para producción crítica: **ambos**. Schedule fijo como red de seguridad ("al menos 1 vez/día") + trigger por drift/degradación para ser reactivo. Falla del trigger no deja al sistema sin retraining.

**❓ ¿Cómo manejo training caro (días) en un DAG?**

Tarea `train` no corre en el worker Airflow — manda job a Vertex AI / SageMaker / Ray cluster vía API. La tarea Airflow es un proxy que polea hasta completion (`SageMakerTrainingOperator` lo hace).

**❓ ¿Y si el retraining empeora producción?**

Por eso existen los gates: shadow → canary → full rollout. Si la métrica online cae después de canary 10%: **rollback automático** del alias `@champion` al modelo previo, mantenido en el registry.

## 🔗 Referencias

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 9** — *Continual Learning and Test in Production*.
- [Airflow docs](https://airflow.apache.org/docs/apache-airflow/3.3.1/) — DAGs y operators.
- [Prefect docs](https://docs.prefect.io/) — flows modernos.
- Kirkpatrick et al. *Overcoming catastrophic forgetting in neural networks* (PNAS, 2017) — EWC.
- [SageMaker Pipelines](https://docs.aws.amazon.com/sagemaker/latest/dg/pipelines.html) — equivalente managed AWS.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-203-reentrenamiento-programado-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-203-reentrenamiento-programado-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 204 — Shadow deployment y canary releases](../204-shadow-deployment-y-canary-releases/README.md)
