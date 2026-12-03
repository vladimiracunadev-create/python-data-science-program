"""Genera los SVG de las clases 162-168 (parte 2) a partir de cálculos reales.

Los datos repiten los cálculos de los bloques de código de cada clase.

Uso:  python scripts/svg/p2_162_168.py
"""

from __future__ import annotations

import contextlib
import io
import re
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


def folder(number: str) -> Path:
    return next(ROOT.glob(f"{number}-*"))


def img(number: str, name: str) -> Path:
    return folder(number) / "img" / name


def lesson(number: str) -> dict:
    """Ejecuta los bloques python de la clase para graficar sus mismos resultados."""
    readme = (folder(number) / "README.md").read_text(encoding="utf-8")
    space: dict = {"__name__": "__lesson__"}
    with contextlib.redirect_stdout(io.StringIO()):
        for code in re.findall(r"^```python\n(.*?)^```", readme, re.M | re.S):
            exec(compile(code, number, "exec", dont_inherit=True), space)  # nosec B102 - codigo propio de la clase
    return space


def title(s):
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def note(y, s):
    return text(W / 2, y, s, 12, SOFT, "middle")


def axes(left, bottom, width, height):
    return [line(left, bottom, left + width, bottom, SOFT),
            line(left, bottom - height, left, bottom, SOFT)]


def svg_162():
    after = 1 / (1 + np.exp(-0.1))
    body = [title("Un paso de policy gradient (salió la acción 1 con G = 1)")]
    for left, label, probs in ((120, "Antes", (0.5, 0.5)), (440, "Después (η = 0.1)", (1 - after, after))):
        body += axes(left - 20, 230, 200, 160)
        body.append(text(left + 80, 60, label, 13, anchor="middle", bold=True))
        for i, p in enumerate(probs):
            x, h = left + i * 90, p * 260
            body += [rect(x, 230 - h, 60, h, BLUE if i else GRID),
                     text(x + 30, 222 - h, f"{p:.3f}", 12, anchor="middle"),
                     text(x + 30, 248, f"acción {i}", 12, anchor="middle")]
    body += arrow(325, 160, 400, 160)
    body.append(note(278, "La probabilidad de la acción reforzada sube; la otra baja lo mismo."))
    save(img("162", "paso-policy.svg"), 292, "Paso de policy gradient", body)

    space = lesson("162")
    train = space.get("entrenar")
    body = [title("Duración del episodio (media de 5 semillas)")]
    left, bottom, width, height = 60, 250, 620, 190
    body += axes(left, bottom, width, height)
    for value in (50, 100, 150, 200):
        y = bottom - value / 200 * height
        body += [line(left, y, left + width, y, GRID, 0.8),
                 text(left - 8, y + 4, str(value), 11, SOFT, "end")]
    for use, color in ((False, ORANGE), (True, GREEN)):
        mean = np.mean([train(use, k) for k in range(5)], axis=0)
        smooth = np.convolve(mean, np.ones(15) / 15, mode="valid")
        body.append(poly([(left + (i + 14) / 299 * width, bottom - v / 200 * height)
                          for i, v in enumerate(smooth)], color))
    for x, ep in ((left, 0), (left + width / 2, 150), (left + width, 300)):
        body.append(text(x, bottom + 16, str(ep), 11, SOFT, "middle"))
    body += [text(90, 52, "naranja: sin baseline", 12, ORANGE),
             text(260, 52, "verde: con baseline", 12, GREEN),
             note(290, "Eje x: episodio. Eje y: pasos en pie (tope 200). Media móvil de 15.")]
    save(img("162", "curvas-reinforce.svg"), 304, "Curvas de REINFORCE", body)


def svg_163():
    body = [title("MDP de tres estados (γ = 0.9)")]
    body += box(70, 110, 130, 60, "A", "V* = 8.18", "#ddf4ff")
    body += box(330, 110, 130, 60, "B", "V* = 10", "#ddf4ff")
    body += box(580, 110, 100, 60, "fin", "V = 0")
    body += arrow(202, 140, 328, 140) + arrow(462, 140, 578, 140)
    body += [text(265, 130, "seguir, p = 0.5", 12, anchor="middle"),
             text(265, 160, "premio 0", 12, SOFT, "middle"),
             text(520, 130, "cobrar", 12, anchor="middle"),
             text(520, 160, "premio 10", 12, SOFT, "middle")]
    # lazo: seguir y quedarse en A
    body += [line(100, 110, 100, 75, SOFT, 1.5), line(100, 75, 160, 75, SOFT, 1.5)]
    body += arrow(160, 75, 160, 108)
    body.append(text(130, 65, "seguir, p = 0.5", 12, anchor="middle"))
    body += [line(135, 170, 135, 220, SOFT, 1.5), line(135, 220, 630, 220, SOFT, 1.5)]
    body += arrow(630, 220, 630, 172)
    body.append(text(380, 212, "salir: premio 5", 12, anchor="middle"))
    body.append(note(255, "Seguir vale 8.18 y salir vale 5: la policy óptima en A es seguir."))
    save(img("163", "mdp.svg"), 270, "MDP de ejemplo", body)

    space = lesson("163")
    values, policy, board = space.get("V_lago"), space.get("pi_lago"), space.get("MAPA")
    body = [title("FrozenLake 4×4 resbaladizo: V* y acción óptima (γ = 0.99)")]
    steps = [(-18, 0), (0, 14), (18, 0), (0, -14)]
    for s in range(16):
        r, c = divmod(s, 4)
        x, y = 200 + c * 80, 50 + r * 70
        fill = {"H": "#fde2e1", "G": "#e6f4ea"}.get(board[s], "#f6f8fa")
        body.append(rect(x, y, 80, 70, fill, SOFT))
        body.append(text(x + 8, y + 16, board[s], 12, SOFT, bold=True))
        if board[s] in "HG":
            body.append(text(x + 40, y + 42, "agujero" if board[s] == "H" else "meta", 13, anchor="middle"))
            continue
        body.append(text(x + 40, y + 28, f"{values[s]:.2f}", 13, anchor="middle"))
        dx, dy = steps[policy[s]]
        cx, cy = x + 40, y + 52
        body += arrow(cx - dx, cy - dy * 0.8, cx + dx, cy + dy * 0.8)
    body.append(note(352, "La flecha es la dirección pedida; el hielo puede desviar a los lados."))
    save(img("163", "lago.svg"), 366, "Valores del lago", body)


def svg_164():
    body = [title("Una actualización TD (γ = 0.9, α = 0.1)")]
    body += box(40, 70, 190, 60, "Objetivo", "1 + 0.9 · 2 = 2.8", "#ddf4ff")
    body += box(265, 70, 190, 60, "Error TD", "2.8 − 0.5 = 2.3", "#fff1e5")
    body += box(490, 70, 190, 60, "Nuevo Q", "0.5 + 0.1 · 2.3 = 0.73", "#e6f4ea")
    body += arrow(232, 100, 263, 100) + arrow(457, 100, 488, 100)
    left, width = 60, 600
    body.append(line(left, 200, left + width, 200, SOFT, 1.5))
    for value, color, label in ((0.5, SOFT, "antes 0.5"), (0.73, GREEN, "nuevo 0.73"), (2.8, BLUE, "objetivo 2.8")):
        x = left + value / 3 * width
        body += [dot(x, 200, color, 6),
                 text(x, 180 if value != 0.73 else 228, label, 12, color, "middle", True)]
    body.append(note(260, "El valor se mueve solo una fracción α del camino hacia el objetivo."))
    save(img("164", "td-update.svg"), 275, "Actualización TD", body)

    body = [title("Piezas de DQN")]
    body += box(40, 60, 150, 56, "Entorno", "s, a, r, s'")
    body += box(285, 60, 150, 56, "Replay buffer", "transiciones", "#fff1e5")
    body += box(530, 60, 150, 56, "Lote al azar", "para entrenar")
    body += box(530, 180, 150, 56, "Red principal", "Q(s,a)", "#ddf4ff")
    body += box(285, 180, 150, 56, "Red objetivo", "copia congelada", "#e6f4ea")
    body += arrow(192, 88, 283, 88) + arrow(437, 88, 528, 88) + arrow(605, 118, 605, 178)
    body += arrow(528, 208, 437, 208)
    body.append(text(482, 198, "copia cada N", 12, anchor="middle"))
    body += [line(605, 236, 605, 262, SOFT, 1.5), line(605, 262, 115, 262, SOFT, 1.5)]
    body += arrow(115, 262, 115, 118)
    body.append(text(300, 280, "ε-greedy elige la acción con la red principal", 12, anchor="middle"))
    body.append(note(305, "La red objetivo calcula r + γ max Q(s', a') para cada transición del lote."))
    save(img("164", "dqn-flujo.svg"), 320, "Flujo de DQN", body)


def svg_165():
    body = [title("Actor-critic")]
    body += box(40, 120, 150, 56, "Entorno", "estado y premio")
    body += box(300, 60, 150, 56, "Actor", "π(a | s)", "#ddf4ff")
    body += box(300, 190, 150, 56, "Critic", "V(s)", "#e6f4ea")
    body += box(530, 190, 150, 56, "Advantage", "resultado − V", "#fff1e5")
    body += arrow(192, 135, 298, 90) + arrow(192, 162, 298, 215) + arrow(452, 218, 528, 218)
    body += arrow(580, 188, 452, 100)
    body += [line(375, 60, 375, 44, SOFT, 1.5), line(375, 44, 115, 44, SOFT, 1.5)]
    body += arrow(115, 44, 115, 118)
    body += [text(220, 62, "acción", 12, anchor="middle"),
             text(540, 125, "ajusta al actor", 12),
             note(280, "El critic aprende a predecir el valor; el actor usa el advantage como señal.")]
    save(img("165", "actor-critic.svg"), 295, "Actor y critic", body)

    ratios = np.linspace(0.4, 1.6, 121)
    body = [title("Objetivo recortado de PPO (ε = 0.2)")]
    for left, adv, color in ((60, 1.0, GREEN), (400, -1.0, RED)):
        def sx(r):
            return left + (r - 0.4) / 1.2 * 260

        def sy(v):
            return 150 - v * 55
        body += axes(left, 245, 260, 190)
        body.append(line(left, sy(0), left + 260, sy(0), GRID))
        for r in (0.8, 1.0, 1.2):
            body += [line(sx(r), 55, sx(r), 245, GRID, 0.8),
                     text(sx(r), 262, f"{r:.1f}", 11, SOFT, "middle")]
        plain = ratios * adv
        clipped = np.minimum(plain, np.clip(ratios, 0.8, 1.2) * adv)
        body.append(poly([(sx(r), sy(v)) for r, v in zip(ratios, plain)], SOFT, 1.0))
        body.append(poly([(sx(r), sy(v)) for r, v in zip(ratios, clipped)], color, 3.0))
        body.append(text(left + 130, 48, f"A = {adv:+.0f}", 13, color, "middle", True))
    body.append(note(288, "Eje x: ratio. Línea gris: sin recorte. Línea gruesa: min de PPO."))
    save(img("165", "ppo-clip.svg"), 302, "Recorte de PPO", body)


def svg_166():
    body = [title("Un servidor, varias versiones del modelo")]
    body += box(30, 110, 140, 56, "Cliente", "app o script")
    body += box(280, 110, 160, 56, "TF Serving", "REST 8501, gRPC 8500", "#ddf4ff")
    body += box(540, 60, 150, 56, "servable/1/", "versión anterior")
    body += box(540, 170, 150, 56, "servable/2/", "se sirve por defecto", "#e6f4ea")
    body += arrow(172, 126, 278, 126) + arrow(278, 150, 172, 150)
    body += arrow(442, 126, 538, 90) + arrow(442, 150, 538, 198)
    body += [text(225, 116, "pedido", 12, anchor="middle"),
             text(225, 170, "respuesta", 12, anchor="middle"),
             note(255, "El cliente usa el mismo contrato aunque cambie la versión.")]
    save(img("166", "serving.svg"), 270, "Serving de modelos", body)

    sizes = (1, 8, 32, 128)
    times = [8 + 0.5 * n for n in sizes]
    body = [title("Batching en un modelo de costo ilustrativo")]
    for left, label, values, color, fmt in (
        (60, "ejemplos por segundo", [1000 * n / t for n, t in zip(sizes, times)], GREEN, "{:.0f}"),
        (410, "ms por lote", times, ORANGE, "{:.1f}"),
    ):
        body += axes(left, 230, 260, 160)
        body.append(text(left + 130, 55, label, 13, anchor="middle", bold=True))
        for i, (n, v) in enumerate(zip(sizes, values)):
            x, h = left + 15 + i * 62, v / max(values) * 140
            body += [rect(x, 230 - h, 40, h, color),
                     text(x + 20, 222 - h, fmt.format(v), 11, anchor="middle"),
                     text(x + 20, 247, str(n), 11, SOFT, "middle")]
    body.append(note(275, "Eje x: tamaño de lote. Costo supuesto: 8 ms + 0.5 ms por ejemplo."))
    save(img("166", "batching.svg"), 290, "Batching", body)


def svg_167():
    body = [title("ONNX como formato intermedio")]
    for i, name in enumerate(("PyTorch", "TensorFlow", "scikit-learn")):
        body += box(30, 50 + i * 75, 150, 52, name, "exportador")
        body += arrow(182, 76 + i * 75, 283, 151)
    body += box(285, 125, 150, 52, "modelo.onnx", "grafo y pesos", "#fff1e5")
    for i, name in enumerate(("CPU", "CUDA", "otros")):
        body += box(540, 50 + i * 75, 150, 52, name, "execution provider", "#e6f4ea")
        body += arrow(437, 151, 538, 76 + i * 75)
    body.append(note(280, "ONNX Runtime carga el archivo y reparte las operaciones entre providers."))
    save(img("167", "onnx-puente.svg"), 295, "ONNX como puente", body)

    rng = np.random.default_rng(0)
    weights = rng.normal(0, 0.5, (256, 128)).astype(np.float32)
    data = rng.normal(0, 1, (500, 256)).astype(np.float32)
    outlier = weights.copy()
    outlier[0, 0] = 200.0

    def relative(w, bits):
        scale = np.abs(w).max() / (2 ** (bits - 1) - 1)
        approx = np.round(w / scale) * scale
        return float(np.abs(data @ w - data @ approx).mean() / np.abs(data @ w).mean() * 100)

    body = [title("Error relativo de salida al cuantizar los pesos")]
    for left, label, w, color in ((60, "pesos normales", weights, BLUE),
                                  (410, "con un peso atípico de 200", outlier, RED)):
        body += axes(left, 230, 260, 160)
        body.append(text(left + 130, 55, label, 13, anchor="middle", bold=True))
        values = []
        for bits in (4, 6, 8):
            scale = np.abs(w).max() / (2 ** (bits - 1) - 1)
            approx = np.round(w / scale) * scale
            diff = np.abs(data @ w - data @ approx)[:, 1:]
            values.append(float(diff.mean() / np.abs(data @ w)[:, 1:].mean() * 100))
        for i, (bits, v) in enumerate(zip((4, 6, 8), values)):
            x, h = left + 25 + i * 80, v / 100 * 140
            h = min(h, 140)
            body += [rect(x, 230 - h, 48, h, color),
                     text(x + 24, 222 - h, f"{v:.1f} %", 11, anchor="middle"),
                     text(x + 24, 247, f"{bits} bits", 11, SOFT, "middle")]
    body.append(note(275, "Datos sintéticos; se excluye la columna de salida que contiene el atípico."))
    save(img("167", "cuantizacion.svg"), 290, "Cuantización", body)


def svg_168():
    body = [title("Del archivo al endpoint")]
    body += box(20, 120, 140, 56, "Cloud Storage", "artefactos")
    body += box(195, 120, 140, 56, "Model Registry", "versiones", "#fff1e5")
    body += box(390, 120, 130, 56, "Endpoint", "dirección fija", "#ddf4ff")
    body += box(570, 60, 130, 56, "Modelo v1", "80 % tráfico", "#e6f4ea")
    body += box(570, 180, 130, 56, "Modelo v2", "20 % tráfico", "#e6f4ea")
    body += arrow(162, 148, 193, 148) + arrow(337, 148, 388, 148)
    body += arrow(522, 138, 568, 95) + arrow(522, 160, 568, 202)
    body.append(note(265, "Las réplicas (y su costo) existen a partir del despliegue en el endpoint."))
    save(img("168", "vertex-flujo.svg"), 280, "Flujo en Vertex AI", body)

    traffic = [2] * 8 + [15] * 4 + [45] * 4 + [15] * 4 + [2] * 4
    replicas = np.clip(np.ceil(np.array(traffic) / 12), 1, 3).astype(int)
    body = [title("Tráfico y réplicas en un día (cifras inventadas)")]
    left, width = 60, 620
    for top, values, top_value, color, label in ((60, traffic, 45, BLUE, "pedidos/s"),
                                                 (190, replicas, 3, ORANGE, "réplicas")):
        body += axes(left, top + 90, width, 90)
        body.append(text(left + 6, top - 6, label, 12, color, bold=True))
        for hour, v in enumerate(values):
            h = float(v) / top_value * 75
            x = left + 3 + hour * width / 24
            body += [rect(x, top + 90 - h, width / 24 - 5, h, color),
                     text(x + 10, top + 85 - h, str(int(v)), 10, INK, "middle")]
    for hour in (0, 8, 12, 16, 20, 24):
        body.append(text(left + hour * width / 24, 296, f"{hour} h", 11, SOFT, "middle"))
    body.append(note(320, "Capacidad útil supuesta: 12 pedidos/s por réplica; mínimo 1, máximo 3."))
    save(img("168", "replicas.svg"), 335, "Réplicas por hora", body)


if __name__ == "__main__":
    for fn in (svg_162, svg_163, svg_164, svg_165, svg_166, svg_167, svg_168):
        fn()
