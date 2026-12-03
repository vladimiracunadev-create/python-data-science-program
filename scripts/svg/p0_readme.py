"""SVG de apoyo del README de la Parte 0.

Uso:  python scripts/svg/p0_readme.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from generate_class_svgs import SOFT, W, arrow, box, save, text  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "classes" / "parte-0-prerrequisitos" / "img"
BLUE_BG, GREEN_BG, ORANGE_BG = "#ddf4ff", "#dafbe1", "#fff1e5"


def title(s: str) -> str:
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def flujo() -> None:
    body = [title("El camino de un dato")]
    steps = [("Obtener", "archivo, SQL, web"), ("Cargar", "a una tabla"),
             ("Limpiar", "vacíos y tipos"), ("Analizar", "agrupar y calcular"),
             ("Mostrar", "gráfico o mapa")]
    for i, (name, sub) in enumerate(steps):
        x = 10 + i * 145
        body += box(x, 50, 120, 55, name, sub, BLUE_BG)
        if i < len(steps) - 1:
            body += arrow(x + 120, 77, x + 145, 77)
    body.append(text(W / 2, 135, "Por debajo de todos los pasos: Python, un entorno aislado y Git.",
                     12, SOFT, "middle"))
    save(OUT / "flujo.svg", 150, "El camino de un dato", body)


def herramientas() -> None:
    body = [title("Qué herramienta mirar primero")]
    rows = [("Muchos números iguales", "una grilla de mediciones", "NumPy", "clases 014-021"),
            ("Una tabla con columnas", "ventas, clientes, fechas", "pandas o Polars", "clases 022-034"),
            ("Quiero ver un patrón", "comparar o explicar", "Matplotlib y Seaborn", "clases 035-042"),
            ("Datos en una base", "tablas o documentos", "SQL o MongoDB", "clases 043-046"),
            ("Datos en internet", "un servicio o una página", "API o scraping", "clases 047-049")]
    for i, (have, example, tool, classes) in enumerate(rows):
        y = 45 + i * 70
        body += box(60, y, 250, 55, have, example)
        body += arrow(310, y + 27, 410, y + 27)
        body += box(410, y, 250, 55, tool, classes, GREEN_BG)
    save(OUT / "mapa-herramientas.svg", 395, "Qué herramienta mirar primero", body)


def recorrido() -> None:
    body = [title("Recorrido de la Parte 0")]
    top = [("1. Taller", "001-005"), ("2. Python", "006-013"),
           ("3. NumPy", "014-021"), ("4. Tablas", "022-034")]
    bottom = [("5. Gráficos", "035-042"), ("6. Bases de datos", "043-046"),
              ("7. Internet", "047-049")]
    for blocks, y, fill in ((top, 50, BLUE_BG), (bottom, 150, ORANGE_BG)):
        for i, (name, rng) in enumerate(blocks):
            x = 15 + i * 180
            body += box(x, y, 150, 55, name, f"clases {rng}", fill)
            if i < len(blocks) - 1:
                body += arrow(x + 150, y + 27, x + 180, y + 27)
    # Conector del final de la primera fila al inicio de la segunda
    body += [f'<polyline points="630,105 630,128 90,128" fill="none" stroke="{SOFT}" '
             'stroke-width="1.5"/>']
    body += arrow(90, 128, 90, 150)
    save(OUT / "recorrido.svg", 225, "Recorrido de la Parte 0", body)


if __name__ == "__main__":
    flujo()
    herramientas()
    recorrido()
