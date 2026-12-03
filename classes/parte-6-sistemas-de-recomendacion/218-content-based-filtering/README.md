# Clase 218 — Content-based filtering

> Parte: **6 — Sistemas de Recomendación** · Fuente: Aggarwal *Recommender Systems: The Textbook* **cap. 4** + [docs scikit-learn `TfidfVectorizer`](https://scikit-learn.org/1.8/modules/feature_extraction.html#text-feature-extraction). ⏱️ Duración estimada: **70 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Recomendar items basándose en sus **atributos** (texto, género, categoría) en vez de interacciones — útil cuando hay cold-start de items (Clase 221) o cuando los items tienen rica metadata. Combinar **TF-IDF / embeddings** sobre descripciones + scoring por similitud al perfil del usuario.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Construir un **item profile** desde texto + features categóricas con TF-IDF / one-hot.
- Construir un **user profile** como agregado ponderado de items que le gustaron.
- Calcular `score(u, i) = cos(user_profile, item_profile)` y rankear.
- Reemplazar TF-IDF por **embeddings modernos** (sentence-transformers) para entender semántica.
- Reconocer límites: serendipia baja (recomienda variantes de lo conocido); sobreespecialización.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | TF-IDF + cosine similarity | El baseline desde 1990. |
| 2 | One-hot vs multi-hot features categóricas | Géneros, tags, autores. |
| 3 | User profile como media ponderada | El "embedding del gusto". |
| 4 | Embeddings semánticos (sentence-transformers) | `all-MiniLM-L6-v2` reemplaza TF-IDF con mucha más profundidad. |
| 5 | FAISS para top-N rápido | Cuando items son millones. |
| 6 | Hybrid con CF (Clase 219) | Content-only sufre serendipia. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Atributo | Dato propio del ítem: texto, género, autor, precio. |
| Perfil de ítem | Vector que resume sus atributos. |
| Perfil de usuario | Promedio de los vectores de lo que le gustó. |
| TF-IDF | Peso alto a palabras frecuentes en un ítem y raras en el resto. |
| Coseno | Parecido entre dos vectores según su ángulo. |
| Sobreespecialización | Recomendar siempre variantes de lo mismo. |

**Recorrido de la lección:** el problema → la idea → TF-IDF a mano → perfiles en código → mezclar bloques de atributos → búsqueda de vecinos → diagnóstico → práctica.

### 1. El problema

Publicás un ítem hoy. Nadie lo vio, así que el filtrado colaborativo (clases 216 y 217) no tiene nada que decir. Pero sí sabés **de qué trata**.

### 2. La intuición

Es el librero que te dice: «si te gustaron estas dos novelas policiales, mirá esta otra». No necesita saber qué compraron los demás; compara libros con libros.

![Flujo desde las descripciones hasta el ranking por similitud con el perfil del usuario](img/flujo-contenido.svg)

### 3. TF-IDF a mano

Tres descripciones: «robot espacial», «robot cocinero», «chef cocinero». La rareza de una palabra (IDF) en su versión simple es `ln(N / df)`, con `N = 3` y `df` la cantidad de descripciones que la contienen:

| Palabra | `df` | `ln(3 / df)` |
|---|---|---|
| robot | 2 | 0.405 |
| cocinero | 2 | 0.405 |
| espacial | 1 | 1.099 |
| chef | 1 | 1.099 |

«espacial» distingue mucho más que «robot». `TfidfVectorizer` de scikit-learn usa una variante suavizada, `ln((1 + N) / (1 + df)) + 1`, y normaliza cada fila a longitud 1; por eso sus números no son los de la tabla, pero el orden de importancia es el mismo.

### 4. Perfil de usuario y ranking

```python
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

titulos = ["Nave A", "Nave B", "Cocina A", "Cocina B", "Robot chef", "Estreno"]
textos = ["robot espacial nave galaxia", "nave galaxia batalla espacial",
          "chef cocina receta restaurante", "receta cocina familia",
          "robot chef cocina espacial", "batalla galaxia robot"]

vec = TfidfVectorizer()
X = vec.fit_transform(textos)                  # una fila por ítem

vistos, nota = [0, 1], np.array([5.0, 4.0])    # le gustaron las dos naves
perfil = nota @ X[vistos].toarray() / nota.sum()
puntaje = cosine_similarity(perfil[None, :], X).ravel()
puntaje[vistos] = -1                            # no repetir lo visto

for i in np.argsort(-puntaje, kind="stable")[:4]:
    print(f"{titulos[i]:11s} {puntaje[i]:.3f}")
```

«Estreno» queda primero con `0.590` aunque no tenga una sola interacción. Le sigue «Robot chef» con `0.374`; las dos recetas dan `0`, porque no comparten ninguna palabra con el perfil.

![Puntaje de cada ítem no visto frente al perfil del usuario](img/puntajes-perfil.svg)

El vocabulario manda: TF-IDF no sabe que «cohete» y «nave» se parecen. Ese salto lo dan los embeddings semánticos.

### 5. Cuando hay varios tipos de atributos

Texto, género y precio tienen escalas distintas. Si los pegás tal cual, el bloque con números más grandes decide solo. Normalizá cada bloque y dale un **peso explícito**:

```python
from scipy.sparse import csr_matrix, hstack
from sklearn.preprocessing import normalize

genero = csr_matrix([[1, 0], [1, 0], [0, 1], [0, 1], [0, 1], [1, 0]], dtype=float)
for w in [0.0, 0.5, 1.0]:                       # peso del género
    mezcla = hstack([normalize(X) * (1 - w), normalize(genero) * w]).tocsr()
    perfil = nota @ mezcla[vistos].toarray() / nota.sum()
    s = cosine_similarity(perfil[None, :], mezcla).ravel()
    print(w, s[[5, 4, 2]].round(3))             # Estreno, Robot chef, Cocina A
```

Con peso 0 solo cuenta el texto (`0.59`, `0.374`, `0`). Con peso 0.5 «Estreno» sube a `0.802` y «Robot chef» baja a `0.18`. Con peso 1 solo cuenta el género: `1`, `0`, `0`. El peso es un hiperparámetro que se valida.

### 6. Embeddings y búsqueda de vecinos

Los embeddings y la búsqueda con FAISS requieren librerías y un modelo descargado, que no están disponibles acá:

```text
from sentence_transformers import SentenceTransformer
import faiss

modelo = SentenceTransformer("all-MiniLM-L6-v2")
E = modelo.encode(textos, normalize_embeddings=True)   # vectores de norma 1
indice = faiss.IndexFlatIP(E.shape[1])                 # producto punto = coseno
indice.add(E)
```

Lo que hace un índice plano equivale a un producto matriz por vector seguido de un top-k:

```python
rng = np.random.default_rng(0)
E = rng.standard_normal((10_000, 64))
E /= np.linalg.norm(E, axis=1, keepdims=True)   # norma 1
consulta = E[123]
sim = E @ consulta                              # coseno contra todo el catálogo
top = np.argpartition(-sim, 5)[:5]              # sin ordenar los 10.000
top = top[np.argsort(-sim[top])]
print(top[0], round(float(sim[top[0]]), 3), len(top))
```

El vecino más cercano de un vector es él mismo (índice 123, similitud 1.0). El costo crece en línea con el tamaño del catálogo; los índices aproximados lo reducen a cambio de perder algún resultado (clase 222).

### 7. Diagnóstico, cuándo usarlo y qué sigue

1. **¿Aparecen similitudes por palabras vacías?** Agregá una lista de *stop words* en el idioma del texto.
2. **¿Todo el top es casi igual?** Reordená penalizando el parecido con lo ya elegido (MMR).
3. **¿Casi todo da 0?** Descripciones demasiado cortas o vocabulario que no se cruza.

Usalo con ítems nuevos, catálogos con buenas descripciones o cuando hay que explicar el porqué. No lo uses solo si querés descubrimiento fuera de lo conocido. La **clase 219** lo combina con la señal colaborativa.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Si una palabra está en todas las descripciones, ¿cuánto vale `ln(N / df)`?
2. ¿Un ítem nuevo puede recomendarse con este método?
3. Un usuario sin historial, ¿qué perfil tiene?
4. ¿Por qué hay que normalizar los embeddings antes de usar producto punto como coseno?

**Respuestas**

1. `ln(1) = 0`: no distingue nada.
2. Sí, alcanza con sus atributos.
3. Ninguno: hace falta preguntar preferencias o usar popularidad (clase 221).
4. Porque sin norma 1 los vectores largos puntúan más aunque apunten a otro lado.

### Ideas para llevarte

- Content-based compara ítems por lo que son, no por quién los consumió.
- La calidad de los atributos pone el techo.
- Cada bloque de atributos se normaliza y se pondera a propósito.
- Resuelve el ítem nuevo, no el usuario nuevo.

## 📖 Definiciones y características

- **Content-based**: usa **atributos del item** (texto, género, autor, año, precio) para recomendar. NO usa interacciones de otros usuarios (a diferencia de CF).
- **TF-IDF** (Term Frequency × Inverse Document Frequency): convierte texto en vector. Frecuencia de la palabra en el item × log(N / docs que contienen la palabra).
- **Item profile**: vector que representa al item. Para texto: TF-IDF. Para géneros: multi-hot. Para mix: concatenación.
- **User profile**: vector que representa el "gusto" del user. Típicamente: media (ponderada por rating) de los item profiles que consumió.
- **Cosine similarity**: ángulo entre vectores, robusto a magnitud. Default para content-based.
- **Embedding semántico**: vector denso (e.g. 384-dim) de un modelo pre-entrenado (BERT, MiniLM) que captura significado, no solo palabras exactas. "Auto" y "carro" → similar.
- **Serendipia**: probabilidad de descubrir algo inesperado. Content-based la mata (recomienda variantes de lo conocido). CF sufre menos.

## 📂 Dataset / recursos

- **Dataset**: MovieLens + sinopsis (de TMDB API) o `kaggle/the-movies-dataset`.
- Librerías: `scikit-learn` (TfidfVectorizer), `sentence-transformers`, opcional `faiss-cpu`.

## 🧪 Ejercicios

1. **TF-IDF base**: cargar movies con `title + overview + genres`. `TfidfVectorizer(max_features=10000, ngram_range=(1,2))`. Matrix shape `(n_items, 10000)`.
2. **Item-item similarity**: `cosine_similarity(tfidf_matrix)`. Para *Toy Story*, mostrar top-10 más similares — deberían ser otras animaciones.
3. **User profile**: para `user_id=42`, tomar items rateados ≥4. `user_profile = mean(item_profiles)` (ponderado por rating). Recomendar top-10.
4. **Embeddings modernos**: `model = SentenceTransformer('all-MiniLM-L6-v2')`. Generar embeddings de cada movie. Comparar top-10 de TF-IDF vs embeddings — los embeddings entienden semántica.
5. **FAISS rápido**: `index = faiss.IndexFlatIP(384); index.add(embeddings)`. `index.search(user_profile, k=10)` → top-10 exacto; con índice plano el costo crece linealmente con la cantidad de items (medilo).

## 📝 Homework verificable

Notebook con:

1. Recomendador content-based con sentence-transformers sobre MovieLens + sinopsis (10K movies).
2. FAISS index para retrieval <10 ms p99.
3. Comparativa con CF (Clase 216-217): NDCG@10, coverage (% items recomendados al menos una vez), diversidad (1 - avg intra-list similarity).
4. Demonstración cold-start: agregar una "movie nueva" sin ratings; verificar que content-based la recomienda; CF no.
5. README discutiendo: cuándo content-based gana (cold-start, niche items), cuándo pierde (filter bubble, serendipia baja).

**Criterio de aceptación**: content-based recomienda la movie nueva sin ratings (CF la ignora); coverage de content-based es ≥CF; el estudiante justifica un hybrid (Clase 219).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| TF-IDF gigante: shape (10K items, 100K features) | Sin `max_features` o stopwords. **Fix**: `max_features=10000, stop_words='english'`. |
| Recomendaciones todas iguales: variantes del mismo film | Sobreespecialización (filter bubble). **Fix**: agregar diversity penalty (MMR — Maximal Marginal Relevance). |
| User profile vacío para new user | No tiene interactions todavía. **Fix**: onboarding explícito ("elegí 3 géneros") o popular fallback. |
| Embeddings de 100K items en RAM = 150 MB | Es OK pero el cosine_similarity 100K × 100K = 40 GB. **Fix**: FAISS con `IndexFlatIP` o `IndexIVFFlat`. |
| Multi-hot de géneros domina el TF-IDF | Concatenaste sin normalizar. **Fix**: normalizar cada bloque (L2-normalize) antes de concatenar; o usar weighted combination. |
| `sentence-transformers` tarda mucho al cargar modelo | Es lento la primera vez (download del checkpoint). **Fix**: cachear; usar `device='cuda'` si hay GPU. |

## ❓ Preguntas frecuentes

**❓ ¿Content-based vs CF?**

Resuelven cosas distintas, y la mejor solución suele ser **hybrid** (Clase 219).
- **Content-based**: maneja item cold-start, explica por qué ("te recomendamos X porque te gustó Y, ambos de género acción"), pero filter bubble.
- **CF**: capta señales sociales (a gente como vos le gustó), serendipia, pero no funciona con items nuevos.

**❓ ¿TF-IDF o embeddings?**

Embeddings (`sentence-transformers`) ganan en calidad semántica. TF-IDF gana en velocidad de inferencia y simplicidad. Para 2026 greenfield: empezá con embeddings, agregá FAISS para retrieval.

**❓ ¿Cómo combino texto + features categóricas?**

Tres opciones: (1) concatenar TF-IDF + one-hot (escalado), (2) entrenar un modelo de feature embedding (fastText, USE) sobre todo, (3) usar metadata como features adicionales en LightFM (Clase 222).

**❓ ¿`sentence-transformers` modelo elijo?**

- **all-MiniLM-L6-v2**: 384-dim, rápido, buena calidad. Default razonable.
- **all-mpnet-base-v2**: 768-dim, mejor calidad, ~3× más lento.
- **multilingual**: `paraphrase-multilingual-MiniLM-L12-v2`.

**❓ ¿FAISS es necesario?**

Si tenés <10K items: cosine_similarity con sklearn alcanza. Si tenés >100K items y latencia estricta: conviene FAISS (medí antes contra NumPy). Para 1M+ items y escala: FAISS con índices avanzados (HNSW, IVF) o Milvus/Pinecone (managed vector DBs).

**❓ ¿Y los embeddings de OpenAI?**

`text-embedding-3-small`/`large` son fuertes; pagás por inference + lock-in. Para empezar/offline: sentence-transformers gratis. Para producción con presupuesto: OpenAI / Cohere / Voyage.

## 🔗 Referencias

- Aggarwal, C. *Recommender Systems: The Textbook* (Springer, 2016), **cap. 4** — *Content-Based Recommender Systems*.
- [sklearn TfidfVectorizer](https://scikit-learn.org/1.8/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html).
- [`sentence-transformers`](https://www.sbert.net/) — modelo pre-entrenados.
- [FAISS](https://github.com/facebookresearch/faiss) — similarity search.
- Carbonell & Goldstein, *The Use of MMR, Diversity-Based Reranking for Reordering Documents* (1998) — para combatir filter bubble.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-218-content-based-filtering-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-218-content-based-filtering-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 219 — Recomendadores híbridos](../219-recomendadores-hibridos/README.md)
