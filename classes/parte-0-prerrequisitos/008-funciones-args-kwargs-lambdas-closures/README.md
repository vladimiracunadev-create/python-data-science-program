# Clase 008 — Funciones: args, kwargs, lambdas, closures

> Parte: **0 — Prerrequisitos** · Fuente: Ramalho, *Fluent Python* 2e — cap. 7 (Functions as First-Class Objects), cap. 9 (Decorators and Closures).
> ⏱️ Duración estimada: **90 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno use funciones como ciudadanos de primera clase: pasarlas como argumento, retornarlas, escribir lambdas cuando aportan, y entender closures — la base de los decoradores que verán más adelante. Sin esto, el código pandas/sklearn parece magia.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Definir funciones** con argumentos posicionales, keyword-only, `*args` y `**kwargs`.
2. **Pasar funciones como argumento** (callbacks: `sorted(xs, key=fn)`, `df.apply(fn)`).
3. **Usar lambdas** donde son legibles (callbacks cortos) y evitarlas donde no (lógica).
4. **Explicar y escribir closures** (función que captura variables del scope exterior).
5. **Anticipar** la diferencia entre `*args` y `*, args` (keyword-only marker).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Argumentos: posicional, keyword, default | Cuatro modos, una sintaxis. |
| 2 | `*args` y `**kwargs` | Funciones que aceptan número variable. |
| 3 | Keyword-only con `*` separador | `def f(a, *, b)` → b solo nombrado. |
| 4 | Funciones como objetos | Asignables, pasables, retornables. |
| 5 | Lambdas: dónde sí y dónde no | Callbacks cortos sí; lógica compleja no. |
| 6 | Closures: capturando scope | Base mental de los decoradores. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Función | Un bloque de código con nombre que recibe datos y devuelve un resultado. |
| Parámetro | El nombre que aparece en la definición (`def f(precio)`). |
| Argumento | El valor concreto que pasás al llamar (`f(100)`). |
| Callback | Una función que le entregás a otra para que ella la llame. |
| Closure | Una función que recuerda variables del lugar donde fue creada. |

**Recorrido de la lección:** el problema → cómo viajan los argumentos → `*args` y `**kwargs` → funciones como valores → lambdas → closures → diagnóstico y práctica.

### 1. El problema

En un análisis de datos vas a calcular lo mismo muchas veces: un total con impuesto, una limpieza de texto, un promedio. Si copiás y pegás, un cambio de criterio te obliga a buscar todas las copias, y alguna se te va a escapar. Una función guarda la receta **en un solo lugar**.

Pensá en una receta de cocina. Los **parámetros** son los huecos de la receta ("tantas tazas de harina"), los **argumentos** son lo que ponés hoy, y el `return` es el plato que sale. Si la función solo imprime, mostraste el plato pero no se lo diste a nadie: el resto del programa no puede usarlo.

### 2. Cómo viajan los argumentos

Podés pasar un argumento **por posición** (importa el orden) o **por nombre** (importa el nombre). Un parámetro con **valor por defecto** es opcional. Todo parámetro declarado después de `*` o `*args` solo se puede pasar por nombre.

![Cómo se reparten los argumentos de una llamada entre los parámetros de la función](img/argumentos.svg)

Seguí a mano el caso de la figura. La firma es `def total(precio, cantidad=1, *extras, iva, **datos)` y la llamada `total(100, 2, 5, 10, iva=0.19, cliente="Ana")`:

1. `100` va a `precio` y `2` a `cantidad`.
2. Sobran `5` y `10`: se juntan en la **tupla** `extras = (5, 10)`.
3. `iva` se pasó por nombre: `0.19`.
4. `cliente` no existe en la firma: va al **diccionario** `datos`.
5. El cálculo es `(100 × 2 + 5 + 10) × 1.19 = 255.85`.

```python
def total(precio, cantidad=1, *extras, iva, **datos):
    # extras es una tupla; datos es un diccionario
    neto = precio * cantidad + sum(extras)
    print("extras:", extras, "datos:", datos)
    return round(neto * (1 + iva), 2)      # return entrega el valor

print(total(100, 2, 5, 10, iva=0.19, cliente="Ana"))   # 255.85
print(total(100, iva=0.19))                            # 119.0

try:
    total(100, 2)                          # falta iva, que no tiene default
except TypeError as error:
    print("Error:", error)
```

¿Por qué obligar a nombrar `iva`? Porque `total(100, 2, 0.19)` se leería como un impuesto y en realidad sería un extra. Exigir el nombre hace que esa confusión termine en un error visible.

El `*` y el `**` también funcionan al revés, en la llamada: **desempaquetan** una lista o un diccionario.

```python
precios = [100, 2]
opciones = {"iva": 0.19}
print(total(*precios, **opciones))     # igual que total(100, 2, iva=0.19)
```

### 3. Una función es un valor

Escribir `total` (sin paréntesis) es referirse a la función; escribir `total(...)` es ejecutarla. Como es un valor, podés guardarla en una variable, ponerla en una lista o pasarla a otra función. Eso es lo que hace `sorted` con `key`: llama a tu función una vez por elemento y ordena según lo que devuelve.

```python
ventas = [
    {"producto": "té", "monto": 30},
    {"producto": "café", "monto": 80},
    {"producto": "mate", "monto": 50},
]

def por_monto(venta):
    return venta["monto"]

print([v["producto"] for v in sorted(ventas, key=por_monto)])
print([v["producto"] for v in sorted(ventas, key=lambda v: -v["monto"])])
```

La **lambda** es una función sin nombre que solo admite una expresión. Sirve cuando es tan corta que ponerle nombre no aporta. Si necesitás varios pasos o una explicación, usá `def`.

### 4. Closures: funciones con memoria

Una función definida **dentro** de otra puede usar las variables de la de afuera. Si la devolvés, se las lleva consigo.

![Dos contadores independientes, cada uno con su propia variable capturada](img/closure.svg)

```python
def crear_contador():
    cuenta = 0                 # vive en el scope exterior
    def sumar():
        nonlocal cuenta        # voy a modificar la de afuera
        cuenta += 1
        return cuenta
    return sumar               # devuelvo la función, sin ejecutarla

a = crear_contador()
b = crear_contador()
print(a(), a(), a())           # 1 2 3
print(b())                     # 1: b tiene su propia cuenta
```

Cada llamada a `crear_contador` crea una `cuenta` nueva. Por eso `a` y `b` no se pisan. Sin `nonlocal`, Python vería la asignación `cuenta += 1`, trataría `cuenta` como local y fallaría con `UnboundLocalError`.

Un detalle que sorprende: el closure recuerda la **variable**, no una foto de su valor.

```python
tardias = [lambda: i for i in range(3)]
fijas = [lambda i=i: i for i in range(3)]
print([f() for f in tardias])   # [2, 2, 2]
print([f() for f in fijas])     # [0, 1, 2]
```

En la primera lista las tres funciones consultan `i` cuando se ejecutan, y para entonces vale 2. En la segunda, el valor por defecto se evalúa al **crear** cada función.

### 5. Diagnóstico, cuándo usar cada cosa y qué sigue

- **La función devuelve `None` sin que lo esperes:** revisá si falta el `return`.
- **`TypeError` por argumentos:** leé la firma y el mensaje; dice cuál falta o sobra.
- **Una lista por defecto acumula datos entre llamadas:** el default se crea una sola vez. Usá `None` y creá la lista adentro.
- **Usá argumentos explícitos** cuando sabés qué recibe la función. Dejá `*args, **kwargs` para envoltorios genéricos.
- **Usá un closure** para fijar una configuración pequeña. Si el estado crece y tiene varias operaciones, conviene una clase (clase 010).

En la **clase 009** vas a ver qué pasa cuando una función recibe algo que no puede procesar, y cómo manejarlo sin esconder errores.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con `def f(a, *resto)`, ¿cuánto vale `resto` al llamar `f(1, 2, 3)`?
2. ¿Qué diferencia hay entre `key=por_monto` y `key=por_monto(venta)`?
3. En el ejemplo, ¿cuánto devuelve `total(10, 3, iva=0)`?
4. Si llamás una cuarta vez a `a()` y después a `b()`, ¿qué devuelven?

**Respuestas**

1. La tupla `(2, 3)`.
2. La primera entrega la función; la segunda la ejecuta en el momento y entrega su resultado, que no sirve como `key`.
3. `30`.
4. `a()` devuelve 4 y `b()` devuelve 2.

### Ideas para llevarte

- Una función concentra una regla en un solo lugar y la devuelve con `return`.
- `*args` junta posicionales en una tupla; `**kwargs` junta nombrados en un diccionario.
- Sin paréntesis hablás de la función; con paréntesis la ejecutás.
- Lambda para lo mínimo; `def` para todo lo que merezca un nombre.
- Un closure recuerda variables, no copias de valores.

## 📖 Definiciones y características

**First-class object**
: En Python, funciones son ciudadanos de primera clase: se asignan a variables (`f = saludar`), se pasan como argumento (`sorted(xs, key=f)`), se retornan de otras funciones. Esto habilita callbacks, decoradores y closures.

**`*args` / `**kwargs`**
: **`*args`** captura argumentos posicionales sobrantes en una **tupla**. **`**kwargs`** captura argumentos nombrados sobrantes en un **dict**. Convención: solo el `*` y `**` importan; los nombres `args`/`kwargs` son convención.

**Keyword-only argument**
: Argumento que solo puede pasarse nombrado: declarado después de `*` o `*args` en la signatura. `def f(a, *, b)` obliga a `f(1, b=2)`. Mejora legibilidad en APIs con muchos params.

**Lambda**
: Función anónima de UNA expresión: `lambda x: x*2`. Sin nombre, sin docstring, sin múltiples statements. Útil para callbacks cortos (`sorted(xs, key=lambda p: p['edad'])`). Si necesitas más, usa `def`.

**Closure**
: Función que **captura variables** del scope donde fue definida y las mantiene vivas aunque ese scope termine. Base mental de los decoradores. Para *modificar* la variable capturada, usa `nonlocal`.

**Decorador**
: Función que recibe función y retorna función (típicamente envuelta). Sintaxis: `@dec` antes de `def`. Implementado típicamente con closure + `@functools.wraps` para preservar metadata original.

## 📂 Dataset / recursos

Datos sintéticos pequeños (lista de dicts simulando ventas). Sin descarga.

## 🧪 Ejercicios

**1.** **Función con todo.** Define `f(a, b=10, *args, c, **kwargs)`. Llámala de 3 formas distintas que sean válidas. Identifica qué llamadas son inválidas y por qué.

**2.** **`sorted` con key.** Dada `list[dict]` de personas, ordena por edad (asc) y por nombre alfabético. Usa lambda primero, luego `operator.itemgetter`.

**3.** **Closure contador.** Escribe `make_counter()` que retorna una función que cada vez que se llama incrementa y retorna un contador interno. ¿Por qué funciona?

**4.** **Memoización manual.** Implementa un decorador `@memoize` usando closure + dict. Aplícalo a Fibonacci recursivo y mide el speedup con `%timeit`.

**5.** **Compose.** Escribe `compose(f, g, h)` que retorna una función equivalente a `lambda x: f(g(h(x)))`.

## 📝 Homework verificable

Notebook con: (a) implementación y demo de `make_counter` explicando con comentario por qué el contador persiste; (b) `@memoize` aplicado a Fibonacci recursivo con benchmark (N=35) antes/después; (c) ordenamiento de `list[dict]` por 2 criterios usando `itemgetter`.

**Criterio de aceptación:** `memoize` reduce Fibonacci(35) de segundos a milisegundos. Counter independiente entre instancias.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `UnboundLocalError: cannot access local variable 'x' where it is not associated with a value` | Asignaste a `x` dentro de la función → Python la trata como local; pero la usaste antes de asignar. **Fix**: si querías la del scope exterior, declara `nonlocal x` (o `global x`). |
| `SyntaxError: positional argument follows keyword argument` | Llamaste `f(a=1, 2)` — posicionales primero. **Fix**: `f(2, a=1)`. |
| `TypeError: f() got multiple values for argument 'x'` | Pasaste `x` posicional Y nombrado: `f(5, x=10)`. **Fix**: elige uno. |
| Mi decorador rompe `help(funcion)` | Sin `@functools.wraps(fn)`, el wrapper pierde `__name__`, `__doc__`. **Fix**: `from functools import wraps; @wraps(fn) def wrapper(...)`. |
| Lambda en loop captura el último valor | `[lambda: i for i in range(3)]` — todas las lambdas devuelven `2` porque capturan `i` por referencia. **Fix**: `[lambda i=i: i for i in range(3)]` (default args evalúan en defin time). |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo `*args, **kwargs` y cuándo argumentos explícitos?**

Argumentos explícitos siempre que conozcas la signatura — el IDE te ayuda y el lector entiende. `*args, **kwargs` solo en wrappers genéricos (decoradores, factories) que deben aceptar cualquier llamada.

**❓ ¿Lambda o def?**

Lambda solo si: (a) cabe en una expresión, (b) la usas inmediatamente (callback), (c) un nombre no aportaría. En todos los demás casos, `def` con nombre — más debuggeable, soporta docstring y type hints.

**❓ ¿Closure es lo mismo que decorador?**

Decorador suele estar **implementado con** closure, pero closure ≠ decorador. Closure es cualquier función que captura su entorno; decorador es un patrón específico (función → función).

**❓ ¿Por qué necesito `nonlocal` en `make_counter`?**

Sin `nonlocal`, `count += 1` dentro de `inner` se interpretaría como variable local nueva y daría UnboundLocalError. `nonlocal` le dice: 'esa variable vive en el scope inmediato exterior, modifícala'.

**❓ ¿Cuál es el costo de pasar funciones como argumento?**

Mínimo (es solo una referencia). Lo costoso es la **invocación** repetida en bucles tight (cada llamada Python tiene overhead). Para esto, NumPy/Cython/Numba.

## 🔗 Referencias

- Ramalho, *Fluent Python* 2e — caps. 7 y 9.
- [Python docs — More on Defining Functions](https://docs.python.org/3.12/tutorial/controlflow.html#more-on-defining-functions)
- [PEP 3102 — Keyword-Only Arguments](https://peps.python.org/pep-3102/)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-008-funciones-args-kwargs-lambdas-closures-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-008-funciones-args-kwargs-lambdas-closures-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 009 — Manejo de excepciones y context managers](../009-manejo-de-excepciones-y-context-managers/README.md)
