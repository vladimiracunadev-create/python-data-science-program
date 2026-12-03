# Clase 215 — Modelado dimensional: star/snowflake schemas

> Parte: **5 — Ingeniería de Datos** · Fuente: Kimball & Ross *The Data Warehouse Toolkit* (Wiley, 3ª ed.) + Reis & Housley **cap. 8**. ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Diseñar el esquema de un data warehouse usando **modelado dimensional** (Kimball): una **fact table** central + **dimension tables** alrededor (star schema), o dimensiones normalizadas (snowflake schema). Es el modelo que han usado los data warehouses serios desde los 90s y sigue vigente en BigQuery/Snowflake/dbt en 2026.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Identificar **fact tables** (eventos medibles: sale, click, payment) vs **dimension tables** (entidades descriptivas: customer, product, date).
- Diseñar un **star schema** con fact + dimensions desnormalizadas.
- Manejar **slowly changing dimensions** (SCD): Tipo 1 (overwrite), Tipo 2 (history con `valid_from`/`valid_to`), Tipo 3 (current + previous).
- Crear una **date dimension** completa (con feriados, fiscal year, etc.) — la dimensión más reutilizada.
- Diferenciar **OLAP** (modelado dimensional, query analíticas) de **3NF** (modelado normalizado, OLTP).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Star schema: fact + dims | El patrón fundamental. |
| 2 | Snowflake schema: dims normalizadas | Cuándo agregar el normalizado. |
| 3 | Surrogate keys vs natural keys | Por qué usar IDs autoincrement en DW. |
| 4 | Slowly Changing Dimensions (SCD 1/2/3) | Cómo manejar history. |
| 5 | Date dimension | La que casi siempre olvidás generar. |
| 6 | Granularidad de la fact | "Una fila por click" vs "una fila por sesión". |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Hecho (*fact*) | Un suceso medible: una línea de venta. |
| Dimensión | El contexto: quién, qué, cuándo, dónde. |
| Grano | Qué representa exactamente una fila de la fact. |
| Clave subrogada | Identificador propio del warehouse para una fila de dimensión. |
| SCD | Regla para dimensiones que cambian despacio. |

**Recorrido de la lección:** el problema → el grano → la estrella → historia con SCD 2 → dimensión de fecha → star o snowflake.

### 1. El problema

Las tablas de una aplicación están normalizadas para escribir sin inconsistencias. Para preguntar «ingresos por ciudad y mes» hay que unir varias, y si un cliente se muda y se sobrescribe su ficha, la ciudad vieja se pierde.

### 2. La intuición

Un ticket de compra anota cantidades e importes. Las fichas del cliente y del producto describen a los protagonistas. El ticket es el hecho; las fichas, las dimensiones.

![Esquema estrella: una tabla de hechos de ventas con cuatro dimensiones alrededor](img/estrella.svg)

### 3. El mecanismo paso a paso

1. Elegí el proceso: las ventas.
2. Declará el grano: **una fila por línea de pedido**.
3. Elegí las dimensiones que tienen un solo valor en ese grano: fecha, cliente, producto, tienda.
4. Elegí las medidas: cantidad e ingreso.

Ana vive en Lima y compra por 100 el 10 de enero. Se muda a Quito el 1 de marzo y compra por 50 el 15 de marzo. La respuesta histórica es Lima 100 y Quito 50.

Con **SCD tipo 2** hay dos filas para Ana, con distinta clave subrogada y el mismo identificador de negocio:

| cliente_key | cliente_id | ciudad | desde | hasta |
|---|---|---|---|---|
| 1 | ana | Lima | 2026-01-01 | 2026-03-01 |
| 2 | ana | Quito | 2026-03-01 | 9999-12-31 |

El intervalo incluye `desde` y excluye `hasta`, así ningún día cae en dos versiones ni queda sin ninguna.

![Línea de tiempo con las dos versiones del cliente y cada venta asociada a la suya](img/scd2.svg)

### 4. En código

El ejemplo se simplifica: cada pedido tiene una sola línea y solo modelamos la dimensión cliente.

```python
import duckdb

con = duckdb.connect()
con.execute("""
CREATE TABLE dim_cliente (cliente_key INT, cliente_id TEXT, ciudad TEXT,
                          desde DATE, hasta DATE);
INSERT INTO dim_cliente VALUES (1, 'ana', 'Lima', '2026-01-01', '9999-12-31');
-- la mudanza: cerrar la versión vigente y abrir otra
UPDATE dim_cliente SET hasta = DATE '2026-03-01'
 WHERE cliente_id = 'ana' AND hasta = DATE '9999-12-31';
INSERT INTO dim_cliente VALUES (2, 'ana', 'Quito', '2026-03-01', '9999-12-31');

CREATE TABLE pedidos (fecha DATE, cliente_id TEXT, monto INT);
INSERT INTO pedidos VALUES ('2026-01-10', 'ana', 100), ('2026-03-15', 'ana', 50);

-- la fact guarda la clave vigente EN LA FECHA del pedido
CREATE TABLE fact_ventas AS
SELECT p.fecha, d.cliente_key, p.monto
FROM pedidos p JOIN dim_cliente d
  ON p.cliente_id = d.cliente_id AND p.fecha >= d.desde AND p.fecha < d.hasta;
""")
historico = """SELECT d.ciudad, SUM(f.monto) FROM fact_ventas f
               JOIN dim_cliente d USING (cliente_key)
               GROUP BY d.ciudad ORDER BY d.ciudad"""
print(con.execute(historico).fetchall())
```

Devuelve Lima 100 y Quito 50. Mirando solo la ciudad **actual**, como pasaría con **tipo 1** (sobrescribir), todo se muda:

```python
actual = """SELECT d.ciudad, SUM(p.monto) FROM pedidos p
            JOIN dim_cliente d ON p.cliente_id = d.cliente_id
            WHERE d.hasta = DATE '9999-12-31' GROUP BY d.ciudad"""
print(con.execute(actual).fetchall())
```

Devuelve Quito 150. No siempre es un error: responde «cuánto compraron quienes hoy viven en Quito». Es otra pregunta.

¿Y si unís por el identificador de negocio sin condición de vigencia?

```python
mal = """SELECT SUM(p.monto) FROM pedidos p
         JOIN dim_cliente d ON p.cliente_id = d.cliente_id"""
print(con.execute(mal).fetchone())
```

Da **300** en vez de 150: cada pedido coincide con las dos versiones. Después de cargar, comprobá que la fact tenga tantas filas como el origen y la misma suma.

### La dimensión de fecha

```python
dim = con.execute("""
SELECT CAST(strftime(dia, '%Y%m%d') AS INT) AS fecha_key, CAST(dia AS DATE) AS fecha,
       year(dia) AS anio, month(dia) AS mes, isodow(dia) IN (6, 7) AS fin_de_semana
FROM generate_series(DATE '2026-01-01', DATE '2026-12-31', INTERVAL 1 DAY) t(dia)
ORDER BY dia
""").df()
print(len(dim), int(dim.fin_de_semana.sum()), dim.fecha_key.min())
```

El año 2026 tiene 365 filas, de las cuales 104 son sábado o domingo. Feriados y calendario fiscal se agregan como columnas: son reglas de negocio que conviene definir en un solo lugar.

### 5. Star o snowflake

En **star**, `dim_producto` repite el nombre de la categoría en cada producto. En **snowflake**, la categoría pasa a su propia tabla y se agrega un join. La repetición suele costar poco en almacenamiento columnar, y la estrella es más fácil de consultar; normalizá cuando mantener la jerarquía por separado aporte algo concreto.

No todas las medidas se suman igual: el ingreso es **aditivo**; un saldo de cuenta no se suma a través del tiempo; un porcentaje se recalcula desde su numerador y denominador.

### Diagnóstico y cuándo usarlo

1. **Totales inflados:** un join multiplica filas o hay grano mezclado.
2. **La historia cambia al mudarse alguien:** tipo 1 donde hacía falta tipo 2.
3. **Hechos sin dimensión:** llegó la venta antes que el cliente; usá una fila «desconocido» y corregila después.
4. **Vigencias solapadas o con huecos:** detectalas con un test.

El modelo dimensional sirve para analítica consultada por muchas personas. No reemplaza al modelo transaccional de la aplicación, y para una exploración puntual puede ser demasiado.

Con esto cierra la Parte 5; la **clase 216** inicia los sistemas de recomendación, que parten de historiales de interacciones.

### Practicá antes de los ejercicios

1. ¿Cuál es el grano de la fact del ejemplo?
2. ¿Por qué no alcanza `cliente_id` como clave en SCD 2?
3. ¿Qué versión corresponde a una compra del 1 de marzo?
4. ¿Sumarías los saldos diarios de todo un mes?

**Respuestas**

1. Una fila por pedido, que en este ejemplo simplificado tiene una sola línea.
2. Se repite en cada versión del cliente.
3. Quito, porque `desde` es inclusivo y `hasta` exclusivo.
4. No: se toma el saldo final o un promedio, según la pregunta.

### Ideas para llevarte

- Definí el grano antes que las columnas.
- Los hechos miden; las dimensiones describen.
- SCD 2 preserva la historia con vigencias.
- Verificá filas y totales después de cada carga.

## 📖 Definiciones y características

- **Fact table**: tabla con métricas numéricas + foreign keys a dimensions. Ej: `fact_sales(date_key, product_key, customer_key, store_key, qty, revenue)`. Filas chicas, MUCHAS (millones-billones).
- **Dimension table**: descripción de las entidades. Ej: `dim_product(product_key, sku, name, category, brand)`. Filas grandes (muchas columnas), POCAS (miles-millones).
- **Star schema**: 1 fact + N dims, todas conectadas directo a la fact. Cada dim es plana (denormalizada). **El default** — mejor performance, joins simples.
- **Snowflake schema**: las dims están normalizadas (dim_product → dim_category → dim_segment). Ahorra storage en dims gigantes; complica queries.
- **Surrogate key**: ID autoincrement único para la dimensión (`product_key=42`), distinto del natural key del sistema source (`sku="ABC-123"`). Permite SCD Tipo 2 sin colisión.
- **SCD Tipo 1** (overwrite): cambia el valor in-place. **No mantiene historia**. Útil para correcciones tipo "fix typo en nombre".
- **SCD Tipo 2** (history): inserta nueva fila con `valid_from`, `valid_to`, `is_current`. La fact apunta al `product_key` vigente al momento del evento.
- **SCD Tipo 3** (current + previous): columnas `current_value` + `previous_value`. Maneja solo 1 cambio histórico. Raro en práctica.
- **Date dimension**: tabla precalculada con 1 row por día (`date_key`, `year`, `quarter`, `month`, `day_of_week`, `is_weekend`, `is_holiday`, `fiscal_year`, ...). Evita derivar en cada query.
- **Granularidad** (grain): el nivel de detalle de la fact. "1 row per transaction" vs "1 row per day per customer". Definir el grain ES la decisión de diseño más importante.

## 📂 Dataset / recursos

- **Caso ejemplo**: e-commerce con tablas operacionales `orders`, `order_items`, `products`, `customers`. Transformar a star schema.
- Librerías: DuckDB/SQL puro (las tablas son SQL, no Python).

## 🧪 Ejercicios

1. **Identificar grain**: dado un dataset de pedidos de e-commerce, decidí el grain de tu fact. ¿"1 row per order"? ¿"1 row per order line"? Elegí, justificá.
2. **Date dimension**: SQL que genera `dim_date` con 5 años de días, columnas `year`, `quarter`, `month`, `day_of_week_iso`, `is_weekend`, `is_holiday_us`, `fiscal_year`. (`generate_series` de Postgres/DuckDB).
3. **Star schema**: del e-commerce, diseñá `fact_sales(date_key, product_key, customer_key, store_key, qty, revenue, discount)`, `dim_product`, `dim_customer`, `dim_store`, `dim_date`. SQL completo.
4. **SCD Tipo 2 en dim_customer**: cliente cambia de ciudad. Tu pipeline detecta el cambio → `UPDATE` la fila vigente con `valid_to=NOW(), is_current=FALSE` → `INSERT` nueva fila con `valid_from=NOW(), is_current=TRUE`. Toda venta del cliente queda asociada a su ciudad **al momento de la compra**.
5. **Query típica**: "Revenue por brand × month × is_weekend" — escribíla con JOINs entre fact + dims + dim_date. Comparala con la equivalente en tablas no-modeladas (más JOINs, más subqueries).

## 📝 Homework verificable

Repo con:

1. SQL completo para crear: `dim_date`, `dim_customer` (SCD 2), `dim_product`, `dim_store`, `fact_sales`.
2. Script de carga: lee tablas operacionales (Postgres/CSV) → transforma → carga al DW (DuckDB local).
3. Demonstración de SCD 2: un cliente que cambia de ciudad; venta antes y después del cambio quedan correctamente asociadas a la ciudad de ese momento.
4. 5 queries analíticas representativas: revenue por segment × quarter, top 10 products, cohort retention, etc.
5. README explicando: grain elegido, decisiones de denormalización, qué dim usaría snowflake (si alguna).

**Criterio de aceptación**: las 5 queries corren limpio; SCD 2 está correctamente implementada (verificable con un test que valida revenue agregado por ciudad-en-momento).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Star schema con grain mixto (algunas filas por order, otras por order_line) | Confusión sobre el grain. **Fix**: definir UNA granularidad, documentarla, agregar todo a ese nivel. Si necesitás dos: dos fact tables. |
| Customer cambia de ciudad y todas las ventas históricas "viajan" con él | Usaste SCD Tipo 1. **Fix**: SCD Tipo 2 con surrogate keys distintas para cada versión. |
| Date queries lentas: `WHERE EXTRACT(month FROM date) = 1` | Index no se usa con función. **Fix**: usar `dim_date` con columnas precalculadas (`month_num`). |
| Fact table tiene 200 columnas | Estás metiendo dimensiones como columnas. **Fix**: extraer a dim tables, dejar solo métricas + FKs. |
| Snowflake schema con 10 niveles de jerarquía | Over-engineering. **Fix**: empezar con star (planar). Snowflake solo cuando una dim mide GBs y la repetición duele. |
| dbt jobs explotan: full refresh diario de fact con billones de filas | Falta incremental loading. **Fix**: dbt incremental models con `unique_key` + `merge` strategy. |

## ❓ Preguntas frecuentes

**❓ ¿Modelado dimensional sigue vigente con BigQuery/Snowflake?**

Sí. Aunque el compute moderno es elástico, queries siguen siendo más rápidas y baratas con star schema. dbt promueve el patrón. La diferencia con los 90s: no necesitás crear índices manualmente (los DW modernos lo manejan).

**❓ ¿Star o snowflake?**

Star por default. Snowflake solo si tu dim tiene jerarquía profunda + millones de rows + repetición de strings que duele en storage. Para dim_product con `category` repetido 10K veces: snowflake (sacar `dim_category`). Para `customer.country` repetido 1M veces: dejar en star (no vale la pena el JOIN extra).

**❓ ¿Qué grain elijo?**

El **más fino posible** que tenga sentido. "1 row per transaction line" mejor que "1 row per order" — siempre podés agregar al sumar, no podés desagregar después. Excepción: si la fact crece en TBs por día, agregar a `daily_sales_by_product` puede ser necesario.

**❓ ¿`dim_date` o calcular en query?**

`dim_date` siempre. Razones: (1) feriados, fiscal year, business days requieren lookup, no aritmética. (2) Performance: JOIN a `dim_date` es más rápido que `EXTRACT/CASE`. (3) Consistencia: un único lugar define "qué es weekend".

**❓ ¿Data Vault, OBT (One Big Table), Activity Schema, Anchor model — y modelos alternativos?**

- **Data Vault**: para enterprise con many sources, schema cambiando seguido. Más complejo.
- **OBT**: una tabla con todo desnormalizado (extremo de star). Bueno para una sola dashboard; explota con más casos.
- **Activity Schema**: 1 fact universal de "actividades" + 1 dim por entidad. Patrón moderno (Narrator).
- **Anchor model**: 6NF extremo, raro fuera de academia.

Para 90% de los casos: star schema sigue ganando.

**❓ ¿dbt es necesario?**

No estrictamente, pero es el estándar. dbt convierte SQL transforms en código (versionado, testeado, lineage). Si vas a hacer >5 modelos: usá dbt.

## 🔗 Referencias

- Kimball, R. & Ross, M. *The Data Warehouse Toolkit* (Wiley, 3ª ed., 2013) — la biblia del modelado dimensional.
- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 8**.
- [dbt docs](https://docs.getdbt.com/) — el ecosistema moderno.
- [The Open Source Data Stack Conference](https://www.coalesce.io/) — talks de Kimball moderno con DuckDB/dbt.
- [`dim_date` SQL generator](https://github.com/calogica/dbt-date) — dbt package listo para usar.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-215-modelado-dimensional-star-snowflake-schemas-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-215-modelado-dimensional-star-snowflake-schemas-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 216 — Filtrado colaborativo: user-based e item-based](../../parte-6-sistemas-de-recomendacion/216-filtrado-colaborativo-user-based-e-item-based/README.md)

> 🎉 **Fin de la Parte 5 — Ingeniería de Datos**. Tenés el stack completo para mover/procesar/almacenar datos a escala: orquestación (208-209), procesamiento (210-211), warehouses (212), streaming (213), formatos (214), modelado (215). Parte 6 cierra con recommender systems.
