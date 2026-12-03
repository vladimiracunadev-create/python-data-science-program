# Clase 006 — Python: tipos, estructuras, control de flujo

> Parte: **0 — Prerrequisitos** · Fuente: *Python Tutorial* oficial (caps. 3-5) · *Fluent Python* (Ramalho, 2ª ed.) cap. 1.
> ⏱️ Duración estimada: **120 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Refrescar (o instalar) los cimientos de Python que el resto del programa asume: tipos primitivos, las 4 estructuras built-in (list, tuple, set, dict), control de flujo (if/for/while), unpacking, truthiness y la diferencia entre mutables e inmutables — la fuente del 90% de bugs sutiles.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Diferenciar** tipos mutables (list, dict, set) vs inmutables (tuple, str, int, frozenset) y predecir el efecto en asignaciones.
2. **Usar las 4 estructuras** eligiendo bien: list (orden + duplicados), tuple (inmutable, rápida), set (unicidad), dict (lookup O(1)).
3. **Aplicar unpacking** en for, returns múltiples y `*args`/`**kwargs`.
4. **Evaluar truthiness** correctamente (`[]`, `{}`, `0`, `''`, `None`, entre otros, son falsy).
5. **Identificar el bug del default mutable** en funciones (`def f(x, lst=[])`) y por qué es trampa.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Mutables vs inmutables | Define qué pasa con `a = b`. |
| 2 | list, tuple, set, dict — cuándo cada uno | Complejidad y semántica distintas. |
| 3 | Iteración: for, enumerate, zip | Idiomático > C-style. |
| 4 | Unpacking y starred expressions | `a, *b, c = [1,2,3,4,5]`. |
| 5 | Truthiness y operadores `and`/`or` | Evalúan al objeto, no al booleano. |
| 6 | Default mutables: el clásico | `def f(x, lst=[])` comparte la lista entre llamadas. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Objeto | Un valor guardado en memoria, con un tipo. |
| Variable | Un nombre que apunta a un objeto. |
| Mutable | Se puede cambiar sin crear otro objeto. |
| Iterable | Algo que se puede recorrer con `for`. |
| Condición | Expresión que decide si un bloque se ejecuta. |

**Recorrido de la lección:** el problema → nombres y objetos → elegir estructura → decidir y repetir → verdadero y falso → la trampa del valor por defecto → diagnóstico → práctica.

### 1. El problema

Tenés las notas de un curso: hay que guardarlas, filtrarlas y resumirlas. Elegir mal el contenedor complica el código, y no entender cómo se comparten los valores produce cambios "fantasma".

### 2. La intuición: nombres, no cajas

Una variable es una **etiqueta** atada a un objeto, no una caja que lo contiene. `b = a` ata una segunda etiqueta al mismo objeto.

![Dos nombres apuntando a la misma lista y un tercero a una copia](img/nombres.svg)

```python
a = [1, 2]
b = a              # mismo objeto
c = a.copy()       # objeto nuevo
b.append(3)
print(a, b, c)     # [1, 2, 3] [1, 2, 3] [1, 2]
print(a is b, a is c)        # True False

x = "dato"
y = x
y = y + "s"        # los str no cambian: se crea otro
print(x, y)        # dato datos
```

`==` pregunta si dos objetos valen lo mismo; `is`, si son el mismo objeto.

Los tipos simples que vas a combinar son `int` (enteros), `float` (decimales), `str` (texto), `bool` (`True` o `False`) y `None` (ausencia de valor).

### 3. Elegir la estructura

![Comparación de list, tuple, set y dict](img/estructuras.svg)

| Estructura | Ejemplo | Usala cuando |
|---|---|---|
| `list` | `[8, 6, 8]` | Importa el orden y puede haber repetidos. |
| `tuple` | `("Ana", 8)` | Es un registro fijo. |
| `set` | `{8, 6}` | Querés valores únicos y preguntar si algo está. |
| `dict` | `{"Ana": 8}` | Buscás un valor por una clave. |

```python
notas = [8, 6, 8]
registro = ("Ana", 8)
unicas = set(notas)
por_nombre = {"Ana": 8, "Beto": 3}

nombre, nota = registro                   # desempaquetado
print(len(notas), len(unicas))            # 3 2
print(por_nombre.get("Caro", "sin nota")) # sin nota
primera, *resto = notas
print(primera, resto)                     # 8 [6, 8]
```

Un `set` no promete orden. Para quitar repetidos conservando el orden de aparición sirve `list(dict.fromkeys(notas))`.

### 4. Decidir y repetir

- `if / elif / else` elige **un** camino: el primero cuya condición se cumple.
- `for` recorre un iterable.
- `while` repite mientras la condición sea verdadera; algo adentro debe acercarla a falsa.

Recorramos `[("Ana", 8), ("Beto", 3), ("Caro", 6)]` aprobando con 4 o más:

| Vuelta | `nombre`, `nota` | ¿`nota >= 4`? | `aprobados` | `suma` |
|---|---|---|---|---|
| 1 | Ana, 8 | sí | `["Ana"]` | 8 |
| 2 | Beto, 3 | no | `["Ana"]` | 8 |
| 3 | Caro, 6 | sí | `["Ana", "Caro"]` | 14 |

```python
curso = [("Ana", 8), ("Beto", 3), ("Caro", 6)]
aprobados = []
suma = 0
for nombre, nota in curso:
    if nota < 4:
        continue                 # salta a la vuelta siguiente
    aprobados.append(nombre)
    suma += nota
print(aprobados, suma / len(aprobados))   # ['Ana', 'Caro'] 7.0

for posicion, (nombre, _) in enumerate(curso, start=1):
    print(posicion, nombre)

intentos = 0
while intentos < 3:
    intentos += 1                # acerca la condición a falsa
print(intentos)                  # 3
```

`enumerate` evita llevar un contador a mano y `zip` recorre dos secuencias en paralelo, deteniéndose en la más corta.

### 5. Verdadero y falso

En un `if`, un objeto se evalúa como verdadero o falso. Entre los falsos están los contenedores vacíos, el cero y `None`.

```python
for valor in [0, "", [], None, "0", [0]]:
    print(repr(valor), bool(valor))

print(0 or 10)           # 10
print("Ana" and "Beto")  # Beto
```

`"0"` y `[0]` son verdaderos porque no están vacíos. `or` devuelve un operando, no necesariamente `True`; por eso `cantidad or 10` reemplaza un `0` legítimo. Si querés cubrir solo la ausencia, preguntá `is None`.

### 6. La trampa del valor por defecto

El valor por defecto se crea **una sola vez**, al definir la función:

```python
def agregar_mal(x, destino=[]):
    destino.append(x)
    return destino

print(agregar_mal(1))    # [1]
print(agregar_mal(2))    # [1, 2]: reutiliza la misma lista

def agregar(x, destino=None):
    if destino is None:
        destino = []
    destino.append(x)
    return destino

print(agregar(1), agregar(2))   # [1] [2]
```

### 7. Diagnóstico, uso y puente

1. **Cambió "otra" lista:** comprobá con `is` si comparten objeto.
2. **`KeyError`:** la clave no existe; usá `in` o `get` según lo que signifique la ausencia.
3. **`while` que no termina:** imprimí la variable de la condición.
4. **Copias anidadas:** `.copy()` copia solo el primer nivel; `copy.deepcopy` copia también lo de adentro.

Estas estructuras sirven para lógica y datos chicos. Para tablas y cálculo numérico grande vas a usar NumPy y pandas. En la **clase 007** vas a escribir estos recorridos de forma compacta.

### Practicá antes de los ejercicios

1. Si `b = a` y hacés `b = [9]`, ¿cambia `a`?
2. ¿Qué estructura usás para buscar un precio por código?
3. ¿Cuánto da `bool("False")`?
4. ¿Puede `(1, [2])` ser clave de un diccionario?

**Respuestas**

1. No: reasignar mueve la etiqueta `b`; no modifica el objeto.
2. Un `dict`.
3. `True`: es un texto no vacío.
4. No: contiene una lista, que no es hashable.

### Ideas para llevarte

- Los nombres apuntan a objetos.
- Mutar y reasignar son cosas distintas.
- La estructura se elige según la pregunta que vas a hacerle.
- No uses una lista como valor por defecto.

## 📖 Definiciones y características

**Mutable**
: Objeto cuyo estado puede modificarse después de crearlo (`list`, `dict`, `set`, `bytearray`). Consecuencia: si dos variables apuntan al mismo objeto mutable, cambiar una cambia la otra (alias).

**Inmutable**
: Objeto que NO se puede modificar; cualquier 'modificación' produce un objeto nuevo (`int`, `float`, `str`, `tuple`, `frozenset`). Característica clave: suelen ser **hashables** y poder ser claves de dict o miembros de set (una tupla solo si todo su contenido es hashable).

**Hashable**
: Objeto con `__hash__` definido y constante durante su vida. Los inmutables built-in son hashables; las listas y dicts NO lo son. Es lo que permite el O(1) lookup de set/dict.

**Unpacking**
: Sintaxis para asignar múltiples variables desde un iterable (`a, b = (1, 2)` o `a, *resto = [1, 2, 3, 4]`). El `*` captura el resto en una lista. Funciona en for, return, llamadas a funciones (`f(*lista)`, `g(**dict)`).

**Truthy / Falsy**
: Cómo evalúa Python un objeto en contexto booleano (`if x:`). Falsy: `False`, `None`, `0`, `0.0`, `''`, `[]`, `{}`, `set()`. Truthy: todo lo demás (incluso `' '` con espacio, `[0]`, `{None: None}`).

## 📂 Dataset / recursos

Datos sintéticos pequeños generados en el notebook (lista de diccionarios simulando estudiantes). No requiere descarga.

## 🧪 Ejercicios

**1.** **Cuenta palabras.** Dado un texto, devuelve un `dict[str, int]` con frecuencias. Sin usar `Counter`.

**2.** **Unique con orden.** Recibe `list[int]`, devuelve la lista de únicos manteniendo el orden de primera aparición.

**3.** **Reproduce el bug del default mutable.** Escribe `def add(item, target=[])`, llámala 3 veces con `add('x')`. Observa. Explica por qué y arregla.

**4.** **Top-K palabras.** Mismo texto del ejercicio 1, devuelve las 5 más frecuentes ordenadas por frecuencia descendente.

**5.** **Grupos por inicial.** Dado `list[str]`, devuelve `dict[str, list[str]]` agrupando por primera letra (case-insensitive).

## 📝 Homework verificable

Notebook `homework.ipynb` con las 5 funciones de los ejercicios, cada una con: (a) implementación, (b) 3 casos de prueba (incluyendo edge cases — lista vacía, string vacío), (c) docstring corto explicando complejidad.

**Criterio de aceptación:** Las 5 funciones pasan sus casos de prueba; los edge cases manejados sin excepción.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `TypeError: unhashable type: 'list'` | Intentaste usar una lista como clave de dict o miembro de set. **Fix**: usa una tupla en su lugar (es inmutable y hashable). `{[1,2]: 'x'}` ❌ → `{(1,2): 'x'}` ✅. |
| Modifiqué una lista y otra variable también cambió | Las dos apuntan al mismo objeto (alias). **Fix**: si querías una copia, usa `list_b = list_a.copy()` o `list_b = list_a[:]` o `list_b = list(list_a)`. |
| Función con default `=[]` comparte la lista entre llamadas | El default se evalúa **una vez** al definir la función. **Fix**: `def f(x, lst=None): lst = [] if lst is None else lst` (evita `lst or []`: reemplaza también una lista vacía recibida). |
| `KeyError` al acceder a dict que no tiene la key | `d['x']` lanza KeyError si no existe. **Fix**: usa `d.get('x', default)` o `from collections import defaultdict; d = defaultdict(int)`. |
| `if items != None:` en vez de `if items is not None:` | Para comparar con `None` usa siempre `is` / `is not` (con booleanos, escribe `if x:` o `if not x:`). `==` puede engañar si el objeto override `__eq__`. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo tupla y cuándo lista?**

**Tupla** para records heterogéneos de tamaño fijo (`punto = (3.5, 7.1)`, `(nombre, edad)`). **Lista** para colecciones homogéneas que crecen (`temperaturas = [22.1, 22.5, ...]`). Tupla además sirve como clave de dict; lista no.

**❓ ¿Set o dict para chequear pertenencia?**

Ambos son O(1). Set si solo necesitas saber si está. Dict si además necesitas asociar valor. Una `list` para esto es O(n) — usa set/dict si haces `if x in coleccion` con N grande.

**❓ ¿`copy()` me da una copia completa? ¿Y con listas anidadas?**

`.copy()` es **shallow**: copia el contenedor pero comparte las referencias internas. Para anidamiento, `import copy; copy.deepcopy(x)` — más lento pero independiente.

**❓ ¿Por qué `0.1 + 0.2 != 0.3`?**

Floats son IEEE 754 binarios; `0.1` y `0.2` no tienen representación exacta. **Fix**: para igualdad usa `math.isclose(a, b)`. Para precisión decimal financiera, `from decimal import Decimal`.

**❓ ¿Qué pasa con dict si insertas la misma clave dos veces?**

El segundo valor sobrescribe al primero. El orden de inserción se preserva (Python 3.7+), así que `list(d)` da las keys en el orden en que se insertaron por primera vez.

## 🔗 Referencias

- [Python Tutorial — Data Structures](https://docs.python.org/3.12/tutorial/datastructures.html)
- Ramalho, *Fluent Python* 2e — cap. 1 *The Python Data Model*.
- [Python Tutorial — Control flow](https://docs.python.org/3.12/tutorial/controlflow.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-006-python-tipos-estructuras-control-de-flujo-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-006-python-tipos-estructuras-control-de-flujo-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 007 — Comprehensions y generadores](../007-comprehensions-y-generadores/README.md)
