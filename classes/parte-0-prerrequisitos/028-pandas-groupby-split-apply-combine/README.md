# Clase 028 — Pandas: groupby (split-apply-combine)

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 3** § 3.9 *Aggregation and Grouping*.
> ⏱️ Duración estimada: **90 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno aplique el patrón **split-apply-combine** que es **el** patrón fundamental de análisis tabular: dividir por grupo, aplicar función, recombinar. Saber elegir entre `agg`, `transform`, `filter` y `apply` — cada uno tiene su rol.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Agrupar** por una o más columnas con `groupby` y aplicar agregaciones (`sum`, `mean`, `count`).
2. **Usar `agg` con dict** para distintas funciones por columna: `agg({'a': 'sum', 'b': 'mean'})`.
3. **`transform`** para preservar la shape original (broadcasting del estadístico de grupo).
4. **`filter`** para filtrar grupos enteros según condición.
5. **Diferenciar** los 4 métodos del groupby y elegir el correcto.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Split-apply-combine: el patrón | El más común en análisis tabular. |
| 2 | `agg` (= aggregate) | Reduce a una fila por grupo. |
| 3 | `transform` | Misma shape — útil para imputar/normalizar por grupo. |
| 4 | `filter` | Conserva grupos completos según condición. |
| 5 | `apply`: el más flexible, el más lento | Cuando los 3 anteriores no alcanzan. |
| 6 | Múltiples columnas de agrupación | groupby(['a','b']) → MultiIndex. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Grupo | Las filas que comparten un valor de la clave. |
| Agregar | Reducir varias filas a un número. |
| `transform` | Calcular por grupo y devolver un valor por fila original. |
| `filter` | Conservar o descartar grupos completos. |
| Split-apply-combine | Dividir, aplicar y volver a juntar. |

**Recorrido de la lección:** el problema → el patrón → `agg` → `transform` → `filter` → `apply` → diagnóstico → práctica.

### 1. El problema

«¿Cuánto vendió cada tienda?» no es una pregunta sobre toda la tabla ni sobre una fila: es sobre **subconjuntos**. Podrías filtrar tienda por tienda, pero eso no escala cuando hay cientos.

### 2. La intuición

Es ordenar boletas en montones por tienda, sumar cada montón y anotar los totales en una hoja.

![Las cinco ventas se separan por tienda, se suman y se juntan en una tabla de totales](img/split-apply-combine.svg)

### 3. A mano y en código

Las ventas de A son 10, 20 y 30 (suma 60, media 20). Las de B son 40 y 60 (suma 100, media 50).

```python
import pandas as pd

df = pd.DataFrame({"tienda": list("ABABA"), "venta": [10, 40, 20, 60, 30]})
grupos = df.groupby("tienda")["venta"]
print(grupos.sum().to_dict())    # {'A': 60, 'B': 100}
print(grupos.mean().to_dict())   # {'A': 20.0, 'B': 50.0}
```

`groupby` por sí solo no resume nada: define cómo dividir y espera la operación.

### 4. `agg`: un resumen por grupo

Con *named aggregation* cada resultado se escribe como `nombre=(columna, función)`:

```python
resumen = df.groupby("tienda", as_index=False).agg(
    total=("venta", "sum"), promedio=("venta", "mean"), n=("venta", "size")
)
print(resumen)    # A: 60, 20.0, 3   B: 100, 50.0, 2
```

`as_index=False` deja la clave como columna común, cómodo para un `merge` posterior.

### 5. `transform` y `filter`

![Cantidad de filas que devuelven agg, transform y filter](img/formas.svg)

`transform` repite el estadístico en cada fila de su grupo, así podés comparar cada dato con los suyos:

```python
df["media_tienda"] = grupos.transform("mean")
df["desvio"] = df["venta"] - df["media_tienda"]
print(df["media_tienda"].tolist())   # [20.0, 50.0, 20.0, 50.0, 20.0]
print(df["desvio"].tolist())         # [-10.0, -10.0, 0.0, 10.0, 10.0]
```

La primera venta de B (40) y la primera de A (10) quedan 10 por debajo de **su** tienda, aunque los montos sean muy distintos.

`filter` evalúa una condición por grupo y devuelve las filas originales de los grupos que la cumplen:

```python
fuertes = df.groupby("tienda").filter(lambda g: g["venta"].mean() > 30)
print(fuertes.index.tolist())        # [1, 3]: todas las filas de B
```

No lo confundas con una máscara: `df[df["venta"] > 30]` juzga fila por fila.

### 6. `apply` y varias claves

`apply` sirve cuando el resultado no encaja en lo anterior. A veces hay una alternativa más directa. Para las dos ventas más altas de cada tienda:

```python
top = df.sort_values("venta", ascending=False).groupby("tienda").head(2)
print(top[["tienda", "venta"]].values.tolist())
# [['B', 60], ['B', 40], ['A', 30], ['A', 20]]

rango = df.groupby("tienda")["venta"].apply(lambda s: s.max() - s.min())
print(rango.to_dict())               # {'A': 20, 'B': 20}
```

En pandas 3, `apply` sobre grupos de un DataFrame no le pasa a tu función la columna usada para agrupar.

Con dos claves (`df.groupby(["tienda", "mes"])`) cada combinación es un grupo y el resultado de agregar tiene un MultiIndex (clase 026). Por defecto, las filas cuya clave es `NaN` quedan fuera; `dropna=False` las conserva.

### Varias funciones y grupos con faltantes

Podés pedir varios resúmenes de una columna pasando una lista. Y conviene ver con un ejemplo la diferencia entre contar filas y contar valores:

```python
import numpy as np

datos = pd.DataFrame({"tienda": ["A", "A", "B", None], "venta": [10, np.nan, 40, 5]})
g = datos.groupby("tienda")["venta"]

print(g.agg(["min", "max"]))
print(g.size().to_dict())    # {'A': 2, 'B': 1}
print(g.count().to_dict())   # {'A': 1, 'B': 1}
print(datos.groupby("tienda", dropna=False).size().sum())   # 4
```

La tienda A tiene dos filas pero un solo monto registrado. Y la fila sin tienda desaparece del primer agrupamiento: la suma de los tamaños da 3, no 4. Antes de informar totales por grupo, verificá que coincidan con el total general.

### 7. Diagnóstico y qué sigue

| Lo que ves | Qué revisar |
|---|---|
| `TypeError` al pedir `mean()` | Hay columnas de texto: elegí las numéricas o usá `numeric_only=True`. |
| Faltan filas en los totales | La clave tiene `NaN`. |
| La columna nueva queda llena de `NaN` | Asignaste un resultado de `agg` (indexado por grupo); usá `transform`. |
| `size` y `count` difieren | `count` no cuenta los faltantes. |

Elegí según la forma que querés recibir: un valor por grupo (`agg`), uno por fila (`transform`), menos filas (`filter`). En la **clase 029** vas a cruzar dos claves en forma de tabla con `pivot_table`.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con 1.000 filas y 4 grupos, ¿cuántas filas devuelven `agg` y `transform`?
2. ¿Cómo calculás qué proporción de la venta de su tienda es cada fila?
3. ¿Qué hace `filter(lambda g: len(g) >= 3)` con el ejemplo?
4. ¿Qué diferencia hay entre `size` y `count`?

**Respuestas**

1. 4 y 1.000.
2. `df["venta"] / df.groupby("tienda")["venta"].transform("sum")`.
3. Conserva las tres filas de A y descarta B.
4. `size` cuenta filas; `count` cuenta valores no faltantes.

### Ideas para llevarte

- Agrupar es dividir, aplicar y combinar.
- La forma de salida indica qué método usar.
- `transform` sirve para comparar cada fila con su grupo.
- Dejá `apply` para lo que no cubren las demás herramientas.

## 📖 Definiciones y características

**Split-apply-combine**
: Patrón: (1) **split** divide datos por valor de columna(s) → grupos; (2) **apply** ejecuta función en cada grupo; (3) **combine** junta resultados. El más usado en análisis tabular.

**`agg` (= aggregate)**
: Reduce cada grupo a una fila (sum, mean, count, std). Acepta función nombrada, lista de funciones, o dict por columna: `agg({'a': 'sum', 'b': ['min','max']})`.

**`transform`**
: Aplica función por grupo PERO mantiene la shape original (broadcastea resultado a cada fila). Ideal para z-score por grupo, imputación por grupo, ratios.

**`filter` (groupby)**
: Filtra **grupos completos** (no filas) según una condición. `g.filter(lambda x: len(x) > 100)` mantiene solo grupos con >100 filas.

**`apply` (groupby)**
: El más flexible y el más lento. Cualquier función custom por grupo (puede devolver Series, DataFrame, escalar). Úsalo solo cuando agg/transform/filter no alcanzan.

**Named aggregation**
: Sintaxis pandas 0.25+: `g.agg(total=('monto', 'sum'), n=('id', 'count'))`. Más legible que el dict tradicional, permite renombrar en el mismo paso.

## 📂 Dataset / recursos

Palmer Penguins (groupby por species y/o sex).

## 🧪 Ejercicios

**1.** **Agg básico.** Penguins agrupado por species: media de cada feature numérica.

**2.** **Agg con dict.** Por species: mean de bill_length, max de body_mass, count de filas.

**3.** **Transform: z-score por grupo.** Crea columna `mass_z` = z-score de body_mass dentro de su species.

**4.** **Filter: solo grupos grandes.** Conserva solo species con >100 individuos.

**5.** **Apply custom.** Por species, devuelve el pingüino con mayor body_mass (un DataFrame por grupo).

## 📝 Homework verificable

Notebook con penguins: (a) agg múltiple por (species, sex); (b) transform z-score por species; (c) filter species con n>50; (d) apply que devuelva el top-3 más pesado por species; (e) tabla `groupby.size()` por sex × island.

**Criterio de aceptación:** z-score por grupo tiene media ≈ 0 y std ≈ 1 dentro de cada species.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `g.apply(...)` avisa o falla por `include_groups` | Pandas 2.2 avisa; en pandas 3 la función ya no recibe la columna de agrupación e `include_groups=True` da error. **Fix**: no dependas de esa columna dentro de la función. |
| `g.mean()` lanza `TypeError` | Hay columnas no numéricas (pandas 2+ ya no las descarta solo). **Fix**: `g.mean(numeric_only=True)` o selecciona columnas: `g[['a','b']].mean()`. |
| `g['col'].transform(...)` da `ValueError` por el largo del resultado | Tu función devolvió shape distinta a la entrada. **Fix**: `transform` requiere shape igual. Usa `apply` si necesitas más libertad. |
| Resultado de `g.agg(...)` tiene MultiIndex en columnas y es engorroso | Lista de funciones por columna → MultiIndex automático. **Fix**: usa named aggregation: `g.agg(total=('x', 'sum'))`. |
| `groupby(col).size()` vs `count()` dan resultados distintos | **`size`**: número de filas por grupo (incluye NaN). **`count`**: número de NON-NaN por columna. Para 'cuántas filas hay', siempre `size()`. |

## ❓ Preguntas frecuentes

**❓ ¿`agg`, `transform`, `filter` o `apply`?**

**`agg`**: reduces a 1 fila por grupo (resumen). **`transform`**: mantienes shape original (z-score). **`filter`**: excluyes grupos enteros. **`apply`**: lo demás, asumiendo overhead.

**❓ ¿Cómo agrego columnas usando agg + named?**

`g.agg(total=('monto', 'sum'), avg=('monto', 'mean'), n=('id', 'count')).reset_index()`. Tres columnas nombradas en una sola operación.

**❓ ¿`groupby([a, b]).agg(...).reset_index()` o `as_index=False`?**

Equivalentes. `as_index=False` evita el `reset_index()` posterior. Para encadenar con merge/concat, `as_index=False` es más limpio.

**❓ ¿Cómo agrupo por una expresión derivada?**

Pasa Series directa: `df.groupby(df['fecha'].dt.year)`. O crea columna temporal: `df.groupby(df['fecha'].dt.year.rename('año'))`.

**❓ ¿groupby es lento con miles de grupos?**

Con N=1M filas y K=1000 grupos, debería ser <1s. Si es más lento, posibles causas: agg con función custom Python (no built-in), keys con dtype `object` (string), o el costo de ordenar las claves. Usa `sort=False` si no necesitas orden.

## 🔗 Referencias

- VanderPlas, **cap. 3** § 3.9.
- [pandas groupby user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/groupby.html)
- Wickham, ["The split-apply-combine strategy for data analysis"](https://www.jstatsoft.org/article/view/v040i01) (J Stat Software, 2011).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-028-pandas-groupby-split-apply-combine-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-028-pandas-groupby-split-apply-combine-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 029 — Pandas: pivot tables y crosstab](../029-pandas-pivot-tables-y-crosstab/README.md)
