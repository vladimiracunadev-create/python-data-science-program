# Clase 037 — Matplotlib: subplots y gridspec

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 4** § 4.6 *Multiple Subplots*.
> ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno organice múltiples plots en una sola figura — con `plt.subplots(n, m)` para grillas regulares y con `GridSpec` para layouts irregulares (un plot grande + varios pequeños). Crítico para informes y dashboards.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Crear grillas regulares** con `fig, axes = plt.subplots(2, 3, figsize=...)`.
2. **Iterar sobre `axes.flat`** para llenar la grilla con loops.
3. **Compartir ejes** con `sharex=True, sharey=True` para comparar.
4. **Usar `GridSpec`** para layouts irregulares (1 grande + 3 pequeños).
5. **Usar `constrained_layout=True`** en vez de `tight_layout()` (más confiable).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | `plt.subplots(nrows, ncols)` | Grilla regular. |
| 2 | Iterar con `.flat` | Llenar muchos plots en loop. |
| 3 | `sharex`/`sharey` | Comparar con misma escala. |
| 4 | `GridSpec` para layouts irregulares | 1 grande + N pequeños. |
| 5 | `constrained_layout` vs `tight_layout` | El primero es mejor. |
| 6 | `add_subplot` con posiciones custom | Cuando necesitas full control. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Figure | La hoja completa. |
| Axes | Un recuadro de gráfico, con sus propios ejes. |
| Grilla | Filas y columnas imaginarias donde se ubican los Axes. |
| Span | Un Axes que ocupa varias celdas de la grilla. |
| `GridSpec` | La descripción de la grilla, para repartirla a gusto. |
| Layout | El algoritmo que reparte márgenes para que nada se pise. |

**Recorrido de la lección:** el problema → la grilla como matriz → índices y loops → ejes compartidos → celdas combinadas → layout → práctica.

### 1. El problema y la intuición

Para comparar tres grupos podrías hacer tres imágenes sueltas, pero el lector tendría que recordar una mientras mira otra. Es mejor ponerlas juntas. Imaginá una página de álbum con casilleros: `subplots` te da casilleros iguales; `GridSpec` te deja pegar una foto grande que ocupe cuatro.

### 2. La grilla es una matriz

`plt.subplots(2, 3)` devuelve un arreglo de NumPy con forma `(2, 3)`. Se indexa como `axes[fila, columna]`, empezando en cero.

| | columna 0 | columna 1 | columna 2 |
|---|---|---|---|
| fila 0 | `axes[0, 0]` (flat 0) | `axes[0, 1]` (flat 1) | `axes[0, 2]` (flat 2) |
| fila 1 | `axes[1, 0]` (flat 3) | `axes[1, 1]` (flat 4) | `axes[1, 2]` (flat 5) |

La posición plana es `fila · columnas + columna`. Para `axes[1, 1]`: `1·3 + 1 = 4`.

![Grilla de 2 filas por 3 columnas con el índice de fila y columna y la posición plana de cada celda](img/grilla-indices.svg)

```python
import matplotlib
matplotlib.use("Agg")                # en Jupyter no hace falta
import matplotlib.pyplot as plt
import numpy as np

fig, axes = plt.subplots(2, 3, figsize=(10, 6))
print(axes.shape, axes.flat[4] is axes[1, 1])     # (2, 3) True
plt.close(fig)

for forma in [(1, 1), (1, 3), (3, 1)]:
    fig, ax = plt.subplots(*forma)
    print(forma, getattr(ax, "shape", "un solo Axes"))
    plt.close(fig)
```

La salida muestra que con `(1, 1)` recibís un Axes suelto, y con una sola fila o columna, un arreglo de una dimensión `(3,)`. Esa es la causa típica del error "too many indices". Con `squeeze=False` siempre recibís dos dimensiones.

### 3. Llenar la grilla con un loop y compartir ejes

Cinco grupos en una grilla de seis: sobra una celda y conviene apagarla.

```python
rng = np.random.default_rng(42)
grupos = {f"G{i}": rng.normal(10 * i, 3, 100) for i in range(1, 6)}

fig, axes = plt.subplots(2, 3, figsize=(10, 6), sharex=True, sharey=True,
                         layout="constrained")
for ax, (nombre, datos) in zip(axes.flat, grupos.items()):
    ax.hist(datos, bins=np.arange(0, 66, 3))   # mismos cortes para todos
    ax.set_title(nombre)
axes.flat[-1].axis("off")                      # celda sin datos
fig.suptitle("Un histograma por grupo")        # título de toda la figura
print(axes[0, 0].get_xlim() == axes[1, 1].get_xlim())   # True
plt.close(fig)
```

`sharex` y `sharey` hacen que las celdas usen los mismos límites. Así se ve de inmediato que cada grupo está más a la derecha que el anterior. Sin compartir, cada histograma se reencuadra y todos parecen iguales. El costo: si un grupo es mucho más chico, sus barras pueden verse diminutas.

### 4. Celdas combinadas con GridSpec

Queremos un scatter grande con un histograma arriba y otro a la derecha. Pensalo en una grilla de 3 × 3:

- Histograma superior: fila `0`, columnas `0:2`.
- Scatter: filas `1:3`, columnas `0:2`.
- Histograma lateral: filas `1:3`, columna `2`.

Los rangos funcionan como en NumPy: `0:2` incluye 0 y 1.

![Grilla de 3 por 3 dividida en histograma superior, scatter central e histograma lateral](img/gridspec-marginales.svg)

```python
x = rng.normal(0, 1, 500)
y = 0.7 * x + rng.normal(0, 0.5, 500)

fig = plt.figure(figsize=(7, 7), layout="constrained")
gs = fig.add_gridspec(3, 3)
central = fig.add_subplot(gs[1:3, 0:2])
arriba = fig.add_subplot(gs[0, 0:2], sharex=central)    # alineado en x
derecha = fig.add_subplot(gs[1:3, 2], sharey=central)   # alineado en y

central.scatter(x, y, s=10, alpha=0.4)
arriba.hist(x, bins=30)
derecha.hist(y, bins=30, orientation="horizontal")      # barras acostadas
arriba.tick_params(labelbottom=False)                   # no repetir números
derecha.tick_params(labelleft=False)

fig.canvas.draw()                                       # recién acá hay posiciones
c, a = central.get_position(), arriba.get_position()
print(len(fig.axes), np.isclose(c.x0, a.x0), np.isclose(c.width, a.width))
plt.close(fig)
```

Imprime `3 True True`: el histograma superior empieza donde empieza el scatter y mide lo mismo de ancho. Compartir el eje alinea los **datos**; la grilla alinea las **cajas**. Necesitás las dos cosas.

Para layouts con nombres también existe `plt.subplot_mosaic("AA.;BBC;BBC")`: cada letra es un panel y el punto deja un hueco. Se separan las filas con `;`.

### 5. Márgenes: constrained frente a tight

Las etiquetas ocupan espacio fuera de cada recuadro. Sin ajuste pueden pisarse. `layout="constrained"` (equivale a `constrained_layout=True`) calcula el reparto al dibujar y contempla colorbars y `suptitle`. `fig.tight_layout()` es un ajuste más simple que hacés llamando a la función. No mezcles los dos, ni esperes que `subplots_adjust` funcione junto con constrained.

### 6. Diagnóstico, uso y puente

| Síntoma | Qué revisar |
|---|---|
| `IndexError` al usar `axes[0, 1]` | La grilla tiene una sola fila o columna. |
| Todo dibujado en el último panel | Usaste `plt.hist` en lugar de `ax.hist`. |
| Texto encimado | Falta layout, o la figura es chica para tantos paneles. |
| Paneles que no se pueden comparar | Escalas distintas: usá `sharex`/`sharey`. |

Usá `subplots` cuando los paneles son iguales y `GridSpec` o mosaico cuando uno merece más espacio. Si necesitás veinte paneles para contar algo, probablemente conviene resumir antes. En la **clase 038** vas a afinar cada panel con leyendas, barras de color, marcas y anotaciones.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. En `subplots(3, 4)`, ¿qué posición plana tiene `axes[2, 1]`?
2. ¿Qué devuelve `plt.subplots(1, 4)` como segundo valor?
3. ¿Qué celdas toma `gs[0:2, 1:3]`?
4. ¿Por qué un histograma lateral usa `orientation="horizontal"` y `sharey`?

**Respuestas**

1. `2·4 + 1 = 9`.
2. Un arreglo de una dimensión con 4 Axes.
3. Filas 0 y 1, columnas 1 y 2: cuatro celdas.
4. Para que sus intervalos corran por el mismo eje vertical que el scatter y queden alineados.

### Ideas para llevarte

- `axes` es una matriz: fila primero, columna después.
- `axes.flat` sirve para recorrerla sin dos loops.
- Compartir ejes hace honesta la comparación.
- `GridSpec` reparte celdas con los rangos de NumPy.
- Pedí el layout al crear la figura.

## 📖 Definiciones y características

**`plt.subplots(n, m)`**
: Crea figure + grilla regular de n filas × m columnas de axes. Devuelve `(fig, axes)` donde axes es array 2D — itera con `.flat` para llenar.

**`sharex` / `sharey`**
: Comparten escala entre axes del grid. Ideal para comparar distribuciones de la misma magnitud sin distorsión visual.

**`GridSpec`**
: Layout irregular avanzado: define grilla y asigna spans manualmente ("plot grande arriba + 3 pequeños abajo"). Mucho más flexible que `subplots(n, m)`.

**`add_subplot(spec)`**
: Añade un axes a una figure según una posición específica (índice 121, o GridSpec). Útil cuando subplots no alcanza.

**`constrained_layout=True`**
: Algoritmo moderno (no es el default: hay que activarlo) que ajusta spacing automáticamente. Maneja colorbars, leyendas externas, suptitle sin overlap. Recomendado sobre `tight_layout()`.

## 📂 Dataset / recursos

Palmer Penguins (`sns.load_dataset('penguins')` lo descarga de internet la primera vez).

## 🧪 Ejercicios

**1.** **Grilla 2×2.** 4 histogramas de las 4 features numéricas de penguins en una figura.

**2.** **Grilla con loop.** Itera `axes.flat` para plot consistente.

**3.** **`sharey=True`.** 3 boxplots por species lado a lado con misma escala Y.

**4.** **GridSpec irregular.** Un scatter grande (2×2) + 1 hist arriba (1×2) + 1 hist a la derecha (2×1) — marginal histograms.

**5.** **`constrained_layout`.** Compara una figura compleja con `tight_layout()` vs `constrained_layout=True` — observa diferencia.

## 📝 Homework verificable

Notebook con penguins: (a) grilla 2×2 hists; (b) 3 boxplots con sharey; (c) layout GridSpec con scatter central + marginales arriba/derecha; (d) misma figura comparando tight_layout vs constrained_layout.

**Criterio de aceptación:** Sin superposición de labels. Layouts limpios. Marginales alineadas al scatter.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `axes` es array 1D cuando esperaba 2D | Si pides `subplots(1, 3)` o `subplots(3, 1)`, axes es 1D. **Fix**: usa `axes.flat` (siempre 1D) para iterar consistente, o `axes.reshape(-1)`. |
| `subplots(1, 1)` devuelve axes escalar | No es array. **Fix**: si quieres array siempre, `subplots(1, 1, squeeze=False)` (devuelve 2D). O distingue caso 1 vs N. |
| Plots se superponen / labels cortados | Sin `constrained_layout=True` ni `tight_layout()`. **Fix**: `subplots(..., constrained_layout=True)` siempre. |
| `sharey=True` pero un plot tiene escala distinta | Quizás esa subplot necesita un eje secundario: `ax.twinx()`. Mezclar escalas con shared rompe la utilidad. |
| GridSpec con índices confusos | El orden es `gs[fila, col]` igual que NumPy. Spans: `gs[0:2, 1]` = filas 0-1 (excluye 2), columna 1. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo `subplots(n, m)` vs `GridSpec`?**

**Regular**: `subplots`. **Irregular** (un grande + varios pequeños, joint plot, dashboard): `GridSpec`.

**❓ ¿`fig.suptitle` o `ax.set_title` con subplots?**

`suptitle` = título de toda la figura (encima de todos). `ax.set_title` = título por subplot. Combinables.

**❓ ¿Cómo controlo espacio entre subplots?**

`subplots(..., gridspec_kw={'hspace': 0.3, 'wspace': 0.3})` (ratios relativos al tamaño del axes). Con `constrained_layout` suele ser automático.

**❓ ¿`figsize` cómo elegir?**

Para artículos: ancho de columna (típicamente 3.5" para 1 col, 7" para ancho página). Para presentaciones: aspect ratio 16:9 → `(12, 6.75)`.

**❓ ¿`axes.flat` o `axes.flatten()`?**

**`flat`** es iterador (no copia). **`flatten()`** devuelve nuevo array. Para iterar, `flat` ahorra memoria.

## 🔗 Referencias

- VanderPlas, **cap. 4** § 4.6.
- [GridSpec tutorial](https://matplotlib.org/3.10.8/users/explain/axes/arranging_axes.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-037-matplotlib-subplots-y-gridspec-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-037-matplotlib-subplots-y-gridspec-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 038 — Matplotlib: legends, colorbars, ticks, anotaciones](../038-matplotlib-legends-colorbars-ticks-anotaciones/README.md)
