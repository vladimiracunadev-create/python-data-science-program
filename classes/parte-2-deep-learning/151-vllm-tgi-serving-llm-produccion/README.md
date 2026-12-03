# Clase 151 — vLLM y TGI: serving de LLMs en producción

> Parte: **2 — Deep Learning** · Fuente: Kwon et al. (2023) vLLM + HuggingFace TGI docs. ⏱️ Duración estimada: **80 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Servir LLMs eficientemente en producción con **vLLM** (Berkeley) o **TGI** (HuggingFace). Cubrir: **PagedAttention**, **continuous batching**, **prefill/decode**, **quantization** (AWQ, GPTQ, FP8), **structured output** (JSON, function calling), **streaming**, **OpenAI-compatible API**.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Levantar vLLM serving: `python -m vllm.entrypoints.openai.api_server --model X`.
- Hacer requests con OpenAI client apuntando a vLLM.
- Aplicar **continuous batching** y entender ganancia de throughput.
- Servir modelos cuantizados (AWQ, GPTQ, FP8) para reducir VRAM.
- Activar **structured outputs** con `guided_json` (JSON schema enforced).

## 🗺️ Temas

- KV cache: por qué crece con secuencia.
- PagedAttention (vLLM): page table como OS → casi sin fragmentación.
- Continuous batching: nuevos requests entran sin esperar al batch.
- Prefill (compute KV) vs decode (1 token/step).
- Speculative decoding: predecir N tokens, verificar con modelo grande.
- Quantization: FP8 (H100), AWQ/GPTQ (4-bit weight-only).

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Prefill | Procesar el prompt completo de una vez. |
| Decode | Generar un token por paso. |
| KV cache | Claves y valores de atención ya calculados, para no repetirlos. |
| Batching | Procesar varios pedidos juntos en la GPU. |
| Throughput | Tokens por segundo sumando todos los usuarios. |
| TTFT | Tiempo que espera un usuario hasta el primer token. |

**Recorrido de la lección:** el problema → la intuición → tamaño de la KV cache → paginado → batching continuo → el servidor → diagnóstico → práctica.

### 1. El problema

Un script con `generate` atiende un lote y los demás esperan. En producción los pedidos llegan en cualquier momento, con prompts y respuestas de largos muy distintos. La GPU es cara: si calcula huecos o reserva memoria que no usa, pagás por nada.

### 2. La intuición

Pensá en un restaurante. El **batching estático** es no sentar a nadie nuevo hasta que toda la mesa termine. El **batching continuo** ocupa cada silla apenas se libera. Y la **memoria paginada** es entregar el espacio de a pocos, a medida que hace falta, en lugar de reservar la mesa más grande por las dudas.

### 3. Cuánto ocupa la KV cache

Por cada token se guardan una clave y un valor en cada capa:

`bytes = 2 × capas × cabezas_kv × dim_cabeza × bytes_por_número`

Con 32 capas, 8 cabezas KV, dimensión 128 y 16 bits (la configuración de Mistral 7B): `2 × 32 × 8 × 128 × 2 = 131.072` bytes, es decir **128 KiB por token**.

```python
import numpy as np

por_token = 2 * 32 * 8 * 128 * 2          # K y V, capas, cabezas, dimensión, 2 bytes
print(por_token / 1024, "KiB por token")
for usuarios in (1, 16, 64):
    print(usuarios, "usuarios x 4096 tokens:", usuarios * 4096 * por_token / 1024**3, "GiB")
```

Con 64 pedidos de 4096 tokens la cache ocupa 32 GiB, más que los propios pesos. Por eso la memoria de la cache limita cuántos usuarios atendés a la vez.

### 4. PagedAttention: asignar por bloques

Si reservás desde el inicio el largo máximo para cada pedido, buena parte queda vacía. PagedAttention divide la cache en bloques chicos y usa una tabla que indica dónde está cada uno, como la memoria virtual de un sistema operativo. El desperdicio queda en el último bloque incompleto de cada secuencia.

```python
largos = np.array([100, 350, 40, 900, 220])       # tokens reales de 5 pedidos
maximo, bloque = 2048, 16

reservado = len(largos) * maximo
paginado = int((np.ceil(largos / bloque) * bloque).sum())
print("usados", largos.sum())
print("reserva máxima", reservado, "-> aprovechado", round(float(largos.sum() / reservado), 3))
print("por bloques   ", paginado, "-> aprovechado", round(float(largos.sum() / paginado), 3))
```

![Memoria reservada por el máximo comparada con el uso real de cinco pedidos](img/paginado.svg)

### 5. Batching continuo, paso a paso

Ocho pedidos necesitan distinta cantidad de tokens y la GPU admite 4 a la vez. En cada paso, cada pedido activo produce un token.

- **Estático:** el lote `[10, 100, 20, 30]` dura 100 pasos y el siguiente, `[80, 10, 40, 20]`, dura 80. Total: 180.
- **Continuo:** cuando termina un pedido, entra el siguiente.

```python
pedidos = [10, 100, 20, 30, 80, 10, 40, 20]
huecos = 4

estatico = sum(max(pedidos[i:i + huecos]) for i in range(0, len(pedidos), huecos))

def continuo(pedidos, huecos):
    cola, activos, pasos = list(pedidos), [], 0
    while cola or activos:
        while cola and len(activos) < huecos:      # rellenar los lugares libres
            activos.append(cola.pop(0))
        activos = [n - 1 for n in activos if n > 1]
        pasos += 1
    return pasos

total = sum(pedidos)
for nombre, pasos in (("estático", estatico), ("continuo", continuo(pedidos, huecos))):
    print(nombre, pasos, "pasos, ocupación", round(total / (pasos * huecos), 2))
```

![Ocupación de cuatro lugares de GPU con batching continuo](img/batching.svg)

Es una simulación: supone que cada paso cuesta lo mismo y omite el prefill. En un servidor real, un prompt largo que entra puede frenar a los que están generando; por eso se puede dividir el prefill en trozos.

### 6. Levantar y consultar el servidor

Requiere GPU, `vllm` y el modelo; no se ejecutó.

```text
python -m vllm.entrypoints.openai.api_server --model mistralai/Mistral-7B-Instruct-v0.2

# cliente
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="EMPTY")
stream = client.chat.completions.create(
    model="mistralai/Mistral-7B-Instruct-v0.2",
    messages=[{"role": "user", "content": "Resumí qué es la KV cache."}],
    max_tokens=200, stream=True)
```

Cosas que conviene saber:

- Las opciones cambian entre versiones. La salida estructurada (`guided_json`) y la decodificación especulativa son ejemplos: confirmá la sintaxis en la documentación de la versión instalada.
- La salida estructurada restringe la **forma**; no garantiza que los datos sean verdaderos, y un corte por `max_tokens` puede dejar el JSON incompleto.
- vLLM reserva de entrada una fracción de la memoria de la GPU (`--gpu-memory-utilization`), así que el monitor de la GPU no refleja el uso real de la cache.
- Antes de exponer el servidor, poné autenticación y límites.
- Antes de adoptar TGI o cualquier motor, revisá su estado de mantenimiento.

La **cuantización** de pesos (AWQ, GPTQ) reduce la memoria de los pesos y deja más lugar para la cache; medí calidad y velocidad en tu tarea. La **decodificación especulativa** usa un modelo chico que propone varios tokens y el grande los verifica: rinde cuando acierta seguido.

### 7. Diagnóstico, cuándo usarlo y puente

| Señal | Qué revisar |
|---|---|
| TTFT alto | Cola, prompts largos, prefill. |
| Pocos tokens/s por usuario | Demasiada concurrencia para la GPU. |
| Pedidos desalojados o recalculados | La KV cache no alcanza: bajá concurrencia o largo máximo. |
| El benchmark no muestra mejora | Estás mandando de a un pedido. |

Un servidor así se justifica con concurrencia y GPU propia. Para pruebas locales sirve algo más simple, y con poco tráfico una API alojada puede costar menos. Medí con una distribución de largos parecida a la real. En la **clase 152** un LLM genera respuestas a partir de documentos recuperados.

### Practicá antes de los ejercicios

1. Con 128 KiB por token, ¿cuánto ocupan 8.192 tokens?
2. ¿Por qué el batching estático desperdicia GPU?
3. ¿Qué desperdicio máximo deja una secuencia con bloques de 16?
4. ¿Throughput alto implica latencia baja?

**Respuestas**

1. `8192 × 128 KiB = 1 GiB`.
2. Los pedidos cortos dejan su lugar vacío hasta que termina el más largo.
3. 15 posiciones, en su último bloque.
4. No: lotes grandes pueden subir el total y empeorar la espera individual.

### Ideas para llevarte

- Servir bien es administrar memoria y turnos.
- La KV cache crece con el largo y con la concurrencia.
- El batching continuo rellena los lugares apenas se liberan.
- Reportá throughput junto con latencia y TTFT.

## 📖 Definiciones y características

- **vLLM**: framework serving open-source. PyTorch-based. mucho más throughput que HF `pipeline` bajo concurrencia (el factor depende de hardware y carga).
- **TGI (Text Generation Inference)**: HF Hub-integrado. Similar a vLLM.
- **PagedAttention**: KV cache paginado.
- **AWQ / GPTQ**: 4-bit weight-only quantization; la pérdida de calidad suele ser chica, medila en tu tarea.
- **FP8**: 8-bit float native en H100. Más rango dinámico que int8.
- **Speculative decoding**: acelera el decode con un modelo draft; la ganancia depende de cuántos tokens se aceptan.

## 📂 Dataset / recursos

- Modelo: Mistral 7B Instruct, Llama 3 8B Instruct, o uno cuantizado AWQ.
- Librerías: `vllm`, `transformers`, `openai` (client).

## 🧪 Ejercicios

1. **vLLM básico**: `python -m vllm.entrypoints.openai.api_server --model mistralai/Mistral-7B-Instruct-v0.2`. Cliente OpenAI.
2. **Continuous batching benchmark**: 100 requests paralelos vs 1 a la vez. Comparar throughput.
3. **AWQ quantization**: cargar `TheBloke/Mistral-7B-Instruct-v0.2-AWQ`. VRAM ~5 GB vs 14 GB fp16.
4. **Structured JSON output**: `extra_body={'guided_json': {schema}}` → forced JSON valid.
5. **TGI**: `docker run --gpus all ghcr.io/huggingface/text-generation-inference:latest --model-id X`.

## 📝 Homework verificable

Servir Mistral 7B Instruct AWQ con vLLM + cliente OpenAI:

1. Levantar server vLLM.
2. 50 prompts batch en paralelo desde cliente.
3. Medir throughput (tokens/sec total).
4. Comparar contra `transformers.pipeline` generate.
5. Activar `guided_json` para una tarea específica.

**Criterio de aceptación**: vLLM ≥ 5× throughput vs HF pipeline; structured output válido al 100 %.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| OOM al cargar | Modelo + KV cache no entra. **Fix**: quantization o `--max-model-len 2048`. |
| Throughput bajo en una sola request | Con batch=1, vLLM es similar a HF. **Fix**: paralelizar requests. |
| LoRA adapter no carga | **Fix**: vLLM soporta LoRA con `--enable-lora --lora-modules name=path`. |
| Structured output formato inválido | `guided_json` schema mal. **Fix**: JSON Schema válido. |
| TGI lento | Versión vieja. **Fix**: usar una versión reciente y fijada. |

## ❓ Preguntas frecuentes

**❓ vLLM vs TGI?**

vLLM ligeramente más rápido en benchmarks; mejor LoRA support. TGI más integrado con HF Hub. Ambos buenos.

**❓ Ollama / llama.cpp?**

llama.cpp / Ollama: CPU-friendly, GGUF format. Para desktop, local, low traffic. vLLM/TGI para servers con GPU.

**❓ Estructura JSON garantizada?**

La forma, sí, con `guided_json` (vLLM usa backends como xgrammar u outlines, según versión). Mucho más confiable que prompt engineering.

**❓ Speculative decoding?**

`--speculative-model X --num-speculative-tokens 5`. La sintaxis cambia según la versión; la ganancia depende de la carga.

**❓ Multi-GPU?**

`--tensor-parallel-size N` para shard del modelo en N GPUs.

## 🔗 Referencias

- Kwon et al. (2023), *Efficient Memory Management for LLM Serving with PagedAttention*, SOSP.
- [vLLM docs](https://docs.vllm.ai/).
- [TGI docs](https://huggingface.co/docs/text-generation-inference).
- [Outlines (structured output)](https://github.com/outlines-dev/outlines).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-151-vllm-tgi-serving-llm-produccion-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-151-vllm-tgi-serving-llm-produccion-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 152 — RAG básico y embeddings (+ hybrid search, re-ranking, MCP)](../152-rag-basico-y-embeddings/README.md)
