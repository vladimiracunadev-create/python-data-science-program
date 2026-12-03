"""SVG de apoyo del README de la Parte 2.

Uso:  python scripts/svg/p2_readme.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from generate_class_svgs import SOFT, W, arrow, box, save, text  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "classes" / "parte-2-deep-learning" / "img"
BLUE_BG, GREEN_BG, ORANGE_BG = "#ddf4ff", "#dafbe1", "#fff1e5"


def title(s: str) -> str:
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def ciclo() -> None:
    name = "El ciclo de entrenamiento de una red"
    body = [title(name)]
    steps = [("Lote", "ejemplos"), ("Forward", "la red predice"),
             ("Loss", "cuánto erró"), ("Backprop", "gradientes"),
             ("Optimizador", "ajusta pesos")]
    for i, (step, sub) in enumerate(steps):
        x = 10 + i * 145
        body += box(x, 50, 120, 55, step, sub, BLUE_BG)
        if i < len(steps) - 1:
            body += arrow(x + 120, 77, x + 145, 77)
    # Retorno del último paso al primero
    body.append(f'<polyline points="650,105 650,130 70,130" fill="none" stroke="{SOFT}" '
                'stroke-width="1.5"/>')
    body += arrow(70, 130, 70, 105)
    body.append(text(W / 2, 155, "Se repite lote tras lote. Una pasada por todos los datos es una época.",
                     12, SOFT, "middle"))
    save(OUT / "ciclo.svg", 170, name, body)


def mapa() -> None:
    name = "Qué arquitectura mirar primero"
    body = [title(name)]
    rows = [("Filas y columnas", "datos tabulares", "MLP", "clases 100-106"),
            ("Imágenes", "clasificar, detectar", "CNN preentrenada", "clases 128-134"),
            ("Series o señales", "el orden importa", "RNN o Conv1D", "clases 135-138"),
            ("Texto y lenguaje", "entender o generar", "Transformer", "clases 139-155"),
            ("Crear contenido nuevo", "sobre todo imágenes", "VAE, GAN o difusión", "clases 156-160"),
            ("Decidir y recibir premio", "juegos, control", "Reinforcement learning", "clases 161-165")]
    for i, (have, example, tool, classes) in enumerate(rows):
        y = 45 + i * 70
        body += box(60, y, 250, 55, have, example)
        body += arrow(310, y + 27, 410, y + 27)
        body += box(410, y, 250, 55, tool, classes, GREEN_BG)
    save(OUT / "mapa-arquitecturas.svg", 465, name, body)


def recorrido() -> None:
    name = "Recorrido de la Parte 2"
    body = [title(name)]
    rows = [([("1. Primeras redes", "100-106"), ("2. Entrenar en profundo", "107-117"),
              ("3. Herramientas", "118-127")], BLUE_BG),
            ([("4. Visión", "128-134"), ("5. Secuencias y atención", "135-144"),
              ("6. LLMs y aplicaciones", "145-155")], ORANGE_BG),
            ([("7. Modelos generativos", "156-160"), ("8. Refuerzo", "161-165"),
              ("9. Producción y escala", "166-174")], GREEN_BG)]
    for r, (blocks, fill) in enumerate(rows):
        y = 50 + r * 100
        for i, (block, rng) in enumerate(blocks):
            x = 15 + i * 240
            body += box(x, y, 210, 55, block, f"clases {rng}", fill)
            if i < 2:
                body += arrow(x + 210, y + 27, x + 240, y + 27)
        if r < 2:
            body.append(f'<polyline points="600,{y + 55} 600,{y + 78} 120,{y + 78}" fill="none" '
                        f'stroke="{SOFT}" stroke-width="1.5"/>')
            body += arrow(120, y + 78, 120, y + 100)
    save(OUT / "recorrido.svg", 325, name, body)


if __name__ == "__main__":
    ciclo()
    mapa()
    recorrido()
