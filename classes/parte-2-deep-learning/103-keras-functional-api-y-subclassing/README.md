# Clase 103 — Keras Functional API y Subclassing

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 10** § *Building Complex Models Using the Functional API* y § *Building Dynamic Models Using the Subclassing API*. ⏱️ Duración estimada: **70 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Construir modelos con topologías **no lineales** —skip connections, multi-input, multi-output, capas compartidas— usando la **Functional API** (estilo "grafo de capas"), y modelos con flujo de control **dinámico** (loops, ifs) usando **Subclassing** (estilo `class MyModel(Model)` con `call()`). Saber elegir entre las tres APIs según el caso.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Construir un modelo Wide & Deep (clásico de Cheng et al. 2016) con Functional API.
- Construir un modelo multi-output con dos `Dense` finales y dos losses.
- Implementar un `MyResBlock` con Subclassing que tiene una skip connection.
- Reconocer el trade-off: Sequential (simple) → Functional (la mayoría de los casos) → Subclassing (cuando hace falta control dinámico).
- Convertir un modelo Functional en JSON / cargar con `model_from_json` (útil para serialización separada de pesos).

## 🗺️ Temas

- Functional API: `x = layer(prev_x)`; al final `Model(inputs=[...], outputs=[...])`.
- Multi-input / multi-output: pasar listas o dicts a `inputs=` / `outputs=`.
- Capas compartidas (siamese networks): aplicar la **misma instancia** de capa a dos entradas distintas.
- Subclassing: heredar de `keras.Model`, definir `__init__` (capas) y `call(self, inputs, training=False)`.
- Cuándo subclassing: control de flujo dinámico, modelos imperativos estilo PyTorch.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Grafo | Capas conectadas por flechas, sin ciclos. |
| Tensor simbólico | Un marcador con shape, todavía sin datos. |
| Skip connection | Un atajo que suma la entrada a la salida de un bloque. |
| Cabeza (head) | Una salida propia que parte de un tronco común. |
| Subclassing | Definir el modelo como una clase de Python. |

**Recorrido de la lección:** cuándo no alcanza una pila → Wide & Deep → atajos → dos salidas → subclassing → práctica.

### 1. El problema y la intuición

Una pila es una calle de un solo sentido. Muchos modelos necesitan un **plano de calles**: dos entradas que se juntan, un atajo, dos destinos. La Functional API dibuja ese plano; subclassing te deja decidir el recorrido con código mientras se ejecuta.

### 2. Wide & Deep

Una parte de la señal va directo a la salida (camino ancho, relaciones simples) y otra pasa por capas ocultas (camino profundo, combinaciones). Al final se unen.

![Grafo Wide and Deep: un camino directo y otro con dos capas densas que se concatenan antes de la salida](img/wide-deep.svg)

Con 8 entradas y dos capas de 30 neuronas, concatenando: la salida recibe `8 + 30 = 38` valores. Los parámetros son `270 + 930 + 39 = 1239`.

```python
import numpy as np

rng = np.random.default_rng(0)
relu = lambda z: np.maximum(z, 0)
X = rng.normal(size=(5, 8))

W1, W2 = rng.normal(0, 0.3, (8, 30)), rng.normal(0, 0.2, (30, 30))
profundo = relu(relu(X @ W1) @ W2)
unido = np.concatenate([X, profundo], axis=1)      # ancho + profundo
print(unido.shape)                                 # (5, 38)
print((8 * 30 + 30) + (30 * 30 + 30) + (38 * 1 + 1))
```

Otra variante calcula dos salidas parciales del mismo tamaño y las suma con `Add()`. `Add` exige shapes compatibles; `Concatenate` pone una al lado de la otra.

**Contando parámetros del ejemplo:** la primera capa tiene `8·30 + 30 = 270`, la segunda `30·30 + 30 = 930` y la salida `38·1 + 1 = 39`. `Concatenate` no tiene parámetros, pero agranda la entrada de la capa que sigue.

**Cuándo ayuda.** Cada camino recibe la misma información de partida. El ancho conserva las variables crudas a mano para la salida; el profundo aprende combinaciones. También podés mandar columnas distintas a cada camino, con dos entradas.

### 3. Capas compartidas y atajos

Compartir una capa es usar **la misma matriz** en dos entradas. Un atajo calcula `salida = x + F(x)`. Si `F` vale cero, la salida es `x`: el bloque puede "no hacer nada" sin esfuerzo, y el gradiente tiene un camino directo.

![Bloque residual: la entrada rodea dos capas y se suma a su resultado](img/bloque-residual.svg)

```python
import numpy as np

x = np.array([[1.0, -2.0, 3.0]])
W = np.zeros((3, 3))
F = lambda v: np.maximum(v @ W, 0) @ W
print(x + F(x))                      # la identidad

# Derivada de y = x + a·x respecto de x, con a chico
a = 0.01
print(a, 1 + a)                      # sin atajo y con atajo
```

### 4. Dos salidas, una pérdida total

La pérdida total es la suma ponderada: con MSE `0.50`, entropía cruzada `0.40` y pesos `0.7` y `0.3`, queda `0.47`.

```python
print(round(0.7 * 0.50 + 0.3 * 0.40, 2))     # 0.47
```

Las escalas importan: si una pérdida vale miles y la otra décimas, la primera domina el gradiente. Escalá los objetivos o ajustá `loss_weights`.

### 5. Las dos APIs en Keras

No se ejecutan acá. Functional:

```text
inputs = keras.layers.Input((8,))
h = keras.layers.Dense(30, activation="relu")(inputs)
h = keras.layers.Dense(30, activation="relu")(h)
z = keras.layers.Concatenate()([inputs, h])
precio = keras.layers.Dense(1, name="precio")(z)
caro = keras.layers.Dense(1, activation="sigmoid", name="caro")(h)
model = keras.Model(inputs=inputs, outputs=[precio, caro])
model.compile(optimizer="adam", loss=["mse", "binary_crossentropy"],
              loss_weights=[0.7, 0.3])
```

Subclassing:

```text
class Residual(keras.layers.Layer):
    def __init__(self, units, **kwargs):
        super().__init__(**kwargs)
        self.d1 = keras.layers.Dense(units, activation="relu")
        self.d2 = keras.layers.Dense(units)   # units = ancho de la entrada

    def call(self, x):
        return x + self.d2(self.d1(x))
```

Cómo leer cada una: en Functional, `capa(tensor)` agrega un nodo al grafo y todavía no hay datos; en subclassing, `call` es Python que se ejecuta al recibirlos. En el modelo de dos salidas, `fit` espera dos objetivos, en el mismo orden que `outputs`.

Las capas se crean en `__init__` y se usan en `call`. Si las crearas en `call`, intentarías crear pesos nuevos en cada llamada.

### 6. Diagnóstico, cuándo usar cada una y qué sigue

| Necesidad | API |
|---|---|
| Una pila simple | Sequential |
| Ramas, atajos, varias entradas o salidas | Functional |
| `if` o bucles que dependen de los datos | Subclassing |

- **Error al sumar:** las dos ramas no tienen la misma dimensión.
- **Un modelo subclass no recarga:** si el constructor tiene argumentos propios, implementá `get_config` y registrá la clase.
- **Elegí lo más simple que resuelva el caso:** un grafo declarado se puede inspeccionar mejor.

En la **clase 104** vas a controlar el entrenamiento y guardar estos modelos.

### Practicá antes de los ejercicios

1. ¿Qué shape sale de concatenar `(32, 8)` con `(32, 30)` en el eje 1?
2. ¿Se pueden sumar esas dos matrices con `Add`?
3. En una red siamesa, ¿cuántas veces se cuentan los parámetros del encoder compartido?
4. ¿Qué entrega un bloque residual si sus capas devuelven cero?

**Respuestas**

1. `(32, 38)`.
2. No: las últimas dimensiones no coinciden.
3. Una sola.
4. Exactamente su entrada.

### Ideas para llevarte

- Functional describe un grafo; subclassing ejecuta código.
- `Concatenate` une información; `Add` combina señales del mismo tamaño.
- Compartir una capa es compartir pesos.
- Con varias salidas, los pesos de las pérdidas son una decisión de diseño.

## 📖 Definiciones y características

- **Functional API**: cada capa se llama como función `output = LayerInstance()(input)`; permite cualquier DAG. Visualizable con `keras.utils.plot_model`.
- **Subclassing**: `Model` custom donde `call()` define el forward pass arbitrariamente. Más flexible pero más difícil de serializar y debuggear.
- **Skip connection**: `y = Add()([x, F(x)])` — clave en ResNet (clase 130).
- **Capa compartida**: `shared = Dense(32); a = shared(x1); b = shared(x2)`. Misma matriz de pesos en ambos.
- **`call(self, inputs, training=False)`**: el flag `training` distingue forward de entrenamiento (con dropout activo) vs inferencia.

## 📂 Dataset / recursos

- California Housing para Wide & Deep.
- Librerías: `tensorflow`, `keras`.

## 🧪 Ejercicios

1. **Wide & Deep**: implementá el modelo de Cheng et al. con Functional API — input → wide path (directo a salida) + deep path (Dense × 2 → salida) → `Add()` → output.
2. **Multi-output**: predecir simultáneamente precio (regresión) Y rango de precio (clasificación 3 clases) sobre California Housing. Compilar con dict de losses.
3. **Capa compartida (siamese)**: dos imágenes de entrada → mismo encoder `Dense(64)` aplicado a ambas → concatenar embeddings → clasificación "same/different".
4. **ResBlock con Subclassing**: implementá una clase `ResBlock(Layer)` con dos Dense y skip connection. Usala en un modelo Sequential.
5. **plot_model**: graficá el modelo Wide & Deep con `keras.utils.plot_model(model, show_shapes=True)`. Identificá visualmente las dos rutas.

## 📝 Homework verificable

Implementar un modelo multi-output en California Housing:

1. Predecir `median_house_value` (regresión, loss MSE).
2. Predecir `expensive` (binario: above/below mediana, loss BCE).
3. Compartir las 2 primeras capas Dense (representación común) y luego ramificar.
4. Compilar con `loss=[mse, bce]`, `loss_weights=[0.7, 0.3]`.
5. Entrenar y reportar MAE + accuracy.

**Criterio de aceptación**: el modelo entrena sin errores, MAE razonable (< $50k), accuracy ≥ 0.85; `plot_model` muestra la rama compartida + dos heads.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `ValueError: A merge layer should be called on a list of inputs` | `Add()(x, y)` en vez de `Add()([x, y])`. **Fix**: usar lista. |
| Subclass `call()` no respeta `training` y dropout siempre activo | **Fix**: aceptar `training=False` como argumento y pasarlo a las capas (`self.dropout(x, training=training)`). |
| Un modelo subclass guardado no se puede recargar | Faltan datos para reconstruir la clase. **Fix**: implementar `get_config` y registrarla, o usar `model.save_weights()` y reconstruir la arquitectura en código. |
| Multi-output con `loss='mse'` (un solo string) | Aplica MSE a las dos salidas. **Fix**: pasar lista o dict `loss={'precio': 'mse', 'clase': 'binary_crossentropy'}`. |
| Capa creada dentro de `call()` en cada forward | Crea pesos nuevos cada vez → no aprende. **Fix**: instanciar capas en `__init__`. |

## ❓ Preguntas frecuentes

**❓ ¿Functional o Subclassing?**

**Functional por default**. Es más fácil de serializar, visualizar y debuggear. Subclassing solo si necesitás control de flujo dinámico (loops, ifs sobre el input — raro en práctica salvo RNN custom).

**❓ ¿Puedo mezclar Sequential dentro de Functional?**

Sí. `inner = Sequential([Dense(64), Dense(32)]); out = inner(x)` — Sequential es un Layer válido.

**❓ ¿Functional es más lento que Sequential?**

No, mismo grafo por debajo.

**❓ ¿Cuándo necesito multi-input?**

Cuando tenés modalidades distintas (imagen + metadatos del usuario, texto + features numéricas). Cada modalidad tiene su input y su encoder; al final se concatenan.

**❓ ¿`Add()` o `Concatenate()`?**

`Add()` para skip connections (preserva dimensión). `Concatenate()` para fusión de modalidades (suma dimensiones).

## 🔗 Referencias

- Géron, **cap. 10** — *The Functional API* y *The Subclassing API*.
- Cheng et al. (2016), *Wide & Deep Learning for Recommender Systems*, DLRS.
- [Keras — The Functional API](https://keras.io/guides/functional_api/).
- [Keras — Making new layers and models via subclassing](https://keras.io/guides/making_new_layers_and_models_via_subclassing/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-103-keras-functional-api-y-subclassing-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-103-keras-functional-api-y-subclassing-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 104 — Callbacks, TensorBoard, guardar/restaurar modelos](../104-callbacks-tensorboard-guardar-restaurar-modelos/README.md)
