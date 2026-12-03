# Clase 112 — Transfer learning, unsupervised pretraining

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 11** § *Reusing Pretrained Layers*. ⏱️ Duración estimada: **70 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Aplicar **transfer learning** — el patrón dominante en producción cuando hay pocos datos: tomar un modelo preentrenado (ImageNet para visión, BERT/GPT para texto), reemplazar la cabeza, **congelar** las capas base, fine-tunear la cabeza, y opcionalmente **descongelar gradualmente** para una segunda fase con LR muy bajo. Conocer **unsupervised pretraining** como hermano histórico (autoencoders, contrastive learning).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Cargar un modelo preentrenado: `keras.applications.MobileNetV3Small(weights='imagenet', include_top=False)`.
- Congelar capas: `base.trainable = False`.
- Construir un modelo nuevo con la base + un head custom (`GlobalAveragePooling2D + Dense`).
- Fine-tunear en dos etapas: (a) solo head con LR normal, (b) toda la red con LR 10× más bajo.
- Reconocer cuándo NO usar transfer (dataset muy distinto al de origen).

## 🗺️ Temas

- Por qué funciona: las capas tempranas aprenden features generales (bordes, texturas); las tardías son task-specific.
- Pipeline estándar: load → freeze → new head → fit → unfreeze → fit con LR bajo.
- LR diferencial: capas tempranas más bajo (`1e-5`), capas tardías más alto (`1e-3`).
- Unsupervised pretraining: autoencoders (clase 156), contrastive (SimCLR, MoCo, CLIP).
- Self-supervised: cómo BERT/GPT se pre-entrenan sin labels (masked LM / autoregressive).

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Modelo base | Red ya entrenada de la que reutilizás las capas. |
| Cabeza | Las capas finales, propias de tu tarea. |
| Congelar | No actualizar esos pesos durante el entrenamiento. |
| Fine-tuning | Descongelar y seguir entrenando con pasos pequeños. |
| Tarea de origen y de destino | Donde se preentrenó y donde querés usarlo. |

**Recorrido de la lección:** el problema → la intuición → una cuenta → las dos etapas → experimento → diagnóstico → práctica.

### 1. El problema

Una red grande tiene muchísimos pesos y vos tenés, quizá, unas decenas de ejemplos etiquetados. Entrenada desde cero, tiende a memorizar. Pero parte de lo que necesita aprender (bordes en imágenes, gramática en texto) puede haberlo aprendido ya otra red con muchos más datos.

### 2. La intuición

Quien ya toca la guitarra aprende el bajo mucho más rápido que alguien que nunca tocó nada: reutiliza ritmo y oído, y solo practica lo nuevo. En cambio, esa experiencia ayuda poco para aprender a nadar.

### 3. Una cuenta

Supongamos una capa que lleva 100 entradas a 5 valores, seguida de un clasificador binario. Desde cero, una regresión logística sobre las 100 columnas ajusta `101` parámetros. Si la capa de 100 a 5 ya viene entrenada y congelada, la cabeza ajusta solo `6`: cinco pesos y un sesgo. Con 20 ejemplos, estimar 6 números es mucho más razonable que estimar 101.

La condición es que esos 5 valores contengan lo que tu tarea necesita.

### 4. Las dos etapas

![Etapa con la base congelada y etapa de ajuste fino](img/dos-etapas.svg)

1. **Feature extraction:** base congelada, entrenás la cabeza. La cabeza nueva empieza al azar y sus gradientes iniciales podrían dañar la base si no estuviera congelada.
2. **Fine-tuning:** descongelás una parte o todo, y seguís con un learning rate mucho menor. Es opcional: con muy pocos datos puede empeorar.

Elegí cada decisión con un conjunto de validación, no con el test.

### 5. El experimento

Con datos sintéticos podemos controlar qué comparten las tareas. Las entradas tienen 100 columnas, pero detrás hay 5 factores ocultos. En el origen hay 5.000 ejemplos y 20 objetivos que dependen de esos factores. La base es una capa lineal de 5 neuronas.

Después comparamos dos tareas de destino: una **relacionada** (usa los mismos factores) y otra **no relacionada** (usa una dirección perpendicular a ellos).

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPRegressor

rng = np.random.default_rng(0)
B = np.linalg.qr(rng.standard_normal((100, 5)))[0]   # 5 factores ocultos en 100 columnas

def datos(n):
    X = rng.standard_normal((n, 100))
    return X, X @ B                                   # entradas y factores

# origen: muchos ejemplos y 20 tareas que dependen de los mismos 5 factores
X_src, Z_src = datos(5000)
Y_src = Z_src @ rng.standard_normal((5, 20))
base = MLPRegressor(hidden_layer_sizes=(5,), activation="identity",
                    max_iter=500, random_state=0).fit(X_src, Y_src)

def extraer(X):
    return X @ base.coefs_[0] + base.intercepts_[0]    # capa congelada

# destino: tareas nuevas, una que usa esos factores y otra que no
X_test, Z_test = datos(4000)
w = rng.standard_normal(5)
u = rng.standard_normal(100)
u -= B @ (B.T @ u)                                    # dirección ajena a los factores
tareas = {"relacionada": B @ w, "no relacionada": u}

for nombre, direccion in tareas.items():
    for n in [20, 100, 1000]:
        crudo, transfer = [], []
        for _ in range(10):
            X, _z = datos(n)
            y = X @ direccion > 0
            y_test = X_test @ direccion > 0
            crudo.append(LogisticRegression(max_iter=2000).fit(X, y).score(X_test, y_test))
            m = LogisticRegression(max_iter=2000).fit(extraer(X), y)
            transfer.append(m.score(extraer(X_test), y_test))
        print(f"{nombre:15s} n={n:4d}  desde cero: {np.mean(crudo):.3f}  "
              f"transfer: {np.mean(transfer):.3f}")
```

| Etiquetas | Relacionada: desde cero | Relacionada: transfer | No relacionada: desde cero | No relacionada: transfer |
|---|---|---|---|---|
| 20 | `0.594` | `0.897` | `0.594` | `0.499` |
| 100 | `0.733` | `0.965` | `0.749` | `0.496` |
| 1000 | `0.949` | `0.994` | `0.950` | `0.502` |

![Accuracy desde cero y con transfer en las dos tareas](img/cuando-ayuda.svg)

En la tarea relacionada, transfer con 20 etiquetas llega a `0.897`, mucho más que desde cero (`0.594`). En la no relacionada queda en `0.50`, como tirar una moneda: la base descartó justo la información necesaria, y más etiquetas no la recuperan mientras siga congelada. Es un caso extremo, armado a propósito; en la práctica el parecido entre tareas es cuestión de grado.

Esto muestra solo la primera etapa: no hay fine-tuning.

### Con un modelo real

En Keras (requiere descargar pesos; no se ejecuta en esta lección):

```text
base = keras.applications.EfficientNetB0(weights="imagenet", include_top=False)
base.trainable = False
inputs = keras.Input((224, 224, 3))
x = base(inputs, training=False)          # BatchNorm de la base en modo inferencia
x = keras.layers.GlobalAveragePooling2D()(x)
outputs = keras.layers.Dense(n_clases, activation="softmax")(x)
```

Cada modelo espera su propio preprocesamiento: leé su documentación. Después de cambiar `trainable`, volvé a compilar.

### ¿Y el preentrenamiento no supervisado?

Si no hay un modelo adecuado pero sí muchos datos **sin etiquetas**, se puede preentrenar con un objetivo sacado de los propios datos: reconstruir la entrada (autoencoders) o predecir partes ocultas (como BERT). Después se reutiliza la base igual que arriba.

### 6. Diagnóstico

1. **Transfer rinde como el azar:** revisá el preprocesamiento antes de culpar al modelo.
2. **El fine-tuning empeora:** learning rate demasiado alto o demasiadas capas descongeladas.
3. **Train alto, validación baja:** más congelamiento, más datos o augmentation.
4. **Compará siempre** contra un modelo simple entrenado desde cero.

### 7. Cuándo usarlo y qué sigue

Conviene con pocas etiquetas y una tarea de origen parecida. Conviene menos si los datos son muy distintos. Antes de usar un modelo, revisá su licencia. En la [clase 113](../113-optimizadores-momentum-nesterov-adagrad-rmsprop-adam-adamw/README.md) vas a ver los optimizadores con los que se hacen ambas etapas.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Por qué se congela la base en la primera etapa?
2. Al descongelar, ¿usás un learning rate mayor o menor?
3. En el experimento, ¿por qué más etiquetas no ayudan a la tarea no relacionada?
4. Tenés muchos datos sin etiquetas y muy pocos etiquetados. ¿Qué probás?

**Respuestas**

1. Para no dañar lo aprendido con los gradientes de una cabeza todavía al azar.
2. Mucho menor.
3. Porque la capa congelada no deja pasar la información que la tarea necesita.
4. Preentrenamiento no supervisado y después una cabeza supervisada.

### Ideas para llevarte

- Transfer reutiliza representaciones, no respuestas.
- Primero la cabeza; después, si validación lo justifica, fine-tuning.
- Su valor depende de cuánto se parecen las tareas.
- Puede perjudicar: compará siempre contra una línea base.

## 📖 Definiciones y características

- **Transfer learning**: reusar pesos preentrenados en una tarea como punto de partida para otra.
- **Feature extraction**: usar el modelo base como extractor fijo (`trainable=False`) y entrenar solo la cabeza.
- **Fine-tuning**: descongelar (parte o todo) el modelo base y continuar entrenando con LR bajo.
- **Catastrophic forgetting**: si descongelás y usás LR alto, el modelo "olvida" lo aprendido. Por eso LR bajo en fine-tuning.
- **Frozen / Trainable**: `layer.trainable = False` excluye los pesos del backprop.
- **Self-supervised**: pre-entrenar con un objetivo derivado de los propios datos (predecir palabra masked, contrastar augmentaciones).

## 📂 Dataset / recursos

- **Visión**: dataset chico de 2-5 clases (perros/gatos, flores). `tf.keras.utils.image_dataset_from_directory`.
- **Modelo base**: `MobileNetV3Small` o `EfficientNetB0` (más liviano que ResNet50).
- Librerías: `tensorflow`, `keras`, `keras.applications`.

## 🧪 Ejercicios

1. **Carga**: `base = MobileNetV3Small(weights='imagenet', include_top=False, input_shape=(224,224,3)); base.trainable = False`.
2. **Modelo completo**: `model = Sequential([base, GlobalAveragePooling2D(), Dropout(0.2), Dense(num_classes, activation='softmax')])`.
3. **Etapa 1**: compilar con `Adam(1e-3)` y entrenar 10 épocas. Reportar accuracy.
4. **Etapa 2**: `base.trainable = True` y recompilar con `Adam(1e-5)`. Entrenar 10 épocas más. Verificar mejora.
5. **Sin transfer**: entrenar la misma arquitectura desde cero (`weights=None`). Comparar cuántas épocas necesita para igualar accuracy de transfer (con un dataset chico es habitual que no lo iguale).

## 📝 Homework verificable

Clasificación de un dataset propio de imágenes (≥ 3 clases, ≥ 100 imágenes por clase):

1. Pipeline con `image_dataset_from_directory` + `augmentation` (RandomFlip, RandomRotation).
2. Transfer learning con EfficientNetB0.
3. Reportar accuracy de las dos etapas (frozen y unfreeze).
4. Comparar contra entrenar desde cero.

**Criterio de aceptación**: la etapa 2 (unfreeze + LR bajo) debe mejorar la etapa 1 por ≥ 2 pp; el modelo desde cero queda al menos 10 pp por debajo.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Olvido `base.trainable = False` y la etapa 1 va lentísima | Está entrenando millones de params. **Fix**: congelar antes de la primera `fit`. |
| Recompilar entre etapas pero `trainable` cambia sin `compile()` | El cambio de `trainable` requiere recompilar. **Fix**: `model.compile(...)` después de tocar `trainable`. |
| Imágenes en `[0, 255]` cuando el modelo espera `[-1, 1]` | Cada familia espera algo distinto (EfficientNet y MobileNetV3 de Keras incluyen el reescalado y reciben `[0, 255]`). **Fix**: revisar la documentación y usar su `preprocess_input`. |
| Al descongelar la base, BatchNorm vuelve a actualizar sus estadísticas | En Keras, `trainable=False` deja BN en modo inferencia, pero al descongelar eso se pierde. **Fix**: pasar `training=False` al base durante fine-tuning controlado, o congelar BN explícitamente. |
| Catastrophic forgetting | LR demasiado alto al descongelar. **Fix**: 10-100× más bajo que en etapa 1. |

## ❓ Preguntas frecuentes

**❓ ¿Cuántas imágenes mínimas para transfer learning?**

Para fine-tuning: 100-500 por clase. Para feature extraction (solo head): incluso 20-50 por clase puede funcionar.

**❓ ¿Qué modelo base elijo?**

Empezá con `MobileNetV3Small` o `EfficientNetB0` (chicos, rápidos). Si necesitás más capacidad y tenés GPU, `EfficientNetB3`-`B5` o `ConvNeXt`.

**❓ ¿Cuántas capas descongelo?**

Empezá con todo descongelado + LR bajo. Si overfittea, congelar las primeras N capas (las más genéricas).

**❓ ¿Transfer funciona para datos médicos / satelitales?**

Sí, pero menos: las features de ImageNet son menos relevantes. Aún así, suele superar entrenar desde cero. Para datasets muy específicos, considerar pretraining con **MAE** o **SimCLR** sobre los datos propios.

**❓ ¿Y para texto?**

Misma idea: cargar `bert-base` o `distilbert` desde Hugging Face (clase 145), agregar head, fine-tunear. Estándar industrial.

## 🔗 Referencias

- Géron, **cap. 11** — *Reusing Pretrained Layers*.
- [Keras Applications](https://keras.io/api/applications/) — catálogo de modelos preentrenados.
- Pan & Yang (2010), *A Survey on Transfer Learning*, IEEE TKDE.
- Chen et al. (2020), *A Simple Framework for Contrastive Learning of Visual Representations (SimCLR)*, ICML.
- He et al. (2022), *Masked Autoencoders Are Scalable Vision Learners (MAE)*, CVPR.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-112-transfer-learning-unsupervised-pretraining-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-112-transfer-learning-unsupervised-pretraining-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 113 — Optimizadores: Momentum, Nesterov, AdaGrad, RMSProp, Adam, AdamW (+ Lion, Sophia)](../113-optimizadores-momentum-nesterov-adagrad-rmsprop-adam-adamw/README.md)
