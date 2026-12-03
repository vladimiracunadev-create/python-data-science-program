"""Genera los SVG de las clases 216-222 (parte 6).

Uso:  python scripts/svg/p6_216_222.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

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
    box,
    dot,
    line,
    poly,
    rect,
    save,
    text,
)

ROOT = Path(__file__).resolve().parents[2] / "classes" / "parte-6-sistemas-de-recomendacion"


def emit(number, name, height, heading, body, footer):
    path = next(ROOT.glob(f"{number}-*")) / "img" / name
    head = text(W / 2, 26, heading, 16, anchor="middle", bold=True)
    foot = text(W / 2, height - 14, footer, 12, SOFT, "middle")
    save(path, height, heading, [head, *body, foot])


def datos(seed=0, n_users=300, n_items=100, n_grupos=5):
    """Mismos datos sintéticos que usan los bloques de las clases."""
    rng = np.random.default_rng(seed)
    gu = rng.integers(0, n_grupos, n_users)
    gi = rng.integers(0, n_grupos, n_items)
    pop = 1 / np.arange(1, n_items + 1) ** 0.5
    R = np.zeros((n_users, n_items))
    test = np.zeros(n_users, dtype=int)
    for u in range(n_users):
        p = pop * np.where(gi == gu[u], 8, 1)
        vistos = rng.choice(n_items, 13, replace=False, p=p / p.sum())
        R[u, vistos[:-1]] = 1
        test[u] = vistos[-1]
    return R, test, gi


R, TEST, GI = datos()


def top10(scores, train):
    scores = np.where(train > 0, -np.inf, scores)
    return np.argsort(-scores, axis=1, kind="stable")[:, :10]


def hit(scores):
    return float((top10(scores, R) == TEST[:, None]).any(axis=1).mean())


def chart(xlabels, series, ymax, top=60, bottom=250):
    """Líneas sobre un eje x categórico; series = [(nombre, valores, color)]."""
    def sx(i):
        return 90 + i * 560 / (len(xlabels) - 1)

    def sy(v):
        return bottom - v / ymax * (bottom - top)

    body = []
    for tick in np.linspace(0, ymax, 5):
        body += [line(80, sy(tick), 660, sy(tick)), text(72, sy(tick) + 4, f"{tick:.2f}", 11, SOFT, "end")]
    body += [text(sx(i), bottom + 20, str(label), 12, anchor="middle") for i, label in enumerate(xlabels)]
    for j, (name, values, color) in enumerate(series):
        points = [(sx(i), sy(v)) for i, v in enumerate(values)]
        body.append(poly(points, color, 2.5))
        body += [dot(x, y, color) for x, y in points]
        lx = 90 + j * 200
        body += [rect(lx, bottom + 34, 14, 10, color), text(lx + 20, bottom + 44, name, 12)]
    return body


def grid(values, left, top, rows, cols, cw=46, ch=32):
    out = [text(left + j * cw + cw / 2, top - 8, c, 12, anchor="middle", bold=True) for j, c in enumerate(cols)]
    for i, r in enumerate(rows):
        out.append(text(left - 8, top + i * ch + 21, r, 12, anchor="end", bold=True))
        for j in range(len(cols)):
            v = values[i, j]
            fill = "#ffffff" if v == 0 else ("#b6d4fe" if v >= 0.99 else "#dbeafe")
            out += [rect(left + j * cw, top + i * ch, cw, ch, fill, GRID),
                    text(left + j * cw + cw / 2, top + i * ch + 21, f"{v:.2g}", 12, anchor="middle")]
    return out


def flow(blocks, y, w=150, gap=32):
    left = (W - len(blocks) * w - (len(blocks) - 1) * gap) / 2
    out = []
    for i, (name, sub) in enumerate(blocks):
        x = left + i * (w + gap)
        out += box(x, y, w, 56, name, sub)
        if i:
            out += arrow(x - gap + 2, y + 28, x - 2, y + 28)
    return out


def svg_216():
    A = np.array([[1, 1, 0, 0], [1, 1, 1, 0], [0, 0, 1, 1], [1, 0, 0, 0]], float)
    items = list("ABCD")
    body = [text(172, 58, "Interacciones", 13, SOFT, "middle"),
            text(522, 58, "Coseno entre columnas", 13, SOFT, "middle"),
            *grid(A, 80, 90, ["U1", "U2", "U3", "U4"], items),
            *grid(np.round(cosine_similarity(A.T), 2), 430, 90, items, items),
            *arrow(290, 154, 385, 154)]
    emit("216", "matriz-similitud.svg", 260, "De la matriz usuario-ítem a las similitudes", body,
         "A y B comparten dos usuarios, por eso su similitud es la mayor fuera de la diagonal.")

    def keep(S, k):
        S = S.copy()
        np.fill_diagonal(S, 0)
        np.put_along_axis(S, np.argsort(-S, axis=1)[:, k:], 0, axis=1)
        return S

    ks = [5, 20, 50]
    item = [hit(R @ keep(cosine_similarity(R.T), k).T) for k in ks]
    user = [hit(keep(cosine_similarity(R), k) @ R) for k in ks]
    pop = [hit(np.tile(R.sum(0), (len(R), 1)))] * len(ks)
    emit("216", "vecinos.svg", 330, "Hit rate@10 según la cantidad de vecinos",
         chart(ks, [("Item-based", item, BLUE), ("User-based", user, GREEN), ("Popularidad", pop, ORANGE)], 0.5),
         "Eje horizontal: vecinos k. Datos sintéticos, un ítem escondido por usuario.")


def als(k, lam=1.0, alpha=1.0, vueltas=15):
    rng = np.random.default_rng(0)
    P = rng.normal(0, 0.1, (R.shape[0], k))
    Q = rng.normal(0, 0.1, (R.shape[1], k))
    C = 1 + alpha * R

    def solve(F, C_, Y):
        return np.array([np.linalg.solve((F.T * c) @ F + lam * np.eye(k), (F.T * c) @ y)
                         for c, y in zip(C_, Y)])

    for _ in range(vueltas):
        P = solve(Q, C, R)
        Q = solve(P, C.T, R.T)
    return P @ Q.T


def svg_217():
    body = [rect(70, 70, 190, 150, "#dbeafe", SOFT), text(165, 140, "R", 20, anchor="middle", bold=True),
            text(165, 165, "usuarios × ítems", 12, SOFT, "middle"),
            text(300, 150, "≈", 26, anchor="middle"),
            rect(345, 70, 60, 150, "#dcfce7", SOFT), text(375, 140, "P", 20, anchor="middle", bold=True),
            text(375, 242, "usuarios × k", 12, SOFT, "middle"),
            text(440, 150, "×", 22, anchor="middle"),
            rect(475, 70, 190, 60, "#ffedd5", SOFT), text(570, 106, "Qᵀ", 20, anchor="middle", bold=True),
            text(570, 150, "k × ítems", 12, SOFT, "middle")]
    emit("217", "factorizacion.svg", 280, "Factorización de la matriz de interacciones", body,
         "Cada puntaje es el producto punto entre una fila de P y una columna de Qᵀ.")
    ks = [2, 5, 10, 30]
    preds = [als(k) for k in ks]
    error = [float((((p - R) ** 2) * R).sum() / R.sum()) for p in preds]
    emit("217", "elegir-k.svg", 330, "Más factores: mejor ajuste, no mejor recomendación",
         chart(ks, [("Error sobre lo visto", error, ORANGE), ("Hit rate@10", [hit(p) for p in preds], BLUE)], 0.6),
         "Eje horizontal: cantidad de factores k. ALS implícito sobre datos sintéticos.")


def svg_218():
    body = flow([("Descripciones", "texto de cada ítem"), ("TF-IDF", "vector por ítem"),
                 ("Perfil", "promedio de lo visto"), ("Ranking", "coseno y top-N")], 70)
    emit("218", "flujo-contenido.svg", 180, "Recorrido de un recomendador por contenido", body,
         "No interviene ninguna interacción de otros usuarios.")
    docs = ["robot espacial nave galaxia", "nave galaxia batalla espacial",
            "chef cocina receta restaurante", "receta cocina familia",
            "robot chef cocina espacial", "batalla galaxia robot"]
    X = TfidfVectorizer().fit_transform(docs)
    nota = np.array([5.0, 4.0])
    perfil = nota @ X[[0, 1]].toarray() / nota.sum()
    s = cosine_similarity(perfil[None, :], X).ravel()
    body = []
    for i, (name, j) in enumerate([("Estreno", 5), ("Robot chef", 4), ("Cocina A", 2), ("Cocina B", 3)]):
        y = 60 + i * 40
        width = float(s[j]) * 400
        body += [text(170, y + 17, name, 13, anchor="end"), rect(180, y, width, 24, BLUE),
                 text(188 + width, y + 17, f"{s[j]:.3f}", 12)]
    emit("218", "puntajes-perfil.svg", 260, "Similitud de cada ítem no visto con el perfil", body,
         "El usuario vio Nave A (nota 5) y Nave B (nota 4).")


def svg_219():
    body = []
    rows = [("Ponderada", [("CF y CB", "puntúan todo"), ("Suma con α", "una lista")]),
            ("Switching", [("¿Ítem frío?", "regla"), ("CB o CF", "uno por caso")]),
            ("Cascada", [("CF", "elige candidatos"), ("Segunda señal", "reordena")])]
    for i, (name, parts) in enumerate(rows):
        y = 55 + i * 75
        body.append(text(130, y + 33, name, 14, anchor="end", bold=True))
        body += box(160, y, 200, 56, *parts[0])
        body += box(430, y, 200, 56, *parts[1])
        body += arrow(362, y + 28, 428, y + 28)
    emit("219", "patrones.svg", 310, "Tres formas de combinar recomendadores", body,
         "Las tres usan las mismas señales y deciden distinto cuándo pesa cada una.")

    rng = np.random.default_rng(1)
    tema = np.where(rng.random(100) < 0.1, rng.integers(0, 5, 100), GI)
    X = np.eye(5)[tema]
    cold = np.random.default_rng(3).choice(100, 20, replace=False)
    Rt = R.copy()
    Rt[:, cold] = 0

    def minmax(S):
        return (S - S.min(1, keepdims=True)) / (np.ptp(S, axis=1, keepdims=True) + 1e-9)

    S = cosine_similarity(Rt.T)
    np.fill_diagonal(S, 0)
    cf = minmax(Rt @ S)
    profile = Rt @ X
    profile /= np.linalg.norm(profile, axis=1, keepdims=True) + 1e-12
    cb = minmax(profile @ X.T)
    is_cold = np.isin(TEST, cold)
    noise = 1e-9 * np.random.default_rng(5).random(Rt.shape)
    alphas = [0.0, 0.25, 0.5, 0.75, 0.9, 1.0]
    total, frio, conocido = [], [], []
    for a in alphas:
        h = (top10(a * cf + (1 - a) * cb + noise, Rt) == TEST[:, None]).any(axis=1)
        total.append(h.mean())
        frio.append(h[is_cold].mean())
        conocido.append(h[~is_cold].mean())
    emit("219", "alfa-segmentos.svg", 330, "El promedio esconde a los ítems fríos",
         chart(alphas, [("Total", total, INK), ("Objetivo frío", frio, RED), ("Objetivo conocido", conocido, BLUE)], 0.6),
         "Eje horizontal: α (peso de CF). Eje vertical: hit rate@10.")


def svg_220():
    body = []
    for i, (name, rel) in enumerate([("Lista 1", [1, 1, 0, 0, 0]), ("Lista 2", [0, 0, 0, 1, 1])]):
        y = 60 + i * 60
        body.append(text(130, y + 25, name, 14, anchor="end", bold=True))
        for j, r in enumerate(rel):
            x = 150 + j * 90
            body += [rect(x, y, 76, 40, "#bbf7d0" if r else "#f6f8fa", SOFT),
                     text(x + 38, y + 25, f"{j + 1}: {'sí' if r else 'no'}", 13, anchor="middle")]
    emit("220", "dos-listas.svg", 220, "Mismos aciertos, distinto orden", body,
         "Precision@5 y recall@5 coinciden; AP y NDCG no.")
    pos = np.arange(1, 11)
    emit("220", "descuento.svg", 330, "Cuánto vale un único acierto según su posición",
         chart(list(pos), [("NDCG: 1/log2(i+1)", 1 / np.log2(pos + 1), BLUE), ("AP: 1/i", 1 / pos, ORANGE)], 1.0),
         "Eje horizontal: posición del único ítem relevante en la lista.")


def svg_221():
    body = flow([("0 interacciones", "popular u onboarding"), ("Pocas", "mezcla con contenido"),
                 ("Suficientes", "colaborativo")], 70, w=190, gap=40)
    emit("221", "etapas.svg", 180, "Estrategia por etapas para un usuario", body,
         "Los cortes entre etapas se deciden midiendo por cantidad de interacciones.")
    ns = [0, 2, 10, 50, 200]
    series = [(f"Media observada {m:g}", [(n * m + 10 * 3.5) / (n + 10) for n in ns], c)
              for m, c in [(5.0, BLUE), (2.0, ORANGE)]]
    emit("221", "shrinkage.svg", 330, "Shrinkage: con pocas notas manda el prior",
         chart(ns, series, 5.0), "Eje horizontal: cantidad de notas n. Prior C = 3.5 y peso m = 10.")


def svg_222():
    body = box(260, 50, 200, 56, "¿Qué dato tenés?", "punto de partida")
    for x, name, sub, lib, why in [(40, "Notas", "feedback explícito", "surprise", "vecinos, SVD"),
                                   (270, "Conducta", "sin atributos", "implicit", "ALS, BPR"),
                                   (500, "Conducta", "con atributos", "lightfm", "híbrido")]:
        body += box(x, 150, 180, 56, name, sub) + arrow(360, 108, x + 90, 148)
        body += box(x, 240, 180, 56, lib, why, "#dbeafe") + arrow(x + 90, 208, x + 90, 238)
    emit("222", "mapa-librerias.svg", 330, "Primera elección de librería", body,
         "Es un punto de partida: confirmalo con un benchmark propio.")

    rng = np.random.default_rng(0)
    P = rng.normal(0, 0.1, (300, 5))
    Q = rng.normal(0, 0.1, (100, 5))
    users, items = np.nonzero(R)
    curve = {0: hit(P @ Q.T)}
    for epoch in range(1, 31):
        for t in rng.permutation(len(users)):
            u, i = users[t], items[t]
            j = rng.integers(100)
            while R[u, j]:
                j = rng.integers(100)
            pu = P[u].copy()
            dif = Q[i] - Q[j]
            g = 1 / (1 + np.exp(pu @ dif))
            P[u] += 0.05 * (g * dif - 0.02 * P[u])
            Q[i] += 0.05 * (g * pu - 0.02 * Q[i])
            Q[j] += 0.05 * (-g * pu - 0.02 * Q[j])
        if epoch in (5, 10, 20, 30):
            curve[epoch] = hit(P @ Q.T)
    pop = hit(np.tile(R.sum(0), (len(R), 1)))
    emit("222", "bpr-epocas.svg", 330, "BPR aprende a ordenar con las épocas",
         chart(list(curve), [("BPR", list(curve.values()), BLUE), ("Popularidad", [pop] * len(curve), ORANGE)], 0.5),
         "Eje horizontal: épocas de entrenamiento. Eje vertical: hit rate@10.")

    rng = np.random.default_rng(0)
    centers = rng.standard_normal((50, 32))
    E = centers[rng.integers(0, 50, 20_000)] + rng.standard_normal((20_000, 32))
    E /= np.linalg.norm(E, axis=1, keepdims=True)
    queries = E[rng.choice(20_000, 100, replace=False)]
    km = KMeans(n_clusters=100, n_init=1, random_state=0).fit(E)
    exact = np.argsort(-(queries @ E.T), axis=1)[:, :10]
    probes, recall = [1, 5, 20, 100], []
    for nprobe in probes:
        found = 0
        for q, truth in zip(queries, exact):
            near = np.argsort(-(km.cluster_centers_ @ q))[:nprobe]
            cand = np.flatnonzero(np.isin(km.labels_, near))
            found += len(set(cand[np.argsort(-(E[cand] @ q))[:10]]) & set(truth))
        recall.append(found / 1000)
    emit("222", "ivf.svg", 330, "Índice IVF: recall según los grupos revisados",
         chart(probes, [("Recall@10 contra búsqueda exacta", recall, BLUE)], 1.0),
         "Eje horizontal: nprobe (de 100 grupos). Catálogo sintético de 20.000 vectores.")


if __name__ == "__main__":
    for build in (svg_216, svg_217, svg_218, svg_219, svg_220, svg_221, svg_222):
        build()
