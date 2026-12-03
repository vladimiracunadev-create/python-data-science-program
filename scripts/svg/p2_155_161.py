"""Genera los SVG de las clases 155-161 (parte 2) a partir de cálculos reales.

Uso:  python scripts/svg/p2_155_161.py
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


def out(number: int, name: str, height: int, title: str, body: list[str]) -> None:
    path = next(ROOT.glob(f"{number}-*")) / "img" / name
    save(path, height, title, [text(W / 2, 26, title, 16, anchor="middle", bold=True), *body])


def note(y, s):
    return text(W / 2, y, s, 12, SOFT, "middle")


def bars(items, top, scale_max, fmt, label_min=0.0):
    body = []
    for i, (label, value, color) in enumerate(items):
        y = top + i * 38
        width = value / scale_max * 380
        body += [text(210, y + 17, label, 13, anchor="end"),
                 rect(220, y, width, 24, color),
                 text(228 + max(width, label_min), y + 17, fmt.format(value), 12)]
    return body


def flow(blocks, y, w=140, gap=40, fill="#ddf4ff"):
    left = (W - len(blocks) * w - (len(blocks) - 1) * gap) / 2
    body = []
    for i, (name, sub) in enumerate(blocks):
        x = left + i * (w + gap)
        body += box(x, y, w, 56, name, sub, fill)
        if i:
            body += arrow(x - gap + 2, y + 28, x - 2, y + 28)
    return body


def curves(series, xs, ymax, ylabel_values, top=60, bottom=250):
    """Curvas sobre ejes comunes. series = [(valores, color, nombre)]."""
    def sx(v):
        return 70 + (v - xs[0]) / (xs[-1] - xs[0]) * 600

    def sy(v):
        return bottom - v / ymax * (bottom - top)

    body = [line(70, bottom, 670, bottom, SOFT), line(70, top, 70, bottom, SOFT)]
    for v in ylabel_values:
        body += [line(70, sy(v), 670, sy(v), GRID), text(62, sy(v) + 4, f"{v:g}", 11, SOFT, "end")]
    for i, (values, color, name) in enumerate(series):
        body.append(poly([(sx(a), sy(b)) for a, b in zip(xs, values)], color))
        body += [rect(90 + i * 200, 38, 12, 12, color), text(108 + i * 200, 49, name, 12)]
    return body, sx, sy


def svg_155() -> None:
    ns = [50, 100, 500, 1000, 14042]
    margins = [196 * np.sqrt(0.8 * 0.2 / n) for n in ns]
    out(155, "margen-eval.svg", 270, "Margen del 95 % con accuracy 0.80",
        bars([(f"{n} preguntas", m, BLUE) for n, m in zip(ns, margins)], 50, 12, "±{:.1f} puntos")
        + [note(255, "Aproximación normal, preguntas independientes.")])

    rng = np.random.default_rng(0)
    quality = rng.normal(0, 1, 2000)
    noise = rng.normal(0, 1, (2, 2000))
    first = quality + 0.6 + noise[0] > 0
    second = quality - 0.6 + noise[1] > 0
    agree = first == second
    items = [("A mostrada primero", first.mean(), ORANGE),
             ("A mostrada segunda", second.mean(), ORANGE),
             ("Dos órdenes: gana A", (agree & first).mean(), GREEN),
             ("Dos órdenes: gana B", (agree & ~first).mean(), GREEN),
             ("Dos órdenes: empate", (~agree).mean(), SOFT)]
    out(155, "sesgo-posicion.svg", 270, "Juez simulado con sesgo de posición",
        bars([(a, 100 * b, c) for a, b, c in items], 50, 100, "{:.1f} %")
        + [note(255, "Simulación con 2000 pares; no es la medición de un modelo real.")])


def svg_156() -> None:
    body = []
    for x, values, name, color in ((90, ("x1", "x2", "x3"), "Entrada", "#ddf4ff"),
                                   (330, ("z",), "Código", "#fff8e6"),
                                   (570, ("x1'", "x2'", "x3'"), "Salida", "#e6f4ea")):
        body.append(text(x + 30, 55, name, 13, anchor="middle", bold=True))
        for i, v in enumerate(values):
            y = 70 + i * 55 + (55 if len(values) == 1 else 0)
            body += [rect(x, y, 60, 40, color, SOFT), text(x + 30, y + 25, v, 13, anchor="middle")]
    for i in range(3):
        body += arrow(152, 90 + i * 55, 328, 145) + arrow(392, 145, 568, 90 + i * 55)
    body += [text(240, 235, "encoder", 12, SOFT, "middle"), text(480, 235, "decoder", 12, SOFT, "middle"),
             note(260, "La salida se compara con la entrada.")]
    out(156, "estructura-ae.svg", 275, "Autoencoder 3 → 1 → 3", body)

    rng = np.random.default_rng(42)
    t = rng.uniform(-1, 1, 500)
    X = np.c_[t, 2 * t, -t] + rng.normal(0, 0.1, (500, 3))
    X -= X.mean(axis=0)
    v = np.linalg.svd(X, full_matrices=False)[2][:1]

    def err(M):
        return np.mean((M @ v.T @ v - M) ** 2, axis=1)

    normal = err(X[:5])
    odd = err(np.array([[1.0, -2.0, 1.0], [0.8, 0.0, 0.8]]))
    threshold = np.quantile(err(X), 0.99)
    items = [(f"normal {i + 1}", e, GREEN) for i, e in enumerate(normal)]
    items += [(f"raro {i + 1}", e, RED) for i, e in enumerate(odd)]
    x = 220 + threshold / 1.2 * 380
    body = bars(items, 50, 1.2, "{:.3f}", x - 220)
    body += [line(x, 44, x, 316, INK, 1.5), note(340, f"Línea vertical: umbral {threshold:.3f} (percentil 99).")]
    out(156, "anomalias.svg", 355, "Error de reconstrucción (óptimo lineal)", body)


def svg_157() -> None:
    body = [text(190, 55, "Autoencoder: puntos", 13, anchor="middle", bold=True),
            text(530, 55, "VAE: nubes que se solapan", 13, anchor="middle", bold=True),
            rect(50, 70, 280, 180, "none", GRID), rect(390, 70, 280, 180, "none", GRID)]
    for x, y in ((90, 100), (120, 125), (280, 110), (260, 215), (95, 220)):
        body.append(dot(x, y, BLUE, 5))
    body += [dot(190, 165, RED, 5), text(190, 188, "hueco: ¿qué decodifica?", 11, RED, "middle")]
    for x, y, c in ((490, 135, BLUE), (545, 130, GREEN), (570, 175, ORANGE), (500, 185, RED), (535, 160, SOFT)):
        body.append(f'<circle cx="{x}" cy="{y}" r="42" fill="none" stroke="{c}" stroke-width="2"/>')
        body.append(dot(x, y, c, 3))
    body.append(note(272, "Esquema conceptual en un latente de dos dimensiones."))
    out(157, "latente.svg", 285, "Dos formas de ordenar el latente", body)

    body = box(40, 60, 140, 56, "Encoder", "μ y log σ²", "#ddf4ff")
    body += box(290, 60, 140, 56, "z", "μ + σ·ε", "#fff8e6")
    body += box(540, 60, 140, 56, "Decoder", "reconstrucción", "#e6f4ea")
    body += box(290, 165, 140, 56, "ε ~ N(0, I)", "azar externo")
    body += arrow(182, 88, 288, 88) + arrow(432, 88, 538, 88) + arrow(360, 163, 360, 118)
    body.append(note(248, "El gradiente vuelve del decoder al encoder a través de μ y σ."))
    out(157, "reparametrizacion.svg", 262, "Reparametrización", body)

    var_x = np.mean(np.random.default_rng(0).normal(0, 2, 5000) ** 2)
    betas = np.linspace(0.25, 8, 150)
    signal = np.maximum(0, 1 - betas / var_x)
    rec = var_x * (1 - signal)
    kl = -0.5 * np.log(1 - signal) + 0.0
    body, sx, _ = curves([(rec, BLUE, "reconstrucción"), (kl, ORANGE, "KL")], betas, 5, [0, 1, 2, 3, 4, 5])
    body += [text(sx(b), 268, f"{b:g}", 11, SOFT, "middle") for b in (0.5, 1, 2, 4, 6, 8)]
    body.append(note(288, "Eje horizontal: β. Óptimo analítico del modelo lineal de una dimensión."))
    out(157, "beta.svg", 300, "Qué cambia al subir β", body)


def svg_158() -> None:
    body = box(30, 60, 130, 56, "Ruido z", "al azar")
    body += box(215, 60, 130, 56, "Generador", "produce falsos", "#ddf4ff")
    body += box(430, 60, 130, 56, "Discriminador", "¿real o falso?", "#fff8e6")
    body += box(215, 160, 130, 56, "Datos reales", "dataset", "#e6f4ea")
    body += arrow(162, 88, 213, 88) + arrow(347, 88, 428, 88) + arrow(347, 188, 450, 118)
    body += arrow(562, 88, 620, 88) + [text(660, 93, "D(x)", 14, anchor="middle")]
    body.append(note(248, "El gradiente de D enseña a G; en cada paso se actualiza una sola red."))
    out(158, "juego-gan.svg", 262, "El juego adversarial", body)

    p = np.linspace(0.001, 0.999, 200)
    body, sx, _ = curves([(p, RED, "original (saturante)"), (1 - p, GREEN, "no saturante")], p, 1,
                         [0, 0.25, 0.5, 0.75, 1])
    body += [text(sx(v), 268, f"{v:g}", 11, SOFT, "middle") for v in (0.001, 0.25, 0.5, 0.75, 0.999)]
    body.append(note(288, "Horizontal: D(G(z)). Vertical: magnitud del gradiente respecto del logit."))
    out(158, "gradiente-g.svg", 300, "Cuánta señal recibe el generador", body)


def svg_159() -> None:
    alpha = np.cumprod(1 - np.linspace(1e-4, 0.02, 1000))
    t = np.arange(1, 1001)
    body, sx, _ = curves([(np.sqrt(alpha), BLUE, "peso de la señal"),
                          (np.sqrt(1 - alpha), ORANGE, "peso del ruido")], t, 1, [0, 0.25, 0.5, 0.75, 1])
    body += [text(sx(v), 268, str(v), 11, SOFT, "middle") for v in (1, 250, 500, 750, 1000)]
    body.append(note(288, "Paso t. Schedule lineal de β entre 0.0001 y 0.02."))
    out(159, "schedule.svg", 300, "La señal se apaga de a poco", body)

    body = [text(20, 62, "Entrenar", 13, bold=True)]
    body += flow([("x0 + ε", "t al azar"), ("x_t", "dato ruidoso"), ("Red", "estima ε"),
                  ("MSE", "ε real vs estimado")], 72)
    body.append(text(20, 160, "Generar", 13, bold=True))
    body += flow([("Ruido", "t = T"), ("Red", "estima ε"), ("Sampler", "da un paso"),
                  ("Muestra", "al llegar a t = 0")], 170, fill="#e6f4ea")
    body += [line(450, 226, 450, 248, SOFT, 1.5), line(450, 248, 270, 248, SOFT, 1.5)]
    body += arrow(270, 248, 270, 228)
    body.append(note(272, "El ciclo de generación se repite en cada paso."))
    out(159, "entrenar-generar.svg", 285, "Dos modos de usar la misma red", body)


def svg_160() -> None:
    body = box(40, 55, 150, 56, "Prompt", "texto", "#fff8e6")
    body += box(285, 55, 170, 56, "Dos text encoders", "768 + 1280", "#fff8e6")
    body += arrow(192, 83, 283, 83) + arrow(370, 113, 370, 158)
    body += box(40, 160, 150, 56, "Ruido latente", "128×128×4", "#ddf4ff")
    body += box(285, 160, 170, 56, "U-Net", "varios pasos", "#ddf4ff")
    body += box(540, 160, 140, 56, "Decoder VAE", "1024×1024×3", "#e6f4ea")
    body += arrow(192, 188, 283, 188) + arrow(457, 188, 538, 188)
    body.append(note(248, "Tamaños para una generación de 1024×1024."))
    out(160, "pipeline-sdxl.svg", 262, "Pipeline base de SDXL", body)

    uncond, cond = np.array([0.20, -0.10]), np.array([0.50, 0.10])

    def pos(v):
        return 110 + v[0] * 105, 230 - v[1] * 55

    body = [line(60, 230, 680, 230), line(110, 45, 110, 265)]
    scales = [(0, SOFT), (1, BLUE), (7.5, GREEN), (15, RED)]
    body.append(poly([pos(uncond), pos(uncond + 15 * (cond - uncond))], GRID, 1.5))
    for s, color in scales:
        x, y = pos(uncond + s * (cond - uncond))
        body.append(dot(x, y, color, 5))
        body.append(text(x, y + 22 if s < 1 else y - 12, f"escala {s:g}", 12, color, "middle"))
    body.append(note(285, "Cada punto es uncond + escala·(cond − uncond), en dos dimensiones."))
    out(160, "cfg.svg", 298, "CFG extrapola en la dirección del prompt", body)

    body = box(60, 60, 170, 56, "x_t + prompt", "entrada")
    body += box(300, 60, 170, 56, "U-Net base", "congelada", "#ddf4ff")
    body += box(540, 60, 130, 56, "Predicción", "de ruido", "#e6f4ea")
    body += box(60, 170, 170, 56, "Imagen de control", "bordes, pose...", "#fff8e6")
    body += box(300, 170, 170, 56, "Copia entrenable", "ControlNet", "#fff8e6")
    body += arrow(232, 88, 298, 88) + arrow(472, 88, 538, 88) + arrow(232, 198, 298, 198)
    body += arrow(385, 168, 385, 118) + arrow(200, 118, 320, 168)
    body += [text(395, 148, "zero conv × escala", 12, SOFT),
             note(255, "Las conexiones nuevas empiezan en cero.")]
    out(160, "controlnet.svg", 268, "Cómo se enchufa ControlNet", body)


def svg_161() -> None:
    body = box(100, 90, 170, 56, "Agente", "aplica su política", "#ddf4ff")
    body += box(450, 90, 170, 56, "Entorno", "cambia de estado", "#e6f4ea")
    body += [line(185, 90, 185, 55, SOFT, 1.5), line(185, 55, 535, 55, SOFT, 1.5)]
    body += arrow(535, 55, 535, 88)
    body += [line(535, 146, 535, 185, SOFT, 1.5), line(535, 185, 185, 185, SOFT, 1.5)]
    body += arrow(185, 185, 185, 148)
    body += [text(360, 48, "acción", 13, anchor="middle"),
             text(360, 204, "observación y recompensa", 13, anchor="middle"),
             note(232, "El ciclo se repite hasta que el episodio termina o se trunca.")]
    out(161, "ciclo-rl.svg", 245, "El ciclo de interacción", body)

    body = []
    for i, gamma in enumerate((0.9, 0.5)):
        left = 70 + i * 330
        body.append(text(left + 130, 52, f"γ = {gamma}", 13, anchor="middle", bold=True))
        body.append(line(left, 220, left + 260, 220, SOFT))
        for t in range(3):
            g = gamma ** (2 - t) * 10
            h = g * 14
            x = left + 15 + t * 85
            body += [rect(x, 220 - h, 55, h, BLUE if i == 0 else ORANGE),
                     text(x + 27, 212 - h, f"{g:g}", 12, anchor="middle"),
                     text(x + 27, 238, f"G_{t}", 12, SOFT, "middle")]
    body.append(note(262, "Recompensas [0, 0, 10]: el premio está en el último paso."))
    out(161, "descuento.svg", 275, "Retorno con descuento", body)

    # medias de los 100 episodios que imprime el código de la clase
    def step(s, a):
        x, v, th, w = s
        force = 10.0 if a else -10.0
        c, sn = np.cos(th), np.sin(th)
        tmp = (force + 0.05 * w ** 2 * sn) / 1.1
        acc_th = (9.8 * sn - c * tmp) / (0.5 * (4 / 3 - 0.1 * c ** 2 / 1.1))
        acc_x = tmp - 0.05 * acc_th * c / 1.1
        return s + 0.02 * np.array([v, acc_x, w, acc_th])

    def duration(policy, seed):
        s = np.random.default_rng(seed).uniform(-0.05, 0.05, 4)
        rng = np.random.default_rng(seed + 1000)
        for t in range(1, 501):
            s = step(s, policy(s, rng))
            if abs(s[0]) > 2.4 or abs(s[2]) > np.radians(12):
                break
        return t

    policies = [("Azar", lambda s, r: int(r.integers(2)), SOFT),
                ("Siempre derecha", lambda s, r: 1, RED),
                ("Según el ángulo", lambda s, r: int(s[2] > 0), ORANGE),
                ("Ángulo + velocidad", lambda s, r: int(s[2] + s[3] > 0), GREEN)]
    items = [(n, float(np.mean([duration(p, i) for i in range(100)])), c) for n, p, c in policies]
    out(161, "politicas.svg", 230, "Pasos promedio en 100 episodios",
        bars(items, 50, 520, "{:.1f}") + [note(215, "Réplica en NumPy de CartPole; máximo 500 pasos.")])


if __name__ == "__main__":
    for build in (svg_155, svg_156, svg_157, svg_158, svg_159, svg_160, svg_161):
        build()
    print("SVG de las clases 155-161 generados")
