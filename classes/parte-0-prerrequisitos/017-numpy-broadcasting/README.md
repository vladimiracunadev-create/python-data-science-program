# Clase 017 — NumPy: broadcasting

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 2** § 2.5 *Computation on Arrays: Broadcasting*.
> ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno **internalice las reglas de broadcasting** — el mecanismo por el que NumPy opera arrays de shapes distintos sin copiar datos. Es lo que hace que `M - M.mean(axis=0)` centrado por columna sea una línea, no un bucle anidado.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Recitar las 3 reglas** de broadcasting (alinea por la derecha, dim 1 estira, falla si no es 1 ni igual).
2. **Predecir** la shape del resultado de una operación entre arrays de shapes distintos.
3. **Centrar y escalar** matrices por fila/columna sin loops.
4. **Usar `np.newaxis`** (o `None`) para promover un vector a matriz fila/columna.
5. **Diagnosticar** un `ValueError: operands could not be broadcast together` leyendo las shapes.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Las 3 reglas | Alinear por la derecha (unos a la izquierda), dim 1 estira, error si no coincide. |
| 2 | Vector + matriz | Vector como fila o como columna. |
| 3 | `np.newaxis` / `None` | Insertar eje de tamaño 1. |
| 4 | Caso canónico: centrar/escalar | `X - X.mean(axis=0)` y `(X - μ) / σ`. |
| 5 | Outer product sin loop | `a[:, None] * b[None, :]`. |
| 6 | ValueError común: "operands could not be broadcast together" | Cómo leerlo. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| `shape` | Tupla con el tamaño de cada dimensión, como `(3, 4)`. |
| Escalar | Un número suelto. |
| Broadcasting | Regla para operar arrays de shapes distintas repitiendo los de tamaño 1. |
| `np.newaxis` | Forma de agregar una dimensión de tamaño 1. |
| Estandarizar | Restar la media y dividir por la desviación estándar. |

**Recorrido de la lección:** el problema → la intuición → una suma a mano → las reglas → elegir fila o columna → estandarizar → diagnosticar → práctica.

### 1. El problema

Sumar dos arrays del mismo tamaño es obvio. Pero muchas veces los tamaños difieren: una tabla de 100 filas y 5 columnas, y solo 5 promedios para restar. Escribir dos bucles es lento y propenso a errores; copiar los 5 promedios 100 veces gasta memoria.

### 2. La intuición

Si todos en una fila reciben el mismo descuento, no imprimís un descuento por persona: aplicás el mismo cartel a todos. Broadcasting hace eso. El valor se **usa** muchas veces, pero se **guarda** una sola.

### 3. Una suma a mano

`a` es una columna con shape `(3, 1)` y valores 0, 10 y 20. `b` es `[1, 2, 3, 4]`, shape `(4,)`.

- Cada fila de `a` se repite hacia la derecha hasta tener 4 columnas.
- `b` se repite hacia abajo hasta tener 3 filas.
- Se suma celda a celda.

![Una columna de tres valores y una fila de cuatro se estiran hasta tres por cuatro](img/estiramiento.svg)

```python
import numpy as np

a = np.array([[0], [10], [20]])   # shape (3, 1)
b = np.array([1, 2, 3, 4])        # shape (4,)
c = a + b

print(c)         # tres filas: 1..4, 11..14 y 21..24
print(c.shape)   # (3, 4)
```

### 4. Las tres reglas

1. Si un array tiene menos dimensiones, se agregan unos **a la izquierda** de su shape.
2. Mirando cada dimensión, un tamaño 1 se estira hasta el tamaño del otro.
3. Si los tamaños difieren y ninguno es 1, hay error.

![Dos casos alineados por la derecha: uno compatible y otro incompatible](img/reglas.svg)

Podés preguntar la shape resultante sin hacer la cuenta:

```python
print(np.broadcast_shapes((3, 4), (4,)))      # (3, 4)
print(np.broadcast_shapes((3, 1), (1, 4)))    # (3, 4)
print(np.broadcast_shapes((2, 3, 4), (4,)))   # (2, 3, 4)

try:
    np.ones((3, 4)) + np.ones(3)
except ValueError as error:
    print(error)   # operands could not be broadcast together ...
```

El caso que falla es instructivo: hay 3 filas y 3 valores, pero NumPy alinea por la derecha y compara el 3 con las **4 columnas**.

### 5. ¿Por fila o por columna?

`np.newaxis` (o `None`) inserta una dimensión de tamaño 1 y con eso elegís la orientación:

```python
v = np.array([100, 200, 300])
print(v.shape)           # (3,)
print(v[:, None].shape)  # (3, 1): columna
print(v[None, :].shape)  # (1, 3): fila

ceros = np.zeros((3, 4), dtype=int)
print(ceros + v[:, None])   # cada fila recibe un valor distinto
```

Ahora el ejemplo que fallaba funciona, porque declaraste que los 3 valores son uno por fila.

Con una columna y una fila se arma una tabla de multiplicar completa, llamada **producto exterior**:

```python
filas = np.array([1, 2, 3])
columnas = np.array([10, 20, 30, 40])
print(filas[:, None] * columnas)   # matriz 3 x 4
```

### 6. El uso más frecuente: estandarizar

Dos columnas con escalas distintas: altura en cm y peso en kg.

```python
X = np.array([[150.0, 50.0],
              [160.0, 60.0],
              [170.0, 70.0]])

media = X.mean(axis=0)    # shape (2,): una media por columna
desvio = X.std(axis=0)    # shape (2,)
Z = (X - media) / desvio  # (3, 2) contra (2,)

print(media)                    # [160.  60.]
print(Z.round(3))               # -1.225, 0 y 1.225 en ambas columnas
print(Z.mean(axis=0).round(6))  # [0. 0.]
print(Z.std(axis=0))            # [1. 1.]
```

Para hacer lo mismo **por fila** hace falta conservar la dimensión: `X - X.mean(axis=1, keepdims=True)`, donde la media tiene shape `(3, 1)`. Si una columna es constante, su desvío es 0 y la división produce `nan`: detectalo antes.

### 7. Diagnóstico y límites

Ante un resultado raro, escribí las dos shapes una debajo de la otra, **justificadas a la derecha**, y recorrelas.

El error más traicionero no lanza excepción:

```python
y = np.array([1.0, 2.0, 3.0])          # shape (3,)
pred = np.array([[1.0], [2.0], [3.0]]) # shape (3, 1)

print((y - pred).shape)          # (3, 3): no es lo que querías
print((y - pred.ravel()).shape)  # (3,)
```

Esperabas tres restas y obtuviste nueve. Un promedio sobre esa matriz da un número creíble y equivocado.

**Cuándo no usarlo:** el broadcasting no copia las entradas, pero el **resultado** sí ocupa memoria. Comparar 10.000 puntos contra otros 10.000 produce 100 millones de celdas por cada dimensión; conviene procesar por bloques.

**Puente:** ya sabés comparar un array con un número. En la **clase 018** vas a usar esas comparaciones para seleccionar datos.

### Practicá antes de los ejercicios

1. ¿Qué shape da `(5, 1)` con `(1, 3)`?
2. ¿Se pueden operar `(4, 3)` y `(4,)`?
3. ¿Cómo convertís `v`, de shape `(4,)`, en columna?
4. En una matriz `(100, 5)`, ¿qué shape tiene la media por columna?

**Respuestas**

1. `(5, 3)`.
2. No: se compara 3 con 4 y ninguno es 1. Serviría `v[:, None]`.
3. `v[:, None]`, que queda `(4, 1)`.
4. `(5,)`, compatible con `(100, 5)`.

### Ideas para llevarte

- Las shapes se alinean por la derecha.
- Un tamaño 1 se estira; dos tamaños distintos mayores que 1 fallan.
- `None` te deja elegir fila o columna.
- Broadcasting puede funcionar y aun así no ser lo que querías: revisá la shape del resultado.

## 📖 Definiciones y características

**Broadcasting**
: Mecanismo por el que NumPy opera arrays de shapes distintos **sin copiar memoria**, estirando virtualmente las dimensiones de tamaño 1. Lo que hace posible `X - X.mean(axis=0)` (centrado por columna) en una línea sin loops.

**Regla 1 — padding por la izquierda**
: Si los arrays tienen distinta cantidad de dimensiones, la shape del menor se rellena con `1`s a la izquierda. `(4,)` operado con `(3, 4)` se trata como `(1, 4)` vs `(3, 4)`.

**Regla 2 — estirar dim 1**
: En cada dimensión donde los tamaños difieren, si uno es `1` se estira al otro. `(3, 1)` y `(3, 4)` → ambos `(3, 4)` (la primera se estira en eje 1).

**Regla 3 — fallo**
: Si en alguna dimensión los tamaños son distintos y **ninguno es 1**, lanza `ValueError: operands could not be broadcast together`. No hay forma de inferir qué hacer.

**`np.newaxis` (alias `None`)**
: Inserta una dimensión de tamaño 1 donde lo pongas. `v[:, None]` convierte vector `(3,)` en columna `(3, 1)`. Crítico para forzar broadcasting en la dirección correcta.

**Outer product vía broadcasting**
: `a[:, None] * b[None, :]` produce matriz `(len(a), len(b))` con todos los productos par a par — equivalente a `np.outer(a, b)` pero usando broadcasting puro.

## 📂 Dataset / recursos

Sintético: matriz de features 100×5 para estandarización. Sin descarga.

## 🧪 Ejercicios

**1.** **Predice antes de ejecutar.** Para shapes `(3,)`, `(3,1)`, `(1,3)`, `(2,3,4)` × `(4,)`, predice la shape del resultado. Verifica.

**2.** **Estandariza features.** Matriz 100×5 aleatoria. Resta media por columna y divide por std por columna en una línea.

**3.** **Outer product.** Vectores `a=[1,2,3]`, `b=[10,20,30,40]`. Calcula la matriz outer (3×4) sin `np.outer`, solo broadcasting.

**4.** **Distance matrix.** Dados 5 puntos 2D, construye matriz 5×5 de distancias euclídeas entre pares — sin `cdist`, solo broadcasting.

**5.** **Diagnostica error.** Intenta `np.ones((3,4)) + np.ones((4,3))`. Lee el ValueError y explica.

## 📝 Homework verificable

Notebook que: (a) predice shapes de 4 operaciones broadcasting y verifica; (b) estandariza una matriz feature por columna en una línea; (c) construye distance matrix de 100 puntos sin loop; (d) provoca y explica un error de broadcasting.

**Criterio de aceptación:** Las predicciones coinciden. Estandarización: media≈0, std≈1 por columna.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `ValueError: operands could not be broadcast together with shapes (3,4) (4,3)` | Las shapes alineadas por la derecha no son compatibles. **Fix**: lee el error literal, alinea shapes a la derecha mentalmente, transpone (`.T`) uno o ajusta con `newaxis`. |
| Resté `M.mean(axis=0)` y los promedios quedaron MAL | `mean(axis=0)` devuelve shape `(n_cols,)` — se broadcastea como FILA. Si querías restar por fila, usa `M.mean(axis=1)[:, None]` para que se broadcastee como COLUMNA. |
| `a + b` con shapes `(3,)` y `(3,)` da escalar (suma punto) | **No** — da array `(3,)` elementwise. Producto punto es `np.dot(a, b)` o `a @ b`. Confundir esto es el bug #1 al empezar. |
| Memoria explota en una operación 'inocente' | `X[:, None, :] - X[None, :, :]` produce array `(N, N, D)`. Si N=10000, son 100M × D elementos. **Fix**: usa `scipy.spatial.distance.cdist` o procesa por chunks. |
| `a[None] + b` no se broadcastea como espero | `a[None]` añade dim al inicio. En un vector, quizás querías `a[:, None]` (dim al final) o `a[None, :]` (explícito). Usa `print(arr.shape)` siempre antes de operar. |

## ❓ Preguntas frecuentes

**❓ ¿Cómo predigo la shape del resultado?**

(1) Alinea las shapes por la derecha. (2) En cada columna alineada: si son iguales o uno es 1, OK; si no, error. (3) Resultado: por dimensión, toma el tamaño que no sea 1.

**❓ ¿Broadcasting copia memoria?**

**No** — es virtual. NumPy itera con strides 0 en las dims estiradas. Por eso es tan eficiente: cero alloc extra (excepto el array resultado).

**❓ ¿`X - X.mean(0)` o `X - X.mean(0, keepdims=True)`?**

Para 2D ambos funcionan (broadcasting alinea). En 3D+, `keepdims=True` preserva la dimensión como `1` y evita confusiones. Recomendado en general.

**❓ ¿`np.newaxis` o `None`?**

Aliases — `arr[:, None]` y `arr[:, np.newaxis]` son idénticos. `None` es más conciso; muchos prefieren `np.newaxis` por explicitud.

**❓ ¿Qué hago si broadcasting no me sirve?**

Operaciones que no se ajustan a las reglas: usa `np.einsum` (más expresivo), `np.tensordot`, o reshape explícito. Como último recurso, loop Python — pero busca librería específica antes.

## 🔗 Referencias

- VanderPlas, **cap. 2** § 2.5 *Broadcasting*.
- [NumPy broadcasting docs](https://numpy.org/doc/2.4/user/basics.broadcasting.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-017-numpy-broadcasting-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-017-numpy-broadcasting-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 018 — NumPy: boolean masks y fancy indexing](../018-numpy-boolean-masks-y-fancy-indexing/README.md)
