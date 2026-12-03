# Clase 118 — TensorFlow: tensores, variables, operaciones

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 12** § *Using TensorFlow like NumPy*. ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Bajar un nivel por debajo de Keras: trabajar directamente con **tensores** (`tf.Tensor`) y **variables** (`tf.Variable`), entender la API NumPy-like de TF (`tf.matmul`, `tf.reduce_*`, `tf.cast`, `tf.reshape`), y diferenciar inmutable (Tensor) de mutable (Variable, base de los pesos).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Crear tensores con `tf.constant`, `tf.zeros`, `tf.ones`, `tf.random.normal`.
- Aplicar operaciones: aritméticas, `matmul`, broadcasting, indexing/slicing, `reduce_mean/sum/max`.
- Convertir entre TF y NumPy (`.numpy()`, `tf.convert_to_tensor`).
- Crear y modificar `tf.Variable` con `.assign`, `.assign_add`.
- Reconocer dtypes (`float32`, `float64`, `int32`, `bool`) y forzar cast cuando hace falta.

## 🗺️ Temas

- `tf.Tensor`: inmutable, similar a `np.ndarray`.
- `tf.Variable`: mutable, base de los pesos.
- Broadcasting (idéntico a NumPy).
- Operaciones reduce con `axis=`.
- `tf.function` (anticipo clase 120) — convierte una función Python en grafo.
- TF en GPU: ops sobre tensores van a GPU automáticamente si está disponible.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Tensor | Arreglo de números con forma y tipo; en TensorFlow es inmutable. |
| Shape | Tamaño de cada dimensión, por ejemplo `(100, 2)`. |
| dtype | Tipo de cada número: `float32`, `int32`, `bool`… |
| Variable | Contenedor mutable; aquí viven los pesos. |
| Broadcasting | Repetir virtualmente ejes de tamaño 1 para operar formas distintas. |

**Recorrido de la lección:** el problema → la analogía → shapes → tipos y mutabilidad → una regresión a mano → diagnóstico → práctica.

### 1. El problema

Keras alcanza para muchos modelos, pero cuando querés una operación propia necesitás manipular los datos directamente. TensorFlow ofrece algo parecido a NumPy que además puede correr en GPU y calcular gradientes.

Pensá en una oficina. Un **tensor** es una hoja impresa: para cambiar algo hacés una copia nueva. Una **variable** es la pizarra donde vas corrigiendo los pesos.

Los bloques ejecutables de esta clase usan NumPy porque TensorFlow no está instalado. Sirven para entender formas y cálculos; las equivalencias de TensorFlow se muestran como texto.

### 2. Shapes a mano

Para `matmul` de matrices, las dimensiones internas deben coincidir: `(100, 2) @ (2, 1)` da `(100, 1)`.

Para broadcasting se comparan las formas desde la derecha. `(3, 1) + (3,)` se lee como `(3, 1) + (1, 3)` y produce `(3, 3)`: cada fila combinada con cada columna.

![Broadcasting de un vector columna y un vector fila que produce una matriz 3 por 3](img/broadcasting.svg)

```python
import numpy as np

a = np.array([[1.0], [2.0], [3.0]], dtype=np.float32)
b = np.array([10.0, 20.0, 30.0], dtype=np.float32)
print((a + b).shape)
print(a + b)

t = np.array([[1.0, 2.0], [3.0, 4.0]], dtype=np.float32)
print(t @ t)                 # producto matricial
print(t * t)                 # producto elemento a elemento
print(t.sum(axis=0), t.sum(axis=1))   # colapsa filas / columnas
```

`axis=0` elimina la dimensión de las filas, así que devuelve un valor por columna.

El resultado `(3, 3)` es una trampa clásica: si las predicciones son `(m, 1)` y las etiquetas `(m,)`, la resta crea una matriz `(m, m)`. El código no falla, pero la loss es otra.

### 3. Tipos e inmutabilidad

NumPy promueve enteros y flotantes automáticamente; TensorFlow, por defecto, **no**: hay que convertir con `tf.cast`.

```text
n = tf.constant([1, 2, 3])                  # int32
f = tf.constant([1.0, 2.0, 3.0])            # float32
n + f                                       # error de dtype
tf.cast(n, tf.float32) + f                  # correcto

v = tf.Variable([1.0, 2.0, 3.0])
v.assign([4.0, 5.0, 6.0])                   # reemplaza el contenido
v.assign_add([1.0, 1.0, 1.0])               # suma en el lugar
v[0].assign(0.0)                            # una posición
tf.where(f > 1.0, 0.0, f)                   # "modificar" = crear otro tensor
f.numpy()                                   # a NumPy, en modo eager
```

### 4. Una regresión lineal completa

El modelo es `ŷ = X·w + b`. Con error `e = ŷ - y` y MSE, los gradientes son `∂w = (2/m)·Xᵀe` y `∂b = 2·media(e)`.

Un paso mínimo con un solo dato `x = 2`, `y = 5`, partiendo de `w = b = 0` y `η = 0.1`: `e = -5`, `∂w = -20`, `∂b = -10`, entonces `w = 2`, `b = 1`.

```python
rng = np.random.default_rng(0)
X = rng.standard_normal((100, 2)).astype(np.float32)
w_real = np.array([[1.0], [2.0]], dtype=np.float32)
y = X @ w_real + 3 + 0.1 * rng.standard_normal((100, 1)).astype(np.float32)

w = np.zeros((2, 1), dtype=np.float32)    # en TF serían tf.Variable
b = np.float32(0.0)
for paso in range(501):
    e = X @ w + b - y                     # (100, 1), igual que y
    if paso % 100 == 0:
        print(paso, round(float(np.mean(e**2)), 4))
    gw = 2 / len(X) * X.T @ e             # (2, 1), igual que w
    gb = 2 * e.mean()
    w -= 0.01 * gw                        # el papel de assign_sub
    b -= 0.01 * gb
print("w:", w.ravel().round(2), "b:", round(float(b), 2))
```

La loss final no llega a cero porque agregamos ruido.

![Evolución de la loss y de los parámetros en la regresión lineal manual](img/regresion-manual.svg)

En TensorFlow los gradientes no se escriben a mano (no ejecutado):

```text
with tf.GradientTape() as tape:
    loss = tf.reduce_mean(tf.square(X @ w + b - y))
dw, db = tape.gradient(loss, [w, b])
w.assign_sub(0.01 * dw)
b.assign_sub(0.01 * db)
```

### 5. Diagnóstico y uso

- Ante un error, imprimí `shape` y `dtype` de cada operando.
- Una loss que se estanca en un valor raro puede ser un broadcasting accidental.
- Evitá `.numpy()` dentro del loop de entrenamiento: obliga a traer datos al host.
- La GPU no siempre gana: en operaciones diminutas, el traslado puede costar más que el cálculo.

Usá tensores y variables cuando necesites lógica propia. Para un MLP estándar, las capas de Keras son más claras.

**Puente:** en la **clase 119** estas operaciones se empaquetan en losses, métricas, capas y modelos propios.

### Practicá antes de los ejercicios

1. ¿Qué shape da `(5, 3) @ (3, 4)`?
2. ¿Y `(4, 1) + (4,)`?
3. ¿Cómo "modificás" un tensor constante?
4. Para `t` de shape `(10, 3)`, ¿qué shape tiene la media con `axis=0`?

**Respuestas**

1. `(5, 4)`.
2. `(4, 4)`.
3. No se modifica: se crea otro, por ejemplo con `tf.where`; si debe cambiar, usá una Variable.
4. `(3,)`.

### Ideas para llevarte

- Shape y dtype explican gran parte de los errores iniciales.
- Tensor inmutable, Variable mutable.
- El broadcasting puede fallar en silencio.
- Cada gradiente tiene la forma de su parámetro.
- Convertí a NumPy solo cuando haga falta.

## 📖 Definiciones y características

- **`tf.constant`**: crea un Tensor inmutable.
- **`tf.Variable`**: tensor mutable, registrable como peso de un modelo.
- **Broadcasting**: `(3, 1) + (1, 4) → (3, 4)`. Reglas idénticas a NumPy.
- **dtype**: tipo numérico. Mismatchs disparan errores; usar `tf.cast(x, tf.float32)`.
- **`.assign()`**: actualizar el contenido de una Variable in-place. `v.assign_add(g)` es `v += g`.
- **`.shape` y `.numpy()`**: forma del tensor y conversión a array NumPy.

## 📂 Dataset / recursos

- Operaciones a mano (no requiere dataset).
- Librerías: `tensorflow`, `numpy`.

## 🧪 Ejercicios

1. **Tensores básicos**: crear `t = tf.constant([[1.0, 2.0], [3.0, 4.0]])`. Imprimir shape, dtype, `t.numpy()`.
2. **Operaciones**: `tf.matmul(t, t)`, `tf.transpose(t)`, `tf.reduce_sum(t, axis=0)`. Verificar shapes.
3. **Broadcasting**: `a = tf.constant([[1.], [2.], [3.]])` (shape 3,1), `b = tf.constant([10., 20., 30.])` (3,). `a + b` → ¿qué shape?
4. **Variable y assign**: `v = tf.Variable([1., 2., 3.])`; `v.assign([4., 5., 6.])`; `v.assign_add([1., 1., 1.])`. Verificar.
5. **dtype mismatch**: `tf.constant([1, 2, 3]) + tf.constant([1.0, 2.0, 3.0])` → error. Arreglar con `tf.cast`.

## 📝 Homework verificable

Implementar **regresión lineal manualmente con TF** (sin Keras):

1. Generar `X = tf.random.normal((100, 2))`, `y_true = X @ tf.constant([[1.], [2.]]) + 3 + ruido`.
2. Variables `w = tf.Variable(tf.random.normal((2, 1)))`, `b = tf.Variable(0.0)`.
3. Loss = MSE.
4. Loop manual: calcular pred, loss, gradientes (con `GradientTape` — anticipo clase 121), update con `assign_sub`.
5. Reportar `w, b` finales, comparar con verdaderos.

**Criterio de aceptación**: tras 500 iteraciones con LR=0.01, `w ≈ [1, 2]` (±0.1) y `b ≈ 3` (±0.1).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `InvalidArgumentError: cannot compute Add as input #1 was expected to be a float32 tensor` | dtype mismatch. **Fix**: `tf.cast(x, tf.float32)`. |
| `AttributeError: 'SymbolicTensor' object has no attribute 'numpy'` cuando está envuelto en `tf.function` | Dentro de `@tf.function` los tensores son simbólicos. **Fix**: salir del scope o usar `.numpy()` solo en eager mode. |
| Asignar a `tf.constant` | Inmutable. **Fix**: usar `tf.Variable`. |
| Operaciones tipo `arr[mask] = 0` en TF | TF tensors son inmutables. **Fix**: `tf.where(mask, 0, arr)`. |
| `t.numpy()` lento dentro de un loop de entrenamiento | Forza sync GPU → CPU. **Fix**: mantener todo en TF, convertir solo al final. |

## ❓ Preguntas frecuentes

**❓ ¿TF tensors o NumPy arrays?**

TF cuando trabajás con un modelo y querés que las operaciones corran en GPU + sean diferenciables. NumPy para análisis CPU de datos. Conversión es barata pero no gratis.

**❓ ¿`tf.Variable` o `tf.constant` para datos de entrada?**

Constant (los datos no cambian). Variables son para pesos que se entrenan.

**❓ ¿Por qué `float32` y no `float64`?**

GPUs son MUCHO más rápidas en float32 (y aún más en bfloat16). Default ML.

**❓ ¿Cómo seteo el device manualmente?**

`with tf.device('/GPU:0'): ...` o `tf.config.set_visible_devices(...)`. En la mayoría de los casos no hace falta — TF lo elige bien.

**❓ ¿Equivalencia con PyTorch?**

`tf.constant` ↔ `torch.tensor(..., requires_grad=False)`. `tf.Variable` ↔ `torch.nn.Parameter`. Operaciones casi 1:1.

## 🔗 Referencias

- Géron, **cap. 12** — *Custom Models and Training with TensorFlow*.
- [TF Tensor guide](https://www.tensorflow.org/guide/tensor).
- [TF Variable guide](https://www.tensorflow.org/guide/variable).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-118-tensorflow-tensores-variables-operaciones-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-118-tensorflow-tensores-variables-operaciones-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 119 — Losses, métricas, capas, modelos custom](../119-losses-metricas-capas-modelos-custom/README.md)
