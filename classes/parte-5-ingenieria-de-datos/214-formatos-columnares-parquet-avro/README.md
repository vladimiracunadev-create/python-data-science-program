# Clase 214 — Formatos columnares: Parquet, Avro

> Parte: **5 — Ingeniería de Datos** · Fuente: [docs Parquet 2.x](https://parquet.apache.org/docs/) + [Avro spec](https://avro.apache.org/docs/) + Reis & Housley **cap. 6**. ⏱️ Duración estimada: **70 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Elegir formato de almacenamiento según el patrón de lectura: **Parquet** (columnar, OLAP, queries analíticas), **Avro** (row-based, OLTP/streaming, schema evolution), **ORC** (columnar, Hive ecosystem). Entender por qué Parquet es 5-100× más rápido que CSV para queries analíticas, y por qué Avro domina en Kafka.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Convertir CSV → Parquet con `pandas.to_parquet` / `polars.write_parquet` / `pyarrow`.
- Diferenciar **row-based** (CSV, JSON, Avro) de **columnar** (Parquet, ORC) y elegir según query pattern.
- Aprovechar **column pruning** + **predicate pushdown** + **row group pruning** de Parquet (Polars/DuckDB/Spark lo hacen automático).
- Aplicar **compresión** (`snappy` default, `zstd` mejor ratio, `gzip` mejor compat) y entender trade-off CPU vs tamaño.
- Definir un schema Avro y usarlo en Kafka con Schema Registry (concept).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Row vs columnar | OLTP vs OLAP en el storage. |
| 2 | Parquet anatomy: file > row group > column chunk > page | Lo que permite predicate pushdown. |
| 3 | Compresión: snappy, zstd, gzip, lz4 | Trade-off CPU vs tamaño. |
| 4 | Dictionary encoding, RLE | Por qué Parquet con strings repetidos pesa 10× menos. |
| 5 | Avro: schema-first, row-based, compact binary | Por qué domina en Kafka. |
| 6 | Schema evolution: forward/backward/full compat | Cuándo se rompe; cómo manejarlo. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Formato por filas | Guarda juntos todos los campos de un registro. |
| Formato columnar | Guarda juntos los valores de cada campo. |
| Row group | Bloque de filas de un Parquet, con sus columnas separadas. |
| Estadísticas | Mínimo, máximo y cantidad de nulos de cada bloque. |
| Schema evolution | Cambiar la estructura sin romper a quien lee. |

**Recorrido de la lección:** el problema → filas o columnas → codificaciones → Parquet medido → Avro y esquemas → diagnóstico.

> `pyarrow` y `fastavro` no están instalados aquí. El Parquet se genera con Polars y se inspecciona con DuckDB; de Avro se simula la resolución de esquemas.

### 1. El problema

Un CSV no guarda tipos, hay que interpretar texto y para leer una columna se recorre cada línea. Al crecer, se paga en disco, red y tiempo.

### 2. La intuición

Los datos de un curso pueden archivarse como una ficha por alumno (filas) o como una lista de todas las notas y otra de todas las edades (columnas). Para ver un alumno, conviene la ficha; para promediar notas, la lista de notas.

### 3. El mecanismo paso a paso

Tres filas `(1, "AR", 10)`, `(2, "AR", 20)`, `(3, "AR", 30)`:

- Por filas: `1 AR 10 | 2 AR 20 | 3 AR 30`.
- Por columnas: `1 2 3 | AR AR AR | 10 20 30`.

Al juntar valores parecidos, se puede codificar. Con **diccionario**, cada texto se guarda una vez y las filas usan índices. Con **RLE**, una repetición se escribe como (valor, cantidad):

```python
from itertools import groupby

paises = ["AR", "AR", "AR", "CL", "CL", "AR"]
diccionario = sorted(set(paises))
indices = [diccionario.index(p) for p in paises]
rle = [(valor, len(list(grupo))) for valor, grupo in groupby(indices)]
print(diccionario, indices, rle)
```

Sale `['AR', 'CL']`, `[0, 0, 0, 1, 1, 0]` y `[(0, 3), (1, 2), (0, 1)]`. Parquet no fija un tope de 65.536 valores para el diccionario: cada escritor decide cuándo abandonarlo, normalmente por su tamaño.

### 4. Parquet medido

200.000 filas sintéticas, escritas como CSV y como Parquet en una carpeta temporal:

```python
import tempfile
from pathlib import Path
import numpy as np
import polars as pl
import duckdb

rng = np.random.default_rng(42)
n = 200_000
df = pl.DataFrame({
    "id": np.arange(n),
    "pais": rng.choice(["AR", "CL", "MX", "PE"], n),
    "monto": rng.gamma(3.0, 5.0, n).round(2),
    "estado": rng.choice(["ok", "error"], n, p=[0.98, 0.02]),
})
with tempfile.TemporaryDirectory() as carpeta:
    base = Path(carpeta)
    df.write_csv(base / "datos.csv")
    tamanos = {"csv": (base / "datos.csv").stat().st_size}
    for codec in ["uncompressed", "snappy", "zstd"]:
        destino = base / f"{codec}.parquet"
        df.write_parquet(destino, compression=codec, row_group_size=50_000, statistics=True)
        tamanos.update({codec: destino.stat().st_size})
    archivo = (base / "zstd.parquet").as_posix()
    grupos = duckdb.sql(f"""
        SELECT row_group_id, CAST(stats_min_value AS BIGINT), CAST(stats_max_value AS BIGINT)
        FROM parquet_metadata('{archivo}')
        WHERE path_in_schema = 'id' ORDER BY row_group_id
    """).fetchall()
print({k: round(v / 1024) for k, v in tamanos.items()})
print(grupos)
```

Los tamaños salen de la ejecución y se ven en el gráfico: en este ejemplo todas las variantes Parquet ocupan menos que el CSV, y `zstd` menos que `snappy`. La proporción depende de los datos: columnas casi aleatorias comprimen mucho peor que columnas repetitivas.

![Tamaño del mismo dataset en CSV y en Parquet con tres opciones de compresión](img/tamanos.svg)

Los metadatos muestran cuatro *row groups* con rangos de `id` separados. Para `WHERE id >= 180000`, solo el último puede contener resultados:

```python
umbral = 180_000
candidatos = [g for g, minimo, maximo in grupos if maximo >= umbral]
print(candidatos)
```

Queda `[3]`: tres bloques se pueden descartar sin descomprimirlos. Si `id` estuviera mezclado, los cuatro rangos cubrirían casi todo y no se podría saltear ninguno.

![Rangos de id de cuatro row groups; el filtro solo necesita el último](img/rowgroups.svg)

Ojo: el argumento `row_group_size` de Polars y PyArrow se expresa en **filas**, no en bytes. `row_group_size=128_000_000` pide 128 millones de filas por bloque, no 128 MB. Y cada librería trae su compresión por defecto (Polars usa `zstd`; pandas, `snappy`).

### Avro y evolución de esquemas

Avro guarda registros por filas y se lee con dos esquemas: el del **escritor** y el del **lector**. Los campos que el lector no conoce se ignoran; los que el lector espera y no vienen toman su valor por defecto. Esta simulación reproduce solo esa regla:

```python
def leer(registro, esquema_lector):
    salida = {}
    for campo, defecto in esquema_lector.items():
        if campo in registro:
            salida.update({campo: registro.get(campo)})
        elif defecto is not ...:
            salida.update({campo: defecto})
        else:
            raise ValueError(f"falta {campo} y no tiene default")
    return salida

v1 = {"id": ..., "pais": ...}              # ... significa «sin default»
v2 = {"id": ..., "pais": ..., "canal": "web"}
nuevo = {"id": 1, "pais": "AR", "canal": "app"}
viejo = {"id": 2, "pais": "CL"}
print(leer(nuevo, v1))     # lector viejo, dato nuevo: compatibilidad forward
print(leer(viejo, v2))     # lector nuevo, dato viejo: compatibilidad backward
```

Quitar el default de `canal` haría fallar la segunda lectura. Renombrar un campo requiere un alias. Notá que el punto 2 del homework (consumidor v1 leyendo datos v2) es compatibilidad *forward*.

El esquema real se declara en JSON (no se ejecuta aquí):

```text
{"type": "record", "name": "Click", "fields": [
  {"name": "id", "type": "long"},
  {"name": "pais", "type": "string"},
  {"name": "canal", "type": "string", "default": "web"}]}
```

### Diagnóstico y cuándo usar cada uno

1. **Parquet no acelera:** estás leyendo todas las columnas o el filtro no descarta bloques.
2. **Muchísimos archivos chicos:** compactá.
3. **Tipos distintos entre archivos:** fijá el esquema al escribir. En PyArrow reciente, `concat_tables` usa `promote_options` en lugar de `promote`.
4. **Un consumidor Avro falla:** revisá defaults, tipos y nombres.

Parquet para analítica; Avro para registros que viajan uno a uno con un esquema que evoluciona; CSV para intercambio simple y datos chicos. Parquet no ofrece por sí solo transacciones ni actualizaciones: para eso existen Delta Lake o Iceberg.

Elegido el formato, la **clase 215** decide cómo organizar las tablas.

### Practicá antes de los ejercicios

1. ¿Qué formato conviene para promediar una columna?
2. ¿Cómo codificás `A A A B` con RLE?
3. ¿Qué permite saltear un row group?
4. ¿Qué compatibilidad es un lector viejo leyendo datos nuevos?

**Respuestas**

1. Columnar.
2. `(A, 3), (B, 1)`.
3. Que su mínimo y máximo demuestren que no puede cumplir el filtro.
4. *Forward*.

### Ideas para llevarte

- El patrón de lectura decide el formato.
- Columnar permite leer menos y comprimir mejor.
- El orden de los datos hace útiles las estadísticas.
- Los defaults sostienen la evolución de esquemas.

## 📖 Definiciones y características

- **Row-based** (CSV, JSON, Avro): cada fila es un bloque contiguo. Eficiente para `SELECT *` de pocas filas; ineficiente para agregados sobre 1 columna de 1M filas.
- **Columnar** (Parquet, ORC): cada columna es un bloque contiguo. Eficiente para `SELECT col1, col2 FROM tbl WHERE col1 > X` — lee solo col1 y col2.
- **Row group** (Parquet): conjunto de filas (tamaño típico recomendado: 128 MB o más; el default depende del escritor). Stats (min/max/null_count) por columna por row group — habilitan **predicate pushdown** sin abrir el row group.
- **Column chunk**: la parte de una columna dentro de un row group. Físicamente contigua → vectorizable.
- **Page**: subdivisión de column chunk (~1 MB). Unidad de compresión + read.
- **Predicate pushdown**: si filtrás `WHERE col > 100` y el row group tiene `max(col)=50`, se skipea sin leer.
- **Dictionary encoding**: con pocos valores distintos, Parquet guarda un diccionario + índices (el escritor lo abandona si el diccionario crece demasiado). Strings repetidos: huge win.
- **RLE** (Run-Length Encoding): si los valores se repiten (`AAAA BBBB`), guarda `(A,4)(B,4)`. Bueno para columnas con poca varianza.
- **Avro**: formato row-based binario con schema **embedded** o en Schema Registry. Diseñado para streaming + schema evolution.
- **Schema evolution**: agregar/quitar campos sin romper consumers viejos. Avro lo hace bien (default values, alias). Parquet también soporta pero limitado.

## 📂 Dataset / recursos

- **Dataset**: NYC Taxi (CSV ~2 GB/mes) — convertir a Parquet (~150 MB/mes).
- Librerías: `pyarrow>=15`, `polars`, `duckdb`, `fastavro` (Avro).

## 🧪 Ejercicios

1. **CSV → Parquet**: descargá NYC Taxi 1 mes en CSV. Cargá con pandas, escribí Parquet snappy. Comparar tamaños (CSV vs Parquet) y tiempo de query (`COUNT WHERE borough='Manhattan'`).
2. **Compresión benchmark**: mismo dataset, escribir con `snappy`, `zstd`, `gzip`, `lz4`. Reportar tamaño + tiempo de lectura. (Hint: zstd suele ganar en ratio; snappy en speed).
3. **Predicate pushdown**: en DuckDB, `EXPLAIN ANALYZE SELECT * FROM parquet WHERE pickup_date='2024-01-15'`. Compará "rows read" vs `SELECT * FROM parquet` sin WHERE.
4. **Row groups y stats**: con `pyarrow.parquet.ParquetFile(path).metadata`, inspeccioná `min`/`max`/`null_count` por columna por row group.
5. **Avro schema + roundtrip**: definí schema Avro para evento de click. Serializá 1000 eventos con `fastavro`, deserializá. Compará tamaño con JSON puro.

## 📝 Homework verificable

Notebook + reporte:

1. Benchmark sobre 1 año de NYC Taxi:
   - CSV (raw), Parquet snappy, Parquet zstd, Avro snappy, JSON gzipped.
   - Reportar para cada uno: tamaño en disco, tiempo de query `COUNT *`, tiempo de `SELECT col WHERE filter`.
2. Demonstración de schema evolution: tabla Avro con schema v1 (5 campos), agregar campo opcional → v2. Consumer viejo (con v1) lee data de v2 sin romperse.
3. Justificación de elección: para 3 casos de uso (analytics warehouse, Kafka stream, archive a largo plazo), recomendar formato y compresión.
4. Cálculo de costos: pasar de CSV a Parquet en S3, asumir 100 GB/mes generados. ¿$ ahorrados en S3 + transferencia?

**Criterio de aceptación**: el alumno demuestra con números (no opinión) por qué Parquet es ~5-50× más rápido para queries analíticas, y produce esquema Avro funcional con evolución compatible (un lector v1 leyendo datos v2 es compatibilidad *forward*).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Parquet más grande que CSV | (1) Schema con muchas columnas vacías. (2) Compresión `none`. (3) Row groups muy chicos. **Fix**: `compression='snappy'`, un `row_group_size` mayor (se mide en filas, p. ej. `1_000_000`). |
| Lectura Parquet lenta — más lenta que CSV | Estás haciendo `SELECT *` (no aprovecha columnar). **Fix**: `SELECT col1, col2` para usar column pruning. |
| `ArrowInvalid: Schema mismatch` al concatenar | Dos parquets con types ligeramente distintos (`int32` vs `int64`). **Fix**: explicit schema al escribir; o `pyarrow.concat_tables(..., promote_options="permissive")`. |
| Avro consumer rompe al evolucionar schema | Cambio no-compatible (renombrar campo sin alias, cambiar tipo). **Fix**: solo agregar campos opcionales con default; renombrar requiere `aliases`. |
| `partitionBy('user_id')` en Parquet crea 1M directorios | Particionado high-cardinality. **Fix**: particionar por low-cardinality (`date`, `country`); para hash-distribution usar Iceberg/Delta. |
| zstd no se lee en sistema legacy | Algunos viejos solo soportan snappy/gzip. **Fix**: snappy es lo más universal; zstd es estándar desde Spark 3.2 / pandas 1.5. |

## ❓ Preguntas frecuentes

**❓ ¿Parquet o ORC?**

Parquet: dominante fuera del ecosistema Hadoop puro. ORC: nativo del ecosistema Hive/Hortonworks (algo declining). Para 2026 greenfield: Parquet sin pensar.

**❓ ¿Parquet o Delta Lake / Iceberg / Hudi?**

Parquet es solo formato de archivo. **Delta Lake**, **Iceberg**, **Hudi** son "table formats" sobre Parquet que agregan: ACID transactions, time travel, schema evolution rica, MERGE/UPSERT. Para data lakes serios: una de estos sobre Parquet. Para análisis ad-hoc: Parquet pelado alcanza.

**❓ ¿CSV alguna vez tiene sentido?**

(1) Interoperabilidad humana (Excel, miras con `less`). (2) Tamaño chico (<1 MB) — no vale la pena la complejidad. (3) Output de un proceso para humano. Para todo lo demás: Parquet o JSON.

**❓ ¿Avro o Protobuf en Kafka?**

Ambos serializan binario con schema. **Avro**: schema embeddable o Registry, mejor evolution semantics. **Protobuf**: más rápido, mejor ecosystem gRPC. Confluent Kafka favorece Avro (Schema Registry built-in); gRPC users favorecen Protobuf.

**❓ ¿Cuánto comprime zstd vs snappy?**

Aprox: snappy reduce 50-60%, zstd reduce 65-75%. Zstd CPU cost ~2-3× snappy en compresión, ~1× en decompresión. Para almacenamiento long-term: zstd. Para alta throughput: snappy.

**❓ ¿Cómo manejo Parquet con timezone-aware datetimes?**

Parquet 2.x soporta `timestamp(unit=us, tz='UTC')`. Polars y PyArrow lo respetan. Cuidado: pandas <2.0 a veces hace conversión silenciosa. Estandarizar en UTC siempre.

## 🔗 Referencias

- [Parquet docs](https://parquet.apache.org/docs/) — file format spec.
- [Avro spec](https://avro.apache.org/docs/) — schema language.
- [PyArrow Parquet API](https://arrow.apache.org/docs/python/parquet.html).
- [Apache Iceberg](https://iceberg.apache.org/) — table format moderno.
- [*CSV is dead, long live Parquet* (mejor para 2026)](https://wesmckinney.com/blog/apache-arrow-pandas-internals/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-214-formatos-columnares-parquet-avro-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-214-formatos-columnares-parquet-avro-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 215 — Modelado dimensional (star/snowflake schemas)](../215-modelado-dimensional-star-snowflake-schemas/README.md)
