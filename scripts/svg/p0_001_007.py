"""Genera los SVG de las clases 001-007 (parte 0).

Uso:  python scripts/svg/p0_001_007.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from generate_class_svgs import (  # noqa: E402
    BLUE,
    GREEN,
    INK,
    ORANGE,
    SOFT,
    W,
    arrow,
    box,
    dot,
    line,
    rect,
    save,
    text,
)

BASE = Path(__file__).resolve().parents[2] / "classes" / "parte-0-prerrequisitos"
AZUL, VERDE, NARANJA = "#ddf4ff", "#e6f4ea", "#fff1e5"


def figura(clase: str, nombre: str, alto: int, titulo: str, cuerpo: list[str]) -> None:
    carpeta = next(BASE.glob(f"{clase}-*"))
    cabecera = text(W / 2, 26, titulo, 16, anchor="middle", bold=True)
    save(carpeta / "img" / nombre, alto, titulo, [cabecera, *cuerpo])


def fila(y: float, cajas: list[tuple[str, str]], fill: str, flechas: bool = True) -> list[str]:
    """Cajas del mismo ancho repartidas en una fila, unidas por flechas."""
    n, hueco = len(cajas), 28
    ancho = (W - 40 - hueco * (n - 1)) / n
    out: list[str] = []
    for i, (titulo, sub) in enumerate(cajas):
        x = 20 + i * (ancho + hueco)
        out += box(x, y, ancho, 55, titulo, sub, fill)
        if flechas and i < n - 1:
            out += arrow(x + ancho, y + 27, x + ancho + hueco, y + 27)
    return out


def tabla(y: float, filas: list[tuple[str, str]], fill: str) -> list[str]:
    out: list[str] = []
    for i, (clave, valor) in enumerate(filas):
        top = y + i * 36
        out += [rect(40, top, 200, 30, fill, SOFT),
                text(140, top + 20, clave, 13, INK, "middle", True),
                text(260, top + 20, valor, 13)]
    return out


def clase_001() -> None:
    body = box(260, 45, 200, 55, "Python 3.12 base", "el intérprete instalado", NARANJA)
    body += arrow(310, 100, 180, 150) + arrow(410, 100, 540, 150)
    body += box(60, 150, 240, 55, "proyecto_viejo/.venv", "pandas 1.5", AZUL)
    body += box(420, 150, 240, 55, "proyecto_nuevo/.venv", "pandas 2.2", VERDE)
    body.append(text(W / 2, 235, "Cada entorno guarda sus propios paquetes.", 12, SOFT, "middle"))
    figura("001", "entornos.svg", 250, "Un Python base, dos entornos aislados", body)

    body = [text(20, 62, "Antes de activar (se busca de izquierda a derecha)", 13, bold=True)]
    body += fila(72, [("C:\\Python312", "primera coincidencia: gana"),
                      ("C:\\Windows", "resto")], AZUL)
    body.append(text(20, 162, "Después de activar", 13, bold=True))
    body += fila(172, [(".venv\\Scripts", "gana ahora"), ("C:\\Python312", "queda detrás"),
                       ("C:\\Windows", "resto")], VERDE)
    figura("001", "path.svg", 245, "Activar antepone una carpeta al PATH", body)


def clase_002() -> None:
    body = box(40, 70, 220, 55, "Frontend", "celdas que escribís", AZUL)
    body += box(460, 70, 220, 55, "Kernel", "variables en memoria", VERDE)
    body += arrow(260, 82, 460, 82) + arrow(460, 114, 260, 114)
    body += [text(360, 74, "código", 12, SOFT, "middle"),
             text(360, 132, "resultados", 12, SOFT, "middle"),
             text(W / 2, 165, "Reiniciar el kernel vacía la memoria; el archivo queda.", 12,
                  SOFT, "middle")]
    figura("002", "kernel.svg", 180, "Quién hace qué en un notebook", body)

    body = [text(20, 62, "Ejecutando A, B, C", 13, bold=True)]
    body += fila(72, [("A", "total = 100"), ("B", "total = 110"), ("C", "muestra 110")], AZUL)
    body.append(text(20, 162, "Ejecutando A, B, B, C", 13, bold=True))
    body += fila(172, [("A", "total = 100"), ("B", "total = 110"), ("B otra vez", "total = 120"),
                       ("C", "muestra 120")], NARANJA)
    figura("002", "orden.svg", 245, "El resultado depende de lo que se ejecutó", body)


def clase_003() -> None:
    body = fila(60, [("Working tree", "lo que editás"), ("Staging", "lo elegido"),
                     ("Repo local", "commits"), ("Remoto", "GitHub")], AZUL)
    for x, orden in ((183, "add"), (360, "commit"), (537, "push")):
        body.append(text(x, 135, orden, 13, BLUE, "middle", True))
    body.append(text(W / 2, 165, "git status muestra qué cambios faltan agregar o commitear.",
                     12, SOFT, "middle"))
    figura("003", "zonas.svg", 180, "Las cuatro zonas de git", body)

    puntos = {"inicio": (110, 130), "feature": (330, 75), "main": (330, 185), "merge": (580, 130)}
    body = []
    for a, b, color in (("inicio", "feature", ORANGE), ("feature", "merge", ORANGE),
                        ("inicio", "main", BLUE), ("main", "merge", BLUE)):
        body.append(line(*puntos[a], *puntos[b], color, 2))
    body += [dot(x, y, GREEN, 9) for x, y in puntos.values()]
    body += [text(110, 162, "inicio: 0.5", 12, anchor="middle"),
             text(330, 57, "feature/umbral: 0.7", 12, ORANGE, "middle"),
             text(330, 213, "main: 0.3", 12, BLUE, "middle"),
             text(580, 162, "merge: 0.6", 12, anchor="middle")]
    figura("003", "ramas.svg", 230, "Dos ramas y un commit de merge", body)


def clase_004() -> None:
    body = fila(60, [("data/raw", "solo lectura"), ("data/interim", "a medio camino"),
                     ("data/processed", "listo para usar"), ("reports", "entregables")], VERDE)
    body.append(text(W / 2, 145, "Cada flecha es código que se puede volver a ejecutar.", 12,
                     SOFT, "middle"))
    figura("004", "flujo.svg", 165, "Los datos avanzan en un solo sentido", body)

    filas = [("data/", "datos por etapa"), ("notebooks/", "exploración"),
             ("mi_proyecto/", "código reutilizable"), ("tests/", "comprobaciones"),
             ("models/", "modelos entrenados"), ("reports/", "resultados para entregar"),
             ("pyproject.toml", "dependencias y configuración")]
    figura("004", "carpetas.svg", 310, "Qué va en cada lugar", tabla(45, filas, AZUL))


def clase_005() -> None:
    body = box(260, 45, 200, 55, "Editor", "muestra y coordina", AZUL)
    for x, titulo, sub in ((20, "Intérprete", "ejecuta el código"),
                           (260, "Ruff", "revisa y formatea"),
                           (500, "Depurador", "pausa e inspecciona")):
        body += box(x, 150, 200, 55, titulo, sub, VERDE)
        body += arrow(360, 100, x + 100, 150)
    figura("005", "piezas.svg", 225, "El editor delega cada tarea", body)

    body = tabla(50, [("notas", "[8, 2, 6]"), ("suma", "14  (8 + 6: correcto)"),
                      ("len(notas)", "3  (debería contar 2)")], NARANJA)
    body.append(text(W / 2, 180, "Detenido en: return suma / len(notas)", 13, SOFT, "middle"))
    figura("005", "depurar.svg", 200, "Qué se ve en el breakpoint", body)


def clase_006() -> None:
    body: list[str] = []
    for y, nombre in ((55, "a"), (130, "b"), (215, "c")):
        body += box(40, y, 130, 55, nombre, "nombre", AZUL)
    body += box(420, 92, 240, 55, "[1, 2, 3]", "una sola lista", VERDE)
    body += box(420, 215, 240, 55, "[1, 2]", "la copia", NARANJA)
    body += arrow(170, 82, 420, 110) + arrow(170, 157, 420, 130) + arrow(170, 242, 420, 242)
    figura("006", "nombres.svg", 290, "Después de b.append(3)", body)

    filas = [("list  [ ]", "ordenada, mutable, admite repetidos"),
             ("tuple  ( )", "ordenada, inmutable"),
             ("set  { }", "sin repetidos, mutable, sin orden garantizado"),
             ("dict  {k: v}", "clave a valor, claves únicas")]
    figura("006", "estructuras.svg", 200, "Las cuatro estructuras", tabla(45, filas, AZUL))


def clase_007() -> None:
    body = [text(20, 62, "Lista: todos los valores existen a la vez", 13, bold=True)]
    body += fila(72, [("4", "guardado"), ("16", "guardado"), ("36", "guardado")], AZUL, False)
    body.append(text(20, 162, "Generador: un valor por pedido", 13, bold=True))
    body += fila(172, [("4", "ya entregado"), ("16", "se entrega ahora"),
                       ("36", "sin calcular")], VERDE, False)
    figura("007", "lista-generador.svg", 245, "Lista y generador", body)

    body = fila(55, [("contar(2)", "solo crea"), ("next(g)", "entrega 1"),
                     ("next(g)", "entrega 2"), ("next(g)", "StopIteration")], NARANJA)
    body.append(text(W / 2, 140, "Entre pedidos, la función conserva sus variables.", 12,
                     SOFT, "middle"))
    figura("007", "yield.svg", 160, "yield pausa la función", body)


if __name__ == "__main__":
    for generar in (clase_001, clase_002, clase_003, clase_004, clase_005, clase_006, clase_007):
        generar()
