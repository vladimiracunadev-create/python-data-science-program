# Clase 145 — Hugging Face Transformers (uso práctico)

> Parte: **2 — Deep Learning** · Fuente: HuggingFace docs + Géron, **cap. 16** § *Pretrained Transformer Models*. ⏱️ Duración estimada: **80 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Dominar **Hugging Face Transformers** — la librería estándar de la industria para usar modelos preentrenados (BERT, GPT, T5, Llama, Whisper, ViT...). Aprender el **pipeline** API (one-liner para 90 % de los casos), el **Trainer** API (fine-tuning con muy poco código) y los componentes manuales (Tokenizer + Model + DataLoader).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Usar `pipeline('sentiment-analysis')`, `pipeline('summarization')`, `pipeline('zero-shot-classification')`, etc. en 1 línea.
- Cargar manualmente: `tokenizer = AutoTokenizer.from_pretrained('bert-base-uncased')`, `model = AutoModelForSequenceClassification.from_pretrained('...')`.
- Tokenizar con `tokenizer(texts, padding=True, truncation=True, return_tensors='pt')`.
- Fine-tunear con `Trainer` sobre un dataset propio.
- Reconocer el **Hub** (huggingface.co/models) como catálogo de + de 500k modelos.

## 🗺️ Temas

- `pipeline` API: lo más fácil. Tareas: sentiment, NER, QA, summarization, translation, fill-mask, zero-shot, etc.
- `AutoTokenizer` + `AutoModel*`: API manual flexible.
- Tokenizers: BPE, WordPiece, SentencePiece, tiktoken.
- `Trainer` + `TrainingArguments`: fine-tuning con 20 líneas.
- Hub: descubrir modelos, datasets, spaces.
- `datasets` library: cargar datasets, preprocesar.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Hub | Repositorio en línea de modelos, datasets y demos. |
| Checkpoint | Pesos y configuración guardados de un modelo. |
| Tokenizer | Convierte texto en identificadores y viceversa. |
| `input_ids` | Los números que recibe el modelo. |
| `attention_mask` | 1 para tokens reales, 0 para relleno. |
| Head | Capa final específica de una tarea. |
| `pipeline` | Atajo que une preprocesamiento, modelo y posprocesamiento. |

**Recorrido de la lección:** el problema → la intuición → tokenizar a mano → lotes y máscaras → de logits a etiquetas → la API → fine-tuning → diagnóstico → práctica.

### 1. El problema

Un modelo preentrenado no es solo un archivo de pesos. Espera **su** vocabulario, **sus** tokens especiales y **su** forma de entrada. Si tokenizás con las reglas de otro modelo, los números pueden ser válidos pero significan otra cosa. Hugging Face junta esas piezas bajo un mismo nombre de checkpoint.

### 2. La intuición

Es como un electrodoméstico importado: el aparato (modelo), el enchufe (tokenizer) y el manual (configuración) vienen juntos. Las clases `Auto...` leen el manual y eligen las piezas correctas.

### 3. Tokenizar a mano

WordPiece parte una palabra buscando, desde la izquierda, la pieza **más larga** del vocabulario. Las piezas que continúan una palabra llevan `##`. Con un vocabulario inventado, `jugando` se divide en `jug` + `##ando`. Si algún tramo no se puede cubrir, la palabra entera es `[UNK]`.

```python
import numpy as np

vocab = ["[PAD]", "[UNK]", "[CLS]", "[SEP]", "el", "niño", "jug", "##ando", "##ó", "bien"]
a_id = {pieza: i for i, pieza in enumerate(vocab)}

def partir(palabra):
    piezas, inicio = [], 0
    while inicio < len(palabra):
        for fin in range(len(palabra), inicio, -1):       # de la más larga a la más corta
            pieza = ("##" if inicio else "") + palabra[inicio:fin]
            if pieza in a_id:
                piezas.append(pieza)
                inicio = fin
                break
        else:
            return ["[UNK]"]
    return piezas

def codificar(texto):
    piezas = [p for palabra in texto.split() for p in partir(palabra)]
    return [a_id.get(p) for p in ["[CLS]", *piezas, "[SEP]"]]

print(partir("jugando"), partir("jugó"), partir("zapato"))
print(codificar("el niño jugando bien"))
```

Es una versión didáctica: un tokenizer real también normaliza texto y trata la puntuación. BPE y SentencePiece funcionan de otra manera.

### 4. Lotes: padding, truncado y máscara

Un tensor es rectangular, así que las frases de un lote deben medir lo mismo.

```python
def lote(textos, largo_max=8):
    filas = [codificar(t) for t in textos]
    filas = [f if len(f) <= largo_max else f[:largo_max - 1] + [a_id.get("[SEP]")]
             for f in filas]                               # truncar sin perder [SEP]
    ancho = max(map(len, filas))
    ids = np.array([f + [0] * (ancho - len(f)) for f in filas])
    mascara = np.array([[1] * len(f) + [0] * (ancho - len(f)) for f in filas])
    return ids, mascara

ids, mascara = lote(["el niño jugando bien", "el niño jugó"])
print(ids)
print(mascara)
```

![Dos frases convertidas en una matriz rectangular: la casilla de relleno queda marcada con 0 en la máscara](img/padding-mascara.svg)

La máscara importa. Si promediás los vectores sin ella, el relleno modifica el resultado según cuán larga sea **otra** frase del lote.

```python
rng = np.random.default_rng(0)
tabla = rng.standard_normal((len(vocab), 4))
h = tabla[ids]                                   # (frases, tokens, 4)
sin_mascara = h.mean(axis=1)
con_mascara = (h * mascara[..., None]).sum(axis=1) / mascara.sum(axis=1, keepdims=True)
sola = tabla[codificar("el niño jugó")].mean(axis=0)
print(np.allclose(con_mascara[1], sola), np.allclose(sin_mascara[1], sola))
```

Solo el promedio con máscara coincide con el de la frase procesada sola.

### 5. De logits a etiqueta

El modelo devuelve **logits**, no probabilidades. Para clasificación de una sola clase:

```python
logits = np.array([-1.2, 2.3])
p = np.exp(logits - logits.max())
p /= p.sum()
etiquetas = ["negativo", "positivo"]
print(etiquetas[p.argmax()], p.round(3))
```

Un 0.971 es la confianza del modelo, no una garantía de acierto.

![Recorrido de un pipeline: texto, tokenizer, modelo, logits y etiqueta](img/pipeline.svg)

### 6. La misma ruta con la librería

`transformers` no está instalada y los modelos se descargan de la red, así que este bloque no se ejecuta:

```text
from transformers import AutoModelForSequenceClassification, AutoTokenizer
import torch

nombre = "distilbert-base-uncased-finetuned-sst-2-english"
tokenizer = AutoTokenizer.from_pretrained(nombre)
model = AutoModelForSequenceClassification.from_pretrained(nombre)
model.eval()

entradas = tokenizer(["I loved it"], padding=True, truncation=True, return_tensors="pt")
with torch.no_grad():
    logits = model(**entradas).logits
indice = logits.argmax(-1).item()
print(model.config.id2label.get(indice))
```

| Camino | Cuándo | Qué controlás |
|---|---|---|
| `pipeline` | Probar un modelo tal cual | Poco |
| `AutoTokenizer` + `AutoModel...` | Necesitás los tensores | Todo el recorrido |
| `Trainer` | Fine-tuning estándar | Hiperparámetros, métricas y datos |

Indicá siempre el nombre del modelo, y fijá `revision` si necesitás reproducibilidad. El modelo por defecto de un pipeline no es una decisión tuya. Las tareas disponibles cambian entre versiones: consultá la documentación de la tuya. Antes de usar un checkpoint, leé su licencia, idioma y datos de entrenamiento.

### 7. Fine-tuning: qué cambia

Si cargás un modelo base con `num_labels=2`, la head de clasificación nace con pesos **al azar**. El aviso sobre pesos no inicializados es esperable en ese caso: hasta entrenar, las predicciones no sirven.

Las actualizaciones por época, en un solo dispositivo y sin acumular gradientes, son `techo(ejemplos / lote)`:

```python
import math

pasos = math.ceil(25000 / 16)
print(pasos, 2 * pasos)          # IMDB: pasos por época y en 2 épocas
```

Separá validación desde el entrenamiento y dejá test para el final. En IMDB, truncar a 256 tokens recorta las reseñas largas; la conclusión de una opinión puede quedar afuera.

### 8. Diagnóstico y límites

- **Predicciones casi al azar:** ¿cargaste un modelo base sin entrenar la head?
- **Resultados que cambian según el lote:** revisá la `attention_mask`.
- **Muchos `[UNK]` o demasiadas piezas:** el vocabulario no corresponde a tu idioma o dominio.
- **Sin memoria:** bajá el lote o `max_length`.
- **Código antiguo que falla:** revisá la versión instalada; las APIs cambian entre versiones mayores.

Si una regresión logística sobre TF-IDF ya cumple el objetivo, es más barata de operar. En la **clase 146** el mismo ecosistema se usa para unir imágenes y texto.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Por qué tokenizer y modelo deben salir del mismo checkpoint?
2. ¿Qué vale la máscara en una posición de padding?
3. ¿Qué diferencia hay entre logits y probabilidades?
4. Con 10.000 ejemplos y lotes de 32, ¿cuántos pasos tiene una época?

**Respuestas**

1. Porque cada identificador tiene un significado propio de ese vocabulario.
2. Cero.
3. Los logits no están acotados ni suman 1; softmax los convierte.
4. `techo(10000 / 32) = 313`.

### Ideas para llevarte

- Un checkpoint se usa con su tokenizer y su configuración.
- Padding exige máscara.
- El modelo entrega logits; la etiqueta es posprocesamiento.
- Una head nueva necesita entrenamiento.
- Fijar modelo y versión es parte de la reproducibilidad.

## 📖 Definiciones y características

- **`AutoTokenizer`**: detecta el tokenizer adecuado para el modelo.
- **`AutoModelFor<Task>`**: cabezas específicas (SequenceClassification, TokenClassification, CausalLM, Seq2SeqLM).
- **Subword tokenization (BPE/WP/SP)**: tokens son piezas de palabras → vocab fijo (~32-64k), nada de OOV.
- **Special tokens**: `[CLS]`, `[SEP]`, `<s>`, `</s>`, `[PAD]`, `<|im_start|>`, etc. Dependen del modelo.
- **Hub**: GitHub para modelos — cualquiera puede subir/descargar.

## 📂 Dataset / recursos

- HuggingFace Hub: <https://huggingface.co/models>.
- Dataset: `load_dataset('imdb')`, `load_dataset('squad')`, etc.
- Librerías: `transformers`, `datasets`, `accelerate`, `evaluate`.

## 🧪 Ejercicios

1. **pipeline one-liner**: `pipe = pipeline('sentiment-analysis'); pipe('I loved this movie!')`. Inspeccionar output.
2. **Zero-shot classification**: `pipeline('zero-shot-classification')(text, candidate_labels=['sports', 'politics', 'tech'])`. Sin training específico.
3. **Manual**: tokenizar texto con `bert-base-uncased`. Inspeccionar `input_ids`, `attention_mask`, `token_type_ids`.
4. **Modelo + forward**: `outputs = model(**inputs)`. Inspeccionar `outputs.logits`.
5. **Tokenizer especiales**: `tokenizer.decode([101, 7592, 102])` → `'[CLS] hello [SEP]'`.

## 📝 Homework verificable

Fine-tuning de `distilbert-base-uncased` sobre IMDB:

1. `load_dataset('imdb')`.
2. Tokenizar con `tokenizer(texts, truncation=True, padding='max_length', max_length=256)`.
3. `AutoModelForSequenceClassification.from_pretrained(..., num_labels=2)`.
4. `TrainingArguments(output_dir, num_train_epochs=2, per_device_train_batch_size=16, eval_strategy='epoch')`.
5. `Trainer(...).train()`.
6. Reportar accuracy en test.

**Criterio de aceptación**: accuracy ≥ 0.92 (DistilBERT con 2 épocas alcanza ~0.93 en IMDB).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `OSError: Can't load tokenizer` | Modelo no existe o sin internet. **Fix**: verificar nombre exacto en Hub. |
| `RuntimeError: CUDA out of memory` | Modelo + batch demasiado grandes. **Fix**: reducir `per_device_train_batch_size` o usar gradient_accumulation. |
| Tokenizer no agrega special tokens automáticamente | Pasar `add_special_tokens=True` (default). Si manual, agregar manual. |
| `Trainer` no usa GPU | Default lo detecta; sino `TrainingArguments(use_cpu=False)`. |
| Fine-tuning de un modelo grande catastrophic forgetting | LR alto. **Fix**: `learning_rate=2e-5` o menor para modelos grandes; usar LoRA (clase 149). |

## ❓ Preguntas frecuentes

**❓ ¿`pipeline` o `Trainer` o `AutoModel`?**

`pipeline` para usar un modelo preentrenado tal cual. `AutoModel` para custom training loop. `Trainer` para fine-tuning estándar (95 % de los casos).

**❓ ¿PyTorch o TF backend?**

PyTorch es estándar en HF — más modelos disponibles, mejor soportado. Desde la versión 5, `transformers` dejó el soporte de TensorFlow.

**❓ ¿Tokenizer rápido?**

`AutoTokenizer.from_pretrained(..., use_fast=True)` (default). Implementado en Rust, 10-100× más rápido que la versión Python.

**❓ ¿Cómo descubro qué modelo usar?**

<https://huggingface.co/models> con filtros por task, language, license. Modelos más descargados suelen ser buena apuesta.

**❓ ¿Hugging Face Inference API en producción?**

Sí, para prototipos. Para producción serio, self-host con `transformers` o **vLLM** / **TGI** (clase 151).

## 🔗 Referencias

- [Hugging Face Transformers docs](https://huggingface.co/docs/transformers/v5.15.1/en/).
- [Hugging Face course](https://huggingface.co/learn/nlp-course) — el mejor recurso gratuito para empezar.
- Wolf et al. (2020), *Transformers: State-of-the-Art Natural Language Processing*, EMNLP demo.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-145-hugging-face-transformers-uso-practico-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-145-hugging-face-transformers-uso-practico-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 146 — CLIP, SigLIP: multimodal embeddings (visión + texto)](../146-clip-siglip-multimodal-embeddings/README.md)
