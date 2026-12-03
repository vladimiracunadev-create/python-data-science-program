# Glosario — Y

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-yys"></a>

## `Y`, `Ŷ`, `Ŝ`

Lo que pasó, lo que decide el modelo y el score que produce.

Es la notación para separar tres cosas que se confunden en equidad: Y es el resultado real observado, Y con sombrero la decisión del modelo y S con sombrero el puntaje continuo antes del umbral. La paridad demográfica mira la decisión; las tasas de error la comparan con la realidad; la calibración compara el puntaje con la frecuencia real. Mover el umbral cambia la decisión, no el puntaje.

**Cuidado:** Si Y proviene de un proceso sesgado, las métricas que la usan heredan el sesgo.

**Clases:** [Clase 224 — Métricas de fairness: demographic parity, equalized odds, calibration](../../classes/parte-7-etica-fairness-privacidad/224-metricas-de-fairness-demographic-parity-equalized-odds-calibration/README.md)

**Términos asociados:** [Tasa base](t.md#t-tasabase) · [TPR / FPR](t.md#t-tprfpr) · [PPV](p.md#t-ppv) · [Calibración](c.md#t-calibracion) · [Umbral](u.md#t-umbral)

**Contenidos asociados:** Atributo protegido A y notación Y / Ŷ / Ŝ; Demographic parity (statistical parity); Equal opportunity y equalized odds (Hardt 2016); Calibration por grupo (Chouldechova 2017); Teorema de imposibilidad (KMR / Chouldechova 2017); Post-processing: threshold por grupo

**Fuentes de la clase 224:**

- Hardt, M., Price, E., Srebro, N. *Equality of Opportunity in Supervised Learning*, NeurIPS 2016. https://arxiv.org/abs/1610.02413
- Chouldechova, A. *Fair prediction with disparate impact: A study of bias in recidivism prediction instruments*, Big Data 2017. https://arxiv.org/abs/1610.07524
- Kleinberg, J., Mullainathan, S., Raghavan, M. *Inherent Trade-Offs in the Fair Determination of Risk Scores*, ITCS 2017. https://arxiv.org/abs/1609.05807
- Barocas, S., Hardt, M., Narayanan, A. *Fairness and Machine Learning* (fairmlbook.org), **cap. 3** — *Classification*.
- [`fairlearn` documentation](https://fairlearn.org/) — Microsoft, MIT license.
- [`AIF360` documentation](https://aif360.res.ibm.com/) — IBM, Apache 2.0.

<a id="t-yolo11"></a>

## YOLO11

Familia de modelos de Ultralytics (el nombre oficial va sin "v").

Es una familia de modelos de visión de Ultralytics, de la línea YOLO, que resuelve detección en una sola pasada y ofrece variantes para segmentación, pose, cajas orientadas y clasificación. Viene en varios tamaños que cambian precisión por velocidad y se usa con pocas líneas desde su librería. Conviene como punto de partida cuando necesitás detectar en tiempo casi real; elegí el tamaño midiendo con tus datos y tu hardware.

**Cuidado:** El nombre oficial es YOLO11, sin v. Revisá la licencia de Ultralytics antes de un uso comercial.

**Clases:** [Clase 134 — YOLOv11 práctico: detección, segmentación, pose, tracking](../../classes/parte-2-deep-learning/134-yolov11-deteccion-segmentacion-practica/README.md)

**Términos asociados:** [Etiqueta YOLO](e.md#t-etiquetayolo) · [`imgsz`](i.md#t-imgsz) · [Letterbox](l.md#t-letterbox) · [Exportar](e.md#t-exportar) · [NMS](n.md#t-nms)

**Fuentes de la clase 134:**

- [Ultralytics YOLOv11](https://docs.ultralytics.com/).
- Redmon et al. (2016), *You Only Look Once* — paper original.
- [Roboflow Universe](https://universe.roboflow.com/) — datasets pre-anotados.
