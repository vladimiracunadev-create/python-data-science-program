# Clase 144 — Flash Attention v2/v3, RoPE, GQA: el motor de los LLMs modernos

> Parte: **2 — Deep Learning** · Fuente: Dao et al. (2022, 2023, 2024) FlashAttention + Su et al. (2021) RoPE + Ainslie et al. (2023) GQA. ⏱️ Duración estimada: **90 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Entender en profundidad las **3 piezas técnicas** que hacen que un LLM moderno (Llama 3, Mistral, Qwen, Gemma) sea rápido y memory-efficient: **Flash Attention v2/v3** (O(N) memoria + 2-3× speedup), **Rotary Position Embeddings (RoPE)** (mejor extrapolación), **Grouped-Query Attention (GQA)** (menos KV cache en inference).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Explicar por qué attention naïve es O(N²) en memoria y cómo FlashAttention lo reduce a O(N) con online softmax + tiling.
- Implementar RoPE: rotar pares de dimensiones de Q, K por ángulo función de posición.
- Diferenciar MHA, MQA, GQA — y por qué GQA es el compromiso default 2026.
- Aplicar `torch.nn.functional.scaled_dot_product_attention(q, k, v, is_causal=True)` que elige Flash auto.
- Reconocer combinación moderna: RMSNorm + GQA + RoPE + SwiGLU + Flash Attention.

## 🗺️ Temas

- Attention cost: matriz (N, N) → 128 MiB por head con N=8192, fp16.
- FlashAttention: bloques en SRAM, no materializa la matriz completa.
- v1 (2022), v2 (2023, 2× speedup), v3 (2024, optimizado H100).
- Positional encoding: sinusoidal → learnable → RoPE.
- RoPE: rotación bidimensional, propiedad relativa.
- MHA / MQA / GQA: trade-off entre calidad y memoria.
- KV cache: por qué crece en inference.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| FlashAttention | Forma de calcular la misma atención sin guardar la matriz completa. |
| SDPA | Scaled dot-product attention. |
| RoPE | Codificar la posición rotando pares de componentes de `Q` y `K`. |
| KV cache | `K` y `V` de tokens anteriores, guardados para no recalcularlos. |
| MHA / GQA / MQA | Una KV head por query head / una por grupo / una sola. |
| Prefill y decode | Procesar el prompt / generar token por token. |

**Recorrido de la lección:** el problema → la intuición → la matriz que no entra → softmax en bloques → RoPE → KV cache → GQA → diagnóstico → práctica.

### 1. El problema

En el Transformer (clase 143) hay dos gastos que crecen mal. Al calcular atención se arma una tabla de `N × N` puntajes. Y al generar texto hay que conservar `K` y `V` de todo lo anterior, en cada capa. Las tres piezas de esta clase atacan problemas **distintos**: FlashAttention, la tabla temporal; GQA, el tamaño de la cache; RoPE, la representación del orden.

### 2. La intuición

Para promediar las notas de un millón de alumnos no hace falta una hoja con todas: alcanza con llevar la suma y la cantidad mientras pasan. FlashAttention hace algo parecido con softmax. GQA es compartir apuntes: varios estudiantes consultan el mismo cuaderno en lugar de tener uno cada uno.

### 3. La matriz que no entra

```python
import numpy as np

for n in (1024, 8192, 32768):
    print(n, n * n * 2 / 2**20, "MiB")     # 2 bytes por número (fp16)
```

Con `N = 8192` son **128 MiB** por head y por secuencia. Multiplicá por heads y por lote para entender el problema. Duplicar `N` cuadruplica la tabla.

### 4. Softmax sin ver todo a la vez

Softmax necesita el máximo y la suma de todos los puntajes. La versión **online** los actualiza bloque por bloque: si aparece un máximo mayor, reescala lo acumulado.

```python
def atencion_por_bloques(q, K, V, bloque):
    d = len(q)
    maximo, suma, acumulado = -np.inf, 0.0, np.zeros(V.shape[1])
    for i in range(0, len(K), bloque):
        s = K[i:i + bloque] @ q / np.sqrt(d)
        nuevo = max(maximo, s.max())
        ajuste = np.exp(maximo - nuevo)            # reexpresar lo anterior
        e = np.exp(s - nuevo)
        suma = suma * ajuste + e.sum()
        acumulado = acumulado * ajuste + e @ V[i:i + bloque]
        maximo = nuevo
    return acumulado / suma

rng = np.random.default_rng(0)
q, K, V = rng.standard_normal(16), rng.standard_normal((1000, 16)), rng.standard_normal((1000, 4))
s = K @ q / 4.0
p = np.exp(s - s.max())
completa = p @ V / p.sum()
print(np.allclose(completa, atencion_por_bloques(q, K, V, 64)))
```

El resultado es el mismo, salvo redondeo: FlashAttention **no es una aproximación**. Sigue comparando todo contra todo (cómputo cuadrático); lo que baja es la memoria temporal y el tráfico con la memoria de la GPU. Este código muestra la idea matemática, no la velocidad del algoritmo real, que vive en kernels de GPU.

En PyTorch se pide así (no se ejecuta acá, porque no está instalado):

```text
y = torch.nn.functional.scaled_dot_product_attention(q, k, v, is_causal=True)
```

Qué implementación usa depende del hardware, los tipos y la máscara.

### 5. RoPE: la posición como ángulo

Tomá dos componentes como un punto en el plano y rotalo un ángulo proporcional a la posición. Con `q = k = [1, 0]` y 0.5 radianes por posición:

| Posición de `q` | Posición de `k` | Distancia | `q' · k'` |
|---|---|---|---|
| 3 | 1 | 2 | `cos(1.0) = 0.54` |
| 6 | 4 | 2 | `cos(1.0) = 0.54` |
| 10 | 4 | 6 | `cos(3.0) = −0.99` |

El producto depende de la **distancia**, no de los lugares absolutos.

```python
def rotar(x, pos):
    d = len(x)
    ang = pos * 10000 ** (-np.arange(0, d, 2) / d)
    a, b = x[0::2], x[1::2]
    y = np.empty_like(x)
    y[0::2] = a * np.cos(ang) - b * np.sin(ang)
    y[1::2] = a * np.sin(ang) + b * np.cos(ang)
    return y

q, k = rng.standard_normal(8), rng.standard_normal(8)
print(round(rotar(q, 5) @ rotar(k, 2), 4), round(rotar(q, 105) @ rotar(k, 102), 4))
print(round(np.linalg.norm(q), 4), round(np.linalg.norm(rotar(q, 50)), 4))
```

Los dos productos coinciden, y rotar no cambia la norma. RoPE se aplica a `Q` y `K`, no a `V`.

![Rotación de RoPE: dos pares de posiciones separados por la misma distancia forman el mismo ángulo](img/rope-rotacion.svg)

### 6. KV cache y GQA

La cache ocupa `2 (K y V) × capas × heads_kv × tokens × d_head × bytes`. Un modelo **hipotético** de 32 capas, 32 query heads y `d_head = 128`, con 8192 tokens en fp16:

```python
def cache_gib(kv_heads, tokens=8192, capas=32, d_head=128, bytes_=2):
    return 2 * capas * kv_heads * tokens * d_head * bytes_ / 2**30

for nombre, h in (("MHA", 32), ("GQA", 8), ("MQA", 1)):
    print(nombre, h, cache_gib(h))
```

![Tamaño de la KV cache: 4 GiB con MHA, 1 GiB con GQA y 0,125 GiB con MQA](img/kv-cache.svg)

Es **por secuencia**: con 20 usuarios simultáneos, MHA pediría 80 GiB solo de cache. En GQA, cada KV head se repite para su grupo de query heads:

```python
Q = rng.standard_normal((8, 5, 4))        # 8 query heads, 5 tokens, d_head 4
K_kv = rng.standard_normal((2, 5, 4))     # solo 2 KV heads
K_rep = np.repeat(K_kv, 4, axis=0)        # 4 query heads comparten cada una
print(Q.shape, K_kv.shape, K_rep.shape)
print((Q @ K_rep.swapaxes(1, 2)).shape)
```

La repetición es conceptual: no hace falta guardar copias. Las query heads siguen siendo distintas.

### 7. Diagnóstico y cuándo usarlo

- **Respuestas distintas con y sin cache:** compará los logits de ambos caminos; revisá la posición que recibe RoPE (el token nuevo no está en la posición 0) y la máscara.
- **Máscara rara con cache:** `is_causal=True` supone que la primera query corresponde a la primera key. Con largos distintos, construí la máscara correcta.
- **No se acelera:** verificá con un perfilador qué kernel se usó.

Usá la atención optimizada que trae tu librería antes de escribir kernels. GQA es una decisión de **arquitectura**: no se activa sobre un modelo ya entrenado sin consecuencias. En la **clase 145** vas a cargar modelos preentrenados que ya traen estas decisiones en su configuración.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿FlashAttention cambia el resultado de la atención?
2. Con 32 query heads y 4 KV heads, ¿cuántas query heads comparten cada una?
3. ¿Cuánto ocupa la cache del ejemplo con GQA de 8 y 16.384 tokens?
4. ¿RoPE agrega parámetros entrenables?

**Respuestas**

1. No, salvo diferencias numéricas de redondeo.
2. Ocho.
3. 2 GiB: crece linealmente con los tokens.
4. No; los ángulos salen de una fórmula.

### Ideas para llevarte

- FlashAttention ahorra memoria temporal, no operaciones cuadráticas.
- Softmax se puede acumular por bloques.
- RoPE hace que el producto dependa de la distancia.
- La KV cache crece con tokens, capas, KV heads y usuarios.
- GQA es un punto intermedio entre MHA y MQA.

## 📖 Definiciones y características

- **FlashAttention**: algoritmo IO-aware. Reformula softmax(QK^T)V en bloques que caben en SRAM.
- **Online softmax**: actualización incremental del softmax sin materializar todo.
- **RoPE**: `q' = R_θ q` donde `R_θ` rota pares de dims. `θ_i = 10000^(-2i/d)`.
- **MHA**: `H_q = H_kv` (clásico).
- **GQA**: `H_kv = G` (cantidad de grupos); cada KV head la comparten `H_q / G` query heads. Llama 2 70B usa G=8.
- **MQA**: `H_kv = 1`. Extremo de GQA.

## 📂 Dataset / recursos

- HuggingFace modelos: Llama 3, Mistral 7B.
- Librerías: `flash-attn`, `torch ≥ 2.0` (SDPA), `transformers`.

## 🧪 Ejercicios

1. **SDPA vs naïve**: implementar attention naïve y `F.scaled_dot_product_attention`. Benchmark.
2. **RoPE**: implementar rotation function, verificar propiedad `attention(R_θ q, R_φ k) = f(θ - φ)`.
3. **GQA Vs MHA**: con Llama config (n_heads=32, kv_heads=8), inspeccionar shapes.
4. **KV cache**: medir VRAM en inference con secuencia 8192 — comparar MHA vs GQA.
5. **FlashAttention v3 en H100**: si tenés H100, benchmark vs v2.

## 📝 Homework verificable

Mini-GPT con piezas modernas:

1. 6-layer Transformer con: RMSNorm, GQA (4 KV heads / 8 Q heads), RoPE, SwiGLU FFN.
2. Train next-token sobre Tiny Shakespeare.
3. Comparar contra mini-GPT clásico (LayerNorm + MHA + Sin PE + GELU FFN).

**Criterio de aceptación**: mini-GPT moderno entrena más estable + menor memoria; quality comparable.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `flash-attn` no instala en CUDA viejo | Requiere CUDA 11.6+, GPU Ampere+. **Fix**: usar SDPA built-in de PyTorch 2.0+. |
| RoPE con base distinta a 10000 | Para extrapolación a contextos largos (32k+) ajustar base (NTK scaling). |
| MQA da peor calidad | Esperado. **Fix**: GQA es el compromiso. |
| KV cache OOM en context largo | Inherente. **Fix**: GQA + quantization (Q8 KV). |
| `is_causal=True` en SDPA con Q y K de distinto largo (KV cache) alinea la máscara desde el inicio | **Fix**: pasar una `attn_mask` propia en ese caso. |

## ❓ Preguntas frecuentes

**❓ FlashAttention v2 o v3?**

v3 si tenés H100. v2 estable para todo lo demás. SDPA de PyTorch elige el mejor disponible.

**❓ RoPE absoluto o relativo?**

RoPE codifica posición absoluta pero produce comportamiento relativo en attention. Lo mejor de ambos.

**❓ GQA en training?**

Sí — entrenar con GQA desde el principio. Llama 2 70B y muchos modelos modernos lo hacen.

**❓ Combina con sliding window attention?**

Sí — Mistral 7B usa GQA + sliding window. Sirve para manejar contextos largos.

**❓ ¿Y para CV (ViT)?**

ViT moderno también usa Flash Attention (timm support). RoPE en algunas variantes. GQA menos común en CV.

## 🔗 Referencias

- Dao et al. (2022, 2023, 2024), *FlashAttention v1/v2/v3*.
- Su et al. (2021), *RoFormer: Enhanced Transformer with Rotary Position Embedding*.
- Ainslie et al. (2023), *GQA: Training Generalized Multi-Query Transformer Models*.
- Touvron et al. (2023), *Llama 2*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-144-flash-attention-rope-gqa-llm-engines-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-144-flash-attention-rope-gqa-llm-engines-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 145 — Hugging Face Transformers (uso práctico)](../145-hugging-face-transformers-uso-practico/README.md)
