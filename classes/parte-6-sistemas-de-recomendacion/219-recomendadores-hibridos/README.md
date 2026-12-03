# Clase 219 — Recomendadores híbridos

> Parte: **6 — Sistemas de Recomendación** · Fuente: Burke, [*Hybrid Recommender Systems: Survey and Experiments*](https://josquin.cti.depaul.edu/~rburke/pubs/burke-umuai02.pdf) (UMUAI 2002) + Kula, [*Metadata Embeddings for User and Item Cold-start Recommendations*](https://arxiv.org/abs/1507.08439) (LightFM, 2015). ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Combinar **CF** (filtrado colaborativo, Clase 216-217) + **content-based** (Clase 218) para conseguir lo mejor de ambos: serendipia + cold-start + explicabilidad. Aplicar los 7 patrones de hybrid de Burke (2002) y usar **LightFM** (que aprende un modelo único con CF + features).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Diferenciar los 7 patrones de hybrid: weighted, switching, mixed, feature combination, cascade, feature augmentation, meta-level.
- Implementar un hybrid **weighted**: `score = α × score_cf + (1-α) × score_content`.
- Implementar un hybrid **switching**: usar content para users con <N interactions, CF para el resto.
- Usar **LightFM** como hybrid built-in: el modelo aprende embeddings que combinan CF + content features.
- Tunear `α` con validation y entender por qué `α` óptimo varía por user/item segment.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | 7 patrones de Burke (2002) | Vocabulario para discutir arquitecturas. |
| 2 | Weighted hybrid: `α × CF + (1-α) × CB` | El más simple y muy efectivo. |
| 3 | Switching: cold-start triage | "Si user tiene <5 ratings, usá content". |
| 4 | LightFM: hybrid aprendido | Embeddings que combinan ambas señales. |
| 5 | Tuning `α` por segmento | Cold-start: peso a content; long-tail: peso a CF. |
| 6 | Two-tower modelo (concept) | El sucesor moderno de LightFM. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| CF | Filtrado colaborativo: usa interacciones. |
| CB | Content-based: usa atributos. |
| Híbrido | Sistema que combina dos o más recomendadores. |
| `α` | Peso que se le da a CF en la mezcla. |
| Ítem frío | Ítem sin interacciones en entrenamiento. |
| Cascada | Un modelo preselecciona y otro reordena. |

**Recorrido de la lección:** el problema → la idea → la mezcla a mano → un catálogo con ítems fríos → `α` y switching → cascada → diagnóstico → práctica.

### 1. El problema

CF aprende gustos finos pero ignora los ítems sin historial. CB los cubre, pero no aprende nada de la conducta de otros. Ninguno gana en todos los casos.

### 2. La intuición

Es pedir opinión a dos asesores: uno sabe qué compra la gente, otro conoce el producto. Podés **promediarlos**, elegir **a quién preguntar según el caso**, o dejar que uno filtre y el otro decida.

![Tres formas de combinar: ponderada, switching y cascada](img/patrones.svg)

### 3. La mezcla a mano

Tres ítems. CF puntúa `[8, 4, 0]` y CB puntúa `[0.2, 0.9, 0.6]`. No se pueden sumar así: las escalas difieren. Con min-max, CF pasa a `[1, 0.5, 0]` y CB a `[0, 1, 0.571]`. Con `α = 0.5`:

- Ítem 1: `0.5·1 + 0.5·0 = 0.500`
- Ítem 2: `0.5·0.5 + 0.5·1 = 0.750`
- Ítem 3: `0.5·0 + 0.5·0.571 = 0.286`

Gana el ítem 2, el que los dos consideran razonable. El tercer ítem tiene CF 0, como un ítem frío: solo puede subir por su contenido.

### 4. Un catálogo con ítems fríos

Usamos datos sintéticos (300 usuarios, 100 ítems, 5 temas ocultos, un ítem escondido por usuario) y borramos del entrenamiento 20 ítems elegidos al azar. Los atributos son el tema de cada ítem, con alrededor de un 10 % de etiquetas sorteadas de nuevo.

```python
import numpy as np

def datos(seed=0, n_users=300, n_items=100, n_grupos=5):
    rng = np.random.default_rng(seed)
    gu = rng.integers(0, n_grupos, n_users)      # gusto oculto de cada usuario
    gi = rng.integers(0, n_grupos, n_items)      # tema oculto de cada ítem
    pop = 1 / np.arange(1, n_items + 1) ** 0.5   # pocos ítems muy populares
    R = np.zeros((n_users, n_items))
    test = np.zeros(n_users, dtype=int)
    for u in range(n_users):
        p = pop * np.where(gi == gu[u], 8, 1)    # prefiere ítems de su tema
        vistos = rng.choice(n_items, 13, replace=False, p=p / p.sum())
        R[u, vistos[:-1]] = 1                    # 12 para entrenar
        test[u] = vistos[-1]                     # 1 escondido para evaluar
    return R, test, gu, gi

def hit_rate(scores, R, test, k=10):
    scores = np.where(R > 0, -np.inf, scores)    # nunca recomendar lo ya visto
    top = np.argsort(-scores, axis=1, kind="stable")[:, :k]
    return (top == test[:, None]).any(axis=1).mean()

R, test, gu, gi = datos()

from sklearn.metrics.pairwise import cosine_similarity

rng = np.random.default_rng(1)
tema = np.where(rng.random(100) < 0.1, rng.integers(0, 5, 100), gi)
X = np.eye(5)[tema]                                    # atributos con ruido

frios = np.random.default_rng(3).choice(100, 20, replace=False)
Rt = R.copy()
Rt[:, frios] = 0                                       # nadie los vio

def minmax(S):
    return (S - S.min(1, keepdims=True)) / (np.ptp(S, axis=1, keepdims=True) + 1e-9)

S = cosine_similarity(Rt.T)
np.fill_diagonal(S, 0)
cf = minmax(Rt @ S)
perfil = Rt @ X
perfil /= np.linalg.norm(perfil, axis=1, keepdims=True) + 1e-12
cb = minmax(perfil @ X.T)
es_frio = np.isin(test, frios)                          # el ítem escondido es frío
print(es_frio.sum(), "usuarios con objetivo frío")
```

### 5. Mirar por segmento, no solo el promedio

```python
desempate = 1e-9 * np.random.default_rng(5).random(Rt.shape)

def evaluar(s, k=10):
    s = s + desempate                      # empates al azar, no por orden de índice
    s = np.where(Rt > 0, -np.inf, s)
    top = np.argsort(-s, axis=1, kind="stable")[:, :k]
    h = (top == test[:, None]).any(axis=1)
    return [round(float(v), 3) for v in (h.mean(), h[es_frio].mean(), h[~es_frio].mean())]

for alpha in [0.0, 0.25, 0.5, 0.75, 0.9, 1.0]:
    print(alpha, evaluar(alpha * cf + (1 - alpha) * cb))

# switching por ítem: contenido para los fríos, CF para el resto
interacciones = Rt.sum(axis=0)
cambio = np.where(interacciones == 0, 0.9 * cb, cf)
print("switching", evaluar(cambio))
```

| Estrategia | Total | Objetivo frío | Objetivo conocido |
|---|---|---|---|
| CB puro (`α = 0`) | 0.337 | 0.358 | 0.330 |
| `α = 0.5` | 0.360 | 0.104 | 0.433 |
| `α = 0.9` | 0.390 | 0.000 | 0.502 |
| CF puro (`α = 1`) | 0.370 | 0.000 | 0.476 |
| Switching por ítem | 0.367 | 0.478 | 0.335 |

![Hit rate total, en objetivos fríos y conocidos para distintos valores de alfa](img/alfa-segmentos.svg)

Leé la tabla con cuidado:

- El mejor **total** de la grilla es `α = 0.9`, y sin embargo **no acierta ningún objetivo frío**.
- Con `α` intermedio los fríos casi no entran: un ítem con CF 0 compite en desventaja contra los que suman por las dos vías.
- El switching recupera los fríos y paga con aciertos en los conocidos. El factor `0.9` que iguala escalas es una decisión nuestra: moverlo cambia ese equilibrio.

No hay ganador universal. La elección depende de cuánto valga para el negocio mostrar lo nuevo. Además, acá elegimos y medimos sobre los mismos datos; en un proyecto, `α` se elige en validación y se informa sobre test.

### 6. Cascada y modelo único

En la **cascada**, CF propone candidatos y otra señal los reordena:

```python
candidatos = np.argsort(-np.where(Rt > 0, -np.inf, cf), axis=1, kind="stable")[:, :30]
cascada = np.full_like(cf, -1.0)
filas = np.arange(300)[:, None]
cascada[filas, candidatos] = (cf + cb)[filas, candidatos]
print("cascada", evaluar(cascada))
```

Devuelve `0.363` en total, `0.468` en conocidos y `0` en fríos: como CF les da puntaje cero, no llegan a ser candidatos. Una cascada no puede recuperar lo que la primera etapa dejó afuera: por eso los fríos suelen necesitar su propia fuente de candidatos.

Sobre los patrones: en la taxonomía de Burke, **meta-level** significa que el *modelo* aprendido por un recomendador es la entrada del otro. Un componente que aprende cuándo usar cada modelo es otra idea (a veces llamada *gating* o mezcla de expertos).

LightFM aprende un híbrido en un solo modelo: el vector de cada ítem es la suma de los vectores de sus atributos. No está instalada acá:

```text
from lightfm import LightFM
model = LightFM(loss="warp", no_components=32)
model.fit(interacciones, item_features=atributos, epochs=20)
```

### 7. Diagnóstico, cuándo usarlo y qué sigue

1. **¿La mezcla no cambia el ranking?** Revisá las escalas antes de tocar `α`.
2. **¿Mejora el total y empeora un segmento?** Reportá siempre los segmentos.
3. **¿Demasiada complejidad para poca ganancia?** Quedate con el modelo simple.

Usalo cuando hay interacciones **y** atributos útiles. Medir bien exige métricas de ranking: la **clase 220**.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con CF normalizado 0.2, CB 0.8 y `α = 0.75`, ¿cuál es el puntaje?
2. ¿Qué puntaje CF tiene un ítem que nadie vio?
3. ¿Qué patrón es mostrar dos carruseles separados?
4. ¿Por qué una cascada puede perder ítems relevantes?

**Respuestas**

1. `0.75·0.2 + 0.25·0.8 = 0.35`.
2. Cero antes de normalizar: no tiene señal.
3. *Mixed*.
4. Porque la segunda etapa solo reordena lo que recibió.

### Ideas para llevarte

- Combinar exige poner los puntajes en la misma escala.
- El promedio puede esconder que un segmento quedó en cero.
- Switching decide por caso; weighted mezcla siempre.
- Validá `α` y medí por separado ítems y usuarios fríos.

## 📖 Definiciones y características

- **Weighted**: combinar scores por suma ponderada. `score = α × CF + (1-α) × CB`. `α` se tunea con validación.
- **Switching**: elegir uno u otro según contexto. Ej: cold-start (user nuevo) → content; usuario maduro → CF.
- **Mixed**: presentar resultados de ambos en la misma página (ej: carousel "porque te gustó X" + carousel "popular ahora").
- **Feature combination**: agregar señales CF (ratings) como features a un modelo content-based, o viceversa.
- **Cascade**: primero filtra con un modelo (e.g. CF top-100), después re-rankea con otro (e.g. content-based fine-grained).
- **Feature augmentation**: usar el output de un modelo (e.g. cluster CF del user) como feature de otro.
- **Meta-level**: el modelo aprendido por un recomendador es la entrada del otro (ej: el CF opera sobre perfiles generados por el content-based).
- **LightFM**: librería que aprende **un único embedding por user/item** combinando CF + content features. Funciona en pure CF, pure content, o hybrid.
- **Two-tower architecture**: red neuronal con dos encoders (user tower + item tower), ambos producen embeddings que se combinan via dot product. SOTA moderno para retrieval.

## 📂 Dataset / recursos

- **Dataset**: MovieLens 100K con `u.item` que tiene géneros (19 binarios).
- Librerías: `lightfm>=1.17`, `scipy.sparse`, `pandas`.

## 🧪 Ejercicios

1. **Weighted hybrid manual**: tomar scores de Clase 217 (ALS) y Clase 218 (content-based). Combinar `score = α × cf + (1-α) × cb` para `α ∈ {0, 0.25, 0.5, 0.75, 1}`. Reportar NDCG@10 para cada `α`.
2. **Switching por user**: si `interactions(u) < 5`: usar content; si no: usar CF. Comparar contra weighted para users en distintos segmentos (new/mature).
3. **LightFM hybrid**: entrenar `LightFM(loss='warp')` con `item_features` (géneros) y `user_features` (demographics). Comparar NDCG vs pure CF (sin features).
4. **Cold-start eval**: held-out incluye items nuevos (no en train) y users nuevos (sin ratings). Comparar pure CF (~0%), pure content (~OK), LightFM hybrid (~mejor).
5. **Cascade**: top-100 con CF, re-rankear top-10 con content (boost a items con descripción similar al historial del user).

## 📝 Homework verificable

Notebook con:

1. 4 modelos sobre MovieLens 100K:
   - Pure CF (implicit ALS).
   - Pure content-based (sentence-transformers).
   - Weighted hybrid (`α` tunado).
   - LightFM hybrid (con item features).
2. Tabla comparativa: NDCG@10, recall@10, coverage, diversity, tiempo train, tiempo predict.
3. Análisis por segmento: cold-start users (≤3 ratings), warm users (≥20). ¿Cuál gana en cada?
4. Curva `α` vs NDCG@10 para weighted hybrid.
5. Documentación: arquitectura recomendada para 3 casos: e-commerce, streaming, news.

**Criterio de aceptación**: weighted hybrid o LightFM gana sobre pure CF en al menos uno de los segmentos; el `α` óptimo está justificado con números; las recomendaciones por arquitectura son sensatas.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Weighted hybrid no mejora sobre CF | `α` no tuneado, o scores en escalas distintas. **Fix**: normalizar a `[0,1]` con MinMax o softmax antes de combinar; tunear `α` por validación. |
| LightFM peor que pure CF | Item features con poca info (e.g. 19 géneros para 10K movies — bajo signal). **Fix**: features más ricos (descripciones), o quedate con pure CF. |
| Switching tiene "jump" entre user con 4 vs 5 ratings | Discontinuidad. **Fix**: weighted con `α(n) = sigmoid((n - 5) / 2)` — transición suave. |
| Cold-start eval reporta ~0 para CF | Esperado. **Fix**: ese es el punto del ejercicio — content/hybrid se justifica acá. |
| LightFM `WARP loss` muy lento | `WARP` muestrea negativos hasta encontrar una violación (hasta `max_sampled`), y cada vez le cuesta más. **Fix**: `loss='bpr'` (más rápido), bajar `max_sampled` o subir `num_threads`. |
| Mismas recomendaciones para todos los users (hybrid) | Probablemente `α=0` o `α=1` colapsa todo. **Fix**: chequeá la curva de `α`. |

## ❓ Preguntas frecuentes

**❓ ¿Qué hybrid pattern elegir?**

Empezá con **weighted** o **switching** — son los más simples e interpretables. **LightFM** si tenés features ricos. **Two-tower deep** solo si tenés equipo ML + escala que lo justifique.

**❓ ¿LightFM sigue siendo relevante en 2026?**

Sí para datasets pequeños/medianos con features. Para grandes escalas: two-tower (TF Recommenders, recsys-pytorch). Pero LightFM es el sweet spot "complejidad-calidad" para casos chicos-medianos.

**❓ ¿Cómo tuneo `α`?**

(1) Grid search con validation NDCG@10. (2) Bayesian opt si tenés más hiperparámetros. (3) Por segmento (cold-start users → α bajo, mature → α alto). (4) Online via contextual bandit (avanzado).

**❓ ¿Mixed (carousels) cuenta como hybrid?**

Sí — es el patrón más usado en producción real. Spotify/Netflix muestran múltiples carousels con distintas estrategias ("porque viste X", "popular en tu país", "nuevos lanzamientos"). Cada carousel es un recomendador distinto; el "hybrid" es la **página final**.

**❓ ¿Cuándo NO usar hybrid?**

Si: (1) tu dataset es 100% interactions sin features útiles → pure CF. (2) Tus items no tienen historial pero tenés metadata rica → pure content. (3) Sos un startup con 1 ML eng → empezá simple, sumá hybrid cuando duela.

**❓ ¿Two-tower vs LightFM?**

Two-tower (TF Recommenders, PyTorch) escala mejor + permite features más complejos (text embeddings, image embeddings). LightFM es matriz factorization + lineal sobre features. Para 2026 SOTA: two-tower. Para empezar: LightFM.

## 🔗 Referencias

- Burke, R. *Hybrid Recommender Systems: Survey and Experiments* (UMUAI 2002) — los 7 patrones canónicos.
- Kula, M. *Metadata Embeddings for User and Item Cold-start Recommendations* (DLRS 2015) — LightFM paper.
- [LightFM docs](https://making.lyst.com/lightfm/docs/home.html).
- [TensorFlow Recommenders](https://www.tensorflow.org/recommenders) — two-tower moderno.
- Aggarwal **cap. 6** — *Ensemble-Based and Hybrid Recommender Systems*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-219-recomendadores-hibridos-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-219-recomendadores-hibridos-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 220 — Métricas: MAP@k, NDCG, recall@k](../220-metricas-map-k-ndcg-recall-k/README.md)
