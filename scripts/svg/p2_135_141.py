"""Genera los SVG de las clases 135-141 (parte 2) a partir de cálculos reales.

Los que muestran datos ejecutan los bloques ``python`` de la propia lección.

Uso:  python scripts/svg/p2_135_141.py
"""

from __future__ import annotations

import contextlib
import io
import re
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


def folder(number: int) -> Path:
    return next(ROOT.glob(f"{number}-*"))


def lesson(number: int) -> dict:
    readme = (folder(number) / "README.md").read_text(encoding="utf-8")
    section = readme.split("## 🧠", 1)[1].split("\n## 📖", 1)[0]
    ns: dict = {}
    with contextlib.redirect_stdout(io.StringIO()):
        for code in re.findall(r"^```python\n(.*?)^```", section, re.M | re.S):
            exec(code, ns)  # nosec B102 - codigo propio de la clase
    return ns


def write(number: int, name: str, height: int, heading: str, body: list[str]) -> None:
    head = text(W / 2, 26, heading, 16, anchor="middle", bold=True)
    save(folder(number) / "img" / name, height, heading, [head, *body])


def note(y, s):
    return text(W / 2, y, s, 12, SOFT, "middle")


def legend(items, y):
    out = []
    for i, (label, color) in enumerate(items):
        x = 90 + i * 200
        out += [rect(x, y - 10, 12, 12, color), text(x + 18, y, label, 12)]
    return out


def axes(left, top, right, bottom, ticks, sy, fmt):
    out = []
    for v in ticks:
        out += [line(left, sy(v), right, sy(v)),
                text(left - 8, sy(v) + 4, fmt(v), 11, SOFT, "end")]
    return out + [line(left, bottom, right, bottom, SOFT), line(left, top, left, bottom, SOFT)]


def curves(xs, series, ymin, ymax, ticks, fmt, xlabels):
    left, top, right, bottom = 80, 55, 680, 250

    def sx(x):
        return left + 20 + (x - xs[0]) / (xs[-1] - xs[0]) * (right - left - 40)

    def sy(v):
        return bottom - (v - ymin) / (ymax - ymin) * (bottom - top)

    out = axes(left, top, right, bottom, ticks, sy, fmt)
    out += [text(sx(x), bottom + 18, str(x), 11, SOFT, "middle") for x in xlabels]
    for values, color in series:
        pts = [(sx(x), sy(v)) for x, v in zip(xs, values)]
        out.append(poly(pts, color, 2))
        if len(pts) <= 12:
            out += [dot(x, y, color, 3.5) for x, y in pts]
    return out


def hbars(items, top, scale_max, fmt):
    out = []
    for i, (label, value, color) in enumerate(items):
        y = top + i * 38
        width = value / scale_max * 340
        out += [text(230, y + 17, label, 13, anchor="end"), rect(240, y, width, 24, color),
                text(248 + width, y + 17, fmt(value), 12)]
    return out


def svg_135():
    body = []
    for i, (x_label, h) in enumerate([("x₁ = 1", "0.762"), ("x₂ = 0", "0.363"), ("x₃ = 0", "0.180")]):
        x = 90 + i * 210
        body += box(x, 90, 130, 56, "celda (W_h, W_x)", f"h{'₁₂₃'[i]} = {h}")
        body += [text(x + 65, 212, x_label, 13, anchor="middle")]
        body += arrow(x + 65, 196, x + 65, 150)
        if i:
            body += arrow(x - 76, 108, x - 4, 108)
            body += [line(x - 4, 132, x - 76, 132, RED, 2), line(x - 76, 132, x - 66, 127, RED, 2),
                     line(x - 76, 132, x - 66, 137, RED, 2)]
    body += legend([("estado hacia adelante", INK), ("gradiente hacia atrás", RED)], 62)
    body.append(note(245, "La misma celda se repite; el gradiente recorre la cadena en sentido inverso."))
    write(135, "rnn-desenrollada.svg", 262, "RNN desenrollada en el tiempo", body)

    ns = lesson(135)
    xs = list(range(1, 51))
    series = [(np.log10(ns["normas_gradiente"](s)), c)
              for s, c in ((0.5, BLUE), (0.9, GREEN), (1.5, ORANGE))]
    body = curves(xs, series, -16, 2, [-16, -12, -8, -4, 0], lambda v: f"1e{v}", [1, 10, 20, 30, 40, 50])
    body += legend([("escala 0.5", BLUE), ("escala 0.9", GREEN), ("escala 1.5", ORANGE)], 295)
    body.append(note(318, "Eje horizontal: pasos hacia atrás. Eje vertical: norma del jacobiano (escala log)."))
    write(135, "gradiente-tiempo.svg", 332, "Cuánto gradiente llega desde el pasado", body)


def svg_136():
    ns = lesson(136)
    y, a, b, n = ns["y"], ns["a"], ns["b"], ns["n"]

    def sx(i):
        return 40 + i / (n - 1) * 640

    def sy(v):
        return 180 - (v - y.min()) / (y.max() - y.min()) * 120

    body = []
    for lo, hi, color, label in ((0, a, "#dbeafe", "train 70 %"), (a, b, "#fef3c7", "val 15 %"),
                                 (b, n - 1, "#dcfce7", "test 15 %")):
        body += [rect(sx(lo), 55, sx(hi) - sx(lo), 130, color),
                 text((sx(lo) + sx(hi)) / 2, 50, label, 12, anchor="middle")]
    body.append(poly([(sx(i), sy(v)) for i, v in enumerate(y)], SOFT, 0.8))
    body.append(text(360, 214, "Una ventana de ejemplo", 13, anchor="middle", bold=True))
    for i in range(21):
        past = i < 14
        body.append(rect(87 + i * 26, 226, 22, 22, BLUE if past else ORANGE))
    body += [text(268, 268, "lookback: 14 pasos de entrada", 12, BLUE, "middle"),
             text(540, 268, "horizonte: 7 a predecir", 12, ORANGE, "middle"),
             note(292, "El tiempo avanza hacia la derecha; los tramos nunca se mezclan.")]
    write(136, "split-ventanas.svg", 308, "Split temporal y ventanas", body)

    Yte = ns["Yte"]
    series = [(np.abs(ns[k] - Yte).mean(0), c) for k, c in (("directo", BLUE), ("recursivo", ORANGE))]
    seas = np.abs(ns["estacional"] - Yte).mean(0)
    body = curves(list(range(1, 8)), [*series, (seas, RED)], 1.5, 3.0, [1.5, 2.0, 2.5, 3.0],
                  lambda v: f"{v:.1f}", range(1, 8))
    body += legend([("directo", BLUE), ("recursivo", ORANGE), ("naive estacional", RED)], 295)
    body.append(note(318, "Eje horizontal: paso del horizonte. Eje vertical: MAE en test (desde 1.5)."))
    write(136, "error-horizonte.svg", 332, "Error según el horizonte", body)


def svg_137():
    body = [line(60, 80, 660, 80, GREEN, 4), text(60, 68, "c anterior", 12),
            text(660, 68, "c nuevo", 12, anchor="end")]
    for x, name, sub in ((120, "forget f", "× borra"), (300, "input i · g", "+ agrega"),
                         (500, "output o", "o · tanh(c)")):
        body += box(x, 135, 120, 56, name, sub)
    body += arrow(180, 133, 180, 84) + arrow(360, 133, 360, 84) + arrow(560, 84, 560, 133)
    body += [line(60, 230, 560, 230, SOFT, 2), text(60, 250, "h anterior y x actual", 12)]
    body += arrow(180, 230, 180, 193) + arrow(360, 230, 360, 193) + arrow(500, 230, 520, 193)
    body += arrow(622, 163, 680, 163) + [text(660, 150, "h", 13, anchor="middle", bold=True)]
    body.append(note(278, "La línea verde es la memoria: solo se multiplica por f y se le suma lo nuevo."))
    write(137, "celda-lstm.svg", 294, "Celda LSTM", body)

    xs = list(range(0, 101))
    series = [([f**t for t in xs], c) for f, c in ((0.5, RED), (0.9, ORANGE), (0.99, BLUE), (1.0, GREEN))]
    body = curves(xs, series, 0, 1.05, [0, 0.25, 0.5, 0.75, 1.0], lambda v: f"{v:.2f}", [0, 25, 50, 75, 100])
    for i, (label, color) in enumerate((("f = 0.5", RED), ("f = 0.9", ORANGE),
                                        ("f = 0.99", BLUE), ("f = 1.0", GREEN))):
        body += [rect(140 + i * 130, 285, 12, 12, color), text(158 + i * 130, 296, label, 12)]
    body.append(note(318, "Eje horizontal: pasos. Eje vertical: fracción de memoria que queda (f elevado a t)."))
    write(137, "memoria-gate.svg", 332, "Cuánto sobrevive en la cell state", body)


def svg_138():
    body, n = [], 16

    def sx(i):
        return 130 + i * 36

    ys = [260, 215, 170, 125, 80]
    active = {15}
    levels = [active]
    for d in (8, 4, 2, 1):
        levels.append({j for i in levels[-1] for j in (i, i - d)})
    levels = levels[::-1]
    for k, d in enumerate((1, 2, 4, 8)):
        for i in levels[k + 1]:
            for j in (i, i - d):
                body.append(line(sx(j), ys[k], sx(i), ys[k + 1], BLUE, 1.2))
    for k, label in enumerate(("entrada", "d = 1", "d = 2", "d = 4", "d = 8")):
        body.append(text(110, ys[k] + 4, label, 12, anchor="end"))
        body += [dot(sx(i), ys[k], BLUE if i in levels[k] else GRID, 5) for i in range(n)]
    body += [text(sx(0), 282, "t−15", 11, SOFT, "middle"), text(sx(15), 282, "t", 11, SOFT, "middle"),
             note(308, "La salida en t (arriba) depende de las 16 entradas y de ninguna posterior.")]
    write(138, "dilatacion.svg", 322, "Convoluciones causales dilatadas (kernel 2)", body)

    campo = lesson(138)["campo"]
    xs = list(range(1, 11))
    dil = [np.log2(campo(2, [2**i for i in range(c)])) for c in xs]
    flat = [np.log2(campo(2, [1] * c)) for c in xs]
    body = curves(xs, [(dil, BLUE), (flat, ORANGE)], 0, 10.5, [0, 2, 4, 6, 8, 10],
                  lambda v: str(2**v), xs)
    body += legend([("con dilatación", BLUE), ("sin dilatación", ORANGE)], 295)
    body.append(note(318, "Eje horizontal: capas. Eje vertical: campo receptivo en pasos (escala log)."))
    write(138, "campo-receptivo.svg", 332, "Crecimiento del campo receptivo", body)


def svg_139():
    body = []
    for row, (label, chars, y, fill) in enumerate((("entrada", "hola ", 70, "#dbeafe"),
                                                   ("objetivo", "ola m", 170, "#fef3c7"))):
        body.append(text(170, y + 27, label, 13, anchor="end"))
        for i, c in enumerate(chars):
            body += [rect(190 + i * 80, y, 56, 42, fill, SOFT),
                     text(218 + i * 80, y + 27, "␣" if c == " " else c, 16, anchor="middle")]
    for i in range(5):
        body += arrow(218 + i * 80, 116, 218 + i * 80, 166)
    body.append(note(245, "Texto «hola m»: en cada posición se predice el carácter siguiente (␣ es espacio)."))
    write(139, "ventana-objetivo.svg", 262, "Entrada y objetivo desplazados", body)

    ns = lesson(139)
    body = []
    for i, T in enumerate((0.5, 1.0, 2.0)):
        left = 60 + i * 220
        p = ns["softmax"](ns["logits"] / T)
        body.append(text(left + 80, 55, f"T = {T}", 13, anchor="middle", bold=True))
        for j, (v, color) in enumerate(zip(p, (BLUE, ORANGE, GREEN))):
            x, h = left + 10 + j * 52, v * 170
            body += [rect(x, 250 - h, 38, h, color), text(x + 19, 244 - h, f"{v:.3f}", 11, anchor="middle"),
                     text(x + 19, 268, "ABC"[j], 12, anchor="middle")]
        body.append(line(left, 250, left + 164, 250, SOFT))
    body.append(note(295, "Mismos logits [2, 1, 0] para los tokens A, B y C."))
    write(139, "temperatura.svg", 310, "Temperatura y probabilidades", body)


def svg_140():
    body = []
    steps = [("reseña", "texto"), ("vectorizar", "ids + padding"), ("embedding", "(largo, dim)"),
             ("codificar", "un vector"), ("sigmoid", "probabilidad")]
    for i, (name, sub) in enumerate(steps):
        x = 20 + i * 142
        body += box(x, 70, 112, 56, name, sub)
        if i:
            body += arrow(x - 28, 98, x - 2, 98)
    body.append(note(170, "«Codificar» puede ser promedio, Conv1D o LSTM; ahí se decide cuánto pesa el orden."))
    write(140, "pipeline-sentimiento.svg", 190, "Pipeline de clasificación de texto", body)

    ns = lesson(140)
    items = []
    for n_max, color in ((1, RED), (2, ORANGE), (3, GREEN)):
        vec = ns["CountVectorizer"](ngram_range=(1, n_max))
        model = ns["LogisticRegression"](C=10, max_iter=1000).fit(vec.fit_transform(ns["Xtr"]), ns["ytr"])
        items.append((f"n-gramas hasta {n_max}", model.score(vec.transform(ns["Xte"]), ns["yte"]), color))
    body = hbars(items, 55, 1.0, lambda v: f"{v:.3f}")
    body.append(note(195, "Accuracy en test sobre reseñas sintéticas con negación (barras desde 0)."))
    write(140, "ngramas.svg", 212, "El orden local importa", body)


def svg_141():
    body = []
    for i, w in enumerate(("the", "cat", "sleeps")):
        x = 20 + i * 90
        body += box(x, 90, 70, 46, "LSTM", "enc") + [text(x + 35, 185, w, 12, anchor="middle")]
        body += arrow(x + 35, 170, x + 35, 140)
        if i:
            body += arrow(x - 18, 113, x - 2, 113)
    body += arrow(272, 113, 300, 113) + box(302, 90, 90, 46, "estado", "(h, c)") + arrow(394, 113, 420, 113)
    for i, (entra, sale) in enumerate((("<start>", "el"), ("el", "gato"), ("gato", "duerme"))):
        x = 422 + i * 100
        body += box(x, 90, 70, 46, "LSTM", "dec")
        body += [text(x + 35, 185, entra, 12, anchor="middle"), text(x + 35, 52, sale, 12, GREEN, "middle", True)]
        body += arrow(x + 35, 170, x + 35, 140) + arrow(x + 35, 88, x + 35, 60)
        if i:
            body += arrow(x - 28, 113, x - 2, 113)
    body.append(note(222, "Toda la oración fuente pasa al decoder a través de un estado de tamaño fijo."))
    write(141, "encoder-decoder.svg", 238, "Encoder-decoder", body)

    body = box(30, 140, 100, 44, "<start>", "inicio")
    for word, p, y, color in (("el", "0.6", 80, ORANGE), ("un", "0.4", 210, GREEN)):
        body += box(260, y, 90, 44, word, p)
        body += [line(132, 162, 258, y + 22, color, 2)]
    for word, p, y, py, color in (("gato", "0.4 → total 0.24 (greedy)", 80, 80, ORANGE),
                                  ("gato", "0.9 → total 0.36 (beam)", 210, 210, GREEN)):
        body += box(480, y, 90, 44, word, "paso 2") + [line(352, py + 22, 478, y + 22, color, 2),
                                             text(525, y + 62, p, 12, color, "middle")]
    body.append(note(305, "La mejor primera palabra no siempre inicia la mejor secuencia."))
    write(141, "beam-search.svg", 320, "Greedy contra beam search", body)


if __name__ == "__main__":
    for fn in (svg_135, svg_136, svg_137, svg_138, svg_139, svg_140, svg_141):
        fn()
    print("ok")
