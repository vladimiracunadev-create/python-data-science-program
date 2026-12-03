# Clase 161 — RL: aprendizaje por recompensa, Gymnasium (Farama)

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 18** § *Introduction to Reinforcement Learning* + docs Gymnasium. ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Entender el paradigma de **Reinforcement Learning** — un **agente** interactúa con un **environment**, observa **states**, toma **actions**, recibe **rewards**, y aprende una **policy** que maximiza recompensa acumulada. Conocer **Gymnasium** (Farama Foundation, fork del antiguo OpenAI Gym que dejó de mantenerse en 2022) — la librería estándar de environments para benchmarks.

> **Nota**: el nombre "OpenAI Gym" es histórico. Desde 2022, OpenAI dejó de mantenerlo y la **Farama Foundation** tomó el relevo creando **Gymnasium** — drop-in replacement con mejor mantenimiento.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Definir los 5 componentes RL: agent, environment, state, action, reward.
- Usar `gymnasium`: `env = gym.make('CartPole-v1'); obs, _ = env.reset(); obs, reward, terminated, truncated, info = env.step(action)`.
- Implementar un policy random como baseline.
- Reconocer la diferencia entre **on-policy** (PPO, A2C) y **off-policy** (DQN, SAC).
- Saber dónde RL es apropiado (juegos, robótica, navegación) vs donde no (clasificación, regresión típicas).

## 🗺️ Temas

- Bloque básico: state → action → reward → next_state.
- Episodic vs continuous tasks.
- Discrete vs continuous action spaces.
- Discount factor γ: balance entre recompensa inmediata y futura.
- Gymnasium API estándar (`reset`, `step`).
- Environments populares: CartPole, MountainCar, Atari, MuJoCo, BipedalWalker.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Agente | Quien decide. |
| Entorno | Lo que responde a las decisiones. |
| Observación | Lo que el agente ve del estado. |
| Recompensa | Número que dice cuán bueno fue el paso. |
| Política | Regla que elige la acción. |
| Episodio | Una partida desde `reset` hasta el final. |
| Retorno | Suma de recompensas futuras, con descuento. |

**Recorrido de la lección:** el problema → la intuición → retorno a mano → la interfaz `reset`/`step` → comparar políticas → diagnóstico → práctica.

### 1. El problema

En aprendizaje supervisado, cada ejemplo trae la respuesta. Al equilibrar un palo sobre un carrito nadie dice cuál era la acción correcta: solo sabés, quizá muchos pasos después, que se cayó.

### 2. La intuición

Es aprender a andar en bicicleta: probás, el resultado llega con demora y tus acciones cambian las situaciones que vas a ver después. Esas dos cosas (feedback demorado y datos que dependen de tu conducta) distinguen al RL.

![Ciclo entre agente y entorno con acción, observación y recompensa](img/ciclo-rl.svg)

### 3. El retorno a mano

`G_t = r_t + γ·G_{t+1}`. Con recompensas `[0, 0, 10]` y `γ = 0.9`, de atrás hacia adelante: `10`, luego `0 + 0.9·10 = 9`, luego `8.1`.

```python
import numpy as np

def retornos(recompensas, gamma):
    G, salida = 0.0, []
    for r in reversed(recompensas):     # de atrás hacia adelante
        G = r + gamma * G
        salida.append(round(float(G), 3))
    return salida[::-1]

print(retornos([1, 1, 1], 0.9))
print(retornos([0, 0, 10], 0.9))
print(retornos([0, 0, 10], 0.5))
```

Con `γ = 0.5` el primer paso vale apenas 2.5: un agente con `γ` bajo es "impaciente".

![Retorno de cada paso para dos valores de gamma](img/descuento.svg)

### 4. La interfaz de un entorno

Gymnasium **no está instalado** donde se prepararon estos ejemplos. Para poder ejecutar, escribimos una réplica mínima de la física de CartPole con la misma forma de la API. Es un sustituto didáctico: no esperes resultados idénticos a los de la librería.

```python
class CartPole:
    """Réplica mínima de la física de CartPole, con la forma de la API de Gymnasium."""

    def reset(self, seed=None):
        self.rng = np.random.default_rng(seed)
        self.s = self.rng.uniform(-0.05, 0.05, 4)   # x, v, ángulo, vel. angular
        self.t = 0
        return self.s.copy(), {}

    def step(self, accion):
        x, v, th, w = self.s
        fuerza = 10.0 if accion == 1 else -10.0
        cos, sen = np.cos(th), np.sin(th)
        tmp = (fuerza + 0.05 * w ** 2 * sen) / 1.1
        ac_th = (9.8 * sen - cos * tmp) / (0.5 * (4 / 3 - 0.1 * cos ** 2 / 1.1))
        ac_x = tmp - 0.05 * ac_th * cos / 1.1
        self.s = self.s + 0.02 * np.array([v, ac_x, w, ac_th])
        self.t += 1
        terminated = bool(abs(self.s[0]) > 2.4 or abs(self.s[2]) > np.radians(12))
        truncated = self.t >= 500
        return self.s.copy(), 1.0, terminated, truncated, {}
```

La observación tiene cuatro números: posición, velocidad, ángulo y velocidad angular. Las acciones son dos: empujar a la izquierda (0) o a la derecha (1). Cada paso da recompensa 1, así que el retorno sin descuento es la duración.

`terminated` significa que la tarea llegó a un final propio (se cayó o salió de la pista). `truncated` significa que se cortó por tiempo. La diferencia importa al aprender: en un corte por tiempo todavía había futuro.

Con la librería real (no se ejecutó):

```text
import gymnasium as gym
env = gym.make("CartPole-v1")
obs, info = env.reset(seed=42)
obs, reward, terminated, truncated, info = env.step(env.action_space.sample())
env.close()
```

### 5. Comparar políticas, empezando por el azar

Antes de entrenar nada, medí líneas base con **muchos** episodios y las mismas semillas.

```python
politicas = {
    "azar": lambda obs, rng: int(rng.integers(2)),
    "siempre derecha": lambda obs, rng: 1,
    "ángulo": lambda obs, rng: int(obs[2] > 0),
    "ángulo + velocidad": lambda obs, rng: int(obs[2] + obs[3] > 0),
}

def episodio(env, politica, seed):
    obs, info = env.reset(seed=seed)
    rng = np.random.default_rng(seed + 1000)
    total, fin = 0.0, False
    while not fin:
        obs, r, terminated, truncated, info = env.step(politica(obs, rng))
        total += r
        fin = terminated or truncated
    return total

env = CartPole()
for nombre, politica in politicas.items():
    R = [episodio(env, politica, s) for s in range(100)]
    print(f"{nombre}: media {np.mean(R):.1f}  desvío {np.std(R):.1f}  máx {max(R):.0f}")
```

| Política (100 episodios, réplica) | Media | Desvío |
|---|---|---|
| Azar | 22.2 | 12.6 |
| Siempre derecha | 9.3 | 0.8 |
| Según el ángulo | 41.0 | 8.6 |
| Ángulo + velocidad angular | 493.1 | 30.9 |

![Duración media de cuatro políticas en la réplica de CartPole](img/politicas.svg)

La regla "empujar hacia el lado al que se inclina" casi duplica al azar, pero no mantiene el palo. Sumar la velocidad angular, es decir, mirar **hacia dónde va**, llega cerca del máximo de 500. La información que usa la política pesa mucho, y una heurística simple puede ser un rival serio para un algoritmo.

Un solo episodio engaña: con azar hubo uno que llegó a 80.

### 6. Dónde encaja cada algoritmo

| Distinción | Significado |
|---|---|
| On-policy (A2C, PPO) | Aprende de datos generados por la política actual (o muy reciente). |
| Off-policy (DQN, SAC) | Puede reutilizar experiencia de políticas anteriores. |
| Acciones discretas | Un conjunto finito, como en CartPole. |
| Acciones continuas | Valores reales, como un torque. |

RLHF usa algoritmos de RL para ajustar LLMs con un modelo de recompensa. **DPO** (clase 150) parte de preferencias del mismo tipo, pero optimiza una loss supervisada, sin bucle de RL.

### 7. Diagnóstico, cuándo usarlo y puente

| Señal | Qué revisar |
|---|---|
| El agente no supera al azar | Recompensa mal definida o pocas interacciones. |
| Recompensa alta y conducta absurda | La recompensa premia un atajo. |
| Resultados que cambian mucho | Corré varias semillas y mostrá la dispersión. |
| Error al desempaquetar `step` | Código escrito para la API vieja de 4 valores. |

**Usalo** si hay decisiones encadenadas, un entorno donde probar (idealmente un simulador) y una recompensa medible. **No lo uses** si ya tenés la respuesta correcta por ejemplo, o si explorar en el sistema real es peligroso o caro.

En la **clase 162** se deja de escribir la regla a mano: **policy gradients** ajusta los parámetros de una política según los retornos.

### Practicá antes de los ejercicios

1. Con `γ = 0.9` y recompensas `[1, 1, 1]`, ¿cuánto vale `G_0`?
2. Un episodio se corta a los 500 pasos. ¿`terminated` o `truncated`?
3. ¿Por qué usar las mismas semillas al comparar políticas?
4. ¿Qué diferencia hay entre recompensa y retorno?

**Respuestas**

1. `1 + 0.9 + 0.81 = 2.71`.
2. `truncated`.
3. Para que las diferencias vengan de la política y no de condiciones iniciales distintas.
4. La recompensa es de un paso; el retorno acumula las futuras.

### Ideas para llevarte

- El agente genera sus propios datos al actuar.
- El retorno, no la recompensa inmediata, es lo que se maximiza.
- Medí azar y heurísticas antes de entrenar.
- `terminated` y `truncated` no son lo mismo.

## 📖 Definiciones y características

- **Policy π(a|s)**: la estrategia — distribución sobre acciones dado state.
- **Trajectory / episode**: secuencia `(s_0, a_0, r_0, s_1, a_1, ...)` hasta done.
- **Return**: suma de recompensas futuras `G_t = Σ γ^k r_{t+k}`.
- **Value function `V(s)`**: expected return desde s siguiendo π.
- **Q-function `Q(s, a)`**: expected return tras tomar `a` desde `s`.
- **Gymnasium step**: devuelve 5-tuple `(obs, reward, terminated, truncated, info)` (Gym original devolvía 4 — `done` combinaba terminated/truncated).
- **Action space**: `Discrete(N)` o `Box(low, high, shape)`.

## 📂 Dataset / recursos

- `gymnasium` library (`pip install gymnasium`).
- Environments built-in: `CartPole-v1`, `LunarLander-v3`, `MountainCar-v0`.
- Librerías: `gymnasium`, `numpy`, `matplotlib`.

## 🧪 Ejercicios

1. **Entorno básico**: `env = gym.make('CartPole-v1', render_mode='human')`. Correr 10 episodios con acciones random; reportar duración promedio.
2. **Estructura del state**: imprimir `env.observation_space` y `env.action_space` para CartPole, MountainCar, LunarLander.
3. **Policy heurística**: para CartPole, action = `0 if pole_angle < 0 else 1` (empujar hacia el lado de la inclinación). Comparar contra random.
4. **Return discounted**: calcular `G_t = Σ γ^k r_{t+k}` con γ=0.99 sobre un episodio.
5. **Render**: usar `render_mode='rgb_array'` y guardar frames para crear un gif.

## 📝 Homework verificable

Sobre CartPole-v1:

1. Implementar 3 policies: random, heurística simple, "siempre derecha".
2. Correr 100 episodios de cada; reportar return promedio y desviación.
3. Verificar que heurística supera random.

**Criterio de aceptación**: random ≈ 20 steps; la heurística por ángulo ≈ 40 (claramente mejor que random); "siempre derecha" muere rápido. Opcional: sumando la velocidad angular se superan los 80.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `gym.make(...)` deprecated warning | Estás usando el viejo OpenAI Gym. **Fix**: `pip install gymnasium` y `import gymnasium as gym`. |
| `env.step(action)` devuelve 4 valores | Gym viejo. Gymnasium devuelve 5. **Fix**: actualizar. |
| `env.reset()` devuelve un solo valor en tutoriales viejos | Gym pre-2022 devolvía `obs`. Gymnasium devuelve `(obs, info)`. **Fix**: `obs, _ = env.reset()`. |
| Render no muestra ventana | `render_mode` no especificado al crear env. **Fix**: `gym.make(..., render_mode='human')`. |
| Atari environments fail | Requieren `pip install "gymnasium[atari]"` (en versiones anteriores a la 1.0, también el extra `accept-rom-license`). |

## ❓ Preguntas frecuentes

**❓ ¿RL vs supervised?**

Supervised: aprende `f(x) = y` con labels. RL: aprende `π(s) = a` con feedback indirecto (rewards). Más cercano a humanos pero más difícil.

**❓ ¿Cuándo RL?**

Juegos (AlphaGo), robótica, navegación, sistemas de recomendación con feedback de usuarios. NO para clasificación / regresión típicas.

**❓ ¿Gymnasium o RLlib o Stable-Baselines?**

Gymnasium = environments. **Stable-Baselines3** (PyTorch) o **RLlib** (Ray) = algoritmos. Estándar 2026: SB3 para experimentos, RLlib para producción a escala.

**❓ ¿RL con LLMs?**

Sí — RLHF aplica RL a LLMs; DPO (clase 150) usa preferencias del mismo tipo sin bucle de RL.

**❓ ¿Cuánto cuesta entrenar?**

CartPole: 1 minuto. Atari: horas-días. AlphaGo: semanas en cluster. RL es **muy costoso** en datos (interacciones).

## 🔗 Referencias

- Géron, **cap. 18** — *Reinforcement Learning*.
- Sutton & Barto (2018), *Reinforcement Learning: An Introduction* (2nd ed.) — biblia del RL.
- [Gymnasium docs](https://gymnasium.farama.org/).
- [Stable-Baselines3 docs](https://stable-baselines3.readthedocs.io/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-161-rl-aprendizaje-por-recompensa-openai-gymnasium-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-161-rl-aprendizaje-por-recompensa-openai-gymnasium-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 162 — Policy gradients](../162-policy-gradients/README.md)
