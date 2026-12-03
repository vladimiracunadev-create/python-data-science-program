# Clase 216 — Filtrado colaborativo: user-based e item-based

> Parte: **6 — Sistemas de Recomendación** · Fuente: Aggarwal, *Recommender Systems: The Textbook* (Springer, 2016) **cap. 2** + Linden, Smith, York (Amazon, 2003) [*Item-to-Item Collaborative Filtering*](https://www.cs.umd.edu/~samir/498/Amazon-Recommendations.pdf). ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Construir el recomendador más antiguo y todavía usado: **filtrado colaborativo basado en vecinos** (kNN). Calcular similitudes user-user e item-item sobre una **matriz usuario-item dispersa**, generar top-N recomendaciones, y entender por qué Amazon publicó en 2003 que **item-based gana a user-based en escala** (computar similitudes item-item es offline y estable).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Representar las interacciones usuario-item en una **`scipy.sparse.csr_matrix`** (típicamente >99% sparse).
- Calcular similitud **coseno**, **Pearson** y **Jaccard** entre filas (users) o columnas (items).
- Generar top-N recomendaciones user-based: `predicted_rating = Σ sim(u, v) * rating(v, i) / Σ sim(u, v)`.
- Generar top-N recomendaciones item-based: `score(u, i) = Σ sim(i, j) * interaction(u, j)`.
- Reconocer límites: sparsity → similitudes ruidosas; cold-start → items/users nuevos sin recomendaciones (Clase 221).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Matriz usuario-item: dense vs sparse | 1M users × 100K items → 100B celdas; 99.9% son 0. |
| 2 | Similitud coseno, Pearson, Jaccard | La elección define qué entiende el modelo por "parecido". |
| 3 | User-based kNN | Intuitivo; no escala (similitudes user-user cambian con cada nuevo rating). |
| 4 | Item-based kNN | El paper de Amazon: similitudes item-item son **estables** y precomputables. |
| 5 | Implicit vs explicit feedback | Rating 1-5 vs "vio/no vio". Cambia loss y métrica. |
| 6 | Mean centering | Restar `user_mean` antes de calcular similitud — controla sesgo de usuarios "duros". |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Matriz usuario-ítem (`R`) | Tabla con un usuario por fila y un ítem por columna. |
| Feedback implícito | Señales como «vio» o «compró», sin nota explícita. |
| Similitud | Número que dice cuánto se parecen dos filas o dos columnas. |
| Vecinos | Los `k` usuarios (o ítems) más similares. |
| Top-N | Los `N` ítems con mayor puntaje que el usuario todavía no vio. |
| Hit rate@10 | Fracción de usuarios cuyo ítem escondido aparece en su top-10. |

**Recorrido de la lección:** el problema → la idea de vecinos → un ejemplo a mano → los dos recomendadores en código → cuántos vecinos → diagnóstico → práctica.

### 1. El problema

Tenés miles de ítems y cada persona vio muy pocos. Querés adivinar cuáles de los que **no** vio le van a interesar, y no tenés descripciones: solo quién consumió qué.

### 2. La intuición

Es la recomendación de un conocido. Hay dos maneras de pensarla:

- **User-based:** «la gente con gustos como los tuyos también vio esto».
- **Item-based:** «esto suele consumirse junto con lo que ya elegiste».

![Matriz usuario-ítem de ejemplo y similitud coseno entre sus columnas](img/matriz-similitud.svg)

### 3. Un ejemplo para seguir a mano

Cuatro usuarios, cuatro ítems (A, B, C, D) y un 1 cuando hubo interacción:

| Usuario | A | B | C | D |
|---|---|---|---|---|
| U1 | 1 | 1 | 0 | 0 |
| U2 | 1 | 1 | 1 | 0 |
| U3 | 0 | 0 | 1 | 1 |
| U4 | 1 | 0 | 0 | 0 |

**Item-based.** El coseno entre dos columnas binarias es `usuarios en común / √(usuarios de uno × usuarios del otro)`.

- A y B: comparten 2 usuarios; A tiene 3 y B tiene 2. `2 / √6 = 0.816`.
- A y C: comparten 1; `1 / √(3·2) = 0.408`.
- A y D: no comparten ninguno: `0`.

U4 solo vio A, así que cada puntaje es la similitud con A: gana **B** (0.816), después C (0.408) y D queda en 0.

**User-based.** Ahora se comparan filas. U4 se parece a U1 en `0.707`, a U2 en `0.577` y a U3 en `0`. Cada vecino «vota» por lo que vio, con su similitud como peso: B recibe `0.707 + 0.577 = 1.284`; C recibe `0.577`; D recibe `0`.

En este ejemplo los dos caminos ordenan igual. No siempre pasa.

### 4. El mismo ejemplo en código

```python
import numpy as np
from scipy import sparse
from sklearn.metrics.pairwise import cosine_similarity

A = sparse.csr_matrix([[1, 1, 0, 0],
                       [1, 1, 1, 0],
                       [0, 0, 1, 1],
                       [1, 0, 0, 0]], dtype=float)

S_items = cosine_similarity(A.T)        # columnas contra columnas
S_users = cosine_similarity(A)          # filas contra filas
visto = A[3].toarray().ravel()          # lo que ya vio U4

print((visto @ S_items).round(3))       # item-based
print((S_users[3] @ A.toarray() - visto).round(3))  # user-based, sin contarse
```

En el puntaje item-based, la posición de A vale 1 porque es el ítem ya visto: al armar el top-N se **excluye**.

En ambos casos usamos la suma ponderada sin dividir por la suma de similitudes. Para ordenar ítems con feedback implícito es lo habitual. La fórmula con división de más abajo sirve para predecir una **nota**.

### 5. A escala: datos sintéticos y evaluación

Generamos 300 usuarios y 100 ítems. Cada usuario tiene un tema preferido oculto; escondemos una interacción por usuario y miramos si el recomendador la recupera.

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

print(f"celdas vacías: {1 - R.sum() / R.size:.2%}")
popular = np.tile(R.sum(axis=0), (300, 1))
print("popularidad:", round(float(hit_rate(popular, R, test)), 3))
```

La popularidad (lo mismo para todos, salvo lo ya visto) acierta en `0.243` de los casos. Es la vara que hay que superar. Ahora los vecinos:

```python
def top_k(S, k):
    S = S.copy()
    np.fill_diagonal(S, 0)                       # nadie es su propio vecino
    resto = np.argsort(-S, axis=1)[:, k:]
    np.put_along_axis(S, resto, 0, axis=1)       # se anula todo salvo k vecinos
    return S

for k in [5, 20, 50]:
    item = R @ top_k(cosine_similarity(R.T), k).T
    user = top_k(cosine_similarity(R), k) @ R
    print(k, round(float(hit_rate(item, R, test)), 3), round(float(hit_rate(user, R, test)), 3))
```

| Vecinos `k` | Item-based | User-based |
|---|---|---|
| 5 | 0.353 | 0.340 |
| 20 | 0.430 | 0.410 |
| 50 | 0.423 | 0.413 |

![Hit rate según la cantidad de vecinos para item-based, user-based y popularidad](img/vecinos.svg)

Los dos superan con claridad a la popularidad. Con muy pocos vecinos cada puntaje depende de unas pocas coincidencias. La diferencia entre item y user es chica en estos datos: la ventaja principal de item-based suele ser **operativa** (sus similitudes se pueden precalcular), no necesariamente de calidad.

**Cuidado con Pearson.** Restar la media solo tiene sentido sobre las celdas **observadas**. Si restás la media a toda la fila, los ceros («no sé») pasan a ser valores negativos y la matriz deja de ser dispersa.

Con librería (no está instalada en este entorno, por eso no se muestran salidas), `surprise` ofrece vecinos sobre notas explícitas:

```text
from surprise import KNNWithMeans
algo = KNNWithMeans(k=30, sim_options={"name": "pearson", "user_based": False})
algo.fit(trainset)
```

### 6. Diagnóstico, cuándo usarlo y qué sigue

1. **¿Todos reciben lo mismo?** Compará contra popularidad: quizá los vecinos solo reflejan los éxitos.
2. **¿Hit rate cero o rarísimo?** Revisá que excluís lo visto y que el ítem escondido **no** quedó en entrenamiento.
3. **¿Similitudes de 1.0 por todos lados?** Pares con una sola coincidencia: exigí un mínimo de usuarios en común.

Usalo cuando tenés historial razonable y querés un recomendador explicable y rápido de armar. No sirve para un ítem o usuario sin interacciones. Cuando casi no hay coincidencias entre filas, conviene comprimirlas en pocos factores: es la **clase 217**.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Dos ítems tienen 4 y 9 usuarios y comparten 3. ¿Cuál es su coseno?
2. ¿Por qué un 0 en feedback implícito no significa «no me gusta»?
3. ¿Qué similitudes conviene precalcular si hay millones de usuarios y pocos miles de ítems?
4. ¿Qué pasa con un ítem recién publicado en item-based?

**Respuestas**

1. `3 / √36 = 0.5`.
2. Porque puede significar simplemente que la persona nunca lo vio.
3. Las de ítem contra ítem: la matriz es mucho más chica y cambia más despacio.
4. Su columna es toda cero: similitud 0 con todos, así que no se recomienda.

### Ideas para llevarte

- El filtrado colaborativo usa solo el patrón de quién consumió qué.
- Item-based y user-based son la misma idea mirada por columnas o por filas.
- Siempre excluí lo ya visto y compará contra popularidad.
- La cantidad de vecinos se elige midiendo, no de memoria.

## 📖 Definiciones y características

- **Matriz usuario-item** `R[u, i]`: rating del user `u` sobre item `i`. Para implicit: 1 si interactuó, 0 si no.
- **Sparse matrix**: solo almacenan los valores no-cero. `csr_matrix` (Compressed Sparse Row) — eficiente para acceso por fila. `csc_matrix` por columna.
- **Similitud coseno**: `cos(u, v) = (u · v) / (|u| × |v|)`. Insensible a la **magnitud** — un usuario que rateó muchas pelis ≈ uno que rateó pocas si los patrones coinciden.
- **Correlación Pearson**: similar a coseno pero **resta la media** antes — controla el sesgo del usuario (algunos califican 5 todo, otros 3 todo).
- **Jaccard**: para datos binarios. `|A ∩ B| / |A ∪ B|`. Útil con implicit feedback.
- **User-based prediction**: `r̂(u, i) = Σ_v sim(u, v) × r(v, i) / Σ_v |sim(u, v)|` con `v` vecinos del top-K más similares a `u` que rateó `i`.
- **Item-based prediction**: `r̂(u, i) = Σ_j sim(i, j) × r(u, j) / Σ_j |sim(i, j)|` con `j` items más similares a `i` que `u` rateó.
- **Implicit feedback**: el dato es "interactuó/no interactuó" (vio, clickeó, compró). No hay rating explícito; el modelo no debe asumir `0 = dislike`.

## 📂 Dataset / recursos

- **Dataset**: MovieLens 100K (`ml-100k`, ~5 MB, ~100K ratings de 943 users × 1682 movies). El clásico para empezar.
- Librerías: `scipy.sparse`, `numpy`, `pandas`, `scikit-learn` (para cosine_similarity).

## 🧪 Ejercicios

1. **Sparse matrix**: cargar MovieLens 100K. Construir `R` como `csr_matrix` shape `(n_users, n_items)`. Verificar sparsity: `(1 - R.nnz / np.prod(R.shape))`.
2. **User similarity**: `sim_users = cosine_similarity(R)` — devuelve `(n_users, n_users)`. Encontrar los 5 más similares a `user_id=42`.
3. **User-based top-10**: para `user_id=42`, predecir score para items no vistos como `R.T @ sim_users[42]` (broadcasting). Recomendar top-10 que aún no vio.
4. **Item-based top-10**: `sim_items = cosine_similarity(R.T)` (ahora `(n_items, n_items)`). Para `user_id=42`, score = `R[42] @ sim_items`. Mostrar top-10.
5. **Pearson + mean centering**: restar a cada usuario su media **solo en las celdas observadas** (en sparse, operar sobre `R.data`; no restar a los ceros). Comparar recomendaciones con coseno vanilla.

## 📝 Homework verificable

Notebook con:

1. Cargar MovieLens 1M (10× más grande que 100K).
2. Implementar 2 recomendadores: user-based kNN (k=30) e item-based kNN (k=30).
3. Split train/test con leave-one-out por user (el último rating de cada user va a test).
4. Reportar **MAP@10**, **NDCG@10**, **recall@10** para ambos sobre test (Clase 220).
5. Comparativa: tiempo de entrenamiento, tiempo de predicción, calidad. Discutir por qué item-based suele ganar en producción.

**Criterio de aceptación**: ambos recomendadores entrenan en <5 min sobre 1M, recall@10 > 0.05, y el estudiante justifica la elección item-based para producción.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `MemoryError` al construir `n_users × n_users` similarity | Estás densificando. **Fix**: usar `sklearn.metrics.pairwise.cosine_similarity(R, dense_output=False)` o calcular por chunks. |
| Recomendaciones son siempre los items populares | Sin top-K filter de neighbors, dominan items rateados por muchos. **Fix**: aplicar **inverse popularity weighting** o IDF-like (`item_idf = log(N / item_count)`). |
| Recall=0.0 sobre test | Estás recomendando items que el user **ya vio** (que están en train). **Fix**: mask `R[u] > 0` para excluirlos antes de top-N. |
| Pearson sobre rows con poca overlap da `nan` | Si 2 users tienen <3 items en común, Pearson es inestable. **Fix**: minimum support (ignorar pairs con <5 overlap), o usar coseno. |
| Item-based sim_matrix de 100K × 100K | Densa = 80 GB. **Fix**: top-K nearest neighbors only (`NearestNeighbors`). Guardar sparse con K=50. |
| Implicit feedback con coseno se sesga a items poco vistos | Coseno normaliza, da peso a items raros. **Fix**: ALS implicit (Clase 217) o BPR ranking loss. |

## ❓ Preguntas frecuentes

**❓ ¿User-based o item-based?**

**Item-based** en producción (Amazon, 2003). Razones:
- Similitudes item-item cambian lento (un item es estable; un nuevo rating no mueve mucho). **Pre-computable offline**.
- Similitudes user-user cambian con cada rating nuevo del user.
- N items << N users en muchos casos (productos vs millones de clientes).

**❓ ¿`cosine_similarity` o `pearson_correlation`?**

Coseno por default. Pearson cuando el **sesgo absoluto del usuario** importa (algunos califican alto todo, otros bajo todo) — frecuente en sistemas de rating 1-5 explícito.

**❓ ¿Implicit feedback se trata igual?**

No. Con implicit, `R[u, i] = 0` NO significa "dislike" — puede significar "no lo vio aún". Estrategias: BPR (Bayesian Personalized Ranking), ALS implicit con confidence weighting (Clase 217), o métricas top-N (NDCG@k) en vez de RMSE.

**❓ ¿Cuándo CF se rompe?**

(1) **Cold-start** total: user/item nuevo con 0 historia (Clase 221). (2) **Sparsity extremo** (>99.99%): similitudes son ruidosas. (3) **Long-tail dominante**: 1% de items reciben 80% del tráfico, recomendador converge a "los populares".

**❓ ¿Surprise/LightFM/Implicit hacen esto por mí?**

Sí (Clase 222). Surprise tiene `KNNBasic`/`KNNWithMeans`. Implicit es especialista en implicit feedback. LightFM combina CF + content (Clase 219).

**❓ ¿Y si tengo 100M users × 10M items?**

kNN no escala. Saltá directo a factorización de matrices con ALS distribuido (Spark `ALS` o Implicit `als.AlternatingLeastSquares`), o a embeddings deep (TwoTowers, BERT4Rec).

## 🔗 Referencias

- Aggarwal, C. *Recommender Systems: The Textbook* (Springer, 2016), **cap. 2** — *Neighborhood-Based Collaborative Filtering*.
- Linden, G., Smith, B., York, J. *Amazon.com Recommendations: Item-to-Item Collaborative Filtering* (IEEE Internet Computing, 2003) — el paper fundacional.
- [MovieLens datasets](https://grouplens.org/datasets/movielens/).
- [`sklearn.metrics.pairwise.cosine_similarity`](https://scikit-learn.org/1.8/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html) — con `dense_output=False` para sparse.
- *Programming Collective Intelligence* (Segaran, 2007) — introducción accesible.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-216-filtrado-colaborativo-user-based-e-item-based-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-216-filtrado-colaborativo-user-based-e-item-based-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 217 — Factorización de matrices: SVD, ALS](../217-factorizacion-de-matrices-svd-als/README.md)
