"""Genera los SVG de las clases 029-035 (parte 0) a partir de cálculos reales.

Uso:  python scripts/svg/p0_029_035.py
"""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from generate_class_svgs import (  # noqa: E402
    BLUE,
    GREEN,
    GRID,
    INK,
    ORANGE,
    SOFT,
    W,
    arrow,
    box,
    line,
    poly,
    rect,
    save,
    text,
)

PARTE = Path(__file__).resolve().parents[2] / "classes" / "parte-0-prerrequisitos"
PALE, BLUE_PALE, ORANGE_PALE, GREEN_PALE = "#f6f8fa", "#ddf4ff", "#fff1e5", "#dcf5ee"


def img(folder: str, name: str) -> Path:
    return PARTE / folder / "img" / name


def title(s: str) -> str:
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def note(y: float, s: str) -> str:
    return text(W / 2, y, s, 12, SOFT, "middle")


def table(x, y, widths, rows, fills=None, h=26):
    """Tabla simple: la primera fila es el encabezado; `fills` colorea celdas."""
    out = []
    for i, row in enumerate(rows):
        left = x
        for j, (w, value) in enumerate(zip(widths, row)):
            fill = (fills or {}).get((i, j), PALE if i == 0 else "#ffffff")
            out += [rect(left, y + i * h, w, h, fill, GRID),
                    text(left + w / 2, y + i * h + 17, str(value), 12, anchor="middle", bold=i == 0)]
            left += w
    return out


def bars(y0, items, unit, left=210, width=380):
    top = max(v for _, v, _ in items)
    out = []
    for i, (label, value, color) in enumerate(items):
        y = y0 + i * 46
        out += [text(left - 12, y + 19, label, 13, anchor="end"),
                rect(left, y, width * value / top, 28, color),
                text(left + width * value / top + 8, y + 19, f"{value:,.1f} {unit}", 12)]
    return out


# ── 029 ──────────────────────────────────────────────────────────────────────

VENTAS = pd.DataFrame({"tienda": ["Norte", "Norte", "Norte", "Sur", "Sur", "Sur"],
                       "mes": ["ene", "ene", "feb", "ene", "feb", "feb"],
                       "monto": [10, 20, 30, 40, 50, 70]})


def clase_029() -> None:
    folder = "029-pandas-pivot-tables-y-crosstab"
    wide = VENTAS.pivot_table(index="tienda", columns="mes", values="monto", aggfunc="mean")
    wide = wide[["ene", "feb"]]
    rows = [["tienda", "mes", "monto"]] + VENTAS.values.tolist()
    fills = {(i, j): BLUE_PALE for i in (1, 2) for j in range(3)}
    body = [title("De formato largo a tabla pivot (promedio)"),
            text(155, 54, "Largo: una fila por venta", 13, anchor="middle", bold=True),
            *table(50, 66, [75, 65, 70], rows, fills),
            *arrow(290, 150, 390, 150), text(340, 138, "pivot_table", 12, SOFT, "middle"),
            text(540, 96, "Ancho: una celda por combinación", 13, anchor="middle", bold=True),
            *table(420, 110, [90, 75, 75],
                   [["tienda", "ene", "feb"]]
                   + [[i, f"{r.ene:g}", f"{r.feb:g}"] for i, r in wide.iterrows()],
                   {(1, 1): BLUE_PALE}),
            note(272, "Las dos ventas de Norte en enero (10 y 20) se resumen en una celda: 15.")]
    save(img(folder, "pivot-anatomia.svg"), 290, "Formato largo convertido en tabla pivot", body)

    share = pd.crosstab(VENTAS.tienda, VENTAS.mes, normalize="index")[["ene", "feb"]]
    body = [title("Crosstab normalizado por fila, como mapa de calor"),
            text(300, 60, "ene", 13, anchor="middle", bold=True),
            text(440, 60, "feb", 13, anchor="middle", bold=True)]
    for i, (name, row) in enumerate(share.iterrows()):
        y = 72 + i * 70
        body.append(text(215, y + 40, name, 13, anchor="end", bold=True))
        for j, value in enumerate(row):
            fill = "#54aeff" if value > 0.5 else BLUE_PALE
            body += [rect(230 + j * 140, y, 140, 70, fill, "#ffffff"),
                     text(300 + j * 140, y + 40, f"{value:.0%}", 16, anchor="middle")]
        body.append(text(525, y + 40, "suma 100%", 12, SOFT))
    body.append(note(240, "Color más oscuro: mayor proporción dentro de la fila."))
    save(img(folder, "crosstab-calor.svg"), 258, "Proporciones por fila de un crosstab", body)


# ── 030 ──────────────────────────────────────────────────────────────────────


def clase_030() -> None:
    folder = "030-pandas-operaciones-vectorizadas-sobre-strings"
    raw = pd.Series(["  Ana@Example.COM ", "luis@example.org", None], dtype="str")
    clean = raw.str.strip().str.lower()
    domain = clean.str.extract(r"@(.+)$")[0]
    rows = [["original", "strip + lower", "dominio"]]
    for a, b, c in zip(raw, clean, domain):
        rows.append(["(faltante)" if pd.isna(v) else v.replace(" ", "·") for v in (a, b, c)])
    body = [title("Una columna de texto pasa por una cadena de métodos .str"),
            *table(45, 52, [230, 220, 180], rows, h=32),
            note(206, "El punto (·) marca un espacio. El dato faltante sigue faltante, sin error.")]
    save(img(folder, "cadena-str.svg"), 224, "Limpieza de texto paso a paso", body)

    countries = pd.Series(["Chile", "Perú", "Bolivia", "Argentina", "Uruguay"] * 20_000,
                          dtype=object)
    items = [("object", countries.memory_usage(index=False, deep=True) / 1000, ORANGE),
             ("category", countries.astype("category").memory_usage(index=False, deep=True) / 1000,
              GREEN)]
    body = [title("Memoria de 100.000 filas con 5 países distintos"),
            *bars(55, items, "kB", left=150, width=440),
            note(170, "Medido con memory_usage(deep=True). category guarda un código por fila.")]
    save(img(folder, "memoria-category.svg"), 190, "Memoria con object y category", body)


# ── 031 ──────────────────────────────────────────────────────────────────────

DIARIAS = pd.Series([10, 12, 11, 13, 15, 30, 28, 14, 16, 15, 17, 19, 34, 32],
                    index=pd.date_range("2024-01-01", periods=14, freq="D"))


def clase_031() -> None:
    folder = "031-pandas-series-de-tiempo-resampling-rolling"
    weekly = DIARIAS.resample("W").sum()
    body = [title("resample: 14 días se agrupan en 2 semanas")]
    for i, value in enumerate(DIARIAS):
        x = 45 + i * 45 + (20 if i >= 7 else 0)
        color = BLUE if i < 7 else ORANGE
        h = value * 3.2
        body += [rect(x, 170 - h, 32, h, color),
                 text(x + 16, 164 - h, str(value), 12, anchor="middle"),
                 text(x + 16, 188, str(i + 1), 11, SOFT, "middle")]
    for i, (date, total) in enumerate(weekly.items()):
        x = 45 + i * 335
        body += [*arrow(x + 151, 196, x + 151, 218),
                 *box(x + 40, 222, 222, 52, f"suma: {total}",
                      f"etiqueta: domingo {date:%d/%m}")]
    body.append(note(296, "Cada día cae en un solo grupo y el resultado tiene menos filas."))
    save(img(folder, "resample.svg"), 312, "Suma semanal de una serie diaria", body)

    roll = DIARIAS.rolling(7).mean()

    def sx(i):
        return 55 + i * 48

    def sy(v):
        return 240 - v * 5

    body = [title("rolling(7): un promedio por cada ventana de 7 días")]
    for v in (0, 10, 20, 30):
        body += [line(55, sy(v), sx(13), sy(v)), text(45, sy(v) + 4, str(v), 11, SOFT, "end")]
    body += [poly([(sx(i), sy(v)) for i, v in enumerate(DIARIAS)], BLUE, 1.8),
             poly([(sx(i), sy(v)) for i, v in enumerate(roll) if not np.isnan(v)], ORANGE, 3),
             text(70, 52, "azul: ventas diarias", 12, BLUE),
             text(240, 52, "naranja: media de 7 días", 12, ORANGE)]
    body += [text(sx(i), 258, str(i + 1), 11, SOFT, "middle") for i in range(14)]
    body.append(note(284, "Los primeros 6 días no tienen valor: la ventana todavía no está completa."))
    save(img(folder, "rolling.svg"), 300, "Serie diaria y su media móvil", body)


# ── 032 ──────────────────────────────────────────────────────────────────────


def clase_032() -> None:
    folder = "032-pandas-eval-y-query"
    df = pd.DataFrame({"precio": [50, 120, 200, 80, 150], "categoria": list("ABAAB")})
    a, b = df.precio > 100, df.categoria == "A"
    rows = [["precio", "categoria", "precio > 100", 'categoria == "A"', "and"]]
    fills = {}
    for i, (p, c, x, y) in enumerate(zip(df.precio, df.categoria, a, b), 1):
        rows.append([p, c, str(bool(x)), str(bool(y)), str(bool(x and y))])
        if x and y:
            fills.update({(i, j): GREEN_PALE for j in range(5)})
    body = [title("La condición se evalúa fila por fila"),
            *table(70, 48, [100, 110, 130, 150, 90], rows, fills),
            note(228, "Solo se conserva la fila donde las dos condiciones son verdaderas.")]
    save(img(folder, "mascara.svg"), 246, "Máscara booleana de una consulta", body)

    steps = [("Texto", '"precio > @tope"'), ("Interpretar", "columnas y @variables"),
             ("Calcular", "numexpr o Python"), ("Filtrar", "DataFrame nuevo")]
    body = [title("Qué hace df.query con el texto que le pasás")]
    for i, (name, sub) in enumerate(steps):
        x = 15 + i * 180
        body += box(x, 52, 150, 56, name, sub)
        if i < 3:
            body += arrow(x + 152, 80, x + 178, 80)
    body.append(note(136, "Interpretar el texto tiene un costo fijo: en tablas chicas se nota."))
    save(img(folder, "flujo-query.svg"), 154, "Etapas de una consulta con query", body)


# ── 033 ──────────────────────────────────────────────────────────────────────


def clase_033() -> None:
    folder = "033-polars-dataframes-modernos"
    body = [title("Eager ejecuta cada paso; lazy primero arma un plan")]
    for y, name, steps, color in (
        (52, "Eager", ["read_csv", "filter", "group_by", "resultado"], ORANGE_PALE),
        (152, "Lazy", ["scan_csv", "filter, group_by", "collect()", "resultado"], GREEN_PALE),
    ):
        subs = (["lee todo", "tabla intermedia", "tabla intermedia", "en memoria"]
                if name == "Eager" else
                ["no lee datos", "solo anota", "optimiza y ejecuta", "en memoria"])
        body.append(text(15, y + 33, name, 14, bold=True))
        for i, (step, sub) in enumerate(zip(steps, subs)):
            x = 80 + i * 160
            body += box(x, y, 135, 56, step, sub, color)
            if i < 3:
                body += arrow(x + 137, y + 28, x + 158, y + 28)
    body.append(note(238, "Al ver el plan completo, Polars puede saltarse lo que no hace falta."))
    save(img(folder, "eager-lazy.svg"), 256, "Ejecución eager y lazy", body)

    rows = [["tienda", "mes", "monto", "nota", "vendedor"],
            ["Norte", "ene", 10, "...", "..."], ["Norte", "feb", 30, "...", "..."],
            ["Sur", "ene", 40, "...", "..."], ["Sur", "feb", 50, "...", "..."]]
    fills = {(i, j): BLUE_PALE for i in (3, 4) for j in (0, 2)}
    body = [title('Pedido: suma de "monto" donde tienda es "Sur"'),
            *table(110, 50, [100] * 5, rows, fills),
            text(110, 206, "Projection pushdown: solo las columnas tienda y monto.", 13),
            text(110, 228, "Predicate pushdown: el filtro se aplica al leer.", 13),
            note(256, "En azul, los valores que llegan a la suma.")]
    save(img(folder, "pushdown.svg"), 274, "Columnas y filas que necesita la consulta", body)


# ── 034 ──────────────────────────────────────────────────────────────────────


def clase_034() -> None:
    folder = "034-parquet-arrow-pyarrow-duckdb"
    colors = [BLUE_PALE, ORANGE_PALE, GREEN_PALE]
    body = [title("La misma tabla (3 filas, 3 columnas) guardada de dos formas")]
    values = [["1", "Sur", "40"], ["2", "Norte", "10"], ["3", "Sur", "50"]]
    for y, label, order in (
        (68, "Por filas (como CSV): los colores de columna se intercalan",
         [(r, c) for r in range(3) for c in range(3)]),
        (150, "Por columnas (como Parquet): cada columna queda junta",
         [(r, c) for c in range(3) for r in range(3)]),
    ):
        body.append(text(45, y - 10, label, 13, bold=True))
        for k, (r, c) in enumerate(order):
            x = 45 + k * 70
            body += [rect(x, y, 70, 34, colors[c], SOFT),
                     text(x + 35, y + 22, values[r][c], 12, anchor="middle")]
    body += [text(45, 212, "Colores: azul = id, naranja = tienda, verde = monto.", 12, SOFT),
             note(240, "Para sumar los montos, el formato columnar lee un solo bloque.")]
    save(img(folder, "filas-columnas.svg"), 258, "Almacenamiento por filas y por columnas", body)

    with tempfile.TemporaryDirectory() as tmp:
        csv, pq = Path(tmp) / "v.csv", Path(tmp) / "v.parquet"
        con = duckdb.connect()
        con.execute("""CREATE TABLE v AS SELECT i AS id,
            CASE WHEN i % 2 = 0 THEN 'Norte' ELSE 'Sur' END AS tienda,
            (i % 100) * 1.5 AS monto FROM range(200000) t(i)""")
        con.execute(f"COPY v TO '{csv.as_posix()}' (HEADER)")
        con.execute(f"COPY v TO '{pq.as_posix()}' (FORMAT parquet, COMPRESSION zstd)")
        items = [("CSV", csv.stat().st_size / 1000, ORANGE),
                 ("Parquet (zstd)", pq.stat().st_size / 1000, GREEN)]
        con.close()
    body = [title("Tamaño en disco de 200.000 filas sintéticas"),
            *bars(55, items, "kB", left=160, width=420),
            note(170, "Datos muy repetitivos: con datos reales la reducción puede ser menor.")]
    save(img(folder, "tamanos.svg"), 190, "Tamaño de CSV y Parquet", body)


# ── 035 ──────────────────────────────────────────────────────────────────────


def clase_035() -> None:
    folder = "035-matplotlib-anatomia-figura-axes"
    body = [title("Las partes de un gráfico de matplotlib"),
            rect(20, 45, 500, 300, PALE, INK), rect(95, 95, 390, 190, "#ffffff", INK),
            text(290, 82, "Título del Axes", 14, anchor="middle", bold=True),
            text(290, 328, "Etiqueta del eje X", 12, anchor="middle"),
            text(30, 120, "Y", 14, bold=True),
            poly([(110, 260), (190, 210), (270, 225), (350, 160), (465, 125)], BLUE, 2.5),
            rect(370, 244, 100, 28, "#ffffff", GRID), line(378, 258, 400, 258, BLUE, 2.5),
            text(408, 262, "ventas", 12)]
    for i, x in enumerate((110, 230, 350, 465)):
        body += [line(x, 285, x, 291, INK), text(x, 306, str(i), 11, SOFT, "middle")]
    for y, v in ((260, "10"), (190, "20"), (120, "30")):
        body += [line(89, y, 95, y, INK), text(82, y + 4, v, 11, SOFT, "end")]
    for y, label, tx, ty in ((70, "Figure: el lienzo", 522, 60), (115, "Axes: el gráfico", 487, 105),
                             (180, "Line2D: un Artist", 410, 142), (240, "Leyenda", 473, 256),
                             (300, "Ticks del eje X", 478, 292)):
        body += [*arrow(545, y - 4, tx, ty), text(550, y, label, 13)]
    save(img(folder, "anatomia.svg"), 360, "Anatomía de una figura", body)

    body = [title("Jerarquía: qué objeto contiene a cuál"),
            *box(285, 45, 150, 54, "Figure", "fig.savefig"),
            *arrow(330, 99, 200, 130), *arrow(390, 99, 520, 130)]
    for x, name in ((120, "Axes 1"), (450, "Axes 2")):
        body += box(x, 132, 150, 54, name, "ax.plot, ax.set_title")
        for i, (child, sub) in enumerate((("Ejes", "XAxis, YAxis"), ("Datos", "líneas, puntos"),
                                          ("Textos", "título, leyenda"))):
            cx = x - 80 + i * 105
            body += [*arrow(x + 75, 186, cx + 50, 218), *box(cx, 220, 100, 54, child, sub)]
    body.append(note(300, "Una Figure puede tener varios Axes; cada Axes tiene sus propios elementos."))
    save(img(folder, "jerarquia.svg"), 316, "Árbol de objetos de matplotlib", body)


if __name__ == "__main__":
    for build in (clase_029, clase_030, clase_031, clase_032, clase_033, clase_034, clase_035):
        build()
    print("SVG generados")
