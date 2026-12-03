"""SVG de las explicaciones paso a paso de las clases 079 a 085.

Uso:  python scripts/svg/p1_079_085.py
"""

from __future__ import annotations

import sys
from math import comb
from pathlib import Path

import numpy as np
from sklearn.datasets import load_breast_cancer, load_iris, make_moons
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from generate_class_svgs import (  # noqa: E402
    BLUE,
    GREEN,
    GRID,
    INK,
    ORANGE,
    RED,
    ROOT,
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


def img(num: str, name: str) -> Path:
    return next(ROOT.glob(f"{num}-*")) / "img" / name


def title(s: str) -> str:
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def note(y: float, s: str) -> str:
    return text(W / 2, y, s, 12, SOFT, "middle")


class Panel:
    """Rectángulo con ejes que traduce coordenadas de datos a píxeles."""

    def __init__(self, left, top, width, height, xlim, ylim):
        self.left, self.top, self.width, self.height = left, top, width, height
        self.xlim, self.ylim = xlim, ylim

    def x(self, v):
        return self.left + (v - self.xlim[0]) / (self.xlim[1] - self.xlim[0]) * self.width

    def y(self, v):
        return self.top + self.height - (v - self.ylim[0]) / (self.ylim[1] - self.ylim[0]) * self.height

    def frame(self, xticks=(), yticks=(), fmt="{:g}"):
        base = self.top + self.height
        out = [line(self.left, base, self.left + self.width, base, SOFT),
               line(self.left, self.top, self.left, base, SOFT)]
        for v in xticks:
            out += [line(self.x(v), base, self.x(v), base + 4, SOFT),
                    text(self.x(v), base + 17, f"{v:g}", 11, SOFT, "middle")]
        for v in yticks:
            out += [line(self.left, self.y(v), self.left + self.width, self.y(v), GRID),
                    text(self.left - 6, self.y(v) + 4, fmt.format(v), 11, SOFT, "end")]
        return out

    def curve(self, xs, ys, color, width=2.0):
        return poly([(self.x(a), self.y(b)) for a, b in zip(xs, ys)], color, width)


def legend(x, y, items):
    out = []
    for i, (label, color) in enumerate(items):
        out += [line(x, y + i * 18 - 4, x + 22, y + i * 18 - 4, color, 3),
                text(x + 28, y + i * 18, label, 12)]
    return out


def regions(panel, model, nx, ny, fills):
    """Fondo con la clase predicha, en franjas horizontales."""
    xs = panel.xlim[0] + (np.arange(nx) + 0.5) / nx * (panel.xlim[1] - panel.xlim[0])
    ys = panel.ylim[0] + (np.arange(ny) + 0.5) / ny * (panel.ylim[1] - panel.ylim[0])
    pred = model.predict(np.array([[a, b] for b in ys for a in xs])).reshape(ny, nx)
    cw, ch = panel.width / nx, panel.height / ny
    out = []
    for r in range(ny):
        start = 0
        for c in range(1, nx + 1):
            if c == nx or pred[r, c] != pred[r, start]:
                out.append(rect(panel.left + start * cw, panel.top + panel.height - (r + 1) * ch,
                                (c - start) * cw + 0.4, ch + 0.4, fills[int(pred[r, start])]))
                start = c
    return out


# ── 079 ──────────────────────────────────────────────────────────────────────

def svg_tubo():
    p = Panel(70, 50, 600, 260, (0, 6), (0, 7))
    body = [title("Tubo ε = 0.5 alrededor de la recta ŷ = x")] + p.frame(range(7), range(8))
    body += [p.curve([0, 6], [0, 6], BLUE),
             p.curve([0.5, 6], [1.0, 6.5], SOFT, 1.2), p.curve([0.5, 6], [0.0, 5.5], SOFT, 1.2)]
    for x, y in zip([1, 2, 3, 4, 5], [1.2, 1.7, 3.0, 5.5, 5.1]):
        out = abs(y - x) > 0.5
        if out:
            body += [line(p.x(x), p.y(y), p.x(x), p.y(x + 0.5), RED, 2.5),
                     text(p.x(x) - 10, p.y(y) - 6, "paga 1.5 − 0.5 = 1.0", 12, RED, "end")]
        body.append(dot(p.x(x), p.y(y), RED if out else GREEN, 5))
    body += legend(90, 70, [("predicción", BLUE), ("bordes del tubo (±0.5)", SOFT)])
    body.append(note(345, "Verde: dentro del tubo, pérdida 0. Rojo: fuera, paga solo lo que sobresale."))
    save(img("079", "tubo-epsilon.svg"), 360, "Tubo epsilon de SVR", body)


def svg_perdidas():
    p = Panel(70, 50, 600, 240, (-3, 3), (0, 5))
    r = np.linspace(-3, 3, 241)
    body = [title("Cuánto cuesta cada residuo según la pérdida")] + p.frame(range(-3, 4), range(6))
    sq = r[r ** 2 <= 5]
    body += [p.curve(sq, sq ** 2, RED), p.curve(r, np.abs(r), ORANGE),
             p.curve(r, np.maximum(0, np.abs(r) - 0.5), BLUE, 2.8)]
    body += legend(285, 68, [("cuadrática", RED), ("absoluta", ORANGE), ("ε-insensible (ε = 0.5)", BLUE)])
    body.append(note(325, "Horizontal: residuo. Vertical: pérdida."))
    save(img("079", "perdidas.svg"), 340, "Pérdidas cuadrática, absoluta y epsilon-insensible", body)


def svg_soportes():
    rng = np.random.default_rng(7)
    x = np.sort(rng.uniform(-3, 3, 300))
    y = np.sin(x) + rng.normal(0, 0.2, 300)
    a, _, c, _ = train_test_split(x.reshape(-1, 1), y, test_size=0.3, random_state=42)
    grid = np.linspace(-3, 3, 150)
    body = [title("Mismos datos, dos anchos de tubo (SVR con kernel RBF)")]
    for i, eps in enumerate([0.1, 0.6]):
        m = SVR(C=10, gamma=0.5, epsilon=eps).fit(a, c)
        p = Panel(40 + i * 350, 65, 320, 230, (-3, 3), (-1.8, 1.8))
        pred = m.predict(grid.reshape(-1, 1))
        body += p.frame((-3, 0, 3), (-1, 0, 1))
        support = set(m.support_.tolist())
        for j, (u, v) in enumerate(zip(a[:, 0], c)):
            body.append(dot(p.x(u), p.y(v), ORANGE if j in support else GRID, 2.4))
        body += [p.curve(grid, pred, BLUE), p.curve(grid, pred + eps, SOFT, 1),
                 p.curve(grid, pred - eps, SOFT, 1),
                 text(p.left + 160, 52, f"ε = {eps}: {len(support)} soportes", 13,
                      anchor="middle", bold=True)]
    body.append(note(335, "Naranja: vectores de soporte. Gris claro: filas que no intervienen. "
                          "Líneas grises: bordes del tubo."))
    save(img("079", "epsilon-soportes.svg"), 350, "Efecto de epsilon en los vectores de soporte", body)


# ── 080 ──────────────────────────────────────────────────────────────────────

def gini(labels):
    _, n = np.unique(labels, return_counts=True)
    return 1 - float(np.sum((n / n.sum()) ** 2))


def svg_cortes():
    labels = list("AAABAB")
    body = [title("Tres cortes candidatos para las mismas seis filas")]
    for row, k in enumerate([2, 3, 4]):
        y = 55 + row * 65
        cost = (k * gini(labels[:k]) + (6 - k) * gini(labels[k:])) / 6
        body.append(text(130, y + 25, f"x ≤ {k}.5", 14, anchor="end", bold=True))
        for i, lab in enumerate(labels):
            x = 150 + i * 52 + (24 if i >= k else 0)
            body += [rect(x, y, 44, 38, "#cfe8ff" if lab == "A" else "#ffe3c2", SOFT),
                     text(x + 22, y + 25, lab, 15, anchor="middle")]
        body.append(text(520, y + 25, f"Gini ponderado = {cost:.3f}", 14,
                         GREEN if k == 3 else INK, bold=k == 3))
    body.append(note(265, "El hueco marca el corte. Cuanto menor el valor, menos mezclados quedan los hijos."))
    save(img("080", "cortes-gini.svg"), 280, "Costo Gini de tres cortes", body)


def iris_data():
    d = load_iris()
    a, _, c, _ = train_test_split(d.data[:, 2:], d.target, test_size=0.3, random_state=42,
                                  stratify=d.target)
    return a, c, DecisionTreeClassifier(max_depth=2, random_state=42).fit(a, c)


def svg_arbol():
    _, _, tree = iris_data()
    t = tree.tree_
    names = ["largo", "ancho"]
    body = [title("Árbol de profundidad 2 sobre Iris (entrenamiento: 105 flores)")]

    def node(i, cx, y, spread):
        n = int(t.n_node_samples[i])
        counts = np.rint(t.value[i][0] / t.value[i][0].sum() * n).astype(int).tolist()
        leaf = t.children_left[i] == -1
        head = ("hoja: " + ["setosa", "versicolor", "virginica"][int(np.argmax(counts))] if leaf
                else f"{names[t.feature[i]]} ≤ {t.threshold[i]:.2f}")
        out = [rect(cx - 90, y, 180, 78, "#e6f4ea" if leaf else "#ddf4ff", SOFT),
               text(cx, y + 20, head, 13, anchor="middle", bold=True),
               text(cx, y + 38, f"samples = {n}", 12, anchor="middle"),
               text(cx, y + 54, f"value = {counts}", 12, anchor="middle"),
               text(cx, y + 70, f"gini = {t.impurity[i]:.3f}", 12, anchor="middle")]
        if not leaf:
            for child, sign, label in ((t.children_left[i], -1, "sí"), (t.children_right[i], 1, "no")):
                nx = cx + sign * spread
                out += arrow(cx + sign * 40, y + 78, nx, y + 125)
                out.append(text((cx + sign * 40 + nx) / 2 + sign * 16, y + 100, label, 12, SOFT, "middle"))
                out += node(child, nx, y + 125, spread * 0.65)
        return out

    body += node(0, 320, 45, 170)
    save(img("080", "arbol-iris.svg"), 385, "Árbol de decisión sobre Iris", body)


def svg_regiones():
    X, y, tree = iris_data()
    p = Panel(70, 50, 480, 270, (0.5, 7.5), (0, 2.8))
    body = [title("Cada pregunta traza una línea paralela a un eje")]
    body += regions(p, tree, 280, 140, ["#cfe8ff", "#ffe3c2", "#d7f0dd"])
    body += p.frame(range(1, 8))
    body += [text(p.left - 6, p.y(v) + 4, str(v), 11, SOFT, "end") for v in (0, 1, 2)]
    colors = [BLUE, ORANGE, GREEN]
    body += [dot(p.x(a), p.y(b), colors[c], 3) for (a, b), c in zip(X, y)]
    body += legend(575, 80, list(zip(["setosa", "versicolor", "virginica"], colors)))
    body.append(note(355, "Horizontal: largo del pétalo (cm). Vertical: ancho del pétalo (cm)."))
    save(img("080", "regiones.svg"), 370, "Regiones de decisión sobre Iris", body)


# ── 081 ──────────────────────────────────────────────────────────────────────

def moons():
    X, y = make_moons(n_samples=1000, noise=0.4, random_state=42)
    return train_test_split(X, y, test_size=0.3, random_state=42)


def svg_profundidad():
    a, _, c, _ = moons()
    depths = list(range(1, 16))
    train, cv = [], []
    for d in depths:
        t = DecisionTreeClassifier(max_depth=d, random_state=42)
        cv.append(cross_val_score(t, a, c, cv=5).mean())
        train.append(t.fit(a, c).score(a, c))
    p = Panel(70, 50, 600, 240, (1, 15), (0.7, 1.02))
    body = [title("Más profundidad: sube el train, la validación baja")]
    body += p.frame((1, 3, 5, 7, 9, 11, 13, 15), (0.7, 0.8, 0.9, 1.0), "{:.1f}")
    body += [p.curve(depths, train, BLUE), p.curve(depths, cv, ORANGE)]
    body += legend(100, 70, [("entrenamiento", BLUE), ("validación cruzada", ORANGE)])
    body.append(note(325, "Horizontal: max_depth. Vertical: accuracy."))
    save(img("081", "profundidad.svg"), 340, "Accuracy según profundidad", body)


def svg_fronteras_hoja():
    a, b, c, d = moons()
    body = [title("El mismo árbol sin límites y con min_samples_leaf = 20")]
    for i, (label, leaf) in enumerate([("Sin límites", 1), ("Mínimo 20 filas por hoja", 20)]):
        t = DecisionTreeClassifier(min_samples_leaf=leaf, random_state=42).fit(a, c)
        p = Panel(15 + i * 355, 65, 335, 240, (a[:, 0].min() - 0.1, a[:, 0].max() + 0.1),
                  (a[:, 1].min() - 0.1, a[:, 1].max() + 0.1))
        body += regions(p, t, 120, 90, ["#cfe8ff", "#ffe3c2"])
        body += [dot(p.x(u), p.y(v), ORANGE if k else BLUE, 1.5) for (u, v), k in zip(a, c)]
        body.append(text(p.left + 167, 52, f"{label}: test = {t.score(b, d):.3f}", 13,
                         anchor="middle", bold=True))
    body.append(note(328, "El fondo es la clase predicha; los puntos, los datos de entrenamiento."))
    save(img("081", "fronteras-hoja.svg"), 342, "Fronteras con y sin regularización", body)


def svg_poda():
    a, _, c, _ = moons()
    path = DecisionTreeClassifier(random_state=42).cost_complexity_pruning_path(a, c)
    alphas = np.unique(np.clip(path.ccp_alphas, 0, None))
    scores = [cross_val_score(DecisionTreeClassifier(ccp_alpha=v, random_state=42), a, c, cv=5).mean()
              for v in alphas]
    best = int(np.argmax(scores))
    shown = alphas <= 0.02
    p = Panel(70, 50, 600, 240, (0, 0.02), (0.7, 0.9))
    body = [title("Validación cruzada para cada α de poda")]
    body += p.frame((0, 0.005, 0.01, 0.015, 0.02), (0.7, 0.75, 0.8, 0.85, 0.9), "{:.2f}")
    body.append(p.curve(alphas[shown], np.array(scores)[shown], BLUE))
    body += [dot(p.x(v), p.y(s), BLUE, 2.5) for v, s in zip(alphas[shown], np.array(scores)[shown])]
    body += [dot(p.x(alphas[best]), p.y(scores[best]), ORANGE, 6),
             text(p.x(alphas[best]) + 10, p.y(scores[best]) - 10,
                  f"elegido: α = {alphas[best]:.4f}", 12, ORANGE)]
    body.append(note(325, "Horizontal: ccp_alpha (se muestra hasta 0.02). Vertical: accuracy de validación."))
    save(img("081", "poda-alfa.svg"), 340, "Elección de ccp_alpha", body)


# ── 082 ──────────────────────────────────────────────────────────────────────

def svg_corte_mse():
    x = np.arange(1, 7)
    y = np.array([2, 3, 2, 8, 9, 10])
    p = Panel(70, 50, 600, 240, (0.5, 6.5), (0, 11))
    body = [title("Mejor corte: x ≤ 3.5 y cada lado predice su media")] + p.frame(x, range(0, 11, 2))
    body.append(line(p.x(3.5), p.top, p.x(3.5), p.top + p.height, RED, 1.5))
    for side, lo, hi in ((x <= 3, 0.7, 3.3), (x > 3, 3.7, 6.3)):
        mean = y[side].mean()
        body += [p.curve([lo, hi], [mean, mean], BLUE, 2.5),
                 text(p.x((lo + hi) / 2), p.y(mean) - 22, f"media = {mean:.2f}", 12, BLUE, "middle")]
    body += [dot(p.x(a), p.y(b), ORANGE, 5) for a, b in zip(x, y)]
    body.append(note(325, "Horizontal: x. Vertical: y. Línea roja: el corte."))
    save(img("082", "corte-mse.svg"), 340, "Corte por MSE", body)


def sine():
    rng = np.random.default_rng(42)
    x = np.sort(rng.uniform(-3, 3, 200))
    y = np.sin(x) + rng.normal(0, 0.2, 200)
    return train_test_split(x.reshape(-1, 1), y, test_size=0.3, random_state=42)


def svg_escalera():
    a, _, c, _ = sine()
    grid = np.linspace(-3, 3, 600)
    body = [title("Predicción escalonada sobre una senoide con ruido")]
    for i, (label, depth) in enumerate([("max_depth = 2", 2), ("Sin límite", None)]):
        t = DecisionTreeRegressor(max_depth=depth, random_state=42).fit(a, c)
        p = Panel(40 + i * 350, 65, 320, 230, (-3, 3), (-1.7, 1.7))
        body += p.frame((-3, 0, 3), (-1, 0, 1))
        body += [dot(p.x(u), p.y(v), SOFT, 1.8) for u, v in zip(a[:, 0], c)]
        body += [p.curve(grid, t.predict(grid.reshape(-1, 1)), BLUE if depth else RED, 1.8),
                 text(p.left + 160, 52, f"{label}: {t.get_n_leaves()} hojas", 13,
                      anchor="middle", bold=True)]
    body.append(note(335, "Puntos: datos de entrenamiento. Línea: predicción del árbol."))
    save(img("082", "escalera.svg"), 350, "Árboles de regresión de distinta profundidad", body)


def svg_extrapolacion():
    rng = np.random.default_rng(0)
    x = rng.uniform(0, 10, 200).reshape(-1, 1)
    y = 3 * x[:, 0] + rng.normal(0, 1, 200)
    tree = DecisionTreeRegressor(max_depth=4, random_state=42).fit(x, y)
    lr = LinearRegression().fit(x, y)
    grid = np.linspace(0, 20, 800)
    G = grid.reshape(-1, 1)
    p = Panel(70, 50, 600, 250, (0, 20), (0, 65))
    body = [title("Fuera del rango de entrenamiento")] + [rect(p.x(10), p.top, 300, p.height, "#f6f8fa")]
    body += p.frame(range(0, 21, 5), range(0, 61, 15))
    body += [dot(p.x(u), p.y(v), SOFT, 1.8) for u, v in zip(x[:, 0], y)]
    body += [p.curve(grid, lr.predict(G), ORANGE), p.curve(grid, tree.predict(G), BLUE),
             text(p.x(15), p.y(5), "sin datos de entrenamiento", 12, SOFT, "middle")]
    body += legend(100, 70, [("árbol", BLUE), ("regresión lineal", ORANGE)])
    body.append(note(335, "Horizontal: x. Vertical: y."))
    save(img("082", "extrapolacion.svg"), 350, "El árbol no extrapola", body)


# ── 083 ──────────────────────────────────────────────────────────────────────

def svg_hard_soft():
    probs = [0.45, 0.45, 0.90]
    body = [title("Las mismas probabilidades, dos formas de votar")]
    p = Panel(70, 55, 340, 220, (0, 4), (0, 1))
    body += p.frame((), (0, 0.5, 1), "{:.1f}")
    for i, (name, v) in enumerate(zip("ABC", probs)):
        x = p.x(i + 0.6)
        body += [rect(x, p.y(v), 55, p.y(0) - p.y(v), BLUE if v > 0.5 else ORANGE),
                 text(x + 27, p.y(v) - 6, f"{v:.2f}", 12, anchor="middle"),
                 text(x + 27, 293, f"modelo {name}", 12, SOFT, "middle")]
    for y, head, detail, color in ((80, "Hard: clase 0", "2 votos por la 0, 1 voto por la 1", ORANGE),
                                   (180, "Soft: clase 1", f"promedio = {np.mean(probs):.2f} > 0.50", BLUE)):
        body += [rect(450, y, 245, 70, "#f6f8fa", color),
                 text(572, y + 28, head, 15, color, "middle", True),
                 text(572, y + 52, detail, 12, anchor="middle")]
    body.append(note(320, "Barras: probabilidad de la clase 1. La línea del medio es el umbral 0.5."))
    save(img("083", "hard-soft.svg"), 335, "Voto hard frente a voto soft", body)


def majority(n, copy, p=0.6):
    """Probabilidad exacta de mayoría correcta cuando cada votante copia con probabilidad ``copy``."""
    total = 0.0
    for common_ok, weight in ((1, p), (0, 1 - p)):
        q = copy * common_ok + (1 - copy) * p
        total += weight * sum(comb(n, k) * q ** k * (1 - q) ** (n - k) for k in range(n // 2 + 1, n + 1))
    return total


def svg_mayoria():
    ns = list(range(1, 102, 2))
    p = Panel(70, 50, 600, 240, (1, 101), (0.5, 1.0))
    body = [title("Acierto de la mayoría (cada votante acierta el 60 %)")]
    body += p.frame((1, 21, 41, 61, 81, 101), (0.5, 0.6, 0.7, 0.8, 0.9, 1.0), "{:.1f}")
    items = [("errores independientes", 0.0, BLUE), ("copia la mitad de las veces", 0.5, ORANGE),
             ("copia siempre", 1.0, RED)]
    body += [p.curve(ns, [majority(n, c) for n in ns], color) for _, c, color in items]
    body += legend(440, 170, [(label, color) for label, _, color in items])
    body.append(note(325, "Horizontal: cantidad de votantes. Vertical: probabilidad de acertar."))
    save(img("083", "mayoria.svg"), 340, "Efecto de la correlación en el voto mayoritario", body)


# ── 084 ──────────────────────────────────────────────────────────────────────

def svg_varianza():
    bs = np.arange(1, 101)
    p = Panel(70, 50, 600, 240, (1, 100), (0, 1))
    body = [title("Varianza del promedio de B modelos (σ² = 1)")]
    body += p.frame((1, 20, 40, 60, 80, 100), (0, 0.25, 0.5, 0.75, 1.0), "{:.2f}")
    items = [("ρ = 0.6", 0.6, RED), ("ρ = 0.3", 0.3, ORANGE), ("ρ = 0 (independientes)", 0.0, BLUE)]
    body += [p.curve(bs, rho + (1 - rho) / bs, color) for _, rho, color in items]
    body += legend(440, 75, [(label, color) for label, _, color in items])
    body.append(note(325, "Horizontal: cantidad de modelos B. Vertical: varianza. Cada curva tiende a ρ."))
    save(img("084", "varianza.svg"), 340, "Varianza según número de modelos y correlación", body)


# ── 085 ──────────────────────────────────────────────────────────────────────

def svg_umbrales():
    labels = list("AAABBB")
    ts = np.linspace(1.001, 5.999, 600)
    values = np.arange(1, 7)

    def cost(t):
        k = int(np.sum(values <= t))
        return (k * gini(labels[:k]) + (6 - k) * gini(labels[k:])) / 6

    p = Panel(70, 50, 600, 230, (1, 6), (0, 0.5))
    body = [title("Gini ponderado según dónde se ponga el umbral")]
    body += p.frame(range(1, 7), (0, 0.1, 0.2, 0.3, 0.4, 0.5), "{:.1f}")
    body.append(p.curve(ts, [cost(t) for t in ts], SOFT))
    for t in (1.4, 2.2, 4.7):
        body += [dot(p.x(t), p.y(cost(t)), ORANGE, 6),
                 text(p.x(t) + 10, p.y(cost(t)) - 11, f"{t}: {cost(t):.2f}", 12, ORANGE, "middle")]
    body += [dot(p.x(3.5), p.y(cost(3.5)), GREEN, 7),
             text(p.x(3.5), p.y(0) - 14, "mejor: 3.5", 12, GREEN, "middle", True)]
    body.append(note(318, "Verde: lo que busca Random Forest. Naranja: ejemplos de umbrales que podría "
                          "sortear Extra Trees."))
    save(img("085", "umbrales.svg"), 333, "Mejor umbral frente a umbrales sorteados", body)


def cancer():
    X, y = load_breast_cancer(return_X_y=True)
    return train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)


def svg_correlacion():
    a, b, c, d = cancer()
    body = [title("Qué cambia max_features (200 árboles, 30 columnas)")]
    names, corrs, accs = ["1", "sqrt (5)", "todas (30)"], [], []
    for mf in (1, "sqrt", 1.0):
        rf = RandomForestClassifier(n_estimators=200, max_features=mf, random_state=42).fit(a, c)
        probas = np.array([t.predict_proba(b)[:, 1] for t in rf.estimators_])
        corrs.append(np.corrcoef(probas - d)[np.triu_indices(200, 1)].mean())
        accs.append(np.mean((probas > 0.5) == d))
    for i, (head, values, color) in enumerate([("Correlación entre errores", corrs, ORANGE),
                                               ("Acierto de un árbol promedio", accs, BLUE)]):
        p = Panel(50 + i * 355, 75, 300, 200, (0, 3), (0, 1))
        body += p.frame((), (0, 0.5, 1), "{:.1f}")
        body.append(text(p.left + 150, 55, head, 13, anchor="middle", bold=True))
        for j, (name, v) in enumerate(zip(names, values)):
            x = p.x(j + 0.2)
            body += [rect(x, p.y(v), 60, p.y(0) - p.y(v), color),
                     text(x + 30, p.y(v) - 6, f"{v:.3f}", 12, anchor="middle"),
                     text(x + 30, 293, name, 12, SOFT, "middle")]
    body.append(note(320, "Horizontal: max_features. Ambos paneles parten de cero."))
    save(img("085", "correlacion.svg"), 335, "Correlación y acierto según max_features", body)


def svg_oob():
    a, _, c, _ = cancer()
    ns = [25, 50, 100, 200, 500]
    scores = [RandomForestClassifier(n_estimators=n, oob_score=True, random_state=42).fit(a, c).oob_score_
              for n in ns]
    p = Panel(70, 50, 600, 230, (0, 4), (0.93, 0.97))
    body = [title("Score OOB según la cantidad de árboles")]
    body += p.frame((), (0.93, 0.94, 0.95, 0.96, 0.97), "{:.2f}")
    body.append(p.curve(range(5), scores, BLUE))
    for i, (n, s) in enumerate(zip(ns, scores)):
        x = p.x(i)
        body += [dot(x, p.y(s), BLUE, 5), text(x + 4, p.y(s) - 12, f"{s:.3f}", 12),
                 text(x, 298, str(n), 11, SOFT, "middle")]
    body.append(note(322, "Horizontal: n_estimators (posiciones equiespaciadas). Eje vertical recortado: "
                          "de 0.93 a 0.97."))
    save(img("085", "oob-arboles.svg"), 337, "OOB según número de árboles", body)


def main() -> None:
    for draw in (svg_tubo, svg_perdidas, svg_soportes, svg_cortes, svg_arbol, svg_regiones,
                 svg_profundidad, svg_fronteras_hoja, svg_poda, svg_corte_mse, svg_escalera,
                 svg_extrapolacion, svg_hard_soft, svg_mayoria, svg_varianza, svg_umbrales,
                 svg_correlacion, svg_oob):
        draw()
    print("SVG de las clases 079 a 085 generados")


if __name__ == "__main__":
    main()
