# Clase 217 — Factorización de matrices: SVD, ALS

> Parte: **6 — Sistemas de Recomendación** · Fuente: Koren, Bell, Volinsky [*Matrix Factorization Techniques for Recommender Systems*](https://datajobs.com/data-science-repo/Recommender-Systems-%5BNetflix%5D.pdf) (IEEE Computer, 2009) + Hu, Koren, Volinsky [*Collaborative Filtering for Implicit Feedback Datasets*](http://yifanhu.net/PUB/cf.pdf) (ICDM 2008). ⏱️ Duración estimada: **80 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Reemplazar la matriz usuario-item dispersa por dos matrices densas de baja dimensión: `R ≈ P × Q^T` donde `P` (n_users × k) y `Q` (n_items × k). Aprender los **embeddings k-dimensionales** que capturan los factores latentes (género de película, gusto del usuario). Usar **SVD** (cuando hay datos completos) y **ALS** (Alternating Least Squares — robusto a sparse). Implicit-feedback ALS (Hu et al. 2008) es uno de los algoritmos de referencia para feedback implícito en producción.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Explicar el modelo `r̂(u, i) = p_u · q_i + b_u + b_i + μ` (con biases).
- Aplicar **SVD truncado** sobre matriz densa (poco realista, pero base teórica).
- Implementar **ALS explicit** (rating predicho) y **ALS implicit** (con confidence weighting `c_ui = 1 + α × r_ui`).
- Elegir hiperparámetros: `factors` (típicamente 20-200), `regularization` (`λ` para evitar overfitting), `iterations` (10-30).
- Usar `implicit.AlternatingLeastSquares` (Cython, multi-thread, rápido).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Modelo latente: factores escondidos | "Acción", "drama", "Tom Hanks" emergen sin etiquetarlos. |
| 2 | SVD vs SVD truncado vs ALS | SVD asume matriz completa; ALS maneja missing. |
| 3 | Biases: `μ`, `b_u`, `b_i` | "Usuarios duros" y "películas que todos aman" se modelan explícitos. |
| 4 | Implicit feedback + confidence | `0` no es "dislike"; ponderar por `α × r` la confianza. |
| 5 | Regularización L2 | `λ × (|p|² + |q|²)` para evitar overfitting con `k` alto. |
| 6 | Cold-start parcial: con biases | Para user nuevo: `r̂ = μ + b_i` (popularidad bayesiana). |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Factor latente | Rasgo oculto que el modelo aprende; nadie le pone nombre. |
| `P` y `Q` | Tablas con un vector de `k` números por usuario y por ítem. |
| Producto punto | Multiplicar posición a posición y sumar: da el puntaje. |
| ALS | Alternar: fijar `Q` y resolver `P`, fijar `P` y resolver `Q`. |
| Regularización (`λ`) | Penalidad por usar números grandes. |
| Confianza (`c`) | Cuánto pesa cada celda en el error. |

**Recorrido de la lección:** el problema → la idea de factores → un paso de ALS a mano → SVD → ALS implícito → elegir `k` → diagnóstico → práctica.

### 1. El problema

Los vecinos de la clase 216 solo comparan filas o columnas que se pisan. Si dos usuarios no comparten ningún ítem, su similitud es 0 aunque tengan el mismo gusto. Hace falta una representación que **generalice**.

### 2. La intuición

Imaginá que cada película y cada persona se describen con dos perillas, por ejemplo «cuánta acción» y «cuánto humor». Una persona disfruta una película cuando sus perillas apuntan para el mismo lado. La factorización **aprende las perillas** a partir de las interacciones: `R ≈ P × Qᵀ`.

![La matriz de usuarios por ítems aproximada por el producto de dos matrices angostas](img/factorizacion.svg)

### 3. Un paso de ALS a mano

Un solo factor (`k = 1`) y esta tabla completa de 2 usuarios × 2 ítems:

| | I1 | I2 |
|---|---|---|
| U1 | 4 | 2 |
| U2 | 2 | 1 |

Arrancamos con `q = [1, 1]`. Con `q` fijo, el mejor valor de cada usuario es el de una regresión de una variable: `p = Σ r·q / Σ q²`.

- `p₁ = (4 + 2) / 2 = 3`
- `p₂ = (2 + 1) / 2 = 1.5`

Ahora fijamos `p` y resolvemos `q = Σ r·p / Σ p²`, con `Σ p² = 11.25`:

- `q₁ = (4·3 + 2·1.5) / 11.25 = 1.333`
- `q₂ = (2·3 + 1·1.5) / 11.25 = 0.667`

El producto `p × q` da `[[4, 2], [2, 1]]`: exacto en una vuelta, porque esta tabla se explica con un factor. Con `λ > 0` se suma `λ` al denominador y los valores se achican.

```python
import numpy as np

M = np.array([[4.0, 2.0], [2.0, 1.0]])
q = np.ones(2)
p = M @ q / (q @ q)          # resolver usuarios con ítems fijos
q = M.T @ p / (p @ p)        # resolver ítems con usuarios fijos
print(p, q.round(3))
print(np.outer(p, q).round(3))
```

### 4. SVD y por qué no alcanza solo

El SVD truncado da la mejor aproximación de rango `k` de una matriz **completa**. Para usarlo con huecos hay que rellenarlos (por ejemplo con 0), y entonces el modelo trata cada hueco como un dato tan seguro como los demás.

```python
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import svds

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

for k in [2, 5, 10, 30]:
    U, s, Vt = svds(csr_matrix(R), k=k, random_state=0)
    print(k, round(float(hit_rate((U * s) @ Vt, R, test)), 3))
```

### 5. ALS implícito: no todas las celdas pesan igual

Hu, Koren y Volinsky separan dos cosas: la **preferencia** (1 si interactuó, 0 si no) y la **confianza** `c = 1 + α·r`. Se minimiza sobre todas las celdas:

`Σ c_ui (pref_ui − p_u · q_i)² + λ (‖P‖² + ‖Q‖²)`

Con los ítems fijos, cada usuario se resuelve con un sistema lineal chico de `k × k`:

```python
def als(R, k, lam=1.0, alpha=1.0, vueltas=15):
    rng = np.random.default_rng(0)
    P = rng.normal(0, 0.1, (R.shape[0], k))
    Q = rng.normal(0, 0.1, (R.shape[1], k))
    C = 1 + alpha * R                        # confianza de cada celda
    perdida = []

    def resolver(F, C, Y):
        return np.array([np.linalg.solve((F.T * c) @ F + lam * np.eye(k), (F.T * c) @ y)
                         for c, y in zip(C, Y)])

    for _ in range(vueltas):
        P = resolver(Q, C, R)                # usuarios
        Q = resolver(P, C.T, R.T)            # ítems
        perdida.append((C * (R - P @ Q.T) ** 2).sum()
                       + lam * ((P ** 2).sum() + (Q ** 2).sum()))
    return P, Q, perdida

perdida = als(R, k=5)[2]
print([round(float(v)) for v in perdida[:4]], round(float(perdida[-1])))

for k in [2, 5, 10, 30]:
    P, Q, _ = als(R, k)
    ajuste = (((P @ Q.T - R) ** 2) * R).sum() / R.sum()
    print(k, round(float(ajuste), 3), round(float(hit_rate(P @ Q.T, R, test)), 3))
```

La pérdida con `k = 5` baja en cada vuelta (`5752`, `4466`, `4281`, `4196`, hasta `4144`): cada subproblema se resuelve de forma exacta, así que no puede subir.

| `k` | Error sobre lo visto (ALS) | Hit rate ALS | Hit rate SVD |
|---|---|---|---|
| 2 | 0.511 | 0.290 | 0.293 |
| 5 | 0.369 | 0.440 | 0.430 |
| 10 | 0.277 | 0.370 | 0.367 |
| 30 | 0.099 | 0.240 | 0.213 |

![Al crecer k el error de entrenamiento baja pero el hit rate cae después de k igual a 5](img/elegir-k.svg)

Esta es la tabla central de la clase: más factores ajustan **mejor** lo visto y recomiendan **peor** a partir de cierto punto. El máximo cae en `k = 5`, que coincide con los 5 temas con los que generamos los datos. En datos reales no conocés ese número: se busca con validación.

La librería `implicit` implementa este algoritmo (no está instalada acá):

```text
from implicit.als import AlternatingLeastSquares
model = AlternatingLeastSquares(factors=64, regularization=0.05, iterations=15)
model.fit(R_usuarios_items * 40)
```

Ojo: la clase `SVD` de `surprise` no usa ALS ni SVD algebraico: es factorización entrenada con SGD.

### 6. Diagnóstico, cuándo usarlo y qué sigue

1. **¿La pérdida sube?** En ALS exacto es señal de un error en el código.
2. **¿Error muy bajo y mal top-N?** Sobreajuste: bajá `k` o subí `λ`.
3. **¿Todos los puntajes casi cero?** `λ` demasiado alto o confianza demasiado baja.

Usalo con muchas interacciones y matriz muy dispersa. Para un usuario nuevo no existe `p_u`, y para un ítem nuevo no existe `q_i`. La **clase 218** usa los atributos del ítem para cubrir parte de ese hueco.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con 1.000 usuarios, 500 ítems y `k = 20`, ¿cuántos números guarda el modelo sin sesgos?
2. En el ejemplo a mano, ¿qué le pasa a `p₁` si sumás `λ = 2` al denominador?
3. Con `α = 40` y `r = 1`, ¿cuánto pesa una celda observada frente a una vacía?
4. ¿Por qué no se puede comparar `U` de SVD entre dos corridas número a número?

**Respuestas**

1. `(1000 + 500) × 20 = 30.000`.
2. Pasa de `6/2 = 3` a `6/4 = 1.5`.
3. `41` contra `1`.
4. El signo de los vectores singulares es arbitrario; lo estable es el producto.

### Ideas para llevarte

- Factorizar comprime la matriz en vectores que generalizan.
- ALS alterna dos problemas lineales fáciles.
- En feedback implícito, el 0 es una preferencia débil, no un rechazo.
- Elegí `k`, `λ` y `α` por métrica de ranking sobre datos apartados.

## 📖 Definiciones y características

- **Factor latente**: dimensión del embedding que captura una variable no observada (género, mood, demographic).
- **SVD truncado**: descomposición `R = U Σ V^T` quedándose con top-k singular values. Asume `R` completa (no es nuestro caso).
- **ALS** (Alternating Least Squares): fija `Q`, resuelve `P` por LSQ → fija `P`, resuelve `Q` → iterá. Cada subproblema es lineal y paralelizable.
- **Modelo con biases**: `r̂(u, i) = μ + b_u + b_i + p_u · q_i`. `μ` es la media global; `b_u`/`b_i` capturan el sesgo del usuario/item.
- **Implicit feedback ALS**: en vez de minimizar error sobre ratings observados, minimiza sobre TODA la matriz, ponderando por **confidence** `c_ui = 1 + α × r_ui`. Items con interacción tienen alta confianza de "1" (preferencia); sin interacción tienen confianza baja de "0".
- **Regularización**: `L = Σ (r_ui - p_u · q_i)² + λ × (|p_u|² + |q_i|²)`. Sin esto, embeddings explotan a memorizar el train.
- **Factors `k`**: típicamente 20-200. Más → más capacidad y más overfitting. Tunear con validación.
- **Funk SVD** (Simon Funk, Netflix Prize 2006): el "SVD" popular del Netflix Prize NO es SVD sensu stricto — es **factorización por SGD** con regularización. El nombre quedó.

## 📂 Dataset / recursos

- **Explicit**: MovieLens 1M con ratings 1-5.
- **Implicit**: Last.fm "lastfm-360K" o convertir MovieLens (rating ≥ 4 = "le gustó" = 1).
- Librerías: `implicit>=0.7` (ALS rápido en Cython), `scipy.sparse.linalg.svds`, opcional `surprise`.

## 🧪 Ejercicios

1. **SVD truncado**: tomar matriz `R` densa imputando 0. `U, sigma, Vt = svds(R, k=20)`. Reconstruir `R̂ = U × diag(sigma) × Vt`. Verificar que `R̂` predice valores no-cero similares y "rellena" los ceros con guesses.
2. **Factorización explicit (SGD, no ALS) con Surprise**: `from surprise import SVD; algo = SVD(n_factors=50, n_epochs=20)`. `algo.fit(trainset)`. Predict `algo.predict(user, item)`. RMSE sobre test split.
3. **ALS implicit con `implicit`**: `model = implicit.als.AlternatingLeastSquares(factors=64, regularization=0.05, iterations=15)`. `model.fit(R_train * 40)` (multiplicar por α=40). `model.recommend(user_id, R_train[user_id], N=10)`.
4. **Inspeccionar embeddings**: PCA de `model.item_factors` a 2D y plot. Items "parecidos" deben caer cerca.
5. **Biases analysis**: imprimir top 10 movies por `b_i` (las que todos aman / odian) y top 10 usuarios por `b_u`.

## 📝 Homework verificable

Notebook con:

1. Comparar 3 modelos sobre MovieLens 1M con leave-one-out por user:
   - kNN item-based (Clase 216).
   - Funk SVD (Surprise).
   - ALS implicit (binarizando rating ≥ 4).
2. Reportar **NDCG@10**, **recall@10**, tiempo de entrenamiento.
3. Plot 2D (UMAP/t-SNE) de `item_factors`. Colorear por género — los géneros deberían formar clusters visibles.
4. Estudio de sensibilidad: `k ∈ {10, 50, 100, 200}` × `λ ∈ {0.001, 0.01, 0.1}` con cross-validation.
5. Recomendar para 3 users diferentes (un cinéfilo, un casual, un nuevo) — mostrar diferencia cualitativa.

**Criterio de aceptación**: ALS implicit gana en NDCG@10 sobre kNN; el grid de `(k, λ)` revela el sweet spot; los embeddings de items muestran estructura por género al PCAear.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `svds` da componentes con signo arbitrario | SVD no fija el signo de los singular vectors. **Fix**: no comparar `U` directo entre runs — solo el reconstruction o las similitudes derivadas. |
| ALS converge a embeddings constantes | `λ` muy alto. **Fix**: bajar regularización (0.01 → 0.001). |
| `MemoryError` con ALS sobre 10M users × 1M items | Implementación naive. **Fix**: `implicit` library (Cython + sparse + multi-thread) o Spark `pyspark.ml.recommendation.ALS`. |
| Implicit-ALS overfit: recomienda solo lo que ya vio | Sin confidence weighting o con α muy alto. **Fix**: probar `α ∈ {15, 40, 100}` y validar. |
| Embeddings no muestran estructura semántica | `k` muy chico (k=5 no capta nada) o train set chico. **Fix**: k≥50, train ≥100K interactions. |
| Predicciones constantes para todos los users | Modelo bajó a solo predecir biases. **Fix**: chequear que `p_u` y `q_i` no son ceros — probablemente loss diverge. |
| Cold-start total: nuevo user → score=0 | `p_u` no existe para user nuevo. **Fix**: fallback a `μ + b_i` (popularidad bayesiana) hasta tener N interactions. Clase 221. |

## ❓ Preguntas frecuentes

**❓ ¿SVD del Netflix Prize es SVD matemático?**

No. El "SVD" popularizado en el Netflix Prize es **factorización por SGD con regularización** ("Funk SVD"), no una descomposición SVD real; la solución ganadora fue un ensamble de muchos modelos. El nombre pegó por marketing.

**❓ ¿`implicit` o `lightfm` o `tensorflow recommenders`?**

- **`implicit`**: ALS implicit + BPR. Rápido (Cython), implicit-only. **Default para CF moderno**.
- **`lightfm`**: hybrid (CF + content features). Bueno si tenés metadata (Clase 219).
- **`tensorflow recommenders`** / **`recsim`**: deep learning, two-towers, sequential. Para escala grande + features ricas.

**❓ ¿Qué `k` (factors) elijo?**

Típicamente 50-200. Más `k` requiere más data + más regularización. Si tu dataset es chico (<100K interactions): k=20-50. Si tenés millones de interactions: k=100-200. Cross-validation es la única respuesta correcta.

**❓ ¿ALS vs SGD para optimizar?**

- **ALS**: cada subproblema es LSQ lineal → paralelizable, converge en pocas iteraciones. Bueno cuando matrix cabe en memoria y querés multi-core.
- **SGD**: por minibatch, on-line, escala a streaming. Más sensible a learning rate.

`implicit` usa ALS; PyTorch implementations típicamente usan SGD.

**❓ ¿Embeddings se pueden usar para más cosas?**

Sí. Aplicaciones: (1) **similar items** (`cosine(q_i, q_j)`), (2) **clustering** de items, (3) **features** para modelos downstream (CTR prediction), (4) **two-tower retrieval** (precomputar `q_i`, buscar nearest neighbor de `p_u` en producción con FAISS).

**❓ ¿Y deep learning recommenders (NCF, deep CF)?**

Two-towers + transformers (BERT4Rec, SASRec) son SOTA para sequential recommendation. Pero: ALS implicit sigue compitiendo en producción por simplicidad, latencia y costo. **Empezá con ALS; pasá a DL si la métrica lo justifica.**

## 🔗 Referencias

- Koren, Y., Bell, R., Volinsky, C. *Matrix Factorization Techniques for Recommender Systems* (IEEE Computer, 2009) — el clásico Netflix Prize.
- Hu, Y., Koren, Y., Volinsky, C. *Collaborative Filtering for Implicit Feedback Datasets* (ICDM 2008) — implicit ALS.
- [`implicit` library](https://implicit.readthedocs.io/) — ALS + BPR en Cython.
- [Funk SVD blog (Simon Funk, 2006)](https://sifter.org/~simon/journal/20061211.html) — el blog que cambió la historia.
- *Recommender Systems: An Introduction* (Jannach et al., 2010).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-217-factorizacion-de-matrices-svd-als-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-217-factorizacion-de-matrices-svd-als-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 218 — Content-based filtering](../218-content-based-filtering/README.md)
