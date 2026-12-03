# Clase 115 — Learning rate scheduling

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 11** § *Learning Rate Scheduling*. ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Saber **variar el LR durante el entrenamiento** —no dejarlo fijo— porque ningún LR es óptimo en todas las fases. Aplicar las 4 estrategias estándar: **step decay**, **exponential decay**, **cosine annealing** (default moderno), y **warmup + decay** (estándar en Transformers).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Configurar `keras.optimizers.schedules.CosineDecay` y pasarlo como `learning_rate=` al optimizer.
- Diferenciar `ExponentialDecay`, `PiecewiseConstantDecay` y `CosineDecayRestarts`.
- Implementar **warmup** lineal + cosine — receta habitual en Transformers (BERT usó warmup con decaimiento lineal).
- Usar `ReduceLROnPlateau` (reactivo) vs schedule (proactivo).
- Graficar la curva de LR a lo largo del entrenamiento para verificar.

## 🗺️ Temas

- LR fijo: arrancás bien, terminás demasiado alto para refinar.
- Step decay: cortar LR cada N épocas. Simple, anticuado.
- Exponential decay: `lr = lr_0 · γ^t`.
- Cosine annealing (Loshchilov & Hutter 2017): `lr = 0.5·lr_0·(1 + cos(πt/T))`.
- Warmup: empezar bajo y subir linealmente las primeras X steps. Esencial en Transformers.
- One-cycle policy (Smith 2018): warmup + cosine descent + tail decay.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Learning rate (`η`) | Largo del paso en cada actualización. |
| Step | Una actualización de pesos (un batch). |
| Epoch | Una pasada completa por los datos. |
| Schedule | Función que dice qué `η` usar en cada step. |
| Warmup | Tramo inicial en el que `η` sube de a poco. |

**Recorrido de la lección:** el problema → la intuición → las fórmulas a mano → código → experimento → diagnóstico → práctica.

### 1. El problema

Con un `η` fijo tenés que elegir entre dos males. Si es grande, avanzás rápido pero al final rebotás alrededor del mínimo sin asentarte. Si es chico, terminás fino pero tardás muchísimo en llegar.

Es como estacionar: te acercás a la cuadra con velocidad y las últimas maniobras son lentas. Un schedule es ese plan de velocidad.

### 2. El mecanismo, con números

Tomá `η_max = 0.1`, `T = 100` steps.

- **Por escalones:** dividir por 10 cada 40 steps da `0.1`, `0.01`, `0.001`.
- **Exponencial:** `η = η_max · γ^(t/s)`. Con `γ = 0.1` y `s = 100`, en `t = 50` queda `0.1 · √0.1 = 0.0316`.
- **Coseno:** `η = η_min + 0.5·(η_max - η_min)·(1 + cos(π·t/T))`. Con `η_min = 0`: en `t = 0` vale `0.1`; en `t = 50`, `cos(π/2) = 0` y vale `0.05`; en `t = 100`, `0`.
- **Warmup lineal:** con `W = 10`, en los primeros steps `η = η_max · t/W`. En `t = 5` vale `0.05`. Después arranca el coseno sobre los `T - W` steps restantes.

El coseno baja lento al principio, rápido en el medio y lento al final. No tiene saltos ni muchos parámetros.

![Curvas de learning rate: escalones, exponencial, coseno y warmup con coseno](img/schedules.svg)

El **warmup** se usa porque al comienzo los pesos son aleatorios y las estadísticas internas de Adam se basan en pocos gradientes: un paso grande puede mandar el modelo a una zona de la que cuesta volver.

### 3. Escribir los schedules

```python
import numpy as np

def escalones(t, lr=0.1, cada=40):
    return lr * 0.1 ** (t // cada)

def exponencial(t, lr=0.1, gamma=0.1, s=100):
    return lr * gamma ** (t / s)

def coseno(t, T=100, lr=0.1):
    return 0.5 * lr * (1 + np.cos(np.pi * min(t, T) / T))   # no vuelve a subir

def warmup_coseno(t, T=100, W=10, lr=0.1):
    if t < W:
        return lr * t / W
    return coseno(t - W, T - W, lr)

for f in (escalones, exponencial, coseno, warmup_coseno):
    print(f.__name__, [round(float(f(t)), 4) for t in (0, 5, 50, 100)])
```

El detalle `min(t, T)` importa: sin él, el coseno volvería a subir si entrenás más de `T` steps.

### 4. Ver el efecto con ruido

Un problema mínimo: minimizar `0.5·(θ - 3)²` cuando cada gradiente llega con ruido, como pasa con mini-batches.

```python
def entrenar(schedule, T=200, corridas=200):
    rng = np.random.default_rng(0)
    theta = np.zeros(corridas)               # 200 corridas en paralelo
    for t in range(T):
        g = (theta - 3) + rng.normal(0, 1, corridas)
        theta -= schedule(t) * g
    return np.mean((theta - 3) ** 2)         # error cuadrático final

def fijo_grande(t):
    return 0.5

def fijo_chico(t):
    return 0.005

def coseno_200(t):
    return coseno(t, T=200, lr=0.5)

for f in (fijo_grande, fijo_chico, coseno_200):
    print(f.__name__, f"{entrenar(f):.4f}")
```

El `η` grande llega pero queda rebotando por el ruido; el chico no alcanza a llegar en 200 steps; el coseno combina las dos virtudes. Es un resultado de este problema de juguete, no una garantía para toda red.

![Distancia al óptimo con learning rate fijo grande, fijo chico y coseno](img/efecto-schedule.svg)

### 5. Cómo se escribe en Keras

No ejecutado aquí (Keras no está instalado):

```text
total = epochs * steps_per_epoch
W = int(0.05 * total)
lr = keras.optimizers.schedules.CosineDecay(
    initial_learning_rate=0.0,   # desde dónde arranca el warmup
    warmup_target=1e-3,          # pico
    warmup_steps=W,
    decay_steps=total - W)       # steps de bajada, sin contar el warmup
opt = keras.optimizers.Adam(learning_rate=lr)
```

Si pasás `warmup_steps` sin `warmup_target`, no hay fase de warmup.

**Schedule o reacción.** `ReduceLROnPlateau` no sigue un calendario: mira la métrica de validación y recorta `η` cuando se estanca. Sirve si no sabés cuántas epochs vas a entrenar, pero reacciona con retraso.

### 6. Diagnóstico y uso

1. **Graficá `η` contra el step** antes de entrenar. Es una forma barata de detectar errores.
2. **La loss se congela a mitad de camino:** `decay_steps` es mucho menor que el total, o confundiste steps con epochs.
3. **Pico de loss al inicio:** agregá o alargá el warmup, o bajá el pico.
4. **Al reanudar, la loss salta:** revisá que se haya restaurado el estado del optimizador, incluido el contador de steps.

Usá warmup con coseno cuando conocés el total de steps. Para un experimento corto o una línea base, un `η` fijo alcanza. Los *restarts* y el *one-cycle* son alternativas a probar cuando ya tenés una referencia.

**Puente:** bajar `η` ayuda a converger, pero no evita memorizar los datos. La **clase 116** trata la regularización.

### Practicá antes de los ejercicios

1. Con coseno, `η_max = 0.01`, `η_min = 0` y `T = 1000`, ¿cuánto vale `η` en `t = 500`?
2. 50.000 filas, batch 100 y 20 epochs: ¿cuántos steps son? ¿Y un warmup del 5 %?
3. ¿Qué pasa con un coseno sin tope si entrenás `2T` steps?
4. ¿Qué diferencia a `ReduceLROnPlateau` de un schedule?

**Respuestas**

1. `0.005`: la mitad.
2. `500 · 20 = 10.000` steps; warmup de `500`.
3. Después de `T` vuelve a subir y en `2T` llega otra vez al máximo.
4. El primero reacciona a una métrica; el schedule depende solo del step.

### Ideas para llevarte

- Pasos grandes para llegar, chicos para ajustar.
- Contá en steps y verificá el total.
- El warmup protege el arranque.
- Graficar el schedule evita muchos errores.
- Compará siempre contra un `η` fijo bien elegido.

## 📖 Definiciones y características

- **Warmup**: subir LR linealmente desde 0 (o muy bajo) hasta el `lr_max` en los primeros `warmup_steps`. Estabiliza el inicio cuando los gradientes son ruidosos.
- **Cosine annealing**: bajar LR siguiendo una media curva coseno desde `lr_max` hasta `lr_min`. Suave, sin saltos.
- **Restarts (SGDR)**: cada vez que llega al mínimo, reinicia con `lr_max` — exploración periódica.
- **`ReduceLROnPlateau`**: callback reactivo; baja LR cuando una métrica deja de mejorar.
- **OneCycle**: variante moderna que sube hasta `lr_max` en la primera mitad y baja en la segunda, terminando muy por debajo del inicial (el factor depende de la implementación).

## 📂 Dataset / recursos

- Fashion-MNIST con un MLP medio.
- Librerías: `tensorflow`, `keras`, `matplotlib`.

## 🧪 Ejercicios

1. **Schedule básica**: `lr = CosineDecay(initial_learning_rate=1e-3, decay_steps=10_000); Adam(learning_rate=lr)`. Entrenar y graficar val_loss.
2. **Visualizar el LR**: para una schedule, evaluarla en steps 0, 100, 1000, 5000, 10000 y graficar.
3. **Warmup + Cosine**: implementar custom callback (o usar `CosineDecay(warmup_target=..., warmup_steps=...)` en Keras 3) y entrenar un Transformer chico (anticipo). Comparar contra sin warmup.
4. **ReduceLROnPlateau**: alternativa reactiva — `ReduceLROnPlateau(factor=0.5, patience=3)`. Comparar con cosine.
5. **One-cycle**: implementar con `LearningRateScheduler` callback. Probar y comparar.

## 📝 Homework verificable

Sobre Fashion-MNIST:

1. Entrenar 3 modelos con la misma arquitectura: (a) LR fijo `1e-3`, (b) `ExponentialDecay`, (c) `CosineDecay(warmup_target=1e-3, warmup_steps=100)`.
2. Reportar val_accuracy y graficar las curvas de loss + LR.
3. Concluir qué schedule produjo mejor accuracy.

**Criterio de aceptación**: cosine con warmup debe ganar o empatar contra fijo. La curva de val_loss del schedule debe ser visualmente más suave hacia el final.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Schedule decae demasiado rápido | `decay_steps` está mal calibrado vs total steps. **Fix**: `decay_steps = epochs * steps_per_epoch`. |
| Combinar schedule + `ReduceLROnPlateau` | Conflicto: ambos modifican LR. **Fix**: elegí uno. |
| `LearningRateScheduler` callback no funciona con schedule en optimizer | Conflicto. **Fix**: usar uno u otro. |
| Sin warmup, transformer diverge en las primeras 100 steps | Gradientes iniciales son ruidosos. **Fix**: warmup de 500-1000 steps. |
| Reiniciar entrenamiento desde checkpoint pierde estado del schedule | `optimizer.iterations` cuenta steps; al recargar no se restaura. **Fix**: guardar optimizer state también (Keras lo hace si guardás el modelo completo). |

## ❓ Preguntas frecuentes

**❓ ¿Cuál schedule por default?**

**Cosine con warmup**. Es el estándar 2022+ en visión y NLP.

**❓ ¿Cuántos warmup steps?**

5-10 % del total. Para 100 épocas de 500 steps cada una = 50 000 steps → warmup 2 500-5 000.

**❓ ¿Schedule en steps o en épocas?**

Steps casi siempre. Cuanto más granular, más suave.

**❓ ¿`CosineDecayRestarts` cuándo?**

Cuando entrenás muy largo y querés exploraciones periódicas. Útil en redes muy profundas y datasets grandes; raro en proyectos chicos.

**❓ ¿Schedule depende del optimizer?**

Casi no — `Adam(lr=schedule)` funciona igual que `SGD(lr=schedule)`. La diferencia es en los valores absolutos.

## 🔗 Referencias

- Géron, **cap. 11** — *Learning Rate Scheduling*.
- Loshchilov & Hutter (2017), *SGDR: Stochastic Gradient Descent with Warm Restarts*, ICLR.
- Smith (2018), *Super-Convergence: Very Fast Training of Neural Networks Using Large Learning Rates*.
- [Keras LR schedules](https://keras.io/api/optimizers/learning_rate_schedules/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-115-learning-rate-scheduling-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-115-learning-rate-scheduling-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 116 — Regularización: L1/L2, dropout, max-norm, MC dropout (+ Stochastic Depth, DropPath)](../116-regularizacion-l1-l2-dropout-max-norm-mc-dropout/README.md)
