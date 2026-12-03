# Clase 129 — Pooling

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 14** § *Pooling Layers*. ⏱️ Duración estimada: **45 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Conocer **pooling** — operación sin parámetros que reduce dimensiones espaciales: `MaxPooling2D`, `AveragePooling2D`, `GlobalAveragePooling2D`. Saber que max-pool agrega **invariancia local a translación** y reduce cómputo de capas posteriores. Comparar contra el approach moderno (stride > 1 en Conv).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Aplicar `MaxPooling2D(2)`, `AveragePooling2D(2)`, `GlobalAveragePooling2D()` y conocer sus shapes de salida.
- Diferenciar max-pool (preserva la característica más fuerte) de average-pool (promedio espacial).
- Aplicar `GlobalAveragePooling2D` antes de la cabeza Dense (estándar en CNN modernas — reemplaza Flatten).
- Reconocer que pooling **no tiene parámetros entrenables** (es solo una reducción).
- Saber que ResNet/ConvNeXt usan stride en lugar de pool intermedio.

## 🗺️ Temas

- MaxPool: ventana k×k → toma el máximo. Default `pool_size=2, strides=2` → halve H y W.
- AvgPool: promedio de la ventana. Suaviza.
- GlobalAvgPool: una sola activación por feature map → (batch, channels).
- Invariancia a translación local: si el feature se mueve 1 px sin salir de la ventana, el max no cambia.
- Pool vs stride: equivalentes en muchos casos; tendencia moderna es eliminar pool intermedio.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Pooling | Resumir una ventana del mapa en un solo número. |
| Max pooling | El resumen es el máximo. |
| Average pooling | El resumen es el promedio. |
| Global average pooling | Un promedio por canal, sobre todo el mapa. |
| Invariancia | La salida no cambia aunque la entrada cambie un poco. |

**Recorrido de la lección:** el problema → la intuición → un ejemplo a mano → cuánta invariancia hay → global average pooling → diagnóstico → práctica.

### 1. El problema

Los feature maps de la clase 128 conservan casi el tamaño de la imagen. Con muchos canales, las capas siguientes hacen mucho trabajo y un `Flatten` final genera una capa densa enorme. Además, para reconocer un gato rara vez importa el píxel exacto donde apareció la oreja.

### 2. La intuición

Es como resumir un mapa de calor por manzanas: en lugar de registrar cada metro, anotás "en esta manzana la señal más fuerte fue 9". Perdés el lugar exacto y conservás que **estuvo ahí**.

### 3. Un ejemplo a mano

Un mapa 4×4 se divide en ventanas 2×2 sin solaparse (`pool_size=2, strides=2`).

![Mapa 4x4 reducido a 2x2 con max pooling y con average pooling](img/pooling.svg)

La ventana superior izquierda tiene `1, 3, 4, 6`: el máximo es **6** y el promedio `14/4 = 3.5`. Repetís en las otras tres. El mapa pasa de 16 valores a 4. Cada canal se procesa por separado, así que la cantidad de canales no cambia, y no hay ningún peso que aprender.

### 4. En código

```python
import numpy as np

mapa = np.array([[1, 3, 2, 0],
                 [4, 6, 1, 1],
                 [0, 2, 9, 5],
                 [1, 1, 3, 7]], dtype=float)

# (4, 4) -> (filas de bloques, 2, columnas de bloques, 2)
bloques = mapa.reshape(2, 2, 2, 2)
print(bloques.max(axis=(1, 3)))    # lo más fuerte de cada ventana
print(bloques.mean(axis=(1, 3)))   # el nivel medio de cada ventana
print(mapa.mean())                 # global average pooling: un número por canal
```

El máximo responde "¿apareció el patrón?"; el promedio responde "¿cuánto hubo en general?". Con una activación aislada de 9 en una ventana de ceros, el máximo sigue siendo 9 y el promedio baja a 2.25.

Durante el entrenamiento, el gradiente de max pooling vuelve solo a la posición ganadora; el de average pooling se reparte en partes iguales.

### 5. Cuánta invariancia da en realidad

Se suele decir que "si el rasgo se mueve un píxel, el máximo no cambia". Es cierto **solo si no cruza el límite de la ventana**.

```python
for posicion in range(4):
    senal = np.zeros(8)
    senal[posicion] = 1.0
    print(posicion, senal.reshape(4, 2).max(axis=1))
```

Las posiciones 0 y 1 dan la misma salida; al pasar a la 2, el 1 salta a la siguiente celda. La invariancia es **local y parcial**. Apilar capas la amplía, pero no garantiza que la red sea inmune a cualquier traslación.

Esa tolerancia también tiene un costo: en detección y segmentación importa *dónde* está cada cosa, y reducir demasiado borra esa información.

### 6. Global average pooling y el costo de `Flatten`

Global average pooling convierte un tensor `(H, W, C)` en un vector de largo `C`. Comparemos las cabezas del homework, con Fashion-MNIST y convoluciones 3×3 sin padding.

```python
conv1 = 3 * 3 * 1 * 32 + 32
conv2 = 3 * 3 * 32 * 64 + 64

# 28 -> conv 26 -> pool 13 -> conv 11 -> pool 5
con_flatten = conv1 + conv2 + (5 * 5 * 64 * 128 + 128) + (128 * 10 + 10)
con_gap = conv1 + conv2 + (64 * 10 + 10)
print(con_flatten, con_gap)    # 225034 19466
```

![Comparación de parámetros entre la red con Flatten y la red con global average pooling](img/parametros-gap.svg)

La versión con global average pooling tiene unas 11 veces menos parámetros. Eso no dice cuál acierta más: se mide entrenando. La opción 3 del homework, con `stride=2` en lugar de pool, tiene los mismos 19.466 parámetros, porque ni el stride ni el pooling agregan pesos. Lo que cambia es cuánto se calcula y qué información se descarta.

### 7. Pool contra stride

`Conv(stride=1) → Pool(2)` calcula la convolución en todas las posiciones y después resume. `Conv(stride=2)` calcula una de cada dos en cada eje: cuesta cerca de la cuarta parte en esa capa y aprende cómo reducir. No son operaciones idénticas; son dos formas de llegar a una reducción parecida.

Con un lado impar, `valid` descarta la fila o columna sobrante; `same` rellena para cubrirla. En average pooling, TensorFlow excluye del promedio las posiciones rellenadas.

### Diagnóstico y puente

- **El mapa desaparece:** contá cuántas veces dividís por 2; desde 28 quedan 14, 7, 3, 1.
- **Millones de parámetros:** hay un `Flatten` sobre mapas grandes.
- **La red confunde posiciones:** quizás redujiste demasiado pronto.

En la **clase 130** vas a ver cómo las arquitecturas famosas combinan convoluciones y reducciones.

### Practicá antes de los ejercicios

1. ¿Qué forma tiene la salida de `MaxPool(2)` sobre `(14, 14, 64)`?
2. ¿Y la de global average pooling sobre esa misma entrada?
3. ¿Cuántos parámetros entrenables suman ambas operaciones?
4. ¿Por qué mover un rasgo un solo píxel puede cambiar la salida del max pooling?

**Respuestas**

1. `(7, 7, 64)`.
2. Un vector de 64 valores (más el eje del lote).
3. Cero.
4. Porque puede cruzar de una ventana a la siguiente.

### Ideas para llevarte

- Pooling resume cada canal por separado y no tiene pesos.
- Max conserva la respuesta más fuerte; average, el nivel medio.
- La invariancia es local y parcial.
- Global average pooling evita cabezas densas enormes.
- Reducir ahorra cómputo y cuesta precisión espacial.

## 📖 Definiciones y características

- **MaxPooling2D(pool_size=2, strides=2, padding='valid')**: ventana 2×2 → 1 valor (el máximo).
- **AveragePooling2D**: como max pero con promedio.
- **GlobalAveragePooling2D**: agrega sobre toda la spatial dim → (batch, channels). Sin pool size.
- **GlobalMaxPooling2D**: similar, con max.
- **Output shape**: para pool_size=2 stride=2: `(H/2, W/2, C)`.

## 📂 Dataset / recursos

- Fashion-MNIST o CIFAR-10.
- Librerías: `tensorflow`, `keras`.

## 🧪 Ejercicios

1. **MaxPool shape**: aplicar `MaxPool(2)` a tensor `(1, 28, 28, 32)`. Verificar salida `(1, 14, 14, 32)`.
2. **MaxPool vs AvgPool**: con la misma CNN, intercambiar y comparar accuracy en Fashion-MNIST. MaxPool suele ganar marginal.
3. **GlobalAvgPool reemplaza Flatten**: arquitectura `Conv → Conv → GlobalAvgPool → Dense(10)` vs `Conv → Conv → Flatten → Dense(128) → Dense(10)`. Comparar params y accuracy.
4. **Pool vs stride**: comparar `Conv(stride=1) → Pool(2)` vs `Conv(stride=2)` (sin pool). En modelos chicos son prácticamente equivalentes.
5. **`padding='same'` en pool**: comportamiento si H es impar. `valid` recorta, `same` agrega zeros.

## 📝 Homework verificable

Comparar 3 arquitecturas sobre Fashion-MNIST:

1. `Conv(32) → MaxPool → Conv(64) → MaxPool → Flatten → Dense(128) → Dense(10)`.
2. `Conv(32) → MaxPool → Conv(64) → MaxPool → GlobalAvgPool → Dense(10)`.
3. `Conv(32, stride=2) → Conv(64, stride=2) → GlobalAvgPool → Dense(10)` (sin pool).

Reportar accuracy y # parámetros.

**Criterio de aceptación**: la opción 2 tiene muchos menos parámetros y accuracy similar; la 3 también es competitiva (validando el approach moderno).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `pool_size=3, strides=1` recorta poco | Posible pero raro. **Fix**: usual es `pool=2, stride=2`. |
| `MaxPool` antes del primer Conv | Pierde detalle al inicio. **Fix**: pool después de algunas convs. |
| Olvido pool y modelo Dense tiene millones de parámetros | Flatten de feature maps grandes. **Fix**: pool o GlobalAvgPool. |
| `padding='same'` en pool con `H` impar genera shape inesperada | TF rellena el borde (en average pooling el relleno no entra en el promedio). **Fix**: pre-cropear o aceptar el padding asimétrico. |
| Usar pooling en NLP / Transformers | El max pooling 2D de imágenes no aplica tal cual. **Fix**: en secuencias se usa pooling temporal (mean, max o por atención). |

## ❓ Preguntas frecuentes

**❓ ¿MaxPool o AvgPool?**

MaxPool por default — captura "el más fuerte" (útil en clasificación). AvgPool en regresión espacial (segmentación final) o cuando el promedio es semánticamente relevante.

**❓ ¿GlobalAvgPool obligatorio en ResNet?**

Sí, es la última capa antes del FC final. Reduce el riesgo de overfit del Flatten + Dense gigante.

**❓ ¿Pool intermedio aún se usa?**

CNNs clásicas (VGG, LeNet) sí. ResNet/ConvNeXt usan stride en conv (sin pool intermedio).

**❓ ¿`pool_size=4` o más grande?**

Raro. Casi siempre 2. Más grande pierde información rápido.

**❓ ¿Pool diferenciable?**

MaxPool tiene gradiente subdiferencial (= 1 en el max, 0 en el resto). Avg es diferenciable normal. TF/PyTorch los manejan transparente.

## 🔗 Referencias

- Géron, **cap. 14** — *Pooling Layers*.
- [Keras MaxPooling2D](https://keras.io/api/layers/pooling_layers/max_pooling2d/).
- Springenberg et al. (2015), *Striving for Simplicity: The All Convolutional Net* — argumenta eliminar pool intermedio.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-129-pooling-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-129-pooling-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 130 — Arquitecturas CNN: LeNet, AlexNet, VGG, GoogLeNet, ResNet, Xception, SENet, EfficientNet, ConvNeXt](../130-arquitecturas-cnn-lenet-alexnet-vgg-googlenet-resnet-xception-senet-ef/README.md)
