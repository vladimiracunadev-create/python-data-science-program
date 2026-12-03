# Clase 104 — Callbacks, TensorBoard, guardar/restaurar modelos

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 10** § *Using Callbacks* y § *Using TensorBoard for Visualization*. ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Inyectar lógica al loop de entrenamiento sin modificarlo, mediante **callbacks** (EarlyStopping, ModelCheckpoint, ReduceLROnPlateau, custom). Visualizar el progreso del training en **TensorBoard** (loss, métricas, histogramas de pesos, embeddings). Saber **guardar y restaurar** correctamente — arquitectura + pesos + estado del optimizador.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Aplicar los 4 callbacks más usados: `EarlyStopping`, `ModelCheckpoint`, `ReduceLROnPlateau`, `TensorBoard`.
- Configurar TensorBoard: `keras.callbacks.TensorBoard(log_dir='./logs')` y abrirlo con `tensorboard --logdir=./logs`.
- Escribir un callback custom heredando de `keras.callbacks.Callback` con hooks como `on_epoch_end`.
- Distinguir guardado completo (`model.save('m.keras')`) vs solo pesos (`model.save_weights('w.weights.h5')`).
- Restaurar y continuar entrenamiento desde checkpoint sin pérdida.

## 🗺️ Temas

- Callbacks: hooks (`on_train_begin`, `on_epoch_end`, `on_batch_end`, ...).
- `EarlyStopping(monitor='val_loss', patience=10, restore_best_weights=True)`.
- `ModelCheckpoint(filepath, save_best_only=True, monitor='val_accuracy', mode='max')`.
- `ReduceLROnPlateau(factor=0.5, patience=5)` — bajar LR cuando se estanca.
- TensorBoard: scalars, histograms, distributions, images, projector (embeddings).
- Custom callbacks: `class MyCallback(keras.callbacks.Callback): def on_epoch_end(self, epoch, logs): ...`.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Hook | Un momento del entrenamiento donde se ejecuta tu código. |
| Callback | Objeto con métodos para esos momentos. |
| Patience | Épocas sin mejora que se toleran antes de actuar. |
| Checkpoint | Una copia guardada del estado. |
| Estado del optimizador | La memoria acumulada, por ejemplo los momentos de Adam. |

**Recorrido de la lección:** el problema → los hooks → early stopping a mano → reducir el learning rate → guardar y restaurar → práctica.

### 1. El problema y la intuición

Un entrenamiento largo no se puede vigilar época por época, y si se corta la máquina se pierde todo. Los callbacks son un **copiloto**: no manejan, pero miran el tablero después de cada tramo y actúan.

### 2. Early stopping y checkpoint, a mano

Pérdida de validación por época, con `patience = 3`:

| Época | `val_loss` | ¿Mejoró? | Espera |
|---|---|---|---|
| 1 | 0.90 | sí (guardar) | 0 |
| 2 | 0.70 | sí (guardar) | 0 |
| 3 | 0.60 | sí (guardar) | 0 |
| 4 | 0.62 | no | 1 |
| 5 | 0.55 | sí (guardar) | 0 |
| 6 | 0.58 | no | 1 |
| 7 | 0.57 | no | 2 |
| 8 | 0.59 | no | 3: parar |

Se entrenaron 8 épocas, pero el mejor modelo es el de la **época 5**. Sin restaurar los pesos, te quedarías con el de la 8. La época 4 muestra por qué conviene tener paciencia: una subida aislada no significa que el aprendizaje terminó.

![Curva de pérdida de validación con la mejor época y la época en que se detiene el entrenamiento](img/early-stopping.svg)

```python
val = [0.90, 0.70, 0.60, 0.62, 0.55, 0.58, 0.57, 0.59, 0.50]

def early_stopping(curva, patience):
    mejor, mejor_epoca, espera = float("inf"), 0, 0
    for epoca, perdida in enumerate(curva, 1):
        if perdida < mejor:
            mejor, mejor_epoca, espera = perdida, epoca, 0   # aquí iría el checkpoint
        else:
            espera += 1
            if espera >= patience:
                return epoca, mejor_epoca
    return len(curva), mejor_epoca

print(early_stopping(val, 3))      # (8, 5): nunca ve el 0.50
print(early_stopping(val, 4))      # (9, 9): con más paciencia, sí
```

El criterio es una apuesta: más paciencia cuesta cómputo y puede descubrir mejoras tardías.

### 3. Reducir el learning rate en la meseta

La misma idea de espera sirve para achicar el paso en lugar de detenerse.

```python
lr, mejor, espera, historial = 0.01, float("inf"), 0, []
for perdida in [1.0, 0.8, 0.8, 0.81, 0.7, 0.7, 0.7, 0.7]:
    if perdida < mejor:
        mejor, espera = perdida, 0
    else:
        espera += 1
        if espera >= 2:
            lr, espera = lr * 0.5, 0
    historial.append(lr)
print(historial)
```

![Learning rate a la mitad cada vez que la pérdida pasa dos épocas sin mejorar](img/reducir-lr.svg)

Si combinás ambos, la `patience` de reducir el learning rate debe ser **menor** que la de early stopping; si no, el entrenamiento termina antes de probar el paso más chico.

### 4. Guardar todo lo necesario para continuar

Los pesos solos alcanzan para predecir. Para **seguir entrenando** igual que antes también hace falta el estado del optimizador. Se ve con descenso con momentum:

```python
import numpy as np

def entrenar(w, v, pasos):
    for _ in range(pasos):
        v = 0.9 * v - 0.1 * 2 * (w - 3)      # velocidad: estado del optimizador
        w = w + v
    return w, v

seguido, _ = entrenar(0.0, 0.0, 10)
w5, v5 = entrenar(0.0, 0.0, 5)               # aquí se "guarda" w5 y v5
con_estado, _ = entrenar(w5, v5, 5)
sin_estado, _ = entrenar(w5, 0.0, 5)
print(np.isclose(seguido, con_estado), np.isclose(seguido, sin_estado))
```

La salida es `True False`: sin la velocidad, la trayectoria es otra.

### 5. El código Keras

No se ejecuta acá:

```text
callbacks = [
    keras.callbacks.EarlyStopping(patience=10, restore_best_weights=True),
    keras.callbacks.ModelCheckpoint("best.keras", save_best_only=True),
    keras.callbacks.ReduceLROnPlateau(factor=0.5, patience=3),
    keras.callbacks.TensorBoard(log_dir="logs/run1"),
]
model.fit(X_train, y_train, validation_data=(X_val, y_val),
          epochs=100, callbacks=callbacks)

class Brecha(keras.callbacks.Callback):
    def on_epoch_end(self, epoch, logs=None):
        print(epoch, logs["val_loss"] / logs["loss"])

model.save("m.keras")                    # modelo compilado: incluye el optimizador
model.save_weights("w.weights.h5")       # solo pesos
```

Después se abre el tablero con `tensorboard --logdir=logs`. Usá un subdirectorio por corrida para poder compararlas.

### 6. Diagnóstico, límites y qué sigue

- **Para demasiado pronto:** subí `patience` o revisá si la validación es muy chica y ruidosa.
- **El archivo guardado no es el mejor:** revisá `save_best_only`, `monitor` y `mode`.
- **TensorBoard vacío:** confirmá que apunta a la carpeta donde se escribió.
- **No monitorees la pérdida de entrenamiento** para parar por sobreajuste: puede seguir bajando mientras la validación empeora.

En la **clase 105** vas a automatizar la elección de hiperparámetros.

### Practicá antes de los ejercicios

1. Con `val = [5, 4, 4.5, 4.6]` y `patience = 2`, ¿dónde para y cuál es la mejor época?
2. Si monitoreás accuracy, ¿qué `mode` corresponde?
3. ¿Qué perdés al continuar solo con los pesos?
4. ¿Para qué sirve un `log_dir` distinto por corrida?

**Respuestas**

1. Para en la 4; la mejor es la 2.
2. `max`.
3. La memoria del optimizador: la trayectoria puede cambiar.
4. Para que las curvas no se mezclen y se puedan comparar.

### Ideas para llevarte

- Un callback es código que corre en momentos fijos del entrenamiento.
- La última época no tiene por qué ser la mejor.
- `patience` cambia cómputo por tolerancia al ruido.
- Continuar un entrenamiento requiere pesos y estado del optimizador.

## 📖 Definiciones y características

- **Callback**: objeto con métodos hook que Keras invoca en momentos específicos del training. Permite logging, early stopping, LR scheduling, etc.
- **EarlyStopping**: monitorea una métrica y corta cuando deja de mejorar. `restore_best_weights=True` revierte a los mejores pesos vistos.
- **ModelCheckpoint**: guarda el modelo (o solo pesos) cuando una métrica mejora.
- **ReduceLROnPlateau**: reduce el LR multiplicándolo por `factor` cuando la métrica se estanca por `patience` épocas.
- **TensorBoard**: la herramienta de visualización oficial de TF. Sirve via `tensorboard --logdir=...`.
- **`logs` dict**: contiene `loss`, `val_loss`, métricas, etc. Disponible en hooks `on_epoch_end`.

## 📂 Dataset / recursos

- Fashion-MNIST o cualquier modelo entrenable de clases anteriores.
- Librerías: `tensorflow`, `keras`, `tensorboard` (incluido).

## 🧪 Ejercicios

1. **EarlyStopping + Checkpoint**: entrenar Fashion-MNIST con ambos callbacks. Verificar que cortó cuando `val_loss` se estancó y que `'best.keras'` contiene los mejores pesos.
2. **TensorBoard**: agregar `TensorBoard(log_dir=f'./logs/run-{time}')`, entrenar 10 épocas. Lanzar `tensorboard --logdir=./logs` y revisar scalars + histograms.
3. **ReduceLROnPlateau**: configurar `factor=0.5, patience=3, min_lr=1e-6`. Graficar el LR a lo largo de las épocas (usar el logs del callback).
4. **Custom callback**: escribir uno que loggee a un CSV el `(epoch, loss, val_loss, lr_actual)` para análisis offline.
5. **Restaurar y continuar**: entrenar 10 épocas, guardar, recargar y continuar 5 épocas más. Verificar que el optimizer state (momentum de Adam) se preservó.

## 📝 Homework verificable

Entrenamiento "production-ready" sobre Fashion-MNIST:

1. MLP `[300, 100]`.
2. Callbacks: `EarlyStopping(patience=10)`, `ModelCheckpoint('best.keras', save_best_only=True)`, `ReduceLROnPlateau(patience=3)`, `TensorBoard('./logs/')`.
3. Entrenar `epochs=100` (sabiendo que EarlyStopping cortará antes).
4. Recargar `best.keras` y evaluar en test.
5. Capturar un screenshot del TensorBoard mostrando `loss` y `val_loss` a lo largo del training.

**Criterio de aceptación**: el modelo final restaurado debe ser el del epoch con menor `val_loss`; accuracy en test ≥ 0.87.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `EarlyStopping` corta en la primera época sin mejora | Default es `patience=0`. **Fix**: `patience=5-10` razonable. |
| `ModelCheckpoint` guarda en cada época con `save_best_only=False` | Sobrescribe el archivo aunque el modelo empeore; si el nombre incluye la época, acumula archivos. **Fix**: `save_best_only=True`. |
| `load_weights('w.weights.h5')` falla o avisa que el modelo no está construido | Hay que reconstruir la arquitectura **antes** de cargar pesos. **Fix**: guardar el modelo completo con `.keras`, o reconstruir + `load_weights`. |
| TensorBoard no muestra nada en `localhost:6006` | El `log_dir` está mal o aún no se escribió nada. **Fix**: verificar que `logs/...` tiene archivos `events.out.tfevents.*`. |
| `ReduceLROnPlateau` y `LearningRateScheduler` juntos | Conflicto, ambos cambian el LR. **Fix**: elegí uno (RLOP para reactivo, scheduler para proactivo). |

## ❓ Preguntas frecuentes

**❓ ¿`save_best_only=True` con qué métrica?**

`monitor='val_loss'` por default (modo `min`). Si monitoreás accuracy, agregá `mode='max'`.

**❓ ¿Puedo usar varios `ModelCheckpoint`?**

Sí. Útil para guardar el mejor por val_loss y el mejor por val_accuracy en dos archivos.

**❓ ¿TensorBoard funciona en Colab?**

Sí: `%load_ext tensorboard` + `%tensorboard --logdir=./logs`. Funciona inline.

**❓ ¿Custom callback necesita herencia explícita?**

Sí: `class MyCB(keras.callbacks.Callback)`. La base provee `self.model` y manejo de `logs`.

**❓ ¿Format `.keras` vs `.h5`?**

`.keras` (Keras 3+) es zip transparente, futuro-proof. `.h5` aún funciona pero deprecado para nuevos proyectos.

## 🔗 Referencias

- Géron, **cap. 10** — *Using Callbacks* y *Using TensorBoard*.
- [Keras callbacks](https://keras.io/api/callbacks/).
- [TensorBoard quickstart](https://www.tensorflow.org/tensorboard/get_started).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-104-callbacks-tensorboard-guardar-restaurar-modelos-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-104-callbacks-tensorboard-guardar-restaurar-modelos-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 105 — Keras Tuner (+ Optuna, Ray Tune)](../105-keras-tuner/README.md)
