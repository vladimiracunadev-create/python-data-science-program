"""Genera los SVG de las clases 169-174 (parte 2).

Uso:  python scripts/svg/p2_169_174.py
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
    box,
    dot,
    line,
    poly,
    rect,
    save,
    text,
)

ROOT = Path(__file__).resolve().parents[2] / "classes" / "parte-2-deep-learning"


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
        out += [text(230, y + 17, label, 13, anchor="end"),
                rect(240, y, width, 24, color),
                text(248 + width, y + 17, fmt.format(value), 12)]
    return out


def flow(blocks, y, w=150, gap=32):
    left = (W - len(blocks) * w - (len(blocks) - 1) * gap) / 2
    out = []
    for i, (name, sub) in enumerate(blocks):
        x = left + i * (w + gap)
        out += box(x, y, w, 56, name, sub)
        if i:
            out += arrow(x - gap + 2, y + 28, x - 2, y + 28)
    return out


def svg_169():
    def sx(v):
        return 80 + (v + 1.0) / 2.5 * 560

    scale = 2.5 / 255
    zero = round(-128 + 1.0 / scale)
    body = [line(80, 80, 640, 80, INK, 2), line(80, 180, 640, 180, INK, 2),
            text(30, 84, "real", 12, SOFT), text(30, 184, "int8", 12, SOFT)]
    for value in [-1.0, -0.2, 0.4, 1.5]:
        q = int(np.clip(round(value / scale) + zero, -128, 127))
        x = sx(value)
        body += [dot(x, 80, BLUE), dot(x, 180, ORANGE), line(x, 86, x, 174, SOFT),
                 text(x, 66, f"{value:g}", 13, anchor="middle"),
                 text(x, 202, str(q), 13, anchor="middle")]
    emit("169", "cuantizacion-int8.svg", 250, "De reales a enteros de 8 bits", body,
         f"Escala s = {scale:.4f} y zero point z = {zero}.")
    # Mismos valores que imprime el bloque 2 de la clase.
    from sklearn.datasets import load_digits
    from sklearn.model_selection import train_test_split

    X, y = load_digits(return_X_y=True)
    X = (X / 16).astype(np.float32)
    X_tr, X_te = train_test_split(X, random_state=0, stratify=y)

    def error(high):
        low = min(float(X_tr[:100].min()), 0.0)
        s = (high - low) / 255
        z = int(round(-128 - low / s))
        q = np.clip(np.round(X_te / s) + z, -128, 127)
        return float(np.abs(X_te - (q - z) * s).mean())

    typical, outlier = error(float(X_tr[:100].max())), error(50.0)
    emit("169", "calibracion.svg", 170, "Error medio de las entradas según la calibración",
         bars([("calibración típica", typical, GREEN), ("con un atípico de 50", outlier, RED)],
              55, outlier, "{:.4f}"),
         "Un solo extremo ensancha cada salto de la escala.")


def svg_170():
    emit("170", "flujo-tfjs.svg", 160, "Del entrenamiento al navegador",
         flow([("Python", "modelo entrenado"), ("Conversor", "json + shards"),
               ("Servidor web", "archivos estáticos"), ("Navegador", "carga y predice")], 55),
         "La inferencia ocurre en el equipo del usuario.")
    items = [(name, 5_000_000 * size * 8 / 10e6, color)
             for name, size, color in [("float32", 4, RED), ("float16", 2, ORANGE), ("int8", 1, GREEN)]]
    emit("170", "descarga.svg", 210, "Descarga de 5 millones de parámetros a 10 Mbit/s",
         bars(items, 55, 16, "{:.0f} s"), "Solo pesos; sin latencia, caché ni compresión.")


def svg_171():
    cases = [("en serie", 30, 20, False), ("con prefetch", 30, 20, True),
             ("GPU 2x", 30, 10, True), ("datos 3x más rápidos", 10, 20, True)]
    items = [(n, max(d, c) if o else d + c, BLUE) for n, d, c, o in cases]
    emit("171", "cuello-de-botella.svg", 245, "Tiempo por paso (ejemplo supuesto)",
         bars(items, 55, 50, "{} ms"), "Acelerar la etapa que no limita no cambia el paso.")
    body = []
    for i, (name, exp, frac) in enumerate([("float32", 8, 23), ("float16", 5, 10), ("bfloat16", 8, 7)]):
        y, x = 55 + i * 45, 150
        body.append(text(135, y + 18, name, 13, anchor="end", bold=True))
        for bits, color in [(1, SOFT), (exp, ORANGE), (frac, BLUE)]:
            body.append(rect(x, y, bits * 15, 26, color, "#ffffff"))
            x += bits * 15
        body.append(text(x + 10, y + 18, f"1 + {exp} + {frac}", 12))
    body += [rect(170, 195, 14, 14, SOFT), text(190, 207, "signo", 12),
             rect(300, 195, 14, 14, ORANGE), text(320, 207, "exponente (rango)", 12),
             rect(480, 195, 14, 14, BLUE), text(500, 207, "fracción (precisión)", 12)]
    emit("171", "formatos.svg", 250, "Cómo se reparten los bits", body,
         "El ancho de cada tramo es proporcional a su cantidad de bits.")


def svg_172():
    body = []
    body += box(70, 55, 210, 56, "Réplica A: x = 1, 2", "gradiente -10")
    body += box(440, 55, 210, 56, "Réplica B: x = 3, 4", "gradiente -50")
    body += box(255, 160, 210, 56, "All-reduce (promedio)", "gradiente -30")
    body += arrow(175, 113, 290, 158) + arrow(545, 113, 430, 158)
    emit("172", "all-reduce.svg", 265, "Data parallelism con dos réplicas", body,
         "Ambas reciben -30 y aplican la misma actualización.")
    ns = np.arange(1, 17)
    real = [100 / (100 / n + (8 if n > 1 else 0)) for n in ns]

    def sx(n):
        return 80 + (n - 1) / 15 * 560

    def sy(s):
        return 260 - s / 16 * 200

    body = [line(80, 260, 640, 260, SOFT), line(80, 60, 80, 260, SOFT),
            poly([(sx(n), sy(n)) for n in ns], GRID, 2),
            poly([(sx(n), sy(s)) for n, s in zip(ns, real)], BLUE, 2.5),
            text(560, 80, "ideal", 12, SOFT, "end"),
            text(640, sy(real[-1]) - 10, f"con comunicación: {real[-1]:.2f}", 12, BLUE, "end")]
    for n in [1, 4, 8, 16]:
        body.append(text(sx(n), 278, str(n), 12, anchor="middle"))
    for s in [4, 8, 16]:
        body.append(text(70, sy(s) + 4, str(s), 12, anchor="end"))
    emit("172", "speedup.svg", 320, "Speedup según la cantidad de dispositivos", body,
         "Modelo de juguete: 100 ms repartibles más 8 ms de comunicación.")


def svg_173():
    emit("173", "transformaciones.svg", 160, "Transformaciones que se componen",
         flow([("f", "un ejemplo"), ("grad(f)", "su gradiente"),
               ("vmap(...)", "un lote"), ("jit(...)", "compilada")], 55),
         "Cada transformación recibe una función y devuelve otra.")
    body = []
    for i, (call, action, color) in enumerate([
        ("1.ª llamada: forma (3,)", "traza y compila", ORANGE),
        ("2.ª llamada: forma (3,)", "reutiliza", GREEN),
        ("3.ª llamada: forma (4,)", "traza y compila", ORANGE),
    ]):
        y = 55 + i * 48
        body += [rect(90, y, 230, 34, "#f6f8fa", SOFT), text(205, y + 22, call, 13, anchor="middle")]
        body += arrow(325, y + 17, 395, y + 17)
        body += [rect(400, y, 220, 34, color),
                 text(510, y + 22, action, 13, "#ffffff", "middle", True)]
    emit("173", "jit-cache.svg", 230, "Cuándo jit vuelve a compilar", body,
         "Con el mismo tipo de dato; un tipo distinto también obliga a trazar.")


def svg_174():
    body = flow([("Artifact Registry", "imagen"), ("Worker pool", "máquinas + GPU"),
                 ("Cloud Storage", "checkpoints, modelo")], 55, 180, 50)
    body += box(270, 165, 180, 50, "Cloud Storage", "datos de entrada")
    body += arrow(360, 163, 360, 113)
    emit("174", "custom-job.svg", 260, "Piezas de un custom job", body,
         "Las máquinas son temporales; lo importante queda en almacenamiento.")

    def simulate(interval, seed):
        rng = np.random.default_rng(seed)
        saved, done, clock = 0, 0, 0.0
        while saved < 600:
            clock += 1
            if rng.random() < 1 / 120:
                done = saved
                continue
            done += 1
            if done % interval == 0 or done == 600:
                clock += 1.0
                saved = done
        return clock

    means = [(n, float(np.mean([simulate(n, s) for s in range(100)]))) for n in [1, 10, 30, 120]]
    items = [(f"cada {n} min", m, BLUE) for n, m in means]
    emit("174", "checkpoints.svg", 250, "Tiempo medio para 600 min de trabajo útil",
         bars(items, 55, max(m for _, m in means), "{:.0f} min"),
         "Simulación. Sin guardados intermedios (600) el promedio queda muy fuera de escala.")


if __name__ == "__main__":
    for make in (svg_169, svg_170, svg_171, svg_172, svg_173, svg_174):
        make()
