# Clase 044 — SQL avanzado: CTEs, window functions, subqueries correlacionadas

> Parte: **0 — Prerrequisitos** · Fuente: Tanimura, *SQL for Data Scientists* caps. 4-5 · PostgreSQL docs (window functions).
> ⏱️ Duración estimada: **120 min**.
> 🎚️ **Nivel:** Básico-Intermedio

---

## 🎯 Objetivo

Que el alumno escriba SQL legible y potente: **CTEs** (`WITH`) para descomponer queries complejas, **window functions** (`OVER`) para rankings/totales corridos/lag/lead sin perder filas, y **subqueries correlacionadas** cuando aportan.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Escribir CTEs** con `WITH name AS (...)` para mejorar legibilidad.
2. **Encadenar múltiples CTEs**: `WITH a AS (...), b AS (...) SELECT ...`.
3. **Aplicar window functions**: `ROW_NUMBER()`, `RANK()`, `LAG()`, `LEAD()`, `SUM() OVER (PARTITION BY ... ORDER BY ...)`.
4. **Calcular ranking** por grupo con `ROW_NUMBER() OVER (PARTITION BY ...)`.
5. **Diferenciar** subquery (independiente) vs correlacionada (depende de la outer).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | CTEs: `WITH name AS (...)` | Descomponer queries largas. |
| 2 | Múltiples CTEs encadenadas | Pipeline legible. |
| 3 | Recursive CTEs | Jerarquías, grafos. |
| 4 | Window functions: `OVER (PARTITION BY ... ORDER BY ...)` | Agregar sin colapsar filas. |
| 5 | `ROW_NUMBER`, `RANK`, `DENSE_RANK` | Diferencias sutiles. |
| 6 | `LAG`, `LEAD`: comparar con fila anterior/siguiente | Series temporales. |
| 7 | Subqueries correlacionadas | Cuando la subquery depende de la outer. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Subquery | Una consulta escrita dentro de otra. |
| CTE | Una subquery con nombre, declarada antes con `WITH`. |
| Ventana | El conjunto de filas que una función puede mirar desde la fila actual. |
| `OVER` | La palabra que convierte una función en función de ventana. |
| Partición | Grupo independiente dentro de la ventana, por ejemplo cada cliente. |
| Correlacionada | Subquery que usa columnas de la consulta de afuera. |

**Recorrido de la lección:** el problema → CTE → ventanas → acumulado y fila anterior → rankings → subquery correlacionada → recursión → diagnóstico → práctica.

### 1. El problema y la intuición

`GROUP BY` responde "cuánto gastó cada cliente", pero borra las órdenes individuales. Muchas preguntas necesitan las dos cosas a la vez: cada orden **y** el acumulado de su cliente.

Pensá en el resumen de tu cuenta bancaria: cada movimiento sigue visible y al lado aparece el saldo. Eso es una función de ventana: calcula mirando varias filas, pero no las junta.

### 2. Los datos

Seguimos con las 6 órdenes de la clase 043, ahora con fecha.

```python
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript("""
CREATE TABLE ordenes (id INTEGER PRIMARY KEY, cliente TEXT, fecha TEXT, monto INTEGER);
INSERT INTO ordenes VALUES
 (1,'Ana','2024-01-05',120), (2,'Ana','2024-01-15',80), (3,'Beto','2024-01-08',50),
 (4,'Caro','2024-01-03',200), (5,'Caro','2024-01-10',40), (6,'Caro','2024-01-20',60);
""")

def ver(sql):
    for fila in con.execute(sql):
        print(fila)
```

Las fechas se guardan como texto `AAAA-MM-DD`: así el orden alfabético coincide con el cronológico.

### 3. Paso 1: ponerle nombre a un resultado intermedio

Queremos los clientes que gastaron más que el promedio de los clientes. Primero se calcula el total de cada uno; después se compara.

```python
ver("""
WITH totales AS (                      -- paso 1: un total por cliente
    SELECT cliente, SUM(monto) AS total FROM ordenes GROUP BY cliente
),
promedio AS (                          -- paso 2: usa el paso anterior
    SELECT AVG(total) AS media FROM totales
)
SELECT cliente, total
FROM totales CROSS JOIN promedio       -- pega la media a cada fila
WHERE total > media
ORDER BY total DESC
""")
```

Los totales son 200, 50 y 300; su promedio es 183.33. Salen Caro y Ana. Una CTE no guarda nada en la base: existe solo mientras corre esa consulta. Sirve para leer de arriba hacia abajo en vez de adentro hacia afuera.

### 4. Paso 2: la ventana

![Total acumulado por cliente: cada orden suma su monto y las anteriores de la misma partición](img/ventana.svg)

La cláusula `OVER` responde dos preguntas:

- `PARTITION BY cliente`: ¿qué filas forman mi grupo?
- `ORDER BY fecha`: ¿en qué orden las recorro?

Para Caro, a mano: 200, después 200 + 40 = 240 y después 240 + 60 = 300. Al cambiar de cliente, el acumulado vuelve a empezar.

```python
ver("""
SELECT cliente, fecha, monto,
       SUM(monto) OVER (PARTITION BY cliente ORDER BY fecha) AS acumulado,
       monto - LAG(monto) OVER (PARTITION BY cliente ORDER BY fecha) AS cambio
FROM ordenes
ORDER BY cliente, fecha
""")
```

Siguen siendo 6 filas. `LAG` trae el monto de la fila anterior: en la segunda orden de Caro el cambio es 40 − 200 = −160. En la primera orden de cada cliente no hay anterior, así que el resultado es `None`. `LEAD` hace lo mismo mirando hacia adelante.

Un detalle que sorprende: con `ORDER BY` y sin indicar el marco, las filas **empatadas** en la columna de orden entran juntas en el acumulado. Si dos órdenes comparten fecha y querés sumarlas de a una, desempatá con `ORDER BY fecha, id`.

### 5. Paso 3: tres formas de numerar

![ROW_NUMBER, RANK y DENSE_RANK sobre cuatro valores con un empate](img/rankings.svg)

```python
ver("""
WITH v(x) AS (VALUES (10), (20), (20), (30))
SELECT x,
       ROW_NUMBER() OVER (ORDER BY x),
       RANK()       OVER (ORDER BY x),
       DENSE_RANK() OVER (ORDER BY x)
FROM v
""")
```

El patrón más útil es "la orden más grande de cada cliente":

```python
ver("""
WITH numeradas AS (
    SELECT cliente, monto,
           ROW_NUMBER() OVER (PARTITION BY cliente ORDER BY monto DESC, id) AS puesto
    FROM ordenes
)
SELECT cliente, monto FROM numeradas WHERE puesto = 1 ORDER BY cliente
""")
```

La CTE es necesaria porque las ventanas se calculan después de `WHERE`: no podés filtrar por `puesto` en el mismo nivel.

### 6. Paso 4: subquery correlacionada

"¿Qué órdenes superan el promedio de **su propio** cliente?"

```python
ver("""
SELECT o.cliente, o.monto
FROM ordenes AS o
WHERE o.monto > (SELECT AVG(i.monto) FROM ordenes AS i
                 WHERE i.cliente = o.cliente)    -- mira la fila de afuera
ORDER BY o.cliente
""")
```

Salen la orden de 120 de Ana (promedio 100) y la de 200 de Caro (promedio 100). Conceptualmente, la consulta interna se repite para cada fila externa; el motor puede optimizarlo. La alternativa es `AVG(monto) OVER (PARTITION BY cliente)` dentro de una CTE.

### 7. Paso 5: CTE recursiva

Una CTE recursiva tiene un punto de partida, una regla para generar la fila siguiente y una condición para frenar.

```python
ver("""
WITH RECURSIVE dias(d) AS (
    SELECT '2024-01-01'                                  -- caso base
    UNION ALL
    SELECT date(d, '+1 day') FROM dias WHERE d < '2024-01-05'   -- paso y freno
)
SELECT d FROM dias
""")
```

Imprime del 1 al 5 de enero. Sirve para rellenar días sin ventas antes de graficar una serie. La función `date(..., '+1 day')` es propia de SQLite; otros motores suman fechas de otra manera.

### 8. Diagnóstico, uso y puente

- **El acumulado mezcla clientes:** falta `PARTITION BY`.
- **El "top 1" cambia entre ejecuciones:** hay empates; agregá una columna de desempate.
- **La recursión no termina:** la condición de freno nunca se vuelve falsa.
- **La consulta es lenta:** revisá si una correlacionada puede escribirse con una ventana.

Usá ventanas cuando necesitás conservar el detalle; si solo querés un resumen, `GROUP BY` es más simple. En la **clase 045** vas a enviar consultas desde Python de forma segura.

### Practicá antes de los ejercicios

1. ¿Cuántas filas devuelve `SUM(monto) OVER ()` sobre las 6 órdenes?
2. ¿Cuál es el acumulado de Ana en su segunda orden?
3. Con empate en el primer puesto, ¿qué función devuelve las dos filas al filtrar `= 1`?
4. ¿Por qué no podés escribir `WHERE ROW_NUMBER() OVER (...) = 1`?

**Respuestas**

1. 6; cada una muestra el total general, 550.
2. 120 + 80 = 200.
3. `RANK` o `DENSE_RANK`; `ROW_NUMBER` devuelve una sola.
4. Porque `WHERE` se evalúa antes que las ventanas.

### Ideas para llevarte

- `GROUP BY` reduce filas; `OVER` las conserva.
- `PARTITION BY` separa y `ORDER BY` ordena el recorrido.
- Una CTE convierte una consulta anidada en pasos con nombre.
- Pensá siempre qué debe pasar con los empates.

## 📖 Definiciones y características

**CTE (Common Table Expression)**
: Vista temporal dentro de una query con `WITH nombre AS (...)`. Descompone queries complejas en pasos legibles. Puedes encadenar múltiples: `WITH a AS (...), b AS (...) SELECT ...`.

**Recursive CTE**
: CTE que se referencia a sí misma. Útil para jerarquías (árbol organizacional), grafos, generar series (calendario diario). Sintaxis: `WITH RECURSIVE t AS (caso_base UNION ALL caso_recursivo)`.

**Window function**
: Agregación que **no colapsa filas** — añade el resultado por fila. Sintaxis: `FUNC() OVER (PARTITION BY col ORDER BY col2)`. Ejemplos: `ROW_NUMBER`, `RANK`, `LAG`, `LEAD`, `SUM() OVER (...)`.

**`PARTITION BY` vs `GROUP BY`**
: **PARTITION BY** (en window): subgrupos para la función, pero mantiene cada fila. **GROUP BY**: reduce a una fila por grupo.

**`LAG` / `LEAD`**
: Acceden a la fila anterior/siguiente dentro de la partition. `LAG(monto, 1) OVER (PARTITION BY cliente ORDER BY fecha)`. Útil para diffs, growth rates.

**Subquery correlacionada**
: Subquery que **depende** de la outer query (referencia sus columnas). Conceptualmente se ejecuta una vez por cada fila de la outer (el motor puede optimizarlo). Suele ser más lenta que un JOIN equivalente.

## 📂 Dataset / recursos

SQLite con `ordenes` (cliente_id, fecha, monto) de la clase 043 — extendido. Sin descarga.

## 🧪 Ejercicios

**1.** **CTE básica.** Reescribe una query con subquery anidada usando `WITH`.

**2.** **ROW_NUMBER por grupo.** Top-1 orden por cliente (mayor monto).

**3.** **Total corrido.** `SUM(monto) OVER (PARTITION BY cliente_id ORDER BY fecha)` — total acumulado por cliente.

**4.** **LAG.** Por cliente, diferencia entre el monto actual y el anterior.

**5.** **Recursive CTE.** Genera serie de fechas día a día desde 2024-01-01 a 2024-01-31.

## 📝 Homework verificable

Notebook: (a) 3 versiones de la misma query (anidada → CTE → CTEs múltiples) comparando legibilidad; (b) top-3 órdenes por cliente con `ROW_NUMBER`; (c) total corrido y delta vs orden anterior; (d) recursive CTE para calendario diario.

**Criterio de aceptación:** Las 3 versiones devuelven exactamente el mismo resultado. Window functions sin error.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `syntax error at or near "OVER"` | Motor sin soporte de window functions (SQLite <3.25, MySQL <8). **Fix**: actualiza motor o reescribe con subqueries / self-join. |
| `misuse of window function row_number()` | Olvidaste `OVER (...)`. Sin él, no es window function. **Fix**: `ROW_NUMBER() OVER (ORDER BY col)`. |
| CTE recursiva nunca termina | Caso base falta o caso recursivo no converge. **Fix**: añade `LIMIT N` para debug, asegura que cada iteración acerca al caso base. |
| `LAG(x) OVER (ORDER BY fecha)` da NULL en la primera fila | Comportamiento esperado — no hay fila anterior. **Fix**: `LAG(x, 1, 0)` para default 0, o filtra con `WHERE row > 1`. |
| CTE da mismo resultado pero más lento que subquery | Algunos motores no inlineaban CTEs (PostgreSQL <12). **Fix**: actualiza, o reescribe como subquery temporalmente. |

## ❓ Preguntas frecuentes

**❓ ¿CTE o subquery?**

**CTE** si el lector necesita entender qué hace cada paso (legibilidad). **Subquery** si es trivial y de un solo uso. Para queries >10 líneas, CTE casi siempre gana.

**❓ ¿`ROW_NUMBER`, `RANK` o `DENSE_RANK`?**

Para valores `[10, 20, 20, 30]`: **ROW_NUMBER** `[1,2,3,4]` (siempre único). **RANK** `[1,2,2,4]` (huecos). **DENSE_RANK** `[1,2,2,3]` (sin huecos). Elige según semántica.

**❓ ¿Window function es lo mismo que groupby+merge en pandas?**

Conceptualmente sí — `g.transform(...)` en pandas hace lo equivalente. Window functions son la versión SQL más eficiente.

**❓ ¿Cuándo subquery correlacionada vs JOIN?**

Casi siempre **JOIN o window function** es más rápido. Correlacionada solo cuando no tiene equivalente JOIN (raro) o el optimizador del motor la maneja bien (motores modernos).

**❓ ¿Top-N por grupo?**

**Patrón estándar**: `WITH ranked AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY grupo ORDER BY metric DESC) rn FROM tabla) SELECT * FROM ranked WHERE rn <= N`.

## 🔗 Referencias

- Tanimura, *SQL for Data Scientists*, caps. 4-5.
- [PostgreSQL window functions tutorial](https://www.postgresql.org/docs/current/tutorial-window.html)
- [Modern SQL — CTEs](https://modern-sql.com/feature/with)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-044-sql-avanzado-ctes-window-functions-subqueries-correlacionadas-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-044-sql-avanzado-ctes-window-functions-subqueries-correlacionadas-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 045 — SQL desde Python: sqlite3, SQLAlchemy, DuckDB](../045-sql-desde-python-sqlite3-sqlalchemy-duckdb/README.md)
