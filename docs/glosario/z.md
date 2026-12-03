# Glosario — Z

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-zeropointz"></a>

## Zero point (`z`)

Entero que representa exactamente el 0 real.

Es el entero que representa exactamente el cero real en la cuantización. Permite mapear rangos asimétricos, como activaciones que solo son positivas, sin desperdiciar valores enteros. Que el cero sea exacto importa porque aparece mucho en rellenos y activaciones. Se usa junto con la escala para convertir en ambos sentidos; en la cuantización simétrica, habitual para pesos, suele ser cero.

**Cuidado:** No confundas el zero point con el valor real cero: es su código entero.

**Clases:** [Clase 169 — TF Lite (mobile/embedded)](../../classes/parte-2-deep-learning/169-tf-lite-mobile-embedded/README.md)

**Términos asociados:** [Escala (`s`)](e.md#t-escalas) · [Cuantización](c.md#t-cuantizacion) · [Edge](e.md#t-edge)

**Fuentes de la clase 169:**

- Géron, **cap. 19** — *Deploying a Model to a Mobile or Embedded Device*.
- [TensorFlow Lite (LiteRT) docs](https://ai.google.dev/edge/litert).
- [ONNX Runtime Mobile](https://onnxruntime.ai/docs/tutorials/mobile/).
- [CoreML Tools](https://coremltools.readme.io/).

<a id="t-zeroshot"></a>

## Zero-shot

Usarlo en algo nuevo sin entrenarlo para eso.

Significa usar un modelo en una tarea o categorías para las que no lo entrenaste específicamente, sin darle ejemplos de ajuste. Es posible porque aprendió representaciones generales: CLIP compara una imagen con descripciones de clases en texto, y SAM segmenta objetos nuevos a partir de un prompt. Es útil para prototipar o cuando no hay etiquetas. Antes de confiar, medí con un conjunto propio y compará con ajustar el modelo.

**Ejemplo:** Clasificar una foto comparándola con las frases de cada categoría candidata.

**Cuidado:** Su desempeño puede caer mucho en dominios especializados.

**Clases:** [Clase 133 — Segment Anything (SAM / SAM 2): foundation model para segmentación](../../classes/parte-2-deep-learning/133-segment-anything-sam-sam2/README.md) · [Clase 146 — CLIP, SigLIP: multimodal embeddings (visión + texto)](../../classes/parte-2-deep-learning/146-clip-siglip-multimodal-embeddings/README.md)

**Términos asociados:** [Few-shot](f.md#t-fewshot) · [Prompt](p.md#t-prompt) · [Embedding multimodal](e.md#t-embeddingmultimodal) · [Fine-tuning](f.md#t-finetuning)

**Fuentes de la clase 133:**

- Kirillov et al. (2023), *Segment Anything*, ICCV.
- Ravi et al. (2024), *SAM 2: Segment Anything in Images and Videos*.
- [Segment Anything project](https://segment-anything.com/).
- [Grounded-SAM](https://github.com/IDEA-Research/Grounded-Segment-Anything).

<a id="t-z"></a>

## `z₀`

Corrección de sesgo: cuánto se descentra la nube bootstrap.

En el intervalo BCa, es la corrección de sesgo: mide cuánto está descentrada la nube bootstrap respecto de la estimación original. Se calcula transformando, con la inversa de la normal, la proporción de réplicas menores que la estimación. Si exactamente la mitad queda por debajo, vale cero. Junto con la aceleración decide qué cuantiles de la distribución bootstrap leer. La librería la calcula.

**Cuidado:** No es el estadístico z de un test, y no repara una muestra que no representa a la población.

**Clases:** [Clase 184 — BCa bootstrap y APIs modernas de scipy](../../classes/parte-3-estadistica-inferencial/184-bca-bootstrap-scipy-permutation-test-moderno/README.md)

**Términos asociados:** [`a`](a.md#t-a) · [Percentile](p.md#t-percentile) · [Jackknife](j.md#t-jackknife) · [Basic](b.md#t-basic)

**Fuentes de la clase 184:**

- Efron (1987), *Better Bootstrap Confidence Intervals*, JASA.
- DiCiccio & Efron (1996), *Bootstrap Confidence Intervals*, Statistical Science.
- [`scipy.stats.bootstrap`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bootstrap.html).
- [`scipy.stats.permutation_test`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.permutation_test.html).
