# Clase 106 — Ray Tune: HPO distribuido y a escala

> Parte: **2 — Deep Learning** · Fuente: Liaw et al. (2018) Ray Tune + [Ray docs](https://docs.ray.io/en/releases-2.57.0/tune/index.html). ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Escalar hyperparameter tuning de DL a cluster con **Ray Tune** — un framework distribuido pensado para cuando los trials toman horas y se necesitan decenas en paralelo. Cubrir orquestación, schedulers modernos (**ASHA**, **PBT** Population Based Training), integración con **W&B**, **MLflow**, y combinación con **Optuna** como search algorithm.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Definir `trainable(config)` y reportar progreso con `tune.report({"loss": ...})`.
- Configurar **ASHA (Async Successive Halving)** para podar trials malos.
- Aplicar **Population Based Training (PBT)** para evolución de hyperparams durante training.
- Asignar recursos: `tune.with_resources(trainable, {"cpu": 2, "gpu": 1})`.
- Usar `OptunaSearch` como search algorithm + Ray Tune como orchestrator.

## 🗺️ Temas

- Ray cluster: local vs multi-node.
- Trainable: function-based vs class-based.
- ASHA scheduler — async successive halving.
- PBT — evoluciona hyperparams + checkpoints.
- BOHB — Bayesian opt + Hyperband.
- Loggers: TensorBoard, W&B, MLflow.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Trainable | Tu función de entrenamiento, que recibe una configuración. |
| Recurso | CPU o GPU reservada para un trial. |
| Scheduler | Decide qué trials siguen. |
| ASHA | Successive halving sin esperar a que termine toda la ronda. |
| PBT | Una población que copia a los mejores y varía sus hiperparámetros. |

**Recorrido de la lección:** el problema → paralelismo → ASHA → PBT → el código de Ray Tune → práctica.

### 1. El problema y la intuición

Si cada trial tarda una hora, 100 trials en fila son 100 horas. Con 4 puestos trabajando a la vez, el ideal es 25. Es una cocina con varias hornallas: hace falta alguien que asigne turnos y retire lo que salió mal.

La cantidad de trials simultáneos la fija el recurso más escaso:

```python
cpus, gpus = 16, 2
por_trial = {"cpu": 2, "gpu": 0.5}
print(int(min(cpus / por_trial["cpu"], gpus / por_trial["gpu"])))   # 4
```

Pedir media GPU permite compartirla, pero no reparte la memoria por vos: si los dos trials no entran, fallan.

### 2. ASHA

La versión síncrona espera a que **todos** terminen una ronda antes de promover, y un trial lento frena al resto. ASHA decide con los resultados disponibles: cuando un trial llega a un escalón, avanza si está entre los mejores vistos hasta ese momento.

![Línea de tiempo: el esquema síncrono espera al trial más lento y el asíncrono no](img/sincrono-asha.svg)

Simulación simplificada, que detiene en el momento a los que no entran en la mejor mitad:

```python
vistos = []

def decidir(perdida):
    vistos.append(perdida)
    corte = sorted(vistos)[max(len(vistos) // 2, 1) - 1]
    return "sigue" if perdida <= corte else "se detiene"

for p in [0.9, 0.7, 0.8, 0.5, 0.6, 0.95]:
    print(p, decidir(p))
```

El primero siempre sigue porque no tiene con quién compararse: el orden de llegada influye. Es el precio de no esperar.

`grace_period` es el mínimo de iteraciones antes de poder cortar. Muy bajo, eliminás modelos que arrancan lento; muy alto, ahorrás poco.

### 3. Population Based Training

PBT no descarta y vuelve a empezar: cada cierto intervalo, un miembro malo **copia los pesos** de uno bueno (explotar) y **modifica** sus hiperparámetros (explorar). Así obtiene un calendario de learning rate que cambia durante el entrenamiento.

![Cuatro miembros de una población: el peor copia al mejor y perturba su learning rate](img/pbt.svg)

```python
import numpy as np

rng = np.random.default_rng(0)
lr = np.array([0.001, 0.01, 0.1, 1.1])
w = np.full(4, 10.0)                       # minimizar w**2 desde 10

for ronda in range(5):
    for _ in range(5):
        w = w - lr * 2 * w
    orden = np.argsort(np.abs(w))
    mejor, peor = orden[0], orden[-1]
    w[peor] = w[mejor]                     # explotar: copiar el estado
    lr[peor] = lr[mejor] * rng.choice([0.8, 1.2])   # explorar
    print(ronda + 1, np.abs(w).round(3), lr.round(3))
```

Por eso PBT **exige checkpoints**: sin guardar y cargar el estado no hay nada que copiar.

Leé la salida por filas: en cada ronda el peor adopta el estado del mejor, con un learning rate cercano al de este. Los miembros lentos y el que divergía desaparecen sin reiniciar nada. El costo es que la población pierde diversidad: con pocos miembros, todos pueden terminar pareciéndose.

### 4. El código con la API actual

La API de Ray cambió entre versiones; verificá la documentación de la que tengas instalada. No se ejecuta acá:

```text
from ray import tune
from ray.tune.schedulers import ASHAScheduler

def trainable(config):
    for epoch in range(20):
        val_loss = entrenar_una_epoca(config)     # función tuya
        tune.report({"val_loss": val_loss})

tuner = tune.Tuner(
    tune.with_resources(trainable, {"cpu": 2, "gpu": 0.5}),
    param_space={"lr": tune.loguniform(1e-5, 1e-2),
                 "batch_size": tune.choice([32, 64, 128])},
    tune_config=tune.TuneConfig(
        metric="val_loss", mode="min", num_samples=50,
        scheduler=ASHAScheduler(max_t=20, grace_period=5)),
)
resultados = tuner.fit()
print(resultados.get_best_result().config)
```

Tres piezas para reconocer: `with_resources` declara lo que ocupa cada trial, `param_space` describe qué se sortea y `TuneConfig` fija el objetivo, la cantidad de muestras y el scheduler. `tune.report` es el canal por el que el scheduler se entera de cómo va cada uno.

Para combinarlo con Optuna se agrega `search_alg=OptunaSearch()` en `TuneConfig`: Optuna propone configuraciones y el scheduler decide cuáles cortar.

### 5. Diagnóstico, cuándo usarlo y qué sigue

- **Trials en espera:** pedís más recursos de los que hay libres.
- **Sin memoria:** bajá la concurrencia, el lote o el modelo.
- **ASHA nunca corta a tiempo:** revisá que el trainable reporte en cada época y no una sola vez.
- **PBT no mejora:** revisá que el checkpoint se cargue de verdad.
- **Cuándo no:** con pocos trials cortos en una máquina, Optuna solo es menos infraestructura.

En la **clase 107** vas a ver por qué algunas redes profundas no aprenden: gradientes que se desvanecen o explotan.

### Practicá antes de los ejercicios

1. Con 8 CPU, 4 GPU y `{"cpu": 4, "gpu": 1}` por trial, ¿cuántos corren a la vez?
2. ¿Qué ventaja tiene ASHA sobre la versión síncrona?
3. ¿Qué copia PBT y qué modifica?
4. ¿Por qué 4 GPU no garantizan terminar 4 veces antes?

**Respuestas**

1. Dos: limitan las CPU.
2. No deja recursos esperando al trial más lento.
3. Copia pesos e hiperparámetros de uno bueno y perturba los hiperparámetros.
4. Hay tiempos de arranque y de datos, duraciones desparejas y recursos compartidos.

### Ideas para llevarte

- La concurrencia la limita el recurso más escaso.
- ASHA acepta decidir con información parcial a cambio de no esperar.
- PBT ajusta hiperparámetros durante el entrenamiento y necesita checkpoints.
- Distribuir acelera la búsqueda, no mejora un espacio mal elegido.

## 📖 Definiciones y características

- **Trial**: una corrida del trainable.
- **Scheduler**: decide qué trial para, cuál sigue.
- **ASHA**: variante asíncrona de Successive Halving — mata trials malos rápido.
- **PBT**: evolutionary — copia weights de mejores + perturba hyperparams.
- **Search algorithm**: cómo se eligen configs (random, TPE via Optuna, etc.).

## 📂 Dataset / recursos

- Fashion-MNIST o cualquier dataset DL.
- Librerías: `ray[tune]`, opcional `optuna`, `lightning`.

## 🧪 Ejercicios

1. **Trainable básico**: train de CNN con metric report each epoch. `tune.Tuner(trainable, tune_config=tune.TuneConfig(num_samples=20)).fit()`.
2. **ASHA**: `ASHAScheduler(metric='val_loss', mode='min', max_t=20, grace_period=3)`. Verificar pruning.
3. **PBT**: 8 workers, copy + perturb each 5 epochs. Plot evolution de LR.
4. **OptunaSearch + ASHA**: combination — Optuna sugiere, ASHA poda.
5. **Resources**: `tune.with_resources(trainable, {"gpu": 0.5})` (compartir una GPU entre dos trials).

## 📝 Homework verificable

Sobre Fashion-MNIST con CNN simple:

1. Tunear LR, batch_size, dropout con Ray Tune.
2. 50 trials, ASHA, OptunaSearch.
3. W&B logging.
4. Reportar mejor config + tiempo total.

**Criterio de aceptación**: convergencia visible en W&B; pruning de ASHA mata ≥ 30 % trials malos temprano; mejor config supera baseline.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Ray cluster crash con OOM | Workers piden mucha RAM. **Fix**: reservar más recursos por trial (`tune.with_resources`) para bajar la concurrencia. |
| PBT requiere checkpointing | Si no lo implementás, PBT falla. **Fix**: pasar `checkpoint=` a `tune.report` y cargarlo con `tune.get_checkpoint()`. |
| Trainable con loop infinito sin `tune.report` | Tune no sabe progreso. **Fix**: report cada epoch. |
| ASHA + grace_period bajo | Mata trials antes de aprender. **Fix**: subir `grace_period` según cuánto tarde el modelo en dar señal. |
| Multi-node sin configurar Ray cluster | Trials van a 1 node. **Fix**: `ray.init(address='auto')`. |

## ❓ Preguntas frecuentes

**❓ Ray Tune vs Optuna directo?**

Optuna: simple; también puede repartir trials entre procesos o máquinas con un storage compartido. Ray Tune: orquesta recursos y schedulers en un cluster.

**❓ PBT cuándo?**

LLM training, modelos largos donde LR decay schedule matter. Para HPO simple, ASHA basta.

**❓ Cuántos workers?**

Tantos como GPUs disponibles. Local: cpu_count - 2.

**❓ Combinar con Lightning?**

Sí — con la integración de Ray Train para Lightning, más Tune para HPO. La configuración es más compleja.

**❓ Anyscale (Ray managed)?**

Cloud service from Ray creators. Para producción serio sin manejar infra propia.

## 🔗 Referencias

- Liaw et al. (2018), *Tune: A Research Platform for Distributed Model Selection and Training*.
- Li et al. (2018), *ASHA*.
- Jaderberg et al. (2017), *Population Based Training*, DeepMind.
- [Ray Tune docs](https://docs.ray.io/en/releases-2.57.0/tune/index.html).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-106-ray-tune-hpo-distribuido-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-106-ray-tune-hpo-distribuido-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 107 — Vanishing/exploding gradients](../107-vanishing-exploding-gradients/README.md)
