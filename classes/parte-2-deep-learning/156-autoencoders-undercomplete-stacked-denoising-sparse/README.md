# Clase 156 — Autoencoders: undercomplete, stacked, denoising, sparse

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 17** § *Autoencoders, GANs, and Diffusion Models*. ⏱️ Duración estimada: **70 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Entender **autoencoders** — red `Encoder → bottleneck → Decoder` entrenada a **reconstruir** su input. Variantes que cubrimos: undercomplete (`dim_latent < dim_input`, fuerza compresión), stacked (deep), **denoising** (input ruidoso → output limpio), sparse (penaliza activaciones latentes). Saber qué problemas resuelven (compresión, anomaly detection, pretraining) y cuándo VAEs/GANs/Diffusion los superan en generación.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Construir un undercomplete AE con MLP/CNN y entrenarlo con MSE.
- Diferenciar `latent_dim < input_dim` (compresión real) de `latent_dim >> input_dim` con regularización (sparse).
- Implementar **Denoising AE**: input `x + noise`, target `x`.
- Aplicar AE como **anomaly detector**: alta reconstruction error → anomalía.
- Reconocer que autoencoders **no son buenos generadores** (latent space irregular) → motivó VAE (clase 157).

## 🗺️ Temas

- Encoder + Decoder simétricos.
- Bottleneck: latent space.
- Undercomplete: dimensión chica.
- Stacked: varias capas Dense/Conv.
- Denoising: robusto a ruido.
- Sparse: penalizar `||latent||_1` para que pocas neuronas activas.
- AE para anomaly detection.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Encoder | Parte que convierte la entrada en un código. |
| Código o latente | La representación intermedia. |
| Decoder | Parte que reconstruye la entrada desde el código. |
| Cuello de botella | Un código más chico que la entrada. |
| Error de reconstrucción | Cuánto difiere la salida de lo que debía reconstruir. |
| Corrupción | Daño agregado a propósito a la entrada. |

**Recorrido de la lección:** el problema → la intuición → un ejemplo a mano → entrenar en NumPy → detectar anomalías → denoising y variantes → práctica.

### 1. El problema

Tenés muchos datos sin etiquetas y con columnas redundantes. Querés una representación más compacta, o saber qué ejemplos son raros. No hay una respuesta correcta anotada contra la cual entrenar.

### 2. La intuición

Imaginá que tenés que dictar un dibujo por teléfono en pocas palabras y otra persona lo vuelve a dibujar. Si las palabras alcanzan, es porque capturaste lo esencial. El **autoencoder** hace eso: la entrada es también el objetivo, y la restricción del medio lo obliga a resumir.

![Autoencoder con tres entradas, un código de un número y tres salidas](img/estructura-ae.svg)

### 3. Un ejemplo a mano

Datos de tres columnas que en realidad dependen de un solo número `t`: `x = (t, 2t, −t)`. Un encoder que haga `z = (x₁ + 2x₂ − x₃)/6` devuelve exactamente `t`, y el decoder `(z, 2z, −z)` reconstruye todo.

- Para `x = (0.5, 1.0, −0.5)`: `z = (0.5 + 2 + 0.5)/6 = 0.5`, reconstrucción `(0.5, 1.0, −0.5)`, error 0.
- Para `x = (1, −2, 1)`: `z = (1 − 4 − 1)/6 = −0.667`, reconstrucción `(−0.667, −1.333, 0.667)`. No coincide: ese punto no respeta la relación.

Tres números entraron, uno viajó y tres salieron. Lo que se aprende es la **regla** que comparten los datos.

### 4. Entrenarlo desde cero

Ahora la red tiene que encontrar la regla sola. Usamos un autoencoder lineal 3 → 1 → 3, datos con un poco de ruido, MSE y gradient descent (clase 070).

```python
import numpy as np

rng = np.random.default_rng(42)
t = rng.uniform(-1, 1, 500)             # el único factor "real"
X = np.c_[t, 2 * t, -t] + rng.normal(0, 0.1, (500, 3))
X -= X.mean(axis=0)

W_enc = rng.normal(0, 0.1, (3, 1))      # 3 -> 1
W_dec = rng.normal(0, 0.1, (1, 3))      # 1 -> 3
for paso in range(2001):
    Z = X @ W_enc                       # código
    R = Z @ W_dec                       # reconstrucción
    error = R - X                       # el objetivo es la propia entrada
    if paso in (0, 100, 2000):
        print(paso, np.mean(error ** 2).round(4))
    g_dec = Z.T @ error * 2 / X.size
    g_enc = X.T @ (error @ W_dec.T) * 2 / X.size
    W_dec -= 0.1 * g_dec
    W_enc -= 0.1 * g_enc

U, S, Vt = np.linalg.svd(X, full_matrices=False)
pca = (X @ Vt[:1].T) @ Vt[:1]
print("PCA con 1 componente:", np.mean((pca - X) ** 2).round(4))
```

El error pasa de **0.6615** a **0.007**, el mismo valor que PCA con una componente. No es casualidad: un autoencoder lineal con MSE, en su óptimo, reconstruye sobre el mismo subespacio que PCA (clase 092). Sus pesos no tienen por qué ser las componentes principales. Con capas y activaciones no lineales se pueden comprimir además datos que viven sobre superficies curvas.

El 0.007 que queda es en buena parte el ruido que no entra en un solo número.

### 5. Detector de anomalías

Si la red solo vio datos "normales", debería reconstruir mal lo que no se les parece.

```python
def reconstruir(M):
    return (M @ W_enc) @ W_dec

def error_por_fila(M):
    return np.mean((reconstruir(M) - M) ** 2, axis=1)

normales = X[:5]
raros = np.array([[1.0, -2.0, 1.0], [0.8, 0.0, 0.8]])   # rompen la relación
print("normales:", error_por_fila(normales).round(3))
print("raros:   ", error_por_fila(raros).round(3))
umbral = np.quantile(error_por_fila(X), 0.99)
print("umbral (percentil 99):", umbral.round(3))
```

Los cinco puntos normales tienen error menor que 0.01. Los dos raros dan **1.102** y **0.427**, muy por encima del umbral 0.03 (percentil 99 de los datos de entrenamiento).

![Errores de reconstrucción de puntos normales y raros frente al umbral](img/anomalias.svg)

El umbral es una decisión: con el percentil 99, alrededor del 1 % de los normales de entrenamiento queda marcado. Se elige según cuánto cuesta una falsa alarma frente a una anomalía perdida.

Hay dos límites. Un punto raro que **respete** la relación (por ejemplo `t = 50`) puede reconstruirse bien con un modelo lineal. Y si la red es demasiado capaz, aprende a copiar también lo anómalo.

### 6. Denoising, sparse y stacked

**Denoising:** se ensucia la entrada y se pide la versión limpia. Copiar deja de ser una buena estrategia: hay que usar la relación entre columnas.

```python
limpio = np.c_[t, 2 * t, -t]
limpio -= limpio.mean(axis=0)
sucio = limpio + rng.normal(0, 0.5, limpio.shape)   # corrupción de la entrada

# denoising lineal: entrada sucia, objetivo limpio (solución por mínimos cuadrados)
W_den = np.linalg.lstsq(sucio, limpio, rcond=None)[0]
print("MSE sin tocar:", np.mean((sucio - limpio) ** 2).round(3))
print("MSE denoising:", np.mean((sucio @ W_den - limpio) ** 2).round(3))
```

El error baja de 0.25 a 0.079. En este ejemplo lineal la solución sale por mínimos cuadrados; en una red se entrena igual que antes cambiando entrada y objetivo.

**Sparse:** el código puede ser más grande que la entrada, pero se agrega a la loss `λ·|z|` para que pocas unidades se activen a la vez. La restricción ya no es el tamaño sino la actividad.

**Stacked:** varias capas en encoder y decoder, normalmente en espejo.

| Variante | Restricción | Para qué sirve |
|---|---|---|
| Undercomplete | Código chico | Comprimir, detectar anomalías. |
| Denoising | Entrada dañada | Limpiar y aprender estructura. |
| Sparse | Pocas activaciones | Representaciones más interpretables. |
| Stacked | Profundidad | Relaciones no lineales. |

Un denoising autoencoder en Keras (requiere TensorFlow, que no está instalado; no se ejecutó):

```text
inputs = keras.Input(shape=(784,))
h = keras.layers.Dense(256, activation="relu")(inputs)
z = keras.layers.Dense(64, activation="relu")(h)
h = keras.layers.Dense(256, activation="relu")(z)
outputs = keras.layers.Dense(784, activation="sigmoid")(h)
ae = keras.Model(inputs, outputs)
ae.compile(optimizer="adam", loss="mse")
ae.fit(x_ruidoso, x_limpio, validation_split=0.1, epochs=20)
```

### 7. Diagnóstico y puente

| Señal | Qué revisar |
|---|---|
| Error casi cero incluso en datos raros | Código demasiado grande o sin regularizar: está copiando. |
| Error alto en todo | Cuello muy estrecho, red chica o datos sin escalar. |
| La salida es un promedio borroso | Underfitting; revisá learning rate y capacidad. |
| Muestras sin sentido al decodificar códigos inventados | Es esperable: nada ordena el espacio latente. |

**Cuándo usarlo:** representación o anomalías sin etiquetas. **Cuándo no:** si PCA alcanza, es más simple; si querés generar muestras nuevas, falta una condición sobre el latente. Esa es la **clase 157**: el VAE.

### Practicá antes de los ejercicios

1. Con `x = (t, 2t, −t)`, ¿cuántos números necesita el código?
2. Un autoencoder de 100 entradas y código de 500, sin regularización, ¿qué riesgo tiene?
3. En un denoising autoencoder, ¿cuál es la entrada y cuál el objetivo?
4. Si subís el umbral de anomalía, ¿qué pasa con las falsas alarmas y las anomalías perdidas?

**Respuestas**

1. Uno: hay un solo factor.
2. Aprender la identidad (copiar) sin extraer estructura.
3. Entra la versión dañada; el objetivo es la original.
4. Bajan las falsas alarmas y pueden subir las anomalías no detectadas.

### Ideas para llevarte

- El objetivo es la propia entrada; la restricción es lo que enseña.
- Un autoencoder lineal con MSE recupera el subespacio de PCA.
- El error de reconstrucción sirve como puntaje de rareza, con un umbral elegido.
- Reconstruir bien no implica generar bien.

## 📖 Definiciones y características

- **Bottleneck**: capa con menor dimensión que input, fuerza al modelo a comprimir.
- **Reconstruction loss**: MSE o BCE pixel-wise.
- **Denoising AE**: input contaminado → target original. Aprende invariancias.
- **Sparse AE**: agrega L1 sobre las activaciones latentes a la loss.
- **Tied weights**: usar `W^T` del encoder como decoder. Reduce parámetros.

## 📂 Dataset / recursos

- Fashion-MNIST / MNIST.
- Librerías: `tensorflow`, `keras`.

## 🧪 Ejercicios

1. **AE simple**: `Encoder: 784 → 64; Decoder: 64 → 784`. Entrenar en MNIST. Visualizar reconstrucciones.
2. **Latent space 2D**: `latent_dim=2`. Plot scatter de las representaciones de 1000 imágenes coloreadas por clase.
3. **Denoising**: `noise = 0.5 * rng.normal(size=x.shape)`, target = `x`. Mostrar que reconstruye limpio aunque input está ruidoso.
4. **Sparse**: agregar `keras.regularizers.l1(1e-3)` sobre la capa latente. Inspeccionar activaciones.
5. **Anomaly detection**: entrenar AE solo sobre clase "normal"; calcular reconstruction error en clase "anomalía"; usar como score.

## 📝 Homework verificable

AE como anomaly detector en Fashion-MNIST:

1. Entrenar AE convolucional solo sobre clase 0 (T-shirt).
2. Calcular MSE de reconstrucción para todas las imágenes test.
3. Plotear histograma del MSE separado por "T-shirt" vs "no T-shirt".
4. ROC-AUC de "es T-shirt" usando MSE como score (negativo).

**Criterio de aceptación**: ROC-AUC ≥ 0.85; el histograma muestra clara separación.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `latent_dim` muy grande → AE copia el input | No comprime nada. **Fix**: `latent_dim < input_dim` o agregar sparse penalty. |
| MSE pierde detalle | Lo borronea. **Fix**: BCE pixel-wise o perceptual loss. |
| Decoder con Dense para imágenes → mucho param | **Fix**: `Conv2DTranspose` para upsampling. |
| Visualizar latent de `latent_dim=64` directamente | No se puede visualizar 64D. **Fix**: t-SNE / UMAP (Parte 1 clase 094) o `latent_dim=2`. |
| AE para generar nuevas imágenes → outputs raros | Latent space no es continuo. **Fix**: VAE (157). |

## ❓ Preguntas frecuentes

**❓ ¿AE moderna?**

Sí, especialmente como **encoder backbone** para auto-supervised pretraining (MAE — Masked Autoencoders en visión, He et al. 2022).

**❓ ¿AE vs PCA?**

Linear AE con MSE, en el óptimo, recupera el mismo subespacio que PCA. AE con activaciones no lineales = PCA no lineal. Buena ganancia con datos no lineales.

**❓ ¿Tied weights?**

Reducen params 2× sin perder mucho. Usado históricamente, hoy raro porque GPUs y datos son abundantes.

**❓ ¿Denoising AE en producción?**

Sí, para imagen denoising, audio. Pero modelos de difusión (159) lo hacen mejor.

**❓ ¿Sparse AE relevante?**

Sí: se usan, por ejemplo, para interpretar activaciones de LLMs. Para representaciones discretas (audio, video → tokens) se usa otra familia, VQ-VAE.

## 🔗 Referencias

- Géron, **cap. 17** — *Autoencoders*.
- Vincent et al. (2008), *Extracting and Composing Robust Features with Denoising Autoencoders*.
- He et al. (2022), *Masked Autoencoders Are Scalable Vision Learners (MAE)*, CVPR.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-156-autoencoders-undercomplete-stacked-denoising-sparse-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-156-autoencoders-undercomplete-stacked-denoising-sparse-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 157 — Variational Autoencoders (VAE)](../157-variational-autoencoders-vae/README.md)
