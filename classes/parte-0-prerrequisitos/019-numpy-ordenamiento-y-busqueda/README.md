# Clase 019 — NumPy: ordenamiento y búsqueda

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 2** § 2.8 *Sorting Arrays* · NumPy sorting reference.
> ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno ordene arrays con criterio: `sort` vs `argsort`, ordenamiento por eje, partial sort con `partition`, y búsqueda binaria con `searchsorted`. Útil para top-K, rankings, alineación de series.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Ordenar** con `np.sort(arr)` (devuelve copia) y `arr.sort()` (in-place).
2. **Obtener índices del orden** con `argsort` — base de top-K y rankings.
3. **Ordenar por eje** en matrices con `axis=0` o `axis=1`.
4. **Top-K eficiente** con `np.partition` (no ordena completo, solo separa).
5. **Búsqueda binaria** con `np.searchsorted` en arrays ordenados (O(log n)).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | `np.sort` vs `arr.sort()` | Copia vs in-place. |
| 2 | `argsort`: el truco del top-K | Índices que ordenarían el array. |
| 3 | Ordenamiento por eje | Por fila o por columna. |
| 4 | `np.partition` para top-K | Más rápido que sort completo. |
| 5 | `np.searchsorted` — binaria O(log n) | Inserción en array ordenado. |
| 6 | `np.unique` | Únicos + opcionalmente cuentas. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Ordenar | Reacomodar de menor a mayor. |
| `argsort` | Las posiciones que habría que visitar para recorrer los datos en orden. |
| Top-K | Los K valores más altos o más bajos. |
| Partición | Separar los K menores del resto sin ordenar todo. |
| Búsqueda binaria | Encontrar un lugar descartando la mitad en cada paso. |

**Recorrido de la lección:** el problema → la intuición → ordenar → `argsort` → ranking → top-K → buscar y contar → práctica.

### 1. El problema

"¿Quiénes sacaron los tres mejores puntajes?", "¿en qué tramo cae este cliente?", "¿cuántas veces aparece cada categoría?". Todas son preguntas de orden. Además, suele haber varios arrays relacionados (nombres y puntajes) que no pueden desacomodarse entre sí.

### 2. La intuición

Imaginá fichas sobre una mesa. Podés **moverlas** hasta que queden ordenadas (`sort`) o dejarlas quietas y anotar en un papel en qué orden habría que leerlas (`argsort`). El papel sirve también para otras filas de fichas colocadas en las mismas posiciones.

### 3. Un ejemplo a mano

Puntajes `[70, 95, 60, 88, 75]` en las posiciones 0 a 4. El más chico es 60, en la posición 2; sigue 70, en la 0; luego 75 (4), 88 (3) y 95 (1). La lista de posiciones es `[2, 0, 4, 3, 1]`.

![Líneas que conectan cada puntaje con su lugar en el orden](img/argsort.svg)

### 4. Ordenar

```python
import numpy as np

puntos = np.array([70, 95, 60, 88, 75])

nuevo = np.sort(puntos)
print(nuevo)             # [60 70 75 88 95]
print(puntos)            # el original no cambió
print(np.sort(puntos)[::-1])   # de mayor a menor

otra = puntos.copy()
print(otra.sort())       # None: ordena en el lugar
print(otra)              # [60 70 75 88 95]
```

El error clásico es escribir `otra = otra.sort()` y perder los datos, porque queda `None`.

### 5. `argsort`: mantener juntas las cosas

```python
nombres = np.array(["Ana", "Beto", "Caro", "Dani", "Eli"])
orden = puntos.argsort()

print(orden)                  # [2 0 4 3 1]
print(puntos[orden])          # [60 70 75 88 95]
print(nombres[orden[::-1]])   # ['Beto' 'Dani' 'Eli' 'Ana' 'Caro']

ranking = (-puntos).argsort().argsort() + 1
print(ranking)                # [4 1 5 2 3]: 1 es el mejor
```

El segundo `argsort` responde "¿qué lugar ocupa cada uno?". Con empates asigna lugares distintos; usá `kind="stable"` en el primero si querés que quien aparece antes quede mejor ubicado.

Para ordenar una tabla **por una columna**, reordená las filas completas:

```python
tabla = np.array([[3, 10], [1, 30], [2, 20]])
print(tabla[tabla[:, 0].argsort()])   # [[1 30] [2 20] [3 10]]
print(np.sort(tabla, axis=0))         # [[1 10] [2 20] [3 30]]
```

La segunda línea ordena **cada columna por separado** y rompe las parejas: el 1 ya no está con su 30.

### 6. Top-K sin ordenar todo

```python
top3 = np.partition(puntos, -3)[-3:]
print(np.sort(top3))                    # [75 88 95]
posiciones = np.argpartition(puntos, -3)[-3:]
print(np.sort(nombres[posiciones]))     # ['Beto' 'Dani' 'Eli']
```

`partition` garantiza **cuáles** son los K mayores, no el orden entre ellos. Hace menos trabajo que un ordenamiento completo; la ventaja real depende del tamaño y de la máquina, así que medila con `%timeit`.

### 7. Buscar y contar

`searchsorted` necesita un array **ya ordenado** y dice dónde habría que insertar un valor para no romper el orden.

![Tres cortes dividen una recta en cuatro tramos numerados](img/searchsorted.svg)

```python
cortes = np.array([40, 60, 80])
print(np.searchsorted(cortes, [35, 72, 95]))      # [0 2 3]
print(np.searchsorted(cortes, 60))                # 1: antes del igual
print(np.searchsorted(cortes, 60, side="right"))  # 2: después del igual

colores = np.array(["rojo", "azul", "rojo", "verde", "rojo"])
valores, cuentas = np.unique(colores, return_counts=True)
print(valores)   # ['azul' 'rojo' 'verde']
print(cuentas)   # [1 3 1]
print(valores[cuentas.argmax()])   # rojo
```

**Diagnóstico:** si `searchsorted` da resultados sin sentido, comprobá el orden con `np.all(np.diff(x) >= 0)`: la función no lo verifica. Si hay `nan`, al ordenar quedan al final y pueden colarse en tu top-K.

**Cuándo usar qué:** `sort` para ver valores; `argsort` para arrastrar otros datos; `partition` para unos pocos extremos; `searchsorted` para muchas consultas sobre datos ya ordenados.

**Puente:** hasta acá trataste arrays como listas y tablas. En la **clase 020** los vas a tratar como vectores y matrices.

### Practicá antes de los ejercicios

1. ¿Qué devuelve `np.array([30, 10, 20]).argsort()`?
2. ¿Cómo obtenés los dos menores sin ordenar todo?
3. Con cortes `[10, 20]`, ¿qué índice recibe 15?
4. ¿Qué agrega `return_counts=True`?

**Respuestas**

1. `[1, 2, 0]`.
2. `np.partition(a, 1)[:2]`.
3. `1`.
4. Cuántas veces aparece cada valor único.

### Ideas para llevarte

- `np.sort` copia; `.sort()` modifica y devuelve `None`.
- `argsort` conserva la relación entre arrays.
- `partition` separa extremos sin ordenarlos.
- `searchsorted` exige datos ordenados.

## 📖 Definiciones y características

**`np.sort` vs `arr.sort()`**
: **`np.sort(arr)`** devuelve copia ordenada (no muta). **`arr.sort()`** ordena in-place y retorna None. Mismo patrón que `sorted(list)` vs `list.sort()`.

**`argsort`**
: Devuelve los **índices** que ordenarían el array. `idx = arr.argsort(); ordenado = arr[idx]`. Base de top-K, rankings, alineación entre arrays correlacionados.

**`np.partition`**
: Quick-select O(n): garantiza que los K menores quedan en las primeras K posiciones (no necesariamente ordenados entre sí), el resto después. Mucho más rápido que sort completo cuando solo necesitas top-K.

**`np.searchsorted`**
: Búsqueda binaria O(log n) en array ordenado. Devuelve el índice donde insertar un valor para mantener orden. Útil para calcular percentiles, bucketing.

**`np.unique`**
: Devuelve únicos ordenados. Con `return_counts=True` devuelve también las frecuencias — alternativa rápida a `Counter` para datos numéricos.

## 📂 Dataset / recursos

Sintético: puntajes de 1M estudiantes. Sin descarga.

## 🧪 Ejercicios

**1.** **Top-10.** Dado array de 1M puntajes, obtén los 10 más altos. Compara `np.sort()[-10:]` vs `np.partition`.

**2.** **Ranking.** Con `argsort`, asigna a cada estudiante su ranking (1 = mejor).

**3.** **Ordena matriz por columna.** Matriz 10×5; ordena cada columna por su valor.

**4.** **Mediana por bisect.** Implementa una función que dado un valor `v` y un array ordenado, devuelve su posición percentil usando `searchsorted`.

**5.** **`np.unique` con cuentas.** Dado array de categorías, obtén valores únicos y sus frecuencias.

## 📝 Homework verificable

Notebook con array de 100k puntajes: (a) top-100 con `partition` y benchmark vs sort completo; (b) ranking con `argsort.argsort()`; (c) percentil de un valor dado con `searchsorted`; (d) `unique` con `return_counts` y barplot top-10 categorías.

**Criterio de aceptación:** `partition` más rápido que sort completo para N=100k y K=100 (reporta el factor medido; depende de la máquina).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Ordeno con `arr.sort()` y la variable queda en `None` | `sort()` es in-place — modifica `arr` y retorna `None`. **Fix**: `ordenado = np.sort(arr)` (con `np.sort`). |
| Top-K con `sort()[-K:]` es lento para N grande, K chico | Sort completo es O(N log N). **Fix**: `np.partition(arr, -K)[-K:]` es O(N). Acopla con `.sort()` si necesitas los K ordenados internamente. |
| `argsort` da resultado raro con matriz | Por default usa `axis=-1`: en una matriz ordena cada fila por separado. Para ordenar matriz completa por una columna, usa `arr[arr[:, col].argsort()]`. |
| `np.searchsorted` da índice fuera del array | Si el valor es mayor que todos, devuelve `len(arr)`. Es el comportamiento correcto ("insertar al final"). **Fix**: clipea con `np.clip(idx, 0, len(arr)-1)` si vas a indexar. |
| `np.unique(arr_2d)` aplana el array | Por default, `unique` trabaja sobre array aplanado. Para únicos por fila/columna: `unique(arr, axis=0)`. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo `argsort` y cuándo `sort`?**

Si solo necesitas los valores ordenados, `sort`. Si necesitas el orden para **aplicarlo a otros arrays correlacionados** (ej: ordenar `nombres` por `puntajes`), `argsort` te da los índices.

**❓ ¿`partition` o `heapq.nlargest`?**

`partition` para arrays NumPy (vectorizado, C). `heapq.nlargest(K, lst)` para listas Python. Para K muy pequeño (3-5) sobre N grande, similares; partition gana en arrays grandes.

**❓ ¿Cómo ordeno por múltiples claves (lexicográfico)?**

`np.lexsort([clave_secundaria, clave_principal])` — devuelve índices. Atención: el orden es **al revés** (último argumento = key primaria).

**❓ ¿`np.unique` preserva el orden de primera aparición?**

**No** — siempre ordena. Para preservar orden de aparición: `_, idx = np.unique(arr, return_index=True); arr[np.sort(idx)]`.

**❓ ¿Existe equivalente a SQL `ORDER BY x DESC`?**

`arr[arr.argsort()][::-1]` o `arr[arr.argsort()[::-1]]`. NumPy no tiene flag `reverse=` como `sorted()` Python — invierte tú.

## 🔗 Referencias

- VanderPlas, **cap. 2** § 2.8.
- [NumPy sorting reference](https://numpy.org/doc/2.4/reference/routines.sort.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-019-numpy-ordenamiento-y-busqueda-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-019-numpy-ordenamiento-y-busqueda-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 020 — NumPy: álgebra lineal con numpy.linalg](../020-numpy-algebra-lineal-con-numpy-linalg/README.md)
