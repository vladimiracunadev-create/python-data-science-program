# Clase 035 — Matplotlib: anatomía figura/axes

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 4** § 4.1 *Visualization with Matplotlib*.
> ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno entienda la **jerarquía de objetos** de matplotlib (Figure → Axes → Artist) y use la **API orientada a objetos** (`fig, ax = plt.subplots()`) en vez del interfaz pyplot estilo MATLAB. Esto es lo que separa gráficos publicables de notebooks de cualquier curso introductorio.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Explicar** la jerarquía Figure → Axes → Artist y por qué la API OO es preferible.
2. **Crear** una figura con `fig, ax = plt.subplots(figsize=(8, 4))` y configurar título, ejes, leyenda.
3. **Guardar** una figura a PNG/SVG/PDF con DPI controlado.
4. **Cerrar figuras** explícitamente para liberar memoria en notebooks que generan muchas.
5. **Configurar defaults** con `plt.rcParams` (font, line width, colors).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Figure (canvas) → Axes (gráfico) → Artist (elementos) | Modelo mental. |
| 2 | pyplot vs OO API | `plt.plot` (state-based) vs `ax.plot` (explícito). |
| 3 | `fig, ax = plt.subplots()` | El patrón canónico. |
| 4 | `fig.savefig` y formatos | PNG raster vs SVG/PDF vector. |
| 5 | Liberar memoria: `plt.close(fig)` | Importante en loops. |
| 6 | `plt.rcParams` y stylesheets | Defaults globales. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Figure | El lienzo completo, lo que se guarda en un archivo. |
| Axes | Un gráfico dentro del lienzo, con sus ejes. |
| Axis | Un eje concreto, el X o el Y. |
| Artist | Cualquier elemento dibujable: línea, texto, leyenda. |
| Tick | Cada marca numerada de un eje. |

**Recorrido de la lección:** el problema → las partes → un gráfico completo → dos Axes → guardar y cerrar → estilo global → diagnóstico → práctica.

### 1. El problema y la intuición

Con `plt.plot(x, y)` aparece un gráfico enseguida. El problema llega después: hay dos gráficos y no sabés a cuál le estás cambiando el título, porque pyplot actúa sobre el «gráfico actual».

Pensá en una pared con cuadros. La pared es la `Figure`; cada cuadro es un `Axes`; lo pintado en cada cuadro son los `Artist`. En la API orientada a objetos le hablás al cuadro por su nombre.

![Figura rotulada con el lienzo, el gráfico, una línea, la leyenda y las marcas del eje X](img/anatomia.svg)

Ojo con los nombres: `Axes` es **un** gráfico completo, aunque en inglés suene a plural de *axis*. `ax.xaxis` y `ax.yaxis` son sus ejes.

### 2. Un gráfico, paso a paso

Vamos a graficar ventas `10, 14, 13, 20` para los meses 1 a 4:

1. Crear el lienzo y el gráfico.
2. Dibujar los datos y darles un `label`.
3. Poner título y nombres de ejes, con unidades.
4. Agregar la leyenda.

```python
import matplotlib
matplotlib.use("Agg")            # dibuja sin abrir ventanas; en Jupyter no hace falta
import matplotlib.pyplot as plt

meses = [1, 2, 3, 4]
ventas = [10, 14, 13, 20]

fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
(linea,) = ax.plot(meses, ventas, marker="o", label="ventas")
ax.set_title("Ventas por mes")
ax.set_xlabel("Mes")
ax.set_ylabel("Ventas (miles)")
ax.set_xticks(meses)
ax.legend()

print(type(fig).__name__, type(ax).__name__, type(linea).__name__)
print(fig.get_size_inches())
```

`figsize` se mide en pulgadas. `layout="constrained"` acomoda los elementos para que no se corten ni se pisen. `ax.plot` devuelve la lista de líneas creadas; `(linea,)` toma la única.

Como cada elemento es un objeto, podés cambiarlo después de dibujarlo:

```python
linea.set_linewidth(3)
ax.grid(True, alpha=0.3)
print(linea.get_linewidth(), ax.get_title())
print(len(fig.axes), len(ax.lines))
plt.close(fig)
```

**Cómo saber qué método usar.** En el objeto `ax`, muchos nombres llevan el prefijo `set_`: `plt.title` se convierte en `ax.set_title`, `plt.xlabel` en `ax.set_xlabel` y `plt.xlim` en `ax.set_xlim`. En cambio, los métodos que dibujan se llaman igual: `ax.plot`, `ax.scatter`, `ax.bar`. Y lo que afecta al archivo completo, como guardar o poner un título general, pertenece a `fig`.

### 3. Una Figure con dos Axes

```python
fig, (izq, der) = plt.subplots(1, 2, figsize=(8, 3), layout="constrained")
izq.plot(meses, ventas)
izq.set_title("Evolución")
der.bar(meses, ventas)
der.set_title("Comparación")
fig.suptitle("Las mismas ventas, dos vistas")

print([a.get_title() for a in fig.axes])
plt.close(fig)
```

`set_title` pertenece a cada gráfico y `suptitle`, a la figura entera.

![Árbol con una Figure que contiene dos Axes, cada uno con ejes, datos y textos](img/jerarquia.svg)

### 4. Guardar

PNG guarda una grilla de píxeles. El tamaño en píxeles es pulgadas por `dpi`: 8 × 4 pulgadas a 100 dpi son 800 × 400. SVG y PDF guardan líneas y textos como vectores, que se pueden ampliar sin pixelarse.

```python
import io

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(meses, ventas)

for dpi in (100, 300):
    memoria = io.BytesIO()           # un "archivo" en memoria
    fig.savefig(memoria, format="png", dpi=dpi)
    memoria.seek(0)
    imagen = plt.imread(memoria, format="png")
    print(dpi, imagen.shape[1], "x", imagen.shape[0])

vector = io.BytesIO()
fig.savefig(vector, format="svg")
print(b"<svg" in vector.getvalue())
plt.close(fig)
```

En tu proyecto usarías `fig.savefig("ventas.png", dpi=300)`. La opción `bbox_inches="tight"` recorta o amplía los márgenes según el contenido, así que el tamaño final deja de ser exactamente el calculado. Guardá **antes** de cerrar, y en scripts antes de `plt.show()`.

### 5. Cerrar figuras

pyplot conserva una referencia a cada figura abierta. En un bucle, eso acumula memoria:

```python
for numero in range(20):
    fig, ax = plt.subplots()
    ax.plot(meses, ventas)
    plt.close(fig)

print(len(plt.get_fignums()))   # 0
```

### 6. Estilo global o temporal

`rcParams` guarda los valores por defecto. Con `rc_context` el cambio dura solo dentro del bloque:

```python
antes = plt.rcParams["lines.linewidth"]
with plt.rc_context({"lines.linewidth": 4, "font.size": 14}):
    fig, ax = plt.subplots()
    (linea,) = ax.plot(meses, ventas)
    print(linea.get_linewidth())
    plt.close(fig)
print(plt.rcParams["lines.linewidth"] == antes)
```

Es útil para que un ajuste no contamine los gráficos siguientes.

### 7. Diagnóstico, cuándo usarlo y qué sigue

1. **¿Gráfico en blanco al guardar?** Quizá guardaste otra figura o lo hiciste después de `show`.
2. **¿Textos cortados?** Usá `layout="constrained"`.
3. **¿El título quedó en otro panel?** Reemplazá llamadas a `plt` por el `ax` correcto.
4. **¿Advertencia por demasiadas figuras?** Falta `plt.close`.

Para una mirada rápida, `plt.plot` alcanza. Cuando haya varios paneles, funciones reutilizables o archivos para entregar, usá `fig` y `ax`. En la **clase 036** vas a elegir el tipo de gráfico según la pregunta.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Qué objeto tiene el método `savefig` que usamos: `fig` o `ax`?
2. ¿Cuántos píxeles tiene un PNG de 5 × 3 pulgadas a 200 dpi, sin recorte?
3. ¿Cómo ponés el título de un solo panel?
4. ¿Por qué cerrar figuras en un bucle?

**Respuestas**

1. `fig`.
2. 1.000 × 600.
3. Con `ax.set_title(...)`.
4. Porque pyplot las mantiene en memoria.

### Ideas para llevarte

- Figure contiene Axes; Axes contiene Artists.
- Guardá `fig` y `ax` y hablales directamente.
- Un buen gráfico dice qué se mide y en qué unidades.
- PNG son píxeles; SVG y PDF, vectores.
- Cerrá lo que abrís.

## 📖 Definiciones y características

**Figure**
: El canvas/lienzo completo (ventana, archivo PNG). Una Figure contiene N Axes.

**Axes**
: Un gráfico individual con sus ejes X/Y, ticks, labels, leyenda. Aunque en inglés es el plural de *axis*, en matplotlib nombra **un** objeto: 'el rectángulo donde se dibuja'.

**Artist**
: Todo lo dibujado: lines (Line2D), puntos (PathCollection), texto, leyenda. Cada element es un Artist con propiedades modificables.

**API OO vs pyplot**
: **OO**: `fig, ax = plt.subplots(); ax.plot(...)` — explícito, escalable. **pyplot**: `plt.plot(...)` — estilo MATLAB, estado global, menos predecible. Usa OO siempre.

**`rcParams`**
: Dict global con defaults de matplotlib: `plt.rcParams['figure.figsize'] = (10, 5)`. Modificar afecta todos los plots subsiguientes hasta reset.

## 📂 Dataset / recursos

Sintético: serie temporal corta + scatter. Sin descarga.

## 🧪 Ejercicios

**1.** **Hello world.** Crea figura 8×4, plot de `y = sin(x)` para `x ∈ [0, 2π]`. Título, xlabel, ylabel.

**2.** **Dos líneas en un axes.** Misma figura: `sin(x)` y `cos(x)` con colores distintos y leyenda.

**3.** **Guarda 3 formatos.** Mismo plot a PNG (100 DPI), PNG (300 DPI), SVG. Compara tamaños.

**4.** **Loop sin leak.** Genera 20 plots en loop. Cierra cada uno con `plt.close(fig)`. Verifica que `len(plt.get_fignums())` queda en 0.

**5.** **rcParams.** Cambia `font.size` y `lines.linewidth` para tu sesión. Verifica el efecto.

## 📝 Homework verificable

Notebook: (a) figura `sin/cos` con todos los elementos (título, labels, leyenda, grid); (b) guardar PNG@300dpi y SVG; (c) generar 50 plots en loop sin memory leak; (d) demo de rcParams modificados.

**Criterio de aceptación:** Plot publicable (labels, leyenda, tamaño razonable). Loop deja 0 figuras abiertas.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Mi notebook se llena de memoria al hacer muchos plots | Cada `plt.subplots()` deja Figure abierta. **Fix**: `plt.close(fig)` después de mostrar/guardar, o `plt.close('all')` periódicamente. |
| `savefig('out.png')` da PNG con fondo no deseado | Por defecto usa el color de la figura y no es transparente; revisá el estilo activo. **Fix**: `fig.savefig('out.png', facecolor='white', transparent=False)`. |
| Labels cortados al guardar | Bounding box no incluye text fuera del axes. **Fix**: `bbox_inches='tight'` en savefig o `constrained_layout=True` en subplots. |
| `plt.plot(x, y)` no muestra nada en notebook | Falta `%matplotlib inline` (default suele estarlo). En scripts standalone: `plt.show()` al final. |
| Texto en español sale mal | La fuente por defecto (DejaVu Sans) sí tiene tildes y ñ: suele ser otra fuente configurada o un archivo leído con la codificación equivocada. **Fix**: `plt.rcParams['font.family'] = 'DejaVu Sans'` y `encoding='utf-8'` al leer. |

## ❓ Preguntas frecuentes

**❓ ¿`fig, ax = plt.subplots()` o `fig = plt.figure(); ax = fig.add_subplot()`?**

`subplots()` es el shortcut más usado. Da figure + axes en una línea, devuelve grid si pasas (n, m). El segundo es más explícito y útil para layouts custom (GridSpec).

**❓ ¿PNG, SVG o PDF?**

**PNG** para web/presentaciones (raster, DPI fijo). **SVG** para documentos editables / publicación (vector, escala infinita). **PDF** para LaTeX (también vector).

**❓ ¿Cuándo `constrained_layout=True` vs `tight_layout()`?**

**`constrained_layout=True`** (al crear figure): más nuevo, más confiable, maneja colorbars y leyendas externas mejor. **`tight_layout()`** (después): legacy, falla con elementos no estándar.

**❓ ¿Por qué mi plot se ve diferente entre script y notebook?**

Backend distinto: notebook usa `inline`, script usa `QtAgg`/`TkAgg`. DPI y tamaño cambian. Para consistencia: `plt.rcParams['figure.dpi'] = 100` explícito.

**❓ ¿Está bien usar `plt.plot()` directo?**

Para 1 plot rápido en notebook, OK. Para cualquier cosa más compleja (subplots, savefig, reutilizable), siempre API OO.

## 🔗 Referencias

- VanderPlas, **cap. 4** § 4.1.
- [matplotlib quick start](https://matplotlib.org/3.10.8/users/explain/quick_start.html)
- [Anatomy of a figure (matplotlib gallery)](https://matplotlib.org/3.10.8/gallery/showcase/anatomy.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-035-matplotlib-anatomia-figura-axes-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-035-matplotlib-anatomia-figura-axes-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 036 — Matplotlib: line, scatter, bar, histogram, boxplot](../036-matplotlib-line-scatter-bar-histogram-boxplot/README.md)
