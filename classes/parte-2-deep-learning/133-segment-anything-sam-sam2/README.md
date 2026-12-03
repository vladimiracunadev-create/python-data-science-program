# Clase 133 — Segment Anything (SAM / SAM 2): foundation model para segmentación

> Parte: **2 — Deep Learning** · Fuente: Kirillov et al. (2023) + Ravi et al. (2024) SAM 2. ⏱️ Duración estimada: **85 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Usar **Segment Anything** (Meta AI 2023) y **SAM 2** (2024) — el **foundation model para segmentación**: entrenado en 11M imágenes + 1.1B máscaras (SAM 2 agrega video). Segmenta **cualquier objeto** dado un prompt (punto, caja, máscara, "todo"). Zero-shot — no requiere training para empezar.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Instalar y cargar SAM/SAM 2 con `pip install 'git+https://github.com/facebookresearch/sam2'`.
- Aplicar prompts: punto, caja, multi-punto positivo/negativo.
- Generar máscaras en modo "everything" (segmenta cada objeto automáticamente).
- Tracking de máscaras en video con SAM 2 (memoria temporal).
- Combinar SAM con detector (YOLO) para pipeline detection → segmentation.

## 🗺️ Temas

- Arquitectura SAM: encoder de imagen (ViT en SAM, Hiera en SAM 2) + prompt encoder + mask decoder.
- Promptable: una sola red, múltiples interfaces.
- SAM 2: adds memory + tracking en video.
- Variantes: en SAM, `vit_h`, `vit_l`, `vit_b`; en SAM 2, encoder Hiera (tiny, small, base+, large).
- Pipeline detección + segmentación: YOLO/Grounding DINO → boxes → SAM → masks.
- Fine-tuning SAM (rara vez necesario, casos médicos / dominios muy específicos).

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Máscara | Matriz de verdadero/falso del tamaño de la imagen. |
| Prompt | La indicación: puntos, caja o máscara previa. |
| Encoder de imagen | Parte pesada que convierte la imagen en un *embedding*. |
| Decoder de máscaras | Parte liviana que combina embedding y prompt. |
| Zero-shot | Usarlo en algo nuevo sin entrenarlo para eso. |

**Recorrido de la lección:** el problema → la intuición → ambigüedad y puntos → máscaras en código → SAM y SAM 2 → diagnóstico → práctica.

### 1. El problema

Un segmentador clásico aprende una lista cerrada de clases y necesita máscaras anotadas para cada una. Anotar contornos a mano es lento. Querrías hacer clic sobre algo, sea lo que sea, y obtener su contorno.

### 2. La intuición

Es la herramienta de "selección inteligente" de un editor de fotos: vos señalás y ella decide hasta dónde llega el objeto. SAM separa el trabajo en dos: **mirar la foto una vez** (caro) y **responder cada clic** (barato).

![Arquitectura de SAM: encoder de imagen, encoder de prompt y decoder de máscaras](img/arquitectura.svg)

Por eso en la API de imagen primero se llama a `set_image` y después se puede pedir `predict` muchas veces reutilizando el embedding.

### 3. Un clic es ambiguo

Si hacés clic en el bolsillo de una camisa, ¿querés el bolsillo, la camisa o la persona? SAM puede devolver **tres máscaras candidatas**, cada una con un score que estima su calidad. El score no sabe cuál era tu intención.

![Tres máscaras anidadas candidatas para un mismo clic y el efecto de un punto negativo](img/ambiguedad.svg)

Para desambiguar agregás información: un punto **positivo** (etiqueta 1, "esto sí"), uno **negativo** (etiqueta 0, "esto no") o una caja.

### 4. Máscaras en código

El siguiente bloque **no es SAM**: fabrica tres máscaras a mano para entender qué se hace con las salidas.

```python
import numpy as np

def rectangulo(x1, y1, x2, y2):
    m = np.zeros((40, 40), dtype=bool)
    m[y1:y2, x1:x2] = True            # se indexa [fila, columna] = [y, x]
    return m

candidatas = {
    "parte":    rectangulo(17, 17, 23, 23),
    "objeto":   rectangulo(13, 13, 27, 27),
    "conjunto": rectangulo(6, 4, 34, 36),
}
positivo, negativo = (20, 20), (8, 20)     # (x, y)

for nombre, m in candidatas.items():
    cumple = m[positivo[1], positivo[0]] and not m[negativo[1], negativo[0]]
    print(nombre, int(m.sum()), bool(cumple))
```

El punto negativo descarta "conjunto", pero "parte" y "objeto" siguen siendo válidas: harían falta otro punto o una caja.

Dos operaciones útiles: medir cuánto coinciden dos máscaras y obtener la caja que las encierra.

```python
def iou_mascaras(a, b):
    return np.logical_and(a, b).sum() / np.logical_or(a, b).sum()

def caja(m):
    filas, columnas = np.nonzero(m)
    return (int(columnas.min()), int(filas.min()),
            int(columnas.max()) + 1, int(filas.max()) + 1)

print(round(float(iou_mascaras(candidatas["parte"], candidatas["objeto"])), 3))
print(caja(candidatas["objeto"]))      # (13, 13, 27, 27), formato XYXY
```

El IoU es el mismo concepto de la clase 132, ahora contando píxeles. Una caja en formato `x_min, y_min, x_max, y_max` es lo que recibe el prompt de caja; así se encadena un detector con SAM.

### 5. SAM y SAM 2 no tienen la misma API ni las mismas variantes

| | SAM | SAM 2 |
|---|---|---|
| Entrada | Imágenes | Imágenes y video |
| Encoder | ViT-B, ViT-L, ViT-H | Hiera: tiny, small, base+, large |
| Clase para una imagen | `SamPredictor` | `SAM2ImagePredictor` |
| Modo automático | `SamAutomaticMaskGenerator` | `SAM2AutomaticMaskGenerator` |
| Código | repositorio `segment-anything` | repositorio `sam2` |

SAM 2 agrega una **memoria** de fotogramas anteriores para seguir un objeto: marcás en un cuadro y la máscara se propaga. Si se pierde por una oclusión o un objeto parecido, corregís con un prompt en otro cuadro.

Uso de la API de imagen (requiere PyTorch y pesos; no se ejecutó):

```text
predictor.set_image(imagen)
masks, scores, _ = predictor.predict(
    point_coords=puntos, point_labels=etiquetas, multimask_output=True)
mejor = masks[scores.argmax()]
```

### 6. Cuándo usarlo y cuándo no

**Sí:** anotación asistida, selección interactiva, objetos para los que no tenés un segmentador entrenado, o como segundo paso tras un detector.

**No, o con cuidado:** si necesitás el **nombre** de la clase (SAM no clasifica); si el contorno es muy fino o de bajo contraste; en dominios especializados como imagen médica, sin validar con expertos; o si un modelo chico entrenado en tus clases cumple con menos recursos.

### 7. Diagnóstico y puente

1. **La máscara toma de más:** punto negativo o caja ajustada.
2. **La máscara toma solo una parte:** otro punto positivo o elegir otra candidata.
3. **Todo sale desplazado:** revisá el orden `(x, y)`. **Máscaras raras:** confirmá que la imagen esté en RGB.
4. **Muy lento o sin memoria:** variante más chica y reutilizar el embedding.

Evaluá con máscaras de referencia propias; "se ve bien" no alcanza para producción. En la **clase 134** vas a usar YOLO11, que entrega cajas y clases que pueden servir de prompt.

### Practicá antes de los ejercicios

1. ¿Qué etiqueta lleva un punto que querés excluir?
2. ¿Por qué conviene llamar una sola vez a `set_image` para varios clics?
3. ¿SAM te dice que la máscara es un perro?
4. ¿Qué agrega SAM 2 para video?

**Respuestas**

1. 0.
2. Porque reutiliza el embedding, la parte cara.
3. No; la clase tiene que venir de otro modelo o de una persona.
4. Memoria de fotogramas previos para propagar máscaras.

### Ideas para llevarte

- El prompt es parte de la entrada: mejorarlo mejora la salida.
- Un clic puede tener varias respuestas legítimas.
- Segmentar no es clasificar.
- SAM y SAM 2 difieren en variantes y clases de la API.
- Siempre validá con tus propias imágenes.

## 📖 Definiciones y características

- **Promptable segmentation**: input = imagen + prompt (punto/caja/mask) → output = mask.
- **Mask decoder**: producirá hasta 3 máscaras por prompt (handles ambigüedad).
- **`SamPredictor`**: API de SAM para una imagen (en SAM 2: `SAM2ImagePredictor`).
- **`SamAutomaticMaskGenerator`**: modo "everything" — segmenta toda la imagen automáticamente (en SAM 2: `SAM2AutomaticMaskGenerator`).
- **SAM 2 memory**: bank de features previas para tracking en video.

## 📂 Dataset / recursos

- Imágenes propias o cualquier dataset visual.
- Modelos pretrained: <https://github.com/facebookresearch/sam2>.
- Librerías: `segment-anything-2` (PyTorch).

## 🧪 Ejercicios

1. **SAM setup**: descargar el checkpoint `vit_h` de SAM (repositorio `segment-anything`). Cargar con `SamPredictor`.
2. **Punto prompt**: `predictor.set_image(img); masks, scores, _ = predictor.predict(point_coords=[[x,y]], point_labels=[1])`.
3. **Box prompt**: pasar `box=[x1,y1,x2,y2]`; útil después de YOLO.
4. **Everything mode**: `SamAutomaticMaskGenerator(sam).generate(img)` → lista de masks.
5. **SAM 2 video tracking**: tomar un punto en frame 0, propagar a través del video.

## 📝 Homework verificable

Pipeline YOLO + SAM para anotación semi-automática:

1. YOLOv11 detecta objects → boxes.
2. Para cada box, SAM produce máscara precisa.
3. Visualizar overlay sobre imagen.
4. Reportar tiempo por imagen.

**Criterio de aceptación**: las máscaras son visualmente correctas (alineadas a contornos); pipeline corre en GPU < 1s por imagen.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| SAM lento en CPU | Es enorme. **Fix**: usar `vit_b` o GPU. |
| Máscara incluye background | Prompt ambiguo. **Fix**: agregar puntos negativos (`labels=0`). |
| Out-of-memory con ViT-H | 4-8 GB VRAM necesarios. **Fix**: `vit_l` o ViT-B. |
| Mask decoder devuelve 3 masks, ¿cuál uso? | El score más alto suele ser la correcta. **Fix**: `multimask_output=False` para 1 sola. |
| SAM 2 tracking pierde objeto en video | Re-prompt cada N frames. |

## ❓ Preguntas frecuentes

**❓ ¿SAM reemplaza segmentación supervisada?**

Para uso interactivo / anotación, sí. Para producción con clases específicas sin intervención humana, fine-tune un segmentador clásico (DeepLabV3+, YOLO-seg) es más eficiente.

**❓ ¿Open vocabulary?**

SAM solo: NO. Para "segmenta el perro" con texto: combinar con **Grounding DINO** (detector text-grounded) → caja → SAM → mask. O usar **Grounded-SAM** end-to-end.

**❓ ¿SAM en mobile?**

Hay versiones distilled: **MobileSAM**, **EfficientSAM** — 10× más rápidas, ligera pérdida de calidad.

**❓ ¿Fine-tune SAM?**

Posible pero rara vez vale la pena. Casos médicos / dominios muy distintos.

**❓ ¿Licencia?**

Apache 2.0. Comercialmente OK.

## 🔗 Referencias

- Kirillov et al. (2023), *Segment Anything*, ICCV.
- Ravi et al. (2024), *SAM 2: Segment Anything in Images and Videos*.
- [Segment Anything project](https://segment-anything.com/).
- [Grounded-SAM](https://github.com/IDEA-Research/Grounded-Segment-Anything).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-133-segment-anything-sam-sam2-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-133-segment-anything-sam-sam2-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 134 — YOLOv11 práctico: detección, segmentación, pose, tracking](../134-yolov11-deteccion-segmentacion-practica/README.md)
