"""SVG de apoyo de las clases 057 a 063 (Parte 1).

Los diagramas con datos repiten los cálculos del código de cada lección.

Uso:  python scripts/svg/p1_057_063.py [carpeta-para-png-de-revision]
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from sklearn.datasets import load_breast_cancer, load_digits, make_classification
from sklearn.linear_model import LogisticRegression, SGDClassifier
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import (
    GridSearchCV,
    RandomizedSearchCV,
    StratifiedKFold,
    cross_val_predict,
    cross_val_score,
    train_test_split,
)
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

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

WHITE = "#ffffff"


def img(number: int, name: str) -> Path:
    return next(ROOT.glob(f"{number:03d}-*")) / "img" / name


def heading(title: str) -> list[str]:
    return [text(W / 2, 26, title, 16, anchor="middle", bold=True)]


def note(y: float, s: str) -> str:
    return text(W / 2, y, s, 12, SOFT, "middle")


def blend(t: float) -> str:
    """Mezcla de blanco a azul; ``t`` entre 0 y 1."""
    low, high = (240, 246, 255), (9, 105, 218)
    return "#" + "".join(f"{round(a + (b - a) * t):02x}" for a, b in zip(low, high))


# ── 057 y 058: búsqueda de hiperparámetros sobre la misma SVM ───────────────

def svm_split():
    X, y = load_breast_cancer(return_X_y=True)
    X_train, _, y_train, _ = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)
    return X_train, y_train, StratifiedKFold(5, shuffle=True, random_state=42)


def svgs_057() -> None:
    X, y, cv = svm_split()
    model = make_pipeline(StandardScaler(), SVC())
    cs, gammas = [0.1, 1, 10], [0.001, 0.01, 0.1]
    grid = GridSearchCV(model, {"svc__C": cs, "svc__gamma": gammas}, cv=cv).fit(X, y)
    scores = grid.cv_results_["mean_test_score"].reshape(3, 3)

    body = heading("Accuracy media de CV (5 folds) en la grilla 3 × 3")
    for j, gamma in enumerate(gammas):
        body.append(text(235 + j * 150, 55, f"gamma = {gamma}", 13, anchor="middle", bold=True))
    for i, c in enumerate(cs):
        top = 68 + i * 55
        body.append(text(150, top + 32, f"C = {c}", 13, anchor="end", bold=True))
        for j in range(3):
            value = scores[i, j]
            t = float((value - scores.min()) / (scores.max() - scores.min()))
            best = value == scores.max()
            body += [rect(162 + j * 150, top, 146, 51, blend(t), INK if best else "none"),
                     text(235 + j * 150, top + 31, f"{value:.3f}" + (" (mejor)" if best else ""),
                          14, WHITE if t > 0.55 else INK, "middle", best)]
    body.append(note(255, "Azul más intenso: mayor accuracy. El ganador queda en un borde de la grilla."))
    save(img(57, "grilla-cv.svg"), 272, "Resultados de la grilla de C y gamma", body)

    ranges_c, ranges_g = (-2, 3), (-4, 0)
    from scipy.stats import loguniform
    rand = RandomizedSearchCV(model, {"svc__C": loguniform(1e-2, 1e3),
                                      "svc__gamma": loguniform(1e-4, 1e0)},
                              n_iter=9, cv=cv, random_state=42).fit(X, y)
    panels = [("Grid: 9 candidatos, 3 valores por eje", grid, GREEN),
              ("Random: 9 candidatos, 9 valores por eje", rand, BLUE)]
    body = heading("Dónde prueba cada estrategia (ejes logarítmicos)")
    for k, (label, search, color) in enumerate(panels):
        left = 60 + k * 345
        body += [rect(left, 65, 290, 210, "none", GRID),
                 text(left + 145, 54, label, 13, color, "middle", True),
                 text(left + 145, 308, "C", 12, SOFT, "middle")]
        for e in range(ranges_c[0], ranges_c[1] + 1):
            x = left + (e - ranges_c[0]) / 5 * 290
            body += [line(x, 275, x, 280, SOFT),
                     text(x, 293, f"{10.0 ** e:g}", 11, SOFT, "middle")]
        for e in range(ranges_g[0], ranges_g[1] + 1):
            yy = 275 - (e - ranges_g[0]) / 4 * 210
            body += [line(left - 5, yy, left, yy, SOFT),
                     text(left - 8, yy + 4, f"{10.0 ** e:g}", 10, SOFT, "end")]
        for p in search.cv_results_["params"]:
            x = left + (np.log10(p["svc__C"]) - ranges_c[0]) / 5 * 290
            yy = 275 - (np.log10(p["svc__gamma"]) - ranges_g[0]) / 4 * 210
            body.append(dot(x, yy, color, 5))
    body.append(note(328, "Horizontal: C. Vertical: gamma."))
    save(img(57, "grid-vs-random.svg"), 342, "Puntos de grid search y randomized search", body)


LOW, HIGH = np.array([-2.0, -5.0]), np.array([3.0, 0.0])


def density(candidates, points, width):
    k = np.exp(-0.5 * ((candidates[:, None] - points[None]) / width) ** 2) / (width * 2.5066)
    return (k.sum(1) + 1 / (HIGH - LOW)) / (len(points) + 1)


def tpe_search(objective, use_tpe: bool, seed: int, n: int = 30):
    """El mismo TPE simplificado que muestra la lección."""
    rng = np.random.default_rng(seed)
    tried, scores = [], []
    for i in range(n):
        if not use_tpe or i < 10:
            p = rng.uniform(LOW, HIGH)
        else:
            order = np.argsort(scores)[::-1]
            k = max(3, len(scores) // 4)
            A = np.array(tried)
            good, rest = A[order[:k]], A[order[k:]]
            width = (HIGH - LOW) / 8
            centers = good[rng.integers(len(good), size=24)]
            cand = np.clip(centers + rng.normal(0, width, (24, 2)), LOW, HIGH)
            ratio = (np.log(density(cand, good, width))
                     - np.log(density(cand, rest, width))).sum(1)
            p = cand[ratio.argmax()]
        tried.append(p)
        scores.append(objective(p))
    return np.array(tried), np.array(scores)


def svgs_058() -> None:
    X, y, cv = svm_split()

    def objective(p):
        model = make_pipeline(StandardScaler(), SVC(C=10 ** p[0], gamma=10 ** p[1]))
        return cross_val_score(model, X, y, cv=cv).mean()

    runs = {use: [tpe_search(objective, use, seed) for seed in range(10)] for use in (False, True)}

    body = heading("30 intentos con la semilla 1")
    for k, (use, label) in enumerate([(False, "Búsqueda al azar"), (True, "TPE simplificado")]):
        left = 60 + k * 345
        tried, scores = runs[use][1]
        body += [rect(left, 65, 290, 210, "none", GRID),
                 text(left + 145, 54, label, 13, anchor="middle", bold=True)]
        for e in range(-2, 4):
            body.append(text(left + (e + 2) / 5 * 290, 291, str(e), 11, SOFT, "middle"))
        for e in range(-5, 1):
            body.append(text(left - 8, 279 - (e + 5) / 5 * 210, str(e), 11, SOFT, "end"))
        for i, (p, s) in enumerate(zip(tried, scores)):
            x = left + (p[0] + 2) / 5 * 290
            yy = 275 - (p[1] + 5) / 5 * 210
            color = GREEN if s >= 0.96 else ORANGE
            body.append(dot(x, yy, color, 5))
            if i < 10:
                body.append(dot(x, yy, WHITE, 2))
    body += [note(310, "Horizontal: log10 de C. Vertical: log10 de gamma. Punto hueco: arranque al azar."),
             note(328, "Verde: accuracy de CV de al menos 0.96. Naranja: menor.")]
    save(img(58, "tpe-puntos.svg"), 342, "Puntos probados por azar y por TPE", body)

    curves = {use: np.mean([np.maximum.accumulate(s) for _, s in runs[use]], axis=0)
              for use in runs}
    low = np.floor(min(c[4:].min() for c in curves.values()) * 500) / 500
    high = np.ceil(max(c.max() for c in curves.values()) * 500) / 500

    def sx(i):
        return 80 + (i - 4) / 25 * 590

    def sy(v):
        return 260 - (v - low) / (high - low) * 200

    body = heading("Mejor accuracy encontrada hasta cada intento (promedio de 10 semillas)")
    for v in np.linspace(low, high, 4):
        body += [line(80, sy(v), 670, sy(v)), text(72, sy(v) + 4, f"{v:.3f}", 11, SOFT, "end")]
    for i in (5, 10, 15, 20, 25, 30):
        body.append(text(sx(i - 1), 278, str(i), 11, SOFT, "middle"))
    body.append(line(sx(9.5), 55, sx(9.5), 260, SOFT))
    body.append(text(sx(9.5) + 6, 245, "TPE empieza a guiar", 11, SOFT))
    for use, color in ((False, ORANGE), (True, BLUE)):
        body.append(poly([(sx(i), sy(v)) for i, v in enumerate(curves[use]) if i >= 4], color, 2.2))
    body += [text(430, 215, f"TPE: {curves[True][-1]:.4f} al final", 13, BLUE, bold=True),
             text(430, 235, f"Azar: {curves[False][-1]:.4f} al final", 13, ORANGE, bold=True),
             note(298, "Horizontal: intento (desde el 5). El eje vertical está ampliado y no empieza en cero.")]
    save(img(58, "tpe-convergencia.svg"), 312, "Convergencia de azar y TPE", body)


# ── 059: drift ──────────────────────────────────────────────────────────────

def psi(reference, actual, bins=10, eps=1e-6):
    cuts = np.quantile(reference, np.linspace(0, 1, bins + 1))[1:-1]
    p = np.bincount(np.searchsorted(cuts, reference), minlength=bins) / len(reference) + eps
    q = np.bincount(np.searchsorted(cuts, actual), minlength=bins) / len(actual) + eps
    return float(np.sum((q - p) * np.log(q / p)))


def svgs_059() -> None:
    rng = np.random.default_rng(42)
    reference = rng.normal(40, 10, 5000)
    months = [rng.normal(mu, 10, 2000) for mu in [40, 40.5, 42, 44, 46, 48]]

    edges = np.linspace(10, 80, 36)
    shares = [np.histogram(d, edges)[0] / len(d) for d in (reference, months[-1])]
    top = max(s.max() for s in shares)
    body = heading("Distribución de edad: entrenamiento contra mes 6")
    body.append(line(50, 240, 670, 240, SOFT))
    for share, color in zip(shares, (BLUE, RED)):
        pts = [(50 + (m - 10) / 70 * 620, 240 - s / top * 170)
               for m, s in zip((edges[:-1] + edges[1:]) / 2, share)]
        body.append(poly(pts, color, 2.2))
    for age in range(10, 81, 10):
        body.append(text(50 + (age - 10) / 70 * 620, 258, str(age), 11, SOFT, "middle"))
    body += [text(70, 70, "Referencia (media 40)", 13, BLUE, bold=True),
             text(650, 70, "Mes 6 (media 48)", 13, RED, "end", True),
             note(280, "Horizontal: edad. Vertical: proporción de casos en cada tramo.")]
    save(img(59, "distribuciones.svg"), 294, "Corrimiento de la distribución de edad", body)

    values = [psi(reference, m) for m in months]

    def sy(v):
        return 250 - v / 0.75 * 190

    body = heading("PSI de la edad, mes a mes")
    body.append(line(60, 250, 660, 250, SOFT))
    for limit, color, label in ((0.10, ORANGE, "0.10 revisar"), (0.25, RED, "0.25 alerta")):
        body += [line(60, sy(limit), 660, sy(limit), color, 1.2),
                 text(66, sy(limit) - 5, label, 11, color)]
    for i, v in enumerate(values):
        x = 180 + i * 80
        color = RED if v > 0.25 else ORANGE if v >= 0.10 else GREEN
        body += [rect(x, sy(v), 44, 250 - sy(v), color),
                 text(x + 22, sy(v) - 8, f"{v:.3f}", 12, anchor="middle", bold=True),
                 text(x + 22, 268, f"mes {i + 1}", 12, SOFT, "middle")]
    save(img(59, "psi-mensual.svg"), 282, "PSI mensual frente a los umbrales", body)


# ── 060: subgrupos y niveles de riesgo ──────────────────────────────────────

def subgroup_rows():
    rng = np.random.default_rng(7)
    n = 6000
    group = rng.choice(["A", "B"], n, p=[0.85, 0.15])
    signal = rng.normal(0, 1, n)
    noise = rng.normal(0, np.where(group == "A", 0.6, 1.8))
    y = (signal + noise + np.where(group == "B", -0.5, 0) > 0).astype(int)
    X_tr, X_te, y_tr, y_te, _, g_te = train_test_split(
        signal.reshape(-1, 1), y, group, test_size=0.4, stratify=group, random_state=0)
    pred = LogisticRegression().fit(X_tr, y_tr).predict(X_te)
    rows = []
    for name in ["todos", "A", "B"]:
        m = np.ones(len(y_te), bool) if name == "todos" else g_te == name
        tn, fp, fn, tp = confusion_matrix(y_te[m], pred[m]).ravel()
        rows.append((name, int(m.sum()), (tp + tn) / m.sum(), tp / (tp + fn), fp / (fp + tn)))
    return rows


def svgs_060() -> None:
    body = heading("El mismo modelo, medido por grupo")
    rows = subgroup_rows()
    body.append(line(40, 250, 690, 250, SOFT))
    for j, metric in enumerate(["accuracy", "TPR (detecta)", "FPR (falsas alarmas)"]):
        left = 55 + j * 220
        body.append(text(left + 80, 52, metric, 13, anchor="middle", bold=True))
        for i, (row, color) in enumerate(zip(rows, (SOFT, BLUE, ORANGE))):
            value = row[2 + j]
            x = left + i * 56
            body += [rect(x, 250 - value * 165, 46, value * 165, color),
                     text(x + 23, 242 - value * 165, f"{value:.3f}", 12, anchor="middle"),
                     text(x + 23, 267, row[0], 12, SOFT, "middle")]
    body.append(note(290, "Casos en test: " + ", ".join(f"{r[0]} = {r[1]}" for r in rows)
                     + ". En FPR, más bajo es mejor."))
    save(img(60, "subgrupos.svg"), 304, "Métricas por subgrupo", body)

    levels = [("Inaceptable (prohibido)", "ej.: puntuación social", "#fde7e6", RED),
              ("Alto riesgo", "ej.: crédito, selección de personal", "#fdf0e1", ORANGE),
              ("Obligaciones de transparencia", "ej.: avisar que se habla con un chatbot",
               "#e7f1fd", BLUE),
              ("Riesgo mínimo", "ej.: filtro de spam", "#e6f4f1", GREEN)]
    body = heading("EU AI Act: el nivel depende del uso")
    for i, (name, example, fill, edge) in enumerate(levels):
        width = 330 + i * 100
        body += box((W - width) / 2, 45 + i * 62, width, 54, name, example, fill, edge)
    body.append(note(312, "Esquema simplificado: los sistemas pueden tener obligaciones de más de un tipo."))
    save(img(60, "niveles-riesgo.svg"), 326, "Niveles de riesgo del EU AI Act", body)


# ── 061: ciclo y umbral de negocio ──────────────────────────────────────────

def svgs_061() -> None:
    body = heading("CRISP-DM: dependencias habituales entre fases")
    nodes = {1: (150, 60, "1. Negocio", "qué decisión cambia"),
             2: (420, 60, "2. Datos", "qué hay y cómo está"),
             3: (500, 160, "3. Preparación", "tabla modelable"),
             4: (420, 260, "4. Modelado", "candidatos"),
             5: (150, 260, "5. Evaluación", "¿cumple lo pactado?"),
             6: (70, 160, "6. Despliegue", "uso y cuidado")}
    for x, y, title, sub in nodes.values():
        body += box(x, y, 150, 54, title, sub)
    # 1<->2
    body += arrow(302, 78, 418, 78) + arrow(418, 98, 302, 98)
    # 2->3, 3<->4, 4->5
    body += arrow(520, 116, 560, 158)
    body += arrow(560, 216, 520, 258) + arrow(500, 258, 540, 216)
    body += arrow(418, 287, 302, 287)
    # 5->6 y 5->1
    body += arrow(180, 258, 145, 216) + arrow(235, 258, 235, 116)
    body += [text(244, 190, "replantear", 12, SOFT),
             text(360, 180, "Ciclo continuo:", 13, anchor="middle", bold=True),
             text(360, 199, "lo aprendido abre", 12, SOFT, "middle"),
             text(360, 216, "una nueva vuelta", 12, SOFT, "middle")]
    body += arrow(110, 158, 165, 116)
    save(img(61, "ciclo-crisp.svg"), 335, "Ciclo CRISP-DM", body)

    X, y = make_classification(n_samples=6000, n_features=10, n_informative=6,
                               weights=[0.8, 0.2], random_state=42)
    X_tr, X_val, y_tr, y_val = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)
    proba = LogisticRegression(max_iter=1000).fit(X_tr, y_tr).predict_proba(X_val)[:, 1]
    ts = np.linspace(0.1, 0.7, 61)
    precision, recall, value = [], [], []
    for t in ts:
        chosen = proba >= t
        hits = (chosen & (y_val == 1)).sum()
        precision.append(hits / chosen.sum())
        recall.append(hits / y_val.sum())
        value.append(hits * 0.30 * 200 - chosen.sum() * 20)
    valid = [t for t, p, r in zip(ts, precision, recall) if p >= 0.5 and r >= 0.7]

    def sx(t):
        return 70 + (t - 0.1) / 0.6 * 600

    body = heading("Elegir el umbral con criterios de negocio (validación)")
    for top, bottom, label in ((55, 225, "precisión y recall"), (260, 360, "valor esperado")):
        body += [rect(sx(min(valid)), top, sx(max(valid)) - sx(min(valid)), bottom - top, "#e6f4f1"),
                 line(70, bottom, 670, bottom, SOFT), line(70, top, 70, bottom, SOFT),
                 text(76, top - 5, label, 12, SOFT)]

    def sy(v):
        return 225 - (v - 0.3) / 0.7 * 170

    for v, label in ((0.5, "mínimo precisión 0.50"), (0.7, "mínimo recall 0.70")):
        color = BLUE if v == 0.5 else ORANGE
        body += [line(70, sy(v), 670, sy(v), color, 0.8), text(62, sy(v) + 4, f"{v:.2f}", 11, SOFT, "end")]
    body += [poly([(sx(t), sy(v)) for t, v in zip(ts, precision)], BLUE, 2.2),
             poly([(sx(t), sy(v)) for t, v in zip(ts, recall)], ORANGE, 2.2),
             text(600, 78, "precisión", 13, BLUE, bold=True),
             text(600, 205, "recall", 13, ORANGE, bold=True)]
    top_value = max(value)
    body.append(poly([(sx(t), 360 - v / top_value * 90) for t, v in zip(ts, value)], GREEN, 2.2))
    body += [text(62, 274, f"{top_value:.0f}", 11, SOFT, "end"), text(62, 364, "0", 11, SOFT, "end")]
    for t in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7):
        body.append(text(sx(t), 377, f"{t:.1f}", 11, SOFT, "middle"))
    body.append(note(398, "Horizontal: umbral. Zona verde: se cumplen los dos mínimos a la vez."))
    save(img(61, "umbral-negocio.svg"), 412, "Umbral y criterios de negocio", body)


# ── 062: píxeles y scores ───────────────────────────────────────────────────

def svgs_062() -> None:
    X, y = load_digits(return_X_y=True)
    X_tr, _, y_tr, _ = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)
    sample = X_tr[np.flatnonzero(y_tr == 5)[0]].reshape(8, 8)
    body = heading("Un 5 de load_digits: 8 × 8 intensidades")
    for i in range(8):
        for j in range(8):
            v = sample[i, j]
            fill = "#" + f"{int(255 - v / 16 * 235):02x}" * 3
            body += [rect(80 + j * 34, 45 + i * 34, 34, 34, fill, GRID),
                     text(97 + j * 34, 67 + i * 34, f"{v:.0f}", 12,
                          WHITE if v > 7 else INK, "middle")]
    body += arrow(370, 181, 440, 181)
    body += [text(460, 150, "Se lee fila por fila:", 14, bold=True),
             text(460, 176, "primeros 8 valores", 13, SOFT),
             text(460, 200, " ".join(f"{v:.0f}" for v in sample[0]), 14, BLUE, bold=True),
             text(460, 226, "En total: 64 features", 13, SOFT),
             note(340, "0 es fondo blanco y 16 es tinta plena.")]
    save(img(62, "digito-pixeles.svg"), 354, "Un dígito como matriz de intensidades", body)

    target = y_tr == 5
    model = make_pipeline(StandardScaler(), SGDClassifier(random_state=42))
    scores = cross_val_predict(model, X_tr, target, cv=3, method="decision_function")
    low, high = -500.0, 200.0
    edges = np.linspace(low, high, 36)

    def sx(v):
        return 50 + (v - low) / (high - low) * 620

    body = heading("Score fuera de fold: cincos y resto")
    panels = [(~target, SOFT, "No son 5", 150), (target, BLUE, "Son 5", 270)]
    for mask, color, label, base in panels:
        counts = np.histogram(np.clip(scores[mask], low, high), edges)[0]
        body.append(line(50, base, 670, base, SOFT))
        for left, right, c in zip(edges[:-1], edges[1:], counts):
            h = c / counts.max() * 85
            body.append(rect(sx(left), base - h, sx(right) - sx(left) - 1, h, color))
        body.append(text(60, base - 75, f"{label} (n = {mask.sum()})", 13, color, bold=True))
    body += [line(sx(0), 45, sx(0), 270, RED, 1.5), text(sx(0) + 6, 55, "umbral 0", 12, RED)]
    for v in range(-500, 201, 100):
        body.append(text(sx(v), 288, str(v), 11, SOFT, "middle"))
    body += [note(308, "Cada panel tiene su propia escala vertical."),
             note(325, "Los scores menores que -500 se acumulan en la primera barra.")]
    save(img(62, "scores.svg"), 338, "Distribución de scores por clase", body)


# ── 063: F-beta y matrices ──────────────────────────────────────────────────

def svgs_063() -> None:
    p = 8 / 12
    recalls = np.linspace(0.0, 1.0, 101)

    def sx(r):
        return 70 + r * 520

    def sy(v):
        return 260 - v * 200

    body = heading("F-beta al variar el recall, con precision fija en 0.667")
    for v in (0.0, 0.25, 0.5, 0.75, 1.0):
        body += [line(70, sy(v), 590, sy(v)), text(62, sy(v) + 4, f"{v:.2f}", 11, SOFT, "end"),
                 text(sx(v), 278, f"{v:.2f}", 11, SOFT, "middle")]
    for beta, color, label in ((0.5, ORANGE, "F0.5"), (1.0, INK, "F1"), (2.0, BLUE, "F2")):
        values = (1 + beta**2) * p * recalls / (beta**2 * p + recalls)
        body += [poly([(sx(r), sy(v)) for r, v in zip(recalls, values)], color, 2.2),
                 text(602, sy(values[-1]) + {0.5: 12, 1.0: 4, 2.0: -4}[beta], label, 13, color, bold=True)]
    body += [line(sx(0.8), sy(0), sx(0.8), sy(1), SOFT),
             text(sx(0.8) - 6, 245, "ejemplo: R = 0.80", 11, SOFT, "end"),
             note(298, "Horizontal: recall. Vertical: valor de la métrica.")]
    save(img(63, "f-beta.svg"), 312, "Curvas F-beta", body)

    X, y = make_classification(n_samples=20000, n_features=10, n_informative=5,
                               weights=[0.97, 0.03], class_sep=1.0, random_state=42)
    X_tr, X_val, y_tr, y_val = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)
    body = heading("Mismos 5.000 casos, dos formas de equivocarse")
    for k, (weight, title) in enumerate([(None, "Sin pesos"), ("balanced", "class_weight balanced")]):
        model = LogisticRegression(max_iter=1000, class_weight=weight).fit(X_tr, y_tr)
        tn, fp, fn, tp = confusion_matrix(y_val, model.predict(X_val)).ravel()
        left = 90 + k * 340
        body += [text(left + 120, 54, title, 14, anchor="middle", bold=True),
                 text(left + 60, 76, "predicho 0", 12, SOFT, "middle"),
                 text(left + 180, 76, "predicho 1", 12, SOFT, "middle")]
        cells = [("TN", tn, "#e6f4f1"), ("FP", fp, "#fdf0e1"),
                 ("FN", fn, "#fde7e6"), ("TP", tp, "#e6f4f1")]
        for i, (name, count, fill) in enumerate(cells):
            row, col = divmod(i, 2)
            body += box(left + col * 120, 85 + row * 66, 116, 62, f"{name} = {count}",
                        "acierto" if name[0] == "T" else "error", fill)
        body += [text(left - 8, 121, "real 0", 12, SOFT, "end"),
                 text(left - 8, 187, "real 1", 12, SOFT, "end"),
                 text(left + 120, 238, f"recall {tp / (tp + fn):.3f}   precision {tp / (tp + fp):.3f}",
                      13, anchor="middle")]
    save(img(63, "matrices.svg"), 258, "Matrices de confusión comparadas", body)


def render_check(out: Path) -> None:
    """Renderiza los SVG a PNG con Qt para revisarlos a ojo."""
    from PySide6.QtGui import QGuiApplication, QImage, QPainter
    from PySide6.QtSvg import QSvgRenderer

    app = QGuiApplication.instance() or QGuiApplication([])
    out.mkdir(parents=True, exist_ok=True)
    for number in range(57, 64):
        for path in sorted(img(number, "x").parent.glob("*.svg")):
            renderer = QSvgRenderer(str(path))
            image = QImage(renderer.defaultSize(), QImage.Format.Format_ARGB32)
            painter = QPainter(image)
            renderer.render(painter)
            painter.end()
            image.save(str(out / f"{number:03d}-{path.stem}.png"))
    app.processEvents()


def main() -> None:
    for build in (svgs_057, svgs_058, svgs_059, svgs_060, svgs_061, svgs_062, svgs_063):
        build()
    if len(sys.argv) > 1:
        render_check(Path(sys.argv[1]))


if __name__ == "__main__":
    main()
