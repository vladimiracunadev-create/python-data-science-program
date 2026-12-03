# Clase 040 — Matplotlib: 3D plotting

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 4** § 4.12 *Three-Dimensional Plotting in Matplotlib*.
> ⏱️ Duración estimada: **45 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno sepa cuándo (raramente) usar 3D y cómo hacerlo bien: scatter 3D, superficies (`plot_surface`), wireframes y contornos. Spoiler: la mayoría de las veces un buen 2D + color comunica mejor.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Crear axes 3D** con `projection='3d'`.
2. **Scatter, line, surface, wireframe, contour** en 3D.
3. **Controlar ángulo de vista** con `ax.view_init(elev, azim)`.
4. **Reconocer cuándo NO usar 3D**: la mayoría de las veces hay una alternativa 2D mejor.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | `projection='3d'` | Habilita el 3D toolkit. |
| 2 | Scatter 3D con codificación por color | 3 dims + 4 (color). |
| 3 | `plot_surface` para z = f(x, y) | Funciones bivariadas. |
| 4 | `plot_wireframe` y `contour3D` | Alternativas más simples. |
| 5 | `view_init`: rotar interactivo | En notebooks con `%matplotlib widget`. |
| 6 | Cuándo NO usar 3D | Casi siempre. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Proyección | Forma de dibujar algo con volumen en una pantalla plana. |
| Malla (*mesh*) | Tabla de puntos que combina cada `x` con cada `y`. |
| Superficie | La altura `z` calculada en cada punto de la malla. |
| Wireframe | La superficie dibujada solo con su "alambrado". |
| Contorno | Línea que une puntos de igual altura. |
| Oclusión | Lo de adelante tapa lo de atrás. |

**Recorrido de la lección:** el problema → la malla a mano → superficie → punto de vista → nube de puntos → la alternativa 2D → práctica.

### 1. El problema y la intuición

A veces un número depende de dos: la altura de un terreno depende de la latitud y la longitud; el error de un modelo, de dos parámetros. Eso es una **superficie**. Imaginá una maqueta de una montaña: ayuda a captar la forma, pero desde un solo ángulo no ves la ladera de atrás. Una captura de un gráfico 3D tiene ese mismo límite.

### 2. La malla, a mano

Querés evaluar `z = x² + y²` con `x = [−1, 0, 1]` e `y = [0, 2]`. Hay `3 × 2 = 6` combinaciones.

| | `x = −1` | `x = 0` | `x = 1` |
|---|---|---|---|
| `y = 0` | 1 | 0 | 1 |
| `y = 2` | 5 | 4 | 5 |

`np.meshgrid` construye esas combinaciones como dos matrices: `X` repite los valores de `x` en cada fila e `Y` repite cada valor de `y` en su fila.

![Dos listas de 3 y 2 valores se combinan en una malla de seis puntos con su altura z](img/malla.svg)

```python
import numpy as np

X, Y = np.meshgrid([-1, 0, 1], [0, 2])
Z = X**2 + Y**2                  # se calcula celda por celda, sin loops
print(X.shape)                   # (2, 3): filas = len(y), columnas = len(x)
print(Z)
```

La salida es la misma tabla: `[[1 0 1] [5 4 5]]`.

### 3. Dibujar la superficie

Un Axes 3D se pide con `projection="3d"`. Con Matplotlib actual no hace falta importar nada más.

```python
import matplotlib
matplotlib.use("Agg")                # en Jupyter no hace falta
import matplotlib.pyplot as plt

eje = np.linspace(-6, 6, 50)         # 50 valores dan una forma suave
X, Y = np.meshgrid(eje, eje)
Z = np.sin(np.sqrt(X**2 + Y**2))     # ondas circulares

fig = plt.figure(figsize=(10, 4), layout="constrained")
a = fig.add_subplot(1, 2, 1, projection="3d")
b = fig.add_subplot(1, 2, 2, projection="3d")
piel = a.plot_surface(X, Y, Z, cmap="viridis")
b.plot_wireframe(X, Y, Z, rstride=3, cstride=3)   # una línea cada 3
fig.colorbar(piel, ax=a, label="z", shrink=0.7)
a.set(xlabel="x", ylabel="y", zlabel="z")
print(a.name, Z.size)                # 3d 2500
plt.close(fig)
```

El color repite la altura: no agrega información, pero ayuda a leerla.

### 4. El punto de vista

`view_init(elev, azim)` mueve la cámara, no los datos. `elev` es la altura desde la que mirás (0 de costado, 90 desde arriba) y `azim` el giro alrededor del eje vertical, ambos en grados.

```python
fig, axes = plt.subplots(2, 2, subplot_kw={"projection": "3d"}, figsize=(8, 8))
vistas = [(30, -60), (0, -90), (90, -90), (30, 30)]
for ax, (elev, azim) in zip(axes.flat, vistas):
    ax.plot_surface(X, Y, Z, cmap="viridis")
    ax.view_init(elev=elev, azim=azim)
    ax.set_title(f"elev={elev}, azim={azim}")
print([(float(ax.elev), float(ax.azim)) for ax in axes.flat][:2])
plt.close(fig)
```

Con `(0, -90)` mirás de frente y desaparece la profundidad de `y`. Con `(90, -90)` ves desde arriba y desaparece la altura, que solo queda en el color. Ningún ángulo muestra todo.

### 5. Nube de puntos y la alternativa 2D

En una imagen quieta, dos puntos distintos pueden caer casi en el mismo lugar de la pantalla. Para datos con cuatro variables, probá un plano con color y tamaño.

```python
rng = np.random.default_rng(42)
x, y, z, w = rng.uniform(0, 1, (4, 200))

fig = plt.figure(figsize=(10, 4), layout="constrained")
tres = fig.add_subplot(1, 2, 1, projection="3d")
tres.scatter(x, y, z, c=w)                 # profundidad difícil de leer
dos = fig.add_subplot(1, 2, 2)
p = dos.scatter(x, y, c=z, s=15 + 80 * w)  # z en color, w en tamaño
fig.colorbar(p, ax=dos, label="z")
print(len(p.get_offsets()))                # 200
plt.close(fig)
```

El 2D no es gratis: el color y el tamaño se leen con menos precisión que la posición. Dejá en los ejes las dos variables que más importan.

Para superficies, la alternativa es el contorno: la vista desde arriba, como un mapa topográfico. No tapa nada.

![La misma función vista desde arriba: el color indica la altura y los anillos, puntos de igual altura](img/contornos.svg)

```python
fig, ax = plt.subplots()
mapa = ax.contourf(X, Y, Z, levels=10, cmap="viridis")
fig.colorbar(mapa, ax=ax, label="z")
ax.set_aspect("equal")                  # los círculos se ven como círculos
plt.close(fig)
```

### Diagnóstico, uso y puente

| Síntoma | Qué revisar |
|---|---|
| Error de dimensiones en `plot_surface` | `Z` debe ser una matriz con la forma de la malla. |
| Superficie facetada | Pocos puntos; subí la resolución. |
| Tarda en rotar | Demasiados polígonos o puntos. |
| Etiqueta `z` recortada | Agrandá la figura o ajustá `labelpad`. |

Usá 3D para entender la **forma** de una función, sobre todo si podés rotarla. Para comparar valores exactos, elegí 2D. En la **clase 041** vas a usar Seaborn, que codifica variables extra con color y paneles en vez de profundidad.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con 10 valores de `x` y 4 de `y`, ¿qué forma tiene `Z`?
2. ¿Qué cambia `view_init`: los datos o la cámara?
3. ¿Qué significan dos curvas de contorno muy juntas, con niveles espaciados igual?
4. ¿Por qué una nube 3D estática puede engañar?

**Respuestas**

1. `(4, 10)`.
2. Solo la cámara.
3. Que la altura cambia rápido ahí: pendiente fuerte.
4. Porque se pierde la profundidad y hay puntos que tapan a otros.

### Ideas para llevarte

- La malla combina cada `x` con cada `y`.
- Superficie y wireframe muestran la misma `Z`.
- El ángulo elegido decide qué se ve.
- Contornos y color suelen comunicar mejor que la perspectiva.

## 📖 Definiciones y características

**`projection='3d'`**
: Parámetro al crear axes (`fig.add_subplot(111, projection='3d')`) que habilita el toolkit 3D (mplot3d). Sin esto, las llamadas 3D fallan.

**`plot_surface(X, Y, Z)`**
: Superficie 3D para `z = f(x, y)`. Requiere mesh: `X, Y = np.meshgrid(x, y); Z = f(X, Y)`. Soporta `cmap` para color por valor de Z.

**`plot_wireframe(X, Y, Z)`**
: Como surface pero solo líneas — deja ver a través de la malla, pero muestra peor la forma; con mallas densas las líneas se empastan (subí `rstride`/`cstride`).

**`view_init(elev, azim)`**
: Define ángulo de cámara. `elev` elevación (0=horizontal, 90=vista superior). `azim` rotación horizontal en grados. Animar varia azim para 360°.

**Oclusión**
: Limitación fundamental del 3D: objetos al frente tapan los del fondo, sin forma confiable de elegir qué ver. La razón principal por la que 3D es problemático.

## 📂 Dataset / recursos

Sintético: superficie analítica + nube de puntos. Sin descarga.

## 🧪 Ejercicios

**1.** **Scatter 3D.** 200 puntos con coords (x, y, z) y color por una 4ª variable.

**2.** **Superficie.** `z = sin(sqrt(x² + y²))` en mesh 50×50. `plot_surface` con colormap.

**3.** **Wireframe + contour.** Misma función con `plot_wireframe`. Compara legibilidad con superficie llena.

**4.** **view_init.** Cambia `(elev, azim)` a 4 ángulos y graba una grilla 2×2.

**5.** **Reto: 2D que vence al 3D.** Para tu scatter 3D del ejercicio 1, propón un 2D + color/tamaño que comunique igual o mejor.

## 📝 Homework verificable

Notebook: (a) scatter 3D con 4 dimensiones (xyz + color); (b) superficie z=f(x,y); (c) wireframe del mismo z; (d) grilla 2×2 con 4 view_init distintos; (e) ejercicio de "2D vence al 3D": versión 2D del scatter.

**Criterio de aceptación:** Plots 3D legibles (no espagueti). Versión 2D del scatter comparable.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `projection='3d'` da error "unknown projection" | No importaste el toolkit. **Fix**: `from mpl_toolkits.mplot3d import Axes3D` (algunas versiones lo requieren), o asegúrate matplotlib es 3.0+. |
| Surface plot tarda mucho con mesh grande | 100×100 mesh = 10k vertices. **Fix**: reduce resolución (`50×50`) o usa `rcount`/`ccount` parameters. |
| 3D scatter con miles de puntos = mancha | Oclusión. **Fix**: reduce N (sampling), o usa scatter 2D con color codificando Z. |
| `view_init` no se aplica si llamado después de show | El orden importa: configura ángulo ANTES de `plt.show()`. |
| Labels Z se cortan o solapan | 3D tiene limitaciones de layout. **Fix**: ajusta `ax.zaxis.labelpad`, `figsize` más grande, o usa `set_zlabel` con rotación custom. |

## ❓ Preguntas frecuentes

**❓ ¿Realmente necesito 3D?**

**Pregúntate**: ¿hay una versión 2D con color/tamaño que comunique igual? Casi siempre sí. 3D vale para superficies analíticas (`z = f(x,y)`), datos físicos 3D, o cuando es interactivo (rotable).

**❓ ¿`%matplotlib widget` para rotar interactivo?**

Sí — en JupyterLab/Notebook permite rotar con el mouse. Requiere `pip install ipympl`. Default `inline` da imagen estática.

**❓ ¿plotly 3D mejor?**

**Sí** para uso interactivo en web/dashboard. **No** para reportes estáticos (mismo problema de oclusión, peso del HTML).

**❓ ¿Animaciones 3D?**

`matplotlib.animation.FuncAnimation` + variando `view_init` por frame. Bonito pero costoso de generar. Considera plotly que es interactivo nativo.

**❓ ¿`Axes3D` deprecated?**

En matplotlib moderno, basta `subplot_kw={'projection': '3d'}` — no necesitas importar Axes3D explícitamente.

## 🔗 Referencias

- VanderPlas, **cap. 4** § 4.12.
- [matplotlib mplot3d tutorial](https://matplotlib.org/3.10.8/users/explain/toolkits/mplot3d.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-040-matplotlib-3d-plotting-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-040-matplotlib-3d-plotting-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 041 — Seaborn: distribuciones, relaciones, categóricas, facetas](../041-seaborn-distribuciones-relaciones-categoricas-facetas/README.md)
