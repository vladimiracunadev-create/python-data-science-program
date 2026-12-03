# Clase 138 — 1D CNNs y WaveNet

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 15** § *Handling Long Sequences* + WaveNet paper (van den Oord et al. 2016). ⏱️ Duración estimada: **60 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Conocer la alternativa a RNN para secuencias: **Conv1D** y **WaveNet** (dilated causal convolutions). Más rápido que LSTM (paralelizable), receptive field amplio con pocas capas (dilated convolutions). Útil para audio, series temporales y como capa de preprocesamiento.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Aplicar `Conv1D(filters, kernel_size, padding='causal')` sobre secuencias.
- Implementar **dilated convolutions** (kernel salta posiciones).
- Reconocer **causal convolution**: el output en `t` depende solo de inputs `≤ t`.
- Construir un mini-WaveNet con dilation rates exponenciales (1, 2, 4, 8, ...).
- Comparar Conv1D vs LSTM en speed/accuracy.

## 🗺️ Temas

- Conv1D fundamentos: stride, padding, dilation.
- Causal padding: para no ver el futuro.
- Dilated convolutions: receptive field grande sin más layers.
- WaveNet: stack de dilated causal convolutions (1, 2, 4, ..., 512).
- Conv1D vs LSTM: paralelización, receptive field, parameter count.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Conv1D | Un filtro que se desliza a lo largo de la secuencia. |
| Causal | La salida en `t` usa solo entradas hasta `t`. |
| Dilatación (`d`) | Separación entre las entradas que mira el filtro. |
| Campo receptivo | Cuántos pasos de entrada pueden afectar una salida. |

**Recorrido de la lección:** el problema → la convolución causal a mano → la dilatación → el campo receptivo → comprobar la causalidad → diagnóstico.

### 1. El problema y la intuición

Una RNN procesa un paso y recién después el siguiente. Una convolución puede calcular todas las posiciones **en paralelo** durante el entrenamiento. A cambio, cada filtro ve solo una ventana. Es como un equipo de revisores: cada uno mira dos renglones, el siguiente nivel combina sus resúmenes, y en pocos niveles alguien "vio" la página entera.

![Árbol de convoluciones causales dilatadas con dilataciones 1, 2, 4 y 8](img/dilatacion.svg)

### 2. Un ejemplo a mano

Filtro "valor actual menos anterior" sobre `x = [1, 2, 3, 4]`. Para que la primera salida exista sin mirar el futuro, se agrega un cero **a la izquierda**:

- `t=0`: `1 − 0 = 1`
- `t=1`: `2 − 1 = 1`
- `t=2`: `3 − 2 = 1`

Con `d = 2` se resta el valor de dos pasos atrás y las salidas son `[1, 2, 2, 2]`. Las dos primeras están afectadas por el relleno.

```python
import numpy as np

def conv_causal(x, w, d=1):
    k = len(w)
    relleno = np.r_[np.zeros((k - 1) * d), x]        # solo a la izquierda
    return np.array([sum(w[j] * relleno[t + (k - 1) * d - j * d] for j in range(k))
                     for t in range(len(x))])

x = np.arange(1, 9.0)
print("d=1:", conv_causal(x, [1, -1], d=1))
print("d=2:", conv_causal(x, [1, -1], d=2))
```

El primer peso multiplica al valor actual, el segundo al de `d` pasos atrás, y así.

### 3. El campo receptivo

Cada capa suma `(k − 1)·d` pasos de historia. Para una pila:

`campo receptivo = 1 + Σ (k − 1)·d`

Con `k = 2` y dilataciones `1, 2, 4, 8`: `1 + 1 + 2 + 4 + 8 = 16`. Sin dilatar, cuatro capas llegan a 5.

```python
def campo(k, dilataciones):
    return 1 + (k - 1) * sum(dilataciones)

for capas in (4, 6, 10):
    exp = [2**i for i in range(capas)]
    print(capas, "capas | dilatado:", campo(2, exp), "| sin dilatar:", campo(2, [1] * capas))

# Comprobación: un impulso en t=0 muestra hasta dónde llega su efecto
senal = np.zeros(40)
senal[0] = 1
for d in (1, 2, 4, 8):
    senal = conv_causal(senal, [1, 1], d)
print("posiciones afectadas:", np.count_nonzero(senal))
```

El impulso afecta 16 posiciones, igual que la fórmula. Con 10 capas dilatadas se llega a 1024 pasos, contra 11 sin dilatar.

![Crecimiento del campo receptivo con y sin dilatación según la cantidad de capas](img/campo-receptivo.svg)

### 4. Comprobar que no se mira el futuro

Una buena prueba de causalidad es cambiar una entrada y mirar qué salidas se mueven.

```python
rng = np.random.default_rng(0)
x = rng.standard_normal(30)
x_mod = x.copy()
x_mod[20] += 5                                   # altero solo el paso 20

def red(x):
    for d in (1, 2, 4):
        x = np.tanh(conv_causal(x, [0.8, 0.6], d))
    return x

cambiadas = np.nonzero(~np.isclose(red(x), red(x_mod)))[0]
print("salidas que cambian:", cambiadas.min(), "a", cambiadas.max())
```

Cambian las salidas desde la 20 hasta la 27: ninguna anterior, y el alcance coincide con un campo de 8. Conviene repetir esta prueba con tu modelo real, porque con `padding="same"` fallaría.

### 5. WaveNet y la versión en Keras

WaveNet (van den Oord et al., 2016) apila convoluciones causales dilatadas y repite el bloque de dilataciones. Además usa activaciones con compuerta y conexiones residuales y *skip*. Un modelo mínimo, sin ejecutar:

```text
model = keras.Sequential([keras.layers.Input(shape=(None, 1))])
for rate in (1, 2, 4, 8, 16, 32):
    model.add(keras.layers.Conv1D(32, kernel_size=2, dilation_rate=rate,
                                  padding="causal", activation="relu"))
model.add(keras.layers.Conv1D(1, kernel_size=1))      # una predicción por paso
```

Esa pila tiene un campo receptivo de 64 pasos. Al **generar** de forma autoregresiva, igual hay que producir un valor por vez: la ventaja del paralelismo es sobre todo de entrenamiento.

### 6. Diagnóstico, cuándo usarlas y qué sigue

- **El modelo ignora patrones largos:** calculá el campo receptivo antes de entrenar y comparalo con el ciclo que querés capturar.
- **Resultados demasiado buenos en forecasting:** probá la causalidad como arriba.
- **Muchos parámetros al final:** evitá `Flatten` sobre secuencias largas.
- **Usalas** con patrones locales y secuencias largas. Si la dependencia puede estar arbitrariamente lejos, el campo fijo es una limitación. La velocidad frente a una LSTM depende del hardware y del tamaño: medila.

La **clase 139** vuelve a las redes recurrentes para generar texto carácter por carácter.

### Practicá antes de los ejercicios

1. ¿Campo receptivo con `k = 3` y dilataciones `1, 2, 4`?
2. ¿Cuántos ceros se agregan a la izquierda con `k = 3`, `d = 4`?
3. ¿Qué tiene de malo `padding="same"` para predecir el futuro?
4. ¿Dilatar agrega parámetros?

**Respuestas**

1. `1 + 2·(1 + 2 + 4) = 15`.
2. `(3 − 1)·4 = 8`.
3. Rellena a ambos lados, así que la salida en `t` usa entradas posteriores.
4. No: cambia qué posiciones mira el filtro, no su tamaño.

### Ideas para llevarte

- Causal significa rellenar a la izquierda.
- Duplicar la dilatación hace crecer el alcance de forma exponencial.
- El campo receptivo se calcula antes de entrenar.
- La causalidad se puede verificar perturbando una entrada.

## 📖 Definiciones y características

- **`Conv1D`**: convolución sobre una sola dimensión espacial/temporal.
- **`padding='causal'`**: padding asimétrico de modo que `output[t]` depende solo de `input[0..t]`.
- **`dilation_rate`**: gap entre los elementos del kernel. `dilation=2` con `kernel=3` → ve `t, t-2, t-4`.
- **Receptive field**: rango temporal que afecta el output. Con kernel 2 y dilations `1,2,4,8,16`: 32 pasos (2^N con N capas).
- **WaveNet**: red de Conv1D dilated causal stackeadas, originalmente para generación de audio.

## 📂 Dataset / recursos

- Serie temporal del ejercicio de la clase 136.
- Audio simple (sintético: superposición de senos).
- Librerías: `tensorflow`, `keras`.

## 🧪 Ejercicios

1. **Conv1D vs LSTM**: forecasting de serie. `Conv1D(32, 5, padding='causal') → Conv1D(32, 5, padding='causal') → Flatten → Dense(1)`. Comparar con LSTM equivalente.
2. **Dilation rates**: stack de 4 Conv1D con `dilation_rate ∈ {1, 2, 4, 8}`. Calcular receptive field.
3. **Speed test**: medir tiempo de training Conv1D vs LSTM para misma data. Conv1D suele ser más rápido en GPU; medí cuánto.
4. **WaveNet mini**: implementar stack de 10 Conv1D causal con dilations `{1, 2, 4, ..., 512}` para una serie larga.
5. **Visualización del receptive field**: para un output `[t]`, marcar qué `inputs` lo afectan.

## 📝 Homework verificable

Forecasting del dataset eléctrico (clase 136) con mini-WaveNet:

1. Stack de 6 Conv1D causal dilated con rates `1, 2, 4, 8, 16, 32`.
2. Cada capa con 32 filtros, kernel 2.
3. Comparar MAE en test vs LSTM de la clase 136.

**Criterio de aceptación**: el WaveNet debe ser competitivo o mejor que LSTM, y notablemente más rápido en GPU.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `padding='same'` en forecasting causal | Ve el futuro. **Fix**: `padding='causal'`. |
| Stack sin dilation → receptive field chico | Necesitás muchas capas. **Fix**: dilations exponenciales. |
| Conv1D + Flatten → Dense con muchos params | Modelo grande. **Fix**: GlobalAvgPool1D antes del Dense final. |
| Mezclar Conv1D no causal y causal | Inconsistente. **Fix**: si forecasting, todo causal. |
| Audio en `[-1, 1]` con Conv1D sin normalizar | Funcionar funciona, pero converge mejor con BN o LayerNorm. |

## ❓ Preguntas frecuentes

**❓ ¿Conv1D supera a Transformer en algún caso?**

Sí, en audio raw y series largas (>1000 pasos) con patrones locales. Transformer atención O(N²) en memoria.

**❓ ¿WaveNet sigue siendo state-of-the-art?**

En generación de audio, fue reemplazada por modelos de difusión (clase 159) y autoregresivos sobre tokens de audio (EnCodec + Llama-style).

**❓ ¿Combinar Conv1D + LSTM/Transformer?**

Sí. Patrón "convs como tokenizer" + Transformer arriba es estándar en audio (Wav2Vec, Whisper).

**❓ ¿`dilation_rate` y `kernel_size` cómo se combinan?**

`receptive_field = (kernel_size - 1) * dilation_rate + 1` para una sola capa. Stack: `1 + suma de (kernel_size - 1) * dilation_rate` de cada capa.

**❓ ¿Por qué Conv1D paralelizable?**

Todas las posiciones se computan en paralelo (no hay dependencia temporal explícita como RNN). Ideal para GPU.

## 🔗 Referencias

- Géron, **cap. 15** — *Using 1D Convolutional Layers* + *WaveNet*.
- van den Oord et al. (2016), *WaveNet*.
- Bai et al. (2018), *An Empirical Evaluation of Generic Convolutional and Recurrent Networks for Sequence Modeling*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-138-1d-cnns-y-wavenet-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-138-1d-cnns-y-wavenet-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 139 — Generación de texto char-RNN](../139-generacion-de-texto-char-rnn/README.md)
