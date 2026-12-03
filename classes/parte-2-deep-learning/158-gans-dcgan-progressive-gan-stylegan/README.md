# Clase 158 — GANs: DCGAN, Progressive GAN, StyleGAN

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 17** § *Generative Adversarial Networks* + Goodfellow (2014). ⏱️ Duración estimada: **80 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Construir un **GAN** (Generative Adversarial Network, Goodfellow 2014) — dos redes en juego adversarial: **Generador** crea muestras desde noise; **Discriminador** distingue real de falso. El equilibrio Nash de este juego = generador que genera muestras indistinguibles de la distribución real. Conocer las variantes principales: **DCGAN**, **Progressive GAN**, **StyleGAN** (caras hiperrealistas).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Implementar un DCGAN sencillo con Generator + Discriminator convolucionales sobre MNIST/Fashion.
- Escribir custom training loop alternando G y D updates.
- Diagnosticar 3 problemas clásicos: **mode collapse** (G produce 1 sola cosa), **vanishing G gradient** (D demasiado bueno), **training inestable**.
- Aplicar **label smoothing** (real labels = 0.9 en lugar de 1.0), **noise** en D inputs, y **WGAN-GP** (Wasserstein) para mejor estabilidad.
- Reconocer que GANs perdieron terreno frente a Diffusion (clase 159) en 2022+, pero **StyleGAN** sigue siendo competitivo para caras.

## 🗺️ Temas

- Loss original (min-max): `min_G max_D E[log D(x)] + E[log(1 - D(G(z)))]`.
- DCGAN: arquitecturas convolucionales (Radford et al. 2015).
- Modos de fallo: mode collapse, D demasiado fuerte/débil.
- WGAN, WGAN-GP, spectral norm.
- Progressive GAN: empezar con 4×4, ir subiendo resolución.
- StyleGAN: AdaIN, style mixing, latent W intermedio.
- Métricas: **FID** (Fréchet Inception Distance), IS.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Generador `G` | Convierte ruido `z` en una muestra. |
| Discriminador `D` | Estima la probabilidad de que una muestra sea real. |
| Entrenamiento alternado | Un paso de `D`, un paso de `G`. |
| Pérdida no saturante | `G` minimiza `−log D(G(z))`. |
| Mode collapse | `G` produce poca variedad. |
| FID | Distancia entre estadísticas de imágenes reales y generadas. |

**Recorrido de la lección:** el problema → la intuición → las pérdidas a mano → una GAN en una dimensión → modos de fallo → arquitecturas → práctica.

### 1. El problema

Comparar píxel por píxel empuja a promediar: si hay varias respuestas posibles, el promedio es borroso. Necesitamos una medida de "se ve real" que no esté escrita a mano.

### 2. La intuición

Un falsificador hace billetes y un perito intenta detectarlos. Cada vez que el perito aprende una pista, el falsificador la corrige. El falsificador nunca copia un billete concreto: solo recibe la señal de qué lo delató (el gradiente de `D`).

![Flujo de la GAN: ruido, generador, discriminador y datos reales](img/juego-gan.svg)

### 3. Las pérdidas a mano

Supongamos `D(real) = 0.9` y `D(falso) = 0.2`.

- Discriminador: `−(log 0.9 + log 0.8) = 0.105 + 0.223 = 0.329` (redondeando al final). Está haciendo bien su trabajo.
- Generador (no saturante): `−log 0.2 = 1.609`. Tiene mucho para mejorar.
- Si `D` no sabe y responde 0.5 a todo, su pérdida es `2·log 2 = 1.386`.

```python
import numpy as np

def sigmoide(a):
    return 1 / (1 + np.exp(-a))

d_real, d_falso = 0.9, 0.2              # probabilidad de "real" que asigna D
loss_d = -(np.log(d_real) + np.log(1 - d_falso))
print("loss D:", loss_d.round(3))
print("loss G (no saturante):", (-np.log(d_falso)).round(3))
print("D adivinando 0.5:", (-2 * np.log(0.5)).round(3))
```

El juego original es `min_G max_D E[log D(x)] + E[log(1 − D(G(z)))]`. En la práctica `G` no minimiza `log(1 − D(G(z)))`, porque cuando `D` rechaza con seguridad esa expresión casi no da gradiente.

```python
# gradiente respecto del logit del falso, cuando D lo rechaza con seguridad
for p in (0.5, 0.1, 0.001):
    saturante = -p              # d/da de log(1 - sigmoide(a))
    no_saturante = -(1 - p)     # d/da de -log(sigmoide(a))
    print(p, abs(saturante), round(abs(no_saturante), 3))
```

Si `D(falso) = 0.001`, el gradiente respecto del logit es 0.001 en la versión original y 0.999 en la no saturante.

![Magnitud del gradiente del generador según la probabilidad que el discriminador da al falso](img/gradiente-g.svg)

### 4. Una GAN completa en una dimensión

Los datos reales siguen `N(4, 1)`. El generador solo aprende un desplazamiento (`G(z) = μ_g + z`) y el discriminador es una regresión logística. Es chico, pero tiene la dinámica completa.

```python
rng = np.random.default_rng(0)
mu_g = 0.0                   # G(z) = mu_g + z ; los reales son N(4, 1)
a, b = 0.0, 0.0              # D(x) = sigmoide(a·x + b)

for paso in range(1, 3001):
    real = rng.normal(4, 1, 64)
    falso = mu_g + rng.standard_normal(64)
    # paso de D: subir D(real) y bajar D(falso)
    p_r, p_f = sigmoide(a * real + b), sigmoide(a * falso + b)
    a -= 0.05 * (np.mean((p_r - 1) * real) + np.mean(p_f * falso))
    b -= 0.05 * (np.mean(p_r - 1) + np.mean(p_f))
    # paso de G: loss no saturante, con D fijo
    falso = mu_g + rng.standard_normal(64)
    p_f = sigmoide(a * falso + b)
    mu_g -= 0.05 * np.mean((p_f - 1) * a)
    if paso in (1, 100, 300, 1000, 3000):
        print(paso, round(float(mu_g), 2), round(float(a), 2))
```

| Paso | `μ_g` (objetivo 4) | Pendiente `a` de D |
|---|---|---|
| 1 | 0.0 | 0.10 |
| 100 | 1.71 | 0.64 |
| 300 | 4.51 | 0.35 |
| 1000 | 3.43 | −0.07 |
| 3000 | 4.03 | −0.01 |

El generador **se pasa**, vuelve y termina cerca de 4. La pendiente de `D` queda cerca de cero: ya casi no puede separar por la posición. La pérdida no baja como en una regresión; cada red cambia el problema de la otra.

Este `D` solo puede comparar posiciones. Si los falsos tuvieran otra varianza, no lo notaría: un discriminador débil permite generadores equivocados.

### 5. Modos de fallo

Con datos de tres grupos (en −4, 0 y 4), un generador que solo produce el grupo de 4 puede lograr muestras muy convincentes y aun así fallar. Lo simulamos.

```python
def cobertura(muestras, centros=(-4, 0, 4), radio=1.0):
    return [round(float(np.mean(np.abs(muestras - c) < radio)), 2) for c in centros]

reales = rng.choice([-4, 0, 4], 3000) + rng.normal(0, 0.3, 3000)
colapsado = rng.normal(4, 0.3, 3000)    # solo aprendió un modo
print("reales:   ", cobertura(reales))
print("colapsado:", cobertura(colapsado))
```

Los reales cubren los tres grupos (0.32, 0.35, 0.33); el colapsado pone todo en uno. Mirar una sola muestra bonita no detecta esto: generá muchas y mirá la variedad.

| Señal | Posible causa | Qué probar |
|---|---|---|
| Muestras casi idénticas | Mode collapse | WGAN-GP, ajustar el ritmo de `D` y `G`. |
| `D` acierta siempre y `G` no avanza | `D` domina | Pérdida no saturante, bajar `lr` de `D`, regularizarlo. |
| Oscilaciones fuertes | Pasos grandes | `Adam(2e-4, beta_1=0.5)` como punto de partida. |

**WGAN** cambia el discriminador por un *crítico* sin sigmoide y aproxima la distancia de Wasserstein; **WGAN-GP** agrega una penalización a la norma del gradiente del crítico (ahí se evita batch normalization en el crítico).

### 6. Arquitecturas y entrenamiento en código

| Modelo | Idea principal |
|---|---|
| DCGAN | Convoluciones en `G` y `D`, con reglas de diseño que estabilizan. |
| Progressive GAN | Empieza en 4×4 y agrega capas para subir la resolución. |
| StyleGAN | Mapea `z` a `w` y controla estilos por capa (AdaIN en la primera versión; StyleGAN2 lo reemplaza por modulación de pesos). |

Un paso de entrenamiento en TensorFlow (no está instalado; no se ejecutó):

```text
with tf.GradientTape() as tape_d:
    falso = G(z, training=True)
    d_real, d_falso = D(real, training=True), D(falso, training=True)
    loss_d = bce(tf.ones_like(d_real), d_real) + bce(tf.zeros_like(d_falso), d_falso)
grads_d = tape_d.gradient(loss_d, D.trainable_variables)
opt_d.apply_gradients(zip(grads_d, D.trainable_variables))

with tf.GradientTape() as tape_g:
    d_falso = D(G(z, training=True), training=True)
    loss_g = bce(tf.ones_like(d_falso), d_falso)
grads_g = tape_g.gradient(loss_g, G.trainable_variables)
opt_g.apply_gradients(zip(grads_g, G.trainable_variables))
```

Para evaluar, **FID** compara medias y covarianzas de features de reales y generadas (menor es mejor). Solo es comparable con el mismo extractor, preprocesamiento y número de muestras.

### 7. Cuándo usarlas y qué sigue

**A favor:** generan en una sola pasada, útil si la latencia importa. **En contra:** entrenamiento delicado y riesgo de poca diversidad. La **clase 159** presenta difusión, que cambia el juego de dos redes por una tarea de regresión sobre el ruido.

### Practicá antes de los ejercicios

1. Si `D` responde 0.5 a todo, ¿cuál es su pérdida?
2. ¿Qué red actualiza sus pesos en el paso del generador?
3. ¿Muestras muy realistas descartan el mode collapse?
4. ¿Por qué `G` usa `−log D(G(z))`?

**Respuestas**

1. `2·log 2 ≈ 1.386`.
2. Solo `G`; los gradientes atraviesan `D` sin actualizarlo.
3. No: pueden ser realistas y todas parecidas.
4. Porque da gradiente grande justamente cuando `D` rechaza los falsos.

### Ideas para llevarte

- La pérdida la aprende otra red, y cambia mientras entrenás.
- Las curvas de pérdida no bastan: mirá muestras y diversidad.
- La versión no saturante evita quedarse sin gradiente.
- FID solo compara bajo el mismo protocolo.

## 📖 Definiciones y características

- **Generator**: red que toma `z ~ N(0,I)` → genera muestra.
- **Discriminator**: clasificador binario real/fake.
- **Mode collapse**: G genera diversidad reducida (1 o pocos modos).
- **Vanishing gradient (G)**: cuando D distingue perfectamente, su gradiente sobre G se desvanece.
- **WGAN-GP**: cambia la loss a Wasserstein-1 + gradient penalty. Estabilidad superior.
- **FID**: distancia entre features de InceptionV3 de reales vs falsas; menor = mejor.
- **StyleGAN**: latent `z` se mapea a `w` y se inyecta vía AdaIN en cada capa del generador.

## 📂 Dataset / recursos

- MNIST / Fashion-MNIST como playground.
- Celeb-A para caras (más serio).
- Librerías: `tensorflow`, `keras`.

## 🧪 Ejercicios

1. **DCGAN básico**: G y D convolucionales. Custom training loop con dos `tf.function` (`train_d`, `train_g`).
2. **Diagnóstico**: graficar `D_loss` y `G_loss` por step. Si `D_loss → 0`, G está perdiendo.
3. **Mode collapse**: tras N épocas, generar 64 samples. Si todos son la misma cosa → collapse.
4. **WGAN-GP**: implementar gradient penalty en la D loss. Comparar estabilidad vs DCGAN.
5. **FID**: implementar (o usar el módulo `eval` de `tensorflow_gan`) y reportar FID del modelo.

## 📝 Homework verificable

DCGAN en Fashion-MNIST:

1. Generator: `Dense(7*7*128) → reshape → Conv2DTranspose × 3` hasta 28×28.
2. Discriminator: `Conv2D × 3 → Dense(1)`.
3. Entrenar 50 épocas; generar grid 8×8.
4. Reportar `D_loss` y `G_loss` finales; visual del grid.

**Criterio de aceptación**: las muestras generadas son reconocibles como prendas (aunque imperfectas); el training es razonablemente estable (sin colapsar a un solo modo).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Mode collapse | D muy fuerte, G no puede engañar. **Fix**: WGAN-GP, batch normalization en G, bajar `lr_D`. |
| Training inestable, oscilaciones | LR alto en ambos. **Fix**: `Adam(2e-4, beta_1=0.5)` clásico DCGAN. |
| `D_loss = 0` | D resolvió. **Fix**: hacer D más débil o agregar noise/dropout a inputs de D. |
| Outputs muy borrosos | Underfit de G. **Fix**: G más expresivo, más épocas. |
| Outputs de baja resolución bien, alta resolución pésimo | Sin Progressive Growing. **Fix**: usar StyleGAN o difusión. |

## ❓ Preguntas frecuentes

**❓ ¿GAN sigue relevante en 2026?**

StyleGAN3 sigue siendo competitivo para caras y generación en general "rápida" (1 forward pass). Difusión gana en calidad para texto-to-image complejo.

**❓ ¿FID o IS?**

FID es mejor (más robusta a artifacts). IS tiene limitaciones conocidas (no compara contra las imágenes reales).

**❓ ¿Conditional GAN?**

cGAN (Mirza & Osindero 2014): condicionar en label o texto. Permite control sobre qué generar.

**❓ ¿GAN inversion?**

Encontrar `z` tal que `G(z) ≈ imagen_dada`. Útil para edición. Difícil; StyleGAN tiene buenas implementaciones.

**❓ ¿Por qué Diffusion ganó?**

Más estable de entrenar (sin min-max), mejor calidad de outputs, controllable con text. Una razón: entrena contra una cota variacional de `log p(x)` (en la práctica, una regresión del ruido), mientras la GAN depende de un juego entre dos redes.

## 🔗 Referencias

- Géron, **cap. 17** — *Generative Adversarial Networks*.
- Goodfellow et al. (2014), *Generative Adversarial Networks*, NeurIPS.
- Radford et al. (2015), *DCGAN*, ICLR.
- Karras et al. (2018), *Progressive Growing of GANs*, ICLR.
- Karras et al. (2019, 2020, 2021), *StyleGAN1/2/3*, NeurIPS/CVPR.
- Gulrajani et al. (2017), *WGAN-GP*, NeurIPS.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-158-gans-dcgan-progressive-gan-stylegan-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-158-gans-dcgan-progressive-gan-stylegan-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 159 — Modelos de difusión (+ Stable Diffusion XL, ControlNet, LCM)](../159-modelos-de-difusion-ddpm-score-based/README.md)
