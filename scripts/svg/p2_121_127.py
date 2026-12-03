"""Genera los SVG de las clases 121-127 (parte 2) a partir de cálculos reales.

Uso:  python scripts/svg/p2_121_127.py
"""

from __future__ import annotations

import sys
import zlib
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
    dot,
    line,
    poly,
    rect,
    save,
    text,
)

ROOT = Path(__file__).resolve().parents[2] / "classes" / "parte-2-deep-learning"


def img(number: str, name: str) -> Path:
    return next(ROOT.glob(f"{number}-*")) / "img" / name


def title(s: str) -> str:
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def note(y: float, s: str) -> str:
    return text(W / 2, y, s, 12, SOFT, "middle")


def cell(x, y, w, h, label, color, size=12) -> list[str]:
    return [rect(x, y, w, h, "#ffffff", color),
            text(x + w / 2, y + h / 2 + 4, label, size, INK, "middle")]


def link(x1, y1, x2, y2, color=SOFT) -> list[str]:
    """Flecha recta con punta dibujada con líneas."""
    d = np.array([x2 - x1, y2 - y1], float)
    d /= np.linalg.norm(d)
    n = np.array([-d[1], d[0]])
    tip = np.array([x2, y2], float)
    out = [line(x1, y1, x2, y2, color, 1.6)]
    for s in (1, -1):
        p = tip - 8 * d + 4 * s * n
        out.append(line(x2, y2, p[0], p[1], color, 1.6))
    return out


def axes(left, top, w, h, xticks, yticks, sx, sy) -> list[str]:
    out = [rect(left, top, w, h, "none", GRID)]
    for v in xticks:
        out.append(text(sx(v), top + h + 16, f"{v:g}", 11, SOFT, "middle"))
    for v in yticks:
        out.append(text(left - 6, sy(v) + 4, f"{v:g}", 11, SOFT, "end"))
    return out


def s121() -> None:
    body = [title("Un paso de entrenamiento (primer paso del ejemplo)")]
    steps = [("1. Forward", "ŷ = w·x = [0, 0]", BLUE), ("2. Pérdida", "MSE = 22.5", ORANGE),
             ("3. Backward", "dL/dw = −15", RED), ("4. Step", "w = 0 → 1.5", GREEN)]
    for i, (a, b, c) in enumerate(steps):
        x = 20 + i * 175
        body += [rect(x, 60, 150, 70, "#ffffff", c), text(x + 75, 88, a, 13, c, "middle", True),
                 text(x + 75, 112, b, 12, INK, "middle")]
        if i < 3:
            body += link(x + 152, 95, x + 173, 95)
    body += [line(620, 130, 620, 165, SOFT), line(620, 165, 95, 165, SOFT)]
    body += link(95, 165, 95, 132)
    body.append(note(188, "Se borran los gradientes y se repite con el siguiente lote"))
    save(img("121", "ciclo-paso.svg"), 205, "Ciclo de un paso de entrenamiento", body)

    def run(clear):
        w, acc, hist = 0.0, 0.0, [0.0]
        x, y = np.array([1.0, 2.0]), np.array([3.0, 6.0])
        for _ in range(8):
            g = 2 * np.mean(x * (w * x - y))
            acc = g if clear else acc + g
            w -= 0.1 * acc
            hist.append(float(w))
        return hist

    def sx(v):
        return 60 + v / 8 * 620

    def sy(v):
        return 260 - (v + 1) / 8 * 200

    body = [title("Peso w por paso: borrando o acumulando gradientes")]
    body += axes(60, 60, 620, 200, range(9), range(-1, 8), sx, sy)
    body.append(line(60, sy(3), 680, sy(3), SOFT))
    for clear, color in ((True, GREEN), (False, RED)):
        pts = [(sx(i), sy(v)) for i, v in enumerate(run(clear))]
        body.append(poly(pts, color))
        body += [dot(a, b, color) for a, b in pts]
    body += [text(80, 80, "verde: borrando", 12, GREEN), text(80, 98, "rojo: sin borrar", 12, RED),
             text(675, sy(3) - 6, "óptimo w = 3", 11, SOFT, "end"),
             note(295, "Eje horizontal: paso. Eje vertical: w.")]
    save(img("121", "acumulacion.svg"), 310, "Acumulación de gradientes", body)


def s122() -> None:
    body = [title("Grafo de L = (w·x + b − y)²")]
    for x, y, s in [(20, 55, "x = 2"), (20, 125, "w = 3"), (170, 195, "b = 1"), (470, 195, "y = 10")]:
        body += cell(x, y, 90, 36, s, SOFT)
    body += cell(170, 90, 90, 36, "w·x = 6", BLUE)
    body += cell(330, 90, 90, 36, "z = 7", BLUE)
    body += cell(470, 90, 110, 36, "z − y = −3", BLUE)
    body += cell(620, 90, 80, 36, "L = 9", ORANGE)
    for a in [(110, 73, 170, 100), (110, 143, 170, 115), (260, 108, 330, 108), (250, 195, 345, 128),
              (420, 108, 470, 108), (515, 195, 520, 128), (580, 108, 620, 108)]:
        body += link(*a)
    body += [text(65, 180, "dL/dw = −12", 13, RED, "middle", True),
             text(215, 250, "dL/db = −6", 13, RED, "middle", True),
             text(375, 80, "dL/dz = −6", 13, RED, "middle", True),
             note(280, "Azul: valores hacia adelante. Rojo: gradientes calculados hacia atrás.")]
    save(img("122", "grafo-autograd.svg"), 300, "Grafo de cómputo", body)

    order = np.random.default_rng(0).permutation(10)
    body = [title("10 ejemplos mezclados, batch_size = 4")]
    body.append(text(20, 74, "Dataset", 13))
    for i in range(10):
        body += cell(100 + i * 58, 55, 50, 32, str(i), SOFT)
    body.append(text(20, 154, "Lotes", 13))
    for i, v in enumerate(order):
        g = i // 4
        body += cell(100 + i * 58 + g * 14, 135, 50, 32, str(v), (BLUE, ORANGE, GREEN)[g])
    body += link(360, 94, 360, 128)
    body.append(note(200, "Cada color es un lote; el último queda con 2 ejemplos."))
    save(img("122", "lotes.svg"), 218, "Reparto en lotes", body)


def s123() -> None:
    body = [title("El Trainer decide cuándo se llama cada método")]
    body += [rect(20, 90, 170, 80, "#ffffff", BLUE), text(105, 125, "Trainer", 15, BLUE, "middle", True),
             text(105, 148, "bucle y dispositivos", 12, INK, "middle")]
    names = ["configure_optimizers()", "training_step(batch)", "validation_step(batch)",
             "callbacks (parar, guardar)"]
    for i, s in enumerate(names):
        y = 50 + i * 48
        color = ORANGE if i == 3 else GREEN
        body += cell(430, y, 260, 36, s, color, 13)
        body += link(192, 130, 428, y + 18)
    body.append(note(262, "Verde: LightningModule. Naranja: piezas que se enchufan al Trainer."))
    save(img("123", "trainer-hooks.svg"), 280, "Trainer y hooks", body)

    rng = np.random.default_rng(3)
    X = rng.normal(size=(60, 40))
    y = X[:, 0] + rng.normal(0, 1.0, 60)
    w, curve, best, best_i = np.zeros(40), [], np.inf, 0
    for epoch in range(200):
        w -= 0.05 * 2 / 45 * X[:45].T @ (X[:45] @ w - y[:45])
        curve.append(float(np.mean((X[45:] @ w - y[45:]) ** 2)))
        if curve[-1] < best:
            best, best_i = curve[-1], epoch
        elif epoch - best_i >= 5:
            break
    lo, hi = min(curve) - 0.1, max(curve) + 0.1
    last = len(curve) - 1

    def sx(v):
        return 70 + v / last * 600

    def sy(v):
        return 260 - (v - lo) / (hi - lo) * 200

    body = [title("Early stopping con paciencia 5")]
    ticks = [round(float(v), 1) for v in np.linspace(lo + 0.1, hi - 0.1, 4)]
    body += axes(70, 60, 600, 200, range(last + 1), ticks, sx, sy)
    body.append(poly([(sx(i), sy(v)) for i, v in enumerate(curve)], BLUE))
    body += [dot(sx(best_i), sy(curve[best_i]), GREEN, 6), dot(sx(last), sy(curve[last]), RED, 6),
             text(sx(best_i), sy(curve[best_i]) - 14, f"mejor: epoch {best_i}", 12, GREEN, "middle"),
             text(sx(last), sy(curve[last]) - 14, f"corta: epoch {last}", 12, RED, "end"),
             note(295, "Eje horizontal: epoch. Eje vertical: MSE de validación.")]
    save(img("123", "early-stopping.svg"), 310, "Curva de early stopping", body)


def s124() -> None:
    body = [title("Preparar = 2 unidades, entrenar = 3, 4 lotes")]
    unit = 28

    def bar(y, start, length, label, color):
        x = 130 + start * unit
        return [rect(x, y, length * unit - 2, 26, "#ffffff", color),
                text(x + length * unit / 2, y + 17, label, 11, INK, "middle")]

    body.append(text(20, 78, "En serie: 20", 13))
    for i in range(4):
        body += bar(60, i * 5, 2, f"P{i + 1}", ORANGE) + bar(60, i * 5 + 2, 3, f"E{i + 1}", BLUE)
    body += [text(20, 150, "Prefetch: 14", 13), text(20, 182, "(preparar)", 11, SOFT)]
    for i in range(4):
        body += bar(132, 2 + i * 3, 3, f"E{i + 1}", BLUE)
        body += bar(164, 0 if i == 0 else 2 + (i - 1) * 3, 2, f"P{i + 1}", ORANGE)
    for t in range(0, 21, 2):
        body.append(text(130 + t * unit, 214, str(t), 11, SOFT, "middle"))
    body.append(note(240, "Naranja: preparar. Azul: entrenar. Modelo idealizado."))
    save(img("124", "prefetch.svg"), 258, "Efecto de prefetch", body)

    def shuffled(k):
        rng = np.random.default_rng(0)
        buf, out = [], []
        for v in range(1000):
            if len(buf) < k:
                buf.append(v)
                continue
            i = rng.integers(k)
            out.append(buf[i])
            buf[i] = v
        rng.shuffle(buf)
        return out + buf

    body = [title("Posición de salida según el tamaño del buffer (1000 elementos)")]
    for p, (k, color) in enumerate(((10, RED), (100, ORANGE), (1000, GREEN))):
        left = 30 + p * 232
        body += [rect(left, 70, 200, 200, "none", GRID),
                 text(left + 100, 60, f"buffer = {k}", 13, color, "middle", True)]
        out = shuffled(k)
        body += [dot(left + i / 1000 * 200, 270 - out[i] / 1000 * 200, color, 1.5)
                 for i in range(0, 1000, 4)]
    body.append(note(295, "Horizontal: orden de salida. Vertical: posición original."))
    save(img("124", "shuffle-buffer.svg"), 312, "Mezcla con buffer", body)


def s125() -> None:
    body = [title("Un registro con 5 bytes de datos ocupa 21 bytes")]
    parts = [(20, 220, "longitud (8)", BLUE), (240, 110, "CRC (4)", ORANGE),
             (350, 230, "datos: hola! (5)", GREEN), (580, 120, "CRC (4)", ORANGE)]
    for x, w, s, c in parts:
        body += cell(x, 60, w, 50, s, c, 13)
    body.append(note(140, "El archivo es una secuencia de registros como este, uno detrás de otro."))
    save(img("125", "registro.svg"), 160, "Estructura de un registro", body)

    body = [title("Reparto en shards y lectura intercalada")]
    body += cell(20, 115, 130, 40, "dataset", SOFT)
    for i, c in enumerate((BLUE, ORANGE, GREEN)):
        y = 55 + i * 60
        body += cell(260, y, 190, 40, f"shard {i}: ej. {i}, {i + 3}, {i + 6}", c)
        body += link(152, 135, 258, y + 20) + link(452, y + 20, 538, 135)
    body += cell(540, 115, 160, 40, "0 1 2 3 4 5 6 7 8", SOFT)
    body.append(note(245, "Ejemplo ideal: un elemento por turno. En paralelo el orden puede variar."))
    save(img("125", "shards.svg"), 262, "Shards intercalados", body)


def s126() -> None:
    body = [title("Dónde vive el preprocesamiento")]
    body.append(text(20, 62, "Fuera: dos piezas que hay que mantener iguales", 13, RED, bold=True))
    body += cell(20, 75, 140, 40, "dato crudo", SOFT)
    body += cell(220, 75, 220, 40, "código aparte (media, desvío)", RED)
    body += cell(500, 75, 140, 40, "red", BLUE)
    body += link(162, 95, 218, 95) + link(442, 95, 498, 95)
    body.append(text(20, 152, "Dentro: un solo archivo", 13, GREEN, bold=True))
    body.append(rect(200, 165, 460, 70, "none", GREEN))
    body += cell(20, 180, 140, 40, "dato crudo", SOFT)
    body += cell(220, 180, 220, 40, "capa Normalization", GREEN)
    body += cell(500, 180, 140, 40, "red", BLUE)
    body += link(162, 200, 218, 200) + link(442, 200, 498, 200)
    body.append(note(262, "El recuadro verde es lo que se guarda como modelo."))
    save(img("126", "dentro-fuera.svg"), 280, "Preprocesamiento dentro del modelo", body)

    cats = [f"usuario_{i}" for i in range(1000)]
    body = [title("1000 categorías con CRC32: cuántas sobran")]
    for i, bins in enumerate((256, 1024, 8192)):
        extra = 1000 - len({zlib.crc32(c.encode()) % bins for c in cats})
        x = 120 + i * 190
        h = extra / 1000 * 180
        body += [rect(x, 240 - h, 100, h, ORANGE), text(x + 50, 232 - h, str(extra), 13, INK, "middle"),
                 text(x + 50, 260, f"{bins} casilleros", 12, INK, "middle")]
    body += [line(90, 240, 650, 240, SOFT), note(290, "Sobrantes = categorías − casilleros ocupados.")]
    save(img("126", "colisiones.svg"), 306, "Colisiones de hashing", body)


def s127() -> None:
    body = [title("CIFAR-10: split=['train[:90%]', 'train[90%:]', 'test']")]
    body += cell(20, 70, 500, 50, "train[:90%]: 45.000", BLUE, 14)
    body += cell(520, 70, 70, 50, "5.000", ORANGE, 13)
    body += cell(610, 70, 90, 50, "10.000", RED, 13)
    body += [text(555, 140, "train[90%:]", 12, ORANGE, "middle"), text(655, 140, "test", 12, RED, "middle"),
             text(270, 140, "ajustar pesos", 12, BLUE, "middle"),
             note(172, "Validación elige hiperparámetros; test se reserva para el final.")]
    save(img("127", "splits.svg"), 190, "Splits por porcentaje", body)

    labels = np.repeat(np.arange(10), 100)
    mixed = np.random.default_rng(0).permutation(labels)
    body = [title("Clases en validación (200 ejemplos, datos sintéticos)")]
    for p, (name, data, color) in enumerate((("corte sin mezclar", labels, RED),
                                             ("mezclando antes", mixed, GREEN))):
        left = 40 + p * 350
        counts = np.bincount(data[800:], minlength=10)
        body.append(text(left + 150, 58, name, 13, color, "middle", True))
        for i, c in enumerate(counts):
            h = c / 100 * 170
            body += [rect(left + i * 30, 250 - h, 22, h, color),
                     text(left + i * 30 + 11, 266, str(i), 11, SOFT, "middle"),
                     text(left + i * 30 + 11, 244 - h, str(c), 11, INK, "middle")]
        body.append(line(left, 250, left + 300, 250, SOFT))
    body.append(note(292, "Horizontal: clase. Altura: cantidad de ejemplos."))
    save(img("127", "orden-clases.svg"), 308, "Efecto del orden", body)


if __name__ == "__main__":
    for f in (s121, s122, s123, s124, s125, s126, s127):
        f()
