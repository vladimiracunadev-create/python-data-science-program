"""Genera los SVG de las explicaciones de las clases 100 a 106 (Parte 2).

Uso:  python scripts/svg/p2_100_106.py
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
from sklearn.datasets import make_moons  # noqa: E402
from sklearn.metrics import log_loss  # noqa: E402
from sklearn.neural_network import MLPClassifier  # noqa: E402

ROOT = Path(__file__).resolve().parents[2] / "classes" / "parte-2-deep-learning"


def out(number: int, name: str) -> Path:
    return next(ROOT.glob(f"{number}-*")) / "img" / name


def title(s: str) -> str:
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def note(y: float, s: str) -> str:
    return text(W / 2, y, s, 12, SOFT, "middle")


def label(x: float, y: float, s: str, color: str = SOFT, size: int = 12) -> str:
    return text(x, y, s, size, color, "middle")


def sig(z):
    return 1 / (1 + np.exp(-z))


# ── 100 ──────────────────────────────────────────────────────────────────────

def svg_xor() -> None:
    body = [title("XOR antes y después de la capa oculta")]
    x_in = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    target = [0, 1, 1, 0]
    hidden = (x_in @ np.ones((2, 2)) + np.array([-0.5, -1.5]) > 0).astype(int)
    for left, name, pts, ax in ((90, "Entrada (x1, x2)", x_in, ("x1", "x2")),
                                (450, "Capa oculta (h1, h2)", hidden, ("h1", "h2"))):
        def sx(v):
            return left + v * 160

        def sy(v):
            return 240 - v * 150
        body += [text(left + 80, 56, name, 13, anchor="middle", bold=True),
                 line(left - 20, 260, left + 190, 260, SOFT),
                 line(left - 20, 260, left - 20, 70, SOFT),
                 label(left + 180, 278, ax[0]), label(left - 36, 78, ax[1])]
        for p, t in zip(pts, target):
            body.append(dot(sx(p[0]), sy(p[1]), BLUE if t else ORANGE, 8))
        for p in sorted({tuple(p) for p in pts.tolist()}):
            body.append(label(sx(p[0]), sy(p[1]) - 14, f"({p[0]}, {p[1]})"))
        if name.startswith("Capa"):
            # recta h1 - h2 = 0.5
            body.append(line(sx(0.2), sy(-0.3), sx(1.25), sy(0.75), GREEN, 2))
            body.append(label(sx(0.45), sy(0.55), "en (1, 0) coinciden dos puntos", BLUE))
    body.append(note(305, "Azul: clase 1. Naranja: clase 0. La recta verde es h1 − h2 = 0.5."))
    save(out(100, "xor-capa-oculta.svg"), 320, "XOR en la entrada y en la capa oculta", body)


def svg_forward_backward() -> None:
    h = sig(0.5)
    y = sig(0.5 * h)
    d = (y - 1) * y * (1 - y)
    body = [title("Forward hacia la derecha, gradientes hacia la izquierda")]
    nodes = [(20, "x", "1"), (205, "h", f"{h:.4f}"), (390, "y", f"{y:.4f}"),
             (575, "L", f"{(y - 1) ** 2 / 2:.4f}")]
    for x, name, value in nodes:
        body += box(x, 70, 125, 55, name, value)
    for x in (145, 330, 515):
        body += arrow(x + 3, 97, x + 57, 97)
    body += [label(175, 88, "w1=0.5"), label(360, 88, "w2=0.5"), label(545, 88, "t=1"),
             label(175, 165, f"∂L/∂w1 = {d * 0.5 * h * (1 - h):.4f}", RED),
             label(360, 165, f"∂L/∂w2 = {d * h:.4f}", RED),
             label(452, 192, f"δ salida = {d:.4f}", RED)]
    body += arrow(575, 143, 90, 143)
    body.append(note(222, "Rojo: valores del backward, calculados con las mismas cifras del forward."))
    save(out(100, "forward-backward.svg"), 240, "Forward y backward de la red mínima", body)


# ── 101 ──────────────────────────────────────────────────────────────────────

def svg_softmax() -> None:
    z = np.array([2.0, 1.0, 0.0])
    p = np.exp(z) / np.exp(z).sum()
    body = [title("De logits a probabilidades, y la pérdida según la clase correcta")]
    for i, (zi, pi, color) in enumerate(zip(z, p, (BLUE, GREEN, ORANGE))):
        x = 110 + i * 200
        body += [rect(x, 230 - pi * 220, 90, pi * 220, color),
                 label(x + 45, 222 - pi * 220, f"p = {pi:.3f}", color, 13),
                 label(x + 45, 250, f"clase {i + 1}: logit {zi:.0f}"),
                 label(x + 45, 272, f"si es la correcta: {-np.log(pi):.3f}")]
    body += [line(80, 230, 640, 230, SOFT),
             note(300, "Abajo: pérdida −ln(p). Menos probabilidad a la clase correcta, más pérdida.")]
    save(out(101, "softmax.svg"), 315, "Softmax y entropía cruzada", body)


def svg_curvas() -> None:
    xm, ym = make_moons(n_samples=200, noise=0.35, random_state=0)
    net = MLPClassifier(hidden_layer_sizes=(100, 100), learning_rate_init=0.01,
                        alpha=0.0, random_state=0)
    train, val = [], []
    for _ in range(300):
        net.partial_fit(xm[:100], ym[:100], classes=[0, 1])
        train.append(log_loss(ym[:100], net.predict_proba(xm[:100])))
        val.append(log_loss(ym[100:], net.predict_proba(xm[100:])))
    top = max(max(train), max(val))
    best = int(np.argmin(val))

    def sx(i):
        return 60 + i / 299 * 620

    def sy(v):
        return 260 - v / top * 200
    body = [title("Entrenamiento y validación se separan"),
            line(60, 260, 680, 260, SOFT), line(60, 55, 60, 260, SOFT)]
    for curve, color in ((train, BLUE), (val, ORANGE)):
        body.append(poly([(sx(i), sy(v)) for i, v in enumerate(curve)], color))
    body += [line(sx(best), 60, sx(best), 260, GREEN, 1.5), dot(sx(best), sy(val[best]), GREEN, 5),
             text(sx(best) + 8, 68, f"mínimo de validación: época {best + 1}", 12, GREEN),
             label(60, 278, "1"), label(680, 278, "300"), label(370, 278, "época"),
             text(66, 50, f"pérdida (máximo {top:.2f})", 11, SOFT),
             note(302, "Azul: entrenamiento. Naranja: validación.")]
    save(out(101, "curvas.svg"), 318, "Curvas de pérdida con sobreajuste", body)


# ── 102 ──────────────────────────────────────────────────────────────────────

def svg_pila() -> None:
    sizes = [784, 128, 64, 10]
    body = [title("Sequential: cada capa alimenta a la siguiente")]
    for i, size in enumerate(sizes):
        x = 25 + i * 180
        name = "Input" if i == 0 else f"Dense({size})"
        body += box(x, 70, 130, 55, name, f"(None, {size})")
        params = 0 if i == 0 else sizes[i - 1] * size + size
        body.append(label(x + 65, 150, f"{params} parámetros"))
        if i < 3:
            body += arrow(x + 133, 97, x + 177, 97)
    total = sum(m * n + n for m, n in zip(sizes, sizes[1:]))
    body.append(note(185, f"None es el tamaño del lote. Total: {total} parámetros."))
    save(out(102, "pila-capas.svg"), 205, "Pila de capas densas", body)


def svg_lotes() -> None:
    body = [title("Actualizaciones por época con 48.000 filas")]
    sizes = (32, 128, 1024)
    steps = [int(np.ceil(48000 / b)) for b in sizes]
    for i, (b, s) in enumerate(zip(sizes, steps)):
        y = 60 + i * 45
        width = s / max(steps) * 480
        body += [text(130, y + 19, f"batch {b}", 13, anchor="end"),
                 rect(145, y, width, 28, BLUE), text(153 + width, y + 19, str(s), 13)]
    body.append(note(220, "Lote más grande: menos actualizaciones en cada pasada."))
    save(out(102, "lotes.svg"), 238, "Actualizaciones según el tamaño de lote", body)


# ── 103 ──────────────────────────────────────────────────────────────────────

def svg_wide_deep() -> None:
    body = [title("Wide & Deep: dos caminos que se unen")]
    body += box(20, 130, 105, 55, "Input", "8")
    body += box(170, 130, 105, 55, "Dense", "30, relu")
    body += box(315, 130, 105, 55, "Dense", "30, relu")
    body += box(465, 100, 115, 55, "Concatenate", "8 + 30 = 38")
    body += box(615, 100, 85, 55, "Dense", "1")
    body += arrow(128, 157, 167, 157) + arrow(278, 157, 312, 157)
    body += arrow(423, 157, 462, 140) + arrow(583, 127, 612, 127)
    body += [line(72, 130, 72, 70, SOFT, 1.5), line(72, 70, 522, 70, SOFT, 1.5)]
    body += arrow(522, 70, 522, 97)
    body += [label(297, 62, "camino ancho: la entrada pasa directo", ORANGE),
             label(297, 208, "camino profundo", BLUE)]
    save(out(103, "wide-deep.svg"), 228, "Grafo Wide and Deep", body)


def svg_residual() -> None:
    body = [title("Bloque residual: salida = x + F(x)")]
    body += box(30, 110, 100, 55, "x", "entrada")
    body += box(200, 110, 120, 55, "Capa 1", "con ReLU")
    body += box(375, 110, 120, 55, "Capa 2", "F(x)")
    body += box(560, 110, 120, 55, "Add", "x + F(x)")
    body += arrow(133, 137, 197, 137) + arrow(323, 137, 372, 137) + arrow(498, 137, 557, 137)
    body += [line(80, 110, 80, 65, ORANGE, 2), line(80, 65, 620, 65, ORANGE, 2)]
    body += arrow(620, 65, 620, 107)
    body += [label(350, 57, "atajo: copia de x", ORANGE),
             note(195, "x y F(x) deben tener dimensiones compatibles para poder sumarse.")]
    save(out(103, "bloque-residual.svg"), 215, "Bloque residual", body)


# ── 104 ──────────────────────────────────────────────────────────────────────

def svg_early() -> None:
    val = [0.90, 0.70, 0.60, 0.62, 0.55, 0.58, 0.57, 0.59]

    def sx(e):
        return 80 + (e - 1) * 80

    def sy(v):
        return 250 - (v - 0.5) / 0.45 * 180
    body = [title("Early stopping con patience = 3"), line(60, 255, 680, 255, SOFT),
            poly([(sx(i), sy(v)) for i, v in enumerate(val, 1)], BLUE)]
    for i, v in enumerate(val, 1):
        color = GREEN if i == 5 else RED if i == 8 else BLUE
        body += [dot(sx(i), sy(v), color, 5), label(sx(i), sy(v) - 12, f"{v:.2f}"),
                 label(sx(i), 273, str(i))]
    body += [label(sx(5), 250, "mejor: se restaura", GREEN),
             label(sx(8), 160, "se detiene", RED),
             note(298, "Eje horizontal: época. Eje vertical: pérdida de validación.")]
    save(out(104, "early-stopping.svg"), 315, "Early stopping", body)


def svg_reducir_lr() -> None:
    losses = [1.0, 0.8, 0.8, 0.81, 0.7, 0.7, 0.7, 0.7]
    lr, best, wait, history = 0.01, float("inf"), 0, []
    for v in losses:
        if v < best:
            best, wait = v, 0
        else:
            wait += 1
            if wait >= 2:
                lr, wait = lr * 0.5, 0
        history.append(lr)
    body = [title("El learning rate baja en las mesetas (patience = 2)")]
    for i, (v, r) in enumerate(zip(losses, history)):
        x = 45 + i * 80
        height = r / 0.01 * 130
        body += [rect(x, 220 - height, 55, height, BLUE),
                 label(x + 27, 212 - height, f"{r:g}"),
                 label(x + 27, 240, f"época {i + 1}"),
                 label(x + 27, 260, f"loss {v:.2f}")]
    body.append(note(288, "Altura de la barra: learning rate al terminar cada época."))
    save(out(104, "reducir-lr.svg"), 305, "Reducción del learning rate", body)


# ── 105 ──────────────────────────────────────────────────────────────────────

def svg_grid_random() -> None:
    rng = np.random.default_rng(0)
    grid = np.array([(a, b) for a in (0.2, 0.5, 0.8) for b in (0.2, 0.5, 0.8)])
    random = rng.uniform(0, 1, (9, 2))
    body = [title("Con 9 trials, ¿cuántos valores probás del eje que importa?")]
    for left, name, pts in ((60, "Grid: 3 valores distintos", grid),
                            (420, "Random: 9 valores distintos", random)):
        body += [text(left + 120, 54, name, 13, anchor="middle", bold=True),
                 rect(left, 68, 240, 190, "none", GRID)]
        for a, b in pts:
            x = left + a * 240
            body += [dot(x, 258 - b * 190, BLUE, 5), line(x, 266, x, 282, ORANGE, 2)]
        body.append(label(left + 120, 300, "hiperparámetro importante"))
    body.append(note(322, "Marcas naranjas: proyección de cada punto sobre el eje horizontal."))
    save(out(105, "grid-random.svg"), 338, "Grid search contra random search", body)


def svg_halving() -> None:
    body = [title("Successive halving: menos candidatos, más épocas")]
    for i, (n, epochs) in enumerate(((8, 1), (4, 2), (2, 4), (1, 8))):
        y = 60 + i * 45
        body.append(text(30, y + 18, f"Ronda {i + 1}", 13))
        for k in range(n):
            body.append(rect(130 + k * 48, y, 40, 26, GREEN if n == 1 else BLUE))
        body.append(text(540, y + 18, f"hasta {epochs} época{'s' if epochs > 1 else ''}", 13))
    body.append(note(260, "Cada cuadro es una configuración que sigue viva."))
    save(out(105, "halving.svg"), 278, "Rondas de successive halving", body)


# ── 106 ──────────────────────────────────────────────────────────────────────

def svg_asha() -> None:
    body = [title("Esperar la ronda completa o decidir al llegar (esquema)")]
    durations = (2, 3, 6)
    for top, name in ((60, "Síncrono"), (190, "Asíncrono")):
        body.append(text(20, top + 8, name, 13, bold=True))
        for k, d in enumerate(durations):
            y = top + 18 + k * 28
            body += [text(105, y + 14, f"trial {k + 1}", 12, SOFT, "end"),
                     rect(115, y, d * 55, 18, BLUE)]
            if name == "Síncrono" and d < 6:
                body.append(rect(115 + d * 55, y, (6 - d) * 55, 18, GRID))
            if name == "Asíncrono" and d < 6:
                body.append(rect(115 + d * 55, y, (6 - d) * 55, 18, GREEN))
    body.append(note(318, "Azul: primer escalón. Gris: recurso esperando. Verde: recurso con otro trabajo."))
    save(out(106, "sincrono-asha.svg"), 335, "Halving síncrono y asíncrono", body)


def svg_pbt() -> None:
    rng = np.random.default_rng(0)
    lr = np.array([0.001, 0.01, 0.1, 1.1])
    w = np.full(4, 10.0)
    for _ in range(5):
        w = w - lr * 2 * w
    order = np.argsort(np.abs(w))
    best, worst = int(order[0]), int(order[-1])
    new_lr = lr[best] * rng.choice([0.8, 1.2])
    body = [title("PBT, primera ronda: el peor copia al mejor y varía el learning rate")]
    for i in range(4):
        x = 25 + i * 175
        color = GREEN if i == best else RED if i == worst else SOFT
        body.append(text(x + 70, 62, f"miembro {i + 1}", 13, color, "middle", True))
        body += box(x, 75, 140, 55, f"lr = {lr[i]:g}", f"|w| = {abs(w[i]):.3f}")
        after_w = w[best] if i == worst else w[i]
        after_lr = new_lr if i == worst else lr[i]
        body += arrow(x + 70, 134, x + 70, 168)
        body += box(x, 172, 140, 55, f"lr = {after_lr:.3g}", f"|w| = {abs(after_w):.3f}")
    body.append(note(256, "Arriba: tras 5 pasos. Abajo: después de explotar y explorar. "
                          "Rojo: peor. Verde: mejor."))
    save(out(106, "pbt.svg"), 275, "Population Based Training", body)


def main() -> None:
    for fn in (svg_xor, svg_forward_backward, svg_softmax, svg_curvas, svg_pila, svg_lotes,
               svg_wide_deep, svg_residual, svg_early, svg_reducir_lr, svg_grid_random,
               svg_halving, svg_asha, svg_pbt):
        fn()


if __name__ == "__main__":
    main()
