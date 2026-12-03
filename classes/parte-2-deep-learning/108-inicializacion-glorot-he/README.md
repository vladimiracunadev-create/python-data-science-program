# Clase 108 — Inicialización (Glorot, He)

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 11** § *Glorot and He Initialization*. ⏱️ Duración estimada: **55 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Saber **inicializar los pesos** de cada capa para que la varianza de las activaciones y de los gradientes se mantenga estable a lo largo del forward y backward pass. Diferenciar **Glorot (Xavier)** —para sigmoid/tanh— de **He (Kaiming)** —para ReLU y variantes—. Saber cuál usa Keras por default y cuándo cambiarlo.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Explicar la idea: `Var(W) ≈ 1 / fan_in` (o promedio fan_in/fan_out) para preservar varianza.
- Aplicar `kernel_initializer='glorot_uniform'` (default Keras), `'he_normal'`, `'he_uniform'`.
- Calcular a mano los límites de la distribución para Glorot uniform: `±√(6/(fan_in+fan_out))`.
- Reconocer que la combinación correcta es **He init + ReLU**, **Glorot + tanh/sigmoid**.
- Inspeccionar el efecto visualmente: histogramas de activaciones por capa.

## 🗺️ Temas

- ¿Por qué importa la varianza? Productos de N capas amplifican o atenúan exponencialmente.
- Glorot (2010): `Var(W) = 2/(fan_in + fan_out)`. Asume activación lineal/simétrica.
- He (2015): `Var(W) = 2/fan_in`. Compensa que ReLU "mata" la mitad de las salidas.
- Distribuciones: `uniform` o `normal`. Equivalentes prácticamente.
- LeCun init: `Var(W) = 1/fan_in`. Para SELU.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Inicialización | Los valores con los que arrancan los pesos, antes de entrenar. |
| Varianza | Cuánto se dispersan unos números alrededor de su media. |
| Desvío estándar | La raíz cuadrada de la varianza. |
| `fan_in` | Cuántas entradas recibe cada neurona de la capa. |
| `fan_out` | Cuántas salidas produce la capa. |

**Recorrido de la lección:** el problema → la intuición → la cuenta a mano → Glorot y He → experimento → diagnóstico → práctica.

### 1. El problema

Antes del primer dato hay que poner algún número en cada peso. No pueden ser todos iguales: dos neuronas con los mismos pesos calculan lo mismo, reciben el mismo gradiente y siguen siendo gemelas. Se eligen al azar, y la pregunta es **con qué tamaño**. Como viste en la [clase 107](../107-vanishing-exploding-gradients/README.md), si son muy chicos la señal se apaga y si son muy grandes explota.

### 2. La intuición

Cada neurona es como un mezclador de audio con muchos canales. Si tiene 500 canales y cada uno entra a volumen completo, la mezcla satura. Si tiene 5, hace falta subir más cada canal. La **varianza** de cada peso tiene que ser inversamente proporcional a la cantidad de entradas.

### 3. La cuenta a mano

Una neurona calcula `z = w₁x₁ + … + wₙxₙ`. Si pesos y entradas son independientes, con media cero y entradas de varianza `1`:

`Var(z) = n · Var(w)`

| `n` (fan_in) | `Var(w)` | `Var(z)` |
|---|---|---|
| 4 | 1 | 4 |
| 256 | 1 | 256 (desvío 16) |
| 256 | `1/256` | 1 |

Para que la salida tenga la misma dispersión que la entrada hace falta `Var(w) = 1/fan_in`.

![Conexiones de una capa densa con cuatro entradas y tres salidas](img/fan-in-fan-out.svg)

### 4. Glorot y He

Hay dos detalles más.

**El backward también cuenta.** El gradiente viaja en sentido contrario y suma sobre `fan_out` conexiones, así que pediría `Var(w) = 1/fan_out`. Salvo que `fan_in = fan_out`, no se pueden cumplir las dos condiciones. **Glorot** usa un compromiso: `Var(w) = 2 / (fan_in + fan_out)`.

**ReLU apaga la mitad.** Con una preactivación simétrica alrededor de cero, ReLU pone en cero los negativos y la media de los cuadrados cae a la mitad. **He** lo compensa duplicando: `Var(w) = 2 / fan_in`.

En su versión uniforme, `U(−L, L)` tiene varianza `L²/3`. Por eso Glorot uniform usa `L = √(6/(fan_in + fan_out))`. Para una capa de 300 entradas y 100 salidas, `L = √(6/400) ≈ 0.1225`.

### 5. El experimento

Pasamos 1.000 ejemplos por 10 capas de 256 neuronas sin entrenar y miramos el desvío de las salidas.

```python
import numpy as np

def desvios_por_capa(activacion, desvio, capas=10, n=256, seed=0):
    rng = np.random.default_rng(seed)
    a = rng.standard_normal((1000, n))
    out = []
    for _ in range(capas):
        W = rng.normal(0, desvio, (n, n))   # n es fan_in y también fan_out
        a = activacion(a @ W)
        out.append(float(a.std()))
    return out

def relu(z):
    return np.maximum(z, 0)

n = 256
casos = {"chico (0.01)": 0.01, "grande (1.0)": 1.0,
         "Glorot": np.sqrt(2 / (n + n)), "He": np.sqrt(2 / n)}
for nombre, d in casos.items():
    s = desvios_por_capa(relu, d)
    print(f"ReLU, {nombre:13s} capa 1: {s[0]:.3g}  capa 10: {s[-1]:.3g}")

for nombre in ["Glorot", "He"]:
    a = desvios_por_capa(np.tanh, casos[nombre])
    print(f"tanh, {nombre:7s} capa 1: {a[0]:.3f}  capa 10: {a[-1]:.3f}")

# cuántas salidas de la capa 10 quedan casi saturadas con tanh
for nombre in ["Glorot", "He"]:
    rng = np.random.default_rng(0)
    a = rng.standard_normal((1000, n))
    for _ in range(10):
        a = np.tanh(a @ rng.normal(0, casos[nombre], (n, n)))
    print(f"tanh, {nombre:7s} salidas con |a| > 0.9: {np.mean(np.abs(a) > 0.9):.1%}")

limite = np.sqrt(6 / (300 + 100))
print("límite Glorot uniform (300, 100):", round(float(limite), 4))
```

Resultados con ReLU:

| Desvío de los pesos | Capa 1 | Capa 10 |
|---|---|---|
| 0.01 | `0.094` | `3.04e-10` |
| 1.0 | `9.4` | `3.04e+10` |
| Glorot (`0.0625`) | `0.588` | `0.0276` |
| He (`0.0884`) | `0.831` | `0.883` |

![Desvío de las salidas en cada capa con cuatro inicializaciones](img/varianza-por-capa.svg)

He mantiene la escala prácticamente constante. Glorot con ReLU la va perdiendo: con `fan_in = fan_out`, cada capa multiplica el desvío por cerca de `1/√2`. Cuantas más capas, peor.

Con **tanh** la historia cambia. Glorot termina con desvío `0.235` y He con `0.564`. Un desvío mayor no es automáticamente mejor: con He, el `6.8%` de las salidas de la capa 10 supera `0.9` en valor absoluto, donde tanh ya satura; con Glorot, `0.0%`. Es un compromiso entre perder señal y saturar.

### Cómo se escribe en Keras

No se ejecuta en esta lección:

```text
Dense(64, activation="tanh")                                  # default: glorot_uniform
Dense(64, activation="relu", kernel_initializer="he_normal")  # para ReLU
Dense(64, activation="selu", kernel_initializer="lecun_normal")
```

Los sesgos arrancan en cero por defecto. De romper la simetría ya se encargan los pesos.

### 6. Diagnóstico

1. **Imprimí el desvío de las activaciones** por capa con un solo lote, antes de entrenar.
2. **Si decrece sin parar**, la inicialización es chica para esa activación.
3. **Si crece sin parar**, es grande.
4. **Si el primer lote está bien y después se rompe**, mirá el learning rate: la inicialización solo controla el punto de partida.

### 7. Cuándo importa y qué sigue

La regla práctica: Glorot para tanh y sigmoid, He para ReLU y sus variantes, LeCun para SELU. Pesa más en redes profundas sin normalización. Cuando cargás pesos preentrenados ([clase 112](../112-transfer-learning-unsupervised-pretraining/README.md)), solo se inicializan las capas nuevas. En la [clase 109](../109-activaciones-relu-elu-gelu-swish-mish/README.md) vas a ver las activaciones que condicionan esta elección.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Qué desvío usa He para una capa con `fan_in = 200`?
2. ¿Por qué no se pueden inicializar todos los pesos en cero?
3. Una capa tiene 100 entradas y 300 salidas. ¿Cuál es la varianza de Glorot?
4. Con ReLU y Glorot, el desvío de las activaciones se achica capa tras capa. ¿Qué cambiás?

**Respuestas**

1. `√(2/200) = 0.1`.
2. Porque las neuronas de una capa no se diferenciarían entre sí.
3. `2/400 = 0.005`.
4. Pasar a He, que compensa la mitad que ReLU apaga.

### Ideas para llevarte

- La varianza de una neurona crece con la cantidad de entradas.
- Por eso la varianza de los pesos se divide por `fan_in` (o el promedio con `fan_out`).
- He duplica la varianza para compensar a ReLU.
- Un buen arranque no garantiza un buen entrenamiento, pero uno malo puede impedirlo.

## 📖 Definiciones y características

- **`fan_in`**: número de entradas a la capa (= units de la capa anterior).
- **`fan_out`**: número de salidas (= units de la capa).
- **Glorot uniform**: `U(-√(6/(fan_in+fan_out)), +√(6/(fan_in+fan_out)))`. Default de Keras `Dense`.
- **He normal**: `N(0, √(2/fan_in))`. Recomendado para ReLU, Leaky ReLU, ELU.
- **LeCun normal**: `N(0, √(1/fan_in))`. Para SELU (self-normalizing networks).
- **Inicialización por capa**: `Dense(64, kernel_initializer='he_normal', bias_initializer='zeros')`.

## 📂 Dataset / recursos

- Fashion-MNIST.
- Librerías: `tensorflow`, `keras`, `matplotlib`.

## 🧪 Ejercicios

1. **Inspección de defaults**: para `Dense(128, input_shape=(784,))`, imprimir `model.layers[0].kernel.numpy()`. Calcular la varianza empírica y compararla con la teórica de Glorot.
2. **Comparación**: entrenar MLP `[512, 256, 128, 64, 10]` con ReLU. Probar 3 inits: Glorot, He, RandomNormal(stddev=0.01). Graficar val_loss en las 3.
3. **Histogramas de activaciones**: para cada capa del modelo bien inicializado, plot del histograma de salidas para un batch. Verificar que la varianza se mantiene similar entre capas.
4. **He init + Tanh**: probar la combinación incorrecta (He con tanh). Comparar contra Glorot + tanh. Verificar que importa.
5. **Reset y reproducibilidad**: con `tf.random.set_seed(42)` + `np.random.seed(42)`, entrenar 2 veces y verificar que da idéntico. Sin seed, varía.

## 📝 Homework verificable

Sobre MLP `[300, 200, 100, 50, 10]` con ReLU sobre Fashion-MNIST:

1. Entrenar con 3 inits: default Glorot, He uniform, He normal.
2. Reportar val_accuracy tras 20 épocas para cada uno.
3. Para el mejor (He init), inspeccionar la norma de cada `kernel` antes y después del entrenamiento.

**Criterio de aceptación**: He init debe igualar o superar Glorot por ≥ 0.5 pp; la norma de los kernels post-entrenamiento debe ser similar entre capas (no orders of magnitude apart).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Modelo arranca lento con ReLU | Estás usando Glorot por default. **Fix**: `kernel_initializer='he_normal'`. |
| `RandomNormal(stddev=0.01)` por costumbre de viejos tutoriales | Vanishing inmediato. **Fix**: usar Glorot/He según la activación. |
| Reset de pesos no funciona con `model.set_weights(initial)` | Hay que guardar `initial = [w.numpy() for w in model.weights]` ANTES de entrenar; copy by reference falla. |
| Bias init `glorot_uniform` por error | Bias debe arrancar en `zeros` (default). Init aleatorio del bias es innecesario y empeora init de Glorot/He. |
| Inicializar igual una capa convolucional que una Dense | `fan_in` para Conv es `kernel_h × kernel_w × input_channels`. Keras lo maneja bien si pasás el initializer por nombre. |

## ❓ Preguntas frecuentes

**❓ ¿Glorot uniform o normal?**

Para Glorot, casi indistinguible en práctica. Keras default es `glorot_uniform`. Para He, `he_normal` es ligeramente preferido pero las diferencias son ínfimas.

**❓ ¿LeCun init cuándo?**

Solo con SELU (activación que se auto-normaliza). Esto fue un experimento de 2017 (Klambauer et al.) que perdió tracción frente a BatchNorm + ReLU/GELU.

**❓ ¿BatchNorm hace innecesaria la inicialización?**

Casi. BN normaliza el output dentro del forward → init importa menos. Pero un mal init aún hace que las primeras épocas sean inestables.

**❓ ¿Init para Transformers?**

Combinación cuidadosa: linears con `truncated_normal(stddev=0.02)` (GPT/BERT-style), embeddings con normales escaladas. Los Transformers se ven en la clase 143.

**❓ ¿Por qué `fan_in + fan_out` en Glorot?**

Es el promedio armónico de "preservar varianza en forward (`1/fan_in`)" y "preservar varianza en backward (`1/fan_out`)". Es un compromiso entre ambas condiciones.

## 🔗 Referencias

- Géron, **cap. 11** — *Glorot and He Initialization*.
- Glorot & Bengio (2010), *Understanding the difficulty of training deep feedforward neural networks*, AISTATS.
- He, Zhang, Ren & Sun (2015), *Delving Deep into Rectifiers*, ICCV — paper original de He init.
- [Keras initializers](https://keras.io/api/layers/initializers/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-108-inicializacion-glorot-he-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-108-inicializacion-glorot-he-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 109 — Activaciones: ReLU, ELU, GELU, Swish, Mish](../109-activaciones-relu-elu-gelu-swish-mish/README.md)
