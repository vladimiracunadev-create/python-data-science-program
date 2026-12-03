# Clase 146 — CLIP, SigLIP: multimodal embeddings (visión + texto)

> Parte: **2 — Deep Learning** · Fuente: Radford et al. (2021) CLIP + Zhai et al. (2023) SigLIP. ⏱️ Duración estimada: **80 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Conocer **CLIP** (OpenAI 2021) y su evolución **SigLIP** (Google 2023) — los foundation models que mapean **imágenes y texto al mismo espacio vectorial**, entrenados con contrastive learning sobre 400M-4B pares. Aplicaciones: **zero-shot classification**, **image search por texto**, **content moderation**, **embeddings para RAG multimodal**.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Cargar CLIP/SigLIP desde HuggingFace: `CLIPModel.from_pretrained('openai/clip-vit-base-patch32')`.
- Calcular embeddings de imágenes y de texto; cosine similarity entre ambos.
- Implementar **zero-shot classification**: predecir clase con la mayor similaridad a "a photo of a [class]".
- Hacer **image retrieval por texto** sobre un corpus de imágenes.
- Diferenciar CLIP (softmax contrastive) de SigLIP (sigmoid pairwise, mejor escalabilidad).

## 🗺️ Temas

- Contrastive Language-Image Pre-training: matchear pares correctos, separar incorrectos.
- Arquitectura: image encoder (ViT) + text encoder (Transformer).
- Cosine similarity como métrica.
- Zero-shot vs few-shot.
- Variantes modernas: SigLIP (sigmoid loss), EVA-CLIP, OpenCLIP, Apple AIM.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Embedding multimodal | Vector comparable entre tipos de dato distintos. |
| Dual encoder | Un codificador de imágenes y otro de texto, separados. |
| Cosine similarity | Parecido entre las direcciones de dos vectores. |
| Aprendizaje contrastivo | Acercar pares correctos y alejar los incorrectos. |
| Temperatura | Valor que regula cuán tajante es softmax. |
| Zero-shot | Clasificar sin entrenar con ejemplos de esas clases. |

**Recorrido de la lección:** el problema → la intuición → similitudes a mano → las dos losses → zero-shot → búsqueda → código real → diagnóstico → práctica.

### 1. El problema

Un clasificador tradicional tiene una lista cerrada de clases. Para agregar «bicicleta» hay que juntar fotos y reentrenar. CLIP aprende de pares **imagen y texto** a ubicar ambos en un mismo espacio, así la lista de clases se puede escribir en el momento de usarlo.

### 2. La intuición

Imaginá un mapa donde fotos y frases son puntos. Entrenar es mover los puntos hasta que cada foto quede cerca de su descripción. Después, clasificar es preguntar qué frase quedó más cerca.

### 3. Similitudes a mano

Normalizá cada vector a largo 1; así el producto punto **es** el coseno. Si la imagen es `[0.8, 0.6]`, el texto «gato» es `[1, 0]` y «perro» es `[0, 1]`, las similitudes son `0.8` y `0.6`.

Ahora un lote de tres pares. La fila `i` es una imagen, la columna `j` un texto, y la diagonal tiene los pares correctos.

```python
import numpy as np

def normalizar(x):
    return x / np.linalg.norm(x, axis=-1, keepdims=True)

img = normalizar(np.array([[1.0, 0.1, 0.0], [0.1, 1.0, 0.2], [0.0, 0.3, 1.0]]))
txt = normalizar(np.array([[0.9, 0.2, 0.1], [0.2, 0.8, 0.5], [0.1, 0.1, 1.0]]))
S = img @ txt.T                       # (imágenes, textos)
print(S.round(2))
print(S.argmax(axis=1))
```

Cada fila elige su propia columna. Son vectores inventados: no salen de ninguna imagen. Sirven para ver la cuenta.

![Matriz de similitud 3 por 3 con los pares correctos en la diagonal](img/matriz-similitud.svg)

### 4. Dos formas de entrenar

**CLIP** trata cada fila como un problema de elegir el texto correcto, y cada columna como elegir la imagen correcta. Usa softmax y promedia ambas entropías cruzadas.

```python
def log_softmax(z, eje):
    z = z - z.max(axis=eje, keepdims=True)
    return z - np.log(np.exp(z).sum(axis=eje, keepdims=True))

def loss_clip(S, escala):
    z = escala * S
    por_imagen = -np.diag(log_softmax(z, 1)).mean()
    por_texto = -np.diag(log_softmax(z, 0)).mean()
    return (por_imagen + por_texto) / 2

for escala in (1, 10, 30):
    print(escala, round(loss_clip(S, escala), 3))
print(round(loss_clip(S[:, [1, 2, 0]], 10), 3))     # textos mal emparejados
```

La escala (la inversa de la temperatura) se aprende. Como los pares ya están bien ordenados, subirla baja la loss; con textos cruzados, la loss es alta.

**SigLIP** pregunta por **cada casilla** «¿son pareja?», con una sigmoide independiente: positivos en la diagonal, negativos en el resto.

```python
def loss_siglip(S, t, b):
    etiquetas = 2 * np.eye(len(S)) - 1           # +1 diagonal, -1 resto
    z = etiquetas * (t * S + b)
    return np.logaddexp(0, -z).sum() / len(S)    # -log(sigmoide(z))

print(round(loss_siglip(S, 10, -5), 3))
```

El sesgo `b` compensa que hay muchos más negativos que positivos. Como cada casilla se evalúa sola, no hace falta normalizar contra todo el lote, y eso simplifica repartir el entrenamiento. Los valores de las dos losses **no se comparan** entre sí.

### 5. Zero-shot

Se escribe una frase por clase, se codifica y se elige la más parecida a la imagen.

```python
clases = ["gato", "perro", "auto"]
textos = normalizar(np.array([[0.9, 0.4, 0.0], [0.5, 0.9, 0.0], [0.0, 0.1, 1.0]]))
foto = normalizar(np.array([1.0, 0.55, 0.05]))

sim = textos @ foto
prob = np.exp(20 * sim)
prob /= prob.sum()
for nombre, s, p in zip(clases, sim, prob):
    print(nombre, round(s, 3), round(p, 3))
```

![Barras de similitud y de probabilidad para las clases gato, perro y auto](img/zero-shot.svg)

La escala amplifica la diferencia entre gato y perro. Además, softmax **siempre** reparte 1 entre las opciones que diste: si la foto es de un avión, igual elige una de las tres. Para «ninguna» necesitás una clase adicional o un umbral validado con tus datos. En SigLIP las probabilidades son sigmoides independientes y no tienen que sumar 1.

### 6. Búsqueda por texto

Es la misma cuenta al revés: una consulta de texto contra muchos embeddings de imagen **calculados una sola vez**.

```python
rng = np.random.default_rng(0)
corpus = normalizar(rng.standard_normal((1000, 64)))
consulta = normalizar(corpus[123] + 0.05 * rng.standard_normal(64))   # parecida a la 123
puntajes = corpus @ consulta
top = np.argsort(puntajes)[::-1][:3]
print(top, puntajes[top].round(2))
```

La imagen 123 queda primera, como se construyó. Con datos reales, medí con consultas etiquetadas cuántas veces la imagen correcta aparece entre las primeras `k` (recall@k). La impresión visual de unos pocos ejemplos no alcanza.

### 7. Con un modelo real

No se ejecuta acá: requiere `transformers`, PyTorch y descargar pesos.

```text
model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")
entradas = processor(text=["a photo of a cat", "a photo of a dog"],
                     images=imagen, return_tensors="pt", padding=True)
probs = model(**entradas).logits_per_image.softmax(dim=1)
```

Para SigLIP se usan sus propias clases o las `Auto...`, con `padding="max_length"` en el texto y `sigmoid` sobre los logits.

### 8. Diagnóstico y límites

- **Resultados sin sentido:** verificá que imágenes y texto usen el **mismo checkpoint**; vectores de modelos distintos no son comparables.
- **Cosenos «bajos»:** su valor absoluto no es una probabilidad; importa el orden y el umbral medido.
- **Cambia al reescribir la frase:** probá varias plantillas y promediá sus embeddings.
- **Falla al contar o al distinguir «a la izquierda de»:** son puntos débiles conocidos; evaluá antes de confiar.
- **Sesgos:** el modelo aprendió de pares de internet. No lo uses para juzgar personas sin una auditoría.

Si tenés clases fijas y datos etiquetados, un clasificador ajustado (clase 131) puede ser mejor opción. En la **clase 147** pasamos de imagen y texto a audio y texto.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Qué pares son positivos en la matriz de un lote?
2. ¿Por qué conviene guardar los embeddings de las imágenes?
3. ¿Qué diferencia hay entre softmax y sigmoide al clasificar?
4. Si ninguna etiqueta describe la foto, ¿qué hace softmax?

**Respuestas**

1. Los de la diagonal.
2. Porque no dependen de la consulta: cada búsqueda solo codifica el texto.
3. Softmax hace competir las opciones; la sigmoide evalúa cada una por separado.
4. Igual reparte toda la probabilidad entre las opciones disponibles.

### Ideas para llevarte

- Dos codificadores, un mismo espacio.
- Con vectores normalizados, el producto punto es el coseno.
- CLIP usa softmax contrastivo; SigLIP, una sigmoide por par.
- Zero-shot depende de las frases y de las opciones que escribís.
- Los umbrales se validan con datos propios.

## 📖 Definiciones y características

- **CLIP**: dual encoder, contrastive softmax.
- **SigLIP**: dual encoder, sigmoid pairwise — escala mejor, no necesita global batch.
- **Embedding space**: cosine similarity para comparar.
- **Zero-shot**: clasificar sin training en la tarea, solo con prompt textual.
- **Variantes**: ViT-B/32 (rápido), ViT-L/14 (mejor), ViT-H/14 (top).

## 📂 Dataset / recursos

- Imágenes propias o `tfds.load('cats_vs_dogs')`.
- HuggingFace: `openai/clip-vit-base-patch32`, `google/siglip-base-patch16-224`.
- Librerías: `transformers`, `torch`, `PIL`.

## 🧪 Ejercicios

1. **CLIP setup**: cargar processor + model. Embed una imagen y un texto. Cosine similarity.
2. **Zero-shot classification**: dada una imagen, comparar contra `["a photo of a cat", "a photo of a dog"]`. Predict argmax.
3. **Image search**: corpus de 100 imágenes; query texto "a sunset over the ocean" → top-5 más similares.
4. **SigLIP**: misma tarea, comparar accuracy.
5. **Fine-tune** ligero: con dataset chico custom, fine-tunear CLIP con LoRA para un dominio específico.

## 📝 Homework verificable

Buscador de imágenes por texto:

1. 200 imágenes diversas.
2. Embed todas con CLIP ViT-B/32.
3. UI simple (notebook): input texto → top-5 imágenes.
4. Probar 10 queries; reportar precisión subjetiva.

**Criterio de aceptación**: queries claras devuelven imágenes relevantes en top-3 con frecuencia alta.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Similitud baja para imagen y texto que parecen relacionados | Prompt mal estructurado. **Fix**: "a photo of a X" funciona mejor que solo "X". |
| Lento en CPU | Modelos grandes. **Fix**: ViT-B/32 (chico) o GPU. |
| OOM con ViT-L/14 | **Fix**: ViT-B/32 o batch=1. |
| Embeddings no normalizados → cosine raro | **Fix**: normalizar con `outputs.image_embeds / outputs.image_embeds.norm(dim=-1, keepdim=True)`. |
| Imágenes en formato wrong | CLIP espera RGB 224×224. **Fix**: usar el `processor` que hace todo. |

## ❓ Preguntas frecuentes

**❓ CLIP o SigLIP?**

SigLIP entrena más rápido y escala mejor; calidad similar. En 2026, SigLIP / SigLIP-2 es default moderno.

**❓ ¿En LLM multimodal (LLaVA)?**

CLIP/SigLIP es el image encoder. La LLM (Llama) recibe los embeddings.

**❓ Open vocabulary detection con CLIP?**

OWL-ViT parte de CLIP; Grounding DINO usa otra base (Swin + BERT). Ambos hacen detección con prompts de texto.

**❓ CLIP en producción de búsqueda?**

Sí — Pinterest, Adobe, Shopify. Vector DB (Qdrant, Pinecone) con embeddings CLIP.

**❓ Train CLIP desde cero?**

400M+ pares necesarios. Open-source: OpenCLIP, MetaCLIP — alternativas abiertas con datasets públicos.

## 🔗 Referencias

- Radford et al. (2021), *CLIP*, ICML.
- Zhai et al. (2023), *Sigmoid Loss for Language Image Pre-Training (SigLIP)*, ICCV.
- [OpenCLIP](https://github.com/mlfoundations/open_clip).
- [LAION-5B](https://laion.ai/) — dataset abierto.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-146-clip-siglip-multimodal-embeddings-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-146-clip-siglip-multimodal-embeddings-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 147 — Whisper: ASR, transcripción, traducción de audio](../147-whisper-asr-audio-transcripcion-traduccion/README.md)
