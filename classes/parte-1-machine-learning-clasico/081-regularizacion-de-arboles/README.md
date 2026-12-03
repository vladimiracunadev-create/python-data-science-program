# Clase 081 — Regularización de árboles

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 6**. ⏱️ Duración estimada: **50 min**.
>
> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno controle el overfitting de un `DecisionTreeClassifier`/`Regressor` usando hiperparámetros de regularización (pre-pruning) y cost-complexity pruning (post-pruning), y sepa elegir entre ambas estrategias en función del problema.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Identificar overfitting** en un árbol sin regularizar (train accuracy ≈ 1, test bajo).
2. **Tunear** `max_depth`, `min_samples_split`, `min_samples_leaf`, `max_leaf_nodes`, `max_features` con `GridSearchCV`.
3. **Aplicar cost-complexity pruning** vía `ccp_alpha` y leer la curva `cost_complexity_pruning_path`.
4. **Diferenciar pre-pruning** (frenar el crecimiento) de **post-pruning** (podar después).
5. **Justificar** la elección de hiperparámetros con curvas de validación, no a ojo.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Árboles sin regularizar = overfitting garantizado | Un árbol crece hasta hojas puras. |
| 2 | `max_depth` y `max_leaf_nodes` | Los dos frenos más efectivos y baratos. |
| 3 | `min_samples_split` / `min_samples_leaf` | Frenan splits sobre muestras chicas (ruido). |
| 4 | `max_features` | Aleatoriza el split; antesala de Random Forest. |
| 5 | `ccp_alpha` (cost-complexity pruning) | Post-pruning principled, basado en `α`. |
| 6 | Pre-pruning vs post-pruning | Trade-off: rapidez vs óptimo bias-variance. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Sobreajuste | Aprender el ruido del entrenamiento como si fuera señal. |
| Regularizar | Limitar el modelo para que generalice mejor. |
| Pre-poda | Frenar el árbol mientras crece. |
| Post-poda | Dejarlo crecer y después cortar ramas. |
| `ccp_alpha` | Precio que se cobra por cada hoja al podar. |
| Validación cruzada (CV) | Evaluar varias veces dentro del entrenamiento (clase 052). |

**Recorrido de la lección:** el problema → profundidad → tamaño de hoja → poda por costo → elegir sin mirar el test → diagnóstico → práctica.

### 1. El problema

Un árbol sin límites sigue preguntando hasta que cada hoja es pura. Si una fila tiene una etiqueta rara por azar, el árbol le construye un rincón propio. En `make_moons` con mucho ruido acierta 1.000 en entrenamiento y 0.807 en test.

### 2. La intuición

Es como estudiar memorizando las respuestas de exámenes viejos. Sacás un diez en esos mismos exámenes y fallás cuando cambian las preguntas. Regularizar es obligarte a resumir: con menos reglas, tenés que quedarte con las que se repiten.

### 3. Frenar por profundidad

```python
from sklearn.datasets import make_moons
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = make_moons(n_samples=1000, noise=0.4, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

def resumen(**frenos):
    t = DecisionTreeClassifier(random_state=42, **frenos)
    cv = cross_val_score(t, X_train, y_train, cv=5).mean()
    t.fit(X_train, y_train)
    print(f"{frenos} hojas={t.get_n_leaves():>3} train={t.score(X_train, y_train):.3f} "
          f"cv={cv:.3f} test={t.score(X_test, y_test):.3f}")

for d in [1, 3, 6, 10, None]:
    resumen(max_depth=d)
```

| `max_depth` | Hojas | Train | CV | Test |
|---|---|---|---|---|
| 1 | 2 | 0.777 | 0.761 | 0.800 |
| 3 | 7 | 0.871 | 0.856 | 0.857 |
| 6 | 32 | 0.907 | 0.849 | 0.847 |
| 10 | 83 | 0.960 | 0.807 | 0.823 |
| sin límite | 116 | 1.000 | 0.791 | 0.807 |

El entrenamiento sube siempre. La validación sube, alcanza un máximo y baja: esa caída es el sobreajuste.

![Accuracy de entrenamiento y validación cruzada según la profundidad máxima](img/profundidad.svg)

### 4. Frenar por tamaño de hoja

`min_samples_leaf` exige que cada hoja conserve una cantidad mínima de filas. Hay 700 filas de entrenamiento:

```python
for hoja in [1, 5, 20, 50, 200]:
    resumen(min_samples_leaf=hoja)
```

Con 1 fila por hoja se memoriza; con 20, la validación llega a 0.864; con 200 quedan 3 hojas y la validación cae a 0.761.

![Fronteras de un árbol sin límites y de otro con al menos veinte filas por hoja](img/fronteras-hoja.svg)

`max_depth`, `min_samples_split` y `max_leaf_nodes` son otros frenos. Se pueden combinar, pero conviene empezar buscando dos para entender qué hace cada uno.

### 5. Poda por costo-complejidad, a mano

La post-poda compara subárboles con `costo = R(T) + α·hojas`, donde `R(T)` mide el error o la impureza total de las hojas. Con valores inventados:

| Subárbol | `R(T)` | Hojas | `α = 0.005` | `α = 0.02` | `α = 0.2` |
|---|---|---|---|---|---|
| Grande | 0.10 | 8 | **0.140** | 0.26 | 1.70 |
| Mediano | 0.15 | 3 | 0.165 | **0.21** | 0.75 |
| Raíz sola | 0.40 | 1 | 0.405 | 0.42 | **0.60** |

Cuanto más caro es tener hojas, más chico es el árbol que gana. `scikit-learn` calcula los valores de `α` donde cambia el árbol:

```python
import numpy as np

camino = DecisionTreeClassifier(random_state=42).cost_complexity_pruning_path(X_train, y_train)
alfas = np.unique(np.clip(camino.ccp_alphas, 0, None))   # evita negativos por redondeo
puntajes = [cross_val_score(DecisionTreeClassifier(ccp_alpha=a, random_state=42),
                            X_train, y_train, cv=5).mean() for a in alfas]
mejor = float(alfas[int(np.argmax(puntajes))])
print("alfa elegido:", round(mejor, 4))
resumen(ccp_alpha=mejor)
```

El valor elegido es 0.004: deja 7 hojas y acierta 0.857 en test.

![Accuracy de validación cruzada para cada alfa de poda](img/poda-alfa.svg)

El `α` se elige con validación **dentro del entrenamiento**. Si lo elegís mirando el test, ese número deja de ser una estimación honesta.

### 6. Diagnóstico y cuándo usarlo

| Lo que ves | Lectura | Acción |
|---|---|---|
| Train alto, CV bajo | Sobreajuste | Más frenos. |
| Train y CV bajos | Subajuste | Aflojar frenos o mejorar columnas. |
| CV casi igual para varios valores | Meseta | Elegir el árbol más simple. |
| El mejor valor está en el borde | Rango corto | Ampliar la búsqueda. |

Usá estos frenos cuando el árbol es el modelo final. En bosques (clase 085) es habitual dejar árboles profundos, porque promediar ya reduce la varianza. Regularizar tampoco arregla etiquetas mal puestas ni columnas sin información.

En la **clase 082** los mismos frenos controlan árboles que predicen números.

### Practicá antes de los ejercicios

1. ¿Subir `min_samples_leaf` tiende a agrandar o a achicar el árbol?
2. Con `α = 0`, ¿qué subárbol de la tabla gana?
3. Train 0.99 y validación 0.78: ¿qué problema es?
4. ¿Por qué un árbol de profundidad 3 puede tener menos de 8 hojas?

**Respuestas**

1. A achicarlo.
2. El grande: solo cuenta `R(T)`.
3. Sobreajuste.
4. Porque algún nodo ya no se divide, por ejemplo si es puro; el máximo es `2³ = 8`.

### Ideas para llevarte

- Un árbol sin límites puede memorizar el entrenamiento.
- La pre-poda frena; la post-poda recorta.
- `ccp_alpha` pone precio a cada hoja.
- Los hiperparámetros se eligen con validación, no con el test.
- Entre resultados parecidos, preferí el árbol más simple.

## 📖 Definiciones y características

**`max_depth`**
: Profundidad máxima del árbol. Default `None` (crece hasta hojas puras → overfit). Valor típico: 3–10. El hiperparámetro más impactante y barato de tunear.

**`min_samples_split`**
: Mínimo de muestras que un nodo necesita para ser **candidato a split**. Default 2 (cualquier nodo se parte). Subirlo (ej. 20) bloquea splits sobre muestras chicas, que suelen ser ruido.

**`min_samples_leaf`**
: Mínimo de muestras que debe quedar en **cada hoja resultante** del split. Default 1 (hojas con 1 sample → memorización). Subirlo a 5–20 suaviza la frontera.

**`max_leaf_nodes`**
: Tope absoluto de hojas. El árbol crece en best-first (mejor reducción de impureza primero) hasta alcanzarlo. Limita el tamaño como `max_depth`, pero no es equivalente: controla el número de hojas, no la profundidad, y el árbol puede crecer desbalanceado.

**`max_features`**
: Cantidad de features consideradas en cada split. Default = todas. Bajarlo (`sqrt`, `log2`) introduce aleatoriedad, reduce varianza y acelera el fit. Es la idea base de Random Forest.

**`ccp_alpha` (cost-complexity pruning)**
: Hiperparámetro `α ≥ 0` que penaliza la complejidad del árbol al podar. Se minimiza `R(T) + α·|T|` donde `|T|` = nº de hojas. `α=0` no poda; `α` grande poda agresivo. Se elige con `cost_complexity_pruning_path()` + CV.

**Pre-pruning**
: Frenar el crecimiento **durante** el fit con `max_depth`, `min_samples_*`, `max_leaf_nodes`. Rápido y simple — es lo que más se usa.

**Post-pruning**
: Dejar crecer el árbol completo y **después** podarlo con `ccp_alpha`. Más fundamentado teóricamente, pero requiere doble pasada (fit completo + path + CV).

## 📂 Dataset / recursos

`moons` de `sklearn.datasets.make_moons(n_samples=1000, noise=0.4)` — clásico para visualizar fronteras de decisión y el efecto de regularizar.

## 🧪 Ejercicios

**1.** **Overfit baseline.** Entrená un `DecisionTreeClassifier()` sin tocar nada sobre `moons`. Reportá train vs test accuracy. ¿Cuánto gap hay?

**2.** **`max_depth` sweep.** Para `max_depth ∈ {1, 2, 3, 5, 10, None}` graficá train y test accuracy. Identificá el punto donde empieza el overfit.

**3.** **GridSearch.** Buscá con `GridSearchCV(cv=5)` la mejor combinación de `max_depth`, `min_samples_leaf` y `max_leaf_nodes`. Reportá mejores params y test score.

**4.** **Cost-complexity path.** Llamá `tree.cost_complexity_pruning_path(X_train, y_train)` para obtener `ccp_alphas`. Entrená un árbol por cada `α` y graficá test accuracy vs `α`. Elegí el óptimo.

**5.** **Visualización de fronteras.** Plotteá la decision boundary de (a) árbol sin regularizar y (b) árbol con `max_depth=4`. Compará overfit visual.

## 📝 Homework verificable

Notebook con `moons` (noise=0.4, 1000 samples, split 70/30): (a) baseline sin regularizar — reportar gap train/test; (b) `GridSearchCV` sobre `max_depth` y `min_samples_leaf` con 5-fold; (c) cost-complexity pruning — graficar `ccp_alphas` vs test accuracy y elegir el mejor `α`; (d) comparar test accuracy de los 3 modelos (baseline, grid, pruned) en tabla.

**Criterio de aceptación:** El modelo regularizado tiene **gap train-test ≤ 5 pp** y test accuracy ≥ baseline. La elección de `α` está justificada con la curva, no a ojo.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Train accuracy = 1.0, test = 0.75 | Árbol sin regularizar memorizó train. **Fix**: bajá `max_depth` (3–10) o subí `min_samples_leaf` (≥5). |
| `GridSearchCV` tarda eternamente | Grilla enorme sobre 4+ hiperparámetros. **Fix**: empezá con 2 (`max_depth`, `min_samples_leaf`) y refiná después. |
| `ccp_alpha` no hace nada | Default es `0.0` (sin pruning). **Fix**: corré `cost_complexity_pruning_path` primero para ver el rango de `α` útil. |
| `min_samples_split=2` no parece frenar nada | 2 es el default y permite dividir cualquier nodo con al menos dos muestras. **Fix**: subilo a 10–20 para que tenga efecto regularizador real. |
| Tuneás `max_features=sqrt` y los resultados son inestables corrida a corrida | `max_features < n_features` introduce aleatoriedad. **Fix**: fijá `random_state` y promediá con CV. |

## ❓ Preguntas frecuentes

**❓ ¿Pre-pruning o post-pruning?**

**Pre-pruning** (`max_depth`, `min_samples_leaf`) en el 90% de los casos: rápido, simple, suficiente. **Post-pruning** (`ccp_alpha`) cuando querés un árbol único, interpretable, óptimo bias-variance — típico en problemas tabulares chicos donde el árbol es el modelo final, no un building block. Para ensembles (RF, GBM), pre-pruning y listo.

**❓ ¿`max_depth` o `max_leaf_nodes`?**

`max_depth` es más fácil de interpretar ("profundidad ≤ 5"). `max_leaf_nodes` es más flexible — deja que el árbol sea asimétrico y crezca solo donde realmente reduce impureza. Si te importa interpretabilidad: `max_depth`. Si te importa performance: `max_leaf_nodes`.

**❓ ¿Cómo elijo `min_samples_leaf`?**

Regla de dedo: 1–5% de `n_samples`. Con 1000 filas, probá 10–50. Cuanto más ruidoso el dataset, más alto.

**❓ ¿`max_features` regulariza?**

Sí, indirectamente: al limitar features candidatas por split, fuerza al árbol a usar features sub-óptimas y reduce varianza. Es el mecanismo central de Random Forest, no tanto de árbol único.

**❓ ¿Por qué `ccp_alpha` se usa poco en la práctica?**

Porque (a) requiere doble pasada (path + CV), (b) en ensembles ya tenés regularización implícita por agregación, (c) `max_depth + min_samples_leaf` suele alcanzar. Pero es la podada con mejor fundamento teórico (Breiman et al., CART).

## 🔗 Referencias

- Géron, **cap. 6** § "Regularization Hyperparameters".
- [scikit-learn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [scikit-learn — Post pruning decision trees with cost complexity pruning](https://scikit-learn.org/1.8/auto_examples/tree/plot_cost_complexity_pruning.html)
- Breiman, Friedman, Olshen & Stone (1984), *Classification and Regression Trees* — el paper original de CART y cost-complexity pruning.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-081-regularizacion-de-arboles-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-081-regularizacion-de-arboles-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 082 — Regresión con árboles](../082-regresion-con-arboles/README.md)
