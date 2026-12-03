# Clase 159 — Modelos de difusión (+ Stable Diffusion XL, ControlNet, LCM)

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 17** § *Diffusion Models* + Ho et al. (2020) DDPM + papers SDXL, ControlNet, LCM. ⏱️ Duración estimada: **105 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Entender **modelos de difusión** — la familia que destronó a GANs en 2022 (DALL-E 2, Stable Diffusion, Midjourney). Idea: **forward process** agrega ruido gaussiano gradualmente; **reverse process** (aprendido) lo elimina paso a paso. Conocer **DDPM** clásico, **latent diffusion** (Stable Diffusion), **ControlNet** para condicionamiento espacial, **LCM** (Latent Consistency Models) para inference rápida.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Implementar un **DDPM** sencillo: forward `q(x_t | x_0)`, U-Net que predice el ruido `ε_θ(x_t, t)`.
- Aplicar el sampling DDPM: 1000 steps de denoising desde `x_T ~ N(0,I)`.
- Reconocer **latent diffusion**: aplicar difusión en el espacio comprimido de un VAE (por ejemplo, 8 veces más chico en cada lado) → mucho menos costo por paso.
- Usar **Stable Diffusion XL** con `diffusers` library: prompt → imagen en 3 líneas.
- Aplicar **ControlNet** para condicionar generación en pose, edge, depth, segmentation.
- Acelerar inference con **LCM** o **Turbo** (1-4 steps en lugar de 50).

## 🗺️ Temas

- Forward process: `q(x_t | x_{t-1}) = N(√(1-β_t) x_{t-1}, β_t I)`.
- Closed form: `q(x_t | x_0) = N(√α̅_t · x_0, (1-α̅_t) I)`.
- Loss simple (Ho 2020): `MSE(ε, ε_θ(x_t, t))` — predecir el ruido.
- U-Net architecture (encoder-decoder con skip connections).
- Sampling DDPM vs DDIM vs DPM-Solver: 1000 → 50 → 20 steps.
- **Complemento moderno**: Stable Diffusion XL, ControlNet, LCM/Turbo.

## 📌 Versión profundizada — 2026

El tema moderno que antes vivía como complemento dentro de esta clase ahora tiene su(s) clase(s) propia(s) con patrón completo, ejercicios y homework:

- 👉 [Clase 160 — Stable Diffusion XL + ControlNet en profundidad](../160-stable-diffusion-xl-controlnet/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Proceso forward | Agregar ruido de a poco; no se aprende. |
| Proceso reverse | Quitar ruido de a poco; usa una red. |
| `β_t` | Varianza del ruido agregado en el paso `t`. |
| `α̅_t` | Producto de `(1 − β)` hasta `t`: señal que sobrevive. |
| Sampler | Regla para recorrer los pasos al generar. |
| CFG | Mezcla de predicciones con y sin condición. |

**Recorrido de la lección:** el problema → la intuición → forward → el salto directo → entrenar y muestrear → menos pasos → práctica.

### 1. El problema

Las GANs generan rápido pero son difíciles de entrenar. Queremos un objetivo estable: una regresión común, sin juego entre dos redes.

### 2. La intuición

Destruir una imagen con ruido es fácil. Si una red aprende a deshacer **un poquito** de ese daño, podés partir de ruido puro y aplicarla muchas veces. Es como restaurar un cuadro capa por capa en vez de pintarlo de una vez.

### 3. El forward: cuánta señal queda

Cada paso hace `x_t = √(1−β_t)·x_{t−1} + √β_t·ruido`. Encadenando, se puede saltar directo: `x_t = √α̅_t·x_0 + √(1−α̅_t)·ε`.

```python
import numpy as np

T = 1000
beta = np.linspace(1e-4, 0.02, T)       # schedule lineal de DDPM
alfa_barra = np.cumprod(1 - beta)       # señal que sobrevive hasta t
for t in (1, 100, 500, 1000):
    a = alfa_barra[t - 1]
    print(t, "señal", np.sqrt(a).round(3), "ruido", np.sqrt(1 - a).round(3))
```

Con el schedule lineal (1000 pasos), el peso de la señal es 0.947 en el paso 100, 0.28 en el 500 y 0.006 en el 1000. Al final queda prácticamente ruido puro.

![Peso de la señal y del ruido a lo largo de los 1000 pasos](img/schedule.svg)

### 4. El salto directo a mano

Con `x_0 = 2`, `ε = −0.5` y `α̅ = 0.64`:

- `x_t = 0.8·2 + 0.6·(−0.5) = 1.6 − 0.3 = 1.3`.
- Si conocieras `ε`, recuperarías `x_0 = (1.3 − 0.6·(−0.5)) / 0.8 = 2`.

```python
x0, eps, a = 2.0, -0.5, 0.64
xt = np.sqrt(a) * x0 + np.sqrt(1 - a) * eps     # saltar directo al paso t
x0_estimado = (xt - np.sqrt(1 - a) * eps) / np.sqrt(a)
print(round(float(xt), 3), round(float(x0_estimado), 3))
```

Por eso la red aprende a **predecir el ruido**. La loss simple de DDPM es `MSE(ε, ε_θ(x_t, t))`:

1. Tomar un dato `x_0` y un `t` al azar.
2. Sortear `ε` y construir `x_t` con la fórmula directa.
3. Pedirle a la red `ε` a partir de `(x_t, t)`.

No hay que simular los pasos intermedios para entrenar. La red nunca puede acertar exacto, porque muchas combinaciones de `x_0` y `ε` dan el mismo `x_t`; aprende el promedio condicional.

![Entrenamiento y generación en un modelo de difusión](img/entrenar-generar.svg)

### 5. Generar: el reverse completo

Para datos gaussianos ese promedio condicional tiene fórmula, así que podemos probar el muestreo **sin entrenar una red**. Los datos "reales" son `N(3, 0.5²)`.

```python
rng = np.random.default_rng(0)
media, desvio = 3.0, 0.5                # datos reales: N(3, 0.5²)

def eps_optimo(xt, t):
    """Predictor exacto de ruido para datos gaussianos (lo que la red aproxima)."""
    a = alfa_barra[t]
    var_t = a * desvio ** 2 + 1 - a
    return np.sqrt(1 - a) * (xt - np.sqrt(a) * media) / var_t

x = rng.standard_normal(20_000)         # empezar en ruido puro
for t in range(T - 1, -1, -1):
    eps_hat = eps_optimo(x, t)
    x = (x - beta[t] / np.sqrt(1 - alfa_barra[t]) * eps_hat) / np.sqrt(1 - beta[t])
    if t > 0:
        x += np.sqrt(beta[t]) * rng.standard_normal(x.size)
print("DDPM 1000 pasos:", x.mean().round(2), x.std().round(2))
```

Empezando en `N(0, 1)`, después de 1000 pasos las muestras tienen media 3.0 y desvío 0.5. En imágenes no hay fórmula: el lugar de `eps_optimo` lo ocupa una **U-Net** (o un transformer) que recibe `x_t` y `t`.

El precio es evidente: generar cuesta una pasada de la red por cada paso.

### 6. Menos pasos, latentes y condicionamiento

**DDIM** recorre un subconjunto de los pasos y, en su forma determinista, no agrega ruido nuevo.

```python
def ddim(pasos):
    x = rng.standard_normal(20_000)
    ts = np.linspace(T - 1, 0, pasos).round().astype(int)
    for i, t in enumerate(ts):
        a = alfa_barra[t]
        a_prev = alfa_barra[ts[i + 1]] if i + 1 < len(ts) else 1.0
        e = eps_optimo(x, t)
        x0 = (x - np.sqrt(1 - a) * e) / np.sqrt(a)
        x = np.sqrt(a_prev) * x0 + np.sqrt(1 - a_prev) * e   # sin ruido nuevo
    return float(x.mean().round(2)), float(x.std().round(2))

for pasos in (5, 20, 50, 200):
    print(pasos, ddim(pasos))
```

| Pasos | Media | Desvío (objetivo 0.5) |
|---|---|---|
| 5 | 3.0 | 0.23 |
| 20 | 2.98 | 0.43 |
| 50 | 2.99 | 0.47 |
| 200 | 2.99 | 0.49 |

Con pocos pasos, la dispersión queda corta: se pierde variedad. Samplers como DPM-Solver apuntan a mejorar ese compromiso, y **LCM** destila el modelo para usar muy pocos pasos. Estos números son de un ejemplo de juguete, no una medida de calidad de imagen.

**Latent diffusion:** en lugar de difundir píxeles, se difunde el latente de un autoencoder (clases 156 y 157), por ejemplo 8 veces más chico en cada lado. **CFG** combina la predicción con y sin texto, y **ControlNet** agrega una guía espacial. La clase 160 los desarrolla.

Con `diffusers` (no está instalado y requiere descargar pesos; no se ejecutó):

```text
from diffusers import AutoPipelineForText2Image
pipe = AutoPipelineForText2Image.from_pretrained(
    "stabilityai/stable-diffusion-xl-base-1.0", torch_dtype=torch.float16
).to("cuda")
image = pipe("a photo of a lighthouse", num_inference_steps=30).images[0]
```

### 7. Diagnóstico y puente

| Señal | Qué revisar |
|---|---|
| Las salidas siguen siendo ruido | Schedule distinto entre entrenar y muestrear, o poco entrenamiento. |
| Contraste o colores raros | Datos sin normalizar al rango esperado. |
| Poco detalle con pocos pasos | Sampler y número de pasos. |
| Memoria insuficiente | Resolución, tamaño de lote, precisión de 16 bits. |

**Cuándo usarla:** calidad y condicionamiento flexible. **Cuándo no:** si la latencia solo permite una pasada. En la **clase 160** se arma el pipeline de Stable Diffusion XL con ControlNet.

### Practicá antes de los ejercicios

1. Con `α̅ = 0.25`, ¿qué pesos tienen señal y ruido?
2. ¿Qué predice la red en DDPM?
3. ¿Hay que recorrer 500 pasos para fabricar `x_500` al entrenar?
4. ¿Qué se pierde en el ejemplo al usar 5 pasos de DDIM?

**Respuestas**

1. Señal `√0.25 = 0.5`; ruido `√0.75 ≈ 0.866`.
2. El ruido `ε` que contiene `x_t`.
3. No: la fórmula directa lo construye de una vez.
4. Dispersión: el desvío queda en 0.23 en vez de 0.5.

### Ideas para llevarte

- El forward es fijo; lo aprendido es cómo deshacerlo.
- Entrenar es una regresión sobre el ruido.
- Generar es iterativo, y los pasos cuestan.
- El sampler cambia el resultado sin reentrenar.

## 📖 Definiciones y características

- **Forward (diffusion) process**: `q(x_t | x_{t-1})` agrega ruido. Markov chain.
- **Reverse process**: `p_θ(x_{t-1} | x_t)` aprendido, denoise.
- **Schedule**: `β_t` o `α̅_t` — cuánto ruido en cada step. Linear o cosine.
- **U-Net**: arquitectura encoder-decoder con skip connections, usada como denoiser.
- **DDIM**: sampler deterministic más rápido que DDPM (Song et al. 2021).
- **Classifier-Free Guidance (CFG)**: en inference, mezcla condicional + uncondicional para control.
- **ControlNet**: adapter para control espacial.
- **LCM**: distillation a 1-4 steps.

## 📂 Dataset / recursos

- Fashion-MNIST como playground.
- HF Hub para modelos pre-trained.
- Librerías: `diffusers`, `transformers`, `accelerate`, `controlnet_aux`.

## 🧪 Ejercicios

1. **DDPM en MNIST**: U-Net chico + DDPM scheduler. Entrenar 50 épocas; samplear 64 imágenes.
2. **SDXL inference**: cargar SDXL y generar 4 imágenes desde prompts.
3. **CFG**: variar `guidance_scale ∈ {1, 5, 15}`. Ver cómo afecta fidelidad al prompt vs diversidad.
4. **ControlNet Canny**: tomar una foto, extraer bordes con OpenCV, generar variantes condicionadas con SDXL+ControlNet.
5. **LCM**: comparar SDXL base (30 steps) vs SDXL + LCM-LoRA (4 steps). Tiempo y calidad.

## 📝 Homework verificable

Pipeline de generación SDXL controlado:

1. Imagen base (e.g., una foto de un edificio).
2. Extraer Canny con OpenCV.
3. Generar 3 variantes con SDXL+ControlNet con prompts distintos.
4. Comparar tiempo SDXL vs SDXL+LCM.

**Criterio de aceptación**: las 3 variantes preservan la estructura del edificio según los Canny; LCM es ≥ 5× más rápido con calidad razonable.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| OOM al cargar SDXL en GPU 8 GB | Modelo muy grande. **Fix**: `fp16`, `enable_attention_slicing`, `enable_vae_tiling`. |
| Imagenes borrosas con LCM | Steps insuficientes. **Fix**: subir a 4-8; ajustar `guidance_scale=1.0`. |
| ControlNet no obedece el control | `controlnet_conditioning_scale` muy bajo. **Fix**: subir a 0.8-1.0. |
| Generación con prompts pobres da resultados feos | Prompt engineering es real. **Fix**: estilo "a photo of X, highly detailed, 4k, professional photography". |
| Difusión propia entrenada genera ruido | No converge. **Fix**: verificar la schedule, U-Net, normalización. |

## ❓ Preguntas frecuentes

**❓ ¿GAN o Diffusion en 2026?**

Diffusion gana en calidad y controlabilidad. GAN (StyleGAN3) sigue siendo competitivo para caras (1 forward pass).

**❓ ¿DDPM o DDIM o DPM-Solver?**

Para inference: DPM-Solver / DPM++ (Lu et al. 2022) — alrededor de 20 steps con calidad comparable. Disponibles como schedulers en `diffusers`; el default depende de cada pipeline.

**❓ ¿Cómo fine-tunear SDXL en estilo propio?**

**LoRA** sobre el U-Net con `diffusers` examples. 20-50 imágenes alcanza para un estilo. ~1 hora en GPU consumer.

**❓ ¿Difusión para video?**

Sí. Sora, Veo, Stable Video Diffusion. Más caro computacionalmente.

**❓ ¿Difusión para texto?**

Sí pero menos competitivo que LLMs autoregresivos. Áreas activas de investigación.

## 🔗 Referencias

- Géron, **cap. 17** — *Diffusion Models*.
- Ho, Jain & Abbeel (2020), *Denoising Diffusion Probabilistic Models*, NeurIPS.
- Rombach et al. (2022), *Stable Diffusion*, CVPR.
- Zhang, Rao & Agrawala (2023), *ControlNet*, ICCV.
- Luo et al. (2023), *Latent Consistency Models*.
- [diffusers docs](https://huggingface.co/docs/diffusers).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-159-modelos-de-difusion-ddpm-score-based-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-159-modelos-de-difusion-ddpm-score-based-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 160 — Stable Diffusion XL + ControlNet en profundidad](../160-stable-diffusion-xl-controlnet/README.md)
