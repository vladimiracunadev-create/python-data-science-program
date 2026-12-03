# Clase 121 — Custom training loops (+ PyTorch & PyTorch Lightning)

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 12** § *Custom Training Loops* + docs PyTorch, Lightning. ⏱️ Duración estimada: **85 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Escribir un **training loop manual** en TF con `GradientTape` — control absoluto sobre cada paso (útil para GANs, RL, multi-step optimizers, debugging). Conocer el equivalente en **PyTorch** (el framework dominante de la industria en 2026) y cómo **PyTorch Lightning** abstrae los boilerplate del loop, devolviendo la productividad de Keras con la flexibilidad de PyTorch.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Escribir un training loop TF con `for batch in dataset: with GradientTape() as tape: ...; grads = tape.gradient(loss, vars); optimizer.apply_gradients(...)`.
- Hacer el equivalente en **PyTorch**: `optimizer.zero_grad(); loss.backward(); optimizer.step()`.
- Usar **PyTorch Lightning** para el mismo problema con boilerplate mínimo (`LightningModule.training_step`).
- Reconocer cuándo el loop manual es necesario (modelo con dos optimizadores, schedule custom step-wise, RL).
- Comparar productividad y flexibilidad de los 3 frameworks.

## 🗺️ Temas

- Loop básico TF: epochs → batches → tape → grads → apply.
- `tape.watch(...)` para watch tensors que no son `tf.Variable`.
- Métricas y logging manual.
- Equivalente PyTorch.
- Lightning como capa de abstracción.
- **Complemento moderno**: PyTorch + Lightning en paralelo a TF/Keras.

## 📌 Versión profundizada — 2026

El tema moderno que antes vivía como complemento dentro de esta clase ahora tiene su(s) clase(s) propia(s) con patrón completo, ejercicios y homework:

- 👉 [Clase 122 — PyTorch fundamentos: tensores, autograd, nn.Module](../122-pytorch-fundamentos-tensores-autograd/README.md)
- 👉 [Clase 123 — PyTorch Lightning: Trainer + distributed](../123-pytorch-lightning-trainer-distribuido/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Forward | Calcular la predicción y la pérdida con los parámetros actuales. |
| Backward | Calcular cuánto influye cada parámetro en esa pérdida (el gradiente). |
| Optimizer step | Usar el gradiente para modificar los parámetros. |
| Batch | El grupo de filas que se usa en una actualización. |
| Epoch | Una pasada completa por los datos de entrenamiento. |
| Modo entrenamiento | Estado en el que capas como Dropout o BatchNorm se comportan distinto que al predecir. |

**Recorrido de la lección:** el problema → un loop a mano → los gradientes que se acumulan → el loop completo → su traducción a TensorFlow, PyTorch y Lightning → diagnóstico.

### 1. El problema que resuelve

`model.fit` hace por vos el ciclo entero: arma lotes, calcula la pérdida, deriva, actualiza y registra métricas. Eso alcanza casi siempre. Deja de alcanzar cuando el ciclo tiene una forma distinta: dos redes que se entrenan por turnos (GAN), dos optimizadores con learning rates distintos, o una regla que depende de lo que pasó en el paso anterior. Ahí escribís el ciclo vos.

**Analogía:** `fit` es una cafetera automática; el loop manual es preparar el café a mano. El resultado puede ser el mismo, pero a mano elegís cada paso, y también podés olvidarte de uno.

### 2. El mecanismo con números

Datos: `x = [1, 2]`, `y = [3, 6]`. Modelo `ŷ = w·x`, pérdida MSE, `w = 0`, `η = 0.1`.

1. **Forward:** `ŷ = [0, 0]`, pérdida `(9 + 36) / 2 = 22.5`.
2. **Backward:** `dL/dw = 2·promedio(x·(ŷ − y)) = 2·promedio(−3, −12) = −15`.
3. **Step:** `w = 0 − 0.1·(−15) = 1.5`.

En la segunda vuelta la pérdida es `5.625`, el gradiente `−7.5` y `w` pasa a `2.25`. La respuesta correcta es `3`.

![Ciclo de un paso de entrenamiento: forward, pérdida, backward y actualización](img/ciclo-paso.svg)

### 3. El gradiente que se acumula

PyTorch **suma** cada gradiente nuevo sobre el que ya estaba guardado. Si no lo borrás, el segundo paso no usa `−7.5` sino `−15 + (−7.5) = −22.5`, y `w` salta a `3.75`, pasando de largo el óptimo.

```python
import numpy as np

x = np.array([1.0, 2.0])
y = np.array([3.0, 6.0])

def entrenar(pasos, borrar):
    w, acumulado, historia = 0.0, 0.0, [0.0]
    for _ in range(pasos):
        error = w * x - y                       # forward
        grad = 2 * np.mean(x * error)           # backward
        acumulado = grad if borrar else acumulado + grad
        w -= 0.1 * acumulado                    # step
        historia.append(round(float(w), 3))
    return historia

print("borrando  :", entrenar(6, True))
print("sin borrar:", entrenar(6, False))
```

Con borrado, `w` se acerca a 3: `1.5, 2.25, 2.625, …`. Sin borrado sube a `5.625` y después retrocede: oscila alrededor de la respuesta.

![Trayectoria del peso con y sin borrar los gradientes en cada paso](img/acumulacion.svg)

La acumulación también es útil **a propósito**: si el lote que querés no entra en memoria, lo partís, sumás los gradientes de cada parte (promediando) y recién entonces actualizás.

### 4. El loop completo

Un loop real agrega tres cosas: mezclar en cada epoch, recorrer lotes y medir en datos que no se usan para actualizar.

```python
rng = np.random.default_rng(0)
X = rng.normal(size=(500, 3))
t = X @ np.array([2.0, -1.0, 0.5]) + rng.normal(0, 0.1, 500)
X_tr, t_tr, X_va, t_va = X[:400], t[:400], X[400:], t[400:]

w = np.zeros(3)
for epoch in range(5):
    orden = rng.permutation(len(t_tr))          # mezclar en cada epoch
    suma = 0.0
    for i in range(0, len(t_tr), 32):
        idx = orden[i:i + 32]
        error = X_tr[idx] @ w - t_tr[idx]
        suma += float(np.sum(error ** 2))       # suma, no promedio de promedios
        w -= 0.1 * (2 / len(idx)) * X_tr[idx].T @ error
    val = float(np.mean((X_va @ w - t_va) ** 2))  # validación: sin actualizar
    print(epoch, round(suma / len(t_tr), 4), round(val, 4))
print(w.round(2))
```

Se acumula la **suma** de errores y se divide al final porque el último lote es más chico (400 filas dan 12 lotes de 32 y uno de 16). Promediar promedios le daría a ese lote más peso del que le corresponde.

### 5. La misma idea en cada framework

Estos fragmentos son esquemas: no se ejecutan aquí porque requieren las librerías.

```text
# TensorFlow
with tf.GradientTape() as tape:
    pred = model(x_batch, training=True)
    loss = loss_fn(y_batch, pred)
    if model.losses:                      # regularización de las capas
        loss += tf.add_n(model.losses)
grads = tape.gradient(loss, model.trainable_variables)
optimizer.apply_gradients(zip(grads, model.trainable_variables))

# PyTorch
model.train()
optimizer.zero_grad()
loss = loss_fn(model(x_batch), y_batch)
loss.backward()
optimizer.step()

# Lightning
def training_step(self, batch, batch_idx):
    x, y = batch
    loss = self.loss_fn(self(x), y)
    self.log("train_loss", loss)
    return loss
```

En TensorFlow la cinta registra el forward y los gradientes se piden de una vez. En PyTorch se guardan en cada parámetro (`.grad`). Lightning se queda con el bucle y te deja escribir el paso.

Ojo con `model.losses`: `fit` suma las penalizaciones de regularización solo; en tu loop tenés que sumarlas vos.

### 6. Diagnóstico y cuándo usarlo

- **La pérdida no cambia:** verificá que realmente se llame al step y que los gradientes no sean `None` ni cero.
- **La pérdida oscila o crece sin motivo:** revisá el borrado de gradientes y el learning rate.
- **La validación varía entre dos evaluaciones del mismo modelo:** confirmá que Dropout y BatchNorm estén en modo inferencia.
- **Todo parece bien pero no aprende:** intentá sobreajustar un solo lote. Si la pérdida no baja mucho, sospechá del loop o del modelo.

Usá `fit` o Lightning mientras el ciclo sea estándar; escribí el loop cuando necesites cambiar su forma. En la **clase 122** vas a ver de dónde salen los gradientes en PyTorch: tensores y autograd.

### Practicá antes de los ejercicios

1. En el ejemplo, ¿cuánto vale `w` tras el tercer paso borrando gradientes?
2. Con 1.000 filas y `batch_size = 64`, ¿cuántas actualizaciones hay por epoch y de qué tamaño es el último lote?
3. ¿En qué se diferencia el paso de validación del de entrenamiento?
4. Querés un lote efectivo de 128 y solo entran 32. ¿Qué hacés?

**Respuestas**

1. `2.625`: el gradiente es `−3.75` y `2.25 + 0.375 = 2.625`.
2. 16 actualizaciones; el último lote tiene `1000 − 15·64 = 40` filas.
3. En validación no se actualiza nada y las capas van en modo inferencia.
4. Acumulás 4 lotes de 32, dividiendo cada pérdida por 4, y hacés un solo step y un solo borrado.

### Ideas para llevarte

- Todo loop es forward, pérdida, backward y step.
- En PyTorch los gradientes se suman: borrarlos es parte del paso.
- Entrenamiento y validación usan modos distintos.
- Sobreajustar un lote es una prueba barata del loop.
- Escribí el loop a mano cuando necesites su control.

## 📖 Definiciones y características

- **`GradientTape`**: contexto TF que registra operaciones para autodiff.
- **`tape.watch(t)`**: forzar a tape a registrar un tensor no-Variable.
- **`tape.gradient(loss, vars)`**: calcular gradientes.
- **`optimizer.apply_gradients(zip(grads, vars))`**: aplicar la update.
- **PyTorch `.backward()`**: aplica autodiff sobre el grafo dinámico construido en el forward.
- **`requires_grad`**: flag PyTorch que indica si un tensor necesita gradientes.

## 📂 Dataset / recursos

- Fashion-MNIST o MNIST.
- Librerías: `tensorflow`, `torch`, `lightning` (`pip install lightning`).

## 🧪 Ejercicios

1. **TF loop manual**: entrenar un MLP en Fashion-MNIST con `GradientTape`. Implementar logging de loss y métrica manual.
2. **PyTorch equivalente**: reimplementar el mismo loop en PyTorch.
3. **Lightning**: mismo problema con LightningModule.
4. **Speedup con jit**: `tf.function` en TF; `torch.compile` en PyTorch. Medir.
5. **Multi-optimizer**: con TF, escribir un loop que aplica un optimizer para las capas frozen-ish (LR bajo) y otro para las nuevas (LR alto). Esto en `model.fit` requiere mucho boilerplate.

## 📝 Homework verificable

Implementar el **mismo problema** (Fashion-MNIST, MLP `[256, 128]`) en los **3 frameworks**:

1. TF con custom training loop.
2. PyTorch puro.
3. PyTorch Lightning.

Reportar para cada uno: # líneas de código, tiempo de training, accuracy.

**Criterio de aceptación**: las 3 versiones llegan a accuracy similar (±0.5 pp). Lightning ≈ Keras en LOC; PyTorch puro tiene más boilerplate; TF custom loop también.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Loss no baja en TF custom loop | Olvidaste `tape.gradient(loss, model.trainable_variables)` y aplicar. **Fix**: revisar el step manual. |
| En PyTorch, gradientes acumulados batch a batch dan resultados raros | Olvidaste `optimizer.zero_grad()` al inicio del batch. |
| `RuntimeError: cudnn error` en PyTorch | Versión de PyTorch incompatible con CUDA instalada. **Fix**: `torch.__version__`, `torch.version.cuda` y ajustar versiones. |
| Lightning espera `LightningDataModule` cuando pasaste un DataLoader | Lightning acepta ambos; verificar firma de `trainer.fit`. |
| `BatchNorm` no se actualiza en TF custom loop | Hay que pasar `training=True` explícitamente: `logits = model(x, training=True)`. |

## ❓ Preguntas frecuentes

**❓ ¿TF o PyTorch para empezar?**

Keras (TF) es más amigable para empezar. **PyTorch** es más demandado en producción 2026. Saber ambos es el estándar profesional.

**❓ ¿Lightning vs Keras de cuál sale mejor?**

Lightning te abre el ecosistema PyTorch (Hugging Face). Keras 3 ahora soporta backends multi (TF, JAX, PyTorch) — la diferencia disminuye.

**❓ ¿`zero_grad()` por qué existe en PyTorch?**

Para permitir **gradient accumulation** (varios `.backward()` sin step para batches grandes virtuales). Si no necesitás eso, llamá `zero_grad()` al inicio del batch siempre.

**❓ ¿Distributed training más fácil en cuál?**

Lightning, por mucho. `trainer = L.Trainer(strategy='ddp', devices=4)` y ya. En TF necesitás `tf.distribute.MirroredStrategy` con `strategy.scope():`. PyTorch puro requiere `torch.distributed.init_process_group` manual.

**❓ ¿Hugging Face usa PyTorch o TF?**

Casi todo PyTorch desde 2022. Muchos modelos modernos se publican primero, o principalmente, en PyTorch.

## 🔗 Referencias

- Géron, **cap. 12** — *Custom Training Loops*.
- [PyTorch tutorials](https://pytorch.org/tutorials/).
- [PyTorch Lightning docs](https://lightning.ai/docs/pytorch/2.5.6/).
- Falcon et al. (2019), *PyTorch Lightning*.
- [Hugging Face — Trainer (built on Lightning concepts)](https://huggingface.co/docs/transformers/v5.15.1/en/trainer).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-121-custom-training-loops-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-121-custom-training-loops-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 122 — PyTorch fundamentos: tensores, autograd, nn.Module](../122-pytorch-fundamentos-tensores-autograd/README.md)
