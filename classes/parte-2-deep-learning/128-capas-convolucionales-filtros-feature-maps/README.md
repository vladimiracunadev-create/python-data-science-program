# Clase 128 — Capas convolucionales, filtros, feature maps

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 14** § *Convolutional Layers*. ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Entender la operación de **convolución 2D** — un filtro `K×K` se desliza sobre la imagen produciendo un **feature map** —, los hiperparámetros (`filters`, `kernel_size`, `strides`, `padding`), por qué las CNN son **parameter-efficient** vs MLPs (sharing + locality; la convolución es equivariante a la traslación) y cómo aprenden jerarquías visuales (bordes → texturas → partes → objetos).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Aplicar `Conv2D(filters=32, kernel_size=3, strides=1, padding='same', activation='relu')`.
- Calcular el shape de la salida: `H' = ⌊(H - K + 2P)/S⌋ + 1`.
- Visualizar feature maps (activaciones intermedias) y filtros aprendidos.
- Diferenciar `padding='same'` (preserva tamaño) de `'valid'` (reduce).
- Calcular el # de parámetros de una Conv2D: `K * K * C_in * C_out + C_out` (mucho menos que Dense equivalente).

## 🗺️ Temas

- Operación convolución 2D paso a paso.
- Filters / kernels como features detectables.
- Feature maps como representación espacial.
- Stride: paso del filtro.
- Padding: bordes; 'same' agrega zeros para preservar shape.
- Parameter sharing: el mismo filtro se aplica en toda la imagen.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Canal | Una "capa" de la imagen: 1 en gris, 3 en RGB. |
| Filtro (kernel) | Tabla chica de pesos que se desliza sobre la entrada. |
| Feature map | Mapa que dice dónde respondió un filtro. |
| Stride | Cuántas posiciones avanza el filtro cada vez. |
| Padding | Ceros agregados alrededor de la entrada. |
| Campo receptivo | Zona de la imagen original que influye en una salida. |

**Recorrido de la lección:** el problema → la intuición → una convolución a mano → tamaños de salida → parámetros → diagnóstico → práctica.

### 1. El problema

Una imagen RGB de 32×32 son 3.072 números. Si una capa densa la transforma en 32 mapas de 32×32, necesita 100.696.064 parámetros. Además, trata cada píxel como una columna sin vecinos: lo que aprende sobre un borde arriba a la izquierda no le sirve abajo a la derecha.

### 2. La intuición

Pensá en una lupa con una plantilla dibujada, por ejemplo "oscuro a la izquierda, claro a la derecha". La pasás por toda la foto y anotás en cada lugar cuánto se parece lo que ves a la plantilla. La plantilla es el **filtro**; la hoja de anotaciones es el **feature map**. La red aprende qué plantillas le conviene usar.

Dos ideas sostienen todo: **localidad** (cada salida mira solo un vecindario) y **pesos compartidos** (la misma plantilla en todas las posiciones). Como consecuencia, si el objeto se corre, la respuesta se corre con él: eso se llama *equivarianza* a la traslación. La convolución sola no es *invariante*: el mapa sí cambia, se desplaza.

### 3. Una convolución a mano

La imagen es de 5×5, oscura en las dos primeras columnas (0) y clara en las otras tres (10). El filtro 3×3 resta la columna izquierda a la derecha.

![Imagen 5x5 con un borde vertical, filtro 3x3 y feature map 3x3 resultante](img/convolucion.svg)

1. Apoyá el filtro arriba a la izquierda. La ventana tiene columnas `0, 0, 10`.
2. Multiplicá posición por posición y sumá: cada fila aporta `-1·0 + 0·0 + 1·10 = 10`; las tres filas dan **30**.
3. Corré una columna: la ventana es `0, 10, 10`, otra vez **30**.
4. Corré otra: `10, 10, 10`, y `-10 + 10 = 0`. No hay borde.

El mapa queda `[30, 30, 0]` en cada fila: el filtro "se enciende" donde hay un borde vertical. En rigor las librerías calculan una correlación cruzada (no dan vuelta el filtro); como los pesos se aprenden, no cambia nada.

Con varios canales, cada filtro tiene profundidad igual a la cantidad de canales de entrada: un filtro 3×3 sobre RGB es un bloque 3×3×3 y produce **un** mapa.

### 4. El mismo ejemplo en código

```python
import numpy as np

imagen = np.zeros((5, 5))
imagen[:, 2:] = 10.0                          # borde vertical
filtro = np.array([[-1.0, 0.0, 1.0]] * 3)     # derecha menos izquierda

def conv2d(x, k, stride=1, pad=0):
    x = np.pad(x, pad)                        # ceros alrededor
    K = k.shape[0]
    H = (x.shape[0] - K) // stride + 1        # cuántas posiciones entran
    W = (x.shape[1] - K) // stride + 1
    salida = np.zeros((H, W))
    for i in range(H):
        for j in range(W):
            ventana = x[i * stride:i * stride + K, j * stride:j * stride + K]
            salida[i, j] = np.sum(ventana * k)   # mismos pesos en cada posición
    return salida

print(conv2d(imagen, filtro))
print(conv2d(imagen, filtro, pad=1))                   # conserva 5x5
print(conv2d(imagen, filtro, stride=2, pad=1).shape)   # reduce a 3x3
```

Mirá la salida con `pad=1`: en el borde derecho aparecen valores negativos, porque los ceros del padding crean un "borde" artificial.

### 5. El tamaño de la salida

La fórmula es `H' = ⌊(H − K + 2P) / S⌋ + 1`. El redondeo hacia abajo importa: si la última ventana no entra, se descarta.

| H | K | P | S | H' |
|---|---|---|---|---|
| 28 | 3 | 0 | 1 | 26 |
| 28 | 3 | 1 | 1 | 28 |
| 28 | 3 | 1 | 2 | 14 |
| 28 | 5 | 0 | 1 | 24 |

En Keras, `padding='same'` conserva el tamaño solo con `stride=1`; en general la salida es `⌈H / S⌉`.

### 6. Parámetros y campo receptivo

Una capa convolucional tiene `K·K·C_in·C_out + C_out` parámetros. No dependen del alto ni del ancho de la imagen.

```python
conv = 3 * 3 * 3 * 32 + 32
densa = (32 * 32 * 3) * (32 * 32 * 32) + 32 * 32 * 32
print(conv, densa)                        # 896 100696064

def campo_receptivo(capas):               # capas = [(kernel, stride), ...]
    campo, salto = 1, 1
    for k, s in capas:
        campo += (k - 1) * salto
        salto *= s
    return campo

print(campo_receptivo([(3, 1), (3, 1)]))          # 5
print(campo_receptivo([(3, 1), (3, 1), (3, 1)]))  # 7
```

![Crecimiento del campo receptivo al apilar capas 3x3 con stride 1](img/campo-receptivo.svg)

Apilar capas hace que las salidas profundas vean regiones cada vez mayores. Por eso suele observarse que las primeras capas responden a bordes y colores, y las posteriores a combinaciones más complejas.

Un matiz sobre el homework: los pesos compartidos abaratan **las capas convolucionales**, no necesariamente la red completa. La CNN propuesta, con `padding='valid'`, tiene 225.034 parámetros, y 204.928 están en la capa densa posterior a `Flatten`. El MLP `128 → 64 → 10` tiene 109.386.

### 7. Diagnóstico, uso y puente

- **Error de dimensiones:** falta el eje de canales.
- **La salida se achica hasta desaparecer:** muchas capas `valid` o strides.
- **Parámetros disparados:** mirá `model.summary()`; casi siempre es `Flatten` + `Dense`.
- **Cuándo usar convoluciones:** datos con vecindad significativa (imágenes, audio, series). En una tabla donde el orden de las columnas es arbitrario no aportan esa ventaja.

En la **clase 129** vas a reducir los mapas con *pooling*, que no aprende pesos.

### Practicá antes de los ejercicios

1. ¿Qué salida da `H=32, K=5, P=0, S=1`?
2. ¿Cuántos parámetros tiene `Conv2D(64, 3)` sobre 32 canales?
3. Si duplicás el alto y el ancho de la imagen, ¿cambia la cantidad de parámetros de la convolución?
4. ¿Qué diferencia hay entre equivarianza e invariancia?

**Respuestas**

1. `32 − 5 + 1 = 28`.
2. `3·3·32·64 + 64 = 18.496`.
3. No. Cambian el tamaño del mapa y el costo de cómputo.
4. Equivariante: si la entrada se corre, la salida se corre. Invariante: la salida no cambia.

### Ideas para llevarte

- Un filtro es un detector que se reutiliza en todas las posiciones.
- Cada filtro mira todos los canales de entrada y produce un mapa.
- `H' = ⌊(H − K + 2P) / S⌋ + 1`.
- Convolución: equivariante, no invariante.
- El costo en parámetros suele esconderse en las capas densas finales.

## 📖 Definiciones y características

- **Filter / kernel**: matriz pequeña (3×3, 5×5) de pesos aprendibles.
- **Feature map**: salida de aplicar un filtro a toda la imagen. Una capa con 32 filtros produce 32 feature maps.
- **Stride**: cuántos píxeles se mueve el filtro entre aplicaciones. 1 = denso; 2 = subsampling.
- **`padding='same'`**: agrega zeros; con stride 1, la salida tiene la misma altura/ancho que la entrada.
- **`padding='valid'`**: sin padding. Salida más chica.
- **Receptive field**: porción de la imagen original que afecta una neurona específica del feature map.

## 📂 Dataset / recursos

- MNIST / Fashion-MNIST (1 canal) o CIFAR-10 (3 canales).
- Librerías: `tensorflow`, `keras`, `matplotlib`.

## 🧪 Ejercicios

1. **Conv básica**: `Conv2D(8, 3, padding='same', activation='relu')(input_28x28x1)`. Verificar shape de salida: `(batch, 28, 28, 8)`.
2. **Conteo parámetros**: para `Conv2D(32, kernel_size=5)` aplicado a entrada `(28, 28, 1)`, calcular params (`5*5*1*32 + 32 = 832`).
3. **Stride 2**: `Conv2D(32, 3, strides=2, padding='same')(x)`. Shape de salida: `(batch, H/2, W/2, 32)`.
4. **Visualizar feature maps**: entrenar una mini-CNN en MNIST; tomar las activaciones intermedias para una imagen y visualizar.
5. **Filtros aprendidos**: visualizar `model.layers[0].kernel.numpy()` para los primeros filtros. Para CIFAR, suelen verse bordes/colores básicos.

## 📝 Homework verificable

Mini-CNN para Fashion-MNIST:

1. `Conv(32, 3) → MaxPool(2) → Conv(64, 3) → MaxPool(2) → Flatten → Dense(128) → Dense(10)`.
2. Entrenar y reportar accuracy.
3. Visualizar feature maps de la primera Conv para 3 imágenes test.
4. Calcular # parámetros total y compararlo con un MLP equivalente en tamaño (`Dense(128) → Dense(64) → Dense(10)` sin Conv).

**Criterio de aceptación**: accuracy de la CNN ≥ 0.91 (mejor que MLP); reportar los parámetros de ambos, separando capas convolucionales y densas (con `padding='valid'` la CNN suma 225.034 y el MLP 109.386: la CNN completa no es más chica).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Input shape error `expected ndim=4, got ndim=3` | Olvidaste el canal: MNIST viene `(60000, 28, 28)`, hace falta `(60000, 28, 28, 1)`. **Fix**: `x = x[..., np.newaxis]` o `x.reshape((-1, 28, 28, 1))`. |
| Conv2D + Dense sin `Flatten` o `GlobalAveragePooling2D` en el medio | Dense espera 2D. **Fix**: agregá `Flatten()` o `GlobalAveragePooling2D()` antes del primer Dense. |
| `padding='valid'` con muchas capas → shape se vuelve 0 | Cada conv reduce. **Fix**: usar `'same'` por default. |
| Stride alto pierde información | `strides=4` con `kernel=3` salta píxeles. **Fix**: alternar conv (stride 1) + pool (stride 2). |
| Filtros aprendidos no se ven nada | Inicialización mala o modelo no entrenado. **Fix**: entrenar al menos unas épocas, verificar accuracy. |

## ❓ Preguntas frecuentes

**❓ ¿Cuántos filtros?**

Empieza chico y duplicá al profundizar. Patrón estándar: 32 → 64 → 128 → 256.

**❓ ¿Kernel 3×3 o 5×5?**

3×3 es default moderno (VGG, ResNet). Dos 3×3 apilados tienen el mismo receptive field que 5×5 con menos parámetros.

**❓ ¿`stride` o `MaxPool` para downsampling?**

Tradicionalmente MaxPool. ResNet moderno usa stride 2 en Convs y elimina pooling intermedio. Ambos funcionan.

**❓ ¿Conv1D para series, Conv3D para video?**

Sí. `Conv1D` para secuencias temporales (clase 138, WaveNet). `Conv3D` para video (T × H × W × C).

**❓ ¿Convs vs Transformers en visión?**

CNN domina en visión clásica (eficiente, buen prior espacial). ViT (Vision Transformer) supera con datasets muy grandes (>10M imágenes). ConvNeXt (2022) recuperó terreno para CNN. Ver clase 143 (Transformers).

## 🔗 Referencias

- Géron, **cap. 14** — *Deep Computer Vision Using Convolutional Neural Networks*.
- LeCun et al. (1998), *Gradient-based learning applied to document recognition* — LeNet, paper canónico.
- [Keras Conv2D](https://keras.io/api/layers/convolution_layers/convolution2d/).
- [CS231n CNN notes](https://cs231n.github.io/convolutional-networks/) — referencia clásica de Stanford.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-128-capas-convolucionales-filtros-feature-maps-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-128-capas-convolucionales-filtros-feature-maps-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 129 — Pooling](../129-pooling/README.md)
