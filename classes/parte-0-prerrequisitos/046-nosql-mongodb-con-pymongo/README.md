# Clase 046 — NoSQL: MongoDB con pymongo

> Parte: **0 — Prerrequisitos** · Fuente: MongoDB docs · pymongo docs · *MongoDB: The Definitive Guide* (Bradshaw et al.) cap. 1.
> ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno entienda el modelo NoSQL documento (collections de JSON-like), cuándo conviene sobre SQL, y use `pymongo` para CRUD básico + queries con operadores típicos. Sin pretender competir con un curso entero de MongoDB.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Diferenciar** modelo relacional (tablas + filas) vs documento (collections + docs JSON).
2. **Reconocer** cuándo NoSQL aporta (schema flexible, datos jerárquicos, escala horizontal).
3. **Conectar con pymongo**, hacer insert/find/update/delete.
4. **Filtrar** con operadores: `$gt`, `$lt`, `$in`, `$regex`, `$and`, `$or`.
5. **Hacer agregaciones** con el pipeline (`$match`, `$group`, `$sort`).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | SQL vs NoSQL — cuándo cada uno | No "NoSQL es mejor" — distinto. |
| 2 | Modelo documento: collections + docs JSON | Schema flexible. |
| 3 | pymongo: connect, insert_one, find, update_one | CRUD básico. |
| 4 | Operadores de query: $gt/$lt/$in/$regex | Equivalentes a WHERE. |
| 5 | Aggregation pipeline | $match/$group/$sort — análogo a SQL. |
| 6 | Cuándo NO usar Mongo | Cuando relacional es claramente mejor. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Documento | Un registro con forma de diccionario, que puede anidar listas y diccionarios. |
| Colección | Un grupo de documentos, parecido a una tabla sin columnas fijas. |
| `_id` | Identificador único que cada documento tiene; si no lo das, se genera. |
| Filtro | Diccionario que describe qué documentos buscás. |
| Operador | Clave que empieza con `$`, como `$gt` (mayor que). |
| Pipeline | Lista de etapas: la salida de una es la entrada de la siguiente. |

**Recorrido de la lección:** el problema → el modelo documento → insertar y buscar → actualizar → arrays → agregar → diagnóstico → práctica.

### 1. El problema y la intuición

Un catálogo de tienda tiene libros (con autor y páginas) y monitores (con pulgadas y puertos). En una tabla única habría muchas columnas vacías.

Pensá en un fichero de carpetas. Cada carpeta guarda **todo** lo de un producto, y no todas contienen los mismos papeles. Una tabla, en cambio, es un formulario igual para todos.

![El mismo producto como dos tablas relacionadas y como un documento anidado](img/tabla-vs-documento.svg)

La contracara: que la base no exija un esquema no significa que tus datos no tengan uno. Si un documento guarda `precio` como texto, vas a tener que descubrirlo y arreglarlo vos.

### 2. Practicar sin servidor

`mongomock` imita en memoria una parte de `pymongo`. Es útil para aprender, pero no reproduce todo el comportamiento de un servidor real.

```python
import mongomock

cliente = mongomock.MongoClient()          # no abre ninguna conexión
productos = cliente["tienda"]["productos"] # base y colección

productos.insert_many([
    {"nombre": "Python", "cat": "libros", "precio": 30, "stock": 5,
     "reviews": [{"user": "ana", "rating": 5}, {"user": "beto", "rating": 2}]},
    {"nombre": "SQL", "cat": "libros", "precio": 50, "stock": 0,
     "reviews": [{"user": "caro", "rating": 4}]},
    {"nombre": "Monitor", "cat": "hardware", "precio": 200, "stock": 3, "pulgadas": 27},
    {"nombre": "Mouse", "cat": "hardware", "precio": 20, "stock": 10},
])
print(productos.count_documents({}))       # 4
```

Con un servidor real cambia la creación del cliente:

```text
from pymongo import MongoClient
cliente = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=3000)
```

### 3. Buscar: el filtro es un diccionario

```python
filtro = {"cat": "libros", "precio": {"$gt": 40}}   # las dos condiciones (AND)
for doc in productos.find(filtro, {"_id": 0, "nombre": 1, "precio": 1}):
    print(doc)
```

Sale solo `SQL`. El segundo diccionario, la **proyección**, elige qué campos devolver. Equivale a `SELECT nombre, precio ... WHERE cat = 'libros' AND precio > 40`.

Otros operadores: `$lt` (menor), `$in` (está en una lista), `$or` (alguna condición) y `$exists` (el campo está o no).

### 4. Actualizar sin pisar

```python
resultado = productos.update_one(
    {"nombre": "SQL"},                                 # cuál
    {"$inc": {"stock": 10}, "$set": {"precio": 45}},   # qué cambia
)
print(resultado.matched_count, resultado.modified_count)   # 1 1
print(productos.find_one({"nombre": "SQL"}, {"_id": 0, "precio": 1, "stock": 1}))

try:
    productos.update_one({"nombre": "SQL"}, {"precio": 99})   # sin operador
except ValueError as error:
    print(error)
```

`$set` asigna y `$inc` suma. Si olvidás el operador, la llamada falla: para reemplazar un documento completo existe `replace_one`. `matched_count` dice cuántos coincidieron; revisalo, porque un filtro sin coincidencias no genera error.

### 5. Condiciones dentro de un array

Queremos productos con una reseña de `ana` **y** puntaje menor que 3.

```python
suelto = {"reviews.user": "ana", "reviews.rating": {"$lt": 3}}
junto = {"reviews": {"$elemMatch": {"user": "ana", "rating": {"$lt": 3}}}}

print(productos.count_documents(suelto))   # 1
print(productos.count_documents(junto))    # 0
```

La primera forma permite que cada condición la cumpla **una reseña distinta**: ana puso 5 y beto puso 2. `$elemMatch` exige que el mismo elemento cumpla todo.

### 6. Agregar con un pipeline

![Etapas match, group y sort con los documentos que entran y salen de cada una](img/pipeline.svg)

A mano: tras la actualización, los cuatro productos tienen stock: Python (30), SQL (45), Monitor (200) y Mouse (20). Los promedios son: libros (30 + 45) / 2 = 37.5 y hardware (200 + 20) / 2 = 110.

```python
etapas = [
    {"$match": {"stock": {"$gt": 0}}},                        # filtrar
    {"$group": {"_id": "$cat", "promedio": {"$avg": "$precio"},
                "cantidad": {"$sum": 1}}},                    # agrupar
    {"$sort": {"promedio": -1}},                              # -1: de mayor a menor
]
for fila in productos.aggregate(etapas):
    print(fila)
```

Dentro de `$group`, `_id` es la clave del grupo y `"$cat"` significa "el valor del campo `cat`". `{"$sum": 1}` cuenta documentos.

Para pasar el resultado a pandas alcanza con `pd.DataFrame(list(...))`. Con documentos anidados, `pd.json_normalize` convierte los subcampos en columnas.

### 7. Diagnóstico, uso y puente

- **No encuentra nada:** revisá mayúsculas, nombre del campo y tipo; `"30"` no es `30`.
- **Se borran demasiados:** probá el filtro con `find` antes de usar `delete_many`.
- **Un documento crece sin límite:** no metas en un array eventos infinitos; usá otra colección (hay un máximo de 16 MB por documento).
- **Consultas lentas:** creá índices sobre los campos que filtrás.

Un modelo documental encaja cuando cada registro se lee completo y su estructura varía. Si hay muchas relaciones entre entidades y reportes cruzados, una base relacional suele ser mejor, y también puede guardar JSON. En la **clase 047** vas a recibir datos con esta misma forma anidada desde una API.

### Practicá antes de los ejercicios

1. ¿Cómo filtrás los productos de menos de 40?
2. ¿Qué diferencia hay entre `find` y `find_one`?
3. ¿Qué operador usás para restar 2 unidades de stock?
4. ¿Por qué conviene poner `$match` al principio del pipeline?

**Respuestas**

1. Con `{"precio": {"$lt": 40}}`.
2. `find` devuelve un cursor para recorrer; `find_one`, un diccionario o `None`.
3. `{"$inc": {"stock": -2}}`.
4. Porque las etapas siguientes procesan menos documentos y el servidor puede aprovechar índices.

### Ideas para llevarte

- Un documento junta lo que se lee junto.
- Filtros y actualizaciones son diccionarios con operadores `$`.
- Para varias condiciones sobre un mismo elemento, `$elemMatch`.
- Sin esquema obligatorio, validar los datos es tu responsabilidad.

## 📖 Definiciones y características

**NoSQL documento**
: Familia de DBs que almacena **documentos JSON-like** (BSON en Mongo) en lugar de filas en tablas. Schema flexible — cada documento puede tener campos distintos.

**Collection**
: Equivalente a una tabla en SQL, pero sin schema fijo. Contiene documentos del mismo "tipo" lógico (productos, usuarios, eventos).

**Documento (`dict` BSON)**
: Unidad de almacenamiento. JSON con tipos extra (Date, ObjectId, Decimal128). Puede contener arrays y sub-documentos anidados.

**Operador (`$gt`, `$in`, `$elemMatch`)**
: Prefijo `$` en las queries Mongo: `{'precio': {'$gt': 100}}` ≈ `WHERE precio > 100`. La query es un dict JSON, no string.

**Aggregation pipeline**
: Equivalente Mongo a CTEs encadenadas: lista de etapas (`$match`, `$group`, `$sort`, `$project`, `$lookup`) que procesan documentos secuencialmente.

**`$elemMatch`**
: Operador para filtrar por condiciones sobre **elementos de un array** dentro del documento. Útil con arrays de sub-docs (reviews dentro de producto).

## 📂 Dataset / recursos

MongoDB local (Docker o Atlas free tier) — o usar `mongomock` para tests. Datos sintéticos: collection de productos.

## 🧪 Ejercicios

**1.** **CRUD básico.** Conecta a Mongo (o mongomock), inserta 5 productos, lee todos, actualiza uno, borra uno.

**2.** **Find con operadores.** Productos con `precio > 100` y categoría en `['libros', 'musica']`.

**3.** **Update con `$set` y `$inc`.** Incrementa stock de un producto en 10 unidades.

**4.** **Aggregation pipeline.** Promedio de precio por categoría con `$group`.

**5.** **Documento jerárquico.** Inserta un producto con array de `reviews` (sub-documentos). Consulta los que tienen alguna review con `rating < 3` usando `$elemMatch`.

## 📝 Homework verificable

Notebook con `mongomock` (no requiere Mongo real): (a) collection productos con 20 docs sintéticos; (b) 5 queries demostrando operadores; (c) aggregation pipeline con `$match` → `$group` → `$sort`; (d) reporte: 3 casos donde Mongo es mejor que SQL y 3 donde no.

**Criterio de aceptación:** Las queries funcionan; el reporte tiene casos justificados.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `pymongo.errors.ServerSelectionTimeoutError` | No conecta al servidor. **Fix**: verifica que Mongo está corriendo (`docker ps`), URI correcta (`mongodb://localhost:27017`), firewall. |
| `ValueError: update only works with $ operators` | `update_one(filter, {'precio': 100})` no usa operador. **Fix**: `{'$set': {'precio': 100}}`; para reemplazar el documento entero existe `replace_one`. |
| Aggregation con `$group` sin `_id` falla | `$group` requiere `_id` (la key de agrupación, puede ser `None` para agrupar todo). **Fix**: `{'$group': {'_id': '$categoria', 'total': {'$sum': '$monto'}}}`. |
| Query con `{}` devuelve todo (no None) | `{}` es "sin filtro" en Mongo. Si querías matchear todo, OK; si querías nada, `{'_id': {'$exists': False}}` o similar. |
| Cuento con `count_documents({})` y va lento | Sin filtro, recorre toda la collection. **Fix**: para counts aproximados rápidos, `db.coll.estimated_document_count()`. |

## ❓ Preguntas frecuentes

**❓ ¿SQL o NoSQL?**

**SQL** para datos tabulares con relaciones, integridad referencial, reporting/BI. **NoSQL documento** para schema variable, datos jerárquicos naturales, escala write masiva. No es "mejor" — distinto.

**❓ ¿`find_one` o `find`?**

`find_one` devuelve dict (o None). `find` devuelve cursor iterable. Para 1 doc: `find_one`. Para muchos: `list(coll.find(query))` o iterar el cursor.

**❓ ¿pymongo vs Motor (async)?**

**pymongo** síncrono, default. Para asyncio, pymongo trae `AsyncMongoClient`; **Motor**, el driver async anterior, está deprecado.

**❓ ¿Cómo tipo los documentos en Python?**

Usa **pydantic** con `BaseModel`. Convierte dict ↔ tipo validado. Combinado con FastAPI, casi gratis (verás en MLOps).

**❓ ¿Mongo para data science?**

Como **fuente** sí (extraes datos con aggregation, los pasas a pandas). Para **análisis** ya no — pandas/DuckDB son mejores. Mongo brilla en operaciones (logs, eventos).

## 🔗 Referencias

- [pymongo docs](https://pymongo.readthedocs.io/)
- [MongoDB query operators](https://www.mongodb.com/docs/manual/reference/operator/query/)
- [mongomock](https://github.com/mongomock/mongomock)
- Bradshaw, *MongoDB: The Definitive Guide* 3e, cap. 1.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-046-nosql-mongodb-con-pymongo-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-046-nosql-mongodb-con-pymongo-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 047 — APIs REST con requests](../047-apis-rest-con-requests/README.md)
