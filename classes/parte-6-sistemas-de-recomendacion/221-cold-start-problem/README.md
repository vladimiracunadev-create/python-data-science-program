# Clase 221 — Cold-start problem

> Parte: **6 — Sistemas de Recomendación** · Fuente: Schein, Popescul, Ungar, Pennock, [*Methods and Metrics for Cold-Start Recommendations*](https://dl.acm.org/doi/10.1145/564376.564421) (SIGIR 2002) + Aggarwal **cap. 13**. ⏱️ Duración estimada: **70 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Cuándo un user o item es "nuevo" (0 interacciones), CF (Clase 216-217) no funciona. Estrategias concretas para los 3 tipos de cold-start: **user cold-start** (onboarding), **item cold-start** (catalog launch), **system cold-start** (lanzamiento del producto). Las estrategias correctas son la diferencia entre un recomendador útil desde el día 1 vs uno inútil hasta el mes 6.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Diferenciar **user cold-start** (usuario nuevo), **item cold-start** (item nuevo), **system cold-start** (todo nuevo).
- Aplicar **popularity fallback con shrinkage Bayesiano** (`(c + m × C) / (n + m)`) para users sin historia.
- Diseñar **onboarding explícito** (pedir N preferencias antes de personalizar).
- Usar **content features** (Clase 218) para items nuevos.
- Aplicar **exploration-exploitation** con bandits (epsilon-greedy, Thompson sampling) para users mid-cold-start.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | 3 tipos de cold-start | Cada uno necesita estrategia distinta. |
| 2 | Popularity fallback | Default sano cuando no sabés nada. |
| 3 | Bayesian shrinkage para popularity | Evita que items con 2 ratings 5/5 dominen. |
| 4 | Onboarding: preguntar al user | "Elegí 3 géneros" cambia el juego. |
| 5 | Content-based para item cold-start | Embeddings de texto/imágenes. |
| 6 | Bandits para explorar | Cuando offline metrics no alcanzan. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Cold-start | No hay historial suficiente para personalizar. |
| Prior | Lo que suponés antes de ver datos. |
| Shrinkage | Acercar al promedio las estimaciones con pocos datos. |
| Onboarding | Preguntar preferencias al empezar. |
| Fold-in | Calcular el vector de un usuario nuevo sin reentrenar todo. |
| Bandit | Método que reparte oportunidades entre explorar y explotar. |

**Recorrido de la lección:** el problema → la idea → shrinkage a mano → el usuario con 0, 1, 3… interacciones → explorar ítems nuevos → diagnóstico → práctica.

### 1. El problema

Un usuario recién llegado, un ítem recién publicado o un producto recién lanzado no tienen una fila o una columna útil en `R`.

### 2. La intuición

Un mozo que no te conoce primero sugiere el plato de la casa, después pregunta qué te gusta y, a medida que volvés, ajusta. El sistema hace lo mismo por **etapas**.

![Estrategia según la cantidad de interacciones del usuario](img/etapas.svg)

### 3. Shrinkage a mano

`puntaje = (suma de notas + m·C) / (n + m)`, con `C = 3.5` (media global) y `m = 10`:

- Ítem X: 2 notas de 5. `(10 + 35) / 12 = 3.75`.
- Ítem Y: 200 notas con media 4.5. `(900 + 35) / 210 = 4.45`.

Por promedio simple ganaba X (5.0 contra 4.5). Con shrinkage gana Y: dos notas no alcanzan para despegarse mucho del promedio.

```python
import numpy as np

C, m = 3.5, 10
for nombre, n, media in [("X", 2, 5.0), ("Y", 200, 4.5), ("Z", 0, 0.0)]:
    print(nombre, round((n * media + m * C) / (n + m), 2))
```

Sin notas (Z), el puntaje es exactamente el prior.

![Puntaje con shrinkage según la cantidad de notas para dos medias observadas](img/shrinkage.svg)

### 4. El usuario nuevo, interacción por interacción

Usamos datos sintéticos (300 usuarios, 100 ítems, 5 temas ocultos, un ítem escondido por usuario). Los factores de ítem salen de 200 usuarios; los otros 100 hacen de recién llegados. Para cada uno resolvemos **solo su vector** (fold-in), igual que un paso de ALS de la clase 217.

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

viejos, nuevos = R[:200], R[200:]
objetivo = test[200:]
Vt = np.linalg.svd(viejos, full_matrices=False)[2]
Q = Vt[:5].T                                   # 5 factores por ítem
popular = viejos.sum(axis=0)

desempate = 1e-9 * np.random.default_rng(5).random(nuevos.shape)

def acierto(scores, historial):
    s = np.where(historial > 0, -np.inf, scores + desempate)
    top = np.argsort(-s, axis=1, kind="stable")[:, :10]
    return round(float((top == objetivo[:, None]).any(axis=1).mean()), 2)

rng = np.random.default_rng(0)
orden = [rng.permutation(np.flatnonzero(fila)) for fila in nuevos]
for n in [0, 1, 3, 6, 12]:
    H = np.zeros_like(nuevos)
    for u in range(100):
        H[u, orden[u][:n]] = 1
    P = np.linalg.solve(Q.T @ Q + 0.1 * np.eye(5), Q.T @ H.T).T     # fold-in
    declarado = np.eye(5)[gu[200:]][:, gi] * 1000 + popular         # tema + popularidad
    print(n, acierto(np.tile(popular, (100, 1)), H),
          acierto(P @ Q.T, H), acierto(declarado, H))
```

| Interacciones | Popularidad | Fold-in | Tema declarado + popularidad |
|---|---|---|---|
| 0 | 0.28 | 0.08 | 0.36 |
| 1 | 0.28 | 0.23 | 0.36 |
| 3 | 0.29 | 0.30 | 0.36 |
| 6 | 0.30 | 0.33 | 0.38 |
| 12 | 0.33 | 0.45 | 0.46 |

Sin historial, el fold-in da el vector cero y su lista es azar (`0.08`). Con 1 interacción todavía pierde contra la popularidad; con 3 apenas la iguala; con 12 la supera con claridad. Los valores de popularidad suben un poco porque al excluir más ítems vistos quedan menos competidores. Son 100 usuarios: diferencias de uno o dos centésimos no significan nada.

El onboarding simulado es **optimista**: suponemos que la persona declara exactamente su tema oculto. En la realidad las respuestas son parciales y con ruido.

### 5. El ítem nuevo: explorar

El contenido (clase 218) permite ubicar un ítem sin historial. Para saber si gusta hay que **mostrarlo**. Thompson sampling guarda para cada ítem una distribución Beta de su tasa de clics, sortea un valor de cada una y muestra el mayor.

```python
tasas = np.array([0.05, 0.08, 0.15])      # reales, desconocidas para el sistema

def simular(politica, rondas=3000):
    rng = np.random.default_rng(7)
    exitos, intentos = np.zeros(3), np.zeros(3)
    for _ in range(rondas):
        if politica == "thompson":
            arm = np.argmax(rng.beta(1 + exitos, 1 + intentos - exitos))
        elif rng.random() < 0.1:                       # epsilon-greedy: explora
            arm = rng.integers(3)
        else:                                          # explota lo mejor estimado
            arm = np.argmax((exitos + 1) / (intentos + 2))
        intentos[arm] += 1
        exitos[arm] += rng.random() < tasas[arm]
    return intentos.astype(int), int(exitos.sum())

for politica in ["epsilon", "thompson"]:
    intentos, clics = simular(politica)
    print(politica, intentos, clics)
```

En esta corrida las dos concentran la mayoría de las 3.000 rondas en el mejor ítem: epsilon-greedy reparte `111`, `117` y `2772` y logra `426` clics; Thompson reparte `103`, `282` y `2615` y logra `414`. Una sola corrida con una semilla no decide qué política es mejor: para comparar hay que repetir muchas veces.

### 6. Diagnóstico, cuándo usarlo y qué sigue

1. **¿Los ítems nuevos nunca aparecen?** Reservales posiciones o usá exploración.
2. **¿Todo converge al prior?** `m` es demasiado grande.
3. **¿La personalización temprana es peor que la popularidad?** Retrasá el cambio de etapa; medilo por cantidad de interacciones.

No explores sin límites donde un error sea costoso o riesgoso. La **clase 222** muestra qué librerías implementan estas piezas.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con `C = 3`, `m = 5` y 5 notas de 5, ¿cuál es el puntaje?
2. ¿Qué vector produce el fold-in para un historial vacío?
3. ¿Por qué epsilon-greedy sigue gastando tráfico en opciones malas?
4. ¿Cómo distinguís item cold-start de system cold-start?

**Respuestas**

1. `(25 + 15) / 10 = 4`.
2. El vector cero: no ordena nada.
3. Porque explora con la misma probabilidad aunque ya tenga mucha evidencia.
4. En el primero falta historial de un ítem; en el segundo, de casi todo.

### Ideas para llevarte

- Cold-start se maneja con etapas y respaldos explícitos.
- Con pocos datos, acercá la estimación a un prior.
- El fold-in personaliza sin reentrenar el modelo completo.
- Sin exploración, un ítem nuevo no puede demostrar que sirve.

## 📖 Definiciones y características

- **User cold-start**: usuario sin historial (recién registrado). El modelo no tiene `p_u`. Estrategias: popularity, onboarding, demographics.
- **Item cold-start**: item nuevo sin ratings. El modelo no tiene `q_i`. Estrategias: content features (descripción, categoría), boost temporal "nuevos".
- **System cold-start**: lanzamiento del producto, ni users ni items con historia. Estrategias: editorial picks, externos (importar gustos desde Facebook/Google), popularity por geo/demographic.
- **Popularity shrinkage Bayesiano**: `score = (Σ ratings + m × C) / (n + m)` donde `C` es la media global, `m` es el "weight" del prior. Items con `n=2 ratings 5/5` no superan items con `n=1000 ratings 4.2/5`.
- **Onboarding explícito**: pedir al user N preferencias (géneros, intereses) antes de personalizar. Estilo Spotify/Netflix.
- **Bandits**: framework de RL para exploration vs exploitation. Epsilon-greedy: con prob `ε` explora random, con prob `1-ε` recomienda el "best". Thompson sampling: muestra de la posterior de cada arm.
- **Contextual bandits**: el contexto (user features) influye en la decisión. Más sofisticado que vanilla bandits.

## 📂 Dataset / recursos

- **Dataset**: MovieLens 100K + new users / new items simulados.
- Librerías: `numpy`, opcional `vowpalwabbit` (bandits), `scikit-learn`.

## 🧪 Ejercicios

1. **Popularity baseline**: rankear items por `n_ratings`. Top-10 son siempre los mismos. Evaluar recall@10 para users cold-start (con 0 interactions).
2. **Bayesian shrinkage**: implementar `(sum + m × C) / (n + m)` con `m=10`, `C=mean_rating`. Comparar top-10 con popularity vanilla. Items con pocos ratings caen al promedio.
3. **Onboarding 3 géneros**: simular que user nuevo elige `["Action", "Sci-Fi", "Comedy"]`. Recomendar top-10 movies de esos géneros (content-based + popularity tiebreaker).
4. **Item cold-start**: agregar 10 movies nuevas con descripción pero 0 ratings. Content-based (Clase 218) las puede ranquear; CF no. Demostrar.
5. **Epsilon-greedy**: en cada slot del top-10, con prob `ε=0.1` recomendar item random (explore), con prob `0.9` recomendar el "best" del modelo (exploit). Medir coverage en N usuarios.

## 📝 Homework verificable

Repo con:

1. Recomendador full con manejo explícito de cold-start:
   - User nuevo: onboarding (elegir géneros) → content-based.
   - User con ≤5 interactions: weighted hybrid con `α` bajo (más content).
   - User maduro: CF puro.
2. Item nuevo: content-based hasta acumular 10 ratings, después ALS.
3. Bayesian shrinkage en todos los rankings "popularity-based".
4. Bandit epsilon-greedy en producción (simulado): tasa `ε=0.05`, decay a `0.01` después de 30 días.
5. Evaluación por segmento (cold-start, warm) con NDCG@10. Mostrar que estrategia adaptativa supera a CF puro para cold.

**Criterio de aceptación**: cold-start users tienen NDCG@10 > 0.05 (vs ~0 con CF puro); items nuevos aparecen en recomendaciones dentro de las primeras 48h.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Popularity baseline domina todo | Tu CF no está aprovechando — probable bug en pipeline. **Fix**: chequear que `R` tiene la signal que esperás (sparsity, distribución de ratings). |
| Items nuevos nunca son recomendados ("recency-only fallback") | Pure content sin boost por novelty. **Fix**: agregar `log(days_since_publication)` decay al score. |
| Onboarding pide 20 géneros — los users se van | UX trade-off. **Fix**: pedir 3-5 max; mejor 1 pregunta inicial + observar primeras interacciones. |
| `ε`-greedy estanca: nunca aprende | `ε` muy bajo desde día 1. **Fix**: arrancar con `ε=0.2`, decay a `0.02`. |
| Bayesian shrinkage me da scores casi iguales | `m` muy alto. **Fix**: tunear `m` por validación — típicamente `m ≈ median(n_ratings)` por item. |
| Geographic popularity sesga a country mayoritario | Sin segmentación. **Fix**: popularity por (country, language, age_bucket) separado, fallback al global. |

## ❓ Preguntas frecuentes

**❓ ¿Onboarding pregunta directa o implícita?**

- **Directa** (elegir 3 géneros): rápida, controlable, pero rompe el flujo. Spotify la usa al sign-up.
- **Implícita** (observar primeras N interacciones, no recomendar hasta tener señal): seamless, pero los primeros 5 clicks son perdidos.

Híbrido: pregunta directa básica (1-2 items) + observar primeras N.

**❓ ¿Mostrar items "Nuevo" boost por cuánto tiempo?**

Depende del catálogo. News: minutos-horas. Movies: días-semanas. Productos e-commerce: días. Decay hiperbólico: `boost = 1 / (1 + days)`.

**❓ ¿Bandits valen la pena vs A/B test?**

A/B test mide impacto de una variante vs otra. Bandits **explotan automáticamente** la mejor opción mientras siguen explorando. Para múltiples variantes (10+ tipos de recomendación) o cuando el costo de no explorar es alto: bandits. Para 2-3 variantes y experimentación controlada: A/B (Clase 204).

**❓ ¿Cold-start de sistema cómo arranco?**

(1) Importar gustos desde otra plataforma (Facebook Connect, Google sign-in). (2) Editorial picks curados. (3) Promociones para incentivar primer rating. (4) Partner con plataforma que ya tiene data.

**❓ ¿Cuándo termina el cold-start?**

Heurística: cuando NDCG@10 personal supera consistente a NDCG@10 de popularity baseline. Típicamente: 5-20 interactions. Depende del catálogo.

**❓ ¿Hay solo CF + content para resolverlo?**

No. **Cross-domain transfer** (gustos en Spotify → recomendaciones en Audible), **demographic CF** (gente como vos suele consumir X), **conversational** ("¿qué te interesa hoy?") son alternativas avanzadas.

## 🔗 Referencias

- Schein, A. et al. *Methods and Metrics for Cold-Start Recommendations* (SIGIR 2002).
- Aggarwal *Recommender Systems: The Textbook* (Springer, 2016), **cap. 13** — *Advanced Topics* (incluye cold-start).
- Sutton & Barto, *Reinforcement Learning: An Introduction* (2nd ed., 2018), **cap. 2** — Multi-armed bandits.
- [Vowpal Wabbit contextual bandits](https://vowpalwabbit.org/docs/vowpal_wabbit/python/9.11.2/tutorials/python_Contextual_bandits_and_Vowpal_Wabbit.html).
- *Two Decades of Recommender Systems at Amazon* (Smith & Linden, IEEE, 2017) — perspectiva histórica.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-221-cold-start-problem-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-221-cold-start-problem-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 222 — Librerías: LightFM, Implicit, Surprise](../222-librerias-lightfm-implicit-surprise/README.md)
