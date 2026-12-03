# Clase 150 — DPO y RLHF: alineamiento de LLMs

> Parte: **2 — Deep Learning** · Fuente: Ouyang et al. (2022) InstructGPT/RLHF + Rafailov et al. (2023) DPO + papers IPO/KTO/ORPO. ⏱️ Duración estimada: **95 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Alinear LLMs con **preferencias humanas** (helpful, harmless, honest). Cubrir **RLHF clásico** (SFT → Reward Model → PPO, complejo) y **DPO** (Direct Preference Optimization, moderno y simple). Conocer variantes 2023-2024: **IPO**, **KTO**, **ORPO**.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Explicar el pipeline RLHF de 3 etapas (SFT, RM, PPO).
- Aplicar **DPO** con `trl.DPOTrainer` sobre un dataset de preferencias.
- Diferenciar DPO (single-step) de KTO (no requiere pairs) y ORPO (combina SFT + alineamiento).
- Crear un dataset de preferencias: `(prompt, chosen, rejected)`.
- Evaluar alineamiento con MT-Bench, AlpacaEval, o LLM-as-judge.

## 🗺️ Temas

- Por qué alineamiento: LLM pretrained → genera pero no sigue instrucciones bien ni evita harm.
- SFT (Supervised Fine-Tuning): instruction tuning.
- Reward Model: regression entrenada con human preferences.
- PPO: optimizar el LLM contra el RM.
- DPO: derivación matemática que elimina el RM.
- IPO: variante con identity link, más estable.
- KTO: respuestas sueltas marcadas como buenas o malas (no necesita pairs).
- ORPO: alineamiento desde SFT directamente.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Política (`π`) | El modelo visto como distribución de probabilidad sobre respuestas. |
| Preferencia | Un prompt con una respuesta elegida y otra rechazada. |
| Modelo de referencia | Copia congelada del modelo tras SFT. |
| Reward model | Red que pone un puntaje a una respuesta. |
| KL | Cuánto se alejó una distribución de otra (0 = iguales). |
| `β` | Cuánto pesa quedarse cerca de la referencia. |

**Recorrido de la lección:** el problema → la intuición → de puntajes a probabilidades → la loss a mano → efecto de `β` → variantes → diagnóstico → práctica.

### 1. El problema

Un modelo preentrenado continúa texto; con SFT aprende a seguir instrucciones imitando respuestas. Pero en muchas preguntas no hay **una** respuesta correcta para copiar. A una persona suele resultarle más fácil comparar dos y decir cuál es mejor. El alineamiento por preferencias aprovecha esas comparaciones.

### 2. La intuición

Un jurado de cocina rara vez escribe la receta ideal, pero puede probar dos platos y elegir. Con muchas elecciones se infiere qué valora. La precaución: el cocinero no debe olvidar cocinar por perseguir el gusto del jurado. Esa es la función de la referencia.

### 3. De puntajes a probabilidades

El modelo **Bradley-Terry** dice que la probabilidad de preferir `A` sobre `B` es `σ(r(A) − r(B))`, con `σ` la sigmoide. Solo importa la **diferencia** de puntajes.

El RLHF clásico tiene tres etapas:

1. **SFT:** imitar buenas respuestas.
2. **Reward model:** aprender `r` a partir de comparaciones.
3. **PPO:** generar respuestas, puntuarlas y mejorar la política, penalizando alejarse de la referencia.

![Comparación de las etapas de RLHF clásico y de DPO](img/rlhf-dpo.svg)

DPO muestra que, para ese objetivo con penalización KL, el puntaje puede escribirse con la propia política: `r = β·log(π/π_ref)`, más un término que depende solo del prompt y se cancela al restar. Entonces se entrena directamente sobre los pares, sin reward model ni muestreo.

### 4. La loss de DPO a mano

Supongamos estos log-probabilidades con `β = 0.1`:

| Respuesta | `log π` | `log π_ref` | Diferencia |
|---|---|---|---|
| Elegida | −10 | −12 | +2 |
| Rechazada | −11 | −9 | −2 |

1. Margen: `2 − (−2) = 4`.
2. Escalado: `0.1 × 4 = 0.4`.
3. `σ(0.4) = 0.599`.
4. Loss: `−log(0.599) = 0.513`.

Al empezar, `π = π_ref`, el margen es 0 y la loss vale `log 2 = 0.693`.

```python
import numpy as np

def sigmoide(z):
    return 1 / (1 + np.exp(-z))

def dpo_loss(logp_c, ref_c, logp_r, ref_r, beta):
    margen = (logp_c - ref_c) - (logp_r - ref_r)     # cuánto subió la elegida frente a la otra
    return -np.log(sigmoide(beta * margen))

print(round(float(dpo_loss(-10, -12, -11, -9, 0.1)), 3))
print(round(float(dpo_loss(-12, -12, -9, -9, 0.1)), 3))   # política igual a la referencia
```

La loss no mira solo cuál respuesta es más probable: mira cuánto cambió cada una respecto de la referencia.

### 5. Qué controla `β`

Los anotadores no siempre coinciden. Supongamos un prompt con tres respuestas posibles, en el que `A` le gana a `B` en el 80 % de las comparaciones. Entrenamos una política mínima: un logit por respuesta.

```python
def softmax(z):
    e = np.exp(z - z.max())
    return e / e.sum()

ref = np.array([0.2, 0.5, 0.3])          # referencia: prefiere B
log_ref = np.log(ref)

def entrenar_dpo(beta, p_a=0.8, pasos=20000, eta=0.5):
    z = log_ref.copy()                   # se parte de la referencia
    for _ in range(pasos):
        lp = np.log(softmax(z))
        margen = (lp[0] - log_ref[0]) - (lp[1] - log_ref[1])
        grad_margen = -beta * (p_a - sigmoide(beta * margen))
        z -= eta * grad_margen * np.array([1.0, -1.0, 0.0])
    pi = softmax(z)
    kl = np.sum(pi * np.log(pi / ref))
    return pi, kl

for beta in (0.3, 1.0, 3.0):
    pi, kl = entrenar_dpo(beta)
    print("beta", beta, "pi", pi.round(3), "KL", round(float(kl), 3))
```

Con `β` chico la política se vuelca mucho hacia `A`; con `β` grande se mueve poco y queda cerca de la referencia. El equilibrio está en `margen = log(0.8/0.2)/β`.

![Probabilidad de las tres respuestas en la referencia y tras DPO con distintos beta](img/beta.svg)

Esto describe el **óptimo**. En un entrenamiento real, con pocos pasos, `β`, el learning rate y las épocas interactúan, así que hay que medir. Si todos los pares coincidieran (100 %), no habría un margen óptimo finito: otra razón para limitar épocas y vigilar la KL.

Fijate también en la respuesta `C`: no aparece en ninguna comparación y aun así su probabilidad cambia, porque las probabilidades suman 1.

### 6. Variantes y uso con librerías

| Método | Datos | Idea |
|---|---|---|
| DPO | Pares | Loss logística sobre el margen. |
| IPO | Pares | Pérdida cuadrática hacia un margen objetivo, contra el sobreajuste. |
| KTO | Respuestas sueltas marcadas como buenas o malas | No necesita pares. |
| ORPO | Pares | Combina SFT y preferencia en un paso, sin referencia. |

Con TRL (no se ejecutó; la firma cambia entre versiones, revisá la que instales):

```text
from trl import DPOConfig, DPOTrainer

args = DPOConfig(output_dir="dpo", beta=0.1, num_train_epochs=1)
trainer = DPOTrainer(model=model, ref_model=None, args=args,
                     train_dataset=pares,      # prompt, chosen, rejected
                     processing_class=tokenizer, peft_config=lora_cfg)
trainer.train()
```

Con adapters LoRA (clase 149), la referencia puede obtenerse desactivando el adapter, sin una segunda copia del modelo.

### 7. Diagnóstico, cuándo usarlo y puente

| Señal | Qué revisar |
|---|---|
| Respuestas cada vez más largas | Sesgo de longitud en las preferencias. |
| El margen sube pero la calidad baja | Datos ruidosos o demasiado entrenamiento. |
| No cambia el comportamiento | `β` alto, pocas actualizaciones o plantilla de chat mal aplicada. |
| El juez prefiere siempre la primera | Alterná el orden al evaluar. |

Usalo cuando ya tenés un modelo que responde razonablemente y datos de preferencia confiables. No es la herramienta para enseñar hechos nuevos. Evaluá siempre con prompts que no estuvieron en el entrenamiento; la **clase 155** profundiza en evaluación. Antes, la **clase 151** muestra cómo servir un modelo.

### Practicá antes de los ejercicios

1. Si `r(A) = r(B)`, ¿qué probabilidad da Bradley-Terry?
2. Con margen 0, ¿cuánto vale la loss de DPO?
3. ¿Qué le pasa al cambio de la política si subís `β`?
4. ¿Por qué DPO no es inmune a datos con sesgos?

**Respuestas**

1. `σ(0) = 0.5`.
2. `log 2 ≈ 0.693`, para cualquier `β`.
3. En el óptimo cambia menos respecto de la referencia.
4. Aprende lo que las preferencias premian, incluidos sus atajos.

### Ideas para llevarte

- Las preferencias comparan; no dictan la respuesta ideal.
- DPO convierte el alineamiento en una clasificación sobre pares.
- La referencia y `β` frenan que el modelo se aleje demasiado.
- Que baje la loss no demuestra que el modelo sea mejor: evaluá respuestas.

## 📖 Definiciones y características

- **SFT**: training supervisado con `(prompt, response_humana)`.
- **Reward Model**: predicen `r(prompt, response)`.
- **Bradley-Terry**: modelo probabilístico `P(A > B) = σ(r(A) - r(B))`.
- **DPO loss**: `-log σ(β·(log π(chosen)/π_ref(chosen) - log π(rejected)/π_ref(rejected)))`.
- **β (DPO)**: control del KL respecto al ref model. 0.1-0.5 típico.
- **Reference model**: copia frozen del SFT, usada para regularizar.

## 📂 Dataset / recursos

- Anthropic HH-RLHF, UltraFeedback, Argilla DPO datasets.
- Modelo base: SFT propio (clase 149) o Mistral 7B Instruct.
- Librerías: `transformers`, `trl`, `peft`, `bitsandbytes`.

## 🧪 Ejercicios

1. **Dataset de preferencias**: cargar `Anthropic/hh-rlhf`. Inspeccionar `chosen` y `rejected`.
2. **DPO con TRL**: `DPOTrainer(model, ref_model, ...)` con LoRA encima. Train 1 época.
3. **Eval pre/post**: generar respuestas a 20 prompts antes y después; comparar manualmente.
4. **β sensitivity**: probar `β ∈ {0.1, 0.3, 1.0}`. β alto → menos cambio; β bajo → más agresivo.
5. **KTO**: dataset sin pares, con respuestas marcadas como buenas o malas. Aplicar `KTOTrainer`.

## 📝 Homework verificable

DPO sobre un dominio propio:

1. Dataset de 200-500 pares (puede ser sintético con LLM como judge).
2. Base: modelo SFT propio (de la clase 149).
3. DPO con LoRA, β=0.1.
4. Comparar 20 respuestas pre/post; evaluar con LLM-as-judge (e.g., Claude).

**Criterio de aceptación**: ≥ 60 % de los outputs post-DPO son juzgados mejores que pre.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| DPO degrada calidad | β muy bajo o demasiadas épocas. **Fix**: β=0.1-0.5, 1-2 épocas. |
| Reward hacking en RLHF | Modelo aprende a hacer trampas al RM. **Fix**: DPO evita el RM aparte, pero tampoco es inmune a sesgos de las preferencias (p. ej. longitud). |
| `ref_model` consume mucha VRAM | Copia frozen del modelo. **Fix**: usar `ref_model=None` y el adapter LoRA — TRL infere ref desde base. |
| Dataset de pairs muy ruidoso | Annotators inconsistentes. **Fix**: filtering, quality control. |
| Resultados malos sin SFT previo | DPO asume modelo razonable. **Fix**: SFT primero, después DPO. |

## ❓ Preguntas frecuentes

**❓ DPO o RLHF clásico?**

DPO por default 2024+ — más simple, casi igual calidad. RLHF si tenés team y reward model bueno (e.g., GPT-4 / Claude para producción).

**❓ ¿IPO, KTO, ORPO cuál?**

DPO sigue siendo default. IPO si DPO inestable. KTO si tenés etiquetas bueno/malo sin pares. ORPO combina SFT+pref → más eficiente, en alza.

**❓ ¿Dataset de cuántos pairs?**

10k-50k para alineamiento serio. 500-2000 para experimentos.

**❓ Evaluación cómo?**

LLM-as-judge (GPT-4/Claude evalúa pares), MT-Bench, AlpacaEval. Human eval para gold standard.

**❓ ¿DPO en LLMs > 70B?**

Sí, con FSDP / DeepSpeed. Trabajo "expensive" pero factible.

## 🔗 Referencias

- Ouyang et al. (2022), *Training language models to follow instructions with human feedback (InstructGPT)*, NeurIPS.
- Rafailov et al. (2023), *Direct Preference Optimization*, NeurIPS.
- Ethayarajh et al. (2024), *KTO*, NeurIPS.
- Hong et al. (2024), *ORPO*.
- [TRL docs](https://huggingface.co/docs/trl).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-150-dpo-rlhf-alineamiento-de-llms-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-150-dpo-rlhf-alineamiento-de-llms-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 151 — vLLM y TGI: serving de LLMs en producción](../151-vllm-tgi-serving-llm-produccion/README.md)
