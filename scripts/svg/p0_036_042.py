"""Genera los SVG de las clases 036-042 (parte 0) a partir de cálculos reales.

Uso:  python scripts/svg/p0_036_042.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from matplotlib import colormaps
from matplotlib.colors import to_hex, to_rgb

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

PART = Path(__file__).resolve().parents[2] / "classes" / "parte-0-prerrequisitos"
FILL = "#f6f8fa"


def out(num: str, name: str, height: int, title: str, body: list[str]) -> None:
    folder = next(PART.glob(num + "-*"))
    heading = text(W / 2, 26, title, 16, anchor="middle", bold=True)
    save(folder / "img" / name, height, title, [heading, *body])


def mid(x, y, s, size=12, color=INK, bold=False):
    return text(x, y, s, size, color, "middle", bold)


def cinco_graficos() -> None:
    body = []
    for i, (name, ask) in enumerate([("Línea", "¿cómo cambia?"), ("Dispersión", "¿se relacionan?"),
                                     ("Barras", "¿quién tiene más?"), ("Histograma", "¿qué forma?"),
                                     ("Boxplot", "¿cómo difieren?")]):
        x = 12 + i * 140
        body += [rect(x, 45, 132, 160, FILL, GRID), mid(x + 66, 66, name, 13, bold=True),
                 mid(x + 66, 224, ask, 12, SOFT), line(x + 14, 190, x + 120, 190, SOFT)]
        rng = np.random.default_rng(3)
        if i == 0:
            body.append(poly([(x + 16 + 12 * k, 175 - 9 * k - float(rng.normal(0, 7)))
                              for k in range(9)], BLUE))
        elif i == 1:
            for v in rng.uniform(0, 1, 30):
                body.append(dot(x + 18 + 96 * v, 180 - 85 * v - float(rng.normal(0, 8)), BLUE, 2.5))
        elif i == 2:
            body += [rect(x + 22 + 34 * k, 190 - h, 24, h, BLUE) for k, h in enumerate([95, 55, 75])]
        elif i == 3:
            counts, _ = np.histogram(rng.normal(0, 1, 300), bins=8)
            for k, c in enumerate(counts):
                h = 100 * c / counts.max()
                body.append(rect(x + 18 + 12.5 * k, 190 - h, 11.5, h, BLUE))
        else:
            for k, (c, s) in enumerate([(140, 20), (125, 30)]):
                cx = x + 40 + 52 * k
                body += [line(cx, c - s - 18, cx, c + s + 8, SOFT),
                         rect(cx - 15, c - s, 30, 2 * s - 6, "#ddf4ff", BLUE),
                         line(cx - 15, c, cx + 15, c, ORANGE, 2.5)]
    out("036", "cinco-graficos.svg", 245, "Cinco gráficos, cinco preguntas", body)


def boxplot_anatomia() -> None:
    d = np.array([2, 4, 4, 5, 6, 7, 8, 9, 30])
    q1, med, q3 = np.percentile(d, [25, 50, 75])
    low, top = q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)
    lo, hi = d[d >= low].min(), d[d <= top].max()

    def sx(v):
        return 40 + v / 32 * 640

    body = [line(sx(lo), 110, sx(q1), 110, SOFT, 1.5), line(sx(q3), 110, sx(hi), 110, SOFT, 1.5),
            line(sx(lo), 95, sx(lo), 125, SOFT, 1.5), line(sx(hi), 95, sx(hi), 125, SOFT, 1.5),
            rect(sx(q1), 80, sx(q3) - sx(q1), 60, "#ddf4ff", BLUE),
            line(sx(med), 80, sx(med), 140, ORANGE, 3), dot(sx(30), 110, RED, 6),
            line(sx(top), 60, sx(top), 160, RED),
            mid(sx(top), 52, f"límite {top:.0f}", 12, RED),
            mid(sx(med), 70, f"mediana {med:.0f}", 12, ORANGE),
            mid(sx(q1) - 8, 158, f"Q1 = {q1:.0f}"), mid(sx(q3) + 8, 158, f"Q3 = {q3:.0f}"),
            mid(sx(lo), 86, f"bigote {lo}"), mid(sx(hi) + 18, 86, f"bigote {hi}"),
            mid(sx(30), 90, "outlier 30", 12, RED), line(40, 185, 680, 185, SOFT)]
    for v in range(0, 31, 5):
        body += [line(sx(v), 185, sx(v), 190, SOFT), mid(sx(v), 206, str(v), 11, SOFT)]
    body += [dot(sx(v), 175, SOFT, 3) for v in d]
    body.append(mid(W / 2, 228, "Días de entrega (puntos grises: los datos; los repetidos se superponen)", 12, SOFT))
    out("036", "boxplot-anatomia.svg", 245, "Anatomía de un boxplot", body)


def grilla_indices() -> None:
    body = []
    for r in range(2):
        body.append(text(30, 98 + r * 90, f"fila {r}", 13, SOFT))
        for c in range(3):
            body += box(110 + c * 190, 55 + r * 90, 175, 75, f"axes[{r}, {c}]", f"axes.flat[{r * 3 + c}]")
    body += [mid(197 + c * 190, 245, f"columna {c}", 13, SOFT) for c in range(3)]
    out("037", "grilla-indices.svg", 262, "plt.subplots(2, 3): dos formas de nombrar cada panel", body)


def gridspec_marginales() -> None:
    def cell(r, c, rs, cs, label, sub, fill):
        x, y, w, h = 120 + c * 160, 45 + r * 80, cs * 160 - 8, rs * 80 - 8
        return [rect(x, y, w, h, fill, SOFT), mid(x + w / 2, y + h / 2 - 3, label, 13, bold=True),
                mid(x + w / 2, y + h / 2 + 17, sub, 12, SOFT)]

    body = [*cell(0, 0, 1, 2, "Histograma de x", "gs[0, 0:2]", "#ddf4ff"),
            *cell(1, 0, 2, 2, "Dispersión x, y", "gs[1:3, 0:2]", "#dafbe1"),
            *cell(1, 2, 2, 1, "Histograma de y", "gs[1:3, 2]", "#fff1e5"),
            *cell(0, 2, 1, 1, "celda libre", "gs[0, 2]", "#ffffff")]
    body += [text(40, 85 + r * 80, f"fila {r}", 12, SOFT) for r in range(3)]
    body += [mid(196 + c * 160, 302, f"columna {c}", 12, SOFT) for c in range(3)]
    out("037", "gridspec-marginales.svg", 318, "Una grilla de 3 × 3 repartida en tres paneles", body)


def valor_a_color() -> None:
    cmap = colormaps["viridis"]
    body = [rect(60 + i * 6, 110, 6.5, 40, to_hex(cmap(i / 99))) for i in range(100)]
    for v in (10, 20, 30, 50):
        t = (v - 10) / 40
        x = 60 + 600 * t
        body += [line(x, 92, x, 110, INK, 1.5), mid(x, 82, f"valor {v}"),
                 mid(x, 170, f"{t:.2f}", 13, bold=True), rect(x - 12, 182, 24, 18, to_hex(cmap(t)))]
    body += [mid(360, 55, "t = (valor − 10) / (50 − 10)", 14),
             mid(360, 225, "Abajo: posición t dentro de viridis y color resultante", 12, SOFT)]
    out("038", "valor-a-color.svg", 242, "Del valor al color (vmin = 10, vmax = 50)", body)


def leyenda_ancla() -> None:
    left, top, width, height = 80, 70, 400, 200
    ax = left + 1.02 * width
    body = [rect(left, top, width, height, FILL, SOFT),
            rect(ax, top, 150, 105, "#ffffff", BLUE), dot(ax, top, RED, 5),
            mid(ax + 75, top + 25, "Leyenda", 13, bold=True)]
    for i, c in enumerate([BLUE, ORANGE, GREEN]):
        y = top + 47 + i * 20
        body += [line(ax + 15, y, ax + 45, y, c, 3), text(ax + 55, y + 4, f"Tienda {i + 1}", 12)]
        body.append(poly([(left + 10, top + 190), (left + 390, top + 130 - i * 55)], c))
    body += [text(ax - 20, 55, "ancla (1.02, 1)", 12, RED), text(left, 60, "(0, 1)", 12, SOFT),
             mid(left, 290, "(0, 0)", 12, SOFT), mid(left + width, 290, "(1, 0)", 12, SOFT),
             mid(360, 315, 'loc="upper left" apoya esa esquina de la leyenda en el ancla', 13)]
    out("038", "leyenda-ancla.svg", 332, "bbox_to_anchor: coordenadas relativas al Axes", body)


def capas_estilo() -> None:
    body = []
    for i, (name, code, lw) in enumerate([
        ("1. Por defecto", "rcParams", 1.5), ("2. Estilo", "style.context", 3),
        ("3. Ajuste temporal", "rc_context", 4), ("4. Argumento", "plot(linewidth=6)", 6)]):
        y = 50 + i * 62
        body += box(60, y, 260, 52, name, code)
        body += [line(380, y + 26, 560, y + 26, BLUE, lw), text(580, y + 31, f"grosor {lw}", 13)]
    body += arrow(35, 60, 35, 280)
    body.append(mid(360, 312, "En este ejemplo, cada capa pisa a las anteriores", 13, SOFT))
    out("039", "capas-estilo.svg", 328, "Prioridad de la configuración", body)


def color_y_gris() -> None:
    body = [mid(185, 55, "En color", 13, bold=True), mid(535, 55, "Solo luminancia", 13, bold=True)]
    for panel, left in enumerate((30, 380)):
        body.append(rect(left, 68, 310, 170, FILL, GRID))
        for i, c in enumerate(["#1f77b4", "#ff7f0e", "#2ca02c"]):
            if panel:
                r, g, b = to_rgb(c)
                v = 0.2126 * r + 0.7152 * g + 0.0722 * b
                c = to_hex((v, v, v))
            pts = [(left + 20 + 30 * k, 200 - 45 * i - 12 * np.sin(k / 1.5)) for k in range(10)]
            body.append(poly(pts, c, 3))
    body.append(mid(360, 262, "Luminancia aproximada de tres colores del ciclo por defecto", 12, SOFT))
    out("039", "color-y-gris.svg", 280, "El color se pierde al imprimir en gris", body)


def malla() -> None:
    body = [text(40, 60, "x = [-1, 0, 1]  ·  y = [0, 2]  ·  z = x² + y²", 14)]
    for j, y in enumerate([0, 2]):
        py = 210 - j * 100
        body += [line(150, py, 570, py), text(60, py + 4, f"y = {y}", 13, SOFT)]
    for i, x in enumerate([-1, 0, 1]):
        px = 180 + i * 180
        body += [line(px, 90, px, 230), mid(px, 252, f"x = {x}", 13, SOFT)]
        for j, y in enumerate([0, 2]):
            py = 210 - j * 100
            body += [dot(px, py, BLUE, 7), text(px + 12, py - 10, f"z = {x * x + y * y}", 13, bold=True)]
    out("040", "malla.svg", 270, "meshgrid: cada x se combina con cada y", body)


def contornos() -> None:
    cx, cy, scale = 240, 195, 22.0  # píxeles por unidad
    cmap = colormaps["viridis"]
    body = []
    axis = np.linspace(-6, 6, 49)
    half = (axis[1] - axis[0]) / 2
    step = 2 * half * scale
    for x in axis[:-1]:
        for y in axis[:-1]:
            z = np.sin(np.hypot(x + half, y + half))
            body.append(rect(cx + x * scale, cy - y * scale - step, step + 0.5, step + 0.5,
                             to_hex(cmap((z + 1) / 2))))
    for r in (np.pi / 2, np.pi, 3 * np.pi / 2):
        a = np.linspace(0, 2 * np.pi, 90)
        body.append(poly([(cx + r * scale * np.cos(t), cy - r * scale * np.sin(t)) for t in a], "#ffffff", 1))
    body += [rect(430 + i * 2, 150, 2.5, 24, to_hex(cmap(i / 99))) for i in range(100)]
    body += [mid(430, 192, "-1"), mid(530, 192, "0"), mid(630, 192, "1"), mid(530, 138, "altura z", 13),
             text(405, 240, "Anillos blancos: igual altura", 13),
             text(405, 262, "z = sin(distancia al centro)", 13, SOFT),
             mid(240, 350, "x de -6 a 6, y de -6 a 6", 12, SOFT)]
    out("040", "contornos.svg", 368, "La superficie vista desde arriba", body)


def facetas() -> None:
    rng = np.random.default_rng(42)
    body = []
    # Mismo orden de generación que el código de la lección: especie y luego sexo.
    for c, (esp, ma, mm, color) in enumerate([("A", 190, 3700, BLUE), ("B", 196, 3750, ORANGE),
                                              ("C", 217, 5100, GREEN)]):
        for r, (sexo, extra) in enumerate([("F", -200), ("M", 200)]):
            left, top = 70 + c * 215, 50 + r * 150
            body += [rect(left, top, 200, 135, FILL, GRID),
                     mid(left + 100, top + 18, f"sexo = {sexo} | especie = {esp}", 12, bold=True)]
            aleta = rng.normal(ma, 6, 40)
            masa = mm + extra + 25 * (aleta - ma) + rng.normal(0, 250, 40)
            for a, m in zip(aleta, masa):
                body.append(dot(left + 10 + (a - 170) / 70 * 180, top + 128 - (m - 2800) / 3300 * 100, color, 2.5))
    body += [mid(390, 366, "Aleta (mm), misma escala en todos", 12, SOFT),
             text(8, 122, "masa (g)", 12, SOFT), text(8, 272, "masa (g)", 12, SOFT)]
    out("041", "facetas.svg", 382, "row=sexo, col=especie (datos sintéticos)", body)


def niveles() -> None:
    body = []
    for i, (top, subs) in enumerate([("relplot", ["scatterplot", "lineplot"]),
                                     ("displot", ["histplot", "kdeplot", "ecdfplot"]),
                                     ("catplot", ["boxplot", "violinplot", "barplot"])]):
        x = 30 + i * 230
        body += box(x, 50, 200, 55, top, "figure-level: FacetGrid", "#ddf4ff", BLUE)
        body += arrow(x + 100, 108, x + 100, 138)
        body.append(rect(x, 140, 200, 100, FILL, SOFT))
        body += [mid(x + 100, 166 + k * 24, s, 13) for k, s in enumerate(subs)]
    body.append(mid(360, 266, "Abajo: funciones axes-level (aceptan ax=). Lista no completa.", 12, SOFT))
    out("041", "niveles.svg", 282, "Dos niveles de funciones en seaborn", body)


def orden_coordenadas() -> None:
    def pt(lng, lat):
        return 60 + (lng + 180) / 360 * 600, 50 + (90 - lat) / 180 * 300

    body = [rect(60, 50, 600, 300, FILL, SOFT)]
    body += [line(pt(lng, 0)[0], 50, pt(lng, 0)[0], 350) for lng in range(-120, 121, 60)]
    body += [line(60, pt(0, lat)[1], 660, pt(0, lat)[1]) for lat in (-60, -30, 30, 60)]
    body += [line(60, 200, 660, 200, SOFT), line(360, 50, 360, 350, SOFT),
             text(560, 194, "ecuador", 12, SOFT), text(366, 66, "Greenwich", 12, SOFT)]
    good, bad = pt(-70.67, -33.45), pt(-33.45, -70.67)
    body += [rect(good[0] + 8, good[1] - 11, 215, 20, FILL), rect(bad[0] + 8, bad[1] - 11, 205, 20, FILL)]
    body += [dot(*good, GREEN, 7), text(good[0] + 12, good[1] + 4, "lat -33.45, lng -70.67 (Santiago)", 12, GREEN),
             dot(*bad, RED, 7), text(bad[0] + 12, bad[1] + 4, "invertido: lat -70.67, lng -33.45", 12, RED),
             mid(360, 372, "Esquema sin continentes: longitud en horizontal, latitud en vertical", 12, SOFT)]
    out("042", "orden-coordenadas.svg", 388, "Invertir latitud y longitud cambia el lugar", body)


def total_o_tasa() -> None:
    casos, hab = np.array([500, 200]), np.array([1_000_000, 100_000])
    body = []
    for left, title, vals in ((40, "Casos totales", casos), (390, "Casos por 100.000", casos / hab * 1e5)):
        body += [mid(left + 145, 55, title, 13, bold=True), line(left, 230, left + 290, 230, SOFT)]
        for i, (name, v, c) in enumerate(zip(["Norte", "Sur"], vals, [BLUE, ORANGE])):
            h = 140 * v / vals.max()
            x = left + 45 + i * 120
            body += [rect(x, 230 - h, 80, h, c), mid(x + 40, 222 - h, f"{v:.0f}"), mid(x + 40, 250, name)]
    body.append(mid(360, 276, "Datos inventados; cada panel tiene su propia escala", 12, SOFT))
    out("042", "total-o-tasa.svg", 292, "El indicador elegido cambia la conclusión", body)


if __name__ == "__main__":
    for make in (cinco_graficos, boxplot_anatomia, grilla_indices, gridspec_marginales,
                 valor_a_color, leyenda_ancla, capas_estilo, color_y_gris, malla, contornos,
                 facetas, niveles, orden_coordenadas, total_o_tasa):
        make()
