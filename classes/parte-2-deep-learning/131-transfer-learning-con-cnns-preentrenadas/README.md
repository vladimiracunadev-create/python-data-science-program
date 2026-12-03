# Clase 131 — Transfer learning con CNNs preentrenadas

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 14** § *Using Pretrained Models from Keras*. ⏱️ Duración estimada: **70 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Aplicar transfer learning **específicamente en visión** — el caso de uso más común del campo. Profundizar la clase 112 con receta industrial: data augmentation, fine-tuning gradual, learning rate diferencial, y manejo de **BatchNorm en fine-tuning** (un gotcha clásico).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Construir pipeline con `image_dataset_from_directory` + augmentation (`RandomFlip`, `RandomRotation`, `RandomZoom`).
- Aplicar el `preprocess_input` específico del modelo base.
- Hacer fine-tuning en 2 fases con LR diferencial.
- Manejar correctamente BatchNorm en fine-tuning (mantenerlo en inference mode si descongelaste pocas capas).
- Comparar `feature extraction` (frozen base + nueva head) vs `fine-tune` (descongelar todo) según tamaño del dataset.

## 🗺️ Temas

- Augmentation como capa: `RandomFlip`, `RandomRotation`, `RandomZoom`, `RandomCrop`, `RandomContrast`.
- `preprocess_input` por modelo (cada red espera su escalado).
- 2-stage training: freeze + head warmup → unfreeze + LR bajo.
- BN gotcha: cuando descongelás, BN sigue actualizando moving averages → puede dañar pretraining.
- `MixUp`, `CutMix`, `RandAugment` como augmentations modernas (anticipo).

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Base | La red preentrenada sin su clasificador. |
| Cabeza | Las capas nuevas para tus clases. |
| Congelar | No actualizar los pesos de una capa. |
| Fine-tuning | Descongelar y ajustar con learning rate bajo. |
| Augmentation | Variar las imágenes de entrenamiento sin cambiar su etiqueta. |
| Estadísticas de BatchNorm | Media y varianza acumuladas que se usan en inferencia. |

**Recorrido de la lección:** el problema → la intuición → un experimento chico → las dos fases → la trampa de BatchNorm → preprocesamiento → práctica.

### 1. El problema

Tenés unos cientos de fotos. Una red profunda entrenada desde cero con eso tiende a memorizar. Pero muchas cosas que necesita aprender (bordes, texturas, formas) ya las aprendió otra red con muchas más imágenes. La idea general la viste en la clase 112.

### 2. La intuición

Una persona que ya sabe tocar piano no aprende otro instrumento de teclado desde cero. Primero aprovecha lo que sabe (**cabeza nueva, base congelada**) y después corrige detalles de su técnica, con cuidado de no desaprender (**fine-tuning**).

### 3. Un experimento que se puede ejecutar

Sin Keras, imitamos la idea con los dígitos de scikit-learn: una red aprende con los dígitos 0 a 4 y su capa oculta se reutiliza para los dígitos 5 a 9, con 50 ejemplos en total.

```python
import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

X, y = load_digits(return_X_y=True)
X = X / 16.0
origen = y < 5

base = MLPClassifier(hidden_layer_sizes=(64,), max_iter=500, random_state=0)
base.fit(X[origen], y[origen])                      # tarea de origen

def extraer(datos):                                 # base congelada
    return np.maximum(0, datos @ base.coefs_[0] + base.intercepts_[0])

X_tr, X_te, y_tr, y_te = train_test_split(
    X[~origen], y[~origen], train_size=50, stratify=y[~origen], random_state=0)

pixeles = LogisticRegression(max_iter=2000).fit(X_tr, y_tr)
cabeza = LogisticRegression(max_iter=2000).fit(extraer(X_tr), y_tr)

print("píxeles:", round(pixeles.score(X_te, y_te), 3))
print("features reutilizadas:", round(cabeza.score(extraer(X_te), y_te), 3))
```

En esta corrida **ganan los píxeles** (0.935 contra 0.89): la transferencia no ayudó. Es un juguete, con imágenes de 8×8 donde los píxeles solos ya sirven y una base entrenada con muy poca variedad. La conclusión correcta es el método: siempre compará contra una línea base.

### 4. Las dos fases

![Flujo de transfer learning en dos fases: cabeza nueva y después ajuste fino](img/dos-fases.svg)

1. **Fase 1:** `base.trainable = False`. Entrenás solo la cabeza. Como parte de pesos al azar, sus primeros gradientes son grandes y ruidosos.
2. **Fase 2:** descongelás, **recompilás** y bajás el learning rate (por ejemplo, de `1e-3` a `1e-5`).

El orden importa: descongelar desde el principio deja que una cabeza aleatoria empuje la base en direcciones inútiles.

| Tus datos | Punto de partida razonable |
|---|---|
| Pocos y parecidos a ImageNet | Solo cabeza. |
| Más abundantes | Cabeza y luego descongelar parte o todo. |
| Muy distintos (radiografías, satélite) | Probar descongelar más capas, midiendo en validación. |

Son heurísticas: decide la validación.

### 5. La trampa de BatchNorm

BatchNorm guarda promedios móviles: `media = m·media + (1 − m)·media_del_lote`. En Keras, `m = 0.99` por defecto. Si tus lotes tienen otra distribución, las estadísticas preentrenadas se van desplazando aunque el learning rate sea minúsculo, porque **no se actualizan por gradiente**.

```python
media = 0.0                      # estadística heredada
for paso in range(1, 301):
    media = 0.99 * media + 0.01 * 3.0     # tus lotes tienen media 3
    if paso in (1, 100, 300):
        print(paso, round(media, 2))
```

![Desplazamiento de la media móvil de BatchNorm cuando los lotes nuevos tienen media distinta](img/batchnorm.svg)

En 100 pasos la media recorre cerca del 63 % de la distancia. La defensa habitual en Keras es llamar a la base con `training=False` al construir el modelo; así BatchNorm usa y conserva sus estadísticas, aun con pesos descongelados.

### 6. Preprocesamiento y augmentation

Cada familia espera una escala. En Keras, EfficientNet y MobileNetV3 incluyen por defecto el reescalado dentro del modelo y reciben `[0, 255]`; el `preprocess_input` de EfficientNet no transforma. MobileNetV2, en cambio, espera `[-1, 1]` y hay que usar su función.

La augmentation solo se aplica al entrenar y debe respetar la etiqueta: voltear una flor es razonable; voltear un texto o una señal de tránsito puede cambiar su significado.

Esquema en Keras (no se ejecutó):

```text
base = keras.applications.EfficientNetB0(include_top=False, weights="imagenet")
base.trainable = False
inputs = keras.Input(shape=(224, 224, 3))
x = augmentation(inputs)
x = base(x, training=False)          # BatchNorm en modo inferencia
x = keras.layers.GlobalAveragePooling2D()(x)
outputs = keras.layers.Dense(num_classes, activation="softmax")(x)
model = keras.Model(inputs, outputs)
```

### 7. Diagnóstico y puente

- **Exactitud cercana al azar:** escala de entrada o etiquetas equivocadas.
- **Empeora al descongelar:** learning rate alto o BatchNorm.
- **Entrenamiento muy bueno, validación mala:** congelá más, aumentá datos o regularizá.

En la **clase 132** vas a ver modelos que además dicen *dónde* está cada objeto.

### Practicá antes de los ejercicios

1. ¿Por qué se entrena primero solo la cabeza?
2. ¿Qué tenés que hacer después de cambiar `trainable`?
3. ¿Las estadísticas de BatchNorm dependen del learning rate?
4. ¿Se aplica augmentation al conjunto de test para medir la métrica estándar?

**Respuestas**

1. Para que sus gradientes iniciales no deterioren la base.
2. Volver a llamar a `compile`.
3. No directamente; se actualizan con promedios móviles en modo entrenamiento.
4. No. Test-time augmentation es una técnica aparte y debe declararse.

### Ideas para llevarte

- Reutilizar una base reduce lo que tenés que aprender.
- Primero cabeza, después ajuste fino con paso chico.
- BatchNorm tiene estado que cambia sin gradientes.
- El preprocesamiento depende del modelo exacto.
- Sin línea base no sabés si la transferencia ayudó.

## 📖 Definiciones y características

- **Augmentation layer**: capa Keras que transforma random las imágenes durante training, no en inference.
- **`preprocess_input`**: función específica del modelo (`keras.applications.<modelo>.preprocess_input`).
- **Feature extraction**: base frozen, solo entreno head. Bueno para `n < 1000`.
- **Fine-tune**: descongelar parte/total y reentrenar con LR muy bajo.
- **LR diferencial**: capas tempranas LR bajo (`1e-5`), tardías más alto (`1e-4`).

## 📂 Dataset / recursos

- Dataset chico propio o `tfds.load('cats_vs_dogs')` o `tfds.load('tf_flowers')`.
- Modelo base: `EfficientNetB0` o `MobileNetV3Small`.
- Librerías: `tensorflow`, `keras`, `keras.applications`.

## 🧪 Ejercicios

1. **Pipeline con augmentation**: `RandomFlip + RandomRotation(0.1) + RandomZoom(0.1)` como capas. Visualizar imágenes augmentadas.
2. **Modelo con base + head**: `base = EfficientNetB0(include_top=False, weights='imagenet')`; `base.trainable = False`; `model = Sequential([data_aug, preprocess_input, base, GlobalAvgPool, Dropout, Dense(num_classes)])`.
3. **Etapa 1 (head warmup)**: `Adam(1e-3)`, entrenar 5 épocas.
4. **Etapa 2 (fine-tune)**: `base.trainable = True`, recompilar con `Adam(1e-5)`. Entrenar 10 épocas. Verificar mejora.
5. **BN gotcha**: con `base.trainable = True` pero pasando `training=False` a la base durante fine-tuning → BN no se actualiza. Comparar.

## 📝 Homework verificable

Sobre un dataset de 5 categorías (e.g., flores):

1. Pipeline completo con augmentation.
2. Transfer learning con EfficientNetB0 en 2 fases.
3. Reportar accuracy de cada fase.
4. Comparar contra entrenar EfficientNet desde cero (sin transfer).

**Criterio de aceptación**: la etapa 2 mejora la 1 en ≥ 2 pp; transfer learning supera "desde cero" por mucho margen con dataset chico.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Imágenes pasadas en `[0, 255]` cuando el modelo espera `[-1, 1]` | **Fix**: agregar `preprocess_input` correcto. |
| Augmentation aplicada en val/test también | Augmentation debe ser solo en train. **Fix**: capa de augmentation con `training=True` solo en train data (Keras lo maneja con la `training` flag automáticamente). |
| Fine-tuning con LR=1e-3 → catastrophic forgetting | **Fix**: LR 10-100× más bajo. |
| Forgot to recompile después de cambiar `trainable` | El optimizer no ve los nuevos pesos como trainable. **Fix**: `model.compile(...)` después de tocar trainable. |
| BatchNorm en fine-tuning actualiza moving avgs y "olvida" pretrain | Para datasets chicos, mantener BN en inference: `base(x, training=False)` o `for layer in base.layers: if isinstance(layer, BatchNormalization): layer.trainable = False`. |

## ❓ Preguntas frecuentes

**❓ ¿Cuántas imágenes mínimas?**

50-100 por clase para feature extraction. 200-500 por clase para fine-tuning completo. < 50 → considerar data augmentation agresiva o few-shot learning.

**❓ ¿Qué proporción de capas descongelo?**

Empezá con todo. Si overfittea, congelar las primeras N. Si underfittea, descongelar todo.

**❓ ¿`include_top=False` siempre?**

Sí para transfer learning (querés head custom).

**❓ ¿Augmentation en GPU o CPU?**

GPU es más rápido si está disponible (`with tf.device('/GPU:0')`). Augmentation pesada es lo más comúnmente bottleneck en CPU.

**❓ ¿Test-time augmentation (TTA)?**

Predecir varias versiones augmentadas de la misma imagen y promediar. Mejora accuracy 0.5-2 pp. Buen truco para Kaggle.

## 🔗 Referencias

- Géron, **cap. 14** — *Using Pretrained Models from Keras*.
- Yosinski et al. (2014), *How transferable are features in deep neural networks?*, NeurIPS.
- Cubuk et al. (2020), *RandAugment*.
- [Keras — Image data preprocessing](https://keras.io/api/data_loading/image/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-131-transfer-learning-con-cnns-preentrenadas-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-131-transfer-learning-con-cnns-preentrenadas-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 132 — Localización, detección, segmentación (+ DETR, Segment Anything, YOLOv11)](../132-localizacion-deteccion-yolo-faster-r-cnn-segmentacion-semantica/README.md)
