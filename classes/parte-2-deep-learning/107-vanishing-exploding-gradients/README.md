# Clase 107 — Vanishing/exploding gradients

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 11** § *The Vanishing/Exploding Gradients Problems*. ⏱️ Duración estimada: **70 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Entender el problema central que estancó el Deep Learning hasta 2010: cuando un gradiente atraviesa muchas capas, **se desvanece** (sigmoid/tanh saturadas → multiplicas números < 1 muchas veces → ≈ 0) o **explota** (pesos grandes → > 1 muchas veces → ∞). Identificar los 4 culpables (activación, inicialización, profundidad, LR) y conocer las soluciones que destrabaron el campo: **Glorot/He init** (108), **ReLU y variantes** (109), **BatchNorm** (110), **Gradient clipping** (111).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Diagnosticar vanishing gradient: gradients en capas tempranas con norma ~ 1e-8.
- Diagnosticar exploding: `loss = nan` o gradients con norma ~ 1e+10.
- Inspeccionar gradientes con `tf.GradientTape` + `tf.norm`.
- Mapear cada solución al problema: init para arrancar bien, ReLU para no saturar, BN para estabilizar, clipping para evitar explosión.
- Explicar por qué sigmoid en MLPs profundos no escala (derivada máx. 0.25 → gradiente decae rápido).

## 🗺️ Temas

- Backprop como producto de derivadas a lo largo de capas.
- Sigmoid: `σ(x) · (1 - σ(x))` máxima 0.25 en `x=0`; satura a 0 en colas.
- Tanh: derivada máx. 1, pero también satura.
- ReLU: derivada 0 o 1 — no decae al multiplicar, pero genera "dying ReLU".
- Inicialización mala: pesos `N(0, 1)` → activaciones explotan; pesos `N(0, 0.01)` → vanishing.
- BatchNorm: normaliza dentro del forward pass para que cada capa reciba inputs con varianza controlada.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Capa | Un bloque que multiplica por pesos `W`, suma un sesgo y aplica una activación. |
| Activación | Función no lineal aplicada a cada número (sigmoid, tanh, ReLU). |
| Gradiente | Cuánto cambia el costo al mover cada peso: es la señal que permite aprender. |
| Backpropagation | Cálculo de gradientes desde la salida hacia la entrada, capa por capa. |
| Norma | El "largo" de un vector o matriz: un solo número que resume su tamaño. |

**Recorrido de la lección:** el problema → la intuición → un cálculo a mano → las derivadas → medirlo en código → diagnóstico → práctica.

### 1. El problema

En la [clase 100](../100-perceptron-mlp-y-backpropagation/README.md) viste que backpropagation aplica la regla de la cadena. En una red de 2 capas suele funcionar sin sobresaltos. En una de 10 o más puede pasar que las capas cercanas a la entrada reciban un gradiente diminuto y casi no cambien, o uno enorme que arruina los pesos. En esos casos agregar capas, que debería ayudar, empeora el entrenamiento.

### 2. La intuición

Pensá en el juego del teléfono descompuesto con diez personas. Si cada una repite el mensaje a un cuarto del volumen, la última de la fila no escucha nada: eso es el **vanishing**. Si cada una lo repite al triple del volumen, al final es un grito insoportable: eso es el **exploding**. El mensaje es la señal de error y cada persona es una capa. Lo que queremos es que cada capa lo pase **más o menos al mismo volumen**.

### 3. Un ejemplo que se puede hacer a mano

Imaginá una cadena de 10 capas con una sola neurona cada una. El gradiente que llega a la primera contiene, por cada capa que atraviesa, el producto `w · f'(z)`: el peso por la derivada de la activación.

| Factor por capa | Después de 10 capas | Qué pasa |
|---|---|---|
| `0.25` (sigmoid en su mejor punto, `w = 1`) | `0.25¹⁰ ≈ 0.00000095` | se desvanece |
| `1.0` | `1` | se conserva |
| `3.0` | `3¹⁰ = 59.049` | explota |

La clave es que es un **producto**, no una suma. Una diferencia modesta en cada capa se vuelve gigantesca al repetirse. Y en el caso de sigmoid, `0.25` es lo **máximo**: lejos de `z = 0` la derivada es todavía menor.

### 4. De dónde sale cada factor

![Derivadas de sigmoid, tanh y ReLU en función de z](img/derivadas.svg)

- **Sigmoid:** su derivada es `σ(z)·(1 − σ(z))`, como máximo `0.25`, y casi cero cuando `|z|` es grande (la neurona está **saturada**).
- **Tanh:** llega a `1`, pero solo en `z = 0`; en las colas también satura.
- **ReLU:** la derivada vale `1` para `z > 0` y `0` para `z < 0`. No achica la señal donde está activa, pero la corta donde no.

El otro factor son los pesos. Con pesos grandes la señal tiende a crecer capa tras capa; con pesos chicos se apaga. Por eso la activación y la inicialización se eligen juntas.

### 5. Medirlo en código

Armamos con NumPy una red de 10 capas de 100 neuronas, hacemos un forward y un backward con una señal de error al azar, y anotamos la norma del gradiente de los pesos de cada capa. No entrenamos nada: el problema ya se ve en el **primer paso**.

```python
import numpy as np

def sigmoide(z):
    return 1 / (1 + np.exp(-z))

# activación y su derivada (esta última, en función de z)
ACT = {
    "sigmoid": (sigmoide, lambda z: sigmoide(z) * (1 - sigmoide(z))),
    "tanh": (np.tanh, lambda z: 1 - np.tanh(z) ** 2),
    "relu": (lambda z: np.maximum(z, 0), lambda z: (z > 0).astype(float)),
}

def normas_por_capa(nombre, desvio, capas=10, n=100, seed=0):
    rng = np.random.default_rng(seed)
    f, df = ACT[nombre]
    a = rng.standard_normal((256, n))
    Ws, zs, entradas = [], [], []
    for _ in range(capas):                      # forward: guardo W y z
        W = rng.normal(0, desvio, (n, n))
        entradas.append(a)
        z = a @ W
        a = f(z)
        Ws.append(W)
        zs.append(z)
    g = rng.standard_normal(a.shape) / len(a)   # señal de error en la salida
    normas = []
    for i in reversed(range(capas)):            # backward: regla de la cadena
        delta = g * df(zs[i])
        normas.append(np.linalg.norm(entradas[i].T @ delta))
        g = delta @ Ws[i].T
    return np.array(normas[::-1])               # índice 0 = capa de entrada

for nombre, desvio in [("sigmoid", 0.1), ("relu", np.sqrt(2 / 100)), ("relu", 1.0)]:
    g = normas_por_capa(nombre, desvio)
    print(f"{nombre:8s} desvío {desvio:.3f}  capa 1: {g[0]:.2e}  capa 10: {g[-1]:.2e}")
```

Salida:

| Caso | Capa 1 (cerca de la entrada) | Capa 10 (cerca de la salida) |
|---|---|---|
| Sigmoid, pesos con desvío 0.1 | `2.74e-06` | `7.45e-01` |
| ReLU, pesos con desvío `√(2/100)` | `3.96e+00` | `3.39e+00` |
| ReLU, pesos con desvío 1.0 | `1.75e+08` | `1.50e+08` |

![Norma del gradiente en cada una de las diez capas para los tres casos](img/gradiente-por-capa.svg)

Tres lecturas:

- Con **sigmoid**, la primera capa recibe un gradiente cientos de miles de veces más chico que la última. Con un mismo learning rate, una aprende y la otra está prácticamente quieta.
- Con **ReLU y pesos bien escalados**, las diez capas reciben gradientes del mismo orden.
- Con **pesos grandes**, todos los gradientes son del orden de `1e8`. Acá no hay una capa peor que otra: la señal creció en el forward y cada gradiente arrastra ese crecimiento. Un paso con ese gradiente destruye los pesos.

El desvío `√(2/100)` no es casual: es la inicialización de He, tema de la clase siguiente.

### 6. Diagnóstico

1. **La loss no se mueve.** Medí la norma del gradiente por capa. Si cae varios órdenes de magnitud hacia la entrada, es vanishing.
2. **La loss salta o aparece `nan`.** Medí la norma justo antes: si crece sin freno, es exploding.
3. **Muchas salidas son siempre cero.** Revisá si hay neuronas ReLU muertas.
4. **Nada de lo anterior.** El problema puede estar en los datos (sin escalar, etiquetas mal armadas) y no en los gradientes.

En Keras, la medición se hace así (no se ejecuta en esta lección):

```text
with tf.GradientTape() as tape:
    loss = loss_fn(y, model(X, training=True))
grads = tape.gradient(loss, model.trainable_variables)
for var, g in zip(model.trainable_variables, grads):
    print(var.name, float(tf.norm(g)))
```

### 7. Cuándo preocuparse y qué sigue

En redes de 2 o 3 capas es raro notar el problema. Aparece con profundidad, con activaciones que saturan y en redes recurrentes, donde la misma matriz se multiplica una vez por cada paso de tiempo. Las próximas clases atacan una causa cada una: inicialización ([108](../108-inicializacion-glorot-he/README.md)), activaciones ([109](../109-activaciones-relu-elu-gelu-swish-mish/README.md)), normalización ([110](../110-batch-normalization-layer-normalization/README.md)) y clipping ([111](../111-gradient-clipping/README.md)).

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Si cada capa multiplica el gradiente por `0.5`, ¿cuánto queda después de 10 capas?
2. ¿Por qué sigmoid en la capa de salida no genera el mismo problema?
3. En la tabla del código, ¿por qué el caso con desvío 1.0 es malo aunque las capas 1 y 10 se parezcan?
4. La norma del gradiente es `1e-9` en la capa 1 y `0.1` en la última. ¿Qué probarías primero?

**Respuestas**

1. `0.5¹⁰ = 1/1024`, alrededor de `0.001`.
2. Porque aparece una sola vez: no se acumula un factor chico por cada capa.
3. Porque importa también el tamaño absoluto: gradientes de `1e8` hacen pasos gigantes.
4. Cambiar las activaciones ocultas a ReLU (u otra que no sature) con inicialización He.

### Ideas para llevarte

- El gradiente de una capa temprana es un producto de muchos factores.
- Factores menores que 1 lo desvanecen; mayores que 1 lo hacen explotar.
- La activación y la escala de los pesos deciden esos factores.
- Mirar la norma del gradiente por capa es el diagnóstico más directo.

## 📖 Definiciones y características

- **Vanishing gradient**: las derivadas se acercan a 0 al propagar hacia atrás → capas tempranas no aprenden.
- **Exploding gradient**: las derivadas crecen sin límite → pesos divergen, `loss = nan`.
- **Saturación**: una activación está saturada cuando su derivada ≈ 0 (sigmoid en `|x| > 5`).
- **Dying ReLU**: una neurona ReLU queda con salida siempre 0 → gradiente 0 → no se actualiza más. Solución: Leaky ReLU, ELU, init He.
- **Gradient norm**: `||∂L/∂W||₂`. Indicador visualizable durante el entrenamiento.

## 📂 Dataset / recursos

- Fashion-MNIST.
- Librerías: `tensorflow`, `keras`, `matplotlib`.

## 🧪 Ejercicios

1. **Diagnóstico vanishing**: entrenar un MLP de 10 capas con `sigmoid` activations e init default. Inspeccionar gradientes de la primera capa vs la última. Verificar que los de la primera son órdenes de magnitud más chicos.
2. **Mismo experimento con ReLU**: comparar gradients. Mejor pero aún heterogéneo.
3. **Exploding**: forzar init `RandomNormal(stddev=5)`. Observar `loss = nan` en pocas iteraciones.
4. **Norma del gradiente por capa**: con `tf.GradientTape`, calcular `tf.norm(g)` para cada peso y graficar a lo largo del entrenamiento.
5. **Solución sencilla**: cambiar a `He init` + `ReLU` + `BatchNorm` y mostrar que el problema desaparece (anticipa las siguientes 4 clases).

## 📝 Homework verificable

Construir un MLP de 20 capas y reportar entrenamiento bajo 4 condiciones:

1. Sigmoid + Glorot init.
2. ReLU + Glorot init.
3. ReLU + He init.
4. ReLU + He init + BatchNorm.

Para cada uno: graficar `loss` durante 20 épocas + reportar val_accuracy final.

**Criterio de aceptación**: (1) prácticamente no aprende; (2) aprende lento; (3) aprende razonable; (4) aprende rápido y mejor. La diferencia visual debe ser dramática.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `loss = nan` | Exploding. **Fix**: bajar LR, agregar gradient clipping, revisar init. |
| `loss` se queda en valor constante alto | Vanishing. **Fix**: ReLU + He init. |
| Accuracy en train baja, val baja | El modelo no aprende. **Diagnóstico**: imprimir gradient norms; si la primera capa tiene `norma ~ 1e-10`, es vanishing. |
| 50 % de las neuronas tienen salida 0 todo el tiempo | Dying ReLU. **Fix**: Leaky ReLU o ELU. |
| Después de unas épocas la loss salta a `nan` | Exploding tardío. **Fix**: gradient clipping (clase 111). |

## ❓ Preguntas frecuentes

**❓ ¿Por qué sigmoid no funciona en MLPs profundos pero sí en la última capa?**

Porque la última capa tiene solo 1 multiplicación; las capas profundas multiplican N veces. `(0.25)¹⁰ ≈ 10⁻⁶` → desaparece. En la última capa, sigmoid sí sirve para probabilidades.

**❓ ¿Cuánto es "profundo"?**

A partir de 5-10 capas Dense (más con BN). En CNNs, con BN o residuals se llega a 100+. Los Transformers apilan decenas de bloques apoyándose en conexiones residuales y LayerNorm.

**❓ ¿BatchNorm "soluciona" todo?**

No: reduce mucho el vanishing/exploding al normalizar las activaciones, pero no lo garantiza. Pero tiene problemas propios (batch chico, dependencia entre muestras) — clase 110 entra en detalle.

**❓ ¿GELU/Swish ayudan?**

Sí. Son activaciones más suaves que ReLU (sin "muerte"), usadas en transformers modernos (BERT, GPT). Clase 109.

**❓ ¿Esto sigue siendo relevante con LLMs?**

Sí — los LLMs suelen usar una combinación de LayerNorm + residual + GELU + init cuidadoso (Xavier/Glorot custom) precisamente para esto. Sin estas piezas, entrenarlos sería mucho más difícil.

## 🔗 Referencias

- Géron, **cap. 11** — *Training Deep Neural Networks*.
- Hochreiter (1991), thesis — primera descripción del vanishing gradient.
- Bengio, Simard & Frasconi (1994), *Learning Long-Term Dependencies with Gradient Descent is Difficult*.
- Glorot & Bengio (2010), *Understanding the difficulty of training deep feedforward neural networks*, AISTATS.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-107-vanishing-exploding-gradients-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-107-vanishing-exploding-gradients-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 108 — Inicialización (Glorot, He)](../108-inicializacion-glorot-he/README.md)
