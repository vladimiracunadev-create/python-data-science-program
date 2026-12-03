# Clase 018 — NumPy: boolean masks y fancy indexing

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 2**, §§ 2.6–2.7 *Comparisons, Masks, and Boolean Logic* + *Fancy Indexing*.
> ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno seleccione, filtre y modifique sub-arrays de tres formas: slicing (visto), máscaras booleanas (`arr[arr > 0]`) y fancy indexing (`arr[[0, 3, 5]]`). Saber cuál devuelve **vista** vs **copia** y cuándo cada uno es la herramienta correcta.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Filtrar** elementos con máscaras booleanas: `arr[arr > 0]`, `arr[(a > 0) & (a < 10)]`.
2. **Combinar máscaras** con `&`, `|`, `~` — NO con `and`/`or` (no vectorizan).
3. **Seleccionar por índices** con fancy indexing: `arr[[0, 3, 5]]` o `arr[idx_array]`.
4. **Modificar in-place** con máscara: `arr[arr < 0] = 0` (clipping).
5. **Diferenciar vista vs copia**: slicing es vista; fancy indexing y máscara son copia.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Comparaciones elementwise → arrays bool | `arr > 0` no devuelve un bool, devuelve un array de bools. |
| 2 | `np.count_nonzero`, `np.sum` sobre bool | Cuenta cuántos True. |
| 3 | Combinar máscaras con `&`, `|`, `~` | Operadores bitwise — no `and`/`or`. |
| 4 | Fancy indexing con array de índices | Selección no contigua. |
| 5 | Vista vs copia | Slicing = vista; mask/fancy = copia. |
| 6 | `np.where(cond)` (sin alternativas) | Devuelve índices donde se cumple. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Índice | La posición de un elemento, contando desde 0. |
| Slicing | Tomar un tramo: `a[1:4]`. |
| Máscara booleana | Array de `True`/`False` que indica qué elementos tomar. |
| Fancy indexing | Tomar elementos con una lista de posiciones. |
| Vista | Otra forma de mirar los mismos datos en memoria. |
| Copia | Datos nuevos e independientes. |

**Recorrido de la lección:** el problema → la intuición → máscaras → condiciones combinadas → índices → modificar → vista o copia → práctica.

### 1. El problema

Casi nunca interesa todo el conjunto de datos. Querés "los días con más de 5 mm de lluvia", "las ventas negativas, que son errores" o "las filas 0, 7 y 12". Con bucles y `if` se puede, pero el código se alarga y es lento.

### 2. La intuición

Una máscara es como una plantilla con agujeros apoyada sobre los datos: donde hay agujero (`True`), el dato se ve. El fancy indexing es distinto: es una lista de pedido que dice "traeme el quinto, el primero y otra vez el quinto".

### 3. Un ejemplo a mano

Lluvia de seis días: `[0, 12, 3, 0, 55, 7]`. La pregunta `> 5` se responde día por día: `no, sí, no, no, sí, sí`. Quedan 12, 55 y 7.

![La comparación produce una máscara y la máscara filtra tres valores](img/mascara.svg)

```python
import numpy as np

lluvia = np.array([0, 12, 3, 0, 55, 7])
mascara = lluvia > 5

print(mascara)              # [False  True False False  True  True]
print(lluvia[mascara])      # [12 55  7]
print(mascara.sum())        # 3: True cuenta como 1
print(mascara.mean())       # 0.5: la mitad de los días
print(lluvia[mascara].mean().round(2))   # 24.67
```

### 4. Combinar condiciones

Se usan `&` (y), `|` (o) y `~` (no), con cada comparación **entre paréntesis**:

```python
print(lluvia[(lluvia >= 1) & (lluvia <= 10)])   # [3 7]
print(lluvia[(lluvia < 1) | (lluvia > 50)])     # [ 0  0 55]
print(lluvia[~(lluvia == 0)])                   # [12  3 55  7]

try:
    lluvia[(lluvia > 1) and (lluvia < 10)]
except ValueError as error:
    print(error)   # el valor de verdad de un array es ambiguo
```

`and` necesita un único sí o no, y un array tiene muchos. Por eso falla.

### 5. Elegir por posición

```python
print(lluvia[[4, 0, 4]])        # [55  0 55]: el orden y las repeticiones valen
print(np.where(lluvia > 5)[0])  # [1 4 5]: en qué posiciones se cumple

tabla = np.arange(12).reshape(3, 4)
print(tabla[[0, 2], [1, 3]])            # [ 1 11]: parejas (0,1) y (2,3)
print(tabla[np.ix_([0, 2], [1, 3])])    # bloque 2 x 2 con todos los cruces
print(tabla[tabla[:, 0] > 0, :])        # filas cuya primera columna es positiva
```

La última línea es un patrón muy usado en datos: una condición sobre una **columna** que filtra **filas** completas.

### 6. Modificar con una máscara

```python
mediciones = np.array([4.0, -1.0, 7.0, -3.0])
mediciones[mediciones < 0] = 0
print(mediciones)   # [4. 0. 7. 0.]
```

Cuando la selección está a la **izquierda** del `=`, NumPy escribe en el array original. Antes de pisar datos reales, contá cuántos vas a cambiar con `(mediciones < 0).sum()`, y guardá una copia si los necesitás.

### 7. Vista o copia

```python
a = np.array([10, 20, 30, 40])
vista = a[:2]        # slicing
copia = a[[0, 1]]    # fancy indexing

vista[0] = 99
copia[1] = -1

print(a)                          # [99 20 30 40]
print(copia)                      # [10 -1]
print(np.shares_memory(a, vista), np.shares_memory(a, copia))   # True False
```

![Escribir en la vista cambia el original y escribir en la copia no](img/vista-copia.svg)

**Diagnóstico:**

- ¿Un dato "cambió solo"? Probablemente modificaste una vista. Usá `.copy()`.
- ¿Modificaste una selección y el original sigue igual? Era una copia. Asigná directamente: `a[mascara] = valor`. Encadenar `a[mascara][0] = valor` escribe sobre una copia que se descarta.
- ¿`IndexError` con una máscara? Compará `mascara.shape` con la dimensión que filtrás.

**Cuándo usar cada una:** máscara cuando elegís por una condición; índices cuando ya sabés las posiciones; slicing cuando el tramo es regular.

**Puente:** en la **clase 019** vas a obtener posiciones ordenadas con `argsort` y a usarlas con fancy indexing.

### Practicá antes de los ejercicios

1. Con `a = np.array([5, 8, 2])`, ¿qué devuelve `a[a > 4]`?
2. ¿Cómo contás los negativos de un array?
3. ¿`a[1:3]` es vista o copia? ¿Y `a[[1, 2]]`?
4. ¿Qué está mal en `a[a > 0 & a < 10]`?

**Respuestas**

1. `[5, 8]`.
2. `(a < 0).sum()`.
3. La primera es vista; la segunda, copia.
4. Faltan paréntesis: `&` se evalúa antes que las comparaciones. Va `a[(a > 0) & (a < 10)]`.

### Ideas para llevarte

- Una comparación sobre un array genera una máscara.
- Sumar una máscara cuenta; promediarla da una proporción.
- Se combina con `&`, `|`, `~` y paréntesis.
- Slicing comparte memoria; máscaras e índices copian al leer.
- Asignar sobre una selección sí modifica el original.

## 📖 Definiciones y características

**Boolean mask**
: Array de bools del mismo shape que el original. `arr[mask]` extrae solo los elementos donde mask es True. Devuelve un nuevo array (copia, no vista).

**Fancy indexing**
: Indexar con array de **enteros** (índices arbitrarios, posiblemente no contiguos). `arr[[0, 3, 5]]` selecciona esas 3 posiciones. Devuelve copia.

**Vista (view) vs copia (copy)**
: **Slicing** (`arr[:5]`) → vista (mismo storage, mutarla muta el original). **Mask / fancy** → copia (storage independiente). Fuente del 70% de los bugs sutiles.

**Operadores bitwise vs lógicos**
: Para combinar masks: `&`, `|`, `~` (bitwise, vectorizados, elementwise). **NO uses `and`, `or`, `not`** — son escalares Python y dan `ValueError: truth value of an array is ambiguous`.

**`np.where(cond)` 1-arg**
: Sin alternativas, devuelve **tupla de arrays de índices** donde se cumple la condición. Diferente a `np.where(cond, a, b)` (ternario).

## 📂 Dataset / recursos

Sintético: array de precipitación diaria (365 valores). Sin descarga.

## 🧪 Ejercicios

**1.** **Cuenta días lluviosos.** Dado array de 365 días con precipitación (mm), cuenta cuántos tuvieron >5mm.

**2.** **Estadísticos por máscara.** Calcula precipitación media solo en días lluviosos (>0mm).

**3.** **AND/OR combinados.** Días entre 1 y 10 mm. Días <1 o >50 mm.

**4.** **Clipping.** Reemplaza valores negativos por 0 in-place (`arr[arr < 0] = 0`).

**5.** **Vista vs copia.** Demuestra con un experimento que `arr[:5]` modifica el original pero `arr[arr > 0]` no.

## 📝 Homework verificable

Notebook con array sintético de 365 días de precipitación generado con seed. Calcula: (a) días lluviosos y su media, (b) días extremos (>50mm), (c) demo de vista vs copia, (d) clipping in-place, (e) índices del top 10 días más lluviosos con `argsort`.

**Criterio de aceptación:** Resultados reproducibles. Demo vista/copia muestra comportamiento opuesto.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `ValueError: The truth value of an array with more than one element is ambiguous` | Usaste `and`/`or`/`not` con arrays. **Fix**: `&`/`|`/`~` con paréntesis: `(a > 0) & (a < 10)` (los paréntesis son obligatorios por precedencia). |
| Modifico `arr[mask]` y el original no cambia | Mask devuelve **copia**. **Fix**: para modificar in-place, asigna a `arr[mask] = nuevo_valor` (no `arr[mask].do_something()`). |
| `arr[idx1, idx2]` con fancy indexing me da algo raro | Si `idx1` e `idx2` son arrays del mismo length, NumPy hace pair-wise: `arr[idx1[i], idx2[i]]` para cada i. Para 'todas las filas idx1 con todas las cols idx2', usa `arr[np.ix_(idx1, idx2)]` o `arr[idx1][:, idx2]`. |
| Slice modifica el original sin querer | `subset = arr[:10]; subset[0] = 99` modifica `arr`. **Fix**: `subset = arr[:10].copy()` si querías independencia. |
| Mask con shape distinto al array | Lanza `IndexError: boolean index did not match indexed array`. **Fix**: asegúrate que la mask tiene el mismo shape (`arr.shape == mask.shape`). |

## ❓ Preguntas frecuentes

**❓ ¿Mask o fancy indexing?**

**Mask** cuando la selección viene de una condición sobre los valores (`arr[arr > 0]`). **Fancy** cuando ya tienes los índices específicos (de un `argsort`, por ejemplo, o de business logic).

**❓ ¿Cómo modifico múltiples elementos con mask?**

`arr[arr < 0] = 0` (clipping). Funciona para asignar escalar a todos los True, o array del mismo tamaño que la cantidad de Trues: `arr[arr < 0] = -arr[arr < 0]` (abs solo donde negativo).

**❓ ¿`arr[idx]` con `idx` como booleano o entero?**

NumPy distingue: bool array del mismo shape → mask; int array → fancy indexing. Una lista Python de bools también actúa como mask; en cambio `[0, 1, 0, 1]` son enteros y se toman como índices — para una mask usa `True`/`False` o `np.array(..., dtype=bool)`.

**❓ ¿`np.where(cond)` o `np.nonzero(cond)`?**

Idénticos cuando `where` se llama con un solo argumento. `nonzero` es más explícito del intent ("dónde NO es 0/False").

**❓ ¿Cómo combino mask con `np.where` ternario?**

`np.where(cond, valor_si_true, valor_si_false)` — ternario vectorizado. La diferencia con `arr[cond] = X`: where construye array nuevo; mask + asignación modifica in-place.

## 🔗 Referencias

- VanderPlas, **cap. 2** §§ 2.6, 2.7.
- [NumPy indexing user guide](https://numpy.org/doc/2.4/user/basics.indexing.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-018-numpy-boolean-masks-y-fancy-indexing-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-018-numpy-boolean-masks-y-fancy-indexing-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 019 — NumPy: ordenamiento y búsqueda](../019-numpy-ordenamiento-y-busqueda/README.md)
