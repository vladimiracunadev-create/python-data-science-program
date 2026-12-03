# Clase 113 — Optimizadores: Momentum, Nesterov, AdaGrad, RMSProp, Adam, AdamW (+ Lion, Sophia)

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 11** § *Faster Optimizers* + papers Lion (Chen et al. 2023), Sophia (Liu et al. 2023). ⏱️ Duración estimada: **80 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Conocer la **evolución de los optimizadores** —SGD → Momentum → Nesterov → AdaGrad → RMSProp → Adam → AdamW— entendiendo qué problema resuelve cada uno. Aplicar los **optimizadores 2023+ (Lion, Sophia)** que se proponen como alternativas a Adam en el entrenamiento de modelos grandes. Saber elegir según contexto (Adam para casi todo, SGD+momentum para visión clásica, Lion como alternativa a probar en LLMs).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Explicar la fórmula de cada uno: SGD (`w ← w - η·g`), Momentum (acumulación), Nesterov (lookahead), Adam (mom 1er + 2do orden).
- Diferenciar Adam vs **AdamW** — la corrección de weight decay que Loshchilov & Hutter (2019) demostraron esencial.
- Usar Lion (`tf.keras.optimizers.Lion` en Keras 3+) con LR 3-10× más bajo que Adam.
- Reconocer cuándo SGD+Momentum supera a Adam: visión clásica con datasets grandes (ImageNet), donde el modelo final generaliza mejor.
- Inspeccionar y entender los hiperparámetros `beta_1`, `beta_2`, `epsilon`, `weight_decay`.

## 🗺️ Temas

- SGD vanilla y por qué es lento en cañones (zigzaguea).
- Momentum (Polyak 1964): acelera en direcciones consistentes.
- Nesterov (1983): "miro hacia adelante" antes de calcular gradiente.
- AdaGrad: tasa adaptativa por parámetro; bueno para sparse data, malo para LR que decae a 0.
- RMSProp (Hinton, sin publicar): suaviza AdaGrad con EMA.
- Adam (Kingma & Ba 2014): Momentum + RMSProp = caballito industrial.
- AdamW (Loshchilov & Hutter 2019): weight decay separado del gradiente.
- **Complemento moderno**: Lion (Chen et al. 2023, signo en lugar de gradient adaptive), Sophia (Liu et al. 2023, Hessian aproximada).


## 📌 Versión profundizada — 2026

El tema moderno que vivía como complemento dentro de esta clase ahora tiene clase propia dedicada con patrón completo, ejercicios y homework:

- 👉 [Clase 114 — Optimizadores modernos: Lion, Sophia, Schedule-Free](../114-optimizadores-modernos-lion-sophia/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Optimizador | La regla que convierte gradientes en cambios de pesos. |
| Learning rate (`η`) | El tamaño base del paso. |
| Momento | Un acumulado de gradientes pasados. |
| Paso adaptativo | Cada peso recibe un paso de distinto tamaño. |
| Weight decay | Encoger un poco los pesos en cada paso. |

**Recorrido de la lección:** el problema → la intuición → momentum a mano → adaptativos → comparación → AdamW → práctica.

### 1. El problema

SGD usa `w ← w − η·g`: un mismo `η` para todos los pesos y sin memoria. Si el costo es un valle estrecho (muy empinado en una dirección, casi plano en otra), un `η` grande rebota entre las paredes y uno chico avanza muy lento por el fondo.

### 2. La intuición

**Momentum** es una pelota pesada: acumula velocidad si la pendiente apunta siempre para el mismo lado y amortigua los empujones que se alternan. Los **adaptativos** son zapatos distintos para cada dirección: pasos cortos donde el terreno es empinado, largos donde es plano.

### 3. Momentum a mano

`v ← β·v + g` y `w ← w − η·v`. Con `β = 0.9` y un gradiente constante igual a `1`:

| Paso | `v` |
|---|---|
| 1 | `1` |
| 2 | `1.9` |
| 3 | `2.71` |

El límite es `1/(1 − 0.9) = 10`: en una dirección consistente los pasos terminan siendo hasta 10 veces mayores. Por eso, al agregar momentum, a menudo hay que **bajar** `η`.

![Primeros veinte pasos de SGD y momentum en un valle estrecho](img/trayectorias.svg)

**Nesterov** hace algo parecido, pero mide el gradiente en el punto al que la inercia está por llevarlo, y así corrige antes.

### 4. Los adaptativos

- **AdaGrad:** acumula `s ← s + g²` y divide el paso por `√s`. Como `s` nunca baja, el factor de cada paso solo se achica.
- **RMSProp:** reemplaza la suma por un promedio móvil, que olvida el pasado lejano.
- **Adam:** combina un promedio de gradientes (`m`) con uno de cuadrados (`s`). Como arrancan en cero, los corrige dividiendo por `1 − β^t`.

En el primer paso de Adam, `m̂ = g` y `ŝ = g²`, así que cada peso se mueve aproximadamente `η`, tanto si su gradiente es `10` como si es `0.001`.

### 5. Comparación en código

El costo es `½·(w₁² + 50·w₂²)`, partiendo de `(10, 1)`, donde vale `75`.

```python
import numpy as np

CURVATURA = np.array([1.0, 50.0])      # valle: una dirección 50 veces más empinada

def costo(w):
    return 0.5 * np.sum(CURVATURA * w**2)

def optimizar(nombre, lr, pasos=100):
    w = np.array([10.0, 1.0])
    m, s = np.zeros(2), np.zeros(2)
    for t in range(1, pasos + 1):
        mirar = w - lr * 0.9 * m if nombre == "nesterov" else w
        g = CURVATURA * mirar
        if nombre == "sgd":
            paso = g
        elif nombre in ("momentum", "nesterov"):
            m = 0.9 * m + g
            paso = m
        elif nombre == "adagrad":
            s += g**2
            paso = g / (np.sqrt(s) + 1e-7)
        elif nombre == "rmsprop":
            s = 0.9 * s + 0.1 * g**2
            paso = g / (np.sqrt(s) + 1e-7)
        elif nombre == "adam":
            m = 0.9 * m + 0.1 * g
            s = 0.999 * s + 0.001 * g**2
            paso = (m / (1 - 0.9**t)) / (np.sqrt(s / (1 - 0.999**t)) + 1e-7)
        w = w - lr * paso
    return costo(w)

print("costo inicial:", costo(np.array([10.0, 1.0])))
for nombre, lr in [("sgd", 0.03), ("momentum", 0.01), ("nesterov", 0.01),
                   ("adagrad", 1.0), ("rmsprop", 0.1), ("adam", 0.3)]:
    print(f"{nombre:8s} lr={lr:<5} costo tras 100 pasos: {optimizar(nombre, lr):.2e}")

# Adam con L2 contra AdamW: un paso, dos pesos iguales con gradientes muy distintos
w = np.array([1.0, 1.0])
g = np.array([10.0, 0.001])
lr, wd = 0.1, 0.1
def adam_paso1(g):
    return g / (np.abs(g) + 1e-7)       # en t=1, m̂ = g y ŝ = g²
print("Adam sin decay :", (w - lr * adam_paso1(g)).round(4))
print("Adam + L2      :", (w - lr * adam_paso1(g + wd * w)).round(4))
print("AdamW          :", (w - lr * adam_paso1(g) - lr * wd * w).round(4))
```

| Optimizador (`η`) | Costo tras 100 pasos |
|---|---|
| SGD (0.03) | `1.13e-01` |
| Momentum (0.01) | `5.56e-04` |
| Nesterov (0.01) | `9.45e-06` |
| AdaGrad (1.0) | `3.75e-02` |
| RMSProp (0.1) | `3.98e-01` |
| Adam (0.3) | `1.38e-03` |

![Evolución del costo con SGD, momentum y Adam](img/costo.svg)

**No leas esta tabla como un ranking.** Cada `η` se eligió a mano, sin búsqueda, y el problema tiene dos parámetros y no tiene ruido de lotes. Sí muestra cómo la memoria acelera en un valle estrecho. Para comparar de verdad hay que ajustar el learning rate de cada uno.

### AdamW: dónde se aplica el decay

Con **L2**, el término `wd·w` se suma al gradiente y después pasa por la división adaptativa. Con **AdamW**, el encogimiento `η·wd·w` se aplica aparte.

El código lo muestra con dos pesos iguales a `1` y gradientes `10` y `0.001`, con `η = wd = 0.1`:

| Variante | Pesos después de un paso |
|---|---|
| Adam sin decay | `0.9, 0.9` |
| Adam + L2 | `0.9, 0.9` |
| AdamW | `0.89, 0.89` |

En ese primer paso, la normalización de Adam borra por completo el efecto de L2. AdamW sí encoge los pesos. En SGD sin momentum, en cambio, L2 y weight decay coinciden si se ajusta el coeficiente.

En Keras (no se ejecuta en esta lección):

```text
SGD(learning_rate=1e-2, momentum=0.9, nesterov=True)
Adam(learning_rate=1e-3)
AdamW(learning_rate=1e-3, weight_decay=1e-2)
Lion(learning_rate=1e-4)
```

Las fórmulas pueden variar entre librerías: no copies hiperparámetros sin revisar la documentación.

### 6. Diagnóstico

1. **Diverge o aparece `nan`:** bajá `η`.
2. **Avanza muy lento:** subí `η` o agregá momentum.
3. **Oscila al final:** usá un schedule ([clase 115](../115-learning-rate-scheduling/README.md)).
4. **Cambiaste de optimizador:** volvé a buscar el learning rate.

### 7. Cuándo usar cada uno y qué sigue

Adam o AdamW son un buen punto de partida. SGD con momentum y un buen schedule es una alternativa fuerte en visión, si podés dedicar tiempo a ajustarlo. La [clase 114](../114-optimizadores-modernos-lion-sophia/README.md) presenta Lion, Sophia y Schedule-Free.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con `β = 0.9` y gradientes `1` y luego `−1`, ¿cuánto vale `v` en cada paso?
2. ¿Por qué AdaGrad puede frenarse demasiado?
3. ¿Cuánto se mueve aproximadamente un peso en el primer paso de Adam con `η = 0.001`?
4. ¿En qué se diferencia AdamW de Adam con L2?

**Respuestas**

1. `1` y `0.9·1 − 1 = −0.1`.
2. Porque el acumulado de cuadrados solo crece.
3. Cerca de `0.001`, si el gradiente no es casi cero.
4. El decay se aplica fuera de la normalización adaptativa.

### Ideas para llevarte

- Momentum agrega memoria; los adaptativos agregan escala por peso.
- Adam combina las dos cosas.
- AdamW separa el weight decay del gradiente.
- El learning rate se ajusta por optimizador y por problema.

## 📖 Definiciones y características

- **SGD**: `w ← w - η · g`. La base.
- **Momentum**: `v ← β·v + g; w ← w - η·v`. β típicamente 0.9.
- **Nesterov**: como momentum, pero calcula el gradiente en el punto adelantado.
- **AdaGrad**: `s += g²; w ← w - η·g/√s`. LR efectivo decrece para parámetros frecuentes.
- **RMSProp**: como AdaGrad pero con EMA: `s ← β·s + (1-β)·g²`.
- **Adam**: combina momentum (1er momento) + RMSProp (2do momento) + bias correction.
- **AdamW**: aplica weight decay como una operación separada del gradiente (decoupled), no como L2.
- **Lion**: gradient sign + momentum. Menos memoria.
- **`beta_1`**: decay del primer momento (default 0.9).
- **`beta_2`**: decay del segundo momento (default 0.999 Adam / 0.99 Lion).
- **`epsilon`**: estabilidad numérica del √. Default 1e-7. En LLMs a veces 1e-8 / 1e-5.
- **`weight_decay`**: en AdamW, el coeficiente de "tirar pesos hacia 0" — no equivale a L2 en optimizadores adaptativos.

## 📂 Dataset / recursos

- Fashion-MNIST + un modelo razonable.
- Librerías: `tensorflow`, `keras` (Lion incluido en Keras 3+).

## 🧪 Ejercicios

1. **Comparar 5 optimizadores**: SGD(0.01), SGD+Momentum(0.9), Adam(1e-3), AdamW(1e-3, wd=1e-2), Lion(1e-4, wd=0.1). Mismo modelo, mismo dataset, 20 épocas. Graficar val_loss.
2. **Tuning del LR**: para Adam y Lion, hacer un sweep de LR ∈ `[1e-5, 1e-2]` log. Encontrar el LR óptimo de cada uno. Verificar que el de Lion es ~5× más chico.
3. **AdamW vs Adam con L2**: comparar Adam + `keras.regularizers.L2(1e-2)` en cada capa vs AdamW con `weight_decay=1e-2`. AdamW gana en val_loss.
4. **Inspección de buffer**: imprimir `optimizer.variables`. Adam tiene `m` y `v` por parámetro; Lion solo `m`. Verificar memoria total.
5. **LR alto + Momentum**: comparar SGD y SGD+Momentum(0.9) con LR=0.1. Momentum agranda el paso efectivo, así que puede requerir un LR menor.

## 📝 Homework verificable

Sobre Fashion-MNIST + un MLP `[300, 100, 10]`:

1. Encontrar el LR óptimo para 3 optimizadores: SGD, AdamW, Lion (sweep de 5 valores cada uno).
2. Con el LR óptimo, entrenar 30 épocas y reportar val_accuracy.
3. Comparar wall time y memoria.

**Criterio de aceptación**: AdamW debe igualar o superar a Adam por ≥ 0.3 pp en val_accuracy; Lion con buen LR debe ser competitivo y consumir menos memoria del optimizer.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Cambiar de Adam a Lion sin cambiar LR | Lion necesita LR mucho más chico. **Fix**: dividir LR de Adam por 3-10. |
| Adam con `weight_decay` en Keras viejo | Lo aplica como L2 (mal). **Fix**: usar `AdamW`. |
| SGD plano sin schedule en redes profundas | Convergencia lentísima. **Fix**: SGD + Momentum + LR schedule (clase 115). |
| `epsilon=1e-7` produce inestabilidad en bf16 | Para mixed precision en LLMs, `epsilon=1e-5` o `1e-4`. |
| Asumir que Adam es siempre mejor | En visión clásica con suficiente data, SGD+Momentum+cosine generaliza mejor. **Fix**: probar ambos. |

## ❓ Preguntas frecuentes

**❓ ¿Adam o AdamW por default?**

**AdamW siempre que uses weight decay**. Adam con `weight_decay > 0` está mal implementado en muchos frameworks antiguos.

**❓ ¿Lion en producción ya?**

Está disponible en Keras desde la versión 3 y sus autores reportan resultados en modelos grandes. Validalo en tu problema antes de adoptarlo.

**❓ ¿Cuándo SGD gana a Adam?**

Cuando podés permitirte LR + momentum + cosine schedule bien tuneados, sobre datasets grandes (ImageNet). El modelo final puede generalizar mejor, pero requiere más tuning.

**❓ ¿`epsilon` cuándo lo toco?**

Casi nunca con fp32. En mixed precision (bf16/fp16), subir a `1e-4` para estabilidad.

**❓ ¿`beta_2` por qué 0.999 en Adam y 0.99 en Lion?**

Adam el 2do momento debe ser estable (decay muy lento). Lion no tiene 2do momento: `beta_1` mezcla `m` con `g` para calcular el signo del paso y `beta_2` actualiza el momento que se guarda.

## 🔗 Referencias

- Géron, **cap. 11** — *Faster Optimizers*.
- Kingma & Ba (2014), *Adam*, ICLR.
- Loshchilov & Hutter (2019), *Decoupled Weight Decay Regularization (AdamW)*, ICLR.
- Chen et al. (2023), *Symbolic Discovery of Optimization Algorithms (Lion)*, NeurIPS.
- Liu et al. (2023), *Sophia: A Scalable Stochastic Second-order Optimizer*.
- [Keras optimizers](https://keras.io/api/optimizers/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-113-optimizadores-momentum-nesterov-adagrad-rmsprop-adam-adamw-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-113-optimizadores-momentum-nesterov-adagrad-rmsprop-adam-adamw-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 114 — Optimizadores modernos: Lion, Sophia, Schedule-Free](../114-optimizadores-modernos-lion-sophia/README.md)
