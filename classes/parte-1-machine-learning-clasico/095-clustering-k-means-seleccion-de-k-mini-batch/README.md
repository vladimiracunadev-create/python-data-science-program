# Clase 095 — Clustering K-Means: selección de K, MiniBatch

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 9**. ⏱️ Duración estimada: **70 min**.

> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Aplicar K-Means para segmentar datos no etiquetados, elegir el número de clusters `K` con criterios reproducibles (elbow, silhouette) y escalar el algoritmo con `MiniBatchKMeans` cuando el dataset no entra cómodo en memoria.

## 📚 Resultados de aprendizaje

Al finalizar, vas a poder:

- Explicar el algoritmo de Lloyd y por qué `K-Means++` mejora la inicialización aleatoria.
- Ajustar `KMeans` de scikit-learn fijando `n_init` y `random_state` para resultados estables.
- Elegir `K` combinando **elbow method** (inercia vs K) y **silhouette score**.
- Reemplazar `KMeans` por `MiniBatchKMeans` y discutir el trade-off velocidad / calidad.
- Diagnosticar por qué K-Means falla sin escalado o frente a clusters no esféricos.

## 🗺️ Temas

1. Clustering no supervisado: planteo del problema.
2. Algoritmo de Lloyd: asignación + actualización de centroides.
3. Inicialización: random vs `K-Means++`; rol de `n_init`.
4. Inercia (within-cluster sum of squares) como objetivo.
5. Selección de K: elbow method, silhouette score, gap statistic (mención).
6. `MiniBatchKMeans` para datasets grandes / streaming.
7. Limitaciones: clusters no convexos, densidades distintas, sensibilidad al escalado.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Cluster | Grupo de filas parecidas, descubierto sin etiquetas. |
| Centroide | El promedio de las filas de un grupo. |
| Inercia | Suma de las distancias al cuadrado de cada fila a su centroide. |
| Silhouette | Número entre −1 y 1: cuánto más cerca está cada fila de su grupo que del vecino. |
| `n_init` | Cuántas veces se reinicia el algoritmo para quedarse con el mejor intento. |

**Recorrido de la lección:** el problema → asignar y promediar a mano → inicialización → elegir `K` → escala y formas → MiniBatch → práctica.

### 1. El problema

Tenés clientes, documentos o sensores sin ninguna etiqueta y querés juntarlos en grupos parecidos. "Parecido" para K-Means significa una cosa concreta: **cercano al promedio del grupo**.

### 2. La intuición

Querés instalar `K` puestos de comida en un parque. Ponés los puestos en cualquier lado; cada persona va al más cercano; después mudás cada puesto al centro de su gente. Como se movieron, algunas personas cambian de puesto. Repetís hasta que nadie cambia. Ese es el **algoritmo de Lloyd**.

### 3. Un ejemplo para hacer a mano

Datos: `1, 2, 3, 8, 9, 10`. `K = 2`, con centroides iniciales mal puestos en `1` y `2`.

| Paso | Grupo A | Grupo B | Centroides nuevos | Inercia |
|---|---|---|---|---|
| 1 | 1 | 2, 3, 8, 9, 10 | 1 y 6.4 | 53.2 |
| 2 | 1, 2, 3 | 8, 9, 10 | 2 y 9 | 4.0 |
| 3 | igual | igual | 2 y 9 | 4.0 |

En el paso 3 nada cambia: convergió. La inercia final es `1 + 0 + 1 + 1 + 0 + 1 = 4`.

![Tres momentos de K-Means en una recta: inicio, primera actualización y convergencia](img/lloyd.svg)

```python
import numpy as np

puntos = np.array([1, 2, 3, 8, 9, 10], dtype=float)
centros = np.array([1.0, 2.0])

for paso in range(1, 4):
    grupo = np.argmin(np.abs(puntos[:, None] - centros), axis=1)             # asignar
    centros = np.array([puntos[grupo == j].mean() for j in range(2)])        # promediar
    inercia = ((puntos - centros[grupo]) ** 2).sum()
    print(paso, grupo, centros, inercia)
```

Ninguno de los dos pasos puede subir la inercia, y por eso el proceso termina. Pero termina en un mínimo **local**, que depende de dónde arrancaste.

### 4. La inicialización importa

`k-means++` elige el primer centro al azar y los siguientes favoreciendo puntos lejanos a los ya elegidos. Probemos 50 semillas con un solo intento cada una:

```python
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs

X, _ = make_blobs(n_samples=2000, centers=5, cluster_std=0.8, random_state=42)

for init in ("random", "k-means++"):
    inercias = [KMeans(5, init=init, n_init=1, random_state=s).fit(X).inertia_
                for s in range(50)]
    malas = sum(v > 1.05 * min(inercias) for v in inercias)
    print(init, round(min(inercias)), round(max(inercias)), "corridas malas:", malas)
```

Con inicio `random`, **34 de 50** corridas quedan más de 5 % por encima de la mejor; con `k-means++`, **1 de 50**. Ojo: en scikit-learn `n_init="auto"` (el default) hace **un solo** intento cuando `init="k-means++"`. Como muestra la prueba, un intento puede salir mal: conviene pedir `n_init=10`.

### 5. Elegir `K`

La mejor inercia posible nunca empeora al agregar centros: con un centro por fila sería cero. Por eso no se busca el mínimo, sino el **codo**. La silhouette compara, para cada fila, la distancia media a su grupo (`a`) con la del grupo ajeno más cercano (`b`): `(b − a) / max(a, b)`, y promedia.

```python
from sklearn.metrics import silhouette_score

for k in range(2, 10):
    modelo = KMeans(k, n_init=10, random_state=42).fit(X)
    print(k, round(modelo.inertia_), round(float(silhouette_score(X, modelo.labels_)), 3))
```

| `K` | Inercia | Silhouette |
|---|---|---|
| 2 | 56804 | 0.602 |
| 3 | 13422 | 0.725 |
| 4 | 4844 | 0.768 |
| 5 | 2513 | 0.726 |
| 6 | 2314 | 0.662 |

![Curvas de inercia y silhouette para K entre 2 y 9](img/elegir-k.svg)

Esto es lo interesante: los datos se generaron con **5** centros y el codo apunta a 5 (después la inercia casi no baja), pero la silhouette prefiere **4**. Puede pasar cuando dos grupos generados quedan muy cerca. Ninguna métrica conoce "la verdad": mirá ambas, inspeccioná los grupos y preguntate para qué los vas a usar.

### 6. Escala y forma: los dos supuestos que muerden

Acá la columna informativa separa dos grupos y la otra es puro ruido con números grandes:

```python
from sklearn.datasets import make_moons
from sklearn.metrics import adjusted_rand_score
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(0)
real = np.repeat([0, 1], 200)
S = np.c_[rng.normal(real * 4, 0.6), rng.normal(0, 100, 400)]

for nombre, datos in [("crudo", S), ("escalado", StandardScaler().fit_transform(S))]:
    pred = KMeans(2, n_init=10, random_state=0).fit_predict(datos)
    print(nombre, round(adjusted_rand_score(real, pred), 2))

lunas, y_lunas = make_moons(300, noise=0.05, random_state=42)
pred = KMeans(2, n_init=10, random_state=0).fit_predict(lunas)
print("lunas", round(adjusted_rand_score(y_lunas, pred), 2))
```

El ARI vale 1 si la partición coincide con la real y ronda 0 si es azar. Sin escalar da `-0.0`; escalado, `0.99`. En las lunas queda en `0.25` aun con buena escala: con dos centros, K-Means corta el plano con una frontera recta.

### 7. MiniBatch: cambiar un poco de calidad por velocidad

En cada iteración usa un lote y mueve los centros hacia él, con pasos cada vez más chicos.

```python
from sklearn.cluster import MiniBatchKMeans

completo = KMeans(5, n_init=10, random_state=42).fit(X)
mini = MiniBatchKMeans(5, batch_size=256, n_init=10, random_state=42).fit(X)
print(round(completo.inertia_, 1), round(mini.inertia_, 1))
```

La inercia pasa de `2512.8` a `2515.8`: casi igual. Con 2000 filas no hay motivo para usarlo; su ventaja aparece con muchos datos, y `partial_fit` permite recibirlos por tandas. El factor de aceleración depende de tamaño y hardware: medilo.

### Diagnóstico y qué sigue

- **Resultados distintos en cada corrida:** subí `n_init` y fijá la semilla.
- **Un grupo diminuto y lejano:** probablemente un outlier atrajo un centro.
- **Grupos alargados o curvos:** K-Means no es la herramienta.

Usalo con grupos compactos, de tamaño parecido y una idea razonable de `K`. En la **clase 096**, DBSCAN define los grupos por densidad: no pide `K` y puede seguir formas curvas.

### Practicá antes de los ejercicios

1. Los puntos `2, 4, 9` forman un grupo. ¿Cuál es su centroide y su inercia?
2. ¿Por qué no se elige `K` minimizando la inercia?
3. ¿Qué hace `n_init=10`?
4. Si pasás una columna de metros a milímetros, ¿puede cambiar el resultado?

**Respuestas**

1. Centroide `5`; inercia `9 + 1 + 16 = 26`.
2. Porque sigue bajando al crecer `K`, hasta cero.
3. Corre 10 inicializaciones y conserva la de menor inercia.
4. Sí, mucho: esa columna pasa a dominar las distancias.

### Ideas para llevarte

- K-Means repite: asignar al centro más cercano y promediar.
- Converge a un óptimo local; la inicialización cuenta.
- Codo y silhouette son pistas, no veredictos.
- Escalá y mirá las formas antes de confiar en los grupos.

## 📖 Definiciones y características

- **K-Means** — algoritmo iterativo que parte el espacio de features en `K` regiones de Voronoi minimizando la suma de distancias cuadradas a los centroides.
- **K-Means++** — esquema de inicialización que elige centroides iniciales separados entre sí; baja la varianza entre corridas y suele converger en menos iteraciones.
- **Inertia** — suma de distancias cuadradas de cada punto a su centroide asignado (`model.inertia_`). Monótona decreciente con `K`; sirve para el elbow.
- **Elbow method** — graficar `inertia_` vs `K` y elegir el `K` donde la curva "se quiebra" (la mejora marginal se aplana).
- **Silhouette score** — métrica en `[-1, 1]` que combina cohesión intra-cluster y separación inter-cluster. Más alto = mejor; útil para comparar `K`.
- **MiniBatchKMeans** — variante que actualiza centroides con mini-lotes en vez de pasar por todo `X` en cada iteración. ~5-10× más rápido, inercia levemente peor.
- **Centroides** — vectores `(K, n_features)` que representan el "centro" de cada cluster; en `KMeans` es la media de los puntos asignados.
- **`n_init`** — cantidad de corridas con distintas semillas; scikit-learn se queda con la de menor inercia. Default `"auto"` desde scikit-learn 1.4: una sola corrida con `k-means++` y 10 con `init="random"`.

## 📂 Dataset / recursos

- `sklearn.datasets.make_blobs(n_samples=2000, centers=5, cluster_std=0.8, random_state=42)` para los ejercicios de exploración.
- `sklearn.datasets.load_digits()` (1797 × 64) para el ejercicio de `MiniBatchKMeans`.
- Opcional: dataset `Mall_Customers.csv` o cualquier CSV tabular numérico ya escalado.

## 🧪 Ejercicios

1. Generá blobs con 5 centros, ajustá `KMeans(n_clusters=5, n_init=10, random_state=42)` y graficá los puntos coloreados por etiqueta junto con `cluster_centers_`.
2. Para `K` en `range(2, 11)`, calculá `inertia_` y `silhouette_score`. Graficá ambas curvas y justificá el `K` elegido.
3. Repetí el ajuste **sin escalar** un dataset donde una feature tenga escala 100× mayor que la otra. Compará con `StandardScaler` previo y comentá el cambio en las etiquetas.
4. Sobre `load_digits()`, ajustá `KMeans(n_clusters=10)` y `MiniBatchKMeans(n_clusters=10, batch_size=256)`. Cronometrá ambos con `%timeit` y compará inercias.
5. Probá K-Means sobre `make_moons(noise=0.05)`. Mostrá visualmente por qué falla y proponé qué algoritmo usarías en su lugar (te lo vamos a contestar en la clase 096).

## 📝 Homework verificable

Entregá un script `homework_095.py` que:

1. Cargue `make_blobs` con `random_state=42`, 4 centros reales.
2. Recorra `K = 2..8` y guarde inercia + silhouette en un DataFrame.
3. Imprima el `K` óptimo según silhouette y genere `elbow.png` + `silhouette.png`.

**Criterio de aceptación:** el script corre sin errores con `python homework_095.py`, imprime `K óptimo = 4`, y produce los dos PNG con ejes y título legibles.

## ⚠️ Errores comunes

1. **No escalar features** — K-Means usa distancia euclídea; una feature en miles domina a otra en décimas. Aplicá `StandardScaler` salvo que tengas razón explícita para no hacerlo.
2. **No fijar `n_init`** (o dejarlo en 1) — una sola corrida puede caer en un mínimo local malo. Mantené `n_init >= 10` y `random_state` fijo para reproducibilidad.
3. **Elegir `K` mirando solo la inercia** — la inercia siempre baja al subir `K`. Sin elbow visible ni silhouette, el criterio queda arbitrario.
4. **Asumir clusters esféricos** — K-Means no sirve para "lunas", anillos o densidades muy distintas; ahí necesitás DBSCAN o GMM.
5. **Usar `MiniBatchKMeans` con `batch_size` muy chico** — la varianza entre updates explota y los centroides oscilan. Mantenelo en `256–1024` salvo benchmarks específicos.

## ❓ Preguntas frecuentes

1. **¿Elbow o silhouette?** Silhouette es más objetivo cuando no hay codo claro; usá ambos y, si discrepan, priorizá silhouette + criterio de negocio.
2. **¿Cuántas iteraciones máximas?** El default `max_iter=300` alcanza casi siempre. Si convergés antes, sklearn corta solo.
3. **¿K-Means es determinístico?** No: depende de la inicialización. Fijá `random_state` y `n_init` para resultados reproducibles.
4. **¿Cuándo usar `MiniBatchKMeans`?** Cuando `n_samples > 10⁵` o el dataset llega en streaming. Para datasets chicos, el K-Means clásico es más preciso y suficientemente rápido.
5. **¿Sirve para detectar outliers?** No directamente; los outliers distorsionan los centroides. Para outliers usá DBSCAN o IsolationForest.

## 🔗 Referencias

- Géron, A. *Hands-On Machine Learning* (3ra ed.), cap. 9 — sección "K-Means".
- scikit-learn user guide: [Clustering — K-Means](https://scikit-learn.org/1.8/modules/clustering.html#k-means).
- Arthur, D. & Vassilvitskii, S. (2007). *k-means++: The Advantages of Careful Seeding*.
- Sculley, D. (2010). *Web-Scale K-Means Clustering* (paper original de MiniBatchKMeans).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-095-clustering-k-means-seleccion-de-k-mini-batch-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-095-clustering-k-means-seleccion-de-k-mini-batch-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 096 — DBSCAN](../096-dbscan/README.md)
