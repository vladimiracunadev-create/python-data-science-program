# Clase 084 — Bagging y pasting

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 7**. ⏱️ Duración estimada: **55 min**.

> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno entrene ensembles entrenando el **mismo algoritmo** sobre **distintos subsets** del training set —bagging (con reemplazo) y pasting (sin reemplazo)— y evalúe sin held-out usando **out-of-bag (OOB)**. Cierre con sampling de features (random patches y random subspaces) como puente conceptual a Random Forests.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Distinguir bagging vs pasting** y justificar cuándo elegir uno u otro.
2. **Entrenar un `BaggingClassifier`** de scikit-learn con un base estimator y `n_estimators` razonable.
3. **Usar `oob_score=True`** para estimar el error de generalización sin tocar el test set.
4. **Aplicar sampling de features** (`max_features < 1.0`, `bootstrap_features=True`) para random patches / random subspaces.
5. **Comparar bias/variance** del ensemble vs un único árbol, en accuracy y en frontera de decisión.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Bagging (bootstrap aggregating) | Reduce varianza promediando predictores entrenados sobre muestras con reemplazo. |
| 2 | Pasting | Igual idea pero sin reemplazo — útil cuando el dataset es grande. |
| 3 | `BaggingClassifier` API | `estimator`, `n_estimators`, `max_samples`, `bootstrap`. |
| 4 | OOB evaluation | Cada predictor ve ~63% de las instancias; el 37% restante valida gratis. |
| 5 | Random patches | Sampling de instancias **y** features. |
| 6 | Random subspaces | Sampling solo de features (`bootstrap=False`, `max_features<1`). |
| 7 | Paralelización con `n_jobs=-1` | Los predictores son independientes — escala lineal. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Varianza | Cuánto cambia un modelo cuando cambian los datos de entrenamiento. |
| Bootstrap | Muestra con reemplazo: una fila puede salir varias veces. |
| Bagging | Entrenar un modelo por muestra bootstrap y combinar las respuestas. |
| Pasting | Lo mismo, con muestras sin reemplazo. |
| OOB (*out-of-bag*) | Filas que un modelo no recibió al entrenar. |
| Correlación `ρ` | Cuánto se parecen entre sí las respuestas de dos modelos. |

**Recorrido de la lección:** el problema → muestrear con reemplazo → combinar y evaluar → por qué baja la varianza → código → diagnóstico → práctica.

### 1. El problema

Un árbol de decisión sin límites puede memorizar el training set. En el ejemplo de esta clase acierta el **100 %** en entrenamiento y el **82 %** en test. Además es inestable: si cambian algunas filas, el árbol puede cambiar mucho. A esa sensibilidad se le llama **varianza**.

### 2. La intuición

Si le pedís a una sola persona que estime cuántos porotos hay en un frasco, puede errar por mucho. Si promediás las estimaciones de muchas, los errores hacia arriba y hacia abajo se compensan en parte. La condición es que **no se equivoquen todas igual**.

Con modelos pasa lo mismo, pero hay un solo dataset. ¿Cómo se consiguen "opiniones distintas"? Entrenando cada modelo con una muestra distinta de las mismas filas.

### 3. Bootstrap: muestrear con reemplazo

Se saca una fila al azar, se anota y **se devuelve** antes de sacar la siguiente. Así, algunas filas salen varias veces y otras ninguna.

![Tres muestras bootstrap de diez filas con sus filas out-of-bag](img/bootstrap-oob.svg)

¿Por qué se habla de un 37 % de filas fuera? Con `m` filas, la probabilidad de que una fila no salga en un sorteo es `1 − 1/m`. Tras `m` sorteos es `(1 − 1/m)^m`: con `m = 10` da 0.35, y al crecer `m` se acerca a 0.368.

Ojo: ese 37 % vale cuando la muestra tiene **el mismo tamaño** que el training set. Con `max_samples=100` sobre 400 filas, cada árbol deja fuera cerca del **78 %**.

### 4. El procedimiento completo

1. Sacar `B` muestras del training set.
2. Entrenar un árbol con cada muestra, de forma independiente (por eso se puede paralelizar).
3. Para predecir, preguntar a todos y combinar: promedio en regresión; voto en clasificación. Si el modelo base entrega probabilidades, como los árboles, `BaggingClassifier` **promedia las probabilidades** (voto *soft*).
4. Para evaluar sin tocar el test, predecir cada fila usando **solo los árboles que no la vieron**. Eso es el score OOB.

**A mano, con tres árboles.** Para una fila nueva, la probabilidad de la clase 1 según cada uno es `1`, `0` y `1`. El promedio es `2/3 = 0.67`, así que se predice la clase 1.

Ahora el OOB, con cuatro filas de un dataset mayor:

| Fila | Árboles que **no** la vieron | Sus respuestas | Real | ¿Acierta? |
|---|---|---|---|---|
| 1 | A y C | 1 y 1 | 1 | sí |
| 2 | B | 0 | 0 | sí |
| 3 | A, B y C | 1, 0 y 0 | 1 | no |
| 4 | ninguno | sin voto | 0 | no se puede evaluar |

El score OOB de este ejemplo es `2/3`: se promedian las respuestas **por fila** y después se calcula el acierto. No es el promedio de un score por árbol. Con pocos árboles, algunas filas quedan sin voto y la estimación no es confiable.

### 5. Por qué baja la varianza

Si cada predictor tiene varianza `σ²` y la correlación entre dos de ellos es `ρ`, la varianza del promedio de `B` predictores es:

`ρσ² + (1 − ρ)σ² / B`

- El segundo término se achica al agregar árboles.
- El primero **no**: es el piso que impone que los árboles se parezcan.

Por eso pasar de 10 a 100 árboles ayuda mucho y de 500 a 1000 casi nada. También por eso la clase siguiente busca árboles **menos parecidos** entre sí.

![Varianza del promedio según la cantidad de modelos para tres correlaciones](img/varianza.svg)

Con `σ² = 1` y `ρ = 0.3`: 10 modelos dan `0.3 + 0.7/10 = 0.370`, y 100 dan `0.307`. El piso es `0.3`.

### 6. Verlo funcionando

```python
from sklearn.datasets import make_moons
from sklearn.ensemble import BaggingClassifier
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = make_moons(n_samples=500, noise=0.30, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

arbol = DecisionTreeClassifier(random_state=42).fit(X_train, y_train)
bag = BaggingClassifier(
    DecisionTreeClassifier(),
    n_estimators=500,    # cuántos árboles
    max_samples=100,     # filas que ve cada árbol
    oob_score=True,      # evaluar con las filas que no vio
    random_state=42,
).fit(X_train, y_train)

print("árbol  test:", arbol.score(X_test, y_test))   # 0.82
print("bag    test:", bag.score(X_test, y_test))     # 0.90
print("bag    OOB :", round(bag.oob_score_, 3))      # 0.915
```

Los valores son de scikit-learn 1.8; con otra versión pueden variar un poco.

![Frontera de decisión de un árbol único comparada con bagging](img/fronteras.svg)

A la izquierda, el árbol dibuja islas para acomodar puntos sueltos. A la derecha, esas decisiones caprichosas se diluyen al combinar muchos árboles y la frontera queda más regular.

¿Cuántos árboles hacen falta? Probá y mirá dónde se aplana:

```python
for n in [1, 10, 100, 500]:
    m = BaggingClassifier(DecisionTreeClassifier(), n_estimators=n,
                          max_samples=100, random_state=42).fit(X_train, y_train)
    print(n, "árboles, test:", m.score(X_test, y_test))
```

El resultado es 0.84, 0.89, 0.91 y 0.90. La ganancia grande está al principio; el último cambio es una sola fila de test.

**Diagnóstico rápido**

| Lo que ves | Causa probable | Qué hacer |
|---|---|---|
| Ensemble igual al árbol único | Muestras o modelos casi idénticos | Revisar `max_samples` y la aleatoriedad. |
| Train y test bajos | Modelo base demasiado simple | Permitir más profundidad. |
| OOB muy superior al test | Filas relacionadas (grupos, fechas) | Validar respetando esa estructura. |
| Aviso de filas sin score OOB | Muy pocos modelos | Subir `n_estimators`. |

### 7. Cuándo usarlo y qué sigue

- Rinde con modelos de **alta varianza**, como los árboles profundos. Con un modelo demasiado simple (alto *bias*) promediar casi no ayuda.
- Se pierde interpretabilidad: ya no hay un único árbol que mostrar.
- "Bagging suele superar a pasting" es una tendencia, no una regla: en este mismo ejemplo, pasting obtiene 0.91 en test frente a 0.90 de bagging. Con 100 filas de test, esa diferencia es una sola fila.
- En la **clase 085**, Random Forest agrega sorteo de features en cada división para bajar la correlación `ρ`.

> **Comprobá que entendiste:** ¿por qué entrenar 500 árboles sobre exactamente los mismos datos, con la misma semilla, no serviría de nada?

### Practicá antes de los ejercicios

1. Con `m = 4` filas y 4 sorteos con reemplazo, ¿qué probabilidad tiene una fila de quedar fuera?
2. Tres modelos dan probabilidades 0.2, 0.6 y 0.9 para la clase 1. ¿Qué predice el promedio?
3. ¿Se puede pedir `oob_score=True` en pasting con `BaggingClassifier`?
4. Si `ρ = 0.5` y `σ² = 1`, ¿a qué valor se acerca la varianza al agregar modelos?

**Respuestas**

1. `(3/4)⁴ = 0.316`.
2. `1.7 / 3 = 0.57`: clase 1.
3. No: la librería exige `bootstrap=True`. Es una restricción de la API; con `max_samples` menor que el total también quedan filas fuera.
4. Al piso, `0.5`.

### Ideas para llevarte

- Bagging entrena modelos independientes sobre muestras distintas y los combina.
- Sirve sobre todo para modelos inestables, como árboles profundos.
- La correlación entre modelos limita cuánto baja la varianza.
- OOB evalúa cada fila con los modelos que no la vieron.
- Más árboles cuestan más y, pasado un punto, aportan poco.

## 📖 Definiciones y características

**Bagging (bootstrap aggregating)**
: Entrenar el mismo algoritmo sobre múltiples muestras **con reemplazo** del training set y agregar predicciones por voto o promedio de probabilidades (clasificación) o promedio (regresión). Reduce varianza sin aumentar bias.

**Pasting**
: Igual que bagging pero el sampling es **sin reemplazo**. Cada instancia aparece a lo sumo una vez por predictor. Bagging introduce más diversidad y a menudo rinde mejor, pero no siempre.

**Bootstrap**
: Sampling con reemplazo del mismo tamaño que el original. En promedio cubre ~63.2% de las instancias únicas; el resto son repetidas.

**Out-of-bag (OOB) score**
: Para cada predictor, las instancias **no muestreadas** (~37%) actúan como validation set. Agregando, para cada instancia, las predicciones de los predictores que no la vieron y puntuando el resultado, se obtiene una estimación del error de generalización **sin separar test set**. Activado con `oob_score=True`.

**`BaggingClassifier`**
: Meta-estimador de sklearn. Params clave: `estimator` (base learner), `n_estimators` (cuántos), `max_samples` (tamaño de cada muestra, default 1.0 = igual al training set), `bootstrap=True` (bagging) / `False` (pasting), `oob_score`, `n_jobs`.

**Random patches**
: Sampling simultáneo de **instancias y features**. `bootstrap=True, bootstrap_features=True, max_features<1.0`. Útil cuando hay muchas features (imágenes, alta dimensionalidad).

**Random subspaces**
: Sampling **solo de features**, manteniendo todas las instancias. `bootstrap=False, max_samples=1.0, bootstrap_features=True, max_features<1.0`.

**`n_estimators`**
: Número de predictores del ensemble. Más estimators = menos varianza, más cómputo. Típico: 100–500. La curva de mejora se aplana rápido.

## 📂 Dataset / recursos

`make_moons(n_samples=500, noise=0.30)` de sklearn — frontera no lineal, ideal para visualizar el efecto smoothing del ensemble vs un árbol único.

## 🧪 Ejercicios

**1.** **Bagging vs árbol único.** Entrená un `DecisionTreeClassifier` y un `BaggingClassifier(DecisionTreeClassifier(), n_estimators=500, max_samples=100, bootstrap=True)` sobre `make_moons`. Compará accuracy en test.

**2.** **Bagging vs pasting.** Repetí (1) con `bootstrap=False`. Reportá diferencia de accuracy y discutí.

**3.** **OOB.** Entrená con `oob_score=True, bootstrap=True`. Imprimí `bag.oob_score_` y compará con accuracy en test — deberían ser parecidos.

**4.** **Curva de `n_estimators`.** Variá `n_estimators` ∈ {1, 10, 50, 100, 500, 1000}. Plotteá accuracy test vs n_estimators.

**5.** **Random subspaces.** Sobre `load_digits()` (64 features), entrená con `bootstrap=False, max_samples=1.0, bootstrap_features=True, max_features=0.5`. Compará con bagging clásico.

## 📝 Homework verificable

Notebook que: (a) cargue `make_moons(500, noise=0.30)`, split 80/20; (b) entrene árbol único y `BaggingClassifier(n_estimators=500, max_samples=100, oob_score=True, n_jobs=-1)`; (c) reporte accuracy test de ambos y `oob_score_` del bag; (d) grafique las dos fronteras de decisión lado a lado; (e) repita con `bootstrap=False` (pasting) y compare en 1 párrafo.

**Criterio de aceptación:** Bagging supera al árbol único en test. `oob_score_` ≈ accuracy test (diferencia < 0.05). La frontera del bag es visiblemente más suave.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `ValueError: Out of bag estimation only available if bootstrap=True` | Pediste `oob_score=True` con `bootstrap=False` (pasting). **Fix**: OOB solo existe con reemplazo. Para pasting, separá validation. |
| `n_estimators=10` y el ensemble no mejora al árbol | Pocos predictores — la varianza no se promedia lo suficiente. **Fix**: subí a 100–500. |
| `BaggingClassifier` lento con árboles profundos | Cada predictor crece sin podar. **Fix**: `n_jobs=-1` para paralelizar, o limitá `max_depth` del base estimator. |
| Confundir `max_samples` con `max_features` | `max_samples` sortea **filas**, `max_features` sortea **columnas**. **Fix**: leé los docstrings y nombrá variables claro. |
| OOB score muy distinto al test score | Dataset chico (OOB tiene alta varianza) o `n_estimators` bajo. **Fix**: más estimators, o validá con CV. |

## ❓ Preguntas frecuentes

**❓ ¿Bagging o pasting?**

**Bagging** suele ser el punto de partida (compará ambos). El reemplazo introduce más diversidad entre predictores, que es exactamente lo que reduce la varianza del ensemble. Pasting puede ganar marginalmente si el dataset es enorme y querés evitar repetir instancias, pero la diferencia es chica. Como bonus, bagging te da OOB gratis.

**❓ ¿Cuántos `n_estimators` uso?**

Empezá con 100. Subí a 500 si tenés cómputo. Más allá de eso, retornos decrecientes — la mejora marginal por estimator se aplana.

**❓ ¿OOB reemplaza al test set?**

Reemplaza al **validation set** durante tuning. Igual conviene reservar un test set final para reportar el número honesto al stakeholder.

**❓ ¿Bagging sirve con cualquier base estimator?**

Sí, pero brilla con learners de **alta varianza** (árboles profundos sin podar). Con learners de bajo varianza (regresión logística, naive Bayes) el bagging casi no mueve la aguja.

**❓ ¿Esto es lo mismo que Random Forest?**

Casi. Random Forest = bagging de árboles + sampling de features **en cada split** (no por árbol). Lo vemos en la clase siguiente.

## 🔗 Referencias

- Géron, *Hands-On ML*, **cap. 7** § "Bagging and Pasting", "Out-of-Bag Evaluation", "Random Patches and Random Subspaces".
- [sklearn `BaggingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.BaggingClassifier.html)
- [sklearn user guide — Bagging](https://scikit-learn.org/1.8/modules/ensemble.html#bagging)
- Breiman, L. (1996). *Bagging predictors*. Machine Learning, 24(2).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-084-bagging-y-pasting-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-084-bagging-y-pasting-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 085 — Random Forests y Extra Trees](../085-random-forests-y-extra-trees/README.md)
