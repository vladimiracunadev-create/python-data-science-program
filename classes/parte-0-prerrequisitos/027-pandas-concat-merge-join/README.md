# Clase 027 — Pandas: concat, merge, join

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 3** §§ 3.7–3.8 *Combining Datasets: Concat/Merge*.
> ⏱️ Duración estimada: **90 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno **junte datasets** correctamente: `concat` (apilado simple), `merge` (SQL-style joins) y `join` (atajo por index). El error más común es usar el join equivocado y obtener duplicados o filas perdidas — saber qué tipo (inner/left/right/outer) evita semanas de bugs.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Apilar** DataFrames con `pd.concat` por filas (`axis=0`) o columnas (`axis=1`).
2. **Hacer joins SQL-style** con `pd.merge`: inner, left, right, outer, cross.
3. **Diagnosticar** duplicados generados por merge con `validate='one_to_one' | 'many_to_one' | …`.
4. **Joinear por index** con `df1.join(df2)` (atajo para merge por index).
5. **Usar `indicator=True`** para saber qué filas vienen de cada lado del merge.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | `concat` axis=0 (filas) vs axis=1 (columnas) | Apilado simple con alineación de index. |
| 2 | `merge` how='inner'/'left'/'right'/'outer' | Los 4 tipos de join SQL. |
| 3 | `on` vs `left_on`/`right_on` | Cuando los nombres de columna difieren. |
| 4 | `validate` para evitar duplicación | 1:1, 1:m, m:1, m:m. |
| 5 | `indicator=True` para auditar | Columna `_merge` con left_only/right_only/both. |
| 6 | `df.join` por index | Atajo idiomático. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Concatenar | Pegar tablas una debajo de otra o una al lado de otra. |
| Clave | Columna que permite reconocer la misma entidad en dos tablas. |
| Join | Combinar filas cuyas claves coinciden. |
| Cardinalidad | Cómo se repite la clave en cada lado: uno a uno, uno a muchos... |
| Huérfano | Fila sin pareja en la otra tabla. |

**Recorrido de la lección:** el problema → `concat` → `merge` → tipos de join → duplicados → `join` por index → diagnóstico → práctica.

### 1. El problema

Los datos llegan repartidos: un archivo por mes, una tabla de clientes y otra de pedidos. Hay dos necesidades distintas: **agregar más filas del mismo tipo** o **agregar información relacionada**.

### 2. La intuición

`concat` es apilar hojas del mismo formulario. `merge` es buscar en una agenda: para cada pedido, localizar al cliente por su número.

```python
import pandas as pd

enero = pd.DataFrame({"id": [1, 2], "monto": [50, 30]})
febrero = pd.DataFrame({"id": [3], "monto": [70]})
todo = pd.concat([enero, febrero], ignore_index=True)
print(todo.shape, todo.index.tolist())   # (3, 2) [0, 1, 2]
```

`concat` alinea por nombre de columna. `ignore_index=True` crea etiquetas nuevas en vez de repetir las originales.

### 3. `merge`: combinar por clave

```python
clientes = pd.DataFrame({"id": [1, 2, 3], "nombre": ["Ana", "Beto", "Caro"]})
pedidos = pd.DataFrame({"id": [1, 1, 3, 4], "monto": [50, 20, 70, 90]})

for como in ["inner", "left", "right", "outer"]:
    print(como, len(clientes.merge(pedidos, on="id", how=como)))   # 3, 4, 4, 5
```

![Filas que conservan inner, left, right y outer con las mismas dos tablas](img/tipos-join.svg)

A mano: Ana (1) tiene dos pedidos, Caro (3) uno, Beto (2) ninguno, y el pedido del id 4 no tiene cliente.

| `how` | Qué conserva | Cuenta |
|---|---|---|
| `inner` | solo coincidencias | 2 + 1 = 3 |
| `left` | todos los clientes | 3 coincidencias + Beto = 4 |
| `right` | todos los pedidos | 3 coincidencias + id 4 = 4 |
| `outer` | todo | 3 coincidencias + Beto + id 4 = 5 |

Indicá siempre `on`. Si lo omitís, pandas usa **todas** las columnas con el mismo nombre. Si la clave se llama distinto en cada tabla, usá `left_on` y `right_on`.

### 4. Auditar qué coincidió

```python
audit = clientes.merge(pedidos, on="id", how="outer", indicator=True)
print(audit["_merge"].value_counts().to_dict())
# {'both': 3, 'left_only': 1, 'right_only': 1}
print(audit.loc[audit["_merge"] == "left_only", "nombre"].tolist())   # ['Beto']
```

La columna `_merge` convierte «me faltan filas» en una lista concreta de huérfanos.

### 5. El peligro: claves repetidas

Cada fila de un lado se combina con **todas** las que tienen la misma clave en el otro. Con 2 filas a la izquierda y 3 a la derecha salen `2 × 3 = 6`.

![Dos filas combinadas con tres filas de la misma clave producen seis](img/muchos-a-muchos.svg)

Un total calculado después estaría inflado. `validate` declara lo que esperás y corta si no se cumple:

```python
ok = clientes.merge(pedidos, on="id", validate="one_to_many")   # id único en clientes
print(len(ok))                                                  # 3

repetidos = pd.concat([clientes, clientes.iloc[[0]]])           # Ana dos veces
try:
    repetidos.merge(pedidos, on="id", validate="one_to_many")
except pd.errors.MergeError as error:
    print("cortado:", type(error).__name__)                     # cortado: MergeError
```

### 6. `join`: cuando la clave es el index

```python
info = clientes.set_index("id")
gasto = pedidos.groupby("id")["monto"].sum()
print(info.join(gasto))     # Ana 70.0, Beto NaN, Caro 70.0
```

`join` hace un *left* por defecto (`merge`, en cambio, hace *inner*). Resumir los pedidos antes de unir deja una fila por cliente.

### Claves con nombres distintos

En la práctica, la misma entidad puede llamarse `id` en una tabla y `cliente` en otra. `left_on` y `right_on` indican la correspondencia:

```python
compras = pedidos.rename(columns={"id": "cliente"})
unido = compras.merge(clientes, left_on="cliente", right_on="id", how="left")

print(unido.columns.tolist())           # ['cliente', 'monto', 'id', 'nombre']
print(int(unido["nombre"].isna().sum()))  # 1: el pedido del cliente 4
print(len(unido) == len(compras))       # True
```

Quedan las dos columnas de clave; podés descartar una con `drop(columns="id")`. La fila sin cliente tiene `NaN` en ambas columnas de la derecha.

La última línea es un control útil: en un *left join* de muchos a uno, la cantidad de filas no debe cambiar. Si crece, la tabla de la derecha tiene claves repetidas.

### 7. Diagnóstico y qué sigue

1. Antes: mirá `df["id"].duplicated().sum()` y `df["id"].dtype` en ambos lados.
2. Un `ValueError` por unir `int64` con texto se resuelve convirtiendo la clave a un mismo tipo.
3. Después: compará la cantidad de filas con la esperada.
4. Columnas `_x` e `_y`: había nombres repetidos fuera de la clave; usá `suffixes`.

En la **clase 028** vas a resumir por grupos las tablas que acabás de combinar.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Tenés doce archivos mensuales con las mismas columnas. ¿`concat` o `merge`?
2. ¿Qué `how` usás para conservar todos los clientes, compren o no?
3. Una clave aparece 3 veces a la izquierda y 4 a la derecha. ¿Cuántas filas genera?
4. ¿Qué `validate` corresponde a muchos pedidos que apuntan a un cliente, con los pedidos a la izquierda?

**Respuestas**

1. `concat`.
2. `left`, con clientes a la izquierda.
3. 12.
4. `many_to_one`.

### Ideas para llevarte

- `concat` apila; `merge` relaciona.
- El tipo de join decide qué huérfanos sobreviven.
- Las claves repetidas multiplican filas.
- `indicator` y `validate` convierten sorpresas en información.

## 📖 Definiciones y características

**`concat`**
: Apila DataFrames por filas (`axis=0`, default) o columnas (`axis=1`). Alinea por el otro eje. No requiere key; es apilamiento puro.

**`merge` (SQL-style join)**
: Combina dos DataFrames por una **key** común. `how='inner'/'left'/'right'/'outer'/'cross'` controla qué filas se conservan.

**INNER JOIN**
: Solo filas presentes en AMBOS lados de la key. Si la key no matchea, se descarta. **Default** de `merge`.

**LEFT JOIN**
: Todas las filas del lado izquierdo (`df1`). Si no hay match en el derecho, columnas derechas quedan NaN. Útil para enriquecer datos sin perder ninguno.

**OUTER JOIN**
: Todas las filas de ambos lados; NaN donde no hay match. Vista "unión". Útil para auditoría.

**`validate`**
: Parámetro de `merge` que valida la cardinalidad esperada: `'one_to_one'`, `'one_to_many'`, `'many_to_one'`, `'many_to_many'`. Si los datos no la cumplen, lanza error → evita duplicados ocultos. Excepción: `'many_to_many'` se acepta pero no comprueba nada.

**`indicator=True`**
: Añade columna `_merge` con `'left_only'`/`'right_only'`/`'both'`. Útil para auditar qué tipo de match tuvo cada fila.

## 📂 Dataset / recursos

Sintético: tabla de clientes + tabla de órdenes (relación 1:N).

## 🧪 Ejercicios

**1.** **Concat por filas.** 3 DataFrames mensuales con mismas columnas → uno anual. `ignore_index=True`.

**2.** **Inner join.** Clientes + órdenes por `cliente_id`. Verifica que solo aparecen clientes con al menos 1 orden.

**3.** **Left join.** Clientes + órdenes, conservando clientes sin órdenes (NaN en cols de orden).

**4.** **Detectar duplicados.** Provoca un merge muchos-a-muchos no intencional. Usa `validate='one_to_many'` para que falle si hay duplicación oculta.

**5.** **`indicator=True`.** Auditar cuántas filas son left_only / right_only / both.

## 📝 Homework verificable

Notebook con clientes (10) + órdenes (25): (a) 4 tipos de join con `_merge` indicator; (b) tabla con conteo de cada tipo; (c) detección de relación con `validate`; (d) join por index con `df.join`.

**Criterio de aceptación:** Counts de cada join coherentes (inner ≤ left ≤ outer). `validate` lanza excepción si la relación esperada falla.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Tras `merge` tengo más filas que el DataFrame original | Relación uno-a-muchos no esperada. **Fix**: `validate='one_to_one'` (lanza error si no es 1:1) o investiga duplicados con `df[df.duplicated('key')]`. |
| `merge` produce `ValueError` por la key | Tipos distintos: `int` vs `str` aunque el valor sea el mismo. **Fix**: `df['id'].astype(str)` en ambos lados antes del merge. |
| Columnas se renombran con `_x`/`_y` tras merge | Ambos DataFrames tenían cols con el mismo nombre (que no era la key). **Fix**: `merge(..., suffixes=('_left', '_right'))` para nombres explícitos. |
| `pd.concat([df1, df2])` da columnas extra con NaN | Los dos tenían columnas distintas (pandas las une todas, llena con NaN). **Fix**: `concat(..., join='inner')` para conservar solo cols comunes. |
| Tras `concat` quedan etiquetas de index repetidas | Si tus DFs tienen index distintos, sin `ignore_index=True` mantiene los originales (puede haber duplicados). Default de `concat` es `ignore_index=False`. |

## ❓ Preguntas frecuentes

**❓ ¿`merge` o `join`?**

**`merge`** es la API rica (por columnas, control total). **`df1.join(df2)`** es atajo cuando ambos tienen index alineado a la key. Mismo motor por dentro.

**❓ ¿Cuándo `concat` vs `merge`?**

**`concat`**: apilas datos con la misma estructura (mes 1, mes 2, mes 3 → año). **`merge`**: combinas datasets diferentes que comparten una key (clientes + órdenes).

**❓ ¿`validate` siempre?**

Sí — cuesta nada y atrapa el bug "silenciosamente generé el doble de filas". Recomendado en todo merge de producción.

**❓ ¿Cómo merge por múltiples columnas?**

`merge(df1, df2, on=['a', 'b'])` o `left_on=['a','b'], right_on=['x','y']`. La key compuesta es lista de strings.

**❓ ¿Merge es lento con datasets grandes?**

Con N=1M ya empieza a notarse. Acelera: setea index a la key antes (`set_index('key').join(...)`) o usa DuckDB (`SELECT ... JOIN`) — frecuentemente más rápido.

## 🔗 Referencias

- VanderPlas, **cap. 3** §§ 3.7-3.8.
- [pandas Merge user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/merging.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-027-pandas-concat-merge-join-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-027-pandas-concat-merge-join-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 028 — Pandas: groupby (split-apply-combine)](../028-pandas-groupby-split-apply-combine/README.md)
