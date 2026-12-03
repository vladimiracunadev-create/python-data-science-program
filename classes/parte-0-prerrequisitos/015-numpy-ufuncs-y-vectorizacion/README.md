# Clase 015 — NumPy: ufuncs y vectorización

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 2**, § 2.3 *Computation on NumPy Arrays: Universal Functions*.
> ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno **abandone los `for` loops** sobre arrays NumPy y use ufuncs (universal functions) para operaciones elementwise — la fuente real del speedup. Ufuncs son C compilado vectorizado; un `for` Python sobre array es lo peor de ambos mundos.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Identificar** una ufunc (`np.add`, `np.multiply`, `np.sin`, `np.exp`, `np.log`, comparadores).
2. **Reemplazar** un `for+append` por una expresión vectorizada y medir el speedup.
3. **Usar el parámetro `out=`** para escribir el resultado in-place (evita allocar memoria extra).
4. **Combinar** ufuncs con operadores aritméticos (`+`, `-`, `*`, `/`, `**`).
5. **Reconocer** las trampas de la vectorización (overflow, NaN propagación, división por cero).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | ¿Qué es una ufunc? | Función C vectorizada elementwise. |
| 2 | Ufuncs unarias y binarias | `np.exp(x)` vs `np.add(x, y)`. |
| 3 | Operadores → ufuncs | `a + b` ≡ `np.add(a, b)`. |
| 4 | `out=` para in-place | Memoria O(1) extra. |
| 5 | Trampas: overflow, NaN, inf, división por cero | NumPy avisa pero no para. |
| 6 | `np.where(cond, a, b)` | Ternario vectorizado. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Array (`ndarray`) | Tabla de valores de un mismo tipo, la estructura básica de NumPy. |
| dtype | El tipo de esos valores: enteros, decimales, booleanos. |
| ufunc | Función de NumPy que se aplica a cada elemento sin que escribas un bucle. |
| Vectorizar | Expresar el cálculo sobre el array entero y no elemento por elemento. |
| `inf` / `nan` | "Infinito" y "no es un número": resultados especiales de los decimales. |

**Recorrido de la lección:** el problema → la intuición → una cuenta a mano → ufuncs en código → `np.where` → memoria → trampas → práctica.

### 1. El problema

Tenés un millón de precios y querés sumarles el IVA. Con un `for`, Python repite un millón de veces el mismo trabajo previo: averiguar de qué tipo es cada objeto, buscar la operación adecuada y crear un objeto nuevo. La cuenta en sí es lo de menos; lo caro es todo lo que la rodea.

NumPy resuelve esto porque en un array todos los valores tienen el mismo tipo. Esa decisión se toma **una sola vez** y después un bucle compilado recorre la memoria.

### 2. La intuición

Pensá en sellar mil sobres. Una forma es leer las instrucciones antes de cada sobre. La otra es leerlas una vez y sellar los mil de corrido. El bucle de Python hace lo primero; una ufunc, lo segundo. El bucle no desaparece: se mueve a un lugar donde cada vuelta cuesta mucho menos.

### 3. Una cuenta a mano

Cuatro productos, con precios `[100, 250, 80, 40]` y cantidades `[2, 1, 5, 10]`. El total por producto empareja las posiciones:

- posición 0: `100 × 2 = 200`
- posición 1: `250 × 1 = 250`
- posición 2: `80 × 5 = 400`
- posición 3: `40 × 10 = 400`

A eso se le llama operar **elemento a elemento** (*elementwise*).

![Dos arrays de cuatro posiciones se multiplican columna por columna](img/elemento-a-elemento.svg)

### 4. Las ufuncs en código

```python
import numpy as np

precios = np.array([100, 250, 80, 40])
cantidades = np.array([2, 1, 5, 10])

total = precios * cantidades              # el operador * llama a np.multiply
print(total)                              # [200 250 400 400]
print(np.multiply(precios, cantidades))   # lo mismo, escrito como función
print(precios * 1.19)                     # un número solo se aplica a todos
print(np.sqrt(np.array([1, 4, 9])))       # ufunc unaria: un array de entrada
print(total > 300)                        # comparar también es una ufunc
```

Hay ufuncs **unarias** (una entrada: `np.sqrt`, `np.exp`, `np.log`, `np.abs`) y **binarias** (dos entradas: `np.add`, `np.multiply`, `np.maximum`). Fijate que `precios * 1.19` devuelve decimales: el dtype del resultado depende de las entradas.

Para comprobar que la versión vectorizada hace **lo mismo** que el bucle, calculá las dos y comparalas. La velocidad medila aparte, porque cambia de una máquina a otra:

```python
x = np.arange(100_000)
con_bucle = np.array([v * v + 2 * v + 1 for v in x.tolist()])
vectorizado = x.astype(np.int64) ** 2 + 2 * x + 1

print(np.array_equal(con_bucle, vectorizado))   # True
```

El `astype(np.int64)` asegura enteros de 64 bits, porque esos cuadrados no caben en 32. En Jupyter, usá `%timeit` sobre cada versión. En la máquina donde se preparó esta clase, con un millón de elementos la vectorizada fue unas 17 veces más rápida que la comprensión de lista.

### 5. Elegir entre dos valores: `np.where`

Un `if` común decide **una** vez. `np.where(condición, a, b)` decide para cada posición.

![La condición genera booleanos y cada uno elige entre aprobó y reprobó](img/where.svg)

```python
notas = np.array([5.5, 3.0, 4.0, 2.5])
estado = np.where(notas >= 4, "aprobó", "reprobó")
print(estado)   # ['aprobó' 'reprobó' 'aprobó' 'reprobó']
```

Ojo: `a` y `b` se calculan **completos** antes de elegir. Para dividir solo donde se puede, usá los parámetros `where=` y `out=` de la ufunc:

```python
d = np.array([2.0, 0.0, 4.0])
inverso = np.divide(1.0, d, out=np.zeros_like(d), where=d != 0)
print(inverso)   # [0.5  0.   0.25]
```

`out` indica dónde escribir y `where` en qué posiciones calcular. Las demás conservan lo que `out` ya tenía, en este caso un cero.

### 6. Ahorrar memoria con `out=`

`a * 2 + 1` crea arrays nuevos para guardar los resultados. Si no necesitás el original, podés escribir encima:

```python
a = np.array([1.0, 2.0, 3.0])
np.multiply(a, 2, out=a)   # a pasa a valer [2, 4, 6]
np.add(a, 1, out=a)        # y ahora [3, 5, 7]
print(a)                   # [3. 5. 7.]
```

Las formas `a *= 2` y `a += 1` hacen lo mismo. El destino tiene que admitir el tipo del resultado: un array de enteros no puede recibir decimales.

### 7. Diagnóstico: las trampas

```python
with np.errstate(divide="ignore", invalid="ignore"):   # silencia los avisos acá
    print(np.array([1.0, 0.0, -1.0]) / 0)              # [ inf  nan -inf]

con_hueco = np.array([1.0, np.nan, 3.0])
print(con_hueco.sum(), np.nansum(con_hueco))           # nan 4.0

chicos = np.array([100, 100], dtype=np.int8)           # int8 llega hasta 127
print(chicos + chicos)                                 # [-56 -56]
```

El último caso es el más peligroso: el entero **da la vuelta** sin lanzar error. Ante un resultado raro, revisá en este orden: `a.dtype`, `a.shape`, `np.isnan(a).sum()` (para decimales) y `a.min()`, `a.max()`.

**Cuándo vectorizar:** cuando la misma operación se aplica a muchos números. **Cuándo no forzarlo:** si cada paso depende del anterior de una forma que ninguna función de NumPy cubre, o si son diez elementos y el bucle se lee mejor.

**Puente:** hasta acá, entran *n* números y salen *n*. En la **clase 016** vas a hacer lo contrario: resumir muchos números en unos pocos.

### Practicá antes de los ejercicios

1. ¿Qué devuelve `np.array([1, 2, 3]) * np.array([4, 5, 6])`?
2. ¿Cómo convertís en cero los negativos y dejás el resto igual, creando un array nuevo?
3. ¿Por qué `np.add(enteros, 0.5, out=enteros)` falla?
4. ¿Cuánto da `np.array([2.0, np.nan]).mean()`?

**Respuestas**

1. `[4, 10, 18]`: multiplica posición con posición.
2. `np.where(a < 0, 0, a)` o `np.maximum(a, 0)`.
3. Porque el resultado es decimal y no puede guardarse en un array de enteros.
4. `nan`. Para ignorar el hueco se usa `np.nanmean`, que da `2.0`.

### Ideas para llevarte

- Una ufunc aplica la operación a cada elemento con un bucle compilado.
- Los operadores `+`, `*`, `>` sobre arrays son ufuncs.
- `np.where` elige entre valores ya calculados.
- `out=` reutiliza memoria; el dtype del destino importa.
- NumPy puede avisar, o ni eso: revisá `nan`, `inf` y desbordes.

## 📖 Definiciones y características

**Ufunc (universal function)**
: Función NumPy implementada en C que opera **elementwise** y vectorizada (SIMD cuando posible). Características: rápida (10-100× vs Python), broadcasting automático, soporta `out=` para in-place.

**Vectorización**
: Operar sobre arrays completos en vez de loops Python: `arr * 2` en vez de `[x*2 for x in arr]`. La operación corre en C compilado sobre memoria contigua, sin overhead del intérprete por elemento.

**In-place (`out=`)**
: Escribir el resultado de una ufunc en un array existente, sin allocar memoria nueva: `np.multiply(a, 2, out=a)`. Útil con arrays grandes donde la copia temporal duplicaría la memoria pico.

**Propagación de NaN**
: Cualquier operación que tenga `NaN` como input produce `NaN`. `np.array([1, np.nan, 3]).sum()` → `nan`. Para ignorar usa variantes `nan*`: `nansum`, `nanmean`, `nanmedian`.

**`np.where(cond, a, b)`**
: Ternario vectorizado: para cada elemento, si `cond` es True usa `a`, si no usa `b`. Equivale a `[a if c else b for c, a, b in zip(cond, a, b)]` pero mucho más rápido (decenas de veces).

## 📂 Dataset / recursos

Sintético: arrays grandes para benchmark. Sin descarga.

## 🧪 Ejercicios

**1.** **Benchmark.** Calcula `[x*x + 2*x + 1 for x in range(1_000_000)]` vs `arr*arr + 2*arr + 1`. Mide con `%timeit`.

**2.** **Logaritmo y exponencial.** Con `np.exp` y `np.log`, verifica que `log(exp(x)) ≈ x` para 1000 valores. Reporta el error máximo.

**3.** **In-place vs alloc.** `arr = arr * 2 + 1` vs `np.multiply(arr, 2, out=arr); np.add(arr, 1, out=arr)`. Compara `tracemalloc`.

**4.** **`np.where` ternario.** Dado un array de notas, crea otro array con `'aprobado'` si nota >= 4, `'reprobado'` si no.

**5.** **Trampa NaN.** Crea `np.array([1, 2, np.nan, 4]).sum()` y `.mean()`. Compara con `np.nansum` y `np.nanmean`.

## 📝 Homework verificable

Notebook: (a) reescribe 3 loops como expresiones vectorizadas + tabla con `%timeit` (3 N distintos); (b) demuestra `out=` con `tracemalloc`; (c) usa `np.where` para clasificar datos; (d) maneja NaN con `nansum/nanmean` y compara con propagación.

**Criterio de aceptación:** Speedup de al menos 5× en N=1M (el valor exacto depende de la máquina). `out=` muestra memoria ≈ 0 extra. NaN-handling correcto.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `for i in range(len(arr)): arr[i] = ...` es lentísimo | Loops Python sobre array NumPy = lo peor de ambos mundos. **Fix**: reescribe como expresión vectorizada (`arr = ...`) o usa ufunc explícita. |
| RuntimeWarning: divide by zero / invalid value | NumPy avisa pero no para: `1/0` → `inf`, `0/0` → `nan`. **Fix**: filtra antes (`arr[arr != 0]`) o silencia con `np.errstate(divide='ignore', invalid='ignore')`. |
| `out=` con dtype incompatible | `np.add(int_arr, 0.5, out=int_arr)` falla — float no cabe en int. **Fix**: convierte primero (`arr = arr.astype(float)`) o usa array distinto como destino. |
| Resultado de `np.where` no es lo esperado | Los 3 args se evalúan **completos**: `np.where(arr!=0, 1/arr, 0)` calcula `1/arr` para TODOS los elementos (los ceros disparan el aviso de división por cero). **Fix**: `np.divide(1.0, arr, out=np.zeros(arr.shape), where=arr!=0)`. |
| `arr.sum()` da NaN y no sé por qué | Hay un NaN escondido en el array. **Fix**: `print(np.isnan(arr).sum())` para contar; usa `np.nansum()` para ignorar. |

## ❓ Preguntas frecuentes

**❓ ¿Cuánto más rápido es vectorizar?**

Suele ser de 10× a 100× para arrays de 1M elementos, según la operación y la máquina. Para arrays pequeños (<100), la ganancia es menor o nula (overhead constante). Mide con `%timeit`, no asumas.

**❓ ¿`arr + 1` o `np.add(arr, 1)`?**

Equivalentes. Operadores son sintaxis dulce sobre ufuncs. Usa `np.add(...)` cuando necesitas `out=` (in-place) o `where=` (mask).

**❓ ¿NumPy aprovecha mi GPU?**

**No** — solo CPU. Para GPU: CuPy (drop-in replacement), PyTorch tensors, JAX. NumPy 2 está mejorando vectorización CPU (SIMD wider, BLAS) pero sigue siendo CPU.

**❓ ¿Por qué `arr ** 2` es más rápido que `arr * arr`?**

Suelen empatar (`**` también es ufunc). Para potencias enteras pequeñas (2, 3), NumPy a veces usa atajos. Mide con `%timeit` en tu caso específico.

**❓ ¿`np.where` o boolean mask?**

**Mask** (`arr[cond] = valor`) si vas a modificar in-place o filtrar (`arr[arr>0]`). **`np.where(cond, a, b)`** si necesitas un array nuevo con dos valores posibles según condición.

## 🔗 Referencias

- VanderPlas, **cap. 2** § 2.3 *Computation on NumPy Arrays*.
- [NumPy ufuncs reference](https://numpy.org/doc/2.4/reference/ufuncs.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-015-numpy-ufuncs-y-vectorizacion-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-015-numpy-ufuncs-y-vectorizacion-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 016 — NumPy: agregaciones](../016-numpy-agregaciones/README.md)
