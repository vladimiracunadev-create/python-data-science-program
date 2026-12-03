"""SVG de apoyo de las clases 008 a 014 (Parte 0).

Uso:  python scripts/svg/p0_008_014.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from generate_class_svgs import (  # noqa: E402
    BLUE,
    GREEN,
    INK,
    ORANGE,
    RED,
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

PART = Path(__file__).resolve().parents[2] / "classes" / "parte-0-prerrequisitos"
LBLUE, LGREEN, LORANGE, LRED = "#ddf4ff", "#e6f4ea", "#fff1e0", "#ffebe9"


def out(number: str, name: str, height: int, title: str, body: list[str]) -> None:
    folder = next(PART.glob(f"{number}-*"))
    heading = text(W / 2, 26, title, 16, anchor="middle", bold=True)
    save(folder / "img" / name, height, title, [heading, *body])


def note(y: float, s: str, color: str = SOFT) -> str:
    return text(W / 2, y, s, 12, color, "middle")


def clase_008() -> None:
    body = [text(W / 2, 54, 'total(100, 2, 5, 10, iva=0.19, cliente="Ana")', 14, BLUE, "middle")]
    items = [("precio", "100"), ("cantidad", "2"), ("*extras", "(5, 10)"),
             ("iva", "0.19"), ("**datos", "{'cliente': 'Ana'}")]
    for i, (name, value) in enumerate(items):
        x = 15 + i * 140
        body += arrow(x + 65, 70, x + 65, 105)
        body += box(x, 110, 130, 55, name, value, LBLUE if i < 3 else LGREEN)
    body.append(note(192, "Celeste: llegaron por posición. Verde: llegaron por nombre."))
    out("008", "argumentos.svg", 208, "Cómo se reparten los argumentos", body)

    body = []
    for i, (name, count) in enumerate([("a", 3), ("b", 1)]):
        x = 60 + i * 340
        body += box(x, 55, 260, 55, f"{name} = crear_contador()", "función sumar", LBLUE)
        body += arrow(x + 130, 110, x + 130, 148)
        calls = "1 llamada" if count == 1 else f"{count} llamadas"
        body += box(x, 150, 260, 55, f"cuenta = {count}", f"después de {calls}", LORANGE)
    body.append(note(232, "Cada llamada a crear_contador() crea su propia variable cuenta."))
    out("008", "closure.svg", 248, "Dos closures independientes", body)


def clase_009() -> None:
    body = box(285, 45, 150, 55, "try", "código que puede fallar", LBLUE)
    body += arrow(310, 100, 190, 140) + arrow(410, 100, 530, 140)
    body += [text(205, 117, "sin error", 12, GREEN, "end"), text(515, 117, "ValueError", 12, RED)]
    body += box(110, 142, 160, 55, "else", "usar el resultado", LGREEN)
    body += box(450, 142, 160, 55, "except", "reaccionar al fallo", LRED)
    body += arrow(190, 197, 310, 237) + arrow(530, 197, 410, 237)
    body += box(285, 240, 150, 55, "finally", "se ejecuta siempre", LORANGE)
    body.append(note(318, "Un error que ningún except nombra pasa por finally y sigue subiendo."))
    out("009", "flujo-try.svg", 332, "Los cuatro bloques de try", body)

    body = box(270, 45, 180, 55, "BaseException", "raíz de todas", LORANGE)
    for x, name, sub in [(40, "KeyboardInterrupt", "Ctrl+C"), (270, "Exception", "errores comunes"),
                         (500, "SystemExit", "sys.exit()")]:
        body += arrow(360, 100, x + 90, 138)
        body += box(x, 140, 180, 55, name, sub, LBLUE if name == "Exception" else LORANGE)
    for i, (name, sub) in enumerate([("ValueError", "valor inválido"), ("TypeError", "tipo inválido"),
                                     ("LookupError", "KeyError, IndexError"),
                                     ("OSError", "FileNotFoundError")]):
        x = 15 + i * 177
        body += arrow(360, 195, x + 80, 238)
        body += box(x, 240, 160, 55, name, sub, LGREEN)
    body.append(note(318, "except atrapa la clase nombrada y sus descendientes (árbol parcial)."))
    out("009", "jerarquia.svg", 332, "Familia de excepciones", body)


def clase_010() -> None:
    body = box(260, 45, 200, 55, "class Alumno", "nombre, notas, promedio()", LORANGE)
    body += arrow(310, 100, 180, 148) + arrow(410, 100, 540, 148)
    body += box(60, 150, 240, 55, "ana", "notas [6, 7, 5] · promedio 6.0", LBLUE)
    body += box(420, 150, 240, 55, "beto", "notas [4, 5] · promedio 4.5", LGREEN)
    body.append(note(232, "Un molde, dos objetos: mismos métodos, datos propios."))
    out("010", "clase-instancias.svg", 248, "Clase e instancias", body)

    body = [text(180, 55, "Herencia: «es un»", 13, BLUE, "middle", True),
            text(540, 55, "Composición: «tiene un»", 13, GREEN, "middle", True)]
    body += box(105, 70, 150, 55, "Modelo", "describir()", LBLUE)
    body += box(20, 180, 150, 55, "Constante", "predecir: 5", LBLUE)
    body += box(190, 180, 150, 55, "Doble", "predecir: 2x", LBLUE)
    body += arrow(95, 180, 150, 125) + arrow(265, 180, 210, 125)
    body += box(465, 70, 150, 55, "Pipeline", "predecir()", LGREEN)
    body += box(380, 180, 150, 55, "Escalador", "x / 10", LGREEN)
    body += box(550, 180, 150, 55, "Doble", "2x", LGREEN)
    body += arrow(510, 125, 455, 180) + arrow(570, 125, 625, 180)
    body.append(note(262, "La flecha va de la subclase a la base, y del contenedor a sus partes."))
    out("010", "herencia-composicion.svg", 278, "Herencia y composición", body)


def clase_011() -> None:
    body = [text(W / 2, 60, 'Path("datos") / "2026" / "ventas.csv"', 15, BLUE, "middle")]
    body += box(40, 85, 300, 55, "datos/2026", "parent", LORANGE)
    body += box(380, 85, 300, 55, "ventas.csv", "name", LBLUE)
    body += arrow(470, 140, 440, 175) + arrow(590, 140, 620, 175)
    body += box(360, 178, 160, 55, "ventas", "stem", LGREEN)
    body += box(540, 178, 160, 55, ".csv", "suffix", LGREEN)
    out("011", "anatomia-ruta.svg", 250, "Partes de una ruta", body)

    body = []
    for i, (label, deep) in enumerate([('datos.glob("*.csv")', False), ('datos.rglob("*.csv")', True)]):
        x = 30 + i * 350
        body += [text(x, 56, label, 13, bold=True), text(x, 86, "datos/", 13)]
        rows = [(25, "resumen.csv", True), (25, "notas.txt", False), (25, "crudos/", False),
                (50, "enero.csv", deep)]
        for j, (indent, name, found) in enumerate(rows):
            y = 112 + j * 28
            if found:
                body.append(rect(x + indent - 6, y - 17, 140, 24, LGREEN, GREEN))
            body.append(text(x + indent, y, name, 13, INK if found else SOFT))
    body.append(note(240, "En verde, lo que devuelve cada búsqueda."))
    out("011", "glob-rglob.svg", 255, "glob y rglob", body)


def clase_012() -> None:
    body = []
    for i, (name, number) in enumerate([("DEBUG", 10), ("INFO", 20), ("WARNING", 30),
                                        ("ERROR", 40), ("CRITICAL", 50)]):
        x = 15 + i * 140
        passes = number >= 30
        body += box(x, 70, 130, 55, name, str(number), LGREEN if passes else "#f6f8fa")
        body.append(text(x + 65, 145, "se emite" if passes else "se descarta", 12,
                         GREEN if passes else SOFT, "middle"))
    body += [line(290, 55, 290, 155, RED, 2), text(290, 48, "umbral WARNING", 12, RED, "middle")]
    out("012", "niveles.svg", 170, "Niveles y umbral", body)

    body = box(20, 110, 150, 55, "log.debug(...)", "mensaje nivel 10", LORANGE)
    body += arrow(170, 137, 215, 137)
    body += box(220, 110, 170, 55, "Logger", "nivel DEBUG: pasa", LGREEN)
    body += arrow(390, 130, 470, 80) + arrow(390, 145, 470, 195)
    body += box(475, 52, 225, 55, "Handler consola", "nivel INFO: descarta", LRED)
    body += box(475, 168, 225, 55, "Handler archivo", "nivel DEBUG: escribe", LGREEN)
    body.append(note(250, "Primero filtra el logger; después, cada handler por separado."))
    out("012", "recorrido-log.svg", 265, "Recorrido de un mensaje", body)


def clase_013() -> None:
    body = box(20, 95, 170, 55, "archivo.py", "con anotaciones", LBLUE)
    body += arrow(190, 110, 290, 80) + arrow(190, 135, 290, 170)
    body += box(295, 50, 170, 55, "mypy", "lee sin ejecutar", LGREEN)
    body += box(295, 145, 170, 55, "python", "ejecuta", LORANGE)
    body += arrow(465, 77, 520, 77) + arrow(465, 172, 520, 172)
    body += box(525, 50, 175, 55, "informe", "tipos incompatibles", LGREEN)
    body += box(525, 145, 175, 55, "resultado", "no revisa los tipos", LORANGE)
    body.append(note(228, "Son dos caminos independientes: correr mypy es un paso aparte."))
    out("013", "cuando-se-revisa.svg", 243, "Quién mira las anotaciones", body)

    body = box(260, 45, 200, 55, "resultado", "float | None", LORANGE)
    body += arrow(310, 100, 190, 148) + arrow(410, 100, 530, 148)
    body += [text(200, 122, "is None", 12, SOFT, "end"), text(520, 122, "else", 12, SOFT)]
    body += box(80, 150, 220, 55, "None", 'mostrar "sin datos"', "#f6f8fa")
    body += box(420, 150, 220, 55, "float", "se puede redondear", LGREEN)
    body.append(note(232, "El if separa los casos y mypy sabe qué tipo queda en cada rama."))
    out("013", "opcional.svg", 248, "Separar el caso None", body)


def clase_014() -> None:
    values = np.arange(4, dtype=np.int64) + 10
    size = values.itemsize
    body = [text(30, 60, "lista: posiciones con referencias a objetos", 13, bold=True)]
    body += [rect(30 + i * 90, 72, 90, 34, LORANGE, SOFT) for i in range(len(values))]
    for i, v in enumerate(values):
        x = 30 + i * 90
        body.append(dot(x + 45, 89, INK))
        target = 60 + ((i * 3) % 4) * 170
        body += arrow(x + 45, 89, target + 40, 148)
        body += [rect(target, 150, 80, 34, LBLUE, SOFT),
                 text(target + 40, 172, f"int {v}", 13, anchor="middle")]
    body.append(text(30, 225, f"array int64: valores contiguos de {size} bytes", 13, bold=True))
    for i, v in enumerate(values):
        x = 30 + i * 90
        body += [rect(x, 237, 90, 34, LGREEN, SOFT), text(x + 45, 259, str(v), 13, anchor="middle"),
                 text(x + 45, 290, f"byte {i * size}", 11, SOFT, "middle")]
    out("014", "lista-vs-array.svg", 305, "Lista frente a array", body)

    result = int((np.array([100], dtype=np.int8) + np.array([100], dtype=np.int8))[0])
    info = np.iinfo(np.int8)

    def sx(v: float) -> float:
        return 60 + (v - info.min) / (info.max - info.min) * 600

    body = [line(60, 130, 660, 130, SOFT, 2)]
    for v in (info.min, 0, info.max):
        body += [line(sx(v), 123, sx(v), 137, SOFT), text(sx(v), 155, str(v), 12, SOFT, "middle")]
    body += [dot(sx(100), 130, BLUE, 6), text(sx(100), 112, "inicio: 100", 12, BLUE, "middle"),
             dot(sx(result), 130, RED, 6),
             text(sx(result), 112, f"resultado: {result}", 12, RED, "middle")]
    body += [line(sx(100), 80, 660, 80, ORANGE, 2), *arrow(60, 80, sx(result), 80),
             text(610, 68, "sube hasta 127", 12, ORANGE, "middle"),
             text(150, 68, "sigue desde -128", 12, ORANGE, "middle")]
    body.append(note(182, f"int8: 100 + 100 = {result}, porque 200 - 256 = {200 - 256}.", INK))
    out("014", "desborde-int8.svg", 198, "Desborde en int8", body)


if __name__ == "__main__":
    for build in (clase_008, clase_009, clase_010, clase_011, clase_012, clase_013, clase_014):
        build()
