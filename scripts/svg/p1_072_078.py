"""SVG de apoyo de las clases 072 a 078, calculados con los mismos datos que el texto.

Uso:  python scripts/svg/p1_072_078.py
"""

from __future__ import annotations

import copy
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
    ROOT,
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
from sklearn.calibration import CalibratedClassifierCV, calibration_curve  # noqa: E402
from sklearn.datasets import (  # noqa: E402
    load_iris,
    make_classification,
    make_moons,
    make_regression,
)
from sklearn.isotonic import IsotonicRegression  # noqa: E402
from sklearn.linear_model import (  # noqa: E402
    Lasso,
    LinearRegression,
    LogisticRegression,
    Ridge,
    SGDRegressor,
)
from sklearn.model_selection import KFold, learning_curve, train_test_split  # noqa: E402
from sklearn.naive_bayes import GaussianNB  # noqa: E402
from sklearn.pipeline import make_pipeline  # noqa: E402
from sklearn.preprocessing import PolynomialFeatures, StandardScaler  # noqa: E402
from sklearn.svm import SVC, LinearSVC  # noqa: E402


def out(prefix: str, name: str) -> Path:
    return next(ROOT.glob(prefix + "-*")) / "img" / name


def title(s: str) -> str:
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def note(y: float, s: str) -> str:
    return text(W / 2, y, s, 12, SOFT, "middle")


def head(x: float, y: float, s: str, color: str = INK) -> str:
    return text(x, y, s, 13, color, "middle", True)


class Panel:
    """Área de dibujo con transformación de datos a píxeles."""

    def __init__(self, left, top, width, height, xlim, ylim):
        self.left, self.top, self.w, self.h = left, top, width, height
        self.xlim, self.ylim = xlim, ylim

    def x(self, v):
        return self.left + (v - self.xlim[0]) / (self.xlim[1] - self.xlim[0]) * self.w

    def y(self, v):
        return self.top + self.h - (v - self.ylim[0]) / (self.ylim[1] - self.ylim[0]) * self.h

    def frame(self):
        return rect(self.left, self.top, self.w, self.h, "none", GRID)

    def curve(self, xs, ys, color, width=2.0):
        """Dibuja solo los tramos que quedan dentro del panel."""
        parts, current = [], []
        for a, b in zip(xs, ys):
            inside = (self.xlim[0] <= a <= self.xlim[1]) and (self.ylim[0] <= b <= self.ylim[1])
            if inside:
                current.append((self.x(a), self.y(b)))
            else:
                parts.append(current)
                current = []
        parts.append(current)
        return "\n".join(poly(p, color, width) for p in parts if len(p) > 1)

    def ticks(self, xs=(), ys=()):
        items = [text(self.x(v), self.top + self.h + 15, f"{v:g}", 11, SOFT, "middle") for v in xs]
        items += [text(self.left - 5, self.y(v) + 4, f"{v:g}", 11, SOFT, "end") for v in ys]
        return "\n".join(items)


# ── 072 ──────────────────────────────────────────────────────────────────────

def truth(x):
    return 0.5 * x**2 + x + 2


def svg_072() -> None:
    rng = np.random.default_rng(42)
    X = rng.uniform(-3, 3, (300, 1))
    y = truth(X[:, 0]) + rng.normal(0, 1, 300)
    cv = KFold(5, shuffle=True, random_state=0)
    body = [title("Curvas de aprendizaje según el grado del polinomio")]
    for i, (deg, label) in enumerate([(1, "Grado 1: subajuste"), (2, "Grado 2: adecuado"),
                                      (10, "Grado 10: varianza")]):
        model = make_pipeline(PolynomialFeatures(deg, include_bias=False), StandardScaler(),
                              LinearRegression())
        n, tr, va = learning_curve(model, X, y, cv=cv, train_sizes=[20, 40, 80, 160, 240],
                                   scoring="neg_root_mean_squared_error", shuffle=True,
                                   random_state=0)
        tr, va = -tr.mean(axis=1), -va.mean(axis=1)
        p = Panel(40 + i * 232, 62, 200, 180, (0, 250), (0.5, 2.5))
        body += [p.frame(), p.ticks((20, 80, 160, 240), (0.5, 1, 1.5, 2, 2.5)),
                 head(p.left + 100, 52, label),
                 line(p.left, p.y(1), p.left + p.w, p.y(1), SOFT, 1.0)]
        for values, color in ((tr, BLUE), (va, ORANGE)):
            body.append(p.curve(n, values, color))
            body += [dot(p.x(a), p.y(b), color, 3) for a, b in zip(n, values) if b <= 2.5]
        if va.max() > 2.5:
            body.append(text(p.left + 100, 78, f"con 20 filas: validación {va[0]:.0f}", 11,
                             ORANGE, "middle"))
    body += [note(276, "Horizontal: filas de entrenamiento. Vertical: RMSE."),
             text(190, 298, "Azul: entrenamiento", 12, BLUE, "middle"),
             text(360, 298, "Naranja: validación", 12, ORANGE, "middle"),
             text(540, 298, "Línea gris: ruido (1)", 12, SOFT, "middle")]
    save(out("072", "curvas-aprendizaje.svg"), 312, "Curvas de aprendizaje", body)

    grid = np.linspace(-2.5, 2.5, 50)
    body = [title("Sesgo y varianza: un modelo por cada muestra de 40 puntos")]
    for i, deg in enumerate((1, 2, 8)):
        gen = np.random.default_rng(0)
        preds = []
        for _ in range(300):
            x = gen.uniform(-3, 3, 40)
            y_m = truth(x) + gen.normal(0, 1, 40)
            preds.append(np.polynomial.Polynomial.fit(x, y_m, deg, domain=[-3, 3])(grid))
        preds = np.array(preds)
        p = Panel(30 + i * 232, 62, 205, 200, (-2.5, 2.5), (-1, 9))
        body += [p.frame(), head(p.left + 102, 52, f"Grado {deg}")]
        body += [p.curve(grid, row, "#9ec5f4", 0.8) for row in preds[:30]]
        body += [p.curve(grid, preds.mean(axis=0), BLUE, 2.5), p.curve(grid, truth(grid), ORANGE, 2),
                 text(p.left + 102, 280, f"sesgo² {np.mean((preds.mean(0) - truth(grid)) ** 2):.3f}"
                      f" · varianza {preds.var(axis=0).mean():.3f}", 12, SOFT, "middle")]
    body.append(note(305, "Celeste: 30 de los 300 modelos. Azul: promedio. Naranja: función verdadera."))
    save(out("072", "bias-varianza.svg"), 318, "Sesgo y varianza", body)


# ── 073 ──────────────────────────────────────────────────────────────────────

def svg_073() -> None:
    best = np.array([2.0, 0.6])
    H = np.array([[1.0, 0.3], [0.3, 1.0]])
    radius = 1.0
    angles = np.linspace(0, 2 * np.pi, 4001)
    circle = radius * np.c_[np.cos(angles), np.sin(angles)]
    diamond = circle / np.abs(circle).sum(axis=1)[:, None] * radius
    body = [title("Primer contacto entre las curvas de error y la región permitida")]
    for i, (label, region) in enumerate([("Ridge (L2): círculo", circle),
                                         ("Lasso (L1): rombo", diamond)]):
        p = Panel(55 + i * 340, 62, 270, 216, (-1.5, 3.5), (-1.5, 2.5))
        diff = region - best
        loss = np.einsum("ij,jk,ik->i", diff, H, diff)
        touch = region[np.argmin(loss)]
        values, vectors = np.linalg.eigh(H)
        unit = np.c_[np.cos(angles), np.sin(angles)]
        body += [p.frame(), head(p.left + 135, 52, label),
                 line(p.x(-1.5), p.y(0), p.x(3.5), p.y(0), SOFT),
                 line(p.x(0), p.y(-1.5), p.x(0), p.y(2.5), SOFT),
                 p.curve(region[:, 0], region[:, 1], GREEN, 2.5)]
        for level in (loss.min() * 0.35, loss.min()):
            ellipse = best + (unit * np.sqrt(level / values)) @ vectors.T
            body.append(p.curve(ellipse[:, 0], ellipse[:, 1], ORANGE, 1.5))
        body += [dot(p.x(best[0]), p.y(best[1]), ORANGE, 5), dot(p.x(touch[0]), p.y(touch[1]), INK, 5),
                 text(p.left + 135, 296, f"contacto: θ₁ = {touch[0]:.2f}, θ₂ = {abs(touch[1]):.2f}",
                      12, SOFT, "middle")]
    body.append(note(320, "Punto naranja: mínimo sin penalizar. Punto negro: solución con penalización."))
    save(out("073", "geometria.svg"), 334, "Geometría de Ridge y Lasso", body)

    X, y, true_coef = make_regression(n_samples=200, n_features=50, n_informative=10, noise=10,
                                      coef=True, random_state=42)
    X_tr, _, y_tr, _ = train_test_split(X, y, test_size=0.2, random_state=42)
    Z = StandardScaler().fit_transform(X_tr)
    body = [title("Caminos de regularización (50 columnas, 10 informativas)")]
    for i, (label, cls, exps) in enumerate([("Ridge", Ridge, (-1, 4)), ("Lasso", Lasso, (-2, 2))]):
        logs = np.linspace(*exps, 60)
        coefs = np.array([cls(alpha=10**a).fit(Z, y_tr).coef_ for a in logs])
        lo, hi = coefs.min() * 1.1 - 2, coefs.max() * 1.1
        p = Panel(45 + i * 345, 62, 295, 200, exps, (lo, hi))
        body += [p.frame(), head(p.left + 147, 52, label), line(p.left, p.y(0), p.left + p.w, p.y(0), SOFT),
                 p.ticks(range(exps[0], exps[1] + 1), (0, 25, 50, 75))]
        for j in np.argsort(true_coef != 0):
            color, width = (BLUE, 1.5) if true_coef[j] != 0 else (ORANGE, 0.8)
            body.append(p.curve(logs, coefs[:, j], color, width))
    body += [note(296, "Horizontal: log10 de alpha (cada modelo usa su propia escala). Vertical: coeficiente."),
             note(316, "Azul: columnas informativas. Naranja: columnas de ruido.")]
    save(out("073", "caminos.svg"), 330, "Caminos de coeficientes", body)


# ── 074 ──────────────────────────────────────────────────────────────────────

def svg_074() -> None:
    values = [10.0, 7.0, 5.0, 5.2, 4.8, 5.0, 5.3]
    counts = [0, 0, 0, 1, 0, 1, 2]
    p = Panel(60, 55, 620, 190, (0.5, 7.5), (4, 11))
    body = [title("Paciencia 2: dónde se corta y qué modelo se entrega"), p.frame(),
            p.ticks(range(1, 8), (4, 6, 8, 10)), p.curve(range(1, 8), values, BLUE)]
    for epoch, (v, c) in enumerate(zip(values, counts), 1):
        color = GREEN if epoch == 5 else RED if epoch == 7 else BLUE
        body += [dot(p.x(epoch), p.y(v), color, 6 if epoch in (5, 7) else 4),
                 text(p.x(epoch), p.y(v) - 12, f"{v:g}", 12, color, "middle"),
                 text(p.x(epoch), 278, f"contador {c}", 12, SOFT, "middle")]
    body += [text(p.x(5), p.y(4.8) + 22, "se entrega", 12, GREEN, "middle", True),
             text(p.x(7), p.y(5.3) - 30, "se corta", 12, RED, "middle", True),
             note(300, "Horizontal: época. Vertical: error de validación.")]
    save(out("074", "paciencia.svg"), 314, "Regla de paciencia", body)

    rng = np.random.default_rng(3)
    x_tr = rng.uniform(-3, 3, 30)
    y_tr = truth(x_tr) + rng.normal(0, 1, 30)
    x_val = rng.uniform(-3, 3, 200)
    y_val = truth(x_val) + rng.normal(0, 1, 200)
    prep = make_pipeline(PolynomialFeatures(15, include_bias=False), StandardScaler())
    A = prep.fit_transform(x_tr[:, None] / 3)
    V = prep.transform(x_val[:, None] / 3)
    model = SGDRegressor(penalty=None, learning_rate="constant", eta0=0.02, random_state=0)
    train, val, best = [], [], None
    for _ in range(5000):
        model.partial_fit(A, y_tr)
        train.append(np.sqrt(np.mean((model.predict(A) - y_tr) ** 2)))
        val.append(np.sqrt(np.mean((model.predict(V) - y_val) ** 2)))
        if best is None or val[-1] < min(val[:-1]):
            best = copy.deepcopy(model)
    i = int(np.argmin(val))
    epochs = np.arange(1, 5001)
    logs = np.log10(epochs)
    p = Panel(60, 55, 620, 210, (1, np.log10(5000)), (0.8, 1.6))
    body = [title("Entrenamiento y validación por época"), p.frame(),
            p.ticks(ys=(0.8, 1.0, 1.2, 1.4, 1.6)), p.curve(logs, train, BLUE), p.curve(logs, val, ORANGE),
            line(p.x(logs[i]), p.top, p.x(logs[i]), p.top + p.h, GREEN, 1.5),
            text(p.x(logs[i]) + 6, p.top + 18, f"mejor época: {i + 1} (validación {val[i]:.3f})", 12, GREEN)]
    body += [text(p.x(np.log10(v)), 281, str(v), 11, SOFT, "middle") for v in (10, 100, 1000, 5000)]
    body += [note(302, "Horizontal: época (escala logarítmica, desde la 10). Vertical: RMSE."),
             text(250, 324, "Azul: entrenamiento", 12, BLUE, "middle"),
             text(470, 324, "Naranja: validación", 12, ORANGE, "middle")]
    save(out("074", "curva-epocas.svg"), 338, "Curvas por época", body)


# ── 075 ──────────────────────────────────────────────────────────────────────

def svg_075() -> None:
    body = [title("De score a probabilidad y de probabilidad a pérdida")]
    p = Panel(45, 62, 290, 200, (0, 4), (0, 1))
    x = np.linspace(0, 4, 200)
    body += [p.frame(), head(p.left + 145, 52, "p = sigmoide(2x − 4)"),
             p.ticks((0, 1, 2, 3, 4), (0, 0.5, 1)), p.curve(x, 1 / (1 + np.exp(-(2 * x - 4))), BLUE),
             line(p.x(2), p.top, p.x(2), p.top + p.h, SOFT)]
    for v in (1, 2, 3):
        prob = 1 / (1 + np.exp(-(2 * v - 4)))
        body += [dot(p.x(v), p.y(prob), ORANGE, 5),
                 text(p.x(v) - 8, p.y(prob) - 8, f"{prob:.3f}", 12, ORANGE, "end")]
    q = Panel(390, 62, 300, 200, (0, 1), (0, 5))
    probs = np.linspace(0.005, 0.995, 300)
    body += [q.frame(), head(q.left + 150, 52, "Pérdida según la respuesta real"),
             q.ticks((0, 0.5, 1), (0, 1, 2, 3, 4, 5)), q.curve(probs, -np.log(probs), GREEN),
             q.curve(probs, -np.log(1 - probs), RED),
             text(q.x(0.17), q.y(3.2), "si y = 1", 12, GREEN),
             text(q.x(0.83), q.y(3.2), "si y = 0", 12, RED, "end"),
             text(190, 296, "Horizontal: x", 12, SOFT, "middle"),
             text(540, 296, "Horizontal: probabilidad p", 12, SOFT, "middle")]
    save(out("075", "sigmoide-perdida.svg"), 310, "Sigmoide y log-loss", body)

    scores = np.array([2.0, 1.0, 0.0])
    exps = np.exp(scores)
    probs = exps / exps.sum()
    body = [title("Softmax: exponenciar, sumar y dividir")]
    for i, (z, e, pr, color) in enumerate(zip(scores, exps, probs, (BLUE, ORANGE, GREEN))):
        y = 55 + i * 62
        body += box(30, y, 130, 52, f"clase {i + 1}", f"score {z:g}")
        body += arrow(165, y + 26, 215, y + 26)
        body += box(220, y, 130, 52, f"{e:.3f}", "exponencial")
        body += arrow(355, y + 26, 405, y + 26)
        body += [rect(410, y + 12, pr * 300, 28, color),
                 text(410 + pr * 300 + 8, y + 31, f"{pr:.3f}", 13, color, bold=True)]
    body.append(note(264, f"Suma de exponenciales: {exps.sum():.3f}. Las tres probabilidades suman 1."))
    save(out("075", "softmax.svg"), 278, "Cálculo de softmax", body)


# ── 076 ──────────────────────────────────────────────────────────────────────

def svg_076() -> None:
    X, y = make_classification(n_samples=20_000, n_features=20, n_informative=2, n_redundant=10,
                               random_state=42)
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, train_size=4000, random_state=42)
    models = [("Crudo", GaussianNB(), RED),
              ("Platt", CalibratedClassifierCV(GaussianNB(), method="sigmoid", cv=5), ORANGE),
              ("Isotónica", CalibratedClassifierCV(GaussianNB(), method="isotonic", cv=5), GREEN)]
    body = [title("Diagramas de confiabilidad de Naive Bayes (10 bins)")]
    for i, (label, model, color) in enumerate(models):
        prob = model.fit(X_tr, y_tr).predict_proba(X_te)[:, 1]
        frac, mean = calibration_curve(y_te, prob, n_bins=10)
        p = Panel(40 + i * 232, 62, 195, 195, (0, 1), (0, 1))
        body += [p.frame(), head(p.left + 97, 52, label, color), p.ticks((0, 0.5, 1), (0, 0.5, 1)),
                 line(p.x(0), p.y(0), p.x(1), p.y(1), SOFT), p.curve(mean, frac, color)]
        body += [dot(p.x(a), p.y(b), color, 3.5) for a, b in zip(mean, frac)]
    body.append(note(292, "Horizontal: probabilidad predicha. Vertical: fracción de positivos. Diagonal: ideal."))
    save(out("076", "confiabilidad.svg"), 306, "Diagramas de confiabilidad", body)

    X_fit, X_cal, y_fit, y_cal = train_test_split(X_tr, y_tr, test_size=0.5, random_state=0)
    base = GaussianNB().fit(X_fit, y_fit)
    raw = base.predict_proba(X_cal)[:, 1]
    platt = LogisticRegression(C=1e6).fit(raw[:, None], y_cal)
    iso = IsotonicRegression(out_of_bounds="clip").fit(raw, y_cal)
    grid = np.linspace(0, 1, 400)
    p = Panel(190, 55, 340, 260, (0, 1), (0, 1))
    body = [title("Qué hace cada calibrador con la probabilidad cruda"), p.frame(),
            p.ticks((0, 0.25, 0.5, 0.75, 1), (0, 0.25, 0.5, 0.75, 1)),
            line(p.x(0), p.y(0), p.x(1), p.y(1), SOFT),
            p.curve(grid, platt.predict_proba(grid[:, None])[:, 1], ORANGE),
            p.curve(grid, iso.predict(grid), GREEN),
            text(550, 130, "Naranja: Platt", 12, ORANGE), text(550, 152, "Verde: isotónica", 12, GREEN),
            text(550, 174, "Gris: sin cambios", 12, SOFT),
            note(350, "Horizontal: probabilidad cruda. Vertical: probabilidad corregida.")]
    save(out("076", "mapas.svg"), 364, "Funciones de calibración", body)


# ── 077 ──────────────────────────────────────────────────────────────────────

def svg_077() -> None:
    m = np.linspace(-2, 3, 300)
    p = Panel(70, 55, 600, 220, (-2, 3), (0, 3))
    body = [title("Hinge loss frente a la pérdida logística"), p.frame(),
            p.ticks((-2, -1, 0, 1, 2, 3), (0, 1, 2, 3)),
            line(p.x(0), p.top, p.x(0), p.top + p.h, GRID), line(p.x(1), p.top, p.x(1), p.top + p.h, SOFT),
            p.curve(m, np.maximum(0, 1 - m), BLUE, 3), p.curve(m, np.log1p(np.exp(-m)), ORANGE),
            text(p.x(-1), 76, "mal clasificado", 12, RED, "middle"),
            text(p.x(0.5), 76, "en el margen", 12, SOFT, "middle"),
            text(p.x(2), 76, "correcto y fuera: hinge 0", 12, GREEN, "middle"),
            note(306, "Horizontal: t · f(x). Vertical: pérdida."),
            text(260, 328, "Azul: hinge", 12, BLUE, "middle"),
            text(480, 328, "Naranja: logística (logaritmo natural)", 12, ORANGE, "middle")]
    save(out("077", "hinge.svg"), 342, "Hinge loss", body)

    iris = load_iris()
    X, y = iris.data[:, 2:], (iris.target == 2).astype(int)
    X_tr, _, y_tr, _ = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    scaler = StandardScaler().fit(X_tr)
    Z = scaler.transform(X_tr)
    body = [title("El margen según C (Iris, datos de entrenamiento escalados)")]
    for i, C in enumerate((0.01, 1, 100)):
        model = LinearSVC(C=C, loss="hinge", max_iter=100_000, random_state=42).fit(Z, y_tr)
        w, b = model.coef_[0], model.intercept_[0]
        p = Panel(25 + i * 235, 62, 215, 215, (-2, 2), (-2, 2))
        body += [p.frame(), head(p.left + 107, 52, f"C = {C:g}")]
        xs = np.linspace(-2, 2, 800)
        for level, color, width in ((0, INK, 2.0), (-1, SOFT, 1.0), (1, SOFT, 1.0)):
            body.append(p.curve(xs, (level - b - w[0] * xs) / w[1], color, width))
        body += [dot(p.x(a), p.y(c), GREEN if t else BLUE, 2.5) for (a, c), t in zip(Z, y_tr)]
        body.append(text(p.left + 107, 296, f"ancho {2 / np.linalg.norm(w):.2f}", 12, SOFT, "middle"))
    body.append(note(320, "Verde: virginica. Azul: resto. Negro: frontera. Gris: bordes del margen."))
    save(out("077", "margen-c.svg"), 334, "Margen según C", body)


# ── 078 ──────────────────────────────────────────────────────────────────────

def svg_078() -> None:
    xs = [-2, -1, 0, 1, 2]
    left = Panel(30, 60, 300, 200, (-2.5, 2.5), (-1, 5))
    right = Panel(390, 60, 300, 200, (-2.5, 2.5), (-1, 5))
    body = [title("Agregar la columna x² vuelve separables los datos"), left.frame(), right.frame(),
            head(180, 50, "Solo x"), head(540, 50, "x y x²"),
            line(left.x(-2.5), left.y(0), left.x(2.5), left.y(0), SOFT),
            line(right.x(-2.5), right.y(2.5), right.x(2.5), right.y(2.5), GREEN, 2),
            text(right.x(0), right.y(2.5) - 8, "frontera: x² = 2.5", 12, GREEN, "middle")]
    grid = np.linspace(-2.2, 2.2, 100)
    body.append(right.curve(grid, grid**2, GRID, 1.5))
    for v in xs:
        color = RED if abs(v) == 2 else BLUE
        body += [dot(left.x(v), left.y(0), color, 6), dot(right.x(v), right.y(v * v), color, 6),
                 text(left.x(v), left.y(0) + 22, str(v), 12, SOFT, "middle")]
    body.append(note(284, "Rojo: una clase. Azul: la otra. A la derecha, el eje vertical es x²."))
    save(out("078", "elevar.svg"), 298, "Elevar a una dimensión más", body)

    X, y = make_moons(n_samples=1000, noise=0.2, random_state=42)
    X_tr, _, y_tr, _ = train_test_split(X, y, test_size=0.2, random_state=42)
    Z = StandardScaler().fit_transform(X_tr)
    body = [title("SVM RBF con C = 1: el efecto de gamma")]
    nx = ny = 70
    gx, gy = np.linspace(-2.5, 2.5, nx), np.linspace(-2.5, 2.5, ny)
    mesh = np.array([(a, b) for b in gy for a in gx])
    for i, gamma in enumerate((0.01, 1, 100)):
        model = SVC(gamma=gamma, C=1).fit(Z, y_tr)
        zone = model.predict(mesh).reshape(ny, nx)
        p = Panel(25 + i * 235, 62, 215, 215, (-2.5, 2.5), (-2.5, 2.5))
        body.append(head(p.left + 107, 52, f"gamma = {gamma:g}"))
        cell_w, cell_h = p.w / nx, p.h / ny
        for row in range(ny):
            start = 0
            for col in range(1, nx + 1):
                if col == nx or zone[row, col] != zone[row, start]:
                    fill = "#c7e9dd" if zone[row, start] else "#d6e8fb"
                    body.append(rect(p.left + start * cell_w, p.top + p.h - (row + 1) * cell_h,
                                     (col - start) * cell_w, cell_h + 0.4, fill))
                    start = col
        body.append(p.frame())
        body += [dot(p.x(a), p.y(b), GREEN if t else BLUE, 1.6)
                 for (a, b), t in zip(Z[:300], y_tr[:300])
                 if abs(a) < 2.45 and abs(b) < 2.45]
    body.append(note(302, "Fondo: clase predicha. Puntos: 300 ejemplos de entrenamiento escalados."))
    save(out("078", "gamma.svg"), 316, "Efecto de gamma", body)


if __name__ == "__main__":
    for build in (svg_072, svg_073, svg_074, svg_075, svg_076, svg_077, svg_078):
        build()
    print("SVG generados")
