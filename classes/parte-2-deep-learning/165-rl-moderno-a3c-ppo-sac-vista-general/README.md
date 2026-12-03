# Clase 165 — RL moderno: A3C, PPO, SAC (vista general)

> Parte: **2 — Deep Learning** · Fuente: papers A3C (Mnih 2016), PPO (Schulman 2017), SAC (Haarnoja 2018) + docs Stable-Baselines3. ⏱️ Duración estimada: **65 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Vista general (sin implementación desde cero) de los **3 algoritmos modernos de RL**: **A3C** (Asynchronous Advantage Actor-Critic), **PPO** (Proximal Policy Optimization — el default industrial), y **SAC** (Soft Actor-Critic — off-policy, continuous actions). Saber cuál elegir y cómo usarlos con **Stable-Baselines3**.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Diferenciar **on-policy** (A3C, PPO) de **off-policy** (SAC, DQN).
- Reconocer la idea de **Actor-Critic**: dos redes — actor (policy) + critic (value).
- Entender el **clipped objective de PPO**: quita el incentivo a que el ratio con la policy anterior salga de `[1-ε, 1+ε]` (no es un límite estricto) → estabilidad.
- Usar Stable-Baselines3: `PPO('MlpPolicy', env).learn(total_timesteps=100_000)`.
- Elegir: PPO para discreto/continuo, on-policy. SAC para continuo, off-policy, sample-efficient.

## 🗺️ Temas

- Actor-Critic: actor da policy, critic da `V(s)`. Advantage = `G - V(s)`.
- A3C: async + advantage actor-critic. Paralelización con multiples workers.
- A2C: variante sincrónica (más simple).
- PPO: clipped surrogate objective.
- SAC: actor-critic off-policy + entropy regularization.
- Stable-Baselines3 como librería estándar.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Actor | La red que elige acciones (la policy). |
| Critic | La red que estima cuánto vale un estado o una acción. |
| Advantage (`A`) | Cuánto mejor resultó una acción respecto de lo esperado. |
| Ratio | `π_nueva(a∣s) / π_vieja(a∣s)`: cuánto cambió la probabilidad de esa acción. |
| Entropía | Medida de cuán repartida está la policy entre acciones. |

**Recorrido de la lección:** el problema → actor-critic → GAE a mano → el recorte de PPO → la entropía de SAC → Stable-Baselines3 → elección y diagnóstico → práctica.

### 1. El problema que resuelve

REINFORCE (clase 162) es ruidoso y necesita episodios completos; una actualización grande puede arruinar la policy y, con ella, los datos que se juntan después. DQN (clase 164) reutiliza datos, pero pide acciones discretas. A3C, PPO y SAC atacan esos límites de formas distintas.

### 2. La intuición: actor y crítico

Un actor ensaya y un director le dice "eso fue mejor que lo que venías haciendo" o "peor". El director no necesita esperar al final de la obra. En RL, el **critic** da esa referencia (es un baseline aprendido) y el **actor** ajusta sus probabilidades en la dirección del advantage.

![Actor y critic conectados con el entorno mediante estados, acciones y advantage](img/actor-critic.svg)

- **A3C:** varios *workers* juntan experiencia en paralelo y actualizan parámetros compartidos de forma asíncrona. **A2C** es la variante sincrónica: espera a todos y actualiza una vez.
- **PPO:** on-policy; reutiliza cada lote durante varias pasadas, frenando los cambios grandes.
- **SAC:** off-policy; usa replay buffer y premia que la policy conserve aleatoriedad.

### 3. Advantage con GAE, a mano

El error TD de un paso es `δ_t = r_t + γ·V(s_{t+1}) − V(s_t)`. **GAE** suma esos errores con un peso `γλ`: `A_t = δ_t + γλ·A_{t+1}`. Con `λ = 0` queda solo el paso siguiente (poco ruido, depende mucho del critic); con `λ = 1`, el retorno completo menos `V` (más ruido).

Tres pasos con recompensa 1, `V = [2, 1.5, 1]`, final terminal, `γ = 0.9`, `λ = 0.5`:

- `δ₂ = 1 + 0 − 1 = 0`
- `δ₁ = 1 + 0.9·1 − 1.5 = 0.4`
- `δ₀ = 1 + 0.9·1.5 − 2 = 0.35`
- `A₂ = 0`, `A₁ = 0.4`, `A₀ = 0.35 + 0.45·0.4 = 0.53`

```python
import numpy as np

def gae(r, v, gamma=0.9, lam=0.5):
    v = np.append(v, 0.0)                 # estado terminal: vale 0
    A, salida = 0.0, []
    for t in reversed(range(len(r))):
        delta = r[t] + gamma * v[t + 1] - v[t]
        A = delta + gamma * lam * A
        salida.append(A)
    return np.array(salida[::-1])

for lam in (0.0, 0.5, 1.0):
    print(lam, gae([1, 1, 1], [2, 1.5, 1], lam=lam).round(3))
```

### 4. El recorte de PPO

PPO maximiza `min(ratio·A, clip(ratio, 1−ε, 1+ε)·A)`. Con `ε = 0.2`:

```python
import numpy as np

eps = 0.2
for A in (1.0, -1.0):
    for ratio in (0.5, 1.0, 1.5):
        objetivo = min(ratio * A, np.clip(ratio, 1 - eps, 1 + eps) * A)
        print(f"A={A:+.0f} ratio={ratio} objetivo={objetivo:+.2f}")
```

![Objetivo recortado de PPO en función del ratio para advantage positivo y negativo](img/ppo-clip.svg)

Leé las dos curvas:

- Con `A > 0`, a partir de `ratio = 1.2` el objetivo queda plano: ya no se gana nada por subir más esa probabilidad.
- Con `A < 0`, es plano por debajo de `0.8`: no se premia seguir bajándola.
- Del lado que **empeora** las cosas no se recorta, así el gradiente puede corregir.

El recorte **quita el incentivo**, no impone un límite duro: como los parámetros se comparten entre estados, un ratio puede salirse igual del intervalo.

Veámoslo en un problema mínimo de un estado con dos acciones, repitiendo muchas pasadas sobre el mismo lote:

```python
import numpy as np

def pasadas(recortar, n=50, eta=0.2):
    theta, p_vieja = 0.0, 0.5
    for _ in range(n):                     # el lote dice: la acción 1 tuvo A = +1
        p = 1 / (1 + np.exp(-theta))
        if recortar and p / p_vieja > 1.2:  # zona plana: gradiente cero
            break
        theta += eta * p * (1 - p) / p_vieja
    return 1 / (1 + np.exp(-theta))

print("sin recorte:", round(float(pasadas(False)), 3))
print("con recorte:", round(float(pasadas(True)), 3))
```

Sin freno, un solo lote empuja la probabilidad cerca del extremo; con recorte se detiene poco después de pasar `0.6` (`0.5·1.2`).

### 5. La entropía de SAC

SAC maximiza retorno **más** `α` por la entropía. Para acciones discretas y valores `Q` fijos, ese objetivo tiene como solución `softmax(Q/α)`; sirve para ver el efecto de `α`, aunque SAC se usa habitualmente con acciones continuas.

```python
import numpy as np

Q = np.array([1.0, 2.0, 3.0])
for alpha in (0.1, 1.0, 10.0):
    z = np.exp((Q - Q.max()) / alpha)
    p = z / z.sum()
    H = -np.sum(p * np.log(p + 1e-12))
    print(f"alpha={alpha:4}: probs={p.round(3)} entropía={H:.2f}")
```

Con `α` chico la policy casi siempre elige la mejor; con `α` grande reparte. SAC además suele entrenar dos critics y tomar el mínimo para frenar la sobreestimación.

### 6. Stable-Baselines3

Este bloque requiere `stable-baselines3` y Gymnasium, que no se ejecutaron acá:

```text
from stable_baselines3 import PPO
from stable_baselines3.common.env_util import make_vec_env
from stable_baselines3.common.evaluation import evaluate_policy

envs = make_vec_env("CartPole-v1", n_envs=8)        # juntar datos en paralelo
modelo = PPO("MlpPolicy", envs, seed=0, verbose=1)
modelo.learn(total_timesteps=100_000)
media, desvio = evaluate_policy(modelo, make_vec_env("CartPole-v1"), n_eval_episodes=20)
```

Evaluá en un entorno aparte y con varias semillas: una sola corrida de RL puede engañar. Stable-Baselines3 trae A2C (no A3C), PPO y SAC.

### 7. Cuál elegir, diagnóstico y qué sigue

| Situación | Punto de partida |
|---|---|
| Acciones discretas, simulador barato | PPO (o DQN) |
| Acciones continuas, cada interacción cuesta | SAC |
| Querés entender actor-critic | A2C |

Si PPO se derrumba, revisá la tasa de aprendizaje, la divergencia KL entre policies y la fracción de ratios recortados. Si el critic explica poco los retornos, el advantage es ruidoso. No uses RL cuando tenés etiquetas correctas: es un problema supervisado.

En la **clase 166** cambia el foco: cómo poner un modelo entrenado a responder pedidos.

### Practicá antes de los ejercicios

1. `ratio = 1.4`, `A = 2`, `ε = 0.2`: ¿cuánto vale el objetivo recortado?
2. ¿Qué aporta el critic que REINFORCE sin baseline no tiene?
3. ¿Por qué PPO no usa un replay buffer enorme de policies viejas?
4. ¿Qué pasa en SAC si `α` es muy grande?

**Respuestas**

1. `min(2.8, 1.2·2) = 2.4`.
2. Una referencia del valor esperado, que reduce la varianza y permite no esperar al final.
3. Porque es on-policy: sus datos deben venir de una policy cercana a la actual.
4. La policy queda demasiado aleatoria y aprovecha poco lo aprendido.

### Ideas para llevarte

- El actor decide, el critic juzga.
- `λ` en GAE regula el equilibrio entre ruido y sesgo.
- PPO recorta el incentivo a alejarse de la policy que generó los datos.
- SAC premia retorno y entropía, y reutiliza experiencia.
- Compará algoritmos con varias semillas y el mismo presupuesto.

## 📖 Definiciones y características

- **Actor**: red de policy `π_θ(a|s)`.
- **Critic**: red de valor `V_φ(s)` o `Q_φ(s,a)`.
- **Advantage `A(s, a)`**: cuán mejor es `a` que el promedio.
- **GAE (Generalized Advantage Estimation)**: estimador robusto del advantage usado en PPO.
- **PPO clip**: `min(ratio · A, clip(ratio, 1-ε, 1+ε) · A)` con `ratio = π_new/π_old`.
- **SAC entropy bonus**: `H(π)` se maximiza junto al return → exploración natural.

## 📂 Dataset / recursos

- LunarLander, CartPole, Pendulum.
- Librerías: `gymnasium`, `stable-baselines3` (`pip install stable-baselines3[extra]`).

## 🧪 Ejercicios

1. **PPO con SB3**: `from stable_baselines3 import PPO; model = PPO('MlpPolicy', 'CartPole-v1', verbose=1); model.learn(50_000)`. Evaluar.
2. **SAC en Pendulum**: `SAC('MlpPolicy', 'Pendulum-v1').learn(20_000)`.
3. **Comparar**: PPO vs SAC en LunarLander con `continuous=True` (SAC requiere acciones continuas); reportar return y sample efficiency.
4. **TensorBoard**: `PPO(..., tensorboard_log='./tb/')` y ver curvas.
5. **Custom callback**: `EvalCallback` para evaluar cada N steps y guardar mejor modelo.

## 📝 Homework verificable

Entrenar PPO en LunarLander-v3:

1. `PPO('MlpPolicy', 'LunarLander-v3', verbose=1, tensorboard_log='./tb/')`.
2. `model.learn(total_timesteps=500_000)`.
3. Evaluar 100 episodios; reportar mean reward.

**Criterio de aceptación**: mean reward ≥ 200 (problema resuelto); TensorBoard muestra curva ascendente.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| PPO no converge | LR alto o env muy complejo. **Fix**: `learning_rate=3e-4` (default), `n_steps=2048`, batch_size=64. |
| SAC en discrete actions | SAC es continuous. **Fix**: PPO o DQN para discreto. |
| Reward "stuck" en ~0 | El env tal vez no es resoluble con MLP. **Fix**: probar otra policy network. |
| Training muy lento | Pocos parallel envs. **Fix**: `make_vec_env('CartPole-v1', n_envs=8)`. |
| Modelo guardado no carga | Versión de SB3 incompatible. **Fix**: `model = PPO.load('m')` con misma versión. |

## ❓ Preguntas frecuentes

**❓ ¿PPO o SAC?**

- PPO: discreto o continuo, on-policy, más estable, default industrial.
- SAC: continuo, off-policy, sample-efficient.
- Estándar: PPO primero; SAC si necesitás más sample efficiency.

**❓ ¿Cuántos steps?**

CartPole: 50k. LunarLander: 500k. Atari: 10M+. Robótica MuJoCo: 1M-10M.

**❓ ¿RL para LLM (RLHF)?**

PPO es el algoritmo clásico de RLHF. DPO (clase 150) es una alternativa más simple, muy usada.

**❓ ¿Cuándo NO usar RL?**

Si el problema es supervised (clasificación, regresión), no uses RL. RL es sample-inefficient y caro.

**❓ ¿Hyperparameter tuning?**

Optuna sobre SB3 o `rl_zoo3` que tiene hyperparams pre-tuneados para muchos envs.

## 🔗 Referencias

- Mnih et al. (2016), *Asynchronous Methods for Deep Reinforcement Learning (A3C)*, ICML.
- Schulman et al. (2017), *PPO*.
- Haarnoja et al. (2018), *Soft Actor-Critic*, ICML.
- [Stable-Baselines3 docs](https://stable-baselines3.readthedocs.io/).
- Sutton & Barto, capítulos avanzados.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-165-rl-moderno-a3c-ppo-sac-vista-general-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-165-rl-moderno-a3c-ppo-sac-vista-general-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 166 — TF Serving + gRPC (+ ONNX, TensorRT, vLLM/TGI)](../166-tf-serving-grpc/README.md)
