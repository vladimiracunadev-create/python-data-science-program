"""Genera los SVG de las clases 149-154 (parte 2) a partir de cálculos reales.

Uso:  python scripts/svg/p2_149_154.py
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
    line,
    rect,
    save,
    text,
)

ROOT = Path(__file__).resolve().parents[2] / "classes" / "parte-2-deep-learning"


def img(number: str, name: str) -> Path:
    return next(ROOT.glob(f"{number}-*")) / "img" / name


def title(s):
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def note(y, s):
    return text(W / 2, y, s, 12, SOFT, "middle")


def flow(blocks, y, w=150, gap=30):
    left = (W - len(blocks) * w - (len(blocks) - 1) * gap) / 2
    out = []
    for i, (name, sub) in enumerate(blocks):
        x = left + i * (w + gap)
        out += box(x, y, w, 56, name, sub)
        if i:
            out += arrow(x - gap + 2, y + 28, x - 2, y + 28)
    return out


def hbars(items, top, scale_max, fmt, label_x=250, length=360):
    out = []
    for i, (label, value, color) in enumerate(items):
        y = top + i * 34
        width = value / scale_max * length
        out += [text(label_x, y + 16, label, 13, anchor="end"),
                rect(label_x + 10, y, width, 22, color),
                text(label_x + 18 + width, y + 16, fmt(value), 12)]
    return out


def thousands(v):
    return f"{v:,}".replace(",", ".")


def svg_149():
    full, lora = 4096 * 4096, 2 * 16 * 4096
    body = [title("LoRA: W congelada más una corrección de rango bajo"),
            rect(60, 60, 160, 160, "#eaeef2", SOFT),
            text(140, 145, "W (congelada)", 13, anchor="middle"),
            text(140, 238, "4096 × 4096", 12, SOFT, "middle"),
            text(270, 148, "+", 24, anchor="middle"),
            rect(350, 60, 18, 160, "#dbeafe", BLUE),
            text(359, 238, "B: 4096 × 16", 12, SOFT, "middle"),
            text(405, 146, "×", 20, anchor="middle"),
            rect(440, 130, 160, 18, "#dbeafe", BLUE),
            text(520, 168, "A: 16 × 4096", 12, SOFT, "middle"),
            text(520, 115, "entrenables", 13, BLUE, "middle", True),
            note(270, f"Entrenables: {thousands(lora)} frente a {thousands(full)} ({lora / full:.2%})."),
            note(290, "Esquema: los anchos no están a escala.")]
    save(img("149", "lora-matrices.svg"), 305, "Estructura de LoRA", body)

    rng = np.random.default_rng(0)
    d = 20
    base = rng.standard_normal((d, d))
    delta = rng.standard_normal((d, 2)) @ rng.standard_normal((2, d)) / 3
    X = rng.standard_normal((500, d))
    Y = X @ (base + delta).T
    values = [("sin adapter", float(np.mean((X @ base.T - Y) ** 2)), SOFT)]
    for r in (1, 2, 4):
        A, B = rng.standard_normal((r, d)) / np.sqrt(d), np.zeros((d, r))
        for _ in range(2000):
            G = (X @ (base + B @ A).T - Y).T @ X / len(X)
            gB, gA = G @ A.T, B.T @ G
            B -= 0.02 * gB
            A -= 0.02 * gA
        values.append((f"r = {r}", float(np.mean((X @ (base + B @ A).T - Y) ** 2)), BLUE))
    body = [title("Error según el rango (tarea sintética de rango 2)")]
    body += hbars(values, 55, max(v for _, v, _ in values), lambda v: f"{v:.4f}")
    body.append(note(215, "MSE tras 2.000 pasos de gradiente sobre A y B."))
    save(img("149", "rango-error.svg"), 230, "Error por rango", body)


def svg_150():
    body = [title("RLHF clásico y DPO"), text(20, 60, "RLHF", 13, bold=True)]
    body += flow([("SFT", "imitar respuestas"), ("Reward model", "aprende puntajes"),
                  ("PPO", "muestrea y optimiza")], 70)
    body.append(text(20, 160, "DPO", 13, bold=True))
    body += flow([("SFT", "imitar respuestas"), ("Loss sobre pares", "contra la referencia")], 170)
    body.append(note(255, "DPO no entrena un reward model aparte ni muestrea durante el entrenamiento."))
    save(img("150", "rlhf-dpo.svg"), 270, "RLHF y DPO", body)

    ref = np.array([0.2, 0.5, 0.3])
    rows = [("referencia", ref)]
    for beta in (0.3, 1.0, 3.0):
        z = np.log(ref)
        for _ in range(20000):
            lp = z - np.log(np.exp(z).sum())
            m = (lp[0] - np.log(ref[0])) - (lp[1] - np.log(ref[1]))
            z = z + 0.5 * beta * (0.8 - 1 / (1 + np.exp(-beta * m))) * np.array([1.0, -1.0, 0.0])
        e = np.exp(z)
        rows.append((f"β = {beta}", e / e.sum()))
    body = [title("Política óptima según β (A gana a B en el 80 %)")]
    for i, (label, p) in enumerate(rows):
        y, x = 55 + i * 40, 140.0
        body.append(text(125, y + 18, label, 13, anchor="end"))
        for name, v, color in zip("ABC", p, ("#a7f3d0", "#fed7aa", "#dbeafe")):
            width = 540 * v
            body.append(rect(x, y, width, 26, color, SOFT))
            if width > 56:
                body.append(text(x + width / 2, y + 18, f"{name} {v:.2f}", 12, anchor="middle"))
            x += width
    body.append(note(235, "Segmentos en orden A, B, C. Los muy angostos no llevan etiqueta."))
    save(img("150", "beta.svg"), 250, "Efecto de beta", body)


def svg_151():
    lengths = [100, 350, 40, 900, 220]
    body = [title("Reserva al máximo frente a uso real")]
    for i, n in enumerate(lengths):
        y = 55 + i * 34
        body += [text(110, y + 16, f"pedido {i + 1}", 13, anchor="end"),
                 rect(120, y, 480, 22, "#fee2e2", SOFT),
                 rect(120, y, 480 * n / 2048, 22, GREEN),
                 text(610, y + 16, f"{n} / 2048", 12)]
    paged = sum(int(np.ceil(n / 16)) * 16 for n in lengths)
    body.append(note(245, "Verde: tokens usados. Rosado: reservado sin usar si se asigna el máximo."))
    body.append(note(265, f"Con bloques de 16 se asignan {paged} posiciones para {sum(lengths)} usadas."))
    save(img("151", "paginado.svg"), 280, "Memoria paginada", body)

    queue = list(enumerate([10, 100, 20, 30, 80, 10, 40, 20]))
    slots, spans, t = [None] * 4, [], 0
    while queue or any(slots):
        for s in range(4):
            if slots[s] is None and queue:
                k, n = queue.pop(0)
                slots[s] = [k, n]
                spans.append((s, k, t, n))
        t += 1
        for s in range(4):
            if slots[s]:
                slots[s][1] -= 1
                if slots[s][1] == 0:
                    slots[s] = None
    body = [title("Batching continuo con 4 lugares")]
    for s, k, start, n in spans:
        x, y, width = 90 + start * 590 / t, 55 + s * 36, n * 590 / t
        body.append(rect(x, y, width, 28, ("#dbeafe", "#fed7aa")[k % 2], SOFT))
        body.append(text(x + width / 2, y + 19, f"P{k + 1}", 11, anchor="middle"))
    body += [text(80, 74 + s * 36, f"lugar {s + 1}", 12, anchor="end") for s in range(4)]
    body.append(note(225, f"Eje horizontal: pasos de decode, de 0 a {t}. En estático serían 180."))
    save(img("151", "batching.svg"), 240, "Batching continuo", body)


def svg_152():
    body = [title("Las dos fases de RAG"), text(20, 58, "Indexación", 13, bold=True)]
    body += flow([("Documentos", "fuentes propias"), ("Chunks", "fragmentos"),
                  ("Embeddings", "vectores"), ("Índice", "para buscar")], 70)
    body.append(text(20, 160, "Consulta", 13, bold=True))
    body += flow([("Pregunta", "del usuario"), ("Recuperar", "top-k del índice"),
                  ("Prompt", "contexto y pregunta"), ("LLM", "respuesta y citas")], 170)
    body.append(note(255, "La etapa Recuperar usa el índice creado arriba."))
    save(img("152", "flujo-rag.svg"), 270, "Flujo RAG", body)

    docs = ["como devolver un producto y pedir reembolso", "plazo de reintegro del dinero",
            "el envio tarda tres dias", "error E42 al pagar con tarjeta",
            "devolver un envio equivocado"]
    toks = [d.split() for d in docs]
    mean = np.mean([len(t) for t in toks])
    lex = np.zeros(5)
    for word in "devolver dinero E42".split():
        n = sum(word in t for t in toks)
        idf = np.log(1 + (5 - n + 0.5) / (n + 0.5))
        for i, t in enumerate(toks):
            f = t.count(word)
            lex[i] += idf * f * 2.5 / (f + 1.5 * (0.25 + 0.75 * len(t) / mean))
    D = np.array([[0.9, 0.1, 0.0], [0.95, 0.0, 0.1], [0.0, 1.0, 0.0],
                  [0.1, 0.0, 0.9], [0.6, 0.7, 0.0]])
    q = np.array([0.9, 0.1, 0.3])
    dense = D @ q / (np.linalg.norm(D, axis=1) * np.linalg.norm(q))
    a, b = (np.argsort(-s, kind="stable") for s in (lex, dense))
    fused = np.zeros(5)
    for order in (a, b):
        for pos, i in enumerate(order, 1):
            fused[i] += 1 / (60 + pos)
    columns = [("BM25", a), ("Densa (simulada)", b),
               ("Híbrida (RRF)", np.argsort(-fused, kind="stable"))]
    body = [title("Orden de los cinco documentos en cada búsqueda")]
    for c, (name, order) in enumerate(columns):
        x = 90 + c * 200
        body.append(text(x + 80, 58, name, 13, anchor="middle", bold=True))
        for pos, i in enumerate(order):
            y = 70 + pos * 34
            fill = "#a7f3d0" if i in (0, 1, 3) else "#eaeef2"
            body += [rect(x, y, 160, 26, fill, SOFT),
                     text(x + 80, y + 18, f"doc {i}", 12, anchor="middle")]
    body += [text(60, 88 + p * 34, f"{p + 1}.º", 12, anchor="end") for p in range(5)]
    body.append(note(262, "En verde, los documentos juzgados relevantes (0, 1 y 3)."))
    save(img("152", "hibrido.svg"), 278, "Búsqueda híbrida", body)


def svg_153():
    body = [title("Integraciones: punto a punto o con protocolo común"),
            text(180, 52, "4 × 6 = 24 conectores", 13, anchor="middle", bold=True),
            text(540, 52, "4 + 6 = 10 piezas", 13, anchor="middle", bold=True)]
    apps = [90 + i * 48 for i in range(4)]
    tools = [76 + j * 34 for j in range(6)]
    body += [line(95, a, 265, t, GRID, 1.2) for a in apps for t in tools]
    body += [line(455, a, 515, 160, SOFT, 1.2) for a in apps]
    body += [line(565, 160, 625, t, SOFT, 1.2) for t in tools]
    for left, right in ((45, 265), (405, 625)):
        for a in apps:
            body += [rect(left, a - 11, 50, 22, "#dbeafe", SOFT),
                     text(left + 25, a + 4, "app", 11, anchor="middle")]
        for t in tools:
            body += [rect(right, t - 11, 50, 22, "#fed7aa", SOFT),
                     text(right + 25, t + 4, "tool", 11, anchor="middle")]
    body += [rect(515, 142, 50, 36, "#a7f3d0", GREEN),
             text(540, 165, "MCP", 12, anchor="middle", bold=True)]
    save(img("153", "n-por-m.svg"), 275, "N por M frente a N más M", body)

    body = [title("Quién habla con quién")]
    for name, x in (("Modelo", 110), ("Host y client", 360), ("Server MCP", 610)):
        body += [line(x, 75, x, 335, GRID, 1.5), rect(x - 70, 45, 140, 30, "#f6f8fa", SOFT),
                 text(x, 65, name, 13, anchor="middle", bold=True)]
    messages = [(360, 610, "initialize"), (360, 610, "tools/list"), (610, 360, "herramientas"),
                (360, 110, "nombres y esquemas"), (110, 360, "propone una llamada"),
                (360, 610, "tools/call"), (610, 360, "resultado"),
                (360, 110, "resultado como contexto")]
    for i, (x1, x2, label) in enumerate(messages):
        y = 105 + i * 30
        body += arrow(x1, y, x2, y)
        body.append(text((x1 + x2) / 2, y - 6, label, 12, INK, "middle"))
    save(img("153", "secuencia.svg"), 345, "Secuencia MCP", body)


def svg_154():
    body = [title("El loop de un agente")]
    body += flow([("Razonar", "¿qué falta?"), ("Actuar", "pedir herramienta"),
                  ("Observar", "leer el resultado")], 60, 160, 60)
    body += [line(580, 116, 580, 150, SOFT, 1.5), line(580, 150, 180, 150, SOFT, 1.5)]
    body += arrow(180, 150, 180, 118)
    body += arrow(100, 116, 100, 190)
    body += box(30, 192, 220, 56, "Respuesta final", "si no falta nada")
    body += box(400, 192, 290, 56, "Corte", "tope de vueltas o de presupuesto", "#fee2e2", RED)
    body += arrow(660, 116, 660, 190)
    save(img("154", "loop.svg"), 265, "Loop del agente", body)

    turns = (1, 5, 10, 20)
    tokens = [int(np.sum(500 + 300 * np.arange(n))) for n in turns]
    body = [title("Más vueltas: más costo y menos éxito (supuestos del ejemplo)"),
            text(20, 52, "Tokens de entrada acumulados", 13, bold=True)]
    body += hbars([(f"{n} vuelta" if n == 1 else f"{n} vueltas", v, ORANGE) for n, v in zip(turns, tokens)], 62, max(tokens),
                  thousands, 120, 480)
    body.append(text(20, 222, "Probabilidad de que todos los pasos salgan bien", 13, bold=True))
    body += hbars([(f"{n} vuelta" if n == 1 else f"{n} vueltas", 0.95 ** n, GREEN) for n in turns], 232, 1.0,
                  lambda v: f"{v:.3f}", 120, 480)
    save(img("154", "costo.svg"), 375, "Costo y fiabilidad", body)


if __name__ == "__main__":
    for fn in (svg_149, svg_150, svg_151, svg_152, svg_153, svg_154):
        fn()
