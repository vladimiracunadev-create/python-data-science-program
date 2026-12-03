"""Genera los SVG de las clases 201-207 (parte 4, MLOps).

Los gráficos con datos repiten los cálculos de los bloques de cada lección.

Uso:  python scripts/svg/p4_201_207.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from scipy.stats import norm
from sklearn.ensemble import RandomForestRegressor
from sklearn.inspection import partial_dependence
from sklearn.linear_model import LogisticRegression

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

ROOT = Path(__file__).resolve().parents[2] / "classes" / "parte-4-mlops"


def emit(number, name, height, heading, body, footer):
    path = next(ROOT.glob(f"{number}-*")) / "img" / name
    head = text(W / 2, 26, heading, 16, anchor="middle", bold=True)
    foot = text(W / 2, height - 14, footer, 12, SOFT, "middle")
    save(path, height, heading, [head, *body, foot])


def legend(items, y, x=90, step=220):
    out = []
    for i, (label, color) in enumerate(items):
        out += [rect(x + i * step, y - 10, 12, 12, color), text(x + 18 + i * step, y, label, 12)]
    return out


def axes(top, bottom, yticks, sy, fmt="{:g}"):
    out = [line(80, bottom, 680, bottom, SOFT), line(80, top, 80, bottom, SOFT)]
    for v in yticks:
        out += [line(80, sy(v), 680, sy(v)), text(72, sy(v) + 4, fmt.format(v), 11, SOFT, "end")]
    return out


def svg_201():
    body = []
    for label, y in (("Pedido 1 (frío)", 60), ("Pedido 2 (caliente)", 110),
                     ("Pedido 3 (caliente)", 160)):
        body.append(text(150, y + 19, label, 12, anchor="end"))
    scale = 480 / 2080
    body += [rect(160, 60, 2000 * scale, 28, ORANGE), rect(160 + 2000 * scale, 60, 80 * scale, 28, BLUE),
             text(160 + 1000 * scale, 79, "cargar modelo: 2000 ms", 12, "#ffffff", "middle", True),
             rect(160, 110, 80 * scale, 28, BLUE), rect(160, 160, 80 * scale, 28, BLUE),
             text(190, 129, "predecir: 80 ms", 12), text(190, 179, "predecir: 80 ms", 12)]
    emit(201, "cold-warm.svg", 235, "Solo el primer pedido paga la carga", body,
         "Barras a escala; tiempos supuestos del ejemplo, sin red ni arranque del runtime.")

    def cost(per_day):
        month = per_day * 30
        return month / 1e6 * 0.20 + month * 0.08 * 0.5 * 0.0000166667

    def sx(d):
        return 80 + d / 8e6 * 600

    def sy(c):
        return 270 - c / 220 * 210

    cross = 120 / cost(1)
    body = axes(60, 270, [0, 50, 100, 150, 200], sy)
    body += [poly([(sx(d), sy(cost(d))) for d in np.linspace(0, 8e6, 20)], BLUE, 2.5),
             line(80, sy(120), 680, sy(120), ORANGE, 2.5), dot(sx(cross), sy(120), INK, 5),
             text(sx(cross) + 8, sy(120) + 18, f"cruce: {cross / 1e6:.1f} millones/día", 12)]
    body += [text(sx(d * 1e6), 288, f"{d}", 11, SOFT, "middle") for d in range(0, 9, 2)]
    body += text(380, 306, "millones de pedidos por día", 12, SOFT, "middle"), text(30, 50, "USD/mes", 11, SOFT)
    body += legend([("serverless por demanda", BLUE), ("servidor fijo (supuesto)", ORANGE)], 335, 150, 230)
    emit(201, "costo.svg", 375, "Costo mensual según el volumen", body,
         "512 MB, 80 ms, precios de ejemplo; no incluye otros servicios.")


def proportions(ref, act):
    edges = np.quantile(ref, np.linspace(0, 1, 11))
    edges[0], edges[-1] = -np.inf, np.inf
    q = np.histogram(ref, edges)[0] / len(ref)
    p = np.histogram(act, edges)[0] / len(act)
    return q, p


def svg_202():
    rng = np.random.default_rng(42)
    ref = rng.normal(0, 1, 50_000)
    rng.normal(0, 1, 50_000)
    act = rng.normal(0.5, 1, 50_000)
    q, p = proportions(ref, act)
    value = float(np.sum((p - q) * np.log(p / q)))

    def sy(v):
        return 260 - v / 0.25 * 200

    body = axes(60, 260, [0, 0.05, 0.1, 0.15, 0.2], sy)
    for i, (a, b) in enumerate(zip(q, p)):
        x = 90 + i * 59
        body += [rect(x, sy(a), 22, 260 - sy(a), BLUE), rect(x + 23, sy(b), 22, 260 - sy(b), ORANGE),
                 text(x + 22, 277, str(i + 1), 11, SOFT, "middle")]
    body += text(380, 296, "decil de la referencia", 12, SOFT, "middle"), text(88, 56, "proporción", 11, SOFT)
    body += legend([("referencia", BLUE), ("actual, media +0.5", ORANGE)], 322, 190, 210)
    emit(202, "psi.svg", 360, f"Cambio de reparto por decil: PSI = {value:.3f}", body,
         "50.000 datos sintéticos por lote.")

    def world(n, shift=0.0, sign=1.0, seed=0):
        g = np.random.default_rng(seed)
        X = g.normal(shift, 1, (n, 2))
        y = (sign * X[:, 0] + X[:, 1] + g.normal(0, 0.5, n) > 0).astype(int)
        return X, y

    model = LogisticRegression().fit(*world(5000, seed=1))

    def sy2(v):
        return 260 - v * 190

    body = axes(60, 260, [0, 0.25, 0.5, 0.75, 1.0], sy2)
    cases = [("estable", world(5000, seed=2)), ("data drift", world(5000, shift=1.0, seed=3)),
             ("concept drift", world(5000, sign=-1.0, seed=4))]
    for i, (label, (X, y)) in enumerate(cases):
        proba = model.predict_proba(X)[:, 1]
        for j, (v, color) in enumerate([(model.score(X, y), BLUE),
                                        (float(np.mean(np.maximum(proba, 1 - proba))), ORANGE)]):
            x = 130 + i * 190 + j * 55
            body += [rect(x, sy2(v), 50, 260 - sy2(v), color),
                     text(x + 25, sy2(v) - 6, f"{v:.2f}", 12, anchor="middle")]
        body.append(text(182 + i * 190, 280, label, 13, anchor="middle"))
    body += legend([("accuracy real", BLUE), ("estimada sin etiquetas", ORANGE)], 310, 190, 200)
    emit(202, "tipos-drift.svg", 350, "La estimación sin etiquetas no ve el cambio de regla", body,
         "Mismo clasificador en los tres escenarios; datos sintéticos.")


def monthly():
    def month(t, n=1000):
        g = np.random.default_rng(100 + t)
        X = g.normal(size=(n, 2))
        margin = np.cos(0.15 * t) * X[:, 0] + np.sin(0.15 * t) * X[:, 1]
        return X, (margin + g.normal(0, 0.3, n) > 0).astype(int)

    def train(months):
        parts = [month(t) for t in months]
        return LogisticRegression().fit(np.vstack([a for a, _ in parts]),
                                        np.concatenate([b for _, b in parts]))

    fixed = champion = train([0])
    a, b = [], []
    for t in range(2, 14):
        candidate = train([max(t - 3, 0), max(t - 2, 0)])
        X_val, y_val = month(t - 1)
        if candidate.score(X_val, y_val) > champion.score(X_val, y_val) + 0.005:
            champion = candidate
        X, y = month(t)
        a.append(fixed.score(X, y))
        b.append(champion.score(X, y))
    return a, b


def svg_203():
    body = []
    for i, (name, sub) in enumerate([("Datos", "nuevos"), ("Validar", "si falla, parar"),
                                     ("Entrenar", "challenger"), ("Gate", "¿gana?")]):
        x = 20 + i * 140
        body += box(x, 60, 110, 56, name, sub)
        if i:
            body += arrow(x - 28, 88, x - 2, 88)
    body += box(590, 40, 110, 52, "Sí", "promover", "#e6f4ea")
    body += box(590, 110, 110, 52, "No", "queda champion", "#fff1e5")
    body += arrow(550, 82, 588, 66) + arrow(550, 96, 588, 136)
    emit(203, "flujo.svg", 205, "Entrenar solo, promover con condiciones", body,
         "Champion y challenger se comparan sobre los mismos datos recientes.")

    fixed, gated = monthly()

    def sx(i):
        return 100 + i * 50

    def sy(v):
        return 260 - (v - 0.3) / 0.7 * 200

    body = axes(60, 260, [0.4, 0.6, 0.8, 1.0], sy)
    for series, color in ((fixed, ORANGE), (gated, BLUE)):
        pts = [(sx(i), sy(v)) for i, v in enumerate(series)]
        body += [poly(pts, color, 2.5), *[dot(x, y, color, 3) for x, y in pts]]
    body += [text(sx(i), 278, str(i + 2), 11, SOFT, "middle") for i in range(12)]
    body += text(380, 297, "mes", 12, SOFT, "middle"), text(88, 52, "accuracy", 11, SOFT)
    body += legend([("sin reentrenar", ORANGE), ("reentrenamiento con gate", BLUE)], 322, 160, 200)
    emit(203, "degradacion.svg", 360, "Accuracy cuando la regla cambia mes a mes", body,
         "1.000 casos sintéticos por mes; el eje vertical empieza en 0,3.")


def svg_204():
    body = [text(20, 60, "Shadow", 14, bold=True), text(20, 190, "Canary", 14, bold=True)]
    body += box(40, 90, 120, 52, "Pedidos", "100 %")
    body += box(280, 60, 160, 52, "Champion", "responde")
    body += box(280, 124, 160, 52, "Challenger", "solo registra", "#fff1e5")
    body += box(560, 60, 120, 52, "Usuario", "ve champion", "#e6f4ea")
    body += arrow(162, 108, 278, 88) + arrow(162, 124, 278, 148) + arrow(442, 86, 558, 86)
    body += box(40, 230, 120, 52, "Pedidos", "por usuario")
    body += box(280, 200, 160, 52, "Champion", "95 %")
    body += box(280, 264, 160, 52, "Challenger", "5 %", "#fff1e5")
    body += box(560, 232, 120, 52, "Usuarios", "ven su modelo", "#e6f4ea")
    body += arrow(162, 248, 278, 228) + arrow(162, 264, 278, 288)
    body += arrow(442, 228, 558, 250) + arrow(442, 288, 558, 268)
    emit(204, "estrategias.svg", 355, "Shadow observa; canary expone", body,
         "En shadow la salida del challenger nunca llega al usuario.")

    z = norm.ppf(0.975) + norm.ppf(0.8)
    values = [(d, int(np.ceil(z**2 * (0.8 * 0.2 + (0.8 + d) * (0.2 - d)) / ((0.8 + d) - 0.8) ** 2)))
              for d in (0.04, 0.02, 0.01)]
    body = []
    for i, (d, n) in enumerate(values):
        y = 62 + i * 50
        width = n / values[-1][1] * 420
        body += [text(170, y + 20, f"mejora +{d:.2f}", 13, anchor="end"),
                 rect(180, y, width, 30, BLUE), text(188 + width, y + 20, f"{n:,}".replace(",", "."), 12)]
    emit(204, "muestra.svg", 245, "Observaciones necesarias por grupo", body,
         "Base 0,80; significancia 0,05 (dos colas); poder 0,8; aproximación normal.")


def svg_205():
    def sx(v):
        return 140 + v * 60

    body = []
    for i, (label, start, end, color) in enumerate([
            ("base", 0, 0, SOFT), ("aporte de a: +3,5", 0, 3.5, BLUE),
            ("aporte de b: +4,5", 3.5, 8, ORANGE), ("predicción: 8", 0, 8, GREEN)]):
        y = 60 + i * 46
        body.append(text(130, y + 19, label, 12, anchor="end"))
        if end > start:
            body.append(rect(sx(start), y, sx(end) - sx(start), 28, color))
        else:
            body += [line(sx(0), y, sx(0), y + 28, INK, 3), text(sx(0) + 8, y + 19, "0", 12)]
    body += [text(sx(v), 262, str(v), 11, SOFT, "middle") for v in range(0, 9, 2)]
    body.append(line(sx(0), 246, sx(8), 246, SOFT))
    emit(205, "shapley.svg", 295, "De la base a la predicción", body,
         "f(a, b) = 2a + b + a·b; caso (1, 3); referencia (0, 0).")

    rng = np.random.default_rng(0)
    X = rng.uniform(-1, 1, (1000, 2))
    y = np.where(X[:, 1] > 0, 1.0, -1.0) * X[:, 0] + rng.normal(0, 0.1, 1000)
    forest = RandomForestRegressor(50, min_samples_leaf=5, random_state=0).fit(X, y)
    res = partial_dependence(forest, X, [0], kind="both", grid_resolution=11)
    grid, pdp, ice = res["grid_values"][0], res["average"][0], res["individual"][0]

    def px(v):
        return 80 + (v + 1) / 2 * 600

    def py(v):
        return 165 - v * 85

    body = axes(60, 270, [-1, 0, 1], py)
    for i in range(0, 60):
        color = BLUE if X[i, 1] > 0 else ORANGE
        body.append(poly([(px(a), py(b)) for a, b in zip(grid, ice[i])], color, 0.6))
    body.append(poly([(px(a), py(b)) for a, b in zip(grid, pdp)], INK, 4))
    body += [text(px(v), 288, f"{v:g}", 11, SOFT, "middle") for v in (-1, 0, 1)]
    body.append(text(380, 305, "x0", 12, SOFT, "middle"))
    body += legend([("ICE, x1 > 0", BLUE), ("ICE, x1 ≤ 0", ORANGE), ("PDP (promedio)", INK)], 330, 130, 180)
    emit(205, "pdp-ice.svg", 365, "El promedio esconde dos efectos opuestos", body,
         "Se muestran 60 curvas ICE; el PDP promedia las 1.000.")


def svg_206():
    body = []
    body += box(20, 75, 130, 56, "Ingesta", "lote nuevo")
    body += box(250, 75, 160, 56, "Validar", "suite versionada")
    body += box(530, 40, 170, 56, "Entrenar", "pasa el gate", "#e6f4ea")
    body += box(530, 120, 170, 56, "Cuarentena", "falla crítica", "#fff1e5")
    body += arrow(152, 103, 248, 103) + arrow(412, 93, 528, 70) + arrow(412, 113, 528, 146)
    emit(206, "gate.svg", 220, "La validación decide si el lote avanza", body,
         "Un aviso no frena: queda registrado para revisión.")

    columns = ["columnas", "filas", "id único", "edad nulos", "mediana"]
    rows = [("nulos", [3]), ("carga doble", [1, 2]), ("columna renombrada", [0]),
            ("ingreso x100", [4]), ("edad mezclada", [])]
    body = [text(190 + j * 105, 62, c, 12, anchor="middle", bold=True) for j, c in enumerate(columns)]
    for i, (label, hits) in enumerate(rows):
        y = 78 + i * 38
        body.append(text(130, y + 20, label, 12, anchor="end"))
        for j in range(len(columns)):
            hit = j in hits
            fill = ("#fff1e5" if j == 4 else "#ffebe9") if hit else "#f6f8fa"
            body.append(rect(140 + j * 105, y, 100, 30, fill, GRID))
            if hit:
                word = "avisa" if j == 4 else "frena"
                body.append(text(190 + j * 105, y + 20, word, 12, ORANGE if j == 4 else RED,
                                 "middle", True))
    emit(206, "matriz.svg", 310, "Qué detecta la suite del ejemplo", body,
         "Se omiten las reglas de rango, que no se activaron en estos cinco casos.")


def svg_207():
    body = []
    for i, (name, sub, a, b) in enumerate([
            ("MFT", "caso obvio", "ingreso alto, poca deuda", "debe aprobar"),
            ("Invarianza", "cambio irrelevante", "Juan -> María", "misma decisión"),
            ("Direccional", "cambio con sentido", "ingreso 60 -> 70", "p no baja")]):
        x = 20 + i * 235
        body += box(x, 55, 210, 56, name, sub)
        body += box(x, 135, 210, 56, a, b, "#e6f4ea")
        body += arrow(x + 105, 113, x + 105, 133)
    emit(207, "tres-tests.svg", 230, "Tres preguntas distintas al mismo modelo", body,
         "Invarianza y direccional comparan el modelo consigo mismo.")

    rng = np.random.default_rng(5)
    n = 4000
    group = (rng.random(n) < 0.15).astype(float)
    income = rng.normal(50, 10, n)
    debt = rng.normal(20, 5, n)
    zone = np.where(rng.random(n) < 0.9, group, 1 - group)
    logit = (income - 50) / 5 - (debt - 20) / 5 - 1.5 * group
    y = (logit + rng.logistic(0, 1, n) > 0).astype(int)
    X = np.c_[income, debt, group, zone]
    full = LogisticRegression(max_iter=2000).fit(X[:3000], y[:3000])
    blind = LogisticRegression(max_iter=2000).fit(X[:3000][:, [0, 1, 3]], y[:3000])
    test = X[3000:]

    def sy(v):
        return 250 - v / 0.6 * 190

    body = axes(60, 250, [0, 0.2, 0.4, 0.6], sy)
    for g in (0, 1):
        m = test[:, 2] == g
        rates = [full.predict(test[m]).mean(), blind.predict(test[m][:, [0, 1, 3]]).mean()]
        for j, (v, color) in enumerate(zip(rates, (BLUE, ORANGE))):
            x = 200 + g * 260 + j * 65
            body += [rect(x, sy(v), 60, 250 - sy(v), color),
                     text(x + 30, sy(v) - 6, f"{v:.2f}", 12, anchor="middle")]
        body.append(text(262 + g * 260, 270, f"grupo {g} (n={m.sum()})", 13, anchor="middle"))
    body.append(text(88, 52, "tasa de aprobación", 11, SOFT))
    body += legend([("con la columna grupo", BLUE), ("sin la columna grupo", ORANGE)], 300, 180, 220)
    emit(207, "slices.svg", 340, "Quitar la columna reduce la brecha, no la elimina", body,
         "1.000 casos de test sintéticos; zona actúa como proxy.")


if __name__ == "__main__":
    for build in (svg_201, svg_202, svg_203, svg_204, svg_205, svg_206, svg_207):
        build()
