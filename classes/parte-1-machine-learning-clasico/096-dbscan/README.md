# Clase 096 — DBSCAN

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 9**. ⏱️ Duración estimada: **55 min**.

> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno aplique **DBSCAN** (Density-Based Spatial Clustering of Applications with Noise) para descubrir clusters de forma arbitraria e identificar outliers nativamente, sin tener que predefinir `k` como en K-Means. Que sepa elegir `eps` con un k-distance plot y entienda cuándo conviene escalar a **HDBSCAN**.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Ejecutar DBSCAN** con `sklearn.cluster.DBSCAN` y tunear `eps` y `min_samples` para un dataset 2D.
2. **Elegir `eps`** mirando el codo del k-distance plot (no a ojo).
3. **Identificar outliers** vía la etiqueta `-1` que DBSCAN asigna a los puntos ruido.
4. **Distinguir** core / border / noise points y entender la noción de density-reachable.
5. **Comparar** DBSCAN vs K-Means y saber cuándo usar **HDBSCAN** (eps variable, clusters de densidad mixta).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Intuición de densidad vs centroides | DBSCAN encuentra "regiones densas" — no necesita `k` ni asume forma esférica. |
| 2 | Hiperparámetros `eps` y `min_samples` | Son los dos botones del modelo. Mal puestos = un solo cluster gigante o todo ruido. |
| 3 | Core / border / noise points | Vocabulario base para leer la salida y depurar. |
| 4 | k-distance plot para elegir `eps` | Método estándar para no ir a ciegas. |
| 5 | Etiqueta `-1` y detección de outliers | DBSCAN es de los pocos clusterers que detecta anomalías sin un modelo aparte. |
| 6 | Limitaciones: densidad uniforme, curse of dimensionality | Por qué falla en datasets reales con clusters de densidades distintas. |
| 7 | HDBSCAN como evolución | `eps` jerárquico: maneja densidad variable y suele ser el default moderno. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| `eps` | Radio de la vecindad alrededor de cada punto. |
| `min_samples` | Cuántos puntos (contándose) tiene que haber en ese radio para ser *core*. |
| Core | Punto en zona densa; puede extender el grupo. |
| Border | Está al alcance de un core, pero no es core. |
| Ruido | No es core ni border; recibe la etiqueta `-1`. |

**Recorrido de la lección:** el problema → densidad como criterio → clasificación a mano → código → elegir `eps` → densidades distintas → práctica.

### 1. El problema

K-Means (clase 095) obliga a elegir `K`, asigna **todos** los puntos a algún grupo y separa con fronteras rectas. Con dos medias lunas entrelazadas o con datos que incluyen basura, eso falla.

### 2. La intuición

Mirá una plaza desde arriba. Un grupo es una multitud donde podés pasar de persona en persona sin dar un salto largo. Alguien parado en la orilla pertenece al grupo, pero no lo extiende. Alguien solo en una esquina no pertenece a ninguno.

### 3. Un ejemplo para hacer a mano

Puntos en una recta: `1, 1.5, 2, 2.5, 5`, con `eps = 0.6` y `min_samples = 3`.

| Punto | Vecinos dentro de 0.6 (contándose) | Tipo |
|---|---|---|
| 1 | 1, 1.5 (2) | border: toca al core 1.5 |
| 1.5 | 1, 1.5, 2 (3) | core |
| 2 | 1.5, 2, 2.5 (3) | core |
| 2.5 | 2, 2.5 (2) | border: toca al core 2 |
| 5 | 5 (1) | ruido |

Como los dos core se alcanzan entre sí, forman un solo cluster que arrastra sus bordes.

![Puntos core, border y ruido, con el radio eps de un core](img/tipos-de-punto.svg)

```python
import numpy as np
from sklearn.cluster import DBSCAN

P = np.array([1, 1.5, 2, 2.5, 5]).reshape(-1, 1)
modelo = DBSCAN(eps=0.6, min_samples=3).fit(P)

print("etiquetas:", modelo.labels_)                # -1 es ruido
print("índices core:", modelo.core_sample_indices_)
```

El cluster crece **solo a través de los core**. Esa regla evita que un punto poco denso haga de puente entre dos grupos. Un border al alcance de dos clusters queda en el que lo reclame primero, así que su etiqueta puede depender del orden de las filas.

### 4. Las lunas, y la sensibilidad a `eps`

```python
from sklearn.datasets import make_moons
from sklearn.metrics import adjusted_rand_score

X, y = make_moons(300, noise=0.05, random_state=42)

for eps in (0.05, 0.1, 0.2, 0.3, 0.5):
    pred = DBSCAN(eps=eps, min_samples=5).fit_predict(X)
    print(eps, "clusters:", pred.max() + 1, "ruido:", (pred == -1).sum(),
          "ARI:", round(adjusted_rand_score(y, pred), 2))
```

| `eps` | Clusters | Ruido | ARI | Lectura |
|---|---|---|---|---|
| 0.05 | 7 | 260 | 0.01 | Casi todo es ruido. |
| 0.1 | 7 | 13 | 0.38 | Las lunas se rompen en pedazos. |
| 0.2 | 2 | 0 | 1.0 | Correcto. |
| 0.3 | 2 | 0 | 1.0 | Correcto. |
| 0.5 | 1 | 0 | 0.0 | Las lunas se fusionan. |

El ARI compara con las lunas reales (1 es coincidencia perfecta). En un problema sin etiquetas no lo tenés: mirás cantidad de grupos, porcentaje de ruido y estabilidad al mover un poco `eps`.

### 5. Elegir `eps` con la curva de distancias

Si `min_samples = 5`, un punto es core cuando la distancia a su quinto vecino (contándose) es menor o igual que `eps`. Calculamos esa distancia para todos y la ordenamos.

```python
from sklearn.neighbors import NearestNeighbors

distancias, _ = NearestNeighbors(n_neighbors=5).fit(X).kneighbors(X)   # incluye al propio punto
k_dist = np.sort(distancias[:, -1])

print(np.percentile(k_dist, [50, 90, 95, 99, 100]).round(3))
```

La mediana es `0.079`, el percentil 99 `0.155` y el máximo `0.174`. Con `eps = 0.2`, entonces, **todos** los puntos son core, lo que coincide con el cero ruido de la tabla.

![Distancia al quinto vecino ordenada, con la línea de eps igual a 0.2](img/k-distancia.svg)

En la curva buscás el punto donde deja de crecer despacio y se dispara. Es una guía visual, no un número exacto; en datos casi sin ruido, como estos, el codo es suave. Probá valores alrededor y quedate con una zona estable.

### 6. El límite: densidades distintas

Dos grupos apretados y cercanos más un grupo muy disperso. Un `eps` chico rompe al disperso; uno grande fusiona los apretados.

```python
from sklearn.cluster import HDBSCAN

rng = np.random.default_rng(42)
M = np.vstack([rng.normal([0, 0], 0.15, (200, 2)),
               rng.normal([1.2, 0], 0.15, (200, 2)),
               rng.normal([6, 0], 1.2, (200, 2))])
real = np.repeat([0, 1, 2], 200)

for eps in (0.2, 0.3, 0.4, 0.8):
    pred = DBSCAN(eps=eps, min_samples=5).fit_predict(M)
    print(eps, pred.max() + 1, (pred == -1).sum(), round(adjusted_rand_score(real, pred), 2))

pred = HDBSCAN(min_cluster_size=20, copy=True).fit_predict(M)
print("HDBSCAN", pred.max() + 1, (pred == -1).sum(), round(adjusted_rand_score(real, pred), 2))
```

DBSCAN pasa de 8 clusters (`eps` 0.3) a 4 (`eps` 0.4) sin acertar los 3. `HDBSCAN`, incluido en `sklearn.cluster`, encuentra **3** grupos, deja 13 puntos como ruido y logra ARI `0.97`: explora muchos niveles de densidad y conserva los grupos más persistentes.

![El mismo dataset de densidades mixtas con DBSCAN y con HDBSCAN](img/densidades.svg)

### Diagnóstico y cuándo usarlo

| Síntoma | Qué probar |
|---|---|
| Casi todo es `-1` | Subir `eps` o bajar `min_samples`. |
| Un único cluster gigante | Bajar `eps`. |
| Muchos clusters diminutos | Subir `min_samples` o `eps`. |
| Resultados raros con columnas en unidades distintas | Escalar antes. |
| Grupos de densidades muy diferentes | HDBSCAN. |

Usalo cuando las formas son irregulares, hay ruido y la distancia tiene sentido. En muchas dimensiones las distancias tienden a parecerse y la densidad pierde significado. No tiene `predict`: para filas nuevas necesitás otra estrategia. En la **clase 097** vas a ver jerarquías y otras definiciones de grupo.

### Practicá antes de los ejercicios

1. Con `min_samples = 3`, un punto tiene un solo vecino además de sí mismo, y ese vecino es core. ¿Qué es?
2. Si subís `min_samples` sin tocar `eps`, ¿esperás más o menos ruido?
3. ¿La etiqueta `-1` demuestra que un punto es un fraude?
4. ¿Por qué un border no extiende el cluster?

**Respuestas**

1. Border.
2. Más, o igual: se exige más densidad.
3. No: solo dice que está en una zona poco densa con estos parámetros.
4. Porque no cumple `min_samples`; la expansión pasa únicamente por los core.

### Ideas para llevarte

- DBSCAN define grupos como zonas densas conectadas.
- `eps` depende de la escala; revisá la curva de distancias.
- El ruido es una salida del modelo, no una conclusión de negocio.
- Un solo `eps` no sirve para densidades muy distintas.

## 📖 Definiciones y características

**DBSCAN**
: Algoritmo de clustering basado en densidad. Agrupa puntos que están densamente conectados y marca como ruido los que quedan en regiones de baja densidad. **No requiere `k`**. Con índice espacial y pocas dimensiones suele rondar `O(n log n)`; en el peor caso es `O(n²)`.

**`eps` (epsilon)**
: Radio de la vecindad alrededor de cada punto. Define qué se considera "cerca". Es el hiperparámetro más sensible — un cambio chico colapsa o explota los clusters.

**`min_samples`**
: Cantidad mínima de puntos (incluyendo el propio) dentro de `eps` para que un punto se considere **core**. Reglas orientativas para empezar: `dim + 1` como piso o `2 * dim`; típicamente 4–10 para 2D.

**Core point**
: Punto con al menos `min_samples` vecinos dentro de `eps`. Es el "núcleo" desde el cual crece el cluster.

**Border point**
: Punto que está dentro del `eps` de un core, pero él mismo no tiene `min_samples` vecinos. Pertenece al cluster pero no propaga.

**Noise point (outlier)**
: Punto que no es core ni border. DBSCAN lo etiqueta como `-1`. Sale gratis del modelo, sin entrenar un detector aparte.

**Density-reachable**
: Relación que conecta dos puntos vía una cadena de core points. Es la definición formal de "pertenecer al mismo cluster" en DBSCAN.

**HDBSCAN** (Hierarchical DBSCAN)
: Evolución de DBSCAN que reemplaza `eps` por una jerarquía. Maneja clusters de densidades distintas, expone un parámetro más intuitivo (`min_cluster_size`) y devuelve probabilidades de pertenencia. Es el default moderno para clustering no supervisado.

## 📂 Dataset / recursos

- `make_moons(n_samples=1000, noise=0.05)` de scikit-learn — dos lunas entrelazadas, el caso canónico donde K-Means falla y DBSCAN brilla.
- `make_blobs` con densidades distintas para mostrar la limitación de DBSCAN y motivar HDBSCAN.

## 🧪 Ejercicios

**1.** **DBSCAN sobre moons.** Entrená `DBSCAN(eps=0.2, min_samples=5)` sobre `make_moons`. Graficá los clusters y contá cuántos puntos quedaron como `-1`.

**2.** **K-distance plot.** Calculá la distancia al k-ésimo vecino más cercano (`k=min_samples`) para todos los puntos, ordenala y graficala. Identificá el codo y usalo como `eps`.

**3.** **Sensibilidad a `eps`.** Probá `eps ∈ {0.05, 0.1, 0.2, 0.5}` y reportá número de clusters y % de ruido en cada caso. Mostrá cómo `eps` chico = todo ruido y `eps` grande = un cluster.

**4.** **DBSCAN vs K-Means.** Sobre el mismo `make_moons`, corré ambos con `k=2`. Mostrá visualmente que K-Means parte las lunas por la mitad y DBSCAN las separa bien.

**5.** **HDBSCAN sobre densidades mixtas.** Generá dos blobs apretados y cercanos (desvío 0.15, centros en x = 0 y 1.2) y uno disperso (desvío 1.2, centro en x = 6), 200 puntos cada uno. Probá `eps ∈ {0.2, 0.3, 0.4, 0.8}` en DBSCAN y compará con `HDBSCAN(min_cluster_size=20)`.

## 📝 Homework verificable

Notebook que sobre un dataset 2D sintético (moons + outliers inyectados a mano) haga: (a) k-distance plot y elección razonada de `eps`; (b) DBSCAN con esos hiperparámetros; (c) reporte de % de outliers detectados vs inyectados; (d) comparación visual con K-Means; (e) corrida con HDBSCAN sobre blobs de densidad mixta.

**Criterio de aceptación:** `eps` justificado con el codo del k-distance plot (no a ojo). DBSCAN recupera al menos el 80% de los outliers inyectados. La comparación con K-Means muestra explícitamente la falla de los centroides en datos no convexos.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Elegir `eps` a ojo y obtener un solo cluster o todo ruido | El parámetro es altamente sensible y depende de la escala de las features. **Fix**: hacé el **k-distance plot** (`NearestNeighbors(n_neighbors=min_samples).kneighbors`), ordená las distancias y agarrá el codo. Eso es el método estándar, no ir tanteando. |
| DBSCAN sobre features sin escalar | `eps` es una distancia euclidiana; si una feature va de 0–1 y otra de 0–10000, domina la segunda. **Fix**: `StandardScaler` o `MinMaxScaler` siempre antes. |
| `min_samples=1` o muy bajo | Con 1, todo punto es core y no hay ruido; con 2, basta un vecino para ser core y las cadenas de puntos pueden fusionar clusters. **Fix**: subirlo (como punto de partida, `2 * dim`). |
| Aplicar DBSCAN en alta dimensión (>10) | Curse of dimensionality: las distancias se "achatan" y `eps` deja de discriminar. **Fix**: reducí con PCA/UMAP antes, o usá HDBSCAN que es algo más robusto. |
| Pedirle `predict()` a DBSCAN | DBSCAN **no tiene** `predict` — no hay forma natural de asignar un punto nuevo a un cluster. **Fix**: usar `fit_predict` para los datos de entrenamiento, o entrenar un clasificador aparte sobre las etiquetas si necesitás predecir online. |

## ❓ Preguntas frecuentes

**❓ ¿K-Means o DBSCAN?**

**K-Means** si los clusters son aproximadamente esféricos, de tamaño parecido, y sabés (o podés estimar) `k`. **DBSCAN** si los clusters tienen forma arbitraria, no sabés cuántos hay, o necesitás detectar outliers en la misma pasada. Para producción moderna: **HDBSCAN** suele ganar a ambos cuando no tenés intuición previa.

**❓ ¿Por qué DBSCAN devuelve `-1`?**

Es la etiqueta convencional para **noise points** — puntos que no pertenecen a ningún cluster. No es un cluster más, es la salida natural del algoritmo para outliers.

**❓ ¿Cómo elijo `min_samples`?**

Punto de partida: `min_samples = 2 * dim`. Para 2D, usá 4. Para 3D, 6. Más grande = clusters más robustos pero más ruido. En la práctica, `min_samples` mueve menos la aguja que `eps`.

**❓ ¿DBSCAN escala a millones de puntos?**

El índice (`algorithm='ball_tree'` o `'kd_tree'`) acelera la búsqueda de vecinos en pocas dimensiones, pero el costo puede acercarse a `O(n²)` y la memoria crece con la cantidad de vecinos. Para datasets grandes, evaluá `sklearn.cluster.HDBSCAN` u `OPTICS` (otro algoritmo basado en densidad, no una aproximación) midiendo tiempo y memoria.

**❓ ¿Cuándo HDBSCAN vence a DBSCAN?**

Siempre que los clusters tengan **densidades distintas** entre sí. DBSCAN usa un `eps` global; HDBSCAN construye una jerarquía y elige el corte óptimo por cluster. Además expone `min_cluster_size` que es más intuitivo de tunear que `eps`.

## 🔗 Referencias

- Géron, **cap. 9** § "DBSCAN".
- [scikit-learn DBSCAN user guide](https://scikit-learn.org/1.8/modules/clustering.html#dbscan)
- [HDBSCAN docs](https://hdbscan.readthedocs.io/) (scikit-learn ya incluye `sklearn.cluster.HDBSCAN`)
- Ester et al. (1996), *A Density-Based Algorithm for Discovering Clusters in Large Spatial Databases with Noise* — paper original.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-096-dbscan-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-096-dbscan-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 097 — Agglomerative, BIRCH, Mean Shift, Affinity Propagation, Spectral](../097-clustering-agglomerative-birch-mean-shift-affinity-propagation-spectra/README.md)
