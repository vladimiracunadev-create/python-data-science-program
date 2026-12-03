"""SVG de apoyo de las clases 050 a 056 (Parte 1), calculados con el mismo código de cada clase.

Uso:  python scripts/svg/p1_050_056.py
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
from sklearn.datasets import load_diabetes  # noqa: E402
from sklearn.ensemble import RandomForestRegressor  # noqa: E402
from sklearn.experimental import enable_iterative_imputer  # noqa: E402, F401
from sklearn.impute import IterativeImputer, SimpleImputer  # noqa: E402
from sklearn.linear_model import LinearRegression, LogisticRegression, SGDRegressor  # noqa: E402
from sklearn.metrics import roc_auc_score, root_mean_squared_error  # noqa: E402
from sklearn.model_selection import (  # noqa: E402
    KFold,
    StratifiedKFold,
    TimeSeriesSplit,
    cross_val_score,
    learning_curve,
    train_test_split,
)
from sklearn.pipeline import make_pipeline  # noqa: E402
from sklearn.preprocessing import PolynomialFeatures, StandardScaler, TargetEncoder  # noqa: E402


def out(prefix: str, name: str) -> Path:
    return next(ROOT.glob(prefix + "-*")) / "img" / name


def title(s: str) -> str:
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def scale(lo, hi, a, b):
    """Función lineal que lleva [lo, hi] a [a, b] (en píxeles)."""
    return lambda v: a + (v - lo) / (hi - lo) * (b - a)


def axes(sx, sy, xticks, yticks, x0, x1, y0, y1, fmt="{:g}"):
    body = []
    for v in yticks:
        body += [line(x0, sy(v), x1, sy(v)), text(x0 - 8, sy(v) + 4, fmt.format(v), 11, SOFT, "end")]
    for v in xticks:
        body.append(text(sx(v), y0 + 18, f"{v:g}", 11, SOFT, "middle"))
    body += [line(x0, y0, x1, y0, SOFT), line(x0, y0, x0, y1, SOFT)]
    return body


def legend(x, y, items):
    body = []
    for label, color in items:
        body += [line(x, y - 4, x + 22, y - 4, color, 3), text(x + 28, y, label, 12)]
        x += 44 + 7 * len(label)
    return body


# ── 050 ──────────────────────────────────────────────────────────────────────

def instancia_vs_modelo():
    px, py = np.array([1.0, 2, 3, 4]), np.array([3.0, 5, 7, 9])
    sx, sy = scale(0, 10.5, 70, 690), scale(0, 24, 290, 55)
    grid = np.linspace(0, 10, 1001)
    knn = [py[np.argsort(np.abs(px - g))[:2]].mean() for g in grid]
    body = [title("Dos formas de predecir con las mismas cuatro casas")]
    body += axes(sx, sy, range(0, 11), [0, 5, 10, 15, 20], 70, 690, 290, 55)
    body += [poly([(sx(g), sy(v)) for g, v in zip(grid, knn)], ORANGE, 2.5),
             poly([(sx(0), sy(1)), (sx(10), sy(21))], BLUE, 2.5)]
    body += [dot(sx(a), sy(b), INK, 5) for a, b in zip(px, py)]
    body += [dot(sx(10), sy(21), BLUE, 6), dot(sx(10), sy(8), ORANGE, 6),
             text(sx(10) - 10, sy(21) - 6, "recta: 21", 12, BLUE, "end", True),
             text(sx(10) - 6, sy(8) + 22, "2 vecinos: 8", 12, ORANGE, "end", True),
             text(380, 330, "Horizontal: tamaño x. Vertical: precio. Puntos negros: datos vistos.",
                  12, SOFT, "middle")]
    body += legend(90, 60, [("recta (model-based)", BLUE), ("2 vecinos (instance-based)", ORANGE)])
    save(out("050", "instancia-vs-modelo.svg"), 345, "Instance-based frente a model-based", body)


def online_vs_batch():
    rng = np.random.default_rng(42)
    online = SGDRegressor(learning_rate="constant", eta0=0.05, random_state=42)
    xs, ys, est_o, est_b = [], [], [], []
    for day in range(1, 21):
        slope = 2.0 if day <= 10 else -1.0
        x = rng.uniform(-1, 1, (100, 1))
        y = slope * x[:, 0] + rng.normal(0, 0.1, 100)
        online.partial_fit(x, y)
        xs.append(x)
        ys.append(y)
        est_o.append(online.coef_[0])
        est_b.append(np.polyfit(np.vstack(xs)[:, 0], np.concatenate(ys), 1)[0])
    sx, sy = scale(1, 20, 70, 690), scale(-1.5, 2.5, 290, 60)
    days = np.arange(1, 21)
    body = [title("Pendiente estimada cuando la relación cambia el día 11")]
    body += axes(sx, sy, [1, 5, 10, 11, 15, 20], [-1, 0, 1, 2], 70, 690, 290, 60)
    real = [(sx(1), sy(2)), (sx(10), sy(2)), (sx(11), sy(-1)), (sx(20), sy(-1))]
    body.append(poly(real, GRID, 7))
    for values, color in ((est_o, GREEN), (est_b, RED)):
        pts = [(sx(d), sy(v)) for d, v in zip(days, values)]
        body.append(poly(pts, color, 2))
        body += [dot(a, b, color, 3) for a, b in pts]
    body += legend(90, 52, [("real", GRID), ("online", GREEN), ("batch, toda la historia", RED)])
    body.append(text(380, 328, "Horizontal: día. Vertical: pendiente.", 12, SOFT, "middle"))
    save(out("050", "online-vs-batch.svg"), 342, "Online frente a batch ante un cambio", body)


# ── 051 ──────────────────────────────────────────────────────────────────────

def sine(n, seed):
    rng = np.random.default_rng(seed)
    x = rng.uniform(-3, 3, (n, 1))
    return x, np.sin(x[:, 0]) + rng.normal(0, 0.3, n)


def polymodel(degree):
    return make_pipeline(PolynomialFeatures(degree, include_bias=False),
                         StandardScaler(), LinearRegression())


def capacidad():
    x, y = sine(30, 1)
    xv, yv = sine(1000, 2)
    body = [title("Los mismos 30 puntos con tres capacidades")]
    for i, (deg, color) in enumerate([(1, ORANGE), (3, GREEN), (15, RED)]):
        left = 20 + i * 235
        sx, sy = scale(-3, 3, left + 5, left + 205), scale(-2, 2, 260, 70)
        m = polymodel(deg).fit(x, y)
        grid = np.linspace(x.min(), x.max(), 600)
        pred = m.predict(grid[:, None])
        # se dibujan solo los tramos de la curva que caen dentro del panel
        segment = []
        for g, p in zip(grid, pred):
            if -2 <= p <= 2:
                segment.append((sx(g), sy(p)))
            else:
                if len(segment) > 1:
                    body.append(poly(segment, color, 2))
                segment = []
        if len(segment) > 1:
            body.append(poly(segment, color, 2))
        body.append(rect(left, 70, 210, 190, "none", GRID))
        body += [dot(sx(a), sy(b), INK, 2.5) for a, b in zip(x[:, 0], y) if -2 <= b <= 2]
        tr = root_mean_squared_error(y, m.predict(x))
        va = root_mean_squared_error(yv, m.predict(xv))
        body += [text(left + 105, 56, f"grado {deg}", 13, color, "middle", True),
                 text(left + 105, 280, f"train {tr:.2f} · validación {va:.2f}", 12, INK, "middle")]
    body.append(text(W / 2, 308, "Puntos: entrenamiento. Línea: predicción (recortada al panel). "
                     "Errores en RMSE.", 12, SOFT, "middle"))
    save(out("051", "capacidad.svg"), 322, "Underfitting, buen ajuste y overfitting", body)


def mas_datos():
    xv, yv = sine(1000, 2)
    sizes = [30, 100, 300, 1000]
    tr, va = [], []
    for n in sizes:
        x, y = sine(n, 1)
        m = polymodel(15).fit(x, y)
        tr.append(root_mean_squared_error(y, m.predict(x)))
        va.append(root_mean_squared_error(yv, m.predict(xv)))
    sx = scale(0, 3, 110, 650)
    sy = scale(np.log10(0.1), np.log10(20), 270, 65)
    body = [title("Grado 15: qué pasa al agregar filas")]
    for v in (0.1, 0.3, 1, 3, 10):
        body += [line(70, sy(np.log10(v)), 690, sy(np.log10(v))),
                 text(62, sy(np.log10(v)) + 4, f"{v:g}", 11, SOFT, "end")]
    for values, color, dy in ((va, RED, -10), (tr, BLUE, 20)):
        pts = [(sx(i), sy(np.log10(v))) for i, v in enumerate(values)]
        body.append(poly(pts, color, 2))
        for (a, b), v in zip(pts, values):
            body += [dot(a, b, color), text(a, b + dy, f"{v:.2f}", 12, color, "middle", True)]
    body += [text(sx(i), 292, f"n = {n}", 12, INK, "middle") for i, n in enumerate(sizes)]
    body += legend(430, 60, [("validación", RED), ("train", BLUE)])
    body.append(text(380, 318, "Vertical: RMSE en escala logarítmica. Horizontal: filas de train.",
                     12, SOFT, "middle"))
    save(out("051", "mas-datos.svg"), 332, "Más datos reducen el overfitting", body)


# ── 052 ──────────────────────────────────────────────────────────────────────

def particiones():
    body = [title("Desarrollo para decidir, test para informar")]
    body += [rect(110, 45, 464, 30, "#ddf4ff", BLUE), rect(580, 45, 116, 30, "#fff1e5", ORANGE),
             text(342, 65, "desarrollo (80 %)", 13, anchor="middle", bold=True),
             text(638, 65, "test (20 %)", 13, anchor="middle", bold=True)]
    for r in range(5):
        y = 92 + r * 30
        body.append(text(100, y + 16, f"vuelta {r + 1}", 12, anchor="end"))
        for k in range(5):
            val = k == r
            x = 110 + k * 93
            body += [rect(x, y, 89, 23, "#0f766e" if val else "#f6f8fa", SOFT),
                     text(x + 44.5, y + 16, "valida" if val else "entrena", 11,
                          "#ffffff" if val else INK, "middle")]
    body += [rect(580, 92, 116, 143, "#fff1e5", ORANGE),
             text(638, 160, "guardado hasta", 12, anchor="middle"),
             text(638, 178, "el final", 12, anchor="middle"),
             text(380, 262, "Cada fold valida una vez; los cinco resultados se promedian.",
                  12, SOFT, "middle")]
    save(out("052", "particiones.svg"), 276, "Test apartado y cinco folds", body)


def holdout_vs_cv():
    from sklearn.datasets import load_breast_cancer
    x, y = load_breast_cancer(return_X_y=True)
    xd, _, yd, _ = train_test_split(x, y, test_size=0.2, stratify=y, random_state=42)
    pipe = make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000))
    single = []
    for seed in range(10):
        a, b, c, d = train_test_split(xd, yd, test_size=0.2, stratify=yd, random_state=seed)
        single.append(pipe.fit(a, c).score(b, d))
    folds = cross_val_score(pipe, xd, yd,
                            cv=StratifiedKFold(5, shuffle=True, random_state=42))
    sx = scale(0.95, 1.005, 190, 690)
    body = [title("Accuracy según qué filas tocó validar")]
    for v in (0.95, 0.96, 0.97, 0.98, 0.99, 1.0):
        body += [line(sx(v), 55, sx(v), 190), text(sx(v), 208, f"{v:.2f}", 11, SOFT, "middle")]
    for label, values, color, cy in (("10 hold-outs", single, ORANGE, 90),
                                     ("5 folds de CV", folds, BLUE, 155)):
        body.append(text(170, cy + 4, label, 13, color, "end", True))
        seen: dict[float, int] = {}
        for v in values:
            key = round(float(v), 4)
            body.append(dot(sx(v), cy - 11 * seen.get(key, 0), color, 5))
            seen[key] = seen.get(key, 0) + 1
    mean = folds.mean()
    body += [line(sx(mean), 130, sx(mean), 178, INK, 2),
             text(sx(mean), 192, f"media {mean:.3f}", 11, INK, "middle"),
             text(380, 232, "Cada punto es una medición; los puntos apilados son valores repetidos.",
                  12, SOFT, "middle")]
    save(out("052", "holdout-vs-cv.svg"), 246, "Hold-out frente a validación cruzada", body)


# ── 053 ──────────────────────────────────────────────────────────────────────

def kfold_vs_temporal():
    n = 30
    body = [title("Qué filas entrenan y cuáles evalúan (30 días, 5 vueltas)")]
    for top, label, cv in ((62, "KFold barajado", KFold(5, shuffle=True, random_state=42)),
                           (222, "TimeSeriesSplit", TimeSeriesSplit(5))):
        body.append(text(110, top - 8, label, 13, bold=True))
        for r, (tr, te) in enumerate(cv.split(np.arange(n))):
            y = top + r * 24
            body.append(text(100, y + 14, f"vuelta {r + 1}", 12, anchor="end"))
            for i in range(n):
                color = BLUE if i in tr else ORANGE if i in te else "#eaeef2"
                body.append(rect(110 + i * 19.5, y, 17.5, 19, color))
    body += [rect(150, 354, 14, 14, BLUE), text(170, 366, "entrena", 12),
             rect(260, 354, 14, 14, ORANGE), text(280, 366, "evalúa", 12),
             rect(370, 354, 14, 14, "#eaeef2"), text(390, 366, "no se usa", 12),
             text(600, 366, "tiempo →", 12, SOFT)]
    save(out("053", "kfold-vs-temporal.svg"), 382, "KFold frente a TimeSeriesSplit", body)


def extrapolacion():
    rng = np.random.default_rng(42)
    t = np.arange(300)
    y = 0.5 * t + 10 * np.sin(2 * np.pi * t / 50) + rng.normal(0, 3, 300)
    tr, te = list(TimeSeriesSplit(5).split(t))[-1]
    m = RandomForestRegressor(n_estimators=100, random_state=42).fit(t[tr, None], y[tr])
    pred = m.predict(t[te, None])
    sx, sy = scale(0, 300, 70, 690), scale(-10, 170, 290, 60)
    body = [title("Último fold: el bosque no continúa la tendencia")]
    body += axes(sx, sy, [0, 50, 100, 150, 200, 250, 300], [0, 50, 100, 150], 70, 690, 290, 60)
    body += [line(sx(te[0]), 60, sx(te[0]), 290, SOFT, 1.5),
             poly([(sx(a), sy(b)) for a, b in zip(t, y)], BLUE, 1.5),
             poly([(sx(a), sy(b)) for a, b in zip(t[te], pred)], RED, 2.5),
             text(sx(te[0]) - 8, 82, "train ← | → test", 12, INK, "end")]
    body += legend(90, 60, [("serie real", BLUE), ("predicción en test", RED)])
    body.append(text(380, 328, "Horizontal: día. Vertical: valor de la serie.", 12, SOFT, "middle"))
    save(out("053", "extrapolacion.svg"), 342, "Un random forest no extrapola", body)


# ── 054 ──────────────────────────────────────────────────────────────────────

def flujo():
    body = [title("La preparación se aprende en train y se aplica en ambos")]
    body += box(20, 105, 150, 60, "Datos", "todas las filas")
    body += box(230, 55, 190, 60, "Train", "80 %", "#ddf4ff", BLUE)
    body += box(230, 175, 190, 60, "Test", "20 %", "#fff1e5", ORANGE)
    body += box(500, 55, 200, 60, "fit + transform", "aprende y entrena", "#ddf4ff", BLUE)
    body += box(500, 175, 200, 60, "transform + predict", "usa lo aprendido", "#fff1e5", ORANGE)
    body += arrow(170, 125, 228, 90) + arrow(170, 145, 228, 200)
    body += arrow(420, 85, 498, 85) + arrow(420, 205, 498, 205)
    body += arrow(600, 115, 600, 173)
    body += [text(590, 142, "medianas, escalas,", 11, SOFT, "end"),
             text(590, 158, "categorías y modelo", 11, SOFT, "end"),
             text(380, 262, "Ninguna flecha va del test hacia el fit.", 12, SOFT, "middle")]
    save(out("054", "flujo.svg"), 276, "Flujo sin leakage", body)


def estratos():
    rng = np.random.default_rng(42)
    income = rng.gamma(4.0, 1.0, 2000)
    strata = np.digitize(income, [2, 3, 4.5, 6], right=True)
    _, test = train_test_split(np.arange(2000), test_size=0.2, stratify=strata, random_state=42)
    total = np.bincount(strata) / len(strata)
    part = np.bincount(strata[test]) / len(test)
    sy = scale(0, 0.4, 260, 65)
    body = [title("Proporción de cada tramo de ingreso")]
    for v in (0, 0.1, 0.2, 0.3, 0.4):
        body += [line(70, sy(v), 690, sy(v)), text(62, sy(v) + 4, f"{v:.0%}", 11, SOFT, "end")]
    for i, name in enumerate(["hasta 2", "2 a 3", "3 a 4.5", "4.5 a 6", "más de 6"]):
        x = 90 + i * 120
        for j, (v, color) in enumerate(((total[i], BLUE), (part[i], ORANGE))):
            body += [rect(x + j * 44, sy(v), 40, 260 - sy(v), color),
                     text(x + j * 44 + 20, sy(v) - 6, f"{v * 100:.1f}", 11, color, "middle")]
        body.append(text(x + 42, 280, name, 12, anchor="middle"))
    body += legend(480, 60, [("total", BLUE), ("test", ORANGE)])
    body.append(text(380, 308, "Cifras sobre las barras en %. Datos sintéticos.", 12, SOFT, "middle"))
    save(out("054", "estratos.svg"), 322, "Split estratificado", body)


# ── 055 ──────────────────────────────────────────────────────────────────────

def cross_fitting():
    body = [title("Cross fitting: nadie usa su propia respuesta (3 folds)")]
    for r in range(3):
        y = 55 + r * 55
        body.append(text(130, y + 25, f"codificar bloque {r + 1}", 13, anchor="end"))
        for k in range(3):
            own = k == r
            x = 145 + k * 185
            body += [rect(x, y, 175, 40, "#fff1e5" if own else "#ddf4ff",
                          ORANGE if own else BLUE),
                     text(x + 87.5, y + 25,
                          "recibe el código" if own else "aporta su y al promedio", 12,
                          anchor="middle", bold=own)]
    body.append(text(380, 238, "Para el test se usan los promedios calculados con todo el train.",
                     12, SOFT, "middle"))
    save(out("055", "cross-fitting.svg"), 252, "Esquema de cross fitting", body)


def leakage():
    rng = np.random.default_rng(42)
    city = rng.integers(0, 500, 2000).reshape(-1, 1)
    y = rng.integers(0, 2, 2000)
    ctr, cte, ytr, yte = train_test_split(city, y, test_size=0.5, random_state=42)
    enc = TargetEncoder(smooth=0.001, cv=5, random_state=42)
    bad = enc.fit(ctr, ytr).transform(ctr)
    good = enc.fit_transform(ctr, ytr)
    test = enc.transform(cte)
    sy = scale(0, 1, 260, 65)
    body = [title("Predecir azar puro: AUC en train y en test")]
    for v in (0, 0.25, 0.5, 0.75, 1):
        body += [line(70, sy(v), 690, sy(v), SOFT if v == 0.5 else GRID),
                 text(62, sy(v) + 4, f"{v:.2f}", 11, SOFT, "end")]
    for i, (name, train) in enumerate((("fit + transform", bad), ("fit_transform", good))):
        m = LogisticRegression().fit(train, ytr)
        values = (roc_auc_score(ytr, m.predict_proba(train)[:, 1]),
                  roc_auc_score(yte, m.predict_proba(test)[:, 1]))
        x = 150 + i * 300
        for j, (v, color) in enumerate(zip(values, (BLUE, ORANGE))):
            body += [rect(x + j * 74, sy(v), 66, 260 - sy(v), color),
                     text(x + j * 74 + 33, sy(v) - 6, f"{v:.3f}", 12, color, "middle", True)]
        body.append(text(x + 70, 280, name, 13, anchor="middle", bold=True))
    body += legend(540, 60, [("train", BLUE), ("test", ORANGE)])
    body.append(text(380, 308, "La línea oscura en 0.50 es el azar.", 12, SOFT, "middle"))
    save(out("055", "leakage.svg"), 322, "Leakage en target encoding", body)


def imputacion():
    rng = np.random.default_rng(0)
    a = rng.normal(0, 1, 1000)
    b = 2 * a + rng.normal(0, 0.5, 1000)
    holes = rng.random(1000) < 0.3
    broken = np.c_[a, b]
    broken[holes, 1] = np.nan
    body = [title("Valores observados (gris) e imputados (color)")]
    for i, (label, imputer, color) in enumerate((
            ("media", SimpleImputer(), RED),
            ("imputador iterativo", IterativeImputer(random_state=0), GREEN))):
        left = 30 + i * 360
        sx, sy = scale(-3.5, 3.5, left, left + 330), scale(-8, 8, 300, 65)
        filled = imputer.fit_transform(broken)[:, 1]
        body.append(rect(left, 65, 330, 235, "none", GRID))
        for mask, c, step in ((~holes, "#afb8c1", 3), (holes, color, 2)):
            body += [dot(sx(u), sy(v), c, 2) for u, v in
                     list(zip(a[mask], filled[mask]))[::step]
                     if -3.5 < u < 3.5 and -8 < v < 8]
        body.append(text(left + 165, 52, label, 13, color, "middle", True))
    body.append(text(380, 325, "Horizontal: columna a. Vertical: columna b. Se muestra una parte "
                     "de los puntos.", 12, SOFT, "middle"))
    save(out("055", "imputacion.svg"), 340, "Imputación con media frente a iterativa", body)


# ── 056 ──────────────────────────────────────────────────────────────────────

CV10 = KFold(n_splits=10, shuffle=True, random_state=42)


def models():
    return (("lineal", LinearRegression(), BLUE),
            ("random forest", RandomForestRegressor(n_estimators=100, random_state=42), ORANGE))


def folds_pareados():
    x, y = load_diabetes(return_X_y=True)
    sx, sy = scale(1, 10, 90, 670), scale(45, 70, 270, 65)
    body = [title("RMSE en los mismos diez folds")]
    body += axes(sx, sy, range(1, 11), [45, 50, 55, 60, 65, 70], 70, 690, 270, 65)
    for _, model, color in models():
        s = -cross_val_score(model, x, y, cv=CV10, scoring="neg_root_mean_squared_error")
        pts = [(sx(i + 1), sy(v)) for i, v in enumerate(s)]
        body.append(poly(pts, color, 2))
        body += [dot(a, b, color) for a, b in pts]
    body += legend(90, 52, [("lineal", BLUE), ("random forest", ORANGE)])
    body.append(text(380, 308, "Horizontal: fold. Vertical: RMSE (menor es mejor; "
                     "el eje no empieza en cero).", 12, SOFT, "middle"))
    save(out("056", "folds-pareados.svg"), 322, "Comparación fold a fold", body)


def curvas():
    x, y = load_diabetes(return_X_y=True)
    body = [title("Learning curves: error según filas de entrenamiento")]
    for i, (name, model, _) in enumerate(models()):
        left = 60 + i * 350
        sx, sy = scale(0, 420, left, left + 290), scale(0, 70, 260, 70)
        sizes, tr, va = learning_curve(model, x, y, cv=CV10,
                                       train_sizes=[0.15, 0.25, 0.4, 0.6, 0.8, 1.0],
                                       scoring="neg_root_mean_squared_error",
                                       shuffle=True, random_state=42)
        body += axes(sx, sy, [0, 200, 400], [0, 20, 40, 60], left, left + 290, 260, 70)
        for scores, color in ((va, RED), (tr, BLUE)):
            pts = [(sx(n), sy(v)) for n, v in zip(sizes, -scores.mean(axis=1))]
            body.append(poly(pts, color, 2))
            body += [dot(a, b, color, 3) for a, b in pts]
        body.append(text(left + 145, 56, name, 13, anchor="middle", bold=True))
    body += legend(260, 303, [("validación", RED), ("train", BLUE)])
    body.append(text(380, 328, "Horizontal: filas de train. Vertical: RMSE.", 12, SOFT, "middle"))
    save(out("056", "curvas.svg"), 342, "Curvas de aprendizaje", body)


def main() -> None:
    for draw in (instancia_vs_modelo, online_vs_batch, capacidad, mas_datos, particiones,
                 holdout_vs_cv, kfold_vs_temporal, extrapolacion, flujo, estratos,
                 cross_fitting, leakage, imputacion, folds_pareados, curvas):
        draw()
    print("SVG de las clases 050 a 056 generados")


if __name__ == "__main__":
    main()
