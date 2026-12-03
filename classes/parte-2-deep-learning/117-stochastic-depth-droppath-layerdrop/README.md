# Clase 117 — Regularización moderna: Stochastic Depth, DropPath, LayerDrop

> Parte: **2 — Deep Learning** · Fuente: Huang et al. (2016) Stochastic Depth + Fan et al. (2020) LayerDrop + DropPath en ViT/Swin/ConvNeXt. ⏱️ Duración estimada: **70 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Aplicar **regularización por paths/bloques** —más allá del dropout clásico— en arquitecturas profundas modernas (ResNet, ViT, ConvNeXt, Swin Transformer). Cubrir **Stochastic Depth** (drop bloque residual), **DropPath** (drop path en transformer), **LayerDrop** (drop layer completa). Beneficio doble: regularización + reducción de cómputo durante training.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Aplicar `torchvision.ops.StochasticDepth`, `DropPath` de `timm` o una capa custom (en Keras) en bloques residuales.
- Diseñar **rate lineal por profundidad**: capa 0 → 0.0, capa N → 0.2.
- Aplicar **LayerDrop** durante pretraining para permitir inference con menos capas.
- Diferenciar Dropout (neurona) vs Stochastic Depth (bloque) vs LayerDrop (layer).
- Reconocer el speedup de training: 25 % más rápido en ResNet-110 (Huang 2016).

## 🗺️ Temas

- Dropout clásico vs Stochastic Depth.
- DropPath = Stochastic Depth para Transformers.
- Rate lineal: `p_i = i/N · p_max`.
- LayerDrop para compresión de Transformers.
- Combinaciones: Dropout + DropPath + Label Smoothing.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Bloque residual | `y = x + b(x)`: la entrada pasa directo y el bloque agrega una corrección. |
| Stochastic Depth | Saltear la corrección `b(x)` al azar durante el entrenamiento. |
| `p` | Probabilidad de **descartar** el bloque. |
| DropPath | La misma operación, nombre habitual en Transformers. |
| LayerDrop | Saltear capas de un Transformer, pensando en podar después. |

**Recorrido de la lección:** el problema → la intuición → un bloque a mano → el schedule lineal → código → diagnóstico → práctica.

### 1. El problema

En redes muy profundas, muchos bloques pueden terminar coadaptados o redundantes, y entrenarlos todos es caro. Dropout apaga activaciones sueltas; aquí queremos apagar **caminos enteros**.

Imaginá una cadena de revisores de un texto. El texto siempre pasa; cada revisor agrega correcciones. Si a veces falta alguno, los demás no pueden depender de él. La conexión residual es lo que permite que el texto siga circulando aunque falte un revisor.

### 2. Un bloque a mano

Con `x = 10`, `b(x) = 2` y `p = 0.2`, hay dos convenciones.

**Paper original (Huang 2016):**

- Train: sale `12` (probabilidad 0.8) o `10` (probabilidad 0.2).
- Inferencia: `x + (1 - p)·b(x) = 10 + 1.6 = 11.6`.

**Escalado en train (como dropout invertido):**

- Train: sale `10 + 2/0.8 = 12.5` o `10`.
- Inferencia: `12`, sin cambios.

En ambas, el promedio de train coincide con la salida de inferencia: `0.8·12 + 0.2·10 = 11.6` y `0.8·12.5 + 0.2·10 = 12`. Mezclar las convenciones introduce un sesgo.

### 3. Cuánto descartar en cada profundidad

El schedule lineal usa `p_i = i/N · p_max`. Con `N = 8` y `p_max = 0.2`: `0.025, 0.05, …, 0.2`. Los primeros bloques extraen información básica que todos los siguientes necesitan, así que casi no se tocan.

La cantidad esperada de bloques activos es `Σ(1 - p_i) = 8 - 0.9 = 7.1`.

![Probabilidad de descarte lineal por profundidad para ocho bloques](img/rate-lineal.svg)

### 4. Código

```python
import numpy as np

N, p_max = 8, 0.2
p = np.arange(1, N + 1) / N * p_max
print("p_i:", p.round(3))
print("bloques activos esperados:", round(float(np.sum(1 - p)), 2))

def drop_path(rama, p, rng, training):
    """Una decisión por EJEMPLO (fila), no por activación."""
    if not training or p == 0:
        return rama
    vive = rng.random((len(rama), 1)) >= p
    return rama * vive / (1 - p)

x = np.full((5, 3), 10.0)
rama = np.full((5, 3), 2.0)
print(x + drop_path(rama, 0.2, np.random.default_rng(3), True))
```

Cada fila sale entera como `10` o como `12.5`. Esa es la diferencia con dropout, que apagaría posiciones sueltas.

Comprobemos que el promedio es correcto y veamos qué pasa al encadenar bloques:

```python
rng = np.random.default_rng(0)
grande = np.full((100_000, 1), 2.0)
print("media de la rama:", drop_path(grande, 0.2, rng, True).mean().round(2))

activos = (rng.random((20_000, N)) >= p).sum(axis=1)
print("promedio de bloques activos:", activos.mean().round(2))
print("fracción con los 8 activos:", np.mean(activos == N).round(3))
```

La fracción con todos activos se aproxima al producto de las probabilidades de supervivencia: la mayoría de las veces se entrena una red a la que le falta algún bloque.

![Distribución de la cantidad de bloques activos con descarte lineal](img/bloques-activos.svg)

### 5. ¿Acelera o no?

Ahorrar tiempo exige **no calcular** la rama descartada. Si se descarta el bloque completo para todo el batch y no se ejecuta, hay ahorro. Si se decide por ejemplo y se multiplica por una máscara, como en el código de arriba, la rama se calcula igual y el tiempo no baja.

Esquema con librerías (no ejecutado):

```text
from torchvision.ops import StochasticDepth
drop = StochasticDepth(p=0.1, mode="row")
y = x + drop(bloque(x))

import timm
model = timm.create_model("vit_tiny_patch16_224", drop_path_rate=0.1)
```

En Keras, si tu versión no trae una capa para esto, se escribe como capa custom (clase 119).

**LayerDrop** aplica la idea a capas de un Transformer durante el entrenamiento. El objetivo de Fan et al. (2020) es además poder **quitar capas en inferencia** sin volver a entrenar. No esperes esa tolerancia de un modelo entrenado sin LayerDrop.

### 6. Diagnóstico y uso

- **Subajuste:** probablemente `p_max` es demasiado alto.
- **Error de shapes:** la rama y el camino residual deben coincidir; los bloques que cambian de resolución necesitan atención.
- **Inferencia no determinista:** el modelo quedó en modo train.
- **No hay mejora de tiempo:** tu implementación enmascara en lugar de saltear.

Usalo en redes residuales profundas que sobreajustan. En redes chicas o sin conexiones residuales, preferí dropout o weight decay. Ajustá `p_max` con validación.

**Puente:** hasta aquí usamos capas ya hechas. En la **clase 118** bajamos a los tensores de TensorFlow para construir las propias.

### Practicá antes de los ejercicios

1. Con `N = 4` y `p_max = 0.4`, ¿cuáles son los `p_i`?
2. Con escalado en train, `p = 0.5`, `x = 1` y `b = 3`, ¿qué salidas hay?
3. ¿Por qué se necesita la conexión residual?
4. ¿Por qué una máscara por ejemplo no acelera?

**Respuestas**

1. `0.1, 0.2, 0.3, 0.4`.
2. `7` o `1`, con igual probabilidad; el promedio es `4`.
3. Para que la información siga circulando cuando el bloque se descarta.
4. Porque la rama se calcula antes de multiplicarla por cero.

### Ideas para llevarte

- Se descarta la corrección, nunca el camino directo.
- Conservá el valor esperado con una sola convención.
- El schedule lineal protege las primeras capas.
- La aceleración depende de la implementación.
- Más regularización no siempre es mejor.

## 📖 Definiciones y características

- **Stochastic Depth**: `y = x + drop(b(x))` con prob `p_i`. En inference, scale por `1 - p_i` (paper original); muchas librerías escalan en train por `1/(1 - p_i)` y no tocan la inference.
- **DropPath**: igual idea aplicada a attention y FFN paths.
- **LayerDrop**: dropear layer entera del Transformer.
- **Linear rate schedule**: capas tempranas seguras (p≈0), tardías regularizadas (p≈0.2).

## 📂 Dataset / recursos

- CIFAR-10/100 con ResNet propia.
- ViT-Tiny preentrenado.
- Librerías: `torch`, `timm` (donde DropPath viene integrado vía `drop_path_rate`).

## 🧪 Ejercicios

1. **ResNet con Stochastic Depth**: implementar `BasicBlock` con `StochasticDepth(p)`. Train CIFAR-10.
2. **Rate lineal**: aplicar `p_i = i/N · 0.2` en cada bloque. Comparar contra rate constante.
3. **ViT con DropPath**: `timm.create_model('vit_tiny_patch16_224', drop_path_rate=0.1)`. Comparar contra `0.0`.
4. **LayerDrop**: simular con 12-layer BERT mini — drop 50 % layers. Verificar accuracy aún razonable.
5. **Speed**: medir wall-clock training con vs sin Stochastic Depth.

## 📝 Homework verificable

ResNet-50 en CIFAR-100:

1. Entrenar con y sin Stochastic Depth (rate lineal a 0.2 final).
2. Reportar accuracy + tiempo total.
3. Verificar regularización: gap train-val.

**Criterio de aceptación**: Stochastic Depth reduce gap train-val ≥ 1 pp; medir wall-time (solo baja si la implementación saltea el cómputo del bloque; una máscara por ejemplo no acelera).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Rate constante 0.5 en todas las capas | Mata bloques iniciales (críticos). **Fix**: lineal con final p≈0.2. |
| Olvido scale en inference | Sesgo. **Fix**: librerías lo manejan; verificar con `model.eval()`. |
| DropPath sin residual | Sin sentido — no hay path para droppear. **Fix**: solo en bloques residuales. |
| Aplicar a 1ª y última capa | Generalmente innecesario. **Fix**: layers intermedias. |
| Combinar Dropout + Stochastic Depth + Label Smoothing sin tunear | Overregularization. **Fix**: ajustar individualmente. |

## ❓ Preguntas frecuentes

**❓ Stochastic Depth o Dropout?**

Para CNN/ViT profundas: ambos. Stochastic Depth en bloques residuales, Dropout en MLP final.

**❓ Rate final 0.1 o 0.2 o 0.5?**

0.1-0.2 para ResNet/ViT base. Valores mayores se prueban en modelos muy grandes; validá siempre.

**❓ LayerDrop sirve para inference?**

Sí — `train con LayerDrop=0.5, inference con k random layers`. Habilita modelos compactos sin re-training.

**❓ timm vs implementación propia?**

Usá `timm` siempre que se pueda — DropPath bien implementado, rate scheduling automático.

**❓ En LLMs modernos (Llama)?**

Es poco común. Llama no usa DropPath, y BERT/RoBERTa originales usan dropout clásico.

## 🔗 Referencias

- Huang et al. (2016), *Deep Networks with Stochastic Depth*, ECCV.
- Fan et al. (2020), *Reducing Transformer Depth on Demand with Structured Dropout (LayerDrop)*, ICLR.
- Touvron et al. (2021), *DeiT* — stochastic depth en ViT.
- [timm DropPath](https://timm.fast.ai/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-117-stochastic-depth-droppath-layerdrop-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-117-stochastic-depth-droppath-layerdrop-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 118 — TensorFlow: tensores, variables, operaciones](../118-tensorflow-tensores-variables-operaciones/README.md)
