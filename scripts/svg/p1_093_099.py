"""Genera los SVG de las explicaciones de las clases 093 a 099 (Parte 1).

Uso:  python scripts/svg/p1_093_099.py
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
    dot,
    line,
    poly,
    rect,
    save,
    text,
)
from scipy.cluster.hierarchy import linkage  # noqa: E402
from sklearn.cluster import DBSCAN, HDBSCAN, AgglomerativeClustering, KMeans  # noqa: E402
from sklearn.datasets import load_digits, make_blobs, make_moons, make_swiss_roll  # noqa: E402
from sklearn.decomposition import PCA  # noqa: E402
from sklearn.ensemble import IsolationForest  # noqa: E402
from sklearn.manifold import TSNE, Isomap, LocallyLinearEmbedding  # noqa: E402
from sklearn.metrics import silhouette_score  # noqa: E402
from sklearn.mixture import GaussianMixture  # noqa: E402
from sklearn.neighbors import LocalOutlierFactor, NearestNeighbors  # noqa: E402

PALETTE = [BLUE, ORANGE, GREEN, RED, "#8250df", "#bf3989", "#7d4e00", "#1b7c83",
           "#4d5b00", "#57606a"]


def out(number: int, name: str) -> Path:
    return next(ROOT.glob(f"{number:03d}-*")) / "img" / name


def title(s: str) -> str:
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def note(y: float, s: str) -> str:
    return text(W / 2, y, s, 12, SOFT, "middle")


def label(x: float, y: float, s: str, color: str = INK) -> str:
    return text(x, y, s, 13, color, "middle", True)


def fit_box(points, left, top, width, height, equal=False):
    """Coordenadas de pantalla para una nube de puntos dentro de una caja."""
    p = np.asarray(points, dtype=float)
    lo, hi = p.min(axis=0), p.max(axis=0)
    span = np.where(hi > lo, hi - lo, 1.0)
    scale = np.array([width, height]) / span
    if equal:
        scale[:] = scale.min()
    mid = (lo + hi) / 2
    center = np.array([left + width / 2, top + height / 2])
    return (p - mid) * scale * np.array([1, -1]) + center


def scatter(points, colors, r=2.5):
    return [dot(x, y, c, r) for (x, y), c in zip(points, colors)]


def ring(x, y, r, color, width=1.2):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="none" '
            f'stroke="{color}" stroke-width="{width}"/>')


# ── 093 ──────────────────────────────────────────────────────────────────────

def svg_pesos() -> None:
    body = [title("Los pesos no cambian al mover y escalar el vecindario")]
    rows = [(90, "Original", ["1", "3", "4"]), (185, "Transformado con 10 + 5x", ["15", "25", "30"])]
    for y, name, (a, p, b) in rows:
        xa, xp, xb = 160, 440, 580
        body += [text(30, y - 30, name, 13, bold=True), line(120, y, 620, y, SOFT, 1.5),
                 dot(xa, y, BLUE, 7), dot(xb, y, BLUE, 7), dot(xp, y, ORANGE, 7),
                 text(xa, y + 24, f"vecino {a}", 12, BLUE, "middle"),
                 text(xb, y + 24, f"vecino {b}", 12, BLUE, "middle"),
                 text(xp, y + 24, f"punto {p}", 12, ORANGE, "middle"),
                 text((xa + xp) / 2, y - 10, "peso del primer vecino: 1/3", 12, SOFT, "middle"),
                 text(600, y - 10, "segundo: 2/3", 12, SOFT, "middle")]
    body.append(note(240, "El vecino más cercano al punto recibe más peso. La misma receta sirve en ambos."))
    save(out(93, "pesos-locales.svg"), 258, "Pesos de reconstrucción local", body)


def heat(values) -> list[str]:
    v = (values - values.min()) / (values.max() - values.min())
    return [f"#{int(20 + 200 * a):02x}{int(100 + 15 * a):02x}{int(210 - 180 * a):02x}" for a in v]


def svg_desenrollar() -> None:
    X, t = make_swiss_roll(n_samples=1000, noise=0.05, random_state=42)
    lle = LocallyLinearEmbedding(n_neighbors=10, n_components=2, eigen_solver="dense")
    panels = [("Original visto de costado", X[:, [0, 2]]),
              ("PCA a 2D", PCA(n_components=2).fit_transform(X)),
              ("LLE a 2D", lle.fit_transform(X))]
    body = [title("Swiss roll: proyectar no es lo mismo que desenrollar")]
    for i, (name, Z) in enumerate(panels):
        left = 20 + i * 235
        body += [label(left + 105, 52, name), rect(left, 65, 210, 200, "none", GRID),
                 *scatter(fit_box(Z, left + 10, 75, 190, 180), heat(t), 1.8)]
    body.append(note(290, "El color indica la posición a lo largo del rollo (azul: inicio, naranja: final)."))
    save(out(93, "desenrollar.svg"), 305, "Swiss roll con PCA y con LLE", body)


# ── 094 ──────────────────────────────────────────────────────────────────────

def svg_geodesica() -> None:
    U = [(0, 2), (0, 1), (0, 0), (1, 0), (2, 0), (2, 1), (2, 2)]
    pts = [(260 + 100 * x, 270 - 100 * y) for x, y in U]
    body = [title("Dos formas de medir la distancia entre las puntas de la U"),
            poly(pts, GREEN, 3), line(*pts[0], *pts[-1], RED, 2)]
    body += [dot(x, y, INK, 7) for x, y in pts]
    body += [text(360, 58, "recta (euclídea): 2", 13, RED, "middle", True),
             text(480, 180, "por los vecinos", 13, GREEN, bold=True),
             text(480, 198, "(geodésica): 6", 13, GREEN, bold=True),
             note(305, "Cada tramo entre vecinos mide 1.")]
    save(out(94, "geodesica.svg"), 320, "Distancia euclídea y geodésica", body)


def svg_mapas() -> None:
    X, y = load_digits(return_X_y=True)
    X, y = X[:600], y[:600]
    panels = [("PCA", PCA(n_components=2)), ("Isomap", Isomap(n_neighbors=10)),
              ("t-SNE", TSNE(perplexity=30, random_state=42))]
    body = [title("Los mismos 600 dígitos, tres mapas")]
    for i, (name, model) in enumerate(panels):
        left = 20 + i * 235
        Z = model.fit_transform(X)
        body += [label(left + 105, 52, name), rect(left, 65, 210, 210, "none", GRID),
                 *scatter(fit_box(Z, left + 10, 75, 190, 190), [PALETTE[d] for d in y], 2)]
    for d in range(10):
        body += [dot(215 + d * 32, 297, PALETTE[d], 5), text(224 + d * 32, 301, str(d), 12)]
    body.append(text(200, 301, "Dígito:", 12, SOFT, "end"))
    save(out(94, "tres-mapas.svg"), 318, "Dígitos con PCA, Isomap y t-SNE", body)


# ── 095 ──────────────────────────────────────────────────────────────────────

def svg_lloyd() -> None:
    P = np.array([1, 2, 3, 8, 9, 10], dtype=float)
    centers = np.array([1.0, 2.0])
    states = [("Inicio: centros en 1 y 2", centers)]
    for name in ("Tras el paso 1: centros 1 y 6.4", "Tras el paso 2: centros 2 y 9"):
        g = np.argmin(np.abs(P[:, None] - centers), axis=1)
        centers = np.array([P[g == j].mean() for j in (0, 1)])
        states.append((name, centers))
    body = [title("K-Means en una recta: asignar y promediar")]
    for i, (name, c) in enumerate(states):
        y = 85 + i * 80
        g = np.argmin(np.abs(P[:, None] - c), axis=1)
        sx = lambda v: 80 + v * 56  # noqa: E731
        body += [text(30, y - 30, name, 13, bold=True), line(80, y, 660, y, SOFT)]
        for v, k in zip(P, g):
            body += [dot(sx(v), y, [BLUE, ORANGE][k], 7),
                     text(sx(v), y + 28, f"{v:.0f}", 12, SOFT, "middle")]
        for k, v in enumerate(c):
            body += [rect(sx(v) - 3, y - 18, 6, 36, [BLUE, ORANGE][k])]
    body.append(note(300, "Barras: centroides. El color de cada punto es el centro más cercano en ese momento."))
    save(out(95, "lloyd.svg"), 316, "Iteraciones de K-Means", body)


def curve(left, ks, values, color, name, fmt):
    lo, hi = min(values), max(values)
    pts = [(left + 20 + i * 38, 240 - (v - lo) / (hi - lo) * 160) for i, v in enumerate(values)]
    body = [label(left + 155, 52, name), line(left, 255, left + 310, 255, SOFT),
            poly(pts, color, 2)]
    body += [dot(x, y, color) for x, y in pts]
    body += [text(x, 272, str(k), 12, SOFT, "middle") for k, (x, _) in zip(ks, pts)]
    body += [text(pts[i][0] + 6, pts[i][1] - 9, f"K={ks[i]}: {fmt.format(values[i])}", 11, INK)
             for i in ({2, 3} if "Silhouette" in name else {3})]
    return body


def svg_elegir_k() -> None:
    X, _ = make_blobs(n_samples=2000, centers=5, cluster_std=0.8, random_state=42)
    ks = list(range(2, 10))
    models = [KMeans(k, n_init=10, random_state=42).fit(X) for k in ks]
    sil = [float(silhouette_score(X, m.labels_)) for m in models]
    body = [title("Dos pistas para elegir K")]
    body += curve(25, ks, [m.inertia_ for m in models], BLUE, "Inercia (buscar el codo)", "{:.0f}")
    body += curve(385, ks, sil, GREEN, "Silhouette (más alto es mejor)", "{:.3f}")
    body.append(note(298, "Horizontal: cantidad de clusters K. Cada panel tiene su escala."))
    save(out(95, "elegir-k.svg"), 312, "Inercia y silhouette según K", body)


# ── 096 ──────────────────────────────────────────────────────────────────────

def svg_tipos() -> None:
    sx = lambda v: 60 + (v - 0.4) * 125  # noqa: E731
    body = [title("eps = 0.6 y min_samples = 3"), line(60, 170, 660, 170, SOFT)]
    for c in (1.5, 2.0):
        body.append(ring(sx(c), 170, 0.6 * 125, GREEN))
    for v, kind, color in [(1, "border", ORANGE), (1.5, "core", GREEN), (2, "core", GREEN),
                           (2.5, "border", ORANGE), (5, "ruido", RED)]:
        body += [dot(sx(v), 170, color, 8), text(sx(v), 265, f"{v:g}", 13, anchor="middle"),
                 text(sx(v), 283, kind, 12, color, "middle", True)]
    body.append(note(312, "Los círculos muestran el radio eps de los dos puntos core."))
    save(out(96, "tipos-de-punto.svg"), 326, "Puntos core, border y ruido", body)


def svg_kdist() -> None:
    X, _ = make_moons(300, noise=0.05, random_state=42)
    d = np.sort(NearestNeighbors(n_neighbors=5).fit(X).kneighbors(X)[0][:, -1])
    sx = lambda i: 80 + i / 299 * 590  # noqa: E731
    sy = lambda v: 260 - v / 0.22 * 200  # noqa: E731
    body = [title("Distancia al quinto vecino, ordenada"), line(80, 260, 670, 260, SOFT),
            line(80, 55, 80, 260, SOFT), poly([(sx(i), sy(v)) for i, v in enumerate(d)], BLUE),
            line(80, sy(0.2), 670, sy(0.2), RED, 1.5),
            text(95, sy(0.2) - 8, "eps = 0.2", 12, RED, bold=True)]
    body += [text(72, sy(v) + 4, f"{v:.2f}", 11, SOFT, "end") for v in (0, 0.05, 0.1, 0.15, 0.2)]
    body.append(note(285, "Horizontal: los 300 puntos, de menor a mayor distancia."))
    save(out(96, "k-distancia.svg"), 300, "Curva de distancia al quinto vecino", body)


def svg_densidades() -> None:
    rng = np.random.default_rng(42)
    M = np.vstack([rng.normal([0, 0], 0.15, (200, 2)), rng.normal([1.2, 0], 0.15, (200, 2)),
                   rng.normal([6, 0], 1.2, (200, 2))])
    panels = [("DBSCAN, eps = 0.3", DBSCAN(eps=0.3, min_samples=5).fit_predict(M)),
              ("DBSCAN, eps = 0.4", DBSCAN(eps=0.4, min_samples=5).fit_predict(M)),
              ("HDBSCAN", HDBSCAN(min_cluster_size=20, copy=True).fit_predict(M))]
    body = [title("Densidades mixtas: un solo eps no alcanza")]
    for i, (name, lab) in enumerate(panels):
        left = 20 + i * 235
        colors = [GRID if k < 0 else PALETTE[k % 9] for k in lab]
        body += [label(left + 105, 52, name), rect(left, 65, 210, 180, "none", GRID),
                 *scatter(fit_box(M, left + 8, 75, 194, 160, equal=True), colors, 2),
                 text(left + 105, 265, f"{lab.max() + 1} clusters, {(lab < 0).sum()} de ruido",
                      12, SOFT, "middle")]
    body.append(note(290, "Cada color es un cluster; gris claro es ruido. Los colores pueden repetirse."))
    save(out(96, "densidades.svg"), 305, "DBSCAN frente a HDBSCAN", body)


# ── 097 ──────────────────────────────────────────────────────────────────────

def svg_dendrograma() -> None:
    P = np.array([[0], [1], [4], [6], [13]], dtype=float)
    Z = linkage(P, method="single")
    sy = lambda h: 270 - h / 8 * 210  # noqa: E731
    nodes = {i: (130 + i * 120, 0.0) for i in range(5)}
    body = [title("Dendrograma con single linkage"), line(80, 55, 80, 270, SOFT)]
    body += [text(70, sy(h) + 4, str(h), 12, SOFT, "end") for h in (0, 1, 2, 3, 7)]
    for k, (a, b, h, _) in enumerate(Z):
        (xa, ha), (xb, hb) = nodes[int(a)], nodes[int(b)]
        body.append(poly([(xa, sy(ha)), (xa, sy(h)), (xb, sy(h)), (xb, sy(hb))], BLUE, 2))
        nodes[5 + k] = ((xa + xb) / 2, h)
    body += [text(130 + i * 120, 290, f"{v:.0f}", 13, anchor="middle") for i, v in enumerate(P[:, 0])]
    body += [line(80, sy(2.5), 670, sy(2.5), RED, 1.5),
             text(622, sy(2.5) - 24, "corte en 2.5:", 12, RED, bold=True),
             text(622, sy(2.5) - 8, "3 grupos", 12, RED, bold=True),
             note(315, "Vertical: distancia a la que se fusionan. Abajo: valor de cada punto.")]
    save(out(97, "dendrograma.svg"), 330, "Dendrograma de cinco puntos", body)


def svg_lunas() -> None:
    X, _ = make_moons(300, noise=0.05, random_state=42)
    body = [title("Mismo algoritmo jerárquico, distinto linkage")]
    for i, (method, name) in enumerate([("ward", "ward: corta las lunas"),
                                        ("single", "single: sigue cada curva")]):
        left = 30 + i * 340
        lab = AgglomerativeClustering(2, linkage=method).fit_predict(X)
        body += [label(left + 160, 52, name), rect(left, 65, 320, 200, "none", GRID),
                 *scatter(fit_box(X, left + 15, 80, 290, 170), [[BLUE, ORANGE][k] for k in lab])]
    save(out(97, "lunas-linkage.svg"), 282, "Ward y single sobre dos lunas", body)


# ── 098 ──────────────────────────────────────────────────────────────────────

def svg_responsabilidades() -> None:
    grid = np.linspace(-1, 11, 200)

    def weighted(x, mu, s):
        return 0.5 * np.exp(-((x - mu) ** 2) / (2 * s * s)) / (s * np.sqrt(2 * np.pi))

    sx = lambda v: 60 + (v + 1) / 12 * 600  # noqa: E731
    sy = lambda v: 260 - v / 0.22 * 200  # noqa: E731
    body = [title("¿De qué componente es x = 3?"), line(60, 260, 660, 260, SOFT),
            line(sx(3), 55, sx(3), 260, INK, 1)]
    for mu, s, color in [(2, 1, BLUE), (6, 2, ORANGE)]:
        body += [poly([(sx(v), sy(weighted(v, mu, s))) for v in grid], color),
                 dot(sx(3), sy(weighted(3, mu, s)), color, 5)]
    body += [text(sx(3) + 14, sy(0.121) + 4, "A: aporte 0.121, responsabilidad 0.79", 12, BLUE),
             text(sx(8.5), sy(0.17), "B: aporte en x = 3: 0.032", 12, ORANGE, "middle"),
             text(sx(8.5), sy(0.17) + 18, "responsabilidad 0.21", 12, ORANGE, "middle")]
    body += [text(sx(v), 278, str(v), 12, SOFT, "middle") for v in (0, 2, 3, 6, 10)]
    body.append(note(300, "Curvas: peso por densidad de cada gaussiana."))
    save(out(98, "responsabilidades.svg"), 314, "Responsabilidades en una mezcla", body)


def mixture_data():
    rng = np.random.default_rng(42)
    return np.vstack([rng.multivariate_normal([0, 0], [[3, 2.6], [2.6, 3]], 300),
                      rng.multivariate_normal([2.5, -1.5], [[0.4, 0], [0, 0.4]], 200)])


def svg_formas() -> None:
    G = mixture_data()
    km = KMeans(2, n_init=10, random_state=42).fit_predict(G)
    gm = GaussianMixture(2, n_init=5, random_state=42).fit(G)
    body = [title("K-Means frente a un GMM con covarianza full")]
    lo, hi = G.min(axis=0), G.max(axis=0)
    k = min(300 / (hi - lo)[0], 240 / (hi - lo)[1])
    for i, (name, lab) in enumerate([("K-Means", km), ("GMM full (elipses a 2 desvíos)", gm.predict(G))]):
        left = 30 + i * 340

        def screen(p, left=left):
            return (p - (lo + hi) / 2) * k * np.array([1, -1]) + np.array([left + 160, 195])

        body += [label(left + 160, 52, name), rect(left, 65, 320, 260, "none", GRID),
                 *scatter(screen(G), [[BLUE, ORANGE][c] for c in lab], 2)]
        if i == 1:
            t = np.linspace(0, 2 * np.pi, 80)
            for mean, cov in zip(gm.means_, gm.covariances_):
                vals, vecs = np.linalg.eigh(cov)
                ell = mean + (vecs @ (2 * np.sqrt(vals)[:, None] * np.c_[np.cos(t), np.sin(t)].T)).T
                shown = np.clip(screen(ell), [left, 65], [left + 320, 325])
                body.append(poly(shown, INK, 1.5))
    save(out(98, "formas.svg"), 340, "Grupos con K-Means y con GMM", body)


def svg_bic() -> None:
    G = mixture_data()
    models = [GaussianMixture(k, n_init=5, random_state=42).fit(G) for k in range(1, 7)]
    bic, aic = [m.bic(G) for m in models], [m.aic(G) for m in models]
    lo, hi = min(aic), max(bic)
    sx = lambda i: 110 + i * 100  # noqa: E731
    sy = lambda v: 245 - (v - lo) / (hi - lo) * 180  # noqa: E731
    body = [title("BIC y AIC: el mínimo está en 2 componentes"), line(80, 258, 650, 258, SOFT),
            line(80, 55, 80, 258, SOFT)]
    for values, color in [(bic, BLUE), (aic, ORANGE)]:
        pts = [(sx(i), sy(v)) for i, v in enumerate(values)]
        body += [poly(pts, color), *[dot(x, y, color) for x, y in pts]]
    body += [text(sx(i), 275, str(i + 1), 12, SOFT, "middle") for i in range(6)]
    body += [text(72, sy(v) + 4, f"{v:.0f}", 11, SOFT, "end") for v in (lo, hi)]
    body += [text(450, 80, "BIC", 13, BLUE, bold=True), text(510, 80, "AIC", 13, ORANGE, bold=True),
             note(298, "Horizontal: cantidad de componentes. Menor es mejor.")]
    save(out(98, "bic-aic.svg"), 312, "BIC y AIC según componentes", body)


# ── 099 ──────────────────────────────────────────────────────────────────────

def svg_aislamiento() -> None:
    sx = lambda v: 60 + (v - 1) / 19 * 600  # noqa: E731
    body = [title("¿Dónde cae un corte al azar entre 1 y 20?"),
            rect(sx(4), 80, sx(20) - sx(4), 50, "#ddf4ff"),
            rect(sx(1), 80, sx(2) - sx(1), 50, "#fff1e5"), line(60, 105, 660, 105, SOFT, 1.5)]
    for v in (1, 2, 3, 4, 20):
        body += [dot(sx(v), 105, RED if v == 20 else INK, 6),
                 text(sx(v), 152, str(v), 13, anchor="middle")]
    body += [text(sx(12), 70, "aísla al 20: probabilidad 16/19 = 0.84", 13, BLUE, "middle", True),
             text(40, 62, "aísla al 1: 1/19 = 0.05", 13, ORANGE, bold=True),
             *arrow(60, 66, sx(1.5), 86),
             note(182, "Un punto alejado suele quedar solo con muy pocos cortes.")]
    save(out(99, "aislamiento.svg"), 196, "Aislamiento con un corte al azar", body)


def anomaly_data():
    rng = np.random.default_rng(42)
    normal = np.vstack([rng.normal([0, 0], 0.3, (200, 2)), rng.normal([6, 6], 1.5, (200, 2))])
    return np.vstack([normal, rng.uniform(-4, 11, (20, 2)), [[1.4, 1.4]]])


def svg_quien_marca() -> None:
    X = anomaly_data()
    scores = [("Isolation Forest", -IsolationForest(random_state=42).fit(X).score_samples(X)),
              ("LOF", -LocalOutlierFactor(n_neighbors=20).fit(X).negative_outlier_factor_)]
    body = [title("Los 21 puntos más sospechosos según cada método")]
    for i, (name, s) in enumerate(scores):
        left = 30 + i * 340
        pts = fit_box(X, left + 12, 77, 296, 276, equal=True)
        top = set(np.argsort(-s)[:21].tolist())
        body += [label(left + 160, 52, name), rect(left, 65, 320, 300, "none", GRID)]
        body += [dot(x, y, RED if j in top else SOFT, 3.5 if j in top else 1.8)
                 for j, (x, y) in enumerate(pts)]
        body.append(ring(*pts[420], 9, BLUE, 2))
    body.append(note(388, "Rojo: marcado. Anillo azul: la anomalía local."))
    save(out(99, "quien-marca-que.svg"), 402, "Puntos marcados por dos detectores", body)


def svg_umbral() -> None:
    X = anomaly_data()
    s = -IsolationForest(random_state=42).fit(X).score_samples(X)
    cut = -IsolationForest(contamination=0.05, random_state=42).fit(X).offset_
    counts, edges = np.histogram(s, bins=30)
    sx = lambda v: 60 + (v - edges[0]) / (edges[-1] - edges[0]) * 600  # noqa: E731
    body = [title("Puntajes de Isolation Forest y umbral del 5 %"), line(60, 260, 660, 260, SOFT)]
    for c, a, b in zip(counts, edges[:-1], edges[1:]):
        h = c / counts.max() * 190
        body.append(rect(sx(a), 260 - h, sx(b) - sx(a) - 2, h, RED if a >= cut else BLUE))
    body += [line(sx(cut), 55, sx(cut), 260, INK, 1.5),
             text(sx(cut) + 8, 70, f"umbral {cut:.2f}", 12, INK, bold=True)]
    body += [text(sx(v), 278, f"{v:.2f}", 11, SOFT, "middle") for v in (edges[0], cut, edges[-1])]
    body.append(note(300, "Horizontal: puntaje (más alto, más anómalo). Vertical: cantidad de filas."))
    save(out(99, "umbral.svg"), 314, "Distribución de puntajes y umbral", body)


if __name__ == "__main__":
    for draw in (svg_pesos, svg_desenrollar, svg_geodesica, svg_mapas, svg_lloyd, svg_elegir_k,
                 svg_tipos, svg_kdist, svg_densidades, svg_dendrograma, svg_lunas,
                 svg_responsabilidades, svg_formas, svg_bic, svg_aislamiento,
                 svg_quien_marca, svg_umbral):
        draw()
