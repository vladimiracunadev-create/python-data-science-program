"""Genera los SVG de las clases 015-021 (parte 0) a partir de cálculos reales.

Uso:  python scripts/svg/p0_015_021.py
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

ROOT = Path(__file__).resolve().parents[2] / "classes" / "parte-0-prerrequisitos"
PLAIN, HOT, COOL, WARM = "#f6f8fa", "#fde8cc", "#ddf4ff", "#d8f3ec"


def img(number: str, name: str) -> Path:
    return next(ROOT.glob(f"{number}-*")) / "img" / name


def title(s: str) -> str:
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def note(y: float, s: str) -> str:
    return text(W / 2, y, s, 12, SOFT, "middle")


def label(x, y, s, color=INK, bold=False, size=13):
    return text(x, y, s, size, color, "middle", bold)


def grid(x, y, values, fills=None, cw=46, ch=30, color=INK):
    """Tabla de celdas; ``values`` es una lista de filas."""
    out = []
    for i, row in enumerate(values):
        for j, v in enumerate(row):
            fill = fills[i][j] if fills else PLAIN
            out.append(rect(x + j * cw, y + i * ch, cw, ch, fill, SOFT))
            out.append(label(x + j * cw + cw / 2, y + i * ch + ch / 2 + 5, str(v), color))
    return out


def fmt(a) -> list:
    return [f"{v:g}" for v in a]


# ── 015: ufuncs ─────────────────────────────────────────────────────────────

def elementwise() -> None:
    precios = np.array([100, 250, 80, 40])
    cant = np.array([2, 1, 5, 10])
    total = precios * cant
    body = [title("Una ufunc opera posición por posición")]
    for row, (name, values, fill) in enumerate(
        [("precios", precios, COOL), ("cantidades", cant, HOT), ("precios * cantidades", total, WARM)]
    ):
        y = 55 + row * 60
        body.append(text(40, y + 20, name, 13, INK))
        body += grid(260, y, [fmt(values)], [[fill] * 4], cw=90)
    for j in range(4):
        x = 305 + j * 90
        body += arrow(x, 147, x, 173)
    body.append(note(240, "Cada columna se calcula por separado; el bucle ocurre en código compilado."))
    save(img("015", "elemento-a-elemento.svg"), 255, "Operación elemento a elemento", body)


def where_flow() -> None:
    notas = np.array([5.5, 3.0, 4.0, 2.5])
    cond = notas >= 4
    out = np.where(cond, "aprobó", "reprobó")
    body = [title("np.where(notas >= 4, 'aprobó', 'reprobó')")]
    rows = [("notas", fmt(notas), [PLAIN] * 4),
            ("notas >= 4", [str(bool(c)) for c in cond], [WARM if c else HOT for c in cond]),
            ("resultado", list(out), [WARM if c else HOT for c in cond])]
    for row, (name, values, fills) in enumerate(rows):
        y = 55 + row * 52
        body.append(text(60, y + 20, name, 13))
        body += grid(220, y, [values], [fills], cw=100)
    body.append(note(225, "La condición produce booleanos y cada booleano elige uno de dos valores."))
    save(img("015", "where.svg"), 240, "Selección con np.where", body)


# ── 016: agregaciones ───────────────────────────────────────────────────────

VENTAS = np.array([[10, 20, 30], [40, 50, 60]])


def axes_collapse() -> None:
    col, row = VENTAS.sum(axis=0), VENTAS.sum(axis=1)
    body = [title("El eje que indicás es el que desaparece")]
    for left, name in [(60, "sum(axis=0): baja por las filas"), (420, "sum(axis=1): recorre las columnas")]:
        body.append(label(left + 100, 55, name, BLUE, True))
        body += grid(left + 25, 70, [fmt(r) for r in VENTAS], cw=50)
    for j in range(3):
        body += arrow(110 + j * 50, 134, 110 + j * 50, 162)
    body += grid(85, 168, [fmt(col)], [[WARM] * 3], cw=50)
    for i in range(2):
        body += arrow(600, 85 + i * 30, 632, 85 + i * 30)
    body += grid(640, 70, [[f"{v:g}"] for v in row], [[WARM]] * 2, cw=50)
    body += [label(160, 218, "shape (3,): un total por columna", SOFT),
             label(530, 168, "shape (2,): un total por fila", SOFT),
             note(250, "Matriz de partida: shape (2, 3), dos filas y tres columnas.")]
    save(img("016", "ejes.svg"), 265, "Reducción por eje en una matriz", body)


def mean_median() -> None:
    data = np.array([2, 3, 3, 4, 5, 5, 6, 40])
    mean, median = data.mean(), np.median(data)
    sx = lambda v: 50 + v / 42 * 620  # noqa: E731
    body = [title("Un valor extremo arrastra la media, no la mediana"), line(50, 130, 670, 130, SOFT)]
    for v in range(0, 41, 5):
        body += [line(sx(v), 130, sx(v), 136, SOFT), label(sx(v), 151, str(v), SOFT, size=11)]
    seen: dict = {}
    for v in data:
        seen[v] = seen.get(v, 0) + 1
        body.append(dot(sx(v), 130 - 14 * seen[v], BLUE, 6))
    body += [line(sx(median), 62, sx(median), 130, GREEN, 2), line(sx(mean), 62, sx(mean), 130, RED, 2),
             text(sx(median) - 6, 58, f"mediana = {median:g}", 13, GREEN, "end", True),
             text(sx(mean) + 6, 58, f"media = {mean:g}", 13, RED, "start", True),
             note(180, "Datos: 2, 3, 3, 4, 5, 5, 6 y 40.")]
    save(img("016", "media-mediana.svg"), 195, "Media y mediana con un valor extremo", body)


# ── 017: broadcasting ───────────────────────────────────────────────────────

def broadcast_sum() -> None:
    a = np.array([[0], [10], [20]])
    b = np.array([1, 2, 3, 4])
    c = a + b
    body = [title("Shapes (3, 1) y (4,) producen (3, 4)")]
    ghost_a = [[PLAIN] * 4 for _ in range(3)]
    for r in ghost_a:
        r[0] = COOL
    body += grid(30, 80, [fmt([v] * 4) for v in a[:, 0]], ghost_a, cw=40)
    body.append(label(215, 130, "+", size=20))
    body += grid(240, 80, [fmt(b)] * 3, [[HOT] * 4, [PLAIN] * 4, [PLAIN] * 4], cw=40)
    body.append(label(425, 130, "=", size=20))
    body += grid(450, 80, [fmt(r) for r in c], [[WARM] * 4] * 3, cw=55)
    body += [label(110, 65, "a: (3, 1)", BLUE, True), label(320, 65, "b: (4,)", ORANGE, True),
             label(560, 65, "a + b: (3, 4)", GREEN, True),
             note(200, "Las celdas de color son los datos reales; las grises se repiten sin copiarse.")]
    save(img("017", "estiramiento.svg"), 215, "Estiramiento virtual en broadcasting", body)


def broadcast_rules() -> None:
    body = [title("Alineá las shapes por la derecha")]
    cases = [("(3, 4) y (4,)", [["3", "4"], ["1", "4"], ["3", "4"]], True),
             ("(3, 4) y (3,)", [["3", "4"], ["1", "3"], ["-", "error"]], False)]
    for i, (name, rows, ok) in enumerate(cases):
        left = 90 + i * 360
        color = WARM if ok else HOT
        body.append(label(left + 90, 55, name, GREEN if ok else RED, True))
        body += grid(left + 20, 70, rows, [[PLAIN] * 2, [COOL, PLAIN], [color] * 2], cw=70)
        for k, tag in enumerate(["A", "B", "res."]):
            body.append(text(left - 15, 90 + k * 30, tag, 12, SOFT))
    body += [label(180, 188, "4 con 4 coincide; 1 se estira a 3", SOFT),
             label(540, 188, "4 contra 3 y ninguno es 1", SOFT),
             note(218, "La celda azul es el 1 que NumPy agrega a la izquierda de la shape más corta.")]
    save(img("017", "reglas.svg"), 232, "Reglas de alineación de shapes", body)


# ── 018: máscaras y fancy indexing ──────────────────────────────────────────

LLUVIA = np.array([0, 12, 3, 0, 55, 7])


def mask_select() -> None:
    mask = LLUVIA > 5
    body = [title("Máscara booleana: lluvia[lluvia > 5]")]
    fills = [WARM if m else PLAIN for m in mask]
    for row, (name, values) in enumerate([("lluvia", fmt(LLUVIA)),
                                          ("lluvia > 5", [str(bool(m)) for m in mask])]):
        y = 55 + row * 45
        body.append(text(60, y + 20, name, 13))
        body += grid(200, y, [values], [fills], cw=70)
    body += arrow(410, 135, 410, 170)
    chosen = LLUVIA[mask]
    body.append(text(60, 198, "resultado", 13))
    body += grid(305, 178, [fmt(chosen)], [[WARM] * len(chosen)], cw=70)
    body.append(note(232, "Solo pasan las posiciones con True. El resultado es una copia."))
    save(img("018", "mascara.svg"), 247, "Selección con máscara booleana", body)


def view_copy() -> None:
    a = np.array([10, 20, 30, 40])
    view = a[:2]
    copy = a[[0, 1]]
    view[0] = 99
    copy[1] = -1
    body = [title("Vista comparte datos; copia tiene los suyos")]
    body.append(text(40, 100, "original a", 13, INK, bold=True))
    body += grid(190, 80, [fmt(a)], [[HOT, PLAIN, PLAIN, PLAIN]], cw=60)
    body.append(label(130, 175, "vista = a[:2]", BLUE, True))
    body += grid(70, 185, [fmt(view)], [[HOT, COOL]], cw=60)
    body.append(label(550, 175, "copia = a[[0, 1]]", ORANGE, True))
    body += grid(490, 185, [fmt(copy)], [[PLAIN, HOT]], cw=60)
    body += arrow(130, 160, 200, 115)
    body += [label(130, 238, "escribir 99 cambió a", SOFT), label(550, 238, "escribir -1 no cambió a", SOFT),
             note(268, "La copia se tomó antes de escribir: conserva el 10.")]
    save(img("018", "vista-copia.svg"), 282, "Diferencia entre vista y copia", body)


# ── 019: ordenar y buscar ───────────────────────────────────────────────────

PUNTOS = np.array([70, 95, 60, 88, 75])


def argsort_map() -> None:
    order = PUNTOS.argsort()
    body = [title("argsort devuelve posiciones, no valores")]
    rows = [("posición", [str(i) for i in range(5)], 55), ("puntos", fmt(PUNTOS), 85),
            ("argsort()", [str(i) for i in order], 175), ("puntos[orden]", fmt(PUNTOS[order]), 205)]
    for name, values, y in rows:
        body.append(text(80, y + 20, name, 13))
        body += grid(250, y, [values], [[COOL if y < 150 else WARM] * 5], cw=70)
    for new, old in enumerate(order):
        body.append(line(285 + old * 70, 115, 285 + new * 70, 175, SOFT, 1.2))
    body.append(note(260, "Cada línea une un dato con el lugar que ocupa una vez ordenado."))
    save(img("019", "argsort.svg"), 275, "Funcionamiento de argsort", body)


def searchsorted_fig() -> None:
    cortes = np.array([40, 60, 80])
    sx = lambda v: 60 + v / 100 * 600  # noqa: E731
    body = [title("searchsorted dice en qué tramo cae cada valor"), line(60, 110, 660, 110, SOFT, 2)]
    for c in cortes:
        body += [line(sx(c), 90, sx(c), 130, INK, 2), label(sx(c), 148, str(c))]
    for left, right, i in [(0, 40, 0), (40, 60, 1), (60, 80, 2), (80, 100, 3)]:
        body.append(label(sx((left + right) / 2), 175, f"índice {i}", BLUE, True))
    for v in [35, 72, 95]:
        i = int(np.searchsorted(cortes, v))
        body += [dot(sx(v), 110, ORANGE, 7), label(sx(v), 78, f"{v} → {i}", ORANGE, True)]
    body.append(note(205, "Cortes ordenados: [40, 60, 80]. Hay un tramo más que cortes."))
    save(img("019", "searchsorted.svg"), 220, "Tramos de searchsorted", body)


# ── 020: álgebra lineal ─────────────────────────────────────────────────────

def matmul_fig() -> None:
    A = np.array([[1, 2], [3, 4]])
    B = np.array([[5, 6], [7, 8]])
    C = A @ B
    body = [title("A @ B: cada celda es fila de A por columna de B")]
    body += grid(80, 80, [fmt(r) for r in A], [[COOL] * 2, [PLAIN] * 2])
    body.append(label(205, 115, "@", size=20))
    body += grid(240, 80, [fmt(r) for r in B], [[HOT, PLAIN]] * 2)
    body.append(label(365, 115, "=", size=20))
    body += grid(400, 80, [fmt(r) for r in C], [[WARM, PLAIN], [PLAIN] * 2])
    body += [label(126, 65, "A", BLUE, True), label(286, 65, "B", ORANGE, True),
             label(446, 65, "C", GREEN, True),
             label(360, 175, f"C[0, 0] = 1·5 + 2·7 = {C[0, 0]}", GREEN, True),
             note(205, "Las columnas de A tienen que ser tantas como las filas de B.")]
    save(img("020", "producto.svg"), 220, "Producto matricial fila por columna", body)


def system_fig() -> None:
    A, b = np.array([[2.0, 1.0], [1.0, 3.0]]), np.array([5.0, 10.0])
    sol = np.linalg.solve(A, b)
    sx = lambda v: 220 + v / 5 * 300  # noqa: E731
    sy = lambda v: 300 - v / 5 * 250  # noqa: E731
    body = [title("Resolver Ax = b es hallar dónde se cruzan las rectas"),
            rect(220, 50, 300, 250, "none", GRID)]
    for v in range(6):
        body += [label(sx(v), 316, str(v), SOFT, size=11), text(212, sy(v) + 4, str(v), 11, SOFT, "end")]
    for (a1, a2), t, color in zip(A, b, [BLUE, ORANGE]):
        pts = [(x, (t - a1 * x) / a2) for x in np.linspace(0, 5, 201)]
        body.append(poly([(sx(x), sy(y)) for x, y in pts if 0 <= y <= 5], color, 2))
    body += [dot(sx(sol[0]), sy(sol[1]), GREEN, 7),
             text(sx(sol[0]) + 12, sy(sol[1]) - 6, f"({sol[0]:g}, {sol[1]:g})", 13, GREEN, bold=True),
             text(540, 90, "2x + y = 5", 13, BLUE, bold=True),
             text(540, 115, "x + 3y = 10", 13, ORANGE, bold=True),
             note(342, "Eje horizontal: x. Eje vertical: y.")]
    save(img("020", "sistema.svg"), 356, "Sistema de dos ecuaciones", body)


# ── 021: aleatoriedad ───────────────────────────────────────────────────────

def pi_fig() -> None:
    rng = np.random.default_rng(42)
    p = rng.uniform(-1, 1, size=(600, 2))
    inside = (p**2).sum(axis=1) <= 1
    est = 4 * inside.mean()
    cx, cy, r = 360, 190, 140
    body = [title("Monte Carlo: 600 puntos al azar para estimar π"),
            rect(cx - r, cy - r, 2 * r, 2 * r, "none", SOFT)]
    t = np.linspace(0, 2 * np.pi, 200)
    body.append(poly([(cx + r * np.cos(a), cy + r * np.sin(a)) for a in t], INK, 1.5))
    for (x, y), ok in zip(p, inside):
        body.append(dot(cx + r * x, cy - r * y, BLUE if ok else ORANGE, 2.2))
    body += [text(530, 150, f"dentro: {inside.sum()}", 13, BLUE, bold=True),
             text(530, 175, f"fuera: {(~inside).sum()}", 13, ORANGE, bold=True),
             text(530, 200, f"π ≈ {est:.3f}", 13, INK, bold=True),
             note(355, "π ≈ 4 × (puntos dentro del círculo) / (puntos totales). Semilla 42.")]
    save(img("021", "monte-carlo.svg"), 370, "Estimación de pi con puntos aleatorios", body)


def bootstrap_fig() -> None:
    rng = np.random.default_rng(42)
    sample = rng.normal(50, 10, 30)
    means = rng.choice(sample, size=(5000, 30), replace=True).mean(axis=1)
    lo, hi = np.percentile(means, [2.5, 97.5])
    counts, edges = np.histogram(means, bins=30)
    sx = lambda v: 60 + (v - edges[0]) / (edges[-1] - edges[0]) * 600  # noqa: E731
    body = [title("Bootstrap: 5000 medias remuestreadas"), line(60, 240, 660, 240, SOFT)]
    for c, a, b in zip(counts, edges[:-1], edges[1:]):
        h = c / counts.max() * 170
        fill = BLUE if lo <= (a + b) / 2 <= hi else GRID
        body.append(rect(sx(a), 240 - h, sx(b) - sx(a) - 1, h, fill))
    for v, anchor in [(lo, "end"), (hi, "start")]:
        body += [line(sx(v), 55, sx(v), 240, RED, 1.5),
                 text(sx(v) + (-5 if anchor == "end" else 5), 62, f"{v:.1f}", 13, RED, anchor, True)]
    for v in np.linspace(edges[0], edges[-1], 5):
        body.append(label(sx(v), 257, f"{v:.1f}", SOFT, size=11))
    body.append(note(285, "En azul, la zona central: el intervalo del 95 % va entre las líneas rojas."))
    save(img("021", "bootstrap.svg"), 300, "Distribución bootstrap de la media", body)


if __name__ == "__main__":
    for make in (elementwise, where_flow, axes_collapse, mean_median, broadcast_sum, broadcast_rules,
                 mask_select, view_copy, argsort_map, searchsorted_fig, matmul_fig, system_fig,
                 pi_fig, bootstrap_fig):
        make()
