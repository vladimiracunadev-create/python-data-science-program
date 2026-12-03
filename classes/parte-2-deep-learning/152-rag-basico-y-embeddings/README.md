# Clase 152 — RAG básico y embeddings (+ hybrid search, re-ranking, MCP)

> Parte: **2 — Deep Learning** · Fuente: Lewis et al. (2020) RAG paper + LlamaIndex / LangChain docs + Anthropic MCP spec. ⏱️ Duración estimada: **100 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Construir un **sistema RAG (Retrieval-Augmented Generation)** — pipeline que enriquece a un LLM con conocimiento externo: documentos propios, base de datos, web. Pipeline: **embedding** los docs → almacenar en **vector DB** → al query, hacer **retrieval** de los k más relevantes → inyectar como contexto al LLM → respuesta basada en docs. Conocer mejoras modernas: **hybrid search** (denso + sparse), **cross-encoder re-ranking**, y el **Model Context Protocol (MCP)** que estandariza la conexión LLM-herramientas.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Generar embeddings de texto con `sentence-transformers` o modelos HF.
- Almacenar y buscar embeddings con FAISS, Chroma, Pinecone, Qdrant, o pgvector.
- Construir el flujo `query → embed → top-k → context → LLM`.
- Aplicar **hybrid search**: combinar BM25 (sparse) con embeddings (dense) → mejor recall.
- Aplicar **cross-encoder re-ranking** sobre los top-100 retornados para promover los top-10 reales.
- Reconocer el **MCP** como protocolo abierto para conectar LLMs a herramientas (filesystems, DBs, APIs).

## 🗺️ Temas

- Por qué RAG: LLMs no saben de documentos privados; entrenar fine-tune no escala para conocimiento dinámico.
- Embeddings: vectores de cientos a miles de dimensiones (p. ej. 384-3072).
- Vector DBs: FAISS (in-memory), Chroma (local), Qdrant/Weaviate (server), pgvector (Postgres extension).
- Chunking: dividir docs en piezas de ~200-1000 tokens.
- Top-k retrieval + context window.
- **Complemento moderno**: hybrid search, cross-encoder rerank, MCP.

## 📌 Versión profundizada — 2026

El tema moderno que antes vivía como complemento dentro de esta clase ahora tiene su(s) clase(s) propia(s) con patrón completo, ejercicios y homework:

- 👉 [Clase 153 — MCP (Model Context Protocol)](../153-mcp-model-context-protocol/README.md)
- 👉 [Clase 154 — Agentes: tool use, ReAct, multi-agent](../154-agentes-tool-use-react-multi-agent/README.md)
- 👉 [Clase 155 — LLM Evaluation: MMLU, MT-Bench, LLM-as-judge](../155-llm-evaluation-mmlu-mtbench-llm-as-judge/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Chunk | Fragmento de un documento que se indexa y recupera por separado. |
| Embedding | Vector que representa el significado de un texto. |
| Similitud coseno | Cuánto apuntan dos vectores en la misma dirección. |
| BM25 | Puntaje por coincidencia de palabras. |
| Re-ranking | Reordenar pocos candidatos con un modelo más preciso. |
| Recall@k | Proporción de documentos relevantes que aparecen entre los `k` primeros. |

**Recorrido de la lección:** el problema → la intuición → chunking → similitud a mano → dos buscadores → fusión → armar el prompt → diagnóstico → práctica.

### 1. El problema

Un LLM no conoce tus documentos internos ni lo que cambió después de entrenarlo. Si le preguntás por la política de devoluciones de tu empresa, puede inventar una respuesta que suene bien. RAG primero **busca** los fragmentos pertinentes y después le pide al modelo que responda **a partir de ellos**.

### 2. La intuición

Es un examen a libro abierto. El estudiante no memorizó todo: busca las páginas correctas y redacta con ellas delante. Si abre la página equivocada, redactará bien una respuesta mala. Por eso la recuperación se evalúa aparte de la generación.

![Flujo de indexación y de consulta de un sistema RAG](img/flujo-rag.svg)

Hay dos momentos: **indexar** (al principio y cuando cambian los documentos) y **consultar** (en cada pregunta).

### 3. Chunking

Un documento largo se parte para recuperar solo lo útil. El solapamiento reduce el riesgo de que una idea quede cortada en el borde.

```python
texto = ("El cliente puede devolver un producto dentro de 30 días . "
         "Debe presentar la factura . El reembolso tarda 5 días hábiles .").split()

def trocear(palabras, tamano, solape):
    paso = tamano - solape                      # cuánto avanza cada ventana
    return [" ".join(palabras[i:i + tamano]) for i in range(0, len(palabras) - solape, paso)]

for c in trocear(texto, 10, 3):
    print("-", c)
```

Acá contamos palabras; en un sistema real se cuentan tokens y conviene respetar títulos y párrafos.

### 4. Similitud a mano

Con consulta `q = [1, 0]` y documento `d = [3, 4]`:

1. Producto punto: `1·3 + 0·4 = 3`.
2. Normas: `‖q‖ = 1`, `‖d‖ = 5`.
3. Coseno: `3 / (1·5) = 0.6`.

### 5. Dos formas de buscar

**BM25** premia las palabras de la consulta que aparecen en el documento, más si son raras, y corrige por el largo. La búsqueda **densa** compara embeddings y puede relacionar sinónimos.

Para que el ejemplo corra sin modelos, los "embeddings" de abajo están **puestos a mano** sobre tres ejes (devoluciones, envíos, errores técnicos). Un modelo real los aprende y tienen cientos de dimensiones.

```python
import numpy as np

docs = ["como devolver un producto y pedir reembolso",
        "plazo de reintegro del dinero",
        "el envio tarda tres dias",
        "error E42 al pagar con tarjeta",
        "devolver un envio equivocado"]
consulta = "devolver dinero E42"

D = np.array([[0.9, 0.1, 0.0], [0.95, 0.0, 0.1], [0.0, 1.0, 0.0],
              [0.1, 0.0, 0.9], [0.6, 0.7, 0.0]])     # simulados
q = np.array([0.9, 0.1, 0.3])                         # simulado

def bm25(consulta, docs, k1=1.5, b=0.75):
    toks = [d.split() for d in docs]
    medio = np.mean([len(t) for t in toks])
    puntajes = np.zeros(len(docs))
    for palabra in consulta.split():
        n = sum(palabra in t for t in toks)
        idf = np.log(1 + (len(docs) - n + 0.5) / (n + 0.5))      # rara = vale más
        for i, t in enumerate(toks):
            f = t.count(palabra)
            puntajes[i] += idf * f * (k1 + 1) / (f + k1 * (1 - b + b * len(t) / medio))
    return puntajes

lexico = bm25(consulta, docs)
denso = D @ q / (np.linalg.norm(D, axis=1) * np.linalg.norm(q))
orden_lexico = np.argsort(-lexico, kind="stable")
orden_denso = np.argsort(-denso, kind="stable")
print("BM25 ", orden_lexico.tolist(), lexico.round(2).tolist())
print("denso", orden_denso.tolist(), denso.round(2).tolist())
```

Compará los dos órdenes. BM25 deja en segundo lugar el documento 3, que contiene el código exacto `E42`, y la densa lo manda al cuarto. En cambio, la densa sube al segundo lugar el documento 0, sobre devoluciones, que BM25 dejaba cuarto.

Los puntajes tienen escalas distintas, así que sumarlos directamente es riesgoso. **Reciprocal Rank Fusion (RRF)** usa solo las posiciones: cada lista aporta `1/(k + posición)`, con `k = 60` como valor habitual. Un documento que sale 1.º y 3.º suma `1/61 + 1/63 = 0.03227`.

```python
def rrf(ordenes, k=60):
    total = np.zeros(len(docs))
    for orden in ordenes:
        for posicion, i in enumerate(orden, start=1):
            total[i] += 1 / (k + posicion)
    return total

fusion = rrf([orden_lexico, orden_denso])
orden_final = np.argsort(-fusion, kind="stable")
print("híbrido", orden_final.tolist())

relevantes = {0, 1, 3}                    # juicio humano para esta consulta
for nombre, orden in (("BM25", orden_lexico), ("denso", orden_denso), ("híbrido", orden_final)):
    print(nombre, "recall@3 =", round(len(relevantes & set(orden[:3].tolist())) / 3, 2))
```

![Posición de cada documento en BM25, búsqueda densa e híbrida](img/hibrido.svg)

Es un ejemplo armado de cinco documentos: no demuestra que el híbrido gane siempre. Medilo sobre tus consultas. El **cross-encoder** lee consulta y documento juntos; suele ser más preciso y es más lento, así que se aplica solo a los candidatos.

### 6. Armar el prompt

```python
contexto = "\n".join(f"[{i}] {docs[i]}" for i in orden_final[:3])
prompt = ("Respondé solo con el contexto y citá el número del fragmento. "
          "Si no alcanza, decí que no sabés.\n\n"
          f"{contexto}\n\nPregunta: {consulta}")
print(prompt)
```

La instrucción reduce las invenciones, pero no las elimina: verificá que cada cita exista y respalde la afirmación. Los documentos recuperados son **datos no confiables**: pueden traer instrucciones maliciosas (inyección de prompt). Además, el buscador debe respetar los permisos de cada usuario.

El modelo `all-MiniLM-L6-v2`, nombrado en los ejercicios, está orientado al inglés; para documentos en español probá uno multilingüe.

### 7. Diagnóstico, cuándo usarlo y puente

| Señal | Dónde está el problema |
|---|---|
| El fragmento correcto no aparece | Chunking, embeddings o falta búsqueda léxica. |
| Aparece pero muy abajo | Re-ranking o más candidatos. |
| Está en el contexto y responde mal | Prompt, modelo o contexto con ruido. |
| Responde con datos viejos | El índice no se actualizó. |

RAG conviene con conocimiento propio, cambiante o que hay que citar. Si todo el material entra holgado en el prompt, quizá no necesites índice. Para cálculos exactos sobre una base de datos, una consulta directa es mejor. En la **clase 153**, MCP estandariza cómo ofrecer una búsqueda como esta a distintas aplicaciones.

### Practicá antes de los ejercicios

1. ¿Cuál es el coseno entre `[0, 2]` y `[0, 5]`?
2. ¿Qué buscador conviene para un código de error exacto?
3. ¿Por qué RRF no necesita normalizar puntajes?
4. Si el documento correcto no se recupera, ¿alcanza con cambiar el prompt?

**Respuestas**

1. 1: apuntan en la misma dirección.
2. Uno léxico como BM25, solo o combinado.
3. Porque usa posiciones.
4. No: el modelo nunca vio la información.

### Ideas para llevarte

- RAG es buscar y después redactar.
- Evaluá la recuperación separada de la generación.
- Léxico y denso fallan en casos distintos.
- Las citas se verifican; lo recuperado no se obedece.

## 📖 Definiciones y características

- **Embedding model**: red que mapea texto a vector denso. `all-MiniLM-L6-v2` (small, free), `text-embedding-3-large` (OpenAI, mejor calidad).
- **Vector DB**: base optimizada para similarity search aproximada (HNSW, IVF).
- **Chunking**: dividir documentos largos. Trade-off: chunks chicos → contexto perdido; grandes → ruido.
- **Top-k**: cuántos docs retorna el retriever. Típico 5-20.
- **Reranker**: modelo que re-puntúa pares (query, doc).
- **MCP**: protocolo standardizado de Anthropic para tool use.
- **RAG-Fusion**: variante que genera N variantes del query y agrega resultados.

## 📂 Dataset / recursos

- Cualquier corpus de docs propios (PDFs, markdown, HTML).
- Wikipedia dump para experimentos.
- Librerías: `sentence-transformers`, `chromadb` / `faiss-cpu`, `rank_bm25`, `langchain` / `llama-index`, `mcp`.

## 🧪 Ejercicios

1. **Embed + index**: con `sentence-transformers/all-MiniLM-L6-v2`, embeber 100 párrafos y guardarlos en Chroma. Query y top-5.
2. **BM25 baseline**: con `rank_bm25`, query y comparar resultados vs dense.
3. **Hybrid (RRF)**: combinar ambos. Comparar hybrid, dense y BM25 en queries técnicas (el híbrido no siempre gana).
4. **Cross-encoder rerank**: tomar top-50 del paso 3, rerankar con `cross-encoder/ms-marco-MiniLM-L-6-v2`. Comparar nDCG.
5. **RAG con LLM**: top-5 → contexto + query → Claude o GPT → respuesta con citas.

## 📝 Homework verificable

Mini RAG sobre 100-1000 documentos propios:

1. Chunking + embedding + indexado en Chroma.
2. Pipeline retrieval (dense), generate (LLM via API o vLLM local).
3. 10 queries de prueba.
4. Evaluar manualmente: ¿cuántas respuestas correctas con citas válidas?
5. **Bonus**: agregar BM25 + cross-encoder rerank y medir mejora.

**Criterio de aceptación**: al menos 7/10 respuestas correctas con citas válidas; hybrid + rerank mejora el ratio.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Retrieval devuelve docs irrelevantes | Chunks muy grandes o embeddings malos. **Fix**: chunks 256-512 tokens, modelo de embedding mejor. |
| LLM alucina aunque hay contexto | Prompt no instruye a "responder solo con el contexto". **Fix**: agregar "If unsure, say 'I don't know'". |
| Recall bajo en queries con nombres propios | Dense pierde. **Fix**: hybrid con BM25. |
| Vector DB lento con millones de docs | Sin índice ANN. **Fix**: HNSW (default en Chroma/Qdrant). |
| Citas falsas (LLM inventa números) | El modelo no respeta formato. **Fix**: usar function-calling / structured output. |

## ❓ Preguntas frecuentes

**❓ ¿RAG o fine-tuning?**

RAG para conocimiento dinámico, citable, separable del modelo. Fine-tune para skills (formato de respuesta, tono). A menudo ambos: fine-tune para how, RAG para what.

**❓ ¿Cuál vector DB?**

- Prototipo local: **Chroma** o FAISS.
- Producción small: **Qdrant** (Rust, rápido).
- Postgres existente: **pgvector**.
- Enterprise: **Pinecone** (managed, sin maintenance).

**❓ ¿Embeddings open o API?**

Open: `bge-large-en-v1.5`, `Nomic-embed-text-v1.5`. API: `text-embedding-3-large` (OpenAI), `voyage-3` (Voyage AI). Compará en tus datos; la API tiene costo recurrente.

**❓ ¿Cómo evalúo el RAG?**

Métricas: **Recall@k** (¿el doc correcto está entre top-k?), **MRR**, **nDCG**. Para end-to-end: **RAGAS** library, **LLM-as-judge**.

**❓ ¿MCP en producción?**

Sí, ya. Anthropic y comunidad ofrecen MCP servers para muchas tools comunes. Adopt earlier para ganar portabilidad cross-LLM.

## 🔗 Referencias

- Lewis et al. (2020), *Retrieval-Augmented Generation*, NeurIPS — paper original.
- Reimers & Gurevych (2019), *Sentence-BERT*, EMNLP.
- Robertson & Zaragoza (2009), *BM25 and Beyond*.
- Anthropic (2024), *Model Context Protocol* — <https://modelcontextprotocol.io/>.
- [LlamaIndex docs](https://docs.llamaindex.ai/), [LangChain docs](https://docs.langchain.com/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-152-rag-basico-y-embeddings-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-152-rag-basico-y-embeddings-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 153 — MCP (Model Context Protocol): herramientas y datos para LLMs](../153-mcp-model-context-protocol/README.md)
