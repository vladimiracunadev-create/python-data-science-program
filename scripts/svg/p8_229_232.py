"""Genera los SVG de las clases 229-232 (parte 8, capstones).

Los que muestran datos ejecutan los bloques ``python`` de cada README, así las
figuras y el texto salen de los mismos cálculos.

Uso:  python scripts/svg/p8_229_232.py
"""

from __future__ import annotations

import contextlib
import io
import re
import sys
import warnings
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

ROOT = Path(__file__).resolve().parents[2] / "classes" / "parte-8-capstones"


def folder(number):
    return next(ROOT.glob(f"{number}-*"))


def lesson(number):
    """Ejecuta los bloques python de la explicación y devuelve sus variables."""
    readme = (folder(number) / "README.md").read_text(encoding="utf-8")
    section = readme.split("## 🧠 Explicación paso a paso", 1)[1].split("\n## 📖", 1)[0]
    names: dict = {"__name__": "__lesson__"}
    with contextlib.redirect_stdout(io.StringIO()), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for code in re.findall(r"^```python\n(.*?)^```", section, re.M | re.S):
            exec(compile(code, number, "exec", dont_inherit=True), names)  # nosec B102 - codigo propio de la clase
    return names


def emit(number, name, height, heading, body, footer):
    head = text(W / 2, 26, heading, 16, anchor="middle", bold=True)
    foot = text(W / 2, height - 14, footer, 12, SOFT, "middle")
    save(folder(number) / "img" / name, height, heading, [head, *body, foot])


def axes(left, right, top, bottom, ticks, sy, fmt):
    out = [line(left, bottom, right, bottom, SOFT), line(left, top, left, bottom, SOFT)]
    for v in ticks:
        out += [line(left, sy(v), right, sy(v), GRID),
                text(left - 6, sy(v) + 4, fmt.format(v), 11, SOFT, "end")]
    return out


def svg_229():
    stages = [("1. EDA", "01_eda.ipynb"), ("2. Features", "features.py"),
              ("3. Modelo + tuning", "train.py"), ("4. Model Card", "MODEL_CARD.md"),
              ("5. API", "api/main.py"), ("6. Dashboard + CI", "app.py, ci.yml")]
    body = []
    for i, (name, sub) in enumerate(stages):
        x, y = 40 + (i % 3) * 230, 65 + (i // 3) * 100
        body += box(x, y, 180, 56, name, sub)
        if i % 3:
            body += arrow(x - 48, y + 28, x - 2, y + 28)
    # De la fase 3 a la 4, pasando entre las dos filas.
    body += [line(590, 121, 590, 143, SOFT, 1.5), line(590, 143, 130, 143, SOFT, 1.5),
             *arrow(130, 143, 130, 163),
             line(560, 65, 560, 48, ORANGE, 1.5), line(560, 48, 130, 48, ORANGE, 1.5),
             *[line(130, 48, 130, 63, ORANGE, 1.5), dot(130, 63, ORANGE, 3)]]
    emit("229", "fases.svg", 255, "Fases y entregables", body,
         "Línea naranja: si la evaluación del modelo falla, se vuelve a los datos.")

    n = lesson("229")
    u, c = n["umbrales"], n["costos"]
    top = int(np.ceil(max(c) / 300)) * 300

    def sx(v):
        return 80 + v * 600

    def sy(v):
        return 260 - v / top * 200

    body = axes(80, 680, 60, 260, range(0, top + 1, 300), sy, "{:.0f}")
    body.append(poly([(sx(a), sy(b)) for a, b in zip(u, c)], BLUE))
    for value, color, label in [(n["umbral"], GREEN, "mínimo"), (0.5, RED, "0.50")]:
        cost = c[int(np.argmin(np.abs(u - value)))]
        body += [dot(sx(value), sy(cost), color, 5),
                 text(sx(value), sy(cost) - 12, f"{label}: {cost}", 13, color, "middle", True)]
    body += [text(sx(v), 278, f"{v:.1f}", 11, SOFT, "middle") for v in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)]
    emit("229", "umbral.svg", 315, "Costo en validación según el umbral", body,
         "Eje horizontal: umbral. Costo = 5 por baja perdida + 1 por aviso de más.")


def svg_230():
    n = lesson("230")
    total, cuts, horizon = len(n["y"]), n["cortes"], n["H"]

    def bx(day):  # se muestra desde el día 500
        return 100 + (day - 500) / (total - 500) * 580

    body = []
    for i, cut in enumerate(cuts):
        y = 50 + i * 24
        body += [text(90, y + 13, f"ventana {i + 1}", 12, anchor="end"),
                 rect(100, y, bx(cut) - 100, 16, "#b6d4f5"),
                 rect(bx(cut), y, bx(cut + horizon) - bx(cut), 16, ORANGE)]
    body += [text(100, 258, "día 500", 11, SOFT), text(680, 258, f"día {total}", 11, SOFT, "end")]
    emit("230", "backtesting.svg", 295, "Ventana de entrenamiento que crece", body,
         "Azul: entrenamiento (empieza en el día 0). Naranja: 14 días evaluados.")

    real, pred = n["reales"], n["preds"]
    low, high = pred + n["q10"], pred + n["q90"]
    lo = float(min(real.min(), low.min())) - 1
    hi = float(max(real.max(), high.max())) + 1

    def sx(i):
        return 70 + i / (len(real) - 1) * 610

    def sy(v):
        return 260 - (v - lo) / (hi - lo) * 200

    body = axes(70, 680, 60, 260, np.linspace(lo, hi, 5), sy, "{:.0f}")
    body += [poly([(sx(i), sy(v)) for i, v in enumerate(s)], color, width)
             for s, color, width in [(low, "#8fbce8", 1.2), (high, "#8fbce8", 1.2), (pred, BLUE, 1.5)]]
    inside = (real >= low) & (real <= high)
    body += [dot(sx(i), sy(v), INK if inside[i] else RED, 3) for i, v in enumerate(real)]
    body += [text(70, 278, "día 1", 11, SOFT), text(680, 278, f"día {len(real)}", 11, SOFT, "end")]
    emit("230", "intervalos.svg", 315, "Pronóstico y banda P10 a P90", body,
         f"Puntos rojos: fuera de la banda. Cobertura observada: {inside.mean():.2f}.")


def svg_231():
    body = [text(30, 68, "Etapa 1", 13, bold=True), text(30, 168, "Etapa 2", 13, bold=True)]
    for y, mid, head, fill in [
        (80, ("Backbone", "congelado"), ("Cabeza nueva", "se entrena"), "#eaeef2"),
        (180, ("Backbone", "lr = 1e-5"), ("Cabeza", "lr = 1e-3"), "#ddf4e4"),
    ]:
        body += box(30, y, 150, 56, "Imagen", "píxeles", fill="#ffffff")
        body += box(270, y, 180, 56, *mid, fill=fill)
        body += box(540, y, 150, 56, *head, fill="#ddf4e4")
        body += arrow(182, y + 28, 268, y + 28) + arrow(452, y + 28, 538, y + 28)
    emit("231", "transferencia.svg", 280, "Transfer learning en dos etapas", body,
         "Gris: pesos fijos. Verde: pesos que se actualizan.")

    curves = lesson("231")["curvas"]
    sizes = [5, 20, 50]

    def sy(v):
        return 260 - (v - 0.4) / 0.6 * 190

    body = []
    for k, scenario in enumerate(["centradas", "desplazadas"]):
        left = 60 + k * 350
        xs = [left + 40 + i * 100 for i in range(3)]
        body += axes(left, left + 280, 70, 260, [0.4, 0.6, 0.8, 1.0], sy, "{:.1f}")
        body.append(text(left + 140, 56, f"Imágenes {scenario}", 13, anchor="middle", bold=True))
        for kind, color in [("pixeles", ORANGE), ("transfer", BLUE)]:
            pts = [(x, sy(curves[scenario, m][kind])) for x, m in zip(xs, sizes)]
            body.append(poly(pts, color))
            body += [dot(x, y, color) for x, y in pts]
        body += [text(x, 278, str(m), 11, SOFT, "middle") for x, m in zip(xs, sizes)]
    body += [dot(250, 300, ORANGE), text(262, 304, "píxeles", 12),
             dot(390, 300, BLUE), text(402, 304, "features transferidas", 12)]
    emit("231", "curvas.svg", 342, "Accuracy en test (promedio de 10 muestras)", body,
         "Eje horizontal: ejemplos etiquetados por clase. El eje vertical empieza en 0.4.")


def svg_232():
    levels = [("Portada", "quién sos y 3 proyectos"), ("Página de proyecto", "métrica, figura, demo"),
              ("Repositorio", "código y cómo correrlo")]
    body = []
    for i, (name, sub) in enumerate(levels):
        x = 30 + i * 240
        body += box(x, 60, 180, 56, name, sub)
        if i:
            body += arrow(x - 58, 88, x - 2, 88)
    emit("232", "niveles.svg", 165, "Tres niveles de lectura", body,
         "Cada nivel responde una pregunta más y enlaza al siguiente.")

    metrics = lesson("232")["metricas"]
    body = []
    for i, ((name, (mean, std)), color) in enumerate(zip(metrics.items(), [SOFT, BLUE])):
        y = 60 + i * 50
        body += [text(140, y + 19, name, 13, anchor="end"), rect(150, y, mean * 420, 28, color),
                 text(160 + mean * 420, y + 19, f"{mean:.3f} ± {std:.3f}", 13)]
    body.append(line(150, 50, 150, 150, INK))
    emit("232", "baseline.svg", 195, "La métrica se lee contra el baseline", body,
         "Balanced accuracy, validación cruzada de 5 folds. Las barras empiezan en 0.")


if __name__ == "__main__":
    for build in (svg_229, svg_230, svg_231, svg_232):
        build()
    print("SVG de 229-232 generados")
