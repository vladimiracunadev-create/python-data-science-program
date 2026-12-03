"""SVG de las clases 086 a 092 (Parte 1), calculados con los mismos datos del texto.

Uso:  python scripts/svg/p1_086_092.py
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


def out(number: str, name: str) -> Path:
    return next(ROOT.glob(f"{number}-*")) / "img" / name


def title(s: str) -> list[str]:
    return [text(W / 2, 26, s, 16, anchor="middle", bold=True)]


def note(y: float, s: str) -> str:
    return text(W / 2, y, s, 12, SOFT, "middle")


def bars(left, base, width, height, top, groups, series, colors, fmt="{:.3f}") -> list[str]:
    """Barras agrupadas: ``series[s][g]`` es el valor de la serie s en el grupo g."""
    body = [line(left, base, left + width, base, SOFT)]
    slot = width / len(groups)
    bw = min(46.0, slot * 0.8 / len(series))
    for g, label in enumerate(groups):
        start = left + g * slot + (slot - bw * len(series)) / 2
        for s, values in enumerate(series):
            h = max(values[g], 0) / top * height
            x = start + s * bw
            body += [rect(x, base - h, bw - 3, h, colors[s]),
                     text(x + (bw - 3) / 2, base - h - 5, fmt.format(values[g]), 11, anchor="middle")]
        body.append(text(left + g * slot + slot / 2, base + 18, label, 12, anchor="middle"))
    return body


def legend(y, items) -> list[str]:
    body, step = [], W / len(items)
    for i, (label, color) in enumerate(items):
        x = i * step + step / 2 - len(label) * 3.2
        body += [rect(x - 18, y - 10, 11, 11, color), text(x, y, label, 12)]
    return body


# ── 086 ──────────────────────────────────────────────────────────────────────

def importances() -> None:
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.inspection import permutation_importance
    from sklearn.model_selection import train_test_split

    rng = np.random.default_rng(42)
    x1 = rng.normal(size=1000)
    x2 = rng.integers(0, 2, 1000)
    noise = rng.normal(size=1000)
    y = (x1 + 1.5 * x2 + rng.normal(size=1000) > 0.75).astype(int)

    def run(X):
        X_tr, X_te, y_tr, y_te = train_test_split(X, y, random_state=42)
        m = RandomForestClassifier(n_estimators=200, random_state=42).fit(X_tr, y_tr)
        perm = permutation_importance(m, X_te, y_te, n_repeats=20, random_state=42)
        return m, perm.importances_mean, X_te, y_te

    model, perm, _, _ = run(np.c_[x1, x2, noise])
    names = ["x1 (útil)", "x2 (útil)", "ruido"]
    body = title("Dos medidas de importancia, el mismo bosque")
    for left, label, values, color, top in [
        (30, "MDI (proporción, suma 1)", model.feature_importances_, ORANGE, 0.65),
        (390, "Permutación en test (caída)", perm, BLUE, 0.22),
    ]:
        body.append(text(left + 150, 55, label, 13, color, "middle", True))
        body += bars(left, 240, 300, 150, top, names, [values], [color])
    body.append(note(285, "Cada panel tiene su propia escala. MDI premia al ruido continuo; "
                     "la permutación no."))
    save(out("086", "mdi-vs-permutacion.svg"), 300, "MDI frente a permutación", body)

    model2, perm2, X_te, y_te = run(np.c_[x1, x2, noise, x1])
    broken = X_te.copy()
    order = np.random.default_rng(0).permutation(len(X_te))
    broken[:, [0, 3]] = X_te[order][:, [0, 3]]
    group = model2.score(X_te, y_te) - model2.score(broken, y_te)
    body = title("Una columna repetida reparte la importancia")
    body += bars(60, 215, 600, 140, 0.22,
                 ["x1 sin copia", "x1 con copia", "la copia", "x1 + copia juntas"],
                 [[perm[0], perm2[0], perm2[3], group]], [BLUE])
    body.append(note(262, "Caída de accuracy en test al permutar. La última barra desordena "
                     "las dos columnas a la vez."))
    save(out("086", "correlacionadas.svg"), 278, "Permutación con columnas correlacionadas", body)


# ── 087 ──────────────────────────────────────────────────────────────────────

def waterfall() -> None:
    body = title("De la predicción base a la predicción final")

    def sx(v):
        return 160 + (v - 80) / 100 * 500

    steps = [("Base", 80, 100, SOFT, "100"), ("Superficie", 100, 140, GREEN, "+40"),
             ("Barrio", 140, 160, BLUE, "+20"), ("Predicción", 80, 160, ORANGE, "160")]
    for i, (name, a, b, color, label) in enumerate(steps):
        y = 55 + i * 45
        body += [text(145, y + 20, name, 13, anchor="end"),
                 rect(sx(a), y, sx(b) - sx(a), 30, color),
                 text(sx(b) + 8, y + 20, label, 13, color, bold=True)]
    for v in range(80, 181, 20):
        body += [line(sx(v), 232, sx(v), 238, SOFT), text(sx(v), 253, str(v), 11, SOFT, "middle")]
    body += [line(160, 232, 660, 232, SOFT),
             note(278, "El eje comienza en 80. Base 100 + superficie 40 + barrio 20 = 160.")]
    save(out("087", "cascada.svg"), 292, "Cascada de valores de Shapley", body)


def swarm() -> None:
    import xgboost as xgb
    from sklearn.datasets import load_diabetes
    from sklearn.model_selection import train_test_split

    d = load_diabetes()
    X_tr, X_te, y_tr, _ = train_test_split(d.data, d.target, random_state=42)
    model = xgb.XGBRegressor(n_estimators=100, max_depth=3, learning_rate=0.05,
                             random_state=42, n_jobs=1).fit(X_tr, y_tr)
    phi = model.get_booster().predict(xgb.DMatrix(X_te), pred_contribs=True)[:, :-1]
    order = np.argsort(np.abs(phi).mean(axis=0))[::-1][:4]
    limit = float(np.ceil(np.abs(phi[:, order]).max() / 10) * 10)

    def sx(v):
        return 380 + v / limit * 290

    body = title("Valores SHAP en las filas de test (diabetes)")
    body.append(line(sx(0), 45, sx(0), 282, SOFT))
    rng = np.random.default_rng(0)
    for i, j in enumerate(order):
        y = 70 + i * 60
        median = np.median(X_te[:, j])
        body.append(text(70, y + 4, d.feature_names[j], 13, anchor="end", bold=True))
        for value, x in zip(phi[:, j], X_te[:, j]):
            body.append(dot(sx(value), y + rng.uniform(-17, 17), ORANGE if x > median else BLUE, 2.5))
    for v in np.linspace(-limit, limit, 5):
        body.append(text(sx(v), 298, f"{v:.0f}", 11, SOFT, "middle"))
    body.append(note(318, "Valor SHAP (cuánto mueve la predicción). A la derecha de 0, la sube."))
    body += legend(342, [("valor de la columna sobre la mediana", ORANGE),
                         ("en la mediana o por debajo", BLUE)])
    save(out("087", "enjambre.svg"), 356, "Distribución de valores SHAP", body)


# ── 088 ──────────────────────────────────────────────────────────────────────

def ada_weights() -> None:
    before = np.full(5, 0.2)
    alpha = 0.5 * np.log(0.8 / 0.2)
    after = before * np.exp(np.where(np.arange(5) == 2, alpha, -alpha))
    after /= after.sum()
    body = title("Pesos de las filas en una ronda de AdaBoost")
    body += bars(60, 220, 600, 140, 0.55,
                 ["fila 1", "fila 2", "fila 3 (fallada)", "fila 4", "fila 5"],
                 [before, after], [GRID, ORANGE])
    body += legend(265, [("antes", GRID), ("después de normalizar", ORANGE)])
    save(out("088", "pesos-adaboost.svg"), 282, "Reponderación en AdaBoost", body)


def stages() -> None:
    from sklearn.ensemble import GradientBoostingRegressor

    X = np.array([[1.0], [2.0], [3.0], [4.0]])
    y = np.array([2.0, 4.0, 9.0, 13.0])
    grid = np.linspace(0.5, 4.5, 400)[:, None]
    body = title("Gradient boosting con stumps (learning_rate = 0.5)")
    for i, n in enumerate((1, 3, 30)):
        left = 20 + i * 235
        m = GradientBoostingRegressor(n_estimators=n, learning_rate=0.5, max_depth=1,
                                      random_state=0).fit(X, y)

        def sx(v, left=left):
            return left + (v - 0.5) / 4 * 210

        def sy(v):
            return 250 - v / 15 * 180

        body += [rect(left, 65, 210, 190, "none", GRID),
                 poly([(sx(a), sy(b)) for a, b in zip(grid[:, 0], m.predict(grid))], BLUE, 2),
                 text(left + 105, 55, f"{n} árbol" + ("es" if n > 1 else ""), 13,
                      anchor="middle", bold=True),
                 text(left + 105, 274, f"MSE train = {np.mean((m.predict(X) - y) ** 2):.3f}", 12,
                      SOFT, "middle")]
        body += [dot(sx(a), sy(b), ORANGE, 5) for a, b in zip(X[:, 0], y)]
    body.append(note(298, "Naranja: datos. Azul: predicción. Horizontal x, vertical y."))
    save(out("088", "etapas.svg"), 312, "Etapas de gradient boosting", body)


def early_stopping() -> None:
    from sklearn.datasets import make_moons
    from sklearn.ensemble import GradientBoostingClassifier
    from sklearn.metrics import log_loss
    from sklearn.model_selection import train_test_split

    X, y = make_moons(600, noise=0.3, random_state=42)
    X_rest, _, y_rest, _ = train_test_split(X, y, test_size=1 / 3, random_state=42)
    X_tr, X_val, y_tr, y_val = train_test_split(X_rest, y_rest, test_size=0.25, random_state=42)
    curves = []
    for lr in (1.0, 0.1):
        m = GradientBoostingClassifier(n_estimators=500, learning_rate=lr,
                                       random_state=42).fit(X_tr, y_tr)
        curves.append(np.array([log_loss(y_val, p) for p in m.staged_predict_proba(X_val)]))
    top = float(np.ceil(max(c.max() for c in curves) * 5) / 5)

    def sx(n):
        return 60 + n / 500 * 630

    def sy(v):
        return 250 - v / top * 200

    body = title("Pérdida de validación según la cantidad de árboles")
    body += [line(60, 250, 690, 250, SOFT), line(60, 45, 60, 250, SOFT)]
    for v in np.linspace(0, top, 5):
        body.append(text(52, sy(v) + 4, f"{v:.1f}", 11, SOFT, "end"))
    for n in range(0, 501, 100):
        body.append(text(sx(n), 267, str(n), 11, SOFT, "middle"))
    for curve, color in zip(curves, (RED, GREEN)):
        i = int(np.argmin(curve))
        body.append(poly([(sx(k + 1), sy(v)) for k, v in enumerate(curve)], color, 1.8))
        body.append(dot(sx(i + 1), sy(curve[i]), color, 5))
    body.append(note(287, "Horizontal: árboles. Vertical: log loss. El punto marca el mínimo."))
    body += legend(310, [(f"lr = 1.0 (mínimo en {np.argmin(curves[0]) + 1})", RED),
                         (f"lr = 0.1 (mínimo en {np.argmin(curves[1]) + 1})", GREEN)])
    save(out("088", "early-stopping.svg"), 325, "Early stopping", body)


# ── 089 ──────────────────────────────────────────────────────────────────────

def leaf_value() -> None:
    lambdas = (0, 1, 10)
    few = [15 / (3 + lam) for lam in lambdas]
    many = [150 / (30 + lam) for lam in lambdas]
    body = title("Valor de una hoja con residuo promedio 5")
    body += bars(80, 220, 560, 140, 5.2, [f"λ = {lam}" for lam in lambdas], [few, many],
                 [ORANGE, BLUE], "{:.2f}")
    body += legend(265, [("3 filas en la hoja", ORANGE), ("30 filas en la hoja", BLUE)])
    save(out("089", "regularizacion-hoja.svg"), 282, "Efecto de lambda en una hoja", body)


def growth() -> None:
    body = title("Tres maneras de hacer crecer un árbol")

    def edge(a, b):
        return line(a[0], a[1], b[0], b[1], SOFT, 1.5)

    def node(p, label="", color=BLUE):
        parts = [dot(p[0], p[1], color, 11)]
        if label:
            parts.append(text(p[0], p[1] + 4, label, 11, "#ffffff", "middle", True))
        return parts

    for i, (name, sub) in enumerate([("Level-wise", "completa cada piso"),
                                     ("Leaf-wise", "sigue la hoja más útil"),
                                     ("Simétrico", "una pregunta por piso")]):
        c = 125 + i * 235
        root, lft, rgt = (c, 90), (c - 52, 150), (c + 52, 150)
        edges = [(root, lft), (root, rgt)]
        if i == 1:
            a, b = (c + 20, 210), (c + 84, 210)
            d, e = (c - 8, 270), (c + 48, 270)
            edges += [(rgt, a), (rgt, b), (a, d), (a, e)]
            nodes = [(root, ""), (lft, ""), (rgt, ""), (a, ""), (b, ""), (d, ""), (e, "")]
        else:
            leaves = [(c + dx, 210) for dx in (-78, -26, 26, 78)]
            edges += [(lft, leaves[0]), (lft, leaves[1]), (rgt, leaves[2]), (rgt, leaves[3])]
            if i == 2:
                nodes = [(root, "A"), (lft, "B"), (rgt, "B")] + [(p, "") for p in leaves]
            else:
                nodes = [(root, ""), (lft, ""), (rgt, "")] + [(p, "") for p in leaves]
        body += [edge(a_, b_) for a_, b_ in edges]
        for p, label in nodes:
            body += node(p, label)
        body += [text(c, 55, name, 14, anchor="middle", bold=True),
                 text(c, 305, sub, 12, SOFT, "middle")]
    body.append(note(330, "En el simétrico, A y B son preguntas: todo el piso usa la misma (B)."))
    save(out("089", "crecimiento.svg"), 345, "Estrategias de crecimiento", body)


# ── 090 ──────────────────────────────────────────────────────────────────────

def oof() -> None:
    body = title("Predicciones out-of-fold con 5 folds")
    for f in range(5):
        body.append(text(175 + f * 84, 55, f"parte {f + 1}", 12, SOFT, "middle"))
    for r in range(5):
        y = 66 + r * 38
        body.append(text(120, y + 20, f"vuelta {r + 1}", 13, anchor="end"))
        for f in range(5):
            held = f == r
            body += [rect(135 + f * 84, y, 80, 30, "#ffe3c2" if held else "#cfe8ff", SOFT),
                     text(175 + f * 84, y + 20, "predice" if held else "entrena", 12, anchor="middle")]
    body += arrow(345, 258, 345, 285)
    body += box(185, 288, 320, 55, "Una predicción OOF por fila", "entrada del meta-modelo")
    body.append(note(366, "Esto se hace para cada modelo base. Ninguna fila se predice con un "
                     "modelo que la haya visto."))
    save(out("090", "oof.svg"), 382, "Esquema out-of-fold", body)


def leak() -> None:
    from sklearn.datasets import make_classification
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import cross_val_predict, train_test_split
    from sklearn.tree import DecisionTreeClassifier

    X, y = make_classification(3000, 20, n_informative=10, random_state=42)
    X_tr, _, y_tr, _ = train_test_split(X, y, random_state=42)
    bases = [DecisionTreeClassifier(random_state=42), LogisticRegression()]
    inside = np.column_stack([m.fit(X_tr, y_tr).predict_proba(X_tr)[:, 1] for m in bases])
    honest = np.column_stack([
        cross_val_predict(m, X_tr, y_tr, cv=5, method="predict_proba")[:, 1] for m in bases])
    coefs = [LogisticRegression().fit(Z, y_tr).coef_[0] for Z in (inside, honest)]
    body = title("A quién le cree el meta-modelo")
    body += bars(100, 220, 520, 140, 10, ["in-sample (con fuga)", "out-of-fold"],
                 [[c[0] for c in coefs], [c[1] for c in coefs]], [RED, GREEN], "{:.2f}")
    body += legend(265, [("coeficiente del árbol", RED), ("coeficiente de la logística", GREEN)])
    save(out("090", "fuga.svg"), 282, "Coeficientes con y sin fuga", body)


# ── 091 ──────────────────────────────────────────────────────────────────────

def distances() -> None:
    from scipy.spatial.distance import pdist

    body = title("Distancias entre pares, divididas por su media")
    for i, d in enumerate((2, 10, 100, 1000)):
        D = pdist(np.random.default_rng(42).random((1000, d)))
        freq, _ = np.histogram(D / D.mean(), bins=60, range=(0, 2.4))
        freq = freq / len(D)
        left, base = 20 + (i % 2) * 350, 165 + (i // 2) * 150
        body += [line(left, base, left + 330, base, SOFT),
                 text(left + 165, base - 105, f"d = {d}", 13, anchor="middle", bold=True)]
        for k, v in enumerate(freq):
            h = v / freq.max() * 90
            body.append(rect(left + k * 5.5, base - h, 4.8, h, BLUE))
        for v in (0, 1, 2):
            body.append(text(left + v / 2.4 * 330, base + 16, str(v), 11, SOFT, "middle"))
    body.append(note(355, "1 = distancia media. Al crecer d, todo se concentra cerca de 1. "
                     "Cada panel usa su propia altura."))
    save(out("091", "distancias.svg"), 372, "Concentración de distancias", body)


def knn_noise() -> None:
    from sklearn.datasets import make_classification
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import cross_val_score
    from sklearn.neighbors import KNeighborsClassifier

    useful, y = make_classification(1000, 2, n_informative=2, n_redundant=0,
                                    class_sep=1.5, random_state=42)
    noise = np.random.default_rng(0).normal(size=(1000, 198))
    extras = (0, 8, 48, 198)
    scores = [[cross_val_score(m, np.c_[useful, noise[:, :e]], y, cv=5).mean() for e in extras]
              for m in (KNeighborsClassifier(5), RandomForestClassifier(50, random_state=42))]
    body = title("Accuracy al agregar columnas de ruido")
    body += bars(50, 235, 620, 160, 1.0, [f"d = {e + 2}" for e in extras], scores,
                 [ORANGE, BLUE])
    body += legend(280, [("kNN (k = 5)", ORANGE), ("random forest", BLUE)])
    body.append(note(303, "Validación cruzada de 5 folds. Solo 2 columnas contienen señal."))
    save(out("091", "knn-ruido.svg"), 318, "kNN y bosque con ruido", body)


# ── 092 ──────────────────────────────────────────────────────────────────────

def projection() -> None:
    from sklearn.decomposition import PCA

    A = np.array([[-2, -1], [-1, -1], [0, 0], [1, 1], [2, 1]], dtype=float)
    v = PCA().fit(A).components_[0]

    def pt(p):
        return 360 + p[0] * 100, 185 - p[1] * 100

    body = title("Cinco puntos y su primer componente principal")
    body += [line(110, 185, 610, 185), line(360, 45, 360, 320),
             line(*pt(-2.6 * v), *pt(2.6 * v), BLUE, 2)]
    for p in A:
        q = (p @ v) * v
        body += [line(*pt(p), *pt(q), RED, 2), dot(*pt(p), ORANGE, 6), dot(*pt(q), BLUE, 4)]
    body += [text(600, 53, "PC1", 13, BLUE, bold=True),
             note(345, "Naranja: datos. Azul: proyección sobre PC1. Rojo: lo que se pierde.")]
    save(out("092", "proyeccion.svg"), 362, "Proyección sobre el primer componente", body)


def cumulative() -> None:
    from sklearn.datasets import load_digits
    from sklearn.decomposition import PCA

    c = np.cumsum(PCA().fit(load_digits().data).explained_variance_ratio_)
    k95 = int(np.searchsorted(c, 0.95) + 1)

    def sx(k):
        return 60 + k / 64 * 630

    def sy(v):
        return 250 - v * 200

    body = title("Varianza explicada acumulada (load_digits)")
    body += [line(60, 250, 690, 250, SOFT), line(60, 45, 60, 250, SOFT),
             line(60, sy(0.95), 690, sy(0.95), ORANGE),
             line(sx(k95), sy(0.95), sx(k95), 250, ORANGE),
             poly([(sx(i + 1), sy(v)) for i, v in enumerate(c)], BLUE, 2.2),
             dot(sx(k95), sy(c[k95 - 1]), ORANGE, 5),
             text(sx(k95) + 10, sy(0.95) + 22, f"95 % con {k95} componentes", 13, ORANGE)]
    for v in (0, 0.25, 0.5, 0.75, 1.0):
        body.append(text(52, sy(v) + 4, f"{v:.0%}", 11, SOFT, "end"))
    for k in (0, 10, 20, 30, 40, 50, 64):
        body.append(text(sx(k), 267, str(k), 11, SOFT, "middle"))
    body.append(note(290, "Horizontal: cantidad de componentes. Datos completos, sin escalar."))
    save(out("092", "varianza-acumulada.svg"), 305, "Varianza explicada acumulada", body)


def kernel() -> None:
    from sklearn.datasets import make_circles
    from sklearn.decomposition import PCA, KernelPCA

    C, ring = make_circles(400, factor=0.3, noise=0.05, random_state=42)
    body = title("La misma nube, dos proyecciones")
    for i, (label, m) in enumerate([("PCA lineal", PCA(2)),
                                    ("Kernel PCA RBF, gamma = 2",
                                     KernelPCA(2, kernel="rbf", gamma=2))]):
        Z = m.fit_transform(C)
        left = 30 + i * 345
        span = np.abs(Z).max() * 1.08
        body += [rect(left, 65, 315, 250, "none", GRID),
                 text(left + 157, 55, label, 13, INK, "middle", True)]
        for z, cls in zip(Z, ring):
            body.append(dot(left + 157 + z[0] / span * 150, 190 - z[1] / span * 118,
                            ORANGE if cls else BLUE, 2.4))
    body.append(note(338, "Azul: círculo exterior. Naranja: interior. Ejes: componentes 1 y 2."))
    save(out("092", "kernel-pca.svg"), 355, "PCA lineal frente a kernel PCA", body)


if __name__ == "__main__":
    for draw in (importances, waterfall, swarm, ada_weights, stages, early_stopping, leaf_value,
                 growth, oof, leak, distances, knn_noise, projection, cumulative, kernel):
        draw()
    print("SVG de las clases 086 a 092 generados")
