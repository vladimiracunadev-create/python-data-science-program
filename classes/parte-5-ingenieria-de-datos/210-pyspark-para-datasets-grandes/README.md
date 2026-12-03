# Clase 210 — PySpark para datasets grandes

> Parte: **5 — Ingeniería de Datos** · Fuente: Chambers & Zaharia *Spark: The Definitive Guide* (O'Reilly, 2018) + [PySpark docs 3.5+](https://spark.apache.org/docs/4.2.0/api/python/). ⏱️ Duración estimada: **90 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Procesar datasets que no entran en RAM con **PySpark 3.5+**: DataFrames con lazy evaluation, Spark SQL, particionado, joins eficientes (broadcast vs shuffle), y entender cuándo Spark **gana** vs pandas/Polars (>10 GB) y cuándo **pierde** (<1 GB, dev local).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Crear una `SparkSession` (local o cluster) y leer Parquet/CSV/JSON con schema inference o explícito.
- Diferenciar **transformations** (lazy: `select`, `filter`, `groupBy`) de **actions** (eager: `count`, `collect`, `show`, `write`).
- Optimizar joins: **broadcast join** (tabla chica × tabla grande) vs **sort-merge join** (dos tablas grandes).
- Particionar correctamente (`partitionBy("date")` al escribir, evitar `partitionBy` con cardinalidad alta).
- Diagnosticar performance con Spark UI: stages, shuffle data, skew.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | RDD vs DataFrame vs SQL — 3 APIs | DataFrame es el default; SQL si tu equipo lo prefiere. |
| 2 | Lazy evaluation + DAG de ejecución | Optimización que pandas no tiene. |
| 3 | Particionado: al leer, al escribir, en memoria | Donde se gana o pierde 10× perf. |
| 4 | Joins: broadcast vs shuffle vs sort-merge | El bottleneck más común. |
| 5 | Caching / persist | Cuándo materializar; cuándo NO. |
| 6 | Spark UI: stages, shuffle, skew | Diagnosis sin esto = ciego. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Partición | Un trozo de la tabla que procesa una sola tarea. |
| Transformación | Una operación que solo se anota en el plan. |
| Acción | La operación que obliga a ejecutar el plan. |
| Shuffle | Redistribuir filas entre particiones según una clave. |
| Skew | Una clave concentra muchas más filas que las demás. |

**Recorrido de la lección:** el problema → particiones y shuffle → evaluación diferida → skew y salting → joins → PySpark real.

> Spark no está instalado aquí y necesita una JVM. Los bloques `python` **imitan el mecanismo** con la biblioteca estándar y pandas; el código PySpark va en bloques `text` y no se ejecutó.

### 1. El problema

Tenés más datos de los que una máquina puede cargar o procesar a tiempo. La salida es partir la tabla y repartir los trozos. Filtrar es fácil, porque cada trozo se filtra solo. Agrupar es el problema: las filas de una misma clave están repartidas.

### 2. La intuición

Contar votos de un país: cada mesa cuenta lo suyo y envía un **resumen** por candidato; alguien suma los resúmenes. Mandar todas las boletas a la capital sería carísimo. Ese envío es el *shuffle*.

### 3. El mecanismo paso a paso

Dos particiones: `[A, B, A, A]` y `[B, A, C, A]`. Queremos contar por letra.

1. **Local:** la primera obtiene `A:3, B:1`; la segunda, `A:2, B:1, C:1`.
2. **Shuffle:** cada clave se envía a un destino fijo; viajan 5 pares en vez de 8 filas.
3. **Final:** `A:5, B:2, C:1`.

![Conteo local en dos particiones, intercambio por clave y suma final](img/shuffle.svg)

```python
from collections import Counter

particiones = [list("ABAA"), list("BACA")]
parciales = [Counter(p) for p in particiones]      # trabajo local, sin red
viajan = sum(len(c) for c in parciales)
total = sum(parciales, Counter())                  # combina por clave
print(viajan, dict(sorted(total.items())))
```

La **evaluación diferida** permite que Spark vea toda la cadena antes de ejecutar y descarte columnas o filas temprano. Los generadores de Python muestran la parte de «no hacer nada hasta que alguien pida»:

```python
leidas = []

def leer():
    for fila in range(1_000_000):
        leidas.append(fila)
        yield fila

pares = (f for f in leer() if f % 2 == 0)      # transformación: aún no lee
dobles = (f * 10 for f in pares)               # otra transformación
print(len(leidas))
print([next(dobles) for _ in range(3)], len(leidas))   # acción
```

Antes de pedir resultados hay 0 filas leídas; para entregar tres resultados se leyeron solo 5. La analogía tiene límites: un generador no optimiza un plan como lo hace Catalyst.

### 4. Skew y salting

El shuffle manda cada clave a una partición según `hash(clave) % n`. Si una clave tiene el 90 % de las filas, una partición carga con casi todo y las demás esperan. El *salting* agrega un número a la clave para partirla en varias, agrega por clave salada y luego vuelve a sumar.

```python
import zlib
import numpy as np
import pandas as pd

rng = np.random.default_rng(0)
usuarios = np.where(rng.random(100_000) < 0.9, 1, rng.integers(2, 1000, 100_000))
df = pd.DataFrame({"user_id": usuarios, "monto": 1})

def destino(texto, n=8):
    return zlib.crc32(texto.encode()) % n       # hash estable entre ejecuciones

df["sin_sal"] = df.user_id.astype(str).map(destino)
sal = pd.Series(rng.integers(0, 32, len(df)), index=df.index)
df["clave_salada"] = df.user_id.astype(str) + "_" + sal.astype(str)
df["con_sal"] = df.clave_salada.map(destino)
print("máximo sin sal:", df.sin_sal.value_counts().max())
print("máximo con sal:", df.con_sal.value_counts().max())

parcial = df.groupby(["user_id", "clave_salada"]).monto.sum()
final = parcial.groupby("user_id").sum()          # segunda agregación
print(final.equals(df.groupby("user_id").monto.sum()))
```

La partición más cargada baja mucho (el ideal con 8 particiones sería 12.500 filas), y el resultado final es idéntico.

![Filas por partición sin sal y con sal](img/skew.svg)

Un matiz: en sumas y conteos, la agregación local de la sección 3 ya reduce mucho el skew. Donde duele de verdad es en **joins** y en operaciones que necesitan juntas todas las filas de la clave. Al salar un join hay que replicar además la otra tabla para cada valor de sal.

### 5. Joins y PySpark real

Si una tabla es chica, conviene **copiarla** a cada ejecutor (*broadcast join*) y no mover la grande. Si ambas son grandes, hay que redistribuir las dos por la clave y, típicamente, ordenar y mezclar (*sort-merge join*).

```text
from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.master("local[4]").appName("demo").getOrCreate()
viajes = spark.read.parquet("data/viajes")
zonas = spark.read.parquet("data/zonas")

resumen = (viajes.filter(F.col("fare") > 0)
           .join(F.broadcast(zonas), "zone_id")
           .groupBy("borough")
           .agg(F.avg("fare").alias("tarifa_media")))

resumen.explain()        # buscá Exchange (shuffle) y BroadcastHashJoin
resumen.show()           # acción
```

`spark.sql.shuffle.partitions` (200 por defecto) fija las particiones **después de un shuffle**; las de lectura dependen sobre todo del tamaño de los archivos. Y para `bucketBy` hay que escribir una tabla con `saveAsTable`: no funciona terminando en `.parquet(...)`.

Sobre versiones: la serie 4.x ya es la actual, y las referencias de esta clase apuntan a ella. El código de arriba usa una API común a 3.5 y 4.x.

### Diagnóstico y cuándo usarlo

1. **Una tarea tarda mucho más que el resto:** skew; mirá la distribución por clave.
2. **Mucho shuffle:** filtrá y seleccioná columnas antes de unir.
3. **El driver se queda sin memoria:** no traigas todo con `collect()` o `toPandas()`.
4. **Se recalcula lo mismo:** `cache()` y una acción que lo materialice.

Usá Spark cuando el volumen o el tiempo superan lo que da una máquina, o tu plataforma ya es Spark. Con unos pocos GB, arrancar una JVM y coordinar tareas puede costar más que lo que ahorra: ahí conviene mirar la **clase 211**, Polars.

### Practicá antes de los ejercicios

1. ¿`filter` es transformación o acción?
2. ¿Por qué agrupar localmente antes del shuffle?
3. ¿Agregar más ejecutores arregla un skew de una sola clave?
4. ¿Cuándo conviene un broadcast join?

**Respuestas**

1. Transformación.
2. Para enviar menos datos por la red.
3. No: la clave sigue yendo a una sola partición.
4. Cuando una de las tablas cabe cómodamente en la memoria del driver y de cada ejecutor.

### Ideas para llevarte

- Spark reparte la tabla en particiones y ejecuta ante una acción.
- El shuffle es un costo que conviene vigilar.
- El skew no se cura solo con más máquinas.
- Si cabe en una máquina, probá primero algo más simple.

## 📖 Definiciones y características

- **SparkSession**: entrypoint a Spark. `SparkSession.builder.appName("x").getOrCreate()`.
- **DataFrame**: tabla distribuida (RDD de Rows con schema). API similar a pandas pero **lazy**.
- **Transformation**: operación que devuelve otro DataFrame sin ejecutar (`df.filter(...)`, `df.select(...)`). Construye el DAG.
- **Action**: operación que dispara ejecución (`df.count()`, `df.show()`, `df.write...`). Spark optimiza el DAG entero y luego ejecuta.
- **Partition**: chunk del DataFrame que vive en un task. Tras un shuffle son 200 por default (config `spark.sql.shuffle.partitions`). Demasiadas → overhead; pocas → no paraleliza.
- **Broadcast join**: si una tabla es chica (<10 MB default), Spark la copia a todos los executors → join sin shuffle. **Usar `broadcast()` hint** para forzar.
- **Sort-merge join**: dos tablas grandes → shuffle ambas por la key + sort + merge. Costoso pero general.
- **Skew**: cuando una key tiene 10× más filas que el promedio → un task tarda 10×. Mitigación: salting, AQE (Adaptive Query Execution).
- **AQE** (Adaptive Query Execution, Spark 3+): runtime optimization — re-particiona, coalesce shuffle, handle skew. Habilitado por default desde 3.2.
- **Catalyst**: optimizer de queries SQL/DataFrame. Reescribe el plan lógico (predicate pushdown, column pruning) antes de ejecutar.

## 📂 Dataset / recursos

- **Local mode**: `pyspark.SparkSession.builder.master("local[*]")` — usa todos los cores.
- **Dataset**: NYC TLC Yellow Taxi 2024 (parquet, ~10 GB) — clásico para Spark demos.
- Librerías: `pyspark>=3.5`, `pyarrow`.

## 🧪 Ejercicios

1. **Spark session local**: `spark = SparkSession.builder.master("local[4]").appName("demo").getOrCreate()`. Cargá un parquet, mostrá schema con `df.printSchema()`.
2. **Lazy vs eager**: `df2 = df.filter(...).select(...)` (rápido, no ejecuta). `df2.count()` (lento, ejecuta). Mirá en Spark UI (`localhost:4040`) los stages.
3. **Broadcast join**: cargá `taxi` (10 GB) y `zones` (1 KB). Hacé `taxi.join(broadcast(zones), "zone_id")`. Compará con `taxi.join(zones, "zone_id")` sin hint — debería ser igual gracias a AQE auto-broadcast.
4. **Particionado al escribir**: `df.write.partitionBy("date").parquet("out/")`. Verificá estructura `out/date=2024-01-01/part-*.parquet`. Lecturas con filtro `WHERE date='2024-01-01'` solo leen ese subdirectorio.
5. **Skew**: simulá una key skewed (90% rows con `user_id=1`). Hacé groupBy → observá UI: 1 task tarda 90% del tiempo. Mitigá con salting: agregar columna random `salt = (rand() * 10).cast("int")`, group por `(user_id, salt)`, después sumar.

## 📝 Homework verificable

Notebook + reporte:

1. Pipeline PySpark que: lee NYC Taxi (parquet), filtra outliers, agrega por `pickup_zone` y `hour`, escribe parquet particionado por `pickup_date`.
2. Comparación de performance: misma agregación en (a) pandas (si entra), (b) Polars, (c) PySpark. Reportar tiempo y RAM peak.
3. Identificar 1 stage skewed en Spark UI y aplicar salting para mitigar — mostrar antes/después.
4. Output final con `.write.bucketBy(20, "zone_id").saveAsTable(...)` para acelerar joins futuros.
5. README con cuándo elegir cada uno: criterios objetivos (tamaño, latencia, equipo).

**Criterio de aceptación**: el alumno justifica con números por qué Spark gana en su dataset y muestra una optimización (broadcast/salting/partitioning) con impacto medido.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `OutOfMemoryError: Java heap space` | Executor sin RAM. **Fix**: `--driver-memory 4g --executor-memory 8g`, o `.config("spark.driver.memory", "4g")`. |
| `df.show()` tarda 5 minutos | El plan anterior (joins, agregaciones, ordenamientos) puede exigir procesar todo antes de dar 20 filas. **Fix**: revisar `df.explain()` o materializar el intermedio con `df.cache()`. |
| Job tarda 30 min en una agregación de 1 GB | Sospechosos: shuffle excesivo, default partitions=200 para 1 GB es overkill. **Fix**: `spark.sql.shuffle.partitions=20` para datasets chicos. |
| `Caused by: BindException: Address already in use` | Spark UI en `:4040` conflicto. **Fix**: `.config("spark.ui.port", "4041")` o matar proceso anterior. |
| `toPandas()` falla con OOM | Estás trayendo TODO el DataFrame al driver. **Fix**: o filtrá antes (`df.limit(1000).toPandas()`) o usá `df.toLocalIterator()` para streaming. |
| Resultados distintos entre runs | UDFs no-determinísticos, o `monotonically_increasing_id()` con coalesce. **Fix**: usar `row_number()` con orden explícito. |
| `partitionBy("user_id")` con 1M users crea 1M directorios | High-cardinality partitioning es anti-pattern. **Fix**: particionar por columna baja-cardinalidad (`date`, `country`); para usuarios usar **bucketing**. |

## ❓ Preguntas frecuentes

**❓ ¿PySpark, pandas, Polars o DuckDB?**

Decisión por tamaño + uso:
- **<1 GB local**: pandas o Polars (Polars 5-10× más rápido).
- **1-50 GB single machine**: Polars o DuckDB.
- **>50 GB single machine**: Polars streaming, DuckDB out-of-core, o PySpark local.
- **>500 GB y/o cluster**: PySpark.

**❓ ¿PySpark en local o necesito cluster?**

`master("local[*]")` corre Spark en tu laptop usando todos los cores — perfecto para dev/test con datasets hasta unos GB. Para producción TB: Databricks, EMR, GCP Dataproc, Azure Synapse, o K8s con Spark Operator.

**❓ ¿UDF Python vs Spark SQL functions?**

SQL functions (`F.col`, `F.when`, `F.regexp_extract`) son **mucho** más rápidas — corren en JVM. UDFs Python serializan a Python por row (lento). Si no podés evitarlo: **Pandas UDFs** (vectorizadas, ~10× UDF normal).

**❓ ¿Por qué `df.cache()` no aceleró?**

Cache es lazy también. Tenés que disparar una action (`df.count()`) para materializarlo. Después las siguientes actions reutilizan el cache. Y: si no entra en memoria, el `cache()` de un DataFrame vuelca parte a disco; también podés elegir `df.persist(StorageLevel.DISK_ONLY)`.

**❓ ¿Spark 3 vs 4 vs Databricks Runtime?**

La serie 4.x es la actual y 3.5 sigue muy presente en producción. Spark 4 trae Spark Connect (cliente liviano vs server JVM), Variant type, mejoras en streaming. Databricks Runtime es Spark + extensiones propietarias (Photon engine 2-5× más rápido). Para empezar: la última 4.x, salvo que tu plataforma fije 3.5.

**❓ ¿Cuándo usar Spark SQL vs DataFrame API?**

Equivalentes en performance (mismo Catalyst). DataFrame API: refactor-friendly, type hints. SQL: mejor si tu equipo es SQL-first o querés migrar de un warehouse. Mezclables: `spark.sql("SELECT * FROM tbl").filter(...)`.

## 🔗 Referencias

- Chambers, B. & Zaharia, M. *Spark: The Definitive Guide* (O'Reilly, 2018) — algo viejo pero los conceptos siguen.
- [PySpark docs 3.5+](https://spark.apache.org/docs/4.2.0/api/python/) — empezar por *Quickstart: DataFrame*.
- [*Adaptive Query Execution deep dive*](https://www.databricks.com/blog/2020/05/29/adaptive-query-execution-speeding-up-spark-sql-at-runtime.html).
- [*Spark Performance Tuning* (official)](https://spark.apache.org/docs/4.2.0/sql-performance-tuning.html).
- [`pyspark-stubs`](https://github.com/zero323/pyspark-stubs) — type hints (incluidos en 3.4+).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-210-pyspark-para-datasets-grandes-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-210-pyspark-para-datasets-grandes-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 211 — Polars como alternativa moderna](../211-polars-como-alternativa-moderna/README.md)
