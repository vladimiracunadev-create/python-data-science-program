"""Genera los SVG de las clases 114-120 (parte 2) a partir de cálculos reales.

Uso:  python scripts/svg/p2_114_120.py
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
    line,
    poly,
    rect,
    save,
    text,
)

ROOT = Path(__file__).resolve().parents[2] / "classes" / "parte-2-deep-learning"


def img(number: str, name: str) -> Path:
    return next(ROOT.glob(f"{number}-*")) / "img" / name


def title(s: str) -> str:
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def note(y: float, s: str) -> str:
    return text(W / 2, y, s, 12, SOFT, "middle")


def plot(name, path, series, xlim, ylim, xticks, yticks, xlabel, ylabel):
    """Gráfico de líneas: series = [(etiqueta, color, xs, ys)]."""
    left, top, width, height = 80, 60, 610, 220

    def sx(v):
        return left + (v - xlim[0]) / (xlim[1] - xlim[0]) * width

    def sy(v):
        return top + height - (v - ylim[0]) / (ylim[1] - ylim[0]) * height

    body = [title(name), rect(left, top, width, height, "none", GRID)]
    for v, label in xticks:
        body.append(text(sx(v), top + height + 18, label, 11, SOFT, "middle"))
    for v, label in yticks:
        body += [line(left, sy(v), left + width, sy(v)),
                 text(left - 8, sy(v) + 4, label, 11, SOFT, "end")]
    step = width / len(series)
    for i, (label, color, xs, ys) in enumerate(series):
        body.append(poly([(sx(a), sy(b)) for a, b in zip(xs, ys)], color, 2.0))
        body.append(text(left + step * (i + 0.5), 48, label, 12, color, "middle", True))
    body += [note(top + height + 38, xlabel), text(14, 48, ylabel, 11, SOFT)]
    save(path, 330, name, body)


def bars(name, path, labels, values, colors, shown, ymax, foot):
    body = [title(name), line(50, 250, 690, 250, SOFT)]
    step = 640 / len(values)
    for i, (label, value, color, s) in enumerate(zip(labels, values, colors, shown)):
        x = 50 + step * i + step * 0.18
        h = value / ymax * 180
        body += [rect(x, 250 - h, step * 0.64, h, color),
                 text(x + step * 0.32, 242 - h, s, 12, INK, "middle", True),
                 text(x + step * 0.32, 268, label, 11, SOFT, "middle")]
    body.append(note(295, foot))
    save(path, 310, name, body)


def svg_114():
    g = np.linspace(-3, 3, 241)
    plot("Parte del paso debida al gradiente (η = 0.5, sin momentum)",
         img("114", "lion-paso.svg"),
         [("SGD: η·g", BLUE, g, 0.5 * g), ("Signo (Lion): η·sign(g)", ORANGE, g, 0.5 * np.sign(g))],
         (-3, 3), (-1.7, 1.7), [(v, str(v)) for v in range(-3, 4)],
         [(v, str(v)) for v in (-1.5, 0, 1.5)], "gradiente g", "paso")

    curv = np.array([10.0, 0.1])
    series = []
    for label, color, rule in [
        ("SGD", BLUE, lambda gr: 0.1 * gr),
        ("Signo", ORANGE, lambda gr: 0.02 * np.sign(gr)),
        ("Curvatura", GREEN, lambda gr: 0.1 * np.clip(gr / curv, -1, 1)),
    ]:
        th = np.array([1.01, 1.01])
        costs = []
        for _ in range(101):
            costs.append(np.log10(0.5 * np.sum(curv * th**2)))
            th = th - rule(curv * th)
        series.append((label, color, np.arange(101), costs))
    plot("Valle alargado: costo en 100 pasos", img("114", "valle-optimizadores.svg"), series,
         (0, 100), (-9, 1), [(v, str(v)) for v in range(0, 101, 20)],
         [(v, f"1e{v}") for v in range(-8, 1, 2)], "paso", "costo (log)")


def cosine(t, total, lr):
    return 0.5 * lr * (1 + np.cos(np.pi * np.minimum(t, total) / total))


def svg_115():
    t = np.arange(101)
    plot("Cuatro schedules (η máximo = 0.1)", img("115", "schedules.svg"),
         [("Escalones", RED, t, 0.1 * 0.1 ** (t // 40)),
          ("Exponencial", ORANGE, t, 0.1 * 0.1 ** (t / 100)),
          ("Coseno", BLUE, t, cosine(t, 100, 0.1)),
          ("Warmup + coseno", GREEN, t,
           np.where(t < 10, 0.1 * t / 10, cosine(np.maximum(t - 10, 0), 90, 0.1)))],
         (0, 100), (0, 0.105), [(v, str(v)) for v in range(0, 101, 20)],
         [(v, f"{v:.2f}") for v in (0, 0.05, 0.1)], "step", "η")

    series = []
    for label, color, f in [
        ("Fijo 0.5", RED, lambda i: 0.5),
        ("Fijo 0.005", ORANGE, lambda i: 0.005),
        ("Coseno desde 0.5", GREEN, lambda i: cosine(i, 200, 0.5)),
    ]:
        rng = np.random.default_rng(0)
        th = np.zeros(200)
        err = []
        for i in range(201):
            err.append(np.log10(np.mean((th - 3) ** 2)))
            if i < 200:
                th = th - f(i) * ((th - 3) + rng.normal(0, 1, 200))
        series.append((label, color, np.arange(201), err))
    plot("Error cuadrático medio al óptimo con gradiente ruidoso",
         img("115", "efecto-schedule.svg"), series, (0, 200), (-2.2, 1.2),
         [(v, str(v)) for v in range(0, 201, 50)],
         [(-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10")], "step", "error (log)")


def svg_116():
    w = np.array([3.0, -4.0])
    body = [title("Pesos [3, -4] con λ = 0.1 y max-norm c = 1")]
    cards = [("L1", f"penalización {0.1 * np.abs(w).sum():.1f}", "gradiente [0.1, -0.1]"),
             ("L2", f"penalización {0.1 * np.sum(w**2):.1f}", "gradiente [0.6, -0.8]"),
             ("Max-norm", "norma 5 pasa a 1", "pesos [0.6, -0.8]")]
    for i, (name, a, b) in enumerate(cards):
        x = 25 + i * 232
        body += box(x, 55, 205, 60, name, a)
        body.append(text(x + 102, 140, b, 12, INK, "middle"))
    body.append(note(175, "L1 y L2 suman un término a la loss; max-norm recorta después del update."))
    save(img("116", "penalizaciones.svg"), 195, "Penalizaciones y max-norm", body)

    weights = np.array([1.5, -2.0, 1.0, 0.5, -0.5, 2.0])
    body = [title("MC dropout: 1000 predicciones por entrada (r = 0.3)")]
    for i, (label, x, color) in enumerate([
        ("Entrada clara", [2.0, -1.0, 1.0, 1.0, 0.0, 1.0], GREEN),
        ("Entrada dudosa", [1.0, 1.0, 0.5, 0.0, 0.0, 0.1], ORANGE),
    ]):
        rng = np.random.default_rng(1)
        a = np.array(x)
        mask = rng.random((1000, 6)) >= 0.3
        p = 1 / (1 + np.exp(-(mask * a / 0.7) @ weights))
        hist = np.histogram(p, bins=20, range=(0, 1))[0]
        left = 40 + i * 340
        body += [text(left + 150, 52, f"{label}: desvío {p.std():.3f}", 13, color, "middle", True),
                 line(left, 240, left + 300, 240, SOFT)]
        for k, count in enumerate(hist):
            h = count / 1000 * 170
            body.append(rect(left + k * 15 + 1, 240 - h, 13, h, color))
        for v in (0, 0.5, 1):
            body.append(text(left + v * 300, 258, str(v), 11, SOFT, "middle"))
    body.append(note(285, "Eje horizontal: probabilidad predicha. Altura: fracción de las 1000 pasadas."))
    save(img("116", "mc-dropout.svg"), 300, "Distribuciones MC dropout", body)


def svg_117():
    p = np.arange(1, 9) / 8 * 0.2
    bars("Schedule lineal: probabilidad de descartar cada bloque", img("117", "rate-lineal.svg"),
         [f"bloque {i}" for i in range(1, 9)], p, [BLUE] * 8, [f"{v:.3f}" for v in p], 0.2,
         "N = 8, p máximo = 0.2")
    rng = np.random.default_rng(0)
    rng.random((100_000, 1))  # mismo estado del generador que el código de la clase
    active = (rng.random((20_000, 8)) >= p).sum(axis=1)
    frac = np.array([np.mean(active == k) for k in range(3, 9)])
    bars("Bloques activos en 20.000 sorteos", img("117", "bloques-activos.svg"),
         [f"{k} activos" for k in range(3, 9)], frac, [GREEN] * 6,
         [f"{v:.3f}" for v in frac], frac.max(), f"Promedio: {active.mean():.2f} de 8 bloques")


def svg_118():
    body = [title("Broadcasting: (3, 1) + (3,) produce (3, 3)")]

    def grid(x, y, values, label):
        rows, cols = values.shape
        out = [text(x + cols * 21, y - 10, label, 13, anchor="middle", bold=True)]
        for r in range(rows):
            for c in range(cols):
                out += [rect(x + c * 42, y + r * 36, 42, 36, "#f6f8fa", SOFT),
                        text(x + c * 42 + 21, y + r * 36 + 23, str(int(values[r, c])), 13,
                             anchor="middle")]
        return out

    a = np.array([[1], [2], [3]])
    b = np.array([[10, 20, 30]])
    body += grid(80, 80, a, "a (3, 1)") + [text(165, 140, "+", 22, anchor="middle")]
    body += grid(205, 116, b, "b (1, 3)") + [text(380, 140, "=", 22, anchor="middle")]
    body += grid(440, 80, a + b, "a + b (3, 3)")
    body.append(note(225, "Cada fila de a se combina con cada columna de b."))
    save(img("118", "broadcasting.svg"), 245, "Broadcasting", body)

    rng = np.random.default_rng(0)
    X = rng.standard_normal((100, 2)).astype(np.float32)
    y = (X @ np.array([[1.0], [2.0]], dtype=np.float32) + 3
         + 0.1 * rng.standard_normal((100, 1)).astype(np.float32))
    w, b0, hist = np.zeros((2, 1), dtype=np.float32), np.float32(0), []
    for _ in range(501):
        e = X @ w + b0 - y
        hist.append((float(np.mean(e**2)), float(w[0, 0]), float(w[1, 0]), float(b0)))
        w -= 0.01 * (2 / 100 * X.T @ e)
        b0 -= 0.01 * (2 * e.mean())
    h = np.array(hist)
    t = np.arange(501)
    plot("Los parámetros se acercan a 1, 2 y 3", img("118", "regresion-manual.svg"),
         [("w1", BLUE, t, h[:, 1]), ("w2", ORANGE, t, h[:, 2]), ("b", GREEN, t, h[:, 3])],
         (0, 500), (0, 3.3), [(v, str(v)) for v in range(0, 501, 100)],
         [(v, str(v)) for v in range(4)], f"paso (loss: {h[0, 0]:.2f} a {h[-1, 0]:.4f})", "valor")


def svg_119():
    p = np.linspace(0.05, 1, 200)
    ce = -np.log(p)
    plot("Cross-entropy y focal loss (sin α)", img("119", "focal-loss.svg"),
         [("Cross-entropy (γ = 0)", BLUE, p, ce), ("Focal (γ = 2)", ORANGE, p, (1 - p) ** 2 * ce)],
         (0, 1), (0, 3.1), [(v, str(v)) for v in (0, 0.25, 0.5, 0.75, 1)],
         [(v, str(v)) for v in range(4)], "probabilidad de la clase correcta p_t", "loss")
    f1 = [1.0, 2 * 1 / (2 + 1 + 2)]
    total = 2 * 2 / (4 + 1 + 2)
    values = [*f1, float(np.mean(f1)), total]
    bars("F1 por lote frente a F1 acumulado", img("119", "f1-acumulado.svg"),
         ["lote 1", "lote 2", "promedio (incorrecto)", "acumulado (correcto)"], values,
         [SOFT, SOFT, RED, GREEN], [f"{v:.3f}" for v in values], 1.0,
         "El F1 de la epoch se calcula con los conteos TP, FP y FN sumados.")


def svg_120():
    body = [title("Qué ocurre en cada llamada a una tf.function")]
    body += box(20, 80, 150, 60, "Llamada", "argumentos")
    body += box(210, 80, 150, 60, "Firma", "¿ya hay grafo?")
    body += box(550, 80, 150, 60, "Ejecutar grafo", "corre tf.print")
    body += box(380, 175, 150, 60, "Tracing", "corre print", "#fff4e5", ORANGE)
    body += arrow(170, 110, 210, 110) + arrow(360, 110, 550, 110)
    body += arrow(300, 140, 400, 175) + arrow(515, 175, 590, 140)
    body += [text(455, 100, "sí", 12, GREEN, "middle", True),
             text(325, 172, "no", 12, RED, "middle", True),
             note(265, "Si la firma ya se vio, no se vuelve a trazar.")]
    save(img("120", "tracing.svg"), 285, "Tracing y ejecución", body)

    values = [100, 1, 4, 1]
    bars("Trazas en el imitador de caché", img("120", "retracing.svg"),
         ["100 enteros", "100 escalares", "4 shapes", "4 shapes, firma fija"], values,
         [RED, GREEN, ORANGE, GREEN], [str(v) for v in values], 100,
         "Resultado del imitador en Python; no es una medición de TensorFlow.")


def main():
    for fn in (svg_114, svg_115, svg_116, svg_117, svg_118, svg_119, svg_120):
        fn()


if __name__ == "__main__":
    main()
