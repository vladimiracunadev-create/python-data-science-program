# Parte 5 — Ingeniería de Datos

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏮️ Parte anterior](../parte-4-mlops/README.md) · [⏭️ Parte siguiente](../parte-6-sistemas-de-recomendacion/README.md)

**8 clases** · ~3 semanas · ✅ **completada (junio 2026)**

**Fuente principal:** Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) + Kimball & Ross *The Data Warehouse Toolkit* (Wiley, 3ª ed.) + docs oficiales del stack moderno.

---

## 🎯 ¿De qué trata esta parte?

La parte que enseña a **mover y transformar datos a escala**, más allá de lo que pandas aguanta. Cubre orquestación (Airflow, Prefect, Dagster), procesamiento distribuido (PySpark, Polars), almacenamiento analítico (BigQuery, Snowflake, DuckDB), streaming (Kafka, Kinesis), formatos columnares (Parquet, Avro) y modelado dimensional (star/snowflake schemas).

Es la parte donde el data scientist deja de pedirle datos al equipo de data engineering y empieza a moverlos él mismo cuando es necesario. No reemplaza a un data engineer senior, pero sí cubre el 80 % de los casos donde el bottleneck era "esto no cabe en memoria" o "este pipeline corre 8 horas y falla a la mitad".

## 🧩 Problemas que resuelve

- Orquestar un pipeline de N pasos con dependencias, retries y observabilidad.
- Procesar datasets de TBs con PySpark o de GBs con Polars sin cargarlos en RAM.
- Consultar un data warehouse moderno (BigQuery, Snowflake, DuckDB local) desde Python.
- Consumir un stream de eventos en tiempo real (Kafka / Kinesis).
- Elegir el formato de almacenamiento correcto (Parquet vs Avro vs CSV) según el patrón de lectura.
- Diseñar un modelo dimensional (star schema) para BI y para features de ML.

## 🎓 Resultados de aprendizaje

Al finalizar esta parte, el estudiante podrá:

- Convertir un script `pandas` que tomaba horas en un pipeline Airflow/Prefect con Polars o PySpark.
- Migrar un workflow desde CSV a Parquet y medir la mejora en tiempo y espacio.
- Diseñar un star schema para un caso de negocio dado.

## 🧭 Antes de empezar

**¿Qué es esto, en una frase?** Ingeniería de datos es construir el camino que lleva los datos desde donde nacen hasta donde se usan, de forma repetible.

Pensá en las ventas de una cadena de tiendas. Cada caja genera registros; alguien necesita cada mañana un informe, y un modelo necesita el historial. Copiar archivos a mano funciona un día. Después hay que programar, reintentar, ordenar y guardar de manera que consultar no sea lento ni caro.

**Vocabulario mínimo**

| Término | Significado | En el ejemplo |
|---|---|---|
| Pipeline | Cadena de pasos sobre los datos | Extraer, limpiar y cargar ventas |
| ETL / ELT | Transformar antes o después de cargar | Dónde se limpian las ventas |
| Orquestador | Programa y vigila los pasos | Reintenta la carga nocturna |
| Batch / streaming | Por lotes o evento por evento | Cierre diario frente a cada venta |
| Data warehouse | Base preparada para análisis | Historial de todas las tiendas |
| Partición | Trozo de los datos que se lee o procesa aparte | Ventas de un día |
| Esquema | Columnas, tipos y relaciones | Qué es una venta |

**Qué conviene traer:** Python, pandas y SQL ([Parte 0](../parte-0-prerrequisitos/README.md)).

### El viaje de un dato

![Ciclo: origen, ingesta, almacenamiento, transformación y consumo](img/ciclo.svg)

El orden de almacenar y transformar cambia según se trabaje con ETL o ELT. En ambos casos conviene que repetir un paso no duplique datos.

### Qué herramienta mirar primero

![Mapa para elegir entre orquestadores, Polars, DuckDB, PySpark, streaming y formatos](img/mapa-herramientas.svg)

No hace falta un clúster por defecto: probá primero lo más simple que soporte tu volumen.

## 🗺️ Recorrido clase por clase

![Los cuatro bloques de la Parte 5 y sus clases](img/recorrido.svg)

En cada clase se indica **qué pregunta responde**.

### Bloque 1 · Orquestar

| Clase | Qué vas a entender |
|---|---|
| [**208** Airflow](208-pipelines-etl-elt-con-airflow/README.md) | ¿Cómo ejecuto pasos en orden y a horario? DAGs, dependencias, reintentos, backfill, y ETL frente a ELT. |
| [**209** Prefect y Dagster](209-pipelines-con-prefect-o-dagster/README.md) | ¿Hay otras formas de hacerlo? Flujos en Python frente a un enfoque centrado en los datos que se producen. |

### Bloque 2 · Procesar más volumen

| Clase | Qué vas a entender |
|---|---|
| [**210** PySpark](210-pyspark-para-datasets-grandes/README.md) | ¿Y si no cabe en una máquina? Procesamiento distribuido, particiones y por qué mover datos entre nodos cuesta. |
| [**211** Polars](211-polars-como-alternativa-moderna/README.md) | ¿Puedo aprovechar mejor una sola máquina? Consultas diferidas, en paralelo y por partes. |

### Bloque 3 · Almacenar y transmitir

| Clase | Qué vas a entender |
|---|---|
| [**212** Data warehouses](212-data-warehouses-bigquery-snowflake-duckdb/README.md) | ¿Dónde consulto el historial? BigQuery, Snowflake y DuckDB, y cómo cuidar el costo. |
| [**213** Kafka y Kinesis](213-streaming-intro-kafka-kinesis/README.md) | ¿Qué hago con datos que no paran de llegar? Productores, consumidores, orden y garantías de entrega. |

### Bloque 4 · Formatos y modelado

| Clase | Qué vas a entender |
|---|---|
| [**214** Parquet y Avro](214-formatos-columnares-parquet-avro/README.md) | ¿En qué formato guardo? Por columnas para analizar, por filas para transmitir registros; y cómo cambiar el esquema. |
| [**215** Modelado dimensional](215-modelado-dimensional-star-snowflake-schemas/README.md) | ¿Cómo organizo las tablas para preguntar fácil? Hechos, dimensiones, granularidad e historial de cambios. |

### Cómo saber que podés avanzar

- Dibujás un pipeline y decís qué ocurre si un paso falla o se ejecuta dos veces.
- Justificás elegir pandas, Polars o PySpark según el volumen y los recursos.
- Distinguís cuándo basta un proceso por lotes y cuándo hace falta streaming.
- Definís qué representa una fila de tu tabla de hechos antes de crear columnas.

## 📚 Índice de clases (8)

- [208 — Pipelines ETL/ELT con Airflow](208-pipelines-etl-elt-con-airflow/README.md)
- [209 — Pipelines con Prefect o Dagster](209-pipelines-con-prefect-o-dagster/README.md)
- [210 — PySpark para datasets grandes](210-pyspark-para-datasets-grandes/README.md)
- [211 — Polars como alternativa moderna](211-polars-como-alternativa-moderna/README.md)
- [212 — Data warehouses: BigQuery, Snowflake, DuckDB](212-data-warehouses-bigquery-snowflake-duckdb/README.md)
- [213 — Streaming intro: Kafka, Kinesis](213-streaming-intro-kafka-kinesis/README.md)
- [214 — Formatos columnares: Parquet, Avro](214-formatos-columnares-parquet-avro/README.md)
- [215 — Modelado dimensional (star/snowflake schemas)](215-modelado-dimensional-star-snowflake-schemas/README.md)

## 📥 Material descargable — parte completa

Materiales consolidados con TODAS las clases de esta parte (útiles para revisar offline o imprimir el bloque entero):

- 📄 [Guía PDF — parte completa](../../docs/pdfs/parts/parte-5-ingenieria-de-datos-completa.pdf) — todas las clases concatenadas con headings demoteados.
- 🎞️ [Presentación PPTX — parte completa](../../docs/presentaciones/parts/parte-5-ingenieria-de-datos-completa.pptx) — portada + TOC + slides de cada clase.

---

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏮️ Parte anterior](../parte-4-mlops/README.md) · [⏭️ Parte siguiente](../parte-6-sistemas-de-recomendacion/README.md)
