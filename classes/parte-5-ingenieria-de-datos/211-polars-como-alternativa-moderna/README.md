# Clase 211 — Polars como alternativa moderna

> Parte: **5 — Ingeniería de Datos** · Fuente: [docs Polars](https://docs.pola.rs/) + [*Polars vs pandas* benchmark](https://duckdblabs.github.io/db-benchmark/). ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

> 📎 Esta clase es **complementaria** a la Clase 008 (Polars básico, Parte 0). Acá el foco es **producción**: lazy API, streaming engine, Arrow zero-copy, integración con DuckDB/Parquet.

## 🎯 Objetivo

Reemplazar pandas en pipelines productivos por **Polars 1.x**: 5-30× más rápido, multi-threaded por default, **lazy API** que optimiza la query antes de ejecutar, y **streaming engine** que procesa datasets mayores que RAM. Identificar los pocos casos donde pandas sigue ganando (ecosistema, statsmodels, sklearn pre-Arrow).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Convertir scripts pandas a Polars (eager API: `pl.DataFrame`) y medir speedup.
- Usar **lazy API** (`pl.scan_parquet` + `.collect()`) para que el optimizador haga predicate pushdown + column pruning.
- Procesar archivos mayores que RAM con `.collect(engine="streaming")` (1.x rename de `streaming=True`).
- Hacer **zero-copy interop** con Arrow/DuckDB/pandas.
- Decidir Polars vs DuckDB vs pandas vs PySpark según tamaño + caso de uso.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Eager vs Lazy API | El optimizador de queries es lo que hace ganar 30×. |
| 2 | Expressions: paralelización implícita | `pl.col('x').mean()` corre en todos los cores. |
| 3 | `scan_parquet`/`scan_csv` + predicate pushdown | Lee solo lo necesario del disco. |
| 4 | Streaming engine para datasets > RAM | Out-of-core sin Spark. |
| 5 | Arrow interop con DuckDB/pandas | Zero-copy → cero overhead. |
| 6 | `when().then().otherwise()` y `over()` | Window functions sin SQL. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Expresión | Descripción de un cálculo sobre columnas, como `pl.col("fare") * 2`. |
| Eager | Cada operación se ejecuta al escribirla. |
| Lazy | Se arma un plan y se ejecuta con `collect()`. |
| Predicate pushdown | Aplicar el filtro al leer el archivo. |
| Projection pushdown | Leer solo las columnas necesarias. |

**Recorrido de la lección:** el problema → expresiones → plan diferido → leer menos → ventanas → streaming y límites.

### 1. El problema

Un pipeline típico en pandas lee el archivo entero, crea resultados intermedios y calcula en gran parte con un solo núcleo. Si al final te quedás con una columna de un día, casi todo el trabajo fue desperdicio.

### 2. La intuición

En una biblioteca podés pedir todos los libros, llevarlos a la mesa y recién ahí buscar la página. O entregar el pedido completo al bibliotecario, que trae solo lo necesario. El modo lazy es entregar el pedido completo.

### 3. El mecanismo paso a paso

Cuatro viajes: tarifas `10, 20, 30, 40` en las zonas `norte, sur, norte, sur`. Pregunta: promedio de las tarifas mayores a 15 por zona. El filtro deja `20, 30, 40`; norte promedia `30` y sur `(20 + 40) / 2 = 30`.

```python
import polars as pl

viajes = pl.DataFrame({"zona": ["norte", "sur", "norte", "sur"],
                       "fare": [10, 20, 30, 40]})
resumen = (viajes.lazy()                            # desde acá, solo se anota
           .filter(pl.col("fare") > 15)
           .group_by("zona")
           .agg(pl.col("fare").mean().alias("media"))
           .sort("zona"))
print(type(resumen).__name__)
print(resumen.collect().rows())                     # ahora sí se calcula
```

El `sort` no es decorativo: `group_by` no garantiza el orden de los grupos.

### 4. Leer menos

![Consulta sin optimizar y optimizada: el filtro y la selección bajan hasta la lectura](img/pushdown.svg)

Escribimos un Parquet en una carpeta temporal y miramos el plan optimizado:

```python
import tempfile
from pathlib import Path
import numpy as np

rng = np.random.default_rng(42)
n = 100_000
datos = pl.DataFrame({
    "dia": np.repeat(np.arange(1, 11), n // 10),
    "fare": rng.gamma(3.0, 5.0, n).round(2),
    "tip": rng.random(n).round(2),
    "nota": ["texto de relleno"] * n,
})
with tempfile.TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "viajes.parquet"
    datos.write_parquet(ruta, row_group_size=10_000, statistics=True)
    consulta = pl.scan_parquet(ruta).filter(pl.col("dia") == 3).select("fare")
    plan = consulta.explain()
    filas = consulta.collect().height
print("PROJECT 2/4" in plan, "SELECTION" in plan, filas)
```

El plan lee **2 de 4 columnas** (`fare` para el resultado y `dia` para filtrar) y lleva la selección a la lectura. Devuelve 10.000 filas. Imprimí `plan` para verlo entero.

Los datos están ordenados por `dia`, y eso permite que las estadísticas mínimo/máximo de cada grupo de filas sirvan para saltear los que no contienen el día 3. Con los días mezclados casi ningún grupo se podría descartar. Lo vemos en la clase 214.

![Tamaño en memoria de cada columna del ejemplo y cuáles necesita la consulta](img/columnas.svg)

### Ventanas: calcular por grupo sin colapsar filas

`over()` calcula por grupo y conserva todas las filas. Es útil para comparar cada viaje con su zona:

```python
con_media = viajes.with_columns(
    (pl.col("fare") - pl.col("fare").mean().over("zona")).alias("desvio"),
    pl.when(pl.col("fare") > 25).then(pl.lit("alta")).otherwise(pl.lit("baja")).alias("nivel"),
)
print(con_media.select("zona", "fare", "desvio", "nivel").rows())
```

La media de norte es 20 y la de sur 30, así que los desvíos son `-10, -10, 10, 10`.

Una advertencia con ventanas temporales: `rolling_mean(window_size=7)` promedia las últimas 7 **filas**, no 7 días, y supone que ya ordenaste los datos.

### 5. Streaming y dónde no ayuda

```python
consulta = datos.lazy().group_by("dia").agg(pl.col("fare").sum()).sort("dia")
normal = consulta.collect()
por_lotes = consulta.collect(engine="streaming")
print(normal.height, np.allclose(normal.get_column("fare"), por_lotes.get_column("fare")))
```

Ambos motores dan las mismas 10 sumas (se comparan con tolerancia porque sumar decimales en otro orden puede cambiar los últimos dígitos). El motor *streaming* procesa por lotes, pero no convierte cualquier consulta en barata: un resultado enorme igual tiene que caber en memoria, salvo que lo escribas directo a disco con `sink_parquet`. Las operaciones que no soporta pueden caer al motor en memoria. El motor streaming actual es una reescritura **posterior** a la versión 1.0 y siguió madurando; probalo con tu versión y medí la memoria.

La interoperabilidad con DuckDB o pandas suele pasar por Apache Arrow y requerir `pyarrow`, que no está instalado aquí:

```text
import duckdb
tabla = datos.to_arrow()                       # requiere pyarrow
duckdb.sql("SELECT dia, SUM(fare) FROM tabla GROUP BY dia").pl()
```

«Zero-copy» no es una garantía universal: depende de los tipos de las columnas.

En versiones recientes, `fetch(n)` se reemplaza por `head(n).collect()`, el argumento `dtypes` de la lectura CSV por `schema_overrides`, y el plan de streaming se consulta con `explain(engine="streaming")`.

### Diagnóstico y cuándo usarlo

1. **No es más rápido:** datos chicos, o funciones Python con `map_elements`.
2. **Error al leer fechas de un CSV:** usá `try_parse_dates=True` o `schema_overrides`.
3. **Se queda sin memoria:** revisá el plan, el tamaño del resultado y usá `sink_*`.
4. **El filtro no baja a la lectura:** mirá `explain()`; una función opaca puede impedirlo.

Usá Polars en pipelines de transformación en una máquina. Quedate con pandas si tu código y tus librerías ya funcionan y el volumen es chico; DuckDB si preferís SQL; Spark si necesitás un clúster. La aceleración depende de la consulta y del equipo: medí la tuya.

En la **clase 212**, el mismo principio de leer menos aparece como particiones y costo en un warehouse.

### Practicá antes de los ejercicios

1. ¿Qué hace `scan_parquet` antes de `collect`?
2. ¿Por qué el plan lee `dia` si solo seleccionás `fare`?
3. ¿En qué se diferencian `group_by` y `over`?
4. ¿Streaming garantiza que nunca falte memoria?

**Respuestas**

1. Arma el plan; puede consultar el esquema, pero no carga las filas.
2. La necesita para filtrar.
3. `group_by` devuelve una fila por grupo; `over`, todas las filas.
4. No: el resultado y algunas operaciones pueden exigirla igual.

### Ideas para llevarte

- Escribí expresiones, no bucles.
- Lazy deja que el optimizador vea toda la consulta.
- Leer menos depende también de cómo están ordenados los datos.
- Compará con mediciones propias.

## 📖 Definiciones y características

- **Polars**: DataFrame library escrita en **Rust**, con Apache Arrow como memory model. Diseñada para columnar + paralelo + lazy.
- **Eager API**: `pl.DataFrame(...)`. Similar a pandas — ejecuta cada operación.
- **Lazy API**: `pl.scan_parquet("x.parquet").filter(...).select(...).collect()`. Construye un plan; lo optimiza; ejecuta una vez. **El default que querés en producción**.
- **Expression**: una operación columnar (`pl.col('x') * 2 + pl.col('y')`). Reutilizable, componible, paralelizable.
- **Streaming engine** (1.x): ejecuta lazy queries en chunks, permitiendo procesar archivos mayores que RAM. `.collect(engine="streaming")`. Apto para la mayoría de las queries, no para todas (joins arbitrarios pueden no soportarse — chequear plan).
- **Predicate pushdown**: el optimizer empuja los `WHERE` lo más temprano posible. Si filtrás por `date='2024-01-15'` después de un join, Polars filtra antes y reduce data.
- **Column pruning**: si solo `select`-ás 3 columnas, Polars no lee las otras del Parquet. pandas no hace esto.
- **Arrow zero-copy**: `pl.from_pandas(df, rechunk=False)` o `df.to_arrow()` → no se copia memoria, solo se cambia el "label" del buffer.

## 📂 Dataset / recursos

- Mismo NYC Yellow Taxi de Clase 210 (parquet, ~150 MB/mes, ~10 GB/año).
- Librerías: `polars>=1.5`, `pyarrow`, opcional `duckdb` para integración.

## 🧪 Ejercicios

1. **Eager vs Lazy benchmark**: misma agregación con `pl.read_parquet(...)` (eager) y `pl.scan_parquet(...).collect()` (lazy). Compará tiempos. La diferencia es chica con dataset chico; aumenta dramáticamente con datasets >GB.
2. **Pandas → Polars**: tomá un script pandas existente, traducí a Polars. Medí speedup. Casos comunes: `groupby().agg()` → `group_by().agg()`, `.apply` → expressions.
3. **Streaming**: con un parquet de 5 GB (descargar 12 meses NYC Taxi), correr una agregación con `.collect()` y luego con `.collect(engine="streaming")`. Comparar RAM peak (`memory_profiler`).
4. **Predicate pushdown explícito**: `pl.scan_parquet("data/").filter(pl.col("date") == "2024-01-15").select("fare").collect()` vs `pl.read_parquet("data/").filter(...).select(...)`. Mirá el plan con `.explain()`.
5. **Polars + DuckDB**: hacer la query principal en Polars; pasar el resultado a DuckDB con `con.from_arrow(df.to_arrow())` para hacer una consulta SQL compleja.

## 📝 Homework verificable

1. Pipeline en Polars que: lee 12 meses NYC Taxi, filtra outliers, calcula avg fare por borough × hour, escribe parquet particionado.
2. Benchmark contra: pandas (si el dataset entra), DuckDB (`con.execute(query).pl()`), PySpark (Clase 210). Reportar tiempo + RAM peak.
3. Una query usando **streaming engine** que procesa >RAM (forzar bajando `psutil.virtual_memory().available / 4` con docker-compose limit).
4. Una query con **window functions** (`pl.col("fare").rolling_mean(window_size=7).over("borough")`) que en pandas requeriría 20 LOC.
5. README con cuándo Polars vs cuándo otra cosa.

**Criterio de aceptación**: el alumno justifica con números (tiempo + RAM) por qué Polars es el default para su workload, y muestra al menos 1 caso donde DuckDB o pandas ganan.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `Polars not faster than pandas en mi caso` | Probablemente: (1) dataset muy chico (<100 K rows: el overhead de threading no se paga), (2) operación NO paralelizable (loops Python encima). **Fix**: probá lazy + dataset grande. |
| `to_pandas()` falla con `pyarrow` | Conflicto versiones pyarrow. **Fix**: `pip install pyarrow polars --upgrade` matched. |
| Lazy query no ejecuta nada | Olvidaste `.collect()`. **Fix**: cualquier query lazy (`pl.scan_*`) requiere `.collect()` (o `.head(n).collect()`) para ejecutar. |
| `MemoryError` con streaming | Algunos operadores no soportan streaming (joins arbitrarios, ciertos aggregates). **Fix**: revisar el plan con `.explain(engine="streaming")`. Reescribir. |
| API diferente a pandas confunde | `groupby` → `group_by`, `value_counts` → `.value_counts()` igual, `apply` → expressions (`pl.col('x').map_elements(...)`). **Fix**: cheat sheet en docs. |
| Date parsing devuelve `Object` o `String` | Schema inference falló. **Fix**: `pl.scan_csv("x.csv", try_parse_dates=True)` o pasar `schema_overrides={'date': pl.Date}`. |

## ❓ Preguntas frecuentes

**❓ ¿Pandas se queda? ¿Migrar todo a Polars?**

Pandas tiene 15 años de ecosistema: sklearn, statsmodels, plotly aceptan DataFrames nativos. Polars 1.x se integra (vía Arrow) pero algunas libs requieren conversión. Para **pipelines de ETL/feature engineering**: migrar a Polars. Para **modeling/análisis exploratorio**: pandas sigue cómodo.

**❓ ¿Polars vs DuckDB?**

Solapan, son complementarios.
- **Polars**: DataFrame API, más natural si pensás en código Python. Pipelines de transformación.
- **DuckDB**: SQL-first, OLAP optimized, ideal para análisis ad-hoc, queries complejas, joins masivos.

Combinables: Polars para transformación, DuckDB para queries finales analíticas.

**❓ ¿Lazy o eager por default?**

En producción: **lazy** siempre. En notebooks exploratorios: eager está bien (es como pandas). El mantra: "si vas a hacer más de 2 ops sobre el DataFrame, usá lazy".

**❓ ¿Streaming engine es estable?**

El motor streaming actual se reescribió después de Polars 1.0 y siguió madurando. Los operadores no soportados pueden ejecutarse en memoria: probalo con tu versión y medí.

**❓ ¿Cómo manejo NaN/null en Polars vs pandas?**

Polars distingue `null` (missing) de `NaN` (float). pandas los mezcla (problema histórico). En Polars: `pl.col('x').is_null()` vs `pl.col('x').is_nan()`. Más limpio pero requiere ajuste mental.

**❓ ¿Multi-process o multi-thread?**

Polars usa **multi-thread** (Rust + Rayon) — sin GIL. Mejor que pandas + multiprocessing. Para escalar a multi-machine: PySpark o Dask.

## 🔗 Referencias

- [Polars docs](https://docs.pola.rs/) — empezar por *Getting started*.
- [Polars vs pandas migration guide](https://docs.pola.rs/user-guide/migration/pandas/).
- [DB benchmark (DuckDB Labs)](https://duckdblabs.github.io/db-benchmark/) — Polars vs DuckDB vs pandas vs Spark en 5/50/500 GB.
- *Modern Polars* (book): https://kevinheavey.github.io/modern-polars/
- [`hyperscan` Arrow ecosystem](https://arrow.apache.org/docs/) — zero-copy interop.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-211-polars-como-alternativa-moderna-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-211-polars-como-alternativa-moderna-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 212 — Data warehouses: BigQuery, Snowflake, DuckDB](../212-data-warehouses-bigquery-snowflake-duckdb/README.md)
