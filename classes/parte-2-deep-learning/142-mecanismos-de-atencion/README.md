# Clase 142 — Mecanismos de atención

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 16** § *Attention Mechanisms* + Bahdanau et al. (2015), Luong et al. (2015). ⏱️ Duración estimada: **75 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Entender la **atención** — el mecanismo que destrabó NLP moderno. Bahdanau (2015): permite al decoder mirar **todos los hidden states del encoder**, ponderando dinámicamente. Luego self-attention (Vaswani 2017): tokens dentro de la misma secuencia se atienden entre sí → Transformer (clase 143).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Explicar **scaled dot-product attention**: `softmax(QK^T / √d) V`.
- Diferenciar **cross-attention** (decoder→encoder, clásico Bahdanau) de **self-attention** (intra-secuencia, base del Transformer).
- Implementar attention a mano en numpy/TF para una secuencia corta.
- Aplicar `keras.layers.Attention` o `keras.layers.MultiHeadAttention`.
- Interpretar **attention weights** como "qué tokens fuente miró el decoder al generar cada token destino".

## 🗺️ Temas

- Motivación: bottleneck del encoder en seq2seq.
- Bahdanau (additive) vs Luong (multiplicative / dot-product).
- Q, K, V: queries, keys, values.
- Scaled dot-product attention.
- Self-attention vs cross-attention.
- Multi-head: paralelizar varias attention heads con subspaces distintos.
- Attention weights visualizables.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Estado oculto | Vector con el que la red resume lo leído hasta una posición. |
| Query (`Q`) | Vector que representa lo que una posición está buscando. |
| Key (`K`) | Vector con el que cada elemento se compara contra la query. |
| Value (`V`) | Información que cada elemento entrega si resulta elegido. |
| Softmax | Convierte puntajes en pesos positivos que suman 1. |
| Máscara | Marca qué posiciones no se pueden mirar. |

**Recorrido de la lección:** el problema → la intuición → una cuenta a mano → la fórmula en NumPy → por qué `√d` → self y cross → máscaras → varias heads → diagnóstico → práctica.

### 1. El problema

En el encoder-decoder de la clase 141, el encoder lee la frase de origen y le pasa al decoder un estado de tamaño fijo. Una frase de 5 palabras y una de 50 tienen que caber en el mismo espacio. Cuanto más larga es la frase, más fácil es que se pierda un nombre, un número o la negación del principio.

La atención cambia el trato: el encoder guarda **un estado por cada posición** y el decoder, en cada paso, decide cuánto mirar de cada uno.

### 2. La intuición

Pensá en un examen a libro abierto. En vez de memorizar el libro entero (un único vector), volvés a él en cada pregunta. Mirás el índice (las keys), lo comparás con tu duda (la query) y leés sobre todo las páginas que coinciden (los values). No elegís una sola página: mezclás varias, con distinto peso.

### 3. Una cuenta a mano

Una query `q = [1, 0]` y tres elementos:

| Elemento | Key | Value | `q · k` | `q · k / √2` | Peso |
|---|---|---|---|---|---|
| A | [1, 0] | [10, 0] | 1 | 0.71 | 0.40 |
| B | [0, 1] | [0, 10] | 0 | 0.00 | 0.20 |
| C | [1, 1] | [5, 5] | 1 | 0.71 | 0.40 |

1. **Comparar:** el producto punto mide cuánto se parece cada key a la query.
2. **Escalar:** se divide por la raíz de la dimensión, `√2`.
3. **Normalizar:** softmax convierte los puntajes en pesos que suman 1.
4. **Mezclar:** cada value se multiplica por su peso y se suman: `[6.02, 3.98]`.

B no se parece a la query y aun así recibe peso 0.20: softmax nunca da exactamente cero. Para prohibir una posición hace falta una máscara.

![Tres keys comparadas con una query: pesos 0,40, 0,20 y 0,40](img/atencion-pesos.svg)

### 4. La misma cuenta en código

```python
import numpy as np

def softmax(x):
    e = np.exp(x - x.max(axis=-1, keepdims=True))   # restar el máximo evita overflow
    return e / e.sum(axis=-1, keepdims=True)

def atencion(Q, K, V, permitido=None):
    puntajes = Q @ K.T / np.sqrt(K.shape[-1])       # una fila por query
    if permitido is not None:
        puntajes = np.where(permitido, puntajes, -np.inf)  # exp(-inf) = 0
    pesos = softmax(puntajes)
    return pesos @ V, pesos

Q = np.array([[1.0, 0.0]])
K = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
V = np.array([[10.0, 0.0], [0.0, 10.0], [5.0, 5.0]])
salida, pesos = atencion(Q, K, V)
print(pesos.round(2))
print(salida.round(2))
```

Las formas son la mejor guía: `Q` es `(n_queries, d)`, `K` es `(n_keys, d)`, `V` es `(n_keys, d_v)`. Los pesos son `(n_queries, n_keys)` y la salida, `(n_queries, d_v)`. La cantidad de queries decide cuántas salidas hay.

### 5. Por qué se divide por `√d`

Si las componentes de `q` y `k` son independientes, con media 0 y varianza 1, su producto punto tiene varianza `d`. Con `d` grande los puntajes son enormes, softmax entrega casi todo el peso a uno y su gradiente se vuelve muy chico.

```python
rng = np.random.default_rng(0)
for d in (4, 64, 512):
    q = rng.standard_normal((2000, d))
    k = rng.standard_normal((2000, 8, d))
    s = np.einsum("nd,nkd->nk", q, k)          # 8 puntajes por query
    sin = softmax(s).max(axis=1).mean()
    con = softmax(s / np.sqrt(d)).max(axis=1).mean()
    print(d, round(s.std(), 1), round(sin, 2), round(con, 2))
```

La segunda columna crece como `√d`. La tercera es el peso medio de la key ganadora sin escalar: se acerca a 1. La cuarta, escalada, se mantiene estable.

### 6. Self-attention, cross-attention y máscaras

| Tipo | De dónde sale `Q` | De dónde salen `K` y `V` | Ejemplo |
|---|---|---|---|
| Cross-attention | Decoder | Encoder | La palabra que se está traduciendo mira la frase original. |
| Self-attention | La secuencia | La misma secuencia | Cada token mira a sus vecinos para tomar contexto. |

En self-attention, `Q`, `K` y `V` parten del mismo vector, pero cada uno pasa por su propia matriz aprendida. Para generar texto se agrega una **máscara causal**: la posición `i` solo ve de `0` a `i`.

```python
x = rng.standard_normal((4, 8))                      # 4 tokens de dimensión 8
Wq, Wk, Wv = (rng.standard_normal((8, 8)) for _ in range(3))
causal = np.tril(np.ones((4, 4), dtype=bool))
_, A = atencion(x @ Wq, x @ Wk, x @ Wv, causal)
print(A.round(2))        # triángulo superior en cero
print(A.sum(axis=1))     # cada fila suma 1
```

La máscara de **padding** funciona igual: prohíbe las columnas que solo son relleno.

![Matriz de pesos con máscara causal: cada token solo atiende a sí mismo y a los anteriores](img/mascara-causal.svg)

La figura usa vectores y matrices al azar, así que los pesos no significan nada lingüístico. Solo muestra la **forma** que impone la máscara.

### 7. Varias heads

Una sola atención produce una mezcla por posición. **Multi-head** parte la dimensión en `h` grupos, calcula una atención en cada uno, concatena y proyecta.

```python
def multi_head(x, h):
    n, d = x.shape
    def partes(M):
        return (x @ M).reshape(n, h, d // h)
    q, k, v = partes(Wq), partes(Wk), partes(Wv)
    salidas = [atencion(q[:, i], k[:, i], v[:, i])[0] for i in range(h)]
    return np.concatenate(salidas, axis=1)

print(multi_head(x, 2).shape)
```

La forma de salida coincide con la de entrada. Falta la proyección final, otra matriz aprendida. En Keras todo esto es una capa; no se ejecuta acá porque TensorFlow no está instalado:

```text
mha = keras.layers.MultiHeadAttention(num_heads=8, key_dim=64)
salida, pesos = mha(query, value, return_attention_scores=True)
```

Ojo: en Keras, `key_dim` es la dimensión **de cada head**, no la total.

### 8. Diagnóstico y límites

- **Las filas no suman 1:** softmax aplicado sobre el eje equivocado.
- **El modelo "adivina" demasiado bien en entrenamiento:** revisá la máscara causal. Cambiá un token futuro y comprobá que las salidas anteriores no cambian.
- **Aparece `nan`:** una fila quedó con todas las posiciones prohibidas.
- **El mapa de atención parece explicar la decisión:** tomalo como pista, no como prueba. Mostrar a dónde miró no demuestra por qué respondió eso.

La atención compara todo contra todo: el cómputo crece con el cuadrado del largo. Para secuencias cortas y datos escasos, una GRU puede alcanzar. En la **clase 143** se apilan self-attention, redes feed-forward y conexiones residuales para formar el Transformer.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con 3 queries, 7 keys y values de dimensión 16, ¿qué forma tienen los pesos y la salida?
2. Si dos keys son idénticas, ¿qué pesos reciben?
3. ¿Por qué la máscara se aplica antes del softmax y no después?
4. ¿Qué pasa en self-attention sin máscara ni posiciones si reordenás los tokens?

**Respuestas**

1. Pesos `(3, 7)`; salida `(3, 16)`.
2. El mismo, porque tienen el mismo puntaje.
3. Poner ceros después deja filas que no suman 1; con `-inf` antes, softmax reparte entre lo permitido.
4. Las salidas se reordenan igual: por sí sola, la atención no conoce el orden.

### Ideas para llevarte

- Atención es un promedio ponderado cuyos pesos dependen del contenido.
- La receta: comparar, escalar, normalizar y mezclar.
- Self y cross se diferencian por el origen de `Q`, `K` y `V`.
- Las máscaras controlan qué información está permitida.
- El costo crece con el cuadrado del largo de la secuencia.

## 📖 Definiciones y características

- **Query (Q)**: "lo que estoy buscando" (e.g., el token del decoder).
- **Key (K)**: "lo que cada elemento ofrece como índice" (e.g., los hidden del encoder).
- **Value (V)**: "el contenido a recuperar" (normalmente igual o relacionado a K).
- **Attention weights**: `softmax(QK^T / √d)`, matrix `(seq_len_q, seq_len_k)`.
- **Scaled**: dividir por `√d` para que el softmax no sature.
- **Multi-head**: dividir `d` en `h` heads, calcular attention por separado, concatenar.

## 📂 Dataset / recursos

- Reusar dataset de traducción de la clase 141.
- Librerías: `tensorflow`, `keras`.

## 🧪 Ejercicios

1. **Attention a mano**: Q, K, V random `(seq, d)`; calcular `softmax(QK^T / √d) V`. Verificar shapes.
2. **Visualizar attention map**: tras entrenar un seq2seq con atención, plot heatmap de los pesos `(target, source)` para una traducción.
3. **`MultiHeadAttention`**: `mha = MultiHeadAttention(num_heads=8, key_dim=64); output = mha(query, value)`.
4. **Self-attention**: aplicar `mha(x, x)` (query = key = value). Esto es el bloque de Transformer.
5. **Causal mask**: para generación autoregresiva, `MultiHeadAttention(..., use_causal_mask=True)`.

## 📝 Homework verificable

Traducción con atención sobre el dataset de la clase 141:

1. Encoder LSTM con `return_sequences=True`.
2. Decoder con cross-attention sobre todos los outputs del encoder.
3. Train y evaluar BLEU.
4. Visualizar attention map para 2 frases.

**Criterio de aceptación**: BLEU debe mejorar respecto al seq2seq sin atención (de la clase 141) por ≥ 5 pp; el attention map muestra alineamiento source-target razonable.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Olvido scale `/ √d` | Softmax satura con d grande. **Fix**: usar `MultiHeadAttention` que lo hace automático. |
| Attention sin masking sobre padding | Atiende a tokens `<pad>`. **Fix**: `attention_mask` que ponga `-inf` en posiciones pad. |
| Causal mask al revés | Mira el futuro. **Fix**: `use_causal_mask=True` o construir mask triangular inferior. |
| Cross-attention con Q de un tamaño y K/V de otro | OK si `d_q != d_kv`, pero `MultiHeadAttention` lo maneja con proyecciones. |
| Visualizar attention de un modelo no convergido | Mapas ruidosos. **Fix**: entrenar bien primero. |

## ❓ Preguntas frecuentes

**❓ ¿Self vs cross attention?**

Self: Q = K = V (la secuencia se atiende a sí misma). Cross: Q de un origen, K/V de otro (decoder mira encoder).

**❓ ¿Por qué `√d` y no `d` en el scaled?**

`QK^T` tiene varianza ~ d. Dividir por `√d` mantiene varianza estable y softmax no satura.

**❓ ¿Multi-head qué aporta?**

Cada head puede aprender un patrón distinto (one por sintaxis, otro por semántica, ...). Empíricamente importante.

**❓ ¿Attention O(N²)?**

Sí, en memoria y compute. Es el principal limitante para secuencias largas. Flash Attention (clase 144) lo optimiza; Linformer/Performer aproximan.

**❓ ¿Atención biológica?**

Inspiración loose. El mecanismo no es realmente cómo funciona el cerebro, pero la metáfora "prestar atención a partes relevantes" es intuitiva.

## 🔗 Referencias

- Géron, **cap. 16** — *Attention Mechanisms*.
- Bahdanau, Cho & Bengio (2015), *Neural Machine Translation by Jointly Learning to Align and Translate*, ICLR.
- Luong, Pham & Manning (2015), *Effective Approaches to Attention-based Neural Machine Translation*, EMNLP.
- Vaswani et al. (2017), *Attention Is All You Need*, NeurIPS — paper del Transformer.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-142-mecanismos-de-atencion-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-142-mecanismos-de-atencion-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 143 — Transformers: arquitectura, BERT, GPT (+ Flash Attention, RoPE, GQA)](../143-transformers-arquitectura-bert-gpt/README.md)
