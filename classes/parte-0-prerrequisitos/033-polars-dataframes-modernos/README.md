# Clase 033 — Polars: DataFrames modernos

> Parte: **0 — Prerrequisitos** · Fuente: [Polars User Guide](https://docs.pola.rs/) + Vink (2020+) · ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Básico-Intermedio

## 🎯 Objetivo

Conocer **Polars** — la librería de DataFrames moderna (Rust + Arrow) que está reemplazando a pandas en proyectos donde performance importa. Aprender su API (similar a pandas pero con **expresiones lazy** y **paralelismo automático**) y entender cuándo conviene Polars sobre pandas (datasets > 1 GB, pipelines con muchas transformaciones, multi-core).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Instalar Polars (`pip install polars`) y leer datos con `pl.read_csv`, `pl.read_parquet`, `pl.scan_csv` (lazy).
- Aplicar la **API de expresiones**: `df.select(pl.col('precio').sum())`, `pl.col('x').filter(pl.col('y') > 0).mean()`.
- Diferenciar **eager** (DataFrame) de **lazy** (LazyFrame) — y por qué lazy permite optimizaciones del query planner.
- Hacer groupby, join, pivot, unpivot con sintaxis Polars y comparar con pandas.
- Reconocer el speedup típico: 5-30× sobre pandas en operaciones comunes (single-machine, multi-core).

## 🗺️ Temas

- Polars vs pandas vs DuckDB: el panorama 2026.
- Arrow como formato columnar in-memory.
- Eager (`DataFrame`) vs Lazy (`LazyFrame`).
- Expresiones encadenables: `pl.col(...).operation()`.
- Query optimization automática: predicate pushdown, projection pushdown.
- Multi-threading automático.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Expresión | La receta de un cálculo sobre columnas, todavía sin ejecutar. |
| Contexto | La operación que ejecuta la receta: `select`, `filter`, `with_columns`, `agg`. |
| Eager | Cada instrucción se ejecuta en el momento. |
| Lazy | Se arma un plan y se ejecuta al pedir el resultado. |
| `collect()` | La orden que ejecuta un plan lazy. |

**Recorrido de la lección:** el problema → expresiones → agrupar → lazy y su plan → pasar a pandas → diagnóstico → práctica.

### 1. El problema y la intuición

Con tablas grandes, cargar todo y crear una copia intermedia en cada paso gasta tiempo y memoria. Polars ofrece otra forma de trabajar: usa varios núcleos y, en modo lazy, revisa el pedido completo antes de ejecutarlo.

Pensá en hacer compras. Eager es ir al almacén una vez por cada ingrediente. Lazy es anotar toda la lista, ordenarla y hacer un solo recorrido.

### 2. Expresiones: describir qué calcular

Con las ventas `10, 20, 30` de Norte y `40, 50, 70` de Sur, queremos cada monto con un recargo de 10 %: `11, 22, 33, 44, 55, 77`.

```python
import polars as pl

ventas = pl.DataFrame({
    "tienda": ["Norte", "Norte", "Norte", "Sur", "Sur", "Sur"],
    "mes":    ["ene", "ene", "feb", "ene", "feb", "feb"],
    "monto":  [10, 20, 30, 40, 50, 70],
})

# La expresión es una receta: crearla no calcula nada
con_recargo = (pl.col("monto") * 1.1).round(2).alias("con_recargo")
print(ventas.with_columns(con_recargo))
```

`pl.col("monto")` nombra la columna, las operaciones se encadenan y `alias` pone el nombre del resultado. `with_columns` conserva las columnas existentes y agrega la nueva; devuelve otro DataFrame.

```python
print(ventas.filter(pl.col("monto") > 25).select("tienda", "monto"))
```

`filter` elige filas y `select` elige columnas. No hay índice como en pandas: si una columna identifica las filas, sigue siendo una columna normal.

### 3. Agrupar

A mano: Norte suma 60 y promedia 20; Sur suma 160 y promedia 53,33.

```python
resumen = (
    ventas.group_by("tienda")
    .agg(
        pl.col("monto").sum().alias("total"),
        pl.col("monto").mean().alias("promedio"),
        pl.len().alias("ventas"),
    )
    .sort("tienda")   # group_by no garantiza el orden de los grupos
)
print(resumen)
```

Todas las expresiones dentro de `agg` se calculan por grupo. El `sort` final hace que la salida sea estable.

### 4. Lazy: primero el plan

![Comparación entre eager, que ejecuta cada paso, y lazy, que ejecuta un plan al llamar collect](img/eager-lazy.svg)

Vamos a crear un CSV temporal y leerlo con `scan_csv`, que no carga los datos todavía:

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "ventas.csv"
    ventas.write_csv(ruta)

    plan = (
        pl.scan_csv(ruta)
        .filter(pl.col("tienda") == "Sur")
        .group_by("tienda")
        .agg(pl.col("monto").sum())
    )
    print(type(plan).__name__)   # LazyFrame: aún no hay resultado
    print(plan.explain())        # qué va a hacer
    print(plan.collect())        # recién ahora se ejecuta
```

En la salida de `explain`, buscá dos cosas:

- `PROJECT 2/3 COLUMNS`: solo se necesitan `tienda` y `monto`. Es *projection pushdown*.
- `SELECTION`: el filtro quedó junto a la lectura. Es *predicate pushdown*.

![Tabla donde solo las columnas tienda y monto y las filas de Sur llegan a la suma](img/pushdown.svg)

Con CSV, el archivo igual se tiene que recorrer para encontrar dónde empieza cada valor; el ahorro está en lo que se convierte y se conserva. Un formato columnar como Parquet permite además saltarse bloques, como verás en la próxima clase.

Para datos que no entran cómodamente en memoria existe `collect(engine="streaming")`, que procesa por lotes. No garantiza que cualquier consulta entre: un resultado enorme sigue necesitando espacio.

### 5. Convivir con pandas

```python
# Registros comunes de Python, sin librerías adicionales
print(ventas.head(2).to_dicts())
```

`to_dicts` entrega registros comunes de Python. Para convertir entre librerías están `df.to_pandas()` y `pl.from_pandas(...)`, que pueden requerir `pyarrow`:

```text
tabla_pandas = ventas.to_pandas()
tabla_polars = pl.from_pandas(tabla_pandas)
```

No conviertas dentro de un bucle ni en medio de un plan: obliga a materializar los datos y pierde las optimizaciones.

### 6. ¿Siempre es más rápido?

No hay un número fijo. Depende de la operación, del tamaño, de los tipos y de la máquina. En tablas diminutas, la diferencia no se nota. Antes de migrar un proyecto, medí el mismo cálculo en ambas librerías, verificá que los resultados coincidan y contá también la lectura.

### 7. Diagnóstico, cuándo usarlo y qué sigue

1. **¿Ves un `LazyFrame` y no datos?** Falta `collect()`.
2. **¿Error de tipos al leer?** Polars infiere con las primeras filas; declará los tipos con `schema_overrides`.
3. **¿El orden cambia entre corridas?** Agregá `sort`.
4. **¿Va lento?** Evitá bucles por fila y funciones de Python con `map_elements`; buscá una expresión nativa.

Conviene probar Polars en pipelines grandes y repetidos. Pandas sigue siendo práctico para explorar y cuando otras librerías de tu flujo lo esperan. En la **clase 034** vas a guardar datos en un formato que favorece estas optimizaciones.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Qué hace `pl.col("monto").sum()` por sí sola?
2. ¿Cuál es la diferencia entre `read_csv` y `scan_csv`?
3. ¿Cuánto suma `monto` para Sur?
4. ¿Qué agregás después de `group_by` si necesitás un orden fijo?

**Respuestas**

1. Solo describe un cálculo; se ejecuta dentro de un contexto.
2. `read_csv` carga en el momento; `scan_csv` crea un plan lazy.
3. 160.
4. `sort`.

### Ideas para llevarte

- Las expresiones describen; los contextos ejecutan.
- En lazy, nada corre hasta `collect()`.
- `explain()` muestra qué se va a leer y filtrar.
- No supongas el orden de los grupos.
- La ventaja de velocidad se mide, no se promete.

## 📖 Definiciones y características

- **Polars**: librería de DataFrames escrita en Rust, ABI estable en Python.
- **`pl.DataFrame`**: estructura eager — los datos están en RAM.
- **`pl.LazyFrame`**: descripción de pipeline; ejecución diferida hasta `.collect()`.
- **Expresión** (`pl.col`, `pl.lit`): describe operación sobre columna; se compone y optimiza.
- **`pl.scan_csv` / `scan_parquet`**: leer lazy — solo se materializa lo que necesitás.
- **Query optimization**: el planner reordena filtros y projections para minimizar trabajo.
- **`streaming`**: para datasets mayores que RAM (`collect(engine="streaming")`).

## 📂 Dataset / recursos

- NYC Taxi (~100 MB Parquet) o cualquier CSV > 100 MB.
- Librerías: `polars`, `pandas` (para comparar), `pyarrow`.

## 🧪 Ejercicios

1. **Eager básico**: `df = pl.read_csv('archivo.csv'); df.head(); df.describe()`. Comparar con pandas.
2. **Expresiones**: `df.filter(pl.col('precio') > 100).group_by('categoria').agg(pl.col('precio').mean().alias('precio_medio'))`.
3. **Lazy + collect**: `lf = pl.scan_csv('big.csv').filter(...).group_by(...).agg(...); result = lf.collect()`. Comparar tiempo vs eager.
4. **Query plan**: `lf.explain()` muestra el plan optimizado. Identificar predicate pushdown.
5. **Pandas ↔ Polars**: `df.to_pandas()` y `pl.from_pandas(pd_df)`. Útil para mantener compatibilidad gradual.

## 📝 Homework verificable

Sobre un dataset > 500 MB (NYC Taxi recomendado):

1. Pipeline en pandas y en Polars (lazy): filtrar viajes con `tip_amount > 5`, agrupar por hora del día, calcular media y desviación.
2. Medir wall time de cada uno.
3. Reportar speedup.

**Criterio de aceptación**: Polars debe ser ≥ 3× más rápido que pandas; los resultados numéricos deben coincidir (±0.001).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Mezclar APIs (`df['col'].sum()` estilo pandas) | Funciona pero no usa optimizaciones. **Fix**: `df.select(pl.col('col').sum())`. |
| `LazyFrame` no devuelve datos | Es perezoso. **Fix**: `.collect()` al final del pipeline. |
| Sin motor streaming en datasets enormes | OOM. **Fix**: `lf.collect(engine="streaming")`. |
| Columnas con tipos string mezclados → schema errors | Polars es estricto con tipos. **Fix**: `pl.read_csv(..., infer_schema_length=10_000)` o castear explícito. |
| Esperar índices como en pandas | Polars NO tiene índice. La columna que quieras como índice queda como columna normal. |

## ❓ Preguntas frecuentes

**❓ ¿Polars reemplaza a pandas?**

Para data engineering / pipelines: cada vez más sí. Para ad-hoc analysis en Jupyter y compatibilidad con todo el ecosistema (sklearn, statsmodels, plotting): pandas sigue siendo el default. Ambos coexisten.

**❓ ¿Polars o DuckDB?**

Polars: API DataFrame Python-first. DuckDB: SQL embebido, mejor para joins masivos y queries SQL. Se complementan: muchos pipelines usan DuckDB para reads grandes + Polars para transformaciones.

**❓ ¿`pl.col` vs `df['col']`?**

`pl.col` es una **expresión** (reusable, optimizable). `df['col']` materializa una Series — útil para inspección pero no para pipelines.

**❓ ¿Polars en producción?**

Sí. Empresas como Goldman Sachs, Citadel, Bank of America lo usan. Estable, mantenimiento activo, sponsoreado por la compañía Polars Cloud.

**❓ ¿Polars soporta lazy streaming desde S3?**

Sí: `pl.scan_parquet('s3://bucket/*.parquet')` con credentials configuradas. Lee solo lo que necesita.

## 🔗 Referencias

- [Polars User Guide](https://docs.pola.rs/)
- [Polars Cookbook](https://docs.pola.rs/user-guide/expressions/)
- McKinney (2017 blog), *Apache Arrow and the "10 Things I Hate About pandas"*.
- Comparativa: <https://h2oai.github.io/db-benchmark/> — Polars consistentemente top.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-033-polars-dataframes-modernos-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-033-polars-dataframes-modernos-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 034 — Parquet, Arrow, PyArrow, DuckDB](../034-parquet-arrow-pyarrow-duckdb/README.md)
