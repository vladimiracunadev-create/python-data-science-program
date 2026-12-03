# Clase 212 — Data warehouses: BigQuery, Snowflake, DuckDB

> Parte: **5 — Ingeniería de Datos** · Fuente: Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 6 + 9** + docs oficiales. ⏱️ Duración estimada: **80 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Consultar y operar 3 data warehouses modernos desde Python: **BigQuery** (GCP, serverless, separación compute/storage), **Snowflake** (multi-cloud, virtual warehouses, time travel), **DuckDB** (embedded, OLAP local, no requiere server). Decidir cuál usar según escala, presupuesto y latencia.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Conectar a BigQuery (`google-cloud-bigquery`), Snowflake (`snowflake-connector-python`), DuckDB (`duckdb`) y ejecutar queries.
- Diseñar tablas con **particionado** (BigQuery: `PARTITION BY date_field`) y **clustering** (BigQuery, Snowflake) para reducir costos y latencia.
- Usar **`COPY INTO`** (Snowflake) y **`LOAD DATA`** (BigQuery) para bulk ingest desde S3/GCS.
- Aprovechar **time travel** (`SELECT ... AT(TIMESTAMP => ...)` Snowflake) para auditar / recuperar.
- Decidir DW: BigQuery (serverless, GCP-first), Snowflake (multi-cloud, separation, sharing), DuckDB (local/embedded), Redshift (legacy AWS).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Compute/storage separation | Por qué los DW modernos son baratos: solo pagás query. |
| 2 | Particionado vs clustering | Reducir bytes leídos. |
| 3 | BigQuery: SQL standard + UDF + ML | El más simple para empezar. |
| 4 | Snowflake: virtual warehouses, time travel, data sharing | Features únicos. |
| 5 | DuckDB: el DW que entra en `pip install` | Análisis local, ETL liviano, embed en app. |
| 6 | Costo: cómo NO gastar miles | `SELECT *` sin partition filter = bankruptcy. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| OLTP | Base para muchas operaciones chicas: crear un pedido, cambiar un correo. |
| OLAP | Base para resumir muchas filas: ventas por mes y región. |
| Almacenamiento columnar | Cada columna se guarda junta. |
| Particionado | Dividir la tabla según una columna para saltear partes. |
| Clustering | Mantener cerca las filas con valores parecidos. |

**Recorrido de la lección:** el problema → DuckDB → leer menos con particiones → calcular el costo → los warehouses de nube → diagnóstico.

> Dos precisiones: el *time travel* no es exclusivo de Snowflake (BigQuery ofrece `FOR SYSTEM_TIME AS OF` con una ventana de días), y los límites de particiones de BigQuery han ido subiendo: consultá el vigente en su documentación.

### 1. El problema

La base que atiende tu tienda está pensada para leer y escribir filas sueltas. Si le pedís sumar años de ventas, compite con los clientes que están comprando. Un warehouse separa ese trabajo analítico.

### 2. La intuición

Un archivo con una carpeta por mes: para saber qué pasó en febrero abrís una carpeta. Con todas las hojas mezcladas en una caja, revisás todo. La carpeta es la **partición**.

### 3. El mecanismo con DuckDB

DuckDB es un motor analítico que corre dentro de tu proceso, sin servidor. Creamos 90 días con 1.000 ventas cada uno:

```python
import duckdb

con = duckdb.connect()                     # en memoria: no crea archivos
con.execute("""
    CREATE TABLE ventas AS
    SELECT DATE '2026-01-01' + CAST(i // 1000 AS INTEGER) AS fecha,
           CAST(i % 4 AS INTEGER) AS tienda,
           CAST(i % 100 AS INTEGER) AS monto
    FROM range(90000) t(i)
""")
print(con.execute("SELECT COUNT(*), SUM(monto) FROM ventas").fetchone())
print(con.execute("""
    SELECT tienda, SUM(monto) FROM ventas
    WHERE fecha = DATE '2026-02-15' GROUP BY tienda ORDER BY tienda
""").fetchall())
```

Son 90.000 filas que suman 4.455.000. La segunda consulta resume un solo día por tienda.

Ahora lo guardamos como Parquet **particionado por mes** en una carpeta temporal y miramos cuántos archivos hacen falta:

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as carpeta:
    destino = Path(carpeta).as_posix() + "/ventas"
    con.execute(f"""
        COPY (SELECT *, month(fecha) AS mes FROM ventas)
        TO '{destino}' (FORMAT PARQUET, PARTITION_BY (mes))
    """)
    carpetas = sorted(p.name for p in Path(destino).iterdir())
    tabla = f"read_parquet('{destino}/*/*.parquet', hive_partitioning = true)"
    plan = con.execute(f"EXPLAIN ANALYZE SELECT SUM(monto) FROM {tabla} WHERE mes = 2").fetchall()[0][1]
    febrero = con.execute(f"SELECT COUNT(*), SUM(monto) FROM {tabla} WHERE mes = 2").fetchone()
print(carpetas)
print(febrero, "Total Files Read: 1" in plan)
```

Hay tres carpetas (`mes=1`, `mes=2`, `mes=3`) y para febrero el plan lee **un solo archivo**: 28.000 filas.

![Tres particiones mensuales; la consulta de febrero abre una y saltea dos](img/particiones.svg)

Cuidado con la granularidad: particionar por una columna con millones de valores genera muchísimos archivos diminutos.

### 4. El modelo de costo, a mano

En el modelo a demanda de BigQuery pagás por **bytes procesados**. Se estima sumando el tamaño de las columnas que tocás, en las particiones que no se descartan. Supongamos, para el cálculo, 365 días, 20 columnas de 8 bytes, 10 millones de filas por día y un precio **ilustrativo** de 6 USD por TiB (verificá la tarifa vigente de tu región):

```python
FILAS_DIA, DIAS, BYTES, PRECIO = 10_000_000, 365, 8, 6.0

def costo(columnas, dias):
    tib = FILAS_DIA * dias * columnas * BYTES / 2**40
    return round(tib, 4), round(tib * PRECIO, 4)

for nombre, columnas, dias in [("SELECT *", 20, DIAS),
                               ("2 columnas", 2, DIAS),
                               ("2 columnas, 1 día", 2, 1)]:
    print(nombre, costo(columnas, dias))
```

Salen unos 0,531 TiB (3,19 USD), 0,0531 TiB (0,32 USD) y 0,0001 TiB (menos de 0,001 USD). Es un modelo simplificado: ignora mínimos de facturación y tipos de ancho variable.

![Datos procesados por tres versiones de la misma consulta](img/costo.svg)

`LIMIT 10` **no** es un control de costo: en una tabla sin clustering, BigQuery procesa las columnas pedidas completas igual. Usá filtro de partición, pocas columnas, `dry_run` y un máximo de bytes facturables. En Snowflake el modelo de cómputo es distinto: pagás por el tiempo de *warehouse* encendido según su tamaño, así que importa la suspensión automática.

### 5. En la nube

Estos bloques requieren cuenta y credenciales, así que no se ejecutan:

```text
# BigQuery: estimar antes de ejecutar
from google.cloud import bigquery
cliente = bigquery.Client()
config = bigquery.QueryJobConfig(dry_run=True, use_query_cache=False)
trabajo = cliente.query("SELECT fare_amount FROM dataset.trips", job_config=config)
print(trabajo.total_bytes_processed)
```

```text
-- Snowflake: ver la tabla como estaba hace 60 segundos
SELECT * FROM ventas AT(OFFSET => -60);
```

En el ejercicio con la tabla pública de taxis de 2018, revisá primero el esquema: identifica las zonas con un código (`pickup_location_id`), no con una columna `borough`, así que para agrupar por distrito hay que unirla con una tabla de zonas.

### Diagnóstico y cómo elegir

1. **La factura sube:** buscá consultas sin filtro de partición.
2. **El filtro no reduce la lectura:** filtrá por la columna de partición y confirmalo en el plan.
3. **Consulta lenta:** mirá el plan antes de agrandar el cómputo.
4. **DuckDB sin memoria:** ajustá `memory_limit` y un directorio temporal en disco.

DuckDB va muy bien para análisis local y pipelines con un solo proceso escritor. Un warehouse de nube conviene con muchos usuarios, permisos centralizados y volúmenes grandes. Para las transacciones de una aplicación, usá una base OLTP.

La **clase 213** deja de procesar tablas completas y trabaja con eventos a medida que llegan.

### Practicá antes de los ejercicios

1. ¿Por qué una base columnar favorece `SUM(monto)`?
2. ¿Por qué columna particionarías una tabla de eventos?
3. ¿`LIMIT` abarata siempre una consulta?
4. ¿Qué hace distinto el costo en Snowflake?

**Respuestas**

1. Lee la columna `monto` sin cargar las demás.
2. Por la fecha, si las consultas filtran por fecha.
3. No.
4. Se paga el tiempo de cómputo según el tamaño del warehouse.

### Ideas para llevarte

- Analítica y transacciones piden diseños distintos.
- Particionar sirve si tus consultas filtran por esa columna.
- Estimá bytes o tiempo antes de ejecutar.
- Precios y límites cambian: consultá la documentación vigente.

## 📖 Definiciones y características

- **Data warehouse**: DB OLAP optimizada para queries analíticas (agregados sobre millones/billones de filas). Diferente de OLTP (Postgres, MySQL) optimizada para transacciones.
- **Compute/storage separation**: storage en blob (S3/GCS/Azure) — barato y elástico. Compute (virtual warehouse / slot) se enciende para queries. Pagás storage barato + compute por uso.
- **Particionado**: la tabla está dividida por una columna (típicamente `date`). Query con `WHERE date='2024-01-15'` lee solo esa partición → menos bytes → menos $.
- **Clustering** (BigQuery) / **Cluster keys** (Snowflake): orden físico dentro de cada partición según N columnas. Mejora queries con `WHERE col_clustered`.
- **Slot / Virtual Warehouse**: unidad de compute que paralela tu query. BigQuery: slots compartidos o reservados. Snowflake: tamaño de VW (XS/S/M/L/XL...) en $/hora.
- **Time travel** (Snowflake): consultar el estado pasado de una tabla (`SELECT ... AT(TIMESTAMP => '2026-06-15 00:00:00')`). Retención 1-90 días según tier.
- **Data sharing** (Snowflake): compartir tablas con otra cuenta Snowflake sin copiar data (live read).
- **DuckDB**: DB OLAP **embedded** (como SQLite pero columnar + vectorizada). No requiere server. Lee/escribe Parquet/CSV/Arrow nativo. Ideal para dev local + ETL liviano + análisis ad-hoc.

## 📂 Dataset / recursos

- **BigQuery**: `bigquery-public-data.new_york_taxi_trips.tlc_yellow_trips_2018` (GB-scale, gratis para query con free tier).
- **DuckDB**: local con parquets de NYC Taxi.
- **Snowflake**: trial 30 días con $400 de crédito.
- Librerías: `duckdb>=1.0`, `google-cloud-bigquery`, `snowflake-connector-python`.

## 🧪 Ejercicios

1. **DuckDB local**: `con = duckdb.connect("warehouse.duckdb")`. Cargá un parquet con `CREATE TABLE trips AS SELECT * FROM 'trips.parquet'`. Hacé `SELECT COUNT(*), AVG(fare) FROM trips`. Compará tiempo vs Polars (Clase 211).
2. **BigQuery query**: `from google.cloud import bigquery; client = bigquery.Client(project="...")`. `client.query("SELECT borough, COUNT(*) FROM bigquery-public-data.new_york_taxi_trips.tlc_yellow_trips_2018 GROUP BY borough")`. **Crítico**: `LIMIT` no reduce los bytes facturados en una tabla sin clustering; usar `dry_run`, pocas columnas y filtro de partición.
3. **Particionado en BQ**: crear tabla `mi_proyecto.dataset.trips_partitioned` con `PARTITION BY DATE(pickup_datetime)`. Query con `WHERE DATE(pickup_datetime) = '2018-01-15'` → mostrá "bytes processed" con/sin partition filter.
4. **Snowflake time travel**: `CREATE TABLE x AS SELECT ...`. Insertá data. `DELETE FROM x WHERE ...`. `SELECT * FROM x AT(OFFSET => -60)` (60s atrás) — los datos vuelven.
5. **DuckDB queryando S3 directo**: `con.execute("SELECT * FROM 's3://bucket/path/*.parquet' LIMIT 10")` sin descargar nada — DuckDB lee remoto con HTTPFS.

## 📝 Homework verificable

Proyecto con:

1. Pipeline que extrae datos de una API → carga a un DW (elegir 1: BQ free tier, DuckDB, Snowflake trial) → corre 5 queries analíticas.
2. Comparativa de costo: misma query escaneando (a) tabla sin particionar (5 GB), (b) tabla particionada con filter (50 MB). Reportar $ estimado.
3. Tabla con clustering / cluster keys sobre 2 columnas que mejoran una query frecuente. Mostrar mejora de performance.
4. Setup de **service account** con permisos mínimos (BQ Data Viewer, no Admin).
5. README explicando cuál DW elegirías para 3 escenarios: startup 5 dev, empresa multi-cloud, análisis personal local.

**Criterio de aceptación**: el alumno demuestra entender el modelo de costo (bytes scanned × $/TB) y propone arquitectura razonable para cada escenario.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Factura BigQuery $500 inesperados | Alguien hizo `SELECT *` sin partition filter sobre tabla 100 GB. **Fix**: configurar **maximum bytes billed** por usuario; CI con linter que rechace `SELECT *` sin `WHERE date`. |
| Query Snowflake lenta — escalar el warehouse | Posible, pero antes: revisar el plan (`EXPLAIN`), agregar cluster key. Escalar VW dobla costo. |
| DuckDB OOM en query agregada | Default memory limit (80% RAM). **Fix**: `SET memory_limit='4GB'`, o `SET preserve_insertion_order=false` para algunas queries. |
| `Permission denied` BigQuery | El service account no tiene rol. **Fix**: en GCP IAM, agregar `BigQuery Data Viewer` + `BigQuery Job User` al SA. |
| Snowflake `Statement timeout` | Tu VW es chico. **Fix**: subir tamaño temporalmente (`USE WAREHOUSE my_l_wh`) o optimizar query. |
| `JOIN` lento entre dos tablas grandes | Falta cluster key compartida. **Fix**: cluster ambas por la JOIN key. |
| Particionado por columna high-cardinality (BQ) | BQ limita la cantidad de particiones por tabla (hoy 10.000). **Fix**: particionar por `DATE` (no por `user_id`); clusterar por `user_id`. |

## ❓ Preguntas frecuentes

**❓ ¿BQ vs Snowflake vs Redshift vs Databricks SQL?**

- **BigQuery**: serverless puro, ideal en GCP, modelo "pay per query".
- **Snowflake**: separación compute/storage explícita, time travel, data sharing nativo. Multi-cloud.
- **Redshift**: el viejo (2012). AWS-native. RA3 instances son competitivos pero menos elegantes.
- **Databricks SQL** (sobre lakehouse): si ya tenés Spark en Databricks, integrado.

Para empezar: **BigQuery** (GCP) o **Snowflake** (multi-cloud).

**❓ ¿DuckDB como warehouse de producción?**

Para una sola máquina y team chico: sí (hasta cientos de GB). Para múltiples usuarios escribiendo concurrente y escala TB+: no — usá Snowflake/BQ. **MotherDuck** ofrece DuckDB managed cloud con escalado.

**❓ ¿Cómo evito quemar $500 sin querer en BQ?**

(1) `Project Settings → Quotas → Query usage limit per day`. (2) Linter pre-commit que rechaza `SELECT *` sin partition. (3) Crear `materialized views` para queries repetidas — pagás 1 vez. (4) `dry_run=True` antes de ejecutar.

**❓ ¿`DELETE` en un DW columnar es caro?**

Sí. Las tablas columnares no están optimizadas para DELETE individual. Patrón: marcar como `deleted_at` (soft delete) o reescribir partition (`INSERT OVERWRITE`). Snowflake/BQ lo manejan razonablemente; Redshift sufre.

**❓ ¿Cómo cargo 1 TB a un warehouse?**

(1) Subí archivos a blob storage (S3/GCS). (2) Usá comando bulk del DW: `LOAD DATA` (BQ), `COPY INTO` (Snowflake), `COPY` (Redshift). NUNCA `INSERT ... VALUES` por row.

**❓ ¿Costo storage es relevante?**

En 2026: ~$23/TB/mes en BQ/Snowflake. Para 10 TB = $230/mes. Para 1 PB: $23K/mes — empieza a importar. Para datasets enormes: lifecycle policies (mover a Glacier/Coldline después de N días).

## 🔗 Referencias

- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 6** (storage) y **9** (queries).
- [BigQuery docs](https://cloud.google.com/bigquery/docs) — empezar por *Quickstarts*.
- [Snowflake docs](https://docs.snowflake.com/) — *Quickstarts* + *Cost optimization*.
- [DuckDB docs](https://duckdb.org/docs/) + [MotherDuck](https://motherduck.com/) (DuckDB managed).
- *Designing Data-Intensive Applications* (Kleppmann, 2017) — fundamentos OLAP.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-212-data-warehouses-bigquery-snowflake-duckdb-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-212-data-warehouses-bigquery-snowflake-duckdb-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 213 — Streaming intro: Kafka, Kinesis](../213-streaming-intro-kafka-kinesis/README.md)
