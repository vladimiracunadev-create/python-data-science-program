# Clase 092 — PCA: proyección, varianza explicada, incremental, randomized, kernel

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 8**. ⏱️ Duración estimada: **80 min**.

> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Dominar **PCA** como técnica de reducción de dimensionalidad lineal: entender la proyección al subespacio de máxima varianza vía SVD, elegir el número de componentes con `explained_variance_ratio_`, y aplicar las variantes (**Incremental**, **Randomized**, **Kernel**) según el tamaño y la geometría del dataset.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el estudiante podrá:

- Explicar geométricamente qué hace PCA (proyección al hiperplano que maximiza la varianza).
- Ajustar `PCA` de scikit-learn y leer `components_`, `explained_variance_ratio_` y `singular_values_`.
- Elegir el número de componentes vía umbral de varianza acumulada (ej. 95%) o codo del scree plot.
- Decidir entre `PCA`, `IncrementalPCA` y `PCA(svd_solver="randomized")` según memoria y velocidad.
- Aplicar `KernelPCA` (RBF/poly) para datasets con estructura no-lineal y tunear `gamma` con `GridSearchCV`.

## 🗺️ Temas

1. Maldición de la dimensionalidad y motivación de PCA.
2. Proyección al subespacio de máxima varianza: intuición geométrica.
3. SVD como motor algebraico de PCA.
4. Varianza explicada y elección de `n_components` (entero, ratio, `"mle"`).
5. `IncrementalPCA` para datasets que no entran en RAM (`partial_fit`).
6. `Randomized PCA` (`svd_solver="randomized"`) para acelerar en alta dimensión.
7. `KernelPCA` con kernels RBF, polinómico y sigmoide; tuning de `gamma`.
8. Pipeline completo: `StandardScaler` → PCA → modelo.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Varianza | Cuánto se dispersan los valores alrededor de su media. |
| Componente principal | Una dirección nueva, mezcla de las columnas originales. |
| Proyectar | Quedarse con la sombra de cada punto sobre esas direcciones. |
| Varianza explicada | Fracción de la dispersión total que conserva un componente. |
| Reconstrucción | Volver a las columnas originales desde la versión comprimida. |
| Kernel | Función que mide similitud y permite proyecciones curvas. |

**Recorrido de la lección:** la idea → un ejemplo a mano → código → cuántos componentes → variantes para datos grandes → kernel PCA → diagnóstico y práctica.

### 1. El problema y la intuición

Muchas columnas se mueven juntas: estatura y largo de pierna, por ejemplo. Guardar las dos es en buena parte repetir información.

Pensá en fotografiar una tetera. Desde arriba parece un círculo; de perfil se reconocen asa y pico. PCA elige el **ángulo de foto** donde los datos se ven más extendidos. Después elige otra dirección perpendicular a la primera, y así sucesivamente.

### 2. Un ejemplo a mano

Cinco puntos, ya centrados (media cero): `(−2, −1), (−1, −1), (0, 0), (1, 1), (2, 1)`.

1. **Varianzas** (dividiendo por `n − 1 = 4`): la de `x` es `10/4 = 2.5`; la de `y`, `4/4 = 1.0`.
2. **Covarianza:** `(2 + 1 + 0 + 1 + 2)/4 = 1.5`. Positiva: suben juntas.
3. **Autovalores** de la matriz `[[2.5, 1.5], [1.5, 1.0]]`: `3.427` y `0.073`.
4. **Varianza explicada:** `3.427 / 3.5 = 97.9 %` para el primero.
5. **Dirección:** `(0.851, 0.526)`. La coordenada nueva del punto `(2, 1)` es `0.851·2 + 0.526·1 = 2.23`.

![Los cinco puntos, el primer componente principal y sus proyecciones](img/proyeccion.svg)

Cambiamos dos números por uno perdiendo el 2.1 % de la varianza. Las líneas cortas del gráfico son esa pérdida: maximizar la dispersión de las sombras equivale a minimizar esas distancias perpendiculares.

### 3. El ejemplo en código

```python
import numpy as np
from sklearn.decomposition import PCA

A = np.array([[-2, -1], [-1, -1], [0, 0], [1, 1], [2, 1]], dtype=float)
pca = PCA().fit(A)
print(pca.components_.round(3))                 # direcciones (una por fila)
print(pca.explained_variance_.round(3))
print(pca.explained_variance_ratio_.round(3))

U, S, Vt = np.linalg.svd(A - A.mean(axis=0))    # PCA es una SVD de los datos centrados
print((S ** 2 / (len(A) - 1)).round(3))
```

El **signo** de un componente es arbitrario: la misma recta puede apuntar para cualquiera de los dos lados.

`PCA` centra los datos, pero **no los escala**. Si una columna está en metros y otra en milímetros, la segunda domina: estandarizá cuando las unidades no sean comparables.

### 4. Cuántos componentes

Con los dígitos (64 píxeles en la misma unidad, por eso acá no se escalan):

```python
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

digitos = load_digits()
X_tr, X_te, y_tr, y_te = train_test_split(digitos.data, digitos.target,
                                          random_state=42, stratify=digitos.target)
for k in (2, 10, 20, 30):
    p = PCA(n_components=k, svd_solver="full").fit(X_tr)       # fit solo con train
    clf = LogisticRegression(max_iter=5000).fit(p.transform(X_tr), y_tr)
    error = np.mean((X_te - p.inverse_transform(p.transform(X_te))) ** 2)
    print(k, "varianza:", round(float(p.explained_variance_ratio_.sum()), 3),
          "accuracy:", round(clf.score(p.transform(X_te), y_te), 3),
          "error reconstrucción:", round(float(error), 2))
```

![Varianza explicada acumulada de load_digits según la cantidad de componentes](img/varianza-acumulada.svg)

La accuracy pasa de alrededor de 0.59 con 2 componentes a 0.92 con 10 y 0.96 con 30, mientras el error de reconstrucción baja. El 95 % es una convención, no una garantía: PCA no mira `y`, y una dirección de poca varianza puede ser la que separa las clases. Elegí `k` con validación cuando el objetivo es predecir.

### 5. Cuando los datos son grandes

```python
from sklearn.decomposition import IncrementalPCA

completo = PCA(10, svd_solver="full").fit(X_tr)
otros = {"randomized": PCA(10, svd_solver="randomized", random_state=42),
         "incremental": IncrementalPCA(10, batch_size=200)}
for nombre, m in otros.items():
    m.fit(X_tr)
    parecido = np.abs((completo.components_ * m.components_).sum(axis=1))
    print(nombre, "parecido mínimo:", round(float(parecido.min()), 3))
```

El parecido es el valor absoluto del coseno entre direcciones (1 es idéntica). `randomized` coincide en las diez; la versión incremental coincide muy bien en las primeras y se aparta algo en las últimas, con un mínimo cercano a 0.92.

- **Randomized:** los datos entran en memoria y querés pocos componentes de muchos.
- **Incremental:** no entran; se procesan por lotes con `partial_fit`. Cada lote necesita al menos tantas filas como componentes.

### 6. Kernel PCA: cuando ninguna recta sirve

```python
from sklearn.datasets import make_circles
from sklearn.decomposition import KernelPCA
from sklearn.model_selection import cross_val_score

C, anillo = make_circles(400, factor=0.3, noise=0.05, random_state=42)
for nombre, m in [("lineal", PCA(2)),
                  ("rbf gamma=2", KernelPCA(2, kernel="rbf", gamma=2)),
                  ("rbf gamma=15", KernelPCA(2, kernel="rbf", gamma=15))]:
    Z = m.fit_transform(C)
    nota = cross_val_score(LogisticRegression(), Z, anillo, cv=5).mean()
    print(nombre, round(float(nota), 3))
```

![Círculos concéntricos con PCA lineal y con kernel PCA RBF](img/kernel-pca.svg)

PCA lineal solo rota los círculos y una regresión logística queda cerca del azar. Con `gamma=2` las clases se separan por completo; con `gamma=15` vuelve a empeorar. `gamma` se elige validando. (Acá la proyección se ajustó con todos los puntos para ilustrar; en una evaluación real va dentro de un `Pipeline`.) Kernel PCA además compara cada fila con todas, así que se vuelve caro con muchas filas.

### 7. Diagnóstico, cuándo usarlo y qué sigue

| Síntoma | Qué revisar |
|---|---|
| Un componente es casi una sola columna | Diferencia de escalas. |
| La accuracy cae al reducir | Pocos componentes, o la señal está en direcciones de baja varianza. |
| Resultados optimistas | El `fit` incluyó validación o test. |
| Un punto extremo define el primer componente | Outliers: investigalos antes de proyectar. |

Usalo para comprimir, visualizar o quitar redundancia. No lo uses si necesitás conservar columnas interpretables. Cuando la estructura es curva, la **clase 093** presenta LLE, que aprende a partir de los vecinos de cada punto.

### Practicá antes de los ejercicios

1. Varianzas explicadas `6, 3, 1`: ¿qué fracción conservan dos componentes?
2. ¿PCA usa la etiqueta `y`?
3. ¿Por qué se llama `transform` sobre test sin volver a hacer `fit`?
4. ¿Los componentes son columnas originales seleccionadas?

**Respuestas**

1. `9/10 = 90 %`.
2. No.
3. Para usar las mismas direcciones y medias aprendidas en train, sin fuga.
4. No: son combinaciones lineales de ellas.

### Ideas para llevarte

- PCA rota los ejes y los ordena por varianza.
- Mucha varianza no equivale a mucha utilidad para predecir.
- Escalar depende de las unidades.
- Randomized acelera; incremental ahorra memoria.
- Kernel PCA capta curvas, a cambio de ajustar `gamma`.

## 📖 Definiciones y características

- **PCA (Principal Component Analysis):** técnica lineal que proyecta los datos sobre los ejes ortogonales que capturan máxima varianza.
- **Componentes principales:** vectores ortonormales (filas de `components_`) que definen el nuevo sistema de coordenadas; el primero apunta a la dirección de máxima varianza, el segundo a la siguiente ortogonal, etc.
- **SVD (Singular Value Decomposition):** factorización `X = U Σ Vᵀ`; las columnas de `V` son los componentes principales y `Σ²/(n-1)` da la varianza explicada.
- **`explained_variance_ratio_`:** array con la fracción de varianza total capturada por cada componente; su suma acumulada guía la elección de `n_components`.
- **`IncrementalPCA`:** versión que procesa mini-batches con `partial_fit`; útil cuando `X` no entra en memoria. Costo: ligeramente más lenta y aproximada.
- **Randomized PCA (`svd_solver="randomized"`):** algoritmo estocástico que encuentra los primeros `d` componentes en `O(m·d²) + O(d³)` en vez de `O(m·n²) + O(n³)`. Default cuando `n_components << min(m, n)`.
- **KernelPCA:** aplica PCA en el espacio de features inducido por un kernel (RBF, poly, sigmoid); permite capturar estructura no-lineal (ej. swiss roll).
- **`gamma`:** hiperparámetro del kernel RBF que controla el ancho de la gaussiana; valor chico = kernel suave, valor alto = kernel angosto. Se tunea con `GridSearchCV`.
- **Scaling previo:** PCA es sensible a la escala — siempre **estandarizar** (`StandardScaler`) antes, salvo que todas las variables ya estén en la misma unidad.

## 📂 Dataset / recursos

- **MNIST** (`fetch_openml("mnist_784")`) — 70.000 × 784, ideal para mostrar reducción a ~150 componentes preservando 95% de varianza.
- **Swiss roll** (`sklearn.datasets.make_swiss_roll`) — para contrastar PCA lineal vs KernelPCA RBF.
- Géron, *Hands-On ML*, **cap. 8 — Dimensionality Reduction**, sección "PCA".

## 🧪 Ejercicios

1. Cargá MNIST, aplicá `StandardScaler` + `PCA(n_components=0.95)` y reportá cuántos componentes quedaron. Compará con el resultado sin escalar.
2. Graficá la **curva de varianza acumulada** (`cumsum(explained_variance_ratio_)`) y marcá el codo.
3. Compará tiempos de `PCA(svd_solver="full")` vs `"randomized"` sobre MNIST con `%timeit`.
4. Usá `IncrementalPCA` con `n_batches=100` y verificá que el resultado se aproxima al PCA full (cosine similarity entre componentes > 0.99).
5. Sobre `make_swiss_roll(n_samples=1000)`, aplicá `KernelPCA(kernel="rbf", gamma=0.04, n_components=2)` y comparalo con PCA lineal en un scatter 2D.

## 📝 Homework verificable

Construí un pipeline `StandardScaler → PCA → LogisticRegression` sobre MNIST (subset 10k) y:

1. Reportá accuracy con `n_components=50, 100, 154` (154 ≈ 95% de varianza sin escalar; con `StandardScaler` la cifra cambia).
2. Mostrá la matriz `pipe.named_steps["pca"].components_.shape` y el `explained_variance_ratio_.sum()`.
3. Entregá notebook + un párrafo explicando el trade-off accuracy vs nº de componentes.

**Criterio de aceptación:** accuracy ≥ 0.90 con `n_components=100` y curva de varianza acumulada graficada.

## ⚠️ Errores comunes

1. **No escalar antes de PCA** — variables con varianza grande (por unidad, no por información) dominan los componentes. Siempre `StandardScaler` primero.
2. Usar PCA para reducir dimensionalidad **antes** de un modelo basado en árboles (RF, XGBoost) — no aporta, suele no aportar a la accuracy y se pierde interpretabilidad. Ojo: los árboles **no** son invariantes a rotaciones (sí a cambios monótonos de escala por feature), así que validá con y sin PCA.
3. Interpretar los componentes como "features originales seleccionadas" — son **combinaciones lineales**, no subconjuntos.
4. Aplicar `PCA().fit(X_train_and_test)` — fuga de datos. Hacer `fit` solo sobre train y `transform` sobre test.
5. Olvidar que `KernelPCA` **no tiene `inverse_transform`** por default — hay que pasar `fit_inverse_transform=True`.

## ❓ Preguntas frecuentes

1. **¿Cuántos componentes elegir?** Regla práctica: el menor `d` tal que `cumsum(explained_variance_ratio_) ≥ 0.95`. También se puede usar `n_components="mle"` (Minka) o ver el codo del scree plot.
2. **¿PCA mejora siempre la accuracy?** No. Reduce ruido y acelera el entrenamiento, pero puede perder información discriminativa. Validá con CV.
3. **¿Cuándo usar Incremental vs Randomized?** Incremental si `X` no entra en RAM; Randomized si entra pero querés velocidad y `n_components` es chico vs dimensión original.
4. **¿KernelPCA reemplaza a t-SNE/UMAP?** No. KernelPCA preserva varianza global en el espacio kernel; t-SNE/UMAP preservan estructura local. Son herramientas distintas (ver clases 093-094).
5. **¿Por qué PCA es sensible a outliers?** Porque maximiza varianza y los outliers tienen varianza desproporcionada. Investigalos antes de proyectar; `RobustScaler` reduce su efecto en el escalado, pero no vuelve robusto a PCA.

## 🔗 Referencias

- Géron, A. *Hands-On Machine Learning*, 3ª ed., **cap. 8 — Dimensionality Reduction**, secciones "PCA", "Randomized PCA", "Incremental PCA", "Kernel PCA".
- scikit-learn user guide: <https://scikit-learn.org/1.8/modules/decomposition.html#pca>
- Halko, Martinsson & Tropp (2011), *Finding structure with randomness* — paper original de Randomized SVD.
- Schölkopf, Smola & Müller (1998), *Nonlinear component analysis as a kernel eigenvalue problem*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-092-pca-proyeccion-varianza-explicada-incremental-randomized-kernel-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-092-pca-proyeccion-varianza-explicada-incremental-randomized-kernel-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 093 — LLE (Locally Linear Embedding)](../093-lle/README.md)
