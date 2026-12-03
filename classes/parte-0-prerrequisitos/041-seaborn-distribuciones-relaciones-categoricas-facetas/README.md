# Clase 041 — Seaborn: distribuciones, relaciones, categóricas, facetas

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 4** § 4.13 *Visualization with Seaborn* · seaborn docs.
> ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno use seaborn cuando aporta sobre matplotlib puro: defaults estéticos, API tipada para DataFrames (`x=`, `y=`, `hue=`, `col=`), distribuciones (`histplot`, `kdeplot`, `displot`), relaciones (`scatterplot`, `lmplot`), categóricas (`boxplot`, `violinplot`, `swarmplot`), y **facetas** (grilla automática por categoría).

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Usar la API moderna** (`figure-level` vs `axes-level`) y elegir la correcta.
2. **Construir un pairplot** para EDA rápido de un DataFrame.
3. **Codificar 3 dimensiones** con `hue`, `style`, `size`.
4. **Hacer facetas** con `col=` y `row=` para grillas automáticas.
5. **Personalizar themes** con `sns.set_theme(style=..., palette=...)`.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | seaborn vs matplotlib | Seaborn es matplotlib + defaults + API tipada para DataFrames. |
| 2 | Figure-level (`displot`, `relplot`, `catplot`) vs axes-level (`histplot`, `scatterplot`, `boxplot`) | Cuándo cada uno. |
| 3 | `hue`, `style`, `size` | Codificar dimensiones extra. |
| 4 | Facetas con `col`, `row` | Grilla automática por categoría. |
| 5 | `pairplot` para EDA | Matriz de scatters. |
| 6 | Themes y paletas | Defaults consistentes. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Tabla larga (*tidy*) | Una fila por observación y una columna por variable. |
| `hue` | Columna que decide el color. |
| Faceta | Un panel por cada valor de una categoría. |
| Axes-level | Función que dibuja en un panel que ya tenés. |
| Figure-level | Función que crea su propia figura y sus paneles. |
| KDE | Curva suave que estima la forma de una distribución. |

**Recorrido de la lección:** el problema → la forma de los datos → lo que Seaborn calcula → distribuciones y grupos → facetas → pairplot → práctica.

### 1. El problema y la intuición

Para comparar tres especies con Matplotlib hay que filtrar cada una, elegir su color, dibujarla y armar la leyenda. Seaborn permite **describir** el gráfico: "aleta en `x`, peso en `y`, color según especie". Es como pedir en un restaurante por el nombre del plato en vez de dictar la receta.

### 2. La forma de la tabla

Seaborn trabaja mejor con tablas largas. Los datos de esta lección son sintéticos, inspirados en pingüinos: no son mediciones reales. `sns.load_dataset("penguins")` baja los reales de internet la primera vez.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
filas = []
for especie, media_aleta, media_masa in [("A", 190, 3700), ("B", 196, 3750), ("C", 217, 5100)]:
    for sexo, extra in [("F", -200), ("M", 200)]:
        aleta = rng.normal(media_aleta, 6, 40)
        masa = media_masa + extra + 25 * (aleta - media_aleta) + rng.normal(0, 250, 40)
        filas.append(pd.DataFrame({"especie": especie, "sexo": sexo,
                                   "aleta": aleta, "masa": masa}))
df = pd.concat(filas, ignore_index=True)
print(df.shape)                                       # (240, 4)
print(df.groupby("especie")["masa"].mean().round(0))
```

Los promedios salen cerca de las medias que usamos para generarlos: C es claramente más pesada.

### 3. Seaborn también resume

Algunas funciones calculan antes de dibujar. `barplot` no muestra filas: por defecto dibuja la **media** de cada grupo y un intervalo de confianza estimado por remuestreo (*bootstrap*). Con los valores `2, 4, 9`, la barra mide `5`.

```python
import matplotlib
matplotlib.use("Agg")                # en Jupyter no hace falta
import matplotlib.pyplot as plt
import seaborn as sns

mini = pd.DataFrame({"g": ["a", "a", "a"], "v": [2, 4, 9]})
fig, ax = plt.subplots()
sns.barplot(data=mini, x="g", y="v", errorbar=None, ax=ax)
print(float(ax.patches[0].get_height()))      # 5.0
plt.close(fig)
```

Antes de interpretar un gráfico de Seaborn, preguntate: ¿esto es un dato o un resumen?

### 4. Distribuciones y comparaciones (axes-level)

Estas funciones aceptan `ax=` y se combinan con las grillas de la clase 037.

```python
fig, axes = plt.subplots(1, 3, figsize=(14, 4), layout="constrained")
sns.histplot(df, x="masa", hue="especie", element="step", ax=axes[0])
sns.boxplot(df, x="especie", y="masa", hue="sexo", ax=axes[1])
sns.scatterplot(df, x="aleta", y="masa", hue="especie", style="sexo", ax=axes[2])
print([ax.get_xlabel() for ax in axes])       # ['masa', 'especie', 'aleta']
plt.close(fig)
```

Las etiquetas salen de los nombres de columna. `hue` y `style` suman variables sin agregar ejes; con más de dos o tres codificaciones, el panel se vuelve difícil de leer.

Un KDE (`sns.kdeplot`) suaviza: cómodo para ver la forma, pero puede extender la curva hacia valores imposibles, como cantidades negativas cuando los datos están cerca de cero.

![Mapa de las funciones de seaborn: tres funciones figure-level y las axes-level que agrupa cada una](img/niveles.svg)

### 5. Facetas (figure-level)

En vez de superponer, se separa: `col` define las columnas y `row` las filas. Con 2 sexos y 3 especies salen `2 × 3 = 6` paneles de 40 filas cada uno.

![Seis paneles: dos filas por sexo y tres columnas por especie, con ejes compartidos](img/facetas.svg)

```python
g = sns.relplot(df, x="aleta", y="masa", col="especie", row="sexo", height=2.5)
print(type(g).__name__, g.axes.shape)         # FacetGrid (2, 3)
g.set_axis_labels("Aleta (mm)", "Masa (g)")
g.figure.suptitle("Datos sintéticos", y=1.02)
plt.close(g.figure)
```

El resultado no es un Axes sino un `FacetGrid`: sus paneles están en `g.axes`. Las funciones figure-level (`relplot`, `displot`, `catplot`) crean su figura, así que no sirven para dibujar en un `ax` tuyo.

### 6. Pairplot y tema

`pairplot` cruza todas las columnas numéricas elegidas: con `k` columnas hay `k × k` posiciones.

```python
with sns.axes_style("whitegrid"):             # tema solo dentro del bloque
    g = sns.pairplot(df, vars=["aleta", "masa"], hue="especie", corner=True)
    print(g.axes.shape)                       # (2, 2)
    plt.close(g.figure)
```

Con `corner=True` no se repite el triángulo superior. `sns.set_theme(...)`, en cambio, cambia los valores globales de la sesión.

### Diagnóstico, uso y puente

| Síntoma | Qué revisar |
|---|---|
| `ValueError` por una columna | Nombre mal escrito; mirá `df.columns`. |
| Aparece una figura vacía de más | Mezclaste una función figure-level con `subplots`. |
| Colores en degradado donde esperabas grupos | La columna de `hue` es numérica; convertila a texto o categoría. |
| Paneles casi vacíos | Demasiadas facetas para pocas filas: contá antes con `value_counts`. |

Usá Seaborn para explorar relaciones y grupos; bajá a Matplotlib para ajustar detalles (siempre es Matplotlib por debajo). En la **clase 042** el color y la posición se usan sobre mapas.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Qué altura tiene la barra de `barplot` para los valores `1, 1, 10`?
2. ¿Cuántos paneles genera `col` con 4 valores y `row` con 3?
3. ¿Cuál está pensada para recibir `ax=`: `histplot` o `displot`?
4. ¿Por qué un pairplot con 10 columnas es difícil de leer?

**Respuestas**

1. `4`, la media.
2. Doce.
3. `histplot`.
4. Son 100 posiciones con paneles diminutos.

### Ideas para llevarte

- Una fila por observación facilita todo.
- Distinguí datos de resúmenes calculados.
- Axes-level para tus grillas; figure-level para facetas.
- `hue` superpone; `col` y `row` separan.

## 📖 Definiciones y características

**Seaborn**
: Wrapper sobre matplotlib con (1) defaults estéticos mejores, (2) API tipada para DataFrames (`x=`, `y=`, `hue=`), (3) plots estadísticos directos (regresión, distribuciones, facetas).

**Figure-level (displot, relplot, catplot)**
: Funciones que crean su propia figura, soportan **facetas** (`col=`, `row=` para grilla automática). Más alto nivel, menos control fino.

**Axes-level (histplot, scatterplot, boxplot)**
: Funciones que dibujan en un `ax` que tú pasas. Más bajo nivel, integran con layouts custom de matplotlib.

**`hue`, `style`, `size`**
: Codifican dimensiones extra: **`hue`** (color por categoría), **`style`** (marker por categoría), **`size`** (tamaño por valor continuo).

**`pairplot`**
: Matriz de scatterplots de todas las parejas de variables numéricas, diagonal con KDE/histograma. EDA visual en una línea.

**Faceta (col/row)**
: Una sub-figura por cada valor de una categórica. `relplot(..., col='species', row='sex')` produce grilla `n_species × n_sex` de plots automática.

## 📂 Dataset / recursos

Palmer Penguins via `sns.load_dataset('penguins')` (lo descarga de internet la primera vez y lo guarda en caché).

## 🧪 Ejercicios

**1.** **Pairplot.** Penguins, color por species. EDA en 1 línea.

**2.** **Scatter con hue + size.** body_mass vs flipper, hue por species, size por bill_length.

**3.** **KDE distribución.** body_mass por species (3 KDE en mismo plot).

**4.** **Boxplot + swarm.** Combinar boxplot con swarm para ver puntos individuales.

**5.** **Facetas.** `sns.relplot(...col='species', row='sex')` para 3×2 = 6 subplots automáticos.

## 📝 Homework verificable

Notebook con penguins: (a) pairplot completo; (b) violin + swarm de body_mass por (species, sex); (c) faceta 2×3 de scatter; (d) tema custom + paleta; (e) decisión documentada: cuándo usar figure-level vs axes-level.

**Criterio de aceptación:** Plots de EDA legibles. Decisiones de hue/style/col justificadas.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Mezclo `sns.set_theme()` con `plt.style.use(...)` | Compiten por los rcParams. **Fix**: elige uno. Si usas seaborn, `sns.set_theme(style='whitegrid')` cubre todo. |
| Figure-level no me deja agregar `ax.set_title()` | Devuelve `FacetGrid`, no axes. **Fix**: `g.set_titles('{col_name}')` o `g.fig.suptitle(...)` para título global; `g.axes_dict` para acceder a subplots. |
| `pairplot` con muchas columnas tarda eternidades | N² scatters; con 20 cols son 400 plots. **Fix**: selecciona subset relevante (`peng[['masa','pico','aleta','species']]`) o usa `corr()` heatmap. |
| `hue` con muchas categorías → leyenda enorme | Default muestra todas las categorías. **Fix**: limita con `hue_order=[5 más relevantes]`, o agrupa las menores en "otros". |
| `sns.scatterplot(...)` no aparece en notebook | La figura no se mostró (típico en un script). **Fix**: llamar `plt.show()` al final. |

## ❓ Preguntas frecuentes

**❓ ¿`seaborn` o `matplotlib` puro?**

**Seaborn** para plots estadísticos rápidos con DataFrame (`hue`, facetas, defaults). **Matplotlib** para control fino, customización extrema, o plots que no son estadísticos.

**❓ ¿Cuándo figure-level vs axes-level?**

**Figure-level** si quieres facetas o el plot es el output completo. **Axes-level** si necesitas integrar con layout custom (subplots manuales).

**❓ ¿`pairplot` o `corrmatrix`?**

**`pairplot`** muestra relaciones visualmente (no lineales, outliers, clusters). **Heatmap de `corr()`** muestra coeficiente Pearson (solo lineal). Complementarios.

**❓ ¿Tema corporativo en seaborn?**

`sns.set_theme(palette=['#0F766E', '#D9A441', '#7C3AED'])` o palette custom: `sns.color_palette('husl', n_colors=5)`. Combina con `style='whitegrid'`.

**❓ ¿Seaborn maneja datasets grandes (>1M)?**

Plots scatter/hist sí. Pairplot con muchas cols se vuelve lento. Para datasets enormes, considera datashader o downsample antes.

## 🔗 Referencias

- VanderPlas, **cap. 4** § 4.13.
- [seaborn user guide](https://seaborn.pydata.org/tutorial.html)
- Waskom, [seaborn paper (JOSS, 2021)](https://joss.theoj.org/papers/10.21105/joss.03021)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-041-seaborn-distribuciones-relaciones-categoricas-facetas-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-041-seaborn-distribuciones-relaciones-categoricas-facetas-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 042 — Visualización geográfica (Plotly / folium)](../042-visualizacion-geografica-plotly-folium/README.md)
