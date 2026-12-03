# Clase 016 — NumPy: agregaciones

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 2** § 2.4 *Aggregations: Min, Max, and Everything in Between*.
> ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno reduzca arrays a estadísticos (sum, mean, std, percentile, min, max) controlando el `axis` correcto — la fuente del 50% de los bugs de pandas/sklearn cuando alguien se confunde de eje. También: variantes `nan*` y reducciones acumulativas.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Calcular** sum, mean, std, var, median, percentile sobre arrays.
2. **Controlar el eje** con `axis=0` (a lo largo de filas, da resultado por columna) y `axis=1` (a lo largo de columnas, da por fila).
3. **Usar variantes `nan*`** (nansum, nanmean, etc.) cuando hay datos faltantes.
4. **Reducciones acumulativas** con `cumsum` y `cumprod`.
5. **Encontrar índice** del min/max con `argmin`/`argmax`.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Reducciones básicas | sum, mean, std, var, min, max, median, percentile. |
| 2 | Eje: el bug más común | `axis=0` reduce filas (resultado por columna). |
| 3 | Variantes NaN-aware | nansum, nanmean, nanmedian, nanstd. |
| 4 | Acumulativas | cumsum, cumprod — útiles para series temporales. |
| 5 | argmin/argmax | Posición del extremo. |
| 6 | `all` y `any` | Reducciones booleanas. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Agregación | Resumir varios números en uno: suma, promedio, máximo. |
| `shape` | El tamaño de cada dimensión; `(2, 3)` son 2 filas y 3 columnas. |
| `axis` | La dimensión que se recorre y que desaparece del resultado. |
| Mediana | El valor del medio cuando los datos están ordenados. |
| Desviación estándar | Cuánto se alejan, típicamente, los datos de su promedio. |

**Recorrido de la lección:** el problema → la intuición → los ejes a mano → estadísticos → posiciones y acumulados → datos faltantes → diagnóstico → práctica.

### 1. El problema

Una planilla con las ventas de cada tienda y cada día tiene miles de celdas. Nadie toma decisiones leyéndolas una por una: se pregunta cuánto vendió **cada tienda**, cuál fue el mejor **día** o cuán estables son las ventas. Todas esas preguntas convierten muchos números en pocos.

### 2. La intuición

Imaginá una hoja de cálculo. Podés sacar totales **al pie** (uno por columna) o **al margen** (uno por fila). El parámetro `axis` es la forma de decirle a NumPy cuál de los dos querés.

### 3. Un ejemplo a mano

Dos filas (días) y tres columnas (tiendas):

```text
10  20  30
40  50  60
```

- Sumar **bajando** por las filas: `10+40`, `20+50`, `30+60` → `[50, 70, 90]`.
- Sumar **recorriendo** las columnas: `10+20+30`, `40+50+60` → `[60, 150]`.
- Sumar todo: `210`.

![La suma por axis 0 deja tres totales y por axis 1 deja dos](img/ejes.svg)

La regla: partís de `(2, 3)`. Con `axis=0` desaparece el 2 y queda `(3,)`. Con `axis=1` desaparece el 3 y queda `(2,)`.

```python
import numpy as np

ventas = np.array([[10, 20, 30],
                   [40, 50, 60]])

print(ventas.sum())          # 210
print(ventas.sum(axis=0))    # [50 70 90]   un total por tienda
print(ventas.sum(axis=1))    # [ 60 150]    un total por día
print(ventas.mean(axis=0))   # [25. 35. 45.]
print(ventas.mean(axis=1, keepdims=True).shape)   # (2, 1): el eje queda con tamaño 1
```

### 4. Centro y dispersión

El promedio (**media**) usa todos los valores, así que uno muy grande lo arrastra. La **mediana** solo mira quién quedó en el medio.

![Ocho datos con un valor extremo: la media queda lejos de la mediana](img/media-mediana.svg)

```python
datos = np.array([2, 3, 3, 4, 5, 5, 6, 40])

print(datos.mean())                        # 8.5
print(np.median(datos))                    # 4.5
print(np.percentile(datos, [25, 50, 75]))  # [3.   4.5  5.25]
```

El **percentil 25** es el punto que deja alrededor del 25 % de los datos por debajo. Cuando cae entre dos observaciones, NumPy interpola, y por eso puede devolver un número que no está en los datos.

La desviación estándar se arma en cuatro pasos. Con `[2, 4, 6]`: la media es `4`; las distancias son `[-2, 0, 2]`; sus cuadrados, `[4, 0, 4]`; se promedian y se saca la raíz.

```python
x = np.array([2, 4, 6])
print(x.std())         # 1.632993...  divide por N (3)
print(x.std(ddof=1))   # 2.0          divide por N - 1 (2)
```

Se usa `ddof=1` cuando los datos son una **muestra** y querés estimar la dispersión de la población completa.

### 5. Posiciones y acumulados

```python
print(ventas.max(), ventas.argmax())               # 60 5   valor y posición plana
print(np.unravel_index(ventas.argmax(), ventas.shape))   # fila 1, columna 2
print(ventas.argmax(axis=0))                       # [1 1 1]  mejor día de cada tienda

retornos = np.array([0.10, -0.50, 0.20])
print(np.cumsum([10, 20, 30]))                     # [10 30 60]
print(np.cumprod(1 + retornos).round(2))           # [1.1  0.55 0.66]
```

Los acumulados no reducen: devuelven un valor por cada paso. En el ejemplo, la suma de los retornos es −20 %, pero el capital termina en 0.66, una pérdida del 34 %: los retornos se **multiplican**, no se suman.

Para preguntas de sí o no están `any` y `all`:

```python
print((ventas > 50).any())          # True: al menos una celda
print((ventas > 5).all(axis=0))     # [ True  True  True]
```

### 6. Datos faltantes

```python
temperaturas = np.array([20.0, np.nan, 24.0, 22.0])

print(temperaturas.mean())               # nan
print(np.nanmean(temperaturas))          # 22.0
print(np.isnan(temperaturas).sum())      # 1 dato faltante
print(np.isnan(temperaturas).mean())     # 0.25, o sea el 25 %
```

`nanmean` divide por la cantidad de datos **presentes**. Eso es cómodo, pero informá siempre cuántos faltaban: un promedio calculado con el 5 % de los datos no vale lo mismo.

### 7. Diagnóstico y uso

- **El resultado tiene un largo inesperado:** imprimí `shape` antes y después; casi siempre es el eje equivocado. Usá matrices no cuadradas para probar, porque en una de 3×3 el error pasa inadvertido.
- **Sale `nan`:** contá los faltantes con `np.isnan(a).sum()`.
- **Tu `std` no coincide con pandas:** pandas usa `ddof=1` por defecto y NumPy `ddof=0`.
- **Cuándo no resumir:** un promedio puede esconder dos grupos muy distintos. Mirá también mínimo, máximo y percentiles.

**Puente:** con `keepdims=True` el resultado conserva sus dimensiones. En la **clase 017** vas a ver por qué eso permite restarle a cada fila su propio promedio.

### Practicá antes de los ejercicios

1. Una matriz tiene shape `(365, 5)`. ¿Qué shape tiene `m.mean(axis=0)`?
2. En `[1, 2, 100]`, ¿cuál describe mejor un valor típico, la media o la mediana?
3. ¿Qué devuelve `np.cumsum([1, 1, 1])`?
4. ¿Qué hace `np.array([3, 9, 4]).argmax()`?

**Respuestas**

1. `(5,)`: desaparecen los 365 días y queda un promedio por tienda.
2. La mediana (`2`): la media (`34.33`) está arrastrada por el 100.
3. `[1, 2, 3]`.
4. Devuelve `1`, la posición del 9, no el 9.

### Ideas para llevarte

- El eje indicado es el que desaparece.
- Media y mediana responden preguntas distintas.
- `argmax` da posiciones; `max` da valores.
- Las funciones `nan*` ignoran huecos, pero hay que informar cuántos eran.
- `ddof` explica diferencias entre bibliotecas.

## 📖 Definiciones y características

**Agregación / reducción**
: Operación que **colapsa** un array a menos dimensiones: `sum`, `mean`, `std`, `min`, `max`, `argmax`. Sin `axis`, reduce a un escalar; con `axis=N`, elimina la dimensión N.

**`axis=0` vs `axis=1`**
: **Regla**: el axis que pasas es el que **desaparece**. En matriz `(filas, cols)`: `axis=0` colapsa filas → un valor por columna; `axis=1` colapsa cols → un valor por fila. Mnemónico inverso al que muchos esperan.

**`argmin` / `argmax`**
: Devuelven el **índice** del extremo (no el valor). `arr.argmax()` = posición del máximo; `arr[arr.argmax()]` = valor máximo. Con `axis=` devuelven array de índices por fila/columna.

**Variantes `nan*`**
: Versiones que **ignoran NaN** en vez de propagarlo: `nansum`, `nanmean`, `nanstd`, `nanmin`, `nanmax`, `nanmedian`, `nanpercentile`, `nanargmax`. Útiles cuando los datos tienen missing.

**Acumulativas (`cumsum`, `cumprod`)**
: No colapsan — devuelven array de igual shape con valores acumulados hasta cada posición. Útiles para series temporales (precio acumulado, drawdown).

**`percentile` / `quantile`**
: Valor por debajo del cual cae el N% de los datos. `np.percentile(arr, 50)` = mediana. `np.percentile(arr, [25, 50, 75])` = cuartiles.

## 📂 Dataset / recursos

Sintético (matriz aleatoria 100×10 simulando "10 features × 100 muestras") generado en el notebook. Sin descarga.

## 🧪 Ejercicios

**1.** **Promedio por columna.** Dada matriz 100×4 de ventas (filas=día, cols=tienda), calcula la media por tienda y por día.

**2.** **Estadísticos completos.** Para un array de 1000 normales, reporta mean, std, median, p25, p75, min, max.

**3.** **Con NaN.** Inserta 50 NaN aleatorios en el array anterior. Compara `mean` (propaga) vs `nanmean`.

**4.** **Cumsum.** Genera array de retornos diarios aleatorios. Calcula el precio acumulado con `cumprod(1+r)`.

**5.** **Mejor tienda.** Con la matriz del ejercicio 1, usa `argmax(axis=0)` para encontrar el día de mayor venta de cada tienda.

## 📝 Homework verificable

Notebook con matriz simulada 365 días × 5 tiendas de ventas, reportando: media/std por tienda, mejor y peor día de cada tienda, cumsum total anual, % de días con NaN simulados (20 aleatorios) usando variantes nan*.

**Criterio de aceptación:** Eje correcto en todas las agregaciones; valores reproducibles con seed.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `M.sum(axis=0)` da resultado por columna y esperaba por fila | Confusión clásica. **Regla**: `axis=0` reduce **filas** (resultado per-column). **Fix**: si querías por fila, usa `axis=1`. Memoriza: "el axis que pasas desaparece". |
| `arr.mean()` da NaN aunque solo hay un par de NaN | Cualquier NaN propaga. **Fix**: `np.nanmean(arr)` o filtra antes (`arr[~np.isnan(arr)]`). |
| `np.argmax(matriz)` devuelve un solo número raro | Sin `axis`, aplana el array primero y devuelve un índice **lineal**. **Fix**: `argmax(axis=0)` o `axis=1` para obtener índices por dimensión; o `np.unravel_index(argmax, shape)` para coordenadas. |
| `np.percentile([1,2,3,4], 50)` da `2.5` no `2` | Interpolación lineal por default. Si quieres el valor exacto del dataset, usa `method='nearest'` o `method='lower'`. |
| `cumsum` de floats acumula error de redondeo en arrays largos | Sumas múltiples introducen error numérico. **Fix**: si necesitas precisión, `np.cumsum(arr, dtype=np.float64)` (ayuda si los datos son `float32`); para una suma total muy precisa, `math.fsum`. |

## ❓ Preguntas frecuentes

**❓ ¿`arr.sum()` o `np.sum(arr)`?**

Equivalentes. Método del array (`.sum()`) es más legible en cadenas (`arr.clip(0).sum()`). Función (`np.sum`) acepta también listas (no solo ndarray).

**❓ ¿Cómo recuerdo qué axis colapsa cuál?**

**El axis que pasas es el que desaparece.** Si shape es `(3, 4)` y haces `sum(axis=0)`, queda `(4,)` — desapareció dim 0. Si `axis=1`, queda `(3,)`.

**❓ ¿`std` usa N o N-1?**

Default `ddof=0` (divide por N — desviación poblacional). Para desviación muestral (N-1), `arr.std(ddof=1)`. Pandas usa N-1 por default y en SciPy depende de la función — cuidado al comparar.

**❓ ¿`np.median` ignora NaN?**

No — usa `np.nanmedian`. Mismo patrón que `mean`/`nanmean`.

**❓ ¿Hay una agregación 'top-3' built-in?**

No directa. Usa `np.partition(arr, -3)[-3:]` para los 3 mayores (más rápido que sort completo). Si necesitas ordenados, `.sort()` después.

## 🔗 Referencias

- VanderPlas, **cap. 2** § 2.4.
- [NumPy statistics functions](https://numpy.org/doc/2.4/reference/routines.statistics.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-016-numpy-agregaciones-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-016-numpy-agregaciones-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 017 — NumPy: broadcasting](../017-numpy-broadcasting/README.md)
