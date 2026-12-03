"""Genera los SVG de las clases 182-187 (parte 3).

Uso:  python scripts/svg/p3_182_187.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from scipy import stats
from statsmodels.stats.proportion import proportion_confint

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

ROOT = Path(__file__).resolve().parents[2] / "classes" / "parte-3-estadistica-inferencial"


def emit(number, name, height, heading, body, footer):
    path = next(ROOT.glob(f"{number}-*")) / "img" / name
    head = text(W / 2, 26, heading, 16, anchor="middle", bold=True)
    foot = text(W / 2, height - 14, footer, 12, SOFT, "middle")
    save(path, height, heading, [head, *body, foot])


def scale(lo, hi, a, b):
    return lambda v: a + (v - lo) / (hi - lo) * (b - a)


def bars(items, top, scale_max, fmt, inside=False):
    out = []
    for i, (label, value, color) in enumerate(items):
        y = top + i * 40
        width = value / scale_max * 380
        out += [text(210, y + 17, label, 13, anchor="end"),
                rect(220, y, width, 24, color),
                text(228 + width, y + 17, fmt.format(value), 12)
                if not inside else
                text(190 + width, y + 17, fmt.format(value), 12, "#ffffff", "end", True)]
    return out


def axis(sx, ticks, y, fmt="{:g}"):
    out = [line(sx(ticks[0]), y, sx(ticks[-1]), y, SOFT)]
    for v in ticks:
        out += [line(sx(v), y, sx(v), y + 5, SOFT),
                text(sx(v), y + 19, fmt.format(v), 11, SOFT, "middle")]
    return out


def svg_182():
    rng = np.random.default_rng(4)
    muestras = rng.normal(50, 10, (60, 30))
    medias = muestras.mean(axis=1)
    margen = stats.t.ppf(0.975, 29) * muestras.std(axis=1, ddof=1) / np.sqrt(30)
    sy = scale(40, 60, 290, 50)
    body = [line(60, sy(50), 690, sy(50), INK, 1.5)]
    for v in (40, 45, 50, 55, 60):
        body.append(text(50, sy(v) + 4, str(v), 11, SOFT, "end"))
    fallan = 0
    for i, (m, e) in enumerate(zip(medias, margen)):
        x = 66 + i * 10.5
        falla = abs(m - 50) > e
        fallan += falla
        color = RED if falla else BLUE
        body += [line(x, sy(max(m - e, 40)), x, sy(min(m + e, 60)), color, 2), dot(x, sy(m), color, 2.5)]
    emit(182, "cobertura-intervalos.svg", 330, "60 muestras, 60 intervalos del 95 % para la media",
         body, f"Línea negra: media real (50). En rojo, los {fallan} intervalos que no la contienen.")

    exitos = np.random.default_rng(42).binomial(100, 0.03, 20_000)
    items = []
    for metodo, label, color in (("normal", "Wald", RED), ("wilson", "Wilson", GREEN),
                                 ("beta", "Clopper-Pearson", BLUE)):
        lo, hi = proportion_confint(exitos, 100, method=metodo)
        items.append((label, 100 * float(np.mean((lo <= 0.03) & (0.03 <= hi))), color))
    body = bars(items, 55, 100, "{:.1f} %", inside=True)
    x95 = 220 + 0.95 * 380
    body += [line(x95, 45, x95, 175, INK, 1.5), text(x95, 190, "nominal 95 %", 11, anchor="middle")]
    emit(182, "cobertura-proporcion.svg", 230, "Cobertura real con p = 0.03 y n = 100", body,
         "20 000 encuestas simuladas por método.")


def svg_183():
    muestra = np.array([2.0, 3.0, 5.0, 8.0, 12.0])
    rng = np.random.default_rng(0)
    boot = rng.choice(muestra, size=(10_000, 5)).mean(axis=1)
    lo, hi = np.quantile(boot, [0.025, 0.975])
    cuentas, bordes = np.histogram(boot, bins=25, range=(2, 12))
    sx = scale(2, 12, 60, 660)
    body = []
    for c, a, b in zip(cuentas, bordes[:-1], bordes[1:]):
        alto = c / cuentas.max() * 190
        body.append(rect(sx(a) + 1, 260 - alto, sx(b) - sx(a) - 2, alto, "#80bfff"))
    for v, label in ((lo, f"2.5 %: {lo:.1f}"), (hi, f"97.5 %: {hi:.1f}")):
        body += [line(sx(v), 55, sx(v), 260, RED, 2), text(sx(v), 48, label, 12, RED, "middle")]
    body += axis(sx, [2, 4, 6, 8, 10, 12], 260)
    emit(183, "distribucion-bootstrap.svg", 320, "Medias de 10 000 remuestras de [2, 3, 5, 8, 12]",
         body, "El intervalo percentil son los dos cortes rojos.")

    from itertools import combinations

    juntos = np.array([12.0, 14.0, 15.0, 8.0, 9.0, 11.0])
    difs = np.array([juntos[list(i)].mean() - np.delete(juntos, list(i)).mean()
                     for i in combinations(range(6), 3)])
    obs = difs[0]
    sx = scale(-5, 5, 60, 660)
    body = []
    vistos: dict = {}
    for v in np.sort(difs):
        k = round(float(v), 3)
        vistos[k] = vistos.get(k, 0) + 1
        extremo = abs(v) >= abs(obs) - 1e-9
        body.append(dot(sx(v), 190 - (vistos[k] - 1) * 18, RED if extremo else BLUE, 7))
    body += axis(sx, [-5, -3, -1, 1, 3, 5], 208)
    body.append(text(sx(obs), 160, f"observado {obs:.2f}", 12, RED, "middle"))
    emit(183, "permutaciones.svg", 270, "Las 20 formas de repartir 6 valores en dos grupos de 3",
         body, "2 de 20 diferencias son tan extremas como la observada: p = 0.10.")


def svg_184():
    x = np.random.default_rng(3).lognormal(0, 1, 40)
    sx = scale(0, 5, 150, 650)
    body = []
    for i, (metodo, color) in enumerate((("percentile", BLUE), ("basic", ORANGE), ("BCa", GREEN))):
        ci = stats.bootstrap((x,), np.mean, n_resamples=10_000, method=metodo,
                             rng=np.random.default_rng(1)).confidence_interval
        y = 70 + i * 45
        body += [text(135, y + 4, metodo, 13, anchor="end"),
                 line(sx(ci.low), y, sx(ci.high), y, color, 5),
                 text(sx(ci.low), y - 10, f"{ci.low:.2f}", 11, SOFT, "middle"),
                 text(sx(ci.high), y - 10, f"{ci.high:.2f}", 11, SOFT, "middle")]
    body.append(line(sx(x.mean()), 50, sx(x.mean()), 185, INK, 1.5))
    body += axis(sx, [0, 1, 2, 3, 4, 5], 195)
    emit(184, "tres-intervalos.svg", 260, "Tres intervalos bootstrap para la misma muestra asimétrica",
         body, f"Línea vertical: media muestral ({x.mean():.2f}).")

    datos = np.random.default_rng(10).lognormal(0, 1, (2000, 30))
    items = []
    for metodo, color in (("percentile", BLUE), ("basic", ORANGE), ("BCa", GREEN)):
        ci = stats.bootstrap((datos,), np.mean, axis=-1, n_resamples=2000, method=metodo,
                             rng=np.random.default_rng(2)).confidence_interval
        real = np.exp(0.5)
        items.append((metodo, 100 * float(np.mean((ci.low <= real) & (real <= ci.high))), color))
    body = bars(items, 55, 100, "{:.1f} %", inside=True)
    x95 = 220 + 0.95 * 380
    body += [line(x95, 45, x95, 175, INK, 1.5), text(x95, 190, "nominal 95 %", 11, anchor="middle")]
    emit(184, "cobertura-bootstrap.svg", 230, "Cobertura real de la media lognormal con n = 30", body,
         "2 000 muestras simuladas: ningún método llega al 95 %.")


def svg_185():
    za, zb = stats.norm.ppf(0.975), stats.norm.ppf(0.8)

    def n_de(d):
        return (za + zb) ** 2 * (0.09 + (0.1 + d) * (0.9 - d)) / d**2

    sx, sy = scale(1, 4, 90, 660), scale(0, 16000, 250, 55)
    body = []
    for v in (0, 4000, 8000, 12000, 16000):
        body += [line(90, sy(v), 660, sy(v), GRID), text(80, sy(v) + 4, str(v), 11, SOFT, "end")]
    body.append(poly([(sx(d), sy(n_de(d / 100))) for d in np.linspace(1, 4, 80)], BLUE, 2.5))
    for d in (1, 2, 4):
        v = int(np.ceil(n_de(d / 100)))
        body += [dot(sx(d), sy(v), RED), text(sx(d) + (8 if d < 4 else -4), sy(v) - 8, f"{v}", 12,
                                              RED, "start" if d < 4 else "end")]
    body += axis(sx, [1, 2, 3, 4], 250)
    emit(185, "muestra-vs-mde.svg", 310, "Usuarios por grupo según el efecto mínimo a detectar", body,
         "MDE en puntos porcentuales; base 10 %, alfa 0.05, poder 0.80.")

    rng = np.random.default_rng(1)
    a = rng.binomial(500, 0.10, (20_000, 10)).cumsum(axis=1)
    b = rng.binomial(500, 0.10, (20_000, 10)).cumsum(axis=1)
    n = 500 * np.arange(1, 11)
    pool = (a + b) / (2 * n)
    z = (b - a) / n / np.sqrt(2 * pool * (1 - pool) / n)
    acum = np.maximum.accumulate(np.abs(z) > 1.96, axis=1).mean(axis=0) * 100
    sx, sy = scale(1, 10, 90, 650), scale(0, 25, 250, 55)
    body = []
    for v in (0, 5, 10, 15, 20, 25):
        body += [line(90, sy(v), 650, sy(v), GRID), text(80, sy(v) + 4, f"{v} %", 11, SOFT, "end")]
    pts = [(sx(i + 1), sy(v)) for i, v in enumerate(acum)]
    body += [poly(pts, RED, 2.5), *[dot(px, py, RED) for px, py in pts],
             line(90, sy(5), 650, sy(5), GREEN, 2),
             text(sx(10), sy(acum[-1]) - 10, f"{acum[-1]:.1f} %", 12, RED, "middle")]
    body += axis(sx, list(range(1, 11)), 250)
    emit(185, "peeking.svg", 310, "Falsos positivos al mirar repetidas veces un test A/A", body,
         "Eje horizontal: miradas hechas. Línea verde: el 5 % prometido.")


def svg_186():
    rng = np.random.default_rng(7)
    pre = rng.normal(50, 10, 4000)
    post = pre + rng.normal(0, 5, 4000) + np.repeat([0, 1.0], 2000)
    theta = np.cov(pre, post)[0, 1] / pre.var(ddof=1)
    adj = post - theta * (pre - pre.mean())
    body = []
    for k, (vals, label, color) in enumerate(((post, "Y sin ajustar", BLUE), (adj, "Y con CUPED", GREEN))):
        left = 40 + k * 350
        sx, sy = scale(20, 80, left, left + 300), scale(15, 85, 270, 60)
        body += [rect(left, 60, 300, 210, "none", GRID),
                 text(left + 150, 50, f"{label}: desvío {vals.std(ddof=1):.1f}", 13, color, "middle", True)]
        for i in range(0, 4000, 16):
            if 20 < pre[i] < 80 and 15 < vals[i] < 85:
                body.append(dot(sx(pre[i]), sy(vals[i]), color, 2))
        body.append(text(left + 150, 288, "métrica previa X", 11, SOFT, "middle"))
    emit(186, "cuped.svg", 325, "CUPED quita la parte explicada por el comportamiento previo", body,
         "La misma escala vertical en los dos paneles.")

    z = rng.normal(0, np.sqrt(200), (40_000, 5)).cumsum(axis=1) / np.sqrt(200 * np.arange(1, 6))
    t = np.arange(1, 6) / 5
    obf = np.quantile(np.max(np.abs(z) * np.sqrt(t), axis=1), 0.95) / np.sqrt(t)
    poc = np.quantile(np.max(np.abs(z), axis=1), 0.95)
    sx, sy = scale(1, 5, 100, 560), scale(0, 5, 250, 55)
    body = []
    for v in range(6):
        body += [line(100, sy(v), 560, sy(v), GRID), text(90, sy(v) + 4, str(v), 11, SOFT, "end")]
    for vals, label, color in ((obf, "O'Brien-Fleming", BLUE), ([poc] * 5, "Pocock", ORANGE),
                               ([1.96] * 5, "ingenuo 1.96", RED)):
        body += [poly([(sx(i + 1), sy(v)) for i, v in enumerate(vals)], color, 2.5),
                 text(570, sy(vals[-1]) + (-4 if label == "Pocock" else 16 if label.startswith("ing") else -2),
                      label, 12, color)]
    body += axis(sx, [1, 2, 3, 4, 5], 250)
    emit(186, "fronteras-secuenciales.svg", 310, "Cuánto debe valer |z| para parar en cada mirada", body,
         "Cinco miradas equiespaciadas; fronteras calculadas por simulación.")


def svg_187():
    sx, sy = scale(0, 1, 220, 460), scale(8, 18, 250, 55)
    body = []
    for v in (8, 10, 12, 14, 16, 18):
        body += [line(180, sy(v), 500, sy(v), GRID), text(170, sy(v) + 4, f"{v} %", 11, SOFT, "end")]
    for lo, hi, color, label in ((10, 12, BLUE, "B bajo"), (11, 17, ORANGE, "B alto")):
        body += [line(sx(0), sy(lo), sx(1), sy(hi), color, 2.5), dot(sx(0), sy(lo), color),
                 dot(sx(1), sy(hi), color), text(sx(1) + 12, sy(hi) + 4, label, 13, color)]
    body += [text(sx(0), 270, "A bajo", 12, anchor="middle"), text(sx(1), 270, "A alto", 12, anchor="middle")]
    emit(187, "interaccion.svg", 310, "Factorial 2x2: las líneas no son paralelas", body,
         "Subir A suma 2 puntos con B bajo y 6 con B alto: hay interacción.")

    rng = np.random.default_rng(5)
    rng.normal(100, 15, 10)  # mismo estado que el bloque de la clase
    rng.normal(0, 3, 20)
    ingenuo = correcto = 0
    for _ in range(2000):
        escuela = rng.normal(0, np.sqrt(0.10), (40, 1))
        notas = escuela + rng.normal(0, np.sqrt(0.90), (40, 30))
        ingenuo += stats.ttest_ind(notas[:20].ravel(), notas[20:].ravel()).pvalue < 0.05
        correcto += stats.ttest_ind(notas[:20].mean(1), notas[20:].mean(1)).pvalue < 0.05
    body = bars([("t-test por alumno", ingenuo / 20, RED),
                 ("t-test por escuela", correcto / 20, GREEN)], 60, 40, "{:.1f} %")
    print("cluster", ingenuo / 20, correcto / 20)
    x5 = 220 + 5 / 40 * 380
    body += [line(x5, 50, x5, 135, INK, 1.5), text(x5, 150, "esperado 5 %", 11, anchor="middle")]
    emit(187, "cluster-falsos-positivos.svg", 195, "Falsos positivos al aleatorizar escuelas (ICC = 0.10)",
         body, "2 000 experimentos sin efecto, 20 escuelas por brazo y 30 alumnos cada una.")


if __name__ == "__main__":
    for fn in (svg_182, svg_183, svg_184, svg_185, svg_186, svg_187):
        fn()
    print("SVG generados")
