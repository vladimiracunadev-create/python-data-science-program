# Clase 160 — Stable Diffusion XL + ControlNet en profundidad

> Parte: **2 — Deep Learning** · Fuente: Rombach et al. (2022) SD + Podell et al. (2023) SDXL + Zhang et al. (2023) ControlNet. ⏱️ Duración estimada: **90 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Dominar **Stable Diffusion XL** (Stability AI 2023) en producción: pipeline completo (text encoder dual, U-Net, VAE), **schedulers modernos** (DPM-Solver++, Euler ancestral, UniPC), **CFG (Classifier-Free Guidance)**, **prompt weighting**. Combinar con **ControlNet** para condicionamiento espacial (Canny, depth, pose, segmentation, lineart). Conocer **Flux** (Black Forest Labs 2024) como alternativa posterior de pesos abiertos.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Cargar SDXL: `StableDiffusionXLPipeline.from_pretrained('stabilityai/stable-diffusion-xl-base-1.0')`.
- Aplicar **refiner** opcional para detalle final.
- Usar **schedulers** distintos y entender trade-off speed/quality.
- Agregar **ControlNet** (canny, depth, openpose) sobre SDXL.
- Aplicar **LoRA** para estilo custom (`pipe.load_lora_weights('path')`).
- Reconocer **Flux** y **SD3** como sucesores.

## 🗺️ Temas

- Pipeline SDXL: text_encoder_1 (CLIP-L), text_encoder_2 (CLIP-G), U-Net 2.6B params, VAE.
- Schedulers: DDIM (50 steps), DPM-Solver++ (20 steps), Euler ancestral (creative), UniPC (10-20 steps).
- CFG: `guidance_scale=7.5` default; > 12 over-fitting al prompt.
- Negative prompts.
- Refiner (paso opcional adicional).
- ControlNet variantes: Canny, Depth, OpenPose, Scribble, Lineart, MLSD, Tile.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| VAE | Comprime la imagen a un latente y la reconstruye. |
| U-Net | Predice el ruido del latente en cada paso. |
| Text encoder | Convierte el prompt en vectores. |
| `guidance_scale` | Cuánto se exagera el efecto del prompt. |
| ControlNet | Rama que agrega una guía espacial. |
| LoRA | Ajuste de bajo rango que se suma a los pesos. |

**Recorrido de la lección:** el problema → la intuición → tamaños del pipeline → CFG → ControlNet → LoRA → ejecutar y diagnosticar.

### 1. El problema

Hacer difusión (clase 159) sobre píxeles de alta resolución es caro, y generar desde ruido no permite decir **qué** querés ni **dónde** va cada cosa.

### 2. La intuición

Es un taller con especialistas: un traductor convierte tu pedido en vectores (text encoders), un dibujante trabaja sobre un boceto comprimido (U-Net en el latente) y un impresor lo pasa a tamaño real (decoder del VAE). ControlNet es el papel de calco que fija los contornos; LoRA, un ajuste de estilo del dibujante.

![Pipeline de SDXL: prompt, encoders de texto, U-Net en el latente y decoder del VAE](img/pipeline-sdxl.svg)

### 3. Los tamaños, a mano

Una imagen RGB de 1024×1024 tiene `1024·1024·3 = 3.145.728` números. Su latente es de 128×128×4 = `65.536`: **48 veces menos**. Cada paso de la U-Net trabaja sobre eso.

El texto pasa por dos encoders (CLIP-L de 768 dimensiones y OpenCLIP bigG de 1280). Sus salidas se concatenan por token: 2048 dimensiones.

```python
import numpy as np

pixeles = 1024 * 1024 * 3
latente = (1024 // 8) * (1024 // 8) * 4
print(pixeles, latente, pixeles / latente)

tokens, clip_l, clip_g = 77, 768, 1280
contexto = np.concatenate([np.zeros((tokens, clip_l)), np.zeros((tokens, clip_g))], axis=1)
print(contexto.shape)
```

El ejemplo usa ceros: solo comprueba formas. El pipeline real además usa un vector agregado del segundo encoder y datos de tamaño y recorte de la imagen.

### 4. CFG: exagerar la diferencia

En cada paso se predice el ruido dos veces, sin condición y con prompt, y se extrapola: `uncond + escala·(cond − uncond)`.

Con `uncond = 0.2`, `cond = 0.5` y escala 7.5: `0.2 + 7.5·0.3 = 2.45`.

```python
sin_texto = np.array([0.20, -0.10])     # predicción de ruido sin prompt
con_texto = np.array([0.50, 0.10])      # predicción con prompt

def cfg(escala, base=sin_texto, cond=con_texto):
    return base + escala * (cond - base)

for escala in (0, 1, 7.5, 15):
    r = cfg(escala)
    print(escala, r.round(2), "norma", np.linalg.norm(r).round(2))
```

| Escala | Resultado | Qué significa |
|---|---|---|
| 0 | La predicción sin texto | Ignora el prompt. |
| 1 | La condicional | Sin extrapolar. |
| 7.5 | Norma 2.82 | Empuja fuerte hacia el prompt. |
| 15 | Norma 5.52 | En un modelo real, puede saturar y deformar. |

![Vectores de predicción para distintas escalas de CFG](img/cfg.svg)

El **negative prompt** ocupa el lugar de la predicción sin condición: la extrapolación se aleja de él. El rango útil de la escala depende del modelo; los modelos destilados suelen pedir valores muy bajos.

### 5. ControlNet: sumar sin romper

ControlNet **congela** el modelo base, entrena una copia de sus bloques de codificación y conecta sus salidas mediante convoluciones inicializadas en cero ("zero convolutions"). Así, antes de entrenar, no cambia nada.

```python
rng = np.random.default_rng(0)
h = rng.normal(size=(4, 8))             # activaciones del U-Net congelado
control = rng.normal(size=(4, 8))       # salida de la rama de control
W_cero = np.zeros((8, 8))               # "zero convolution" al iniciar

def con_control(escala):
    return h + escala * (control @ W_cero)

print("al iniciar, ¿igual al modelo base?", np.array_equal(con_control(1.0), h))
W_cero = 0.1 * np.eye(8)                # después de entrenar ya no es cero
for escala in (0.0, 0.5, 1.0):
    print(escala, np.abs(con_control(escala) - h).mean().round(4))
```

Al iniciar, la salida es idéntica a la base. Con pesos ya no nulos, `controlnet_conditioning_scale` dosifica la corrección: la diferencia media crece en proporción (0.0, 0.0423, 0.0846). Es un modelo de juguete con matrices, no la red real.

![ControlNet: rama entrenable que se suma a la U-Net congelada mediante convoluciones en cero](img/controlnet.svg)

La imagen de control debe ser del tipo con el que se entrenó: bordes Canny para un ControlNet Canny, mapa de profundidad para uno de profundidad.

### 6. LoRA y el pipeline en código

En vez de reentrenar una matriz de `d×d`, LoRA (clase 149) aprende dos matrices de rango `r` (`d×r` y `r×d`) y suma su producto.

```python
d, r = 1280, 8                          # capa d×d, LoRA de rango r
print("completa:", d * d, "LoRA:", 2 * d * r, "razón:", d * d / (2 * d * r))
```

Para una capa de 1280 con rango 8 son 20.480 parámetros en lugar de 1.638.400: 80 veces menos.

Requiere `diffusers`, `torch`, GPU y descargar pesos; no se ejecutó:

```text
controlnet = ControlNetModel.from_pretrained(
    "diffusers/controlnet-canny-sdxl-1.0", torch_dtype=torch.float16)
pipe = StableDiffusionXLControlNetPipeline.from_pretrained(
    "stabilityai/stable-diffusion-xl-base-1.0",
    controlnet=controlnet, torch_dtype=torch.float16)
pipe.load_lora_weights("ruta/al/lora")
pipe.enable_model_cpu_offload()
image = pipe(
    prompt="a modern house, golden hour",
    negative_prompt="blurry, low quality",
    image=imagen_canny,
    controlnet_conditioning_scale=0.7,
    guidance_scale=7.0,
    num_inference_steps=30,
    generator=torch.Generator().manual_seed(42),
).images[0]
```

Para comparar schedulers o escalas, fijá la semilla y cambiá **una** cosa por vez. Antes de usar un checkpoint o un LoRA, leé su licencia: varían entre modelos y entre versiones.

### 7. Diagnóstico y puente

| Señal | Qué revisar |
|---|---|
| Ignora la estructura | Imagen de control equivocada o escala baja. |
| Colores quemados | `guidance_scale` alta. |
| El estilo LoRA no aparece | LoRA de otra familia base, escala o palabra de activación. |
| Memoria insuficiente | Precisión de 16 bits, descarga a CPU, VAE por mosaicos. |

**Cuándo usar ControlNet:** cuando importa la composición. **Cuándo no:** si el texto alcanza, porque agrega memoria y tiempo. La **clase 161** abre otro bloque: aprendizaje por refuerzo.

### Practicá antes de los ejercicios

1. ¿Cuál es el latente de una imagen de 768×768 con la misma reducción?
2. Con `uncond = 1`, `cond = 2` y escala 5, ¿cuánto da CFG?
3. ¿Por qué las zero convolutions protegen al inicio del entrenamiento?
4. Querés comparar dos schedulers. ¿Qué dejás fijo?

**Respuestas**

1. `96×96×4`.
2. `1 + 5·(2 − 1) = 6`.
3. Porque la rama nueva suma cero y el modelo se comporta como la base.
4. Semilla, prompt, resolución y escala; para una comparación justa, además el número de pasos o el presupuesto de tiempo.

### Ideas para llevarte

- La difusión trabaja en un latente mucho más chico que la imagen.
- CFG extrapola; más escala no es siempre mejor.
- ControlNet decide la estructura y LoRA ajusta el estilo.
- Reproducibilidad: semilla, versiones y parámetros anotados.

## 📖 Definiciones y características

- **SDXL**: 2.6B params U-Net, latent space 128×128×4 desde imagen 1024×1024.
- **Dual text encoder**: CLIP-L (768d) + CLIP-G (1280d) concatenados.
- **CFG**: `output = uncond + scale · (cond - uncond)`.
- **Negative prompt**: lo que NO querés (ugly, blurry, low quality).
- **ControlNet**: copia entrenable de parte de la red, conectada al modelo base congelado, que inyecta condicionamiento espacial.
- **LoRA**: rank-low adapter, ~50-200 MB, para estilos.
- **Flux 1**: familia posterior (2024, Black Forest Labs) con pesos abiertos; la licencia cambia según la variante.

## 📂 Dataset / recursos

- HuggingFace: `stabilityai/stable-diffusion-xl-base-1.0`, ControlNets en `diffusers/controlnet-*-sdxl-1.0`.
- Librerías: `diffusers`, `transformers`, `accelerate`, `controlnet_aux`.

## 🧪 Ejercicios

1. **SDXL básico**: prompt → imagen 1024². Comparar schedulers (DPM-Solver++, Euler a, UniPC).
2. **CFG sweep**: `guidance_scale ∈ {3, 7.5, 12, 18}`. Ver trade-off creativity/fidelity.
3. **Negative prompt**: agregar "blurry, watermark, low quality" y comparar.
4. **ControlNet Canny**: extraer Canny de una foto, generar variante manteniendo estructura.
5. **LoRA estilo**: cargar un LoRA de estilo (CivitAI), aplicar. Variar `cross_attention_kwargs={'scale': 0.8}`.

## 📝 Homework verificable

Pipeline visual: SDXL + ControlNet Canny + LoRA estilo:

1. Foto base → Canny.
2. SDXL + ControlNet, prompt + LoRA estilo.
3. Generar 4 variantes; comparar.
4. Reportar tiempo y memoria.

**Criterio de aceptación**: estructura preservada por Canny; estilo del LoRA visible; outputs de buena calidad.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| OOM en GPU 8 GB | Modelo grande. **Fix**: `pipe.enable_attention_slicing(); pipe.enable_vae_tiling(); fp16`. |
| Outputs raros, deformados | CFG demasiado alto. **Fix**: `guidance_scale=5-8`. |
| ControlNet no obedece estructura | `controlnet_conditioning_scale` muy bajo. **Fix**: 0.7-1.0. |
| Manos deformadas | Bug clásico de difusión. **Fix**: LoRA específica para manos, o usar inpainting. |
| LoRA no se siente | Scale muy bajo. **Fix**: `cross_attention_kwargs={'scale': 1.0}`. |

## ❓ Preguntas frecuentes

**❓ SDXL o Flux?**

Flux (2024) mejor calidad y prompt following. SDXL más maduro, más LoRAs/ControlNets disponibles. Ambos viables.

**❓ SD3 dónde está?**

Stability AI publicó SD3 y luego SD3.5, con licencias propias que conviene leer antes de usar en un producto.

**❓ Refiner vale la pena?**

A veces. Toma más tiempo. Probar con vs sin para tu caso.

**❓ Cómo entreno LoRA para SDXL?**

`diffusers` examples + dataset de 10-30 imágenes + script de training. 1-2 horas GPU.

**❓ Inpainting?**

`StableDiffusionXLInpaintPipeline`. Modificar regiones específicas con máscara.

## 🔗 Referencias

- Podell et al. (2023), *SDXL*.
- Zhang et al. (2023), *ControlNet*, ICCV.
- [diffusers docs](https://huggingface.co/docs/diffusers).
- [Flux (Black Forest Labs)](https://blackforestlabs.ai/).
- [CivitAI](https://civitai.com/) — comunidad LoRA/checkpoints.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-160-stable-diffusion-xl-controlnet-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-160-stable-diffusion-xl-controlnet-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 161 — RL: aprendizaje por recompensa, Gymnasium (Farama)](../161-rl-aprendizaje-por-recompensa-openai-gymnasium/README.md)
