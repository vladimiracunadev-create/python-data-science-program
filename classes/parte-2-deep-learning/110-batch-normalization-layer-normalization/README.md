# Clase 110 — Batch Normalization, Layer Normalization

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 11** § *Batch Normalization*. ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Entender **BatchNorm** (Ioffe & Szegedy 2015) — la técnica que destrabó el entrenamiento de redes muy profundas estandarizando las activaciones en cada capa — y su variante **LayerNorm** (Ba, Kiros & Hinton 2016) — usada en Transformers y RNN porque no depende del batch. Saber dónde poner BN en la arquitectura, qué problemas tiene (batch chico, distribución entre train/inference) y cuándo preferir LN.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Aplicar `BatchNormalization()` antes o después de la activación (debate clásico — moderno: **antes** suele ser mejor para ReLU, **después** para GELU).
- Explicar qué hace BN en train (normaliza con stats del batch) vs inference (usa moving averages acumulados).
- Aplicar `LayerNormalization()` en RNN y Transformers; saber por qué allí BN falla.
- Reconocer las 3 variantes: BN, LN, GroupNorm (Wu & He 2018, para batch chico en visión).
- Diagnosticar el problema de "train-test mismatch" cuando el batch en inference es muy distinto al de train.

## 🗺️ Temas

- BN: `y = γ · (x - μ_batch)/σ_batch + β`. γ, β trainables.
- Beneficios: convergencia más rápida, regularización mild, permite LR más altos.
- BN en train vs inference: moving avg de `μ, σ` acumulados.
- LN: normaliza sobre los features de una sola muestra (no sobre el batch).
- GroupNorm: agrupa canales, normaliza dentro de cada grupo. Para batch chico (segmentación, detección).
- ¿Antes o después de la activación? Géron y la práctica moderna: **antes** funciona mejor con ReLU, **después** con GELU/Swish.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Normalizar | Restar la media y dividir por el desvío. |
| Lote (batch) | Las filas que se procesan juntas en un paso. |
| Feature | Una columna: una característica o una neurona de la capa. |
| `γ` y `β` | Escala y desplazamiento que la red aprende después de normalizar. |
| Inferencia | Usar el modelo ya entrenado para predecir. |

**Recorrido de la lección:** el problema → la intuición → a mano → código → train contra inferencia → diagnóstico → práctica.

### 1. El problema

Una buena inicialización cuida la escala **al empezar**. Durante el entrenamiento los pesos cambian, y con ellos la distribución de lo que recibe cada capa: puede correrse o crecer y llevar a las activaciones a zonas malas.

### 2. La intuición

Es como calificar exámenes de distinta dificultad: en vez de usar la nota cruda, la expresás como "cuántos desvíos por encima o debajo del promedio". La diferencia entre las dos técnicas es **contra quién te comparás**. BatchNorm compara cada feature con la misma feature de otros ejemplos del lote. LayerNorm compara cada valor con las demás features del mismo ejemplo.

![Qué celdas promedia BatchNorm y cuáles LayerNorm](img/ejes.svg)

### 3. A mano

Una columna con valores `[1, 2, 3]` en un lote de tres filas:

1. Media: `2`.
2. Varianza: `(1 + 0 + 1)/3 = 0.667`; desvío `0.816`.
3. Normalizado: `[−1.22, 0, 1.22]`.

Después se aplica `y = γ · x̂ + β`. Con `γ` y `β` aprendidos, la red puede elegir otra media y escala si le convienen. En el denominador se suma un `ε` pequeño para no dividir por cero.

### 4. Las dos en código

```python
import numpy as np

X = np.array([[1.0, 200.0, 3.0],
              [2.0, 220.0, 1.0],
              [3.0, 240.0, 8.0]])   # 3 muestras (filas), 3 features (columnas)

def normalizar(X, eje, eps=1e-5):
    mu = X.mean(axis=eje, keepdims=True)
    var = X.var(axis=eje, keepdims=True)
    return (X - mu) / np.sqrt(var + eps)

print("BatchNorm (por columna):")
print(normalizar(X, 0).round(2))
print("LayerNorm (por fila):")
print(normalizar(X, 1).round(2))

# BN depende de los vecinos del lote; LN no
otro = X.copy()
otro[1:] = [[10.0, 500.0, 2.0], [20.0, 900.0, 4.0]]   # cambio las filas 2 y 3
print("fila 1 con BN:", normalizar(X, 0)[0].round(2), "->", normalizar(otro, 0)[0].round(2))
print("fila 1 con LN:", normalizar(X, 1)[0].round(2), "->", normalizar(otro, 1)[0].round(2))

# promedio móvil: lo que BN usa en inferencia (convención de Keras para momentum)
rng = np.random.default_rng(0)
for momentum in [0.9, 0.99]:
    media = 0.0
    for paso in range(100):
        lote = rng.normal(5.0, 2.0, 32)
        media = momentum * media + (1 - momentum) * lote.mean()
    print(f"momentum {momentum}: media móvil tras 100 lotes = {media:.2f} (real: 5)")

print("lote de 1 con BN:", normalizar(X[:1], 0))
```

Tres resultados para mirar:

- La segunda columna (`200, 220, 240`) y la primera (`1, 2, 3`) quedan **iguales** con BatchNorm, `[−1.22, 0, 1.22]`: la escala original desaparece.
- Con LayerNorm, la columna grande domina cada fila: las tres quedan cercanas a `[−0.7, 1.41, −0.7]`. LayerNorm mezcla features, así que no reemplaza al escalado de las columnas de entrada.
- Al cambiar las filas 2 y 3, la fila 1 con BatchNorm pasa de `[−1.22, −1.22, −0.34]` a `[−1.2, −1.16, 0.0]`. Con LayerNorm **no cambia**.

### 5. Entrenamiento contra inferencia

Si al predecir BatchNorm usara las estadísticas del lote, la respuesta para un cliente dependería de quién más llegó en la misma consulta. Por eso, mientras entrena, guarda un promedio móvil de medias y varianzas, y en inferencia usa esos valores fijos.

En la convención de Keras, `media = momentum · media + (1 − momentum) · media_del_lote`. El código simula 100 lotes con media real `5`, partiendo de `0`:

| `momentum` | Estimación tras 100 lotes |
|---|---|
| 0.9 | `4.99` |
| 0.99 | `3.20` |

![Media móvil con momentum 0.9 y 0.99](img/media-movil.svg)

Un `momentum` alto da una estimación estable, pero lenta. Con pocos pasos de entrenamiento puede quedar lejos y las métricas de validación salen mucho peor que las de entrenamiento. En PyTorch, `momentum` se define al revés: es el peso del lote nuevo.

La última línea muestra el caso extremo: en una capa densa con un lote de **una** fila, cada valor es igual a su media y todo da cero.

En Keras (no se ejecuta en esta lección):

```text
Dense(128, use_bias=False)      # el sesgo sobra: BatchNorm ya tiene beta
BatchNormalization()
Activation("relu")
```

### 6. Diagnóstico

1. **Train bien, validación mala:** revisá las estadísticas móviles y que los lotes de entrenamiento sean representativos.
2. **Loss muy ruidosa:** el lote puede ser demasiado chico para estimar media y varianza; probá LayerNorm o GroupNorm.
3. **Loop manual:** pasá `training=True` al entrenar y `training=False` al evaluar.
4. **Fine-tuning:** decidí explícitamente si las estadísticas se actualizan ([clase 112](../112-transfer-learning-unsupervised-pretraining/README.md)).

### 7. Cuándo usar cada una y qué sigue

BatchNorm es habitual en CNNs y MLPs con lotes razonablemente grandes. LayerNorm es la elección usual en Transformers y redes recurrentes, porque no depende de los otros ejemplos ni de promedios móviles. La normalización estabiliza el forward, pero no garantiza que ningún gradiente explote: para eso está la [clase 111](../111-gradient-clipping/README.md).

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Normalizá la columna `[10, 20]` (sin `ε`).
2. ¿Cuál de las dos da la misma salida para un ejemplo sin importar el resto del lote?
3. ¿Qué usa BatchNorm al predecir?
4. ¿Para qué sirven `γ` y `β`?

**Respuestas**

1. Media `15`, desvío `5`: `[−1, 1]`.
2. LayerNorm.
3. Los promedios móviles de media y varianza acumulados en entrenamiento.
4. Para que la red pueda reescalar y desplazar el resultado según le convenga.

### Ideas para llevarte

- BatchNorm normaliza por columna; LayerNorm, por fila.
- BatchNorm se comporta distinto al entrenar y al predecir.
- Con lotes muy chicos, BatchNorm es poco confiable.
- `momentum` controla la velocidad del promedio móvil, y su convención cambia entre librerías.

## 📖 Definiciones y características

- **BatchNorm**: normaliza cada feature usando la media y varianza del **batch actual** durante training.
- **γ (scale), β (shift)**: parámetros learnables que permiten al modelo deshacer la normalización si necesita.
- **Moving averages**: durante training, mantiene EMAs de `μ, σ`. En inference usa esos valores fijos.
- **LayerNorm**: normaliza sobre **features de una sola muestra**, independiente del batch. Default en NLP/Transformers.
- **GroupNorm**: agrupa N canales y normaliza dentro de cada grupo. Funciona con batch_size=1.
- **InstanceNorm**: como BN pero por sample individual (estilo style transfer).

## 📂 Dataset / recursos

- Fashion-MNIST + un modelo profundo (`[512, 256, 128, 64, 10]`).
- Librerías: `tensorflow`, `keras`.

## 🧪 Ejercicios

1. **BN vs sin BN**: entrenar el mismo MLP con y sin BN. Comparar curvas de val_loss y tiempo hasta llegar a accuracy 0.85.
2. **¿Antes o después de la activación?**: probar las dos variantes (`Dense → BN → ReLU` vs `Dense → ReLU → BN`). Comparar.
3. **Inference mode**: entrenar con BN, cambiar a `training=False`, predecir un batch y comparar con `training=True`. Las predicciones cambian (correcto).
4. **Batch chico**: forzar `batch_size=4` y entrenar con BN. Observar inestabilidad. Cambiar a `LayerNormalization` y verificar que se estabiliza.
5. **LayerNorm en RNN**: aplicar `keras.layers.LSTM` con `recurrent_activation` y un `LayerNormalization` previo. Útil como anticipo de Transformers.

## 📝 Homework verificable

Sobre MLP `[512, 256, 128, 64, 10]` en Fashion-MNIST:

1. Entrenar 3 versiones: sin norm, con BN, con LN.
2. Reportar val_accuracy + épocas hasta `val_loss < 0.4`.
3. Entrenar BN con `batch_size=128` y luego inferir batch por batch de tamaño 1. Verificar que el accuracy no se rompe (gracias a moving averages).

**Criterio de aceptación**: BN debe acelerar la convergencia ≥ 30 % (menos épocas para mismo loss); LN debe ser estable también pero típicamente algo peor en MLP feedforward.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| BN en `batch_size=1` → entrenamiento inestable | μ del batch es la muestra misma → σ=0. **Fix**: GroupNorm o LayerNorm. |
| Métricas en val muy distintas de train para el mismo modelo | Las stats de BN en inference son distintas (moving avg) de las de train. **Diagnóstico**: pasar `training=True` en val también y ver si converge. **Fix**: más pasos de entrenamiento o `momentum` más bajo en Keras para que los promedios converjan antes; lotes más grandes y representativos. |
| Olvidar pasar `training=True/False` en custom training loop | Por default es `False` → BN usa moving avg incluso en training → no aprende. **Fix**: `model(x, training=True)`. |
| BN en una RNN | Las estadísticas cambian con la longitud de secuencia → inestable. **Fix**: LayerNorm. |
| Aplicar BN a la última capa antes de softmax | Generalmente innecesario y a veces dañino (los logits estaban diseñados para ser interpretables). **Fix**: BN en capas ocultas, no en la salida. |

## ❓ Preguntas frecuentes

**❓ ¿BN reemplaza dropout?**

Parcialmente. BN tiene efecto regularizador mild (el ruido del batch). En CNNs/MLPs profundos suele alcanzar; en Transformers se usa LN + dropout juntos.

**❓ ¿LN o BN en Transformers?**

LN siempre. BN falla porque (a) batch chico es común, (b) longitudes variables rompen las estadísticas.

**❓ ¿Por qué LN no es default también en CNN?**

Empíricamente BN gana en visión (los canales se benefician de stats compartidos). LN gana en NLP donde el orden temporal importa más.

**❓ ¿`fused=True` qué hace?**

Es un argumento de `tf.keras` 2.x que pedía una implementación fusionada. No lo uses sin verificar que tu versión lo admita.

**❓ ¿Cuánto cuesta BN en cómputo?**

Casi gratis en GPU (ops elementwise + pocas reducciones). En CPU es notable pero negligible en práctica.

## 🔗 Referencias

- Géron, **cap. 11** — *Batch Normalization*.
- Ioffe & Szegedy (2015), *Batch Normalization*, ICML.
- Ba, Kiros & Hinton (2016), *Layer Normalization*.
- Wu & He (2018), *Group Normalization*, ECCV.
- Santurkar et al. (2018), *How Does Batch Normalization Help Optimization?*, NeurIPS — explicación moderna.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-110-batch-normalization-layer-normalization-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-110-batch-normalization-layer-normalization-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 111 — Gradient clipping](../111-gradient-clipping/README.md)
