"""SVG de apoyo de los README de las Partes 6, 7 y 8.

Uso:  python scripts/svg/readme_p6_p8.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from generate_class_svgs import SOFT, W, arrow, box, save, text  # noqa: E402

CLASSES = Path(__file__).resolve().parents[2] / "classes"
P6 = CLASSES / "parte-6-sistemas-de-recomendacion" / "img"
P7 = CLASSES / "parte-7-etica-fairness-privacidad" / "img"
P8 = CLASSES / "parte-8-capstones" / "img"
BLUE_BG, GREEN_BG, ORANGE_BG = "#ddf4ff", "#dafbe1", "#fff1e5"
FILLS = (BLUE_BG, ORANGE_BG, GREEN_BG)


def title(s: str) -> str:
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def flow(path: Path, name: str, steps: list[tuple[str, str]], back: str) -> None:
    """Pasos en fila con una flecha de retorno del último al primero."""
    body = [title(name)]
    width, gap = 142, 30
    pitch = width + gap
    for i, (step, sub) in enumerate(steps):
        x = 12 + i * pitch
        body += box(x, 50, width, 55, step, sub, BLUE_BG)
        if i < len(steps) - 1:
            body += arrow(x + width, 77, x + pitch, 77)
    first = 12 + width / 2
    last = first + (len(steps) - 1) * pitch
    body.append(f'<polyline points="{last},105 {last},130 {first},130" fill="none" '
                f'stroke="{SOFT}" stroke-width="1.5"/>')
    body += arrow(first, 130, first, 105)
    body.append(text(W / 2, 155, back, 12, SOFT, "middle"))
    save(path, 170, name, body)


def table(path: Path, name: str, rows: list[tuple[str, str, str, str]]) -> None:
    """Mapa de decisión: situación a la izquierda, herramienta a la derecha."""
    body = [title(name)]
    for i, (have, example, tool, classes) in enumerate(rows):
        y = 45 + i * 70
        body += box(40, y, 280, 55, have, example)
        body += arrow(320, y + 27, 400, y + 27)
        body += box(400, y, 280, 55, tool, classes, GREEN_BG)
    save(path, 45 + len(rows) * 70, name, body)


def route(path: Path, name: str, blocks: list[tuple[str, str]]) -> None:
    """Bloques de la parte en orden de lectura."""
    body = [title(name)]
    for i, (block, rng) in enumerate(blocks):
        y = 45 + i * 80
        body += box(210, y, 300, 55, block, rng, FILLS[i % 3])
        if i < len(blocks) - 1:
            body += arrow(360, y + 55, 360, y + 80)
    save(path, 35 + len(blocks) * 80, name, body)


def parte_6() -> None:
    flow(P6 / "ciclo.svg", "El ciclo de un recomendador",
         [("Interacciones", "quién usó qué"), ("Modelo", "aprende gustos"),
          ("Top-k", "ordena candidatos"), ("Evaluación", "¿acertó arriba?")],
         "Lo que el usuario hace con la lista se vuelve el dato de la siguiente vuelta.")
    table(P6 / "mapa-enfoques.svg", "Qué enfoque mirar primero", [
        ("Muchas interacciones", "poca información extra", "Filtrado colaborativo", "clases 216-217"),
        ("Buenas descripciones", "poco historial", "Basado en contenido", "clase 218"),
        ("Ambas cosas", "señales complementarias", "Híbrido", "clase 219"),
        ("Usuario o ítem nuevo", "sin historial", "Popularidad y onboarding", "clase 221")])
    route(P6 / "recorrido.svg", "Recorrido de la Parte 6", [
        ("1. Aprender de interacciones", "clases 216-217"),
        ("2. Contenido y mezclas", "clases 218-219"),
        ("3. Medir y arrancar en frío", "clases 220-221"),
        ("4. Herramientas", "clase 222")])


def parte_7() -> None:
    flow(P7 / "ciclo.svg", "El ciclo de una auditoría responsable",
         [("Contexto", "a quién afecta"), ("Datos", "qué traen"),
          ("Medición", "por grupo"), ("Mitigación", "y documentación")],
         "No se audita una sola vez: cambian los datos, el uso y las personas afectadas.")
    table(P7 / "mapa-riesgos.svg", "Qué mirar según la preocupación", [
        ("¿Trata peor a un grupo?", "decisiones sobre personas", "Sesgo y fairness", "clases 223-224"),
        ("¿Revela a un individuo?", "estadísticas o modelos", "Privacidad diferencial", "clase 225"),
        ("Datos que no se mueven", "hospitales, teléfonos", "Federated learning", "clase 226"),
        ("¿Qué exige la norma?", "Unión Europea", "GDPR y AI Act", "clase 227"),
        ("¿Se puede repetir?", "auditar un resultado", "Reproducibilidad", "clase 228")])
    route(P7 / "recorrido.svg", "Recorrido de la Parte 7", [
        ("1. Sesgo y fairness", "clases 223-224"),
        ("2. Privacidad", "clases 225-226"),
        ("3. Norma y reproducibilidad", "clases 227-228")])


def parte_8() -> None:
    flow(P8 / "ciclo.svg", "El ciclo de un capstone",
         [("Problema", "métrica y baseline"), ("Datos y modelo", "con tracking"),
          ("Despliegue", "API o dashboard"), ("Comunicación", "README y demo")],
         "El feedback sobre la entrega devuelve el trabajo al planteo del problema.")
    table(P8 / "mapa-capstones.svg", "Qué demuestra cada entrega", [
        ("Filas y columnas", "datos tabulares", "Capstone 1", "clase 229"),
        ("Texto o fechas", "elegís una rama", "Capstone 2", "clase 230"),
        ("Imágenes", "modelo preentrenado", "Capstone 3", "clase 231"),
        ("Tres proyectos listos", "para mostrar", "Portafolio público", "clase 232")])
    route(P8 / "recorrido.svg", "Recorrido de la Parte 8", [
        ("1. Tabular", "clase 229"), ("2. NLP o series", "clase 230"),
        ("3. Visión", "clase 231"), ("4. Portafolio", "clase 232")])


if __name__ == "__main__":
    parte_6()
    parte_7()
    parte_8()
