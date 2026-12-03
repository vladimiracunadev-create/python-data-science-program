# Clase 143 — Transformers: arquitectura, BERT, GPT (+ Flash Attention, RoPE, GQA)

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 16** § *The Transformer Architecture* + Vaswani et al. (2017) + papers BERT, GPT, FlashAttention. ⏱️ Duración estimada: **100 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Dominar la arquitectura **Transformer** —encoder, decoder, ambas variantes (BERT encoder-only, GPT decoder-only, T5 encoder-decoder)— a nivel de poder implementarla a mano. Conocer las **mejoras clave 2022-2024** que hacen a los LLMs modernos rápidos y eficientes: **Flash Attention v2/v3**, **RoPE** (Rotary Position Embeddings), **Grouped-Query Attention (GQA)**.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Dibujar el block de Transformer: `LayerNorm → MultiHeadAttention → +residual → LayerNorm → FFN → +residual`.
- Implementar **positional encoding** sinusoidal o aprendible.
- Reconocer 3 variantes: **encoder-only (BERT)**, **decoder-only (GPT)**, **encoder-decoder (T5, Whisper)**.
- Saber qué hace cada mejora moderna: Flash Attention (O(N) memoria, 2-3× speedup), RoPE (mejor extrapolación a secuencias largas), GQA (compartir KV heads → menos KV cache en inference).
- Cargar y usar un Transformer chico con `keras.layers.MultiHeadAttention` o desde Hugging Face.

## 🗺️ Temas

- Block Transformer: LN → MHA → res → LN → FFN → res.
- Positional encoding: por qué se necesita (attention es permutation-invariant) — sin → aprendible → RoPE.
- BERT: encoder-only, MLM + NSP, bidireccional.
- GPT: decoder-only, next-token, causal mask.
- T5 / BART: encoder-decoder, span-corruption / denoising.
- **Complemento moderno**: Flash Attention, RoPE, GQA, MQA.


## 📌 Versión profundizada — 2026

El tema moderno que vivía como complemento dentro de esta clase ahora tiene clase propia dedicada con patrón completo, ejercicios y homework:

- 👉 [Clase 144 — Flash Attention v2/v3, RoPE, GQA: el motor de los LLMs modernos](../144-flash-attention-rope-gqa-llm-engines/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Token | Pedazo de texto que el modelo trata como una unidad. |
| Embedding | Vector aprendido que representa un token. |
| Positional encoding | Señal que le dice al modelo en qué lugar está cada token. |
| FFN | Red de dos capas que procesa cada posición por separado. |
| Conexión residual | Sumar la entrada a la salida de una subcapa. |
| LayerNorm | Normalizar las features de cada token. |
| Logits | Puntajes del vocabulario antes de softmax. |

**Recorrido de la lección:** el problema → la intuición → posiciones → el bloque → un bloque en NumPy → causalidad → tres familias → parámetros → diagnóstico → práctica.

### 1. El problema

Una RNN procesa los tokens uno detrás del otro: el paso 100 espera al 99. La atención (clase 142) permite que todos se miren a la vez. Pero faltan dos cosas: **saber el orden** y **transformar** lo que se juntó. El Transformer resuelve ambas y apila el mismo bloque muchas veces.

### 2. La intuición

Imaginá una mesa de trabajo en dos turnos. Primero, la **reunión** (atención): cada participante escucha a los demás. Después, el **trabajo individual** (FFN): cada uno procesa solo lo que escuchó. Las conexiones residuales son el cuaderno: nadie borra lo que ya sabía, solo agrega notas.

### 3. Las posiciones, a mano

La versión sinusoidal de Vaswani usa senos en las dimensiones pares y cosenos en las impares. Con `d = 4`, las frecuencias son `1` y `1/100`:

| Posición | `sin(p)` | `cos(p)` | `sin(p/100)` | `cos(p/100)` |
|---|---|---|---|---|
| 0 | 0.00 | 1.00 | 0.00 | 1.00 |
| 1 | 0.84 | 0.54 | 0.01 | 1.00 |
| 2 | 0.91 | −0.42 | 0.02 | 1.00 |

Las primeras columnas cambian rápido y distinguen vecinos; las otras cambian lento y distinguen zonas. El vector de posición se **suma** al embedding.

```python
import numpy as np

def posiciones(n, d):
    p = np.arange(n)[:, None]
    frec = 10000 ** (-np.arange(0, d, 2) / d)
    PE = np.zeros((n, d))
    PE[:, 0::2] = np.sin(p * frec)
    PE[:, 1::2] = np.cos(p * frec)
    return PE

print(posiciones(3, 4).round(2))
```

![Mapa de calor del positional encoding sinusoidal: columnas rápidas a la izquierda y lentas a la derecha](img/positional-encoding.svg)

### 4. El bloque

En la variante **Pre-LN**, que es la que dibuja esta clase:

1. `x = x + atención(norm(x))`
2. `x = x + ffn(norm(x))`

El Transformer original normalizaba **después** de sumar (Post-LN). La forma de entrada y salida es la misma, `(tokens, d_model)`, y por eso se pueden apilar `N` bloques.

![Bloque Transformer Pre-LN: normalización, atención y suma residual, luego normalización, FFN y suma residual](img/bloque-transformer.svg)

### 5. Un bloque completo en NumPy

Una sola head y pesos al azar: sirve para seguir las formas, no para predecir nada.

```python
rng = np.random.default_rng(0)
d, d_ff = 8, 32
Wq, Wk, Wv, Wo = (rng.standard_normal((d, d)) / np.sqrt(d) for _ in range(4))
W1 = rng.standard_normal((d, d_ff)) / np.sqrt(d)
W2 = rng.standard_normal((d_ff, d)) / np.sqrt(d_ff)

def norm(x):                                   # LayerNorm sin gamma ni beta
    return (x - x.mean(-1, keepdims=True)) / np.sqrt(x.var(-1, keepdims=True) + 1e-5)

def atencion_causal(x):
    s = (x @ Wq) @ (x @ Wk).T / np.sqrt(d)
    s = np.where(np.tril(np.ones_like(s)) == 1, s, -np.inf)
    a = np.exp(s - s.max(-1, keepdims=True))
    a /= a.sum(-1, keepdims=True)
    return a @ (x @ Wv) @ Wo

def bloque(x):
    x = x + atencion_causal(norm(x))                  # reunión
    x = x + np.maximum(norm(x) @ W1, 0) @ W2          # trabajo individual
    return x

x = rng.standard_normal((5, d)) + posiciones(5, d)
print(bloque(x).shape)
```

### 6. Probar que no mira el futuro

La mejor prueba de causalidad es experimental: cambiá el último token y mirá qué salidas se mueven.

```python
x2 = x.copy()
x2[-1] += 10 * rng.standard_normal(d)
cambio = np.abs(bloque(x2) - bloque(x)).max(axis=1)
print(cambio.round(3))          # solo la última posición es distinta de 0
```

Esta prueba también sirve con un modelo real: si cambia una posición anterior, hay una fuga.

### 7. Tres familias

| Familia | Qué ve cada posición | Cómo se preentrena | Uso típico |
|---|---|---|---|
| BERT (encoder) | Toda la secuencia | Recuperar tokens enmascarados (MLM) y NSP | Clasificar, etiquetar |
| GPT (decoder) | Solo el pasado y el presente | Predecir el siguiente token | Generar |
| T5 (encoder-decoder) | Encoder todo; decoder lo ya generado y el encoder | Reconstruir tramos ocultos | Transformar una secuencia en otra |

En GPT, la entrada y el objetivo son la misma secuencia desplazada un lugar: de `[el, gato, duerme]` se predice `[gato, duerme, mucho]`. Una frase produce un ejemplo de entrenamiento en cada posición.

### 8. Dónde están los parámetros

Sin contar bias ni normalizaciones, la atención usa cuatro matrices `d × d` y la FFN dos de `d × d_ff`.

```python
for d_model in (128, 768):
    att = 4 * d_model ** 2
    ffn = 2 * d_model * (4 * d_model)
    print(d_model, att, ffn, att + ffn)
```

Con `d_ff = 4·d`, la FFN tiene el **doble** de pesos que la atención. Duplicar `d_model` cuadruplica ambos. La cantidad de heads no cambia el total cuando cada una usa `d / h` dimensiones.

El código equivalente en Keras no se ejecuta acá porque TensorFlow no está instalado:

```text
h = layers.LayerNormalization()(x)
x = x + layers.MultiHeadAttention(num_heads=4, key_dim=32)(h, h, use_causal_mask=True)
h = layers.LayerNormalization()(x)
x = x + layers.Dense(128)(layers.Dense(512, activation="gelu")(h))
```

### 9. Diagnóstico y límites

- **Loss casi nula enseguida:** probablemente el modelo ve el token que debe predecir. Corré la prueba de causalidad y revisá el desplazamiento de los objetivos.
- **El orden no influye:** faltan las posiciones.
- **No logra memorizar un lote chico:** sospechá un error de formas, máscara o learning rate antes de agregar datos.
- **Memoria agotada:** reducí lote o largo; la atención crece con el cuadrado.

Con pocos datos, entrenar un Transformer desde cero rara vez conviene: partí de uno preentrenado (clase 145) o de un modelo más simple. En la **clase 144** se optimizan las dos partes caras: la atención y la memoria de generación.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Por qué la salida del bloque tiene la misma forma que la entrada?
2. Con `d_model = 512` y `d_ff = 2048`, ¿cuántos pesos tiene la FFN sin bias?
3. ¿Qué familia usarías para etiquetar cada palabra de una frase ya completa?
4. ¿La máscara causal reemplaza al positional encoding?

**Respuestas**

1. Porque las dos sumas residuales lo exigen, y eso permite apilar bloques.
2. `2 · 512 · 2048 = 2.097.152`.
3. Un encoder como BERT: cada posición ve ambos lados.
4. No. La máscara limita qué se ve; las posiciones indican dónde está cada token.

### Ideas para llevarte

- Un bloque alterna comunicación entre tokens y cálculo por token.
- Sin información de posición, la atención no distingue el orden.
- Los residuales conservan la entrada y permiten apilar.
- BERT, GPT y T5 se distinguen por lo que cada posición puede ver.
- La causalidad se comprueba cambiando el futuro.

## 📖 Definiciones y características

- **Transformer block**: bloque básico repetido N veces.
- **MHA (Multi-Head Attention)**: H heads paralelos, cada uno con Q, K, V proyectados.
- **Positional encoding**: información de orden inyectada en embeddings.
- **BERT**: encoder-only, bidirectional, masked LM pre-training.
- **GPT**: decoder-only, causal mask, autoregressive pre-training.
- **T5**: encoder-decoder, span-corruption pre-training.
- **Flash Attention**: implementación memory-efficient de scaled-dot-product attention.
- **RoPE**: rotación de Q/K en función de posición.
- **GQA**: heads de KV compartidos entre grupos de heads de Q.
- **KV cache**: almacenamiento de K y V de tokens previos para inference autoregresiva eficiente.

## 📂 Dataset / recursos

- WikiText-2 o similar.
- Modelos preentrenados desde HF (clase 145).
- Librerías: `tensorflow`, `keras`, `transformers`.

## 🧪 Ejercicios

1. **Transformer block desde cero**: implementar `def transformer_block(x): x = x + mha(LN(x)); x = x + ffn(LN(x)); return x` con `MultiHeadAttention` y FFN.
2. **Positional encoding sinusoidal**: implementar la fórmula original de Vaswani; visualizar como heatmap.
3. **Mini-GPT**: 4 capas Transformer con causal mask. Entrenar en next-token sobre Tiny Shakespeare. Comparar con char-RNN (clase 139).
4. **RoPE manual**: implementar la rotación. Aplicar y verificar que `attention(Q_rot, K_rot)` da diferencia relativa.
5. **HuggingFace check**: cargar `bert-base-uncased` y `gpt2`; imprimir `model.config`. Identificar `num_attention_heads`, `hidden_size`, `intermediate_size`.

## 📝 Homework verificable

Entrenar un **mini-GPT desde cero** sobre Tiny Shakespeare:

1. 4 capas Transformer decoder con causal mask.
2. `d_model=128`, `n_heads=4`, `vocab=char-level`.
3. Train 20 épocas; generar 1000 caracteres con temperatura 0.7.
4. Comparar val_loss y muestras vs char-RNN (clase 139).

**Criterio de aceptación**: val_loss < 1.3 (mejor que char-RNN); samples más coherentes con estructura de obra teatral.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Modelo entrena pero outputs son random | Olvido del causal mask en decoder. **Fix**: `use_causal_mask=True`. |
| LayerNorm antes vs después: dudas | "Pre-LN" (antes) entrena mucho mejor que "Post-LN" (Vaswani original) — la mayoría de los modelos modernos usa pre-LN. |
| Positional encoding aprendible explota | Init mal. **Fix**: small std (0.02) o usar RoPE/sinusoidal. |
| Sin gradient checkpointing → OOM en secuencia larga | **Fix**: `tf.recompute_grad` o gradient checkpointing manual. |
| FFN sin expansión | Default es `d_ff = 4 * d_model`. **Fix**: respetar el ratio. |

## ❓ Preguntas frecuentes

**❓ ¿Encoder-only o decoder-only o ambos?**

Encoder-only (BERT): clasificación, NER, similaridad. Decoder-only (GPT): generación, LLMs modernos. Encoder-decoder (T5, Whisper): traducción, transcripción.

**❓ ¿GPT-style "es todo lo que necesitás" hoy?**

Para LLMs generales sí. BERT-style sigue siendo eficiente para clasificación.

**❓ ¿LayerNorm o RMSNorm?**

RMSNorm (Zhang & Sennrich 2019) es estándar moderno — más rápida sin pérdida de calidad. Lo usan Llama, Mistral, etc.

**❓ ¿Por qué RoPE en lugar de aprendible?**

(a) Mejor extrapolación a longitudes no vistas, (b) propiedad relativa útil, (c) no agrega parámetros.

**❓ ¿GQA solo para inference?**

Se entrena con GQA desde el principio. Beneficio principal es inference; training también es marginalmente más rápido.

## 🔗 Referencias

- Géron, **cap. 16** — *The Transformer Architecture*.
- Vaswani et al. (2017), *Attention Is All You Need*, NeurIPS.
- Devlin et al. (2018), *BERT*, NAACL.
- Radford et al. (2018-2019), *GPT, GPT-2*, OpenAI.
- Dao et al. (2022, 2023, 2024), *FlashAttention v1/v2/v3*.
- Su et al. (2021), *RoFormer: Enhanced Transformer with Rotary Position Embedding*.
- Ainslie et al. (2023), *GQA: Training Generalized Multi-Query Transformer Models*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-143-transformers-arquitectura-bert-gpt-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-143-transformers-arquitectura-bert-gpt-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 144 — Flash Attention v2/v3, RoPE, GQA: el motor de los LLMs modernos](../144-flash-attention-rope-gqa-llm-engines/README.md)
