# Clase 007 — Comprehensions y generadores

> Parte: **0 — Prerrequisitos** · Fuente: Ramalho, *Fluent Python* 2e — caps. 2 (Sequences) y 17 (Iterators, Generators, Coroutines).
> ⏱️ Duración estimada: **90 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno escriba código Python idiomático: list/dict/set comprehensions en vez de for+append, generadores cuando el dataset no cabe en memoria, y entienda la diferencia fundamental entre **construir una lista** y **producir un iterable perezoso**.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Convertir** loops `for+append` a list/dict/set comprehensions sin perder legibilidad.
2. **Usar generadores** (`yield` y generator expressions) para procesar datos que no caben en RAM.
3. **Distinguir** `[x for x in xs]` (lista) vs `(x for x in xs)` (generador): memoria y consumo.
4. **Encadenar** generadores con `itertools` (`chain`, `islice`, `takewhile`, `groupby`).
5. **Identificar** cuándo NO usar comprehension (lógica compleja, side effects, debug difícil).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | List comprehension: `[expr for x in xs if cond]` | Idiomático, eficiente, legible si es simple. |
| 2 | Dict/set comprehensions | Mismo patrón, otra estructura. |
| 3 | Generator expressions: `(expr for x in xs)` | Perezoso, memoria O(1). |
| 4 | Funciones generadoras con `yield` | Reescribe procesos como streams. |
| 5 | `itertools` — la caja de herramientas | `chain`, `islice`, `groupby`, `accumulate`, `combinations`. |
| 6 | Comprehension vs loop: cuándo NO | Lógica >2 líneas, side effects, debug. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Comprehension | Forma corta de construir una colección a partir de un iterable. |
| Iterable | Algo que se puede recorrer. |
| Iterador | El objeto que entrega los valores de a uno y recuerda dónde va. |
| Generador | Iterador creado con `yield` o con una expresión entre paréntesis. |
| Perezoso | Calcula un valor recién cuando se lo piden. |

**Recorrido de la lección:** el problema → del bucle a la comprehension → `yield` → memoria → encadenar → diagnóstico → práctica.

### 1. El problema

Transformar y filtrar son tareas constantes con datos. Con bucles se escriben varias líneas para una idea, y si guardás cada resultado intermedio, la memoria se llena aunque solo querías un total.

### 2. La intuición

Una **lista** es cocinar todas las empanadas y apilarlas. Un **generador** es cocinar una cuando alguien la pide: ocupa poco, pero la que ya se comió no vuelve.

![Una lista guarda todos los valores y un generador entrega de a uno](img/lista-generador.svg)

### 3. Del bucle a la comprehension

Queremos los cuadrados de los pares de `1` a `6`. A mano: los pares son `2, 4, 6`; sus cuadrados, `4, 16, 36`.

```python
numeros = [1, 2, 3, 4, 5, 6]

con_bucle = []
for n in numeros:
    if n % 2 == 0:
        con_bucle.append(n * n)

compacta = [n * n for n in numeros if n % 2 == 0]
print(compacta, compacta == con_bucle)    # [4, 16, 36] True
```

Se lee en este orden: el `for` (de dónde salen), el `if` (cuáles pasan) y la expresión del principio (qué se guarda).

```python
print({n: n * n for n in numeros[:3]})        # {1: 1, 2: 4, 3: 9}
print({n % 3 for n in numeros})               # {0, 1, 2}
print([n if n % 2 == 0 else 0 for n in numeros])   # [0, 2, 0, 4, 0, 6]
```

El `if` del **final** filtra (puede cambiar cuántos hay). El `if ... else` del **principio** elige un valor (la cantidad no cambia).

### 4. `yield`: una función que se pausa

```python
def contar(hasta):
    n = 1
    while n <= hasta:
        print("  calculando", n)
        yield n                  # entrega y queda en pausa
        n += 1

g = contar(2)                    # todavía no se ejecutó nada del cuerpo
print("creado")
print(next(g))
print(next(g))
print(list(g))                   # []: ya no queda nada
```

Fijate que `creado` aparece **antes** de cualquier `calculando`. Llamar a la función solo crea el generador; cada `next` avanza hasta el siguiente `yield`. Cuando no quedan valores, `next` lanza `StopIteration`, que el `for` maneja solo.

![Secuencia de llamadas a next y pausas en yield](img/yield.svg)

### 5. La diferencia de memoria

```python
import sys
import tracemalloc

lista = [n * n for n in range(100_000)]
perezoso = (n * n for n in range(100_000))
print(sys.getsizeof(perezoso) < 1000 < sys.getsizeof(lista))   # True
print(sum(perezoso) == sum(lista))                             # True
print(sum(perezoso))                  # 0: ya estaba agotado
del lista

def pico(calcular):
    tracemalloc.start()
    calcular()
    _, maximo = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return maximo

con_lista = pico(lambda: sum([n * n for n in range(100_000)]))
con_generador = pico(lambda: sum(n * n for n in range(100_000)))
print(con_lista > 100 * con_generador)     # True
```

`sys.getsizeof` mide solo el contenedor, no los objetos que referencia; `tracemalloc` registra el pico de memoria pedida por Python. Usar menos memoria **no** significa ser más rápido.

### 6. Encadenar pasos

Los generadores se conectan como una cinta transportadora: cada dato recorre todos los pasos antes de que entre el siguiente.

```python
from itertools import groupby, islice

lineas = ["ana,8", "beto,3", "", "caro,6"]
no_vacias = (t for t in lineas if t)
pares = (t.split(",") for t in no_vacias)
aprobadas = (nombre for nombre, nota in pares if int(nota) >= 4)
print(list(aprobadas))                    # ['ana', 'caro']

def naturales():
    n = 0
    while True:
        yield n
        n += 1

print(list(islice(naturales(), 5)))       # [0, 1, 2, 3, 4]

datos = ["a", "b", "a"]
print([k for k, _ in groupby(datos)])          # ['a', 'b', 'a']
print([k for k, _ in groupby(sorted(datos))])  # ['a', 'b']
```

`groupby` solo agrupa vecinos iguales; por eso se ordena antes.

### 7. Diagnóstico, uso y puente

1. **La segunda pasada sale vacía:** el generador se agotó; creá otro.
2. **El error aparece lejos de donde lo creaste:** se calcula al consumir.
3. **`len(g)` o `g[0]` fallan:** un generador no tiene largo ni índices.
4. **No se entiende en una lectura:** volvé al `for`.

Usá una lista si vas a recorrer varias veces o necesitás índices; un generador si vas a consumir una sola vez. `sorted` necesita juntar todos los datos, así que corta la ventaja de memoria. En la **clase 008** vas a profundizar en funciones, y vas a ver `lambda` y closures.

### Practicá antes de los ejercicios

1. ¿Qué da `[x for x in range(5) if x > 2]`?
2. ¿Cuándo se ejecuta el cuerpo de una función generadora?
3. Si hacés `list(g)` dos veces, ¿qué sale la segunda?
4. ¿Por qué `list(naturales())` no es una buena idea?

**Respuestas**

1. `[3, 4]`.
2. Cuando se le pide un valor, no al llamarla.
3. Una lista vacía.
4. Porque el generador es infinito; hay que cortarlo, por ejemplo con `islice`.

### Ideas para llevarte

- Comprehension para una transformación clara.
- Paréntesis: perezoso; corchetes: todo en memoria.
- Un generador se recorre una sola vez.
- Memoria y velocidad son preguntas distintas.

## 📖 Definiciones y características

**List comprehension**
: Expresión `[expr for x in iterable if cond]` que **construye una lista** completa en memoria. Equivalente idiomático a `for + append + if`. Más rápida y legible *si la expresión es simple*.

**Generator expression**
: Lo mismo pero con paréntesis `(expr for x in iterable if cond)`. Devuelve un **generador perezoso**: produce cada valor on-demand, memoria O(1). Solo puedes recorrerlo una vez.

**Iterador**
: Objeto con métodos `__iter__()` y `__next__()`; este último devuelve el siguiente valor o lanza `StopIteration`. Es lo que está *detrás* de un for. Características: lazy, single-pass, memoria O(1).

**Generador**
: Función con `yield` (o generator expression) que produce un iterador. Cada `yield` pausa la función y emite un valor; al siguiente next() retoma desde ahí. Mantiene el estado local entre llamadas.

**`itertools`**
: Librería stdlib con bloques perezosos componibles: `chain` (concatena), `islice` (slicing perezoso), `groupby` (agrupa consecutivos), `accumulate` (sum/prod corridos), `takewhile`, `combinations`, `product`.

## 📂 Dataset / recursos

Datos sintéticos: rango grande de números (1M elementos) para mostrar diferencia memoria lista vs generador. Sin descarga.

## 🧪 Ejercicios

**1.** **De for a comprehension.** Toma 3 loops `for+append` (cuadrados, filtra pares, mapea a strings) y conviértelos.

**2.** **Generador de Fibonacci infinito.** Función con `yield` que produce Fibonacci. Úsala con `itertools.islice` para tomar los primeros 20.

**3.** **Memoria: lista vs generador.** Mide RAM (con `tracemalloc`) de `sum([i*i for i in range(10_000_000)])` vs `sum(i*i for i in range(10_000_000))`. Reporta la diferencia.

**4.** **Procesa CSV línea por línea.** Lee un archivo grande con `yield` línea por línea, filtra por una condición, cuenta sin cargar todo en memoria.

**5.** **Pivot con dict comprehension.** Dada `list[tuple[str, int]]` (nombre, puntaje), construye `dict[str, list[int]]` agrupando puntajes por nombre.

## 📝 Homework verificable

Notebook que: (1) reescribe 3 loops como comprehensions, (2) implementa generador Fibonacci con `islice`, (3) comparativa RAM lista vs generador con `tracemalloc` y tabla de resultados, (4) lee un CSV ≥10k filas con generador y filtra sin cargar entero.

**Criterio de aceptación:** La medición de RAM muestra >100× menos memoria con generador. CSV se procesa sin OOM.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Iteré un generador y la segunda vez está vacío | Los generadores son **single-pass**. Tras consumir, están agotados. **Fix**: convierte a lista (`list(gen)`) si necesitas recorrer más veces — pierdes memoria O(1). |
| `MemoryError` al hacer `[expensive(x) for x in millones]` | Construyes lista completa en RAM. **Fix**: usa generator expression `(expensive(x) for x in millones)` y consúmelo perezosamente con `sum()`, `next()`, `for`. |
| `itertools.groupby` me agrupa raro | Solo agrupa **elementos consecutivos** con misma key. Si los datos no están ordenados por la key, primero `sorted(data, key=...)`. |
| Generator expression dentro de función falla con `'generator' object is not subscriptable` | Estás haciendo `gen[0]` — generadores no son indexables. **Fix**: `next(gen)` para el primer valor, o `list(gen)[0]` si necesitas acceso aleatorio. |
| List comprehension con `if-else` no funciona como espero | `if` al final filtra; `if-else` va al principio: `[x if x > 0 else 0 for x in nums]` (clip). NO `[x for x in nums if x > 0 else 0]` (syntax error). |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo comprehension y cuándo for clásico?**

Comprehension cuando es **una expresión** clara en 1 línea. For clásico cuando hay >2 statements, side effects (print, mutación), o la lógica es más legible explícita.

**❓ ¿Generator expression o list?**

Generator si el resultado solo se consume una vez y N es grande (RAM importa). List si necesitas recorrer 2+ veces, indexar, o hacer `len()`. Truco: `sum(x*x for x in xs)` evita lista temporal vs `sum([x*x for x in xs])`.

**❓ ¿Cuánto más rápido es vs un for tradicional?**

~10-30%, no mil veces más. La ganancia real es legibilidad. Si necesitas mil veces, no es comprehension lo que buscas — es numpy/vectorización (clase 015).

**❓ ¿Generador infinito (`while True: yield ...`) es buena idea?**

Sí, pero ojo: **nunca** lo conviertas a lista directo (`list(gen)`) — bucle infinito hasta OOM. Acopla con `itertools.islice(gen, N)` para truncar.

**❓ `yield from` vs `yield`?**

`yield from sub_iterable` delega: yieldea todos los valores del sub-iterable. Equivale a `for x in sub: yield x` pero más rápido y propaga `send()`/`throw()` correctamente. Útil para componer generadores.

## 🔗 Referencias

- Ramalho, *Fluent Python* 2e — caps. 2 y 17.
- [PEP 202 — List Comprehensions](https://peps.python.org/pep-0202/)
- [PEP 255 — Simple Generators](https://peps.python.org/pep-0255/)
- [`itertools` docs](https://docs.python.org/3.12/library/itertools.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-007-comprehensions-y-generadores-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-007-comprehensions-y-generadores-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 008 — Funciones: args, kwargs, lambdas, closures](../008-funciones-args-kwargs-lambdas-closures/README.md)
