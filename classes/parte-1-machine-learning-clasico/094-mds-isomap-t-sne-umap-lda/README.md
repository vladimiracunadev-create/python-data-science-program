# Clase 094 — MDS, Isomap, t-SNE, UMAP, LDA

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 8** + UMAP docs. ⏱️ Duración estimada: **80 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Conocer y aplicar técnicas de reducción de dimensionalidad más allá de PCA: MDS, Isomap, t-SNE, UMAP y LDA. Entender qué preserva cada una (distancias, geodésicas, vecindarios locales, estructura global, separación entre clases) y cuándo elegir cada método según el problema (visualización 2D, preprocesamiento para clasificación, datos en variedades no lineales).

## 📚 Resultados de aprendizaje

1. Distinguís entre métodos lineales (PCA, LDA) y no lineales (Isomap, t-SNE, UMAP) y sabés cuándo usar cada uno.
2. Aplicás `MDS`, `Isomap`, `TSNE`, `umap.UMAP` y `LinearDiscriminantAnalysis` de scikit-learn / umap-learn sobre datasets reales.
3. Configurás los hiperparámetros clave: `perplexity` (t-SNE), `n_neighbors` y `min_dist` (UMAP), `n_neighbors` (Isomap).
4. Interpretás correctamente embeddings 2D: qué significan los clusters, qué NO significan las distancias entre clusters en t-SNE.
5. Comparás t-SNE y UMAP según velocidad, estructura que conservan y soporte de `transform`; ambos admiten `random_state`.

## 🗺️ Temas

| Método | Tipo | Preserva | Uso típico | Hiperparámetros clave |
|---|---|---|---|---|
| **MDS** | No lineal | Distancias pairwise | Visualización de matrices de distancia | `n_components`, `metric_mds` |
| **Isomap** | No lineal | Distancias geodésicas (sobre la variedad) | Datos en manifold curvo (Swiss roll) | `n_neighbors` |
| **t-SNE** | No lineal | Vecindarios locales (probabilísticos) | Visualización 2D/3D de clusters | `perplexity`, `learning_rate` |
| **UMAP** | No lineal | Estructura local **y** global | Visualización + preprocesamiento | `n_neighbors`, `min_dist` |
| **LDA** | Lineal supervisado | Separación entre clases | Reducción previa a clasificación | `n_components` (≤ n_clases−1) |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Distancia euclídea | La línea recta entre dos puntos. |
| Distancia geodésica | El camino más corto sin salirse de la superficie de datos. |
| Embedding | Coordenadas nuevas en pocas dimensiones. |
| Perplexity | Cantidad aproximada de vecinos que t-SNE considera importantes. |
| Método supervisado | Usa las etiquetas `y`; LDA lo es, y los demás se usan aquí sin ellas. |

**Recorrido de la lección:** qué conservar → recta contra camino → los cinco métodos → comparar con una medida → LDA contra PCA → diagnóstico → práctica.

### 1. El problema: no se puede conservar todo

Pasar de 64 columnas a 2 casi siempre pierde información, igual que un mapa plano deforma el globo. La pregunta útil no es "¿cuál es el mejor método?", sino **"¿qué quiero que sobreviva?"**.

| Método | La promesa que intenta cumplir |
|---|---|
| MDS | "Las distancias entre todos los pares se parecen a las originales." |
| Isomap | "Se parecen las distancias medidas caminando sobre los datos." |
| t-SNE | "Los vecinos de cada punto siguen siendo sus vecinos." |
| UMAP | "El grafo de vecinos en baja dimensión se parece al original." |
| LDA | "Las clases quedan lo más separadas posible." |

### 2. Intuición: la hormiga y el pájaro

Un pájaro vuela en línea recta; una hormiga tiene que caminar sobre la hoja. Si la hoja está doblada en U, las dos puntas están cerca para el pájaro y lejos para la hormiga. Isomap mide como la hormiga.

### 3. Un ejemplo a mano

Siete puntos forman una U: `(0,2) (0,1) (0,0) (1,0) (2,0) (2,1) (2,2)`. Entre las dos puntas:

- **Euclídea:** de `(0,2)` a `(2,2)` hay `2`.
- **Geodésica:** saltando de vecino en vecino son 6 tramos de largo 1, o sea `6`.

![En una forma de U, la distancia recta entre las puntas es 2 y la geodésica es 6](img/geodesica.svg)

```python
import numpy as np
from scipy.sparse.csgraph import shortest_path
from sklearn.neighbors import kneighbors_graph

U = np.array([[0, 2], [0, 1], [0, 0], [1, 0], [2, 0], [2, 1], [2, 2]], dtype=float)

grafo = kneighbors_graph(U, n_neighbors=2, mode="distance")   # unir vecinos cercanos
caminos = shortest_path(grafo, directed=False)                # camino más corto en el grafo

print("recta:", np.linalg.norm(U[0] - U[-1]))
print("geodésica:", caminos[0, -1])
```

Isomap es eso (grafo de vecinos y caminos mínimos) seguido de MDS sobre esas distancias. Su riesgo es el **atajo**: un solo vecino mal elegido que cruce de un brazo al otro arruina muchas distancias a la vez.

### 4. Cómo piensa t-SNE (y UMAP)

t-SNE convierte distancias en probabilidades: "si el punto A eligiera un vecino, ¿con qué probabilidad elegiría a B?". Define probabilidades equivalentes en 2D y mueve los puntos hasta que ambas se parecen. Castiga mucho separar vecinos verdaderos y poco acercar puntos que estaban lejos. Por eso los grupos salen nítidos, pero **el tamaño de cada isla y el hueco entre islas no son medidas confiables**.

UMAP parte también de un grafo de vecinos y optimiza que el grafo en baja dimensión se le parezca. `n_neighbors` regula cuánto contexto mira y `min_dist` cuán apretados quedan los puntos. Requiere el paquete `umap-learn`, que no está instalado en el entorno donde se preparó esta explicación: el bloque queda como referencia y no se ejecutó.

```text
import umap
Z = umap.UMAP(n_neighbors=15, min_dist=0.1, random_state=42).fit_transform(X)
```

### 5. Comparar con una medida, no solo con los ojos

Una medida simple: de los 10 vecinos de cada punto en 64 dimensiones, ¿qué fracción sigue siendo vecina en 2D?

```python
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.manifold import MDS, TSNE, Isomap
from sklearn.neighbors import NearestNeighbors

digitos, etiquetas = load_digits(return_X_y=True)
X = digitos[:600]                      # 600 filas para que corra en segundos

def vecinos_conservados(A, B, k=10):
    a = NearestNeighbors(n_neighbors=k).fit(A).kneighbors()[1]
    b = NearestNeighbors(n_neighbors=k).fit(B).kneighbors()[1]
    return np.mean([len(set(i) & set(j)) / k for i, j in zip(a, b)])

metodos = {
    "PCA": PCA(n_components=2),
    "MDS": MDS(n_components=2, n_init=1, init="classical_mds", random_state=42),
    "Isomap": Isomap(n_neighbors=10, n_components=2),
    "t-SNE": TSNE(perplexity=30, random_state=42),
}
for nombre, metodo in metodos.items():
    print(nombre, round(float(vecinos_conservados(X, metodo.fit_transform(X))), 2))
```

| Método | Vecinos conservados |
|---|---|
| PCA | 0.25 |
| MDS | 0.33 |
| Isomap | 0.38 |
| t-SNE | 0.70 |

![Los mismos 600 dígitos proyectados con PCA, Isomap y t-SNE](img/tres-mapas.svg)

t-SNE gana **en esta medida**, que se parece a lo que intenta optimizar. Si midieras fidelidad de distancias globales, el ranking podría ser otro. Elegí la medida según la pregunta.

Los píxeles de `load_digits` ya comparten escala (0 a 16). Con columnas en unidades distintas, estandarizá antes.

### 6. LDA: cuando tenés etiquetas

PCA busca dónde varían más los datos; LDA busca dónde **se separan las clases** (centros lejos entre sí, cada clase compacta). Con 10 clases da como máximo 9 ejes.

```python
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

Xtr, Xte, ytr, yte = train_test_split(digitos, etiquetas, test_size=0.3,
                                      random_state=42, stratify=etiquetas)

for n in (2, 9):
    for reductor in (PCA(n_components=n), LinearDiscriminantAnalysis(n_components=n)):
        modelo = make_pipeline(reductor, LogisticRegression(max_iter=5000))
        acierto = modelo.fit(Xtr, ytr).score(Xte, yte)
        print(n, type(reductor).__name__, round(acierto, 3))
```

Con 2 ejes: PCA `0.600`, LDA `0.724`. Con 9: PCA `0.922`, LDA `0.956`. El `Pipeline` ajusta el reductor solo con entrenamiento; ajustar LDA con todas las filas filtraría las etiquetas del test.

### Diagnóstico y cuándo usar cada uno

- **El mapa de t-SNE cambia mucho entre semillas o perplexities:** confiá solo en las estructuras que se repiten.
- **Isomap da una mancha o avisa de componentes desconectados:** revisá `n_neighbors`.
- **MDS tarda demasiado:** trabaja con todos los pares; usá una muestra.
- **Vas a transformar filas nuevas:** necesitás `transform`. PCA, LDA e Isomap lo tienen; `TSNE` y `MDS` de scikit-learn, no.

Con la **clase 095** empieza el clustering: los grupos se calculan sobre los datos (o una reducción justificada), no sobre lo que parezca verse en un mapa de t-SNE.

### Practicá antes de los ejercicios

1. En la U, ¿qué método ve las puntas como lejanas: PCA o Isomap?
2. Dos islas de t-SNE quedan muy separadas. ¿Son muy distintas?
3. Con 3 clases, ¿cuántos componentes admite LDA como máximo?
4. ¿Por qué comparar métodos con una sola métrica puede engañar?

**Respuestas**

1. Isomap, porque mide caminos sobre el grafo de vecinos.
2. No se puede concluir: t-SNE no garantiza distancias entre grupos.
3. Dos (`n_clases − 1`).
4. Porque cada método optimiza algo distinto y la métrica puede favorecer a uno.

### Ideas para llevarte

- Primero decidí qué querés conservar; después elegí método.
- Isomap mide como la hormiga; los atajos lo rompen.
- t-SNE sirve para mirar vecindarios, no para medir islas.
- LDA aprovecha etiquetas y por eso debe ajustarse solo con entrenamiento.

## 📖 Definiciones y características

- **MDS (Multidimensional Scaling):** proyecta a baja dimensión intentando que las distancias entre puntos en el espacio reducido sean lo más parecidas posible a las distancias originales. No asume linealidad pero es costoso: O(n²) en memoria.
- **Isomap:** variante de MDS que reemplaza la distancia euclídea por la **distancia geodésica** (camino más corto sobre el grafo de k vecinos más cercanos). Ideal cuando los datos viven en una variedad curva (ej: Swiss roll).
- **t-SNE (t-distributed Stochastic Neighbor Embedding):** convierte similitudes en distribuciones de probabilidad y minimiza la divergencia KL entre el espacio original y el reducido. Excelente para **visualizar** clusters; no sirve como preprocesamiento general porque es estocástico y no preserva distancias globales.
- **Perplexity (t-SNE):** controla cuántos vecinos efectivos considera cada punto. Valores típicos: 5–50. Datasets grandes → perplexity mayor.
- **UMAP (Uniform Manifold Approximation and Projection):** alternativa moderna a t-SNE basada en topología algebraica. Suele ser más rápido y escalable, se le atribuye mejor conservación de la estructura global (depende de datos e inicialización) y soporta `transform` sobre datos nuevos.
- **n_neighbors (UMAP):** balance entre estructura local (valores bajos, ~5–15) y global (valores altos, ~50–200). `min_dist` controla qué tan "apretados" se ven los clusters.
- **LDA (Linear Discriminant Analysis):** método **supervisado** que proyecta los datos maximizando la separación entre clases y minimizando la varianza dentro de cada clase. Limitado a `n_clases − 1` dimensiones.
- **Supervisado vs no supervisado:** LDA usa las etiquetas `y`; PCA, MDS, Isomap, t-SNE y UMAP no. Esto hace que LDA sea óptimo como preprocesamiento de clasificación cuando hay etiquetas.

## 📂 Dataset / recursos

- `sklearn.datasets.make_swiss_roll` — clásico para Isomap vs PCA.
- `sklearn.datasets.load_digits` — 8x8 = 64 dims, ideal para visualizar con t-SNE/UMAP.
- `sklearn.datasets.fetch_openml('mnist_784')` — 70k × 784, para comparar tiempos t-SNE vs UMAP.
- Librerías: `scikit-learn` (MDS, Isomap, TSNE, LDA) + `umap-learn` (`pip install umap-learn`).

## 🧪 Ejercicios

1. Generá un Swiss roll con `make_swiss_roll(n_samples=1500)` y reducí a 2D con PCA, MDS e Isomap. Graficá los tres y comentá cuál "desenrolla" la variedad.
2. Cargá `load_digits` y aplicá t-SNE con `perplexity` ∈ {5, 30, 50, 100}. Mostrá los 4 plots y explicá el efecto.
3. Sobre `load_digits`, compará t-SNE vs UMAP: medí tiempo de ejecución con `time.perf_counter()` y reportá ambos embeddings 2D.
4. Aplicá LDA a `load_digits` reduciendo a 2D y a 9D. Entrená un `LogisticRegression` sobre cada versión y compará accuracy con el original (64 dims).
5. Con UMAP sobre `load_digits`, probá `n_neighbors` ∈ {2, 15, 100} con `min_dist=0.1`. Graficá los tres y explicá el trade-off local vs global.

## 📝 Homework verificable

Tomá `load_digits` y producí un script `compare_dimred.py` que:

1. Aplique PCA(2), Isomap(2), t-SNE(2) y UMAP(2).
2. Para cada embedding, entrene un `KNeighborsClassifier(n_neighbors=5)` con `cross_val_score` (cv=5) sobre el embedding 2D.
3. Imprima una tabla con método, tiempo de ajuste y accuracy media.

**Criterio:** UMAP debe terminar al menos 3× más rápido que t-SNE sobre los 1797 dígitos, y la accuracy 2D de UMAP debe superar 0.90.

## ⚠️ Errores comunes

1. **Interpretar las distancias entre clusters en t-SNE como reales.** t-SNE preserva vecindarios locales, no distancias globales: dos clusters cercanos en el plot no son necesariamente similares.
2. **Usar t-SNE como preprocesamiento de un modelo.** `TSNE` de scikit-learn no tiene `transform` para datos nuevos; usá UMAP o PCA para eso.
3. **No escalar antes de Isomap o t-SNE.** Estos métodos dependen de distancias; sin `StandardScaler` las features con escala grande dominan.
4. **Pedirle a LDA más componentes que `n_clases − 1`.** scikit-learn lanza error; LDA está topeado por la cantidad de clases.
5. **Olvidar `random_state` en t-SNE/UMAP.** Son estocásticos: sin semilla el embedding cambia en cada corrida y los plots no son reproducibles.

## ❓ Preguntas frecuentes

1. **¿t-SNE o UMAP?** UMAP suele convenir si necesitás velocidad, muchos puntos o `transform`. t-SNE sigue siendo válido para visualizar. Compará ambos sobre tus datos.
2. **¿Cuándo usar Isomap en vez de PCA?** Cuando sospechás que los datos viven en una variedad curva (ej: imágenes de un objeto rotando). PCA proyecta linealmente y aplana mal la curvatura.
3. **¿LDA o PCA antes de clasificar?** Si tenés etiquetas, LDA suele dar mejor separación con menos dimensiones. PCA es agnóstico al target y puede tirar info útil.
4. **¿Por qué MDS es tan lento?** Calcula la matriz de distancias O(n²) y resuelve un problema de optimización. Para n > 5000 es impráctico; usá Isomap o UMAP.
5. **¿Puedo usar UMAP como preprocesamiento supervisado?** Sí: UMAP acepta `y` en `fit` y aprende un embedding que respeta las etiquetas (supervisado; con etiquetas solo en parte de las filas, semi-supervisado).

## 🔗 Referencias

- Géron, *Hands-On ML*, cap. 8 — "Other Dimensionality Reduction Techniques".
- McInnes, Healy & Melville (2018). *UMAP: Uniform Manifold Approximation and Projection*. arXiv:1802.03426.
- van der Maaten & Hinton (2008). *Visualizing Data using t-SNE*. JMLR.
- Documentación: <https://umap-learn.readthedocs.io/> · <https://scikit-learn.org/1.8/modules/manifold.html>

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-094-mds-isomap-t-sne-umap-lda-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-094-mds-isomap-t-sne-umap-lda-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 095 — Clustering K-Means: selección de K, MiniBatch](../095-clustering-k-means-seleccion-de-k-mini-batch/README.md)
