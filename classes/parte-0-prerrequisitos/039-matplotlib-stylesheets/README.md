# Clase 039 — Matplotlib: stylesheets

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 4** § 4.11 *Customizing Matplotlib: Configurations and Stylesheets*.
> ⏱️ Duración estimada: **30 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno aproveche **stylesheets** built-in y propios para mantener consistencia visual entre plots y proyectos — y deje de configurar manualmente rcParams en cada notebook.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Listar stylesheets disponibles** con `plt.style.available`.
2. **Aplicar** un style globalmente (`plt.style.use(...)`) o solo a un bloque (`with plt.style.context(...)`).
3. **Crear style propio** en un archivo `.mplstyle` y usarlo.
4. **Combinar styles** (uno + ajustes manuales).
5. **Elegir style** según contexto (informe, presentación, B&N para impresión).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | `plt.style.available` | Catálogo built-in. |
| 2 | `plt.style.use(...)` global | Afecta todos los plots subsiguientes. |
| 3 | `with plt.style.context(...)` | Temporal, ideal para un bloque. |
| 4 | Archivo `.mplstyle` propio | Reusar entre proyectos. |
| 5 | Stylesheets comunes | default, seaborn-v0_8-whitegrid, ggplot, fivethirtyeight, grayscale. |
| 6 | rcParams override puntual | Style + ajuste fino. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| `rcParams` | Diccionario con los valores por defecto de Matplotlib. |
| Stylesheet | Un grupo de esos valores guardado con nombre. |
| `.mplstyle` | Archivo de texto con tu propio estilo. |
| Context manager | Bloque `with` que cambia algo y lo restaura al salir. |
| Ciclo de colores | La lista de colores que se reparte entre las series. |
| Luminancia | Cuán claro se ve un color; es lo que sobrevive en blanco y negro. |

**Recorrido de la lección:** el problema → los valores por defecto → capas de prioridad → estilo temporal → archivo propio → impresión en gris → práctica.

### 1. El problema y la intuición

Si en cada gráfico escribís el tamaño de letra, la grilla y los colores, repetís código y tarde o temprano un gráfico sale distinto. Un stylesheet funciona como la plantilla de un procesador de texto: definís "título" una vez y todos los documentos lo respetan.

### 2. Qué gana cuando hay varias órdenes

Matplotlib parte de sus valores por defecto. Encima podés aplicar un estilo, después un ajuste puntual y finalmente un argumento en la llamada. **La instrucción más específica y reciente gana.**

| Capa | Ejemplo | `linewidth` resultante |
|---|---|---|
| Por defecto | (nada) | 1.5 |
| Estilo | `lines.linewidth: 3` | 3.0 |
| Ajuste temporal | `rc_context({"lines.linewidth": 4})` | 4.0 |
| Argumento | `ax.plot(..., linewidth=6)` | 6.0 |

![Cuatro capas de configuración: la más específica define el grosor final de la línea](img/capas-estilo.svg)

```python
import matplotlib
matplotlib.use("Agg")                # en Jupyter no hace falta
import matplotlib.pyplot as plt

def grosor(**kwargs):
    fig, ax = plt.subplots()
    linea, = ax.plot([1, 2, 3], **kwargs)
    plt.close(fig)
    return float(linea.get_linewidth())

plt.style.use("default")             # punto de partida conocido
print(grosor())                                          # 1.5
with plt.style.context({"lines.linewidth": 3}):          # actúa como un estilo
    print(grosor())                                      # 3.0
    with plt.rc_context({"lines.linewidth": 4}):
        print(grosor(), grosor(linewidth=6))             # 4.0 6.0
print(grosor())                                          # 1.5: todo se restauró
```

### 3. Elegir un estilo disponible

```python
print(len(plt.style.available))
print([s for s in plt.style.available if "grid" in s])
```

La lista depende de tu versión de Matplotlib, así que consultala en tu equipo. `default` no aparece en ella, pero se puede usar.

- `plt.style.use(nombre)` cambia el estado de la sesión: afecta lo que crees **después**.
- `with plt.style.context(nombre):` lo cambia solo dentro del bloque.

Muchas propiedades se leen al **crear** la figura o cada elemento. Por eso, creá el gráfico dentro del bloque; envolver solo `savefig` no repinta lo que ya existe.

```python
antes = plt.rcParams["axes.facecolor"]
with plt.style.context("ggplot"):
    fig, ax = plt.subplots()
    print(ax.get_facecolor())
    plt.close(fig)
print(plt.rcParams["axes.facecolor"] == antes)    # True
```

### 4. Tu propio archivo de estilo

Cada línea es `clave: valor`. Hay una trampa: en estos archivos `#` puede iniciar un comentario, así que escribí los colores hexadecimales **sin** `#`.

```python
import tempfile
from pathlib import Path

contenido = """
# Estilo de informe: esta línea es un comentario
figure.figsize: 8, 4.5
axes.grid: True
axes.titlesize: 15
lines.linewidth: 2.5
axes.prop_cycle: cycler('color', ['0F766E', 'D9A441', '7C3AED'])
"""
with tempfile.TemporaryDirectory() as carpeta:        # para no dejar archivos sueltos
    ruta = Path(carpeta) / "informe.mplstyle"
    ruta.write_text(contenido, encoding="utf-8")
    with plt.style.context(ruta):
        fig, ax = plt.subplots()
        lineas = [ax.plot([0, 1], [0, i])[0] for i in range(1, 4)]
        print([l.get_color() for l in lineas])
        print(fig.get_size_inches(), lineas[0].get_linewidth())
        plt.close(fig)
```

Salen los tres colores `0F766E`, `D9A441` y `7C3AED`, un tamaño de 8 × 4.5 pulgadas y grosor 2.5. En un proyecto real, guardá el archivo junto al código y versionalo con Git.

Podés combinar estilos con una lista: `plt.style.use(["ggplot", "informe.mplstyle"])`. Se aplican de izquierda a derecha y, si repiten una clave, gana el último.

### 5. Pensar en la impresión

![El mismo gráfico de tres series con colores del ciclo por defecto y convertido a luminancia gris](img/color-y-gris.svg)

`grayscale` cambia el ciclo de colores y el colormap **por defecto** a grises. No convierte los colores que escribas explícitamente.

```python
with plt.style.context("grayscale"):
    fig, ax = plt.subplots()
    auto, = ax.plot([1, 2])
    forzada, = ax.plot([2, 1], color="red")
    print(auto.get_color(), forzada.get_color())     # 0.00 red
    plt.close(fig)
```

Para que un gráfico se entienda en gris, no dependas solo del tono: combiná `linestyle` (`"-"`, `"--"`, `":"`), marcadores distintos y etiquetas directas.

### Diagnóstico, uso y puente

| Síntoma | Qué revisar |
|---|---|
| El estilo "no hace nada" | La figura ya existía cuando lo aplicaste. |
| Un gráfico cambió de aspecto al re-ejecutar | Quedó un `style.use` global: volvé con `plt.style.use("default")`. |
| Advertencia al cargar tu archivo | Clave mal escrita o un `#` dentro del valor. |
| Un ajuste se ignora | Un argumento en la llamada tiene prioridad. |

Para un gráfico exploratorio rápido no hace falta un estilo propio. Conviene cuando varios gráficos o personas deben verse coherentes. En la **clase 040** pasás a los gráficos en tres dimensiones, donde la legibilidad es todavía más frágil.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Un estilo fija grosor 3 y llamás `ax.plot(x, linewidth=1)`. ¿Qué grosor se ve?
2. ¿Qué diferencia hay entre `style.use` y `style.context`?
3. ¿Cómo escribís el color `#112233` en un `.mplstyle`?
4. ¿`grayscale` convierte una línea creada con `color="green"`?

**Respuestas**

1. `1`: el argumento es más específico.
2. El primero queda activo en la sesión; el segundo se deshace al salir del bloque.
3. `112233`, sin el `#`.
4. No; hay que cambiar ese color o quitar el argumento.

### Ideas para llevarte

- Los estilos son grupos de `rcParams` con nombre.
- Gana la instrucción más específica.
- Preferí `with` para no contaminar la sesión.
- Un `.mplstyle` convierte decisiones visuales en código reutilizable.
- Si se va a imprimir, diferenciá con algo más que el color.

## 📖 Definiciones y características

**Stylesheet**
: Conjunto de rcParams predefinidos en un archivo `.mplstyle`. Activa con `plt.style.use('nombre')`. Cambia colors, fonts, grids, spines, etc., consistentemente.

**`plt.style.available`**
: Lista de stylesheets built-in: `default`, `ggplot`, `seaborn-v0_8-whitegrid`, `bmh`, `grayscale`, `dark_background`, etc.

**`plt.style.context(name)`**
: Aplica style solo dentro de un `with` block; al salir, vuelve al anterior. Útil cuando quieres style distinto para 1 plot sin afectar el resto.

**`.mplstyle` propio**
: Archivo de texto con `clave: valor` (igual sintaxis que rcParams). Ubícalo donde sea y carga con `plt.style.use('/ruta/al.mplstyle')`.

**rcParams override en context**
: `with plt.rc_context({'figure.figsize': (12, 6)}):` aplica overrides temporales sobre el style activo.

## 📂 Dataset / recursos

Sintético: mismo plot en varios styles. Sin descarga.

## 🧪 Ejercicios

**1.** **Catalogo.** Imprime `plt.style.available`. Identifica 5 que suenen útiles.

**2.** **Galería visual.** Mismo scatter plot bajo 4 styles distintos (default, ggplot, seaborn-whitegrid, grayscale).

**3.** **Bloque temporal.** Con `with plt.style.context('seaborn-v0_8-darkgrid'):` aplica style solo a 1 figura.

**4.** **Style propio.** Crea `mi_style.mplstyle` con tus defaults preferidos. Úsalo.

**5.** **Style + override.** Aplica `ggplot` y luego cambia `figure.figsize` para un plot específico.

## 📝 Homework verificable

Notebook: (a) galería de 4 styles sobre un mismo dataset; (b) crear `informe.mplstyle` con paleta corporativa simulada (3 colores principales); (c) demo de uso temporal con `plt.style.context`; (d) comparativa B&N (`grayscale`) vs color para una figura que podría imprimirse.

**Criterio de aceptación:** Galería con plots reconocibles; style propio aplica colores definidos.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `plt.style.use('seaborn')` da error | Renombraron a `seaborn-v0_8` (y variantes). **Fix**: `plt.style.use('seaborn-v0_8')`, `'seaborn-v0_8-whitegrid'` o `'seaborn-v0_8-darkgrid'`. |
| Style activado pero un plot no lo respeta | Aplicado **después** de crear el axes. Style afecta defaults, no plots existentes. **Fix**: aplica `style.use` ANTES de `plt.subplots`. |
| Colors definidos en `.mplstyle` no aparecen | En `.mplstyle`, `#` inicia un comentario. **Fix**: `axes.prop_cycle: cycler('color', ['FF0000', '00FF00'])`, sin `#`. |
| Con `dark_background` algunos puntos casi no se ven | El ciclo por defecto es claro, pero los colores oscuros fijados a mano no se adaptan. **Fix**: quita el `color=` explícito o usa uno claro. |
| Style se mantiene tras cerrar notebook | `style.use` afecta rcParams globales del kernel. **Fix**: usa `with plt.style.context(...)` para uso temporal. |

## ❓ Preguntas frecuentes

**❓ ¿Style propio o usar built-in?**

**Built-in** para empezar. **Propio** cuando tu organización/proyecto tiene paleta corporativa o convenciones específicas.

**❓ ¿Style afecta seaborn?**

Seaborn maneja su propio system con `sns.set_theme()`. Coordinar ambos puede colisionar. Recomendado: elige uno (style de matplotlib O sns.set_theme).

**❓ ¿Cómo veo todos los styles?**

`plt.style.available` lista todos. Para galería visual: [matplotlib style sheets reference](https://matplotlib.org/3.10.8/gallery/style_sheets/style_sheets_reference.html).

**❓ ¿`bmh` qué es?**

Style del libro *Bayesian Methods for Hackers* — popular para gráficos estadísticos limpios.

**❓ ¿Style para impresión B&N?**

**`grayscale`** pone en gris el ciclo de colores y el cmap por defecto; no convierte los colores o cmaps que indiques a mano. Verifica: cmaps con luminancia no monótona (`'jet'`) se leen mal en gris. Mejor `'viridis'` o linestyles distintos.

## 🔗 Referencias

- VanderPlas, **cap. 4** § 4.11.
- [matplotlib stylesheets gallery](https://matplotlib.org/3.10.8/gallery/style_sheets/style_sheets_reference.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-039-matplotlib-stylesheets-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-039-matplotlib-stylesheets-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 040 — Matplotlib: 3D plotting](../040-matplotlib-3d-plotting/README.md)
