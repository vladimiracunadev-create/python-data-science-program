# Clase 038 — Matplotlib: legends, colorbars, ticks, anotaciones

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 4** §§ 4.7–4.9 *Customizing Legends, Colorbars, Ticks*.
> ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno controle los detalles que distinguen un plot ad-hoc de uno publicable: leyenda fuera del gráfico, colorbar discreto, ticks personalizados, y anotaciones (flechas, texto) para guiar la atención del lector.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Posicionar leyenda** fuera del axes con `bbox_to_anchor`.
2. **Configurar colorbar** con label, ticks discretos, y categoría.
3. **Personalizar ticks**: rotación, formato (`FuncFormatter`, `PercentFormatter`), scale log.
4. **Anotar puntos** con `ax.annotate(..., xy=..., xytext=..., arrowprops=...)`.
5. **Añadir líneas de referencia** con `axhline`/`axvline` (umbrales, medias).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Legend con bbox_to_anchor | Sacarla del axes. |
| 2 | Colorbar con label y ticks discretos | Cuando hay codificación por color. |
| 3 | Tick formatters: percent, scientific, custom | Legibilidad. |
| 4 | `ax.annotate` con flecha | Resaltar un punto específico. |
| 5 | `axhline` / `axvline` / `axhspan` | Líneas y bandas de referencia. |
| 6 | Log scale: `ax.set_yscale('log')` | Cuando hay rango grande. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Leyenda | La clave que dice qué representa cada color o trazo. |
| Colorbar | Regla que traduce colores a números. |
| Colormap | La paleta que asigna un color a cada valor entre 0 y 1. |
| Tick | Marca de un eje; su etiqueta es el texto que la acompaña. |
| Anotación | Texto, a veces con flecha, que señala un punto. |
| Escala log | Escala donde distancias iguales significan multiplicar por lo mismo. |

**Recorrido de la lección:** el problema → de valor a color → leyenda → marcas → escala log → anotaciones → práctica.

### 1. El problema y la intuición

Un gráfico correcto puede ser ilegible: no se sabe qué línea es cuál, el eje dice `0.25` cuando querías `25 %`, y lo importante pasa inadvertido. Pensá en un mapa: sin referencias, escala ni un "usted está aquí", las calles están bien dibujadas pero no sirven.

### 2. Cómo un número se vuelve color

Una colorbar se apoya en dos pasos. Primero se **normaliza** el valor a un número entre 0 y 1; después el colormap elige el color.

Con `vmin = 10` y `vmax = 50`, el valor `30` da `(30 − 10) / (50 − 10) = 0.5`, el centro de la paleta. El `20` da `0.25`.

![Un valor se normaliza entre vmin y vmax y el resultado elige un color del colormap viridis](img/valor-a-color.svg)

```python
import matplotlib
matplotlib.use("Agg")                # en Jupyter no hace falta
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import Normalize

norma = Normalize(vmin=10, vmax=50)
print(float(norma(30)), float(norma(20)))      # 0.5 0.25

rng = np.random.default_rng(42)
x, y = rng.uniform(0, 10, (2, 80))
temperatura = rng.uniform(10, 50, 80)

fig, ax = plt.subplots(layout="constrained")
puntos = ax.scatter(x, y, c=temperatura, norm=norma, cmap="viridis")
barra = fig.colorbar(puntos, ax=ax, label="Temperatura (°C)", ticks=[10, 30, 50])
print(barra.ax.get_ylabel())                   # Temperatura (°C)
plt.close(fig)
```

`colorbar` necesita el objeto que devolvió `scatter` o `imshow`, porque ahí están la norma y la paleta. Si comparás varios paneles, dales la **misma** norma; si no, un mismo color significa cosas distintas.

### 3. Leyenda: dentro o fuera

La leyenda se arma con los `label` que pongas. Para sacarla del recuadro se usan dos datos: `loc` dice **qué esquina de la leyenda** se fija y `bbox_to_anchor` dice **dónde**, en fracciones del Axes. `(1.02, 1)` es un poco a la derecha del borde superior derecho.

![El punto de anclaje en coordenadas del eje y la esquina superior izquierda de la leyenda apoyada en él](img/leyenda-ancla.svg)

```python
dias = np.arange(1, 11)
fig, ax = plt.subplots(layout="constrained")
for i in range(1, 6):
    ax.plot(dias, i * dias, label=f"Tienda {i}")
leyenda = ax.legend(loc="upper left", bbox_to_anchor=(1.02, 1), title="Local")
print(len(leyenda.get_texts()))                # 5
plt.close(fig)
```

Al guardar, `bbox_inches="tight"` en `savefig` ayuda a que no se recorte lo que quedó afuera.

### 4. Marcas: el dato no cambia, el texto sí

Un *formatter* es una función que recibe el valor de la marca y devuelve texto.

```python
from matplotlib.ticker import FuncFormatter, PercentFormatter

porcentaje = PercentFormatter(xmax=1, decimals=0)   # 1 equivale a 100 %
dinero = FuncFormatter(lambda v, pos: f"${v:,.0f}")
print(porcentaje.format_pct(0.25, 1), dinero(12500, 0))   # 25% $12,500

fig, ax = plt.subplots()
ax.bar(["A", "B"], [0.25, 0.60])
ax.yaxis.set_major_formatter(porcentaje)
ax.tick_params(axis="x", rotation=45)
plt.close(fig)
```

Declará bien `xmax`: si tus datos ya van de 0 a 100, usá `xmax=100`. Preferí un formatter antes que escribir las etiquetas a mano: sigue siendo correcto aunque cambien los límites.

### 5. Escala logarítmica

Los valores `1, 10, 100, 1000` en escala lineal dejan los tres primeros pegados abajo. En log quedan equidistantes, porque cada paso multiplica por 10.

```python
valores = np.array([1, 10, 100, 1000])
print(((valores - 1) / 999).round(3))   # posición lineal, de 0 a 1
print(np.log10(valores))                # [0. 1. 2. 3.]
```

La posición lineal sale `0`, `0.009`, `0.099` y `1`. La escala log (`ax.set_yscale("log")`) no puede mostrar ceros ni negativos. Indicala en la etiqueta del eje.

### 6. Anotar y marcar referencias

```python
ventas = np.array([12, 15, 14, 31, 18, 17])
mes = np.arange(1, 7)
i = int(ventas.argmax())            # posición del máximo, no su valor

fig, ax = plt.subplots()
ax.plot(mes, ventas, marker="o")
ax.axhline(ventas.mean(), color="gray", linestyle="--", label="promedio")
ax.annotate("Campaña", xy=(mes[i], ventas[i]),       # punta de la flecha
            xytext=(5, 28),                          # lugar del texto
            arrowprops={"arrowstyle": "->"})
ax.legend()
print(mes[i], ventas[i], round(float(ventas.mean()), 2))   # 4 31 17.83
plt.close(fig)
```

`xy` y `xytext` están aquí en unidades de los datos. Calculá `xy` desde los datos para que la flecha no quede apuntando al aire cuando se actualicen.

### Diagnóstico, uso y puente

- **Leyenda vacía:** faltan los `label`, o llamaste `legend` antes de dibujar.
- **Colorbar con colores raros:** un extremo domina la norma; fijá `vmin`/`vmax` y avisalo.
- **Todo señalado:** si anotás diez puntos, ninguno destaca.

Agregá cada elemento solo si responde una duda del lector. En la **clase 039** vas a fijar estas decisiones de estilo una sola vez, con hojas de estilo.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con `vmin=0` y `vmax=200`, ¿a qué número normalizado va el 50?
2. ¿Qué muestra `PercentFormatter(xmax=100, decimals=0)` para el valor 7?
3. ¿Qué fija `loc="upper left"` cuando también usás `bbox_to_anchor`?
4. ¿Por qué una serie con ceros es problemática en escala log?

**Respuestas**

1. `0.25`.
2. `7%`.
3. La esquina superior izquierda **de la leyenda**, que se apoya en el ancla.
4. El logaritmo de cero no está definido: esos puntos no se pueden ubicar.

### Ideas para llevarte

- Color = normalizar y después elegir en la paleta.
- `bbox_to_anchor` dice dónde; `loc`, qué esquina.
- Un formatter cambia el texto, no los datos.
- La escala log compara proporciones y hay que declararla.
- Anotá poco y calculá la posición desde los datos.

## 📖 Definiciones y características

**Leyenda (`ax.legend`)**
: Mapeo labels↔elementos del plot. Auto-detecta si pones `label=` en `plot/scatter`. Posición con `loc=` o `bbox_to_anchor=` para colocarla fuera del axes.

**Colorbar**
: Escala de color para plots con codificación continua (`scatter(c=valor)`, `imshow`). Indica cómo se mapean valores a colores. **Siempre etiqueta** con `cbar.set_label(...)`.

**Tick / TickFormatter**
: Marcas en los ejes y sus etiquetas. **Formatter** define el formato: `PercentFormatter`, `FuncFormatter(lambda x,p: f'${x:,.0f}')`, `LogFormatter`.

**`ax.annotate`**
: Texto con flecha apuntando a un punto. Parámetros: `xy` (punto a apuntar), `xytext` (posición del texto), `arrowprops` (estilo flecha).

**Líneas/bandas de referencia**
: `axhline(y)` horizontal, `axvline(x)` vertical, `axhspan(y1, y2)` banda horizontal. Útiles para umbrales, medias, eventos.

## 📂 Dataset / recursos

Sintético: serie con outliers, scatter con categorías.

## 🧪 Ejercicios

**1.** **Leyenda fuera.** Plot con 5 líneas, leyenda a la derecha fuera del axes.

**2.** **Colorbar.** Scatter con `c=` continuo (ej: density), colorbar con label.

**3.** **PercentFormatter.** Bar chart con eje Y formateado como porcentaje.

**4.** **Anotar outlier.** Scatter con un punto extremo; flecha + texto identificándolo.

**5.** **Log scale.** Plot de valores con rango grande (1, 10, 100, 1000); compara linear vs log.

## 📝 Homework verificable

Notebook con: (a) plot multi-línea con leyenda externa; (b) scatter con colorbar etiquetado; (c) bar % usando PercentFormatter; (d) plot con anotación de máximo via flecha; (e) comparativa lineal vs log en datos exponenciales.

**Criterio de aceptación:** Cada elemento visual tiene propósito. Anotaciones legibles, no superpuestas.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Leyenda tapa parte del plot | Default es 'best' que a veces no encuentra hueco. **Fix**: `ax.legend(loc='upper left')` explícito, o sácala fuera con `bbox_to_anchor=(1.02, 1), loc='upper left'`. |
| Colorbar es enorme/desproporcionada | Default fill toda la altura. **Fix**: `fig.colorbar(im, shrink=0.7)` o usa `make_axes_locatable` para control fino. |
| Ticks rotados se cortan | Texto rotado no entra en el bounding box. **Fix**: `ax.tick_params(axis='x', rotation=45)` + `constrained_layout=True` o `bbox_inches='tight'` al guardar. |
| `annotate` con flecha que apunta mal | `xy` y `xytext` están en coordenadas de datos por default. Si querés relativas al axes, pasa `xycoords='axes fraction'`. |
| `axhline(media)` invisible | Pintada gris claro encima de fondo similar. **Fix**: `color='red', linewidth=1.5, linestyle='--'` para destacarla. |

## ❓ Preguntas frecuentes

**❓ ¿Leyenda dentro o fuera?**

**Dentro** si hay espacio (1-3 series, plot no saturado). **Fuera** (`bbox_to_anchor`) si son 5+ series o el plot está denso.

**❓ ¿Colorbar discreta o continua?**

**Continua** si los datos son continuos (densidad, precio). **Discreta** (con N boundaries) si son categóricas/cuantiles — `BoundaryNorm` + `ListedColormap`.

**❓ ¿`set_xticks` o `set_xticklabels`?**

**`set_xticks`** define dónde van las marcas. **`set_xticklabels`** define qué texto se muestra. Usa ambos juntos para control fino; nunca uses solo el segundo (emite un `UserWarning` y las etiquetas pueden quedar mal ubicadas).

**❓ ¿Cómo añado emojis/Unicode a texts?**

Default font (DejaVu Sans) trae básicos. Para emoji color, fuente especial (`'Segoe UI Emoji'` en Windows). Mejor: evita emojis dentro del plot, úsalos en título/labels markdown.

**❓ ¿Log scale para presentaciones?**

Si los datos cubren >2 órdenes de magnitud (1, 100, 10000), sí. Pero **siempre indícalo** en el título o axis label ("escala log") — no es obvio.

## 🔗 Referencias

- VanderPlas, **cap. 4** §§ 4.7-4.9.
- [matplotlib text and annotations](https://matplotlib.org/3.10.8/users/explain/text/annotations.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-038-matplotlib-legends-colorbars-ticks-anotaciones-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-038-matplotlib-legends-colorbars-ticks-anotaciones-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 039 — Matplotlib: stylesheets](../039-matplotlib-stylesheets/README.md)
