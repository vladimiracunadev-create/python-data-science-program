# Clase 080 — Árboles de decisión: entrenamiento, visualización, CART

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 6** § *Training and Visualizing a Decision Tree*.
> ⏱️ Duración estimada: **60 min**.
>
> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno entrene un `DecisionTreeClassifier` con el algoritmo CART, entienda cómo se elige cada split (criterio Gini/Entropy), y sepa **leer el árbol** — tanto el dibujo (`plot_tree`) como el código (`export_graphviz`) — para auditar las decisiones del modelo.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Entrenar** un `DecisionTreeClassifier` de scikit-learn sobre un dataset tabular (Iris) y predecir clases / probabilidades.
2. **Explicar el algoritmo CART**: greedy, binario, busca el par `(feature, threshold)` que minimiza la impureza ponderada de los dos hijos.
3. **Calcular Gini y entropía** a mano sobre un nodo con `k` clases y elegir el split óptimo entre candidatos.
4. **Visualizar** el árbol entrenado con `plot_tree` (matplotlib) y `export_graphviz` (DOT → PNG/SVG), interpretando `samples`, `value`, `class`, `gini`.
5. **Identificar la decision boundary axis-aligned**: cada split es ortogonal a un eje, lo que limita al árbol frente a fronteras oblicuas.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | `DecisionTreeClassifier` API | El estimador base del capítulo y de Random Forest / Gradient Boosting. |
| 2 | Algoritmo CART | Saber qué hace el `.fit()` por debajo evita tunear a ciegas. |
| 3 | Criterio Gini vs Entropy | Casi siempre dan el mismo árbol; saber cuándo importa. |
| 4 | Visualización: `plot_tree` y Graphviz | Auditar el modelo y comunicarlo a no-técnicos. |
| 5 | Interpretación de nodos | Leer `value=[n0, n1, n2]`, `samples`, `class` predicha. |
| 6 | Decision boundary axis-aligned | Limitación geométrica que explica por qué los bosques mejoran tanto. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Nodo | Una pregunta del tipo «¿columna ≤ umbral?». |
| Hoja | Nodo final: ya no pregunta, responde. |
| Impureza | Cuánto se mezclan las clases dentro de un nodo. |
| Gini | `1 − Σ p²`: vale 0 si hay una sola clase. |
| CART | Algoritmo que arma el árbol cortando de a dos ramas. |
| Voraz (*greedy*) | Elige el mejor corte de ahora, sin mirar los siguientes. |

**Recorrido de la lección:** el problema → un corte a mano → el árbol de Iris → leer el dibujo → fronteras → diagnóstico → práctica.

### 1. El problema

Querés clasificar y además **explicar** la decisión. Un modelo lineal da coeficientes; muchas personas entienden mejor una cadena de preguntas: «¿el pétalo mide 2.45 cm o menos? Entonces es *setosa*».

La dificultad es que hay muchísimos árboles posibles. Hace falta una regla para construir uno bueno sin probarlos todos.

### 2. La intuición

Es el juego de las veinte preguntas. Una buena pregunta divide las posibilidades en grupos lo más «ordenados» que se pueda. CART prueba cada columna y cada umbral, se queda con el que más ordena y repite dentro de cada grupo.

### 3. Un corte hecho a mano

Seis filas, una columna `x = [1, 2, 3, 4, 5, 6]` y clases `A, A, A, B, A, B`. En la raíz hay 4 A y 2 B:

`Gini = 1 − (4/6)² − (2/6)² = 0.444`

Para evaluar un corte se calcula el Gini de cada lado y se promedia **ponderando por la cantidad de filas**:

| Corte | Izquierda | Derecha | Cuenta | Costo |
|---|---|---|---|---|
| `x ≤ 2.5` | A A (0) | A B A B (0.5) | `2/6·0 + 4/6·0.5` | 0.333 |
| `x ≤ 3.5` | A A A (0) | B A B (0.444) | `3/6·0 + 3/6·0.444` | **0.222** |
| `x ≤ 4.5` | A A A B (0.375) | A B (0.5) | `4/6·0.375 + 2/6·0.5` | 0.417 |

De estos tres gana `x ≤ 3.5`: deja un hijo puro. El hijo derecho se vuelve a cortar con la misma receta.

![Seis filas y el costo Gini ponderado de tres cortes candidatos](img/cortes-gini.svg)

La entropía (`−Σ p·log₂ p`) es otra forma de medir mezcla. Suele elegir cortes parecidos.

### 4. El mismo proceso con Iris

Usamos solo largo y ancho del pétalo, y reservamos 30 % para test.

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text

iris = load_iris()
X = iris.data[:, 2:]                         # largo y ancho del pétalo
X_train, X_test, y_train, y_test = train_test_split(
    X, iris.target, test_size=0.3, random_state=42, stratify=iris.target)

arbol = DecisionTreeClassifier(max_depth=2, random_state=42).fit(X_train, y_train)
print(export_text(arbol, feature_names=["largo", "ancho"], show_weights=True))
print("train:", round(arbol.score(X_train, y_train), 3))
print("test :", round(arbol.score(X_test, y_test), 3))
print("proba de [5, 1.5]:", arbol.predict_proba([[5, 1.5]]).round(3))
```

El árbol pregunta primero `largo ≤ 2.45` y separa las 35 *setosa* de entrenamiento. Después pregunta `ancho ≤ 1.55`. Acierta 0.971 en entrenamiento y 0.889 en test.

La flor `[5, 1.5]` (largo 5, ancho 1.5) cae en una hoja con 33 *versicolor* y 1 *virginica*, así que las «probabilidades» son `0, 0.971, 0.029`. Son proporciones de esa hoja, no una certeza.

### 5. Leer cada nodo

![Árbol de profundidad dos sobre Iris con muestras, conteos y Gini de cada nodo](img/arbol-iris.svg)

- `samples`: filas de entrenamiento que llegaron al nodo.
- `value`: cuántas hay de cada clase. En scikit-learn 1.8, `tree_.value` guarda proporciones, aunque `plot_tree` muestra conteos.
- `gini`: la mezcla del nodo.
- La rama izquierda es la respuesta **sí** a `≤`.

Para auditar una predicción, seguí el camino desde la raíz y anotá cada condición.

### 6. La forma de las fronteras

Cada pregunta usa una sola columna, así que cada corte es una línea paralela a un eje y las regiones son rectángulos.

![Regiones rectangulares que el árbol dibuja sobre las dos medidas del pétalo](img/regiones.svg)

Eso tiene un costo cuando la frontera real es diagonal:

```python
import numpy as np

rng = np.random.default_rng(0)
Z = rng.uniform(-1, 1, (1000, 2))
clase = (Z[:, 1] > Z[:, 0]).astype(int)                # frontera diagonal
girado = np.c_[Z[:, 0] + Z[:, 1], Z[:, 1] - Z[:, 0]]   # mismos puntos, girados 45°

for nombre, datos in [("diagonal", Z), ("girado", girado)]:
    a, b, c, d = train_test_split(datos, clase, random_state=42)
    t = DecisionTreeClassifier(random_state=42).fit(a, c)
    print(nombre, "profundidad:", t.get_depth(), "hojas:", t.get_n_leaves(),
          "test:", round(t.score(b, d), 3))
```

El problema diagonal necesita una escalera de 24 hojas (profundidad 6) y acierta 0.976. Girando los ejes, un único corte lo resuelve. Los puntos son los mismos (girados y reescalados): cambió cómo los mira el modelo.

### 7. Diagnóstico y cuándo usarlo

- **Train perfecto y test bastante menor:** el árbol memorizó; limitá su crecimiento.
- **El árbol cambia mucho al cambiar la muestra:** es su alta varianza; compará con un ensemble.
- **Una columna tipo identificador aparece arriba:** revisá fugas de información.
- **Muchísimas hojas para una tendencia simple:** probá un modelo lineal o una columna combinada.

Usalo cuando necesitás reglas legibles, hay umbrales e interacciones y no querés escalar. No es buena idea si la relación es suave o diagonal, o si necesitás estabilidad.

El ejemplo de Iris frenó en `max_depth=2` sin justificarlo. En la **clase 081** vas a elegir esos frenos con datos.

### Practicá antes de los ejercicios

1. ¿Cuánto vale el Gini de un nodo con 5 filas de una clase y 5 de otra?
2. Si pasás el largo del pétalo de centímetros a milímetros, ¿cambia la partición de las filas?
3. ¿Qué predice una hoja con 8 filas de clase 0 y 2 de clase 1, y con qué probabilidades?
4. ¿Por qué CART puede no encontrar el mejor árbol posible?

**Respuestas**

1. `1 − 0.25 − 0.25 = 0.5`.
2. No: el umbral se multiplica por 10 y las mismas filas quedan de cada lado.
3. Clase 0, con `[0.8, 0.2]`.
4. Porque decide un corte por vez y no revisa las decisiones anteriores.

### Ideas para llevarte

- CART elige el corte con menor impureza ponderada y repite en cada hijo.
- Una hoja responde con la mayoría y las proporciones de sus filas.
- No hace falta escalar, pero la orientación de las columnas sí importa.
- Un árbol es fácil de leer solo mientras sea chico.
- La búsqueda es voraz: bueno paso a paso, no necesariamente óptimo.

## 📖 Definiciones y características

**CART (Classification And Regression Trees)**
: Algoritmo que entrena árboles **binarios** (cada split tiene exactamente 2 hijos). Greedy: en cada nodo elige el par `(feature k, threshold t_k)` que minimiza el costo `J = (m_left/m) · G_left + (m_right/m) · G_right`. No vuelve atrás (no es óptimo global).

**Impureza Gini**
: `G_i = 1 - Σ p_{i,k}²` sobre las `k` clases del nodo `i`. Vale 0 si el nodo es puro (una sola clase) y máximo cuando las clases están balanceadas. Es el default en sklearn.

**Entropía (information gain)**
: `H_i = - Σ p_{i,k} · log₂(p_{i,k})`. Mide desorden en bits. Se activa con `criterion='entropy'`. En la práctica produce árboles **muy similares** a Gini; Gini es marginalmente más rápido.

**Nodo**
: Punto del árbol donde se evalúa una condición `feature ≤ threshold`. Si se cumple, va al hijo izquierdo; si no, al derecho.

**Hoja (leaf)**
: Nodo terminal, sin hijos. Predice la **clase mayoritaria** de las muestras de entrenamiento que cayeron en él. La probabilidad estimada es la proporción de cada clase en la hoja.

**Profundidad (`max_depth`)**
: Distancia desde la raíz hasta la hoja más lejana. Controla complejidad: sin tope, CART crece hasta que cada hoja es pura → overfitting casi garantizado. Se ataca en la **Clase 081**.

**`criterion`**
: Hiperparámetro de sklearn: `'gini'` (default), `'entropy'` o `'log_loss'` (las dos últimas son equivalentes). Define la función de impureza que minimiza CART al elegir splits.

**Decision boundary axis-aligned**
: Cada split parte el espacio con un hiperplano **ortogonal a un eje** (`x_k = t_k`). La frontera resultante es una unión de rectángulos. Por eso un árbol no puede aprender una diagonal de forma compacta — necesita escaleras.

## 📂 Dataset / recursos

- **Iris** (`sklearn.datasets.load_iris`): 150 muestras, 4 features, 3 clases. Géron lo usa porque permite dibujar el árbol completo en una página y la frontera en 2D (pétalo largo × ancho).
- Opcional: `moons` (`make_moons`) para ver la limitación axis-aligned.

## 🧪 Ejercicios

**1.** **Fit + score baseline.** Entrená `DecisionTreeClassifier(max_depth=2, random_state=42)` sobre Iris (todas las features). Reportá `accuracy` en train. Probabilidades de la primera flor con `.predict_proba`.

**2.** **Gini a mano.** Para el nodo raíz de Iris (50/50/50), calculá Gini. Verificá contra `tree_.impurity[0]` del estimador entrenado.

**3.** **Gini vs Entropy.** Entrená dos árboles `max_depth=3`, uno con cada criterio. Compará accuracy y el set de features usadas en los splits (`tree_.feature`). ¿Cambia algo material?

**4.** **`plot_tree`.** Renderizá el árbol del ejercicio 1 con `sklearn.tree.plot_tree(clf, feature_names=..., class_names=..., filled=True)`. Identificá: feature del root split, threshold, y la clase predicha por cada hoja.

**5.** **Boundary axis-aligned.** Entrená un árbol `max_depth=4` sobre `make_moons(n_samples=300, noise=0.2)`. Graficá la decision boundary con un meshgrid. Observá los rectángulos.

## 📝 Homework verificable

Notebook que: (a) carga Iris (solo pétalo largo y ancho), (b) entrena `DecisionTreeClassifier(max_depth=2)`, (c) reporta accuracy y `predict_proba` para una flor nueva `[5, 1.5]`, (d) exporta el árbol con `export_graphviz` a un archivo `iris_tree.dot` y lo convierte a PNG (o usa `plot_tree`), (e) responde por escrito: "¿por qué la hoja izquierda tiene Gini=0?".

**Criterio de aceptación:** accuracy ≥ 0.95 en train, el árbol exportado tiene exactamente 3 hojas (porque `max_depth=2` con el split que CART elige sobre pétalos), y la respuesta menciona que esa hoja contiene solo *setosa* (pétalos chicos → linealmente separable).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `accuracy = 1.0` en train y mucho menos en test | No pusiste `max_depth` ni regularización. CART por default crece hasta hojas puras → overfit. **Fix**: empezá con `max_depth=3-5` (ver Clase 081). |
| `graphviz: command not found` al correr `export_graphviz` + `dot -Tpng` | El paquete Python `graphviz` no trae el binario `dot`. **Fix**: instalar Graphviz del sistema (`choco install graphviz` / `apt install graphviz`) y agregarlo al PATH, o usar `plot_tree` que solo necesita matplotlib. |
| Cambio `criterion='gini'` ↔ `'entropy'` y el árbol cambia drásticamente | Casi nunca pasa en datasets reales — si pasa, probablemente cambiaste también `random_state` o hay empates en la impureza. **Fix**: fijá `random_state` y compará con el mismo seed. |
| Resultados distintos en cada `.fit()` con el mismo dataset | CART desempata splits con un componente aleatorio (`splitter='best'` igual mira features en orden con tiebreak). **Fix**: `random_state=42` siempre. |
| `plot_tree` sale ilegible (texto pisado, miniatura) | Árbol grande sin `figsize`. **Fix**: `plt.figure(figsize=(20, 10))` antes de `plot_tree`, o limitá `max_depth` para el plot. |

## ❓ Preguntas frecuentes

**❓ ¿Hay que escalar las features antes de un árbol?**

No. CART compara `feature ≤ threshold` por feature individualmente — escalar/centrar no cambia el orden, así que el árbol es **invariante a transformaciones monótonas de cada feature**. Esto lo diferencia de SVM, KNN y regresión regularizada.

**❓ ¿Gini o Entropy, cuál uso?**

**Gini** (default). Es marginalmente más rápido (no calcula `log`) y produce árboles casi idénticos. Géron lo dice explícito: la elección rara vez importa en la práctica.

**❓ ¿Por qué los árboles de sklearn son siempre binarios? ID3 hacía multi-way.**

Porque sklearn implementa **CART**, no ID3/C4.5. CART es binario por diseño: un split por nodo, dos hijos. Es más simple, se generaliza a regresión sin cambios, y los multi-way se simulan encadenando binarios.

**❓ ¿Los árboles manejan features categóricas?**

En scikit-learn 1.8, `DecisionTreeClassifier` **no** las maneja de forma nativa. Hay que codificar: ordinal si hay orden natural, one-hot si no. Cuidado con one-hot de alta cardinalidad: el árbol nunca puede agrupar dos categorías en el mismo split, lo que sesga la selección hacia features numéricas.

**❓ ¿Qué predice una hoja cuando empatan dos clases?**

Devuelve la **clase con índice menor** entre las empatadas (orden de `clf.classes_`). En `predict_proba` te muestra el empate real (`[0.5, 0.5, 0]`), así que si te importa, usá probabilidades en vez de la clase argmax.

## 🔗 Referencias

- Géron, **cap. 6** — *Decision Trees*, secciones *Training and Visualizing* y *Making Predictions*.
- [sklearn — Decision Trees user guide](https://scikit-learn.org/1.8/modules/tree.html)
- [`DecisionTreeClassifier` API](https://scikit-learn.org/1.8/modules/generated/sklearn.tree.DecisionTreeClassifier.html)
- [Graphviz](https://graphviz.org/) — para `export_graphviz` + `dot`.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-080-arboles-de-decision-entrenamiento-visualizacion-cart-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-080-arboles-de-decision-entrenamiento-visualizacion-cart-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 081 — Regularización de árboles](../081-regularizacion-de-arboles/README.md)
