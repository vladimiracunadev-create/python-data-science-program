"""Genera los SVG de las clases 064-069 y 071 (parte 1) a partir de cálculos reales.

Uso:  python scripts/svg/p1_064_071.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from sklearn.datasets import load_digits, make_classification
from sklearn.linear_model import LinearRegression, LogisticRegression, SGDClassifier
from sklearn.metrics import (
    average_precision_score,
    confusion_matrix,
    f1_score,
    precision_recall_curve,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
    root_mean_squared_error,
)
from sklearn.model_selection import cross_val_predict, train_test_split
from sklearn.neighbors import NearestNeighbors
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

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


def img(number: str, name: str) -> Path:
    return next(ROOT.glob(f"{number}-*")) / "img" / name


def title(s: str) -> str:
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def note(y: float, s: str) -> str:
    return text(W / 2, y, s, 12, SOFT, "middle")


class Axes:
    """Marco con marcas numéricas y conversión de datos a píxeles."""

    def __init__(self, left, top, width, height, xlim, ylim):
        self.left, self.top, self.width, self.height = left, top, width, height
        self.xlim, self.ylim = xlim, ylim

    def x(self, v):
        return self.left + (v - self.xlim[0]) / (self.xlim[1] - self.xlim[0]) * self.width

    def y(self, v):
        frac = (v - self.ylim[0]) / (self.ylim[1] - self.ylim[0])
        return self.top + self.height - frac * self.height

    def frame(self, xticks, yticks, xlabel="", ylabel=""):
        bottom = self.top + self.height
        out = [rect(self.left, self.top, self.width, self.height, "none", GRID)]
        for v in xticks:
            out.append(text(self.x(v), bottom + 15, f"{v:g}", 11, SOFT, "middle"))
        for v in yticks:
            out.append(text(self.left - 6, self.y(v) + 4, f"{v:g}", 11, SOFT, "end"))
        if xlabel:
            out.append(text(self.left + self.width / 2, bottom + 32, xlabel, 12, SOFT, "middle"))
        if ylabel:
            out.append(text(self.left, self.top - 8, ylabel, 12, SOFT))
        return out

    def curve(self, xs, ys, color, width=2.0):
        return poly([(self.x(a), self.y(b)) for a, b in zip(xs, ys)], color, width)


def legend(x, y, items, step=150):
    out = []
    for i, (label, color) in enumerate(items):
        left = x + i * step
        out += [line(left, y - 4, left + 22, y - 4, color, 3), text(left + 28, y, label, 12)]
    return out


# ── 064 ──────────────────────────────────────────────────────────────────────

def svg_064():
    X, y = make_classification(n_samples=4000, n_features=2, n_informative=2, n_redundant=0,
                               n_clusters_per_class=1, weights=[0.95], class_sep=1.0,
                               flip_y=0.01, random_state=42)
    X_train, _, y_train, _ = train_test_split(X, y, stratify=y, test_size=0.25, random_state=42)
    X_fit, X_val, y_fit, y_val = train_test_split(
        X_train, y_train, stratify=y_train, test_size=0.25, random_state=0)
    p = LogisticRegression().fit(X_fit, y_fit).predict_proba(X_val)[:, 1]
    ts = np.linspace(0.02, 0.80, 79)
    prec = [precision_score(y_val, p >= t, zero_division=1) for t in ts]
    rec = [recall_score(y_val, p >= t) for t in ts]
    f1 = [f1_score(y_val, p >= t) for t in ts]
    best = ts[int(np.argmax(f1))]
    ax = Axes(60, 60, 630, 220, (0, 0.8), (0, 1))
    body = [title("Validación: qué pasa al mover el umbral")]
    body += ax.frame([0, 0.2, 0.4, 0.6, 0.8], [0, 0.5, 1], "umbral sobre la probabilidad")
    body += [ax.curve(ts, prec, BLUE), ax.curve(ts, rec, ORANGE), ax.curve(ts, f1, GREEN, 3),
             line(ax.x(best), 60, ax.x(best), 280, SOFT),
             text(ax.x(best) + 6, 76, f"mejor F1: {best:.2f}", 12, SOFT),
             line(ax.x(0.5), 60, ax.x(0.5), 280, RED),
             text(ax.x(0.5) + 6, 76, "por defecto: 0.50", 12, RED)]
    body += legend(180, 335, [("precision", BLUE), ("recall", ORANGE), ("F1", GREEN)])
    save(img("064", "umbral.svg"), 350, "Precision, recall y F1 según el umbral", body)

    # SMOTE sobre un grupo pequeño, para ver los segmentos
    rng = np.random.default_rng(3)
    pts = rng.uniform(0, 1, (10, 2))
    nb = NearestNeighbors(n_neighbors=4).fit(pts).kneighbors(pts, return_distance=False)[:, 1:]
    ax = Axes(60, 50, 600, 250, (-0.05, 1.05), (-0.05, 1.05))
    body = [title("SMOTE crea puntos sobre segmentos entre vecinos de la minoría"),
            rect(60, 50, 600, 250, "none", GRID)]
    synth = []
    for _ in range(24):
        i = rng.integers(10)
        j = nb[i, rng.integers(3)]
        new = pts[i] + rng.random() * (pts[j] - pts[i])
        body.append(line(ax.x(pts[i, 0]), ax.y(pts[i, 1]), ax.x(pts[j, 0]), ax.y(pts[j, 1])))
        synth.append(new)
    body += [dot(ax.x(a), ax.y(b), ORANGE, 4) for a, b in synth]
    body += [dot(ax.x(a), ax.y(b), BLUE, 6) for a, b in pts]
    body += [dot(190, 322, BLUE, 6), text(202, 326, "positivo real", 12),
             dot(400, 322, ORANGE), text(412, 326, "sintético (k = 3)", 12)]
    save(img("064", "smote.svg"), 340, "Interpolación de SMOTE", body)


# ── 065 ──────────────────────────────────────────────────────────────────────

def svg_065():
    s = np.array([-3, -2, -1, -0.5, 0.2, 0.6, 1, 1.5, 2, 3])
    y = np.array([0, 0, 0, 1, 0, 1, 0, 1, 1, 1])
    body = [title("Diez casos ordenados por score y cuatro umbrales")]
    # posiciones equiespaciadas (orden), no a escala del score
    xs = [185 + 54 * i for i in range(10)]
    body.append(text(20, 62, "score", 12, SOFT))
    body += [text(x, 62, f"{v:g}", 12, INK, "middle") for x, v in zip(xs, s)]
    for row, t in enumerate([-1, 0, 0.8, 1.2]):
        yy = 100 + row * 42
        pred = s > t
        cut = xs[int(np.argmax(pred))] - 27
        body.append(rect(cut, yy - 16, xs[-1] + 22 - cut, 32, "#ddf4ff"))
        body.append(line(cut, yy - 18, cut, yy + 18, INK, 2.5))
        body.append(text(20, yy + 4, f"umbral {t:g}", 13, bold=True))
        body += [dot(x, yy, GREEN if real else RED, 8) for x, real in zip(xs, y)]
        body.append(text(20, yy + 19, f"P {precision_score(y, pred):.2f}  "
                         f"R {recall_score(y, pred):.2f}", 11, SOFT))
    body += [dot(190, 270, GREEN, 7), text(202, 274, "positivo real", 12),
             dot(330, 270, RED, 7), text(342, 274, "negativo real", 12),
             rect(470, 262, 22, 16, "#ddf4ff"), text(500, 274, "marcado como positivo", 12)]
    save(img("065", "umbral-diez-casos.svg"), 290, "Umbrales sobre diez casos", body)

    X, digits = load_digits(return_X_y=True)
    model = make_pipeline(StandardScaler(), SGDClassifier(random_state=42))
    scores = cross_val_predict(model, X, digits == 5, cv=3, method="decision_function")
    prec, rec, th = precision_recall_curve(digits == 5, scores)
    keep = (th >= -40) & (th <= 20)
    t95 = th[int(np.argmax(prec[:-1] >= 0.95))]
    ax = Axes(60, 60, 630, 220, (-40, 20), (0, 1))
    body = [title("Detector de cincos: precision y recall según el umbral")]
    body += ax.frame([-40, -30, -20, -10, 0, 10, 20], [0, 0.5, 1], "umbral sobre el score")
    body += [ax.curve(th[keep], prec[:-1][keep], BLUE), ax.curve(th[keep], rec[:-1][keep], ORANGE),
             line(ax.x(t95), 60, ax.x(t95), 280, GREEN),
             text(ax.x(t95) - 6, 262, f"precision ≥ 0.95: {t95:.1f}", 12, GREEN, "end"),
             line(ax.x(0), 60, ax.x(0), 280, RED),
             text(ax.x(0) + 6, 262, "por defecto: 0", 12, RED)]
    body += legend(240, 335, [("precision", BLUE), ("recall", ORANGE)])
    save(img("065", "precision-recall-umbral.svg"), 350, "Precision y recall por umbral", body)


# ── 066 ──────────────────────────────────────────────────────────────────────

def synthetic_scores():
    rng = np.random.default_rng(42)
    return rng.normal(0, 1, 20000), rng.normal(2, 1, 1000)


def svg_066():
    neg, pos = synthetic_scores()
    s = np.r_[neg, pos]
    y = np.r_[np.zeros(len(neg)), np.ones(len(pos))]
    left = Axes(40, 60, 350, 220, (-4, 6), (0, 0.52))
    right = Axes(460, 60, 230, 220, (0, 1), (0, 1))
    body = [title("Scores de cada clase y curva ROC resultante")]
    body += left.frame([-4, -2, 0, 2, 4, 6], [], "score", "densidad de cada clase")
    for values, color in [(neg, RED), (pos, GREEN)]:
        h, edges = np.histogram(values, bins=40, range=(-4, 6), density=True)
        body.append(left.curve((edges[:-1] + edges[1:]) / 2, h, color))
    body += [line(left.x(1), 60, left.x(1), 280, INK),
             text(left.x(1) + 5, 76, "umbral", 12),
             text(left.x(-4) + 8, 100, "negativos", 12, RED),
             text(left.x(6) - 8, 100, "positivos", 12, GREEN, "end")]
    fpr, tpr, _ = roc_curve(y, s)
    body += right.frame([0, 0.5, 1], [0, 0.5, 1], "FPR", "TPR")
    body += [right.curve([0, 1], [0, 1], GRID), right.curve(fpr, tpr, BLUE),
             dot(right.x(np.mean(neg > 1)), right.y(np.mean(pos > 1)), INK, 5),
             text(right.x(0.95), right.y(0.12), f"AUC = {roc_auc_score(y, s):.3f}", 13, BLUE, "end")]
    body.append(note(335, "El punto negro de la curva corresponde al umbral dibujado a la izquierda."))
    save(img("066", "scores-y-roc.svg"), 350, "Scores y curva ROC", body)

    left = Axes(60, 70, 260, 220, (0, 1), (0, 1))
    right = Axes(420, 70, 260, 220, (0, 1), (0, 1))
    body = [title("Mismos positivos, distinta cantidad de negativos")]
    body += left.frame([0, 0.5, 1], [0, 0.5, 1], "FPR", "TPR (curva ROC)")
    body += right.frame([0, 0.5, 1], [0, 0.5, 1], "recall", "precision (curva PR)")
    stats = []
    for n, color in [(1000, BLUE), (20000, ORANGE)]:
        s = np.r_[neg[:n], pos]
        y = np.r_[np.zeros(n), np.ones(len(pos))]
        fpr, tpr, _ = roc_curve(y, s)
        prec, rec, _ = precision_recall_curve(y, s)
        body += [left.curve(fpr, tpr, color), right.curve(rec, prec, color)]
        stats.append((f"prevalencia {y.mean():.3f}: AUC {roc_auc_score(y, s):.3f}, "
                      f"AP {average_precision_score(y, s):.3f}", color))
    for i, item in enumerate(stats):
        body += legend(200, 345 + i * 20, [item])
    save(img("066", "roc-vs-pr.svg"), 380, "ROC frente a precision-recall", body)


# ── 067 ──────────────────────────────────────────────────────────────────────

def svg_067():
    body = [title("La forma de y define el problema (3 muestras)")]
    panels = [
        ("Multiclase", ["dígito"], [["7"], ["2"], ["9"]], "una columna, K valores"),
        ("Multilabel", ["≥ 7", "impar"], [["1", "1"], ["0", "0"], ["1", "1"]],
         "varias columnas, 0 o 1"),
        ("Multioutput", ["px 1", "px 2", "px 3"],
         [["0", "12", "16"], ["3", "0", "8"], ["16", "5", "1"]], "varias columnas, K valores"),
    ]
    for i, (name, heads, rows, caption) in enumerate(panels):
        center = 125 + i * 235
        left = center - len(heads) * 30
        body.append(text(center, 55, name, 14, BLUE, "middle", True))
        for c, head in enumerate(heads):
            body.append(text(left + c * 60 + 30, 80, head, 12, SOFT, "middle"))
            for r, row in enumerate(rows):
                body += [rect(left + c * 60, 90 + r * 34, 60, 34, "#f6f8fa", GRID),
                         text(left + c * 60 + 30, 112 + r * 34, row[c], 14, anchor="middle")]
        body.append(text(center, 218, caption, 12, SOFT, "middle"))
    save(img("067", "formas-de-y.svg"), 235, "Formas de la variable objetivo", body)

    ks = np.arange(2, 11)
    ax = Axes(60, 60, 630, 220, (2, 10), (0, 45))
    body = [title("Clasificadores binarios que hay que entrenar")]
    body += ax.frame(list(range(2, 11)), [0, 15, 30, 45], "número de clases K")
    for values, color in [(ks, BLUE), (ks * (ks - 1) / 2, ORANGE)]:
        body.append(ax.curve(ks, values, color))
        body += [dot(ax.x(k), ax.y(v), color) for k, v in zip(ks, values)]
    body += [text(ax.x(10) - 24, ax.y(45) + 6, "45", 13, ORANGE, "end"),
             text(ax.x(10) - 4, ax.y(10) - 10, "10", 13, BLUE, "end")]
    body += legend(170, 335, [("OvR: K", BLUE), ("OvO: K·(K−1)/2", ORANGE)], 200)
    save(img("067", "ovr-ovo.svg"), 350, "Cantidad de modelos OvR y OvO", body)


# ── 068 ──────────────────────────────────────────────────────────────────────

def svg_068():
    body = [title("El ciclo de análisis de errores")]
    steps = [("1. Medir", "out-of-fold"), ("2. Ubicar", "matriz y slices"),
             ("3. Mirar", "ejemplos"), ("4. Suponer", "una causa"), ("5. Intervenir", "un cambio")]
    for i, (a, b) in enumerate(steps):
        x = 15 + i * 142
        body += [rect(x, 60, 122, 56, "#ddf4ff", BLUE),
                 text(x + 61, 83, a, 14, anchor="middle", bold=True),
                 text(x + 61, 103, b, 12, SOFT, "middle")]
        if i < 4:
            body += arrow(x + 123, 88, x + 141, 88)
    body += [line(644, 116, 644, 150, SOFT, 1.5), line(644, 150, 76, 150, SOFT, 1.5)]
    body += arrow(76, 150, 76, 118)
    body.append(note(170, "Volver a medir todo: arreglar una confusión puede empeorar otra."))
    save(img("068", "ciclo.svg"), 185, "Ciclo de análisis de errores", body)

    X, y = load_digits(return_X_y=True)
    pred = cross_val_predict(LogisticRegression(C=0.1, max_iter=3000), X / 16, y, cv=5)
    cm = confusion_matrix(y, pred)
    norm = cm / cm.sum(axis=1, keepdims=True)
    np.fill_diagonal(norm, 0)
    body = [title("Errores por fila (%), sin la diagonal"),
            text(385, 52, "clase predicha", 12, SOFT, "middle"),
            text(40, 235, "clase real", 12, SOFT)]
    for j in range(10):
        body.append(text(160 + j * 50, 72, str(j), 13, anchor="middle", bold=True))
    for i in range(10):
        top = 80 + i * 32
        body.append(text(122, top + 21, str(i), 13, anchor="middle", bold=True))
        for j in range(10):
            v = norm[i, j] / norm.max()
            fill = f"#{255:02x}{int(255 - 150 * v):02x}{int(255 - 200 * v):02x}"
            body.append(rect(135 + j * 50, top, 50, 32, "#d0d7de" if i == j else fill, GRID))
            if i != j and cm[i, j]:
                body.append(text(160 + j * 50, top + 21, f"{100 * norm[i, j]:.1f}", 12,
                                 anchor="middle"))
    save(img("068", "matriz-errores.svg"), 420, "Mapa de calor de errores", body)


# ── 069 ──────────────────────────────────────────────────────────────────────

def svg_069():
    x = np.array([1.0, 2.0, 3.0])
    y = np.array([2.0, 3.0, 5.0])
    model = LinearRegression().fit(x[:, None], y)
    ax = Axes(60, 60, 630, 230, (0, 4), (0, 7))
    body = [title("Recta de mínimos cuadrados y sus residuos")]
    body += ax.frame([0, 1, 2, 3, 4], [0, 2, 4, 6], "x", "y")
    body.append(ax.curve([0, 4], model.predict([[0], [4]]), BLUE))
    for a, b, p in zip(x, y, model.predict(x[:, None])):
        body += [line(ax.x(a), ax.y(b), ax.x(a), ax.y(p), RED, 3), dot(ax.x(a), ax.y(b), INK, 5),
                 text(ax.x(a) + 10, ax.y((b + p) / 2) + (22 if b < p else -18),
                      f"{p - b:+.2f}", 12, RED)]
    body.append(text(ax.x(0) + 14, ax.y(6.2),
                     f"ŷ = {model.intercept_:.2f} + {model.coef_[0]:.2f}·x", 14, BLUE))
    body.append(note(340, "En rojo: predicción menos valor real."))
    save(img("069", "residuos.svg"), 355, "Residuos de la regresión", body)

    rng = np.random.default_rng(42)
    x = 2 * rng.random(100)
    y = 4 + 3 * x + rng.standard_normal(100)
    X = np.c_[np.ones(100), x]
    best = np.linalg.solve(X.T @ X, X.T @ y)
    theta, dist = np.zeros(2), []
    for _ in range(1000):
        dist.append(np.linalg.norm(theta - best))
        theta -= 0.1 * 2 / len(y) * X.T @ (X @ theta - y)
    ax = Axes(70, 60, 620, 220, (0, 1000), (-8, 1))
    body = [title("Gradient descent se acerca a la solución exacta"),
            text(70, 52, "distancia a la solución exacta (escala logarítmica)", 12, SOFT),
            rect(70, 60, 620, 220, "none", GRID)]
    for e in [-8, -6, -4, -2, 0]:
        body += [line(70, ax.y(e), 690, ax.y(e)),
                 text(64, ax.y(e) + 4, f"1e{e}", 11, SOFT, "end")]
    body += [text(ax.x(v), 296, str(v), 11, SOFT, "middle") for v in [0, 250, 500, 750, 1000]]
    logs = np.log10(np.maximum(dist, 1e-8))
    body += [ax.curve(range(1000), logs, BLUE), note(318, "iteración (η = 0.1). La curva se recorta en 1e-8.")]
    save(img("069", "convergencia.svg"), 335, "Convergencia de gradient descent", body)


# ── 071 ──────────────────────────────────────────────────────────────────────

def poly_data():
    rng = np.random.default_rng(42)
    x = rng.uniform(-3, 3, 100)
    y = 0.5 * x**2 + x + 2 + rng.standard_normal(100)
    return train_test_split(x[:, None], y, test_size=0.3, random_state=42)


def poly_model(degree, X, y):
    return make_pipeline(PolynomialFeatures(degree, include_bias=False), StandardScaler(),
                         LinearRegression()).fit(X, y)


def svg_071():
    X_tr, X_val, y_tr, y_val = poly_data()
    grid = np.linspace(X_tr.min(), X_tr.max(), 300)
    body = [title("Los mismos datos de entrenamiento con tres grados")]
    for i, (degree, label, color) in enumerate([
        (1, "grado 1: rígido", ORANGE), (2, "grado 2: adecuado", GREEN),
        (15, "grado 15: sigue el ruido", RED),
    ]):
        ax = Axes(35 + i * 232, 70, 205, 220, (-3.2, 3.2), (-1, 11))
        body += ax.frame([-3, 0, 3], [0, 5, 10] if i == 0 else [])
        body.append(text(ax.left + 102, 56, label, 13, color, "middle", True))
        body += [dot(ax.x(a), ax.y(b), SOFT, 2.5) for a, b in zip(X_tr[:, 0], y_tr) if -1 <= b <= 11]
        pred = np.clip(poly_model(degree, X_tr, y_tr).predict(grid[:, None]), -1, 11)
        body.append(ax.curve(grid, pred, color, 2.5))
    body.append(note(322, "Puntos: 70 filas de entrenamiento. Eje horizontal x, vertical y."))
    save(img("071", "ajustes.svg"), 340, "Ajustes polinómicos", body)

    degrees = list(range(1, 16))
    train, val = [], []
    for d in degrees:
        m = poly_model(d, X_tr, y_tr)
        train.append(root_mean_squared_error(y_tr, m.predict(X_tr)))
        val.append(root_mean_squared_error(y_val, m.predict(X_val)))
    ax = Axes(60, 60, 630, 220, (1, 15), (0.8, 1.7))
    body = [title("Error según el grado del polinomio")]
    body += ax.frame([1, 2, 3, 5, 7, 9, 11, 13, 15], [0.8, 1, 1.2, 1.4, 1.6], "grado", "RMSE")
    for values, color in [(train, BLUE), (val, ORANGE)]:
        body.append(ax.curve(degrees, values, color))
        body += [dot(ax.x(d), ax.y(v), color, 3) for d, v in zip(degrees, values)]
    body += legend(240, 335, [("entrenamiento", BLUE), ("validación", ORANGE)])
    save(img("071", "error-por-grado.svg"), 350, "RMSE por grado", body)


def main() -> None:
    for build in (svg_064, svg_065, svg_066, svg_067, svg_068, svg_069, svg_071):
        build()
        print(build.__name__, "ok")


if __name__ == "__main__":
    main()
