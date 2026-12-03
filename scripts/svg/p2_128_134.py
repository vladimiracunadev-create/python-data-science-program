"""Genera los SVG de las clases 128-134 (parte 2) a partir de cálculos reales.

Uso:  python scripts/svg/p2_128_134.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from generate_class_svgs import (  # noqa: E402
    BLUE,
    GREEN,
    GRID,
    INK,
    ORANGE,
    RED,
    SOFT,
    W,
    arrow,
    box,
    dot,
    line,
    poly,
    rect,
    save,
    text,
)

ROOT = Path(__file__).resolve().parents[2] / "classes" / "parte-2-deep-learning"


def img(number: str, name: str) -> Path:
    return next(ROOT.glob(f"{number}-*")) / "img" / name


def title(s):
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def note(y, s):
    return text(W / 2, y, s, 12, SOFT, "middle")


def grid(left, top, data, cell, label, fill="#f6f8fa"):
    out = [text(left + cell * data.shape[1] / 2, top - 10, label, 13, anchor="middle", bold=True)]
    for (i, j), v in np.ndenumerate(data):
        x, y = left + j * cell, top + i * cell
        out += [rect(x, y, cell, cell, fill, SOFT),
                text(x + cell / 2, y + cell / 2 + 4, f"{v:g}", 12, anchor="middle")]
    return out


def bars(items, top, scale_max):
    out = []
    for i, (label, value, color) in enumerate(items):
        y = top + i * 40
        width = value / scale_max * 360
        out += [text(240, y + 17, label, 13, anchor="end"),
                rect(250, y, width, 24, color),
                text(258 + width, y + 17, f"{value:,}".replace(",", "."), 12)]
    return out


def flow(blocks, y, w=150, gap=40):
    left = (W - len(blocks) * w - (len(blocks) - 1) * gap) / 2
    out = []
    for i, (name, sub) in enumerate(blocks):
        x = left + i * (w + gap)
        out += box(x, y, w, 56, name, sub)
        if i:
            out += arrow(x - gap + 2, y + 28, x - 2, y + 28)
    return out


def svg_128():
    image = np.zeros((5, 5), int)
    image[:, 2:] = 10
    kernel = np.array([[-1, 0, 1]] * 3)
    out = np.array([[np.sum(image[i:i + 3, j:j + 3] * kernel) for j in range(3)] for i in range(3)])
    body = [title("Un filtro de borde vertical")]
    body += grid(40, 70, image, 36, "Imagen 5×5")
    body += grid(300, 105, kernel, 36, "Filtro 3×3")
    body += grid(500, 105, out, 48, "Feature map 3×3", "#dbeafe")
    body += arrow(232, 160, 288, 160) + arrow(420, 160, 488, 160)
    body.append(note(285, "Cada salida suma los productos entre una ventana y el filtro (sin padding)."))
    save(img("128", "convolucion.svg"), 300, "Convolución a mano", body)

    body = [title("Campo receptivo al apilar convoluciones 3×3 (stride 1)")]
    for k in range(1, 4):
        size = 2 * k + 1
        left = 46 + (k - 1) * 230
        for i in range(7):
            for j in range(7):
                inside = abs(i - 3) <= k and abs(j - 3) <= k
                body.append(rect(left + j * 24, 55 + i * 24, 24, 24,
                                 "#bfdbfe" if inside else "#ffffff", GRID))
        body.append(text(left + 84, 248, f"{k} capa(s): {size}×{size}", 13, anchor="middle"))
    body.append(note(280, "En color: píxeles de entrada que influyen en una salida central."))
    save(img("128", "campo-receptivo.svg"), 295, "Campo receptivo", body)


def svg_129():
    m = np.array([[1, 3, 2, 0], [4, 6, 1, 1], [0, 2, 9, 5], [1, 1, 3, 7]])
    blocks = m.reshape(2, 2, 2, 2)
    body = [title("Pooling 2×2 con stride 2")]
    body += grid(60, 70, m, 40, "Mapa 4×4")
    body += grid(340, 90, blocks.max(axis=(1, 3)), 60, "Max", "#dbeafe")
    body += grid(540, 90, blocks.mean(axis=(1, 3)), 60, "Average", "#ccfbf1")
    body += arrow(232, 150, 328, 150)
    body.append(note(262, "Cada ventana 2×2 se resume en un número; no hay pesos que aprender."))
    save(img("129", "pooling.svg"), 280, "Max y average pooling", body)

    convs = (9 * 32 + 32) + (9 * 32 * 64 + 64)
    flat = convs + (5 * 5 * 64 * 128 + 128) + 1290
    body = [title("Parámetros totales según la cabeza de la red")]
    body += bars([("Flatten + Dense(128)", flat, ORANGE),
                  ("Global average pooling", convs + 650, GREEN)], 60, flat)
    body.append(note(165, "Mismas dos convoluciones; cambia lo que viene después."))
    save(img("129", "parametros-gap.svg"), 185, "Flatten contra global average pooling", body)


def svg_130():
    c = 256
    body = [title("Pesos por bloque: 256 canales de entrada y salida")]
    body += bars([("Dos convoluciones 3×3", 18 * c * c, RED),
                  ("Una convolución 3×3", 9 * c * c, ORANGE),
                  ("Bottleneck 1×1, 3×3, 1×1", c * 64 * 2 + 9 * 64 * 64, BLUE),
                  ("Depthwise-separable", 9 * c + c * c, GREEN)], 55, 18 * c * c)
    body.append(note(240, "Sin sesgos. Menos pesos no garantiza menor latencia."))
    save(img("130", "parametros-bloques.svg"), 260, "Parámetros por bloque", body)

    rng = np.random.default_rng(0)
    plain = res = np.ones(32) / np.sqrt(32)
    a, b = [0.0], [0.0]
    for _ in range(50):
        q = np.linalg.qr(rng.standard_normal((32, 32)))[0]
        plain = (0.8 * q).T @ plain
        res = res + (0.05 * q).T @ res
        a.append(float(np.log10(np.linalg.norm(plain))))
        b.append(float(np.log10(np.linalg.norm(res))))

    def sx(i):
        return 70 + i / 50 * 610

    def sy(v):
        return 70 + (1 - v) / 6 * 200

    body = [title("Norma del gradiente tras atravesar capas (modelo lineal)")]
    for v in range(-5, 2):
        body += [line(70, sy(v), 680, sy(v)), text(62, sy(v) + 4, f"1e{v}", 11, SOFT, "end")]
    for i in range(0, 51, 10):
        body.append(text(sx(i), 288, str(i), 11, SOFT, "middle"))
    body += [poly([(sx(i), sy(v)) for i, v in enumerate(a)], RED),
             poly([(sx(i), sy(v)) for i, v in enumerate(b)], GREEN),
             text(90, 52, "verde: con atajo (I + F')", 12, GREEN),
             text(400, 52, "rojo: red plana (F')", 12, RED),
             note(310, "Capas recorridas hacia atrás. Escala logarítmica.")]
    save(img("130", "gradiente-residual.svg"), 325, "Gradiente con y sin atajo", body)


def svg_131():
    body = [title("Transfer learning en dos fases")]
    body.append(text(95, 62, "Fase 1: base congelada", 13, bold=True))
    body += flow([("Imagen", "augmentation"), ("Base", "congelada"), ("Cabeza", "se entrena")], 75)
    body.append(text(95, 172, "Fase 2: ajuste fino", 13, bold=True))
    body += flow([("Imagen", "augmentation"), ("Base", "LR muy bajo"), ("Cabeza", "se entrena")], 185)
    body.append(note(270, "Recompilar al cambiar trainable. BatchNorm en modo inferencia."))
    save(img("131", "dos-fases.svg"), 290, "Dos fases de transfer learning", body)

    means = [3 * (1 - 0.99 ** i) for i in range(301)]

    def sx(i):
        return 70 + i / 300 * 610

    def sy(v):
        return 240 - v / 3 * 180

    body = [title("Media móvil de BatchNorm (momentum 0.99)")]
    for v in range(4):
        body += [line(70, sy(v), 680, sy(v)), text(62, sy(v) + 4, str(v), 11, SOFT, "end")]
    for i in range(0, 301, 100):
        body.append(text(sx(i), 258, str(i), 11, SOFT, "middle"))
    body.append(poly([(sx(i), sy(v)) for i, v in enumerate(means)], BLUE))
    body += [dot(sx(100), sy(means[100]), BLUE),
             text(sx(100) + 10, sy(means[100]) + 18, f"paso 100: {means[100]:.2f}", 12),
             note(282, "Pasos de entrenamiento. Media heredada 0; lotes nuevos con media 3.")]
    save(img("131", "batchnorm.svg"), 300, "Deriva de las estadísticas", body)


def svg_132():
    def outline(x1, y1, x2, y2, color):
        pts = [(x1, y1), (x2, y1), (x2, y2), (x1, y2), (x1, y1)]
        return poly([(60 + x * 3.2, 30 + y * 3.2) for x, y in pts], color, 2.5)

    body = [title("IoU = intersección / unión"),
            rect(60 + 96, 30 + 96, 64, 64, "#fde68a"),
            outline(10, 10, 50, 50, BLUE), outline(30, 30, 70, 70, GREEN),
            text(105, 90, "A", 15, BLUE, bold=True), text(260, 240, "B", 15, GREEN, bold=True),
            text(400, 110, "Intersección: 20×20 = 400", 13),
            text(400, 140, "Unión: 1600 + 1600 − 400 = 2800", 13),
            text(400, 170, f"IoU = {400 / 2800:.3f}", 15, INK, bold=True)]
    save(img("132", "iou.svg"), 275, "Cálculo de IoU", body)

    def sx(v):
        return 70 + v * 610

    def sy(v):
        return 250 - v * 190

    body = [title("Precisión y recall del ejemplo: AP = 0.6875")]
    for x0, x1, h in [(0, 0.5, 1.0), (0.5, 0.75, 0.75)]:
        body.append(rect(sx(x0), sy(h), sx(x1) - sx(x0), sy(0) - sy(h), "#dbeafe"))
    for v in (0, 0.25, 0.5, 0.75, 1):
        body += [text(sx(v), 268, f"{v:g}", 11, SOFT, "middle"),
                 text(62, sy(v) + 4, f"{v:g}", 11, SOFT, "end")]
    pts = [(0.25, 1), (0.5, 1), (0.5, 2 / 3), (0.75, 0.75), (0.75, 0.6)]
    body += [line(sx(0), sy(0), sx(1), sy(0), SOFT), line(sx(0), sy(0), sx(0), sy(1), SOFT)]
    body.append(poly([(sx(x), sy(y)) for x, y in pts], BLUE))
    body += [dot(sx(x), sy(y), BLUE) for x, y in pts]
    body.append(note(292, "Eje horizontal: recall. Vertical: precisión. Área sombreada: AP."))
    save(img("132", "precision-recall.svg"), 305, "Curva precisión-recall", body)


def svg_133():
    body = [title("SAM: la imagen se codifica una vez")]
    body += box(30, 60, 200, 56, "Encoder de imagen", "pesado, una vez")
    body += box(30, 150, 200, 56, "Encoder de prompt", "puntos, caja, máscara")
    body += box(320, 105, 200, 56, "Decoder de máscaras", "liviano, por prompt")
    body += box(580, 105, 110, 56, "Máscaras", "y scores")
    body += arrow(232, 88, 318, 122) + arrow(232, 178, 318, 144) + arrow(522, 133, 578, 133)
    body.append(note(235, "Esquema simplificado."))
    save(img("133", "arquitectura.svg"), 250, "Arquitectura de SAM", body)

    body = [title("Un clic, tres respuestas posibles")]

    def r(x1, y1, x2, y2, fill):
        return rect(130 + x1 * 6, 35 + y1 * 6, (x2 - x1) * 6, (y2 - y1) * 6, fill, SOFT)

    body += [r(6, 4, 34, 36, "#e5e7eb"), r(13, 13, 27, 27, "#bfdbfe"), r(17, 17, 23, 23, "#fde68a"),
             dot(130 + 20.5 * 6, 35 + 20.5 * 6, GREEN, 6), dot(130 + 8.5 * 6, 35 + 20.5 * 6, RED, 6),
             text(420, 90, "gris: conjunto (896 px)", 13),
             text(420, 120, "celeste: objeto (196 px)", 13),
             text(420, 150, "amarillo: parte (36 px)", 13),
             text(420, 190, "punto verde: positivo", 13, GREEN),
             text(420, 215, "punto rojo: negativo", 13, RED),
             note(275, "Máscaras fabricadas a mano para ilustrar; no son salidas de SAM.")]
    save(img("133", "ambiguedad.svg"), 290, "Ambigüedad de un prompt", body)


def svg_134():
    body = [title("Letterbox: 1280×720 hacia 640×640"),
            rect(60, 80, 320, 180, "#dbeafe", SOFT),
            rect(60 + 25, 80 + 50, 100, 100, "none", RED),
            text(220, 68, "Original 1280×720", 13, anchor="middle", bold=True),
            rect(480, 80, 160, 160, "#d1d5db", SOFT),
            rect(480, 115, 160, 90, "#dbeafe", SOFT),
            rect(480 + 12.5, 115 + 25, 50, 50, "none", RED),
            text(560, 68, "Lienzo 640×640", 13, anchor="middle", bold=True),
            text(560, 102, "relleno 140 px", 11, anchor="middle"),
            text(560, 226, "relleno 140 px", 11, anchor="middle")]
    body += arrow(390, 160, 470, 160)
    body.append(note(290, "Escala 0.5 en ambos ejes: el objeto (recuadro rojo) no se deforma."))
    save(img("134", "letterbox.svg"), 305, "Letterbox", body)

    body = [title("Rejillas de predicción con entrada 640")]
    for i, stride in enumerate((8, 16, 32)):
        n = 640 // stride
        left = 40 + i * 230
        step = 180 / n
        for k in range(n + 1):
            body += [line(left, 60 + k * step, left + 180, 60 + k * step, SOFT, 0.5),
                     line(left + k * step, 60, left + k * step, 240, SOFT, 0.5)]
        body.append(text(left + 90, 262, f"stride {stride}: {n}×{n} = {n * n}", 13, anchor="middle"))
    body.append(note(288, "Total: 8400 posiciones. Las rejillas finas favorecen los objetos chicos."))
    save(img("134", "rejillas.svg"), 300, "Rejillas de YOLO", body)


if __name__ == "__main__":
    for fn in (svg_128, svg_129, svg_130, svg_131, svg_132, svg_133, svg_134):
        fn()
