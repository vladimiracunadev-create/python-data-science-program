# Clase 022 — Pandas: Series y DataFrame

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 3**, §§ 3.1–3.2 *Introducing Pandas Objects*.
> ⏱️ Duración estimada: **90 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno entienda **qué es** una `Series` (ndarray + index) y un `DataFrame` (dict de Series alineadas por index), cómo se construyen desde 5 fuentes distintas, y por qué el **index** es el rasgo que distingue pandas de NumPy.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Crear Series y DataFrames** desde dict, lista de tuplas, arrays NumPy, CSV y desde otro DataFrame.
2. **Inspeccionar** un DataFrame con `head`, `tail`, `info`, `describe`, `dtypes`, `shape`.
3. **Acceder** a columnas como atributo (`df.col`) y como key (`df['col']`) — y saber cuándo cada uno falla.
4. **Modificar el index** con `set_index`, `reset_index`, `rename`.
5. **Convertir** Series ↔ DataFrame ↔ ndarray cuando sea necesario.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Series = ndarray + index | Index permite alineación automática. |
| 2 | DataFrame = dict de Series alineadas | Por eso `df['col']` devuelve Series. |
| 3 | Construcción desde 5 fuentes | dict, lista de dicts, arrays, CSV, Series. |
| 4 | `.loc` vs `.iloc` vs `[]` | Tres formas de acceso. |
| 5 | Index labels vs posición | El bug clásico cuando el index no es 0..N. |
| 6 | `info` y `describe` como first-look | Lo primero que mira un DS. |


## 📌 Versión profundizada — 2026

El tema moderno que vivía como complemento dentro de esta clase ahora tiene clase propia dedicada:

- 👉 [Clase 033 — Polars: DataFrames modernos](../033-polars-dataframes-modernos/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Etiqueta | Nombre que identifica una fila o una columna. |
| Index | El conjunto de etiquetas de las filas. |
| Series | Una columna de datos con su index. |
| DataFrame | Una tabla: varias Series que comparten el index. |
| dtype | Tipo de dato de una columna (entero, decimal, texto...). |

**Recorrido de la lección:** el problema → Series → DataFrame → mirar los datos → alineación → diagnóstico → práctica.

### 1. El problema

Con NumPy tenés números en posiciones: `a[0]`, `a[1]`. En los datos reales querés preguntar «¿cuánto vendió Lima?», y recordar que Lima era la posición 0 es frágil: si alguien reordena las filas, tu código sigue corriendo y devuelve otra ciudad. Además, una tabla mezcla texto, números y verdaderos/falsos.

### 2. La intuición

Pensá en una planilla. Cada fila tiene un nombre en el margen, cada columna tiene un encabezado y cada columna guarda un solo tipo de cosa. Un `DataFrame` es esa planilla; una `Series` es una de sus columnas, que se lleva consigo los nombres del margen.

![Anatomía de un DataFrame: el index a la izquierda, los nombres de columnas arriba y una columna resaltada como Series](img/anatomia.svg)

### 3. Una Series: valores con nombre

```python
import pandas as pd

ventas = pd.Series([120, 95, 143], index=["a", "b", "c"], name="ventas")
print(ventas["b"])        # por etiqueta: 95
print(ventas.iloc[0])     # por posición: 120
print(ventas.sum())       # 358
```

Hay dos preguntas distintas: «el valor llamado `b`» y «el primer valor». Pandas te permite decir cuál querés, y la clase 023 las desarrolla.

### 4. Un DataFrame: varias columnas juntas

Una forma común de crearlo es un diccionario: cada clave es un encabezado y cada lista, una columna.

```python
df = pd.DataFrame(
    {"ciudad": ["Lima", "Quito", "Cali"], "ventas": [120, 95, 143], "activa": [True, False, True]},
    index=["a", "b", "c"],
)
print(df.shape)                       # (3, 3): filas, columnas
print(df.dtypes)                      # str, int64, bool
print(type(df["ventas"]).__name__)    # Series
print(type(df[["ventas"]]).__name__)  # DataFrame
```

Fijate en los corchetes: uno solo (`df["ventas"]`) devuelve la columna como `Series`; dos (`df[["ventas"]]`) piden una **lista** de columnas y devuelven una tabla.

En pandas 3 las columnas de texto tienen dtype `str`. En versiones anteriores aparecían como `object`, y vas a verlo en mucho material.

### 5. Primera mirada a datos desconocidos

Antes de calcular nada, respondé cuatro preguntas:

| Pregunta | Herramienta |
|---|---|
| ¿Cuánto mide? | `df.shape` |
| ¿Cómo se ve? | `df.head()` |
| ¿Qué tipo tiene cada columna y cuántos datos faltan? | `df.info()` |
| ¿En qué rangos se mueven los números? | `df.describe()` |

```python
df.info()
print(df.describe().loc[["mean", "min", "max"]])   # media 119.33, de 95 a 143
```

`describe()` resume por defecto solo las columnas numéricas si la tabla mezcla tipos.

El index también se puede cambiar. `set_index` convierte una columna en etiquetas y `reset_index` la devuelve a su lugar:

```python
por_ciudad = df.set_index("ciudad")
print(por_ciudad.loc["Cali", "ventas"])        # 143
print(list(por_ciudad.reset_index().columns))  # ['ciudad', 'ventas', 'activa']
```

Notá que al hacer `set_index` se reemplazaron las etiquetas `a`, `b`, `c`, y que `df` no cambió: estos métodos devuelven un objeto nuevo.

### 6. La alineación: lo que más sorprende

Al operar dos Series, pandas empareja **etiquetas**, no posiciones.

![Suma de dos Series con etiquetas parcialmente coincidentes: las que están en una sola dan NaN](img/alineacion.svg)

```python
s1 = pd.Series({"ana": 10, "beto": 20, "caro": 30})
s2 = pd.Series({"caro": 1, "ana": 2, "dani": 3})
print(s1 + s2)   # ana 12.0, beto NaN, caro 31.0, dani NaN
```

A mano: `ana` está en las dos, así que `10 + 2 = 12`, aunque en `s2` ocupe otro lugar. `beto` no tiene pareja y da `NaN` («no hay dato»). El resultado pasa a decimal porque `NaN` es un valor de tipo float.

### Otras puertas de entrada

No siempre partís de un diccionario de columnas. Una **lista de diccionarios** representa filas (es la forma habitual de una respuesta en JSON), un array de NumPy necesita que le pongas los nombres, y un CSV se lee con `read_csv`. Acá el CSV es un texto en memoria para no depender de un archivo:

```python
from io import StringIO

import numpy as np

filas = pd.DataFrame([{"ciudad": "Lima", "ventas": 120}, {"ciudad": "Quito"}])
matriz = pd.DataFrame(np.array([[1, 2], [3, 4]]), columns=["x", "y"])
desde_csv = pd.read_csv(StringIO("ciudad,ventas\nLima,120\nQuito,95\n"))

print(filas["ventas"].isna().tolist())   # [False, True]: a Quito le falta la clave
print(matriz.shape, desde_csv.shape)     # (2, 2) (2, 2)
print(desde_csv.index.tolist())          # [0, 1]: etiquetas por defecto
```

Cuando no indicás un index, pandas numera las filas desde 0. En ese caso etiqueta y posición coinciden, y por eso es fácil confundirlas hasta que ordenás o filtrás la tabla.

Para volver a NumPy usá `df.to_numpy()`; se pierden las etiquetas, y si las columnas mezclan tipos, el array resultante es de tipo `object`.

### 7. Diagnóstico, cuándo usarlo y qué sigue

- **Aparecen muchos `NaN` tras operar:** compará `s1.index` con `s2.index`.
- **`KeyError` con una columna:** mirá `df.columns.tolist()`; suele haber un espacio o una mayúscula distinta.
- **Una columna numérica figura como texto:** algún valor no es un número. Convertí con `pd.to_numeric(col, errors="coerce")` y revisá lo que quedó en `NaN`.

Usá pandas para tablas con nombres y tipos mezclados. Para matrices puramente numéricas, NumPy es más directo. En la **clase 023** vas a elegir filas y celdas con precisión.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Qué devuelve `df["ventas"]` y qué devuelve `df[["ventas"]]`?
2. Si `s1` tiene etiquetas `x, y` y `s2` tiene `y, z`, ¿cuántas filas tiene `s1 + s2`?
3. ¿Por qué `df.shape` va sin paréntesis finales y `df.head()` con ellos?
4. Hiciste `df.set_index("ciudad")` sin asignar el resultado. ¿Cambió `df`?

**Respuestas**

1. Una `Series` y un `DataFrame` de una columna.
2. Tres: `x`, `y`, `z`. Solo `y` tiene un número; las otras son `NaN`.
3. `shape` es un atributo (un dato guardado); `head` es un método (una acción que se llama).
4. No. Hay que escribir `df = df.set_index("ciudad")`.

### Ideas para llevarte

- Un DataFrame es una tabla de columnas que comparten el index.
- Las etiquetas y las posiciones son cosas distintas.
- Antes de analizar: `shape`, `head`, `info`, `describe`.
- Las operaciones se alinean por etiqueta y lo que no coincide queda en `NaN`.

## 📖 Definiciones y características

**`Series`**
: Estructura 1D = ndarray + index labelled. `s[label]` accede por etiqueta, `s.iloc[N]` por posición. Característica clave: el index permite alineación automática entre Series.

**`DataFrame`**
: Estructura 2D = dict de Series que **comparten el mismo index**. Cada columna puede tener su propio dtype (a diferencia de un ndarray). `df['col']` devuelve Series.

**`Index`**
: Estructura que etiqueta cada fila (o columna). Puede ser entero default (RangeIndex), strings, fechas (DatetimeIndex), o jerárquico (MultiIndex). Inmutable — para cambiarlo, `set_index`/`reset_index`.

**Alineación automática**
: Cuando operas dos Series/DataFrames, pandas alinea por **index**, NO por posición. Posiciones sin match → NaN. Esto es lo que distingue pandas de NumPy.

**`dtype` en pandas**
: Cada columna tiene su dtype. Tipos clásicos: `int64`, `float64`, `bool`, `str` (texto; default desde pandas 3), `object` (mixto). Modernos (NA-aware): `Int64`, `Float64`, `boolean`, `string`, `category`.

## 📂 Dataset / recursos

Palmer Penguins (descargable con seaborn/palmerpenguins) — 344 filas × 7 columnas, públicas, sin issues de licencia. Reemplaza al iris dataset.

## 🧪 Ejercicios

**1.** **Series desde dict.** Crea Series con población de 5 ciudades. Accede por label y por posición.

**2.** **DataFrame desde dict de listas.** Construye DataFrame de 5 estudiantes (nombre, edad, nota). Inspecciona con `info()` y `describe()`.

**3.** **Lee Palmer Penguins.** `pd.read_csv` desde URL pública. Reporta shape, dtypes, % de NaN por columna.

**4.** **Index labeled.** Setea `species` como index. Compara `df.loc['Adelie']` vs `df.iloc[0]`.

**5.** **Alineación automática.** Crea 2 Series con index parcialmente solapado. Súmalas. Observa los NaN.

## 📝 Homework verificable

Notebook que: (a) carga Palmer Penguins y reporta `info()`, `describe()`, missing por col; (b) muestra los 3 métodos de acceso a una columna (`df.col`, `df['col']`, `df.loc[:, 'col']`); (c) cambia el index a `species`, vuelve a default con `reset_index`; (d) demuestra alineación automática sumando dos Series.

**Criterio de aceptación:** Carga sin error, los 3 accesos producen la misma Series, alineación produce NaN donde corresponde.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `SyntaxError` al hacer `df.column with space` | Acceso como atributo solo funciona con nombres válidos Python (sin espacios, sin números iniciales, sin chocar con métodos como `shape`). **Fix**: siempre `df['column with space']`. |
| `KeyError: 'columna'` aunque está en el DataFrame | Espacios invisibles o capitalización distinta. **Fix**: `df.columns.tolist()` para ver exactamente cómo se llama. `df.columns = df.columns.str.strip()` para limpiar. |
| Sumar dos Series y aparecen NaN inesperados | Index no coincide en algunos labels. **Fix**: `s1.add(s2, fill_value=0)` o reindexa con `s.reindex(target_index, fill_value=0)`. |
| `pd.read_csv` infiere mal los dtypes | Pandas adivina según el contenido; si hay texto en una col mayormente numérica, la columna queda como texto. **Fix**: pasa `dtype={'col': 'float64'}` o `na_values=['N/A', '?', '']`. |
| `DataFrame is not callable: TypeError: 'DataFrame' object is not callable` | Hiciste `df()` por error en vez de `df` (paréntesis sobrantes). Típico al copiar código. |

## ❓ Preguntas frecuentes

**❓ ¿`df['col']` o `df.col`?**

**`df['col']`** siempre — funciona con cualquier nombre, no choca con métodos. `df.col` falla con espacios, choca con `.shape`, `.head`, etc. Solo úsalo en exploración rápida.

**❓ ¿Por qué `read_csv` me da `Unnamed: 0`?**

El CSV se guardó con index (`df.to_csv('x.csv')`). **Fix**: al leer, `pd.read_csv('x.csv', index_col=0)`. O al guardar, `df.to_csv('x.csv', index=False)`.

**❓ ¿Cuándo Series y cuándo DataFrame de 1 columna?**

**Series** es más liviana y la mayoría de operaciones la prefieren. **DataFrame de 1 col** cuando vas a concatenar con otros DataFrames o necesitas mantener la columna nombrada. `s.to_frame()` convierte.

**❓ ¿`copy()` cuándo?**

En pandas 3 (Copy-on-Write) modificar un subset nunca afecta al original, así que casi no hace falta. En pandas 2 se usa `subset = df[cond].copy()`. Copiar de más gasta memoria.

**❓ ¿Qué pasa con NaN en una columna `int`?**

Pandas la promueve a `float64` automáticamente (porque NumPy int no soporta NaN). Para mantener `int`: usa dtype nullable `Int64` (mayúscula) que sí permite `pd.NA`.

**❓ ¿Tengo que aprender pandas Y polars?**

Por ahora, no. **Pandas primero** — es la base del curso, lo vas a ver en clases, libros, Stack Overflow y en cualquier código que toques. Cuando lo domines y te topes con un dataset que no entra en RAM o un pipeline lento, ahí asomate a polars (clase 033). La transición es directa porque los conceptos (DataFrame, columnas, group_by, joins) son los mismos; lo que cambia es la sintaxis y el motor.

## 🔗 Referencias

- VanderPlas, **cap. 3** §§ 3.1, 3.2.
- [pandas user guide — DataFrame](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/dsintro.html)
- [Palmer Penguins](https://github.com/allisonhorst/palmerpenguins)
- [Polars user guide](https://docs.pola.rs/)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-022-pandas-series-y-dataframe-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-022-pandas-series-y-dataframe-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 023 — Pandas: indexación (loc, iloc, at, iat)](../023-pandas-indexacion-loc-iloc-at-iat/README.md)
