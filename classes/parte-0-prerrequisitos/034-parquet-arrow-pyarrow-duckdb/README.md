# Clase 034 — Parquet, Arrow, PyArrow, DuckDB

> Parte: **0 — Prerrequisitos** · Fuente: docs Apache Arrow + DuckDB + Wes McKinney blogs. ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Básico-Intermedio

## 🎯 Objetivo

Conocer el **stack columnar moderno** que reemplaza al CSV para datos serios: **Parquet** (formato en disco), **Arrow** (formato in-memory), **PyArrow** (la implementación Python), y **DuckDB** (SQL embebido sobre Parquet/Arrow). Saber por qué el ecosistema entero (Polars, pandas 2.x, Spark, BigQuery, DataFusion) convergió a este stack.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Leer y escribir Parquet con `pandas`, `polars` y `pyarrow`.
- Aplicar **column pruning** (leer solo columnas necesarias) y **predicate pushdown** (leer solo filas necesarias).
- Manejar **particionado** por columna (`year=2024/month=03/`) para queries eficientes.
- Hacer queries SQL con **DuckDB** directamente sobre Parquet sin cargarlo a RAM.
- Reconocer ventajas de Arrow: zero-copy entre librerías (Polars ↔ pandas ↔ Spark).

## 🗺️ Temas

- CSV: limitaciones (sin tipos, fila por fila, sin compresión).
- Parquet: columnar, comprimido (snappy/zstd), tipos preservados, metadata por chunk.
- Arrow: formato in-memory zero-copy.
- PyArrow: API Python para ambos.
- DuckDB: "SQLite para analytics", consulta Parquet directo.
- Particionado tipo Hive.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Formato columnar | Guarda juntos los valores de una misma columna. |
| Parquet | Formato columnar de **archivo**. |
| Arrow | Formato columnar para datos en **memoria**. |
| PyArrow | La librería de Python para trabajar con Arrow y Parquet. |
| DuckDB | Una base de datos SQL que corre dentro de tu programa. |

**Recorrido de la lección:** el problema → filas y columnas → crear un Parquet → consultar → particionar → Arrow → diagnóstico → práctica.

### 1. El problema y la intuición

Un CSV es texto: no guarda qué columna es número o fecha, y para sumar una sola columna hay que recorrer las líneas completas.

Imaginá fichas de clientes. Si cada ficha tiene todos los datos de una persona, para sumar las compras abrís todas las fichas. Si tenés una planilla aparte solo con los montos, mirás esa planilla. La primera forma es por filas; la segunda, por columnas.

### 2. La diferencia, a mano

Con tres filas `(1, Sur, 40)`, `(2, Norte, 10)` y `(3, Sur, 50)`:

- Por filas se guarda `1, Sur, 40, 2, Norte, 10, 3, Sur, 50`.
- Por columnas se guarda `1, 2, 3 | Sur, Norte, Sur | 40, 10, 50`.

Para sumar `40 + 10 + 50 = 100`, la segunda forma tiene los tres montos juntos.

![La misma tabla guardada por filas y por columnas, con un color por columna](img/filas-columnas.svg)

Además, valores del mismo tipo y repetidos se comprimen bien. Parquet divide el archivo en *row groups* y guarda estadísticas, como mínimo y máximo, que permiten saltarse grupos que no pueden cumplir un filtro.

### 3. Crear y comparar archivos

DuckDB puede escribir Parquet por sí mismo. El ejemplo usa una carpeta temporal que se borra al terminar:

```python
import tempfile
from pathlib import Path

import duckdb

carpeta = tempfile.TemporaryDirectory()
base = Path(carpeta.name)
csv = (base / "ventas.csv").as_posix()
parquet = (base / "ventas.parquet").as_posix()

con = duckdb.connect()   # base en memoria
con.execute("""
    CREATE TABLE ventas AS
    SELECT i AS id,
           CASE WHEN i % 2 = 0 THEN 'Norte' ELSE 'Sur' END AS tienda,
           (i % 100) * 1.5 AS monto
    FROM range(200000) t(i)
""")
con.execute(f"COPY ventas TO '{csv}' (HEADER)")
con.execute(f"COPY ventas TO '{parquet}' (FORMAT parquet, COMPRESSION zstd)")

tam_csv, tam_pq = Path(csv).stat().st_size, Path(parquet).stat().st_size
print(tam_csv, tam_pq, round(tam_csv / tam_pq, 1))
```

![Barras con el tamaño en disco del mismo conjunto en CSV y en Parquet](img/tamanos.svg)

Estos datos son muy repetitivos, así que comprimen especialmente bien. No tomes esa proporción como regla.

Con pandas se escribe así, pero requiere un motor como `pyarrow`:

```text
df.to_parquet("ventas.parquet", compression="zstd")
df = pd.read_parquet("ventas.parquet", columns=["tienda", "monto"])
```

### 4. Consultar sin cargar todo

```python
consulta = f"""
    SELECT tienda, COUNT(*) AS ventas, AVG(monto) AS promedio
    FROM '{parquet}'
    WHERE monto > 100
    GROUP BY tienda
    ORDER BY tienda
"""
print(con.execute(consulta).fetchall())
```

La consulta lee el archivo directamente. Solo necesita `tienda` y `monto`: eso es *column pruning*. Aplicar `WHERE` durante la lectura es *predicate pushdown*. Podés ver el plan con `EXPLAIN`:

```python
plan = con.execute("EXPLAIN " + consulta).fetchall()
print(plan[0][1])
```

Buscá el operador que escanea Parquet y fijate qué columnas y filtros aparecen. Pedir `SELECT *` sin necesidad desperdicia la ventaja columnar.

### 5. Particionar

Particionar es repartir los datos en carpetas según el valor de una columna:

```python
destino = (base / "por_tienda").as_posix()
con.execute(f"COPY ventas TO '{destino}' (FORMAT parquet, PARTITION_BY (tienda))")
print(sorted(p.name for p in Path(destino).iterdir()))

total = con.execute(f"""
    SELECT SUM(monto)
    FROM read_parquet('{destino}/*/*.parquet', hive_partitioning=true)
    WHERE tienda = 'Sur'
""").fetchone()[0]
print(total)
con.close()
carpeta.cleanup()
```

Aparecen `tienda=Norte` y `tienda=Sur`. Al filtrar por Sur, el lector puede ignorar la otra carpeta. Particioná por columnas que uses para filtrar y que tengan pocos valores; hacerlo por un identificador crea una enorme cantidad de archivos pequeños.

### 6. Dónde entra Arrow

Parquet está optimizado para guardar: va codificado y comprimido, y hay que decodificarlo. Arrow define cómo disponer las columnas en memoria para calcular y compartir datos entre herramientas.

*Zero-copy* significa usar la misma memoria sin duplicarla. Es posible en algunos casos, según los tipos y la librería; no supongas que toda conversión es gratis.

```text
import pyarrow.parquet as pq

tabla = pq.read_table("ventas.parquet", columns=["monto"])
print(tabla.schema)
df = tabla.to_pandas()   # puede copiar los datos
```

### 7. Diagnóstico, cuándo usarlo y qué sigue

1. **¿No encuentra el archivo?** Revisá la ruta y el patrón con comodines.
2. **¿La consulta es lenta?** Mirá cuántas columnas pedís y cuántos archivos hay.
3. **¿Tipos distintos entre archivos?** Unificá el esquema al escribir.
4. **¿Falta memoria?** Agregá en SQL y traé a Python solo el resumen.

Parquet conviene para datos analíticos que se leen muchas veces. CSV sigue siendo útil para intercambios chicos que alguien quiere abrir y revisar. Parquet no es una base para modificar filas sueltas. En la **clase 035** vas a graficar resúmenes como estos con matplotlib.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Cuál es la diferencia entre Parquet y Arrow?
2. En `SELECT tienda FROM ... WHERE monto > 10`, ¿qué columnas hacen falta?
3. ¿Particionarías por `id`?
4. ¿DuckDB necesita un servidor aparte para este ejemplo?

**Respuestas**

1. Parquet es un formato de archivo; Arrow, de datos en memoria.
2. `tienda` y `monto`.
3. No: habría casi una carpeta por fila.
4. No; corre dentro del proceso de Python.

### Ideas para llevarte

- Lo columnar permite leer solo lo necesario.
- Parquet guarda tipos y comprime.
- DuckDB consulta archivos con SQL.
- Particioná según tus filtros, con pocos valores.
- Medí tamaños y tiempos con tus propios datos.

## 📖 Definiciones y características

- **Parquet**: formato columnar en disco. Standard de facto para data engineering.
- **Arrow**: formato columnar in-memory standardizado. Zero-copy entre lenguajes.
- **PyArrow**: implementación Python de Arrow (`pa.Table`, `pa.parquet.read_table`).
- **Column pruning**: leer solo las columnas requeridas → ahorra I/O y RAM.
- **Predicate pushdown**: aplicar filtros en el read level → no carga lo que descartás.
- **DuckDB**: in-process SQL OLAP DB. `pip install duckdb` y ya.
- **Hive partitioning**: directorios `clave=valor/`; el lector deduce particiones.

## 📂 Dataset / recursos

- NYC Taxi Parquet (Cloudfront público).
- Librerías: `pyarrow`, `duckdb`, `polars`, `pandas`.

## 🧪 Ejercicios

1. **CSV → Parquet**: leer un CSV grande con pandas, escribir Parquet con `df.to_parquet('file.parquet', compression='zstd')`. Comparar tamaño en disco (típicamente 3-10× menor).
2. **Column pruning**: leer SOLO 2 columnas de un Parquet de 50 columnas con `pq.read_table('f.parquet', columns=['a', 'b'])`. Comparar tiempo vs leer todo.
3. **DuckDB sobre Parquet**: `duckdb.sql("SELECT date, AVG(amount) FROM 'taxi/*.parquet' WHERE amount > 10 GROUP BY date").df()`. Sin cargar nada explícitamente.
4. **Particionado**: escribir `df.to_parquet('out/', partition_cols=['year', 'month'])`. Inspeccionar estructura de directorios.
5. **Arrow zero-copy**: `arrow_table = polars_df.to_arrow(); pandas_df = arrow_table.to_pandas()`. Medir el tiempo; `to_pandas()` puede copiar memoria según los tipos.

## 📝 Homework verificable

Sobre NYC Taxi (varios meses Parquet, ~5 GB total):

1. Query con DuckDB: total `tip_amount` por mes para `passenger_count >= 2`. Sin descargar todos los archivos a memoria.
2. Reportar tiempo y RAM peak (`psutil` o `resource`).
3. Comparar contra pandas leyendo todo y filtrando.

**Criterio de aceptación**: DuckDB completa el query usando < 2 GB RAM mientras pandas explota (OOM o muy lento).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Parquet sin compresión → archivos enormes | **Fix**: `compression='zstd'` (default moderno) o `'snappy'` (rápido). |
| `read_parquet` carga todo aunque solo necesitás 2 columnas | Sin column pruning. **Fix**: `columns=['a', 'b']`. |
| DuckDB no encuentra archivos | Path glob mal. **Fix**: `'data/*.parquet'`, `'data/**/*.parquet'` (recursivo en DuckDB ≥ 0.10). |
| Particionado no detectado | Estructura no Hive. **Fix**: directorios `key=value/` exactos. |
| Mixing PyArrow Table con pandas DataFrame en pipelines | Confusión. **Fix**: decidir un formato; convertir con `.to_pandas()` o `pa.Table.from_pandas()`. |

## ❓ Preguntas frecuentes

**❓ ¿Parquet o CSV en 2026?**

Parquet, salvo para interchange manual con herramientas no técnicas (Excel). 3-10× más chico, 10-100× más rápido de leer, tipos preservados.

**❓ ¿DuckDB o Spark?**

DuckDB para single-machine, datasets < TB. Spark para cluster, > TB. La frontera se mueve: DuckDB maneja hasta cientos de GB cómodamente.

**❓ ¿Arrow es solo formato o también compute?**

Ambos. **Arrow Compute** (`pyarrow.compute`) tiene operaciones vectorizadas. Polars usa su propio motor en Rust sobre un formato de memoria basado en Arrow.

**❓ ¿Por qué zstd?**

Compresión mejor que snappy a costo similar de CPU. Es el default en formats modernos (Polars `write_parquet` default).

**❓ ¿pandas 2.x soporta Arrow nativo?**

Sí — `pd.read_csv(..., dtype_backend='pyarrow')` usa Arrow types internamente. Más rápido, menos RAM.

## 🔗 Referencias

- [Apache Arrow project](https://arrow.apache.org/)
- [Apache Parquet docs](https://parquet.apache.org/)
- [DuckDB docs](https://duckdb.org/docs/)
- McKinney (2017 blog), *Apache Arrow and the "10 Things I Hate About pandas"*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-034-parquet-arrow-pyarrow-duckdb-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-034-parquet-arrow-pyarrow-duckdb-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 035 — Matplotlib: anatomía figura/axes](../035-matplotlib-anatomia-figura-axes/README.md)
