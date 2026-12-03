# Clase 120 — Funciones y grafos (autograph)

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 12** § *TF Functions and Graphs*. ⏱️ Duración estimada: **55 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Entender qué hace `@tf.function` —compila una función Python a un grafo TF estático, lo que suele acelerar y permite deploy en TF Serving / TFLite—. Conocer **AutoGraph** (traduce automáticamente `if`/`for`/`while` Python a operaciones TF), saber los **gotchas** clásicos (efectos colaterales, prints, listas Python) y cuándo el decorator deteriora la experiencia de debugging.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Aplicar `@tf.function` a una función custom y verificar speedup.
- Identificar cuándo NO usarlo (debugging, lógica con efectos colaterales no determinísticos).
- Entender **retracing**: cada vez que cambias la shape o dtype del input, TF reconstruye el grafo.
- Usar `tf.function(input_signature=...)` para evitar retracing.
- Diferenciar **eager mode** (default, dinámico) de **graph mode** (compilado).

## 🗺️ Temas

- Eager vs graph execution.
- `@tf.function` y AutoGraph.
- Retracing: por qué pasar Python ints vs tensors causa retraces.
- Print en grafo: `tf.print` (corre en graph) vs `print` (solo en tracing).
- Cuándo @tf.function vale la pena (loops, training step) y cuándo no (one-shot, debugging).

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Eager | Cada operación se ejecuta en el momento, como en NumPy. |
| Grafo | Plan de operaciones que TensorFlow construye y puede reutilizar. |
| Tracing | Ejecutar la función Python para construir el grafo. |
| Retracing | Construir otro grafo porque cambió la "firma" de los argumentos. |
| AutoGraph | Traductor de `if` y bucles Python a operaciones de grafo. |

**Recorrido de la lección:** el problema → la analogía → tracing → retracing → control de flujo → diagnóstico → práctica.

### 1. El problema

En modo eager, Python interviene en cada operación. Para un paso de entrenamiento que se repite miles de veces, ese ida y vuelta pesa, sobre todo con muchas operaciones chicas.

Pensá en cocinar. Eager es leer una línea de la receta, hacerla y volver a leer. Un grafo es estudiar la receta una vez, organizar la cocina y después repetirla sin releer. Organizar cuesta: conviene si cocinás muchas veces.

TensorFlow no está instalado, así que los bloques ejecutables **imitan** el mecanismo con Python puro. No miden TensorFlow ni su velocidad.

### 2. Qué pasa al llamar una `tf.function`

1. Mira los argumentos y arma una firma: para tensores, principalmente dtype y shape; para valores Python, el **valor**.
2. Si no tiene un grafo para esa firma, ejecuta la función Python con tensores simbólicos y registra las operaciones.
3. Ejecuta el grafo.

Por eso `print` aparece al trazar y `tf.print`, que es parte del grafo, en cada ejecución.

![Flujo de una llamada: buscar la firma, trazar si es nueva y ejecutar el grafo](img/tracing.svg)

Un imitador de la caché de grafos:

```python
import numpy as np

class Imitador:
    def __init__(self, f, firma_fija=False):
        self.f, self.firma_fija, self.cache = f, firma_fija, set()
        self.trazas = 0

    def clave(self, x):
        if isinstance(x, np.ndarray):
            shape = (None,) * x.ndim if self.firma_fija else x.shape
            return ("tensor", str(x.dtype), shape)
        return ("python", x)             # cada valor distinto es otra firma

    def __call__(self, x):
        k = self.clave(x)
        if k not in self.cache:
            self.cache.add(k)
            self.trazas += 1
        return self.f(x)

def doble(x):
    return x * 2

def correr(argumentos, **opciones):
    f = Imitador(doble, **opciones)
    for a in argumentos:
        f(a)
    return f.trazas

print("100 enteros Python:", correr(range(100)))
print("100 tensores escalares:", correr([np.array(i) for i in range(100)]))
lotes = [np.zeros(n) for n in (8, 16, 32, 64)]
print("4 shapes:", correr(lotes), "con firma fija:", correr(lotes, firma_fija=True))
```

TensorFlow real tiene reglas más ricas (por ejemplo, puede relajar shapes para no retrazar tanto); el imitador no las modela.

![Cantidad de trazas según el tipo de argumento](img/retracing.svg)

### 3. El código real

No ejecutado:

```text
@tf.function(input_signature=[tf.TensorSpec([None, 784], tf.float32)])
def predecir(x):
    print("trazando")          # solo al trazar
    tf.print("ejecutando")     # en cada llamada
    return tf.reduce_sum(x, axis=1)

print(tf.autograph.to_code(predecir.python_function))
```

`None` admite cualquier tamaño de batch con la misma firma.

### 4. Control de flujo y efectos colaterales

AutoGraph convierte un `if` cuya condición es un tensor en `tf.cond`, y un `while` o `for` que depende de tensores en un bucle de grafo. Un `for i in range(3)` con enteros Python, en cambio, se **desenrolla**: las operaciones quedan repetidas tres veces en el grafo.

El código Python corriente se ejecuta al trazar y su resultado puede quedar congelado. Imitémoslo:

```python
rng = np.random.default_rng(0)

def trazar():
    ruido = rng.normal()            # se evalúa una sola vez, "al trazar"
    def grafo(x):
        return x + ruido            # el "grafo" guarda la constante
    return grafo

grafo = trazar()
print([round(float(grafo(0.0)), 3) for _ in range(3)])
```

Los tres valores son iguales. Lo mismo ocurre con `time.time()` o `np.random` dentro de una `tf.function`: usá operaciones `tf.*`. Para acumular valores dentro de bucles de grafo, `tf.TensorArray`. Las variables conviene crearlas fuera de la función.

### 5. Diagnóstico y uso

1. **Depurá en eager.** Podés usar `tf.config.run_functions_eagerly(True)` temporalmente.
2. **Para detectar retraces**, dejá el modo normal y poné un `print` dentro: en eager forzado se imprimiría siempre y no informaría nada.
3. **Lento en cada llamada:** revisá si pasás números Python o shapes siempre distintas.
4. **Medí** separando la primera llamada, que incluye el tracing.

**Cómo leer una medición.** Compará las mismas entradas en ambos modos, repetí muchas llamadas y reportá aparte la primera. Si la diferencia es chica o negativa, quitar el decorador es una decisión válida: el objetivo es entrenar mejor, no usar grafos porque sí.

Conviene en funciones llamadas muchas veces. En una operación única o dominada por unas pocas multiplicaciones grandes, la ganancia puede ser mínima. `jit_compile=True` pide además compilar con XLA; medí antes de darlo por beneficioso.

**Puente:** en la **clase 121** vas a escribir el loop de entrenamiento y envolver su paso en `tf.function`.

### Practicá antes de los ejercicios

1. ¿Cuántas trazas genera el imitador si llamás con los enteros `1, 1, 2`?
2. ¿Cuándo se ejecuta un `print` normal dentro de `tf.function`?
3. ¿Para qué sirve `None` en un `TensorSpec`?
4. ¿Por qué `np.random` puede repetir el mismo valor?

**Respuestas**

1. Dos: el segundo `1` reutiliza la primera.
2. Durante el tracing.
3. Para admitir distintos tamaños en esa dimensión sin otra firma.
4. Porque se evalúa en Python al trazar y queda como constante.

### Ideas para llevarte

- La primera llamada construye; las siguientes reutilizan.
- Para argumentos que varían, usá tensores y no números Python.
- Los efectos de Python ocurren al trazar.
- Escribí primero en eager.
- La mejora de velocidad se mide, no se supone.

## 📖 Definiciones y características

- **Eager mode**: cada op se ejecuta inmediatamente. Default en TF 2+. Como NumPy.
- **Graph mode**: las ops se ensamblan en un grafo y se ejecutan después. Más rápido, deployable.
- **`@tf.function`**: convierte una función Python en un `ConcreteFunction` (grafo).
- **AutoGraph**: subsistema que traduce `if`/`for`/`while` que dependen de tensores a `tf.cond`/`tf.while_loop` (un `for` sobre un `range` de Python se desenrolla).
- **Retracing**: rebuild del grafo cuando cambian shape/dtype de inputs. Caro.
- **`input_signature`**: tupla de `TensorSpec` que fija las shapes esperadas → no retracing.

## 📂 Dataset / recursos

- Operaciones aisladas para medir velocidad.
- Librerías: `tensorflow`, `time`.

## 🧪 Ejercicios

1. **Speedup básico**: definir `def f(x): return tf.reduce_sum(x ** 2 + 3*x + 1)`. Medir tiempo eager vs `@tf.function`-wrapped en un loop de 10 000 iteraciones.
2. **Retracing**: definir una función con `@tf.function`. Llamarla con tensores de shapes distintas; poner un `print` dentro (en modo grafo solo corre al trazar) para detectar retraces.
3. **AutoGraph**: una función con un `for` Python y un `if`. Verificar que se convierte correctamente (`tf.autograph.to_code(f.python_function)`).
4. **`tf.print` vs `print`**: dentro de `@tf.function`, demostrar que `print` solo se ejecuta en tracing (1ª llamada), `tf.print` siempre.
5. **input_signature**: fijar input_signature para evitar retracing con shape (None, 784).

## 📝 Homework verificable

Implementar un training loop minimalista (sin Keras) con y sin `@tf.function`:

1. Modelo simple en numpy/TF (regresión lineal).
2. Loop manual de 1 000 iteraciones.
3. Mismo loop wrapped con `@tf.function`.
4. Comparar tiempo total.

**Criterio de aceptación**: medir y reportar el cociente de tiempos (la ganancia depende de la cantidad y el tamaño de las operaciones).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `print` no aparece dentro de `@tf.function` después de la primera ejecución | Solo corre en tracing. **Fix**: `tf.print` para mensajes en tiempo de ejecución. |
| Función retrace en cada llamada | Pasás Python ints/strings como argumentos. **Fix**: pasarlos como tensores o usar `input_signature`. |
| `list.append()` dentro de `@tf.function` no funciona | Listas Python no se preservan en grafo. **Fix**: `tf.TensorArray`. |
| `if x > 0:` con tensor `x` → error o warning | AutoGraph debería convertirlo a `tf.cond`. **Fix**: simplificar o usar `tf.cond` explícito. |
| `np.random` dentro de `@tf.function` siempre devuelve el mismo valor | Se evalúa una vez en tracing. **Fix**: usar `tf.random.normal/uniform`. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo @tf.function?**

Para funciones que se llaman muchas veces (training step, custom layers complejas). NO para funciones one-shot, debugging, o muy simples.

**❓ ¿`@tf.function` y debugging?**

Hacé el debugging en eager (sin decorator). Una vez que funciona, agregás `@tf.function` para producción.

**❓ ¿Cómo veo el grafo generado?**

`tf.autograph.to_code(f.python_function)` te da el Python equivalente que generó AutoGraph. Útil para entender qué hizo.

**❓ ¿`jit_compile=True` qué hace?**

`@tf.function(jit_compile=True)` activa XLA, otra capa de optimización (fusión de ops). Puede mejorar la velocidad; medilo en tu hardware.

**❓ ¿En Keras hace falta?**

No para `model.fit` (ya ejecuta el paso como grafo). Sí para custom training loops (clase 121) y para custom layers/models complejos.

## 🔗 Referencias

- Géron, **cap. 12** — *TF Functions and Graphs*.
- [TF — Better performance with tf.function](https://www.tensorflow.org/guide/function).
- [TF — AutoGraph](https://www.tensorflow.org/guide/autograph).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-120-funciones-y-grafos-autograph-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-120-funciones-y-grafos-autograph-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 121 — Custom training loops (+ PyTorch & PyTorch Lightning)](../121-custom-training-loops/README.md)
