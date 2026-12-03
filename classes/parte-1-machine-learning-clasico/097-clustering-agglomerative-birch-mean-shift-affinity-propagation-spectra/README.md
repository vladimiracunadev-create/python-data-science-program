# Clase 097 — Agglomerative, BIRCH, Mean Shift, Affinity Propagation, Spectral

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 9** § *Other Clustering Algorithms*. ⏱️ Duración estimada: **70 min**.

> 🎚️ **Nivel:** Avanzado

---

## 🎯 Objetivo

Que el alumno conozca el zoológico de algoritmos de clustering más allá de K-Means y DBSCAN — **Agglomerative** (jerárquico, lee dendrogramas), **BIRCH** (escalable a millones de filas), **Mean Shift** (denso, sin especificar k), **Affinity Propagation** (elige exemplars por message-passing) y **Spectral Clustering** (clustering vía autovectores del grafo de similitud) — y sepa cuándo elegir cada uno según tamaño del dataset, forma de los clusters y necesidad de jerarquía.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Construir un dendrograma** con `scipy.cluster.hierarchy.linkage` y cortarlo a una altura dada para obtener clusters.
2. **Elegir un linkage** (`ward`, `complete`, `average`, `single`) según la forma esperada de los clusters y conocer el efecto del *chaining* en `single`.
3. **Usar BIRCH** para datasets que no entran en memoria, ajustando `threshold` y `branching_factor`.
4. **Aplicar Mean Shift** ajustando `bandwidth` (con `estimate_bandwidth`) y entender por qué descubre el número de clusters automáticamente.
5. **Decidir entre Affinity Propagation y Spectral Clustering** según escalabilidad (AP es O(n²) en memoria) y geometría (Spectral funciona en clusters no convexos).

## 🗺️ Temas

| # | Algoritmo | Hiperparámetro clave | k a priori | Complejidad | Cuándo usarlo |
|---|---|---|---|---|---|
| 1 | **Agglomerative** | `linkage`, `n_clusters` o `distance_threshold` | Sí (o threshold) | O(n³) / O(n² log n) | Querés jerarquía + dendrograma; n ≤ ~10k. |
| 2 | **BIRCH** | `threshold`, `branching_factor` | Opcional | O(n) | Datasets grandes (millones) que no entran en RAM. |
| 3 | **Mean Shift** | `bandwidth` | No | O(n²) por iter | Modos de densidad; clusters de tamaño/forma libre. |
| 4 | **Affinity Propagation** | `damping`, `preference` | No | O(n²·T) | Pocos puntos, querés *exemplars* reales del dataset. |
| 5 | **Spectral** | `n_clusters`, `affinity` (rbf/knn) | Sí | O(n³) (eigen) | Clusters no convexos, manifolds, grafos. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| *Linkage* | Regla para medir la distancia entre dos grupos. |
| Dendrograma | Árbol que muestra qué se fusionó y a qué altura. |
| *Exemplar* | Fila real elegida como representante de su grupo. |
| *Bandwidth* | Radio de la ventana con la que Mean Shift mira la densidad. |
| Grafo de similitud | Puntos unidos con los que se les parecen. |

**Recorrido de la lección:** cinco ideas de "grupo" → fusiones a mano → linkage → BIRCH → Mean Shift y Affinity Propagation → Spectral → práctica.

### 1. El problema: no hay una sola definición de grupo

K-Means entiende "cercano a un centro" y DBSCAN "zona densa conectada". Según la forma de los datos, el tamaño y lo que necesitás entregar, conviene otra definición:

| Algoritmo | Su idea, en criollo |
|---|---|
| Agglomerative | Voy juntando los dos grupos más parecidos. |
| BIRCH | Primero resumo los datos y agrupo los resúmenes. |
| Mean Shift | Cada punto sube hacia la zona más poblada. |
| Affinity Propagation | Los puntos votan quién los representa. |
| Spectral | Corto el grafo por donde las conexiones son débiles. |

### 2. Intuición de la jerarquía: un árbol familiar

En lugar de pedir "dame 3 grupos", registrás toda la historia de fusiones. Después decidís a qué altura cortar, como quien elige entre ver familias, ramas o clanes.

### 3. Un ejemplo para hacer a mano

Puntos `0, 1, 4, 6, 13`, con **single linkage** (distancia entre los dos más cercanos):

1. `0` y `1` están a 1: se fusionan.
2. `4` y `6` están a 2: se fusionan.
3. Entre `{0,1}` y `{4,6}` la mínima es `4 − 1 = 3`: se fusionan.
4. Falta `13`, a `13 − 6 = 7`.

Con **complete linkage** (los dos más lejanos) las alturas son 1, 2, 6 y 13; con **average**, 1, 2, 4.5 y 10.25.

![Dendrograma de cinco puntos con single linkage y un corte que deja tres grupos](img/dendrograma.svg)

```python
import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage

P = np.array([[0], [1], [4], [6], [13]], dtype=float)

for metodo in ("single", "complete", "average", "ward"):
    Z = linkage(P, method=metodo)                 # cada fila: grupo, grupo, altura, tamaño
    print(metodo, Z[:, 2].round(2))

Z = linkage(P, method="single")
print(fcluster(Z, t=2.5, criterion="distance"))   # cortar a altura 2.5
```

Cortar a 2.5 aplica las dos primeras fusiones y deja `{0,1}`, `{4,6}` y `{13}`. Las alturas de `ward` miden cuánto crece la dispersión interna y no se comparan directamente con las de los otros métodos. Una fusión hecha **nunca se deshace**: un error temprano se arrastra.

### 4. El linkage cambia la forma que podés encontrar

```python
from sklearn.cluster import AgglomerativeClustering
from sklearn.datasets import make_moons
from sklearn.metrics import adjusted_rand_score

X, y = make_moons(300, noise=0.05, random_state=42)

for metodo in ("ward", "complete", "average", "single"):
    pred = AgglomerativeClustering(n_clusters=2, linkage=metodo).fit_predict(X)
    print(metodo, round(adjusted_rand_score(y, pred), 2))
```

ARI: ward `0.52`, complete `0.40`, average `0.31`, single `1.0`. El **encadenamiento**, que suele ser el defecto de `single`, aquí es la virtud: sigue la curva de cada luna. Con ruido que forme un puente entre ambas, ese mismo comportamiento las uniría.

![Las dos lunas agrupadas con ward linkage y con single linkage](img/lunas-linkage.svg)

Para otra métrica se usa el parámetro `metric` (por ejemplo `metric="manhattan"` con `linkage="average"`).

### 5. BIRCH: resumir antes de agrupar

BIRCH lee los datos y mantiene un árbol de resúmenes (cantidad, suma y suma de cuadrados). `threshold` limita el radio de cada resumen.

```python
from sklearn.cluster import Birch
from sklearn.datasets import make_blobs

B, yb = make_blobs(600, centers=3, cluster_std=0.7, random_state=42)

for umbral in (0.1, 0.5, 1.0):
    modelo = Birch(threshold=umbral, n_clusters=3).fit(B)
    print(umbral, len(modelo.subcluster_centers_),
          round(adjusted_rand_score(yb, modelo.labels_), 2))
```

Los 600 puntos se resumen en 259, 32 o 7 subgrupos, y en los tres casos el ARI final es `1.0`. En datos más difíciles, resumir demasiado puede costar calidad. Sirve para muchas filas con pocas columnas y admite `partial_fit`.

### 6. Mean Shift y Affinity Propagation: `K` sale solo, pero no gratis

Mean Shift mueve una ventana hacia el promedio de los puntos que contiene hasta que se detiene. La implementación de scikit-learn usa una ventana **plana** (todos los puntos dentro del radio pesan igual).

```python
from sklearn.cluster import AffinityPropagation, MeanShift, estimate_bandwidth

for q in (0.1, 0.3, 0.5):
    ancho = estimate_bandwidth(B, quantile=q)
    etiquetas = MeanShift(bandwidth=ancho).fit_predict(B)
    print("quantile", q, "ancho", round(float(ancho), 2), "grupos", len(set(etiquetas)))

for preferencia in (None, -20):
    ap = AffinityPropagation(preference=preferencia, damping=0.9,
                             max_iter=1000, random_state=0).fit(B)
    print("preference", preferencia, "exemplars", len(ap.cluster_centers_indices_))
```

Con `quantile` 0.1, 0.3 y 0.5, Mean Shift entrega 5, 3 y 2 grupos. Affinity Propagation da 3 exemplars con la preferencia por defecto (la mediana de las similitudes) y 9 con `-20`. No elegiste `K`, pero elegiste otro control que lo determina.

### 7. Spectral: cambiar de espacio antes de agrupar

Construye un grafo de similitud, calcula autovectores de su Laplaciano y agrupa en esas coordenadas. Dos anillos concéntricos, imposibles para un centro por grupo, quedan separados porque no hay conexiones fuertes entre ellos.

```python
from sklearn.cluster import KMeans, SpectralClustering
from sklearn.datasets import make_circles

C, yc = make_circles(500, factor=0.5, noise=0.05, random_state=42)
km = KMeans(2, n_init=10, random_state=0).fit_predict(C)
sp = SpectralClustering(2, affinity="nearest_neighbors", random_state=42).fit_predict(C)
print(round(adjusted_rand_score(yc, km), 2), round(adjusted_rand_score(yc, sp), 2))
```

K-Means queda en `-0.0` (azar); Spectral en `1.0`.

### Diagnóstico, elección y puente

- ¿Necesitás la jerarquía? Agglomerative, con un tamaño moderado.
- ¿Muchísimas filas y pocas columnas? BIRCH.
- ¿Querés modos de densidad o representantes reales en datos chicos? Mean Shift o Affinity Propagation.
- ¿Estructuras no convexas y bien conectadas? Spectral, eligiendo `K`.

Si el resultado cambia mucho al mover poco el hiperparámetro, todavía no tenés una conclusión. La **clase 098** agrega algo que ninguno de los usos de arriba entrega: probabilidades de pertenencia.

### Practicá antes de los ejercicios

1. Entre `{0,1}` y `{4,6}`, ¿cuánto vale la distancia con complete linkage?
2. ¿Qué riesgo tiene `single`?
3. ¿Un `threshold` menor en BIRCH produce más o menos subgrupos?
4. ¿En qué se diferencia un exemplar de un centroide?

**Respuestas**

1. `6 − 0 = 6`.
2. Unir grupos distintos a través de un puente de puntos.
3. Más.
4. El exemplar es una fila real; el centroide es un promedio.

### Ideas para llevarte

- Cada algoritmo trae su propia definición de grupo.
- El dendrograma guarda la historia; el corte la convierte en etiquetas.
- No pedir `K` no significa no tener hiperparámetros.
- La forma de los datos pesa más que la fama del algoritmo.

## 📖 Definiciones y características

**Clustering aglomerativo (jerárquico)**
: Algoritmo bottom-up: arranca con cada punto como su propio cluster y en cada paso fusiona los dos clusters más cercanos hasta llegar a uno solo. Produce una **jerarquía completa** que se visualiza como dendrograma. En sklearn: `AgglomerativeClustering(n_clusters=k)` o `distance_threshold=d` (entonces `n_clusters=None`).

**Linkage**
: Criterio para medir la distancia entre dos clusters durante la fusión. Las cuatro opciones que importan:
  - **`ward`** (default sklearn): minimiza la varianza intra-cluster al fusionar. Tiende a producir clusters de tamaño parecido. Solo con distancia euclidiana.
  - **`complete`** (max-linkage): distancia entre los dos puntos más lejanos. Produce clusters compactos.
  - **`average`**: promedio de todas las distancias entre puntos de ambos clusters. Compromiso razonable.
  - **`single`** (min-linkage): distancia entre los dos puntos más cercanos. Sufre *chaining* — un puente fino de puntos une dos clusters que deberían quedar separados.

**Dendrograma**
: Diagrama de árbol invertido que muestra el orden y la altura (= distancia entre clusters fusionados) de cada merge. Cortar con una línea horizontal a altura `h` da los clusters resultantes. Se grafica con `scipy.cluster.hierarchy.dendrogram(Z)` donde `Z = linkage(X, method='ward')`.

**BIRCH (Balanced Iterative Reducing and Clustering using Hierarchies)**
: Algoritmo de dos pasos para datasets enormes. (1) Recorre los datos una sola vez construyendo un **CF-tree** (Clustering Feature tree) que comprime puntos en sub-clusters compactos. (2) Aplica un clustering tradicional sobre los sub-clusters. Streaming-friendly (online). Hiperparámetros: `threshold` (radio máximo de un sub-cluster — más chico, más sub-clusters) y `branching_factor` (hijos máximos por nodo).

**Mean Shift**
: Algoritmo basado en densidad. Cada punto "trepa" iterativamente hacia el modo (máximo local) de la densidad estimada con una ventana plana (en scikit-learn) de radio `bandwidth`. Puntos que convergen al mismo modo forman un cluster. No requiere k. Sensible al `bandwidth`: chico → muchos clusters chiquitos; grande → todo un cluster. `sklearn.cluster.estimate_bandwidth(X)` da un valor de arranque razonable.

**Bandwidth**
: Radio de la ventana en Mean Shift. Análogo conceptual al `eps` de DBSCAN — define qué tan "lejos" mira cada punto para estimar densidad.

**Affinity Propagation**
: Algoritmo de *message passing* entre puntos. Cada punto manda dos tipos de mensajes (*responsibility* y *availability*) a los demás hasta que emerge un subconjunto de **exemplars** (puntos representativos reales del dataset) y cada otro punto se asigna al exemplar más afín. No requiere k. **Caro**: O(n²) en memoria y O(n²·T) en tiempo — no escala más allá de unos miles de puntos. Hiperparámetros: `damping` (entre 0.5 y 1, para evitar oscilaciones) y `preference` (controla cuántos exemplars emergen).

**Spectral Clustering**
: Construye una **matriz de similitud** S (típicamente con kernel RBF o k-NN), calcula el grafo Laplaciano L = D − S, toma los k autovectores de menor autovalor, los apila como nuevas features y corre K-Means en ese embedding. Funciona donde K-Means falla: clusters no convexos, dos lunas entrelazadas, círculos concéntricos. Cuello de botella: eigendecomposición O(n³).

**Similarity matrix**
: Matriz n×n donde `S[i,j]` mide qué tan parecidos son los puntos i y j (alta similitud = cerca). Es la entrada de Spectral y Affinity Propagation. Para Spectral con kernel RBF: `S[i,j] = exp(-γ · ||xᵢ − xⱼ||²)`.

## 📂 Dataset / recursos

- **`make_blobs`** (sklearn) — para Agglomerative y BIRCH (clusters convexos).
- **`make_moons`** y **`make_circles`** — clusters no convexos, donde Spectral brilla y K-Means/Agglomerative-ward fallan.
- Dataset opcional escalable: generá 1M de puntos sintéticos para probar BIRCH vs K-Means en tiempo y memoria.

## 🧪 Ejercicios

**1.** **Dendrograma sobre `make_blobs`.** Generá 50 puntos en 4 blobs. Calculá `Z = linkage(X, method='ward')` y graficá el dendrograma. Cortá a una altura que dé 4 clusters. Comparalo con `AgglomerativeClustering(n_clusters=4)`.

**2.** **Linkage comparison.** Sobre `make_moons(n_samples=300, noise=0.05)`, ajustá `AgglomerativeClustering(n_clusters=2)` con `linkage='ward'`, `'complete'`, `'average'`, `'single'`. Ploteá los 4 resultados lado a lado. ¿Cuál recupera las dos lunas? ¿Por qué?

**3.** **BIRCH escalable.** Generá 100k puntos con `make_blobs`. Medí tiempo y memoria de `BIRCH(n_clusters=5)` vs `KMeans(n_clusters=5)`. Variá `threshold` ∈ {0.1, 0.5, 1.0} y mostrá cómo cambia el número de sub-clusters internos del CF-tree.

**4.** **Mean Shift sin saber k.** Sobre 3 blobs claros, corré `MeanShift(bandwidth=estimate_bandwidth(X, quantile=0.2))`. Verificá que recupera 3 clusters automáticamente. Después poné `quantile=0.5` y observá cómo colapsa a menos clusters.

**5.** **Spectral vs K-Means en `make_circles`.** Generá dos círculos concéntricos con `make_circles(n_samples=500, factor=0.5, noise=0.05)`. Ajustá `KMeans(n_clusters=2)` y `SpectralClustering(n_clusters=2, affinity='nearest_neighbors')`. Graficá ambos. Documentá por qué Spectral funciona y K-Means no.

## 📝 Homework verificable

Notebook con: (a) dendrograma de `load_iris().data` usando `ward` linkage, cortado para obtener 3 clusters; (b) tabla comparativa de **Adjusted Rand Index** entre las labels verdaderas y las predichas por Agglomerative, BIRCH, Mean Shift, Affinity Propagation y Spectral — corriendo los 5 sobre el mismo Iris; (c) gráfico 2D (con las 2 primeras PCs) coloreado por las labels de cada método; (d) párrafo justificando qué método ganó y por qué.

**Criterio de aceptación:** el dendrograma se visualiza correctamente con eje y = distancia. La tabla muestra ARI ∈ [-1, 1] para los 5 métodos. Con las features de Iris **sin escalar** y `random_state=42` en Spectral, Spectral y Agglomerative-ward deben superar 0.7.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `AgglomerativeClustering` con `linkage='ward'` y otra métrica tira `ValueError` | `ward` solo soporta distancia euclidiana. **Fix**: cambiá a `linkage='average'` o `'complete'` si necesitás otra métrica (`metric='manhattan'` o `'cosine'`). |
| Dendrograma con miles de hojas, ilegible | Demasiados puntos. **Fix**: pasale `truncate_mode='lastp', p=30` a `scipy...dendrogram` para mostrar solo los últimos 30 merges. |
| `MeanShift` corre eterno o devuelve 1 solo cluster | `bandwidth` mal calibrado (default = `estimate_bandwidth` con quantile=0.3 que suele ser grande). **Fix**: probá `quantile` ∈ {0.1, 0.2}; si igual va lento, submuestreá con `n_samples` en `estimate_bandwidth`. |
| `AffinityPropagation` no converge — warning `Did not converge` | `damping` muy bajo (oscilaciones). **Fix**: subí `damping` a 0.9 o más, y aumentá `max_iter`. Si el dataset es > 5k puntos, **no uses AP** — usa Spectral o Agglomerative. |
| `SpectralClustering` con `affinity='rbf'` da clusters sin sentido | `gamma` del RBF mal escalado. **Fix**: usá `affinity='nearest_neighbors'` con `n_neighbors=10` — mucho más robusto y no necesita tunear gamma. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo Agglomerative en lugar de K-Means?**

Cuando querés (a) **explorar la estructura jerárquica** del dataset con un dendrograma antes de decidir k, (b) **no asumir clusters esféricos** (con `average` o `complete` linkage), o (c) **reproducibilidad determinística** — Agglomerative no depende de inicialización aleatoria. Costo: O(n³), inviable para n > ~10k.

**❓ ¿BIRCH reemplaza a MiniBatch K-Means?**

Casi. Ambos son escalables. **BIRCH** gana cuando los datos llegan en streaming o no entran ni siquiera en lotes (es one-pass). **MiniBatch K-Means** es más simple y suele ser suficiente para datasets que entran en disco. Si dudás, empezá por MiniBatch K-Means.

**❓ ¿Cómo elijo el `bandwidth` de Mean Shift sin probar a mano?**

Usá `sklearn.cluster.estimate_bandwidth(X, quantile=0.2, n_samples=500)`. El `quantile` controla el ancho de la ventana basado en distancias entre pares de puntos muestreados. Empezá con 0.2 y bajá si querés clusters más finos.

**❓ ¿Affinity Propagation sirve para algo en la práctica?**

Para **datasets chicos (< 1000 puntos) donde necesitás exemplars reales** — por ejemplo, elegir 50 reviews representativas de 800. Para clustering general, los demás algoritmos lo superan en velocidad y robustez.

**❓ ¿Spectral Clustering es lo mismo que clustering sobre PCA?**

No. PCA proyecta sobre direcciones de **máxima varianza** (lineal). Spectral usa autovectores del **grafo Laplaciano** de la matriz de similitud — captura estructura no lineal (manifolds). Por eso recupera dos lunas entrelazadas, donde PCA + K-Means falla.

## 🔗 Referencias

- Géron, *Hands-On ML*, **cap. 9** § *Other Clustering Algorithms*.
- [scikit-learn — Clustering overview (tabla comparativa)](https://scikit-learn.org/1.8/modules/clustering.html#overview-of-clustering-methods)
- [scipy `linkage` + `dendrogram`](https://docs.scipy.org/doc/scipy-1.18.0/reference/cluster.hierarchy.html)
- [Frey & Dueck (2007) — Affinity Propagation paper](https://www.science.org/doi/10.1126/science.1136800)
- [von Luxburg (2007) — A Tutorial on Spectral Clustering](https://arxiv.org/abs/0711.0189)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-097-clustering-agglomerative-birch-mean-shift-affinity-propagation-spectra-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-097-clustering-agglomerative-birch-mean-shift-affinity-propagation-spectra-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 098 — Gaussian Mixture Models](../098-gaussian-mixture-models/README.md)
