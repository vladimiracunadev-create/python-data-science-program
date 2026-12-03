# Clase 036 — Matplotlib: line, scatter, bar, histogram, boxplot

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 4** §§ 4.2–4.5 *Simple Line/Scatter/Bar/Histogram Plots*.
> ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno conozca los **5 plots básicos** que cubren el 80% del trabajo de EDA, y sepa **cuándo cada uno**: line (tendencia temporal), scatter (relación dos variables), bar (categóricas), histogram (distribución), boxplot (5 estadísticos + outliers).

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Elegir el plot correcto** según el tipo de variables (continua/categórica) y el objetivo.
2. **Ajustar marker, color, linestyle, alpha** para legibilidad.
3. **Construir histogramas** con bins adecuados (regla de Freedman-Diaconis o `'auto'`).
4. **Interpretar boxplot**: mediana, Q1/Q3, whiskers, outliers.
5. **Combinar** bar + error bars para mostrar incertidumbre.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Line: tendencias y series temporales | El más fácil de leer mal. |
| 2 | Scatter: relación entre dos variables | Con `c=` y `s=` para 3ª/4ª dimensión. |
| 3 | Bar y barh: categóricas | Vertical vs horizontal. |
| 4 | Histogram: distribución de una continua | Bins importan. |
| 5 | Boxplot: distribución resumida + outliers | Cuando hay muchos grupos. |
| 6 | Errorbar y fill_between | Mostrar incertidumbre. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Variable continua | Número medido que puede tomar muchos valores: peso, tiempo, precio. |
| Variable categórica | Nombre de un grupo: especie, país, producto. |
| Bin | Intervalo de un histograma; se cuenta cuántos datos caen dentro. |
| Cuartil | Corte que divide los datos ordenados en cuartos (Q1, mediana, Q3). |
| IQR | Q3 menos Q1: el ancho de la mitad central de los datos. |
| Outlier | Valor muy alejado del resto según una regla; no significa "error". |

**Recorrido de la lección:** la pregunta → qué gráfico la responde → un boxplot a mano → los cinco gráficos en código → incertidumbre → diagnóstico → práctica.

### 1. El problema y la intuición

Una tabla de miles de filas no se entiende leyéndola. Un gráfico traduce números a posiciones y largos, que el ojo compara rápido. Pensá en los gráficos como herramientas de una caja: un martillo no es mejor que un destornillador, depende de qué querés hacer. Antes de escribir código, formulá la pregunta.

| Pregunta | Tipos de variables | Gráfico |
|---|---|---|
| ¿Cómo cambia a lo largo del tiempo? | orden + continua | `plot` (línea) |
| ¿Se mueven juntas dos medidas? | continua + continua | `scatter` |
| ¿Qué grupo tiene más? | categórica + número | `bar` / `barh` |
| ¿Qué forma tiene la distribución? | una continua | `hist` |
| ¿En qué se diferencian varios grupos? | categórica + continua | `boxplot` |

![Los cinco gráficos básicos en miniatura, cada uno con la pregunta que responde](img/cinco-graficos.svg)

### 2. Un boxplot calculado a mano

Nueve tiempos de entrega, en días, ya ordenados: `2, 4, 4, 5, 6, 7, 8, 9, 30`.

1. **Mediana:** el valor del medio (el quinto) es `6`.
2. **Q1 y Q3:** con la interpolación que usa NumPy por defecto, son el tercer y el séptimo valor: `4` y `8`.
3. **IQR:** `8 − 4 = 4`.
4. **Límites:** `Q1 − 1.5·4 = −2` y `Q3 + 1.5·4 = 14`.
5. **Bigotes:** llegan hasta el último dato **dentro** de los límites, `2` y `9`, no hasta −2 ni 14.
6. **Outliers:** el `30` queda fuera y se dibuja como un punto.

La media es `75 / 9 = 8.33`, mayor que siete de los nueve datos: un solo valor extremo la arrastra. La mediana casi no se entera.

![Boxplot calculado a mano: mediana 6, caja de 4 a 8, bigotes de 2 a 9 y un outlier en 30](img/boxplot-anatomia.svg)

```python
import numpy as np

dias = np.array([2, 4, 4, 5, 6, 7, 8, 9, 30])
q1, mediana, q3 = np.percentile(dias, [25, 50, 75])
iqr = q3 - q1                                        # ancho de la caja
limite_sup = q3 + 1.5 * iqr
print(q1, mediana, q3, iqr, limite_sup)              # 4.0 6.0 8.0 4.0 14.0
print(dias[dias > limite_sup], round(dias.mean(), 2))  # [30] 8.33
```

### 3. El mismo dato, otra vista: el histograma

El histograma corta el eje en intervalos y cuenta. La elección de los cortes cambia lo que ves.

```python
conteos, bordes = np.histogram(dias, bins=[0, 10, 20, 30])
print(conteos)                       # [8 0 1]
print(np.histogram(dias, bins=6)[0])
```

Con tres bins se ve "casi todo abajo y uno lejos". Con seis aparece más detalle dentro del grupo principal: el segundo `print` reparte los primeros ocho datos en dos intervalos. Ningún número de bins es el verdadero: probá varios y mirá qué se mantiene.

### 4. Los cinco gráficos en una figura

Usamos datos sintéticos para que corra sin descargar nada.

```python
import matplotlib
matplotlib.use("Agg")                # dibuja en memoria; en Jupyter no hace falta
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)
meses = np.arange(1, 13)
ventas = 100 + 5 * meses + rng.normal(0, 8, 12)
altura = rng.normal(170, 8, 200)
peso = 0.9 * altura - 85 + rng.normal(0, 6, 200)

fig, axes = plt.subplots(2, 3, figsize=(12, 7), layout="constrained")
a, b, c, d, e, libre = axes.flat
a.plot(meses, ventas, marker="o")          # el eje x tiene orden: línea
b.scatter(altura, peso, s=15, alpha=0.5)   # alpha deja ver superposiciones
c.bar(["Norte", "Sur", "Este"], [30, 18, 24])   # las barras arrancan en cero
d.hist(peso, bins="auto", edgecolor="white")
e.boxplot([dias, dias[:-1]])
e.set_xticks([1, 2], ["con 30", "sin 30"])
libre.axis("off")
for ax, titulo in zip(axes.flat, ["Línea", "Dispersión", "Barras", "Histograma", "Boxplot"]):
    ax.set_title(titulo)
print(len(fig.axes), c.get_ylim()[0])      # 6 0.0
plt.close(fig)
```

El patrón se repite: `fig, ax` y después `ax.<tipo>(datos)`. En tu trabajo agregá `set_xlabel` y `set_ylabel` con unidades.

**Por qué las barras empiezan en cero:** el lector compara largos. Si el eje arranca en 90, una barra de 100 parece el doble de una de 95. En un gráfico de líneas o de puntos se compara posición, así que recortar el eje es aceptable si está rotulado.

### 5. Barras con incertidumbre

Una barra con un promedio esconde cuánto varían los datos. Hay que decir **qué** representa la barra de error.

```python
muestra = rng.normal(50, 10, 100)
std = muestra.std(ddof=1)               # dispersión de los datos
sem = std / np.sqrt(len(muestra))       # incertidumbre de la media
print(round(std, 1), round(sem, 2), round(1.96 * sem, 2))

fig, ax = plt.subplots()
ax.bar(["grupo A"], [muestra.mean()], yerr=1.96 * sem, capsize=6)  # IC 95 % aprox.
plt.close(fig)
```

La desviación estándar describe individuos y no se achica por juntar más datos. El error estándar describe la media y baja con la raíz de `n`: con cuatro veces más datos, es aproximadamente la mitad. Escribilo en la leyenda o el título.

### 6. Diagnóstico, uso y puente

| Si ves... | Revisá |
|---|---|
| Una línea en zigzag sin sentido | Los datos no están ordenados por `x`. |
| Una mancha en el scatter | Bajá `alpha`, achicá `s` o usá `hexbin`. |
| Un histograma casi todo vacío | Un valor extremo estira el eje: miralo aparte y declaralo. |
| Una caja aplastada | Outliers grandes; probá escala logarítmica si todo es positivo. |

El boxplot resume mucho y por eso pierde cosas: dos picos separados pueden dar la misma caja que una distribución de un solo pico. Si sospechás eso, mirá un histograma o un violín. En la **clase 037** vas a ordenar varios de estos gráficos en una figura con grillas de distinto tamaño.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Querés mostrar la facturación de 15 países con nombres largos. ¿Qué gráfico usás?
2. En el ejemplo, ¿hasta dónde llega el bigote superior y por qué no hasta 14?
3. ¿Qué cambia en un histograma al pasar de 3 a 60 bins con 9 datos?
4. Una barra de error mide `1.96·SEM`. ¿Describe a los individuos?

**Respuestas**

1. `barh`, ordenado de mayor a menor: las etiquetas se leen horizontales.
2. Hasta `9`, el mayor dato que no supera el límite; 14 es solo la frontera.
3. Quedan muchos intervalos vacíos y barras muy bajas: ruido.
4. No. Describe, de forma aproximada, la incertidumbre sobre la media.

### Ideas para llevarte

- Primero la pregunta, después el gráfico.
- Línea solo cuando el eje x tiene un orden.
- Un boxplot son mediana, cuartiles, bigotes y puntos fuera de la regla.
- Los bins cambian la historia: probá varios.
- Toda barra de error necesita decir qué mide.

## 📖 Definiciones y características

**Line plot**
: Une puntos con líneas. Implica continuidad/orden en X — solo úsalo cuando X tiene **orden natural** (tiempo, espacio, secuencia).

**Scatter**
: Puntos no conectados. Muestra **relación** entre 2 continuas. Con `c=` codificas 3ª dim (color), con `s=` 4ª (tamaño). Más de 4 dims sobrecarga.

**Bar / barh**
: Barras para **categóricas**. Vertical (`bar`) si etiquetas son cortas, horizontal (`barh`) si son largas o muchas.

**Histogram**
: Distribución de UNA continua. Bins importan: pocos esconden estructura, muchos generan ruido. `bins='auto'` toma el ancho menor entre las reglas de Sturges y Freedman-Diaconis (buen default).

**Boxplot**
: Resumen de distribución: mediana (línea), Q1-Q3 (caja), whiskers (1.5×IQR), outliers (puntos). Útil para comparar muchos grupos rápido.

**Errorbar**
: Barra + línea vertical/horizontal indicando incertidumbre (std, IC95%). Sin esto, las barras mienten visualmente.

## 📂 Dataset / recursos

Palmer Penguins (`sns.load_dataset('penguins')` lo descarga de internet la primera vez).

## 🧪 Ejercicios

**1.** **Line.** Serie temporal de ventas mensuales (sintética). Anota máximo con flecha.

**2.** **Scatter.** body_mass vs bill_length, color por species. Adicionalmente: `s=` con flipper_length para tamaño.

**3.** **Bar.** Count por species, ordenado descendente. Vertical y horizontal — compara legibilidad.

**4.** **Histogram.** Distribución de body_mass con bins='auto' y bins=10. Compara.

**5.** **Boxplot.** body_mass por species: 3 cajas lado a lado. Identifica outliers.

## 📝 Homework verificable

Notebook con penguins: (a) 5 plots básicos cada uno bien etiquetado; (b) scatter decorado con color y tamaño codificando 3 dimensiones; (c) bar con errorbars de std; (d) boxplot agrupado con interpretación de outliers.

**Criterio de aceptación:** Cada plot tiene título, labels, leyenda donde aplica. Bins justificados.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Line plot entre 2 categorías "A", "B" | Conectar categorías con línea **engaña** (sugiere continuidad inexistente). **Fix**: usa `bar` o `scatter`. |
| Histograma con escala Y rara | Por default `density=False` (counts). Si quieres comparar distribuciones de tamaños distintos, `density=True` (probabilidad). |
| Boxplot todos iguales por outliers extremos | Outliers dominan visualmente; cajas quedan apretadas. **Fix**: `ax.set_ylim(p5, p95)` recorta vista, o reporta los outliers aparte. |
| Bar chart con colores random distrae | Sin codificación significativa, color = ruido. **Fix**: un color único para todas; reserva color para grupos reales. |
| Scatter con miles de puntos = blob negro | Overplotting. **Fix**: `alpha=0.3`, hexbin (`plt.hexbin`), o agrupar por bin antes. |

## ❓ Preguntas frecuentes

**❓ ¿Pie chart cuándo?**

**Casi nunca.** El ojo humano compara mal ángulos. Para proporciones: bar o stacked bar. Pie tolerable solo con 2-3 categorías y proporciones muy distintas.

**❓ ¿Cuántos bins en un histograma?**

`bins='auto'` (combina Sturges y Freedman-Diaconis) es buen default. Si es estudios académicos: regla de Sturges (`bins=int(np.log2(n)+1)`). Experimenta con 10/30/50 si dudas.

**❓ ¿Boxplot o violinplot?**

**Boxplot**: rápido, 5 estadísticos, outliers claros. **Violinplot**: muestra distribución completa (multimodalidad). Para comparar 3-10 grupos, ambos OK. Para >10, boxplot gana en densidad.

**❓ ¿Errorbars con std o con IC?**

**Std**: dispersión natural de los datos. **IC95% de la media**: incertidumbre del estimador (más pequeño con N grande). Para inferencia, IC. Para describir, std.

**❓ ¿Plot 3D buen idea?**

**Casi nunca.** Oclusión + perspectiva engañan. 2D con color/tamaño suele comunicar mejor. Excepción: superficies analíticas `z = f(x, y)`.

## 🔗 Referencias

- VanderPlas, **cap. 4** §§ 4.2-4.5.
- [matplotlib gallery](https://matplotlib.org/3.10.8/gallery/index.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-036-matplotlib-line-scatter-bar-histogram-boxplot-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-036-matplotlib-line-scatter-bar-histogram-boxplot-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 037 — Matplotlib: subplots y gridspec](../037-matplotlib-subplots-y-gridspec/README.md)
