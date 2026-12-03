# Clase 172 — Entrenamiento multi-dispositivo, tf.distribute

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 19** § *Training Models Across Multiple Devices*. ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Escalar el training a múltiples GPUs (y multi-nodos). Conocer las 3 estrategias TF: **MirroredStrategy** (1 nodo, varias GPUs), **MultiWorkerMirroredStrategy** (varios nodos), **TPUStrategy**. Conocer equivalentes PyTorch (**DDP**, **FSDP**) que son estándar para LLMs grandes.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Aplicar `MirroredStrategy` en un único nodo con N GPUs.
- Entender **data parallelism**: cada GPU procesa su mini-batch, gradients se promedian (all-reduce).
- Diferenciar de **model parallelism** (modelo dividido entre GPUs) y **pipeline parallelism**.
- Conocer **FSDP** (Fully Sharded Data Parallel) para modelos demasiado grandes para 1 GPU (LLMs).
- Saber que **PyTorch Lightning** abstrae todo esto cambiando un kwarg.

## 🗺️ Temas

- Data parallelism: misma red replicada, distinto batch por GPU.
- Model parallelism: red dividida (tensor parallel, pipeline parallel).
- FSDP / DeepSpeed ZeRO: shard de parámetros, gradientes, optimizer states.
- TF: `MirroredStrategy`, `MultiWorkerMirroredStrategy`, `TPUStrategy`.
- PyTorch: `DistributedDataParallel`, `FullyShardedDataParallel`, `DeepSpeed`.
- Lightning / Accelerate: abstracciones de alto nivel.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Réplica | Una copia del modelo trabajando en un dispositivo. |
| Batch global | Todos los ejemplos usados en un paso, sumando las réplicas. |
| Batch por réplica | La porción que le toca a cada dispositivo. |
| All-reduce | Combinar valores de todos los dispositivos y devolver a todos el resultado. |
| Speedup | Tiempo con un dispositivo dividido por tiempo con `N`. |
| Sharding | Repartir un objeto (pesos, estados) para que nadie guarde todo. |

**Recorrido de la lección:** el problema → promediar gradientes a mano → comprobarlo → costo de comunicación → memoria → comandos → práctica.

### 1. El problema

Un entrenamiento puede tardar demasiado, o el modelo puede no entrar en una sola GPU. Son **dos problemas distintos**: para el primero sirve repartir datos; para el segundo hay que repartir el modelo o sus estados.

**Intuición:** cuatro personas corrigen cada una su pila de exámenes y después acuerdan un único cambio a la pauta. Corregir se paraleliza; ponerse de acuerdo cuesta tiempo.

### 2. Data parallelism a mano

Modelo `ŷ = θ·x`, con `θ = 0`, datos `x = [1, 2, 3, 4]` e `y = 2x`. El gradiente de cada ejemplo es `2·x·(θx − y) = −4x²`: `−4, −16, −36, −64`.

1. La réplica A recibe los dos primeros: promedio `−10`.
2. La réplica B recibe los otros dos: promedio `−50`.
3. All-reduce: `(−10 + −50) / 2 = −30`.
4. Con un solo dispositivo: `(−4 −16 −36 −64) / 4 = −30`. **Igual.**

Después, todas aplican la misma actualización y siguen idénticas.

![Dos réplicas calculan gradientes de sus datos, se promedian y ambas reciben el mismo resultado](img/all-reduce.svg)

```python
import numpy as np

rng = np.random.default_rng(0)
X = rng.normal(size=(512, 5))
y = X @ np.arange(1.0, 6.0) + rng.normal(scale=0.1, size=512)
theta = np.zeros(5)

def gradient(Xb, yb, w):
    return 2 / len(yb) * Xb.T @ (Xb @ w - yb)

full = gradient(X, y, theta)
parts = [gradient(Xs, ys, theta) for Xs, ys in zip(np.split(X, 4), np.split(y, 4))]
print("4 réplicas iguales coinciden:", np.allclose(full, np.mean(parts, axis=0)))

sizes = [100, 412]
uneven = [gradient(X[:100], y[:100], theta), gradient(X[100:], y[100:], theta)]
print("partes desiguales, error del promedio simple:",
      round(float(np.abs(full - np.mean(uneven, axis=0)).max()), 4))
weighted = np.average(uneven, axis=0, weights=sizes)
print("partes desiguales, ponderado coincide:", np.allclose(full, weighted))
```

La igualdad vale con partes del mismo tamaño o ponderando. Capas como Batch Normalization, que calculan estadísticas por lote, la rompen salvo que se sincronicen.

La **acumulación de gradientes** es la misma idea en el tiempo: calcular varios mini-lotes en un solo dispositivo, promediar y recién entonces actualizar. Ahorra memoria, no tiempo.

### 3. Por qué no es `N` veces más rápido

Modelo de juguete: un paso tarda `100 ms` de cómputo repartible, más `8 ms` de comunicación cuando hay más de un dispositivo.

```python
def step_time(n, compute=100.0, comm=8.0):
    return compute / n + (comm if n > 1 else 0.0)

for n in [1, 2, 4, 8, 16]:
    speedup = step_time(1) / step_time(n)
    print(f"N={n:2d}  paso {step_time(n):6.2f} ms  speedup {speedup:5.2f}  eficiencia {speedup / n:.2f}")
```

Con 2 dispositivos el speedup es 1.72; con 16, 7.02. La parte que no se reparte pesa cada vez más. La comunicación real depende de la red y de la cantidad de dispositivos: esto muestra la tendencia, no predice tu equipo.

![Curva de speedup ideal contra speedup con costo de comunicación](img/speedup.svg)

### 4. Cuando el problema es la memoria

```python
params = 70e9
items = [("pesos bf16", 2), ("gradientes bf16", 2), ("Adam: dos momentos fp32", 8)]
total = 0.0
for name, size in items:
    gb = params * size / 1e9
    total += gb
    print(f"{name:25s} {gb:6.0f} GB")
print(f"total {total:.0f} GB  |  repartido en 8: {total / 8:.0f} GB por dispositivo")
```

Son 840 GB con esos supuestos, sin contar activaciones: 105 GB por dispositivo entre 8, más que los 80 GB de una H100 de esa capacidad. Data parallelism puro replicaría todo en cada GPU. **FSDP** o **ZeRO** reparten esos estados; además puede hacer falta cambiar optimizador o precisión, usar offload o sumar nodos.

| Estrategia | Qué reparte |
|---|---|
| Data parallelism | Los ejemplos |
| FSDP / ZeRO | Ejemplos y estados del modelo |
| Tensor parallelism | Las matrices de una misma capa |
| Pipeline parallelism | Bloques de capas |

### 5. Comandos reales (no ejecutados acá)

```text
strategy = tf.distribute.MirroredStrategy()
global_batch = 32 * strategy.num_replicas_in_sync
with strategy.scope():
    model = build_model()
    model.compile(optimizer="adam", loss="sparse_categorical_crossentropy")
model.fit(train_ds.batch(global_batch), epochs=5)
```

En `tf.distribute` el lote del dataset es el **global**. En PyTorch DDP, el `batch_size` del `DataLoader` es **por proceso**. Confundirlos cambia el experimento. `TF_CONFIG` describe los nodos en `MultiWorkerMirroredStrategy`.

### 6. Diagnóstico, cuándo usarlo y qué sigue

- **Sin speedup:** medí carga de datos, comunicación y tamaño de lote por réplica.
- **Peor accuracy:** al crecer el batch global revisá el learning rate. La regla lineal con calentamiento es un punto de partida, no una garantía.
- **Un proceso se cuelga:** los demás lo esperan en el all-reduce.

**Usalo** cuando una sola GPU ya está bien aprovechada y no alcanza. **No lo uses** para tapar un pipeline lento. En la [clase 173](../173-jax-flax-fundamentos/README.md) veremos JAX, donde paralelizar también se expresa como transformación de funciones.

### Practicá antes de los ejercicios

1. 4 réplicas y lote global 256: ¿cuántos ejemplos por réplica?
2. Speedup 3 con 4 GPUs: ¿qué eficiencia es?
3. ¿La acumulación de gradientes acelera el entrenamiento?
4. ¿Data parallelism resuelve un modelo que no entra en una GPU?

**Respuestas:** (1) 64. (2) 0.75. (3) No: reduce la memoria necesaria para un batch efectivo grande. (4) No: cada réplica guarda una copia completa.

### Ideas para llevarte

- Promediar gradientes de partes iguales reproduce el gradiente del lote global.
- La comunicación limita el speedup.
- Aclará siempre si el batch es global o por réplica.
- Repartir datos y repartir memoria son problemas distintos.

## 📖 Definiciones y características

- **Data Parallelism**: cada device procesa un slice del batch.
- **All-reduce**: operación colectiva que promedia gradients entre devices.
- **MirroredStrategy**: data parallelism single-node.
- **MultiWorkerMirroredStrategy**: data parallelism multi-node.
- **FSDP**: shards de parámetros entre devices — para modelos demasiado grandes.
- **Gradient accumulation**: simular batch grande acumulando gradients en GPUs chicas.

## 📂 Dataset / recursos

- Acceso a ≥ 2 GPUs (servidor propio o cloud).
- Librerías: `tensorflow`, opcional `torch.distributed`.

## 🧪 Ejercicios

1. **MirroredStrategy**: `strategy = tf.distribute.MirroredStrategy()`. `with strategy.scope(): model = build_model(); model.compile(...)`. Entrenar.
2. **Batch effective**: si tenés 4 GPUs y `batch_size=32`, pasá `batch_size=128` (en `tf.distribute` es el batch global; en DDP es por proceso). Adjust LR (LR scales linearly with batch).
3. **Gradient accumulation**: simular batch=512 acumulando 4 mini-batches de 128. Manual con custom training loop.
4. **PyTorch DDP**: comando `torchrun --nproc_per_node=4 train.py` con `DistributedDataParallel(model)`.
5. **PyTorch Lightning**: `trainer = L.Trainer(strategy='ddp', devices=4)`. Listo.

## 📝 Homework verificable

Si tenés ≥ 2 GPUs:

1. Mismo modelo en single-GPU vs `MirroredStrategy(2 GPUs)`.
2. Reportar wall-time por epoch.
3. Verificar que la accuracy final es similar.

**Criterio de aceptación**: speedup wall-clock ≈ 1.5-1.9× con 2 GPUs (no es 2× porque hay overhead de comm); accuracy similar.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `MirroredStrategy` no acelera | Bottleneck en data loading. **Fix**: optimizar pipeline tf.data. |
| LR no ajustado con batch global mayor | Convergencia subóptima. **Fix**: `lr_new = lr_orig * num_replicas` (linear scaling rule). |
| OOM en multi-GPU con LLM grande | Data parallelism replica el modelo. Si el modelo solo no entra → necesitás FSDP. |
| All-reduce muy lento | Network bandwidth limitado en multi-nodo. **Fix**: `NCCL` properly configured, InfiniBand. |
| Mismatch en BatchNorm stats entre replicas | Sync BN: `keras.layers.BatchNormalization(synchronized=True)` (en versiones antiguas, `tf.keras.layers.experimental.SyncBatchNormalization`). |

## ❓ Preguntas frecuentes

**❓ ¿Multi-GPU cuándo necesario?**

Dataset masivo (días en 1 GPU) o modelo grande (no entra en 1 GPU). Para experimentos chicos, 1 GPU.

**❓ ¿FSDP o DeepSpeed?**

Ambas implementan shard de pesos. FSDP es PyTorch nativo. DeepSpeed (Microsoft) tiene más features (ZeRO-Offload, CPU offloading).

**❓ ¿Train LLM 70B en 1 nodo?**

8× H100 de 80 GB suman 640 GB. Con FSDP puede alcanzar para ajustar un 70B si se reduce la memoria (optimizador, precisión, offload o LoRA); entrenarlo completo con AdamW estándar puede no entrar.

**❓ ¿Cloud para multi-GPU?**

AWS p4d (8× A100), GCP A3 (8× H100). Son caras: consultá el precio vigente.

**❓ ¿`MultiWorkerMirroredStrategy` real-world?**

Sí, con `TF_CONFIG` env var y orquestación (K8s, Slurm, Vertex AI). Vertex AI hace esto transparente.

## 🔗 Referencias

- Géron, **cap. 19** — *Training Models Across Multiple Devices*.
- [tf.distribute guide](https://www.tensorflow.org/guide/distributed_training).
- [PyTorch DDP](https://pytorch.org/docs/2.13/notes/ddp.html), [FSDP](https://pytorch.org/docs/2.13/fsdp.html).
- [DeepSpeed](https://www.deepspeed.ai/).
- Rajbhandari et al. (2020), *ZeRO: Memory Optimizations Toward Training Trillion Parameter Models*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-172-entrenamiento-multi-dispositivo-tf-distribute-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-172-entrenamiento-multi-dispositivo-tf-distribute-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 173 — JAX y Flax: el stack moderno de Google para DL](../173-jax-flax-fundamentos/README.md)
