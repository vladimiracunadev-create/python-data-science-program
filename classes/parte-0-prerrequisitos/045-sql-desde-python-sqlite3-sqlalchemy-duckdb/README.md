# Clase 045 — SQL desde Python: sqlite3, SQLAlchemy, DuckDB

> Parte: **0 — Prerrequisitos** · Fuente: Python stdlib `sqlite3` · SQLAlchemy docs · DuckDB Python docs.
> ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno conecte Python con SQL de las 3 formas que va a encontrar en producción: `sqlite3` (stdlib, demo local), `SQLAlchemy` (ORM/engine genérico para PostgreSQL/MySQL), y `DuckDB` (columnar embebido para análisis sobre CSV/Parquet sin servidor).

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Conectar y consultar** con `sqlite3` stdlib, usando placeholders `?` (NUNCA concatenar SQL).
2. **Usar SQLAlchemy `create_engine(URL)`** + `pd.read_sql` para queries a cualquier RDBMS.
3. **Usar DuckDB** para hacer SQL sobre DataFrames y CSV/Parquet directamente.
4. **Prevenir SQL injection** con queries parametrizadas.
5. **Decidir** entre sqlite/SQLAlchemy/DuckDB según el caso.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | `sqlite3` stdlib: connect, cursor, fetchall | Para demos y BDs ligeras. |
| 2 | Placeholders `?` y `:nombre` | NUNCA concatenar strings. |
| 3 | SQLAlchemy `create_engine('postgresql://...')` | Soporta todos los RDBMS. |
| 4 | `pd.read_sql` y `df.to_sql` | Pasarela pandas ↔ BD. |
| 5 | DuckDB: SQL sobre DataFrames y archivos | `duckdb.query('SELECT ... FROM df')`. |
| 6 | Cuándo cada uno | Trade-offs. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Driver | Código que permite a Python hablar con una base concreta. |
| Conexión | El canal abierto con la base. |
| Cursor | El objeto que ejecuta una consulta y entrega sus filas. |
| Parámetro | Un valor que viaja separado del texto SQL. |
| Transacción | Grupo de cambios que se confirman juntos o se descartan. |
| Engine | En SQLAlchemy, el objeto que administra las conexiones a una base. |

**Recorrido de la lección:** el problema → el viaje de una consulta → parámetros → transacciones → pandas y SQLAlchemy → DuckDB → diagnóstico → práctica.

### 1. El problema y la intuición

En un proyecto real, la consulta no se escribe a mano cada vez: la arma un programa, con valores que cambian y que a veces escribe un usuario. El resultado, además, tiene que llegar a pandas.

Imaginá un formulario impreso. Las preguntas ya están escritas y la persona solo completa los casilleros. Aunque escriba una orden en un casillero, sigue siendo una respuesta. Los **parámetros** son esos casilleros.

### 2. El viaje de una consulta

```python
import sqlite3

con = sqlite3.connect(":memory:")                       # 1. conectar
con.execute("CREATE TABLE usuarios (nombre TEXT, rol TEXT)")
con.executemany("INSERT INTO usuarios VALUES (?, ?)",   # 2. un ? por valor
                [("ana", "admin"), ("beto", "lector"), ("caro", "lector")])
con.commit()                                            # 3. confirmar

cur = con.execute("SELECT nombre FROM usuarios WHERE rol = ?", ("lector",))
print(cur.fetchall())                                   # 4. traer las filas
```

El segundo argumento es una tupla: con un solo valor necesita la coma, `("lector",)`. `fetchall()` trae todo; `fetchone()` trae una fila. `executemany` repite la misma sentencia para cada tupla de la lista.

### 3. Por qué nunca se concatena

![Comparación entre concatenar un texto malicioso y enviarlo como parámetro](img/inyeccion.svg)

```python
entrada = "x' OR '1'='1"       # lo que escribió alguien en un buscador

mala = f"SELECT nombre FROM usuarios WHERE nombre = '{entrada}'"
print(mala)
print(len(con.execute(mala).fetchall()))                  # 3: devuelve todo

segura = "SELECT nombre FROM usuarios WHERE nombre = ?"
print(len(con.execute(segura, (entrada,)).fetchall()))    # 0: nadie se llama así
```

En la versión mala, las comillas de la entrada cierran el texto y agregan una condición siempre verdadera. En la segura, el texto de la consulta y el valor viajan **por separado**, así que el valor nunca se interpreta como SQL.

`sqlite3` rechaza dos sentencias en un mismo `execute`, pero eso no te protege: como acabás de ver, basta una sola para filtrar datos. Los parámetros reemplazan **valores**, no nombres de tablas ni de columnas; si esos nombres varían, validalos contra una lista permitida.

### 4. Transacciones: confirmar o deshacer

```python
try:
    with con:                       # confirma si sale bien, deshace si hay error
        con.execute("DELETE FROM usuarios")
        raise RuntimeError("algo falló a mitad de camino")
except RuntimeError as error:
    print(error)

print(con.execute("SELECT COUNT(*) FROM usuarios").fetchone()[0])   # 3
```

El borrado se deshizo. Ojo: `with con:` maneja la transacción, **no cierra** la conexión. Para cerrarla usá `con.close()`.

### 5. Ida y vuelta con pandas y SQLAlchemy

```python
import pandas as pd
from sqlalchemy import create_engine, text

engine = create_engine("sqlite://")     # SQLite en memoria
ventas = pd.DataFrame({"ciudad": ["Lima", "Quito", "Lima"], "monto": [10, 20, 30]})
ventas.to_sql("ventas", engine, index=False)          # DataFrame -> tabla

consulta = text("SELECT ciudad, SUM(monto) AS total FROM ventas "
                "WHERE monto >= :minimo GROUP BY ciudad ORDER BY ciudad")
resumen = pd.read_sql(consulta, engine, params={"minimo": 10})   # tabla -> DataFrame
print(resumen)
```

Lima suma 40 y Quito 20. Acá el parámetro tiene nombre (`:minimo`) en vez de posición. La URL `sqlite://` es lo que cambia para apuntar a otro motor (además de instalar su driver). El SQL propio de un motor, como ciertas funciones de fecha, igual puede requerir cambios.

`to_sql` falla si la tabla ya existe. Con `if_exists="append"` agrega filas; con `"replace"` **borra la tabla** y la crea de nuevo.

### 6. DuckDB: consultar sin cargar una base

![Tres caminos desde Python: sqlite3, SQLAlchemy y DuckDB](img/tres-caminos.svg)

```python
import duckdb

duck = duckdb.connect()                 # en memoria
duck.register("ventas_df", ventas)      # el DataFrame se ve como una tabla
print(duck.execute(
    "SELECT ciudad, SUM(monto) AS total FROM ventas_df "
    "WHERE monto >= ? GROUP BY ciudad ORDER BY ciudad", [10]
).df())
duck.close()
con.close()
```

Mismo resultado que antes. DuckDB organiza el trabajo por columnas, lo que favorece sumas y promedios sobre muchas filas. También puede leer un archivo con `FROM 'ventas.csv'`, si el archivo existe.

### 7. Diagnóstico, uso y puente

- **Los datos "desaparecen":** faltó `commit()` antes de cerrar.
- **`Incorrect number of bindings`:** pasaste un texto suelto en vez de una tupla de un elemento.
- **`no such table`:** abriste otra base; cada conexión `:memory:` es independiente y una ruta mal escrita crea un archivo vacío.
- **Se agota la memoria:** filtrá y agregá en SQL, o leé por bloques con `chunksize`.

| Necesitás | Elegí |
|---|---|
| Un archivo local o una prueba, sin dependencias | `sqlite3` |
| Conectarte a PostgreSQL o MySQL desde una aplicación | SQLAlchemy |
| Analizar CSV, Parquet o DataFrames | DuckDB |

No hace falta una base para 50 filas que ya están en un DataFrame. En la **clase 046** vas a ver una base que no organiza los datos en tablas.

### Practicá antes de los ejercicios

1. ¿Qué está mal en `execute("... WHERE nombre = ?", "ana")`?
2. ¿Un parámetro puede reemplazar el nombre de una tabla?
3. ¿Qué pasa con los cambios si hay una excepción dentro de `with con:`?
4. ¿Qué devuelve `pd.read_sql`?

**Respuestas**

1. El segundo argumento debe ser una secuencia: `("ana",)`. El texto suelto se toma como tres valores.
2. No; solo reemplaza valores.
3. Se deshacen (*rollback*), y la conexión sigue abierta.
4. Un DataFrame con las filas del resultado.

### Ideas para llevarte

- Los valores externos siempre van como parámetros.
- Sin confirmar la transacción, el cambio no queda guardado.
- `with con:` no cierra la conexión.
- Elegí la herramienta según dónde están los datos y qué vas a hacer.

## 📖 Definiciones y características

**`sqlite3` (stdlib)**
: Driver Python para SQLite. Sin dependencias externas. Patrón: `connect(...)` → `cursor()` → `execute(sql, params)` → `fetchall()`.

**Parameterized query (`?` o `:name`)**
: Placeholder cuyo valor el driver envía separado del texto SQL. **Única forma segura** de pasar datos de usuario — previene SQL injection.

**SQLAlchemy**
: Toolkit ORM + Core para Python. Backend-agnostic: cambias el URL del engine para pasar entre SQLite/Postgres/MySQL (el SQL específico de un dialecto puede requerir cambios). `create_engine('postgresql://...')`.

**DuckDB**
: OLAP DB embebida. SQL sobre DataFrames pandas (`duckdb.query('SELECT ... FROM df')`) y archivos CSV/Parquet directos (`FROM 'data.csv'`). Mucho más rápido que sqlite3 para analytics.

**SQL injection**
: Inyección de SQL malicioso via concatenación de strings con input de usuario. **Prevención**: SIEMPRE parameterized queries, nunca f-string con valores externos.

**`pd.read_sql` / `df.to_sql`**
: Pasarela pandas↔BD. Acepta un engine/connection o URI de SQLAlchemy, una conexión ADBC o una de `sqlite3`. `read_sql_query` para consultas; `read_sql_table` para tablas completas (no funciona con `sqlite3`).

## 📂 Dataset / recursos

Penguins descargado a CSV local para DuckDB; datos sintéticos para sqlite/SQLAlchemy.

## 🧪 Ejercicios

**1.** **sqlite3 con placeholders.** Crea tabla, inserta 5 filas usando `executemany` con tuples, consulta con `?` placeholder. Demuestra el bug si concatenas.

**2.** **`df.to_sql` y `pd.read_sql`.** Carga un DataFrame a SQLite y consulta de vuelta.

**3.** **SQLAlchemy engine.** Crea engine SQLite. Usa `pd.read_sql` con engine.

**4.** **DuckDB sobre DataFrame.** Carga penguins en df. `duckdb.query('SELECT species, AVG(body_mass_g) FROM df GROUP BY species').df()`.

**5.** **DuckDB sobre CSV.** Mismo query pero `FROM 'penguins.csv'` directo, sin cargar a pandas.

## 📝 Homework verificable

Notebook con 3 backends del mismo análisis: (a) sqlite3 stdlib + cursor; (b) SQLAlchemy engine + pd.read_sql; (c) DuckDB sobre CSV. Documenta cuándo elegirías cada uno. Demuestra explícitamente el peligro de SQL injection con concatenación vs placeholders.

**Criterio de aceptación:** Las 3 versiones devuelven el mismo resultado. Demo de injection sin daño real.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Los datos insertados no aparecen desde otra conexión o al reabrir | Falta `con.commit()`: por defecto `sqlite3` abre una transacción antes de INSERT/UPDATE/DELETE. **Fix**: `con.commit()` tras INSERT/UPDATE/DELETE, o `con = sqlite3.connect(':memory:', isolation_level=None)` para auto-commit. |
| Concatené input de usuario en query y funcionó | Hasta que el usuario malicioso prueba `'; DROP TABLE clientes; --`. **Fix**: NUNCA `f"SELECT * FROM x WHERE id={user}"`. Siempre `(?, ?)` placeholders. |
| SQLAlchemy 2.0 — `Engine.execute` no existe | API cambió: ahora `with engine.connect() as con: con.execute(text('SELECT ...'))`. Tutorial oficial actualizado. |
| DuckDB lee CSV pero pierde tipos | La inferencia automática de tipos no coincidió con lo esperado. **Fix**: `duckdb.read_csv('x.csv', dtype={'col': 'INT'})` o convierte después. |
| `pd.read_sql` lento con N grande | Driver Python carga todo a Python. **Fix**: `chunksize=10000` itera por bloques, o usa DuckDB directo sobre BD (cuando aplica). |

## ❓ Preguntas frecuentes

**❓ ¿sqlite3, SQLAlchemy o DuckDB?**

**sqlite3** para demos/tests/scripts locales. **SQLAlchemy** para producción con Postgres/MySQL. **DuckDB** para EDA sobre CSV/Parquet sin servidor — el más rápido para analytics.

**❓ ¿`pd.read_sql` es seguro contra injection?**

Sí si pasas params: `read_sql('SELECT * FROM t WHERE x=:val', con, params={'val': user_input})`. No si concatenas strings.

**❓ ¿ORM (SQLAlchemy declarative) o queries directas?**

ORM cuando el modelo se usa en muchas partes (web app con N modelos). Queries directas para análisis ad-hoc. Pueden coexistir.

**❓ ¿DuckDB sobre Parquet vs sobre pandas?**

**Parquet directo** es más rápido (no carga a Python). **Pandas** cuando ya tienes el DataFrame en memoria. DuckDB es smart: optimiza ambos casos.

**❓ ¿Cerrar conexión manualmente?**

Sí. En `sqlite3`, `with con:` solo confirma o deshace la transacción, **no cierra**: usa `con.close()` en `finally` o `contextlib.closing`. Conexiones dejadas abiertas consumen handles del OS.

## 🔗 Referencias

- [Python `sqlite3` docs](https://docs.python.org/3.12/library/sqlite3.html)
- [SQLAlchemy tutorial](https://docs.sqlalchemy.org/en/20/tutorial/)
- [DuckDB Python API](https://duckdb.org/docs/api/python/overview)
- [OWASP — SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-045-sql-desde-python-sqlite3-sqlalchemy-duckdb-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-045-sql-desde-python-sqlite3-sqlalchemy-duckdb-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 046 — NoSQL: MongoDB con pymongo](../046-nosql-mongodb-con-pymongo/README.md)
