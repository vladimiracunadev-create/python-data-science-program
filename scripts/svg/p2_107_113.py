"""Genera los SVG de las clases 107-113 (parte 2) a partir de cálculos reales.

Uso:  python scripts/svg/p2_107_113.py
"""

from __future__ import annotations

import math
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
    dot,
    line,
    poly,
    rect,
    save,
    text,
)

PART = Path(__file__).resolve().parents[2] / "classes" / "parte-2-deep-learning"


def img(number: str, name: str) -> Path:
    return next(PART.glob(f"{number}-*")) / "img" / name


def title(s: str) -> str:
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def note(y: float, s: str) -> str:
    return text(W / 2, y, s, 12, SOFT, "middle")


def legend(y, items, left=80, step=190):
    out = []
    for i, (label, color) in enumerate(items):
        x = left + i * step
        out += [line(x, y - 4, x + 22, y - 4, color, 3), text(x + 28, y, label, 12)]
    return out


def chart(xlim, ylim, xticks, yticks, series, left=80, top=50, width=600, height=220,
          xlabel="", yfmt=lambda v: f"{v:g}"):
    """Marco con marcas y una línea por serie; series = [(xs, ys, color)]."""
    def sx(v):
        return left + (v - xlim[0]) / (xlim[1] - xlim[0]) * width

    def sy(v):
        return top + height - (v - ylim[0]) / (ylim[1] - ylim[0]) * height

    out = [rect(left, top, width, height, "none", GRID)]
    out += [text(sx(v), top + height + 15, f"{v:g}", 11, SOFT, "middle") for v in xticks]
    out += [text(left - 6, sy(v) + 4, yfmt(v), 11, SOFT, "end") for v in yticks]
    for xs, ys, color in series:
        out.append(poly([(sx(a), sy(min(max(b, ylim[0]), ylim[1]))) for a, b in zip(xs, ys)],
                        color, 2.2))
    if xlabel:
        out.append(text(left + width / 2, top + height + 32, xlabel, 12, SOFT, "middle"))
    return out


def bars(labels, groups, vmax, fmt, left=80, top=55, width=600, height=200):
    """Barras agrupadas; groups = [(valores, color)]."""
    base = top + height
    out = [line(left, base, left + width, base, SOFT)]
    slot = width / len(labels)
    bw = slot * 0.8 / len(groups)
    for i, label in enumerate(labels):
        for j, (values, color) in enumerate(groups):
            x = left + i * slot + slot * 0.1 + j * bw
            h = values[i] / vmax * height
            out += [rect(x, base - h, bw - 4, h, color),
                    text(x + (bw - 4) / 2, base - h - 5, fmt(values[i]), 11, INK, "middle")]
        out.append(text(left + (i + 0.5) * slot, base + 17, label, 12, INK, "middle"))
    return out


def flow(y, labels, colors, left=30, bw=150, gap=20):
    out = []
    for i, (label, color) in enumerate(zip(labels, colors)):
        x = left + i * (bw + gap)
        out.append(rect(x, y, bw, 44, "#f6f8fa", color))
        out.append(text(x + bw / 2, y + 27, label, 13, INK, "middle"))
        if i:
            out += arrow(x - gap + 2, y + 22, x - 2, y + 22)
    return out


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


# ── 107 ──────────────────────────────────────────────────────────────────────

def grad_norms(kind, std, layers=10, n=100):
    rng = np.random.default_rng(0)
    f = {"sigmoid": sigmoid, "relu": lambda z: np.maximum(z, 0)}[kind]
    df = {"sigmoid": lambda z: sigmoid(z) * (1 - sigmoid(z)),
          "relu": lambda z: (z > 0).astype(float)}[kind]
    a = rng.standard_normal((256, n))
    cache = []
    for _ in range(layers):
        W_ = rng.normal(0, std, (n, n))
        z = a @ W_
        cache.append((a, W_, z))
        a = f(z)
    g = rng.standard_normal(a.shape) / len(a)
    out = []
    for inp, W_, z in reversed(cache):
        delta = g * df(z)
        out.append(float(np.linalg.norm(inp.T @ delta)))
        g = delta @ W_.T
    return out[::-1]


def svg_107():
    z = np.linspace(-8, 8, 200)
    s = sigmoid(z)
    body = [title("Derivadas: cuánto deja pasar cada activación")]
    body += chart((-8, 8), (0, 1.1), [-8, -4, 0, 4, 8], [0, 0.25, 0.5, 1],
                  [(z, s * (1 - s), RED), (z, 1 - np.tanh(z) ** 2, ORANGE),
                   (z, (z > 0).astype(float), GREEN)], xlabel="z")
    body += legend(330, [("sigmoid (máx. 0.25)", RED), ("tanh (máx. 1)", ORANGE),
                         ("ReLU (0 o 1)", GREEN)], step=200)
    save(img("107", "derivadas.svg"), 345, "Derivadas de sigmoid, tanh y ReLU", body)

    xs = np.arange(1, 11)
    runs = [("sigmoid, desvío 0.1", "sigmoid", 0.1, RED),
            ("ReLU, He", "relu", math.sqrt(0.02), GREEN),
            ("ReLU, desvío 1", "relu", 1.0, ORANGE)]
    body = [title("Norma del gradiente por capa (escala logarítmica)")]
    body += chart((1, 10), (-7, 10), list(range(1, 11)), [-6, -3, 0, 3, 6, 9],
                  [(xs, np.log10(grad_norms(k, d)), c) for _, k, d, c in runs],
                  xlabel="capa (1 = la más cercana a la entrada)",
                  yfmt=lambda v: f"1e{v:g}")
    body += legend(330, [(r[0], r[3]) for r in runs], step=200)
    save(img("107", "gradiente-por-capa.svg"), 345, "Norma del gradiente en diez capas", body)


# ── 108 ──────────────────────────────────────────────────────────────────────

def stds(std, layers=10, n=256):
    rng = np.random.default_rng(0)
    a = rng.standard_normal((1000, n))
    out = []
    for _ in range(layers):
        a = np.maximum(a @ rng.normal(0, std, (n, n)), 0)
        out.append(float(a.std()))
    return out


def svg_108():
    xs = np.arange(1, 11)
    runs = [("desvío 0.01", 0.01, RED), ("desvío 1", 1.0, ORANGE),
            ("Glorot", math.sqrt(1 / 256), BLUE), ("He", math.sqrt(2 / 256), GREEN)]
    body = [title("Desvío de las salidas capa por capa (ReLU, 256 unidades)")]
    body += chart((1, 10), (-11, 11), list(range(1, 11)), [-10, -5, 0, 5, 10],
                  [(xs, np.log10(stds(d)), c) for _, d, c in runs], xlabel="capa",
                  yfmt=lambda v: f"1e{v:g}")
    body += legend(330, [(r[0], r[2]) for r in runs], step=155)
    save(img("108", "varianza-por-capa.svg"), 345, "Desvío por capa según la inicialización", body)

    body = [title("fan_in y fan_out de una capa densa 4 → 3")]
    left = [(220, 70 + 50 * i) for i in range(4)]
    right = [(500, 95 + 50 * i) for i in range(3)]
    body += [line(a, b, c, d, GRID, 1.5) for a, b in left for c, d in right]
    body += [line(a, b, 500, 145, BLUE, 2) for a, b in left]
    body += [dot(a, b, INK, 9) for a, b in left] + [dot(a, b, BLUE, 9) for a, b in right]
    body += [text(150, 148, "fan_in = 4", 13, anchor="middle", bold=True),
             text(580, 148, "fan_out = 3", 13, anchor="middle", bold=True),
             note(262, "En azul: las 4 conexiones que se suman dentro de una neurona de salida."),
             note(282, "Glorot: Var = 2 / (4 + 3).   He: Var = 2 / 4.")]
    save(img("108", "fan-in-fan-out.svg"), 300, "Conexiones de una capa densa", body)


# ── 109 ──────────────────────────────────────────────────────────────────────

def activations(x):
    phi = np.array([0.5 * (1 + math.erf(v / math.sqrt(2))) for v in x])
    return {"ReLU": np.maximum(x, 0), "Leaky (α = 0.1)": np.where(x > 0, x, 0.1 * x),
            "ELU": np.where(x > 0, x, np.expm1(x)), "GELU": x * phi,
            "Swish": x * sigmoid(x), "Mish": x * np.tanh(np.log1p(np.exp(x)))}


def svg_109():
    x = np.linspace(-4, 2, 200)
    values = activations(x)
    for name, keys, caption in [
        ("lineales-a-trozos.svg", ["ReLU", "Leaky (α = 0.1)", "ELU"],
         "ReLU y sus correcciones para la zona negativa"),
        ("suaves.svg", ["GELU", "Swish", "Mish"], "Activaciones suaves: GELU, Swish y Mish"),
    ]:
        colors = [BLUE, ORANGE, GREEN]
        body = [title(caption)]
        body += chart((-4, 2), (-1.1, 2), [-4, -3, -2, -1, 0, 1, 2], [-1, 0, 1, 2],
                      [(x, values[k], c) for k, c in zip(keys, colors)], xlabel="z")
        body += legend(330, list(zip(keys, colors)), step=200)
        save(img("109", name), 345, caption, body)


# ── 110 ──────────────────────────────────────────────────────────────────────

def svg_110():
    body = [title("Qué números promedia cada normalización")]
    for left, label, cells in [(120, "BatchNorm: por columna", lambda r, c: c == 1),
                               (420, "LayerNorm: por fila", lambda r, c: r == 1)]:
        body.append(text(left + 90, 60, label, 14, anchor="middle", bold=True))
        for r in range(4):
            for c in range(3):
                body.append(rect(left + c * 60, 75 + r * 38, 60, 38,
                                 "#ddf4ff" if cells(r, c) else "#ffffff", SOFT))
        body.append(text(left + 90, 248, "columnas = features", 12, SOFT, "middle"))
        body.append(text(left - 10, 155, "muestras", 12, SOFT, "end"))
    body.append(note(278, "Celdas coloreadas: las que entran en una misma media y varianza."))
    save(img("110", "ejes.svg"), 295, "Ejes de BatchNorm y LayerNorm", body)

    xs = np.arange(0, 101)
    series = []
    for momentum, color in [(0.9, GREEN), (0.99, ORANGE)]:
        rng = np.random.default_rng(0)
        m, history = 0.0, [0.0]
        for _ in range(100):
            m = momentum * m + (1 - momentum) * rng.normal(5, 2, 32).mean()
            history.append(m)
        series.append((xs, history, color))
    body = [title("La media móvil que BatchNorm usa en inferencia")]
    body += chart((0, 100), (0, 6), [0, 25, 50, 75, 100], [0, 1, 3, 5],
                  series + [([0, 100], [5, 5], SOFT)], xlabel="lotes vistos")
    body += legend(330, [("momentum 0.9", GREEN), ("momentum 0.99", ORANGE),
                         ("media real (5)", SOFT)], step=200)
    save(img("110", "media-movil.svg"), 345, "Convergencia de la media móvil", body)


# ── 111 ──────────────────────────────────────────────────────────────────────

def svg_111():
    body = [title("Recortar el vector (30, 4) con umbral 1")]
    ox, oy, k = 90, 230, 130
    body += [line(ox, oy, 650, oy, GRID), line(ox, oy, ox, 55, GRID),
             *arrow(ox, oy, ox + 560, oy - 560 * 4 / 30),
             text(655, 150, "original", 12, SOFT, "end")]
    n = math.hypot(30, 4)
    for x, y, color in [(30 / n, 4 / n, GREEN), (1.0, 1.0, RED)]:
        body += [line(ox, oy, ox + x * k, oy - y * k, color, 3.5),
                 dot(ox + x * k, oy - y * k, color, 6)]
    body += [text(ox + k + 12, oy - k + 4, "por valor: (1, 1), 45°", 13, RED),
             text(ox + k - 10, oy + 20, "por norma: (0.99, 0.13), 7.6°", 13, GREEN),
             note(278, "La flecha original está cortada: mide 30.3 y no entra en la figura.")]
    save(img("111", "norma-vs-valor.svg"), 295, "Clipping por norma y por valor", body)

    def run(clip):
        w, out = 0.0, [0.0]
        for _ in range(20):
            d = -0.5 if w < 3 else 40 * (w - 3) - 0.5
            if clip:
                d = float(np.clip(d, -1, 1))
            w -= 0.5 * d
            out.append(w)
        return out

    xs = np.arange(21)
    body = [title("Un acantilado en el costo: parámetro w en cada paso")]
    body += chart((0, 20), (-2, 4), [0, 5, 10, 15, 20], [-2, 0, 2, 3, 4],
                  [(xs, run(False), RED), (xs, run(True), GREEN)], xlabel="paso")
    body += legend(330, [("sin clipping", RED), ("con clipping 1.0", GREEN)])
    save(img("111", "acantilado.svg"), 345, "Trayectorias con y sin clipping", body)


# ── 112 ──────────────────────────────────────────────────────────────────────

def svg_112():
    body = [title("Las dos etapas de transfer learning")]
    body.append(text(30, 62, "Etapa 1: solo aprende la cabeza", 13, bold=True))
    body += flow(75, ["entrada", "base congelada", "cabeza nueva", "salida"],
                 [SOFT, BLUE, ORANGE, SOFT])
    body.append(text(30, 162, "Etapa 2: aprende todo, con learning rate mucho menor",
                     13, bold=True))
    body += flow(175, ["entrada", "base (ajuste fino)", "cabeza", "salida"],
                 [SOFT, ORANGE, ORANGE, SOFT])
    body.append(note(250, "Borde azul: pesos fijos. Borde naranja: pesos que se actualizan."))
    save(img("112", "dos-etapas.svg"), 265, "Etapas de transfer learning", body)

    # Mismos datos y semilla que el código de la lección.
    from sklearn.linear_model import LogisticRegression
    from sklearn.neural_network import MLPRegressor

    rng = np.random.default_rng(0)
    B = np.linalg.qr(rng.standard_normal((100, 5)))[0]
    X_src = rng.standard_normal((5000, 100))
    Y_src = X_src @ B @ rng.standard_normal((5, 20))
    base = MLPRegressor(hidden_layer_sizes=(5,), activation="identity", max_iter=500,
                        random_state=0).fit(X_src, Y_src)

    def extract(X):
        return X @ base.coefs_[0] + base.intercepts_[0]

    X_test = rng.standard_normal((4000, 100))
    w = rng.standard_normal(5)
    u = rng.standard_normal(100)
    u -= B @ (B.T @ u)
    result = {}
    for name, direction in [("rel", B @ w), ("no", u)]:
        for n in [20, 100, 1000]:
            raw, tr = [], []
            for _ in range(10):
                X = rng.standard_normal((n, 100))
                y, y_test = X @ direction > 0, X_test @ direction > 0
                raw.append(LogisticRegression(max_iter=2000).fit(X, y).score(X_test, y_test))
                m = LogisticRegression(max_iter=2000).fit(extract(X), y)
                tr.append(m.score(extract(X_test), y_test))
            result[name, n] = (float(np.mean(raw)), float(np.mean(tr)))
    labels = [f"{n} etiquetas" for n in [20, 100, 1000]]
    body = [title("Accuracy en test: cuándo ayuda y cuándo perjudica")]
    for top, name, caption in [(70, "rel", "Tarea relacionada con la de origen"),
                               (240, "no", "Tarea no relacionada")]:
        body.append(text(80, top - 20, caption, 13, bold=True))
        body += bars(labels, [([result[name, n][i] for n in [20, 100, 1000]], c)
                              for i, c in enumerate([SOFT, GREEN])], 1.0,
                     lambda v: f"{v:.2f}", top=top, height=110)
    body += legend(405, [("desde cero", SOFT), ("transfer", GREEN)], left=220)
    save(img("112", "cuando-ayuda.svg"), 420, "Transfer en tarea relacionada y no relacionada", body)


# ── 113 ──────────────────────────────────────────────────────────────────────

def path(name, lr, steps=100):
    curv = np.array([1.0, 50.0])
    w, m, s = np.array([10.0, 1.0]), np.zeros(2), np.zeros(2)
    out = [w.copy()]
    for t in range(1, steps + 1):
        g = curv * w
        if name == "sgd":
            step = g
        elif name == "momentum":
            m = 0.9 * m + g
            step = m
        else:
            m = 0.9 * m + 0.1 * g
            s = 0.999 * s + 0.001 * g**2
            step = (m / (1 - 0.9**t)) / (np.sqrt(s / (1 - 0.999**t)) + 1e-7)
        w = w - lr * step
        out.append(w.copy())
    return np.array(out)


def svg_113():
    runs = [("SGD (0.03)", "sgd", 0.03, RED), ("Momentum (0.01)", "momentum", 0.01, BLUE),
            ("Adam (0.3)", "adam", 0.3, GREEN)]
    curv = np.array([1.0, 50.0])
    body = [title("Costo en un valle estrecho (escala logarítmica)")]
    body += chart((0, 100), (-5, 3), [0, 25, 50, 75, 100], [-4, -2, 0, 2],
                  [(np.arange(101), np.log10(0.5 * (curv * path(k, lr) ** 2).sum(axis=1)), c)
                   for _, k, lr, c in runs], xlabel="paso", yfmt=lambda v: f"1e{v:g}")
    body += legend(330, [(r[0], r[3]) for r in runs], step=200)
    save(img("113", "costo.svg"), 345, "Curvas de costo de tres optimizadores", body)

    body = [title("Primeros 20 pasos: SGD zigzaguea, momentum acumula")]
    for left, (label, kind, lr, color) in zip([40, 380], runs[:2]):
        body.append(text(left + 150, 54, label, 13, color, "middle", True))
        body.append(rect(left, 65, 300, 200, "none", GRID))
        pts = [(left + (a + 6) / 18 * 300, 165 - b / 1.6 * 100) for a, b in path(kind, lr, 20)]
        body += [line(left, 165, left + 300, 165), poly(pts, color, 1.5)]
        body += [dot(a, b, color, 3) for a, b in pts]
        body.append(dot(left + 100, 165, INK, 5))
    body.append(note(290, "Horizontal: dirección plana. Vertical: dirección empinada. "
                     "Punto negro: mínimo."))
    save(img("113", "trayectorias.svg"), 305, "Trayectorias de SGD y momentum", body)


def main() -> None:
    for fn in [svg_107, svg_108, svg_109, svg_110, svg_111, svg_112, svg_113]:
        fn()
    print("SVG generados")


if __name__ == "__main__":
    main()
