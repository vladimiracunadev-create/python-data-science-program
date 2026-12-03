"""Genera los SVG de las clases 188-193 (parte 3).

Los datos salen de ejecutar los bloques ``python`` de cada clase.

Uso:  python scripts/svg/p3_188_193.py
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

ROOT = Path(__file__).resolve().parents[2] / "classes" / "parte-3-estadistica-inferencial"


def lesson(number: str) -> dict:
    readme = next(ROOT.glob(f"{number}-*")) / "README.md"
    section = readme.read_text(encoding="utf-8").split("## 🧠 Explicación paso a paso", 1)[1]
    section = section.split("\n## 📖", 1)[0]
    space: dict = {"__name__": "__lesson__"}
    with contextlib.redirect_stdout(io.StringIO()):
        for code in re.findall(r"^```python\n(.*?)^```", section, re.M | re.S):
            exec(code, space)  # nosec B102 - codigo propio de la clase
    return space


def emit(number, name, height, heading, body, footer):
    path = next(ROOT.glob(f"{number}-*")) / "img" / name
    head = text(W / 2, 26, heading, 16, anchor="middle", bold=True)
    foot = text(W / 2, height - 14, footer, 12, SOFT, "middle")
    save(path, height, heading, [head, *body, foot])


def bars(items, top, scale_max):
    out = []
    for i, (label, value, color) in enumerate(items):
        y = top + i * 30
        width = value / scale_max * 390
        out += [text(200, y + 15, label, 13, anchor="end"),
                rect(210, y, width, 20, color),
                text(218 + width, y + 15, f"{value:.2f}", 12)]
    return out


def axes(xlim, ylim, left=70, right=690, top=62, bottom=270):
    def sx(v):
        return left + (v - xlim[0]) / (xlim[1] - xlim[0]) * (right - left)

    def sy(v):
        return bottom - (v - ylim[0]) / (ylim[1] - ylim[0]) * (bottom - top)

    return sx, sy, [line(left, bottom, right, bottom, SOFT), line(left, top, left, bottom, SOFT)]


def ticks(sx, sy, xs, ys, x0, y0):
    out = [text(sx(v), sy(y0) + 16, f"{v:g}", 11, SOFT, "middle") for v in xs]
    return out + [text(sx(x0) - 6, sy(v) + 4, f"{v:g}", 11, SOFT, "end") for v in ys]


def curve(sx, sy, xs, ys, color, width=2.0):
    return poly([(sx(a), sy(b)) for a, b in zip(xs, ys)], color, width)


def legend(items, y=50):
    out = []
    step = 600 / len(items)
    for i, (label, color) in enumerate(items):
        x = 80 + i * step
        out += [line(x, y - 4, x + 22, y - 4, color, 3), text(x + 28, y, label, 12)]
    return out


def node(x, y, label):
    return [rect(x - 20, y - 15, 40, 30, "#f6f8fa", SOFT),
            text(x, y + 5, label, 14, anchor="middle", bold=True)]


def svg_188():
    body = []
    for left, name, note in [(20, "Cadena", "controlar M corta el efecto"),
                             (260, "Confounder", "controlar Z quita el sesgo"),
                             (500, "Collider", "controlar C crea sesgo")]:
        body += [text(left + 100, 55, name, 14, anchor="middle", bold=True),
                 text(left + 100, 205, note, 12, SOFT, "middle")]
    body += node(45, 120, "T") + node(120, 120, "M") + node(195, 120, "Y")
    body += arrow(66, 120, 98, 120) + arrow(141, 120, 173, 120)
    body += node(360, 90, "Z") + node(295, 160, "T") + node(425, 160, "Y")
    body += arrow(342, 104, 307, 143) + arrow(378, 104, 413, 143)
    body += node(535, 90, "T") + node(665, 90, "Y") + node(600, 160, "C")
    body += arrow(547, 107, 582, 148) + arrow(653, 107, 618, 148)
    emit("188", "estructuras.svg", 245, "Tres piezas de un DAG", body,
         "Las flechas indican causa, no correlación.")
    s = lesson("188")
    coef, y, t, z, c = (s[k] for k in ("coef", "y", "t", "z", "c"))
    values = [("sin controles", coef(y, t), ORANGE), ("controlando z", coef(y, t, z), GREEN),
              ("controlando z y c", coef(y, t, z, c), RED)]
    emit("188", "controles.svg", 180, "Efecto estimado según los controles",
         bars(values, 50, 4), "Efecto verdadero simulado: 2.")


def svg_189():
    body = []
    for y, name, sub in [(55, "Modelo de Y", "aprende E[Y | X]"),
                         (145, "Modelo de T", "aprende E[T | X]")]:
        body += box(210, y, 170, 56, name, sub)
        body += arrow(172, 128, 208, y + 28) + arrow(382, y + 28, 448, 128)
    body += box(20, 100, 150, 56, "4 folds", "entrenar")
    body += box(450, 100, 250, 56, "Fold restante", "residuo Y contra residuo T")
    emit("189", "cross-fitting.svg", 245, "Cross-fitting con 5 folds", body,
         "Se rota hasta que cada fila tiene residuos fuera de muestra.")
    s = lesson("189")
    values = [("OLS lineal", s["ols"], RED), ("DML con bosque", s["theta"], GREEN),
              ("verdadero", 2.0, SOFT)]
    emit("189", "ols-vs-dml.svg", 180, "Confusión no lineal: dos estimadores",
         bars(values, 50, 4.5), "Mismo conjunto de 3000 filas simuladas.")


def svg_190():
    sx, sy, body = axes((-0.15, 1.15), (16, 25))
    body += [curve(sx, sy, [0, 1], [20, 21], BLUE, 3), curve(sx, sy, [0, 1], [23, 21], SOFT, 3),
             curve(sx, sy, [0, 1], [20, 18], ORANGE, 2)]
    body += [dot(sx(a), sy(b), BLUE) for a, b in [(0, 20), (1, 21)]]
    body += [line(sx(1) + 6, sy(21), sx(1) + 6, sy(18), GREEN, 2),
             text(sx(1) + 14, sy(19.4), "efecto +3", 13, GREEN),
             text(sx(0), 288, "antes", 12, SOFT, "middle"),
             text(sx(1), 288, "después", 12, SOFT, "middle")]
    body += ticks(sx, sy, [], [18, 20, 22, 24], -0.15, 16)
    body += legend([("tratada", BLUE), ("control", SOFT), ("contrafactual", ORANGE)])
    emit("190", "did.svg", 325, "Dos regiones, dos momentos", body,
         "El contrafactual copia el cambio del control.")
    s = lesson("190")
    fr = np.linspace(0.05, 1, 20)
    model = [s["ganancia"](s["pred"], f) for f in fr]
    rand = [s["ganancia"](s["azar"], f) for f in fr]
    sx, sy, body = axes((0, 1), (-300, 600))
    body += [line(sx(0), sy(0), sx(1), sy(0), GRID),
             curve(sx, sy, fr, model, GREEN, 3), curve(sx, sy, fr, rand, ORANGE)]
    body += ticks(sx, sy, [0.25, 0.5, 0.75, 1], [-300, 0, 300, 600], 0, -300)
    body += legend([("orden del modelo", GREEN), ("orden al azar", ORANGE)])
    emit("190", "qini.svg", 325, "Conversiones incrementales", body,
         "Horizontal: fracción tratada. Vertical: conversiones ganadas.")


def svg_191():
    s = lesson("191")
    t, real = s["tiempo"], s["tratada"]
    synth = s["donantes"] @ s["w"]
    lo = int(np.floor(min(real.min(), synth.min()))) - 1
    hi = int(np.ceil(max(real.max(), synth.max()))) + 1
    sx, sy, body = axes((0, 29), (lo, hi))
    body += [line(sx(19.5), 62, sx(19.5), 270, SOFT),
             text(sx(19.5) + 6, 262, "intervención", 12, SOFT),
             curve(sx, sy, t, real, BLUE, 3), curve(sx, sy, t, synth, ORANGE)]
    body += ticks(sx, sy, [0, 10, 20, 29], [lo, (lo + hi) // 2, hi], 0, lo)
    body += legend([("tratada", BLUE), ("sintética", ORANGE)])
    emit("191", "sintetico.svg", 325, "Observado frente a control sintético", body,
         "Horizontal: período. Vertical: resultado.")
    names = ["tratada"] + [f"donante {i}" for i in range(1, 9)]
    values = [(n, v, BLUE if i == 0 else SOFT) for i, (n, v) in enumerate(zip(names, s["razones"]))]
    emit("191", "placebos.svg", 360, "Razón RMSPE posterior / previo",
         bars(values, 46, 13), "Cada donante se analiza como si hubiera sido tratado.")


def svg_192():
    s = lesson("192")
    post = s["post"]
    grid = np.linspace(0, 0.25, 200)
    sx, sy, body = axes((0, 0.25), (0, 16))
    low, high = post.ppf([s["colas"][s["i"]], s["colas"][s["i"]] + 0.94])
    body += [rect(sx(low), sy(0) - 8, sx(high) - sx(low), 8, GREEN),
             curve(sx, sy, grid, post.pdf(grid), BLUE, 3),
             curve(sx, sy, [0, 0.25], [1, 1], ORANGE)]
    body += ticks(sx, sy, [0, 0.05, 0.1, 0.15, 0.2, 0.25], [0, 5, 10, 15], 0, 0)
    body += legend([("prior Beta(1, 1)", ORANGE), ("posterior Beta(9, 93)", BLUE),
                    ("HDI 94 %", GREEN)])
    emit("192", "posterior.svg", 325, "De la creencia inicial al posterior", body,
         "Horizontal: tasa de conversión. Vertical: densidad.")
    sx, sy, body = axes((0, 150), (0, 1))
    starts = [(0.02, BLUE), (0.2, ORANGE), (0.5, GREEN), (0.9, RED)]
    for k, (start, color) in enumerate(starts):
        chain = s["metropolis"](start, 0.05, 150, k)[0]
        body.append(curve(sx, sy, range(150), chain, color, 1.5))
    body += ticks(sx, sy, [0, 50, 100, 150], [0, 0.25, 0.5, 0.75, 1], 0, 0)
    body += legend([(f"inicio {v:g}", color) for v, color in starts])
    emit("192", "cadenas.svg", 325, "Cuatro cadenas llegan a la misma zona", body,
         "Horizontal: iteración. Vertical: tasa muestreada.")


def svg_193():
    s = lesson("193")
    body = []
    cen, noc = s["cen"], s["noc"]
    pairs = [("centrada", cen[:, 1], cen[:, 0], RED, 60, 340),
             ("no centrada", noc[:, 1] * np.exp(noc[:, 0]), noc[:, 0], GREEN, 410, 690)]
    for name, a, lt, color, left, right in pairs:
        sx, sy, frame = axes((-10, 10), (-5, 4), left, right)
        body += frame + [text((left + right) / 2, 52, name, 14, color, "middle", True)]
        keep = (np.abs(a) <= 10) & (lt >= -5) & (lt <= 4)
        body += [dot(sx(u), sy(v), color, 1.4) for u, v in zip(a[keep][::3], lt[keep][::3])]
        body.append(line(left, sy(-2), right, sy(-2), SOFT))
        body += ticks(sx, sy, [-10, 0, 10], [-4, -2, 0, 2, 4], -10, -5)
    emit("193", "embudo.svg", 325, "Muestras del embudo (a, log_tau)", body,
         "Horizontal: a (recortado a ±10). La línea marca log_tau = -2.")
    cx, cy, unit = 360, 175, 45
    angle = np.linspace(0, 2 * np.pi, 120)
    circle = np.stack([np.cos(angle), np.sin(angle)])
    body = [line(cx - 150, cy, cx + 150, cy, GRID), line(cx, cy - 105, cx, cy + 105, GRID)]
    for mat, color in [(np.linalg.cholesky(s["cov"]), BLUE), (np.diag(s["desvio_vi"]), ORANGE)]:
        pts = (mat @ circle) * 2
        body.append(poly([(cx + unit * u, cy - unit * v) for u, v in pts.T], color, 2.5))
    body += legend([("posterior real", BLUE), ("mean-field", ORANGE)])
    emit("193", "mean-field.svg", 320, "La aproximación pierde la correlación", body,
         "Contornos a 2 unidades de Mahalanobis; correlación real 0.9.")


if __name__ == "__main__":
    for draw in (svg_188, svg_189, svg_190, svg_191, svg_192, svg_193):
        draw()
