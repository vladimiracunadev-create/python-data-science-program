"""Genera los SVG de las clases 223-228 (parte 7).

Uso:  python scripts/svg/p7_223_228.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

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

ROOT = Path(__file__).resolve().parents[2] / "classes" / "parte-7-etica-fairness-privacidad"


def emit(number, name, height, heading, body, footer):
    path = next(ROOT.glob(f"{number}-*")) / "img" / name
    head = text(W / 2, 26, heading, 16, anchor="middle", bold=True)
    foot = text(W / 2, height - 14, footer, 12, SOFT, "middle")
    save(path, height, heading, [head, *body, foot])


def bars(items, top, scale_max, fmt):
    out = []
    for i, (label, value, color) in enumerate(items):
        y = top + i * 34
        width = value / scale_max * 360
        out += [text(250, y + 16, label, 13, anchor="end"),
                rect(260, y, width, 22, color),
                text(268 + width, y + 16, fmt.format(value), 12)]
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


def prestamos(n_a, n_b, seed):
    rng = np.random.default_rng(seed)
    g = np.r_[np.zeros(n_a, int), np.ones(n_b, int)]
    ingreso, historial = rng.normal(0, 1, len(g)), rng.normal(0, 1, len(g))
    signo = np.where(g == 0, 1.0, -1.0)
    y = (ingreso + 1.5 * signo * historial + rng.normal(0, 0.5, len(g)) > 0).astype(int)
    return np.c_[ingreso, historial], y, g


def svg_223():
    emit("223", "ciclo-de-vida.svg", 220, "Dónde puede entrar el sesgo", [
        *flow([("Mundo", "histórico"), ("Muestra", "representación"),
               ("Etiquetas", "medición"), ("Modelo", "agregación")], 52),
        *flow([("Evaluación", "benchmark no fiel"), ("Despliegue", "uso fuera de contexto")], 132),
    ], "Cada caja nombra la etapa y el tipo de sesgo que suele nacer ahí.")
    xte, yte, gte = prestamos(5000, 5000, 1)
    body = []
    for i, n_b in enumerate((4000, 1000, 100)):
        xtr, ytr, _ = prestamos(4000, n_b, 0)
        ok = LogisticRegression().fit(xtr, ytr).predict(xte) == yte
        body += [text(30, 66 + i * 76, f"B = {n_b / (4000 + n_b):.1%} del train", 13, bold=True)]
        body += bars([("grupo A", ok[gte == 0].mean(), BLUE), ("grupo B", ok[gte == 1].mean(), ORANGE)],
                     50 + i * 76 + 22 * 0, 1.0, "{:.3f}")
    emit("223", "representacion.svg", 300, "Accuracy por grupo al reducir B en el train", body,
         "Test balanceado, datos sintéticos, regresión logística.")


def datos_224():
    rng = np.random.default_rng(42)
    n = 20_000
    a = rng.integers(0, 2, n)
    s = np.where(a == 0, rng.beta(6, 4, n), rng.beta(4, 6, n))
    return a, s, (rng.random(n) < s).astype(int)


def svg_224():
    a, s, y = datos_224()
    body = [line(100, 300, 620, 300, SOFT), line(100, 300, 100, 60, SOFT),
            line(100, 300, 620, 60, GRID, 1.5)]
    for g, color in ((0, BLUE), (1, ORANGE)):
        pts = []
        for low in np.arange(0.1, 0.9, 0.1):
            m = (a == g) & (s >= low) & (s < low + 0.1)
            pts.append((100 + 520 * s[m].mean(), 300 - 240 * y[m].mean()))
        body += [poly(pts, color), *[dot(px, py, color) for px, py in pts]]
    body += [text(130, 80, "A = 0", 13, BLUE, bold=True), text(130, 100, "A = 1", 13, ORANGE, bold=True),
             text(92, 64, "1", 12, SOFT, "end"), text(92, 304, "0", 12, SOFT, "end"),
             text(360, 320, "score medio del tramo (0 a 1)", 12, SOFT, "middle"),
             text(100, 50, "fracción real de positivos", 12, SOFT)]
    emit("224", "calibracion.svg", 350, "Los dos grupos están calibrados", body,
         "La diagonal gris es la calibración perfecta.")
    objetivo = (s >= 0.5).mean()
    t = np.array([np.quantile(s[a == g], 1 - objetivo) for g in (0, 1)])
    body = []
    for i, (name, pred) in enumerate((("Umbral único", s >= 0.5), ("Paridad", s >= t[a]))):
        for j, (metric, mask, val) in enumerate((("selección", a >= 0, pred), ("TPR", y == 1, pred),
                                                   ("PPV", pred, y))):
            top = 52 + i * 150 + j * 46
            body.append(text(30, top + 14, f"{name}: {metric}", 13, bold=True))
            for g, color in ((0, BLUE), (1, ORANGE)):
                v = val[mask & (a == g)].mean()
                body += [rect(260, top + g * 18, v * 360, 15, color),
                         text(268 + v * 360, top + g * 18 + 12, f"{v:.3f}", 11)]
    emit("224", "umbrales.svg", 360, "Igualar la selección no iguala el resto", body,
         "Azul: A = 0. Naranja: A = 1.")


def svg_225():
    body = [line(60, 250, 660, 250, SOFT)]
    grid = np.linspace(-15, 15, 301)
    for eps, color, row in ((0.3, ORANGE, 0), (1.0, BLUE, 1)):
        dens = eps / 2 * np.exp(-eps * np.abs(grid))
        body.append(poly([(360 + 20 * v, 250 - 360 * d) for v, d in zip(grid, dens)], color))
        body.append(text(80, 70 + 20 * row, f"epsilon = {eps}", 13, color, bold=True))
    body += [text(360 + 20 * v, 268, str(v), 12, SOFT, "middle") for v in (-10, -5, 0, 5, 10)]
    emit("225", "laplace.svg", 305, "Ruido de Laplace en un conteo (sensibilidad 1)", body,
         "Eje horizontal: error agregado. Menor epsilon, curva más ancha.")
    sal = np.random.default_rng(42).uniform(0, 200_000, 10_000)
    body = [text(30, 62, "Sesgo por recortar (valor absoluto)", 13, bold=True)]
    caps = (50_000, 200_000, 2_000_000)
    body += bars([(f"B = {b}", abs(np.clip(sal, 0, b).mean() - sal.mean()), RED) for b in caps],
                 74, 60_000, "{:.0f}")
    body += [text(30, 204, "Escala del ruido B/n (epsilon = 1)", 13, bold=True)]
    body += bars([(f"B = {b}", b / len(sal), BLUE) for b in caps], 216, 220, "{:.0f}")
    emit("225", "recorte.svg", 350, "Elegir la cota B es un compromiso", body,
         "Media privada de 10 000 salarios sintéticos; cada panel tiene su escala.")


def local_train(w, x, y, seed=0, epocas=5):
    rng = np.random.default_rng(seed)
    w = w.copy()
    for _ in range(epocas):
        orden = rng.permutation(len(y))
        for i in range(0, len(y), 20):
            j = orden[i:i + 20]
            w -= 0.05 * x[j].T @ (1 / (1 + np.exp(-x[j] @ w)) - y[j]) / len(j)
    return w


def svg_226():
    emit("226", "ronda-fedavg.svg", 190, "Una ronda de FedAvg", [
        *flow([("Servidor", "envía w"), ("Clientes", "entrenan local"),
               ("Clientes", "devuelven pesos"), ("Servidor", "promedia por n")], 60),
    ], "Los datos crudos no viajan; los pesos sí, y también pueden filtrar información.")
    x, y = make_classification(n_samples=3000, n_features=10, n_informative=6, class_sep=1.0,
                               random_state=42)
    x = np.c_[x, np.ones(len(x))]
    xtr, ytr, xte, yte = x[:2000], y[:2000], x[2000:], y[2000:]
    partes = {"IID": np.array_split(np.random.default_rng(0).permutation(2000), 10),
              "non-IID": np.array_split(np.argsort(ytr, kind="stable"), 10)}
    body = [line(70, 280, 660, 280, SOFT), line(70, 60, 70, 280, SOFT)]
    body += [text(62, 284 - (v - 0.5) * 440, f"{v:.1f}", 12, SOFT, "end") for v in (0.5, 0.7, 0.9)]
    for (name, p), color, row in zip(partes.items(), (BLUE, RED), (0, 1)):
        rng, w, pts = np.random.default_rng(1), np.zeros(11), []
        for r in range(30):
            sel = rng.choice(10, 2, replace=False)
            loc = [local_train(w, xtr[p[k]], ytr[p[k]], 100 * r + k) for k in sel]
            w = np.average(loc, axis=0, weights=[len(p[k]) for k in sel])
            acc = ((xte @ w > 0) == yte).mean()
            pts.append((75 + r * 20, 280 - (max(acc, 0.5) - 0.5) * 440))
        body += [poly(pts, color), text(560, 220 + 20 * row, name, 13, color, bold=True)]
    emit("226", "iid-vs-no-iid.svg", 330, "Accuracy en test por ronda", body,
         "30 rondas, 2 de 10 clientes por ronda. Eje horizontal: ronda.")


def svg_227():
    body = []
    for i, (name, sub, color) in enumerate((
            ("Prácticas prohibidas", "no se pueden usar", "#fde2e1"),
            ("Alto riesgo", "obligaciones extensas", "#fdebd3"),
            ("Transparencia", "avisar a las personas", "#ddf4ff"),
            ("Resto", "sin obligaciones específicas de nivel", "#e6f4ea"))):
        w = 280 + i * 110
        body += box((W - w) / 2, 48 + i * 62, w, 56, name, sub, color)
    emit("227", "niveles-de-riesgo.svg", 330, "AI Act: esquema simplificado por riesgo", body,
         "Esquema didáctico. Confirmá cada caso en el texto oficial (EUR-Lex).")
    emit("227", "supresion.svg", 190, "Un pedido de supresión recorre todo el sistema", [
        *flow([("Pedido", "verificar identidad"), ("Excepciones", "¿hay que conservar?"),
               ("Propagar", "tablas y derivados"), ("Registrar", "sin datos de más")], 60),
    ], "Los backups y los modelos entrenados también necesitan una política.")


def svg_228():
    emit("228", "manifiesto.svg", 210, "Qué fija un manifiesto de experimento", [
        *[p for i, (name, sub) in enumerate((("Código", "commit o hash"), ("Datos", "hash"),
                                             ("Ambiente", "lock file"), ("Azar", "semillas")))
          for p in box(22 + i * 175, 52, 150, 56, name, sub)],
        *[p for x in (97, 272, 447) for p in arrow(x, 112, 360, 140)],
        *arrow(622, 112, 360, 140),
        *box(285, 140, 150, 40, "manifest.json", ""),
    ], "Si cambia cualquiera de las cuatro entradas, puede cambiar el resultado.")
    x, y = make_classification(n_samples=600, n_features=20, n_informative=5, random_state=0)
    accs = []
    for seed in range(20):
        xtr, xte, ytr, yte = train_test_split(x, y, test_size=0.25, random_state=seed)
        model = RandomForestClassifier(n_estimators=30, random_state=seed).fit(xtr, ytr)
        accs.append(model.score(xte, yte))

    def sy(v):
        return 250 - (v - 0.82) / 0.12 * 190

    mean = float(np.mean(accs))
    body = [line(70, 250, 660, 250, SOFT), line(70, sy(mean), 660, sy(mean), GRID, 2)]
    body += [dot(90 + i * 29, sy(v), BLUE, 5) for i, v in enumerate(accs)]
    body += [text(62, sy(v) + 4, f"{v:.2f}", 12, SOFT, "end") for v in (0.84, 0.88, 0.92)]
    body += [text(90, 268, "0", 12, INK, "middle"), text(641, 268, "19", 12, INK, "middle"),
             text(360, 268, "semilla", 12, SOFT, "middle"),
             text(660, 52, f"media {mean:.3f}", 12, GREEN, "end")]
    emit("228", "semillas.svg", 305, "El mismo experimento con 20 semillas", body,
         "Cada punto es la accuracy en test de un random forest.")


def main() -> None:
    for draw in (svg_223, svg_224, svg_225, svg_226, svg_227, svg_228):
        draw()


if __name__ == "__main__":
    main()
