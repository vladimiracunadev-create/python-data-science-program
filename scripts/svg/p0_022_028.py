"""Genera los SVG de las clases 022-028 (parte 0) a partir de cálculos reales con pandas.

Uso:  python scripts/svg/p0_022_028.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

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
    poly,
    rect,
    save,
    text,
)

ROOT = Path(__file__).resolve().parents[2] / "classes" / "parte-0-prerrequisitos"
BLUE_BG, GREEN_BG, ORANGE_BG, GREY_BG = "#ddf4ff", "#e6f4ea", "#fff1e0", "#f6f8fa"


def img(number: str, name: str) -> Path:
    return next(ROOT.glob(f"{number}-*")) / "img" / name


def title(s: str) -> str:
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def note(y: float, s: str) -> str:
    return text(W / 2, y, s, 12, SOFT, "middle")


def fmt(v) -> str:
    if pd.isna(v):
        return "NaN"
    if isinstance(v, (float, np.floating)):
        return f"{v:g}"
    return str(v)


def table(x, y, rows, width=70, fills=None, head=True):
    """Rejilla de celdas; ``fills`` asigna color a una fila (int) o celda (fila, col)."""
    fills = fills or {}
    out = []
    for r, row in enumerate(rows):
        for c, value in enumerate(row):
            base = GREY_BG if head and r == 0 else "#ffffff"
            fill = fills.get((r, c), fills.get(r, base))
            out += [rect(x + c * width, y + r * 26, width, 26, fill, GRID),
                    text(x + c * width + width / 2, y + r * 26 + 17, fmt(value) if value != "" else "",
                         12, anchor="middle", bold=head and r == 0)]
    return out


def label(x, y, s, color=INK):
    return text(x, y, s, 13, color, "middle", True)


def frame_rows(df: pd.DataFrame, name: str = "") -> list[list]:
    return [[name, *df.columns]] + [[i, *df.loc[i]] for i in df.index]


def series_rows(s: pd.Series, name: str) -> list[list]:
    return [["índice", name]] + [[i, v] for i, v in s.items()]


# ── 022 ──────────────────────────────────────────────────────────────────────

def c022() -> None:
    rows = [["", "ciudad", "ventas", "activa"], ["a", "Lima", 120, True],
            ["b", "Quito", 95, False], ["c", "Cali", 143, True]]
    fills = {(r, 0): BLUE_BG for r in range(1, 4)}
    fills.update({(r, 2): GREEN_BG for r in range(1, 4)})
    body = [title("Anatomía de un DataFrame")] + table(190, 70, rows, 90, fills)
    body += [label(120, 132, "index", BLUE), *arrow(145, 128, 188, 128),
             label(415, 56, "una columna es una Series", GREEN),
             label(615, 88, "columns"), *arrow(580, 84, 552, 84),
             note(200, "Cada columna tiene su dtype; todas comparten el mismo index.")]
    save(img("022", "anatomia.svg"), 218, "Anatomía de un DataFrame: index, columnas y valores", body)

    s1 = pd.Series({"ana": 10, "beto": 20, "caro": 30})
    s2 = pd.Series({"caro": 1, "ana": 2, "dani": 3})
    total = s1 + s2
    body = [title("La suma empareja por etiqueta, no por posición")]
    body += table(60, 70, series_rows(s1, "s1"), 80) + table(280, 70, series_rows(s2, "s2"), 80)
    body += table(500, 70, series_rows(total, "s1 + s2"), 80,
                  {i + 1: ORANGE_BG for i, v in enumerate(total) if pd.isna(v)})
    body += [label(250, 126, "+"), label(470, 126, "="),
             note(235, "En naranja: la etiqueta está en una sola Series, así que el resultado es NaN.")]
    save(img("022", "alineacion.svg"), 252, "Suma de dos Series alineadas por índice", body)


# ── 023 ──────────────────────────────────────────────────────────────────────

def c023() -> None:
    df = pd.DataFrame({"x": list("ABCDE")}, index=[2, 3, 4, 5, 6])
    body = [title("El mismo 2:4 selecciona filas distintas")]
    for left, name, picked, color in [(120, "df.loc[2:4]", df.loc[2:4].index, GREEN_BG),
                                      (440, "df.iloc[2:4]", df.iloc[2:4].index, ORANGE_BG)]:
        rows = [["posición", "etiqueta", "x"]] + [[p, i, v] for p, (i, v) in enumerate(df.x.items())]
        fills = {p + 1: color for p, i in enumerate(df.index) if i in picked}
        body += [label(left + 105, 56, name)] + table(left, 68, rows, 70, fills)
    body += [note(250, "loc busca etiquetas e incluye el final; iloc cuenta posiciones y lo excluye.")]
    save(img("023", "loc-iloc.svg"), 268, "Comparación de loc e iloc sobre un índice 2 a 6", body)

    body = [title("Asignar en un paso o en dos (pandas 3)")]
    body.append(label(360, 58, "df[df.edad > 30]['nivel'] = 'senior'", RED))
    body += box(40, 72, 170, 55, "df", "original")
    body += box(275, 72, 170, 55, "df[máscara]", "copia temporal", ORANGE_BG)
    body += box(510, 72, 170, 55, "se modifica", "y se descarta", ORANGE_BG)
    body += arrow(210, 99, 275, 99) + arrow(445, 99, 510, 99)
    body.append(label(360, 164, "df.loc[df.edad > 30, 'nivel'] = 'senior'", GREEN))
    body += box(150, 178, 170, 55, "df.loc[filas, col]", "una sola operación", GREEN_BG)
    body += box(400, 178, 170, 55, "df", "queda modificado", GREEN_BG)
    body += arrow(320, 205, 400, 205)
    save(img("023", "asignacion.svg"), 250, "Asignación encadenada frente a asignación con loc", body)


# ── 024 ──────────────────────────────────────────────────────────────────────

def c024() -> None:
    a = pd.Series({"pan": 5, "leche": 3, "huevo": np.nan, "te": np.nan})
    b = pd.Series({"pan": 2, "huevo": 4, "cafe": 1, "te": np.nan})
    out = pd.DataFrame({"a": a, "b": b, "a + b": a + b, "add(fill=0)": a.add(b, fill_value=0)})
    rows = frame_rows(out, "producto")
    fills = {(r, 4): GREEN_BG for r in range(1, len(rows))}
    fills.update({(r, 3): ORANGE_BG for r in range(1, len(rows))})
    body = [title("fill_value completa el lado que falta")] + table(85, 50, rows, 110, fills)
    body.append(note(235, "Si faltan los dos lados (te), el resultado sigue siendo NaN."))
    save(img("024", "fill-value.svg"), 252, "Suma con y sin fill_value", body)

    s = pd.Series(["S", "M", "XL"])
    mapping = {"S": 1, "M": 2}
    mapped, replaced = s.map(mapping), s.map(lambda v: mapping.get(v, v))
    assert replaced.tolist() == s.replace(mapping).tolist()  # nosec B101 - comprobacion interna
    rows = [["original", "map(dict)", "replace(dict)"]]
    rows += [[o, "NaN" if pd.isna(m) else int(m), r] for o, m, r in zip(s, mapped, replaced)]
    body = [title("Qué pasa con un valor que no está en el diccionario")]
    body += table(195, 50, rows, 110, {(3, 1): ORANGE_BG, (3, 2): GREEN_BG})
    body.append(note(180, "Diccionario: S → 1, M → 2. XL no figura."))
    save(img("024", "map-replace.svg"), 198, "Diferencia entre map y replace", body)


# ── 025 ──────────────────────────────────────────────────────────────────────

def c025() -> None:
    df = pd.DataFrame({"edad": [25, np.nan, 40, 31], "ciudad": ["Lima", "Quito", None, "Cali"],
                       "ingreso": [900, np.nan, np.nan, 1200]})
    mask = df.isna()
    body = [title("De los datos a la máscara de faltantes")]
    for left, frame in [(30, df), (400, mask)]:
        rows = [list(frame.columns)] + [[fmt(v) for v in r] for r in frame.itertuples(index=False)]
        fills = {(r + 1, c): ORANGE_BG for r, c in zip(*np.where(mask))}
        body += table(left, 62, rows, 96, fills)
    body += [label(174, 50, "df"), label(544, 50, "df.isna()"), *arrow(325, 127, 395, 127),
             note(220, "Faltantes por columna: " + ", ".join(f"{k} {v}" for k, v in mask.sum().items()))]
    save(img("025", "mascara.svg"), 238, "Tabla con faltantes y su máscara booleana", body)

    s = pd.Series([10, np.nan, np.nan, 16, np.nan, 20])
    body = [title("Tres maneras de rellenar la misma serie")]
    for i, (name, filled, color) in enumerate([("ffill", s.ffill(), BLUE), ("bfill", s.bfill(), ORANGE),
                                               ("interpolate", s.interpolate(), GREEN)]):
        left = 30 + i * 232

        def sx(k, left=left):
            return left + 12 + k * 36

        def sy(v):
            return 220 - (v - 9) * 13

        pts = [(sx(k), sy(v)) for k, v in enumerate(filled)]
        body += [rect(left, 60, 204, 175, "none", GRID), label(left + 102, 50, name, color),
                 poly(pts, color)]
        for k, v in enumerate(filled):
            real = not pd.isna(s[k])
            body.append(dot(*pts[k], INK if real else color, 4.5))
            below = name == "ffill" or (name == "bfill" and k == 0)
            dx = -9 if name == "interpolate" else 0
            body.append(text(pts[k][0] + dx, pts[k][1] + (18 if below else -9), f"{v:g}", 11,
                             anchor="middle"))
    body.append(note(260, "Puntos negros: datos observados. Puntos de color: valores rellenados."))
    save(img("025", "rellenos.svg"), 278, "Comparación de ffill, bfill e interpolate", body)


# ── 026 ──────────────────────────────────────────────────────────────────────

def sales() -> pd.Series:
    idx = pd.MultiIndex.from_product([["Chile", "Perú"], [2024, 2025]], names=["pais", "año"])
    return pd.Series([10, 12, 7, 9], index=idx, name="ventas")


def c026() -> None:
    s = sales()
    body = [title("Cada fila se identifica con una tupla")]
    body += box(290, 45, 140, 55, "ventas", "Series")
    for i, country in enumerate(["Chile", "Perú"]):
        cx = 200 + i * 320
        body += box(cx - 70, 130, 140, 55, country, "nivel pais", BLUE_BG)
        body += arrow(360, 100, cx, 130)
        for j, (year, value) in enumerate(s.loc[country].items()):
            x = cx - 150 + j * 160
            body += box(x, 215, 140, 55, str(year), f"ventas = {value}", GREEN_BG)
            body += arrow(cx, 185, x + 70, 215)
    save(img("026", "jerarquia.svg"), 288, "Jerarquía país y año de un MultiIndex", body)

    wide = s.unstack("año")
    long_rows = [["pais", "año", "ventas"]] + [[p, a, v] for (p, a), v in s.items()]
    body = [title("unstack lleva un nivel a las columnas; stack lo devuelve")]
    body += table(40, 60, long_rows, 70) + table(460, 73, frame_rows(wide, "pais"), 70)
    body += [label(355, 82, "unstack('año')", GREEN), *arrow(280, 95, 430, 95),
             label(355, 152, "stack()", BLUE), *arrow(430, 135, 280, 135),
             note(218, "Largo: una fila por combinación. Ancho: una columna por año.")]
    save(img("026", "unstack.svg"), 236, "Paso de formato largo a ancho con unstack", body)


# ── 027 ──────────────────────────────────────────────────────────────────────

def c027() -> None:
    left = pd.DataFrame({"id": [1, 2, 3], "nombre": ["Ana", "Beto", "Caro"]})
    right = pd.DataFrame({"id": [1, 1, 3, 4], "monto": [50, 20, 70, 90]})
    body = [title("Filas que conserva cada tipo de join")]
    colors = {"both": GREEN_BG, "left_only": BLUE_BG, "right_only": ORANGE_BG}
    for i, how in enumerate(["inner", "left", "right", "outer"]):
        m = left.merge(right, on="id", how=how, indicator=True)
        rows = [["id", "monto"]] + [[r.id, fmt(r.monto) if pd.isna(r.monto) else int(r.monto)]
                                    for r in m.itertuples()]
        fills = {k + 1: colors[v] for k, v in enumerate(m["_merge"])}
        x = 30 + i * 175
        body += [label(x + 68, 56, f"{how}: {len(m)} filas")] + table(x, 68, rows, 68, fills)
    body += [note(250, "Izquierda: ids 1, 2, 3. Derecha: ids 1, 1, 3, 4."),
             note(270, "Verde: en ambos. Azul: solo izquierda. Naranja: solo derecha.")]
    save(img("027", "tipos-join.svg"), 288, "Resultados de inner, left, right y outer", body)

    a = pd.DataFrame({"k": ["x", "x"], "a": ["a1", "a2"]})
    b = pd.DataFrame({"k": ["x", "x", "x"], "b": ["b1", "b2", "b3"]})
    m = a.merge(b, on="k")
    body = [title(f"Clave repetida en los dos lados: {len(a)} × {len(b)} = {len(m)} filas")]
    body += table(40, 60, [list(a.columns), *a.values.tolist()], 65)
    body += table(235, 60, [list(b.columns), *b.values.tolist()], 65)
    body += table(480, 60, [list(m.columns), *m.values.tolist()], 65)
    body += [label(202, 105, "+"), *arrow(385, 100, 460, 100)]
    save(img("027", "muchos-a-muchos.svg"), 258, "Multiplicación de filas en un merge muchos a muchos", body)


# ── 028 ──────────────────────────────────────────────────────────────────────

def shop() -> pd.DataFrame:
    return pd.DataFrame({"tienda": list("ABABA"), "venta": [10, 40, 20, 60, 30]})


def c028() -> None:
    df = shop()
    body = [title("Dividir, aplicar y combinar")]
    body += table(30, 80, [list(df.columns), *df.values.tolist()], 65)
    for i, (key, group) in enumerate(df.groupby("tienda")):
        y = 55 + i * 130
        body += table(260, y, [list(group.columns), *group.values.tolist()], 65,
                      {r: [BLUE_BG, GREEN_BG][i] for r in range(1, len(group) + 1)})
        body += arrow(165, 158, 255, y + 40) + arrow(395, y + 40, 520, 143 + i * 26)
    total = df.groupby("tienda")["venta"].sum()
    body += table(525, 104, series_rows(total, "suma"), 75, {1: BLUE_BG, 2: GREEN_BG})
    body += [label(95, 68, "datos"), label(325, 45, "split"), label(600, 92, "combine"),
             label(457, 160, "sum")]
    save(img("028", "split-apply-combine.svg"), 300, "Patrón split-apply-combine con ventas por tienda", body)

    g = df.groupby("tienda")["venta"]
    agg = g.mean()
    trans = g.transform("mean")
    kept = df.groupby("tienda").filter(lambda d: d["venta"].mean() > 30)
    body = [title("La forma del resultado distingue a cada método")]
    body += [label(115, 56, f"agg: {len(agg)} filas")]
    body += table(40, 68, series_rows(agg, "media"), 75)
    body += [label(355, 56, f"transform: {len(trans)} filas")]
    body += table(280, 68, [["fila", "tienda", "media"]]
                  + [[i, t, v] for i, (t, v) in enumerate(zip(df.tienda, trans))], 50)
    body += [label(590, 56, f"filter: {len(kept)} filas")]
    body += table(495, 68, [["fila", "tienda", "venta"]]
                  + [[i, r.tienda, r.venta] for i, r in kept.iterrows()], 63)
    body.append(note(250, "filter conserva las tiendas cuya venta media supera 30."))
    save(img("028", "formas.svg"), 268, "Formas de salida de agg, transform y filter", body)


if __name__ == "__main__":
    for build in (c022, c023, c024, c025, c026, c027, c028):
        build()
    print("SVG de las clases 022-028 generados")
