# Clase 231 — Capstone 3: visión por computadora con transfer learning

> Parte: **8 — Capstones** · Fuente: Géron, *Hands-On ML* 3ª ed. **cap. 14-15** + [timm](https://huggingface.co/docs/timm/) + [PyTorch Lightning docs](https://lightning.ai/docs/pytorch/2.5.6/). ⏱️ Duración estimada: **180 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Construir un clasificador de imágenes de calidad producción usando **transfer learning** sobre un backbone moderno (ConvNeXt-tiny / EfficientNetV2-S / ViT-Base/16). Entrenar en dos fases (feature extraction → fine-tuning progresivo), aplicar augmentation moderna (RandAugment, MixUp, CutMix), evaluar con métricas per-clase + slice analysis, y servir vía **ONNX + FastAPI** con endpoint `/predict` que recibe imagen en base64. Cerrar el capstone con un fairness check si aplica.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Diseñar un pipeline de **transfer learning** completo: backbone preentrenado en ImageNet → head custom → fine-tuning progresivo con LR diferencial por grupo.
- Aplicar **augmentation moderna** con `torchvision.transforms.v2` (RandAugment, MixUp, CutMix, RandomErasing) o Albumentations (transformaciones geométricas y de color) y verificar invariancia de label.
- Entrenar con **PyTorch Lightning** + AMP (mixed precision) + `torch.compile` + grad accumulation, con `seed_everything` y deterministic algorithms.
- Reportar **accuracy + per-class F1 + confusion matrix + slice analysis** (Clase 068) y un **fairness check** (Clase 224) si el dataset tiene atributos sensibles.
- Exportar el modelo a **ONNX** o **TorchScript** y servirlo en un endpoint **FastAPI `/predict`** que reciba imagen base64.

## 🗺️ Fases del capstone

| # | Fase | Por qué importa |
|---|---|---|
| 1 | Dataset + EDA | Class imbalance, resolución variable, leakage train/test son los killers silenciosos. |
| 2 | Augmentation | Suele reducir el overfitting del fine-tuning; la ganancia depende del dataset y hay que medirla. |
| 3 | Backbone preentrenado | ConvNeXt-tiny / EffNetV2-S / ViT-B/16 vía `timm` — los pesos preentrenados suelen acelerar mucho la convergencia. |
| 4 | Fine-tuning progresivo | Feature extraction (head only) → unfreeze último bloque → unfreeze full con **LR diferencial** (1e-5 backbone, 1e-3 head). |
| 5 | Evaluación | Accuracy global engaña con imbalance; per-clase F1, confusion matrix y slice analysis revelan los puntos ciegos. |
| 6 | Serving | Export a ONNX / TorchScript + FastAPI `/predict` con imagen base64 → JSON `{class, prob}`. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Backbone | La parte del modelo que convierte la imagen en features. |
| Cabeza | La última parte, que decide la clase. |
| Congelar | No actualizar esos pesos al entrenar. |
| Fine-tuning | Descongelar y ajustar con un learning rate chico. |
| Augmentation | Variantes de cada imagen que conservan la etiqueta. |

**Recorrido de la lección:** planificar → fases → transferencia en chico → cuándo ayuda → calidad → errores.

### 1. El problema y la intuición

Entrenar una red grande desde cero pide muchas imágenes. Transferir es como aprender un tercer idioma: no volvés a aprender a leer, solo lo nuevo. Pero si lo que sabías no tiene relación con la tarea, puede no ayudar o incluso estorbar.

### 2. Cómo planificar

1. Contá imágenes por clase y mirá algunas decenas con tus ojos.
2. Averiguá cómo se tomaron: cámara, fondo, luz, paciente o pieza.
3. Separá train, validación y test **por origen** si hay varias fotos del mismo objeto.
4. Estimá el cómputo con una epoch antes de prometer tres modelos.
5. Revisá la licencia de las imágenes y de los pesos.

### 3. Fases y decisiones

![Dos etapas de transfer learning: backbone congelado con cabeza nueva y luego fine-tuning con learning rates distintos](img/transferencia.svg)

| Situación | Punto de partida |
|---|---|
| Pocos datos, parecidos a los del preentrenamiento | Backbone congelado y cabeza nueva. |
| Más datos, o dominio distinto | Fine-tuning progresivo. |
| Sin GPU | Extraer features una vez y entrenar un clasificador encima. |

### 4. Un ejemplo a mano

Con 90 imágenes sanas y 10 defectuosas, decir siempre «sana» da 90 % de accuracy y recall 0 en defectos. Por eso se mira cada clase.

### 5. Proyecto mínimo ejecutable

Sin descargas ni GPU: el «preentrenamiento» es una red chica sobre los dígitos 0-4 y la tarea nueva son los dígitos 5-9. Es una maqueta del mecanismo; no reemplaza un backbone de ImageNet.

```python
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

X, y = load_digits(return_X_y=True)
X = X / 16                                           # imágenes 8×8 con valores en [0, 1]
origen = y < 5                                       # tarea grande: dígitos 0-4
X_or, y_or = X[origen], y[origen]
X_pool, X_te, y_pool, y_te = train_test_split(       # tarea chica: dígitos 5-9
    X[~origen], y[~origen], test_size=0.5, stratify=y[~origen], random_state=0)

def mover(A, dy, dx):
    return np.roll(A.reshape(-1, 8, 8), (dy, dx), axis=(1, 2)).reshape(len(A), 64)

# Preentrenamiento con augmentation: cada imagen en 9 posiciones
pasos = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1)]
red = MLPClassifier((128,), alpha=1e-3, max_iter=100, tol=1e-3, random_state=0)
red.fit(np.vstack([mover(X_or, a, b) for a, b in pasos]), np.tile(y_or, 9))

def extraer(A):                                      # «backbone» congelado: capa oculta
    return np.maximum(0, A @ red.coefs_[0] + red.intercepts_[0])

print(len(X_or), len(X_pool), len(X_te), extraer(X_te).shape)
```

La capa oculta queda fija y solo se entrena una regresión logística nueva. Se compara contra la misma regresión sobre los píxeles:

```python
from sklearn.linear_model import LogisticRegression

def descentrar(A, semilla):                          # imita fotos mal encuadradas
    g = np.random.default_rng(semilla)
    return np.vstack([mover(img[None], *g.integers(-1, 2, 2)) for img in A])

escenarios = {"centradas": (X_pool, X_te),
              "desplazadas": (descentrar(X_pool, 1), descentrar(X_te, 2))}
curvas = {}
for nombre, (A_pool, A_te) in escenarios.items():
    for n in (5, 20, 50):                            # ejemplos etiquetados por clase
        acc = {"pixeles": [], "transfer": []}
        for semilla in range(10):                    # 10 muestras distintas
            g = np.random.default_rng(semilla)
            idx = np.concatenate([g.choice(np.flatnonzero(y_pool == c), n, replace=False)
                                  for c in range(5, 10)])
            for tipo, f in (("pixeles", lambda A: A), ("transfer", extraer)):
                cabeza = LogisticRegression(max_iter=5000).fit(f(A_pool[idx]), y_pool[idx])
                acc[tipo].append(cabeza.score(f(A_te), y_te))
        curvas[nombre, n] = {k: float(np.mean(v)) for k, v in acc.items()}
        print(f"{nombre:11s} n={n:2d} píxeles={curvas[nombre, n]['pixeles']:.3f} "
              f"transfer={curvas[nombre, n]['transfer']:.3f}")
```

![Accuracy según ejemplos por clase, con píxeles y con features transferidas, en imágenes centradas y desplazadas](img/curvas.svg)

- Con imágenes **centradas**, los píxeles ya son una buena representación: con 5 ejemplos por clase la transferencia es peor (0.873 contra 0.907) y después quedan casi iguales.
- Con imágenes **desplazadas**, las features preentrenadas ganan, y la ventaja crece: 0.853 contra 0.723 con 50 ejemplos. La explicación probable es que la red aprendió a tolerar desplazamientos gracias a la augmentation.

La transferencia ayuda cuando aporta algo que la tarea chica no consigue sola. Hay que medirlo, no darlo por hecho.

### 6. Evaluar por clase

```python
from sklearn.metrics import classification_report, confusion_matrix

A_pool, A_te = escenarios["desplazadas"]
cabeza = LogisticRegression(max_iter=5000).fit(extraer(A_pool), y_pool)
pred = cabeza.predict(extraer(A_te))
print(classification_report(y_te, pred, digits=2))
matriz = confusion_matrix(y_te, pred)
print(matriz)

# Fuga: ¿hay imágenes idénticas en train y test?
vistas = {img.tobytes() for img in A_pool}
print("duplicadas:", sum(img.tobytes() in vistas for img in A_te))
```

El 6 se reconoce casi siempre; el 9 tiene el recall más bajo (0.82) y la matriz muestra que se confunde sobre todo con 5 y 7. No hay copias idénticas entre train y test; las copias **casi** iguales necesitan un hash perceptual.

### 7. Con un backbone real

Este bloque no se ejecuta acá: requiere `torch`, `timm` y descargar pesos.

```text
model = timm.create_model("convnext_tiny.fb_in22k", pretrained=True, num_classes=N)
for p in model.parameters():
    p.requires_grad = False
for p in model.get_classifier().parameters():    # la cabeza nueva sí se entrena
    p.requires_grad = True
```

Usá la normalización y el tamaño de imagen que declara el modelo (`timm.data.resolve_model_data_config`).

### 8. Criterios de calidad

- Hay un baseline simple y se compara con el mismo test.
- Métricas por clase, matriz de confusión y ejemplos de errores a la vista.
- La augmentation conserva la etiqueta: un 6 rotado 180° parece un 9.
- El preprocesamiento de la API es idéntico al de validación.
- El modelo exportado da las mismas salidas, dentro de una tolerancia.

### 9. Diagnóstico, cuándo usarlo y qué sigue

| Señal | Qué revisar primero |
|---|---|
| Validación casi perfecta | Duplicados o un atajo (marca de agua, fondo). |
| Resultado pobre con backbone congelado | Normalización distinta de la del preentrenamiento. |
| Empeora al descongelar | Learning rate demasiado alto. |
| Bien en test, mal en uso | Cámara, luz o encuadre distintos. |

No uses transfer learning por reflejo: si un método simple cumple, es más barato de mantener. En la **clase 232** convertís los tres proyectos en algo que otra persona pueda entender y probar.

### Practicá antes de los ejercicios

1. Si congelás **todos** los parámetros, ¿qué se entrena?
2. ¿Por qué separar por paciente en imágenes médicas?
3. Con 95 negativos y 5 positivos, ¿qué accuracy logra decir siempre «negativo»?
4. ¿Por qué la augmentation aleatoria se aplica solo al train?

**Respuestas**

1. Nada: hay que dejar entrenable la cabeza nueva.
2. Para que el modelo no se evalúe reconociendo al paciente en vez de la enfermedad.
3. 95 %.
4. Porque validación y test deben representar las imágenes que llegan en el uso real.

### Ideas para llevarte

- Backbone para ver, cabeza para decidir.
- Transferir es una hipótesis que se mide.
- La separación por origen evita notas falsas.
- Mirá imágenes: muchos errores no se ven en un número.

## 📖 Definiciones y características

- **Transfer learning**: reutilizar pesos de un modelo entrenado en una tarea grande (ImageNet, 1.2M imágenes, 1000 clases) como punto de partida para tu tarea chica. Dos modos: **feature extraction** (congelar backbone, entrenar solo head) y **fine-tuning** (descongelar progresivamente).
- **Backbone moderno** (2026): **ConvNeXt-tiny** (28M params, CNN moderna), **EfficientNetV2-S** (21M, balance speed/accuracy), **ViT-Base/16** (86M, attention puro). Todos disponibles en `timm`; los pesos ImageNet-21k/22k se piden con el tag del modelo (el default puede ser ImageNet-1k).
- **LR diferencial por grupo**: el backbone preentrenado necesita LR ~100× menor que el head random. `torch.optim.AdamW([{'params': backbone, 'lr': 1e-5}, {'params': head, 'lr': 1e-3}])`.
- **RandAugment**: política automática que aplica N=2 transformaciones random con magnitud M=9 (rotación, color jitter, equalize, shear...). Plug-and-play en `torchvision.transforms.v2`.
- **MixUp / CutMix**: combinan 2 imágenes (MixUp = blend pixel-wise α≈0.2; CutMix = pega un parche de B sobre A). Labels se mezclan en la misma proporción. Regularizador potente para datasets chicos.
- **AMP (Automatic Mixed Precision)**: ejecutar en `float16` las operaciones que lo toleran y mantener los pesos en `float32`. Suele acelerar y ahorrar memoria; cuánto depende del modelo y la GPU. `torch.amp.autocast() + GradScaler`.
- **`torch.compile`**: en torch 2.x, JIT-compila el grafo del modelo. Puede mejorar el throughput; medilo en tu hardware. `model = torch.compile(model, mode="reduce-overhead")`.
- **Slice analysis**: accuracy/F1 desagregado por sub-grupo (tamaño del objeto, iluminación, demografía). Revela disparidades que la métrica global esconde (Clases 068 y 224).

## 📂 Dataset / recursos

- **Opciones de dataset** (elegí una):
  - **Cats vs Dogs** (Kaggle, ~800 MB, 25K imágenes, binario) — el clásico para empezar.
  - **Food-101 subset** (10 clases de 101, ~500 MB) — multiclase realista, fondos heterogéneos.
  - **Plant Disease** (PlantVillage, 38 clases, ~1.5 GB) — class imbalance natural, alto impacto agro.
  - **Casting Defect** (Kaggle industrial, binario, ~100 MB) — defect detection, dataset chico (~7K) ideal para mostrar el valor del transfer learning.
- **Stack**: `torch` 2.x · `torchvision` · `timm` · `pytorch-lightning` · `albumentations` · `onnx` · `onnxruntime` · `fastapi` · `uvicorn` · `wandb` o `mlflow`.

## 🧪 Ejercicios

1. **Baseline tonto**: entrenar una CNN de 2 capas conv from scratch (sin transfer). Reportar accuracy de validation. Esperá <60% en multiclase — establece el piso.
2. **Feature extraction**: cargar `timm.create_model('convnext_tiny', pretrained=True, num_classes=N)`. Congelar backbone (`requires_grad = False` en todos los parámetros y luego `True` en `model.get_classifier().parameters()`), entrenar solo head 5 epochs. Esperá +20-30 puntos sobre el baseline.
3. **Fine-tuning progresivo**: unfreeze último bloque → 5 epochs con LR 1e-4 → unfreeze full → 10 epochs con LR diferencial (1e-5 backbone, 1e-3 head). Loggear con W&B/MLflow.
4. **Augmentation ablation**: comparar (a) sin aug, (b) flip + crop, (c) RandAugment, (d) RandAugment + MixUp + CutMix. Reportar curva val_acc.
5. **Serving end-to-end**: exportar a ONNX (`torch.onnx.export`), validar con `onnxruntime` que la inferencia da la misma probabilidad ±1e-4, levantar FastAPI con endpoint `POST /predict` que reciba `{"image_b64": "..."}` y devuelva `{"class": "...", "prob": 0.94}`. Probar con `curl`.

## 📝 Homework verificable

Notebook + repo con:

1. Dataset elegido + EDA (distribución de clases, resolución, ejemplos por clase).
2. Pipeline Lightning con **3 fases** de entrenamiento (feature extraction → unfreeze parcial → unfreeze full).
3. Augmentation (`torchvision.transforms.v2` o Albumentations) + verificación de label invariance.
4. Reporte de métricas: accuracy global, **per-class F1**, **confusion matrix**, **slice analysis** sobre al menos 1 dimensión.
5. **Si el dataset tiene atributos sensibles** (rostros, demografía): fairness check con disparate impact + equal opportunity (Clase 224).
6. Export a ONNX + script `serve.py` con FastAPI `/predict` funcionando localmente.
7. README del repo con resultados, decisiones de diseño y limitaciones.

**Criterio de aceptación**: accuracy de test > 90% en binario o > 75% en multiclase (10+ clases), el endpoint `/predict` responde en <500 ms en CPU, y el reporte identifica al menos 1 slice donde el modelo subperforma.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Accuracy de train sube a 99%, val se queda en 65% | Overfitting clásico. **Fix**: subir augmentation (RandAugment + MixUp), bajar LR del head, EarlyStopping con `patience=5`, weight decay 0.05. |
| `CUDA out of memory` al hacer fine-tune full | Batch demasiado grande para AMP off. **Fix**: activar `precision="16-mixed"` en Lightning + `accumulate_grad_batches=4`, o bajar `image_size` de 384→224. |
| Val accuracy es altísima pero el modelo en producción falla | **Leakage** train/test (mismas imágenes duplicadas en ambos splits). **Fix**: deduplicar por hash perceptual (`imagehash.phash`) antes de splittear. |
| `RuntimeError: shape mismatch` al exportar a ONNX | El head custom espera shape que el `dummy_input` no replica. **Fix**: usar `dummy = torch.randn(1, 3, 224, 224)` con `batch_size=1` y `dynamic_axes={'input': {0: 'batch'}}`. |
| Predicciones ONNX difieren de PyTorch en 5to decimal | Esperable (precisión float). **Fix**: validar con `np.allclose(out_torch, out_onnx, atol=1e-4)`, no `assert ==`. |
| Una clase tiene F1=0.0 y nadie lo notó | Class imbalance (esa clase es 2% del dataset). **Fix**: `WeightedRandomSampler` o `class_weight` en CrossEntropyLoss; mirar **per-class F1** siempre, nunca solo accuracy global. |

## ❓ Preguntas frecuentes

**❓ ¿ConvNeXt, EfficientNetV2 o ViT?**

Para datasets chicos (<10K imágenes), **ConvNeXt-tiny** o **EfficientNetV2-S** ganan: las CNN tienen inductive bias (locality, translation equivariance) que ViT no tiene y por eso ViT necesita 10× más datos para igualar. Para datasets grandes (>100K) o si tenés pretraining en ImageNet-21k, **ViT-Base/16** suele ser top. Probá los 3 vía `timm` y comparalos — son 3 líneas de código cada uno.

**❓ ¿Feature extraction o fine-tuning?**

**Feature extraction** primero (más rápido, menos riesgo de catastrophic forgetting). Si la accuracy se estanca, hacer **fine-tuning progresivo**: descongelar el último bloque, después dos, después full, siempre con LR diferencial. Nunca descongelés todo en epoch 1 — el gradiente random del head corrompe los pesos preentrenados.

**❓ ¿Por qué Lightning y no PyTorch puro?**

Lightning te da gratis: AMP, multi-GPU, gradient accumulation, checkpointing, EarlyStopping, logging a W&B/MLflow, y `seed_everything`. En un capstone querés invertir el tiempo en el modelo, no en el training loop.

**❓ ¿ONNX o TorchScript para serving?**

TorchScript está deprecado en las versiones recientes de PyTorch (la alternativa es `torch.export`), así que para proyectos nuevos preferí ONNX. **ONNX** si querés portabilidad (servir desde C++, Java, Node, navegador con onnxruntime-web). **TorchScript** si te quedás en Python/C++ con torch instalado y querés el path más simple. Para FastAPI en producción, ONNX + `onnxruntime` suele ser 2-3× más rápido que torch eager.

**❓ ¿Fairness check siempre?**

Solo si el dataset tiene **atributos sensibles** (rostros con edad/género/etnia, datos médicos con demografía). Si clasificás defectos industriales o platos de comida, no aplica. Cuando aplica, es **obligatorio** — releé Clase 224 antes de publicar el modelo.

## 🔗 Referencias

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* 3ª ed. (O'Reilly, 2022), **cap. 14** (CNN) y **15** (transfer learning).
- [timm — PyTorch Image Models](https://huggingface.co/docs/timm/) (Ross Wightman) — 1000+ backbones preentrenados con API única.
- [PyTorch Lightning docs](https://lightning.ai/docs/pytorch/2.5.6/) — el training loop estándar de facto.
- [Albumentations docs](https://albumentations.ai/docs/) — augmentation rápida y composable.
- He, K. et al. *Deep Residual Learning for Image Recognition* (CVPR 2016). <https://arxiv.org/abs/1512.03385>
- Dosovitskiy, A. et al. *An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale* (ICLR 2021, ViT). <https://arxiv.org/abs/2010.11929>

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-231-capstone-3-vision-por-computadora-con-transfer-learning-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-231-capstone-3-vision-por-computadora-con-transfer-learning-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 232 — Portafolio público en GitHub Pages y presentación](../232-portafolio-publico-en-github-pages-y-presentacion/README.md)
