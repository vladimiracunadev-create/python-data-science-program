# Clase 020 — NumPy: álgebra lineal con numpy.linalg

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 2** § 2.9 *Structured Arrays* (referencia) · *Numerical Linear Algebra* (Trefethen & Bau).
> ⏱️ Duración estimada: **90 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno opere con vectores y matrices al nivel necesario para entender ML: producto punto, multiplicación matricial, inversa, sistema de ecuaciones (`solve`), descomposiciones (SVD, eigen). Saber **cuándo no usar la inversa** (lentitud + inestabilidad numérica).

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Multiplicar** vectores y matrices con `@` (operador moderno) y `np.dot`.
2. **Resolver** sistemas `Ax = b` con `np.linalg.solve` (NO con `inv(A) @ b`).
3. **Calcular** norma, determinante, rango, traza.
4. **Computar** SVD con `np.linalg.svd` y entender qué retorna.
5. **Calcular eigenvalores/eigenvectores** con `np.linalg.eig` / `eigh` (simétrica).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | `@` operador (PEP 465): multiplicación matricial | Reemplaza `np.matmul`. |
| 2 | Producto punto vs producto matricial | Vector·vector vs matriz·matriz. |
| 3 | Resolver sistemas: `solve` vs `inv` | Por qué NUNCA usar `inv`. |
| 4 | Norma, det, rank, trace | Diagnóstico estructural de matrices. |
| 5 | SVD — la factorización universal | Base de PCA, regresión lineal, recomendadores. |
| 6 | Eigen | Base de PCA conceptual. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Vector | Una lista ordenada de números. |
| Matriz | Una tabla de números con filas y columnas. |
| Producto punto | Multiplicar dos vectores posición a posición y sumar. |
| Transpuesta (`.T`) | La matriz con filas y columnas intercambiadas. |
| Inversa | La matriz que deshace la multiplicación por otra. |
| Norma | El largo de un vector. |

**Recorrido de la lección:** el problema → la intuición → producto punto → producto matricial → sistemas → diagnóstico → descomposiciones → práctica.

### 1. El problema

Una predicción lineal es "cada característica por su peso, y todo sumado". Para miles de filas, eso es un producto de una matriz por un vector. Y encontrar los pesos implica resolver sistemas de ecuaciones. El álgebra lineal es el idioma en que está escrito buena parte del machine learning.

### 2. La intuición

El producto punto es el total de un ticket: cantidades por precios, sumadas. Un producto de matrices son muchos tickets a la vez: varios clientes contra varias listas de precios.

### 3. Producto punto

Cantidades `[2, 1, 3]` y precios `[10, 50, 5]`: `2·10 + 1·50 + 3·5 = 85`.

```python
import numpy as np

cantidades = np.array([2, 1, 3])
precios = np.array([10, 50, 5])

print(cantidades * precios)   # [20 50 15]: elemento a elemento
print(cantidades @ precios)   # 85: producto punto
print(np.linalg.norm(np.array([3, 4])))   # 5.0: largo del vector (3, 4)
```

### 4. Producto matricial

Cada celda `C[i, j]` es el producto punto de la **fila i** de `A` con la **columna j** de `B`.

![La primera fila de A y la primera columna de B producen la primera celda de C](img/producto.svg)

```python
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print(A @ B)   # filas [19 22] y [43 50]
print(B @ A)   # filas [23 34] y [31 46]: el orden importa
print(A * B)   # filas [ 5 12] y [21 32]: otra operación
print((np.ones((3, 2)) @ np.ones((2, 4))).shape)   # (3, 4)
```

Regla de shapes: `(m, n) @ (n, p)` da `(m, p)`. Los dos números del medio deben coincidir.

### 5. Resolver un sistema

Buscamos `x` e `y` tales que `2x + y = 5` y `x + 3y = 10`. A mano: de la primera, `y = 5 − 2x`; al reemplazar en la segunda, `x + 15 − 6x = 10`, así que `x = 1` e `y = 3`.

![Las dos rectas se cruzan en el punto uno, tres](img/sistema.svg)

```python
M = np.array([[2.0, 1.0], [1.0, 3.0]])
b = np.array([5.0, 10.0])

sol = np.linalg.solve(M, b)
print(sol)                       # [1. 3.]
print(np.allclose(M @ sol, b))   # True: verificar siempre
```

También existe `np.linalg.inv(M) @ b`, pero calcula una inversa que no necesitás: es más trabajo y suele acumular más error de redondeo. Preferí `solve`. Los decimales se comparan con `allclose`, no con `==`.

### 6. Cuando no hay solución única

```python
S = np.array([[1.0, 2.0], [2.0, 4.0]])   # la segunda fila es el doble de la primera
print(np.linalg.matrix_rank(S))          # 1: solo hay una ecuación independiente

try:
    np.linalg.solve(S, np.array([1.0, 2.0]))
except np.linalg.LinAlgError as error:
    print(error)                         # Singular matrix

x_min = np.linalg.lstsq(S, np.array([1.0, 2.0]), rcond=None)[0]
print(x_min)                             # [0.2 0.4]

casi = np.array([[1.0, 1.0], [1.0, 1.0001]])
print(f"{np.linalg.cond(casi):.0f}")     # cercano a 40000
print(np.linalg.solve(casi, [2.0, 2.0]).round(3))     # [2. 0.]
print(np.linalg.solve(casi, [2.0, 2.0001]).round(3))  # [1. 1.]
```

El último par es la clave: un cambio de una diezmilésima en `b` movió la solución de `(2, 0)` a `(1, 1)`. El **número de condición** (`cond`) avisa de esa sensibilidad. `solve` no lanzó ningún error.

`lstsq` busca la mejor aproximación por **mínimos cuadrados** y, si hay infinitas, devuelve la de menor norma.

### 7. Descomposiciones: una primera mirada

**SVD** escribe una matriz como producto de tres piezas; los valores de `s` indican cuánto pesa cada dirección. **Eigen** busca vectores que la matriz solo escala, sin cambiar su recta.

```python
R = np.array([[1.0, 2.0], [2.0, 4.0]])
U, s, Vt = np.linalg.svd(R)
print(s.round(6))                              # [5. 0.]
print(np.allclose(U @ np.diag(s) @ Vt, R))     # True

valores, vectores = np.linalg.eigh(np.array([[2.0, 1.0], [1.0, 2.0]]))
print(valores)                                 # [1. 3.]
```

Un solo valor singular distinto de cero significa que toda la matriz se explica con una dirección. No hace falta dominarlo ahora: vuelve con PCA.

**Diagnóstico:** ante un error de shapes, imprimí `A.shape` y `B.shape`. **Cuándo no usar `solve`:** si la matriz no es cuadrada (por ejemplo, más datos que incógnitas), corresponde `lstsq`.

**Puente:** en la **clase 021** vas a generar datos aleatorios reproducibles para probar este tipo de cálculos.

### Practicá antes de los ejercicios

1. ¿Cuánto da `np.array([1, 2]) @ np.array([3, 4])`?
2. ¿Qué shape da `(5, 3) @ (3, 2)`?
3. ¿Qué diferencia hay entre `A * B` y `A @ B`?
4. ¿Cómo comprobás que `x` resuelve `Ax = b`?

**Respuestas**

1. `11`.
2. `(5, 2)`.
3. La primera es elemento a elemento; la segunda, filas por columnas.
4. `np.allclose(A @ x, b)`.

### Ideas para llevarte

- `@` es el producto matricial.
- Las dimensiones internas deben coincidir.
- Para sistemas, `solve` antes que `inv`.
- Una matriz mal condicionada amplifica pequeños cambios.

## 📖 Definiciones y características

**Operador `@`**
: Multiplicación matricial (PEP 465). `A @ B` ≡ `np.matmul(A, B)` ≡ `A.dot(B)`. NO confundir con `*` (elementwise). Disponible Python 3.5+.

**Producto punto vs producto matricial**
: **Punto** (vector·vector → escalar): `a @ b` = `sum(a*b)`. **Matricial** (matriz @ matriz → matriz): regla "fila por columna". Shapes: `(m,n) @ (n,p) → (m,p)`.

**`np.linalg.solve(A, b)`**
: Resuelve `Ax = b` usando descomposición LU. **Siempre preferible a `inv(A) @ b`**: más rápido (no construye inversa), más estable numéricamente, menos memoria.

**SVD (Singular Value Decomposition)**
: Descomposición universal: `M = U·Σ·Vᵀ`. U y V son ortogonales; Σ diagonal con valores singulares decrecientes ≥ 0. Base de PCA, recomendadores (matrix factorization), compresión, pseudo-inversa.

**Eigen (eigenvalues/eigenvectors)**
: Para `A` cuadrada, `A v = λ v`. `eig` general; `eigh` para matrices simétricas (más rápido, garantiza eigenvalores reales). Base de PCA conceptual.

**Número de condición (`cond`)**
: Ratio entre el valor singular más grande y el más pequeño. Mide sensibilidad de la solución a perturbaciones. `cond > 1e10` ⇒ matriz mal condicionada, `solve` perderá precisión.

## 📂 Dataset / recursos

Sintético: matrices y vectores para los ejercicios. Sin descarga.

## 🧪 Ejercicios

**1.** **Producto punto.** Dados dos vectores 100-dim aleatorios, calcula `np.dot(a, b)` y verifica que coincide con `sum(a*b)`.

**2.** **Multiplicación matricial.** `(50, 30) @ (30, 20)` → `(50, 20)`. Verifica shapes y un elemento manualmente.

**3.** **Resuelve sistema.** Genera `A = (5,5)` aleatoria, `b = (5,)`, resuelve `Ax = b` con `solve`. Verifica `A @ x ≈ b`.

**4.** **Inv vs solve benchmark.** Para `A (1000,1000)` y `b (1000,)`, mide tiempo de `inv(A) @ b` vs `solve(A, b)`. Reporta speedup.

**5.** **SVD de matriz baja rank.** Crea `M = u @ v.T` (rank 1). Calcula SVD y observa que solo el primer valor singular es no-cero.

## 📝 Homework verificable

Notebook que: (a) compara `inv(A) @ b` vs `solve(A, b)` en tiempo Y precisión (`np.allclose`); (b) implementa regresión lineal cerrada `β = (XᵀX)⁻¹ Xᵀy` y luego con `solve`; (c) calcula SVD de una matriz y verifica `M = U @ diag(s) @ Vt`; (d) eigen de matriz de covarianza.

**Criterio de aceptación:** `solve` más rápido y más preciso que `inv`. SVD reconstruye la matriz dentro de tolerancia.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `A @ B` falla con `ValueError: matmul: ... mismatch in its core dimension` (`np.dot` dice `shapes ... not aligned`) | Las dimensiones internas no coinciden: `(m,n) @ (k,p)` requiere `n == k`. **Fix**: revisa shapes, transpone si necesario (`A @ B.T`). |
| Implementé `inv(A) @ b` y los resultados son raros | `inv` es inestable numéricamente para matrices grandes/mal-condicionadas. **Fix**: usa `np.linalg.solve(A, b)` — más rápido y más preciso. |
| `np.linalg.solve` lanza `LinAlgError: Singular matrix` | La matriz es singular — el sistema no tiene solución única (si es casi singular puede no lanzar error y dar un resultado poco fiable: revisa `np.linalg.cond`). **Fix**: si esperabas el caso, usa `np.linalg.lstsq(A, b)` (least squares para sistemas singulares/sobredeterminados). |
| `A * B` da resultado raro y esperaba `A @ B` | Operador `*` es elementwise (Hadamard product). **Fix**: `A @ B` para multiplicación matricial. |
| SVD devuelve `Vt` no `V` | Por convención NumPy devuelve `V^T` (transpuesta), no `V`. Para reconstruir: `M = U @ diag(s) @ Vt`. Si necesitas `V`: `Vt.T`. |

## ❓ Preguntas frecuentes

**❓ ¿`@`, `np.matmul`, o `np.dot`?**

Para matriz×matriz son equivalentes — `@` es el más legible. `np.dot` tiene comportamiento distinto para arrays >2D (no broadcasting); `@` y `matmul` sí. Usa `@` siempre que puedas.

**❓ ¿`eig` o `eigh`?**

**`eigh`** si la matriz es simétrica (covarianza, kernel matrices, métrica de distancias). Más rápido, garantiza eigenvalores reales. **`eig`** para matrices generales (no simétricas) — puede dar valores complejos.

**❓ ¿Por qué `np.linalg.det` para chequear singularidad es mala idea?**

El determinante es 0 o no-0 sin gradiente útil — para matrices grandes, det puede ser tan chico/grande que cause underflow/overflow numérico. Mejor: `np.linalg.cond(A)` — si > 1e10, problemática.

**❓ ¿Cuándo necesito BLAS/LAPACK?**

NumPy ya los usa por debajo (vía OpenBLAS o MKL). Si tu `np.linalg.solve` parece lento, revisa con `np.show_config()` qué BLAS usa; para MKL hace falta una build de NumPy enlazada con MKL (por ejemplo, desde conda): instalar solo el paquete `mkl` con pip no la cambia.

**❓ ¿GPU para álgebra lineal?**

**CuPy** (drop-in replacement de NumPy con CUDA), **PyTorch tensors** (`.to('cuda')`), o **JAX**. Para matrices >1000×1000 la GPU vale la pena.

## 🔗 Referencias

- VanderPlas cap. 2 (overview NumPy).
- [`numpy.linalg` reference](https://numpy.org/doc/2.4/reference/routines.linalg.html)
- [PEP 465 — `@` operator](https://peps.python.org/pep-0465/)
- Trefethen & Bau, *Numerical Linear Algebra* (1997) — fondo matemático.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-020-numpy-algebra-lineal-con-numpy-linalg-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-020-numpy-algebra-lineal-con-numpy-linalg-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 021 — NumPy: aleatoriedad y semillas](../021-numpy-aleatoriedad-y-semillas/README.md)
