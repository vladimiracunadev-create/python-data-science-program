# Clase 026 — Pandas: MultiIndex

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 3** § 3.6 *Hierarchical Indexing*.
> ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno use índices jerárquicos (MultiIndex) cuando hay estructura natural en los datos (país × ciudad, año × mes, sector × empresa). Saber cuándo aporta vs cuándo complica — el 80% del tiempo en data science aplanado es mejor.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Crear MultiIndex** desde tuplas, arrays, producto cartesiano (`from_product`).
2. **Indexar** con `.loc[(nivel1, nivel2)]` y `.loc[:, ('grupo', 'col')]`.
3. **Aplanar y reconstruir** con `unstack()`, `stack()`, `reset_index()`.
4. **Decidir** cuándo MultiIndex aporta (groupby con múltiples claves devuelve uno automáticamente) y cuándo es más legible aplanar.
5. **Renombrar niveles** con `rename(level=...)` y reordenarlos con `swaplevel`.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | MultiIndex: motivación | Datos con jerarquía natural. |
| 2 | Construcción: tuples, arrays, from_product | 3 formas comunes. |
| 3 | Indexación: tuple selector | `.loc[('A', 2024)]`. |
| 4 | `stack` / `unstack` — pivot rápido | Mover niveles entre filas y columnas. |
| 5 | groupby + multiindex resultado | groupby con 2+ claves devuelve MultiIndex. |
| 6 | Cuándo aplanar | Para CSV de salida, plot, scikit-learn. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| MultiIndex | Index con varios niveles. |
| Nivel | Cada capa de etiquetas, por ejemplo `pais` o `año`. |
| Tupla | Grupo ordenado de valores: `("Chile", 2024)`. |
| Formato largo | Una fila por cada combinación. |
| Formato ancho | Las categorías de un nivel repartidas en columnas. |

**Recorrido de la lección:** el problema → construir → seleccionar → `unstack` y `stack` → agrupar y aplanar → diagnóstico → práctica.

### 1. El problema

Tenés ventas por país **y** por año. Ni el país ni el año identifican solos una fila: «Chile» aparece varias veces y «2024» también. La identidad es el par.

### 2. La intuición

Es como carpetas dentro de carpetas: primero abrís el país y adentro encontrás los años.

![Árbol de dos niveles: país y, dentro de cada país, año con sus ventas](img/jerarquia.svg)

### 3. Construirlo

`from_product` arma todas las combinaciones: 2 países × 2 años = 4 filas.

```python
import pandas as pd

idx = pd.MultiIndex.from_product([["Chile", "Perú"], [2024, 2025]], names=["pais", "año"])
ventas = pd.Series([10, 12, 7, 9], index=idx, name="ventas")
print(ventas)
print(ventas.index.nlevels, len(ventas))   # 2 4
```

Si no están todas las combinaciones, usá `from_tuples`. Y lo habitual con datos reales es partir de columnas:

```python
plano = pd.DataFrame({"pais": ["Perú", "Chile"], "año": [2024, 2024], "ventas": [7, 10]})
print(plano.set_index(["pais", "año"]).sort_index())
```

Poner `names` vale la pena: después podés decir `level="año"` en vez de `level=1`.

### 4. Seleccionar

```python
print(ventas.loc["Chile"].to_dict())            # {2024: 10, 2025: 12}
print(ventas.loc[("Perú", 2025)])               # 9
print(ventas.xs(2024, level="año").to_dict())   # {'Chile': 10, 'Perú': 7}
```

- Con el primer nivel solo, obtenés todo lo que hay dentro.
- Con la tupla completa, un único dato.
- Para filtrar por un nivel **interior**, `xs` (*cross-section*) es muy legible.

En un DataFrame escribí la tupla entre paréntesis y la columna aparte: `df.loc[("Perú", 2025), "ventas"]`. Así queda claro qué es fila y qué es columna.

### 5. De largo a ancho y vuelta

![unstack convierte el nivel año en columnas y stack lo devuelve al index](img/unstack.svg)

```python
ancho = ventas.unstack("año")
print(ancho)
print(ancho.sum(axis=1).to_dict())             # total por país: {'Chile': 22, 'Perú': 16}
print(ancho.stack().tolist())                  # [10, 12, 7, 9]
```

A mano: Chile suma `10 + 12 = 22` y Perú `7 + 9 = 16`. En formato ancho, comparar años es restar columnas:

```python
print((ancho[2025] - ancho[2024]).to_dict())   # {'Chile': 2, 'Perú': 2}
```

La ida y vuelta es exacta acá porque no faltan combinaciones. Si faltara alguna, `unstack` pondría `NaN` en ese hueco y esa columna entera pasaría a decimales.

### 6. Aparece solo: agrupar por dos columnas

```python
crudo = pd.DataFrame({"pais": ["Chile", "Chile", "Perú", "Chile"],
                      "año": [2024, 2024, 2024, 2025], "ventas": [4, 6, 7, 12]})
total = crudo.groupby(["pais", "año"])["ventas"].sum()
print(type(total.index).__name__)     # MultiIndex
print(total.reset_index())            # vuelve a columnas comunes
```

Las dos filas de Chile en 2024 se suman (`4 + 6 = 10`). Este agrupamiento es el tema de la clase 028.

### Elegir y ordenar niveles

Para varios países o un tramo, `loc` acepta una lista o un *slice* en el primer nivel. Para cambiar cuál nivel va primero está `swaplevel`, que conviene acompañar con `sort_index` para que las etiquetas iguales queden juntas:

```python
print(ventas.loc[["Perú"]])                       # conserva los dos niveles
por_año = ventas.swaplevel().sort_index()
print(por_año.index.names)                        # ['año', 'pais']
print(por_año.loc[2025].to_dict())                # {'Chile': 12, 'Perú': 9}
print(ventas.groupby(level="pais").sum().to_dict())   # {'Chile': 22, 'Perú': 16}
```

Compará la primera línea con `ventas.loc["Perú"]`: al pedir una lista, el nivel `pais` se mantiene; al pedir un solo valor, desaparece. La última línea muestra que también podés agrupar por un nivel sin convertirlo antes en columna.

### 7. Diagnóstico, cuándo usarlo y qué sigue

| Lo que ves | Qué hacer |
|---|---|
| `Index contains duplicate entries` al hacer `unstack` | Hay combinaciones repetidas: agregá primero. |
| Error o aviso de rendimiento al pedir un tramo | Ordená con `sort_index()`. |
| `KeyError` | Revisá el orden de los niveles en `df.index.names`. |
| Una herramienta no maneja bien el index | Aplaná con `reset_index()`. |

Usá MultiIndex para explorar datos jerárquicos y alternar entre largo y ancho. Para guardar en CSV, graficar o entrenar modelos suele ser más claro tener columnas comunes. En la **clase 027** vas a combinar tablas distintas.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con 3 países y 4 años completos, ¿cuántas filas hay en largo? ¿Y qué forma tiene tras `unstack("año")`?
2. ¿Cómo obtenés las ventas de 2025 de todos los países?
3. ¿Qué diferencia hay entre `set_index` y `groupby` con dos columnas?
4. ¿Qué aparece tras `unstack` si un país no tiene datos de un año?

**Respuestas**

1. 12 filas; 3 filas por 4 columnas.
2. `ventas.xs(2025, level="año")`.
3. `set_index` solo mueve columnas al index; `groupby` además permite resumir filas.
4. Un `NaN`.

### Ideas para llevarte

- Un MultiIndex identifica cada fila con una tupla.
- Nombrá los niveles.
- `unstack` ensancha; `stack` alarga.
- `reset_index` es la salida cuando la jerarquía estorba.

## 📖 Definiciones y características

**`MultiIndex`**
: Índice jerárquico con N niveles. Cada fila identificada por tupla de N labels (`('España', 2024)`). Útil cuando los datos tienen estructura natural (país→ciudad, año→mes).

**Nivel (level)**
: Cada "capa" del MultiIndex. Se referencia por nombre (`level='año'`) o posición (`level=0`). Útil en operaciones como `unstack(level=...)`.

**`stack` / `unstack`**
: Mueven niveles entre filas y columnas. **`unstack`** sube un nivel del index a columnas (long→wide). **`stack`** baja un nivel de columnas al index (wide→long). Reversibles.

**`xs` (cross-section)**
: Slice por un valor en un nivel: `df.xs(2024, level='año')`. Más limpio que indexar con tuplas parciales.

**Aplanar (flatten)**
: Convertir MultiIndex a Index plano: `df.reset_index()` (vuelve a default 0..N) o `df.index = ['_'.join(map(str, t)) for t in df.index]` (concatena niveles).

## 📂 Dataset / recursos

Sintético: ventas por país/año.

## 🧪 Ejercicios

**1.** **Construye desde tuplas.** Crea DataFrame con index `[(España, 2023), (España, 2024), (Chile, 2023), (Chile, 2024)]` y 2 cols ventas/clientes.

**2.** **`from_product`.** Mismo con `pd.MultiIndex.from_product([paises, años])`.

**3.** **Acceso jerárquico.** `df.loc['España']`, `df.loc[('España', 2024)]`. Compara con `df.xs(2024, level=1)` para slice por nivel.

**4.** **`unstack` y `stack`.** Convierte tu MultiIndex en wide (años como columnas) y de vuelta.

**5.** **groupby produce MultiIndex.** Carga penguins, agrupa por `(species, sex)` y agrega `mean()`. Aplana con `reset_index()`.

## 📝 Homework verificable

Notebook con ventas trimestre×región sintéticas (4 trimestres × 3 regiones × 2 años): (a) construir con `from_product`; (b) acceso a un trimestre específico; (c) total por región (unstack); (d) groupby penguins por (species, sex) → MultiIndex → aplanar.

**Criterio de aceptación:** MultiIndex con shape correcto; unstack/stack reversibles.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `df.loc['España', 2024]` es ambiguo de leer | Puede significar (nivel 0, nivel 1) o (fila, columna). **Fix**: escribe la tupla y las columnas aparte: `df.loc[('España', 2024), :]`. |
| `unstack()` lanza `ValueError: Index contains duplicate entries` | Tienes filas duplicadas en (index, columns) → no se puede pivotar. **Fix**: agrega antes (`groupby` con sum/mean) o usa `pivot_table`. |
| `groupby([a, b]).sum()` devuelve cosa extraña con MultiIndex | Es **correcto**: groupby con N keys devuelve MultiIndex. **Si quieres DataFrame plano**: `.reset_index()` después. |
| Plot ignora niveles del MultiIndex | matplotlib/seaborn esperan columnas planas. **Fix**: aplana con `reset_index()` o `unstack()` antes de plotear. |
| `sort_index()` ordena raro con MultiIndex | Default ordena por todos los niveles. Para ordenar por uno específico: `sort_index(level='año')` o `sort_values('col')` si tienes una columna de criterio. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo MultiIndex aporta vs cuándo complica?**

**Aporta** en análisis interactivo con slicing por nivel frecuente. **Complica** para export a CSV, plot, sklearn — aplana ahí.

**❓ ¿`set_index([a, b])` vs `groupby([a, b])`?**

`set_index` solo mueve cols al index (sin agregar). `groupby` colapsa filas por las cols (con sum/mean/agg). Diferentes operaciones.

**❓ ¿Cómo evito MultiIndex en groupby?**

`groupby([a, b], as_index=False)` devuelve DataFrame plano directamente. O `.reset_index()` después.

**❓ ¿`stack(future_stack=True)` qué significa?**

En pandas 2.1+ activa la nueva implementación de `stack`, que trata los NaN distinto. En pandas 3 ya es el default y no hace falta pasarlo.

**❓ ¿Performance MultiIndex vs Index plano?**

MultiIndex tiene overhead. Para datasets grandes (>1M filas) con acceso intenso, aplana al final del pipeline.

## 🔗 Referencias

- VanderPlas, **cap. 3** § 3.6.
- [pandas MultiIndex user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/advanced.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-026-pandas-multiindex-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-026-pandas-multiindex-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 027 — Pandas: concat, merge, join](../027-pandas-concat-merge-join/README.md)
