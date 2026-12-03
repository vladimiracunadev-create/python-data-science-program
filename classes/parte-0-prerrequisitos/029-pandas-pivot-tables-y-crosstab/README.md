# Clase 029 — Pandas: pivot tables y crosstab

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 3** § 3.10 *Pivot Tables*.
> ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno construya tablas pivot (estilo Excel) con `pivot_table` y tablas de contingencia con `crosstab`. Son atajos sobre groupby pensados para **resumen×visualización rápida**.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Usar `pivot_table`** con `index`, `columns`, `values`, `aggfunc`.
2. **Añadir totales** con `margins=True`.
3. **Construir tablas de contingencia** con `pd.crosstab` y normalizar (`normalize='all'/'index'/'columns'`).
4. **Diferenciar** `pivot` (sin agregar) vs `pivot_table` (con aggfunc, agrega duplicados).
5. **Visualizar** una pivot como heatmap básico para confirmar patrones.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | `pivot` vs `pivot_table` | pivot no acepta duplicados; pivot_table sí (agrega). |
| 2 | Parámetros: index, columns, values, aggfunc | Análogos a Excel. |
| 3 | `margins=True`: totales | Útil para verificar. |
| 4 | `crosstab`: tabla de contingencia | Counts entre dos categóricas. |
| 5 | `normalize` en crosstab | Proporciones por fila/col/total. |
| 6 | Pivot → heatmap | Detectar patrones visualmente. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Formato largo | Una fila por cada hecho: cada venta, cada medición. |
| Formato ancho | Una tabla resumen donde las categorías pasan a ser columnas. |
| Agregar | Convertir muchos valores en uno: sumar, promediar, contar. |
| `aggfunc` | La función que hace esa agregación. |
| Contingencia | Cuántas veces aparece cada combinación de dos categorías. |

**Recorrido de la lección:** el problema → una pivot calculada a mano → totales → `pivot` frente a `pivot_table` → `crosstab` → diagnóstico → práctica.

### 1. El problema y la intuición

Tenés un registro de ventas, una por fila, y alguien pregunta: «¿cuánto vende en promedio cada tienda en cada mes?». Leer la lista entera no sirve. Necesitás una grilla: tiendas hacia abajo, meses hacia la derecha y un número en cada cruce.

Pensá en ordenar boletas en un casillero. Cada casilla corresponde a una tienda y un mes. Primero repartís las boletas en su casilla y después resumís lo que quedó adentro. Eso es una tabla pivot.

### 2. El mecanismo, a mano

| tienda | mes | monto |
|---|---|---|
| Norte | ene | 10 |
| Norte | ene | 20 |
| Norte | feb | 30 |
| Sur | ene | 40 |
| Sur | feb | 50 |
| Sur | feb | 70 |

Hay que decidir cuatro cosas:

1. `index`: qué va en las filas (`tienda`).
2. `columns`: qué va en las columnas (`mes`).
3. `values`: qué número se resume (`monto`).
4. `aggfunc`: cómo se resume (`"mean"`).

La casilla (Norte, ene) recibe 10 y 20, así que vale `(10 + 20) / 2 = 15`. La casilla (Sur, feb) recibe 50 y 70: vale 60.

![Seis ventas en formato largo convertidas en una tabla pivot de dos por dos](img/pivot-anatomia.svg)

### 3. El mismo ejemplo en código

```python
import pandas as pd

ventas = pd.DataFrame({
    "tienda": ["Norte", "Norte", "Norte", "Sur", "Sur", "Sur"],
    "mes":    ["ene", "ene", "feb", "ene", "feb", "feb"],
    "monto":  [10, 20, 30, 40, 50, 70],
})

# El orden alfabético pondría feb antes que ene: fijamos el orden real
ventas["mes"] = pd.Categorical(ventas["mes"], categories=["ene", "feb"], ordered=True)

promedio = ventas.pivot_table(index="tienda", columns="mes", values="monto",
                              aggfunc="mean", observed=True)
print(promedio)
```

La salida muestra 15 y 30 para Norte, y 40 y 60 para Sur. Escribí siempre `aggfunc`: si lo omitís, pandas promedia, y quien lea el código puede creer que son totales.

La misma tabla sale de `groupby`, que ya conocés de la clase 028:

```python
con_groupby = ventas.groupby(["tienda", "mes"], observed=True)["monto"].mean().unstack()
print(con_groupby)
```

`groupby` arma las casillas y `unstack` sube los meses a las columnas.

### 4. Totales con `margins`

```python
totales = ventas.pivot_table(index="tienda", columns="mes", values="monto",
                             aggfunc="sum", margins=True, margins_name="Total",
                             observed=True)
print(totales)
```

Aparecen una fila y una columna `Total` (sin `margins_name` se llaman `All`). Con suma, los márgenes son 60 para Norte, 160 para Sur, 70 para enero, 150 para febrero y 220 en total. Sirven para controlar: 220 tiene que coincidir con `ventas["monto"].sum()`.

Con `aggfunc="mean"`, el margen **no** es el promedio de las celdas: se calcula sobre las filas originales. En Norte da `(10 + 20 + 30) / 3 = 20`, y no `(15 + 30) / 2 = 22.5`.

### 5. `pivot` no agrega

`pivot` solo reacomoda. Si dos filas van a la misma casilla, no sabe cuál elegir y falla:

```python
try:
    ventas.pivot(index="tienda", columns="mes", values="monto")
except ValueError as error:
    print("Falló:", error)
```

Ese error es útil: avisa que había duplicados. Si esperabas una sola fila por combinación, investigá antes de promediar.

### 6. `crosstab`: contar combinaciones

Cuando no hay nada que sumar y solo querés saber cuántos casos hay en cada cruce, usá `crosstab`:

```python
conteo = pd.crosstab(ventas["tienda"], ventas["mes"])
print(conteo)

por_fila = pd.crosstab(ventas["tienda"], ventas["mes"], normalize="index")
print(por_fila.round(3))
```

Norte tiene 2 ventas en enero y 1 en febrero; Sur, al revés. Con `normalize="index"` cada fila suma 1: en Norte el 66,7 % de las ventas fue en enero.

| `normalize` | Pregunta que responde |
|---|---|
| `"index"` | Dentro de cada tienda, ¿cómo se reparten los meses? |
| `"columns"` | Dentro de cada mes, ¿cómo se reparten las tiendas? |
| `"all"` | ¿Qué parte del total es cada cruce? |

![Mapa de calor de las proporciones por fila de ventas por tienda y mes](img/crosstab-calor.svg)

Un mapa de calor pinta cada celda según su valor. Con dos filas casi no hace falta; con veinte, permite ver patrones de un vistazo. Acompañá siempre las proporciones con los conteos: un 100 % puede salir de un solo caso.

### 7. Diagnóstico, cuándo usarlo y qué sigue

1. **¿Aparece `NaN`?** No hubo filas para ese cruce. Usá `fill_value=0` si ausencia significa cero, como en una suma de ventas. En un promedio, un cero inventaría un dato.
2. **¿Los números parecen chicos o grandes?** Revisá `aggfunc`: `mean`, `sum` y `count` dan tablas muy distintas.
3. **¿Los totales no cierran?** Buscá faltantes en las columnas usadas como `index` o `columns`.
4. **¿La tabla es enorme?** Estás cruzando una columna con demasiados valores distintos; agrupala antes.

Usá una pivot para **leer y comparar**. Para seguir transformando los datos, el formato largo suele ser más cómodo. En la **clase 030** vas a limpiar texto: si «Norte» y «norte » no se unifican antes, la pivot los trata como tiendas distintas.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. En el ejemplo, ¿cuánto vale la casilla (Sur, ene) con `aggfunc="count"`?
2. ¿Por qué `pivot` falló con estos datos?
3. ¿Qué opción de `normalize` hace que cada columna sume 1?
4. Querés el total vendido por tienda y mes, y un cruce no tuvo ventas. ¿Qué agregás?

**Respuestas**

1. 1: hay una sola venta de Sur en enero.
2. Porque (Norte, ene) y (Sur, feb) tienen dos filas cada una.
3. `normalize="columns"`.
4. `aggfunc="sum"` y `fill_value=0`.

### Ideas para llevarte

- Una pivot reparte filas en casillas y resume cada una.
- `pivot_table` agrega; `pivot` solo reacomoda y rechaza duplicados.
- Elegí `aggfunc` de forma explícita.
- `crosstab` cuenta combinaciones; `normalize` define sobre qué total.
- Los márgenes sirven para comprobar que no se perdieron datos.

## 📖 Definiciones y características

**`pivot_table`**
: Resumen tabular estilo Excel: defines `index`, `columns`, `values` y `aggfunc`. Acepta duplicados (agrega). El atajo más usado para reportes.

**`pivot` (sin _table)**
: Variante que NO agrega — falla si hay duplicados en (index, columns). Más estricta; úsala solo cuando garantizas unicidad.

**`crosstab`**
: Tabla de contingencia entre 2 categóricas: counts cruzados. Con `normalize='index'`/`'columns'`/`'all'` muestra proporciones.

**`margins=True`**
: Añade fila/columna de totales al pivot (se llama "All"; se cambia con `margins_name`). Útil para verificar manualmente y para reportes ejecutivos.

**Heatmap de pivot**
: Renderizar el pivot como matriz coloreada (`plt.imshow` o `seaborn.heatmap`) — patrones visuales saltan a la vista.

## 📂 Dataset / recursos

Palmer Penguins. Con `seaborn.load_dataset("penguins")` se descarga la primera vez.

## 🧪 Ejercicios

**1.** **Pivot básico.** Penguins: índice species, columnas sex, valores body_mass mean.

**2.** **Pivot con totales.** Mismo con `margins=True`.

**3.** **Crosstab counts.** Counts species × island.

**4.** **Crosstab normalizado.** Mismo con `normalize='index'` (% por fila).

**5.** **Pivot → heatmap.** Toma un pivot table y plotéala con matplotlib `imshow`.

## 📝 Homework verificable

Notebook con penguins: (a) pivot_table (species × island, mean body_mass); (b) crosstab species × island, count y normalizado; (c) verificación de totales con margins; (d) heatmap simple del pivot.

**Criterio de aceptación:** Pivot con shape correcto; sum de normalize='index' = 1.0 por fila.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `pivot()` lanza `ValueError: Index contains duplicate entries` | Hay duplicados en (index, columns). **Fix**: usa `pivot_table()` con `aggfunc='sum'`/'mean' que agrega los duplicados, o agrega antes con groupby. |
| `pivot_table` da NaN donde no hay datos | Combinaciones (index × columns) sin filas. **Fix**: `fill_value=0` (o el default que tenga sentido). |
| `crosstab` cuenta cosas raras con muchos NaN | Crosstab cuenta filas no-NaN por default. **Fix**: filtra previamente o pasa `dropna=False`. |
| Pivot con cols numéricas float queda feo | Sin `aggfunc` explícito, pandas usa mean. Si querías sum, especificá: `aggfunc='sum'`. |
| Plot del pivot rompe por MultiIndex | Pivot con múltiples niveles de columnas → MultiIndex. **Fix**: aplana con `pivot.columns = ['_'.join(c) for c in pivot.columns]` antes del plot. |

## ❓ Preguntas frecuentes

**❓ ¿`pivot_table` o `groupby` + `unstack`?**

Equivalentes en resultado. **`pivot_table`** es más declarativo, mejor para reportes. **`groupby + unstack`** más componible, mejor en pipelines.

**❓ ¿`crosstab` o `pivot_table` con `aggfunc='count'`?**

Equivalentes para counts. **`crosstab`** tiene API más simple para 2 categóricas. **`pivot_table`** más flexible (varias values, varias funcs).

**❓ ¿Cómo ordeno el pivot?**

Por valores: `pivot.sort_values('col_x', ascending=False)`. Por suma: `pivot.loc[pivot.sum(axis=1).sort_values(ascending=False).index]`.

**❓ ¿Reportes Excel-like exportables?**

`pivot.to_excel('reporte.xlsx')` directo. O `to_csv` para CSV. Para formato fino (colores, formulas), usa `openpyxl` o `xlsxwriter`.

**❓ ¿Cuándo no usar pivot?**

Cuando los datos ya están en formato wide y solo necesitas plot/agregaciones — usar `groupby` directo. Pivot es para transformar long → wide.

## 🔗 Referencias

- VanderPlas, **cap. 3** § 3.10.
- [pandas Pivot guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/reshaping.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-029-pandas-pivot-tables-y-crosstab-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-029-pandas-pivot-tables-y-crosstab-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 030 — Pandas: operaciones vectorizadas sobre strings](../030-pandas-operaciones-vectorizadas-sobre-strings/README.md)
