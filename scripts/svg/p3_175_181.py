"""Genera los SVG de las clases 175-181 (parte 3).

Uso:  python scripts/svg/p3_175_181.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from scipy import stats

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
    dot,
    line,
    poly,
    rect,
    save,
    text,
)

ROOT = Path(__file__).resolve().parents[2] / "classes" / "parte-3-estadistica-inferencial"


def emit(number, name, height, heading, body, footer):
    path = next(ROOT.glob(f"{number}-*")) / "img" / name
    head = text(W / 2, 26, heading, 16, anchor="middle", bold=True)
    foot = text(W / 2, height - 14, footer, 12, SOFT, "middle")
    save(path, height, heading, [head, *body, foot])


def scale(lo, hi, a, b):
    return lambda v: a + (v - lo) / (hi - lo) * (b - a)


def xaxis(sx, ticks, y):
    out = [line(sx(ticks[0]), y, sx(ticks[-1]), y, SOFT)]
    for t in ticks:
        out += [line(sx(t), y, sx(t), y + 4, SOFT), text(sx(t), y + 18, f"{t:g}", 11, SOFT, "middle")]
    return out


def legend(items, y, x=150, step=170):
    out = []
    for i, (label, color) in enumerate(items):
        out += [rect(x + i * step, y - 10, 12, 12, color), text(x + i * step + 18, y, label, 12)]
    return out


def curve(sx, sy, grid, values, color, width=2.0):
    return poly([(sx(a), sy(b)) for a, b in zip(grid, values)], color, width)


def svg_175():
    k = np.arange(9)
    sy = scale(0, 0.35, 240, 60)
    body = [line(70, 240, 680, 240, SOFT), *legend([("Binomial(10; 0,2)", BLUE),
                                                    ("Poisson(2)", ORANGE)], 52, 420, 140)]
    for i in k:
        x = 80 + i * 66
        for j, (p, color) in enumerate([(stats.binom.pmf(i, 10, 0.2), BLUE),
                                        (stats.poisson.pmf(i, 2), ORANGE)]):
            body.append(rect(x + j * 24, sy(p), 22, 240 - sy(p), color))
        body.append(text(x + 23, 258, str(i), 12, anchor="middle"))
    for p in [0.1, 0.2, 0.3]:
        body.append(text(62, sy(p) + 4, f"{p:g}", 11, SOFT, "end"))
    emit("175", "pmf-binomial-poisson.svg", 300, "Probabilidad de cada conteo", body,
         "Eje horizontal: cantidad de eventos. Ambas tienen media 2.")

    rng = np.random.default_rng(42)
    body = []
    for i, n in enumerate([1, 5, 30, 100]):
        means = rng.exponential(1, size=(20_000, n)).mean(axis=1)
        hist, edges = np.histogram(means, bins=36, range=(0, 3), density=True)
        left = 20 + i * 175
        sx = scale(0, 3, left, left + 155)
        for h, a, b in zip(hist, edges[:-1], edges[1:]):
            height = h / hist.max() * 150
            body.append(rect(sx(a), 220 - height, sx(b) - sx(a) - 0.5, height, BLUE))
        body += [*xaxis(sx, [0, 1, 2, 3], 220), text(left + 77, 55, f"n = {n}", 13, anchor="middle")]
    emit("175", "tcl.svg", 280, "Promedios de datos exponenciales", body,
         "Cada panel usa su propia escala vertical. Media poblacional: 1.")


def svg_176():
    g = np.linspace(-6, 6, 241)
    sx, sy = scale(-6, 6, 60, 660), scale(0, 0.4, 230, 60)
    crit = stats.t.ppf(0.975, 4)
    body = []
    for v in g:
        if abs(v) >= crit:
            body.append(line(sx(v), 230, sx(v), sy(stats.t.pdf(v, 4)), "#f2b8b5", 2.5))
    body += [curve(sx, sy, g, stats.t.pdf(g, 4), INK), *xaxis(sx, [-6, -4, -2, 0, 2, 4, 6], 230),
             line(sx(4.243), 90, sx(4.243), 230, BLUE, 2.5),
             text(sx(4.243), 80, "t = 4,24", 13, BLUE, "middle", True),
             text(sx(-crit), 150, "-2,776", 12, RED, "end"), text(sx(crit), 150, "2,776", 12, RED)]
    emit("176", "t-region.svg", 290, "Distribución t con 4 grados de libertad", body,
         "En rojo: las dos regiones de rechazo al 5 %.")

    rng = np.random.default_rng(0)
    before = rng.normal(140, 12, 30)
    after = before - rng.normal(5, 3, 30)
    lo, hi = 5 * np.floor(after.min() / 5), 5 * np.ceil(before.max() / 5)
    sy = scale(lo, hi, 290, 60)
    body = []
    for a, b in zip(before, after):
        color = GREEN if b < a else RED
        body += [line(220, sy(a), 500, sy(b), color, 1.2), dot(220, sy(a), color, 3),
                 dot(500, sy(b), color, 3)]
    for v in np.linspace(lo, hi, 5):
        body.append(text(180, sy(v) + 4, f"{v:.0f}", 11, SOFT, "end"))
    body += [text(220, 312, "antes", 13, anchor="middle"), text(500, 312, "después", 13, anchor="middle")]
    emit("176", "pareado.svg", 345, "Presión de cada persona, antes y después", body,
         f"Bajan {int((after < before).sum())} de 30 personas.")


def svg_177():
    g = np.linspace(-4, 5, 181)
    body = []
    for i, d in enumerate([0.2, 0.8]):
        left = 30 + i * 345
        sx, sy = scale(-4, 5, left, left + 315), scale(0, 0.42, 220, 70)
        body += [curve(sx, sy, g, stats.norm.pdf(g), BLUE),
                 curve(sx, sy, g, stats.norm.pdf(g, d), ORANGE),
                 *xaxis(sx, [-4, -2, 0, 2, 4], 220),
                 text(left + 157, 58, f"d = {d:g}".replace(".", ","), 14, anchor="middle", bold=True)]
    body += legend([("control", BLUE), ("tratamiento", ORANGE)], 260, 260, 120)
    emit("177", "solapamiento.svg", 300, "Cuánto se superponen dos grupos", body,
         "Eje horizontal en desvíos estándar.")

    d = 0.5
    sx = scale(-0.4, 1.4, 170, 660)
    body = [line(sx(0), 50, sx(0), 200, RED, 1.5), line(sx(d), 50, sx(d), 200, GRID),
            *xaxis(sx, [-0.4, 0, 0.5, 1.0, 1.4], 205)]
    for i, n in enumerate([25, 100, 400]):
        se = np.sqrt(2 / n + d**2 / (4 * n))
        y = 75 + i * 50
        a, b = d - 1.96 * se, d + 1.96 * se
        body += [line(sx(a), y, sx(b), y, BLUE, 3), dot(sx(d), y, BLUE, 5),
                 text(30, y + 4, f"n = {n} por grupo", 12)]
    emit("177", "ic-efecto.svg", 270, "Intervalo aproximado de 95 % para d = 0,5", body,
         "La línea roja marca d = 0 (sin efecto).")


def svg_178():
    obs, exp = [30, 70, 45, 55], [37.5, 62.5, 37.5, 62.5]
    sy = scale(0, 80, 230, 60)
    body = [line(60, 230, 680, 230, SOFT), *legend([("observado", BLUE), ("esperado", GRID)], 52, 480, 100)]
    for i, name in enumerate(["A compra", "A no compra", "B compra", "B no compra"]):
        x = 90 + i * 150
        for j, (v, color) in enumerate([(obs[i], BLUE), (exp[i], GRID)]):
            body += [rect(x + j * 50, sy(v), 46, 230 - sy(v), color),
                     text(x + j * 50 + 23, sy(v) - 5, f"{v:g}", 11, anchor="middle")]
        body.append(text(x + 48, 250, name, 12, anchor="middle"))
    emit("178", "observado-esperado.svg", 290, "Observado contra esperado sin asociación", body,
         "Cada diferencia vale 7,5 en valor absoluto.")

    g = np.linspace(0.12, 8, 200)
    sx, sy = scale(0, 8, 60, 660), scale(0, 1.2, 230, 60)
    body = []
    for v in np.linspace(4.8, 8, 90):
        body.append(line(sx(v), 230, sx(v), sy(stats.chi2.pdf(v, 1)) - 1, RED, 2.5))
    body += [curve(sx, sy, g, stats.chi2.pdf(g, 1), INK), *xaxis(sx, [0, 2, 4, 6, 8], 230),
             line(sx(4.8), 150, sx(4.8), 230, RED, 2),
             text(sx(4.8), 140, f"χ² = 4,8; área = {stats.chi2.sf(4.8, 1):.4f}", 13, RED, "middle")]
    emit("178", "cola-chi2.svg", 290, "Densidad chi cuadrado con 1 grado de libertad", body,
         "La zona roja es muy baja: la curva ya casi toca el eje.")


def svg_179():
    sy = scale(3, 11, 240, 55)
    body = [line(80, sy(7), 650, sy(7), SOFT, 1.5), text(655, sy(7) + 4, "general 7", 11, SOFT)]
    for i, (name, values) in enumerate([("A", [4, 5, 6]), ("B", [6, 7, 8]), ("C", [8, 9, 10])]):
        x = 170 + i * 180
        mean = float(np.mean(values))
        body.append(line(x - 40, sy(mean), x + 40, sy(mean), ORANGE, 3))
        body += [dot(x + (j - 1) * 18, sy(v), BLUE, 5) for j, v in enumerate(values)]
        body.append(text(x, 265, f"{name} (media {mean:g})", 13, anchor="middle"))
    for v in [4, 6, 8, 10]:
        body.append(text(65, sy(v) + 4, str(v), 11, SOFT, "end"))
    emit("179", "entre-dentro.svg", 305, "Variación entre grupos y dentro de cada grupo", body,
         "Naranja: media de cada grupo. Azul: observaciones.")

    rng = np.random.default_rng(42)
    means = {}
    for key, mu in [(("nuevo", 0), 20), (("nuevo", 1), 21), (("antiguo", 0), 25), (("antiguo", 1), 32)]:
        means[key] = rng.normal(mu, 4, 40).mean()
    sy = scale(18, 34, 240, 55)
    body = [*legend([("antiguo", BLUE), ("nuevo", ORANGE)], 52, 520, 90)]
    for client, color in [("antiguo", BLUE), ("nuevo", ORANGE)]:
        a, b = means[(client, 0)], means[(client, 1)]
        body += [line(220, sy(a), 500, sy(b), color, 3), dot(220, sy(a), color, 5),
                 dot(500, sy(b), color, 5), text(205, sy(a) + 4, f"{a:.1f}", 12, anchor="end"),
                 text(515, sy(b) + 4, f"{b:.1f}", 12)]
    body += [text(220, 265, "sin descuento", 13, anchor="middle"),
             text(500, 265, "con descuento", 13, anchor="middle")]
    emit("179", "interaccion.svg", 305, "Gasto medio: el descuento depende del cliente", body,
         "Líneas no paralelas indican interacción.")


def svg_180():
    body = [line(80, 130, 640, 130, SOFT)]
    for rank, (value, group) in enumerate(zip([1, 2, 3, 4, 5, 8], "BBABAA"), 1):
        x = 100 + (rank - 1) * 104
        color = BLUE if group == "A" else ORANGE
        body += [dot(x, 130, color, 20), text(x, 135, str(value), 14, "#ffffff", "middle", True),
                 text(x, 175, f"rango {rank}", 12, anchor="middle")]
    body += legend([("grupo A", BLUE), ("grupo B", ORANGE)], 70, 270, 110)
    emit("180", "rangos.svg", 220, "Del valor al rango", body, "Los rangos de A suman 3 + 5 + 6 = 14.")

    rng = np.random.default_rng(1)
    control = rng.normal(50, 5, 100)
    new = rng.normal(52, 5, 100)
    dirty = np.r_[control, [200, 200, 200]]
    sx = scale(46, 56, 200, 660)
    body = [*xaxis(sx, [46, 48, 50, 52, 54, 56], 225), *legend([("media", BLUE), ("mediana", ORANGE)], 52, 480, 100)]
    for i, (name, data) in enumerate([("control limpio", control), ("control + 3 outliers", dirty),
                                      ("grupo nuevo", new)]):
        y = 85 + i * 50
        body += [text(30, y + 4, name, 13), line(200, y, 660, y, GRID),
                 dot(sx(data.mean()), y, BLUE, 7), dot(sx(np.median(data)), y, ORANGE, 5)]
    emit("180", "outliers.svg", 290, "Qué les hacen tres outliers a la media y la mediana", body,
         "Datos de la simulación del bloque de robustez.")


def svg_181():
    m = np.arange(1, 51)
    sx, sy = scale(1, 50, 70, 660), scale(0, 1, 230, 55)
    body = [*xaxis(sx, [1, 10, 20, 30, 40, 50], 230),
            curve(sx, sy, m, 1 - 0.95**m, RED), curve(sx, sy, m, 1 - (1 - 0.05 / m) ** m, GREEN)]
    for v in [0.0, 0.5, 1.0]:
        body.append(text(55, sy(v) + 4, f"{v:g}", 11, SOFT, "end"))
    body += [dot(sx(20), sy(1 - 0.95**20), RED), text(sx(20) + 8, sy(1 - 0.95**20) + 16, "20 tests: 64 %", 12, RED),
             *legend([("sin corregir", RED), ("Bonferroni", GREEN)], 270, 220, 160)]
    emit("181", "inflacion.svg", 310, "Probabilidad de al menos un falso positivo", body,
         "Eje horizontal: cantidad de tests independientes con H0 cierta.")

    p = [0.001, 0.012, 0.014, 0.039, 0.20]
    i = np.arange(1, 6)
    sx, sy = scale(1, 5, 90, 640), scale(0, 0.06, 240, 60)
    body = [curve(sx, sy, i, np.full(5, 0.01), RED), curve(sx, sy, i, 0.05 / (6 - i), ORANGE),
            curve(sx, sy, i, i * 0.01, GREEN), line(90, 240, 640, 240, SOFT)]
    for k, v in zip(i, p):
        body.append(text(sx(k), 258, str(k), 12, anchor="middle"))
        if v <= 0.06:
            body.append(dot(sx(k), sy(v), INK, 5))
    for v in [0, 0.02, 0.04, 0.06]:
        body.append(text(70, sy(v) + 4, f"{v:g}", 11, SOFT, "end"))
    body += [text(640, 52, "p = 0,20 queda fuera de escala", 11, SOFT, "end"),
             *legend([("Bonferroni", RED), ("Holm", ORANGE), ("BH", GREEN)], 285, 190, 140)]
    emit("181", "umbrales.svg", 325, "p-values ordenados y umbrales", body,
         "Puntos negros: p-values. Eje horizontal: posición.")

    # Mismas cifras que imprime el bloque 2 de la clase.
    rows = [("Sin corregir", 84.7, 34.6), ("Bonferroni", 14.5, 0.4), ("Holm", 14.6, 0.4), ("BH", 50.0, 4.6)]
    body = [*legend([("efectos encontrados", BLUE), ("falsos entre hallazgos", RED)], 55, 220, 190)]
    for k, (name, found, false) in enumerate(rows):
        y = 75 + k * 52
        body.append(text(170, y + 24, name, 13, anchor="end"))
        for j, (v, color) in enumerate([(found, BLUE), (false, RED)]):
            body += [rect(185, y + j * 18, v * 5, 15, color),
                     text(192 + v * 5, y + j * 18 + 12, f"{v} %", 11)]
    emit("181", "metodos.svg", 320, "Hallazgos y falsos por método", body,
         "Promedio de 400 simulaciones con 900 hipótesis nulas y 100 efectos.")


if __name__ == "__main__":
    for build in (svg_175, svg_176, svg_177, svg_178, svg_179, svg_180, svg_181):
        build()
