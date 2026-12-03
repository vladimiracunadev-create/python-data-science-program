# Clase 222 — Librerías: LightFM, Implicit, Surprise

> Parte: **6 — Sistemas de Recomendación** · Fuente: docs oficiales [Surprise](https://surprise.readthedocs.io/) + [LightFM](https://making.lyst.com/lightfm/docs/home.html) + [Implicit](https://implicit.readthedocs.io/) + [TensorFlow Recommenders](https://www.tensorflow.org/recommenders). ⏱️ Duración estimada: **70 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Conocer las **librerías de recomendación que vas a usar en la vida real** sin tener que reimplementar lo de Clases 216-221. Decidir cuál usar según: tipo de feedback (explicit/implicit), tamaño del dataset, features disponibles, integración con stack.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Usar **Surprise** para algoritmos clásicos explicit (KNNBasic, SVD, SVD++, NMF, Co-Clustering) con API tipo sklearn.
- Usar **Implicit** para ALS implicit, BPR, Logistic MF — la opción más rápida en Python para datasets grandes.
- Usar **LightFM** cuando tenés features (Clase 219 hybrid).
- Conocer **TensorFlow Recommenders** y **Spotlight (PyTorch)** para arquitecturas deep (two-tower, sequential).
- Decidir librería según: explicit vs implicit, escala, features, deployment target.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Surprise: explicit, didáctica | Empezar a aprender RS. |
| 2 | Implicit: ALS/BPR Cython | El caballo de batalla en producción. |
| 3 | LightFM: CF + features | Hybrid built-in. |
| 4 | TF Recommenders + Spotlight | Deep RS (two-tower, BERT4Rec). |
| 5 | Spark `pyspark.ml.recommendation.ALS` | Cuando el dataset es TB. |
| 6 | Vector DBs (FAISS, Milvus, Pinecone) | Serving de embeddings a escala. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Explícito | El usuario pone una nota. |
| Implícito | Solo se observa su conducta. |
| Loss | Qué intenta minimizar el entrenamiento. |
| BPR | Pide que lo visto puntúe más que algo no visto. |
| Retrieval | Buscar rápido los candidatos de un catálogo grande. |
| Índice aproximado | Revisa una parte del catálogo a cambio de velocidad. |

**Recorrido de la lección:** el problema → mapa de librerías → qué hace BPR a mano → BPR en NumPy → búsqueda aproximada → cómo elegir → práctica.

### 1. El problema

Ya conocés los algoritmos. Una librería te ahorra implementarlos de forma eficiente, pero si no sabés qué optimiza cada una, la elección es a ciegas.

### 2. La intuición

Son herramientas de un taller: todas «recomiendan», pero cada una está hecha para un tipo de material.

![Mapa para elegir librería según el tipo de dato y la existencia de atributos](img/mapa-librerias.svg)

| Necesidad | Herramienta | Mecanismo visto en |
|---|---|---|
| Notas explícitas, aprender | `surprise` | Clases 216 y 217 |
| Implícito, volumen | `implicit` | Clase 217 |
| Implícito con atributos | `lightfm` | Clase 219 |
| Buscar vectores parecidos | `faiss` | Clase 218 |

Antes de adoptar una, mirá la fecha de su última versión y si instala en tu versión de Python: no todas las librerías de recomendación se mantienen al mismo ritmo.

### 3. BPR a mano

Para un usuario, tomamos un ítem visto `i` y uno no visto `j`. Si hoy `puntaje_i = 0.2` y `puntaje_j = 0.5`, la diferencia es `x = −0.3`: el orden está mal. BPR maximiza `ln σ(x)`, donde `σ` es la sigmoide. El tamaño de la corrección es `1 − σ(x) = σ(0.3) = 0.574`. Si `x` fuera `+3`, la corrección sería `0.047`: casi no hay nada que arreglar.

### 4. BPR en NumPy

No tenemos las librerías instaladas, así que escribimos el núcleo con SGD sobre datos sintéticos (300 usuarios, 100 ítems, 5 temas ocultos, un ítem escondido por usuario).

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

rng = np.random.default_rng(0)
P = rng.normal(0, 0.1, (300, 5))
Q = rng.normal(0, 0.1, (100, 5))
usuarios, vistos = np.nonzero(R)

print("antes:", round(float(hit_rate(P @ Q.T, R, test)), 3))
for epoca in range(1, 31):
    for t in rng.permutation(len(usuarios)):
        u, i = usuarios[t], vistos[t]
        j = rng.integers(100)
        while R[u, j]:                       # j debe ser un ítem no visto
            j = rng.integers(100)
        pu = P[u].copy()
        dif = Q[i] - Q[j]
        g = 1 / (1 + np.exp(pu @ dif))       # 1 - sigmoide(x)
        P[u] += 0.05 * (g * dif - 0.02 * P[u])
        Q[i] += 0.05 * (g * pu - 0.02 * Q[i])
        Q[j] += 0.05 * (-g * pu - 0.02 * Q[j])
    if epoca in (5, 10, 20, 30):
        print(epoca, round(float(hit_rate(P @ Q.T, R, test)), 3))
```

Arranca en `0.097` (azar) y llega a `0.14` en la época 5, `0.273` en la 10, `0.353` en la 20 y `0.373` en la 30. Supera a la popularidad (`0.243`) y queda debajo del ALS de la clase 217 con `k = 5` (`0.44`). No es un veredicto sobre BPR: no ajustamos paso, regularización ni épocas, y para hacerlo habría que usar validación.

![Hit rate de BPR por época frente a popularidad](img/bpr-epocas.svg)

La API equivalente en cada librería (bloques sin ejecutar):

```text
from implicit.bpr import BayesianPersonalizedRanking
model = BayesianPersonalizedRanking(factors=64)
model.fit(R_usuarios_items)

from surprise import SVD, Dataset
from surprise.model_selection import cross_validate
cross_validate(SVD(), Dataset.load_builtin("ml-100k"), measures=["RMSE"], cv=5)

from lightfm import LightFM
LightFM(loss="warp").fit(interacciones, item_features=atributos)
```

El ejemplo de `surprise` informa error de nota (RMSE), que no se compara con un hit rate. Además, `load_builtin` descarga los datos la primera vez.

### 5. Búsqueda aproximada

Un índice **plano** compara contra todos. Un índice **IVF** agrupa los vectores y solo revisa los `nprobe` grupos más cercanos a la consulta:

```python
from sklearn.cluster import KMeans

rng = np.random.default_rng(0)
centros = rng.standard_normal((50, 32))
E = centros[rng.integers(0, 50, 20_000)] + rng.standard_normal((20_000, 32))
E /= np.linalg.norm(E, axis=1, keepdims=True)
consultas = E[rng.choice(20_000, 100, replace=False)]

grupos = KMeans(n_clusters=100, n_init=1, random_state=0).fit(E)
cent, etiqueta = grupos.cluster_centers_, grupos.labels_
exacto = np.argsort(-(consultas @ E.T), axis=1)[:, :10]

for nprobe in [1, 5, 20, 100]:
    hallados, revisados = 0, 0
    for q, verdad in zip(consultas, exacto):
        cerca = np.argsort(-(cent @ q))[:nprobe]
        cand = np.flatnonzero(np.isin(etiqueta, cerca))
        top = cand[np.argsort(-(E[cand] @ q))[:10]]
        hallados += len(set(top) & set(verdad))
        revisados += len(cand)
    print(nprobe, hallados / 1000, round(revisados / 100 / len(E), 3))
```

Mirando 1 grupo se revisa el 1,1 % del catálogo y se recupera el `0.696` de los vecinos reales. Con 5 grupos se revisa el 4,9 % y se llega a `0.993`; con 20, el 20 % y `0.999`; con 100 es la búsqueda exacta. Estos datos tienen grupos claros: con vectores sin estructura la ganancia es menor.

![Recall del índice aproximado según la cantidad de grupos revisados](img/ivf.svg)

`IndexIVFFlat` guarda los vectores completos: acelera la búsqueda, pero **no ahorra memoria**. Para comprimir se usa cuantización por productos (`IndexIVFPQ`).

### 6. Diagnóstico, cuándo usarlo y qué sigue

1. **¿Métricas absurdas con una librería?** Revisá si espera usuarios × ítems o al revés, según la versión.
2. **¿Peor que popularidad?** Probá el pipeline en un caso sintético antes de ajustar hiperparámetros.
3. **¿La búsqueda aproximada pierde resultados?** Subí `nprobe` y medí contra la búsqueda exacta.

Una librería no decide el split, las métricas ni el cold-start: eso sigue siendo tuyo. Con esto cerrás la parte 6; la **clase 223** abre la parte 7 con los sesgos, que en recomendadores pueden empezar por la popularidad.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. En BPR, ¿qué corrección aplica un par con `x = 0`?
2. ¿Qué librería probarías primero con atributos de ítem y feedback implícito?
3. Con `nprobe` igual a la cantidad de grupos, ¿qué recall obtiene IVF?
4. ¿Por qué no comparar el RMSE de una librería con el NDCG de otra?

**Respuestas**

1. `1 − σ(0) = 0.5`.
2. `lightfm`.
3. 1.0: revisa todo, igual que el índice plano.
4. Miden cosas distintas; hay que usar el mismo split y la misma métrica.

### Ideas para llevarte

- Elegí la librería por el tipo de dato y la loss.
- BPR aprende a ordenar pares, no a predecir notas.
- La búsqueda aproximada cambia exactitud por velocidad, y se mide.
- Compará con el mismo split, las mismas métricas y un baseline.

## 📖 Definiciones y características

- **Surprise**: librería didáctica, API tipo sklearn. Maneja explicit feedback con KNN, SVD, NMF, etc. **Bueno para aprender, lento para grandes datasets**.
- **Implicit** (Ben Frederickson): Cython + multi-thread. ALS implicit (Hu et al.), BPR (Bayesian Personalized Ranking), Logistic MF. **Default para CF en producción Python**.
- **LightFM** (Lyst): factorización con features. Loss WARP / BPR / Logistic. **El sweet spot para hybrid con metadata**.
- **TensorFlow Recommenders** (TFRS): API alto-nivel sobre TF/Keras para two-tower, ranking, retrieval. **SOTA para deep RS, requiere setup TF**.
- **Spotlight** (Maciej Kula): PyTorch library para sequential + factorización. **Para experimentos research**.
- **Spark ML ALS**: distribuido, escala a billones de interactions. **Cuando el dataset no entra en single machine**.
- **Vector DB**: para servir embeddings. FAISS (in-process), Milvus (open-source server), Pinecone/Qdrant/Weaviate (managed). Permiten `recommend(user_emb, top_k=10)` en <10 ms con M items.

## 📂 Dataset / recursos

- **Dataset**: MovieLens 100K y 1M.
- Librerías: `scikit-surprise`, `implicit>=0.7`, `lightfm>=1.17`, opcional `tensorflow-recommenders`.

## 🧪 Ejercicios

1. **Surprise SVD**: `from surprise import SVD, Dataset; data = Dataset.load_builtin('ml-100k'); algo = SVD(); cross_validate(algo, data, measures=['RMSE','MAE'], cv=5)`. Reportar RMSE.
2. **Implicit ALS**: `model = implicit.als.AlternatingLeastSquares(factors=64, regularization=0.05, iterations=20)`. `model.fit(R_sparse * 40)`. `recommend(user_id, R[user_id], N=10)`.
3. **Implicit BPR**: mismo modelo pero `implicit.bpr.BayesianPersonalizedRanking(factors=64)`. Comparar NDCG vs ALS.
4. **LightFM**: `LightFM(loss='warp', no_components=32)`. Con item features (géneros). Comparar pure CF vs hybrid.
5. **Benchmarking**: mismo dataset, mismo split, las 4 librerías. Tabla con NDCG@10, recall@10, tiempo entrenamiento, tiempo predict.

## 📝 Homework verificable

Notebook con:

1. Comparativa rigurosa sobre MovieLens 1M:
   - Surprise SVD
   - Implicit ALS
   - Implicit BPR
   - LightFM WARP (con features)
2. Mismo train/test split temporal. Mismas métricas (Clase 220).
3. Tabla: NDCG@10, recall@10, coverage, tiempo train (s), tiempo predict (ms/user), RAM peak.
4. Recomendaciones por caso de uso (decisión justificada):
   - "Quiero algo simple para aprender" → Surprise.
   - "Quiero performance en producción Python para 10M users" → Implicit.
   - "Tengo features ricos y dataset chico-medio" → LightFM.
   - "Tengo equipo ML serio y quiero SOTA" → TF Recommenders / two-tower.
5. Bonus: deploy del mejor modelo como servicio FastAPI (Clase 199) con FAISS para retrieval rápido.

**Criterio de aceptación**: 4 modelos entrenan limpio, NDCG@10 reportado correctamente, la tabla permite decidir cuál usar por caso.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Surprise lentísimo sobre 1M+ | Surprise está pensado para didáctico. **Fix**: migrar a Implicit o LightFM. |
| `implicit` warning OpenBLAS threads | Conflict entre BLAS threading y OpenMP threading. **Fix**: `os.environ['OPENBLAS_NUM_THREADS']='1'` antes del import. |
| LightFM WARP muy lento | WARP es O(samples) por epoch. **Fix**: `loss='bpr'` o `loss='logistic'`. Reducir epochs. |
| TFRS requiere graph mode + estructura complicada | Curva de aprendizaje fuerte. **Fix**: empezar con tutoriales oficiales `MovielensRetrievalModel`. |
| FAISS index demasiado grande para RAM | `IndexFlatIP` guarda todo en RAM. **Fix**: `IndexIVFPQ` (cuantización). `IndexIVFFlat` y `IndexHNSWFlat` aceleran, pero no reducen memoria. |
| Score implicit ALS no es probabilidad | Es un score, no proba. **Fix**: para servir como "rating" 0-1 → sigmoide o rank-normalize. |

## ❓ Preguntas frecuentes

**❓ ¿Cuál instalo primero?**

**Implicit** para CF moderno (90% de los casos). **LightFM** si tenés features. **Surprise** solo para aprender el ABC.

**❓ ¿Implicit y LightFM compiten o se complementan?**

Compiten. Implicit es CF puro (más rápido, más simple). LightFM es CF + features (más flexible). Si no tenés features útiles: Implicit gana. Si tenés metadata rica: LightFM.

**❓ ¿TF Recommenders vale la pena?**

Sí cuando: (1) Dataset >100M interactions. (2) Necesitás features complejos (text embeddings, image embeddings). (3) Tu stack ya es TF. (4) Querés sequential / session-based RS (BERT4Rec, SASRec). Para casos chicos: overkill.

**❓ ¿Cómo sirvo embeddings en producción?**

(1) Pre-computar `item_factors` offline. (2) Indexar con **FAISS** (in-process) o **Milvus/Pinecone** (managed). (3) En request: computar `user_emb` (rápido o desde cache) → `index.search(user_emb, k=10)` → top-N items. Latencia: <10 ms para millones de items con HNSW.

**❓ ¿Reentrenamiento — cada cuánto?**

Para CF: diario o semanal típicamente. Para deep RS con features estáticos: semanal-mensual. Para sequential: continuous training. Ver Clase 203.

**❓ ¿RecBole, Cornac, Spotlight?**

Frameworks de research, mucho catálogo de algoritmos. Útiles para **comparar 20 modelos en paper**. Para producción: empezás con uno (Implicit/LightFM) y lo customizás.

## 🔗 Referencias

- [Surprise docs](https://surprise.readthedocs.io/).
- [Implicit docs](https://implicit.readthedocs.io/) + [GitHub](https://github.com/benfred/implicit).
- [LightFM docs](https://making.lyst.com/lightfm/docs/home.html).
- [TensorFlow Recommenders](https://www.tensorflow.org/recommenders) — two-tower + ranking.
- [FAISS docs](https://github.com/facebookresearch/faiss) — vector similarity search.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-222-librerias-lightfm-implicit-surprise-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-222-librerias-lightfm-implicit-surprise-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 223 — Tipos de sesgo algorítmico y orígenes](../../parte-7-etica-fairness-privacidad/223-tipos-de-sesgo-algoritmico-y-origenes/README.md)

> 🎉 **Fin de la Parte 6 — Sistemas de Recomendación**. Tenés CF (216-217) + content (218) + híbridos (219) + métricas (220) + cold-start (221) + ecosistema de librerías (222). Parte 7 cierra el ciclo con **ética, fairness, privacidad** — qué hacer cuando tus recomendaciones afectan vidas reales.
