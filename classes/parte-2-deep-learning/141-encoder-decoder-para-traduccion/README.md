# Clase 141 — Encoder-Decoder para traducción

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 16** § *Encoder–Decoder Network for Neural Machine Translation*. ⏱️ Duración estimada: **80 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Implementar la arquitectura **seq2seq** (Sutskever, Vinyals & Le 2014) — un **encoder** que comprime la oración fuente en un vector de contexto + un **decoder** que genera la oración destino token por token. Conocer **teacher forcing** (durante training, el decoder ve los targets reales como input) vs **inference autoregresiva**. Esta arquitectura es la antesala de **atención** (clase 142) y de Transformers (clase 143).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Construir un seq2seq con dos LSTM: encoder devuelve `state`, decoder usa ese `state` como inicialización.
- Aplicar **teacher forcing**: en training, decoder input = target shifted; en inference, autoregresivo.
- Tokens especiales: `<start>`, `<end>`, `<pad>`, `<unk>`.
- Reconocer la limitación del **cuello de botella** (todo el meaning de la oración fuente en un vector fijo) — motivación para atención.
- Evaluar traducción con **BLEU** (`nltk.translate.bleu_score`).

## 🗺️ Temas

- Arquitectura clásica seq2seq con 2 LSTM.
- Teacher forcing vs scheduled sampling.
- Inference autoregresiva con generate loop.
- Beam search (mejor que greedy).
- BLEU como métrica.
- Limitación del bottleneck → motivó atención (Bahdanau 2014).

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Encoder | Lee la oración fuente y la resume en un estado. |
| Decoder | Genera la oración destino token por token. |
| Teacher forcing | Al entrenar, el decoder recibe el token correcto anterior. |
| Greedy / beam search | Elegir siempre el mejor token, o seguir varios caminos. |
| BLEU | Métrica de coincidencia de n-gramas con una referencia. |

**Recorrido de la lección:** el problema → encoder y decoder → teacher forcing → beam search a mano → BLEU desde cero → diagnóstico.

### 1. El problema y la intuición

En traducción, entrada y salida tienen largos distintos y el orden puede cambiar. No sirve emitir una palabra por cada palabra leída. Es como un intérprete que escucha la frase completa, se queda con la idea y recién entonces habla. Esa "idea" es el estado final del encoder, de tamaño fijo.

![Encoder que resume la oración fuente en un estado y decoder que genera la traducción](img/encoder-decoder.svg)

### 2. Teacher forcing: tres secuencias

Para el par `the cat sleeps → el gato duerme`:

```python
destino = ["el", "gato", "duerme"]
entrada_decoder = ["<start>"] + destino
objetivo = destino + ["<end>"]

for paso, (ve, debe) in enumerate(zip(entrada_decoder, objetivo), 1):
    print(f"paso {paso}: recibe {ve:<8} debe predecir {debe}")
```

Al entrenar, el decoder recibe la palabra **correcta** aunque en el paso anterior se hubiera equivocado. Al traducir ya no existe esa ayuda: recibe lo que él mismo generó. Esa diferencia se llama *exposure bias*. *Scheduled sampling* intenta reducirla mezclando ambas fuentes, sin garantía de mejora.

### 3. Beam search, a mano

Supongamos estas probabilidades. Greedy elige `el` (0.6) y después `gato` (0.4): total 0.24. Pero `un` (0.4) seguido de `gato` (0.9) da 0.36.

![Árbol de dos pasos donde greedy encuentra una secuencia de probabilidad menor que beam search](img/beam-search.svg)

```python
P = {(): {"el": 0.6, "un": 0.4},
     ("el",): {"gato": 0.4, "perro": 0.35, "can": 0.25},
     ("un",): {"gato": 0.9, "perro": 0.1}}

def beam_search(k, largo=2):
    haces = [((), 1.0)]
    for _ in range(largo):
        candidatos = [(s + (w,), p * q) for s, p in haces for w, q in P[s].items()]
        haces = sorted(candidatos, key=lambda c: -c[1])[:k]    # quedarse con k
    mejor, prob = haces[0]
    return mejor, round(prob, 2)

print("greedy (k=1):", beam_search(1))
print("beam   (k=2):", beam_search(2))
```

Con modelos reales se suman logaritmos para evitar números diminutos y suele normalizarse por longitud, porque cada token extra baja la puntuación. Beam search no garantiza la secuencia óptima ni una traducción mejor.

### 4. BLEU desde cero

BLEU cuenta cuántos n-gramas del candidato aparecen en la referencia, sin contar una coincidencia más veces de las que está, y penaliza las salidas cortas. Esta versión es para **una** oración y una referencia, sin suavizado.

```python
from collections import Counter
import math

def ngramas(palabras, n):
    return Counter(tuple(palabras[i:i + n]) for i in range(len(palabras) - n + 1))

def bleu(candidato, referencia, n_max):
    c, r = candidato.split(), referencia.split()
    logs = []
    for n in range(1, n_max + 1):
        propios, ref = ngramas(c, n), ngramas(r, n)
        aciertos = sum(min(v, ref[g]) for g, v in propios.items())   # recorte
        if aciertos == 0:
            return 0.0
        logs.append(math.log(aciertos / sum(propios.values())))
    brevedad = min(1.0, math.exp(1 - len(r) / len(c)))
    return round(brevedad * math.exp(sum(logs) / n_max), 3)

ref = "el gato está en la casa"
for cand in [ref, "el gato está en casa", "la casa está en el gato", "el el el el"]:
    print(f"{cand:<26} BLEU-1={bleu(cand, ref, 1):<6} BLEU-4={bleu(cand, ref, 4)}")
```

`la casa está en el gato` obtiene BLEU-1 igual a 1.0 con el significado invertido, y BLEU-4 igual a 0. Repetir `el` cuatro veces queda castigado por el recorte.

Esta función devuelve valores de 0 a 1, como `nltk`; muchos informes los multiplican por 100. Indicá siempre la escala y la tokenización, y calculá BLEU sobre el **corpus**, no promediando oraciones.

### 5. El modelo en Keras

Sin ejecutar:

```text
enc_in = keras.layers.Input(shape=(None,))
x = keras.layers.Embedding(V_src, 256, mask_zero=True)(enc_in)
_, h, c = keras.layers.LSTM(256, return_state=True)(x)

dec_in = keras.layers.Input(shape=(None,))
y = keras.layers.Embedding(V_tgt, 256, mask_zero=True)(dec_in)
y = keras.layers.LSTM(256, return_sequences=True)(y, initial_state=[h, c])
salida = keras.layers.Dense(V_tgt, activation="softmax")(y)
model = keras.Model([enc_in, dec_in], salida)
```

Fijate en los detalles que conectan este código con lo anterior. El encoder devuelve también `h` y `c`, y el decoder los usa como estado inicial: es el único puente entre ambos. Durante el entrenamiento, `dec_in` es el destino con `<start>` al inicio y las etiquetas son el destino con `<end>` al final. Para traducir hay que escribir aparte un bucle que llame al decoder token por token, conservando su estado, hasta recibir `<end>` o llegar al largo máximo.

### 6. Diagnóstico y qué sigue

- **Pérdida baja pero traducciones malas:** evaluá con generación autoregresiva, no solo con teacher forcing.
- **Termina enseguida o nunca:** verificá `<start>`, `<end>` y que el padding no cuente en la pérdida.
- **Falla en oraciones largas:** sospechá del cuello de botella del estado fijo.

La **clase 142** introduce atención: el decoder consulta **todos** los estados del encoder en cada paso, en vez de depender de un único resumen.

### Practicá antes de los ejercicios

1. ¿Qué entrada y objetivo usa el decoder para `hola mundo`?
2. ¿Qué es beam search con `k = 1`?
3. ¿Por qué BLEU recorta los conteos?
4. ¿Puede una buena traducción tener BLEU bajo?

**Respuestas**

1. Entrada `<start> hola mundo`; objetivo `hola mundo <end>`.
2. Greedy.
3. Para que repetir una palabra frecuente no sume aciertos sin límite.
4. Sí: una paráfrasis válida comparte pocos n-gramas.

### Ideas para llevarte

- El encoder resume y el decoder genera.
- Entrenar y traducir usan entradas distintas en el decoder.
- Beam search explora más que greedy, a mayor costo.
- BLEU mide parecido con la referencia, no significado.

## 📖 Definiciones y características

- **Encoder**: LSTM que procesa la fuente, devuelve `final_state = (h_T, c_T)`.
- **Decoder**: LSTM inicializado con `final_state` del encoder; genera target.
- **Teacher forcing**: durante training, decoder recibe el target real (shifted) en lugar de su propia predicción.
- **`<start>` / `<end>` tokens**: marcadores para iniciar/parar generación.
- **BLEU**: métrica de calidad de traducción basada en n-grams overlapping. Va de 0 a 1 (`nltk`); a menudo se informa multiplicado por 100.
- **Beam search**: durante inference, mantiene los `k` mejores prefijos en lugar de greedy.

## 📂 Dataset / recursos

- Tatoeba English-Spanish (small): https://www.manythings.org/anki/
- Librerías: `tensorflow`, `keras`, `nltk` (para BLEU).

## 🧪 Ejercicios

1. **Preparar datos**: tokenizar source y target, agregar `<start>` y `<end>` al target, padding.
2. **Encoder**: `Embedding → LSTM(256, return_state=True)`. Mantener `state_h, state_c`.
3. **Decoder en training**: `Embedding(decoder_input) → LSTM(256, initial_state=encoder_state) → Dense(target_vocab, softmax)`.
4. **Inference loop**: feed `<start>`, predecir, alimentar prediction como next input, hasta `<end>` o max_len.
5. **BLEU**: calcular sobre el test set.

## 📝 Homework verificable

Traducción inglés → español con seq2seq:

1. Dataset Tatoeba (~10k frases).
2. Encoder + decoder LSTM con 256 units.
3. Train 30 épocas con teacher forcing.
4. Inference autoregresiva + BLEU.

**Criterio de aceptación**: BLEU > 10 en test (escala 0–100; 0.10 en `nltk`) (modesto pero válido para LSTM básico); muestras de traducción reconocibles aunque imperfectas.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Modelo genera `<end>` inmediatamente | El bias del decoder lleva siempre a `<end>`. **Fix**: balancear longitudes, más training, scheduled sampling. |
| Greedy inference repite palabras | "the the the". **Fix**: beam search o repetition penalty. |
| Inference más lento que esperado | Loop Python en cada token. **Fix**: usar `tf.function` o `keras.layers.LSTMCell` para hacer todo en grafo. |
| BLEU = 0 | Mismatch en tokens entre prediction y reference. **Fix**: aplicar mismo preprocessing en ambos. |
| Vocabulario target muy grande | Sample softmax o tied embeddings. **Fix**: limitar vocab a top-N. |

## ❓ Preguntas frecuentes

**❓ ¿seq2seq aún se usa?**

Conceptualmente sí (Transformer es seq2seq con atención). Como RNN-seq2seq pure: solo histórico o casos muy específicos. Para traducción seria → Transformer + Hugging Face (clase 145).

**❓ ¿Bottleneck del estado fijo?**

Una sola tupla `(h, c)` para resumir 50 tokens de input es muy pobre. Atención (clase 142) resuelve dando al decoder acceso a TODOS los estados del encoder.

**❓ ¿Teacher forcing vs scheduled sampling?**

Teacher forcing = siempre target real. Funciona, pero hay mismatch entre train y inference. Scheduled sampling alterna entre target y predicción propia para reducir ese mismatch; no siempre mejora.

**❓ ¿Cómo manejo vocabulario grande?**

BPE / SentencePiece (clase 145). Un vocabulario de decenas de miles de subwords es habitual.

**❓ ¿BLEU es buena métrica?**

Aceptable para traducción "literal". Falla con paráfrasis. Para evaluación humana o LLM-as-judge, mejores opciones.

## 🔗 Referencias

- Géron, **cap. 16** — *Encoder-Decoder Network for Neural Machine Translation*.
- Sutskever, Vinyals & Le (2014), *Sequence to Sequence Learning with Neural Networks*, NeurIPS.
- Cho et al. (2014), *Learning Phrase Representations using RNN Encoder-Decoder*.
- Papineni et al. (2002), *BLEU*, ACL.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-141-encoder-decoder-para-traduccion-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-141-encoder-decoder-para-traduccion-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 142 — Mecanismos de atención](../142-mecanismos-de-atencion/README.md)
