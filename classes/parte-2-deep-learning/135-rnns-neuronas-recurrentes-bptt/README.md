# Clase 135 — RNNs: neuronas recurrentes, BPTT

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 15** § *Recurrent Neurons and Layers*. ⏱️ Duración estimada: **70 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Entender las **redes recurrentes (RNN)** — la primera arquitectura para secuencias: misma celda aplicada en cada timestep, **estado oculto** `h_t` que acumula contexto, y **BPTT (Backpropagation Through Time)** que entrena estos modelos. Reconocer sus limitaciones (vanishing en secuencias largas) que motivaron LSTM (clase 137) y eventualmente Transformers.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Explicar la ecuación `h_t = tanh(W_h · h_{t-1} + W_x · x_t + b)`.
- Usar `keras.layers.SimpleRNN(units=N, return_sequences=False|True)`.
- Diferenciar `return_sequences=False` (un único output al final) vs `True` (output por timestep).
- Implementar **BPTT truncado** (longitud máxima de window).
- Reconocer cuándo una RNN simple es suficiente (secuencias cortas, < 20 pasos) y cuándo necesitás LSTM/Transformer.

## 🗺️ Temas

- Estado oculto `h_t` como memoria.
- Unfolding: la RNN como red feedforward muy profunda en el tiempo.
- BPTT: gradientes a través de cada paso temporal.
- Vanishing/exploding en secuencias largas (compounding multiplicativo).
- BPTT truncado.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Secuencia | Datos donde el orden importa: una serie, una frase, un audio. |
| Timestep (`t`) | Cada posición de la secuencia. |
| Estado oculto (`h_t`) | Vector de números que resume lo visto hasta el paso `t`. |
| Pesos compartidos | La misma celda, con los mismos pesos, se usa en todos los pasos. |
| BPTT | Backpropagation aplicado a la red "desenrollada" en el tiempo. |

**Recorrido de la lección:** el problema → la analogía → un ejemplo a mano → el gradiente que viaja hacia atrás → una RNN en NumPy → diagnóstico → práctica.

### 1. El problema y la intuición

Una red densa recibe una cantidad fija de entradas y no sabe que la columna 3 ocurrió antes que la columna 4. En una secuencia querés procesar un elemento por vez y **recordar** algo de lo anterior.

Pensá en leer una novela tomando notas en una sola tarjeta. En cada oración mirás la tarjeta y la oración nueva, y reescribís la tarjeta. La tarjeta es `h_t`; la regla para reescribirla es la celda, y es siempre la misma.

![Red recurrente desenrollada en tres pasos, con los mismos pesos en cada celda y el gradiente viajando hacia atrás](img/rnn-desenrollada.svg)

### 2. Un ejemplo que se puede seguir a mano

Una neurona, con `W_h = 0.5`, `W_x = 1`, `b = 0`. La secuencia es `[1, 0, 0]` y el estado inicial es 0.

| `t` | Cuenta | `h_t` |
|---|---|---|
| 1 | `tanh(0.5·0 + 1)` | 0.762 |
| 2 | `tanh(0.5·0.762 + 0)` | 0.363 |
| 3 | `tanh(0.5·0.363 + 0)` | 0.180 |

El 1 del primer paso sigue "sonando" en el estado, pero cada vez más débil.

### 3. BPTT: el gradiente es un producto

Para saber cuánto influyó `h_1` en `h_3` se multiplican las derivadas de cada salto: `∂h_t/∂h_{t-1} = W_h·(1 − h_t²)`. En el ejemplo, el salto 1→2 vale 0.434 y el 2→3 vale 0.484; el producto es cercano a 0.21.

Con 100 pasos hay 99 factores. Si en general son menores que 1, el producto se apaga (**vanishing**); si son mayores, puede dispararse (**exploding**). La saturación de `tanh` achica los factores, por eso unos pesos grandes no garantizan explosión.

```python
import numpy as np

def normas_gradiente(escala, pasos=50, n=16, seed=0):
    rng = np.random.default_rng(seed)
    Q, _ = np.linalg.qr(rng.standard_normal((n, n)))   # matriz ortogonal
    W = escala * Q                                     # controlo el tamaño de W
    h, J, normas = np.zeros(n), np.eye(n), []
    for _ in range(pasos):
        h = np.tanh(W @ h + 0.1 * rng.standard_normal(n))
        J = np.diag(1 - h**2) @ W @ J                  # regla de la cadena
        normas.append(np.linalg.norm(J, 2))            # cuánto llega desde h_0
    return normas

for escala in (0.5, 0.9, 1.5):
    g = normas_gradiente(escala)
    print(escala, f"1 paso={g[0]:.2f}  10 pasos={g[9]:.4f}  50 pasos={g[49]:.1e}")
```

![Norma del gradiente según la distancia en pasos para tres escalas de la matriz recurrente, en escala logarítmica](img/gradiente-tiempo.svg)

En los tres casos de este experimento, lo que llega desde 50 pasos atrás es una fracción pequeña de lo que llega desde el paso anterior.

### 4. Una RNN completa en NumPy

La tarea es predecir el siguiente valor de una senoidal con ruido mirando los 15 anteriores. El bucle hacia atrás es BPTT; el parámetro `K` lo **trunca** a los últimos `K` pasos.

```python
rng = np.random.default_rng(0)
s = np.sin(0.2 * np.arange(600)) + rng.normal(0, 0.05, 600)
T, n = 15, 8
X = np.array([s[i:i + T] for i in range(len(s) - T)])
y = s[T:]
Xtr, ytr, Xte, yte = X[:450], y[:450], X[450:], y[450:]    # sin mezclar

ini = {"Wx": rng.normal(0, 0.3, n),
       "Wh": 0.5 * np.linalg.qr(rng.standard_normal((n, n)))[0],
       "b": np.zeros(n), "Wy": rng.normal(0, 0.3, n), "c": np.zeros(1)}

def forward(P, X):
    hs = [np.zeros((len(X), n))]
    for t in range(T):                                  # misma celda en cada paso
        hs.append(np.tanh(hs[-1] @ P["Wh"].T + np.outer(X[:, t], P["Wx"]) + P["b"]))
    return hs, hs[-1] @ P["Wy"] + P["c"]

def bptt(P, X, y, K):
    hs, pred = forward(P, X)
    d = 2 * (pred - y) / len(y)                         # derivada del MSE
    G = {k: np.zeros_like(v) for k, v in P.items()}
    G["Wy"], G["c"] = hs[-1].T @ d, np.array([d.sum()])
    dh = np.outer(d, P["Wy"])
    for t in range(T - 1, T - 1 - K, -1):               # hacia atrás, K pasos
        dz = dh * (1 - hs[t + 1]**2)
        G["Wh"] += dz.T @ hs[t]                         # los gradientes se SUMAN
        G["Wx"] += dz.T @ X[:, t]                       # porque los pesos se
        G["b"] += dz.sum(axis=0)                        # comparten
        dh = dz @ P["Wh"]
    return G

def entrenar(K, pasos=600):
    P = {k: v.copy() for k, v in ini.items()}
    M = {k: 0 * v for k, v in P.items()}
    V = {k: 0 * v for k, v in P.items()}
    for i in range(1, pasos + 1):                       # Adam
        for k, g in bptt(P, Xtr, ytr, K).items():
            M[k] = 0.9 * M[k] + 0.1 * g
            V[k] = 0.999 * V[k] + 0.001 * g**2
            P[k] -= 0.01 * (M[k] / (1 - 0.9**i)) / (np.sqrt(V[k] / (1 - 0.999**i)) + 1e-8)
    return np.mean(np.abs(forward(P, Xte)[1] - yte))

print("naive (repetir el último):", round(np.mean(np.abs(Xte[:, -1] - yte)), 3))
print("BPTT completo (K=15):", round(entrenar(15), 3))
print("BPTT truncado (K=3): ", round(entrenar(3), 3))
```

El MAE de test es 0.139 para el baseline, 0.042 con BPTT completo y 0.049 truncado. Truncar alcanza acá porque la senoidal depende de pocos valores recientes. Con dependencias largas, un `K` corto no puede aprenderlas.

La versión Keras (no se ejecuta en esta lección):

```text
model = keras.Sequential([
    keras.layers.Input(shape=(None, 1)),
    keras.layers.SimpleRNN(20, return_sequences=True),   # (batch, T, 20)
    keras.layers.SimpleRNN(20),                          # (batch, 20)
    keras.layers.Dense(1),
])
```

### 5. Diagnóstico, cuándo usarla y qué sigue

- **Pérdida `nan` o saltos bruscos:** gradientes que explotan. Usá `clipnorm`.
- **No aprende nada que ocurrió hace muchos pasos:** vanishing. Truncar o recortar no lo arregla; cambiá de celda.
- **Peor que el baseline naive:** revisá la forma `(batch, timesteps, features)`, la escala y el orden temporal.
- **Usala** como punto de partida didáctico o con memoria corta. **No la uses** si la señal relevante está muy lejos.

La **clase 136** aplica estas redes a forecasting con baselines serios, y la **clase 137** presenta LSTM y GRU, diseñadas para conservar memoria.

### Practicá antes de los ejercicios

1. ¿Cuántas matrices `W_h` distintas hay en una RNN de una capa que lee 200 pasos?
2. Con `W_h = 0.5`, ¿puede el factor `W_h·(1 − h²)` superar 0.5?
3. ¿Qué forma tiene la salida de `SimpleRNN(32, return_sequences=True)` con entrada `(8, 50, 3)`?
4. ¿Qué se pierde al truncar BPTT a 3 pasos?

**Respuestas**

1. Una sola: se reutiliza en los 200 pasos.
2. No: `1 − h²` está entre 0 y 1.
3. `(8, 50, 32)`.
4. El gradiente no puede atribuir el error a entradas más antiguas que esos 3 pasos.

### Ideas para llevarte

- Una RNN es la misma celda aplicada paso a paso.
- El estado oculto es una memoria de tamaño fijo.
- BPTT suma gradientes de todos los pasos y multiplica derivadas en cadena.
- Ese producto explica vanishing y exploding.
- Compará siempre contra un baseline trivial.

## 📖 Definiciones y características

- **RNN cell**: función `(h_{t-1}, x_t) → h_t`.
- **`return_sequences=True`**: output `(batch, T, units)` — para apilar otra RNN o aplicar Dense a cada timestep.
- **`return_state=True`**: devuelve también el estado final (útil para encoder-decoder).
- **BPTT**: backprop estándar aplicado al grafo unfolded.
- **Truncated BPTT**: cortar el gradiente cada K pasos para limitar el costo y la explosión; no resuelve el vanishing.

## 📂 Dataset / recursos

- Serie temporal sintética (sumas, sine).
- Librerías: `tensorflow`, `keras`, `numpy`, `matplotlib`.

## 🧪 Ejercicios

1. **SimpleRNN básico**: predecir el siguiente valor de `sin(t)`. Modelo: `SimpleRNN(20) → Dense(1)`. Entrenar y graficar predicciones.
2. **`return_sequences=True`**: apilar 2 RNN, primera con `return_sequences=True`, segunda sin. Verificar shapes.
3. **Predicción de N pasos adelante**: iterar prediciendo, alimentando la predicción anterior como nuevo input.
4. **BPTT truncado**: con secuencia de 200 pasos, comparar BPTT completo vs truncado a 20.
5. **Vanishing demo**: usar SimpleRNN con secuencias de 100 pasos. Las primeras observaciones casi no influyen en la última predicción.

## 📝 Homework verificable

Forecasting con SimpleRNN sobre `sin(t) + ruido`:

1. Generar 5 000 pasos de `sin(0.01·t) + N(0, 0.05)`.
2. Construir samples de longitud 50 → predecir el paso 51.
3. SimpleRNN `[20]` + Dense(1).
4. Evaluar MAE en test y graficar predicción vs realidad.

**Criterio de aceptación**: MAE < 0.1; gráfico muestra la predicción siguiendo la sinusoide.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Input shape error en RNN | RNN espera `(batch, timesteps, features)`. **Fix**: reshape. |
| Olvido `return_sequences=True` al apilar | Capa intermedia debe devolver toda la secuencia. **Fix**: `True` en todas menos la última. |
| Loss explota con secuencia larga | Exploding gradients. **Fix**: `clipnorm=1.0` + LSTM (clase 137). |
| Predicción autoregresiva diverge | Error acumulado. **Fix**: predecir varios pasos de forma directa o entrenar con scheduled sampling, y reducir el horizonte. |
| El padding altera la salida de SimpleRNN | No se está propagando la máscara. **Fix**: `Embedding(..., mask_zero=True)` o capa `Masking`; SimpleRNN la respeta. |

## ❓ Preguntas frecuentes

**❓ ¿RNN vs LSTM vs Transformer en 2026?**

Para secuencias cortas y simples: SimpleRNN o LSTM. Para >50 pasos o NLP serio: Transformer. SimpleRNN ya casi no se usa en producción salvo casos muy específicos.

**❓ ¿`return_state` para qué?**

Para encoder-decoder: el estado final del encoder inicializa el decoder.

**❓ ¿Bidireccional?**

`Bidirectional(SimpleRNN(...))` corre la RNN forward y backward, concatenando. Mejor para tareas non-causales (clasificación, NER).

**❓ ¿Cuántas units?**

Empezá con 32-128. Más complejidad de secuencia → más units. RNNs no son tan parameter-hungry como Transformers.

**❓ ¿Predecir 1 paso o varios?**

Modelos de "1 paso" suelen ser más precisos. Para "varios", entrenar con `return_sequences=True` y target shifted, o seq2seq (clase 141).

## 🔗 Referencias

- Géron, **cap. 15** — *Recurrent Neural Networks*.
- Pascanu et al. (2013), *On the difficulty of training RNNs*.
- [Keras RNN guide](https://keras.io/guides/working_with_rnns/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-135-rnns-neuronas-recurrentes-bptt-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-135-rnns-neuronas-recurrentes-bptt-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 136 — Forecasting de series con RNN](../136-forecasting-de-series-con-rnn/README.md)
