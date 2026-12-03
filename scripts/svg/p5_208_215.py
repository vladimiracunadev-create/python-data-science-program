"""Genera los SVG de las clases 208-215 (parte 5).

Uso:  python scripts/svg/p5_208_215.py
"""

from __future__ import annotations

import sys
import tempfile
import zlib
from pathlib import Path

import numpy as np
import pandas as pd
import polars as pl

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
    line,
    rect,
    save,
    text,
)

ROOT = Path(__file__).resolve().parents[2] / "classes" / "parte-5-ingenieria-de-datos"
LBLUE, LGREEN, LORANGE, GRAY = "#ddf4ff", "#e6f4ea", "#fff1e0", "#f6f8fa"


def emit(number, name, height, heading, body, footer):
    path = next(ROOT.glob(f"{number}-*")) / "img" / name
    head = text(W / 2, 26, heading, 16, anchor="middle", bold=True)
    foot = text(W / 2, height - 14, footer, 12, SOFT, "middle")
    save(path, height, heading, [head, *body, foot])


def bars(items, top, scale_max, fmt):
    out = []
    for i, (label, value, color) in enumerate(items):
        y = top + i * 40
        width = value / scale_max * 360
        out += [text(220, y + 17, label, 13, anchor="end"),
                rect(230, y, width, 24, color),
                text(238 + width, y + 17, fmt.format(value), 12)]
    return out


def svg_208():
    body = box(10, 95, 120, 55, "extract", "crudo", LBLUE)
    body += box(200, 50, 120, 55, "load", "al warehouse", GRAY)
    body += box(200, 145, 120, 55, "check", "validar", GRAY)
    body += box(390, 50, 120, 55, "transform", "SQL", GRAY)
    body += box(580, 95, 120, 55, "notify", "avisar", LGREEN)
    for a in [(130, 115, 200, 80), (130, 130, 200, 170), (320, 77, 390, 77),
              (510, 80, 580, 112), (320, 172, 580, 133)]:
        body += arrow(*a)
    emit(208, "dag.svg", 245, "Un DAG de cinco tareas", body,
         "Cada flecha significa: la tarea de destino espera a la de origen.")
    items = [("append: 1ª carga", 90, BLUE), ("append: reproceso", 180, RED),
             ("idempotente: 1ª carga", 90, BLUE), ("idempotente: reproceso", 90, GREEN)]
    emit(208, "idempotencia.svg", 240, "Qué pasa al reprocesar tres fechas",
         bars(items, 50, 180, "{}"), "Total de la tabla ventas en el ejemplo con sqlite3.")


def svg_209():
    body = []
    for y, title, names, fill in [(60, "Tareas", ["descargar", "promediar", "reportar"], GRAY),
                                  (155, "Assets", ["precios", "promedio", "reporte"], LBLUE)]:
        body.append(text(20, y + 32, title, 14, bold=True))
        for i, name in enumerate(names):
            x = 120 + i * 210
            body += box(x, y, 160, 52, name, "acción" if y == 60 else "dato guardado", fill)
            if i < 2:
                body += arrow(x + 160, y + 26, x + 210, y + 26)
    emit(209, "tareas-assets.svg", 245, "El mismo pipeline, visto de dos formas", body,
         "Arriba: qué hacer. Abajo: qué datos existen y de qué dependen.")
    body = []
    for y, title, states in [(60, "Todo materializado", [1, 1, 1]),
                             (155, "Cambia promedio", [1, 0, 0])]:
        body.append(text(20, y + 31, title, 13, bold=True))
        for i, (name, ok) in enumerate(zip(["precios", "promedio", "reporte"], states)):
            x = 165 + i * 190
            body += box(x, y, 140, 52, name, "al día" if ok else "desactualizado",
                        LGREEN if ok else LORANGE)
            if i < 2:
                body += arrow(x + 140, y + 26, x + 190, y + 26)
    emit(209, "desactualizados.svg", 245, "Un cambio invalida lo que está aguas abajo", body,
         "precios no depende de promedio, así que no se recalcula.")


def svg_210():
    body = box(30, 55, 190, 55, "Partición 1", "filas A B A A", GRAY)
    body += box(500, 55, 190, 55, "Partición 2", "filas B A C A", GRAY)
    body += box(30, 140, 190, 55, "Conteo local", "A:3  B:1", LBLUE)
    body += box(500, 140, 190, 55, "Conteo local", "A:2  B:1  C:1", LBLUE)
    body += box(265, 235, 190, 55, "Resultado", "A:5  B:2  C:1", LGREEN)
    body += arrow(125, 110, 125, 140) + arrow(595, 110, 595, 140)
    body += arrow(125, 195, 300, 235) + arrow(595, 195, 420, 235)
    body.append(text(W / 2, 175, "shuffle por clave: 5 pares", 13, ORANGE, "middle", True))
    emit(210, "shuffle.svg", 330, "Agregar antes de mover datos", body,
         "En un clúster real puede haber varias particiones de destino.")
    rng = np.random.default_rng(0)
    users = np.where(rng.random(100_000) < 0.9, 1, rng.integers(2, 1000, 100_000))
    salt = rng.integers(0, 32, len(users))
    body = []
    for left, title, keys, color in [
        (40, "Sin sal", [str(u) for u in users], RED),
        (390, "Con sal (32 valores)", [f"{u}_{s}" for u, s in zip(users, salt)], GREEN),
    ]:
        parts = pd.Series([zlib.crc32(k.encode()) % 8 for k in keys]).value_counts()
        counts = parts.reindex(range(8), fill_value=0)
        body += [text(left + 145, 52, f"{title}: máximo {counts.max():,}".replace(",", "."), 13,
                      anchor="middle", bold=True), line(left, 240, left + 290, 240, SOFT)]
        for i, c in enumerate(counts):
            h = c / 100_000 * 170
            body += [rect(left + 6 + i * 36, 240 - h, 28, h, color),
                     text(left + 20 + i * 36, 256, str(i), 11, SOFT, "middle")]
    emit(210, "skew.svg", 295, "Filas por partición con una clave dominante", body,
         "100.000 filas sintéticas, 8 particiones; ambos paneles usan la misma escala.")


def svg_211():
    body = []
    for y, title, steps in [
        (55, "Como lo escribirías sin optimizar", [("Leer", "4 columnas"), ("Filtrar", "dia == 3"),
                                                   ("Seleccionar", "fare")]),
        (170, "Plan optimizado", [("Leer", "fare y dia + filtro"), ("Entregar", "fare")]),
    ]:
        body.append(text(20, y, title, 13, bold=True))
        for i, (name, sub) in enumerate(steps):
            x = 40 + i * 240
            body += box(x, y + 12, 180, 52, name, sub, LGREEN if y > 100 else GRAY)
            if i < len(steps) - 1:
                body += arrow(x + 180, y + 38, x + 240, y + 38)
    emit(211, "pushdown.svg", 270, "El filtro y la selección bajan hasta la lectura", body,
         "Esquema del plan de la consulta del ejemplo.")
    rng = np.random.default_rng(42)
    n = 100_000
    df = pl.DataFrame({"dia": np.repeat(np.arange(1, 11), n // 10),
                       "fare": rng.gamma(3.0, 5.0, n).round(2),
                       "tip": rng.random(n).round(2),
                       "nota": ["texto de relleno"] * n})
    items = [(f"{c} ({'se lee' if c in ('dia', 'fare') else 'se omite'})",
              df.get_column(c).estimated_size() / 1024,
              GREEN if c in ("dia", "fare") else GRID) for c in df.columns]
    emit(211, "columnas.svg", 240, "Columnas que necesita la consulta", bars(items, 50, max(
        v for _, v, _ in items), "{:.0f} KiB"),
         "Tamaño estimado en memoria por Polars; no es el tamaño en disco.")


def svg_212():
    body = []
    for i, (name, sub) in enumerate([("mes=1", "31.000 filas: se saltea"),
                                     ("mes=2", "28.000 filas: se lee"),
                                     ("mes=3", "31.000 filas: se saltea")]):
        body += box(25 + i * 235, 130, 200, 55, name, sub, LGREEN if i == 1 else GRAY)
    body += box(260, 45, 200, 50, "Consulta", "WHERE mes = 2", LBLUE)
    body += arrow(360, 95, 360, 130)
    emit(212, "particiones.svg", 225, "Poda de particiones", body,
         "Ejemplo de 90.000 ventas guardadas como Parquet particionado por mes.")
    tib = [10_000_000 * d * c * 8 / 2**40 for c, d in [(20, 365), (2, 365), (2, 1)]]
    items = [("SELECT *", tib[0], RED), ("2 columnas", tib[1], ORANGE),
             ("2 columnas, 1 día", tib[2], GREEN)]
    emit(212, "costo.svg", 200, "Datos procesados según la consulta",
         bars(items, 50, tib[0], "{:.4f} TiB"), "Modelo simplificado con valores supuestos.")


def svg_213():
    body = []
    parts = [zlib.crc32(k.encode()) % 3 for k in ["ana", "beto", "ana", "caro", "ana"]]
    keys = ["ana", "beto", "ana", "caro", "ana"]
    for p in range(3):
        y = 55 + p * 60
        body.append(text(20, y + 24, f"partición {p}", 13, bold=True))
        values = [k for k, q in zip(keys, parts) if q == p]
        for off in range(5):
            x = 115 + off * 70
            body.append(rect(x, y, 62, 38, LBLUE if off < len(values) else "#ffffff", GRID))
            if off < len(values):
                body.append(text(x + 31, y + 24, values.__getitem__(off), 12, anchor="middle"))
    body += box(560, 62, 140, 55, "consumidor 1", "particiones 0 y 1", LGREEN)
    body += box(560, 175, 140, 55, "consumidor 2", "partición 2", LORANGE)
    body += arrow(470, 74, 560, 82) + arrow(470, 134, 560, 105) + arrow(470, 194, 560, 202)
    emit(213, "particiones.svg", 270, "Un topic y un grupo de dos consumidores", body,
         "El offset crece de izquierda a derecha. El reparto mostrado es un ejemplo.")
    items = [("total correcto", 100, GRID), ("confirmar antes", 70, RED),
             ("confirmar después", 130, ORANGE), ("después + idempotente", 100, GREEN)]
    emit(213, "entregas.svg", 240, "Efecto de una caída según cuándo se confirma",
         bars(items, 50, 130, "{}"), "Monto total cobrado en la simulación.")


def svg_214():
    rng = np.random.default_rng(42)
    n = 200_000
    df = pl.DataFrame({"id": np.arange(n),
                       "pais": rng.choice(["AR", "CL", "MX", "PE"], n),
                       "monto": rng.gamma(3.0, 5.0, n).round(2),
                       "estado": rng.choice(["ok", "error"], n, p=[0.98, 0.02])})
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "d"
        df.write_csv(path)
        items = [("CSV", path.stat().st_size / 1024, RED)]
        for codec, color in [("uncompressed", ORANGE), ("snappy", BLUE), ("zstd", GREEN)]:
            df.write_parquet(path, compression=codec, row_group_size=50_000, statistics=True)
            items.append((f"Parquet {codec}", path.stat().st_size / 1024, color))
    emit(214, "tamanos.svg", 240, "Mismo dataset, distinto formato",
         bars(items, 50, items[0][1], "{:.0f} KiB"), "200.000 filas sintéticas escritas con Polars.")
    body = []
    for i in range(4):
        x = 30 + i * 170
        body += box(x, 70, 150, 55, f"row group {i}", f"{i * 50}.000 a {i * 50 + 49}.999"
                    if i else "0 a 49.999", LGREEN if i == 3 else GRAY)
        body.append(text(x + 75, 148, "se lee" if i == 3 else "se saltea", 13,
                         GREEN if i == 3 else SOFT, "middle", True))
    emit(214, "rowgroups.svg", 190, "Filtro: id >= 180000", body,
         "Cada caja muestra el mínimo y el máximo de id del bloque.")


def svg_215():
    body = box(260, 125, 200, 60, "fact_ventas", "claves + cantidad, ingreso", LORANGE)
    for x, y, name, sub in [(30, 50, "dim_fecha", "mes, feriado"),
                            (520, 50, "dim_cliente", "ciudad, segmento"),
                            (30, 210, "dim_producto", "marca, categoría"),
                            (520, 210, "dim_tienda", "región")]:
        body += box(x, y, 170, 55, name, sub, LBLUE)
        body.append(line(x + 170 if x < 300 else x, y + 28,
                         260 if x < 300 else 460, 140 if y < 100 else 170, SOFT, 1.5))
    emit(215, "estrella.svg", 305, "Esquema estrella", body,
         "Cada fila de la fact apunta a una fila de cada dimensión.")
    body = [text(40, 62, "dim_cliente", 13, bold=True),
            rect(100, 75, 220, 36, LBLUE, SOFT), text(210, 98, "key 1: Lima", 13, anchor="middle"),
            rect(320, 75, 360, 36, LGREEN, SOFT),
            text(500, 98, "key 2: Quito", 13, anchor="middle"),
            line(60, 160, 690, 160, SOFT, 1.5)]
    for x, label in [(100, "1 ene"), (320, "1 mar")]:
        body += [line(x, 154, x, 166, INK, 1.5), text(x, 184, label, 12, SOFT, "middle")]
    for x, label in [(133, "10 ene: venta 100"), (373, "15 mar: venta 50")]:
        body += arrow(x, 160, x, 113)
        body.append(text(x + 8, 142, label, 12, ORANGE))
    emit(215, "scd2.svg", 215, "Cada venta apunta a la versión vigente en su fecha", body,
         "Intervalos con inicio incluido y fin excluido.")


if __name__ == "__main__":
    for make in (svg_208, svg_209, svg_210, svg_211, svg_212, svg_213, svg_214, svg_215):
        make()
    print("SVG generados en", ROOT)
