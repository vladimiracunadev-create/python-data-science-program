"""Genera los SVG de apoyo de las clases a partir de cálculos reales.

Los SVG usan solo atributos de presentación (sin CSS ni <marker>) porque el
renderizador de Qt de la app de escritorio entiende SVG Tiny. Llevan fondo
blanco para leerse igual en tema claro y oscuro.

Uso:  python scripts/generate_class_svgs.py
"""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape  # nosec B406 - solo escapa texto al escribir

import numpy as np
from sklearn.datasets import make_moons
from sklearn.ensemble import BaggingClassifier
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

ROOT = Path(__file__).resolve().parents[1] / "classes" / "parte-1-machine-learning-clasico"
DIR_070 = ROOT / "070-gradient-descent-batch-stochastic-mini-batch" / "img"
DIR_084 = ROOT / "084-bagging-y-pasting" / "img"
DIR_PART = ROOT / "img"

INK, SOFT, GRID = "#1f2328", "#57606a", "#d0d7de"
BLUE, ORANGE, GREEN, RED = "#0969da", "#d9730d", "#0f766e", "#c93c37"
W = 720


def text(x, y, s, size=14, color=INK, anchor="start", bold=False):
    weight = ' font-weight="bold"' if bold else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="Arial" font-size="{size}" '
            f'fill="{color}" text-anchor="{anchor}"{weight}>{escape(s)}</text>')


def line(x1, y1, x2, y2, color=GRID, width=1.0):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{color}" stroke-width="{width}"/>')


def poly(points, color, width=2.0):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"/>'


def dot(x, y, color, r=4.0):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


def rect(x, y, w, h, fill, stroke="none"):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'fill="{fill}" stroke="{stroke}"/>')


def save(path: Path, height: int, title: str, body: list[str]) -> None:
    path.parent.mkdir(exist_ok=True)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" '
           f'viewBox="0 0 {W} {height}">\n<title>{escape(title)}</title>\n'
           + rect(0, 0, W, height, "#ffffff") + "\n" + "\n".join(body) + "\n</svg>\n")
    path.write_text(svg, encoding="utf-8", newline="\n")


# ── Clase 070 ────────────────────────────────────────────────────────────────

X_TOY = np.array([1.0, 2.0, 3.0])
Y_TOY = 2 * X_TOY


def toy_path(eta: float, steps: int) -> list[float]:
    theta, out = 0.0, [0.0]
    for _ in range(steps):
        theta -= eta * 2 * np.mean(X_TOY * (theta * X_TOY - Y_TOY))
        out.append(float(theta))
    return out


def toy_cost(theta):
    return np.mean((np.multiply.outer(theta, X_TOY) - Y_TOY) ** 2, axis=-1)


def svg_learning_rate() -> None:
    """Tres tasas de aprendizaje sobre la misma curva de costo del ejemplo."""
    body = [text(W / 2, 26, "El mismo problema con tres learning rates (6 pasos)", 16,
                 anchor="middle", bold=True)]
    for i, (eta, color, label) in enumerate([
        (0.01, ORANGE, "demasiado lento"),
        (0.10, GREEN, "converge"),
        (0.23, RED, "diverge"),
    ]):
        left = 20 + i * 235
        def sx(t):  # theta en [-1.5, 5.5]
            return left + (t + 1.5) / 7.0 * 210
        def sy(c):
            return 250 - min(c, 60) / 60 * 190
        body += [line(left, 250, left + 210, 250, SOFT), line(sx(2), 60, sx(2), 250)]
        grid = np.linspace(-1.5, 5.5, 120)
        body.append(poly([(sx(t), sy(c)) for t, c in zip(grid, toy_cost(grid)) if c <= 60], SOFT, 1.5))
        pts = [(sx(t), sy(float(toy_cost(t)))) for t in toy_path(eta, 6) if -1.5 <= t <= 5.5]
        body.append(poly(pts, color, 1.8))
        body += [dot(x, y, color) for x, y in pts]
        body += [text(left + 105, 50, f"η = {eta:.2f}: {label}", 13, color, "middle", True),
                 text(sx(2), 268, "θ = 2 (óptimo)", 11, SOFT, "middle")]
    body.append(text(W / 2, 295, "Eje horizontal: parámetro θ. Eje vertical: costo MSE.", 12, SOFT, "middle"))
    save(DIR_070 / "learning-rate.svg", 310, "Efecto del learning rate", body)


def gd_trajectory(X, y, batch, epochs, eta, seed=0):
    rng = np.random.default_rng(seed)
    theta = np.zeros(2)
    out = [theta.copy()]
    for _ in range(epochs):
        order = rng.permutation(len(y))
        for start in range(0, len(y), batch):
            idx = order[start:start + batch]
            grad = 2 / len(idx) * X[idx].T @ (X[idx] @ theta - y[idx])
            theta = theta - eta * grad
            out.append(theta.copy())
    return np.array(out)


def svg_variantes() -> None:
    """Trayectorias de batch, mini-batch y stochastic sobre datos sintéticos."""
    rng = np.random.default_rng(42)
    x = rng.standard_normal(200)
    y = 4 + 3 * x + rng.standard_normal(200)
    X = np.c_[np.ones_like(x), x]
    best = np.linalg.lstsq(X, y, rcond=None)[0]
    runs = [("Batch (200 filas por paso)", gd_trajectory(X, y, 200, 30, 0.1), GREEN),
            ("Mini-batch (20 por paso)", gd_trajectory(X, y, 20, 3, 0.1), BLUE),
            ("Stochastic (1 por paso)", gd_trajectory(X, y, 1, 1, 0.1), RED)]
    body = [text(W / 2, 26, "Mismo punto de partida, mismo η = 0.1, distinto tamaño de lote", 16,
                 anchor="middle", bold=True)]
    for i, (label, path, color) in enumerate(runs):
        left = 20 + i * 235
        def sx(v):  # theta0 en [-0.5, 5.5]
            return left + (v + 0.5) / 6.0 * 210
        def sy(v):  # theta1 en [-0.5, 4.5]
            return 270 - (v + 0.5) / 5.0 * 200
        body.append(rect(left, 70, 210, 200, "none", GRID))
        body.append(poly([(sx(a), sy(b)) for a, b in path], color, 1.2))
        body += [dot(sx(0), sy(0), INK), dot(sx(best[0]), sy(best[1]), ORANGE, 6),
                 text(left + 105, 56, label, 13, color, "middle", True),
                 text(left + 105, 288, f"{len(path) - 1} actualizaciones", 12, SOFT, "middle")]
    body.append(text(W / 2, 315, "Punto negro: inicio (0, 0). Punto naranja: solución exacta. "
                     "Ejes: θ₀ (horizontal) y θ₁ (vertical).", 12, SOFT, "middle"))
    save(DIR_070 / "variantes-gd.svg", 330, "Trayectorias de las tres variantes", body)


# ── Clase 070: escalado y diagnóstico ───────────────────────────────────────

def scaling_data():
    rng = np.random.default_rng(1)
    x1, x2 = rng.uniform(0, 1, 100), rng.uniform(0, 10, 100)
    y = 2 * x1 + 0.3 * x2 + rng.normal(0, 0.05, 100)
    raw = np.c_[x1, x2]
    raw = raw - raw.mean(axis=0)  # centrado: se aísla el efecto de la escala
    return raw, raw / raw.std(axis=0), y - y.mean()


def descend(X, y, tol=1e-4, max_steps=100_000):
    """Batch GD con η = 1/λmax; se detiene a ``tol`` del costo mínimo."""
    best = np.linalg.lstsq(X, y, rcond=None)[0]
    floor = np.mean((X @ best - y) ** 2)
    eta = 1 / np.linalg.eigvalsh(2 / len(y) * X.T @ X).max()
    theta, path = np.zeros(2), [np.zeros(2)]
    while np.mean((X @ theta - y) ** 2) - floor > tol and len(path) <= max_steps:
        theta = theta - eta * 2 / len(y) * X.T @ (X @ theta - y)
        path.append(theta)
    return np.array(path), best


def svg_escalado() -> None:
    raw, scaled, y = scaling_data()
    body = [text(W / 2, 26, "Curvas de nivel del costo, sin escalar y escalado", 16,
                 anchor="middle", bold=True)]
    for i, (label, X) in enumerate([("Sin escalar", raw), ("Con features escaladas", scaled)]):
        path, best = descend(X, y)
        H = X.T @ X / len(y)
        vals, vecs = np.linalg.eigh(H)
        start = float(best @ H @ best)  # exceso de costo en θ = (0, 0)
        half = float(np.max(np.abs(best))) * 1.6
        cx, cy, k = 190 + i * 340, 190, 120 / half
        t = np.linspace(0, 2 * np.pi, 90)
        for level in (0.05, 0.2, 0.5, 1.0):
            pts = (vecs @ (np.sqrt(level * start / vals)[:, None] * np.c_[np.cos(t), np.sin(t)].T)).T + best
            shown = [(cx + (a - best[0]) * k, cy - (b - best[1]) * k) for a, b in pts]
            inside = [(a, b) for a, b in shown if abs(a - cx) <= 150 and 60 <= b <= 320]
            if len(inside) == len(shown):
                body.append(poly(shown, GRID, 1.5))
            else:
                body += [dot(a, b, GRID, 1.2) for a, b in inside]
        walk = [(cx + (a - best[0]) * k, cy - (b - best[1]) * k) for a, b in path]
        body.append(poly(walk, BLUE, 1.6))
        body += [dot(*walk[0], INK), dot(cx, cy, ORANGE, 5),
                 text(cx, 52, label, 14, anchor="middle", bold=True),
                 text(cx, 345, f"Pasos hasta el mínimo: {len(path) - 1}", 12, SOFT, "middle")]
    body.append(text(W / 2, 370, "Punto negro: inicio. Punto naranja: mínimo. Cada elipse une "
                     "valores de θ con igual costo.", 12, SOFT, "middle"))
    save(DIR_070 / "escalado.svg", 385, "Efecto del escalado en gradient descent", body)


def svg_diagnostico() -> None:
    body = [text(W / 2, 26, "Cómo leer la curva de costo (15 iteraciones)", 16,
                 anchor="middle", bold=True)]
    cases = [("Baja y se estabiliza", 0.10, GREEN, "η adecuado"),
             ("Baja muy lento", 0.005, ORANGE, "subir η"),
             ("Sube", 0.23, RED, "bajar η o escalar")]
    for i, (label, eta, color, action) in enumerate(cases):
        left = 30 + i * 232
        costs = toy_cost(np.array(toy_path(eta, 15)))
        top = max(20.0, float(costs.max()))
        pts = [(left + k / 15 * 195, 210 - float(c) / top * 140) for k, c in enumerate(costs)]
        body += [line(left, 210, left + 195, 210, SOFT), line(left, 65, left, 210, SOFT),
                 poly(pts, color, 2.2),
                 text(left + 97, 52, label, 13, color, "middle", True),
                 text(left + 97, 232, f"η = {eta}: {action}", 12, SOFT, "middle")]
    body.append(text(W / 2, 258, "Horizontal: iteración. Vertical: costo (cada panel tiene su "
                     "propia escala).", 12, SOFT, "middle"))
    save(DIR_070 / "diagnostico.svg", 272, "Diagnóstico de la curva de costo", body)


# ── Portada de la Parte 1 ────────────────────────────────────────────────────

def box(x, y, w, h, title, sub, fill="#f6f8fa", edge=SOFT):
    return [rect(x, y, w, h, fill, edge),
            text(x + w / 2, y + 23, title, 13, anchor="middle", bold=True),
            text(x + w / 2, y + 42, sub, 11, SOFT, "middle")]


def arrow(x1, y1, x2, y2):
    angle = np.arctan2(y2 - y1, x2 - x1)
    head = [(x2 - 8 * np.cos(angle + d), y2 - 8 * np.sin(angle + d)) for d in (0.45, -0.45)]
    return [line(x1, y1, x2, y2, SOFT, 1.5), poly([head[0], (x2, y2), head[1]], SOFT, 1.5)]


def svg_parte_ruta() -> None:
    body = [text(W / 2, 26, "Recorrido de la Parte 1", 16, anchor="middle", bold=True)]
    top = [("1. Proyecto", "050-061"), ("2. Clasificación", "062-068"),
           ("3. Modelos lineales", "069-076"), ("4. SVM", "077-079")]
    bottom = [("5. Árboles", "080-082"), ("6. Ensembles", "083-090"),
              ("7. Dimensionalidad", "091-094"), ("8. Sin etiquetas", "095-099")]
    for row, blocks, y in ((0, top, 50), (1, bottom, 150)):
        for i, (name, rng) in enumerate(blocks):
            x = 15 + i * 180
            body += box(x, y, 150, 55, name, f"clases {rng}", "#ddf4ff" if row == 0 else "#e6f4ea")
            if i < 3:
                body += arrow(x + 150, y + 27, x + 180, y + 27)
    body += [line(630, 105, 630, 128, SOFT, 1.5), line(630, 128, 90, 128, SOFT, 1.5)]
    body += arrow(90, 128, 90, 150)
    save(DIR_PART / "recorrido.svg", 225, "Recorrido de la Parte 1", body)


def svg_parte_flujo() -> None:
    body = [text(W / 2, 26, "El ciclo que se repite en cada proyecto", 16, anchor="middle", bold=True)]
    steps = [("Problema", "qué decidir"), ("Datos", "explorar y separar"),
             ("Preparación", "limpiar y codificar"), ("Modelo", "entrenar"),
             ("Evaluación", "métrica y errores")]
    for i, (name, sub) in enumerate(steps):
        x = 12 + i * 143
        body += box(x, 60, 118, 55, name, sub)
        if i < 4:
            body += arrow(x + 118, 87, x + 143, 87)
    body += [line(643, 115, 643, 150, SOFT, 1.5), line(643, 150, 214, 150, SOFT, 1.5)]
    body += arrow(214, 150, 214, 115)
    body.append(text(428, 170, "Si el resultado no alcanza, se vuelve a los datos.", 12, SOFT, "middle"))
    save(DIR_PART / "ciclo.svg", 188, "Ciclo de un proyecto de machine learning", body)


def svg_parte_mapa() -> None:
    body = [text(W / 2, 26, "Qué familia de técnicas mirar primero", 16, anchor="middle", bold=True)]
    body += box(250, 45, 220, 55, "¿Tenés la respuesta?", "una columna objetivo", "#fff8e6")
    body += box(80, 140, 220, 55, "Sí: supervisado", "¿qué tipo de respuesta?", "#ddf4ff")
    body += box(470, 140, 220, 55, "No: no supervisado", "¿qué querés encontrar?", "#e6f4ea")
    body += arrow(300, 100, 190, 140) + arrow(420, 100, 580, 140)
    leaves = [(10, "Un número", "regresión"), (187, "Una categoría", "clasificación"),
              (364, "Grupos o rarezas", "clustering, anomalías"), (541, "Menos columnas", "PCA, t-SNE, UMAP")]
    for x, name, sub in leaves:
        body += box(x, 240, 168, 55, name, sub)
    body += arrow(150, 195, 94, 240) + arrow(230, 195, 271, 240)
    body += arrow(540, 195, 448, 240) + arrow(620, 195, 625, 240)
    save(DIR_PART / "mapa-tecnicas.svg", 310, "Mapa de decisión de técnicas", body)


# ── Clase 084 ────────────────────────────────────────────────────────────────

def bootstrap_samples() -> list[np.ndarray]:
    rng = np.random.default_rng(7)
    return [np.sort(rng.integers(0, 10, 10)) + 1 for _ in range(3)]


def svg_bootstrap() -> None:
    body = [text(W / 2, 26, "Tres muestras bootstrap de 10 filas", 16, anchor="middle", bold=True)]

    def row(y, label, values, fill):
        out = [text(150, y + 20, label, 13, anchor="end")]
        for i, v in enumerate(values):
            out += [rect(165 + i * 36, y, 32, 30, fill, SOFT),
                    text(181 + i * 36, y + 20, str(v), 13, anchor="middle")]
        return out

    body += row(48, "Datos originales", range(1, 11), "#ffffff")
    body.append(text(630, 96, "OOB (no salieron)", 12, ORANGE, "middle", True))
    for k, sample in enumerate(bootstrap_samples()):
        y = 106 + k * 46
        body += row(y, f"Muestra {k + 1}", sample, "#ddf4ff")
        oob = sorted(set(range(1, 11)) - set(sample.tolist()))
        body.append(text(630, y + 20, ", ".join(map(str, oob)), 13, ORANGE, "middle"))
    body.append(text(W / 2, 262, "Hay filas repetidas y filas ausentes. Las ausentes sirven para "
                     "evaluar a ese predictor.", 12, SOFT, "middle"))
    save(DIR_084 / "bootstrap-oob.svg", 278, "Muestreo bootstrap y filas out-of-bag", body)


def moons_models():
    X, y = make_moons(n_samples=500, noise=0.30, random_state=42)
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)
    tree = DecisionTreeClassifier(random_state=42).fit(X_tr, y_tr)
    bag = BaggingClassifier(DecisionTreeClassifier(), n_estimators=500, max_samples=100,
                            oob_score=True, random_state=42).fit(X_tr, y_tr)
    return X_tr, X_te, y_tr, y_te, tree, bag


def svg_fronteras() -> None:
    X_tr, X_te, y_tr, y_te, tree, bag = moons_models()
    body = [text(W / 2, 26, "Un árbol frente a 500 árboles con bagging (make_moons)", 16,
                 anchor="middle", bold=True)]
    lo, hi = X_tr.min(axis=0) - 0.2, X_tr.max(axis=0) + 0.2
    nx, ny = 68, 48
    xs = lo[0] + (np.arange(nx) + 0.5) / nx * (hi[0] - lo[0])
    ys = lo[1] + (np.arange(ny) + 0.5) / ny * (hi[1] - lo[1])
    grid = np.array([[a, b] for b in ys for a in xs])
    for i, (label, model) in enumerate([("Árbol único", tree), ("Bagging", bag)]):
        left, top, pw, ph = 15 + i * 355, 65, 335, 240
        cw, ch = pw / nx, ph / ny
        pred = model.predict(grid).reshape(ny, nx)
        for r in range(ny):  # una franja por tramo de igual clase: SVG liviano
            start = 0
            for c in range(1, nx + 1):
                if c == nx or pred[r, c] != pred[r, start]:
                    fill = "#ffe3c2" if pred[r, start] else "#cfe8ff"
                    body.append(rect(left + start * cw, top + ph - (r + 1) * ch,
                                     (c - start) * cw + 0.4, ch + 0.4, fill))
                    start = c
        for (a, b), cls in zip(X_tr, y_tr):
            body.append(dot(left + (a - lo[0]) / (hi[0] - lo[0]) * pw,
                            top + ph - (b - lo[1]) / (hi[1] - lo[1]) * ph,
                            ORANGE if cls else BLUE, 2.2))
        body.append(text(left + pw / 2, 55, f"{label}: accuracy en test = {model.score(X_te, y_te):.2f}",
                         13, anchor="middle", bold=True))
    body.append(text(W / 2, 328, "El fondo muestra la clase que predice cada modelo; los puntos son "
                     "los datos de entrenamiento.", 12, SOFT, "middle"))
    save(DIR_084 / "fronteras.svg", 342, "Fronteras de decisión: árbol único y bagging", body)


if __name__ == "__main__":
    svg_learning_rate()
    svg_variantes()
    svg_bootstrap()
    svg_fronteras()
    svg_escalado()
    svg_diagnostico()
    svg_parte_ruta()
    svg_parte_flujo()
    svg_parte_mapa()
    print("SVG generados en", DIR_070, "y", DIR_084)
