# Clase 174 — Entrenamiento a escala con Vertex AI

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 19** § *Running Large Training Jobs on Vertex AI* + docs Vertex AI Training. ⏱️ Duración estimada: **65 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Cierre del bloque de despliegue: lanzar **training jobs a escala en Vertex AI** (GCP managed) — cluster automático, GPUs/TPUs on-demand, hyperparameter tuning distribuido. Conocer alternativas: **AWS SageMaker Training**, **Azure ML Jobs**, y **plataformas dedicadas a LLMs** (Modal, Together AI).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Empaquetar un training script como Docker container.
- Lanzar un Custom Training Job en Vertex AI con `gcloud ai custom-jobs create`.
- Configurar HP tuning con Vertex AI Vizier.
- Usar **TPU Pods** para training distribuido extremo.
- Conocer alternativas cloud-agnostic (Modal, Together, RunPod).

## 🗺️ Temas

- Custom container vs prebuilt container en Vertex.
- `WorkerPoolSpec`: master + workers + parameter servers.
- TPU pods para training a escala.
- Hyperparameter tuning con Vizier (Bayesian search).
- Costos: GPU/TPU hours.
- Alternativas: SageMaker, Modal, Together, RunPod, Lambda Labs.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Custom job | Pedido para que la nube ejecute tu código en las máquinas que describas. |
| Contenedor | Paquete con tu código y sus dependencias. |
| Worker pool | Grupo de máquinas iguales con un rol dentro del trabajo. |
| Checkpoint | Estado guardado para retomar sin empezar de cero. |
| Spot | Máquina más barata que el proveedor puede quitarte. |
| Trial | Un entrenamiento con una combinación de hiperparámetros. |

**Recorrido de la lección:** el problema → anatomía del job → costo → checkpoints → búsqueda de hiperparámetros → comandos → práctica.

### 1. El problema

Tu computadora tiene un límite de memoria, GPU y horas. Un servicio gestionado alquila máquinas, ejecuta el contenedor y las libera al terminar. No arregla un script que falla: lo hace fallar **en una máquina que se cobra**.

**Intuición:** es una imprenta externa. Mandás el archivo final con instrucciones precisas; no vas a corregir las erratas sobre la máquina.

### 2. Anatomía de un trabajo

1. La imagen se publica en Artifact Registry.
2. El job indica máquinas, aceleradores, argumentos y permisos.
3. El código lee datos desde Cloud Storage.
4. Escribe checkpoints, métricas y el modelo **fuera** de la máquina, que es temporal.

![Flujo de un custom job: imagen, worker pool, datos y salidas en almacenamiento](img/custom-job.svg)

### 3. Calcular el costo antes de lanzar

`costo ≈ máquinas × horas × precio por hora`. Con un precio **inventado** de 2 unidades por hora: una máquina durante 3 horas cuesta `1 × 3 × 2 = 6`. Veinte trials de 3 horas cuestan `20 × 3 × 2 = 120`, corran juntos o en fila. Paralelizar acorta la espera, no el total de horas de máquina.

```python
import math

def plan(trials, hours, parallel, price):
    cost = trials * hours * price
    wall = math.ceil(trials / parallel) * hours
    return cost, wall

for parallel in [1, 4, 20]:
    cost, wall = plan(trials=20, hours=3, parallel=parallel, price=2.0)
    print(f"{parallel:2d} en paralelo: costo {cost:.0f}  espera {wall:2d} h")
```

El precio real depende de región, máquina y fecha: consultalo. El cálculo ignora arranque, almacenamiento y red.

### 4. Checkpoints e interrupciones

Querés completar 600 minutos de trabajo. Si guardás cada 10 y la máquina se corta en el minuto 47, retomás desde 40: perdés 7. Guardar muy seguido también cuesta.

```python
import numpy as np

def simulate(interval, seed, work=600, save_cost=1.0, p_interrupt=1 / 120):
    rng = np.random.default_rng(seed)
    saved, done, clock = 0, 0, 0.0
    while saved < work:
        clock += 1
        if rng.random() < p_interrupt:      # se pierde lo no guardado
            done = saved
            continue
        done += 1
        if done % interval == 0 or done == work:
            clock += save_cost
            saved = done
    return clock

for interval in [1, 10, 30, 120, 600]:
    mean = np.mean([simulate(interval, s) for s in range(100)])
    print(f"checkpoint cada {interval:3d} min: {mean:7.0f} min en promedio")
```

Hay un punto intermedio: guardar a cada minuto casi duplica el tiempo; no guardar nunca obliga a repetir muchísimo trabajo. Los parámetros son supuestos (el guardado y las interrupciones están simplificados y el reinicio no cuesta). La forma de la curva es lo que importa.

![Tiempo medio simulado según el intervalo entre checkpoints](img/checkpoints.svg)

Un checkpoint útil guarda pesos, estado del optimizador y número de paso. Y el script, al arrancar, tiene que **buscarlo y cargarlo**.

### 5. Hiperparámetros

Vizier propone combinaciones usando los resultados anteriores. Con demasiado paralelismo, más trials se eligen sin conocer los resultados de los demás. La métrica debe salir de **validación**; el test se reserva para el final.

```python
def validation_score(log_lr):
    return 0.9 - 0.05 * (log_lr + 3) ** 2      # función de juguete, óptimo en 1e-3

rng = np.random.default_rng(1)
tries = rng.uniform(-5, -1, size=20)
best = max(tries, key=validation_score)
print(f"mejor lr: {10 ** best:.5f}  score: {validation_score(best):.4f}")
```

Es búsqueda aleatoria, no Vizier. Muestrear el **logaritmo** del learning rate reparte los intentos entre órdenes de magnitud.

### 6. Comandos reales (no ejecutados acá)

```text
job = aiplatform.CustomJob(
    display_name="exp1",
    worker_pool_specs=[{
        "machine_spec": {"machine_type": "n1-standard-4",
                         "accelerator_type": "NVIDIA_TESLA_T4",
                         "accelerator_count": 1},
        "replica_count": 1,
        "container_spec": {"image_uri": IMAGE_URI},
    }],
    staging_bucket="gs://TU_BUCKET",
)
job.run()
```

El uso de Spot, el tiempo máximo y el reinicio se configuran aparte y los nombres dependen de la versión del SDK. Una alerta de facturación **avisa**, no detiene el gasto; las cuotas y los límites de tiempo y de trials ayudan a acotarlo.

### 7. Diagnóstico, cuándo usarlo y cierre

- **No arranca:** revisá cuota, región, permisos de la cuenta de servicio e imagen.
- **Falla enseguida:** probá antes el contenedor en local con pocos datos.
- **Arranca de cero tras una interrupción:** no carga el checkpoint.

**Usalo** cuando necesitás hardware o paralelismo que no tenés, o ejecuciones repetibles. **No lo uses** para depurar un script. Con esto cerrás la parte de deep learning; la [clase 175](../../parte-3-estadistica-inferencial/175-distribuciones-normal-binomial-poisson-exponencial/README.md) abre estadística inferencial.

### Practicá antes de los ejercicios

1. 4 máquinas, 5 horas, precio 3: ¿cuánto cuesta?
2. Checkpoint cada 15 minutos y corte en el 52: ¿cuánto perdés?
3. ¿Más trials en paralelo reducen el costo total?
4. ¿Por qué no ajustar hiperparámetros con el test?

**Respuestas:** (1) 60. (2) 7 minutos, porque el último se guardó en el 45. (3) No: reducen la espera si hay cuota. (4) La estimación final quedaría optimista.

### Ideas para llevarte

- Probá en chico antes de escalar.
- Estimá el costo antes de lanzar.
- Sin checkpoints que se recarguen, Spot es una apuesta.
- Todo resultado importante va a almacenamiento persistente.

## 📖 Definiciones y características

- **Custom Training Job**: corre tu container en Vertex.
- **WorkerPool**: cluster spec (machine_type, count, accelerator).
- **Vizier**: black-box optimizer integrado para HP tuning.
- **TPU**: tensor processing unit, ASIC de Google.
- **Spot instances / preemptible**: bastante más baratas (el descuento varía) pero pueden ser killed.

## 📂 Dataset / recursos

- GCP account.
- Librerías: `google-cloud-aiplatform`.

## 🧪 Ejercicios

1. **Dockerize**: escribir `Dockerfile` con TF + tu training script.
2. **Lanzar job**: `aiplatform.CustomJob(display_name='exp1', worker_pool_specs=[...]).run()`.
3. **HP tuning**: `HyperparameterTuningJob` con Vizier; 20 trials.
4. **Multi-GPU spec**: `machine_type='a2-highgpu-4g'` (4× A100).
5. **TensorBoard integration**: Vertex TB para monitor.

## 📝 Homework verificable

Lanzar un training job de Fashion-MNIST en Vertex:

1. Containerizar.
2. Job de 1 GPU (n1-standard-4 + T4).
3. Logs y output a GCS.
4. Verificar accuracy similar a entrenamiento local.

**Criterio de aceptación**: el job termina con accuracy ≥ 0.87 y el modelo queda guardado en GCS.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Job falla al iniciar | Image no accesible. **Fix**: push a Artifact Registry + permisos. |
| Olvidé apagar y factura $1000 | Vertex jobs son time-limited pero HP tuning puede acumular. **Fix**: `quota` per project, alertas billing. |
| Logs no aparecen | Tarda 1-2 min en stream. **Fix**: paciencia o `gcloud ai custom-jobs stream-logs`. |
| Multi-GPU pero job usa 1 | TF no detecta GPUs en el container. **Fix**: imagen base con CUDA correcto. |
| Spot interrumpe a mitad | Aceptable para experimentos. **Fix**: checkpointing frecuente. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo Vertex vs local?**

Local para iteración. Cloud cuando: dataset no entra en RAM local, training > 1 día, HP tuning con muchos trials, multi-GPU/TPU.

**❓ ¿TPU vs GPU?**

TPU brilla en modelos TF/JAX grandes (LLMs, transformers de visión). GPU es más universal. PyTorch en TPU funciona (vía XLA) pero menos óptimo.

**❓ ¿Spot/preemptible?**

Para training con checkpointing, ahorra una parte importante (el descuento varía). Para inference o jobs cortos, evitar.

**❓ ¿Modal vs Vertex?**

Modal: DX excelente, billing por segundo, ideal para LLMs e inference serverless. Vertex: más enterprise features (compliance, IAM, audit).

**❓ ¿Together AI / Replicate cuándo?**

Cuando solo necesitás API a modelos open-source preentrenados (LLMs, difusión). No para training desde cero.

## 🔗 Referencias

- Géron, **cap. 19** — *Running Large Training Jobs on Vertex AI*.
- [Vertex AI Training docs](https://cloud.google.com/vertex-ai/docs/training/overview).
- [SageMaker Training](https://docs.aws.amazon.com/sagemaker/latest/dg/how-it-works-training.html).
- [Modal](https://modal.com/), [Together AI](https://www.together.ai/), [RunPod](https://www.runpod.io/).

## ➡️ Siguiente parte

[Clase 175 — Distribuciones: normal, binomial, Poisson, exponencial](../../parte-3-estadistica-inferencial/175-distribuciones-normal-binomial-poisson-exponencial/README.md)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-174-entrenamiento-a-escala-con-vertex-ai-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-174-entrenamiento-a-escala-con-vertex-ai-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.
