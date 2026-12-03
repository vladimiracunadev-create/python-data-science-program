# Clase 123 — PyTorch Lightning: Trainer, callbacks, distributed

> Parte: **2 — Deep Learning** · Fuente: [Lightning docs](https://lightning.ai/docs/pytorch/2.5.6/). ⏱️ Duración estimada: **80 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Aprender **PyTorch Lightning** — la capa de abstracción que convierte PyTorch puro (mucho boilerplate) en algo tan productivo como Keras pero conservando flexibilidad. Cubrir `LightningModule`, `Trainer`, callbacks, logging (W&B/TensorBoard), distributed training con un solo kwarg, mixed precision automática.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Subclassear `LightningModule` con `training_step`, `validation_step`, `configure_optimizers`.
- Usar `Trainer(max_epochs, accelerator='auto', devices='auto', precision='bf16-mixed', logger=...)`.
- Aplicar callbacks: `EarlyStopping`, `ModelCheckpoint`, `LearningRateMonitor`.
- Activar distributed con `strategy='ddp'` o `'fsdp'` para multi-GPU sin reescribir nada.
- Loggear a W&B / TensorBoard / MLflow vía 1 línea.

## 🗺️ Temas

- `LightningModule` vs `nn.Module` puro.
- Trainer args: max_epochs, devices, precision, strategy, accumulate_grad_batches.
- Callbacks integrados.
- `LightningDataModule` para data pipelines.
- Distributed training: ddp, fsdp, deepspeed.
- Logging multi-backend.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Boilerplate | Código repetido que casi no cambia entre proyectos. |
| Hook | Método que la librería llama en un momento fijo del ciclo. |
| Trainer | Objeto que ejecuta el ciclo de entrenamiento. |
| Callback | Pieza que se engancha al ciclo para hacer algo extra (parar, guardar). |
| Checkpoint | Copia guardada del estado para retomar o quedarse con la mejor versión. |
| DDP | Entrenamiento distribuido con una copia del modelo por dispositivo. |

**Recorrido de la lección:** el problema → quién llama a quién → un Trainer en miniatura → early stopping → varias GPUs → diagnóstico.

### 1. El problema que resuelve

Cada proyecto de PyTorch repite lo mismo: mover datos al dispositivo, alternar modos, borrar gradientes, validar, guardar, registrar. Es fácil copiarlo con un error. Lightning separa **qué se aprende** (tu `LightningModule`) de **cómo se ejecuta** (el `Trainer`).

**Analogía:** vos escribís la receta; el Trainer es la cocina que sabe prender el horno, controlar el tiempo y repetir la receta en varios hornos.

### 2. Quién llama a quién

![El Trainer llama a los hooks del LightningModule y a los callbacks](img/trainer-hooks.svg)

Vos definís `training_step`, `validation_step` y `configure_optimizers`. El Trainer decide cuándo llamarlos y, en el modo automático, se ocupa del backward y del step.

```text
class Modelo(L.LightningModule):
    def training_step(self, batch, batch_idx):
        x, y = batch
        loss = F.cross_entropy(self.net(x), y)
        self.log("train_loss", loss)
        return loss

    def validation_step(self, batch, batch_idx):
        x, y = batch
        self.log("val_loss", F.cross_entropy(self.net(x), y))

    def configure_optimizers(self):
        return torch.optim.Adam(self.parameters(), lr=1e-3)

trainer = L.Trainer(max_epochs=50, accelerator="auto",
                    callbacks=[EarlyStopping(monitor="val_loss", patience=5),
                               ModelCheckpoint(monitor="val_loss", save_top_k=1)])
trainer.fit(Modelo(), train_loader, val_loader)
```

El esquema omite imports y el `__init__`, y no se ejecuta aquí.

### 3. Un Trainer en miniatura

Para ver que no hay magia, este es el corazón de la idea con NumPy: el modelo expone pasos y el entrenador maneja el bucle, la paciencia y el mejor estado.

```python
import numpy as np

class Modelo:
    def __init__(self, n):
        self.w = np.zeros(n)

    def training_step(self, X, y):               # devuelve el gradiente
        return 2 / len(y) * X.T @ (X @ self.w - y)

    def validation_step(self, X, y):             # devuelve la métrica
        return float(np.mean((X @ self.w - y) ** 2))

def fit(modelo, train, val, max_epochs=200, patience=5, lr=0.05):
    mejor, mejor_w, mejor_epoch, curva = np.inf, None, 0, []
    for epoch in range(max_epochs):
        modelo.w -= lr * modelo.training_step(*train)
        curva.append(modelo.validation_step(*val))
        if curva[-1] < mejor:                    # "checkpoint" del mejor
            mejor, mejor_w, mejor_epoch = curva[-1], modelo.w.copy(), epoch
        elif epoch - mejor_epoch >= patience:    # "early stopping"
            break
    modelo.w = mejor_w                           # restaurar el mejor
    return curva, mejor_epoch

rng = np.random.default_rng(3)
X = rng.normal(size=(60, 40))                    # muchas columnas, pocas filas
y = X[:, 0] + rng.normal(0, 1.0, 60)
curva, mejor_epoch = fit(Modelo(40), (X[:45], y[:45]), (X[45:], y[45:]))
print(len(curva), mejor_epoch, round(curva[mejor_epoch], 3), round(curva[-1], 3))
```

Con 45 filas y 40 columnas el modelo termina ajustando ruido. La validación mejora, toca un mínimo y empeora; la paciencia corta unas epochs después.

![Curva de validación con la mejor epoch y el punto donde corta la paciencia](img/early-stopping.svg)

En Lightning, `EarlyStopping` detiene pero **no restaura** los pesos: para eso cargás el mejor archivo de `ModelCheckpoint`.

### 4. Varias GPUs: qué hace DDP

Cada dispositivo recibe una parte distinta de los datos, calcula su gradiente, y los gradientes se promedian antes de actualizar. Con `x = [1, 2, 3, 4]`, `y = 2x` y `w = 0`, los gradientes por fila son `−4, −16, −36, −64`. Un dispositivo promedia `−10`, el otro `−50`, y el promedio de ambos es `−30`: el mismo que sobre las cuatro filas.

```python
x = np.array([1.0, 2.0, 3.0, 4.0])
g = 2 * x * (0 * x - 2 * x)
print(g, g[:2].mean(), g[2:].mean(), (g[:2].mean() + g[2:].mean()) / 2, g.mean())
```

Esa igualdad vale con partes del mismo tamaño. Además, `batch_size` en DDP es **por dispositivo**: con 4 GPUs y 64, cada actualización ve 256 filas, así que el learning rate puede necesitar ajuste. BatchNorm calcula sus estadísticas en cada dispositivo salvo que pidas sincronizarlas.

`ddp` replica el modelo completo en cada GPU; `fsdp` lo reparte, para cuando no entra en una.

### 5. Precisión y acumulación

`precision="16-mixed"` o `"bf16-mixed"` hace parte de las cuentas en 16 bits. El efecto en velocidad y memoria depende del hardware y del modelo: medilo. `accumulate_grad_batches=4` junta los gradientes de 4 lotes antes de actualizar.

### 6. Diagnóstico y cuándo usarlo

- **El callback dice que no encuentra `val_loss`:** el nombre en `monitor` tiene que coincidir con el de `self.log`, y tiene que haber datos de validación.
- **Algo falla y no sabés dónde:** probá `Trainer(fast_dev_run=True)`, que recorre muy pocos lotes.
- **En un notebook no arranca DDP:** pasá el código a un script o usá la estrategia pensada para notebooks (`ddp_notebook`), con sus limitaciones.

Lightning conviene cuando vas a repetir experimentos, escalar o compartir código. Para entender un mecanismo, PyTorch puro es más transparente. En la **clase 124** el foco pasa a alimentar el entrenamiento con `tf.data`.

### Practicá antes de los ejercicios

1. Pérdidas de validación `5, 4, 3, 3.5, 3.2, 3.1` y paciencia 3: ¿en qué epoch (desde 0) se corta y cuál es la mejor?
2. Con 8 GPUs y `batch_size = 32`, ¿cuál es el lote efectivo?
3. ¿Qué método devuelve el optimizador?
4. ¿Early stopping deja el modelo en su mejor estado?

**Respuestas**

1. La mejor es la epoch 2; se cumplen 3 epochs sin mejorar en la epoch 5.
2. 256.
3. `configure_optimizers`.
4. No necesariamente: cargá el checkpoint monitoreado.

### Ideas para llevarte

- El módulo describe el aprendizaje; el Trainer ejecuta el ciclo.
- Los callbacks agregan comportamiento sin tocar el modelo.
- Parar y guardar el mejor son dos tareas distintas.
- En DDP el lote efectivo crece con los dispositivos.
- Medí antes de afirmar que algo acelera.

## 📖 Definiciones y características

- **`LightningModule`**: extiende `nn.Module` con hooks (`training_step`, etc.).
- **`Trainer`**: orquesta el entrenamiento. Maneja loops, device, distributed.
- **`self.log(...)`**: registra métrica al logger; se agrega en epoch/batch.
- **`strategy`**: `'auto' | 'ddp' | 'fsdp' | 'deepspeed_stage_2'`.
- **`precision`**: `'32-true' | '16-mixed' | 'bf16-mixed'`.

## 📂 Dataset / recursos

- Fashion-MNIST o cualquier dataset previo.
- Librerías: `lightning`, `torch`, `torchmetrics`.

## 🧪 Ejercicios

1. **LightningModule básico**: convertir el MLP de la clase 122 a Lightning.
2. **Callbacks**: agregar EarlyStopping(patience=5) + ModelCheckpoint(save_top_k=3).
3. **Mixed precision**: `Trainer(precision='bf16-mixed')`. Comparar tiempo.
4. **W&B logging**: `Trainer(logger=WandbLogger(project='test'))`. Ver curvas online.
5. **DDP**: si tenés 2+ GPUs, `strategy='ddp', devices=2`. Verificar speedup.

## 📝 Homework verificable

Re-entrenar el modelo Fashion-MNIST en Lightning + W&B/TensorBoard:

1. `LightningModule` con train/val/test steps.
2. `Trainer` con EarlyStopping, ModelCheckpoint, mixed precision.
3. Logging a TensorBoard.
4. Reportar accuracy + screenshot del dashboard.

**Criterio de aceptación**: accuracy ≥ 0.87; dashboard muestra curvas de train/val.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `self.log` no aparece en logger | Falta llamar a `self.log('val_loss', loss)` en step. **Fix**: agregar. |
| Olvido `return loss` en training_step | En optimización automática, Lightning saltea ese batch y no actualiza. **Fix**: devolver loss tensor o dict con 'loss'. |
| Multi-GPU con DDP rompe en Jupyter | DDP no funciona en notebooks. **Fix**: usar `ddp_notebook` o un script `.py`. |
| `Trainer(max_epochs=100)` con datasets gigantes corre forever | Sin max_steps. **Fix**: `max_steps=10_000` como límite. |
| Mixed precision con OOM | A veces empeora. **Fix**: bajar el batch; si el problema es de estabilidad numérica, probar bf16 en lugar de fp16. |

## ❓ Preguntas frecuentes

**❓ Lightning o PyTorch puro?**

Lightning para producción / experimentos serios — quita boilerplate, agrega features (distributed, callbacks). Puro para tutoriales y casos muy custom.

**❓ Lightning vs HuggingFace Trainer?**

Trainer (HF) está más integrado con transformers. Lightning es más general. Si trabajás con LLMs/HF, Trainer; sino Lightning.

**❓ FSDP cuándo?**

Cuando el modelo no entra en una GPU. Lightning lo activa con `strategy='fsdp'`.

**❓ `lightning` o `pytorch-lightning`?**

Mismo proyecto. `lightning` es el nuevo nombre desde 2023.

**❓ Logger recomendado?**

W&B (Weights & Biases) — mejor DX, comparación de experimentos. TensorBoard si tenés que ser local-only.

## 🔗 Referencias

- [Lightning docs](https://lightning.ai/docs/pytorch/2.5.6/).
- Falcon et al. (2019), *PyTorch Lightning*.
- W&B: <https://wandb.ai/>.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-123-pytorch-lightning-trainer-distribuido-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-123-pytorch-lightning-trainer-distribuido-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 124 — tf.data API](../124-tf-data-api/README.md)
