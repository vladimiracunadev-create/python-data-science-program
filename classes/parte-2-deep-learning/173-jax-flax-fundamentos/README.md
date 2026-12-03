# Clase 173 — JAX y Flax: el stack moderno de Google para DL

> Parte: **2 — Deep Learning** · Fuente: [JAX docs](https://jax.readthedocs.io/) + [Flax NNX docs](https://flax.readthedocs.io/). ⏱️ Duración estimada: **85 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Aprender **JAX** (Google 2018) y **Flax** (NN library on top of JAX) — el stack que sostiene AlphaFold, Gemini, MaxText y muchos modelos modernos. Cubrir `jit`, `vmap`, `pmap`, `grad`, transformaciones funcionales, y `Flax NNX` (la nueva API 2024, similar a PyTorch).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Diferenciar JAX (NumPy + autodiff + XLA) de NumPy plano.
- Usar `jax.jit` para compilación XLA (la ganancia depende de la función y del hardware).
- Aplicar `jax.vmap` (vectorización automática) y `jax.grad` (autodiff funcional).
- Construir modelos con **Flax NNX** (API moderna similar a PyTorch).
- Reconocer cuándo elegir JAX sobre PyTorch (TPU, escala extrema, research).

## 🗺️ Temas

- Functional programming: funciones puras, no mutación.
- `jit`, `grad`, `vmap`, `pmap` como transformaciones.
- XLA: compilación a hardware específico (CPU, GPU, TPU).
- PRNG explícito (`jax.random.PRNGKey`).
- Flax: NN library. Antes Linen (functional), ahora NNX (stateful, más parecido a PyTorch).
- Optax: optimizadores.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Función pura | Devuelve lo mismo ante las mismas entradas y no modifica nada externo. |
| Transformación | Función que recibe una función y devuelve otra. |
| `grad` | Transforma una función escalar en la función de su gradiente. |
| `vmap` | Transforma una función de un ejemplo en una de un lote. |
| `jit` | Compila la función con XLA para el hardware disponible. |
| Tracing | Ejecutar la función con valores simbólicos para anotar sus operaciones. |

**Recorrido de la lección:** el problema → gradiente → lotes → tracing → azar explícito → JAX y Flax → práctica.

### 1. El problema

NumPy calcula, pero no deriva, no compila para aceleradores ni reparte solo. JAX ofrece una API parecida a NumPy y le suma **transformaciones** que se pueden combinar: `jit(vmap(grad(f)))`.

**Intuición:** una receta escrita sin ingredientes escondidos se puede fotocopiar, multiplicar por cien o reordenar para una cocina industrial. Si la receta dice "usá lo que haya quedado de ayer", no.

![Una función pura pasa por grad, vmap y jit para convertirse en una función de lote compilada](img/transformaciones.svg)

### 2. `grad`: la derivada como función

Para `f(x) = x³`, la derivada es `3x²`, y en `x = 2` vale 12. JAX la obtiene por diferenciación automática, aplicando la regla de la cadena a cada operación. Acá la comprobamos con diferencias finitas, que es **otro método** (aproximado), útil para verificar.

```python
import numpy as np

def numeric_grad(f, h=1e-5):
    def df(x):
        return (f(x + h) - f(x - h)) / (2 * h)
    return df          # devuelve una función, igual que jax.grad

def cube(x):
    return x ** 3

dcube = numeric_grad(cube)
print("derivada de x^3 en 2:", round(dcube(2.0), 4))
```

### 3. `vmap`: escribí para uno, usá para muchos

Escribís la predicción de **una** muestra y pedís la versión por lote. Con NumPy hay que reescribirla a mano; `vmap` hace esa conversión por vos.

```python
w = np.array([1.0, -2.0])
batch = np.array([[3.0, 1.0], [0.0, 2.0], [1.0, 1.0]])

def predict_one(x):
    return np.dot(w, x)

looped = np.array([predict_one(x) for x in batch])
vectorized = batch @ w
print("bucle:", looped)
print("lote: ", vectorized)
```

A mano, la primera fila: `1·3 + (−2)·1 = 1`. Las otras dan `−4` y `−1`.

### 4. `jit`: trazar una vez, ejecutar muchas

La primera llamada traza y compila. Las siguientes con la misma **forma y tipo** reutilizan el resultado. Este imitador enseña la idea; no compila nada.

```python
seen = set()

def toy_call(f, x):
    key = (f.__name__, x.shape, x.dtype.name)
    if key in seen:
        print("  reutiliza")
    else:
        print("  traza y compila", x.shape, x.dtype.name)
        seen.add(key)
    return f(x)

def total_square(x):
    return np.sum(x ** 2)

for data in [np.arange(3.0), np.ones(3), np.arange(4.0)]:
    print("resultado:", toy_call(total_square, data))
```

Se traza dos veces: la segunda llamada reutiliza; la forma nueva `(4,)` obliga a trazar de nuevo. En JAX eso tiene dos consecuencias:

- Un `print` dentro de la función se ejecuta al trazar, no en cada llamada.
- Un `if` de Python que depende del **valor** de un arreglo trazado falla; se usa `jnp.where` o `jax.lax.cond`.

![Primera llamada traza y compila; llamadas con igual forma reutilizan y una forma nueva recompila](img/jit-cache.svg)

Los arreglos de JAX son inmutables: en lugar de `x[0] = 5` se escribe `x = x.at[0].set(5)`.

### 5. Azar explícito

En una función pura no puede haber un generador que cambie por detrás. En JAX la clave se pasa como argumento: **la misma clave produce los mismos números**. Se divide para obtener claves nuevas.

```python
a = np.random.default_rng(7).normal(size=2)
b = np.random.default_rng(7).normal(size=2)
children = np.random.SeedSequence(7).spawn(2)
c, d = [np.random.default_rng(s).normal(size=2) for s in children]
print("misma semilla, iguales:", np.array_equal(a, b))
print("semillas derivadas, iguales:", np.array_equal(c, d))
```

El error típico no es que el resultado cambie, sino que **se repita**: dos máscaras de dropout idénticas por reutilizar la clave.

### 6. En JAX y Flax NNX (no ejecutado acá)

```text
loss_grad = jax.grad(loss_fn)                       # respecto del primer argumento
per_example = jax.vmap(jax.grad(loss_fn), in_axes=(None, 0, 0))
key, subkey = jax.random.split(key)

class MLP(nnx.Module):
    def __init__(self, rngs):
        self.l1 = nnx.Linear(784, 128, rngs=rngs)
        self.l2 = nnx.Linear(128, 10, rngs=rngs)

    def __call__(self, x):
        return self.l2(nnx.relu(self.l1(x)))
```

NNX permite objetos con estado; sus transformaciones (`nnx.jit`, `nnx.grad`) se ocupan de ese estado. Optax aporta los optimizadores. Seguí la documentación de la versión que instales, porque la API puede cambiar.

Al medir tiempos, separá la primera llamada de las siguientes y usá `block_until_ready()`, porque JAX despacha el cálculo de forma asíncrona.

### 7. Diagnóstico, cuándo usarlo y qué sigue

- **Recompila todo el tiempo:** las formas cambian; rellená a tamaños fijos.
- **Error con un `if` bajo `jit`:** control de flujo sobre un valor trazado.
- **Resultados repetidos:** clave reutilizada.

**Usalo** para investigación, cálculo numérico, gradientes por ejemplo o TPU. **No lo elijas** solo por velocidad si tu equipo y tus modelos ya viven en otro ecosistema. En la [clase 174](../174-entrenamiento-a-escala-con-vertex-ai/README.md) cerramos con entrenamiento en la nube.

### Practicá antes de los ejercicios

1. ¿Cuánto vale el gradiente de `x²` en `x = 5`?
2. ¿Qué indica `in_axes=(None, 0, 0)`?
3. ¿Por qué cambiar la forma de entrada cuesta tiempo con `jit`?
4. ¿Qué pasa si usás dos veces la misma clave?

**Respuestas:** (1) 10. (2) El primer argumento se comparte y los otros dos se recorren por su eje 0. (3) Obliga a trazar y compilar de nuevo. (4) Obtenés los mismos números.

### Ideas para llevarte

- JAX transforma funciones puras.
- `grad`, `vmap` y `jit` se componen.
- `jit` se especializa por forma y tipo.
- El azar se controla pasando y dividiendo claves.

## 📖 Definiciones y características

- **`jax.numpy`**: drop-in NumPy con autodiff + XLA.
- **`jit`**: compila la función a XLA. Primera vez lento, después rápido.
- **`grad`**: devuelve función que computa gradiente.
- **`vmap`**: vectoriza sobre un eje. Como agregar batch dim.
- **`pmap`**: paraleliza sobre dispositivos (multi-GPU/TPU).
- **PRNGKey**: random determinista. `jax.random.split(key)` para usar varias veces.
- **NNX**: API stateful de Flax (2024), recomendada en lugar de Linen.

## 📂 Dataset / recursos

- Fashion-MNIST.
- Librerías: `jax`, `jaxlib`, `flax`, `optax`.

## 🧪 Ejercicios

1. **JAX basic**: `import jax.numpy as jnp; x = jnp.array([1.,2.,3.]); jnp.sum(x**2)`. Comparar contra NumPy.
2. **grad**: `grad_f = jax.grad(lambda x: x**3); grad_f(2.)` → 12.
3. **jit speedup**: definir función numérica, medir tiempo con y sin `@jax.jit`. Reportar el speedup separando la primera llamada.
4. **vmap**: función para una muestra → `vmap` para procesar batch.
5. **Flax NNX MLP**: definir modelo, training step, entrenar Fashion-MNIST.

## 📝 Homework verificable

Re-entrenar Fashion-MNIST en JAX/Flax:

1. Modelo Flax NNX con 2 capas Dense.
2. Optax `adam(1e-3)`.
3. Training loop con `jit`.
4. Reportar accuracy + tiempo vs equivalente PyTorch.

**Criterio de aceptación**: accuracy ≥ 0.87; JIT activo (segunda llamada mucho más rápida que primera).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Primera ejecución muy lenta | Compilación XLA. **Fix**: paciencia, después es rápido. |
| `TracerError` | Control de flujo de Python o conversión a valor concreto sobre un arreglo trazado. **Fix**: `jnp.where` o `jax.lax.cond`. Para actualizar arreglos, `x.at[i].set(v)`. |
| OOM en TPU | Modelo grande sin sharding. **Fix**: repartir con la API de sharding de `jax.jit` (`jax.sharding`). |
| Números aleatorios repetidos | Reutilizaste la PRNGKey sin split. **Fix**: `key, subkey = jax.random.split(key)`. |
| Comparar PyTorch vs JAX wall-clock sin JIT | Sin JIT, JAX es lento. **Fix**: siempre con `@jit`. |

## ❓ Preguntas frecuentes

**❓ JAX o PyTorch?**

PyTorch ecosystem es más grande. JAX brilla en research / TPU / extrema escala. Para 99 % de DL aplicado, PyTorch.

**❓ Linen o NNX?**

NNX (2024) — más fácil, stateful, parecido a PyTorch. Linen sigue en bases de código existentes.

**❓ TPU en cloud?**

Google Cloud TPU v4/v5e/v5p. Vertex AI lo wrappea. Caro pero performance excelente para batch grande.

**❓ Hugging Face soporta JAX?**

Hay modelos con versión JAX, pero el soporte cambia según la versión de las librerías: verificalo. La mayoría de la actividad es PyTorch.

**❓ ¿AlphaFold en JAX?**

Sí. JAX brilla en numerical computing (física, chemistry, biology).

## 🔗 Referencias

- [JAX docs](https://jax.readthedocs.io/).
- [Flax docs](https://flax.readthedocs.io/).
- [Optax docs](https://optax.readthedocs.io/).
- Bradbury et al. (2018), *JAX: composable transformations of Python+NumPy programs*.
- [MaxText](https://github.com/google/maxtext) — LLM training en JAX.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-173-jax-flax-fundamentos-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-173-jax-flax-fundamentos-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 174 — Entrenamiento a escala con Vertex AI](../174-entrenamiento-a-escala-con-vertex-ai/README.md)
