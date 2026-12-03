"""Genera los SVG de las clases 194-200 (parte 4).

Uso:  python scripts/svg/p4_194_200.py
"""

from __future__ import annotations

import hashlib
import math
import sys
from pathlib import Path

import numpy as np
from sklearn.datasets import load_diabetes, load_iris
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import root_mean_squared_error
from sklearn.model_selection import train_test_split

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

ROOT = Path(__file__).resolve().parents[2] / "classes" / "parte-4-mlops"
PALE_BLUE, PALE_GREEN, PALE_ORANGE = "#ddf4ff", "#e6f4ea", "#fff1e0"


def emit(number, name, height, heading, body, footer):
    path = next(ROOT.glob(f"{number}-*")) / "img" / name
    head = text(W / 2, 26, heading, 16, anchor="middle", bold=True)
    foot = text(W / 2, height - 14, footer, 12, SOFT, "middle")
    save(path, height, heading, [head, *body, foot])


def flow(blocks, y, w=150, gap=34, fill=PALE_BLUE):
    left = (W - len(blocks) * w - (len(blocks) - 1) * gap) / 2
    out = []
    for i, (name, sub) in enumerate(blocks):
        x = left + i * (w + gap)
        out += box(x, y, w, 56, name, sub, fill)
        if i < len(blocks) - 1:
            out += arrow(x + w, y + 28, x + w + gap, y + 28)
    return out


def table(columns, rows, top, widths, left=20):
    """Filas de celdas (texto, color de fondo)."""
    out = []
    for r, row in enumerate([[(c, "#f6f8fa") for c in columns], *rows]):
        x = left
        for (value, fill), width in zip(row, widths):
            out += [rect(x, top + r * 30, width, 30, fill, GRID),
                    text(x + width / 2, top + r * 30 + 20, value, 12, INK, "middle", r == 0)]
            x += width
    return out


def c194():
    def md5(data):
        return hashlib.md5(data, usedforsecurity=False).hexdigest()[:8]

    versions = [("commit A", b"id,monto\n1,100\n2,250\n", 55),
                ("commit B", b"id,monto\n1,100\n2,999\n", 135)]
    body = []
    for label, data, y in versions:
        body += box(20, y, 180, 56, f"git: {label}", f"puntero md5 {md5(data)}", PALE_BLUE)
        body += box(270, y, 180, 56, "cache local", f"blob {md5(data)}", PALE_GREEN)
        body += box(520, y, 180, 56, "remote", f"blob {md5(data)}", PALE_ORANGE)
        body += arrow(200, y + 28, 270, y + 28) + arrow(450, y + 28, 520, y + 28)
    body.append(text(485, 125, "dvc push", 11, SOFT, "middle"))
    emit(194, "puntero-cache-remote.svg", 235, "El puntero va a git; el contenido, afuera",
         body, "Dos versiones del CSV: dos huellas y dos blobs completos.")

    run, skip = ("ejecuta", PALE_ORANGE), ("saltea", PALE_GREEN)
    rows = [[(label, "#ffffff"), a, b] for label, a, b in [
        ("1. primera corrida", run, run), ("2. sin cambios", skip, skip),
        ("3. cambia test_size", skip, run), ("4. cambia código, misma salida", run, skip),
        ("5. cambian los datos", run, run)]]
    emit(194, "dvc-repro.svg", 265, "Qué se vuelve a ejecutar",
         table(["Corrida", "prepare", "train"], rows, 45, [340, 170, 170]),
         "La decisión depende del contenido de las entradas de cada stage.")


def c195():
    X, y = load_diabetes(return_X_y=True)
    a, b, c, d = train_test_split(X, y, random_state=42)
    values = []
    for depth in (2, 4, None):
        model = RandomForestRegressor(max_depth=depth, n_estimators=100, random_state=42).fit(a, c)
        values.append((root_mean_squared_error(c, model.predict(a)),
                       root_mean_squared_error(d, model.predict(b))))
    body = [line(70, 260, 690, 260, SOFT)]
    for i, (pair, label) in enumerate(zip(values, ["depth 2", "depth 4", "sin límite"])):
        x = 110 + i * 200
        for j, (value, color) in enumerate(zip(pair, [BLUE, ORANGE])):
            h = value * 3
            body += [rect(x + j * 60, 260 - h, 50, h, color),
                     text(x + j * 60 + 25, 252 - h, f"{value:.2f}", 12, anchor="middle")]
        body.append(text(x + 55, 280, f"run-{i + 1}: {label}", 12, anchor="middle"))
    body += [rect(230, 48, 12, 12, BLUE), text(248, 59, "RMSE train", 12),
             rect(390, 48, 12, 12, ORANGE), text(408, 59, "RMSE validación", 12)]
    emit(195, "runs.svg", 315, "Tres runs sobre el dataset de diabetes", body,
         "Menos es mejor. El menor error de entrenamiento no es el mejor en validación.")

    body = box(40, 105, 170, 56, "servicio", "pide champion", PALE_BLUE)
    body += box(430, 50, 240, 56, "versión 1 (run-1)", "anterior; destino del rollback", "#f6f8fa")
    body += box(430, 150, 240, 56, "versión 2 (run-2)", "champion actual", PALE_GREEN)
    body += arrow(210, 145, 430, 178)
    body += [line(210, 120, 430, 78, GRID, 1.5), text(305, 85, "rollback", 11, SOFT, "middle")]
    emit(195, "alias-registro.svg", 245, "Un alias es un puntero móvil", body,
         "Promover o volver atrás cambia el destino, no el código del servicio.")


def c196():
    def sx(day):
        return 60 + day * 66

    body = [line(sx(0), 130, sx(9.5), 130, SOFT, 1.5)]
    for day, value, color in [(1, "0.90", SOFT), (4, "0.70", GREEN), (8, "0.40", RED)]:
        body += [dot(sx(day), 130, color, 7), text(sx(day), 110, value, 13, color, "middle", True),
                 text(sx(day), 152, f"día {day}", 12, anchor="middle")]
    body += [line(sx(5), 60, sx(5), 175, BLUE, 2),
             text(sx(5), 52, "ejemplo del día 5", 12, BLUE, "middle", True),
             text(sx(4) - 10, 185, "correcto", 12, GREEN, "middle", True),
             text(sx(8), 185, "fuga: del futuro", 12, RED, "middle", True)]
    emit(196, "point-in-time.svg", 225, "Qué se sabía en el momento del ejemplo", body,
         "Se toma la última medición anterior o igual al momento del ejemplo.")

    body = box(20, 90, 170, 56, "offline store", "historial con fechas", PALE_BLUE)
    body += box(300, 45, 170, 56, "entrenamiento", "join point-in-time", "#f6f8fa")
    body += box(300, 140, 170, 56, "online store", "último valor", PALE_GREEN)
    body += box(540, 140, 160, 56, "servicio", "lectura por clave", PALE_ORANGE)
    body += arrow(190, 105, 300, 73) + arrow(190, 130, 300, 168) + arrow(470, 168, 540, 168)
    body.append(text(215, 178, "materializar", 11, SOFT, "middle"))
    emit(196, "offline-online.svg", 235, "Dos almacenes para dos usos", body,
         "Si la materialización se atrasa, el online queda distinto del historial.")


def c197():
    body = box(30, 50, 150, 56, "lint", "ruff", PALE_BLUE)
    body += box(30, 140, 150, 56, "test", "pytest", PALE_BLUE)
    body += box(285, 95, 150, 56, "train", "needs: lint, test", PALE_GREEN)
    body += box(540, 95, 150, 56, "gate", "exit 0 o exit 1", PALE_ORANGE)
    body += arrow(180, 78, 285, 115) + arrow(180, 168, 285, 132) + arrow(435, 123, 540, 123)
    emit(197, "jobs.svg", 235, "Grafo de jobs de un pipeline de ML", body,
         "Lo barato corre primero y en paralelo.")

    X, y = load_iris(return_X_y=True)
    accs = []
    for seed in range(30):
        a, b, c, d = train_test_split(X, y, test_size=0.2, random_state=seed, stratify=y)
        accs.append(RandomForestClassifier(n_estimators=50, random_state=0).fit(a, c).score(b, d))
    values, counts = np.unique(np.round(accs, 3), return_counts=True)
    step = 620 / len(values)
    body = [line(60, 240, 690, 240, SOFT)]
    for i, (value, count) in enumerate(zip(values, counts)):
        x, h = 70 + i * step, count / counts.max() * 160
        mid = x + step * 0.35
        body += [rect(x, 240 - h, step * 0.7, h, BLUE),
                 text(mid, 232 - h, f"{count} veces", 12, anchor="middle"),
                 text(mid, 260, f"{value:.3f}", 12, anchor="middle")]
    emit(197, "ruido-metrica.svg", 300, "Mismo modelo, 30 particiones de Iris", body,
         "Eje horizontal: accuracy en 30 filas de test.")


def c198():
    cache, build = PALE_GREEN, PALE_ORANGE
    body = [text(185, 55, "Orden malo", 13, anchor="middle", bold=True),
            text(535, 55, "Orden bueno", 13, anchor="middle", bold=True)]
    body += box(50, 70, 270, 56, "COPY . /app", "se reconstruye", build)
    body += box(50, 135, 270, 56, "RUN pip install", "se reconstruye", build)
    body += box(400, 70, 270, 56, "COPY requirements.txt", "cache", cache)
    body += box(400, 135, 270, 56, "RUN pip install", "cache", cache)
    body += box(400, 200, 270, 56, "COPY app.py", "se reconstruye", build)
    emit(198, "capas-cache.svg", 295, "Después de cambiar solo app.py", body,
         "Una capa que cambia invalida todas las que vienen después.")

    body = [text(30, 55, "Etapa builder (no se publica)", 13, bold=True)]
    body += flow([("base", "python slim"), ("compilar", "solo para build"),
                  ("librerías", "en /install")], 68, fill=PALE_ORANGE)
    body.append(text(30, 172, "Etapa final (se publica)", 13, bold=True))
    body += flow([("base limpia", "python slim"), ("librerías", "COPY --from"),
                  ("app y modelo", "usuario app")], 188, fill=PALE_GREEN)
    body += [line(544, 124, 544, 148, SOFT, 1.5), line(544, 148, 360, 148, SOFT, 1.5)]
    body += arrow(360, 148, 360, 188)
    emit(198, "multi-stage.svg", 285, "Build multi-stage", body,
         "El compilador queda fuera de la imagen final.")


def c199():
    body = flow([("pedido", "JSON"), ("esquema", "Pydantic"),
                 ("modelo", "ya en memoria"), ("respuesta", "200 + JSON")], 55, w=135)
    left = (W - 4 * 135 - 3 * 34) / 2 + 135 + 34
    body += box(left, 160, 135, 56, "error 422", "campo y regla", PALE_ORANGE)
    body += arrow(left + 67, 111, left + 67, 160)
    emit(199, "pedido.svg", 255, "Recorrido de un pedido", body,
         "El modelo solo recibe datos que cumplen el contrato.")

    body = [text(30, 58, "En lifespan", 13, bold=True),
            text(30, 155, "Dentro del endpoint", 13, bold=True)]
    body += flow([("cargar", "una vez"), ("pedido 1", "predecir"),
                  ("pedido 2", "predecir"), ("pedido 3", "predecir")], 70, w=135, fill=PALE_GREEN)
    body += flow([("pedido 1", "cargar y predecir"), ("pedido 2", "cargar y predecir"),
                  ("pedido 3", "cargar y predecir")], 167, w=150, fill=PALE_ORANGE)
    emit(199, "lifespan.svg", 262, "Cuántas veces se carga el modelo", body,
         "Esquema del orden de operaciones; no representa tiempos medidos.")


def c200():
    body = flow([("deseado", "replicas: 3"), ("observar", "hay 2 pods"),
                 ("corregir", "crear 1 pod")], 60, w=170, gap=50)
    body += [line(580, 116, 580, 150, SOFT, 1.5), line(580, 150, 140, 150, SOFT, 1.5)]
    body += arrow(140, 150, 140, 116)
    body.append(text(W / 2, 170, "se repite sin parar", 12, SOFT, "middle"))
    emit(200, "reconciliacion.svg", 210, "El ciclo de reconciliación", body,
         "Kubernetes compara lo declarado con lo que existe.")

    pods, history = 3, []
    for demand in [40, 90, 180, 300, 300, 120, 40]:
        use = demand * 3 / pods
        ratio = use / 50
        new = pods if abs(ratio - 1) <= 0.1 else max(3, min(10, math.ceil(pods * ratio)))
        history.append((use, new))
        pods = new

    def sx(i):
        return 80 + i * 90

    def sy(use):
        return 195 - use * 1.1

    body = [text(30, 52, "Uso medio por pod (%)", 12, bold=True),
            text(30, 219, "Pods decididos", 12, bold=True),
            line(50, 200, 650, 200, SOFT), line(50, 330, 650, 330, SOFT),
            line(50, sy(50), 650, sy(50), GREEN, 1),
            text(654, sy(50) + 4, "objetivo 50", 11, GREEN),
            poly([(sx(i), sy(use)) for i, (use, _) in enumerate(history)], BLUE)]
    for i, (use, new) in enumerate(history):
        height = new * 9
        body += [dot(sx(i), sy(use), BLUE),
                 text(sx(i) - 6, sy(use) + (-10 if use > 50 else 17), f"{use:.0f}", 11),
                 rect(sx(i) - 20, 330 - height, 40, height, ORANGE),
                 text(sx(i), 323 - height, str(new), 12, anchor="middle"),
                 text(sx(i), 347, f"paso {i + 1}", 11, SOFT, "middle")]
    emit(200, "hpa.svg", 380, "El HPA durante un pico de carga", body,
         "Simulación simplificada: sin ventana de estabilización ni demora de arranque.")


if __name__ == "__main__":
    for make in (c194, c195, c196, c197, c198, c199, c200):
        make()
    print("SVG generados para las clases 194-200")
