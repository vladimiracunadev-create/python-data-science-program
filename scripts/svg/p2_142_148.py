"""Genera los SVG de las clases 142-148 (parte 2) a partir de cálculos reales.

Uso:  python scripts/svg/p2_142_148.py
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
    poly,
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


def mid(x, y, s, size=12, color=INK, bold=False):
    return text(x, y, s, size, color, "middle", bold)


def softmax(x):
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def shade(v):
    """Mezcla blanco y azul según v en [0, 1]."""
    v = float(np.clip(v, 0, 1))
    return "#" + "".join(f"{round(255 + v * (c - 255)):02x}" for c in (60, 130, 220))


def heat(data, left, top, cw, ch, scale=1.0, values=True):
    out = []
    for (i, j), v in np.ndenumerate(data):
        x, y = left + j * cw, top + i * ch
        out.append(rect(x, y, cw, ch, shade(v / scale), "#d0d7de"))
        if values:
            color = "#ffffff" if v / scale > 0.6 else INK
            out.append(mid(x + cw / 2, y + ch / 2 + 4, f"{v:.2f}", 12, color))
    return out


def bars(labels, values, top, left, width, vmax, color, fmt="{:.2f}"):
    out = []
    for i, (label, v) in enumerate(zip(labels, values)):
        y = top + i * 40
        w = v / vmax * width
        out += [text(left - 8, y + 17, label, 13, anchor="end"), rect(left, y, w, 24, color),
                text(left + w + 8, y + 17, fmt.format(v), 12)]
    return out


def flow(blocks, y, w=150, gap=28):
    left = (W - len(blocks) * w - (len(blocks) - 1) * gap) / 2
    out = []
    for i, (name, sub) in enumerate(blocks):
        x = left + i * (w + gap)
        out += box(x, y, w, 56, name, sub)
        if i:
            out += arrow(x - gap + 2, y + 28, x - 2, y + 28)
    return out


def svg_142():
    q = np.array([1.0, 0.0])
    K = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
    V = np.array([[10.0, 0.0], [0.0, 10.0], [5.0, 5.0]])
    w = softmax(K @ q / np.sqrt(2))
    out = w @ V
    body = [title("Pesos de atención para la query [1, 0]")]
    body += bars(["A: key [1, 0]", "B: key [0, 1]", "C: key [1, 1]"], w, 55, 200, 380, 0.5, BLUE)
    body.append(note(200, f"Salida = suma ponderada de los values = [{out[0]:.2f}, {out[1]:.2f}]"))
    save(img("142", "atencion-pesos.svg"), 220, "Pesos de atención", body)

    rng = np.random.default_rng(0)
    x = rng.standard_normal((4, 8))
    Wq, Wk = (rng.standard_normal((8, 8)) for _ in range(2))
    s = (x @ Wq) @ (x @ Wk).T / np.sqrt(8)
    A = softmax(np.where(np.tril(np.ones((4, 4))) == 1, s, -np.inf))
    body = [title("Máscara causal (vectores al azar)")]
    body += heat(A, 260, 80, 60, 42)
    for i in range(4):
        body += [text(250, 106 + i * 42, f"query {i}", 12, anchor="end"),
                 mid(290 + i * 60, 70, f"key {i}")]
    body.append(note(275, "Cada fila suma 1; las posiciones futuras tienen peso 0."))
    save(img("142", "mascara-causal.svg"), 295, "Matriz de atención causal", body)


def svg_143():
    d, n = 32, 24
    p = np.arange(n)[:, None]
    frec = 10000 ** (-np.arange(0, d, 2) / d)
    pe = np.zeros((n, d))
    pe[:, 0::2], pe[:, 1::2] = np.sin(p * frec), np.cos(p * frec)
    body = [title("Positional encoding sinusoidal (24 posiciones, d = 32)")]
    body += heat((pe + 1) / 2, 140, 50, 15, 9, values=False)
    body += [text(130, 62, "posición 0", 12, anchor="end"),
             text(130, 265, "posición 23", 12, anchor="end"),
             mid(180, 290, "dimensión 0"), mid(580, 290, "dimensión 31")]
    body.append(note(312, "Claro = -1, azul = +1."))
    save(img("143", "positional-encoding.svg"), 328, "Mapa del positional encoding", body)

    body = [title("Bloque Transformer Pre-LN")]
    for y, mid_name, sub in ((70, "Atención", "tokens se miran"), (190, "FFN", "cada token solo")):
        body += flow([("LayerNorm", "normalizar"), (mid_name, sub), ("Suma", "x + subcapa")], y)
        # atajo residual por encima de la subcapa
        body += [poly([(100, y + 28), (100, y - 20), (538, y - 20)], ORANGE, 2),
                 *arrow(538, y - 20, 538, y - 2)]
        body += arrow(75, y + 28, 105, y + 28)
    body += [poly([(613, 98), (680, 98), (680, 145), (50, 145), (50, 218), (75, 218)], SOFT, 1.5)]
    body.append(note(280, "Línea naranja: conexión residual que salta la subcapa."))
    save(img("143", "bloque-transformer.svg"), 300, "Bloque Transformer", body)


def svg_144():
    body = [title("RoPE: misma distancia, mismo ángulo (0,5 rad por posición)")]
    for cx, a, b in ((200, 1, 3), (520, 4, 6)):
        cy, r = 200, 130
        body += [line(cx - r, cy, cx + r, cy), line(cx, cy - r - 10, cx, cy + 20)]
        for pos, color, who in ((a, ORANGE, "k"), (b, BLUE, "q")):
            ang = pos * 0.5
            x, y = cx + r * np.cos(ang), cy - r * np.sin(ang)
            body += [line(cx, cy, x, y, color, 2.5), dot(x, y, color)]
            body.append(mid(cx, 258 if who == "k" else 276, f"{who}: posición {pos}", 12, color))
        body.append(mid(cx, 300, f"producto = cos(1,0) = {np.cos((b - a) * 0.5):.2f}", 13, bold=True))
    save(img("144", "rope-rotacion.svg"), 318, "Rotación de RoPE", body)

    heads = [32, 8, 1]
    gib = [2 * 32 * h * 8192 * 128 * 2 / 2**30 for h in heads]
    body = [title("KV cache por secuencia (modelo hipotético, 8192 tokens)")]
    body += bars([f"{n} ({h} KV heads)" for n, h in zip(("MHA", "GQA", "MQA"), heads)],
                 gib, 55, 220, 400, 4, GREEN, "{:g} GiB")
    body.append(note(200, "32 capas, d_head = 128, 2 bytes por número."))
    save(img("144", "kv-cache.svg"), 220, "Tamaño de la KV cache", body)


def svg_145():
    rows = [["[CLS]", "el", "niño", "jug", "##ando", "bien", "[SEP]"],
            ["[CLS]", "el", "niño", "jug", "##ó", "[SEP]", "[PAD]"]]
    body = [title("Dos frases en un lote rectangular")]
    for i, row in enumerate(rows):
        for j, token in enumerate(row):
            x, y = 80 + j * 80, 55 + i * 70
            pad = token == "[PAD]"  # nosec B105 - token de relleno, no es una clave
            body += [rect(x, y, 76, 34, "#eaeef2" if pad else "#dbeafe", SOFT),
                     mid(x + 38, y + 22, token),
                     mid(x + 38, y + 52, "0" if pad else "1", 13, RED if pad else GREEN, True)]
    body.append(note(210, "Debajo de cada casilla: valor de attention_mask."))
    save(img("145", "padding-mascara.svg"), 230, "Padding y máscara de atención", body)

    p = softmax(np.array([-1.2, 2.3]))
    body = [title("Qué hace un pipeline de clasificación")]
    body += flow([("Texto", "I loved it"), ("Tokenizer", "input_ids y máscara"),
                  ("Modelo", "checkpoint"), ("Logits", "[-1,2 ; 2,3]"),
                  ("Etiqueta", f"positivo {p[1]:.3f}")], 55, w=120, gap=22)
    body.append(note(145, "Los valores de logits son un ejemplo, no la salida de un modelo."))
    save(img("145", "pipeline.svg"), 165, "Etapas de un pipeline", body)


def unit(x):
    return x / np.linalg.norm(x, axis=-1, keepdims=True)


def svg_146():
    a = unit(np.array([[1.0, 0.1, 0.0], [0.1, 1.0, 0.2], [0.0, 0.3, 1.0]]))
    b = unit(np.array([[0.9, 0.2, 0.1], [0.2, 0.8, 0.5], [0.1, 0.1, 1.0]]))
    S = a @ b.T
    body = [title("Similitud coseno de un lote (vectores inventados)")]
    body += heat(S, 270, 80, 70, 45)
    for i in range(3):
        body += [text(260, 108 + i * 45, f"imagen {i}", 12, anchor="end"),
                 mid(305 + i * 70, 70, f"texto {i}")]
    body.append(note(240, "La diagonal son los pares correctos."))
    save(img("146", "matriz-similitud.svg"), 260, "Matriz de similitud", body)

    textos = unit(np.array([[0.9, 0.4, 0.0], [0.5, 0.9, 0.0], [0.0, 0.1, 1.0]]))
    sim = textos @ unit(np.array([1.0, 0.55, 0.05]))
    prob = softmax(20 * sim)
    names = ["gato", "perro", "auto"]
    body = [title("Zero-shot: similitud y probabilidad")]
    body += [mid(190, 55, "Coseno", 13, bold=True), mid(550, 55, "Softmax (escala 20)", 13, bold=True)]
    body += bars(names, sim, 70, 80, 220, 1, BLUE)
    body += bars(names, prob, 70, 440, 220, 1, GREEN)
    body.append(note(210, "La escala amplifica diferencias entre cosenos."))
    save(img("146", "zero-shot.svg"), 230, "Clasificación zero-shot", body)


def svg_147():
    sr = 16000
    t = np.arange(sr // 2) / sr
    audio = np.concatenate([np.sin(2 * np.pi * 440 * t), np.zeros_like(t),
                            np.sin(2 * np.pi * 1000 * t)])
    cuadros = np.stack([audio[i:i + 400] * np.hanning(400)
                        for i in range(0, len(audio) - 399, 160)])
    E = np.abs(np.fft.rfft(cuadros, axis=1))[:, :41]  # 0 a 1600 Hz, pasos de 40 Hz
    E = np.log1p(E) / np.log1p(E).max()
    body = [title("Espectrograma: 440 Hz, silencio, 1000 Hz")]
    cw, ch = 560 / len(E), 5.0
    for (i, j), v in np.ndenumerate(E):
        if v > 0.05:
            body.append(rect(100 + i * cw, 50 + (40 - j) * ch, cw + 0.3, ch, shade(v)))
    body += [line(100, 50, 100, 255, SOFT), line(100, 255, 660, 255, SOFT)]
    for hz in (0, 440, 1000, 1600):
        body.append(text(92, 50 + (40 - hz / 40) * ch + 6, f"{hz} Hz", 11, SOFT, "end"))
    body += [mid(100, 272, "0 s"), mid(660, 272, "1,5 s")]
    body.append(note(295, "Intensidad en escala logarítmica."))
    save(img("147", "espectrograma.svg"), 312, "Espectrograma sintético", body)

    body = [title("Audio de 80 s en ventanas de 30 s con 5 s de solape")]
    for i, (a, b) in enumerate([(0, 30), (25, 55), (50, 80)]):
        y = 55 + i * 40
        body += [rect(80 + a * 7, y, (b - a) * 7, 26, "#dbeafe", BLUE),
                 mid(80 + (a + b) * 3.5, y + 18, f"{a} a {b} s")]
    body.append(line(80, 185, 640, 185, SOFT))
    for s in (0, 25, 30, 50, 55, 80):
        body += [line(80 + s * 7, 180, 80 + s * 7, 190, SOFT), mid(80 + s * 7, 204, str(s), 11)]
    body.append(note(228, "Las zonas 25-30 s y 50-55 s se procesan dos veces."))
    save(img("147", "ventanas.svg"), 245, "Ventanas con solape", body)


def svg_148():
    body = [title("Cuatro palancas, de menor a mayor costo habitual")]
    body += flow([("Prompt", "instrucciones"), ("Recuperación", "aportar datos"),
                  ("LoRA (SFT)", "enseñar la tarea"), ("DPO", "preferencias")], 55)
    body.append(note(145, "Regla práctica: medir en cada paso antes de pasar al siguiente."))
    save(img("148", "palancas.svg"), 165, "Palancas para adaptar un LLM", body)

    margen = np.linspace(-30, 30, 121)
    loss = np.logaddexp(0, -0.1 * margen)
    def sx(m):
        return 100 + (m + 30) * 9

    def sy(v):
        return 240 - v * 55

    body = [title("Loss de DPO según el margen (β = 0,1)")]
    body += [line(100, 240, 640, 240, SOFT), line(100, 60, 100, 240, SOFT),
             poly([(sx(m), sy(v)) for m, v in zip(margen, loss)], BLUE, 2.5)]
    body += [dot(sx(0), sy(np.log(2)), ORANGE), text(sx(0) + 8, sy(np.log(2)) - 8, "margen 0: 0,693", 12)]
    for m in (-30, 0, 30):
        body.append(mid(sx(m), 258, str(m)))
    for v in (0, 1, 2, 3):
        body.append(text(92, sy(v) + 4, str(v), 11, SOFT, "end"))
    body.append(note(285, "Eje horizontal: margen. Eje vertical: loss."))
    save(img("148", "dpo-loss.svg"), 300, "Curva de la loss DPO", body)


if __name__ == "__main__":
    for make in (svg_142, svg_143, svg_144, svg_145, svg_146, svg_147, svg_148):
        make()
    print("SVG generados")
