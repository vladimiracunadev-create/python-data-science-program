"""Genera los SVG de las clases 043-049 (parte 0).

Las cifras que muestran se calculan con SQLite sobre los mismos datos de las clases.

Uso:  python scripts/svg/p0_043_049.py
"""

from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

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
    line,
    rect,
    save,
    text,
)

CLASSES = Path(__file__).resolve().parents[2] / "classes" / "parte-0-prerrequisitos"
PALE_BLUE, PALE_GREEN, PALE_ORANGE, PALE_RED = "#ddf4ff", "#dcf5ee", "#fff1e0", "#ffebe9"
PALE = "#f6f8fa"


def img(number: str, name: str) -> Path:
    return next(CLASSES.glob(f"{number}-*")) / "img" / name


def title(s: str) -> str:
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def note(y: float, s: str) -> str:
    return text(W / 2, y, s, 12, SOFT, "middle")


def card(x, y, w, h, label, fill=PALE, stroke=GRID, size=13, bold=False):
    return [rect(x, y, w, h, fill, stroke),
            text(x + w / 2, y + h / 2 + size * 0.35, label, size, INK, "middle", bold)]


def table(x, y, widths, rows, fills=None, size=12, h=24):
    """Tabla simple; la primera fila es el encabezado."""
    out = []
    for i, row in enumerate(rows):
        cx = x
        fill = PALE if i == 0 else (fills or {}).get(i, "#ffffff")
        for width, value in zip(widths, row):
            out += card(cx, y + i * h, width, h, str(value), fill, size=size, bold=i == 0)
            cx += width
    return out


def orders_db() -> sqlite3.Connection:
    con = sqlite3.connect(":memory:")
    con.executescript("""
    CREATE TABLE clientes (id INTEGER PRIMARY KEY, nombre TEXT);
    CREATE TABLE ordenes (id INTEGER PRIMARY KEY, cliente_id INTEGER, fecha TEXT, monto INTEGER);
    INSERT INTO clientes VALUES (1,'Ana'), (2,'Beto'), (3,'Caro'), (4,'Dani');
    INSERT INTO ordenes VALUES
     (1,1,'2024-01-05',120), (2,1,'2024-01-15',80), (3,2,'2024-01-08',50),
     (4,3,'2024-01-03',200), (5,3,'2024-01-10',40), (6,3,'2024-01-20',60);
    """)
    return con


# ── 043 ──────────────────────────────────────────────────────────────────────

def svg_joins() -> None:
    con = orders_db()
    body = [title("INNER JOIN y LEFT JOIN sobre los mismos datos")]
    for i, (kind, label) in enumerate([("JOIN", "INNER JOIN"), ("LEFT JOIN", "LEFT JOIN")]):
        rows = con.execute(
            f"SELECT c.nombre, o.monto FROM clientes c {kind} ordenes o "  # nosec B608 - kind es una constante del script
            "ON o.cliente_id = c.id ORDER BY c.id, o.id").fetchall()
        x = 80 + i * 340
        fills = {n: PALE_ORANGE for n, r in enumerate(rows, 1) if r[1] is None}
        body.append(text(x + 110, 56, f"{label}: {len(rows)} filas", 14,
                         BLUE if i == 0 else GREEN, "middle", True))
        data = [("nombre", "monto")] + [(n, "NULL" if m is None else m) for n, m in rows]
        body += table(x, 68, (110, 110), data, fills)
    body.append(note(282, "Dani no tiene órdenes: solo el LEFT JOIN lo conserva, con NULL."))
    save(img("043", "joins.svg"), 300, "INNER JOIN frente a LEFT JOIN", body)


def svg_orden_logico() -> None:
    con = orders_db()
    base = "FROM clientes c JOIN ordenes o ON o.cliente_id = c.id"
    group = f"{base} WHERE o.monto >= 60 GROUP BY c.id HAVING SUM(o.monto) > 100"
    count = lambda sql: len(con.execute(sql).fetchall())  # noqa: E731
    stages = [
        ("FROM + JOIN", f"{count('SELECT 1 ' + base)} filas"),
        ("WHERE monto >= 60", f"{count('SELECT 1 ' + base + ' WHERE o.monto >= 60')} filas"),
        ("GROUP BY cliente",
         f"{count('SELECT 1 ' + base + ' WHERE o.monto >= 60 GROUP BY c.id')} grupos"),
        ("HAVING suma > 100", f"{count('SELECT 1 ' + group)} grupos"),
        ("SELECT", "nombre, total"),
        ("ORDER BY + LIMIT 5", f"{count('SELECT 1 ' + group + ' LIMIT 5')} filas"),
    ]
    body = [title("Orden lógico de la consulta del ejemplo")]
    for i, (step, result) in enumerate(stages):
        y = 46 + i * 46
        body += card(170, y, 230, 30, f"{i + 1}. {step}", PALE_BLUE, BLUE)
        body.append(text(430, y + 20, result, 13, INK))
        if i < len(stages) - 1:
            body += arrow(285, y + 30, 285, y + 46)
    body.append(note(342, "Se escribe empezando por SELECT, pero se razona en este orden."))
    save(img("043", "orden-logico.svg"), 360, "Orden lógico de ejecución de SQL", body)


# ── 044 ──────────────────────────────────────────────────────────────────────

def svg_ventana() -> None:
    con = orders_db()
    rows = con.execute(
        "SELECT c.nombre, o.fecha, o.monto, "
        "SUM(o.monto) OVER (PARTITION BY c.id ORDER BY o.fecha) "
        "FROM ordenes o JOIN clientes c ON c.id = o.cliente_id ORDER BY c.id, o.fecha").fetchall()
    colors = {"Ana": PALE_BLUE, "Beto": PALE_GREEN, "Caro": PALE_ORANGE}
    fills = {i: colors[r[0]] for i, r in enumerate(rows, 1)}
    body = [title("SUM(monto) OVER (PARTITION BY cliente ORDER BY fecha)")]
    body += table(100, 48, (130, 150, 100, 140),
                  [("cliente", "fecha", "monto", "acumulado"), *rows], fills, 13, 28)
    body.append(note(264, "Cada color es una partición: el acumulado vuelve a empezar en cada una."))
    body.append(note(282, "Entran 6 filas y salen 6 filas."))
    save(img("044", "ventana.svg"), 298, "Total acumulado por partición", body)


def svg_rankings() -> None:
    rows = sqlite3.connect(":memory:").execute(
        "WITH v(x) AS (VALUES (10),(20),(20),(30)) SELECT x, ROW_NUMBER() OVER (ORDER BY x), "
        "RANK() OVER (ORDER BY x), DENSE_RANK() OVER (ORDER BY x) FROM v").fetchall()
    body = [title("Tres formas de numerar con un empate")]
    body += table(100, 48, (100, 140, 140, 140),
                  [("valor", "ROW_NUMBER", "RANK", "DENSE_RANK"), *rows],
                  {2: PALE_ORANGE, 3: PALE_ORANGE}, 13, 28)
    body.append(note(214, "ROW_NUMBER nunca repite; RANK repite y salta; DENSE_RANK repite sin saltar."))
    save(img("044", "rankings.svg"), 232, "ROW_NUMBER, RANK y DENSE_RANK", body)


# ── 045 ──────────────────────────────────────────────────────────────────────

def svg_inyeccion() -> None:
    body = [title("La entrada  x' OR '1'='1  por dos caminos")]
    body.append(text(40, 62, "Concatenando: el valor se mezcla con el SQL", 14, RED, bold=True))
    body += card(40, 74, 640, 34, "SELECT nombre FROM usuarios WHERE nombre = 'x' OR '1'='1'",
                 PALE_RED, RED)
    body.append(text(40, 128, "La condición es siempre verdadera: devuelve las 3 filas.", 13))
    body.append(text(40, 174, "Con parámetro: el SQL y el valor viajan separados", 14, GREEN,
                     bold=True))
    body += card(40, 186, 420, 34, "SELECT nombre FROM usuarios WHERE nombre = ?",
                 PALE_GREEN, GREEN)
    body += card(490, 186, 190, 34, "valor: x' OR '1'='1", PALE_BLUE, BLUE)
    body.append(text(40, 240, "Se busca ese nombre literal: devuelve 0 filas.", 13))
    save(img("045", "inyeccion.svg"), 258, "Concatenación frente a parámetros", body)


def svg_tres_caminos() -> None:
    body = [title("Tres caminos desde Python")]
    body += card(290, 46, 140, 34, "tu código", PALE, INK, bold=True)
    for i, (name, source, use, fill, color) in enumerate([
        ("sqlite3", "archivo o :memory:", "pruebas y scripts", PALE_BLUE, BLUE),
        ("SQLAlchemy", "motor según la URL", "aplicaciones", PALE_GREEN, GREEN),
        ("DuckDB", "DataFrames, CSV, Parquet", "análisis", PALE_ORANGE, ORANGE),
    ]):
        x = 30 + i * 230
        body += arrow(360, 80, x + 100, 124)
        body += card(x, 126, 200, 36, name, fill, color, 14, True)
        body += arrow(x + 100, 162, x + 100, 190)
        body += card(x, 192, 200, 34, source, PALE, GRID, 12)
        body.append(text(x + 100, 248, use, 12, SOFT, "middle"))
    save(img("045", "tres-caminos.svg"), 266, "sqlite3, SQLAlchemy y DuckDB", body)


# ── 046 ──────────────────────────────────────────────────────────────────────

def svg_documento() -> None:
    body = [title("El mismo producto en dos modelos")]
    body.append(text(180, 54, "Relacional: dos tablas", 14, BLUE, "middle", True))
    body += table(40, 68, (50, 140, 80), [("id", "nombre", "precio"), (1, "Python", 30)])
    body += table(40, 150, (100, 80, 90),
                  [("producto_id", "user", "rating"), (1, "ana", 5), (1, "beto", 2)])
    body += arrow(65, 150, 65, 118)
    body.append(text(180, 248, "Para ver todo junto se hace un JOIN.", 12, SOFT, "middle"))
    body.append(text(535, 54, "Documento: todo anidado", 14, GREEN, "middle", True))
    body.append(rect(390, 68, 290, 160, PALE_GREEN, GREEN))
    for i, s in enumerate([
        '{"nombre": "Python",', '  "precio": 30,', '  "reviews": [',
        '    {"user": "ana", "rating": 5},', '    {"user": "beto", "rating": 2}', "  ]}",
    ]):
        indent = (len(s) - len(s.lstrip())) * 8
        body.append(text(406 + indent, 94 + i * 24, s.lstrip(), 13))
    body.append(text(535, 248, "Se lee completo de una sola vez.", 12, SOFT, "middle"))
    save(img("046", "tabla-vs-documento.svg"), 266, "Tablas relacionadas y documento", body)


def svg_pipeline() -> None:
    body = [title("Aggregation pipeline del ejemplo")]
    stages = [
        ("colección", ["Python 30", "SQL 45", "Monitor 200", "Mouse 20"]),
        ("$match stock > 0", ["Python 30", "SQL 45", "Monitor 200", "Mouse 20"]),
        ("$group por cat", ["libros 37.5", "hardware 110"]),
        ("$sort promedio -1", ["hardware 110", "libros 37.5"]),
    ]
    for i, (name, docs) in enumerate(stages):
        x = 20 + i * 180
        body += card(x, 48, 140, 32, name, PALE_BLUE, BLUE, 12, True)
        for j, doc in enumerate(docs):
            body += card(x, 92 + j * 30, 140, 24, doc, size=12)
        if i < 3:
            body += arrow(x + 142, 64, x + 178, 64)
    body.append(note(234, "Tras la actualización los 4 tienen stock; $group deja uno por categoría."))
    save(img("046", "pipeline.svg"), 252, "Etapas match, group y sort", body)


# ── 047 ──────────────────────────────────────────────────────────────────────

def svg_anatomia() -> None:
    body = [title("Anatomía de una petición y su respuesta")]
    for x, head, fill, color, rows in [
        (30, "Request (tu programa)", PALE_BLUE, BLUE,
         ["método: GET", "ruta: /productos", "query: ?page=1",
          "headers: Authorization", "body: vacío en un GET"]),
        (450, "Response (el servidor)", PALE_GREEN, GREEN,
         ["status: 200", "headers: Content-Type", 'body: {"data": [...],',
          '"next": 2}']),
    ]:
        body += card(x, 46, 240, 32, head, fill, color, 14, True)
        for i, row in enumerate(rows):
            body += card(x, 86 + i * 30, 240, 26, row, size=12)
    body += arrow(275, 110, 445, 110)
    body.append(text(360, 102, "pedido", 12, SOFT, "middle"))
    body += arrow(445, 170, 275, 170)
    body.append(text(360, 162, "respuesta", 12, SOFT, "middle"))
    save(img("047", "anatomia.svg"), 250, "Petición y respuesta HTTP", body)


def svg_paginacion() -> None:
    body = [title("Siete productos en páginas de tres")]
    ids = list(range(1, 8))
    pages = [ids[i:i + 3] for i in range(0, 7, 3)]
    for n, page in enumerate(pages, 1):
        x = 40 + (n - 1) * 230
        last = n == len(pages)
        body += card(x, 48, 180, 30, f"GET ?page={n}", PALE_BLUE, BLUE, bold=True)
        for j, item in enumerate(page):
            body += card(x + j * 62, 92, 56, 30, f"id {item}", size=12)
        body.append(text(x + 90, 146, "next: null (fin)" if last else f"next: {n + 1}", 13,
                         RED if last else GREEN, "middle", True))
        if not last:
            body += arrow(x + 184, 63, x + 226, 63)
    body.append(note(176, "3 + 3 + 1 = 7. El bucle termina cuando next es null."))
    save(img("047", "paginacion.svg"), 194, "Paginación con campo next", body)


# ── 048 ──────────────────────────────────────────────────────────────────────

def svg_arbol() -> None:
    body = [title("El HTML del ejemplo como árbol")]
    body += card(310, 44, 100, 28, "body", PALE, INK)
    for i, (name, has_price) in enumerate([("Mate", True), ("Termo", True), ("Bombilla", False)]):
        x = 20 + i * 235
        body.append(line(360, 72, x + 105, 108, SOFT))
        body += card(x, 108, 210, 28, "div.producto", PALE_BLUE, BLUE)
        children = [f"h2: {name}", "span.precio" if has_price else "(sin precio)", "a  href"]
        body.append(line(x + 15, 136, x + 15, 232, SOFT))
        for j, child in enumerate(children):
            y = 148 + j * 36
            missing = child.startswith("(")
            body.append(line(x + 15, y + 14, x + 35, y + 14, SOFT))
            body += card(x + 35, y, 175, 28, child, PALE_ORANGE if missing else PALE,
                         ORANGE if missing else GRID, 12)
    body.append(note(278, "Se recorre cada div y se busca adentro: así no se mezclan los datos."))
    save(img("048", "arbol-html.svg"), 296, "Árbol HTML de tres productos", body)


def svg_selectores() -> None:
    body = [title("Qué encuentra cada búsqueda en el ejemplo")]
    body += table(70, 48, (250, 230, 100), [
        ("búsqueda", "qué señala", "cuántos"),
        ('select(".producto")', "elementos con esa clase", 3),
        ('select(".producto .precio")', "precios dentro de un producto", 2),
        ('select("a[href]")', "enlaces con atributo href", 3),
        ('find("h2")', "solo el primer h2", 1),
        ('select("table")', "ninguna tabla: lista vacía", 0),
    ], {2: PALE_ORANGE}, 12, 30)
    body.append(note(248, "Dos precios para tres productos: uno no lo tiene."))
    save(img("048", "selectores.svg"), 266, "Selectores y cantidad de resultados", body)


# ── 049 ──────────────────────────────────────────────────────────────────────

def svg_linea_tiempo() -> None:
    body = [title("Cuatro esperas de 0.1 s (tiempos ideales)")]
    left, unit = 190, 120  # píxeles por cada 0.1 s
    for block, (label, starts, color, total) in enumerate([
        ("en secuencia", [0, 1, 2, 3], ORANGE, "0.4 s"),
        ("gather", [0, 0, 0, 0], GREEN, "0.1 s"),
        ("Semaphore(2)", [0, 0, 1, 1], BLUE, "0.2 s"),
    ]):
        y = 48 + block * 84
        body.append(text(20, y + 30, label, 13, color, bold=True))
        body.append(text(20, y + 48, f"total {total}", 12, SOFT))
        for i, start in enumerate(starts):
            body.append(rect(left + start * unit, y + i * 17, unit - 4, 13, color))
    for k in range(5):
        x = left + k * unit
        body.append(line(x, 296, x, 304, SOFT))
        body.append(text(x, 320, f"{k / 10:.1f} s", 11, SOFT, "middle"))
    body.append(line(left, 300, left + 4 * unit, 300, SOFT))
    save(img("049", "linea-tiempo.svg"), 334, "Secuencial, concurrente y limitado", body)


def svg_semaforo() -> None:
    body = [title("20 pedidos de 0.05 s con Semaphore(5)")]
    for wave in range(4):
        x = 40 + wave * 170
        body.append(text(x + 65, 56, f"tanda {wave + 1}", 13, BLUE, "middle", True))
        for slot in range(5):
            body += card(x, 68 + slot * 28, 130, 22, f"pedido {wave * 5 + slot}",
                         PALE_BLUE, BLUE, 12)
        body.append(text(x + 65, 228, f"{wave * 0.05:.2f} a {(wave + 1) * 0.05:.2f} s", 12,
                         SOFT, "middle"))
    body.append(note(256, "Nunca hay más de 5 en curso. Total ideal: 0.20 s, contra 1 s en serie."))
    save(img("049", "semaforo.svg"), 274, "Concurrencia limitada por semáforo", body)


def main() -> None:
    for make in (svg_joins, svg_orden_logico, svg_ventana, svg_rankings, svg_inyeccion,
                 svg_tres_caminos, svg_documento, svg_pipeline, svg_anatomia, svg_paginacion,
                 svg_arbol, svg_selectores, svg_linea_tiempo, svg_semaforo):
        make()
    print("SVG de las clases 043-049 generados")


if __name__ == "__main__":
    main()
