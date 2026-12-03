# Clase 132 — Localización, detección, segmentación (+ DETR, Segment Anything, YOLOv11)

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 14** § *Object Detection* y § *Semantic Segmentation* + papers DETR, SAM, YOLOv11. ⏱️ Duración estimada: **90 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Saber **detectar y segmentar objetos en imágenes** — la tarea de visión más compleja y más comercial. Conocer la evolución: Faster R-CNN (two-stage, lento + preciso) → YOLO (one-stage, rápido) → **DETR** (Transformer, end-to-end) → **YOLOv11** (estado del arte 2024) → **Segment Anything (SAM/SAM 2)** (foundation model para segmentación).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Distinguir las 4 tareas: clasificación, localización (1 objeto), detección (N objetos + cajas), segmentación (pixel-wise mask).
- Usar un modelo YOLOv11 preentrenado con `ultralytics`: `model = YOLO('yolo11n.pt'); results = model('imagen.jpg')`.
- Aplicar **Segment Anything (SAM 2)** para segmentación promptable con puntos o cajas como input.
- Reconocer cuándo elegir DETR (mejor formal, lento) vs YOLO (rápido, default industrial) vs SAM (pre-entrenado universal).
- Métricas: IoU, mAP, COCO AP@[.5:.05:.95].

## 🗺️ Temas

- Localización vs detección vs instance segmentation vs semantic segmentation.
- IoU, mAP, COCO benchmark.
- Anchors vs anchor-free.
- One-stage (YOLO, SSD) vs two-stage (Faster R-CNN).
- **Complemento moderno**: DETR (Carion et al. 2020), SAM/SAM 2 (Meta 2023/2024), YOLOv11 (Ultralytics 2024).
- Pre-trained pipelines: `ultralytics`, `transformers` (DETR), `segment_anything`.

## 📌 Versión profundizada — 2026

El tema moderno que antes vivía como complemento dentro de esta clase ahora tiene su(s) clase(s) propia(s) con patrón completo, ejercicios y homework:

- 👉 [Clase 133 — Segment Anything (SAM / SAM 2)](../133-segment-anything-sam-sam2/README.md)
- 👉 [Clase 134 — YOLOv11 práctico: detección, segmentación, pose, tracking](../134-yolov11-deteccion-segmentacion-practica/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Bounding box | Rectángulo que encierra un objeto. |
| Máscara | Marca, píxel por píxel, de lo que pertenece a algo. |
| IoU | Cuánto se superponen dos regiones, de 0 a 1. |
| NMS | Descartar cajas repetidas del mismo objeto. |
| Precisión / recall | Qué parte de las detecciones acertó / qué parte de los objetos encontraste. |
| AP y mAP | Área bajo la curva precisión-recall, y su promedio. |

**Recorrido de la lección:** las tareas → la intuición → IoU a mano → NMS → AP → familias de detectores → diagnóstico y práctica.

### 1. El problema

Clasificar responde "qué hay". Muchas aplicaciones necesitan además "dónde y cuántos".

| Tarea | Salida |
|---|---|
| Clasificación | Una etiqueta por imagen. |
| Localización | Etiqueta y una caja. |
| Detección | Una lista variable de (caja, clase, score). |
| Segmentación semántica | Una clase por píxel. |
| Segmentación de instancias | Una máscara por objeto. |

La dificultad nueva es que la cantidad de respuestas cambia de una imagen a otra.

### 2. La intuición

Imaginá que pedís a varias personas que marquen con un recuadro cada auto de una foto. Para corregirlas necesitás tres reglas: cuándo un recuadro "coincide" (IoU), qué hacer si dos marcan el mismo auto (NMS) y cómo puntuar aciertos, errores y olvidos (AP).

### 3. IoU a mano

Las cajas `A = (10, 10, 50, 50)` y `B = (30, 30, 70, 70)` tienen área 1.600 cada una. Se cruzan en un cuadrado de 20×20 = 400. La unión es `1600 + 1600 − 400 = 2800`, así que `IoU = 400 / 2800 = 0.143`.

![Dos cajas superpuestas con su intersección y el cálculo de IoU](img/iou.svg)

### 4. IoU y NMS en código

```python
def iou(a, b):                                   # (x_min, y_min, x_max, y_max)
    ancho = max(0, min(a[2], b[2]) - max(a[0], b[0]))   # 0 si no se tocan
    alto = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    inter = ancho * alto
    area = lambda c: (c[2] - c[0]) * (c[3] - c[1])
    return inter / (area(a) + area(b) - inter)

print(round(iou((10, 10, 50, 50), (30, 30, 70, 70)), 3))

def nms(cajas, scores, umbral=0.5):
    orden = sorted(range(len(cajas)), key=lambda i: -scores[i])
    elegidas = []
    for i in orden:                              # de mayor a menor confianza
        if all(iou(cajas[i], cajas[j]) <= umbral for j in elegidas):
            elegidas.append(i)
    return elegidas

cajas = [(10, 10, 50, 50), (12, 12, 52, 52), (60, 60, 90, 90)]
print(round(iou(cajas[0], cajas[1]), 3))
print(nms(cajas, [0.9, 0.8, 0.7]))               # [0, 2]
```

La segunda caja se elimina porque repite casi lo mismo que la primera. NMS se aplica normalmente por clase. Su riesgo: si dos objetos reales están muy juntos y se solapan por encima del umbral, uno se pierde.

### 5. AP a mano

Hay 4 objetos reales y 5 detecciones ordenadas por score. Cada objeto real solo puede emparejarse una vez; una segunda caja sobre él cuenta como falso positivo.

| Detección | Resultado | Precisión | Recall |
|---|---|---|---|
| 1 | acierto | 1.00 | 0.25 |
| 2 | acierto | 1.00 | 0.50 |
| 3 | error | 0.67 | 0.50 |
| 4 | acierto | 0.75 | 0.75 |
| 5 | error | 0.60 | 0.75 |

```python
import numpy as np

acierto = np.array([1, 1, 0, 1, 0])
tp = np.cumsum(acierto)
precision = tp / np.arange(1, 6)
recall = tp / 4                                  # 4 objetos reales

# envolvente: mejor precisión alcanzable desde cada punto en adelante
envolvente = np.maximum.accumulate(precision[::-1])[::-1]
ap = np.sum(np.diff(recall, prepend=0) * envolvente)
print(ap)                                        # 0.6875
```

![Curva precisión-recall del ejemplo con el área que define AP](img/precision-recall.svg)

El objeto nunca encontrado deja sin área el tramo de recall 0.75 a 1. Las convenciones difieren: COCO muestrea 101 puntos de recall y promedia sobre clases y diez umbrales de IoU (0.50 a 0.95), así que su cifra no es idéntica a esta.

### 6. Familias de detectores

- **Dos etapas (Faster R-CNN):** primero propone regiones, después las clasifica y ajusta.
- **Una etapa (SSD, YOLO):** predice cajas y clases directamente sobre los mapas.
- **DETR:** un Transformer produce un conjunto fijo de predicciones y las empareja una a una con los objetos durante el entrenamiento, sin NMS.
- **Anchors:** cajas de referencia que el modelo corrige; los métodos *anchor-free* no las usan.

Ninguna familia gana siempre: la velocidad y la calidad dependen del modelo, la resolución y el hardware. SAM (clase 133) segmenta a partir de indicaciones; por sí solo no te da el nombre de la clase.

Una inferencia típica requiere la librería `ultralytics` y descargar pesos (no se ejecutó):

```text
from ultralytics import YOLO
results = YOLO("yolo11n.pt")("imagen.jpg")
```

### Diagnóstico y puente

- **Muchas cajas repetidas:** revisá NMS y umbrales.
- **Pocos objetos detectados:** umbral de confianza alto u objetos muy chicos.
- **mAP@0.5 alto y mAP@[.5:.95] bajo:** encontrás los objetos, pero las cajas ajustan mal.

En la **clase 133** pasás de cajas a máscaras con indicaciones.

### Practicá antes de los ejercicios

1. ¿Cuánto vale el IoU de dos cajas que no se tocan?
2. ¿Una caja duplicada correcta suma como acierto?
3. Si subís el umbral de confianza, ¿qué suele pasar con el recall?
4. ¿Qué distingue la segmentación semántica de la de instancias?

**Respuestas**

1. 0.
2. No: es un falso positivo.
3. No puede subir; normalmente baja.
4. La de instancias separa objetos distintos de la misma clase.

### Ideas para llevarte

- Detectar es devolver una cantidad variable de objetos.
- IoU decide qué coincide; NMS limpia repetidos.
- AP resume precisión y recall a lo largo de los scores.
- Compará mAP solo con el mismo protocolo.
- Elegí el detector midiendo en tus datos y tu hardware.

## 📖 Definiciones y características

- **Bounding box**: `(x_min, y_min, x_max, y_max)` o `(cx, cy, w, h)`.
- **IoU (Intersection over Union)**: `area(intersección) / area(unión)`. Match si IoU > 0.5.
- **mAP (mean Average Precision)**: promedio del AP sobre clases y umbrales IoU. COCO usa IoU 0.5 → 0.95 en pasos de 0.05.
- **NMS (Non-Maximum Suppression)**: post-procesado que elimina cajas superpuestas dejando la de mejor score. DETR no la necesita.
- **Anchor-based**: pre-define cajas en cada posición y aprende offsets.
- **Anchor-free**: predice directamente, sin pre-definir cajas (FCOS, DETR, YOLOX+).
- **Semantic vs instance segmentation**: semantic = mismo color para todas las instancias de "persona"; instance = cada persona con su color.
- **Promptable segmentation (SAM)**: dado un punto, caja o máscara, devolver la máscara correspondiente.

## 📂 Dataset / recursos

- **COCO** (detección/seg estándar): `tfds.load('coco/2017')`.
- **Pascal VOC**: más chico, bueno para experimentos.
- **Custom**: anotaciones en YOLO format (txt por imagen) o COCO format (JSON).
- Librerías: `ultralytics` (`pip install ultralytics`), `transformers`, `segment-anything`.

## 🧪 Ejercicios

1. **YOLO inference**: cargar `yolo11n.pt` y detectar sobre 3 imágenes propias. Visualizar boxes + labels.
2. **DETR inference**: usar `facebook/detr-resnet-50` desde HF. Comparar resultados con YOLO sobre las mismas imágenes.
3. **SAM segmentation**: dar un punto sobre un objeto en una imagen, obtener máscara. Probar con cajas.
4. **mAP a mano**: dado un set de predicciones y GT, implementar IoU y calcular AP@0.5 manualmente.
5. **YOLO fine-tune**: dataset propio (≥ 100 imágenes anotadas), `model.train(data='dataset.yaml', epochs=50)`. Reportar mAP.

## 📝 Homework verificable

Detector custom de 2-3 clases con YOLOv11:

1. Etiquetar ~100 imágenes con CVAT, LabelImg o Roboflow → YOLO format.
2. `dataset.yaml` con paths + clases.
3. `model.train(data='dataset.yaml', epochs=100, imgsz=640)`.
4. Reportar mAP@0.5 en val + 3 imágenes con bounding boxes superpuestos.

**Criterio de aceptación**: mAP@0.5 ≥ 0.7 sobre val set; el modelo detecta correctamente las clases en las 3 imágenes de inspección visual.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| YOLO devuelve cajas raras tras fine-tuning | Pocos datos o etiquetado inconsistente. **Fix**: ≥ 50-100 imágenes por clase, etiquetado limpio. |
| `imgsz=320` para mejor velocidad pierde mucho accuracy | Trade-off speed/accuracy. **Fix**: 640 default; 1280 para alta accuracy. |
| SAM lento sin GPU | El modelo con encoder ViT-H tiene cientos de millones de parámetros. **Fix**: `vit_b` (más chico) o GPU. |
| DETR lento en training | DETR converge muy lento (500 epochs en COCO en el paper). **Fix**: usar variantes como Deformable DETR, DINO o RT-DETR. |
| NMS no aplicado → muchas cajas superpuestas | YOLO lo aplica internamente (`conf` e `iou` configurables). |

## ❓ Preguntas frecuentes

**❓ ¿YOLO o DETR para producción?**

YOLO es default industrial (rápido, bien soportado, fácil deploy). DETR es preferido en investigación.

**❓ ¿SAM puede reemplazar a un segmentador clásico?**

Para tareas donde quieras "segmentar lo que el usuario apunta", sí. Para clases específicas sin intervención humana, fine-tunear un segmentador es más eficiente.

**❓ ¿Open-vocabulary detection?**

Detectores que aceptan **clases nuevas vía texto** sin reentrenar (CLIP-based). OWL-ViT, GroundingDINO. Útil cuando las clases cambian.

**❓ ¿Anotación manual cuántas imágenes?**

Para 2-3 clases simples con YOLO: 100-500 ya da resultados decentes. Para escenarios complejos: miles. Roboflow / CVAT facilitan el workflow.

**❓ ¿Tracking de objetos en video?**

YOLO + tracker (ByteTrack, BoT-SORT) integrados en `ultralytics`. Para video más complejo, SAM 2.

## 🔗 Referencias

- Géron, **cap. 14** — *Object Detection* y *Semantic Segmentation*.
- Carion et al. (2020), *End-to-End Object Detection with Transformers (DETR)*, ECCV.
- Kirillov et al. (2023), *Segment Anything*, ICCV.
- Ravi et al. (2024), *SAM 2: Segment Anything in Images and Videos*, Meta.
- [Ultralytics YOLOv11 docs](https://docs.ultralytics.com/).
- [Segment Anything project](https://segment-anything.com/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-132-localizacion-deteccion-yolo-faster-r-cnn-segmentacion-semantica-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-132-localizacion-deteccion-yolo-faster-r-cnn-segmentacion-semantica-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 133 — Segment Anything (SAM / SAM 2): foundation model para segmentación](../133-segment-anything-sam-sam2/README.md)
