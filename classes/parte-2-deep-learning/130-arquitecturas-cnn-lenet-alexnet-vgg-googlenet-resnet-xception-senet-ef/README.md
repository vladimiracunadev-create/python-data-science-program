# Clase 130 — Arquitecturas CNN: LeNet, AlexNet, VGG, GoogLeNet, ResNet, Xception, SENet, EfficientNet, ConvNeXt

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 14** § *CNN Architectures* + papers originales. ⏱️ Duración estimada: **95 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Conocer la **historia y evolución de las arquitecturas CNN** desde **LeNet-5 (1998)** hasta **ConvNeXt (2022)** — qué innovación introdujo cada una, por qué importaba, y cuál usar hoy. Identificar 3 patrones clave: **profundidad creciente, módulos con paths múltiples, eficiencia paramétrica**.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Trazar la línea temporal: LeNet → AlexNet → VGG → GoogLeNet (Inception) → ResNet → Xception → SENet → EfficientNet → ConvNeXt.
- Reconocer qué innovación trajo cada una: ReLU + dropout (AlexNet), kernels 3×3 (VGG), módulos Inception (GoogLeNet), **skip connections** (ResNet), depthwise-separable (Xception), squeeze-and-excite (SENet), **compound scaling** (EfficientNet), modernización con receta ConvNeXt.
- Implementar un mini-ResNet con `Add()` y skip connections.
- Cargar arquitecturas de `keras.applications` y leer sus tamaños (`MobileNetV3`, `EfficientNetB0`, `ConvNeXtTiny`).
- Elegir la arquitectura adecuada según constraint (latency, accuracy, memory).

## 🗺️ Temas

- **LeNet-5** (1998): 7 capas, MNIST. La cuna.
- **AlexNet** (2012): GPU + ReLU + Dropout. Ganó ImageNet → revolución DL.
- **VGG** (2014): muy uniforme — solo conv 3×3 + maxpool. 138M parámetros.
- **GoogLeNet / Inception** (2014): módulos paralelos con kernels 1×1, 3×3, 5×5.
- **ResNet** (2015): skip connections → entrenamiento de redes de 152 capas posible. Cambió el juego.
- **Xception** (2017): depthwise-separable convolutions → eficiencia.
- **SENet** (2017): attention sobre canales (squeeze-and-excite).
- **EfficientNet** (2019): scaling balanceado de depth/width/resolution.
- **ConvNeXt** (2022): "modernizar ResNet" con trucos de ViT.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Arquitectura | El plano de la red: qué bloques hay y cómo se conectan. |
| Bloque | Grupo de capas que se repite. |
| Conexión residual | Atajo que suma la entrada a la salida del bloque. |
| Bottleneck | Bloque que achica canales, opera y vuelve a expandir. |
| Depthwise-separable | Primero filtrar cada canal, después mezclar canales. |

**Recorrido de la lección:** el problema → la intuición → contar parámetros → conexiones residuales → atención de canales → cómo elegir → práctica.

### 1. El problema

Agregar capas debería dar más capacidad, pero trae dos obstáculos: el costo crece y la optimización se vuelve difícil. El trabajo de ResNet mostró redes planas más profundas con **más error de entrenamiento** que otras menos profundas. No era sobreajuste: costaba entrenarlas.

### 2. La intuición

Pensá en un documento que pasa por 50 editores. Si cada uno lo reescribe desde cero, el original se pierde. Si cada uno entrega **solo correcciones** que se suman al texto, no hacer nada es fácil y la información llega al final. Eso es una conexión residual: `y = x + F(x)`.

| Familia | Idea que conviene recordar |
|---|---|
| LeNet | Alternar convolución y reducción. |
| AlexNet | Entrenar en GPU, con ReLU y dropout. |
| VGG | Repetir convoluciones 3×3. |
| GoogLeNet | Ramas paralelas y convoluciones 1×1 para abaratar. |
| ResNet | Conexiones residuales. |
| Xception | Convoluciones depthwise-separable. |
| SENet | Repesar canales. |
| EfficientNet | Escalar profundidad, ancho y resolución juntos. |
| ConvNeXt | Modernizar una ResNet con decisiones inspiradas en ViT. |

### 3. Contar parámetros a mano

Con 256 canales de entrada y 256 de salida, sin sesgos:

- Convolución 3×3: `3·3·256·256 = 589.824`.
- Depthwise-separable: `3·3·256` (un filtro por canal) más `1·1·256·256` (mezcla) `= 67.840`.
- Bottleneck: `256·64 + 3·3·64·64 + 64·256 = 69.632`.

![Parámetros de cuatro bloques con 256 canales de entrada y salida](img/parametros-bloques.svg)

```python
C = 256
dos_convs = 2 * (3 * 3 * C * C)
una_conv = 3 * 3 * C * C
separable = 3 * 3 * C + C * C
bottleneck = C * 64 + 3 * 3 * 64 * 64 + 64 * C

print(dos_convs, una_conv, separable, bottleneck)
print(round(una_conv / separable, 1))     # 8.7
```

La separable ahorra porque no intenta hacer las dos cosas a la vez. Menos parámetros no implica siempre menor latencia: el hardware y la implementación pesan, así que se mide.

La misma cuenta explica a VGG: dos convoluciones 3×3 ven una zona de 5×5 y usan `18·C²` pesos contra `25·C²` de una sola 5×5, con una no linealidad extra.

### 4. Por qué ayudan las conexiones residuales

Al retropropagar, el gradiente se multiplica por la derivada de cada bloque. En una red plana es `F'`; en una residual es `I + F'`. La identidad deja un camino directo.

Este experimento lineal aísla el efecto. No entrena una red: solo sigue el tamaño del gradiente a través de 50 capas.

```python
import numpy as np

rng = np.random.default_rng(0)
g_plana = np.ones(32) / np.sqrt(32)     # gradiente de norma 1
g_res = g_plana.copy()

for capa in range(50):
    Q, _ = np.linalg.qr(rng.standard_normal((32, 32)))   # matriz ortogonal
    g_plana = (0.8 * Q).T @ g_plana                      # solo F'
    g_res = g_res + (0.05 * Q).T @ g_res                 # I + F'

print(f"{np.linalg.norm(g_plana):.2e}")
print(f"{np.linalg.norm(g_res):.2f}")
```

![Norma del gradiente a lo largo de 50 capas, con y sin conexión residual](img/gradiente-residual.svg)

En la red plana la norma queda en `0.8⁵⁰`, del orden de cien milésimas. En la residual se mantiene en una escala utilizable. Los factores 0.8 y 0.05 son elegidos para el ejemplo; en redes reales también intervienen la inicialización y la normalización.

La suma exige formas iguales. Si el bloque cambia canales o resolución, el atajo usa una convolución 1×1 con el stride correspondiente.

### 5. Squeeze-and-Excitation: subir o bajar canales

Un bloque SE resume cada canal con un promedio global, pasa ese vector por dos capas densas, aplica una sigmoide y multiplica cada canal por su peso entre 0 y 1.

```python
mapas = np.stack([np.full((2, 2), v) for v in (4.0, 1.0, 0.5)], axis=-1)
resumen = mapas.mean(axis=(0, 1))                    # squeeze: un valor por canal
logits = np.array([2.0, 0.0, -2.0])                  # ilustrativos: acá no se aprenden
pesos = 1 / (1 + np.exp(-logits))                    # excitation
salida = mapas * pesos

print(resumen, pesos.round(2))
print(salida.mean(axis=(0, 1)).round(2))
```

### 6. Cómo elegir y qué diagnosticar

1. Fijá la restricción: exactitud, latencia, memoria o tamaño en disco.
2. Probá primero un modelo chico preentrenado como línea base.
3. Medí en **tu hardware** y con tus datos. Un ranking en ImageNet no garantiza el mismo orden en tu problema.

- **`Add` falla:** las formas no coinciden.
- **Un modelo preentrenado rinde como azar:** revisá el preprocesamiento. En Keras, EfficientNet y ConvNeXt traen el reescalado dentro del modelo y esperan píxeles en `[0, 255]`.
- **No entrenes desde cero una red grande con pocos datos** sin una razón: la **clase 131** muestra cómo reutilizar pesos.

Un ejemplo de carga, que requiere Keras y red (no se ejecutó):

```text
base = keras.applications.ResNet50(include_top=False, weights="imagenet")
base.summary()
```

### Practicá antes de los ejercicios

1. ¿Qué calcula un bloque residual?
2. ¿Cuántos pesos tiene una separable 3×3 de 64 a 128 canales, sin sesgos?
3. ¿Qué hacés si el atajo tiene 64 canales y la salida 128?
4. ¿Por qué una red con menos parámetros puede no ser la más rápida?

**Respuestas**

1. `y = x + F(x)`.
2. `3·3·64 + 64·128 = 8.768`.
3. Proyectás el atajo con una convolución 1×1.
4. Porque la latencia depende también de operaciones, accesos a memoria y soporte del hardware.

### Ideas para llevarte

- Cada arquitectura es una respuesta a una limitación concreta.
- La conexión residual da un camino directo al gradiente.
- Las convoluciones 1×1 mezclan canales y abaratan bloques.
- Separar filtrado espacial y mezcla ahorra parámetros.
- Se elige midiendo contra una restricción.

## 📖 Definiciones y características

- **Skip / residual connection**: `y = x + F(x)`. Permite gradiente fluir y entrenar redes muy profundas.
- **Bottleneck**: `1×1 conv → 3×3 conv → 1×1 conv` (reduce → opera → expande). Reduce parámetros.
- **Depthwise-separable conv**: una conv que actúa por canal, seguida de `1×1` conv que mezcla canales. con kernel 3×3 y muchos canales, unas 8-9× menos parámetros.
- **Squeeze-and-Excite**: re-pesa los canales aprendido (`GlobalAvgPool → Dense → sigmoid → multiply`).
- **Compound scaling (EfficientNet)**: escalar depth, width, resolution juntos con coeficientes balanceados.
- **`keras.applications`**: catálogo con pesos ImageNet preentrenados de varias de estas familias (no de todas: LeNet o AlexNet, por ejemplo, no están).

## 📂 Dataset / recursos

- ImageNet (vía transfer) o un dataset propio chico.
- Librerías: `tensorflow`, `keras.applications`.

## 🧪 Ejercicios

1. **Cargar varios modelos**: `keras.applications.{ResNet50, EfficientNetB0, ConvNeXtTiny}(weights='imagenet')`. Comparar `model.count_params()` y `model.summary()`.
2. **Mini-ResNet**: implementar 4 bloques residuales: `def res_block(x): return x + Conv(64,3,padding='same')(ReLU()(Conv(64,3,padding='same')(x)))`. Apilar y entrenar.
3. **Skip connection a mano**: comparar entrenamiento de un "ResNet" sin skip vs con skip a 50 capas. Sin skip suele entrenar mucho peor.
4. **Depthwise-separable**: usar `SeparableConv2D` en lugar de `Conv2D` en el mismo modelo. Comparar params y accuracy.
5. **Squeeze-Excite**: implementar un bloque SE manualmente: `s = GlobalAvgPool(x); s = Dense(C//r)(s); s = Dense(C, sigmoid)(s); return x * Reshape((1,1,C))(s)`.

## 📝 Homework verificable

Comparar 4 arquitecturas en un dataset propio de imágenes (≥ 5 clases) con transfer learning:

1. `ResNet50` (clásico).
2. `EfficientNetB0` (eficiente).
3. `MobileNetV3Small` (móvil).
4. `ConvNeXtTiny` (moderno).

Para cada uno: feature extraction (frozen) + fine-tune. Reportar accuracy, # parámetros, tiempo de inference.

**Criterio de aceptación**: ConvNeXt o EfficientNet deben ganar en accuracy; MobileNet en velocidad de inference. ResNet sirve de baseline.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Cargar ResNet50 sin `include_top=False` y pasarle imágenes que no son 224×224 | El head ImageNet espera 1000 clases. **Fix**: `include_top=False, input_shape=(...)`. |
| Cargar EfficientNet y pasarle imágenes en `[0, 1]` | En Keras el reescalado está dentro del modelo y espera `[0, 255]`. **Fix**: no dividir por 255. |
| Implementar ResNet desde cero y `Add()` falla por shapes distintos | Skip connection requiere shapes iguales — si Conv cambió channels o resolución, agregar `Conv(1×1)` en la skip. |
| MobileNet para batch grande en CPU lento | Está diseñado para dispositivos móviles; la velocidad depende del hardware. **Fix**: medir antes de elegir. |
| ConvNeXt en TF Lite no exporta | La conversión puede fallar según la versión y sus ops. **Fix**: usar EfficientNet o MobileNet para móvil. |

## ❓ Preguntas frecuentes

**❓ ¿Cuál arquitectura uso en 2026?**

- **Default**: `EfficientNetB0` o `ConvNeXtTiny`.
- **Movil/embedded**: `MobileNetV3Small`.
- **Máxima accuracy con budget**: `ConvNeXt-L` o `EfficientNet-L2`.
- **Visión + texto unificado**: CLIP / SigLIP (clase 146).

**❓ ¿ResNet aún se usa?**

Sí, como baseline universal. Confiable, bien entendida, todo framework la soporta.

**❓ ¿ViT supera a CNNs?**

Con datasets muy grandes (>10M imágenes), ViT (clase 143, Transformers) gana. Con datasets típicos del cliente (<100k imágenes), CNNs ganan o empatan. ConvNeXt mostró que CNNs bien modernizadas igualan a ViT.

**❓ ¿"Compound scaling" qué significa?**

EfficientNet mostró que escalar `depth × width × resolution` con coeficientes balanceados (φ) es más eficiente que escalar uno solo. Por eso B0, B1, B2... son la misma red escalada.

**❓ ¿Tantas opciones por qué?**

Cada una optimizó una métrica distinta (accuracy puro, params, latencia, eficiencia mobile). No hay "una mejor" — depende del constraint.

## 🔗 Referencias

- Géron, **cap. 14** — *CNN Architectures*.
- Krizhevsky et al. (2012), *AlexNet*, NeurIPS.
- Simonyan & Zisserman (2014), *VGG*.
- Szegedy et al. (2015), *Inception (GoogLeNet)*, CVPR.
- He et al. (2015), *Deep Residual Learning (ResNet)*, CVPR.
- Chollet (2017), *Xception*.
- Hu et al. (2018), *Squeeze-and-Excitation Networks*, CVPR.
- Tan & Le (2019), *EfficientNet*, ICML.
- Liu et al. (2022), *A ConvNet for the 2020s (ConvNeXt)*, CVPR.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-130-arquitecturas-cnn-lenet-alexnet-vgg-googlenet-resnet-xception-senet-ef-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-130-arquitecturas-cnn-lenet-alexnet-vgg-googlenet-resnet-xception-senet-ef-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 131 — Transfer learning con CNNs preentrenadas](../131-transfer-learning-con-cnns-preentrenadas/README.md)
