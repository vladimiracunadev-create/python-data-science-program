# Clase 043 — SQL fundamental: SELECT, WHERE, JOIN, GROUP BY, HAVING

> Parte: **0 — Prerrequisitos** · Fuente: *SQL for Data Scientists* (Tanimura) caps. 1-3 · SQLite docs · DuckDB docs.
> ⏱️ Duración estimada: **120 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno escriba consultas SQL no triviales — SELECT con filtros, JOINs (inner/left), agregaciones con GROUP BY y filtros sobre agregados con HAVING. Y entienda **el orden de ejecución lógico** (FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT), que es lo que confunde a todo el mundo al principio.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Escribir SELECT** con filtros WHERE y operadores (=, <>, IN, BETWEEN, LIKE, IS NULL).
2. **Hacer JOIN** (INNER, LEFT, RIGHT, FULL) y reconocer cuándo cada uno.
3. **Agrupar y agregar** con GROUP BY + COUNT, SUM, AVG, MAX, MIN.
4. **Filtrar agregados** con HAVING (no se puede con WHERE).
5. **Recitar el orden lógico**: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | SELECT, FROM, WHERE | Lo básico, sin trampa. |
| 2 | Operadores WHERE | =, <>, IN, BETWEEN, LIKE, IS NULL. |
| 3 | JOINs (inner/left/right/full) | Análogos a pandas merge. |
| 4 | GROUP BY + agregadas | COUNT/SUM/AVG/MAX/MIN. |
| 5 | HAVING vs WHERE | HAVING filtra después de GROUP BY. |
| 6 | ORDER BY, LIMIT, OFFSET | Final del pipeline. |
| 7 | Orden lógico ≠ orden escrito | El gran malentendido. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Tabla | Una planilla con nombre: columnas fijas y muchas filas. |
| Fila | Un registro, por ejemplo una orden. |
| Clave primaria (`id`) | Columna que identifica cada fila sin repetirse. |
| Clave foránea (`cliente_id`) | Columna que apunta al `id` de otra tabla. |
| `NULL` | "No hay dato". No es cero ni texto vacío. |
| Agregación | Resumir muchas filas en un número: contar, sumar, promediar. |

**Recorrido de la lección:** el problema → dos tablas → filtrar → unir → agrupar → filtrar grupos → el orden lógico → diagnóstico → práctica.

### 1. El problema y la intuición

Los datos de una empresa no viven en un solo archivo. Los clientes están en una tabla y sus compras en otra, para no repetir el nombre y el país en cada compra. La pregunta "¿qué clientes gastaron más de 100?" obliga a juntar, resumir y filtrar.

Pensá en SQL como un pedido en una cocina: decís **qué plato querés**, no cómo cortar las verduras. El motor de la base decide cómo recorrer los datos. Tu trabajo es describir bien el resultado.

### 2. Las dos tablas del ejemplo

`clientes`: Ana (ES), Beto (AR), Caro (ES) y Dani (CL). `ordenes`: Ana compró 120 y 80; Beto, 50; Caro, 200, 40 y 60. Dani todavía no compró nada. Son 4 clientes y 6 órdenes: podés verificar todo a mano.

```python
import sqlite3

con = sqlite3.connect(":memory:")   # base temporal: desaparece al cerrar
con.executescript("""
CREATE TABLE clientes (id INTEGER PRIMARY KEY, nombre TEXT, pais TEXT);
CREATE TABLE ordenes  (id INTEGER PRIMARY KEY, cliente_id INTEGER, monto INTEGER);
INSERT INTO clientes VALUES (1,'Ana','ES'), (2,'Beto','AR'), (3,'Caro','ES'), (4,'Dani','CL');
INSERT INTO ordenes VALUES (1,1,120), (2,1,80), (3,2,50), (4,3,200), (5,3,40), (6,3,60);
""")

def ver(sql):
    for fila in con.execute(sql):   # cada fila llega como una tupla
        print(fila)
```

### 3. Paso 1: elegir columnas y filas

`SELECT` elige columnas, `FROM` dice de qué tabla y `WHERE` deja pasar solo las filas que cumplen la condición.

```python
ver("SELECT nombre FROM clientes WHERE pais = 'ES' ORDER BY nombre")
```

Salen `Ana` y `Caro`. Los textos van entre comillas simples y la igualdad se escribe con un solo `=`. Sin `ORDER BY`, el orden de las filas **no está garantizado**.

Otras condiciones habituales son `IN ('ES', 'AR')` (está en la lista), `BETWEEN 50 AND 100` (incluye ambos extremos) y `LIKE 'A%'` (empieza con A). Se combinan con `AND` y `OR`; usá paréntesis cuando mezcles ambos.

### 4. Paso 2: unir tablas con JOIN

Un `JOIN` empareja filas usando una condición, escrita en `ON`: acá, `ordenes.cliente_id = clientes.id`.

![INNER JOIN y LEFT JOIN entre clientes y órdenes: Dani solo aparece en el LEFT JOIN](img/joins.svg)

```python
ver("""SELECT c.nombre, o.monto
       FROM clientes AS c                 -- c y o son apodos de las tablas
       LEFT JOIN ordenes AS o ON o.cliente_id = c.id
       ORDER BY c.id, o.id""")
```

Se imprimen 7 filas: las 6 órdenes y una de Dani con `None`, que es como Python muestra `NULL`. Con `INNER JOIN` serían 6, porque Dani no tiene pareja.

Fijate que Ana aparece dos veces y Caro tres. El resultado de un join tiene **una fila por cada pareja encontrada**, no una por cliente.

### 5. Paso 3: agrupar y agregar

`GROUP BY` arma un montón por cliente y la agregación convierte cada montón en una sola fila.

| Cliente | Montos | `COUNT(o.id)` | `SUM` |
|---|---|---|---|
| Ana | 120, 80 | 2 | 200 |
| Beto | 50 | 1 | 50 |
| Caro | 200, 40, 60 | 3 | 300 |
| Dani | (ninguno) | 0 | `NULL` |

```python
ver("""SELECT c.nombre, COUNT(o.id), COUNT(*), SUM(o.monto), COALESCE(SUM(o.monto), 0)
       FROM clientes c LEFT JOIN ordenes o ON o.cliente_id = c.id
       GROUP BY c.id, c.nombre
       ORDER BY c.id""")
```

Mirá la fila de Dani: `COUNT(o.id)` da 0, pero `COUNT(*)` da 1, porque la fila de Dani existe aunque su orden sea `NULL`. `COALESCE` reemplaza el `NULL` de la suma por 0.

### 6. Paso 4: WHERE filtra filas, HAVING filtra grupos

```python
ver("""SELECT c.nombre, SUM(o.monto) AS total
       FROM clientes c JOIN ordenes o ON o.cliente_id = c.id
       WHERE o.monto >= 60            -- antes de agrupar: descarta órdenes chicas
       GROUP BY c.id, c.nombre
       HAVING SUM(o.monto) > 100      -- después de agrupar: descarta clientes
       ORDER BY total DESC
       LIMIT 5""")
```

El resultado es `('Caro', 260)` y `('Ana', 200)`. Caro suma 260 y no 300 porque la orden de 40 se eliminó **antes** de sumar. Beto desaparece en el `WHERE`: su única orden era de 50.

### 7. El orden lógico

![Orden lógico de la consulta con la cantidad de filas que sobrevive en cada etapa](img/orden-logico.svg)

Escribís `SELECT` primero, pero conceptualmente se evalúa casi al final: `FROM`/`JOIN` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` → `ORDER BY` → `LIMIT`. El motor puede optimizar el camino físico, siempre que el resultado sea el que describe este orden.

Por eso `WHERE SUM(o.monto) > 100` falla (en SQLite, con `misuse of aggregate`): cuando corre `WHERE`, todavía no hay grupos que sumar.

### 8. Diagnóstico, uso y puente

- **Faltan filas:** quizá usaste `INNER JOIN` o un `WHERE` demasiado estricto. Contá filas después de cada etapa.
- **Las sumas salen infladas:** el join duplicó filas porque la clave se repite en ambos lados.
- **Un `LEFT JOIN` se comporta como `INNER`:** pusiste en `WHERE` una condición sobre la tabla derecha. Movela al `ON`.
- **Comparar con `= NULL` no devuelve nada:** se escribe `IS NULL`.

SQL conviene cuando los datos ya están en una base o son más grandes que la memoria: filtrás y resumís allá y traés solo el resultado. Para transformaciones muy a medida o gráficos, pandas suele ser más cómodo. En la **clase 044** vas a calcular rankings y acumulados **sin** perder las filas individuales.

### Practicá antes de los ejercicios

1. ¿Cuántas filas devuelve `clientes INNER JOIN ordenes` en el ejemplo?
2. ¿Qué clientes quedan con `HAVING COUNT(*) >= 2` sobre ese join?
3. ¿Cómo listás los clientes sin ninguna orden?
4. ¿Por qué `COUNT(*)` da 1 para Dani en el `LEFT JOIN` agrupado?

**Respuestas**

1. 6, una por orden.
2. Ana (2 órdenes) y Caro (3).
3. Con `LEFT JOIN ordenes o ON o.cliente_id = c.id WHERE o.id IS NULL`.
4. Porque cuenta filas, y el `LEFT JOIN` genera una fila para Dani con las columnas de la orden en `NULL`.

### Ideas para llevarte

- Un join produce una fila por pareja: pensá cuántas filas esperás.
- `WHERE` actúa sobre filas; `HAVING`, sobre grupos.
- `LEFT JOIN` conserva lo que no tiene pareja y lo completa con `NULL`.
- Para entender una consulta, leela en el orden lógico.

## 📖 Definiciones y características

**SQL (Structured Query Language)**
: Lenguaje declarativo para bases de datos relacionales. Describes **qué** quieres (no cómo) y el motor lo ejecuta. Estandarizado pero con dialectos (SQLite, PostgreSQL, MySQL, BigQuery).

**Orden lógico vs escrito**
: **Escribes**: SELECT-FROM-WHERE-GROUP-HAVING-ORDER. **Ejecuta**: FROM-WHERE-GROUP-HAVING-SELECT-ORDER-LIMIT. Por eso `WHERE SUM(...)` falla (aún no agrupado) — usa HAVING.

**JOIN**
: Combina filas de 2+ tablas por una key. Tipos: INNER (intersección), LEFT (todo left + match right), RIGHT (espejo), FULL OUTER (todo unión), CROSS (producto cartesiano).

**GROUP BY + HAVING**
: **GROUP BY**: agrupa filas por valor(es). **HAVING**: filtra los **grupos** después de agregar (no se puede con WHERE).

**Funciones de agregación**
: Operan sobre grupos: `COUNT(*)`, `COUNT(DISTINCT x)`, `SUM`, `AVG`, `MIN`, `MAX`, `STDDEV` (este último no viene en SQLite). Devuelven UN valor por grupo.

**DuckDB**
: Motor SQL embebido (como SQLite) pero **columnar** y optimizado para analytics. Lee CSV/Parquet directo (`FROM 'file.csv'`). Drop-in para queries analíticas, mucho más rápido que SQLite en agregados.

## 📂 Dataset / recursos

SQLite en memoria con 2 tablas sintéticas: `clientes` (10 filas) y `ordenes` (30 filas). Generado en el notebook con `sqlite3` stdlib. Sin descarga.

## 🧪 Ejercicios

**1.** **SELECT básico.** Lista de clientes con país = 'ES'.

**2.** **JOIN.** Cada orden con el nombre del cliente.

**3.** **LEFT JOIN.** Todos los clientes, sumando órdenes (`NULL` si no tienen).

**4.** **GROUP BY + HAVING.** Clientes con más de 3 órdenes y monto total > 200.

**5.** **Orden lógico.** Explica con tus palabras por qué `WHERE total > 100` no funciona si total es `SUM(monto)` — necesitas HAVING.

## 📝 Homework verificable

Notebook con SQLite en memoria: (a) crea 2 tablas y carga datos sintéticos; (b) 5 consultas progresivas (filter, join, group, having, top-N); (c) explica el orden lógico con un ejemplo; (d) mismo ejercicio con `DuckDB` (sustituye `sqlite3.connect(':memory:')`).

**Criterio de aceptación:** Las 5 consultas producen el resultado esperado; DuckDB devuelve igual.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `column "x" must appear in GROUP BY clause or be used in an aggregate function` | Seleccionaste col no agregada ni en GROUP BY (PostgreSQL y DuckDB fallan; SQLite no, y toma el valor de una fila cualquiera del grupo). **Fix**: añade a GROUP BY, o agrega con `MAX(x)`, `MIN(x)` (cuando da igual). |
| `WHERE SUM(monto) > 100` falla | WHERE corre ANTES de GROUP. **Fix**: usa `HAVING SUM(monto) > 100`. |
| INNER JOIN pierde filas que esperaba ver | La key no matchea (NULL, tipos, espacios). **Fix**: LEFT JOIN + `WHERE r.id IS NULL` para diagnóstico. |
| `COUNT(col)` devuelve menos que `COUNT(*)` | `COUNT(col)` ignora NULL en esa columna. **Fix**: si quieres todas las filas, `COUNT(*)`. |
| `SELECT *` después de JOIN trae cols duplicadas con mismo nombre | Ambas tablas tienen `id`. **Fix**: aliasea: `SELECT c.id AS cliente_id, o.id AS orden_id`. |

## ❓ Preguntas frecuentes

**❓ ¿`COUNT(*)` o `COUNT(1)`?**

**Equivalentes** en motores modernos (parser optimiza). `COUNT(*)` es más legible — úsalo.

**❓ ¿Cuándo `DISTINCT`?**

Cuando hay filas duplicadas que no deberían contarse. **Cuidado**: en SELECT con muchas cols puede ser caro. Mejor agrupa con GROUP BY si vas a agregar después.

**❓ ¿`UNION` o `UNION ALL`?**

**`UNION`** quita duplicados (más caro). **`UNION ALL`** mantiene todo (más rápido). Usa ALL si sabes que no hay duplicados (más común).

**❓ ¿SQLite o PostgreSQL para aprender?**

**SQLite** para arrancar (sin servidor, 1 archivo). El SQL es 90% igual. Migras a PostgreSQL cuando necesites: tipos avanzados, concurrencia, escala, JSON nativo.

**❓ ¿Cómo trato fechas en SQL?**

Cada motor su dialecto. SQLite: strings ISO `'2024-01-15'` + `date()`, `strftime()`. PostgreSQL: tipo `DATE`/`TIMESTAMP` nativo. Estándar: `DATE '2024-01-15'` (SQLite no admite ese literal).

## 🔗 Referencias

- Tanimura, *SQL for Data Scientists*, caps. 1-3.
- [SQLite SELECT docs](https://www.sqlite.org/lang_select.html)
- [DuckDB docs](https://duckdb.org/docs/)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-043-sql-fundamental-select-where-join-group-by-having-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-043-sql-fundamental-select-where-join-group-by-having-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 044 — SQL avanzado: CTEs, window functions, subqueries correlacionadas](../044-sql-avanzado-ctes-window-functions-subqueries-correlacionadas/README.md)
