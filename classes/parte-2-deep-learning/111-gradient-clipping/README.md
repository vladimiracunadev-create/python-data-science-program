# Clase 111 — Gradient clipping

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 11** § *Gradient Clipping* + Pascanu, Mikolov & Bengio (2013). ⏱️ Duración estimada: **45 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Aplicar **gradient clipping** —limitar la norma o el valor de los gradientes antes de actualizar pesos— como protección contra exploding gradients, especialmente crítico en **RNN/LSTM** (clases 135 y 137) y en entrenamiento de **LLMs**. Diferenciar `clipnorm` (por tensor, preserva la dirección de cada uno), `global_clipnorm` (preserva la dirección completa) y `clipvalue` (clipea por elemento).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Configurar clipping en cualquier optimizer Keras: `Adam(clipnorm=1.0)` o `Adam(clipvalue=0.5)`.
- Saber cuándo `clipnorm` es preferible (default moderno): preserva dirección del gradiente.
- Implementar clipping manual en custom training loop con `tf.clip_by_global_norm`.
- Detectar exploding monitoreando la norma del gradiente.
- Reconocer que en Transformers de LLM, `clipnorm=1.0` es estándar.

## 🗺️ Temas

- Exploding revisitado: ¿qué pasa cuando `||grad||` crece exponencialmente?
- `clipnorm`: si `||g|| > c`, escalar `g ← g · c/||g||`. Preserva dirección.
- `clipvalue`: `g_i ← clip(g_i, -c, +c)` por elemento. Cambia dirección.
- Global norm vs per-variable: `clip_by_global_norm` mira el norm del tensor concatenado de todos los pesos.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Gradiente | Vector que indica hacia dónde y cuánto corregir los pesos. |
| Norma | El largo de ese vector: `√(g₁² + g₂² + …)`. |
| Clipping | Recortar el gradiente antes de usarlo. |
| Umbral (`c`) | El tamaño máximo permitido. |
| Tensor | Un arreglo de pesos de una capa (una matriz o un vector). |

**Recorrido de la lección:** el problema → la intuición → a mano → por tensor o global → un acantilado → diagnóstico → práctica.

### 1. El problema

El paso básico de entrenamiento es `w ← w − η·g`. Si en un lote raro el gradiente es enorme, un solo paso puede mandar los pesos lejos de todo lo aprendido, y a veces terminar en `nan`. La normalización de la [clase 110](../110-batch-normalization-layer-normalization/README.md) estabiliza la señal, pero los picos de gradiente siguen siendo posibles, sobre todo en redes recurrentes.

### 2. La intuición

Es el limitador de velocidad de un auto: no decide adónde vas, solo impide que un pisotón al acelerador te haga salir del camino. Mientras manejás despacio, ni se nota.

### 3. A mano

Gradiente `g = (30, 4)` y umbral `c = 1`.

**Por norma:** `‖g‖ = √(900 + 16) ≈ 30.27`. Como supera `1`, se multiplica todo por `1/30.27`: queda `(0.991, 0.132)`. Misma dirección, largo `1`.

**Por valor:** cada componente se limita al intervalo `[−1, 1]`: queda `(1, 1)`. El ángulo pasa de `7.6°` a `45°`.

![Comparación entre clipping por norma y por valor](img/norma-vs-valor.svg)

El clipping por valor solo toca las componentes que **superan** el umbral; las chicas quedan intactas. Justamente por eso puede torcer la dirección.

### 4. Por tensor o global

Con varios tensores hay otra decisión. Supongamos dos gradientes, `(6, 8)` y `(0.3, 0.4)`.

- **Norma global:** se mide todo junto (`10.01`) y todo se multiplica por el mismo factor. Resultado: `(0.599, 0.799)` y `(0.03, 0.04)`. Se conserva la proporción entre capas y la dirección completa.
- **Por tensor:** cada uno se recorta por separado. Resultado: `(0.6, 0.8)` y `(0.3, 0.4)`. El segundo no se tocó, así que cambió la relación entre capas.

Ojo con los nombres en Keras: `clipnorm` es **por tensor** y `global_clipnorm` es la versión global. No se ejecuta en esta lección:

```text
Adam(learning_rate=1e-3, global_clipnorm=1.0)   # norma global
Adam(learning_rate=1e-3, clipnorm=1.0)          # cada tensor por separado
Adam(learning_rate=1e-3, clipvalue=0.5)         # cada componente
```

En un loop propio, `tf.clip_by_global_norm(grads, 1.0)` devuelve los gradientes recortados y la norma original.

### 5. Código: las tres formas y un acantilado

La última parte simula un costo con una pendiente suave que, a partir de `w = 3`, se vuelve muy empinado.

```python
import numpy as np

def por_norma(g, c):
    norma = np.linalg.norm(g)
    return g * min(1.0, c / norma)

def por_valor(g, c):
    return np.clip(g, -c, c)

g = np.array([30.0, 4.0])
for nombre, r in [("original", g), ("por norma", por_norma(g, 1.0)), ("por valor", por_valor(g, 1.0))]:
    angulo = np.degrees(np.arctan2(r[1], r[0]))
    print(f"{nombre:9s} {r.round(3)}  norma {np.linalg.norm(r):.3f}  ángulo {angulo:.1f}°")

# norma global (todos los tensores juntos) contra norma por tensor
grads = [np.array([6.0, 8.0]), np.array([0.3, 0.4])]
global_ = np.sqrt(sum(np.sum(t**2) for t in grads))
print("norma global:", round(float(global_), 3))
print("global     :", [(t * min(1, 1 / global_)).round(3).tolist() for t in grads])
print("por tensor :", [por_norma(t, 1.0).round(3).tolist() for t in grads])

# un "acantilado": costo casi plano que de golpe se vuelve muy empinado
def gradiente(w):
    return -0.5 if w < 3 else 40.0 * (w - 3) - 0.5

for c in [None, 1.0]:
    w, historia = 0.0, []
    for paso in range(40):
        d = gradiente(w)
        if c is not None:
            d = float(np.clip(d, -c, c))   # con un solo parámetro, norma = valor absoluto
        w -= 0.5 * d
        historia.append(w)
    print("clip" if c else "sin clip", "mínimo:", round(min(historia), 2),
          "máximo:", round(max(historia), 2), "final:", round(w, 2))
```

![Trayectoria del parámetro con y sin clipping](img/acantilado.svg)

Sin clipping, al caer en la zona empinada (`w = 3.25`) el gradiente vale `9.5` y el paso lanza el parámetro hasta `−1.5`: pierde buena parte del avance. Con clipping, el retroceso es de `0.5` y el parámetro se queda oscilando cerca del mínimo, entre `2.75` y `3.25`. La oscilación sigue porque el learning rate no cambió: el clipping limita el daño, no afina el paso.

### 6. Diagnóstico

1. **Registrá la norma global antes de recortar.** Sin ese dato es difícil elegir `c`.
2. **Elegí `c` mirando la distribución:** que actúe sobre los picos, no sobre el paso típico.
3. **Si recorta en casi todos los pasos**, revisá learning rate, inicialización y datos.
4. **Si ya hay `nan` en el gradiente**, recortar no lo arregla: buscá su origen (divisiones por cero, logaritmos de cero, overflow).

Un detalle: si medís la norma global después de recortar con norma global, no va a superar `c`. Con `clipnorm` por tensor, sí puede superarlo.

### 7. Cuándo usarlo y qué sigue

Es muy común en RNNs y Transformers, y barato como red de seguridad. En MLPs o CNNs pequeñas y bien normalizadas puede no activarse nunca. No sirve contra el vanishing: solo achica. En la [clase 112](../112-transfer-learning-unsupervised-pretraining/README.md) vas a reutilizar redes ya entrenadas, donde controlar el tamaño de los pasos también es clave.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Recortá `(3, 4)` por norma con `c = 1`.
2. Recortá `(3, 0.2)` por valor con `c = 1`.
3. ¿El clipping por norma cambia un gradiente de norma `0.4` si `c = 1`?
4. ¿Qué opción de Keras preserva la dirección del gradiente completo?

**Respuestas**

1. La norma es `5`: queda `(0.6, 0.8)`.
2. `(1, 0.2)`.
3. No: solo actúa cuando se supera el umbral.
4. `global_clipnorm`.

### Ideas para llevarte

- El clipping limita el tamaño del paso ante gradientes grandes.
- Por norma conserva la dirección; por valor puede cambiarla.
- En Keras, `clipnorm` y `global_clipnorm` no son lo mismo.
- Es una protección, no un reemplazo de un learning rate adecuado.

## 📖 Definiciones y características

- **Gradient clipping**: limitar el tamaño del gradiente antes de aplicarlo.
- **`clipnorm`**: norma L2 máxima de **cada** tensor de gradiente en Keras. Si excede, se reescala ese tensor. Para la norma global está `global_clipnorm`.
- **`clipvalue`**: máximo valor absoluto por elemento.
- **Global norm**: `||g||₂` calculado sobre todos los gradientes concatenados como un solo vector.
- **`tf.clip_by_global_norm(grads, clip_norm=1.0)`**: API moderna para clipping en custom loops.

## 📂 Dataset / recursos

- Fashion-MNIST + un MLP propenso a exploding (LR alto + sin BN).
- Librerías: `tensorflow`, `keras`.

## 🧪 Ejercicios

1. **Forzar exploding**: entrenar MLP con `Adam(lr=10.0)` sobre Fashion-MNIST. `loss = nan` rápido.
2. **Clipping al rescate**: repetir con `Adam(lr=10.0, clipnorm=1.0)`. Verificar que no explota (aunque sigue malo el LR — clipping no es solución a LR mal calibrado, solo a explosión).
3. **`clipnorm` vs `clipvalue`**: comparar las dos con LR razonable. Para problemas estables son ~equivalentes; diferencias aparecen en patrones específicos.
4. **Custom loop**: implementar el paso con `gradients = tape.gradient(loss, model.trainable_variables); gradients, _ = tf.clip_by_global_norm(gradients, 1.0); optimizer.apply_gradients(...)`.
5. **Monitoreo**: graficar `||grad||` por step. Verificar que no excede el `clipnorm` configurado.

## 📝 Homework verificable

Reentrenar el modelo del ejercicio anterior con LR razonable + `clipnorm=1.0` como práctica estándar:

1. MLP `[300, 100]` Fashion-MNIST.
2. `Adam(learning_rate=1e-3, clipnorm=1.0)`.
3. Graficar la norma del gradiente en cada step (custom loop o callback).
4. Verificar que la norma global recortada no supera 1.0 (usá `global_clipnorm` o `tf.clip_by_global_norm`; con `clipnorm` el límite es por tensor).

**Criterio de aceptación**: el modelo entrena estable (val_accuracy ≥ 0.87) y la norma del gradiente está acotada como esperado.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `clipnorm=0.01` y modelo no aprende | Clipping muy agresivo enmascara gradientes legítimos. **Fix**: subir a 1.0 o 5.0. |
| Configuro `clipvalue` y cambia la dirección del paso | Las componentes sobre el umbral se recortan y las chicas quedan igual. **Fix**: preferir clipping por norma. |
| Custom loop sin clipping → `loss=nan` ocasional en RNN | Sin clipping RNN explota. **Fix**: `tf.clip_by_global_norm(grads, 5.0)` como mínimo en RNN. |
| Cliping pasa pero el problema es otro (LR mal) | Clipping no arregla LR mal calibrado. **Diagnóstico**: si después de clipping el modelo no mejora, bajar LR. |
| `clipnorm` y `clipvalue` simultáneamente | Combinarlos vuelve difícil interpretar el recorte. **Fix**: usar uno. |

## ❓ Preguntas frecuentes

**❓ ¿`clipnorm=1` o `clipnorm=5`?**

`1.0` para Transformers/LLMs (estándar). `5.0` para RNN/LSTM clásicos. Para MLPs/CNNs con BN, en general no hace falta clipping; un default de `1.0` no hace daño.

**❓ ¿Clipping deteriora el modelo final?**

Si el clipping nunca se activa (rara vez sobrepasás), no hace nada. Si se activa todo el tiempo, es una banda-aid sobre un problema más serio. Ideal: `clipnorm` por si las moscas pero no debería gatillarse seguido.

**❓ ¿Cuándo monitorear la norma del gradiente?**

Siempre que entrenes algo nuevo / no probado. Es el indicador más rápido de exploding/vanishing.

**❓ ¿GradientTape global vs por variable?**

Global norm (`clip_by_global_norm`) suele ser preferible: trata el conjunto de pesos como un vector único. Per-variable distorsiona la dirección.

**❓ ¿Por qué en LLMs es tan importante?**

Transformers profundos + sequences largas → gradientes pueden ser muy heterogéneos. `clipnorm=1.0` y `Adam(beta1=0.9, beta2=0.95)` son la receta default de modelos como GPT-3 entrenados desde cero.

## 🔗 Referencias

- Géron, **cap. 11** — *Gradient Clipping*.
- Pascanu, Mikolov & Bengio (2013), *On the difficulty of training recurrent neural networks*, ICML.
- [`tf.clip_by_global_norm`](https://www.tensorflow.org/api_docs/python/tf/clip_by_global_norm).
- [Keras Optimizer base — `clipnorm`/`clipvalue`/`global_clipnorm`](https://keras.io/api/optimizers/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-111-gradient-clipping-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-111-gradient-clipping-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 112 — Transfer learning, unsupervised pretraining](../112-transfer-learning-unsupervised-pretraining/README.md)
