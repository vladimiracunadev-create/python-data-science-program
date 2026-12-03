# Clase 134 — YOLOv11 práctico: detección, segmentación, pose, tracking

> Parte: **2 — Deep Learning** · Fuente: [Ultralytics YOLOv11 docs](https://docs.ultralytics.com/). ⏱️ Duración estimada: **85 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Dominar **YOLOv11** (Ultralytics, 2024) — el detector default industrial 2026: inference real-time, fine-tuning sencillo, export a ONNX/TensorRT/CoreML/TFLite con un kwarg. Cubrir las 4 tareas: detection, segmentation, pose estimation, oriented bounding boxes (OBB).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Inferir con un modelo COCO-pretrained: `YOLO('yolo11n.pt')(img)`.
- Fine-tunear con dataset propio en formato YOLO (txt por imagen).
- Aplicar las 4 tareas: detection (`yolo11n.pt`), segmentation (`yolo11n-seg.pt`), pose (`yolo11n-pose.pt`), OBB (`yolo11n-obb.pt`).
- Tracking de objetos en video con ByteTrack / BoT-SORT integrado.
- Exportar a ONNX/TensorRT para deploy.

## 🗺️ Temas

- Modelos: `n` (nano), `s`, `m`, `l`, `x`. Trade-off speed vs accuracy.
- Formato YOLO de anotación: `class cx cy w h` (normalizado).
- `dataset.yaml`: paths + nombres de clases.
- Fine-tuning: `model.train(data='dataset.yaml', epochs=100, imgsz=640)`.
- Modes: predict, val, train, export, benchmark.
- Tracking integrado.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| YOLO11 | Familia de modelos de Ultralytics (el nombre oficial va sin "v"). |
| Etiqueta YOLO | Una línea por objeto: clase y caja normalizada. |
| `imgsz` | Tamaño al que se lleva la imagen para el modelo. |
| Letterbox | Escalar sin deformar y rellenar lo que falta. |
| Stride | Cuántos píxeles de entrada resume cada celda de un mapa. |
| Exportar | Convertir el modelo a otro formato de ejecución. |

**Recorrido de la lección:** el problema → la intuición → formato de anotación → letterbox → qué predice → entrenar y evaluar → práctica.

### 1. El problema

La teoría de detección ya la viste (clase 132). En la práctica, muchos errores caros están en los datos: coordenadas mal convertidas, clases en otro orden, imágenes repetidas entre entrenamiento y validación.

### 2. La intuición

La red recorre la imagen una vez con varias "rejillas": una fina para objetos chicos y otras más gruesas para objetos grandes. Cada posición propone qué ve y dónde. Después se filtran las propuestas poco confiables y las repetidas.

### 3. Una anotación a mano

Imagen de 1280×720. Un objeto ocupa de `(100, 200)` a `(500, 600)` en píxeles.

1. Centro: `x = (100 + 500)/2 = 300`, `y = (200 + 600)/2 = 400`.
2. Tamaño: `400 × 400`.
3. Normalizá `x` y ancho por 1280; `y` y alto por 720.

La línea para la clase 0 es `0 0.234375 0.555556 0.312500 0.555556`. El cuadrado en píxeles no tiene `w = h` normalizados, porque la imagen no es cuadrada.

```python
W, H = 1280, 720

def a_yolo(x1, y1, x2, y2):
    return ((x1 + x2) / 2 / W, (y1 + y2) / 2 / H, (x2 - x1) / W, (y2 - y1) / H)

def a_pixeles(cx, cy, w, h):
    return ((cx - w / 2) * W, (cy - h / 2) * H, (cx + w / 2) * W, (cy + h / 2) * H)

etiqueta = a_yolo(100, 200, 500, 600)
print(0, " ".join(f"{v:.6f}" for v in etiqueta))
print([round(v) for v in a_pixeles(*etiqueta)])    # ida y vuelta
```

Hacer la ida y vuelta, y dibujar algunas cajas sobre las imágenes, permite detectar errores de formato antes de entrenar.

Ese formato es el de detección. Segmentación usa los vértices de un polígono; pose agrega puntos clave; OBB usa las cuatro esquinas.

### 4. Letterbox: escalar sin deformar

Para una entrada cuadrada de 640, el factor es `min(640/1280, 640/720) = 0.5`. La imagen queda de 640×360 y se rellenan 140 píxeles arriba y 140 abajo.

![Imagen de 1280 por 720 llevada a un lienzo de 640 por 640 con bandas de relleno](img/letterbox.svg)

```python
escala = min(640 / W, 640 / H)
nuevo_w, nuevo_h = int(W * escala), int(H * escala)
pad_x, pad_y = (640 - nuevo_w) // 2, (640 - nuevo_h) // 2
print(escala, nuevo_w, nuevo_h, pad_x, pad_y)

x1, y1 = 100 * escala + pad_x, 200 * escala + pad_y
print(x1, y1)                                           # en el lienzo
print((x1 - pad_x) / escala, (y1 - pad_y) / escala)     # de vuelta al original
```

La librería lo hace por vos (y puede rellenar menos al inferir), pero si usás el modelo exportado por tu cuenta, este paso y su inversa son **tu** responsabilidad. Es una causa típica de "el ONNX predice distinto".

### 5. Cuántas posiciones evalúa

Con entrada de 640 y mapas de stride 8, 16 y 32:

```python
celdas = {s: (640 // s) ** 2 for s in (8, 16, 32)}
print(celdas, sum(celdas.values()))    # 8400 en total
```

![Tres rejillas de predicción para entrada 640 con strides 8, 16 y 32](img/rejillas.svg)

De miles de posiciones, el umbral de confianza (`conf`) y NMS (`iou`) dejan unas pocas cajas. Bajar `conf` recupera objetos y suma falsos positivos.

### 6. Entrenar, evaluar y exportar

Un `dataset.yaml` mínimo y los comandos (requieren `ultralytics`, pesos y datos; no se ejecutaron):

```text
# dataset.yaml
path: /ruta/al/dataset
train: images/train
val: images/val
names:
  0: casco
  1: chaleco

# Python
model = YOLO("yolo11n.pt")
model.train(data="dataset.yaml", epochs=100, imgsz=640)
metrics = model.val()
model.export(format="onnx")
```

- Separá entrenamiento y validación **por escena o video**, no cuadro por cuadro.
- Reservá un test que no uses para elegir nada.
- La augmentation de entrenamiento se ajusta con argumentos como `mosaic`, `mixup`, `fliplr` o `hsv_h`. `augment=True` es para aumentar al **predecir**.
- Tras exportar, compará las salidas de ambos formatos sobre las mismas imágenes.
- Revisá la licencia (AGPL-3.0 o comercial) antes de integrarlo en un producto.

### 7. Diagnóstico y puente

| Señal | Qué revisar |
|---|---|
| mAP cercano a cero | Formato, normalización, índices de clase. |
| Bueno en validación, malo en uso real | Fuga entre particiones o datos poco representativos. |
| Falla con objetos chicos | Resolución, anotaciones y `imgsz` mayor. |
| Cambia de ID en video | El tracker y las oclusiones; el tracking no es detección. |

En la **clase 135** pasás de imágenes a secuencias con redes recurrentes.

### Practicá antes de los ejercicios

1. En una imagen de 1000×500, ¿qué etiqueta tiene la caja `(0, 0, 500, 500)`?
2. ¿Cuántas posiciones de stride 32 hay con entrada 640?
3. ¿Por qué no conviene repartir al azar cuadros de un mismo video?
4. ¿Qué pasa con precisión y recall si bajás mucho `conf`?

**Respuestas**

1. `cx=0.25, cy=0.5, w=0.5, h=1.0`, precedidos por la clase.
2. `20 × 20 = 400`.
3. Cuadros casi iguales quedarían en ambos lados y la métrica saldría optimista.
4. El recall tiende a subir y la precisión a bajar.

### Ideas para llevarte

- Los datos y sus formatos merecen verificación explícita.
- La etiqueta de detección es `clase cx cy w h`, normalizada.
- Preprocesar y deshacer el preprocesamiento van juntos.
- Los umbrales son una decisión del producto.
- Exportar exige volver a validar.

## 📖 Definiciones y características

- **`YOLO`**: clase Ultralytics que carga cualquier variante.
- **`results[0]`**: objeto con boxes, masks (seg), keypoints (pose), probs.
- **OBB (Oriented Bounding Box)**: caja rotada — útil para aerial, documents.
- **`model.export(format='onnx')`**: 1 línea para ONNX/TensorRT/CoreML/TFLite.
- **mAP@0.5**: métrica standard, threshold IoU 0.5.

## 📂 Dataset / recursos

- COCO pre-trained para inference.
- Roboflow Universe para dataset propio.
- Librerías: `ultralytics` (`pip install ultralytics`).

## 🧪 Ejercicios

1. **Inference**: `model = YOLO('yolo11n.pt'); results = model('zidane.jpg'); results[0].show()`.
2. **Segmentation**: `YOLO('yolo11n-seg.pt')`. Visualizar máscaras.
3. **Pose**: `YOLO('yolo11n-pose.pt')`. Detectar keypoints en una foto.
4. **Fine-tune**: dataset propio (50-100 imágenes anotadas). `model.train(data='ds.yaml', epochs=50, imgsz=640)`.
5. **Tracking**: `model.track('video.mp4', tracker='botsort.yaml')`.

## 📝 Homework verificable

Detector custom de 2 clases:

1. Etiquetar ~100 imágenes con Roboflow / LabelImg → formato YOLO.
2. `dataset.yaml` correcto.
3. Train YOLOv11n por 100 épocas.
4. Reportar mAP@0.5; visualizar 3 inferencias.
5. Exportar a ONNX y verificar que predice igual.

**Criterio de aceptación**: mAP@0.5 ≥ 0.7; ONNX produce predicciones consistentes.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `dataset.yaml` paths mal | Errores de path. **Fix**: usar paths absolutos en yaml. |
| mAP bajo con dataset chico | Pocos datos. **Fix**: ≥ 100 ejemplos por clase, augmentation. |
| Inference lento en CPU | En CPU es más lento que en GPU, sobre todo con modelos grandes. **Fix**: `device='cuda'` o exportar a ONNX/TensorRT. |
| Class names mismatched | Orden en yaml debe coincidir con anotaciones. **Fix**: revisar `names:` en yaml. |
| Anotaciones con coords absolutas | YOLO espera normalizadas [0,1]. **Fix**: convertir. |

## ❓ Preguntas frecuentes

**❓ YOLOv11 vs versiones anteriores?**

v11 mejor accuracy/latency. v8 sigue siendo válido y muy usado. v5 legacy pero funciona.

**❓ Tareas además de detección?**

Segmentation, pose estimation (COCO keypoints), classification, OBB. Una sola API.

**❓ Producción cómo deploy?**

Export → ONNX → ONNX Runtime / TensorRT. O TF Lite para mobile. Soportado nativo.

**❓ Licencia?**

AGPL para uso open-source. Para uso comercial cerrado, license enterprise.

**❓ Augmentation automática?**

Sí, mosaic, flips, HSV y otras. Se ajustan con argumentos de `train` como `mosaic`, `mixup`, `fliplr` o `hsv_h`.

## 🔗 Referencias

- [Ultralytics YOLOv11](https://docs.ultralytics.com/).
- Redmon et al. (2016), *You Only Look Once* — paper original.
- [Roboflow Universe](https://universe.roboflow.com/) — datasets pre-anotados.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-134-yolov11-deteccion-segmentacion-practica-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-134-yolov11-deteccion-segmentacion-practica-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 135 — RNNs: neuronas recurrentes, BPTT](../135-rnns-neuronas-recurrentes-bptt/README.md)
