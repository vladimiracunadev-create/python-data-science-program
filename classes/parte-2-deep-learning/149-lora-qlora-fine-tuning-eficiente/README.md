# Clase 149 — LoRA / QLoRA: fine-tuning eficiente de LLMs

> Parte: **2 — Deep Learning** · Fuente: Hu et al. (2021) LoRA + Dettmers et al. (2023) QLoRA. ⏱️ Duración estimada: **100 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Hacer fine-tuning de LLMs (Llama 3, Mistral, Qwen 2) **en una GPU consumer** con **LoRA** y **QLoRA**. Cubrir hyperparámetros (r, alpha, dropout, target_modules), inspección de trainable params, merge LoRA con base, y deployment.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Aplicar LoRA con `peft.LoraConfig` y `get_peft_model`.
- Configurar QLoRA con `bitsandbytes` 4-bit + `BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type='nf4')`.
- Elegir rank `r` (típico 8-64), `alpha` (típico 2×r), `target_modules`.
- Mergear el LoRA adapter con el base para deploy: `model.merge_and_unload()`.
- Calcular trainable params vs total: ~0.1-1 % es el ratio típico.

## 🗺️ Temas

- LoRA matemáticamente: `W' = W + (B·A)·alpha/r`.
- QLoRA: NF4 quantization + double quant + paged optimizers.
- target_modules: `['q_proj', 'k_proj', 'v_proj', 'o_proj']` clásico; o `all-linear`.
- Save / load: solo el adapter (de decenas a cientos de MB según `r` y `target_modules`) en lugar del full model.
- Merge + serve vs separated adapter.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Fine-tuning | Seguir entrenando un modelo ya preentrenado con datos de tu tarea. |
| Rango (`r`) | Ancho del "cuello" por el que pasa la corrección. |
| Adapter | Las dos matrices chicas (`A` y `B`) que se entrenan y se guardan. |
| Congelar | Dejar un peso fijo: no recibe actualizaciones. |
| Cuantizar | Guardar cada peso con menos bits, aceptando un error de redondeo. |
| VRAM | Memoria de la GPU. |

**Recorrido de la lección:** el problema → la intuición → LoRA a mano → entrenar un adapter → QLoRA → uso con librerías → diagnóstico → práctica.

### 1. El problema

Ajustar **todos** los pesos de un modelo de 7.000 millones de parámetros exige guardar, además de los pesos, sus gradientes y los estados del optimizador. Solo los pesos en 16 bits ocupan unos 14 GB; con todo lo demás no entra en una GPU de consumo. Y cada variante por tarea sería una copia completa.

### 2. La intuición

Pensá en un manual impreso enorme. En lugar de reimprimirlo para cada equipo, dejás el manual intacto y agregás **notas al margen**. Las notas son pocas y se pueden cambiar por otras.

LoRA hace eso: la matriz original `W` queda congelada y se aprende una corrección `ΔW = (alpha/r)·B·A`, donde `B` tiene forma `salida × r` y `A` tiene forma `r × entrada`.

### 3. Un ejemplo a mano

Con `r = 1`, `alpha = 2`, `B = [1, 0, 2]ᵀ`, `A = [0.5, 1, 0]` y la entrada `x = [1, 1, 1]`:

1. `A·x = 0.5 + 1 + 0 = 1.5` (un solo número, porque `r = 1`).
2. `B·1.5 = [1.5, 0, 3]`.
3. Se multiplica por `alpha/r = 2`: `[3, 0, 6]`.

Esa corrección se **suma** a `W·x`. No hace falta construir `ΔW` completa para calcularla.

El ahorro aparece con tamaños reales. Una capa de `4096 × 4096` tiene 16.777.216 pesos; con `r = 16`, `A` y `B` suman `16 × (4096 + 4096) = 131.072`, un 0.78 % de esa capa.

![Una matriz W congelada más el producto de dos matrices delgadas B y A](img/lora-matrices.svg)

El porcentaje sobre el **modelo entero** depende de las capas que elijas en `target_modules`: las que no reciben adapter suman al total pero no a los entrenables.

### 4. Entrenar un adapter desde cero

El experimento es sintético: la "tarea nueva" difiere del modelo base en una corrección de rango 2. Entrenamos solo `A` y `B`.

```python
import numpy as np

rng = np.random.default_rng(0)
d = 20
W = rng.standard_normal((d, d))                      # pesos base: congelados
delta_real = rng.standard_normal((d, 2)) @ rng.standard_normal((2, d)) / 3
X = rng.standard_normal((500, d))
Y = X @ (W + delta_real).T                           # lo que pide la tarea nueva

def entrenar_lora(r, alpha, pasos=2000, eta=0.02):
    A = rng.standard_normal((r, d)) / np.sqrt(d)     # A arranca con valores chicos
    B = np.zeros((d, r))                             # B en cero: al inicio no cambia nada
    s = alpha / r
    for _ in range(pasos):
        error = X @ (W + s * B @ A).T - Y
        G = error.T @ X / len(X)                     # gradiente respecto de W efectiva
        gB, gA = s * G @ A.T, s * B.T @ G            # solo se actualizan B y A
        B -= eta * gB
        A -= eta * gA
    mse = np.mean((X @ (W + s * B @ A).T - Y) ** 2)
    return mse, A, B

print("sin adapter", round(float(np.mean((X @ W.T - Y) ** 2)), 4))
for r in (1, 2, 4):
    mse, A, B = entrenar_lora(r, alpha=r)
    print("r =", r, "mse =", round(float(mse), 4), "entrenables =", A.size + B.size, "de", W.size)
```

Con `r = 1` queda error porque la corrección necesaria tiene dos direcciones; desde `r = 2` el error prácticamente desaparece. En un caso real no conocés ese número: `r` se elige midiendo en validación.

![Error de la tarea sintética según el rango del adapter](img/rango-error.svg)

Para desplegar podés **fusionar** el adapter: queda una sola matriz y la inferencia deja de tener el paso extra.

```python
mse, A, B = entrenar_lora(2, alpha=2)
W_fusionada = W + (2 / 2) * B @ A
separado = X @ W.T + (X @ A.T) @ B.T
print(np.allclose(X @ W_fusionada.T, separado))      # misma salida
```

### 5. QLoRA: además, comprimir el modelo base

QLoRA guarda los pesos congelados en **4 bits** y entrena los adapters en mayor precisión. Los pesos se descomprimen justo cuando se usan. NF4 ubica sus 16 niveles suponiendo que los pesos se parecen a una distribución normal: más niveles cerca del cero.

La siguiente simulación es una versión **simplificada** de esa idea (no es la tabla real de NF4):

```python
from statistics import NormalDist

pesos = rng.standard_normal(64_000).reshape(-1, 64)          # bloques de 64
escala = np.abs(pesos).max(axis=1, keepdims=True)            # una escala por bloque

uniformes = np.linspace(-1, 1, 16)
cuantiles = np.array([NormalDist().inv_cdf((i + 0.5) / 16) for i in range(16)])
cuantiles /= np.abs(cuantiles).max()

def error_cuantizar(niveles):
    codigo = np.abs((pesos / escala)[..., None] - niveles).argmin(axis=-1)
    return np.mean((niveles[codigo] * escala - pesos) ** 2)

print("uniforme", round(float(error_cuantizar(uniformes)), 5))
print("por cuantiles", round(float(error_cuantizar(cuantiles)), 5))

for bits in (16, 8, 4):
    print(bits, "bits:", 7e9 * bits / 8 / 1e9, "GB solo en pesos de 7B")
```

Los 3.5 GB en 4 bits son solo los pesos: al entrenar se suman escalas, activaciones, gradientes de los adapters y el optimizador.

### 6. Con las librerías

Este bloque requiere GPU, descarga del modelo y las librerías; no se ejecutó.

```text
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
from transformers import AutoModelForCausalLM, BitsAndBytesConfig

bnb = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                         bnb_4bit_use_double_quant=True,
                         bnb_4bit_compute_dtype=torch.bfloat16)
model = AutoModelForCausalLM.from_pretrained(nombre, quantization_config=bnb)
model = prepare_model_for_kbit_training(model)
cfg = LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05, task_type="CAUSAL_LM",
                 target_modules=["q_proj", "k_proj", "v_proj", "o_proj"])
model = get_peft_model(model, cfg)
model.print_trainable_parameters()
```

Los nombres de `target_modules` dependen de la arquitectura. `alpha = 2r` es una elección habitual, no una regla: `alpha = r` también es común.

Si vas a fusionar un adapter entrenado con QLoRA, evaluá el resultado: fusionar sobre una base de 16 bits o de 4 bits no da exactamente el mismo modelo que usaste al entrenar.

### 7. Diagnóstico, cuándo usarlo y puente

| Señal | Qué revisar |
|---|---|
| La loss no baja | Parámetros entrenables, learning rate, formato de los datos. |
| Baja en train y no en validación | Pocos datos, demasiadas épocas o `r` excesivo. |
| Sin memoria | Largo de secuencia, tamaño de lote, 4 bits, gradient checkpointing. |
| Responde con formato raro | La plantilla de chat al entrenar y al inferir debe coincidir. |

Usá LoRA cuando querés cambiar formato, tono o una habilidad y tenés ejemplos. No conviene para datos que cambian seguido (ahí va RAG, clase 152) ni cuando un buen prompt alcanza. En la **clase 150** se entrena con **preferencias** en lugar de respuestas únicas, y LoRA sigue sirviendo para hacerlo barato.

### Practicá antes de los ejercicios

1. ¿Cuántos parámetros tiene un adapter `r = 8` sobre una capa `1000 × 500`?
2. ¿Por qué `B` se inicializa en cero?
3. ¿QLoRA entrena los pesos de 4 bits?
4. ¿Qué cambia al fusionar el adapter?

**Respuestas**

1. `8 × (1000 + 500) = 12.000`.
2. Para que al inicio el modelo se comporte igual que el base.
3. No: quedan congelados; se entrenan los adapters.
4. La corrección queda dentro de `W`; para desactivarla necesitás conservar el original.

### Ideas para llevarte

- LoRA aprende una corrección de rango bajo y deja el base intacto.
- El costo del adapter crece con `r` y con las capas elegidas.
- QLoRA ahorra memoria en el base a cambio de error de redondeo.
- El valor de `r` se decide midiendo, no por receta.

## 📖 Definiciones y características

- **LoRA**: matrices rank-r entrenables agregadas a Linear layers.
- **r (rank)**: 8-16 para tareas chicas; 32-64 para datos grandes/cambios fuertes.
- **alpha**: scaling. Convención: `alpha = 2r`.
- **NF4**: NormalFloat 4-bit, optimizado para weights de redes pre-trained.
- **Double quantization**: cuantizar los scales también; ahorra ~0.4 bits/param.
- **`merge_and_unload()`**: devuelve un modelo "normal" con LoRA aplicado.

## 📂 Dataset / recursos

- HuggingFace dataset de instrucción (Alpaca, Dolly, OpenAssistant).
- Modelo base: Llama 3 8B Instruct, Mistral 7B Instruct, Qwen 2 7B Instruct.
- Librerías: `transformers`, `peft`, `bitsandbytes`, `accelerate`, `trl`.

## 🧪 Ejercicios

1. **LoRA básico**: cargar Mistral 7B Instruct sin quantization; aplicar LoRA r=16. Inspeccionar trainable params (~0.2 % con q/k/v/o; ~0.6 % con todas las capas lineales).
2. **QLoRA**: ahora con `load_in_4bit=True`. Verificar uso VRAM (~6 GB).
3. **Train con TRL**: `SFTTrainer` sobre 500 ejemplos custom. ~30 min en GPU consumer.
4. **Inference con adapter**: cargar base + LoRA y predecir.
5. **Merge**: `model.merge_and_unload()` → save como modelo normal.

## 📝 Homework verificable

Fine-tune Mistral 7B Instruct con QLoRA para un dominio propio:

1. Dataset: 200-500 pares `(instrucción, respuesta)`.
2. QLoRA r=16, target=all-linear, 3 épocas.
3. Inference con el adapter: 10 ejemplos test.
4. Reportar mejora cualitativa vs base.

**Criterio de aceptación**: respuestas más alineadas al dominio que el base; uso de VRAM < 16 GB durante training.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| OOM en Llama 7B + Adam | Sin quantization. **Fix**: QLoRA + `paged_adamw_8bit`. |
| LoRA target_modules='all-linear' lento | Demasiados adapters. **Fix**: solo q/v y luego experimentar. |
| Trainable params 0 | Olvidaste `get_peft_model`. **Fix**: aplicarlo a `model`. |
| Resultados peor que base | LR mal, `target_modules` incompleto, o pocos datos. **Fix**: LR=2e-4, target=all-linear, más data. |
| `merge_and_unload` modifica el base | Por design, en place. **Fix**: si necesitás base intacto, save antes. |

## ❓ Preguntas frecuentes

**❓ rank r óptimo?**

Empieza con 16. Tareas pequeñas: 8. Datos grandes / cambios sustanciales: 32-64.

**❓ ¿LoRA o QLoRA?**

QLoRA si la GPU no aguanta. Sino LoRA, ligeramente mejor calidad final.

**❓ Multi-adapter?**

Sí — entrenar varios adapters (uno por tarea/idioma) y switchear en inference con `model.set_adapter('name')`.

**❓ ¿LoRA en visión / difusión?**

Sí, mismo concepto. `diffusers` tiene LoRA support para SDXL fine-tuning.

**❓ DoRA, AdaLoRA?**

Variantes: DoRA (weight-decomposed) y AdaLoRA (rank adaptativo). Mejoras marginales. LoRA "vanilla" sigue siendo default.

## 🔗 Referencias

- Hu et al. (2021), *LoRA*, ICLR.
- Dettmers et al. (2023), *QLoRA*, NeurIPS.
- [PEFT docs](https://huggingface.co/docs/peft).
- [TRL docs](https://huggingface.co/docs/trl).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-149-lora-qlora-fine-tuning-eficiente-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-149-lora-qlora-fine-tuning-eficiente-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 150 — DPO y RLHF: alineamiento de LLMs](../150-dpo-rlhf-alineamiento-de-llms/README.md)
