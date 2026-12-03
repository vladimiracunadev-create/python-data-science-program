# Clase 162 — Policy gradients

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 18** § *Policy Gradients* + Sutton & Barto, cap. 13. ⏱️ Duración estimada: **70 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Implementar **policy gradient** —**REINFORCE** (Williams 1992)—: parametrizar la policy con una red neuronal `π_θ(a|s)`, optimizar directamente la expected return via gradiente. Es el método más simple de RL que usa redes y la base conceptual de PPO/A2C/A3C (clase 165).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Definir la policy como red `state → softmax(actions)`.
- Calcular el gradiente REINFORCE: `∇θ J = E[∇θ log π_θ(a|s) · G_t]`.
- Implementar el training loop: rollout → calcular returns → gradient ascent.
- Aplicar **baseline** (substraer `V(s)` de `G_t`) para reducir varianza.
- Reconocer la limitación: alta varianza, lento (motiva A2C/PPO).

## 🗺️ Temas

- Expected return `J(θ) = E_π[G]`.
- Policy gradient theorem: `∇θ J = E[∇θ log π · Q]`.
- REINFORCE algorithm: rollout completo + apply gradient.
- Baseline para reducir varianza.
- Discounted returns con γ.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Estado (`s`) | Lo que el agente observa antes de decidir. |
| Policy (`π`) | La regla que da la probabilidad de cada acción en cada estado. |
| Parámetros (`θ`) | Los pesos que definen la policy y que se aprenden. |
| Retorno (`G_t`) | Suma descontada de recompensas desde el paso `t` hasta el final. |
| Baseline (`b`) | Referencia que se resta al retorno para medir "mejor o peor de lo habitual". |

**Recorrido de la lección:** el problema → la intuición → un paso a mano → retornos → baseline → un REINFORCE completo en NumPy → diagnóstico → práctica.

### 1. El problema que resuelve

En la clase 161 viste el ciclo observar, actuar, recibir recompensa. Falta saber **cómo mejorar** la regla que elige las acciones. En aprendizaje supervisado hay una etiqueta que dice cuál era la respuesta correcta; acá no. Solo sabés que, después de una serie de acciones, te fue bien o mal. Policy gradient ajusta directamente las probabilidades de la policy usando ese resultado.

### 2. La intuición

Pensá en alguien que aprende a tirar al aro. Prueba distintas formas, y las que terminan en canasta las repite más seguido. No necesita un modelo físico del balón: le alcanza con **subir la probabilidad de lo que salió bien** y bajar la de lo que salió mal.

Con redes, la policy recibe el estado y devuelve probabilidades (softmax). La acción se **sortea**: esa aleatoriedad es la exploración.

### 3. El mecanismo, a mano

Dos acciones, preferencias `θ = [0, 0]`. El softmax da `π = [0.5, 0.5]`. Se sortea la acción 1 (se numeran 0 y 1) y el retorno es `G = 1`.

1. El gradiente de `log π(a)` respecto de las preferencias es `one_hot(a) − π = [−0.5, 0.5]`.
2. Se multiplica por el retorno: `[−0.5, 0.5] · 1`.
3. Se **sube** por el gradiente con `η = 0.1`: `θ = [−0.05, 0.05]`.
4. La nueva probabilidad de la acción 1 es `0.525`.

Si `G` hubiera sido negativo, la probabilidad habría bajado. Si `G = 0`, nada cambia. En un framework que minimiza, la misma idea se escribe como `loss = −log π(a|s) · G`.

![Probabilidades de dos acciones antes y después de un paso de policy gradient](img/paso-policy.svg)

### 4. Retornos: a quién se le atribuye el premio

Cada acción se pondera con lo que vino **después** de ella, no antes. Con recompensas `[1, 1, 1]` y `γ = 0.9`, se calcula de atrás hacia adelante: `G₂ = 1`, `G₁ = 1 + 0.9·1 = 1.9`, `G₀ = 1 + 0.9·1.9 = 2.71`.

```python
import numpy as np

def retornos(recompensas, gamma):
    G, salida = 0.0, []
    for r in reversed(recompensas):     # de atrás hacia adelante: una sola pasada
        G = r + gamma * G
        salida.append(G)
    return np.array(salida[::-1])

print(retornos([1, 1, 1], 0.9).round(2))
```

### 5. El baseline: mismo promedio, menos ruido

Supongamos que las dos acciones dan recompensas **positivas**: 10 y 11. Sin baseline, cualquier acción elegida "se refuerza", y el aprendizaje depende de cuál salió sorteada. Restando una referencia (10.5), la peor recibe señal negativa y la mejor positiva.

Con dos acciones se puede calcular exactamente el promedio y la varianza del estimador, sin muestrear:

```python
import numpy as np

pi = np.array([0.5, 0.5])
R = np.array([10.0, 11.0])

for b in (0.0, 10.5):
    # componente de la acción 1 del gradiente, para cada acción que puede salir
    g = np.array([(a == 1) - pi[1] for a in (0, 1)]) * (R - b)
    media = np.sum(pi * g)
    varianza = np.sum(pi * (g - media) ** 2)
    print(f"b={b:4}: media={media:.3f} varianza={varianza:.4f}")
```

La media es `0.25` en los dos casos (el baseline **no introduce sesgo**), pero la varianza pasa de `27.5625` a `0`. En problemas reales no llega a cero, y una referencia mal elegida puede incluso aumentarla. La condición para no sesgar es que `b` pueda depender del estado, pero **no de la acción**.

La opción habitual es `b = V(s)`, estimado por una segunda cabeza o red. La diferencia `A = G − V(s)` se llama **advantage**.

### 6. REINFORCE completo en NumPy

No hace falta ninguna librería de RL para ver el algoritmo. Este es un péndulo invertido sobre un carro, escrito a mano con las ecuaciones clásicas (parecido a CartPole, pero **no** es el entorno de Gymnasium), y una policy lineal con dos acciones.

```python
import numpy as np

def paso(s, a):
    x, v, ang, w = s
    fuerza = 10.0 if a == 1 else -10.0
    temp = (fuerza + 0.05 * w**2 * np.sin(ang)) / 1.1
    acc_ang = (9.8 * np.sin(ang) - np.cos(ang) * temp) / (0.5 * (4 / 3 - 0.1 * np.cos(ang)**2 / 1.1))
    acc = temp - 0.05 * acc_ang * np.cos(ang) / 1.1
    s = s + 0.02 * np.array([v, acc, w, acc_ang])
    fin = abs(s[0]) > 2.4 or abs(s[2]) > 0.2095      # se fue de la pista o se cayó
    return s, fin

def entrenar(usar_baseline, semilla, episodios=300):
    rng = np.random.default_rng(semilla)
    theta = np.zeros(4)                  # pesos de la policy
    w_v = np.zeros(5)                    # baseline lineal V(s)
    largos = []
    for _ in range(episodios):
        s, S, A, P = rng.uniform(-0.05, 0.05, 4), [], [], []
        for _ in range(200):             # tope de pasos
            p = 1 / (1 + np.exp(-theta @ s))         # prob. de empujar a la derecha
            a = int(rng.random() < p)                # sortear: explorar
            S.append(s)
            A.append(a)
            P.append(p)
            s, fin = paso(s, a)
            if fin:
                break
        S = np.array(S)
        G = retornos(np.ones(len(S)), 0.99)          # +1 por cada paso en pie
        if usar_baseline:
            X = np.c_[S, np.ones(len(S))]
            ventaja = G - X @ w_v
            w_v += 0.05 * X.T @ ventaja / len(S)     # el baseline también aprende
        else:
            ventaja = G
        theta += 0.05 * ((np.array(A) - np.array(P)) * ventaja) @ S / len(S)
        largos.append(len(S))
    return np.array(largos)

for usar in (False, True):
    curvas = np.array([entrenar(usar, k) for k in range(5)])
    print("con baseline" if usar else "sin baseline",
          "| primeros 50:", curvas[:, :50].mean().round(1),
          "| últimos 50:", curvas[:, -50:].mean().round(1))
```

El código usa `a − p` porque, con dos acciones y sigmoide, esa es la derivada de `log π(a|s)` respecto del logit. REINFORCE espera a que el episodio **termine** para calcular `G`, y descarta los datos después de actualizar (es *on-policy*).

En esta corrida, el promedio de los últimos 50 episodios fue de 61.7 pasos sin baseline y 158.4 con baseline, partiendo de unos 28 en ambos. Son 5 semillas y una policy lineal: no generalices la diferencia a otros entornos sin repetir el experimento.

![Duración media del episodio durante el entrenamiento, con y sin baseline](img/curvas-reinforce.svg)

### 7. Diagnóstico, cuándo usarlo y qué sigue

| Si ves... | Revisá... |
|---|---|
| La curva sube y de golpe se derrumba | `η` demasiado alto: un episodio atípico movió demasiado la policy. |
| Siempre la misma acción desde temprano | Falta exploración: sumá un bonus de entropía. |
| Nada mejora | El signo de la loss y que `G_t` sume solo recompensas desde `t` en adelante. |

Usalo para entender la familia, o en problemas chicos con episodios cortos y acciones discretas o continuas. No conviene cuando cada interacción es cara. Si conocés las probabilidades del entorno, hay métodos exactos: es el tema de la **clase 163**, los MDP, que da el marco formal para lo que acá hiciste por prueba y error.

### Practicá antes de los ejercicios

1. Con `π = [0.8, 0.2]`, sale la acción 0 y `G = 2`. ¿Cuál es `grad log π · G`?
2. Recompensas `[0, 0, 10]` y `γ = 0.5`: ¿cuánto vale `G₀`?
3. ¿Por qué el baseline no puede depender de la acción elegida?
4. ¿Se pueden reutilizar episodios de una policy vieja en REINFORCE básico?

**Respuestas**

1. `[1 − 0.8, 0 − 0.2] · 2 = [0.4, −0.4]`.
2. `0 + 0.5·0 + 0.25·10 = 2.5`.
3. Porque el término que se resta dejaría de promediar cero y sesgaría el gradiente.
4. No sin corrección: el gradiente supone que los datos vienen de la policy actual.

### Ideas para llevarte

- Se mueve la probabilidad de las acciones según lo bien que resultaron.
- Cada acción se pondera con el retorno posterior a ella.
- Un buen baseline reduce ruido sin cambiar el gradiente esperado.
- REINFORCE es simple y ruidoso; actor-critic (clase 165) ataca ese ruido.

## 📖 Definiciones y características

- **Policy network**: `π_θ(a|s)`, típicamente MLP con softmax (discrete actions) o gaussiana (continuas).
- **Log-prob**: `log π(a|s)`, lo que multiplicamos por `G_t` para el gradient.
- **Discounted return `G_t`**: `Σ γ^k r_{t+k}`.
- **Baseline**: función de `s` (e.g., `V(s)`) que se resta sin introducir sesgo; si está bien elegida, reduce la varianza.
- **Advantage `A = G - V(s)`**: cuán mejor o peor fue la acción comparada con el valor esperado.

## 📂 Dataset / recursos

- CartPole-v1.
- Librerías: `gymnasium`, `tensorflow`, `keras`.

## 🧪 Ejercicios

1. **Policy network**: `Dense(32) → Dense(32) → Dense(2, softmax)` para CartPole.
2. **Rollout**: ejecutar 1 episodio, guardar `(s, a, r)` por timestep.
3. **Returns**: calcular `G_t` para cada timestep con γ=0.99.
4. **Gradient step**: `loss = -Σ log π(a_t|s_t) · G_t`; backward; apply.
5. **Con baseline**: agregar `V(s)` head, restar de `G` antes del gradient.

## 📝 Homework verificable

REINFORCE en CartPole:

1. Policy `Dense(64) → Dense(64) → Dense(2, softmax)`.
2. Train 500 episodios.
3. Reportar return medio por época.
4. Comparar con/sin baseline.

**Criterio de aceptación**: episode return llega a ≥ 195 (meta de la clase; el `reward_threshold` de CartPole-v1 es 475) en ≤ 300 episodios; baseline acelera convergencia.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Alta varianza en gradientes | Inherente a REINFORCE. **Fix**: baseline, batch de varios episodios. |
| Policy collapse a una acción | LR alto o sin entropy bonus. **Fix**: bajar LR, agregar `-β · H(π)` a la loss. |
| Recompensas muy chicas → updates débiles | Normalizar `G` (mean=0, std=1) por episode. |
| Action probs `nan` | Inputs sin normalizar + softmax. **Fix**: clip o normalizar inputs. |
| El env tiene rewards muy variables → entrenamiento inestable | Probar con env más simple primero. |

## ❓ Preguntas frecuentes

**❓ ¿REINFORCE en producción?**

Casi no — pero es la base. PPO es un punto de partida muy usado (clase 165).

**❓ ¿On-policy o off-policy?**

REINFORCE es on-policy (entrena con datos generados por la policy actual). Off-policy (DQN, SAC) reutiliza datos viejos.

**❓ ¿Cómo elijo γ?**

0.99 default. Más alto = más visión a largo plazo, pero más varianza. Para tareas episódicas cortas, 0.95-0.99.

**❓ ¿Entropy regularization?**

Agregar `-β · H(π)` a la loss promueve exploración (policy no determinística temprano). Estándar.

**❓ ¿Cómo veo si converge?**

Plot del return promedio por epoch (smoothed). Sube → converge.

## 🔗 Referencias

- Géron, **cap. 18** — *Policy Gradients*.
- Williams (1992), *Simple Statistical Gradient-Following Algorithms (REINFORCE)*.
- Sutton & Barto (2018), cap. 13.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-162-policy-gradients-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-162-policy-gradients-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 163 — Markov Decision Processes](../163-markov-decision-processes/README.md)
