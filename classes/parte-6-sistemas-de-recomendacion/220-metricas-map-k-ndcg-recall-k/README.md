# Clase 220 — Métricas: MAP@k, NDCG, recall@k

> Parte: **6 — Sistemas de Recomendación** · Fuente: Aggarwal **cap. 7** + Järvelin & Kekäläinen, [*Cumulated Gain-Based Evaluation of IR Techniques*](https://dl.acm.org/doi/10.1145/582415.582418) (TOIS 2002 — NDCG paper). ⏱️ Duración estimada: **70 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Evaluar recomendadores con las **métricas correctas**: NO accuracy ni RMSE de rating (irrelevante para top-N). Sí **recall@k** (¿cuántos relevantes recuperaste en top-k?), **precision@k** (¿qué % del top-k es relevante?), **MAP@k** (precision promedio sensible al ranking), **NDCG@k** (gain descontado por posición). Decidir qué métrica reportar según objetivo de negocio.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Calcular **precision@k**, **recall@k**, **F1@k**, **hit rate** desde cero.
- Calcular **MAP@k** (Mean Average Precision) y entender por qué sensible al ranking dentro del top-k.
- Calcular **NDCG@k** (Normalized Discounted Cumulative Gain) y entender el descuento logarítmico.
- Diseñar el split correcto: **leave-one-out** por user vs **temporal split** vs **random**.
- Decidir métrica según objetivo: recall (catálogo grande, descubrimiento) vs NDCG (orden importa) vs MAP (búsqueda).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Por qué NO usar RMSE de rating | Top-N no usa el rating predicho — usa el rank. |
| 2 | Precision@k vs recall@k | Trade-off; recall importa más con catálogos grandes. |
| 3 | MAP@k: precision promediada por posición | Sensible a poner relevantes ARRIBA del top-k. |
| 4 | NDCG@k con descuento `log2(i+1)` | El relevante en posición 1 vale más que en posición 10. |
| 5 | Leave-one-out vs temporal split | Temporal evita data leakage en RS de tiempo real. |
| 6 | Coverage + diversity (beyond accuracy) | Métricas de "salud" del catálogo. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Relevante | Ítem que de verdad le interesó al usuario en test. |
| `@k` | Se miran solo las primeras `k` posiciones. |
| Precision | Qué parte de la lista sirve. |
| Recall | Qué parte de lo relevante apareció. |
| AP / MAP | Premia que los aciertos estén arriba; MAP es su promedio. |
| NDCG | Ganancia descontada por posición, comparada con la ideal. |

**Recorrido de la lección:** el problema → la idea → las métricas a mano → en código → el orden importa → comparar modelos → diagnóstico → práctica.

### 1. El problema

Un recomendador entrega una lista corta. El error al predecir una nota no dice si esa lista es buena: lo que importa es **qué** quedó arriba y **en qué orden**.

### 2. La intuición

Pensá en una página de resultados. Un acierto en el primer lugar se ve seguro; uno en el décimo, quizá no. Cada métrica castiga distinto esa distancia.

![Dos listas con los mismos aciertos en posiciones distintas](img/dos-listas.svg)

### 3. Todo a mano

El usuario tiene **3** ítems relevantes. La lista de 5 es `[1, 0, 1, 0, 0]` (1 = acierto).

- **Precision@5** = `2 / 5 = 0.4`
- **Recall@5** = `2 / 3 = 0.667`
- **F1@5** = `2·0.4·0.667 / (0.4 + 0.667) = 0.5`
- **Hit rate@5** = 1, porque hay al menos un acierto.
- **AP@5:** precision en cada posición acertada: `1/1` y `2/3`. Suma `1.667`; dividida por `min(k, relevantes) = 3` da `0.556`.
- **DCG@5** = `1/log2(2) + 1/log2(4) = 1 + 0.5 = 1.5`
- **IDCG@5** (los 3 relevantes arriba) = `1 + 0.631 + 0.5 = 2.131`
- **NDCG@5** = `1.5 / 2.131 = 0.704`

Sobre el denominador de AP: algunas implementaciones dividen por la cantidad total de relevantes y otras por `min(k, relevantes)`. Coinciden cuando los relevantes no superan `k`. Declará cuál usás.

### 4. En código

```python
import numpy as np

def metricas(lista, n_rel, k):
    r = np.asarray(lista[:k], dtype=float)
    pos = np.arange(1, len(r) + 1)
    precision = r.sum() / k
    recall = r.sum() / n_rel
    f1 = 0.0 if r.sum() == 0 else 2 * precision * recall / (precision + recall)
    ap = (np.cumsum(r) / pos * r).sum() / min(k, n_rel)
    dcg = (r / np.log2(pos + 1)).sum()
    idcg = (1 / np.log2(np.arange(2, min(k, n_rel) + 2))).sum()
    return {"precision": precision, "recall": recall, "f1": f1,
            "hit": float(r.sum() > 0), "ap": ap, "ndcg": dcg / idcg}

for nombre, valor in metricas([1, 0, 1, 0, 0], n_rel=3, k=5).items():
    print(f"{nombre:9s} {valor:.3f}")
```

Conviene contrastar con una implementación independiente. `ndcg_score` recibe la relevancia de **todos** los ítems y los puntajes que los ordenan:

```python
from sklearn.metrics import ndcg_score

relevancia = np.array([[1, 0, 1, 0, 0, 1]])      # el sexto ítem quedó fuera del top-5
puntajes = np.array([[6, 5, 4, 3, 2, 1]])
print(round(float(ndcg_score(relevancia, puntajes, k=5)), 3))
```

Da `0.704`, igual que a mano.

### 5. El orden importa, y no para todas

```python
for lista in ([1, 1, 0, 0, 0], [0, 0, 0, 1, 1]):
    m = metricas(lista, n_rel=2, k=5)
    print(lista, {n: round(float(m[n]), 3) for n in ("precision", "recall", "ap", "ndcg")})
```

Las dos listas tienen precision `0.4` y recall `1.0`. La que acierta arriba tiene AP y NDCG de `1.0`; la otra, AP `0.325` y NDCG `0.501`. Con relevancia binaria MAP y NDCG suelen ordenar parecido los modelos, pero **no son equivalentes**: descuentan las posiciones de forma distinta.

![Peso de un único acierto según su posición, para NDCG y para AP](img/descuento.svg)

### 6. Comparar dos recomendadores

Ahora promediamos sobre usuarios y agregamos **coverage** (fracción del catálogo que llega a recomendarse). Con un solo ítem escondido, recall@10 es igual a hit rate.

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

def informe(scores, k=10):
    s = np.where(R > 0, -np.inf, scores)
    top = np.argsort(-s, axis=1, kind="stable")[:, :k]
    filas = [metricas((top[u] == test[u]).astype(int), 1, k) for u in range(len(R))]
    medias = {n: round(float(np.mean([f[n] for f in filas])), 3)
              for n in ("recall", "ap", "ndcg")}
    medias["coverage"] = len(np.unique(top)) / R.shape[1]
    return medias

S = cosine_similarity(R.T)
np.fill_diagonal(S, 0)
print("popularidad", informe(np.tile(R.sum(0), (300, 1))))
print("item-based ", informe(R @ S))
```

| Modelo | Recall@10 | MAP@10 | NDCG@10 | Coverage |
|---|---|---|---|---|
| Popularidad | 0.243 | 0.101 | 0.134 | 0.18 |
| Item-based | 0.430 | 0.177 | 0.235 | 0.94 |

Item-based gana en las cuatro columnas. La popularidad cubre poco catálogo porque casi todos ven la misma lista. Coverage alto por sí solo no es mérito: una lista al azar también lo tendría.

**Split.** Acá el ítem escondido se sorteó sin fechas. Con datos con tiempo, separá por fecha: entrenar con el futuro infla los números.

### 7. Diagnóstico y qué sigue

1. **¿NDCG mayor que 1?** El IDCG está mal calculado.
2. **¿Métricas enormes?** Buscá fuga: test dentro de train.
3. **¿Dos modelos casi empatados?** Mirá la variación entre usuarios antes de declarar un ganador.

Las métricas offline son una aproximación; la decisión final suele necesitar un experimento online. Y para quien no tiene historial hace falta otra estrategia: la **clase 221**.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con 10 relevantes y `k = 5`, ¿cuál es el recall@5 máximo?
2. Un único relevante en posición 3: ¿cuánto vale NDCG?
3. ¿Y su AP?
4. ¿Por qué excluir del top lo ya visto en entrenamiento?

**Respuestas**

1. `5 / 10 = 0.5`.
2. `1 / log2(4) = 0.5`.
3. `1 / 3`.
4. Porque ocupa posiciones que no pueden contar como acierto en test.

### Ideas para llevarte

- Para listas, medí ranking, no error de nota.
- Precision y recall ignoran el orden; AP y NDCG no.
- Documentá `k`, el denominador de AP y el split.
- Acompañá el acierto con coverage y diversidad.

## 📖 Definiciones y características

- **Recall@k**: `|relevantes ∩ top-k| / |relevantes totales|`. Pregunta: "¿qué % de lo que el user quiere mostré?". Ideal con catálogo grande.
- **Precision@k**: `|relevantes ∩ top-k| / k`. Pregunta: "¿qué % del top-k es relevante?". Ideal cuando el usuario consume pocos (top-5).
- **F1@k**: armónico de precision y recall.
- **Hit rate@k**: 1 si al menos 1 relevante en top-k, 0 si no. Más simple, popular en deep recsys research.
- **AP@k** (Average Precision): `Σ_i (precision@i × rel(i)) / |relevantes|` para `i ∈ [1, k]`. Penaliza relevantes en posiciones bajas.
- **MAP@k** (Mean AP): promedio de AP@k sobre todos los users.
- **DCG@k** (Discounted Cumulative Gain): `Σ_i rel(i) / log2(i+1)`. Posiciones bajas valen menos.
- **NDCG@k**: `DCG@k / iDCG@k` donde iDCG es el máximo posible. Normaliza a [0, 1].
- **Coverage** (catalog coverage): `|items recomendados al menos 1 vez en N users| / |items totales|`.
- **Diversity** (intra-list): `1 - avg(sim(i, j))` entre pares en la lista. Alto = recomendaciones diversas.

## 📂 Dataset / recursos

- **Dataset**: MovieLens 100K.
- Librerías: numpy puro (las métricas son fáciles), opcional `recmetrics`.

## 🧪 Ejercicios

1. **Implementar precision@k, recall@k**: dadas listas `[1, 0, 0, 1, 0]` (relevancia) y `k=5`, calcular. Verificar contra `recmetrics` u otra librería.
2. **MAP@k**: implementar AP@k. Mostrar diferencia con precision@k: AP penaliza tener los relevantes al final.
3. **NDCG@k**: implementar DCG y iDCG. Mostrar caso donde recall@k es igual pero NDCG distinto porque el orden cambia.
4. **Leave-one-out por user**: para cada user con ≥5 ratings, dejar el último (cronológico o random) para test, resto para train. Evaluar.
5. **Coverage y diversity**: para 1000 users, ¿qué % del catálogo fue recomendado? Diversidad media intra-list (cosine entre items recomendados).

## 📝 Homework verificable

Notebook con:

1. Implementación de 6 métricas: recall@10, precision@10, F1@10, MAP@10, NDCG@10, hit rate@10. Validar contra librería.
2. Aplicar a 4 modelos (kNN, ALS, content, hybrid de Clases 216-219). Tabla comparativa.
3. Análisis: ¿qué métrica decidiría cuál modelo gana? Discutir.
4. Beyond accuracy: coverage, diversity, novelty (1 - popularity rank promedio). ¿Algún modelo gana en accuracy pero pierde en diversity?
5. **Temporal split**: si tu dataset tiene timestamps, hacer split por fecha (no por ratio). Comparar con random split. Discutir por qué temporal es más realista.

**Criterio de aceptación**: las 6 métricas coinciden con `recmetrics` ±1e-6; la elección de "mejor modelo" depende de la métrica; el estudiante justifica una arquitectura con métricas de negocio.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| MAP@k diferente a la librería | Diferencias de convención: ¿dividís por `min(k, n_rel)` o por `n_rel`? **Fix**: documentar la convención y ser consistente. |
| NDCG@k > 1 | Bug: estás computando DCG sin normalizar por iDCG. **Fix**: chequear formula. |
| Recall=0.0 cuando esperaba algo | Probablemente recomendaste items que ya estaban en train. **Fix**: excluir train interactions del top-k. |
| RMSE alto pero recall@10 alto | Esperado en implicit. RMSE no importa para top-N. **Fix**: dejar de reportar RMSE en context implicit. |
| Random split en dataset temporal → métricas optimistas | Data leakage: train tiene futuro vs test. **Fix**: temporal split estricto. |
| Coverage 100% → "óptimo" | Coverage 100% probablemente significa recomendaciones random. **Fix**: balancear con NDCG; ambos deben ser buenos. |
| Diversity alta pero NDCG bajo | El modelo está recomendando cosas random. **Fix**: trade-off explícito (MMR — Maximal Marginal Relevance). |

## ❓ Preguntas frecuentes

**❓ ¿Qué métrica reportar?**

Casi siempre: **NDCG@k** + **recall@k** + **coverage**. NDCG mide calidad del ranking, recall mide cobertura del relevante, coverage mide salud del catálogo. Si tu UI muestra top-5: `k=5`. Top-20: `k=20`.

**❓ ¿MAP o NDCG?**

NDCG es más expresivo (acepta relevancia graduada: rating 5 > rating 3). MAP solo binario. En implicit feedback (binario) suelen ordenar parecido los modelos, pero no son equivalentes. **Default**: NDCG.

**❓ ¿RMSE alguna vez sirve?**

Sí, en sistemas de **rating prediction** donde el rating predicho se muestra al usuario (ej. las estrellas predichas). Si solo mostrás top-N: NO usar RMSE.

**❓ ¿Leave-one-out o random split?**

LOO por user es estándar en RS papers — emula la situación "predecir el próximo item". Random split puede sesgar (data leakage si hay temporalidad). Para producción real: **temporal split** (train con datos hasta T-7d, test con T-7d a T-0d).

**❓ ¿Cómo manejo cold-start en evaluación?**

(1) Reportar métricas por segmento (cold vs warm users; new vs popular items). (2) En "all", incluir cold-start (es honesto, aunque baje promedio). (3) NO excluir cold-start users — el sistema real los tiene.

**❓ ¿Online metrics vs offline?**

Las offline (NDCG, recall) son proxies. **Online** (CTR, conversion, watch time, retention) son la verdad. La correlación offline-online suele ser positiva pero no perfecta. En producción: A/B test (Clase 204).

## 🔗 Referencias

- Aggarwal *Recommender Systems: The Textbook* (Springer, 2016), **cap. 7** — *Evaluating Recommender Systems*.
- Järvelin, K. & Kekäläinen, J. *Cumulated Gain-Based Evaluation of IR Techniques* (ACM TOIS 2002) — paper original de NDCG.
- [`recmetrics`](https://github.com/statisticianinstilettos/recmetrics) — libreria con todas implementadas.
- *Beyond accuracy: evaluating recommender systems by coverage and serendipity* (Ge et al., RecSys 2010).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-220-metricas-map-k-ndcg-recall-k-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-220-metricas-map-k-ndcg-recall-k-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 221 — Cold-start problem](../221-cold-start-problem/README.md)
