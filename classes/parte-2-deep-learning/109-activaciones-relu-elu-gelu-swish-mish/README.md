# Clase 109 — Activaciones: ReLU, ELU, GELU, Swish, Mish

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 11** § *Better Activation Functions*. ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Conocer la familia de activaciones modernas — desde **ReLU** (popularizada por Krizhevsky et al. 2012) hasta **GELU** (BERT, GPT) y **Swish/SiLU** (EfficientNet) — entendiendo qué problema resuelve cada una y por qué los Transformers modernos usan GELU y no ReLU. Saber elegir según arquitectura.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Definir matemáticamente las 6 activaciones: ReLU, Leaky ReLU, ELU, GELU, Swish (SiLU), Mish.
- Identificar **dying ReLU** y aplicar Leaky ReLU / ELU como mitigación.
- Reconocer que **GELU** es la activación default en Transformers (BERT, GPT, ViT) y **Swish/SiLU** en EfficientNet, modelos modernos de visión.
- Aplicar cada activación en Keras: `Dense(64, activation='relu' | 'gelu' | 'swish' | 'elu' | LeakyReLU())`.
- Saber que el costo computacional de GELU/Swish es mayor (sigmoid/erf internos) pero el beneficio supera en arquitecturas profundas.

## 🗺️ Temas

- **ReLU**: `max(0, x)`. Rápida, simple, default histórico. Dying ReLU.
- **Leaky ReLU**: `max(αx, x)` con α≈0.01. Sin dying.
- **ELU** (Clevert et al. 2015): `x si x>0, α(eˣ-1) si x<0`. Suave, sin dying, pero más cara.
- **GELU** (Hendrycks & Gimpel 2016): `x · Φ(x)` (Φ = CDF gaussiana). Suave, no monótona. Default en Transformers.
- **Swish / SiLU** (Ramachandran et al. 2017): `x · sigmoid(x)`. Encontrada por NAS. Casi idéntica a GELU.
- **Mish** (Misra 2019): `x · tanh(softplus(x))`. Marginalmente mejor en algunos benchmarks.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Preactivación (`z`) | La suma ponderada que entra a la activación. |
| Activación | La función que transforma `z` en la salida de la neurona. |
| Derivada o pendiente | Cuánto cambia la salida al mover `z`; de ella depende el gradiente. |
| Saturar | Estar en una zona donde la pendiente es casi cero. |
| Neurona muerta | Una ReLU que devuelve cero para todos los datos. |

**Recorrido de la lección:** el problema → la intuición → valores a mano → código → la neurona muerta → cómo elegir → práctica.

### 1. El problema

Sin activaciones, apilar capas no sirve: una cadena de capas lineales equivale a una sola. La activación aporta la no linealidad. Pero no cualquiera conviene: sigmoid satura y desvanece el gradiente ([clase 107](../107-vanishing-exploding-gradients/README.md)). ReLU lo resolvió en la zona positiva y trajo otro problema en la negativa.

### 2. La intuición

Una activación es una **compuerta**. ReLU es una puerta de resorte: o deja pasar la señal tal cual o no deja pasar nada. Leaky ReLU es la misma puerta con una rendija. ELU, GELU, Swish y Mish son puertas que se cierran de a poco, con curvas en lugar de un corte seco.

### 3. Valores a mano

Para `z = −2`:

| Función | Fórmula | Salida |
|---|---|---|
| ReLU | `max(0, z)` | `0` |
| Leaky ReLU (α = 0.01) | `αz` si `z < 0` | `−0.02` |
| ELU (α = 1) | `e^z − 1` si `z < 0` | `e⁻² − 1 ≈ −0.865` |
| Swish / SiLU | `z · σ(z)` | `−2 · 0.119 ≈ −0.238` |

Para `z` positivo, ReLU, Leaky y ELU devuelven `z` sin cambios. GELU multiplica `z` por `Φ(z)`, la probabilidad de que una normal estándar sea menor que `z`: es una compuerta que se abre gradualmente.

![ReLU, Leaky ReLU y ELU](img/lineales-a-trozos.svg)

En la figura, Leaky usa `α = 0.1` para que la rendija se vea.

### 4. Calcularlas en código

```python
import math
import numpy as np

def sigmoide(x):
    return 1 / (1 + np.exp(-x))

PHI = np.vectorize(lambda v: 0.5 * (1 + math.erf(v / math.sqrt(2))))

ACT = {
    "ReLU": lambda x: np.maximum(x, 0),
    "Leaky": lambda x: np.where(x > 0, x, 0.01 * x),
    "ELU": lambda x: np.where(x > 0, x, np.expm1(x)),
    "GELU": lambda x: x * PHI(x),
    "Swish": lambda x: x * sigmoide(x),
    "Mish": lambda x: x * np.tanh(np.log1p(np.exp(x))),
}

x = np.array([-2.0, -0.5, 0.0, 1.0])
for nombre, f in ACT.items():
    h = 1e-5
    pendiente = (f(np.array(-2.0) + h) - f(np.array(-2.0) - h)) / (2 * h)
    print(f"{nombre:6s}", np.round(f(x), 3), " pendiente en -2:", round(float(pendiente), 3))

# neurona muerta: el sesgo quedó tan negativo que z < 0 para todos los datos
rng = np.random.default_rng(0)
X = rng.standard_normal((1000, 3))
z = X @ np.array([0.5, -0.3, 0.2]) - 5.0
print("máximo de z:", round(float(z.max()), 2))
print("gradiente medio ReLU :", float(np.mean(z > 0)))
print("gradiente medio Leaky:", float(np.mean(np.where(z > 0, 1, 0.01))))

grilla = np.linspace(-6, 6, 12001)
aprox = 0.5 * grilla * (1 + np.tanh(np.sqrt(2 / np.pi) * (grilla + 0.044715 * grilla**3)))
gelu_exacta = ACT["GELU"]
print("error máximo de GELU aproximada:", round(float(np.abs(aprox - gelu_exacta(grilla)).max()), 5))
```

En `z = −2`, las pendientes medidas son: ReLU `0`, Leaky `0.01`, ELU `0.135`, GELU `−0.085`, Swish `−0.091` y Mish `−0.108`. En las tres últimas la pendiente es negativa en ese punto porque no son monótonas: bajan un poco antes de subir.

![GELU, Swish y Mish](img/suaves.svg)

### 5. La neurona muerta

La segunda parte del código fabrica una neurona cuyo sesgo quedó en `−5`, como podría pasar tras un paso demasiado grande. El máximo de `z` sobre 1.000 datos es `−3.36`: nunca es positivo.

- Con **ReLU**, la derivada media es `0`. El gradiente de sus pesos de entrada es cero para todos esos datos, así que sus propios gradientes no la sacan de ahí.
- Con **Leaky ReLU**, la derivada media es `0.01`. Aprende despacio, pero puede recuperarse.

"Muerta" se refiere a **todos** los datos. Una ReLU que da cero solo para algunos está funcionando normalmente. Además, si cambian las capas anteriores, sus entradas cambian y puede revivir.

### GELU exacta y aproximada

GELU usa la función de error `erf`. Existe una aproximación con `tanh`; en el código, la mayor diferencia entre ambas en `[−6, 6]` es `0.00047`. Cuál es más rápida depende del hardware y la librería: medilo antes de decidir.

En Keras (no se ejecuta en esta lección):

```text
Dense(64, activation="relu")
Dense(64, activation="gelu")
Dense(64, activation="elu")
Dense(64), LeakyReLU()      # como capa aparte
```

### 6. Diagnóstico

1. Contá las neuronas ocultas cuya salida es cero en **todo** un lote grande.
2. Si son muchas con ReLU, probá bajar el learning rate antes de cambiar de activación: un paso muy grande es una causa frecuente.
3. Si persisten, probá Leaky ReLU o ELU.
4. Si cambiás de activación, revisá la inicialización y volvé a ajustar el learning rate. Compará con los mismos datos y varias semillas.

### 7. Cómo elegir y qué sigue

- **Punto de partida:** ReLU con He. Es barata y suele funcionar bien.
- **Si copiás una arquitectura conocida:** usá la activación que ella define (por ejemplo, GELU en BERT).
- **Si buscás décimas de mejora:** probá Swish o Mish, y medí. No hay una ganadora universal.
- **En la salida:** manda el problema (lineal, sigmoid o softmax).

En la [clase 110](../110-batch-normalization-layer-normalization/README.md) vas a controlar directamente qué valores le llegan a cada activación.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Cuánto vale Leaky ReLU con `α = 0.1` en `z = −3`?
2. ¿Por qué una ReLU muerta no se arregla con sus propios gradientes?
3. ¿Qué tienen GELU y Swish que ReLU no tiene en la zona negativa?
4. ¿Qué pasa si quitás todas las activaciones ocultas de un MLP de 5 capas?

**Respuestas**

1. `−0.3`.
2. Porque su derivada es cero para todos los datos y el gradiente que llega a sus pesos es cero.
3. Salidas y pendientes distintas de cero, con una curva suave y no monótona.
4. Las capas ocultas equivalen a una sola transformación lineal.

### Ideas para llevarte

- La activación decide tanto la salida como cuánto gradiente pasa.
- ReLU es simple y buena, con el riesgo de neuronas muertas.
- Las alternativas dejan pasar algo en la zona negativa.
- La mejor activación se decide midiendo, no por moda.

## 📖 Definiciones y características

- **Función de activación**: no linealidad aplicada elementwise tras la transformación lineal de una capa.
- **Saturación**: cuando la derivada se acerca a 0 → vanishing.
- **Monótona**: f(x) creciente en todo el dominio. ReLU/ELU/Leaky lo son; GELU/Swish/Mish no estrictamente.
- **Bounded**: salida acotada. Sigmoid (0,1), tanh (-1,1), softmax. La mayoría modernas no son bounded.
- **Smooth**: derivable continuamente. ReLU y Leaky ReLU no lo son en `x=0`; ELU (con α=1), GELU, Swish y Mish sí.

## 📂 Dataset / recursos

- Fashion-MNIST.
- Librerías: `tensorflow`, `keras`.

## 🧪 Ejercicios

1. **Plot de funciones**: graficar las 6 activaciones en `x ∈ [-3, 3]`.
2. **Comparación empírica**: entrenar MLP `[256, 128, 64]` con cada activación, mismo init He, mismo LR. Comparar val_accuracy tras 15 épocas.
3. **Dying ReLU**: con LR alto (0.1), entrenar con ReLU. Contar cuántas neuronas tienen `mean(activation) = 0` al final.
4. **Leaky ReLU al rescate**: repetir con Leaky. Verificar que el % de neuronas muertas baja.
5. **GELU vs ReLU en profundidad**: armar un MLP de 12 capas. Comparar GELU vs ReLU. GELU suele ganar.

## 📝 Homework verificable

Sobre Fashion-MNIST, MLP `[300, 200, 100, 50, 10]`:

1. Entrenar 4 modelos con: ReLU, Leaky ReLU(α=0.1), ELU, GELU.
2. Reportar val_accuracy y tiempo por época.
3. Para el mejor, inspeccionar % de neuronas "muertas" por capa.

**Criterio de aceptación**: GELU o ELU debe ganar en accuracy; Leaky/ELU/GELU deben tener < 5 % neuronas muertas; ReLU posiblemente más.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Cambio de ReLU a sigmoid en capa oculta para "ser más suave" | Vanishing immediato en redes profundas. **Fix**: usar GELU o Swish para suavidad sin vanishing. |
| Leaky ReLU con α=0.5 | Casi lineal, pierde la no linealidad útil. **Fix**: α ∈ [0.01, 0.1]. |
| `activation='swish'` no reconocido | Keras antiguo lo llama `'swish'`, TF moderno también soporta. Si error, usar `keras.layers.Activation(keras.activations.swish)`. |
| GELU en CPU es lento | Es más costosa que ReLU por la `erf`; cuánto se nota depende del hardware: medilo. |
| Mish en GPU sin implementación optimizada | TF puede no tener kernel cuda eficiente para Mish exacto. **Fix**: definirla con `x * tanh(softplus(x))` o cambiar a Swish. |

## ❓ Preguntas frecuentes

**❓ ¿Qué activación uso por default en 2026?**

- **MLP/CNN clásica**: ReLU o GELU.
- **Transformers**: GELU (es lo que usan BERT, GPT, ViT).
- **EfficientNet/MobileNet**: Swish (= SiLU).
- **Modelos profundos sin BN**: ELU o GELU (más estables).

**❓ Swish y SiLU son lo mismo?**

Sí, mismo formato (`x · sigmoid(x)`). SiLU es el nombre PyTorch; Swish es el nombre de Google.

**❓ ¿Por qué GELU en Transformers?**

Históricamente: BERT (2018) la eligió porque parecía funcionar mejor empíricamente. Hoy es estándar más por inercia/compatibilidad que por una ventaja categórica. En benchmarks recientes, Swish es competitiva.

**❓ ¿GELU exacta o aproximada?**

`tf.keras.activations.gelu(x, approximate=False)` usa `erf` exacta. `True` usa la aproximación tanh; la diferencia numérica es menor que 0.001. La ganancia de velocidad depende del hardware.

**❓ ¿La salida del modelo también lleva GELU?**

No. La activación final depende del problema (linear, sigmoid, softmax). GELU/ReLU son para capas ocultas.

## 🔗 Referencias

- Géron, **cap. 11** — *Better Activation Functions*.
- Krizhevsky et al. (2012), *AlexNet* — ReLU al mainstream.
- Clevert et al. (2015), *ELU*, ICLR.
- Hendrycks & Gimpel (2016), *Gaussian Error Linear Units (GELUs)*.
- Ramachandran et al. (2017), *Searching for Activation Functions*, ICLR — Swish.
- Misra (2019), *Mish: A Self Regularized Non-Monotonic Activation Function*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-109-activaciones-relu-elu-gelu-swish-mish-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-109-activaciones-relu-elu-gelu-swish-mish-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 110 — Batch Normalization, Layer Normalization](../110-batch-normalization-layer-normalization/README.md)
