# Clase 208 — Pipelines ETL/ELT con Airflow

> Parte: **5 — Ingeniería de Datos** · Fuente: Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 8** + [Airflow docs 2.10+](https://airflow.apache.org/docs/). ⏱️ Duración estimada: **80 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Escribir DAGs de **Airflow 2.x** con la API moderna (TaskFlow + `@dag`/`@task` decorators), entender la diferencia entre **ETL** (transform antes de cargar) y **ELT** (cargar al warehouse y transformar ahí), y orquestar un pipeline `extract → load → transform → notify` con retries, SLAs y backfill.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Escribir un DAG con TaskFlow API (`@dag`, `@task`) y entender el grafo resultante.
- Diferenciar ETL (clásico) de ELT (moderno, warehouse-first) y elegir según contexto.
- Configurar **retries**, **SLAs**, **trigger rules** (`all_success`, `one_failed`, `none_failed`), y **XComs**.
- Hacer **backfill** (`airflow dags backfill`) para reprocesar fechas históricas sin duplicar.
- Diagnosticar `Task stuck in queued`, `Worker died`, `DAG not appearing` con `airflow dags list`, logs, y `airflow.cfg`.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | ETL vs ELT — cuándo cada uno | El warehouse moderno cambió el default. |
| 2 | DAG = grafo dirigido acíclico | Vocabulario fundacional. |
| 3 | TaskFlow API vs Operators clásicos | Código más limpio en Airflow 2.x. |
| 4 | XComs — pasar data entre tasks | Su uso correcto y sus límites (no para GBs). |
| 5 | Schedule + catchup + backfill | Reprocesar histórico sin duplicar. |
| 6 | Sensors, hooks, providers | Esperar eventos externos, conectar a sistemas. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Tarea | Un paso del trabajo: extraer, cargar, transformar o avisar. |
| DAG | Las tareas más sus dependencias, sin ciclos. |
| Orquestador | El programa que decide qué tarea corre, cuándo y qué pasa si falla. |
| Fecha lógica | El período de datos que procesa un run, no la hora en que se ejecuta. |
| Idempotente | Ejecutar dos veces deja el mismo resultado que ejecutar una. |

**Recorrido de la lección:** el problema → el grafo → reintentos y backfill → ETL frente a ELT → el DAG en Airflow → diagnóstico.

> **Sobre la versión.** La clase se escribió para Airflow 2.x. Airflow 3 (2025) cambió varias piezas: los decoradores se importan desde `airflow.sdk`, `catchup` viene desactivado por defecto, `days_ago` y el parámetro `sla` ya no existen, y el backfill se lanza con `airflow backfill create`. Revisá qué versión tenés antes de copiar comandos.

### 1. El problema

Un script que baja datos, los carga y calcula un resumen funciona bien lanzado a mano. En producción aparecen preguntas que el script no contesta: ¿quién lo lanza cada día?, si falla la carga, ¿hay que volver a descargar?, ¿cómo reproceso la semana pasada?, ¿quién se entera de que no corrió?

### 2. La intuición

Pensá en una cocina con comandas. No se puede emplatar antes de cocinar, ni cocinar antes de tener los ingredientes. El jefe de cocina no cocina: mira qué está listo, reparte el siguiente paso y, si algo se quema, manda repetir **ese** paso, no toda la cena. Ese jefe es el orquestador.

### 3. El mecanismo: orden, reintentos y backfill

![Grafo de cinco tareas: extract, luego load y check, transform y finalmente notify](img/dag.svg)

El grafo del dibujo tiene cinco tareas. `extract` no depende de nadie; `load` y `check` esperan a `extract`; `transform` espera a `load`; `notify` espera a `transform` y a `check`. Un orden válido se obtiene repitiendo: «tomá las tareas cuyas dependencias ya terminaron». Salen cuatro tandas: `extract`; `load` y `check` (pueden ir en paralelo); `transform`; `notify`. Si hubiera un ciclo, ninguna tarea del ciclo quedaría libre jamás, y por eso se exige que el grafo sea **acíclico**.

Python trae ese algoritmo en la biblioteca estándar:

```python
from graphlib import TopologicalSorter

# cada clave espera a las tareas de su conjunto
dependencias = {
    "extract": set(),
    "load": {"extract"},
    "check": {"extract"},
    "transform": {"load"},
    "notify": {"transform", "check"},
}
orden = TopologicalSorter(dependencias)
orden.prepare()
tandas = []
while orden.is_active():
    listas = sorted(orden.get_ready())    # lo que ya puede correr
    tandas.append(listas)
    orden.done(*listas)                   # libera a las que esperaban
print(tandas)
```

Ahora los reintentos. Si una tarea falla por algo pasajero (la API no responde), se vuelve a intentar. Pero reintentar solo es seguro si la tarea es **idempotente**. Una forma habitual es «borrar el período y volver a escribirlo», dentro de una transacción. Compará las dos cargas:

```python
import sqlite3

con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE ventas (fecha TEXT, monto INT)")

def cargar_append(fecha):
    con.executemany("INSERT INTO ventas VALUES (?, ?)", [(fecha, 10), (fecha, 20)])

def cargar_idempotente(fecha):
    with con:                                         # borrar e insertar, o nada
        con.execute("DELETE FROM ventas WHERE fecha = ?", (fecha,))
        cargar_append(fecha)

def total():
    return con.execute("SELECT SUM(monto) FROM ventas").fetchone()[0]

fechas = ["2026-06-01", "2026-06-02", "2026-06-03"]
for nombre, cargar in [("append", cargar_append), ("idempotente", cargar_idempotente)]:
    con.execute("DELETE FROM ventas")
    for fecha in fechas:
        cargar(fecha)
    primera = total()
    for fecha in fechas:                              # reproceso: se repite todo
        cargar(fecha)
    print(nombre, primera, total())
```

La primera pasada da 90 con las dos. Después del reproceso, la carga que solo agrega muestra **180** (duplicó todo) y la idempotente sigue en **90**. Un **backfill** sano exige eso, y además que la tarea reciba la fecha lógica como parámetro y no use «hoy» por dentro.

![Total de ventas tras la primera carga y tras reprocesar, con append y con borrar e insertar](img/idempotencia.svg)

El reintento se puede imitar en pocas líneas:

```python
intentos = []

def extraer_inestable():
    intentos.append(1)
    if len(intentos) < 3:
        raise ConnectionError("API caída")
    return "datos"

def con_reintentos(tarea, retries):
    for numero in range(retries + 1):       # el primer intento no es un reintento
        try:
            return tarea()
        except ConnectionError as error:
            print("intento", numero + 1, "falló:", error)
    raise RuntimeError("sin más reintentos")

print(con_reintentos(extraer_inestable, retries=3), len(intentos))
```

Fallan los dos primeros intentos y el tercero devuelve los datos. Un orquestador real además espera entre intentos (`retry_delay`) y registra cada uno.

### 4. ETL o ELT

La diferencia es **dónde** se transforma. En ETL limpiás antes de cargar; si mañana cambia la regla, tenés que volver a extraer o haber guardado el crudo en otro lado. En ELT cargás el crudo al warehouse y transformás con SQL; cambiar la regla es volver a correr una consulta. ELT es cómodo cuando el warehouse es capaz; ETL se justifica cuando hay datos que **no deben** llegar sin enmascarar.

### 5. El mismo pipeline en Airflow

Airflow no está instalado en este repositorio, así que este bloque no se ejecuta aquí. La sintaxis corresponde a Airflow 3:

```text
from datetime import datetime, timedelta
from airflow.sdk import dag, task

@dag(schedule="@daily", start_date=datetime(2026, 6, 1), catchup=False)
def ventas():
    @task(retries=3, retry_delay=timedelta(minutes=2))
    def extract(ds=None):                 # ds: fecha lógica del run
        return f"s3://crudo/ventas/{ds}.csv"   # se pasa la ruta, no los datos

    @task
    def load(ruta):
        ...                               # borrar la fecha e insertar

    load(extract())                       # la llamada define la dependencia

ventas()
```

El valor que devuelve `extract` viaja como **XCom**, que por defecto se guarda en la base de metadatos: sirve para una ruta o un conteo, no para un DataFrame grande.

### Diagnóstico y cuándo usarlo

1. **El DAG no aparece:** mirá primero los errores de importación.
2. **Tarea en `queued`:** no hay worker libre o el pool está lleno.
3. **Datos duplicados:** la carga no es idempotente.
4. **El reproceso trae datos de hoy:** la tarea usa `datetime.now()` en vez de la fecha lógica.

Un orquestador vale la pena cuando hay varias tareas dependientes, horarios, reintentos y alguien que responde por ellas. Para un único script diario sin dependencias, un `cron` con buenas alertas alcanza. Airflow tampoco es para procesar datos pesados dentro del worker ni para streaming de baja latencia.

La **clase 209** muestra dos alternativas, Prefect y Dagster, que resuelven el mismo grafo con otra forma de pensarlo.

### Practicá antes de los ejercicios

1. En el grafo del dibujo, ¿qué tareas pueden correr a la vez?
2. ¿Por qué un reintento puede ser peligroso?
3. ¿Qué diferencia hay entre la fecha lógica y la hora de ejecución?
4. ¿Pasarías un DataFrame de 500 MB por XCom?

**Respuestas**

1. `load` y `check`, porque ambas solo esperan a `extract`.
2. Si la tarea ya escribió parte de los datos y no es idempotente, el reintento los duplica.
3. La fecha lógica identifica el período de datos; en un backfill se ejecuta hoy con una fecha lógica del pasado.
4. No: se guarda en almacenamiento y por XCom viaja la ruta.

### Ideas para llevarte

- Un DAG son tareas y dependencias; el orden sale del grafo.
- Sin idempotencia, reintentos y backfill duplican datos.
- La tarea recibe su fecha como parámetro.
- Airflow coordina; el cómputo pesado va en el motor adecuado.

## 📖 Definiciones y características

- **ETL** (Extract-Transform-Load): transformás en Python/Spark **antes** de cargar al warehouse. Patrón clásico cuando el warehouse era caro.
- **ELT** (Extract-Load-Transform): cargás raw al warehouse y transformás con SQL ahí. Patrón moderno (BigQuery/Snowflake/DuckDB son baratos para compute SQL).
- **DAG**: grafo de tareas con dependencias. En Airflow se define con `@dag` decorator + `@task` per tarea.
- **TaskFlow API**: introducida en Airflow 2.0. Devuelve valores de `@task` que se vuelven inputs de otras `@task` — Airflow infiere XComs automático.
- **XCom** (Cross-Communication): mecanismo para pasar pequeños valores entre tasks. Default backend: metadata DB. **No usar para GBs** — pasá referencias (paths S3) en su lugar.
- **Catchup**: si un DAG con `schedule='@daily'` se prende un lunes, ¿corre todos los días desde su `start_date`? Si `catchup=True`: sí (reprocesa retroactivo). Si `False`: arranca desde hoy. **Default `True` en Airflow 2** (`False` desde Airflow 3) — fuente de sorpresas caras.
- **Backfill**: reprocesar fechas específicas. En Airflow 2: `airflow dags backfill --start-date 2026-06-01 --end-date 2026-06-15 my_dag`; en Airflow 3: `airflow backfill create --dag-id my_dag --from-date 2026-06-01 --to-date 2026-06-15`.
- **Sensor**: tarea que espera un evento externo (archivo en S3, fila en DB) con polling. `reschedule` mode evita ocupar worker slot mientras espera.
- **Hook**: wrapper sobre un cliente externo (S3Hook, PostgresHook). Lee credenciales desde `Connections` UI.
- **Provider**: paquete con operators/hooks/sensors para una integración (`apache-airflow-providers-amazon`, `apache-airflow-providers-google`).

## 📂 Dataset / recursos

- **Stack ejemplo**: Airflow 2.10+ con docker-compose oficial.
- **Pipeline target**: extrae CSV → carga a DuckDB → transforma con SQL → publica métricas a Slack.
- Librerías: `apache-airflow>=2.10`, `duckdb`, `pandas`.

## 🧪 Ejercicios

1. **DAG mínimo TaskFlow**: 3 tasks: `extract` (descarga CSV), `transform` (limpia con pandas), `load` (escribe a DuckDB). Ver el grafo en `/graph`.
2. **Schedule + catchup**: `schedule='@daily'`, `start_date=days_ago(7)`, `catchup=True`. Verificá que Airflow crea 7 runs históricos. Cambiar a `catchup=False` y observar diferencia.
3. **Retries + SLA**: agregá `retries=3`, `retry_delay=timedelta(minutes=2)`, `sla=timedelta(minutes=10)` al `transform`. Simulá falla con `raise Exception("flaky")` y observá reintento.
4. **XCom**: `extract` devuelve un dict pequeño (filename + row count). `transform` lo recibe como argumento (TaskFlow autoinjecta). Verificá en la UI tab "XCom".
5. **Backfill**: `airflow dags backfill --start-date 2026-06-01 --end-date 2026-06-05 my_dag`. Confirmá que se ejecutan los 5 días sin duplicar (gracias a idempotencia con `execution_date` como key).

## 📝 Homework verificable

Repo con docker-compose Airflow + DAG que:

1. Corre cada hora (`schedule='@hourly'`).
2. Extrae data de una API pública (ej. CoinGecko BTC price), la carga a DuckDB.
3. Transforma con SQL (`run_sql` task usando `DuckDBHook`).
4. Calcula métrica (avg price 24h) y la postea a Slack via `SlackWebhookOperator`.
5. SLA de 5 min en `extract`, retries=3.
6. README con `docker-compose up`, comandos kubectl, captura de la UI.

**Criterio de aceptación**: el DAG corre 24 veces seguidas (1 día) sin fallar, los datos en DuckDB son idempotentes (re-run para misma hora no duplica), Slack recibe el mensaje cada hora.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| DAG no aparece en la UI | Sintaxis error en el archivo. **Fix**: `python my_dag.py` debe correr sin error; revisar `airflow dags list-import-errors`. |
| Catchup explota: 365 runs creados al arrancar | `catchup=True` (default en Airflow 2) con `start_date` de hace 1 año. **Fix**: `catchup=False` salvo que conscientemente quieras backfill. |
| `Task stuck in queued forever` | Worker no levantó, o pool agotado. **Fix**: `airflow tasks states-for-dag-run`, chequear logs del scheduler/worker, `airflow pools list`. |
| XCom serialization error con DataFrame | XCom default es JSON; un DataFrame no es JSON-serializable. **Fix**: serializá manual (`df.to_dict()`) o usá un custom XCom backend (S3, GCS). Mejor: no pasar GBs por XCom — pasá un path. |
| `start_date` en el futuro hace que no corra nunca | El scheduler ignora DAGs con `start_date > now()`. **Fix**: revisá timezone (UTC vs local) y que `start_date` sea pasado. |
| Variables de entorno no llegan al worker | `airflow.cfg` o Docker compose con env vars mal mapeados. **Fix**: `airflow info` muestra config real, comparar vs lo esperado. |

## ❓ Preguntas frecuentes

**❓ ¿Airflow, Prefect, Dagster, Mage — cuál elijo en 2026?**

- **Airflow**: estándar de la industria, max madurez, syntax verbosa.
- **Prefect 3**: API Python moderna, hybrid execution (Clase 209).
- **Dagster**: data-aware (assets), mejor lineage.
- **Mage**: notebook-first.

Para empresas grandes / equipos data engineering serios: Airflow. Para equipos chicos / ML-focused: Prefect o Dagster son más rápidos.

**❓ ¿ETL o ELT?**

ELT cuando: warehouse moderno (BigQuery/Snowflake), data analyst con SQL, transformaciones cambian seguido. ETL cuando: data muy sensible (no podés cargar raw al warehouse), transformaciones complejas (geo, ML inference), warehouse caro. La industria converge a **ELT con dbt** para SQL transforms post-load.

**❓ ¿XCom para pasar un DataFrame de 500 MB?**

No. XCom default está en la metadata DB (Postgres/MySQL) — vas a saturarla. Pasá un path S3 / GCS por XCom, y cada task lee/escribe del storage. O configurá `Custom XCom Backend` con S3.

**❓ ¿Tengo que aprender los Operators clásicos (`PythonOperator`, `BashOperator`)?**

Para mantener DAGs viejos: sí. Para nuevos: TaskFlow API es mejor. Pero algunos casos (operators provider-specific como `BigQueryInsertJobOperator`) siguen siendo más limpios sin TaskFlow.

**❓ ¿Cómo testeo un DAG?**

Tres niveles: (1) **import test**: `python my_dag.py` no rompe. (2) **unit test** de tasks: extraer la lógica a funciones puras + tests. (3) **integration**: `airflow dags test my_dag 2026-06-01` corre el DAG sin scheduler.

**❓ ¿Airflow corre el Python de mi DAG en cada heartbeat?**

Sí — el scheduler parsea todos los DAGs cada `min_file_process_interval` segundos. **No** pongas código pesado al top level (`requests.get(...)` en import time es un anti-pattern). Todo lo costoso va **dentro** de tasks.

## 🔗 Referencias

- Reis, J. & Housley, M. *Fundamentals of Data Engineering* (O'Reilly, 2022), **cap. 8** — *Queries, Modeling, and Transformation*.
- [Airflow docs 2.x](https://airflow.apache.org/docs/apache-airflow/3.3.1/) — TaskFlow API.
- [Awesome Apache Airflow](https://github.com/jghoman/awesome-apache-airflow).
- [dbt-core](https://docs.getdbt.com/) — el complemento natural para ELT.
- *Designing Data-Intensive Applications* (Kleppmann, 2017) — fundamentos.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-208-pipelines-etl-elt-con-airflow-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-208-pipelines-etl-elt-con-airflow-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 209 — Pipelines con Prefect o Dagster](../209-pipelines-con-prefect-o-dagster/README.md)
