# Clase 119 — Losses, métricas, capas, modelos custom

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 12** § *Customizing Models and Training Algorithms*. ⏱️ Duración estimada: **70 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Crear **losses, métricas y capas custom** cuando los builtins de Keras no alcanzan: focal loss, métrica F1 macro, una capa con normalización custom, modelo subclassed con `train_step` propio. Diferenciar **stateless** (función) de **stateful** (clase con estado acumulado por época).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Definir loss custom como función: `def my_loss(y_true, y_pred): return ...`.
- Definir métrica stateful heredando `keras.metrics.Metric` con `update_state`, `result`, `reset_state`.
- Crear capa custom heredando `keras.layers.Layer` con `build` (declara pesos) y `call` (forward).
- Overridar `train_step` de un modelo subclassed (`Model`) para custom training logic.
- Saber cuándo usar custom vs cuándo los builtins de Keras alcanzan (casi siempre).

## 🗺️ Temas

- Loss como función simple: 2 args `(y_true, y_pred)`, devuelve un tensor.
- Métrica stateless (función) vs stateful (`Metric` class).
- Capa custom: `__init__` (config), `build` (pesos), `call` (forward).
- `Model` subclass con `train_step(self, data)` custom.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Loss | Número derivable que el entrenamiento minimiza. |
| Métrica | Número que mirás vos para juzgar el modelo. |
| Stateful | Que acumula información entre batches. |
| Capa | Pieza con pesos opcionales y una función `call`. |
| `train_step` | Lo que `fit` hace con cada batch. |

**Recorrido de la lección:** el problema → focal loss → métricas con estado → capas → `train_step` → diagnóstico → práctica.

### 1. El problema

Los componentes incluidos cubren los casos comunes. Con clases desbalanceadas puede que quieras prestar más atención a los ejemplos difíciles, medir F1 sobre toda la epoch o escribir una operación propia.

Pensá en una cocina: Keras trae la receta y los electrodomésticos. Personalizar es cambiar un ingrediente (loss), el modo de probar el plato (métrica), una herramienta (capa) o el orden de los pasos (`train_step`).

Los bloques ejecutables usan NumPy para mostrar la matemática; la sintaxis de Keras va como texto porque no está instalado.

### 2. Focal loss a mano

Llamá `p_t` a la probabilidad que el modelo dio a la clase correcta. La cross-entropy es `-log(p_t)`; focal agrega el factor `(1 - p_t)^γ`.

Con `γ = 2` (sin `α`):

- Ejemplo fácil, `p_t = 0.9`: factor `0.01`; la loss baja de `0.105` a `0.00105`.
- Ejemplo difícil, `p_t = 0.1`: factor `0.81`; baja de `2.303` a `1.865`.

El fácil pierde cien veces su peso; el difícil, casi nada. `α` es aparte: pondera clases. En la versión binaria del paper se usa `α` para los positivos y `1 - α` para los negativos; un mismo `α` para todos solo cambia la escala.

![Cross-entropy y focal loss según la probabilidad de la clase correcta](img/focal-loss.svg)

```python
import numpy as np

def focal(p_t, gamma=2.0):
    p_t = np.clip(p_t, 1e-7, 1.0)          # evita log(0)
    return -((1 - p_t) ** gamma) * np.log(p_t)

for p in (0.9, 0.5, 0.1):
    print(p, "CE", round(float(-np.log(p)), 5), "focal", round(float(focal(p)), 5))
```

### 3. Por qué una métrica necesita estado

En general, el F1 de una epoch **no** es el promedio de los F1 de cada batch. Hay que acumular conteos y calcular al final.

```python
class F1:
    def __init__(self):
        self.reset_state()

    def reset_state(self):
        self.tp = self.fp = self.fn = 0

    def update_state(self, y, pred):
        self.tp += int(np.sum((y == 1) & (pred == 1)))
        self.fp += int(np.sum((y == 0) & (pred == 1)))
        self.fn += int(np.sum((y == 1) & (pred == 0)))

    def result(self):
        den = 2 * self.tp + self.fp + self.fn
        return 2 * self.tp / den if den else 0.0

lotes = [(np.array([1, 0, 0, 0]), np.array([1, 0, 0, 0])),
         (np.array([1, 1, 1, 0]), np.array([0, 0, 1, 1]))]
total, por_lote = F1(), []
for y, pred in lotes:
    total.update_state(y, pred)
    uno = F1()
    uno.update_state(y, pred)
    por_lote.append(uno.result())
print("por lote:", [round(v, 3) for v in por_lote])
print("promedio:", round(float(np.mean(por_lote)), 3))
print("acumulado:", round(total.result(), 3))
```

Para F1 **macro** se calcula un F1 por clase y se promedian.

![F1 de cada batch, su promedio y el F1 acumulado correcto](img/f1-acumulado.svg)

### 4. Capas y `train_step`

Una capa separa tres momentos: `__init__` guarda la configuración, `build` crea pesos cuando ya conoce las dimensiones y `call` calcula. La normalización L2 no tiene pesos:

```python
x = np.array([[3.0, 4.0], [0.0, 0.0]])
norma = np.linalg.norm(x, axis=1, keepdims=True)
print(x / np.maximum(norma, 1e-12))       # el vector cero no produce nan
```

En Keras (no ejecutado):

```text
class L2Normalize(keras.layers.Layer):
    def call(self, x):
        return x / keras.ops.maximum(
            keras.ops.norm(x, axis=-1, keepdims=True), 1e-12)

class Densa(keras.layers.Layer):
    def __init__(self, units, **kwargs):
        super().__init__(**kwargs)
        self.units = units
    def build(self, input_shape):
        self.w = self.add_weight(shape=(input_shape[-1], self.units))
    def call(self, x):
        return keras.ops.matmul(x, self.w)
    def get_config(self):
        return {**super().get_config(), "units": self.units}
```

Sobrescribir `train_step` permite cambiar el forward, la loss o el tratamiento de gradientes y conservar `fit` y sus callbacks. La forma de manejar las métricas **cambia entre Keras 2 y 3**, y en Keras 3 el cuerpo depende además del backend: seguí la guía de tu versión.

### 5. Diagnóstico y uso

1. Probá la loss con dos o tres valores calculados a mano.
2. `nan`: buscá `log(0)` o divisiones por cero.
3. Métrica que arrastra valores de épocas anteriores: falta limpiar el estado.
4. Fallo al cargar el modelo: registrá la clase o pasá `custom_objects`, y revisá `get_config`.

**Revisá las formas.** Una loss puede devolver un valor por ejemplo, con shape `(batch,)`, y dejar que Keras los promedie. Si reducís de más dentro de la función, perdés la posibilidad de ponderar ejemplos individualmente. En una capa, probá además un batch de tamaño distinto al usado al crearla: los pesos deben depender de la cantidad de columnas, no de filas.

Usá lo incluido siempre que exista: ya está probado. Personalizá de lo menor a lo mayor: función, clase, `train_step`, loop completo.

**Puente:** estas funciones se ejecutan muchas veces. La **clase 120** muestra cómo TensorFlow las convierte en grafos.

### Practicá antes de los ejercicios

1. Con `γ = 0`, ¿qué es focal loss (sin `α`)?
2. Con `p_t = 0.5` y `γ = 2`, ¿cuál es el factor?
3. Si `TP = 3`, `FP = 1`, `FN = 2`, ¿cuánto vale F1?
4. ¿Dónde se crean los pesos que dependen del tamaño de entrada?

**Respuestas**

1. La cross-entropy.
2. `0.25`.
3. `6 / (6 + 1 + 2) = 0.667`.
4. En `build`, con `add_weight`.

### Ideas para llevarte

- La loss guía; la métrica informa.
- Focal reduce el peso de lo que ya es fácil.
- F1 se acumula con conteos.
- `build` crea, `call` calcula, `get_config` permite reconstruir.
- Verificá cada pieza con un caso pequeño.

## 📖 Definiciones y características

- **Loss**: función que devuelve un escalar (o vector por sample) que minimizamos.
- **Métrica stateful**: acumula a lo largo del epoch (necesario para F1, precision, recall, AUC).
- **`build(input_shape)`**: hook donde Keras te dice las dims; ahí declarás pesos con `self.add_weight`.
- **`get_config()`**: serialización — necesario si querés `model.save()`.
- **`train_step`**: lo que Keras llama por cada batch durante `fit`. Default es: forward, compute loss, backward, optimizer step.

## 📂 Dataset / recursos

- Fashion-MNIST o cualquier dataset previo.
- Librerías: `tensorflow`, `keras`.

## 🧪 Ejercicios

1. **Loss custom**: implementar **Focal Loss** `FL(p_t) = -α(1-p_t)^γ log(p_t)` (Lin et al. 2017, útil para imbalance). Aplicar a Fashion-MNIST y comparar contra cross-entropy.
2. **Métrica F1 macro**: heredar `keras.metrics.Metric`, mantener confusion matrix acumulada por época, calcular F1 macro en `result()`.
3. **Capa custom**: `class L2Normalize(Layer)` que normaliza cada vector a norma 1. Probarla en un modelo.
4. **Modelo con train_step custom**: subclass que en cada batch aplica gradient clipping manual + logging extra.
5. **get_config**: agregar a una capa custom; verificar que `model.save()` y `load_model(custom_objects=...)` funciona.

## 📝 Homework verificable

Sobre un dataset desbalanceado (simular o usar uno con clase minoritaria al 5 %):

1. Entrenar con cross-entropy estándar; reportar F1 macro.
2. Entrenar con Focal Loss custom (γ=2.0, α=0.25); reportar F1.
3. Implementar una métrica F1 macro custom y usarla durante el training.

**Criterio de aceptación**: reportar la diferencia de F1 macro entre Focal Loss y cross-entropy (la mejora no está garantizada).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Loss custom devuelve shape incorrecto | Debe ser `(batch,)` o escalar. **Fix**: revisar reductions. |
| Métrica custom arrastra valores de épocas anteriores | Olvidaste `reset_state` entre épocas. Keras lo llama automáticamente; tu `reset_state` debe limpiar los estados internos. |
| `model.save()` falla con capa custom | Falta `get_config`. **Fix**: implementarlo y `cls.from_config(config)`. |
| Pesos creados en `__init__` en vez de `build` | Funciona pero pierde la flexibilidad de shape dinámica. **Fix**: usar `build`. |
| Override `train_step` y se pierde el logging de métricas Keras | Hay que actualizar las métricas (en Keras 2, `self.compiled_metrics.update_state(y, y_pred)`; en Keras 3, recorrer `self.metrics`) y devolver `{m.name: m.result() for m in self.metrics}`. |

## ❓ Preguntas frecuentes

**❓ ¿Custom loss o `tf.keras.losses.Loss` subclass?**

Función para casos simples; subclass cuando tenés estado o configs complejas.

**❓ ¿Métrica función vs subclass?**

Función para batch-wise (accuracy). Subclass para cualquier cosa que necesite acumular (precision, recall, F1, AUC).

**❓ ¿`call` o `__call__` en capa custom?**

Definí `call`; Keras envuelve para llamar a través de `__call__` agregando training/masking.

**❓ ¿Custom training loop o subclass con `train_step`?**

Subclass `train_step` cuando podés (preserva `fit`, callbacks, etc.). Custom loop completo solo si necesitás control de flujo realmente complejo (clase 121).

**❓ ¿Por qué `add_weight` y no `tf.Variable`?**

`add_weight` registra automáticamente la variable como peso entrenable del modelo, gestiona dtype, initializer, regularizer y nombre.

## 🔗 Referencias

- Géron, **cap. 12** — *Custom Loss Functions, Metrics, Layers and Models*.
- Lin et al. (2017), *Focal Loss for Dense Object Detection*, ICCV.
- [Keras — Making new layers and models](https://keras.io/guides/making_new_layers_and_models_via_subclassing/).
- [Keras — Customize what happens in `fit()`](https://keras.io/guides/customizing_what_happens_in_fit/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-119-losses-metricas-capas-modelos-custom-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-119-losses-metricas-capas-modelos-custom-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 120 — Funciones y grafos (autograph)](../120-funciones-y-grafos-autograph/README.md)
