# Clase 098 — Gaussian Mixture Models

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 9**. ⏱️ Duración estimada: **70 min**.

> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Entender los **Gaussian Mixture Models (GMM)** como modelo probabilístico de *soft clustering*, ajustarlos con el algoritmo **EM** en scikit-learn, elegir el número de componentes con **BIC/AIC**, y conocer las variantes (`covariance_type`, `BayesianGaussianMixture`) para aplicarlas en clustering, densidad y detección de anomalías.

## 📚 Resultados de aprendizaje

Al finalizar la clase vas a poder:

1. Explicar qué es un GMM y cómo se diferencia de K-Means (asignación dura vs. probabilística).
2. Ajustar un `GaussianMixture` con scikit-learn y obtener `predict`, `predict_proba` y `score_samples`.
3. Seleccionar el número óptimo de componentes comparando **BIC** y **AIC** en una grilla.
4. Elegir el `covariance_type` apropiado (`full`, `tied`, `diag`, `spherical`) según supuestos y tamaño del dataset.
5. Usar `BayesianGaussianMixture` para que el modelo descarte componentes innecesarios automáticamente.

## 🗺️ Temas

- Modelos de mezcla: intuición y fórmula.
- Algoritmo **Expectation-Maximization (EM)**: paso E (responsabilidades) + paso M (actualizar medias, covarianzas, pesos).
- API de `sklearn.mixture.GaussianMixture`: `n_components`, `covariance_type`, `n_init`, `tol`.
- Métodos: `predict_proba` (soft), `score_samples` (log-densidad), `sample` (generar datos).
- Selección de modelo con **BIC** y **AIC**.
- Variantes de covarianza y su impacto en parámetros / sesgo / varianza.
- **Bayesian GMM** con prior de Dirichlet: aprende cuántos componentes hacen falta.
- Detección de anomalías por umbral sobre densidad.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Componente | Una de las campanas gaussianas de la mezcla. |
| Peso (`π`) | Qué proporción de los datos explica cada componente. |
| Covarianza | Tamaño, estiramiento e inclinación de una componente. |
| Responsabilidad | Probabilidad de que un punto venga de cada componente, según el modelo. |
| BIC / AIC | Puntajes que premian el ajuste y castigan la complejidad; menor es mejor. |

**Recorrido de la lección:** el problema → mezcla de campanas → responsabilidad a mano → EM → forma de la covarianza → elegir `K` → anomalías → práctica.

### 1. El problema

K-Means dice "este punto es del grupo 2" aunque esté justo en la frontera, y tiende a suponer grupos redondos. Muchas veces los grupos se solapan, son alargados o tienen tamaños distintos, y te interesa saber **cuán segura** es la asignación.

### 2. La intuición

Las alturas de una multitud mezclan niñas, niños y personas adultas. Cada subpoblación tiene su campana, y lo que observás es la suma. Un GMM intenta recuperar las campanas sin que nadie te diga quién es quién.

### 3. Un ejemplo para hacer a mano

Dos componentes en una dimensión, ambas con peso 0.5: A con media 2 y desvío 1; B con media 6 y desvío 2. ¿De quién es `x = 3`?

1. `peso × densidad` en A: `0.121`.
2. `peso × densidad` en B: `0.0324`.
3. Normalizar: A = `0.121 / (0.121 + 0.0324) = 0.79`; B = `0.21`.

```python
import numpy as np
from scipy.stats import norm

x = 3.0
aportes = np.array([0.5 * norm.pdf(x, loc=2, scale=1),     # componente A
                    0.5 * norm.pdf(x, loc=6, scale=2)])    # componente B
print("aportes:", aportes.round(4))
print("responsabilidades:", (aportes / aportes.sum()).round(2))
```

![Dos campanas ponderadas y la responsabilidad de cada una en x igual a 3](img/responsabilidades.svg)

Eso es el **paso E** de EM. El **paso M** actualiza cada componente usando esas fracciones como pesos: este punto cuenta 0.79 para la media de A y 0.21 para la de B. Se alternan hasta que la verosimilitud casi no mejora. Como en K-Means, el resultado es un óptimo local: usá varios `n_init`.

### 4. La forma importa

Generamos una nube alargada e inclinada y otra redonda y chica, cercanas entre sí.

```python
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
from sklearn.mixture import GaussianMixture

rng = np.random.default_rng(42)
G = np.vstack([rng.multivariate_normal([0, 0], [[3, 2.6], [2.6, 3]], 300),
               rng.multivariate_normal([2.5, -1.5], [[0.4, 0], [0, 0.4]], 200)])
real = np.repeat([0, 1], [300, 200])

km = KMeans(2, n_init=10, random_state=42).fit_predict(G)
print("K-Means", round(adjusted_rand_score(real, km), 2))

for tipo in ("spherical", "diag", "tied", "full"):
    m = GaussianMixture(2, covariance_type=tipo, n_init=5, random_state=42).fit(G)
    print(tipo, round(m.bic(G)), round(adjusted_rand_score(real, m.predict(G)), 2))
```

| Modelo | Supuesto | BIC | ARI |
|---|---|---|---|
| K-Means | cercanía a un centro | — | 0.29 |
| `spherical` | círculos | 3863 | 0.01 |
| `diag` | elipses sin inclinar | 3842 | 0.38 |
| `tied` | una misma elipse para todos | 3654 | 0.98 |
| `full` | cada una su elipse | 3414 | 1.0 |

![Grupos recuperados por K-Means y por un GMM con covarianza completa, con sus elipses](img/formas.svg)

`full` gana porque coincide con cómo se generaron los datos. La flexibilidad cuesta parámetros: con muchas columnas y pocas filas, una covarianza más restringida puede ser mejor.

### 5. Elegir `K`

El ajuste casi siempre mejora al sumar componentes. BIC y AIC le restan una penalización por la cantidad de **parámetros** libres (no de componentes).

```python
for k in range(1, 7):
    m = GaussianMixture(k, n_init=5, random_state=42).fit(G)
    print(k, round(float(m.bic(G)), 1), round(float(m.aic(G)), 1), round(float(m.score(G)), 4))
```

| `K` | BIC | AIC | Log-verosimilitud media |
|---|---|---|---|
| 1 | 3904.1 | 3883.0 | −3.873 |
| 2 | 3414.2 | 3367.8 | −3.3458 |
| 3 | 3442.4 | 3370.8 | −3.3368 |
| 6 | 3538.4 | 3390.9 | −3.3209 |

![BIC y AIC en función de la cantidad de componentes](img/bic-aic.svg)

Ambos tienen su mínimo en 2. La última columna sigue subiendo: por sí sola te haría elegir 6.

El modelo bayesiano permite pedir componentes de sobra y deja casi en cero los que no usa:

```python
from sklearn.mixture import BayesianGaussianMixture

bayes = BayesianGaussianMixture(n_components=8, weight_concentration_prior=0.01,
                                max_iter=1000, random_state=42).fit(G)
print(bayes.weights_.round(3))
```

Los pesos son aproximadamente `0.601`, `0.399` y el resto cero. Depende del *prior* y de que los grupos sean razonablemente gaussianos.

### 6. Probabilidades y rarezas

```python
modelo = GaussianMixture(2, n_init=5, random_state=42).fit(G)
proba = modelo.predict_proba(G)
print("puntos dudosos:", (proba.max(axis=1) < 0.9).sum())

log_densidad = modelo.score_samples(G)
umbral = np.percentile(log_densidad, 2)
print("marcados como raros:", (log_densidad < umbral).sum())
```

Hay `7` puntos cuya asignación no llega al 90 %. Son dos preguntas distintas: `predict_proba` dice **de cuál** componente es; `score_samples` dice **cuán plausible** es el punto bajo toda la mezcla. Un punto lejanísimo puede tener responsabilidad 1.0 y densidad bajísima. El umbral del 2 % marca 10 filas porque lo decidiste, no porque el modelo haya descubierto que hay 10 anomalías.

### Diagnóstico y puente

- **No converge o cambia entre semillas:** más `n_init` e iteraciones.
- **Una componente colapsa sobre pocos puntos:** subí `reg_covar` o reducí `K`.
- **Grupos curvos:** una gaussiana no los representa; harán falta varias, o DBSCAN.
- **Probabilidades muy seguras:** son seguridad *dentro del modelo*, no garantía.

Usalo cuando los grupos son aproximadamente elípticos y te sirve la incertidumbre. En la **clase 099** la detección de anomalías pasa a ser el objetivo principal.

### Practicá antes de los ejercicios

1. Los aportes de dos componentes a un punto son 0.3 y 0.1. ¿Responsabilidades?
2. ¿Qué `covariance_type` permite elipses inclinadas y distintas entre sí?
3. ¿Por qué no elegir `K` por máxima verosimilitud?
4. ¿`predict_proba = [0.99, 0.01]` significa que el punto es normal?

**Respuestas**

1. 0.75 y 0.25.
2. `full`.
3. Porque tiende a crecer al agregar componentes.
4. No: solo compara componentes entre sí; para rareza mirá `score_samples`.

### Ideas para llevarte

- Un GMM describe los datos como una suma de campanas.
- EM alterna repartir responsabilidades y actualizar parámetros.
- La covarianza es una decisión sobre la forma de los grupos.
- BIC y AIC orientan; no reemplazan revisar el resultado.

## 📖 Definiciones y características

- **Gaussian Mixture Model (GMM):** modelo generativo que asume que los datos provienen de una mezcla ponderada de *K* distribuciones gaussianas multivariadas. Cada punto tiene probabilidad de pertenecer a cada componente.
- **Mixture (mezcla):** combinación convexa `p(x) = Σ πk · N(x | μk, Σk)` con pesos `πk` que suman 1.
- **EM algorithm (Expectation-Maximization):** procedimiento iterativo que alterna entre estimar las responsabilidades de cada componente sobre cada punto (E) y reestimar parámetros maximizando la verosimilitud esperada (M). Converge a un óptimo local.
- **Soft clustering:** asignación probabilística — cada punto recibe un vector de probabilidades de pertenencia, no una etiqueta única. Útil cuando los clusters se solapan.
- **`covariance_type`:** controla la forma de las matrices de covarianza.
  - `full`: cada componente tiene su propia matriz completa (más flexible, más parámetros).
  - `tied`: todos comparten la misma matriz.
  - `diag`: matrices diagonales (ejes alineados).
  - `spherical`: una sola varianza escalar por componente (clusters esféricos).
- **BIC (Bayesian Information Criterion):** `−2·log L + k·log n`. Penaliza fuerte la complejidad; preferí el modelo con BIC mínimo. Tiende a elegir modelos más parsimoniosos.
- **AIC (Akaike Information Criterion):** `−2·log L + 2·k`. Penaliza menos que BIC; suele elegir modelos algo más complejos.
- **`BayesianGaussianMixture`:** variante con prior de Dirichlet sobre los pesos. Si fijás `n_components` alto, el modelo "apaga" los componentes sobrantes (pesos ≈ 0), evitando elegir K manualmente.

## 📂 Dataset / recursos

- `sklearn.datasets.make_blobs` con clusters de varianzas distintas (para ver el aporte vs. K-Means).
- `sklearn.datasets.load_iris` para validar agrupamiento contra etiquetas reales.
- Opcional: dataset *Old Faithful* (geyser) — clásico ejemplo de mezcla bimodal.

## 🧪 Ejercicios

1. **Ajuste básico:** generá `make_blobs` con 3 centros y `cluster_std` variable. Ajustá `GaussianMixture(n_components=3)` y compará `predict` con las etiquetas reales (ARI).
2. **Soft vs. hard:** sobre el mismo dataset, mostrá `predict_proba` de 5 puntos cerca de la frontera. Compará con la asignación dura de K-Means.
3. **Selección de K con BIC/AIC:** ajustá GMMs con `n_components` de 1 a 10. Graficá BIC y AIC vs. K e identificá el mínimo.
4. **`covariance_type`:** repetí el ajuste con los 4 tipos sobre un dataset con clusters elípticos rotados. Compará BIC y visualizá las elipses de covarianza.
5. **Bayesian GMM:** ajustá `BayesianGaussianMixture(n_components=10, weight_concentration_prior=0.01)` sobre datos con 3 clusters reales y mostrá que los pesos efectivos son ≈ 3.

## 📝 Homework verificable

Sobre `load_iris` (sin usar la etiqueta para entrenar):

1. Estandarizá las features.
2. Ajustá GMMs con `n_components` de 1 a 8 y `covariance_type` en `['full', 'tied', 'diag', 'spherical']`.
3. Elegí el `(n_components, covariance_type)` con BIC mínimo.
4. Calculá el **Adjusted Rand Index** entre `predict` del mejor modelo y `y` real.

**Criterio:** usando `n_init=10` y `random_state=42`, el modelo con BIC mínimo tiene `n_components ∈ {2, 3}`; además, el GMM `full` de 3 componentes logra ARI ≥ 0.85. Explicá por qué el BIC y el ARI pueden preferir modelos distintos.

## ⚠️ Errores comunes

1. **No estandarizar las features.** GMM con `covariance_type='spherical'` o `'diag'` es muy sensible a la escala.
2. **Usar `n_init=1`** (default). EM converge a óptimos locales; subí a `n_init=10` para resultados estables.
3. **Elegir K mirando solo la log-verosimilitud.** Siempre aumenta con K; usá BIC/AIC que penalizan complejidad.
4. **`covariance_type='full'` con pocos datos y alta dimensión:** explota los parámetros (`K · d · (d+1)/2`) y sobreajusta. Bajá a `diag` o `tied`.
5. **Asumir que `predict_proba` da incertidumbre calibrada.** Da responsabilidades dentro del modelo; si el modelo está mal especificado, las probas pueden ser engañosas.

## ❓ Preguntas frecuentes

1. **¿GMM o K-Means?** K-Means es más rápido y simple, pero asume clusters esféricos de igual tamaño y asigna duro. GMM permite clusters elípticos, tamaños distintos, solapamiento y da probabilidades. Si tus clusters son claramente esféricos y no se solapan, K-Means alcanza.
2. **¿BIC o AIC?** Si querés el modelo más parsimonioso y tenés muchos datos, usá **BIC**. Si priorizás capacidad predictiva y no te molesta un modelo algo más complejo, usá **AIC**. En la práctica, mostrá los dos y mirá si coinciden.
3. **¿Cómo detecto anomalías con GMM?** Calculá `score_samples(X)` (log-densidad) y marcá como anomalía los puntos con score bajo un percentil (ej. 4%).
4. **¿Sirve para datos de alta dimensión?** Con `covariance_type='full'` no escala bien (muchos parámetros). Reducí dimensión con PCA o usá `diag`/`tied`.
5. **¿Qué hace `BayesianGaussianMixture` que no haga GMM?** Aprende cuántos componentes son necesarios: si fijás `n_components` alto, los sobrantes quedan con peso ≈ 0. Evita la búsqueda en grilla de K.

## 🔗 Referencias

- Géron, *Hands-On ML* (3ª ed.), cap. 9 § "Gaussian Mixtures".
- scikit-learn — [Gaussian Mixture Models](https://scikit-learn.org/1.8/modules/mixture.html).
- scikit-learn — [`GaussianMixture`](https://scikit-learn.org/1.8/modules/generated/sklearn.mixture.GaussianMixture.html) y [`BayesianGaussianMixture`](https://scikit-learn.org/1.8/modules/generated/sklearn.mixture.BayesianGaussianMixture.html).
- Bishop, *Pattern Recognition and Machine Learning*, cap. 9 (EM y mixtures).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-098-gaussian-mixture-models-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-098-gaussian-mixture-models-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 099 — Detección de anomalías: Isolation Forest, LOF, One-Class SVM](../099-deteccion-de-anomalias-isolation-forest-lof-one-class-svm/README.md)
