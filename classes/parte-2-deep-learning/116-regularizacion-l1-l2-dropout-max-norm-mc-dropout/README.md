# Clase 116 — Regularización: L1/L2, dropout, max-norm, MC dropout (+ Stochastic Depth, DropPath)

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 11** § *Regularization* + Huang et al. (2016) *Deep Networks with Stochastic Depth*. ⏱️ Duración estimada: **80 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Conocer las técnicas de **regularización en DL** —L1/L2, **dropout** (Srivastava et al. 2014), max-norm, **MC dropout** para incertidumbre— y las técnicas modernas que se usan en arquitecturas profundas (ResNets, ViT, Transformers): **Stochastic Depth**, **DropPath** y **LayerDrop**.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Aplicar `keras.regularizers.l1(...)`, `l2(...)`, `l1_l2(...)` en una capa.
- Aplicar `Dropout(rate=0.5)` y entender qué hace en train vs en inference (default desactivado).
- Implementar **Monte Carlo dropout** (`Dropout(0.5)` activo en inference → predicciones diferentes → incertidumbre).
- Aplicar **Stochastic Depth** en una ResNet: dropear bloques residuales completos al azar durante training.
- Aplicar **DropPath** (estándar en ViT, Swin Transformer, ConvNeXt).

## 🗺️ Temas

- L1/L2 como penalización en la loss. `λ` típicamente 1e-4 a 1e-2.
- Dropout: enmascarar fracción `r` de las activaciones por batch.
- Inverted dropout: en inference no se hace nada porque train ya escala por `1/(1-r)`.
- Max-norm constraint: `||w|| ≤ c` por neurona después de cada update.
- MC Dropout (Gal & Ghahramani 2016): incertidumbre bayesiana aproximada.
- **Complemento moderno**: Stochastic Depth, DropPath (= Stochastic Depth aplicado a paths de attention/FFN), LayerDrop (Fan et al. 2020).


## 📌 Versión profundizada — 2026

El tema moderno que vivía como complemento dentro de esta clase ahora tiene clase propia dedicada con patrón completo, ejercicios y homework:

- 👉 [Clase 117 — Regularización moderna: Stochastic Depth, DropPath, LayerDrop](../117-stochastic-depth-droppath-layerdrop/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Sobreajuste | El modelo aprende el ruido del train y falla en datos nuevos. |
| Regularizar | Poner un freno para que no pueda memorizar tan fácil. |
| Norma de un vector | Su "largo": `√(w₁² + w₂² + …)`. |
| Dropout | Apagar activaciones al azar durante el entrenamiento. |
| Incertidumbre | Cuánto varía la respuesta ante perturbaciones del modelo. |

**Recorrido de la lección:** el problema → penalizar pesos → max-norm → dropout → MC dropout → diagnóstico → práctica.

### 1. El problema

Una red grande puede recordar cada ejemplo. La señal típica es una accuracy de train mucho mayor que la de validación.

Pensá en un equipo de trabajo. Si siempre resuelve la misma persona estrella, el resto deja de aprender. **Dropout** hace faltar gente al azar para que el equipo no dependa de nadie. **L1 y L2** cobran un impuesto por usar pesos grandes. **Max-norm** pone un tope.

### 2. Penalizaciones y tope, a mano

Con pesos `w = [3, -4]` y `λ = 0.1`:

- **L1:** `λ·(3 + 4) = 0.7`. Su derivada es `±λ`: empuja con la misma fuerza a pesos grandes y chicos, y por eso puede llevarlos a cero.
- **L2:** `λ·(9 + 16) = 2.5`. Su derivada es `2λw = [0.6, -0.8]`: castiga más al peso grande y rara vez deja un cero exacto.
- **Max-norm** con `c = 1`: la norma es `5`, así que se reescala a `w · 1/5 = [0.6, -0.8]`. No suma nada a la loss; se aplica después de cada actualización.

Con SGD simple, L2 y weight decay se pueden hacer equivalentes ajustando `λ`. Con Adam no: el gradiente de L2 pasa por la normalización adaptativa. AdamW separa el decay para evitarlo.

![Efecto de L1, L2 y max-norm sobre un vector de pesos](img/penalizaciones.svg)

### 3. Dropout invertido

Con tasa `r = 0.5` y activaciones `[2, 4, 6, 8]`:

1. Sortear una máscara, por ejemplo `[1, 0, 1, 0]`.
2. Apagar: `[2, 0, 6, 0]`.
3. Escalar las que sobreviven por `1/(1 - r) = 2`: `[4, 0, 12, 0]`.

El escalado hace que el **valor esperado** de cada activación no cambie. Por eso en inferencia no se hace nada.

```python
import numpy as np

w = np.array([3.0, -4.0])
lam, c = 0.1, 1.0
print("L1", round(float(lam * np.abs(w).sum()), 2), "L2", round(float(lam * np.sum(w**2)), 2))
print("max-norm", w * min(1.0, c / np.linalg.norm(w)))

def dropout(a, r, rng, training):
    if not training:
        return a                          # en inferencia pasa igual
    mascara = rng.random(a.shape) >= r    # True = sobrevive
    return a * mascara / (1 - r)          # compensa lo apagado

rng = np.random.default_rng(0)
a = np.array([2.0, 4.0, 6.0, 8.0])
print("un sorteo:", dropout(a, 0.5, rng, True))
muestras = np.stack([dropout(a, 0.5, rng, True) for _ in range(20000)])
print("promedio:", muestras.mean(axis=0).round(1))
```

El promedio queda muy cerca de las activaciones originales.

### 4. MC dropout: varias opiniones del mismo modelo

Si dejás dropout **activo al predecir** y repetís muchas veces, obtenés una distribución. La media es la predicción; el desvío, una señal de incertidumbre. Aquí usamos una sola capa de juguete con pesos fijos:

```python
pesos = np.array([1.5, -2.0, 1.0, 0.5, -0.5, 2.0])

def predecir_mc(x, n=1000, r=0.3, semilla=1):
    rng = np.random.default_rng(semilla)
    p = []
    for _ in range(n):
        z = dropout(x, r, rng, True) @ pesos
        p.append(1 / (1 + np.exp(-z)))      # sigmoide
    return np.array(p)

claro = np.array([2.0, -1.0, 1.0, 1.0, 0.0, 1.0])
dudoso = np.array([1.0, 1.0, 0.5, 0.0, 0.0, 0.1])
for nombre, x in [("claro", claro), ("dudoso", dudoso)]:
    p = predecir_mc(x)
    print(nombre, "media", p.mean().round(3), "desvío", p.std().round(3))
```

![Distribución de 1000 predicciones MC dropout para una entrada clara y otra dudosa](img/mc-dropout.svg)

El ejemplo dudoso tiene predicciones mucho más repartidas. Esa dispersión **no es una probabilidad de error calibrada**: sirve para ordenar casos y revisar los más inestables.

En Keras sería así (no ejecutado):

```text
x = keras.layers.Dense(256, activation="relu",
                       kernel_regularizer=keras.regularizers.l2(1e-4),
                       kernel_constraint=keras.constraints.max_norm(1.0))(x)
x = keras.layers.Dropout(0.3)(x)
...
muestras = [model(X, training=True) for _ in range(100)]   # MC dropout
```

`training=True` también pone BatchNorm en modo entrenamiento. Si el modelo la usa, activá solo las capas Dropout.

### 5. Diagnóstico y uso

- **Train y validación malos:** es subajuste; regularizar más suele empeorarlo.
- **Brecha grande:** probá una técnica por vez y medí.
- **La loss de train es mayor que la de validación:** puede ser normal, porque dropout está activo en train y L2 suma a la loss.
- **Predicciones que cambian solas:** quedó dropout activo.

Antes de regularizar más, considerá conseguir más datos o aumentarlos. MC dropout cuesta `n` pasadas por predicción: usalo cuando la incertidumbre cambie una decisión.

**Puente:** la **clase 117** lleva la idea de dropout a bloques y capas enteras.

### Practicá antes de los ejercicios

1. Con `r = 0.2`, ¿por cuánto se escala una activación que sobrevive?
2. ¿Qué hace max-norm con `c = 2` a un vector de norma 1.5?
3. ¿Cuál de L1 o L2 favorece pesos exactamente cero?
4. ¿Qué indica un desvío alto en MC dropout?

**Respuestas**

1. Por `1/0.8 = 1.25`.
2. Nada: ya cumple el límite.
3. L1.
4. Que la predicción depende mucho de qué unidades están activas: conviene revisarla.

### Ideas para llevarte

- Regularizar tiene sentido cuando hay sobreajuste.
- L1 y L2 penalizan; max-norm restringe.
- Dropout invertido mantiene el valor esperado.
- MC dropout aproxima incertidumbre, no la garantiza.
- Compará con validación, no con la loss de train.

## 📖 Definiciones y características

- **L1 regularization**: agrega `λ·Σ|w|` a la loss. Promueve sparsity.
- **L2 regularization (weight decay)**: agrega `λ·Σw²`. Mantiene pesos chicos. Equivale a weight decay con SGD simple, no con Adam.
- **Dropout**: enmascara fracción `r` de neuronas por batch. Forzar redundancia.
- **MC Dropout**: hacer N predicciones con dropout activo → distribución de predicciones → incertidumbre.
- **Max-norm**: constraint sobre la norma de los pesos por unidad.
- **Stochastic Depth**: dropear bloques residuales enteros durante training.
- **DropPath**: como Stochastic Depth pero para paths en transformer (attention o FFN).

## 📂 Dataset / recursos

- Fashion-MNIST + un MLP propenso a overfit.
- Librerías: `tensorflow`, `keras`, `matplotlib`.

## 🧪 Ejercicios

1. **Sin regularización**: entrenar un MLP grande (`[512, 256, 128]`) en Fashion-MNIST y observar overfitting (gap train/val ≥ 5 pp).
2. **L2**: agregar `kernel_regularizer=keras.regularizers.l2(1e-3)` a cada Dense. Comparar.
3. **Dropout**: agregar `Dropout(0.3)` entre Dense layers. Comparar.
4. **MC Dropout**: para 1 sample de test, hacer 100 predicciones con `model(x, training=True)`. Calcular `mean ± std` de las probabilidades. Interpretar la incertidumbre.
5. **Stochastic Depth simulado**: en un mini ResNet con 8 bloques, dropear cada bloque con prob 0.1 lineal. Comparar contra sin stochastic depth.

## 📝 Homework verificable

Sobre Fashion-MNIST con MLP `[512, 256, 128, 64]`:

1. Entrenar 4 versiones: sin regularización; L2(1e-3); Dropout(0.3); L2 + Dropout combinados.
2. Reportar train_acc y val_acc; calcular el gap.
3. Para el mejor modelo, hacer MC Dropout con 50 muestras sobre 5 imágenes ambiguas y reportar incertidumbre.

**Criterio de aceptación**: el modelo regularizado tiene gap train-val menor a 3 pp (vs ~6 pp del baseline) y val_acc igual o mejor. MC dropout debe asignar mayor std a las imágenes ambiguas.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Dropout en inferencia da resultados distintos cada vez | Pasaste `training=True` por error. **Fix**: en inference, `training=False` (default de `model.predict`). |
| L2 con `λ=1.0` y modelo no aprende | Penalización demasiado fuerte. **Fix**: `λ` típico 1e-4 a 1e-3. |
| Dropout(0.5) en la última capa antes de softmax | Distorsiona logits. **Fix**: dropout en capas ocultas; no justo antes de la softmax. |
| L2 + AdamW con weight_decay → doble penalización | Usar uno: AdamW(wd=...) **o** kernel_regularizer L2, no ambos. |
| Stochastic Depth con `p_i` constante en lugar de lineal | Funciona pero menos óptimo. **Fix**: `p_i = i/N · p_max`. |

## ❓ Preguntas frecuentes

**❓ ¿Dropout 0.5 siempre?**

`0.5` para capas Dense grandes. Para capas Conv: `0.1-0.2`. Para embeddings y attention en Transformers: `0.1`.

**❓ ¿BN ya regulariza, necesito dropout también?**

Depende. En CNNs/MLPs con BN, dropout a veces ya no aporta. En Transformers, sí (BN no se usa allí; LN + dropout + DropPath).

**❓ ¿MC Dropout es bayesiano "de verdad"?**

Aproxima un proceso gaussiano variacional. No es bayesiano riguroso pero es una excelente aproximación práctica para incertidumbre.

**❓ ¿Stochastic Depth en CNN no residual?**

No tiene sentido — Stochastic Depth necesita la skip connection para que dropear no rompa el forward.

**❓ ¿Cuánta dropout/droppath en ViT base?**

El ViT original usa dropout (0.1 en varios entrenamientos); DropPath en ViT se popularizó con recetas como DeiT (alrededor de 0.1). Para fine-tuning, suele bajarse a 0.0.

## 🔗 Referencias

- Géron, **cap. 11** — *Regularization Using Dropout*.
- Srivastava et al. (2014), *Dropout*, JMLR.
- Gal & Ghahramani (2016), *Dropout as a Bayesian Approximation*, ICML — MC dropout.
- Huang et al. (2016), *Deep Networks with Stochastic Depth*, ECCV.
- Fan et al. (2020), *Reducing Transformer Depth on Demand with Structured Dropout (LayerDrop)*.
- [Keras — capas de regularización](https://keras.io/api/layers/regularization_layers/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-116-regularizacion-l1-l2-dropout-max-norm-mc-dropout-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-116-regularizacion-l1-l2-dropout-max-norm-mc-dropout-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 117 — Regularización moderna: Stochastic Depth, DropPath, LayerDrop](../117-stochastic-depth-droppath-layerdrop/README.md)
