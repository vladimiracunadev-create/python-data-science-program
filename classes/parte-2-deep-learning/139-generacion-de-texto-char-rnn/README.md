# Clase 139 — Generación de texto char-RNN

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 16** § *Generating Shakespearean Text Using a Character RNN*. ⏱️ Duración estimada: **70 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Construir un **modelo de lenguaje autoregresivo a nivel carácter** — el ejercicio canónico de Karpathy 2015 sobre Shakespeare. Entender **next-token prediction** como tarea de pre-training (la base de todo LLM moderno), **sampling** con temperatura, y por qué char-RNN fue importante históricamente aunque hoy se hace con tokens BPE y Transformers.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Construir un vocabulario de caracteres (`stoi`, `itos` dicts).
- Generar samples `(window, target)` donde el target es el siguiente carácter.
- Entrenar un modelo `Embedding → LSTM → Dense(vocab_size)` con cross-entropy.
- Implementar **sampling** autoregresivo: `softmax → multinomial → next char → feed back`.
- Aplicar **temperatura**: `logits / T` antes de softmax — bajo T = más determinista, alto T = más random.

## 🗺️ Temas

- Tokenización a nivel carácter vs word vs BPE.
- Stateful vs stateless RNN: `stateful=True` para mantener `h` entre batches.
- Loss: cross-entropy sobre vocab_size.
- Sampling: greedy vs categorical multinomial vs top-k vs nucleus.
- Temperatura como control de creatividad.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Token | Unidad que el modelo predice; acá, un carácter. |
| Vocabulario | Lista de tokens distintos. |
| Logits | Puntajes sin normalizar, uno por token. |
| Temperatura (`T`) | Número que hace el muestreo más o menos arriesgado. |
| Perplexity | `exp(pérdida)`: entre cuántas opciones "duda" el modelo. |

**Recorrido de la lección:** el problema → pares de entrada y objetivo → cuánto ayuda el contexto → temperatura → generación → la red → diagnóstico.

### 1. El problema y la intuición

Un modelo de lenguaje responde una sola pregunta: dado lo escrito, ¿qué viene después? Es el teclado predictivo de un teléfono, letra por letra. Para generar texto se elige un carácter, se agrega y se repite.

El objetivo de entrenamiento sale del propio texto. Con `hola` y contexto de 3, la entrada es `hol` y el objetivo `a`. Entrenando con secuencias completas, la entrada `hol` tiene como objetivo `ola`: la misma ventana corrida un lugar.

![Ventana de caracteres y su objetivo desplazado una posición](img/ventana-objetivo.svg)

### 2. Cuánto ayuda el contexto

Antes de una red, probemos con **conteos**: para cada contexto, contar qué carácter siguió. No es una RNN, pero permite ver la tarea completa y sirve de baseline. El corpus es un texto sintético muy repetitivo.

```python
import numpy as np

texto = "la casa es de la nena. la nena pasea en la plaza. el nene come pan en casa. " * 20
chars = sorted(set(texto))
stoi = {c: i for i, c in enumerate(chars)}
V = len(chars)
corte = int(0.8 * len(texto))
print("vocabulario:", V, "| pérdida al azar ln(V):", round(float(np.log(V)), 2))

def contar(k, hasta):
    tabla = {}
    for i in range(k, hasta):
        fila = tabla.setdefault(texto[i - k:i], np.zeros(V))
        fila[stoi[texto[i]]] += 1
    return tabla

for k in (1, 2, 4):
    tabla = contar(k, corte)
    perdidas = []
    for i in range(corte, len(texto)):
        c = tabla.get(texto[i - k:i], np.zeros(V)) + 0.1      # suavizado
        perdidas.append(-np.log(c[stoi[texto[i]]] / c.sum()))
    ce = np.mean(perdidas)
    print(f"contexto {k}: cross-entropy {ce:.2f}  perplexity {np.exp(ce):.2f}")
```

Con 13 caracteres, adivinar al azar cuesta `ln 13 ≈ 2.56`. La pérdida baja a 1.15, 0.58 y 0.19 con contextos 1, 2 y 4. Los números son tan bajos porque la validación repite las mismas frases del entrenamiento: esto mide memorización, no generalización.

Una tabla de conteos crece mucho al alargar el contexto y no sabe nada de contextos que nunca vio. Una RNN, en cambio, comprime la historia en un estado de tamaño fijo y comparte parámetros entre contextos.

### 3. Temperatura, a mano

Con logits `[2, 1, 0]`, se divide por `T` y se aplica softmax:

```python
def softmax(z):
    p = np.exp(z - z.max())
    return p / p.sum()

logits = np.array([2.0, 1.0, 0.0])
for T in (0.5, 1.0, 2.0):
    print("T =", T, softmax(logits / T).round(3))
```

![Probabilidades de tres tokens con temperatura 0.5, 1 y 2](img/temperatura.svg)

Con `T = 0.5` el favorito pasa a 0.867; con `T = 2` baja a 0.506. La temperatura no cambia el orden ni vuelve más sabio al modelo: solo reparte la probabilidad.

**Top-k** deja los `k` tokens más probables y renormaliza. **Top-p** (nucleus) deja el conjunto más chico cuya probabilidad acumulada alcanza `p`. No hay un valor de `k` o `p` que sirva para todo.

### 4. Generar

```python
rng = np.random.default_rng(1)
tabla = contar(3, len(texto))

def generar(inicio, n, T):
    salida = inicio
    for _ in range(n):
        c = tabla.get(salida[-3:], np.zeros(V)) + 0.05
        p = softmax(np.log(c) / T)
        salida += chars[rng.choice(V, p=p)]       # muestrear y realimentar
    return salida

for T in (0.3, 1.0, 2.0):
    print(T, repr(generar("la ", 60, T)))
```

En esta corrida, con `T = 0.3` el texto repite frases del corpus y cae en bucles; con 1.0 mezcla más; con 2.0 aparecen secuencias sin sentido. Al caer en un contexto que nunca vio, la tabla elige casi al azar y le cuesta volver.

### 5. La versión con red recurrente

Sin ejecutar:

```text
model = keras.Sequential([
    keras.layers.Embedding(vocab_size, 64),
    keras.layers.GRU(128, return_sequences=True),   # un estado por posición
    keras.layers.Dense(vocab_size),                 # logits
])
model.compile(optimizer="adam",
    loss=keras.losses.SparseCategoricalCrossentropy(from_logits=True))
```

Con `stateful=True`, el estado final de cada lote inicia el siguiente. Eso exige que la fila `i` de un lote continúe la fila `i` del anterior, sin mezclar, y reiniciar el estado entre epochs o documentos.

### 6. Diagnóstico y qué sigue

- **Pérdida cerca de `ln V`:** el modelo no aprendió. Verificá que el objetivo esté corrido un lugar.
- **Pérdida casi nula:** revisá que el objetivo no esté dentro de la entrada y que no haya texto repetido entre train y validación.
- **Bucles:** probá más temperatura o top-p.
- **Texto incoherente:** bajá la temperatura y mirá la pérdida.

La **clase 140** usa secuencias de texto para una tarea distinta: asignar una sola etiqueta a todo el documento.

### Practicá antes de los ejercicios

1. Para el texto `datos` con contexto 4, ¿qué entrada y objetivo salen?
2. ¿Cuál es la pérdida esperable con 65 caracteres y predicciones uniformes?
3. ¿Qué pasa cuando `T` tiende a 0?
4. ¿La temperatura de muestreo cambia los pesos del modelo?

**Respuestas**

1. Entrada `dato`, objetivo `s`.
2. `ln 65 ≈ 4.17`.
3. El muestreo tiende a elegir siempre el más probable (greedy).
4. No: se aplica al generar.

### Ideas para llevarte

- El texto aporta sus propias etiquetas: el carácter siguiente.
- La pérdida se interpreta contra `ln V`.
- Temperatura, top-k y top-p cambian el muestreo, no los pesos.
- Un corpus repetitivo infla las métricas.

## 📖 Definiciones y características

- **Next-token prediction**: predecir `x_{t+1}` dado `x_1, ..., x_t`. Self-supervised.
- **Vocabulario**: lista única de caracteres del corpus.
- **Stateful RNN**: hidden state persiste entre batches consecutivos. Útil para corpus largo.
- **Sampling temperatura**: `p_i = softmax(logits / T)`. T < 1 más confiado; T > 1 más diverso.
- **Top-k sampling**: solo considerar los `k` tokens más probables. Valores como `k=40-50` son habituales, no universales.

## 📂 Dataset / recursos

- Tiny Shakespeare (~1 MB de obras): https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt
- Librerías: `tensorflow`, `keras`, `numpy`.

## 🧪 Ejercicios

1. **Vocab + encoding**: tokenizar el texto a ints. Reportar `vocab_size`.
2. **Modelo**: `Embedding(vocab_size, 64) → GRU(128, return_sequences=True) → Dense(vocab_size)`.
3. **Train**: pasar batches de longitud 100; loss = `sparse_categorical_crossentropy`.
4. **Sample**: implementar función que genera N caracteres con T=1.0, T=0.5, T=1.5. Comparar outputs.
5. **Top-k**: implementar `np.argpartition(logits, -k)` antes de muestrear.

## 📝 Homework verificable

Generar Shakespeare:

1. Entrenar `Embedding(64) → GRU(256, return_sequences=True, stateful=True) → Dense(vocab_size)` por 10 épocas.
2. Generar 1000 caracteres comenzando con "ROMEO:" a temperaturas 0.3, 0.7, 1.2.
3. Reportar val_loss y muestras de output.

**Criterio de aceptación**: val_loss < 1.5 (vs ln(65) ≈ 4.17 al azar, con 65 caracteres); las muestras a T=0.7 tienen palabras reconocibles y estructura de obra teatral.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Output es gibberish total | Modelo no entrena (loss alta) o T demasiado alto. **Fix**: revisar loss; bajar T. |
| Output es siempre la misma frase | T = 0 o muy bajo. **Fix**: T = 0.5 - 1.0. |
| OOM al generar 10 000 chars | Stateful + sin truncar window. **Fix**: usar window deslizante. |
| `argmax` greedy → loops ("the the the the") | Greedy sin diversidad. **Fix**: sampling con temperatura. |
| Vocabulario incluye chars raros que aparecen 1 sola vez | Aumenta vocab innecesariamente. **Fix**: filtrar chars con freq < 10. |

## ❓ Preguntas frecuentes

**❓ ¿char-RNN vs word-RNN vs BPE?**

Char es simple, no tiene problema de OOV pero los outputs son largos. Word es eficiente pero pierde con palabras nuevas. **BPE / SentencePiece** (clase 145) es el estándar moderno.

**❓ ¿Esto es un "LLM"?**

Conceptualmente sí: next-token prediction. La diferencia con GPT es escala (parámetros, datos) y arquitectura (Transformer vs RNN). Mismo objetivo.

**❓ ¿Sampling estrategias avanzadas?**

Top-k, **nucleus / top-p** (Holtzman et al. 2020), beam search. Una combinación habitual: top-p con `p=0.9` + temperatura.

**❓ ¿Cómo evaluar generación?**

Perplexity (`exp(loss)`) automática. Para calidad subjetiva, evaluadores humanos o métricas como BLEU, ROUGE, BERTScore.

**❓ ¿Char-RNN sirve para algo en 2026?**

Sí: NER muy específico, dominios con vocabulario muy chico, o como baseline. Para generación de texto serio → Transformer + BPE.

## 🔗 Referencias

- Géron, **cap. 16** — *Generating Shakespearean Text*.
- Karpathy (2015), *The Unreasonable Effectiveness of Recurrent Neural Networks* (blog).
- Holtzman et al. (2020), *The Curious Case of Neural Text Degeneration (nucleus sampling)*, ICLR.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-139-generacion-de-texto-char-rnn-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-139-generacion-de-texto-char-rnn-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 140 — Análisis de sentimiento](../140-analisis-de-sentimiento/README.md)
