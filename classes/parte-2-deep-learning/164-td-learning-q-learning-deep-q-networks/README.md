# Clase 164 — TD Learning, Q-Learning, Deep Q-Networks

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 18** § *Q-Learning* y § *Deep Q-Learning*. ⏱️ Duración estimada: **80 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Implementar **Q-Learning** clásico (Watkins 1989) y su versión moderna **DQN** (Mnih et al. 2015, Nature paper que aprendió Atari desde pixels). Off-policy, model-free, bootstrap. Conocer los 2 trucos que hicieron a DQN funcionar: **experience replay** y **target network**.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Explicar la update Q-learning: `Q(s,a) ← Q(s,a) + α[r + γ max_a' Q(s',a') - Q(s,a)]`.
- Implementar Q-learning tabular en FrozenLake.
- Construir un **DQN**: red `state → Q(a)` para todas las actions, MSE entre Q predicted y `r + γ max_a' Q'(s',a')`.
- Implementar **replay buffer** (almacenar transitions, samplear batch para training).
- Implementar **target network** (copia frozen actualizada cada N steps).

## 🗺️ Temas

- TD (Temporal Difference) error: `δ = r + γ V(s') - V(s)`.
- Q-learning: off-policy, sigue greedy de `Q*`.
- ε-greedy exploration: con prob ε explora random, sino greedy.
- Replay buffer: deque de `(s, a, r, s', done)`.
- Target network: estabilidad (sino, target se mueve mientras estimás).
- DQN sobre CartPole y Atari.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| `Q(s,a)` | Cuánto retorno esperás si hacés `a` en `s` y después actuás bien. |
| Error TD (`δ`) | Diferencia entre el objetivo nuevo y lo que estimabas antes. |
| Bootstrap | Usar tu propia estimación del estado siguiente como parte del objetivo. |
| ε-greedy | Con probabilidad `ε` elegir al azar; si no, la mejor acción conocida. |
| Replay buffer | Memoria de transiciones pasadas de la que se sacan lotes al azar. |

**Recorrido de la lección:** el problema → la intuición → una actualización a mano → Q-learning tabular → de la tabla a la red → el sesgo del máximo → diagnóstico → práctica.

### 1. El problema que resuelve

Value Iteration (clase 163) necesita las probabilidades del entorno. Normalmente no las tenés: solo podés actuar y ver qué pasa. Q-learning aprende los valores `Q` a partir de transiciones sueltas `(s, a, r, s')`, sin esperar a que termine el episodio.

### 2. La intuición

Calculaste que volver a casa te lleva 40 minutos. A los 20 minutos hay tráfico y ahora estimás que faltan 35. No esperás a llegar para corregir: **la nueva estimación (20 + 35 = 55) ya usa más información que la vieja (40)**. Eso es *temporal difference*.

### 3. Una actualización a mano

Tenés `Q(s,a) = 0.5`. Hacés `a`, recibís `r = 1` y en `s'` la mejor estimación es `max Q(s',·) = 2`. Con `γ = 0.9` y `α = 0.1`:

1. **Objetivo:** `1 + 0.9·2 = 2.8`.
2. **Error TD:** `δ = 2.8 − 0.5 = 2.3`.
3. **Actualización:** `Q = 0.5 + 0.1·2.3 = 0.73`.

Si `s'` hubiera sido terminal, el objetivo sería solo `r = 1`. El `max` hace que se aprenda sobre la policy *greedy* aunque estés explorando: por eso es **off-policy**.

![Cálculo del objetivo, el error TD y el nuevo valor Q](img/td-update.svg)

### 4. Q-learning tabular en un lago resbaladizo

Reutilizamos el tablero 4×4 de la clase 163, escrito acá como un simulador: el agente **no** lee las probabilidades, solo recibe el resultado de cada paso.

```python
import numpy as np

MAPA = "SFFFFHFHFFFHHFFG"
MOV = [(0, -1), (1, 0), (0, 1), (-1, 0)]

def step(s, a, rng):
    d = (a + rng.integers(-1, 2)) % 4             # resbalón
    f, c = divmod(s, 4)
    f = min(max(f + MOV[d][0], 0), 3)
    c = min(max(c + MOV[d][1], 0), 3)
    s2 = 4 * f + c
    return s2, float(MAPA[s2] == "G"), MAPA[s2] in "HG"

def evaluar(Q, n=1000):
    rng, total = np.random.default_rng(1), 0.0
    for _ in range(n):
        s = 0
        for _ in range(100):
            s, r, fin = step(s, int(Q[s].argmax()), rng)
            total += r
            if fin:
                break
    return total / n

rng = np.random.default_rng(0)
Q = np.zeros((16, 4))
for ep in range(20_000):
    s, eps = 0, max(0.05, 1 - ep / 10_000)        # explorar mucho al principio
    alpha = max(0.01, 0.1 * (1 - ep / 20_000))    # pasos cada vez más chicos
    for _ in range(100):
        a = int(rng.integers(4)) if rng.random() < eps else int(Q[s].argmax())
        s2, r, fin = step(s, a, rng)
        objetivo = r + (0.0 if fin else 0.99 * Q[s2].max())   # terminal: sin futuro
        Q[s, a] += alpha * (objetivo - Q[s, a])
        s = s2
        if fin:
            break
    if (ep + 1) % 5000 == 0:
        print(ep + 1, "episodios | éxito:", evaluar(Q))
```

Mirá la tasa de éxito, medida **sin exploración** y con una semilla fija. No tiene por qué subir en línea recta: en un entorno ruidoso, un cambio chico en `Q` puede cambiar la acción greedy de un estado. Compará el valor final con el de la policy óptima calculada en la clase 163.

### 5. De la tabla a la red

Una tabla de 16×4 entra en memoria. Con una pantalla de píxeles casi nunca verías dos veces el mismo estado. **DQN** reemplaza la tabla por una red que recibe el estado y devuelve un `Q` por acción, y minimiza la distancia entre `Q(s,a)` y el objetivo. Eso agrega dos problemas:

- **Datos correlacionados:** transiciones seguidas se parecen mucho. El *replay buffer* guarda miles y muestrea al azar.
- **Objetivo móvil:** si el objetivo se calcula con la misma red que estás ajustando, cada paso mueve también la meta. La *target network* es una copia congelada que se sincroniza cada `N` pasos.

![Flujo de DQN: entorno, replay buffer, red principal y red objetivo](img/dqn-flujo.svg)

El buffer y el objetivo se ven así en NumPy:

```python
from collections import deque
import numpy as np

buffer = deque(maxlen=3)                  # chico para ver que lo viejo se descarta
for t in range(5):
    buffer.append((t, 1.0, t == 4))       # (paso, recompensa, terminated)
print("en memoria:", [tr[0] for tr in buffer])

r = np.array([1.0, 1.0])
terminated = np.array([False, True])
q_next_target = np.array([[2.0, 3.0], [4.0, 5.0]])   # salida de la red congelada
y = r + 0.99 * (1 - terminated) * q_next_target.max(axis=1)
print("objetivos:", y.round(2))
```

Fijate en `terminated`: en Gymnasium, `truncated` significa que se cortó, por ejemplo por tiempo, pero el estado siguiente todavía tenía futuro, así que se sigue haciendo bootstrap.

En código de librería (no ejecutado acá), el paso de entrenamiento tiene esta forma:

```text
with tf.GradientTape() as tape:
    q = tf.reduce_sum(red(s) * tf.one_hot(a, n_acciones), axis=1)
    perdida = tf.reduce_mean(tf.square(objetivo - q))   # objetivo: de red_objetivo
grads = tape.gradient(perdida, red.trainable_variables)
optimizador.apply_gradients(zip(grads, red.trainable_variables))
```

### 6. El sesgo del máximo

Si las acciones valen todas 0 pero tus estimaciones tienen ruido, el máximo de esas estimaciones tiende a ser positivo. **Double DQN** elige la acción con una estimación y la evalúa con otra.

```python
import numpy as np

rng = np.random.default_rng(0)
q1 = rng.normal(0, 1, (100_000, 4))       # el valor verdadero es 0 en las 4 acciones
q2 = rng.normal(0, 1, (100_000, 4))       # segunda estimación independiente

simple = q1.max(axis=1).mean()
doble = q2[np.arange(len(q1)), q1.argmax(axis=1)].mean()
print(round(float(simple), 2), round(float(doble), 2))
```

El primero queda cerca de `1.03` y el segundo cerca de `0`. En DQN las dos redes no son independientes, así que Double DQN **reduce** el sesgo, no garantiza eliminarlo.

### 7. Diagnóstico, cuándo usarlo y qué sigue

| Si ves... | Revisá... |
|---|---|
| `Q` crece muy por encima del retorno posible | Estados terminales, frecuencia de sincronización y `η`. |
| Recompensa que mejora y se derrumba | Buffer chico, `η` alto u objetivo sin congelar. |
| Nunca encuentra el premio | `ε` cae demasiado rápido. |

Con +1 por paso y `γ = 0.99`, el retorno descontado no puede superar `1 / (1 − 0.99) = 100`. Si en CartPole ves `Q` de miles, algo diverge.

Usá la versión tabular con pocos estados discretos y DQN con estados grandes y **acciones discretas**. Con acciones continuas, el `max` se vuelve otro problema de optimización. La **clase 165** presenta actor-critic, PPO y SAC.

### Practicá antes de los ejercicios

1. `Q = 1`, `r = 0`, `max Q(s') = 3`, `γ = 0.9`, `α = 0.5`. ¿Nuevo valor?
2. La misma transición, pero terminal. ¿Nuevo valor?
3. ¿Qué hace la policy con `ε = 1`?
4. ¿Por qué conviene evaluar el agente sin exploración?

**Respuestas**

1. Objetivo 2.7; `1 + 0.5·1.7 = 1.85`.
2. Objetivo 0; `1 + 0.5·(−1) = 0.5`.
3. Actúa totalmente al azar.
4. Porque si no, medís la mezcla con acciones aleatorias, no lo que aprendió.

### Ideas para llevarte

- TD corrige estimaciones con otras estimaciones, paso a paso.
- Q-learning aprende sobre la policy greedy aunque explore.
- DQN se estabiliza con replay buffer y target network.
- `terminated` y `truncated` no son lo mismo para el objetivo.
- El `max` sobre estimaciones ruidosas sobreestima.

## 📖 Definiciones y características

- **Q-value `Q(s, a)`**: expected return tras tomar `a` desde `s`.
- **Bootstrap**: update usando estimación actual (sin esperar fin de episodio).
- **Off-policy**: aprende sobre policy óptima aunque exploración sea ε-greedy.
- **Replay buffer**: almacena experiencias para muestrear al azar y reducir la correlación (no los vuelve iid).
- **Target network `Q'`**: copia de Q usada para calcular el target. Actualizada cada N steps.
- **ε-greedy**: balance exploration vs exploitation.

## 📂 Dataset / recursos

- FrozenLake (tabular).
- CartPole (DQN).
- Librerías: `gymnasium`, `tensorflow`, `keras`, `numpy`.

## 🧪 Ejercicios

1. **Q-learning tabular**: en FrozenLake, mantener `Q[s, a]` numpy array. Update con ε-greedy. Reportar success rate tras 5000 episodios.
2. **DQN básico**: red `Dense(64) → Dense(64) → Dense(2)` para CartPole. Sin replay buffer ni target network → ver inestabilidad.
3. **Replay buffer**: `from collections import deque; buffer = deque(maxlen=10_000)`. Sample batch=32 random.
4. **Target network**: copiar `Q.weights` cada 100 steps a `Q_target`.
5. **ε decay**: empezar ε=1.0, decaer linealmente a 0.01 en 10 000 steps.

## 📝 Homework verificable

DQN sobre CartPole-v1:

1. Red `Dense(64, relu) → Dense(64, relu) → Dense(2)`.
2. Replay buffer 50 000, batch 64.
3. Target network sync cada 100 steps.
4. ε: linear decay 1.0 → 0.05 sobre 10 000 steps.
5. Train hasta `mean_reward(100 episodios) ≥ 195`.

**Criterio de aceptación**: alcanza ≥ 195 (meta de la clase; el `reward_threshold` de CartPole-v1 es 475) en ≤ 500 episodios; gráfico de return promedio muestra convergencia.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Q values explotan | Sin target network, bootstrap inestable. **Fix**: target network. |
| Convergencia lenta | Replay buffer muy chico o batch muy chico. **Fix**: ≥ 50k buffer, batch 64. |
| No explora → policy subóptima | ε muy chico desde el inicio. **Fix**: ε=1.0 al principio, decay gradual. |
| `done` confundido con `truncated` | Gymnasium 5-tuple. **Fix**: tratar `terminated`, no `truncated`, como done para el target. |
| OOM con Atari | Stacks de 4 frames + buffer enorme. **Fix**: guardar frames en `uint8` sin duplicarlos, o un buffer más chico o en disco. |

## ❓ Preguntas frecuentes

**❓ ¿DQN supera Q-learning tabular cuándo?**

Cuando state space es enorme (continuous o pixels). Para FrozenLake (16 states), tabular gana.

**❓ ¿Variantes de DQN?**

- **Double DQN** (van Hasselt 2016): reduce overestimación.
- **Dueling DQN** (Wang 2016): separa `V` y advantage.
- **Prioritized Experience Replay**: sampleo no uniforme.
- **Rainbow** (Hessel 2018): combina todas.

**❓ ¿DQN vs Policy Gradient?**

DQN: off-policy, sample-efficient, action space discreto. PG (PPO): on-policy, más estable, action space continuo. Ambos en el zoo moderno.

**❓ ¿Por qué replay buffer rompe la correlación temporal?**

Sin él, transitions consecutivas están correlacionadas → batches muy parecidos entre sí → actualizaciones inestables.

**❓ ¿Cuál env empezar?**

CartPole para entender. LunarLander para algo más complejo. Atari para serio (requiere días).

## 🔗 Referencias

- Géron, **cap. 18** — *Q-Learning* y *Deep Q-Learning*.
- Watkins (1989), *Learning from Delayed Rewards* (PhD thesis).
- Mnih et al. (2015), *Human-level control through deep reinforcement learning*, Nature — DQN paper.
- van Hasselt et al. (2016), *Deep Reinforcement Learning with Double Q-learning*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-164-td-learning-q-learning-deep-q-networks-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-164-td-learning-q-learning-deep-q-networks-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 165 — RL moderno: A3C, PPO, SAC (vista general)](../165-rl-moderno-a3c-ppo-sac-vista-general/README.md)
