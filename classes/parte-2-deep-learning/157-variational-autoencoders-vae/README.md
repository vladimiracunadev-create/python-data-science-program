# Clase 157 — Variational Autoencoders (VAE)

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 17** § *Variational Autoencoders* + Kingma & Welling (2014). ⏱️ Duración estimada: **80 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Construir un **VAE** (Variational Autoencoder, Kingma & Welling 2014) — variante probabilística del AE que aprende una distribución sobre el latent en lugar de un punto: `encoder` outputs `μ, σ` de una gaussiana; **sampling** + **reparametrization trick** para mantener gradientes. Resultado: latent space **continuo y estructurado** → permite generación, interpolación entre samples.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Implementar encoder que devuelve `(μ, log σ²)`; sample con `z = μ + σ · ε` (reparametrization).
- Loss = `reconstruction_loss + β · KL(N(μ,σ²) || N(0,I))`.
- Generar samples nuevos: muestrear `z ~ N(0,I)`, pasar por el decoder.
- Interpolar en el latent space y verificar transiciones suaves.
- Reconocer que VAE produce outputs **borrosos** (consecuencia del MSE/BCE) — motivó GANs (158).

## 🗺️ Temas

- ELBO (Evidence Lower BOund): `log p(x) ≥ E[log p(x|z)] - KL(q(z|x) || p(z))`.
- Reparametrization trick: para back-propagar a través del sample.
- β-VAE: subir β fuerza latent más disentangled.
- Posterior collapse: cuando el decoder ignora `z`.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Latente `z` | Código que resume un ejemplo. |
| Prior `p(z)` | Cómo queremos que se repartan los códigos: `N(0, I)`. |
| `μ`, `log σ²` | Lo que el encoder devuelve: centro y dispersión (en logaritmo). |
| KL | Cuánto se aparta una distribución de otra. |
| Reparametrización | Escribir la muestra como `μ + σ·ε`. |
| ELBO | Cota inferior de la log-verosimilitud que se maximiza. |

**Recorrido de la lección:** el problema → la intuición → KL a mano → reparametrización → gradientes → el efecto de β → práctica.

### 1. El problema

El autoencoder de la clase 156 reconstruye bien, pero sus códigos quedan donde le conviene. Si elegís un punto al azar del espacio latente, puede caer en un hueco que el decoder nunca vio.

### 2. La intuición

En vez de asignar a cada ejemplo un **punto**, el encoder le asigna una **nube**: centro `μ` y ancho `σ`. El decoder tiene que reconstruir desde cualquier punto de la nube, así que puntos cercanos deben significar cosas parecidas. Además, un segundo término tira todas las nubes hacia `N(0, I)` para que no queden aisladas.

![Comparación entre códigos puntuales con huecos y códigos como nubes que se solapan](img/latente.svg)

La loss (que se minimiza) es `reconstrucción + β·KL`; con `β = 1` corresponde al ELBO con signo cambiado. Los dos términos compiten: reconstruir pide nubes chicas y separadas; la KL pide nubes parecidas al prior.

### 3. La KL a mano

Para una gaussiana diagonal contra `N(0, 1)`, cada dimensión aporta `KL = −0.5·(1 + log σ² − μ² − σ²)`. Siempre es mayor o igual que cero.

- Dimensión 1: `μ = 1`, `log σ² = 0` → `−0.5·(1 + 0 − 1 − 1) = 0.5`. Cuesta por estar corrida.
- Dimensión 2: `μ = 0`, `log σ² = −2` → `−0.5·(1 − 2 − 0 − 0.135) = 0.568`. Cuesta por ser muy angosta.
- Si `μ = 0` y `σ = 1`, la KL es 0: la nube **es** el prior y el código no informa nada sobre el ejemplo.

```python
import numpy as np

mu = np.array([1.0, 0.0])
log_var = np.array([0.0, -2.0])

kl = -0.5 * (1 + log_var - mu ** 2 - np.exp(log_var))   # una por dimensión
print("KL por dimensión:", kl.round(3), "total:", kl.sum().round(3))
```

El encoder predice `log σ²` porque puede ser cualquier número real, y `σ = exp(0.5·log σ²)` sale siempre positivo.

### 4. El truco de reparametrización

El decoder recibe una **muestra**. Si se sortea directamente de `N(μ, σ²)`, no está claro cómo derivar respecto de `μ` y `σ`. La solución: sortear `ε ~ N(0, 1)` aparte y calcular `z = μ + σ·ε`. Ahora el azar es una entrada más, y `z` es una operación derivable.

![Camino del encoder a z con el ruido epsilon como entrada externa](img/reparametrizacion.svg)

```python
rng = np.random.default_rng(0)
sigma = np.exp(0.5 * log_var)           # log σ² -> σ
eps = rng.standard_normal((100_000, 2)) # el azar queda fuera de la red
z = mu + sigma * eps                    # reparametrización

print("sigma:", sigma.round(3))
print("media de z:", z.mean(axis=0).round(2))
print("desvío de z:", z.std(axis=0).round(2))
```

Comprobemos que los gradientes salen bien. Como `E[z²] = μ² + σ²`, la derivada respecto de `μ` es `2μ` y respecto de `σ` es `2σ`. Derivando a través de la muestra, `dz/dμ = 1` y `dz/dσ = ε`.

```python
# gradiente de E[z²] respecto de mu y sigma, a través de la muestra
m, s = 1.0, 0.5
e = rng.standard_normal(100_000)
muestra = m + s * e
print("d/dmu:", np.mean(2 * muestra).round(2), "teórico:", 2 * m)
print("d/dsigma:", np.mean(2 * muestra * e).round(2), "teórico:", 2 * s)
```

Los promedios dan 2.0 y 1.0, como la teoría (a dos decimales).

### 5. El tira y afloja de β

Se puede ver en un caso mínimo con solución analítica: datos de una dimensión con varianza cercana a 4, modelo lineal gaussiano con varianza de decoder 1. No se entrena una red; se evalúa el óptimo para cada `β`.

```python
# datos x ~ N(0, 4) y modelo lineal: fórmula del óptimo para cada beta
x = rng.normal(0, 2, 5000)
var_ruido = 1.0
for beta in (0.5, 1, 4, 8):
    var_x = np.mean(x ** 2)
    # óptimo analítico de este caso: cuánta señal conserva el código
    senal = max(0.0, 1 - beta * var_ruido / var_x)
    kl_medio = -0.5 * np.log(1 - senal) if senal < 1 else np.inf
    rec = var_x * (1 - senal)
    print(f"beta={beta}: reconstrucción={rec:.2f}  KL={kl_medio + 0.0:.2f}")
```

| β | Error de reconstrucción | KL (información en el código) |
|---|---|---|
| 0.5 | 0.50 | 1.06 |
| 1 | 1.00 | 0.71 |
| 4 | 4.00 | 0.02 |
| 8 | 4.17 | 0.00 |

Al subir `β`, el código conserva menos información y la reconstrucción empeora. Con `β = 8` la KL es cero: el decoder responde siempre con el promedio. Eso es **posterior collapse**. En redes grandes también puede ocurrir cuando el decoder es tan potente que ignora `z`.

![Reconstrucción y KL según el valor de beta en el ejemplo analítico](img/beta.svg)

Un `β` mayor que 1 (β-VAE) puede favorecer factores latentes más separados, pero no lo garantiza.

### 6. En código de TensorFlow, y cómo generar

Requiere TensorFlow, que no está instalado; no se ejecutó:

```text
z_mean, z_log_var = encoder(x)
eps = tf.random.normal(tf.shape(z_mean))
z = z_mean + tf.exp(0.5 * z_log_var) * eps
x_hat = decoder(z)
rec = tf.reduce_mean(tf.reduce_sum(tf.square(x - x_hat), axis=-1))
kl = -0.5 * tf.reduce_mean(tf.reduce_sum(
    1 + z_log_var - tf.square(z_mean) - tf.exp(z_log_var), axis=-1))
loss = rec + beta * kl
```

El ejemplo supone `x` aplanado. Cuidá las reducciones: si la reconstrucción se **promedia** por píxel y la KL se **suma** por dimensión, el peso relativo de la KL cambia muchísimo.

Para **generar** no hace falta el encoder: `z ~ N(0, I)` y `decoder(z)`. Para **interpolar**, codificás dos ejemplos, mezclás sus `μ` (`(1−α)·μ_A + α·μ_B`) y decodificás cada mezcla.

### 7. Diagnóstico y puente

| Señal | Qué revisar |
|---|---|
| KL cercana a 0 y salidas todas iguales | Colapso: bajá `β` o subilo de a poco (annealing). |
| Reconstruye bien pero genera mal | `β` muy chico: los códigos no siguen el prior. |
| Salidas borrosas | Limitación típica con reconstrucción pixel a pixel. |
| `nan` | `exp(log σ²)` desbordado; revisá escala y learning rate. |

**Cuándo usarlo:** querés un latente ordenado para generar, interpolar o comprimir. **Cuándo no:** si la prioridad es el detalle visual. La **clase 158** presenta las GANs, que reemplazan la comparación pixel a pixel por un juez entrenado.

### Practicá antes de los ejercicios

1. ¿Cuánto vale la KL de una dimensión con `μ = 0` y `σ = 1`?
2. Con `μ = 2`, `σ = 0.5` y `ε = −1`, ¿cuánto es `z`?
3. Para generar muestras nuevas, ¿de dónde sacás `z`?
4. La KL es casi cero en todas las dimensiones. ¿Es una buena noticia?

**Respuestas**

1. Cero.
2. `2 + 0.5·(−1) = 1.5`.
3. Del prior `N(0, I)`, sin usar el encoder.
4. No: el código no está llevando información sobre el ejemplo.

### Ideas para llevarte

- El encoder devuelve una distribución, no un punto.
- `z = μ + σ·ε` saca el azar del camino del gradiente.
- La KL ordena el latente a costa de información.
- Mirá reconstrucción y KL por separado, no solo la loss total.

## 📖 Definiciones y características

- **`q(z|x)`**: encoder, devuelve `μ(x), σ(x)`.
- **`p(z)`**: prior, típicamente `N(0, I)`.
- **`p(x|z)`**: decoder.
- **ELBO**: lower bound de log-likelihood que se maximiza.
- **KL divergence**: `KL(N(μ,σ²) || N(0,I)) = -0.5 · Σ (1 + log σ² - μ² - σ²)`.
- **β-VAE**: scale del término KL, controla trade-off reconstrucción vs estructura latente.

## 📂 Dataset / recursos

- Fashion-MNIST / MNIST / Celeb-A (cara).
- Librerías: `tensorflow`, `keras`.

## 🧪 Ejercicios

1. **VAE básico**: encoder → `(z_mean, z_log_var)` → sample → decoder. Loss combinada. Entrenar en MNIST.
2. **Sampling**: muestrear `z ~ N(0,I)` de tamaño `(100, latent_dim)`. Pasar por decoder. Visualizar las 100 imágenes generadas.
3. **Interpolación**: dos imágenes A y B → `z_A`, `z_B`. Generar 10 imágenes en interpolación lineal entre `z_A` y `z_B`. Visualizar.
4. **β-VAE**: probar β=1, β=5, β=10. Comparar disentanglement vs blurriness.
5. **Posterior collapse**: con `β` alto, el encoder colapsa a `μ=0, σ=1`. Diagnosticar mirando `z_mean.std()` cerca de 0.

## 📝 Homework verificable

VAE sobre Fashion-MNIST:

1. Encoder convolucional, latent_dim=10.
2. Decoder simétrico.
3. Loss: BCE + KL.
4. Entrenar 30 épocas; generar 64 muestras nuevas y visualizar grid.
5. Interpolación entre 2 prendas distintas.

**Criterio de aceptación**: muestras generadas son reconocibles como prendas (aunque borrosas); interpolación es suave.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Posterior collapse: encoder predice `μ=0, σ=1` siempre | KL domina. **Fix**: KL annealing (subir β gradualmente), o cíclico. |
| Outputs borrosos | Consecuencia inherente de VAE + MSE/BCE. **Fix**: usar GAN (158) o difusión (159). |
| KL = 0 → AE puro | β=0 → no es VAE. **Fix**: β > 0. |
| Sampleo con `z ~ N(μ, σ)` en lugar de `N(0,I)` | Eso es reconstrucción + ruido, no generación. **Fix**: sample del prior. |
| Generación muestra solo 1 modo | Posterior collapse parcial. **Fix**: arquitectura más expresiva, más data. |

## ❓ Preguntas frecuentes

**❓ ¿VAE en 2026?**

Como generador end-to-end: superado por difusión. Como **encoder** dentro de Stable Diffusion (latent space comprimido), sí.

**❓ ¿Por qué reparametrization trick?**

Sin él, no se puede back-propagar a través del `sample` (operación estocástica). Con `z = μ + σ·ε`, ε es noise externo independiente, gradientes fluyen por `μ` y `σ`.

**❓ ¿Qué es disentanglement?**

Cada dimensión latente captura un factor independiente (rotación, color, tamaño). β-VAE y FactorVAE lo persiguen explícitamente.

**❓ ¿VAE para texto?**

Sí, VAE de texto histórico. Hoy LLMs autoregresivos lo cubren mejor.

**❓ ¿VQ-VAE?**

VAE con codebook discreto. Base de modelos como Jukebox; DALL-E 1 usó una variante (dVAE) y EnCodec (audio) usa cuantización vectorial residual. Importante.

## 🔗 Referencias

- Géron, **cap. 17** — *Variational Autoencoders*.
- Kingma & Welling (2014), *Auto-Encoding Variational Bayes*, ICLR.
- Higgins et al. (2017), *β-VAE*, ICLR.
- van den Oord et al. (2017), *Neural Discrete Representation Learning (VQ-VAE)*, NeurIPS.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-157-variational-autoencoders-vae-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-157-variational-autoencoders-vae-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 158 — GANs: DCGAN, Progressive GAN, StyleGAN](../158-gans-dcgan-progressive-gan-stylegan/README.md)
