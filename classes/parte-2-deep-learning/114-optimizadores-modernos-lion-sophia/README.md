# Clase 114 — Optimizadores modernos: Lion, Sophia, Schedule-Free

> Parte: **2 — Deep Learning** · Fuente: Chen et al. (2023) Lion + Liu et al. (2023) Sophia + Defazio et al. (2024) Schedule-Free. ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Conocer la **nueva generación de optimizadores 2023-2024** que se propone como alternativa a AdamW para entrenar a escala: **Lion** (Google, signo del gradiente), **Sophia** (Stanford, segundo orden aproximado), **Schedule-Free** (Meta, sin LR scheduling). Saber cuándo justifican el cambio.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Aplicar **Lion** con LR 3-10× más chico que AdamW y weight_decay 3-10× más grande.
- Aplicar **Sophia** con estimación diagonal del Hessiano (Hutchinson sampling).
- Aplicar **Schedule-Free** (`schedulefree.AdamWScheduleFree`) sin warmup/cosine.
- Comparar memoria, velocidad y calidad final.
- Reconocer cuándo Lion supera AdamW (modelos grandes, ViT, CLIP) y cuándo no.

## 🗺️ Temas

- Lion: `update = sign(β₁·m + (1-β₁)·g)`; luego `m ← β₂·m + (1-β₂)·g`. 1 buffer en lugar de 2.
- Sophia: pre-condicionador diagonal del Hessiano vía Hutchinson.
- Schedule-Free: aprende sin schedule explícito, sin warmup.
- Memory: Lion usa 50 % menos de estado del optimizador que AdamW.
- Trade-off: Lion + LR alto explota fácilmente.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Gradiente (`g`) | Dirección en la que más crece la loss; se camina al revés. |
| Estado del optimizador | Memoria extra que guarda por cada parámetro entre un paso y otro. |
| Momentum (`m`) | Promedio móvil de gradientes pasados. |
| Hessiano (diagonal) | Cuánto se curva la loss en la dirección de cada parámetro. |
| Weight decay | Encoger un poco los pesos en cada paso. |

**Recorrido de la lección:** el problema → Lion → Sophia → Schedule-Free → código → diagnóstico → práctica.

### 1. El problema que resuelven

AdamW funciona bien, pero tiene tres costos: guarda **dos** números extra por parámetro, usa poca información sobre la curvatura y suele necesitar un schedule de learning rate que hay que diseñar. Cada optimizador de esta clase ataca uno de esos puntos.

Pensá en tres caminantes que bajan un cerro. **Lion** solo pregunta "¿la pendiente sube o baja?" y da siempre un paso del mismo largo. **Sophia** además tantea cuán curvo es el terreno y alarga el paso donde es plano. **Schedule-Free** da pasos largos para explorar y reporta como posición un promedio de por dónde anduvo.

### 2. Lion: solo importa el signo

Con un parámetro, momentum `m = 0.5`, gradiente `g = -0.2`, `β₁ = 0.9`, `β₂ = 0.99`:

1. **Mezclar para decidir:** `c = 0.9·0.5 + 0.1·(-0.2) = 0.43`.
2. **Quedarse con el signo:** `sign(0.43) = +1`.
3. **Actualizar:** `θ ← θ - η·(sign(c) + λθ)`. La parte del gradiente mide `η`, sin importar el tamaño de `g`.
4. **Guardar el nuevo momentum:** `m = 0.99·0.5 + 0.01·(-0.2) = 0.493`.

Notá que el gradiente actual apunta al revés, pero el momentum pesa más. Como cada coordenada se mueve `η`, un `η` que en AdamW era prudente puede ser demasiado grande en Lion. Y como el término de weight decay queda multiplicado por `η`, al achicar `η` se sube `λ` para conservar el efecto.

![Tamaño del paso según el tamaño del gradiente: SGD proporcional y Lion constante](img/lion-paso.svg)

### 3. Sophia: dividir por la curvatura

La regla es `θ ← θ - η·clip(m / max(h, ε), -ρ, ρ)`, donde `h` estima la diagonal del Hessiano. Con dos direcciones, gradientes `[10, 0.1]` y curvaturas `[10, 0.1]`, el cociente es `[1, 1]`: la dirección plana avanza tanto como la empinada. El `clip` limita el paso cuando `h` es casi cero o está mal estimada.

Calcular el Hessiano completo es inviable en redes grandes. El truco de **Hutchinson** usa un vector `z` de `+1` y `-1` al azar: el promedio de `z·(Hz)` converge a la diagonal. Una sola muestra es ruidosa, por eso se promedia en el tiempo y se recalcula cada varios pasos.

### 4. Schedule-Free: promediar en lugar de decaer

Mantiene dos secuencias. `z` avanza con pasos del optimizador base sin achicar el learning rate; `x` es un promedio de los `z`. El gradiente se mide en un punto intermedio `y = (1-β)·x + β·z`. El papel de calmar el ruido, que un schedule cumple bajando `η`, aquí lo cumple el promedio.

### 5. Código: las ideas en NumPy

```python
import numpy as np

# Lion, un paso (los mismos números del ejemplo)
m, g = 0.5, -0.2
direccion = np.sign(0.9 * m + 0.1 * g)   # decide con la mezcla
m = 0.99 * m + 0.01 * g                  # recién después actualiza la memoria
print("signo:", direccion, "m nuevo:", round(m, 3))

# Hutchinson: estimar la diagonal usando solo productos Hessiano-vector
H = np.array([[4.0, 1.0], [1.0, 2.0]])
rng = np.random.default_rng(0)
for muestras in (1, 10, 1000):
    z = rng.choice([-1.0, 1.0], size=(muestras, 2))
    diag = (z * (z @ H)).mean(axis=0)    # z * (H z)
    print(muestras, "muestras ->", diag.round(2))
```

La diagonal real es `[4, 2]`. Ahora comparemos en un valle muy alargado:

```python
curv = np.array([10.0, 0.1])             # una dirección empinada y una plana

def costo(theta):
    return 0.5 * np.sum(curv * theta**2)

def bajar(regla, pasos=100):
    theta = np.array([1.01, 1.01])
    for _ in range(pasos):
        theta = theta - regla(curv * theta)   # la regla recibe el gradiente
    return costo(theta)

def sgd(g):
    return 0.1 * g

def signo(g):
    return 0.02 * np.sign(g)

def por_curvatura(g):                          # la idea de Sophia
    return 0.1 * np.clip(g / curv, -1, 1)

for regla in (sgd, signo, por_curvatura):
    print(regla.__name__, f"{bajar(regla):.2e}")

# Memoria de estado para 10 millones de parámetros float32 (4 bytes)
for nombre, buffers in [("AdamW", 2), ("Lion", 1)]:
    print(nombre, 10_000_000 * 4 * buffers / 1e6, "MB")
```

Este es un problema de juguete, sin ruido y con curvatura exacta: ilustra mecanismos, no dice qué optimizador gana en una red real. En general, un paso por signo con `η` fijo termina oscilando alrededor del mínimo con amplitud del orden de `η`.

![Costo por paso en un valle alargado con SGD, signo y curvatura](img/valle-optimizadores.svg)

Con librerías reales (no ejecutado aquí; revisá la documentación de tu versión):

```text
import schedulefree
opt = schedulefree.AdamWScheduleFree(model.parameters(), lr=1e-3, warmup_steps=500)
model.train(); opt.train()   # antes de entrenar
model.eval();  opt.eval()    # antes de validar o guardar
```

Olvidar `opt.eval()` evalúa con los pesos equivocados.

### 6. Diagnóstico y cuándo usarlos

- **Loss en `nan` con Lion:** bajá `η` y revisá gradient clipping.
- **Loss que se estanca oscilando con Lion:** el paso no se achica solo; combiná con un schedule.
- **Sophia lento:** quizá estimás la curvatura demasiado seguido.
- **Validación rara con Schedule-Free:** falta cambiar el modo del optimizador. Con BatchNorm, además, seguí las indicaciones de su documentación sobre las estadísticas.

Usá AdamW como línea base. Probá Lion si la memoria del optimizador es un límite, Schedule-Free si no conocés de antemano cuántos pasos vas a entrenar, y Sophia como experimento. Ojo: el ahorro de Lion es sobre el **estado del optimizador**, no sobre toda la VRAM, que incluye pesos, gradientes y activaciones.

**Puente:** la **clase 115** muestra los schedules que Schedule-Free intenta evitar.

### Practicá antes de los ejercicios

1. En Lion sin weight decay, si `g` se multiplica por 100 y no cambia el signo de la mezcla, ¿cuánto cambia el paso?
2. ¿Cuántos MB de estado usa AdamW con 25 millones de parámetros float32?
3. ¿Para qué sirve el `clip` en Sophia?
4. ¿Por qué una sola muestra de Hutchinson no alcanza?

**Respuestas**

1. Nada: mide `η` por coordenada.
2. `25e6 · 4 · 2 = 200 MB`.
3. Evita pasos enormes cuando la curvatura estimada es casi cero o errónea.
4. Incluye los términos fuera de la diagonal como ruido, que se atenúa al promediar.

### Ideas para llevarte

- Lion decide con el signo y guarda un solo buffer.
- Sophia escala cada dirección por su curvatura, con un tope.
- Schedule-Free reemplaza el decaimiento por promediado.
- Cambiar de optimizador exige volver a ajustar `η` y `λ`.
- Compará contra una línea base bien ajustada, con el mismo presupuesto.

## 📖 Definiciones y características

- **Lion**: usa como dirección el signo de una mezcla entre momentum y gradiente. β₁=0.9, β₂=0.99 típicos.
- **Sophia**: actualiza `θ ← θ - η·clip(m/h, -ρ, ρ)`. Robusto a hessianas mal condicionadas.
- **Schedule-Free**: averaging interpolation entre `z` (live) y `x` (averaged); no necesita LR schedule.
- **Memory cost**: Adam 2× params, AdamW 2× params, Lion 1× params, Schedule-Free 2× params.

## 📂 Dataset / recursos

- Fashion-MNIST o CIFAR-10 + ViT-Tiny.
- Librerías: `torch`, `torch.optim`, `schedulefree` (pip), implementaciones Lion/Sophia community.

## 🧪 Ejercicios

1. **AdamW baseline**: ViT-Tiny en CIFAR-10. LR=1e-3, wd=0.05.
2. **Lion**: misma red, LR=1e-4, wd=0.5. Comparar accuracy y memoria.
3. **Sophia**: con Hutchinson cada 10 steps. Comparar convergencia.
4. **Schedule-Free**: `AdamWScheduleFree(lr=1e-3, warmup_steps=500)`. Sin cosine.
5. **Memory**: para modelo grande, medir VRAM con cada uno.

## 📝 Homework verificable

Comparar 4 optimizadores en ViT-Tiny + CIFAR-100:

1. AdamW (baseline).
2. Lion.
3. Sophia.
4. Schedule-Free AdamW.

Reportar: accuracy final, wall-time, peak VRAM.

**Criterio de aceptación**: el estado del optimizador de Lion debe ocupar cerca de la mitad que el de AdamW (el peak VRAM total baja bastante menos, porque incluye activaciones); al menos uno de los modernos iguala o supera AdamW en accuracy.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Lion con LR de AdamW → loss=nan | LR debe ser 3-10× menor. **Fix**: 1e-4 a 3e-4 típico. |
| Sophia muy lento | Hutchinson costoso. **Fix**: estimar hessiano cada N steps (no cada uno). |
| Schedule-Free + cosine schedule | Conflicto. **Fix**: NO usar scheduler externo. |
| Comparar wall-time sin igual cantidad de epochs | Trampa. **Fix**: mismo epochs o early-stopping por accuracy threshold. |
| Lion con weight_decay bajo | Resultados peores. **Fix**: subir wd 3-10× respecto a AdamW. |

## ❓ Preguntas frecuentes

**❓ Lion o AdamW en 2026?**

Para modelos < 100M params: AdamW sigue siendo default seguro. Para LLM training a escala (>1B), Lion ahorra mucha memoria y gana papers (Chen 2023).

**❓ Sophia en producción?**

Aún experimental. Sus autores (Stanford) reportan aceleraciones frente a AdamW en pretraining de modelos de lenguaje; verificalo en tu caso.

**❓ Schedule-Free realmente funciona sin warmup?**

Recomienda warmup corto (500-1000 steps). El resto sin cosine.

**❓ Implementaciones?**

Lion: implementaciones community (lucidrains/lion-pytorch). Sophia: similares. Schedule-Free: `schedulefree` package oficial Meta.

**❓ Lion en CV / fine-tuning?**

Sí — paper original lo demostró en ViT, CLIP, modelos de difusión.

## 🔗 Referencias

- Chen et al. (2023), *Symbolic Discovery of Optimization Algorithms (Lion)*, NeurIPS.
- Liu et al. (2023), *Sophia: A Scalable Stochastic Second-order Optimizer*.
- Defazio et al. (2024), *The Road Less Scheduled (Schedule-Free)*.
- [schedulefree](https://github.com/facebookresearch/schedule_free).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-114-optimizadores-modernos-lion-sophia-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-114-optimizadores-modernos-lion-sophia-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 115 — Learning rate scheduling](../115-learning-rate-scheduling/README.md)
