# Clase 023 — Pandas: indexación (loc, iloc, at, iat)

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 3** § 3.3 *Data Indexing and Selection*.
> ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno **domine los 4 indexers** de pandas y elija el correcto según el caso. El bug de la asignación encadenada (`SettingWithCopyWarning` en pandas 2, `ChainedAssignmentError` en pandas 3) y el bug del slicing por label inclusivo nacen aquí — saber qué indexer usar evita ambos.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Usar `.loc[row_label, col_label]`** para acceso por etiqueta (inclusivo en slicing).
2. **Usar `.iloc[row_pos, col_pos]`** para acceso por posición entera (exclusivo, como Python).
3. **Usar `.at` / `.iat`** para acceso a un único valor (más rápido que loc/iloc).
4. **Evitar la asignación encadenada** usando `.loc` para asignar en un solo paso.
5. **Filtrar filas con boolean mask** dentro de `.loc`: `df.loc[df['edad'] > 30, 'nombre']`.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | `[]` directo: shortcut con quirks | Nombre → columna; slice o máscara → filas. |
| 2 | `.loc`: por label, slicing inclusivo | El indexer principal del 80% del tiempo. |
| 3 | `.iloc`: por posición, slicing exclusivo (como Python) | Cuando no te importa el label. |
| 4 | `.at` / `.iat`: single value | Optimizado para 1 celda — útil en loops. |
| 5 | Mask + loc para filtros con asignación | `df.loc[mask, 'col'] = valor`. |
| 6 | Asignación encadenada: qué es y cómo evitarla | Usar `.loc` para asignar. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Indexar | Elegir una parte de la tabla. |
| Etiqueta | El nombre de una fila o columna. |
| Posición | El lugar contando desde 0. |
| Slicing | Pedir un tramo: `inicio:fin`. |
| Máscara booleana | Una columna de `True`/`False` que dice qué filas quedan. |

**Recorrido de la lección:** el problema → `loc` e `iloc` → máscaras → una sola celda → asignar bien → diagnóstico → práctica.

### 1. El problema

`df[0]` se presta a confusión: ¿la columna llamada `0`, la fila llamada `0` o la primera fila? Pandas ofrece accesores que dicen en voz alta qué estás pidiendo, con la forma `[filas, columnas]`.

### 2. La intuición

Pensá en un cine. Podés pedir «las butacas con el cartel 2 a 4» (etiquetas) o «las butacas tercera y cuarta contando desde la puerta» (posiciones). Si los carteles no empiezan en cero, son pedidos distintos.

| Accesor | Busca por | ¿Incluye el final del tramo? | Para qué |
|---|---|---|---|
| `.loc` | etiqueta | sí | el uso general |
| `.iloc` | posición | no | «los primeros n», «el último» |
| `.at` | etiqueta | no aplica | una celda |
| `.iat` | posición | no aplica | una celda |

### 3. El ejemplo a mano

![El tramo 2:4 selecciona las etiquetas 2, 3 y 4 con loc, y las posiciones 2 y 3 con iloc](img/loc-iloc.svg)

```python
import pandas as pd

df = pd.DataFrame({"x": list("ABCDE")}, index=[2, 3, 4, 5, 6])
print(df.loc[2:4, "x"].tolist())     # ['A', 'B', 'C']
print(df.iloc[2:4]["x"].tolist())    # ['C', 'D']
print(df.iloc[-1, 0])                # E: el último
```

`loc[2:4]` va desde la etiqueta 2 hasta la etiqueta 4, ambas incluidas. `iloc[2:4]` toma las posiciones 2 y 3, igual que una lista de Python.

El atajo `df[...]` tiene reglas propias: con un nombre elige una **columna** (`df["x"]`), pero con un tramo (`df[0:2]`) o una máscara elige **filas**. Por esa mezcla conviene escribir `.loc` o `.iloc`.

### 4. Filtrar con una máscara

Una comparación sobre una columna produce un `True` o `False` por fila. Esa lista va en el lugar de las filas.

```python
gente = pd.DataFrame(
    {"nombre": ["Ana", "Beto", "Caro", "Dani"], "edad": [25, 41, 33, 19],
     "ciudad": ["Lima", "Quito", "Lima", "Cali"]}
)
mascara = (gente["edad"] > 20) & (gente["ciudad"] == "Lima")
print(mascara.tolist())                        # [True, False, True, False]
print(gente.loc[mascara, ["nombre", "edad"]])  # Ana 25 y Caro 33
```

Dos detalles que causan errores:

- Usá `&` (y), `|` (o), `~` (no). Las palabras `and` y `or` fallan con columnas.
- Poné **cada condición entre paréntesis**: `&` se evalúa antes que `>` o `==`.

### 5. Una sola celda

```python
print(gente.at[1, "nombre"])   # Beto: etiqueta de fila y nombre de columna
print(gente.iat[1, 1])         # 41: segunda fila, segunda columna
```

`.at` e `.iat` solo admiten una celda y por eso hacen menos trabajo. La ganancia depende de la versión y de los datos: medila con `%timeit` antes de contar con ella. Si estás recorriendo miles de celdas, probablemente convenga una operación sobre la columna entera (clase 024).

### 6. Asignar: en un solo paso

![La asignación encadenada modifica una copia que se descarta; loc modifica el DataFrame original](img/asignacion.svg)

```python
import warnings

with warnings.catch_warnings(record=True) as avisos:
    warnings.simplefilter("always")
    gente[gente["edad"] > 30]["ciudad"] = "otra"     # MAL: dos pasos
print(avisos[0].category.__name__)   # ChainedAssignmentError
print(gente["ciudad"].tolist())      # ['Lima', 'Quito', 'Lima', 'Cali']: sin cambios

gente.loc[gente["edad"] > 30, "ciudad"] = "otra"     # BIEN: un paso
print(gente["ciudad"].tolist())      # ['Lima', 'otra', 'otra', 'Cali']
```

La primera versión crea un objeto filtrado y después le asigna a **ese** objeto. Desde pandas 3 rige *Copy-on-Write*: todo subconjunto se comporta como una copia, así que el original nunca cambia por esa vía. En código y tutoriales de pandas 2 vas a ver el aviso `SettingWithCopyWarning`, que señalaba este problema cuando el resultado era incierto.

Si querés trabajar sobre un subconjunto aparte, guardalo (`mayores = gente.loc[mascara]`) y modificá `mayores`: `gente` queda intacto.

### Filtros que se leen mejor

Dos métodos evitan cadenas largas de condiciones. `isin` pregunta si el valor pertenece a una lista y `between` si cae en un rango, con los dos extremos incluidos:

```python
costa = gente["nombre"].isin(["Ana", "Dani"])
rango = gente["edad"].between(25, 33)

print(gente.loc[costa, "nombre"].tolist())    # ['Ana', 'Dani']
print(gente.loc[rango, "nombre"].tolist())    # ['Ana', 'Caro']
print(gente.loc[~costa, "nombre"].tolist())   # ['Beto', 'Caro']
```

Guardar cada máscara en una variable con nombre permite revisarla por separado: `mascara.sum()` dice cuántas filas cumplen la condición. Es la primera comprobación cuando un filtro devuelve una tabla vacía.

Ojo con las posiciones después de filtrar: las filas conservan su etiqueta original. En el resultado de `gente.loc[~costa]` la primera fila tiene etiqueta 1, así que se pide con `.iloc[0]` o con `.loc[1]`, pero `.loc[0]` produce `KeyError`.

### 7. Diagnóstico, cuándo usarlo y qué sigue

- **`KeyError` con `.loc`:** esa etiqueta no existe. Mirá `df.index`.
- **Una fila de más o de menos:** revisá si usaste `loc` (incluye) o `iloc` (excluye).
- **La asignación «no hizo nada»:** buscá dos corchetes seguidos del lado izquierdo.

En la **clase 024** vas a operar sobre las columnas que ahora sabés seleccionar.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con index `10, 20, 30`, ¿cuántas filas devuelven `df.loc[10:20]` y `df.iloc[0:1]`?
2. ¿Qué está mal en `df.loc[df.edad > 20 & df.edad < 30]`?
3. ¿Cómo pedís la última fila sin conocer su etiqueta?
4. ¿Cómo ponés `0` en la columna `saldo` de las filas donde la columna booleana `activo` es falsa?

**Respuestas**

1. Dos y una.
2. Faltan los paréntesis: `(df.edad > 20) & (df.edad < 30)`.
3. `df.iloc[-1]`.
4. `df.loc[~df["activo"], "saldo"] = 0`.

### Ideas para llevarte

- `loc` es etiqueta e incluye el final; `iloc` es posición y lo excluye.
- Las máscaras se combinan con `&`, `|`, `~` y paréntesis.
- Para asignar: un único `.loc[filas, columna]`.
- En pandas 3 modificar un subconjunto no toca el original.

## 📖 Definiciones y características

**`.loc[fila, col]`**
: Acceso por **etiqueta**. Slicing es **inclusivo** en ambos extremos (`df.loc['a':'c']` incluye 'c'). Acepta booleano: `df.loc[df['x'] > 0, 'col']`.

**`.iloc[fila, col]`**
: Acceso por **posición entera**. Slicing es **exclusivo** del extremo (estilo Python). `df.iloc[0:5]` da 5 filas (índices 0..4).

**`.at[fila, col]` / `.iat[fila, col]`**
: Versiones para acceder/asignar **un único valor**. Más rápidos que `.loc`/`.iloc` para una sola celda (cuánto, depende de la versión y los datos). Mismo patrón label vs posición.

**Indexer chaining (`df[cond][col] = x`)**
: Encadenar dos `[]` operaciones de acceso. La asignación cae sobre un objeto intermedio; en pandas 3 nunca modifica el original. **Evítalo siempre**.

**`SettingWithCopyWarning`**
: Aviso de pandas **2.x** (pandas 3 lo eliminó): "estoy haciendo algo ambiguo, puede que tu asignación se pierda". Causado por chaining o asignación sobre subset no-explícito. Solución universal: `.loc[cond, col] = x` en una sola operación.

## 📂 Dataset / recursos

Palmer Penguins desde URL (mismo de clase 022) o el sintético si no hay internet.

## 🧪 Ejercicios

**1.** **Acceso simple.** Carga penguins. Obtén la columna `species` con los 3 métodos: `df.species`, `df['species']`, `df.loc[:, 'species']`.

**2.** **loc inclusivo vs iloc exclusivo.** Con index 0..N por default, compara `df.loc[0:5]` vs `df.iloc[0:5]`. ¿Cuántas filas devuelve cada uno?

**3.** **Filtro + columnas seleccionadas.** Pingüinos Adelie machos con bill_length > 40: `df.loc[(df.species=='Adelie') & (df.sex=='male') & (df.bill_length_mm > 40), ['species', 'island', 'bill_length_mm']]`.

**4.** **Asignación segura.** Crea una columna `is_big` que sea True si `body_mass_g > 4500`, usando `.loc`.

**5.** **Provoca y arregla la asignación encadenada.** Ejecuta `df[df.x > 0]['x'] = 0` → aviso y `df` sin cambios. Hazlo con `.loc` → sin aviso.

## 📝 Homework verificable

Notebook que: (a) muestra los 3 métodos de acceso a columna; (b) compara loc vs iloc en slicing con tabla; (c) filtra Adelie machos con bill_length>40 mostrando 3 columnas; (d) reproduce y arregla la asignación encadenada con explicación.

**Criterio de aceptación:** Los filtros producen el subset correcto; la versión con `.loc` no emite warning.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `ChainedAssignmentError` (o `SettingWithCopyWarning` en pandas 2) | Estás asignando sobre un resultado de slicing/filter que podría ser vista o copia. **Fix**: `df.loc[mask, 'col'] = valor` (una sola operación) en vez de `df[mask]['col'] = valor`. |
| `df.loc[0:5]` da 6 filas no 5 | loc es **inclusive end**. Para 5 filas: `df.iloc[0:5]` (exclusivo) o `df.loc[0:4]` (inclusivo, manual). |
| `KeyError` con `.loc[5]` cuando hice `set_index('id')` | El index ya no es 0..N — es la columna `id`. **Fix**: usa `.iloc[5]` para posición, o `.loc[<valor_id_real>]` para etiqueta. |
| Modificar un subset no cambia el original | Pandas 3 usa Copy-on-Write: todo subset se comporta como copia. **Fix**: siempre `.loc` para asignar; si necesitas copia, `.copy()` explícito. |
| `df.col_nueva = x` no crea la columna | Si la columna no existe, asignar como atributo no la crea (si ya existe, sí la actualiza). **Fix**: `df['col1'] = x` siempre. |

## ❓ Preguntas frecuentes

**❓ ¿`loc` o `iloc`?**

**`loc`** cuando el index es semántico (nombres, fechas, ids). **`iloc`** cuando solo importa la posición (top-K por orden, primeros 10, último). Mezclarlos en el mismo código causa confusión.

**❓ ¿Por qué `loc` slicing es inclusivo?**

Decisión histórica: para labels (strings, fechas), incluir el end es lo intuitivo (`'enero':'marzo'` debe incluir marzo). Para enteros default queda raro — usa `iloc` ahí.

**❓ ¿`at` vale la pena vs `loc` para single value?**

Solo en hot loops (>10k iteraciones). Para uso interactivo, `loc` es lo suficientemente rápido y más legible.

**❓ ¿Cómo selecciono múltiples columnas?**

**Lista entre brackets**: `df[['a', 'b', 'c']]` (devuelve DataFrame). Notar el `[[]]`. Un solo `[]` con string devuelve Series.

**❓ ¿`.loc[mask, cols]` o `.query() + [cols]`?**

Ambos válidos. `.loc[mask, cols]` para máscaras computadas; `.query()` para filtros declarativos largos. Misma velocidad para datasets <100k.

## 🔗 Referencias

- VanderPlas, **cap. 3** § 3.3.
- [pandas Indexing user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/indexing.html)
- [SettingWithCopyWarning explained](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/indexing.html#returning-a-view-versus-a-copy)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-023-pandas-indexacion-loc-iloc-at-iat-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-023-pandas-indexacion-loc-iloc-at-iat-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 024 — Pandas: operaciones y alineación](../024-pandas-operaciones-y-alineacion/README.md)
