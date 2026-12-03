# Clase 163 — Markov Decision Processes

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 18** § *Markov Decision Processes* + Sutton & Barto cap. 3. ⏱️ Duración estimada: **60 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Formalizar el **marco teórico de RL**: un **Markov Decision Process (MDP)** = tupla `(S, A, P, R, γ)`. Conocer la **Bellman equation** que define `V*` y `Q*` óptimos, y los algoritmos clásicos **Value Iteration** y **Policy Iteration** que los resuelven (cuando el MDP es conocido).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Definir un MDP: states, actions, transition prob, reward function, discount.
- Escribir la **Bellman equation** para `V*`: `V*(s) = max_a Σ P(s'|s,a)[R + γ V*(s')]`.
- Implementar **Value Iteration**: actualizar iterativamente hasta convergencia.
- Implementar **Policy Iteration**: alternar policy evaluation + policy improvement.
- Reconocer la limitación: requiere conocer `P` y `R` (no aplicable a entornos reales) → motivó model-free (Q-learning, clase 164).

## 🗺️ Temas

- Propiedad de Markov: `P(s_{t+1} | s_t, a_t) = P(s_{t+1} | s_t, a_t, s_{t-1}, ...)`.
- Componentes MDP.
- Bellman optimality equation.
- Value Iteration (synchronous update).
- Policy Iteration (alternar eval + improve).
- Convergencia garantizada (contractive operator).

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| MDP | Descripción de un problema de decisión: estados, acciones, probabilidades, recompensas y descuento. |
| `P(s'∣s,a)` | Probabilidad de terminar en `s'` si en `s` hacés `a`. |
| `V(s)` | Cuánto vale estar en un estado: retorno esperado desde ahí. |
| `Q(s,a)` | Cuánto vale hacer `a` en `s` y después seguir una policy. |
| `γ` | Cuánto pesa una recompensa futura frente a una inmediata. |

**Recorrido de la lección:** el problema → la intuición → un MDP a mano → Value Iteration → Policy Iteration → un lago resbaladizo → diagnóstico → práctica.

### 1. El problema que resuelve

En la clase 162 mejoraste una policy probando. Ahora la pregunta es otra: **si conocés las reglas del entorno**, ¿cuál es la mejor decisión posible en cada estado? Un MDP escribe esas reglas, y la ecuación de Bellman permite calcular la respuesta sin jugar ni una partida.

### 2. La intuición

Pensá en un GPS. Para saber cuánto conviene una esquina no hace falta recorrer todos los caminos desde cero: alcanza con mirar a qué esquinas vecinas podés ir, cuánto cuesta el tramo y cuánto **ya sabés** que valen esas vecinas. El valor de un estado se escribe en función del valor de los siguientes.

La **propiedad de Markov** es el requisito: el estado actual tiene que contener todo lo relevante. Si para predecir qué pasa necesitás saber de dónde venías, el estado está incompleto.

### 3. Un ejemplo a mano

Tres estados: `A`, `B` y `fin`, con `γ = 0.9`.

- En `A` podés **salir** (premio 5 y termina) o **seguir** (sin premio; con probabilidad 0.5 llegás a `B`, si no quedás en `A`).
- En `B` solo podés **cobrar** (premio 10 y termina).

`V(B) = 10`. Para `A`:

`V(A) = max( 5 ,  0.9·(0.5·V(B) + 0.5·V(A)) )`

Si conviene seguir, `V(A) = 4.5 + 0.45·V(A)`, o sea `V(A) = 4.5 / 0.55 = 8.18`. Es mayor que 5, así que la policy óptima en `A` es seguir.

![MDP de tres estados con sus probabilidades, recompensas y valores óptimos](img/mdp.svg)

Lo importante: si la probabilidad de avanzar fuera 0.1, seguir valdría `0.9 / 0.19 = 4.74` y convendría salir. La decisión óptima depende de las probabilidades, no solo de los premios.

### 4. Value Iteration: repetir Bellman hasta que no cambie

Arriba resolviste una ecuación despejando. Con muchos estados eso no es práctico, pero sí empezar con `V = 0` y aplicar la ecuación una y otra vez.

```python
import numpy as np

def q_valores(P, V, gamma):
    return np.array([[sum(p * (r + gamma * V[s2] * (not fin)) for p, s2, r, fin in P[s][a])
                      for a in P[s]] for s in P])

def vi(P, gamma, tol=1e-8):
    V = np.zeros(len(P))
    for iteracion in range(1, 10_000):
        Q = q_valores(P, V, gamma)
        nuevo = Q.max(axis=1)                 # la mejor acción de cada estado
        cambio = np.max(np.abs(nuevo - V))
        V = nuevo
        if cambio < tol:
            return V, Q.argmax(axis=1), iteracion

# P[estado][acción] = lista de (probabilidad, estado_siguiente, premio, termina)
P = {0: {0: [(1.0, 2, 5, True)],                        # A: salir
         1: [(0.5, 1, 0, False), (0.5, 0, 0, False)]},  # A: seguir
     1: {0: [(1.0, 2, 10, True)], 1: [(1.0, 2, 10, True)]},
     2: {0: [(1.0, 2, 0, True)], 1: [(1.0, 2, 0, True)]}}

V, pi, n = vi(P, 0.9)
print("V =", V.round(2), "| acción en A:", pi[0], "| iteraciones:", n)
```

Reproduce `V(A) = 8.18`. ¿Por qué converge? Cada aplicación acerca dos estimaciones cualesquiera al menos en un factor `γ` (es una **contracción**), así que hay un único punto fijo. Eso está garantizado con `γ < 1` y recompensas acotadas.

### 5. Policy Iteration: evaluar y mejorar

La alternativa separa dos tareas:

1. **Evaluar:** con la policy fija, calcular `V^π`. Sin `max`, es un sistema lineal.
2. **Mejorar:** en cada estado, elegir la acción con mayor `Q` usando ese `V^π`.

Se repite hasta que la policy no cambie. Suele necesitar pocas rondas, pero cada una es más cara.

### 6. Un lago resbaladizo

FrozenLake es un tablero 4×4: salir de `S`, llegar a `G` sin caer en un agujero `H`. Con hielo resbaladizo, el agente va hacia donde pidió o hacia uno de los dos lados perpendiculares, con 1/3 cada uno. No hace falta Gymnasium para armar su modelo (esta es una reimplementación; en el homework usá `env.unwrapped.P`).

```python
import numpy as np

MAPA = "SFFFFHFHFFFHHFFG"
MOV = [(0, -1), (1, 0), (0, 1), (-1, 0)]          # izquierda, abajo, derecha, arriba

def mover(s, d):
    f, c = divmod(s, 4)
    f = min(max(f + MOV[d][0], 0), 3)             # las paredes frenan
    c = min(max(c + MOV[d][1], 0), 3)
    return 4 * f + c

lago = {}
for s in range(16):
    lago[s] = {}
    for a in range(4):
        if MAPA[s] in "HG":                       # terminal: no suma más
            lago[s][a] = [(1.0, s, 0.0, True)]
            continue
        lago[s][a] = []
        for d in ((a - 1) % 4, a, (a + 1) % 4):   # resbalar
            s2 = mover(s, d)
            lago[s][a].append((1 / 3, s2, float(MAPA[s2] == "G"), MAPA[s2] in "HG"))

V_lago, pi_lago, n = vi(lago, 0.99)
print("iteraciones VI:", n)
print(V_lago.reshape(4, 4).round(2))
print(np.array(list("<v>^"))[pi_lago].reshape(4, 4))

def policy_iteration(P, gamma):
    n_s = len(P)
    pi = np.zeros(n_s, int)
    for ronda in range(1, 100):
        A, b = np.eye(n_s), np.zeros(n_s)
        for s in range(n_s):                      # evaluar: resolver (I - γP)V = r
            for p, s2, r, fin in P[s][pi[s]]:
                b[s] += p * r
                A[s, s2] -= gamma * p * (not fin)
        V = np.linalg.solve(A, b)
        Q = q_valores(P, V, gamma)
        mejor = np.where(Q.max(1) > Q[np.arange(n_s), pi] + 1e-9, Q.argmax(1), pi)
        if np.array_equal(mejor, pi):             # los empates no cambian la policy
            return V, ronda
        pi = mejor

V_pi, rondas = policy_iteration(lago, 0.99)
print("rondas PI:", rondas, "| mismos valores que VI:", np.allclose(V_pi, V_lago, atol=1e-5))

rng = np.random.default_rng(0)
exitos = 0
for _ in range(1000):
    s = 0
    for _ in range(100):                          # límite de pasos
        opciones = lago[s][pi_lago[s]]
        _, s, r, fin = opciones[rng.integers(len(opciones))]
        if fin:
            exitos += r
            break
print("tasa de éxito:", exitos / 1000)
```

Compará las iteraciones de VI con las rondas de PI: llegan a los mismos valores. La tasa de éxito queda por debajo de 1 aun con la policy óptima: el hielo introduce un riesgo que no se elimina. Además depende de `γ` y del límite de pasos.

![Valores óptimos y acciones en el lago resbaladizo de 4 por 4](img/lago.svg)

Mirá las flechas junto a los agujeros: algunas apuntan **contra la pared** o hacia el lado opuesto al peligro. No es un error: al pedir esa dirección, los resbalones posibles llevan menos (o nada) al agujero.

El `V` de cada celda no es la probabilidad de éxito: como hay un solo premio de 1 al final, es esa probabilidad **descontada** por el tiempo que se tarda en llegar.

### 7. Diagnóstico, cuándo usarlo y qué sigue

- Si los valores crecen sin límite, revisá `γ` y que los estados terminales no sigan sumando.
- Si la policy parece absurda, imprimí `P[s][a]` y comprobá que las probabilidades sumen 1.
- Si dos acciones empatan, la policy puede alternar entre rondas: conservá la actual.

Usalo cuando el modelo es conocido y los estados caben en una tabla (inventarios chicos, mantenimiento, juegos pequeños). No sirve si desconocés `P` y `R`, y con estado continuo hay que discretizar o aproximar. En la **clase 164** se aprende `Q` solo a partir de experiencias, sin conocer el modelo.

### Practicá antes de los ejercicios

1. Un estado da siempre premio 1 y vuelve a sí mismo, con `γ = 0.9`. ¿Cuánto vale `V`?
2. Si `γ = 0`, ¿qué elige la policy óptima?
3. En el ejemplo, ¿cuánto vale `V(A)` si seguir llega a `B` con probabilidad 1?
4. ¿Qué te falta para aplicar Value Iteration a un videojuego del que solo ves la pantalla?

**Respuestas**

1. `1 / (1 − 0.9) = 10`.
2. La acción con mayor recompensa inmediata esperada.
3. `0.9·10 = 9`.
4. Las probabilidades de transición, las recompensas y un número manejable de estados.

### Ideas para llevarte

- Un MDP separa el problema (reglas) de la solución (policy).
- Bellman define el valor de un estado a partir del de los siguientes.
- VI aplica el `max` repetidamente; PI alterna evaluar y mejorar.
- La policy óptima puede ser contraintuitiva cuando el entorno es ruidoso.
- Sin modelo, hay que aprender de la experiencia.

## 📖 Definiciones y características

- **State `s`**: representación del entorno.
- **Action `a`**: lo que el agente puede hacer.
- **Transition `P(s' | s, a)`**: probabilidad de llegar a `s'` desde `s` tomando `a`.
- **Reward `R(s, a, s')`**: recompensa inmediata.
- **Discount γ**: peso de recompensas futuras.
- **`V*(s)`**: máximo expected return desde s.
- **`Q*(s, a)`**: máximo expected return tras tomar `a` en `s`.
- **Policy óptima**: `π*(s) = argmax_a Q*(s, a)`.

## 📂 Dataset / recursos

- MDPs sintéticos chicos (FrozenLake, Taxi de Gymnasium).
- Librerías: `gymnasium`, `numpy`.

## 🧪 Ejercicios

1. **MDP de juguete**: definir un MDP de 4 estados con `P`, `R` manualmente.
2. **Value Iteration**: implementar `V[s] = max_a Σ P(s'|s,a)(R + γ V[s'])` hasta `max change < 1e-6`.
3. **Policy Iteration**: alternar evaluación (`V^π`) con mejora (`π' = greedy(V)`) hasta estabilidad.
4. **FrozenLake**: cargar `gym.make('FrozenLake-v1')`, extraer `env.unwrapped.P` (modelo del MDP), resolver con VI.
5. **Compare**: # iteraciones VI vs PI para llegar a misma policy.

## 📝 Homework verificable

Sobre FrozenLake-v1 (`is_slippery=True`):

1. Extraer modelo `P` y `R` desde `env.unwrapped.P`.
2. Implementar Value Iteration; reportar `V*` y `π*` greedy.
3. Evaluar la policy con 1000 episodios; reportar success rate.

**Criterio de aceptación**: success rate ≥ 0.7 sobre FrozenLake slippery; `V*` y policy claramente prefieren caminos seguros.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Value Iteration no converge | γ ≥ 1.0 en una tarea sin final garantizado. **Fix**: γ < 1.0 (típicamente 0.95-0.99). |
| Policy Iteration loops infinito | Numerical issues en evaluación. **Fix**: limitar evaluation iterations o usar tolerancia. |
| Acceder a `env.P` falla | Hay que usar `env.unwrapped.P`. |
| Asumir Markov en problemas non-Markov | Por ejemplo, control con velocidad escondida. **Fix**: incluir velocidad en el state. |
| VI vs PI: cuándo usar? | VI: más simple, más iters pero más baratas. PI: menos iters pero cada una requiere eval completa. |

## ❓ Preguntas frecuentes

**❓ ¿MDPs en problemas reales?**

Casi nunca conocés `P` y `R` exactamente. Por eso → Q-learning (clase 164) y métodos model-free.

**❓ ¿POMDPs?**

Partially Observable: cuando no ves el state completo. Mucho más difícil. Usar agente con memoria (LSTM, Transformer).

**❓ ¿Continuous state space?**

VI/PI no escalan. Usar function approximation: DQN (clase 164) o policy gradient (clase 162).

**❓ ¿Bellman equation conexión con DP?**

Sí, VI es dynamic programming clásico aplicado a MDPs.

**❓ ¿Aprender el modelo `P, R` desde data?**

Model-based RL: aprender un modelo, planificar con él. Más sample-efficient pero más complejo.

## 🔗 Referencias

- Géron, **cap. 18** — *Markov Decision Processes*.
- Sutton & Barto, cap. 3-4.
- Bellman (1957), *Dynamic Programming*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-163-markov-decision-processes-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-163-markov-decision-processes-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 164 — TD Learning, Q-Learning, Deep Q-Networks](../164-td-learning-q-learning-deep-q-networks/README.md)
