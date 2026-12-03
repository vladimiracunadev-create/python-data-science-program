# Clase 148 — LLMs aplicados: fine-tuning, prompting (+ LoRA / QLoRA, DPO, vLLM)

> Parte: **2 — Deep Learning** · Fuente: docs HuggingFace PEFT + TRL + vLLM + papers LoRA (Hu et al. 2021), QLoRA (Dettmers et al. 2023), DPO (Rafailov et al. 2023). ⏱️ Duración estimada: **110 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Manejar **Large Language Models** (Llama 3, Mistral, Qwen, etc.) en flujos reales: prompting técnico (zero-shot, few-shot, chain-of-thought), **fine-tuning eficiente** con **LoRA / QLoRA** (entrenar solo 0.1-1 % de parámetros), **alineamiento** con **DPO** (preferencias, en lugar de RLHF clásico), e **inference de producción** con **vLLM** (continuous batching, PagedAttention).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Diseñar prompts con system prompts, few-shot examples y chain-of-thought.
- Aplicar **LoRA** con `peft` library: agregar adapters chicos a un LLM grande, entrenar solo ~0.5 % de params.
- Aplicar **QLoRA** (cuantización 4-bit) para fine-tunear Llama 7B en una sola GPU de 24 GB.
- Alinear con preferencias usando **DPO** (`trl` library) — más simple y estable que RLHF.
- Servir un modelo con **vLLM** y medir throughput.

## 🗺️ Temas

- LLM stack en 2026: base → SFT (Supervised Fine-Tuning) → DPO/RLHF → inference optimizada.
- Prompting técnico: structure, few-shot, chain-of-thought, function calling.
- PEFT (Parameter-Efficient Fine-Tuning): LoRA, QLoRA, adapters.
- DPO vs RLHF.
- vLLM: continuous batching, PagedAttention, OpenAI-compatible API.
- Evaluación: MMLU, HumanEval, MT-Bench, LMSys Arena.

## 📌 Versión profundizada — 2026

El tema moderno que antes vivía como complemento dentro de esta clase ahora tiene su(s) clase(s) propia(s) con patrón completo, ejercicios y homework:

- 👉 [Clase 149 — LoRA / QLoRA: fine-tuning eficiente de LLMs](../149-lora-qlora-fine-tuning-eficiente/README.md)
- 👉 [Clase 150 — DPO y RLHF: alineamiento de LLMs](../150-dpo-rlhf-alineamiento-de-llms/README.md)
- 👉 [Clase 151 — vLLM y TGI: serving de LLMs en producción](../151-vllm-tgi-serving-llm-produccion/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| LLM | Modelo de lenguaje grande que predice el siguiente token. |
| Prompt | Todo el texto que el modelo recibe como entrada. |
| Few-shot | Incluir ejemplos resueltos en el prompt. |
| SFT | Ajuste supervisado con pares instrucción y respuesta. |
| LoRA | Aprender una corrección de bajo rango y dejar fijos los pesos base. |
| DPO | Entrenar con pares «preferida» y «rechazada». |
| Serving | Atender solicitudes de un modelo en producción. |

**Recorrido de la lección:** el problema → la intuición → prompting → medir → LoRA → preferencias → servir → diagnóstico → práctica.

### 1. El problema

Un modelo base continúa texto. Vos querés que haga **una tarea**, con cierto formato, con tu información y a un costo razonable. Hay varias palancas, y empezar por la más cara es un error frecuente.

### 2. La intuición

Pensá en una persona recién contratada. Primero le das **instrucciones claras** y ejemplos (prompting). Si necesita datos que cambian, le das **el manual** para consultar (RAG, clase 152). Si con eso todavía no adopta la forma de trabajar, la **capacitás** (fine-tuning). También podés mostrarle qué respuestas preferís (DPO).

![Cuatro palancas para adaptar un LLM: prompt, recuperación, LoRA y preferencias](img/palancas.svg)

El orden es una regla práctica, no una ley.

### 3. Prompting

Un buen prompt dice el rol, la tarea, las opciones válidas, el formato de salida y qué hacer ante la duda. Es código: se versiona y se prueba.

```python
import numpy as np

ejemplos = [("Me cobraron dos veces", "facturación"),
            ("La app se cierra sola", "técnico")]

def armar_prompt(mensaje, ejemplos):
    partes = ["Clasificá el reclamo como facturación, técnico u otro.",
              "Respondé solo con la etiqueta."]
    for texto, etiqueta in ejemplos:
        partes.append(f"Reclamo: {texto}\nEtiqueta: {etiqueta}")
    partes.append(f"Reclamo: {mensaje}\nEtiqueta:")
    return "\n\n".join(partes)

p = armar_prompt("No puedo iniciar sesión", ejemplos)
print(p)
print(len(armar_prompt("No puedo iniciar sesión", [])), len(p), "caracteres")
```

Cada ejemplo ocupa contexto en cada solicitud, y eso tiene costo. Usá el formato de chat del propio modelo (su *chat template*), no marcas inventadas. Pedir razonamiento paso a paso puede ayudar en tareas de varios pasos, pero el texto que explica no prueba que ese haya sido el proceso.

### 4. Medir antes de decidir

Armá un conjunto de casos con respuesta esperada. Con pocos casos, la diferencia entre dos prompts puede ser azar. Un intervalo bootstrap lo muestra:

```python
rng = np.random.default_rng(0)
for n in (20, 500):
    buenos = int(0.8 * n)
    aciertos = np.r_[np.ones(buenos), np.zeros(n - buenos)]
    medias = rng.choice(aciertos, size=(5000, n)).mean(axis=1)
    print(n, np.percentile(medias, [2.5, 97.5]).round(2))
```

Los dos tienen 80 % de acierto, pero con 20 casos el intervalo es mucho más ancho. Además, reservá casos que no mires mientras ajustás el prompt.

### 5. LoRA: aprender solo la corrección

En lugar de modificar una matriz `W` de `d × d`, se aprende `ΔW = B·A`, con `A` de `r × d` y `B` de `d × r`. La salida es `Wx + (α / r)·B·A·x`.

```python
d, r, alpha = 4096, 16, 32
print(d * d, 2 * d * r, f"{2 * r / d:.2%}")

x = rng.standard_normal(8)
W = rng.standard_normal((8, 8))
A = 0.01 * rng.standard_normal((2, 8))
B = np.zeros((8, 2))                     # arranca en cero
print(np.allclose(W @ x, W @ x + (alpha / 2) * (B @ (A @ x))))
```

Para esa matriz: 16.777.216 pesos contra 131.072, el 0.78 %. Como `B` empieza en cero, el modelo arranca idéntico al base. El porcentaje sobre el modelo entero depende de qué módulos adaptes. **QLoRA** además guarda la base en 4 bits. El detalle está en la clase 149.

### 6. Preferencias con DPO

Cada dato tiene un prompt, una respuesta preferida y otra rechazada. DPO compara cuánto cambió el modelo la log-probabilidad de cada una respecto de un modelo de referencia:

`loss = −log σ(β · [(log π(preferida) − log ref(preferida)) − (log π(rechazada) − log ref(rechazada))])`

Llamemos **margen** a lo que está entre corchetes.

```python
def dpo(margen, beta=0.1):
    return np.logaddexp(0, -beta * margen)       # -log(sigmoide(beta * margen))

for margen in (-10, 0, 10, 30):
    print(margen, round(float(dpo(margen)), 3))
```

![Curva de la loss de DPO: vale 0,693 con margen cero y baja al crecer el margen](img/dpo-loss.svg)

Con margen 0 (todavía igual a la referencia) la loss es `ln 2 = 0.693`. Baja cuando el modelo favorece más la preferida **que antes**. No necesita un reward model aparte. Aprende lo que digan tus preferencias, incluidos sus sesgos, como preferir respuestas largas. Se profundiza en la clase 150.

### 7. Servir

En producción importan la latencia hasta el primer token, los tokens por segundo y cuántas solicitudes conviven. **Continuous batching** incorpora y retira solicitudes del lote mientras se genera, sin esperar a que termine la más larga. vLLM además organiza la KV cache en bloques (PagedAttention). Lo verás en la clase 151.

El ajuste con LoRA necesita librerías y normalmente GPU, así que este bloque no se ejecuta acá:

```text
config = LoraConfig(r=16, lora_alpha=32, task_type="CAUSAL_LM",
                    target_modules=["q_proj", "k_proj", "v_proj", "o_proj"])
model = get_peft_model(model, config)
model.print_trainable_parameters()
```

Los nombres de `target_modules` dependen de la arquitectura.

### 8. Diagnóstico y límites

- **No respeta el formato:** simplificá la instrucción, mostrá un ejemplo y validá la salida con código.
- **Inventa datos:** darle contexto ayuda, pero no lo garantiza; exigí citas y verificalas.
- **La loss de entrenamiento baja y las respuestas empeoran:** mirá validación, el template y ejemplos reales.
- **Olvida lo que antes hacía bien:** mantené un conjunto de regresión y mezclá datos variados.
- **Texto del usuario que cambia las instrucciones:** es *prompt injection*. Tratá entradas y salidas como no confiables y no des permisos innecesarios.

No uses un LLM si una regla o un clasificador simple resuelve el problema con menos costo. No envíes datos personales a un servicio sin autorización. En la **clase 149** se desarrollan LoRA y QLoRA.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. La respuesta depende de precios que cambian cada día. ¿Fine-tuning o recuperación?
2. Con `d = 1000` y `r = 8`, ¿cuántos parámetros entrena LoRA para esa matriz?
3. ¿Qué datos necesita DPO?
4. ¿Por qué no alcanza con probar un prompt en tres casos?

**Respuestas**

1. Recuperación: la información se actualiza sin reentrenar.
2. `2 · 1000 · 8 = 16.000`.
3. Prompt, respuesta preferida y respuesta rechazada.
4. El resultado puede deberse al azar o a casos fáciles.

### Ideas para llevarte

- Empezá por la palanca más barata que se pueda medir.
- El prompt se versiona y se evalúa como código.
- LoRA entrena una corrección pequeña sobre pesos fijos.
- DPO aprende de comparaciones.
- Serving tiene métricas propias.

## 📖 Definiciones y características

- **Prompting**: arte de estructurar el input para que el modelo dé buenos outputs.
- **Few-shot**: incluir 2-5 ejemplos del task en el prompt.
- **Chain-of-thought (CoT)**: pedirle al modelo que "piense paso a paso" — mejora dramática en tareas razonamiento.
- **System prompt**: instrucciones generales antes del diálogo (rol, restricciones).
- **PEFT**: técnica de fine-tuning con pocos parámetros.
- **LoRA**: rank-r decomposition para los deltas.
- **QLoRA**: LoRA + 4-bit quantization del base.
- **DPO**: loss directa sobre preferencias, sin reward model.
- **vLLM**: framework de inference optimizada open-source.
- **KV cache**: cache de K, V de tokens previos, crítico para inference autoregresiva.

## 📂 Dataset / recursos

- HuggingFace Hub para modelos.
- Datasets de instrucción: Alpaca, ShareGPT, OpenOrca.
- Datasets de preferencia: Anthropic HH-RLHF, UltraFeedback.
- Librerías: `transformers`, `peft`, `trl`, `bitsandbytes`, `vllm`.

## 🧪 Ejercicios

1. **Prompt engineering**: para una tarea (e.g., clasificación de quejas), iterar 5 versiones de prompt (zero-shot, few-shot, CoT, etc.). Medir accuracy en un set chico.
2. **LoRA SFT**: fine-tunear un Mistral 7B Instruct con LoRA sobre un dataset propio chico (1k-10k ejemplos).
3. **QLoRA**: el mismo experimento pero con quantization 4-bit. Comparar memoria y velocidad.
4. **DPO**: con un dataset de preferencias mínimo (e.g., 500 pairs), aplicar DPO sobre el modelo SFT.
5. **vLLM serving**: levantar vLLM con el modelo + LoRA adapter, medir throughput vs HF `pipeline`.

## 📝 Homework verificable

Fine-tunear un LLM open con LoRA para una tarea propia:

1. Elegir Llama 3 8B Instruct o Mistral 7B Instruct.
2. Dataset propio: 500-2000 pares (instrucción, respuesta).
3. QLoRA config: `r=16, target=['q_proj','k_proj','v_proj','o_proj']`, 4-bit.
4. Entrenar 3 épocas; evaluar perplexity en val.
5. Servir con vLLM y testear 10 ejemplos.

**Criterio de aceptación**: perplexity en val mejora vs base; el modelo responde apropiadamente al dominio para los 10 ejemplos test.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `RuntimeError: CUDA out of memory` con Llama 7B + LoRA | Sin quantization. **Fix**: QLoRA con `bnb_4bit`. |
| LoRA con `target_modules='all-linear'` lento | Demasiados adapters. **Fix**: solo q/v en attention, o `q,k,v,o`. |
| Modelo SFT sobre dataset chico pierde capacidades | Catastrophic forgetting parcial. **Fix**: bajar learning rate o épocas, agregar datos diversos. |
| DPO sin `ref_model` actualizado | El ref model debe ser SFT init. **Fix**: usar `model.eval()` copy. |
| vLLM no carga LoRA adapter | Hay que mergear LoRA + base primero o usar `--enable-lora`. |

## ❓ Preguntas frecuentes

**❓ ¿Open-source o API (GPT-4, Claude)?**

API para prototipos, casos non-críticos. Self-host con open-source cuando importan: privacidad, costo a escala, control total. Ambos coexisten.

**❓ ¿LoRA o full fine-tune?**

LoRA en 99 % de los casos. Full fine-tune solo si tenés cluster grande y querés cambiar significativamente la base.

**❓ ¿DPO o RLHF?**

DPO por default — más simple y casi tan bueno. RLHF para tareas muy específicas donde necesitás un reward model fino.

**❓ ¿vLLM o TGI?**

vLLM ligeramente más rápido en benchmarks. TGI (HuggingFace) más integrado con HF Hub. Ambos buenos.

**❓ ¿Cuánto cuesta entrenar un LLM desde cero?**

Llama 3 70B: estimado $10M-50M en compute. Para custom: forget about it — fine-tunea uno existente.

## 🔗 Referencias

- Hu et al. (2021), *LoRA: Low-Rank Adaptation of Large Language Models*, ICLR.
- Dettmers et al. (2023), *QLoRA: Efficient Finetuning of Quantized LLMs*, NeurIPS.
- Rafailov et al. (2023), *Direct Preference Optimization*, NeurIPS.
- Kwon et al. (2023), *Efficient Memory Management for LLM Serving with PagedAttention*, SOSP.
- [PEFT docs](https://huggingface.co/docs/peft), [TRL docs](https://huggingface.co/docs/trl), [vLLM docs](https://docs.vllm.ai/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-148-llms-aplicados-fine-tuning-prompting-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-148-llms-aplicados-fine-tuning-prompting-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 149 — LoRA / QLoRA: fine-tuning eficiente de LLMs](../149-lora-qlora-fine-tuning-eficiente/README.md)
