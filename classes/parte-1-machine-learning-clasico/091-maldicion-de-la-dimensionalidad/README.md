# Clase 091 — La maldición de la dimensionalidad

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 8** § *The Curse of Dimensionality*.
> ⏱️ Duración estimada: **45 min**.

> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno entienda por qué los algoritmos basados en distancia (kNN, k-means, SVM-RBF) degradan en alta dimensión: el espacio se vuelve mayormente vacío, las distancias entre puntos colapsan a un mismo valor, y los modelos overfittean. Esto motiva la reducción de dimensionalidad (PCA, manifold learning) que viene en las próximas clases.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Explicar la sparsity exponencial**: por qué llenar uniformemente un hipercubo unitario requiere `n^d` puntos.
2. **Calcular numéricamente** que la razón `(d_max - d_min) / d_min` entre distancias euclidianas disminuye al crecer `d` (tiende a 0 en el límite).
3. **Identificar qué algoritmos** sufren la maldición (basados en distancia/densidad) y cuáles menos (árboles, modelos lineales con regularización).
4. **Reconocer la *manifold hypothesis*** como justificación de PCA, t-SNE, UMAP: los datos reales viven en un subespacio de baja dimensión.
5. **Decidir cuándo reducir dimensionalidad** vs. cuándo regularizar o usar otro modelo.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Intuición geométrica: hipercubo y volumen del borde | En `d=100`, el 86.7% del volumen está a menos de 0.01 del borde. |
| 2 | Sparsity exponencial | Para cubrir el espacio uniformemente, los datos no alcanzan nunca. |
| 3 | Concentración de la medida | Distancias entre puntos aleatorios convergen al mismo valor. |
| 4 | Distancia euclidiana pierde sentido | `nearest neighbor` deja de ser informativo. |
| 5 | Hubness | Algunos puntos aparecen como vecinos de todos. |
| 6 | Manifold hypothesis | Los datos reales no llenan el espacio: viven en un manifold. |
| 7 | Implicaciones prácticas para ML | Overfitting, kNN colapsa, k-means inestable. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Dimensión (`d`) | Cantidad de columnas que describen cada fila. |
| Distancia euclidiana | Raíz de la suma de las diferencias al cuadrado, columna por columna. |
| Vecino más cercano | La fila a menor distancia. |
| Contraste | Cuánto más lejos está el punto más lejano que el más cercano, en proporción. |
| Hub | Un punto que aparece como vecino de muchísimos otros. |
| Dimensión intrínseca | Cuántas variables hacen falta de verdad para describir los datos. |

**Recorrido de la lección:** el espacio que crece → el borde → las distancias → los vecinos → el efecto sobre kNN → datos reales → diagnóstico y práctica.

### 1. El problema y la intuición

Agregar columnas parece gratis: más información. Pero también agranda el espacio donde viven los datos, y la cantidad de filas no crece con él.

Pensá en buscar a un amigo. En un pasillo (1 dimensión) lo encontrás enseguida; en una plaza (2) cuesta más; en un edificio (3), más todavía. Con 100 direcciones independientes, casi cualquier lugar queda vacío y lejos.

Para tener una grilla de 10 puntos por eje hacen falta 10 puntos en 1D, 100 en 2D, 1.000 en 3D y `10^d` en `d` dimensiones.

### 2. El borde se come el volumen

Tomá un cubo de lado 1 y quitá una cáscara de grosor 0.01 en cada cara. El interior que queda tiene lado 0.98.

| `d` | Interior `0.98^d` | Cerca del borde |
|---|---|---|
| 2 | 0.960 | 4.0 % |
| 10 | 0.817 | 18.3 % |
| 100 | 0.133 | 86.7 % |
| 1000 | casi 0 | casi 100 % |

Con 100 dimensiones, un punto al azar casi siempre está cerca de **alguna** cara: le alcanza con ser extremo en una sola columna.

### 3. Las distancias se parecen entre sí

Medimos 1.000 puntos uniformes.

```python
import numpy as np
from scipy.spatial.distance import pdist

for d in (2, 10, 100, 1000):
    P = np.random.default_rng(42).random((1000, d))
    D = pdist(P)                                  # todas las distancias entre pares
    desde_uno = np.linalg.norm(P[1:] - P[0], axis=1)
    contraste = (desde_uno.max() - desde_uno.min()) / desde_uno.min()
    print(f"d={d:4d} media={D.mean():.2f} desvío/media={D.std() / D.mean():.3f} "
          f"contraste={contraste:.2f}")
```

![Histogramas de distancias divididas por su media en 2, 10, 100 y 1000 dimensiones](img/distancias.svg)

La distancia media **crece** (de 0.52 a 12.91), pero la dispersión relativa **cae** (de 0.476 a 0.019). Desde un punto, el contraste pasa de 96.69 en 2D a 0.11 en 1000D: el más lejano está apenas un 11 % más lejos que el más cercano.

Fijate que la convergencia es gradual. En `d=100` el contraste de este punto es 0.41, todavía lejos de cero. Y si se calcula con el mínimo y máximo de **todos los pares**, el número es mayor, porque basta un par excepcional.

¿Por qué pasa? La distancia al cuadrado es una suma de `d` aportes. Al sumar muchos términos independientes, la suma crece con `d` y su fluctuación solo con `√d`.

### 4. Hubness: vecinos populares

```python
from sklearn.neighbors import NearestNeighbors

for d in (2, 100):
    P = np.random.default_rng(42).random((1000, d))
    indices = NearestNeighbors(n_neighbors=11).fit(P).kneighbors(P)[1][:, 1:]
    veces = np.bincount(indices.ravel(), minlength=1000)
    print(f"d={d}: máximo {veces.max()} apariciones, {(veces == 0).sum()} puntos nunca son vecinos")
```

Cada punto elige 10 vecinos. En 2D el más popular aparece 17 veces y nadie queda afuera. En 100D hay uno elegido 125 veces y 36 que nunca son elegidos.

### 5. Qué le pasa a un modelo

Dos columnas útiles, y vamos sumando columnas de ruido puro.

```python
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score
from sklearn.neighbors import KNeighborsClassifier

utiles, y = make_classification(1000, 2, n_informative=2, n_redundant=0,
                                class_sep=1.5, random_state=42)
ruido = np.random.default_rng(0).normal(size=(1000, 198))

for extra in (0, 8, 48, 198):
    X = np.c_[utiles, ruido[:, :extra]]
    knn = cross_val_score(KNeighborsClassifier(5), X, y, cv=5).mean()
    rf = cross_val_score(RandomForestClassifier(50, random_state=42), X, y, cv=5).mean()
    print(f"d={extra + 2:3d} kNN={knn:.3f} bosque={rf:.3f}")
```

![Accuracy de kNN y random forest al agregar columnas de ruido](img/knn-ruido.svg)

kNN cae de 0.964 a cerca de 0.79: las columnas inútiles dominan la distancia. El bosque aguanta mucho mejor porque evalúa columnas por separado y elige las que sirven. No es inmune al ruido; en este experimento simplemente casi no lo afecta.

### 6. La buena noticia: los datos reales tienen estructura

Los dígitos de 8×8 tienen 64 píxeles, pero algunos casi no cambian y otros se mueven juntos.

```python
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA

acumulada = np.cumsum(PCA().fit(load_digits().data).explained_variance_ratio_)
for meta in (0.90, 0.95, 0.99):
    print(meta, "->", int(np.searchsorted(acumulada, meta) + 1), "componentes")
```

Con 29 componentes se retiene el 95 % de la varianza. Es una estimación **lineal** y depende del umbral y de la escala; no es "la" dimensión intrínseca. La idea de que los datos se concentran cerca de una superficie de pocas dimensiones es la *manifold hypothesis*.

### 7. Diagnóstico, qué hacer y qué sigue

1. **kNN o k-means empeoran al sumar columnas:** probá quitar columnas y compará con validación cruzada.
2. **Train excelente y validación pobre con muchas columnas y pocas filas:** regularizá.
3. **Distancias casi iguales:** medí el contraste como en el primer bloque.
4. **Texto o embeddings:** probá distancia coseno, que suele comportarse mejor, y validalo.

Opciones: seleccionar columnas, reducir dimensión, conseguir más datos o usar un modelo que no dependa de distancias globales. No reduzcas por reflejo: si el modelo ya generaliza bien, no hay nada que arreglar. La **clase 092** desarrolla PCA, la herramienta que acabás de usar.

### Practicá antes de los ejercicios

1. ¿Cuántos puntos hacen falta para una grilla de 10 valores por eje en 6D?
2. Más filas, mismas columnas: ¿la maldición empeora?
3. Si la distancia mínima es 10 y la máxima 11, ¿cuál es el contraste?
4. ¿Por qué estandarizar no elimina columnas de ruido?

**Respuestas**

1. Un millón.
2. No: más filas ayudan, aunque la cantidad necesaria crece muy rápido con `d`.
3. `(11 − 10) / 10 = 0.1`.
4. Porque iguala escalas, así que el ruido sigue sumando a la distancia con el mismo peso que la señal.

### Ideas para llevarte

- El espacio crece exponencialmente; tus datos no.
- En alta dimensión, "cercano" puede dejar de significar algo.
- El problema depende de la estructura, no solo del número de columnas.
- Los métodos basados en distancia son los más expuestos.
- Compará con y sin reducción antes de decidir.

## 📖 Definiciones y características

**Maldición de la dimensionalidad**
: Conjunto de fenómenos contraintuitivos que aparecen al crecer la cantidad de features: el espacio se vuelve mayormente vacío, las distancias se igualan, y la cantidad de datos necesaria para densidad constante crece exponencialmente en `d`. Acuñada por Bellman (1961).

**Sparsity exponencial**
: Para mantener una densidad constante de puntos en un hipercubo `[0,1]^d`, hace falta `n^d` muestras. Con `d=100` y `n=10` por eje son `10^100` puntos — más que átomos en el universo observable. Consecuencia: en alta dimensión **todos los datasets son chicos**.

**Concentración de la medida**
: En distribuciones de alta dimensión (uniforme, gaussiana), la distancia entre dos puntos aleatorios se concentra fuertemente alrededor de su media. Formalmente, `Var(||X-Y||) / E[||X-Y||]^2 → 0` cuando `d → ∞`. Resultado: `d_min ≈ d_max`, y la noción de "más cercano" se vuelve ruido.

**Distancia euclidiana en alta dimensión**
: Pierde poder discriminativo porque acumula varianza por cada feature irrelevante. Alternativas: distancia coseno (escala-invariante), Mahalanobis (decorrela), o reducir antes con PCA.

**Hubness**
: Fenómeno por el cual, en alta dimensión, ciertos puntos aparecen entre los `k` vecinos más cercanos de muchísimos otros (hubs), mientras otros nunca son vecinos de nadie (anti-hubs). Rompe el supuesto de simetría que asume kNN.

**Manifold hypothesis**
: Suposición de que los datos reales de alta dimensión (imágenes, texto, audio) no llenan el espacio ambiente sino que viven en un subespacio (manifold) de dimensión intrínseca mucho menor. Justifica PCA, autoencoders, t-SNE, UMAP. Sin esta hipótesis, reducir dimensionalidad sería destruir información.

**Dimensión intrínseca**
: Cantidad mínima de variables latentes necesarias para representar los datos sin pérdida apreciable. MNIST tiene `d=784` features (28×28 pixels) pero dimensión intrínseca estimada ~10–15.

## 📂 Dataset / recursos

Sintético: puntos uniformes en `[0,1]^d` para `d ∈ {2, 10, 100, 1000}`. Permite calcular numéricamente sparsity, ratio `d_max/d_min`, y fracción de volumen cerca del borde. Para la parte aplicada, `sklearn.datasets.load_digits` (d=64) como ejemplo de manifold hypothesis empírica.

## 🧪 Ejercicios

**1.** **Volumen del borde.** Calculá la fracción de volumen del hipercubo `[0,1]^d` que está a menos de `0.01` del borde, para `d=2, 10, 100`. Fórmula: `1 - 0.98^d`.

**2.** **Concentración de distancias.** Sampleá 1000 puntos uniformes en `[0,1]^d`. Para `d ∈ {2, 10, 100, 1000}`, calculá `(d_max - d_min) / d_min` sobre todas las distancias pairwise. Verificá que disminuye al crecer `d`.

**3.** **Distancia al vecino más cercano.** Con `n=1000` puntos uniformes y `d` variable, graficá la distancia media al 1-NN. Mostrá que crece con `d` (el "vecino" está cada vez más lejos).

**4.** **kNN degrada.** Generá clasificación sintética con `n=500`, agregando `d` features de ruido puro (irrelevantes). Evaluá accuracy de `KNeighborsClassifier` para `d = 2, 10, 50, 200`. Curva debería caer.

**5.** **Manifold hipótesis empírica.** Cargá `sklearn.datasets.load_digits`. Calculá cuántos componentes PCA explican el 95% de la varianza vs. `d=64` originales — estimación grosera de dimensión intrínseca.

## 📝 Homework verificable

Notebook que: (a) genere puntos uniformes en `[0,1]^d` para `d ∈ [1, 200]`; (b) calcule y grafique `(d_max - d_min)/d_min` vs `d`; (c) entrene `KNeighborsClassifier` con `n=1000` y features añadidas de ruido N(0,1), reporte accuracy vs `d`; (d) sobre `load_digits`, calcule cuántos componentes PCA explican 90%, 95%, 99% de varianza.

**Criterio de aceptación:** El ratio de distancias disminuye al crecer `d`. La accuracy de kNN muestra una tendencia a caer al agregar ruido. PCA muestra que `digits` (d=64) tiene ≤ 30 componentes para el 95% de la varianza (sin escalar).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| "Agregué más features y el modelo empeoró" | Features irrelevantes inyectan ruido y empeoran kNN/k-means. **Fix**: hacé feature selection o reducción de dimensionalidad antes; en modelos lineales, regularizá (L1/L2). |
| kNN con `k=1` da resultados aleatorios en alta dimensión | Concentración de medida: `d_min ≈ d_max`, "el más cercano" es ruido. **Fix**: subí `k`, normalizá features, o reducí dimensión con PCA. |
| "PCA me bajó accuracy" | Te quedaste con muy pocos componentes, o el problema no respeta la manifold hypothesis. **Fix**: usá `explained_variance_ratio_` para elegir cantidad de componentes que retenga ≥95%. |
| Confundir `d` (features) con `n` (muestras) | "Tengo 10M filas, no aplica la maldición" — falso. La maldición es sobre **features**, no muestras. **Fix**: la regla de oro es `n >> 2^d` para densidad mínima, prácticamente imposible si `d > 30`. |
| Pensar que árboles también sufren | Random Forest y boosting son **mucho más robustos** porque hacen splits axis-aligned, no usan distancia global. **Fix**: si `d` es alto y no querés reducir, considerá árboles antes que kNN/SVM-RBF. |

## ❓ Preguntas frecuentes

**❓ ¿A partir de qué `d` empiezo a preocuparme?**

Heurística: con kNN/k-means/SVM-RBF, ya con `d > 20–30` y `n` modesto se nota la degradación. Con árboles y modelos lineales regularizados, podés escalar a `d = 10000` sin drama (texto TF-IDF, genómica).

**❓ ¿Más datos resuelve la maldición?**

Solo asintóticamente, y la cantidad necesaria crece exponencialmente. Para `d=100` no hay suficientes datos en el universo. La salida real es **reducir `d`** (PCA, feature selection) o usar modelos que no dependan de densidad global.

**❓ ¿Por qué deep learning funciona con `d` enorme (imágenes 224×224×3 = 150k)?**

Por la manifold hypothesis: las imágenes naturales no llenan `R^150000`, viven en un manifold de dimensión intrínseca mucho menor. Las redes profundas aprenden esa estructura jerárquicamente. La maldición sigue aplicando si hacés kNN sobre pixels crudos — y por eso no se hace.

**❓ ¿Distancia coseno me salva?**

Mitiga, no salva. Es invariante a escala y funciona mejor en texto (TF-IDF, embeddings), pero también sufre concentración si las features son ruido puro. Mejor combinar coseno + reducción + selección.

**❓ ¿Cómo estimo la dimensión intrínseca?**

Métodos: (a) PCA + curva de varianza explicada (rápido, lineal); (b) `sklearn.manifold` (Isomap, LLE); (c) estimadores específicos como MLE de Levina–Bickel o el paquete `skdim`. Para empezar, PCA al 95% alcanza como aproximación grosera.

## 🔗 Referencias

- Géron, **cap. 8** § *The Curse of Dimensionality* y § *Main Approaches for Dimensionality Reduction*.
- Bellman, R. (1961). *Adaptive Control Processes: A Guided Tour* — origen del término.
- Beyer, K. et al. (1999). *When Is "Nearest Neighbor" Meaningful?* — paper clásico sobre concentración de distancias.
- Radovanović, M. (2010). *Hubs in space: Popular nearest neighbors in high-dimensional data* — fenómeno de hubness.
- [scikit-learn — Manifold learning](https://scikit-learn.org/1.8/modules/manifold.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-091-maldicion-de-la-dimensionalidad-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-091-maldicion-de-la-dimensionalidad-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 092 — PCA: proyección, varianza explicada, incremental, randomized, kernel](../092-pca-proyeccion-varianza-explicada-incremental-randomized-kernel/README.md)
