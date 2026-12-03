# Clase 014 — NumPy: tipos, creación, atributos

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, *Python Data Science Handbook*, **cap. 2** — *Introduction to NumPy*, §§ 2.1–2.2.
> ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno entienda el modelo mental de un `ndarray` — bloque contiguo de memoria con shape, dtype y strides — y sepa crear arrays de las 6 formas más útiles (`array`, `zeros`, `arange`, `linspace`, `random`, desde lista). Sin este modelo, todo el rendimiento de NumPy parece magia.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Explicar** por qué `ndarray` es 50–100× más rápido que `list` (memoria contigua + dtype fijo + sin overhead Python).
2. **Crear arrays** con `np.array`, `np.zeros`, `np.ones`, `np.full`, `np.arange`, `np.linspace`.
3. **Inspeccionar** un array con `shape`, `dtype`, `ndim`, `size`, `nbytes`, `itemsize`.
4. **Cambiar dtype** explícitamente con `astype` y entender promociones implícitas (`int + float = float`).
5. **Generar arrays aleatorios reproducibles** con `np.random.default_rng(seed)`.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | `ndarray`: memoria contigua + dtype fijo | Lo que lo hace rápido. |
| 2 | Creación: `array`, `zeros`, `arange`, `linspace` | Las 6 formas más usadas. |
| 3 | `dtype`: int8/16/32/64, float32/64, bool | Memoria y precisión. |
| 4 | Atributos: shape, dtype, ndim, size, nbytes | Diagnóstico instantáneo. |
| 5 | `astype` y promoción de tipos | El bug clásico de overflow int8. |
| 6 | `random` moderno: `default_rng(seed)` | `np.random.seed` es la API legacy. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Array (`ndarray`) | Una grilla de valores del mismo tipo. |
| `dtype` | El tipo de todos los elementos. |
| `shape` | Cuántos elementos hay en cada dimensión. |
| Byte | La unidad de memoria; son 8 bits. |
| Semilla | El número que fija una secuencia aleatoria. |

**Recorrido de la lección:** el problema → qué es un array → atributos → formas de crear → tipos y desbordes → aleatoriedad → diagnóstico y práctica.

### 1. El problema

Una lista de Python puede mezclar números, textos y otras listas. Para lograrlo guarda **referencias** a objetos repartidos en memoria. Con millones de números, eso ocupa mucho y obliga a revisar el tipo de cada uno en cada operación.

Un array es como un cartón de huevos: todos los huecos son iguales y están ordenados. Perdés flexibilidad, ganás orden: saber dónde está el elemento número 500 es una cuenta.

![Una lista guarda referencias a objetos; un array guarda los valores juntos](img/lista-vs-array.svg)

### 2. Atributos: la ficha del array

```python
import numpy as np

a = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int32)

print(a.shape, a.ndim, a.size)       # (2, 3) 2 6
print(a.dtype, a.itemsize, a.nbytes) # int32 4 24
print(a.strides)                     # (12, 4)
```

A mano: 2 filas × 3 columnas = 6 elementos; cada `int32` ocupa 4 bytes; en total `6 × 4 = 24`. Los `strides` dicen que para bajar una fila hay que saltar 12 bytes (3 elementos) y para avanzar una columna, 4.

Comparemos con una lista. Hay que sumar la lista **y** los objetos enteros a los que apunta.

```python
import sys

n = 1_000_000
lista = list(range(n))
arreglo = np.arange(n, dtype=np.int64)

solo_lista = sys.getsizeof(lista)
con_objetos = solo_lista + sum(map(sys.getsizeof, lista))
print(solo_lista, con_objetos, arreglo.nbytes)
print(round(con_objetos / arreglo.nbytes, 1))   # 4.5
```

En CPython 3.12 de 64 bits la cuenta da unas 4,5 veces más memoria. Mirar solo `getsizeof(lista)` daría casi lo mismo que el array, porque no incluye los números.

### 3. Formas de crear arrays

```python
print(np.zeros(3))                     # [0. 0. 0.]
print(np.ones((2, 2), dtype=int))      # matriz de unos
print(np.full((2, 2), 7))              # matriz de sietes
print(np.arange(0, 10, 2))             # [0 2 4 6 8]  (el 10 queda fuera)
print(np.linspace(0, 1, 5))            # [0.   0.25 0.5  0.75 1.  ]
```

`arange` pide **el paso** y excluye el final. `linspace` pide **cuántos puntos** y por defecto incluye el final. Con decimales, preferí `linspace`: sabés exactamente cuántos valores vas a obtener.

### 4. El tipo importa: desborde

`int8` usa 8 bits y guarda enteros de −128 a 127. Si el resultado se pasa, da la vuelta, como un cuentakilómetros.

![En int8, sumar 100 a 100 da la vuelta y resulta menos 56](img/desborde-int8.svg)

```python
chico = np.array([100, 120, 50], dtype=np.int8)
print(chico + 100)                      # [ -56  -36 -106]
print(chico.astype(np.int16) + 100)     # [200 220 150]
print(np.iinfo(np.int8).min, np.iinfo(np.int8).max)
```

A mano: `100 + 100 = 200`, que no entra; `200 − 256 = −56`. Esa suma no lanzó ningún error. En cambio, NumPy 2 sí lo lanza si el **número de Python** no entra en el tipo:

```python
try:
    chico + 200
except OverflowError as error:
    print(error)
```

Al mezclar tipos, NumPy elige uno más amplio:

```python
print((np.array([1, 2]) + np.array([0.5, 0.5])).dtype)   # float64
print(np.array([1.9, -1.9]).astype(int))                 # [ 1 -1]
```

`astype(int)` **trunca** hacia cero, no redondea.

### 5. Aleatorios reproducibles

Una computadora genera números *pseudoaleatorios*: a partir de la misma semilla sale la misma secuencia. Eso permite repetir un experimento.

```python
primero = np.random.default_rng(42).normal(size=1000)
segundo = np.random.default_rng(42).normal(size=1000)

print(np.array_equal(primero, segundo))               # True
print(primero.shape, round(float(primero.mean()), 3), round(float(primero.std()), 3))
```

La media queda cerca de 0 y el desvío cerca de 1, no exactamente, porque es una muestra. La secuencia puede cambiar entre versiones de NumPy: registrá cuál usaste.

### 6. Diagnóstico, cuándo usarlo y qué sigue

- **Negativos donde sumás positivos:** revisá `dtype`.
- **Decimales que desaparecen:** estás guardando en un array entero.
- **Todo quedó como texto:** se coló un string al crearlo.
- **Usá arrays** para muchos datos numéricos homogéneos. Para tablas con columnas de distintos tipos, pandas (clase 022).
- **No achiques el tipo** sin conocer el rango de tus datos.

En la **clase 015** vas a operar sobre arrays completos sin escribir bucles, con las *ufuncs*.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Cuántos bytes ocupan los datos de `np.zeros((3, 4))`?
2. ¿Qué da `np.arange(1, 4)`?
3. ¿Cuánto es `127 + 1` entre arrays `int8`?
4. ¿Qué diferencia hay entre `size` y `shape`?

**Respuestas**

1. `12 × 8 = 96`, porque el tipo por defecto es `float64`.
2. `[1 2 3]`.
3. `-128`.
4. `size` es el total de elementos; `shape`, el tamaño de cada dimensión.

### Ideas para llevarte

- Un array tiene un solo tipo y elementos de tamaño fijo.
- Mirá `shape` y `dtype` antes de operar.
- Los enteros pueden desbordar sin avisar.
- `linspace` cuenta puntos; `arange` avanza por pasos.
- Fijá la semilla con `default_rng`.

## 📖 Definiciones y características

**`ndarray`**
: Estructura de datos central de NumPy. Buffer de memoria con dtype fijo + metadata (shape, strides). Un array recién creado es contiguo; una vista (p. ej. `a[::2]`) puede no serlo. 50–100× más rápido que list por evitar el overhead de PyObject por elemento y permitir vectorización SIMD.

**`dtype`**
: Tipo de elemento del array: `int8/16/32/64`, `uint8` (imágenes RGB), `float32/64`, `bool`, `complex64/128`. Determina memoria por elemento (`itemsize`) y precisión/rango.

**`shape`**
: Tupla con tamaño de cada dimensión: `(10,)` 1D, `(3, 4)` matriz, `(2, 3, 4)` tensor 3D. `len(shape)` = `ndim`. `prod(shape)` = `size` (total elementos).

**`strides`**
: Bytes que el array salta para moverse 1 paso en cada dimensión. Permite vistas eficientes sin copiar memoria (transpose, slicing). Detalle interno pero útil para entender por qué algunas operaciones son gratis.

**`Generator` (random)**
: API moderno para aleatoriedad: `rng = np.random.default_rng(seed)`. Reemplaza al legacy `np.random.seed()` + funciones globales. Características: PCG64 (mejor algoritmo), múltiples generadores independientes, API consistente.

**Promoción de tipo**
: Cuando operas arrays de dtypes distintos, NumPy promueve al más amplio: `int + float = float`, `int8 + int16 = int16`. La regla evita pérdida silenciosa pero puede generar overflow en otros casos (clase: overflow int8).

## 📂 Dataset / recursos

Sintético: arrays generados en el notebook (escalares, matrices, aleatorios reproducibles). Sin descarga.

## 🧪 Ejercicios

**1.** **Memoria.** Crea `list(range(1_000_000))` y `np.arange(1_000_000)`. Compara `sys.getsizeof` y `arr.nbytes`. Calcula el ratio.

**2.** **Las 6 formas.** Crea: vector 100 ceros, matriz 5×5 unos, vector 0..1 con 50 puntos equiespaciados, matriz 3×3 de 7s, vector de 100 aleatorios uniformes [0,1).

**3.** **Bug de dtype.** Crea `np.array([100, 120, 50], dtype=np.int8)` y suma 100 a cada elemento. Observa el resultado y explica.

**4.** **Diagnóstico.** Dado un array, escribe una función que imprima shape, dtype, ndim, size, nbytes y memoria humana (KB/MB).

**5.** **Random reproducible.** Genera 1000 normales N(0,1) con seed=42. Calcula media y std. Repite — debe dar exactamente lo mismo.

## 📝 Homework verificable

Notebook que: (a) compara memoria list vs ndarray para N=1M con tabla; (b) crea las 6 formas y reporta dtype default de cada una; (c) reproduce el bug de overflow int8 con explicación; (d) función `info(arr)` con diagnóstico completo.

**Criterio de aceptación:** El ratio memoria list (incluidos sus objetos `int`) / ndarray `int64` es >4×. La función `info` reporta todos los atributos.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Desborde silencioso con int8/uint8 | NumPy no lanza excepción — hace wrap-around: `np.array([200], dtype=uint8) + 100` da `44`. **Fix**: usa dtype más amplio (`int32`/`int64`) o `astype` antes de la operación. |
| `np.array([1, 2, 'x'])` queda como `dtype='<U21'` | NumPy promueve TODO a string para ser homogéneo. **Fix**: separa los tipos o usa pandas (que sí permite columnas heterogéneas). |
| `np.empty(3)` con basura en vez de ceros | `empty` NO inicializa — más rápido que `zeros` pero contiene lo que había en memoria. **Fix**: usa `np.zeros` si necesitas ceros garantizados. |
| Reproduzco un experimento con seed y da resultados distintos | Estás usando el API legacy (`np.random.seed`) con varias librerías que también lo modifican. **Fix**: usa `np.random.default_rng(seed)` — independiente, no afecta el estado global. |
| `np.arange(0.1, 1.0, 0.1)` no incluye `1.0` | `arange` excluye el valor final. **Fix**: usa `np.linspace(0.1, 1.0, 10)` que controla N puntos exactos. |

## ❓ Preguntas frecuentes

**❓ ¿`np.array([1,2,3])` o `np.asarray([1,2,3])`?**

`asarray` no copia si ya es ndarray (más eficiente); `array` siempre copia por default. Usa `asarray` cuando aceptas cualquier 'array-like' y no necesitas garantizar copia.

**❓ ¿`float32` o `float64`?**

Default es `float64` — máxima precisión. **`float32`** cuando trabajas con redes neuronales en GPU (la mitad de memoria, suficiente para gradientes), imágenes, o necesitas duplicar la velocidad de IO.

**❓ ¿Cuándo `int32` y cuándo `int64`?**

Default depende del OS (int64 Unix/macOS, int32 Windows pre-numpy 2.0). En 2026, NumPy 2+ usa int64 en todas las plataformas. Solo bajes a int32 si memoria es crítica y sabes que tus valores caben.

**❓ ¿`np.random.seed(42)` ya no se usa?**

Funciona, pero es la API legacy; para código nuevo se recomienda la nueva. Razones: estado global (peligroso), Mersenne Twister (lento), no permite múltiples streams independientes. Usa `default_rng(seed)`.

**❓ ¿Por qué `arr.nbytes` no coincide con `sys.getsizeof(arr)`?**

`nbytes` cuenta solo los datos (`size * itemsize`). `getsizeof` cuenta también el header del objeto ndarray (~100 bytes). Para arrays grandes la diferencia es despreciable.

## 🔗 Referencias

- VanderPlas, **cap. 2**, §§ 2.1–2.2 *Understanding Data Types* + *The Basics of NumPy Arrays*.
- [NumPy user guide — Array creation](https://numpy.org/doc/2.4/user/basics.creation.html)
- [NumPy dtypes](https://numpy.org/doc/2.4/reference/arrays.dtypes.html)
- [`Generator` random API](https://numpy.org/doc/2.4/reference/random/generator.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-014-numpy-tipos-creacion-atributos-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-014-numpy-tipos-creacion-atributos-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 015 — NumPy: ufuncs y vectorización](../015-numpy-ufuncs-y-vectorizacion/README.md)
