# Clase 083 — Voting classifiers: hard y soft

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 7**. ⏱️ Duración estimada: **45 min**.
>
> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Combinar varios modelos heterogéneos en un **ensemble por votación** y entender cuándo conviene **hard voting** (voto por mayoría) versus **soft voting** (promedio de probabilidades), apoyándonos en el principio de *wisdom of the crowd*.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el estudiante podrá:

- Explicar por qué un ensemble de clasificadores diversos suele superar al mejor modelo individual.
- Implementar un `VotingClassifier` de scikit-learn con `voting="hard"` y `voting="soft"`.
- Decidir entre hard y soft voting según si los modelos base estiman probabilidades calibradas.
- Comparar la accuracy del ensemble contra la de cada modelo base en un dataset de clasificación.
- Identificar errores frecuentes al armar el ensemble (modelos correlacionados, probabilidades mal calibradas, pesos sin justificar).

## 🗺️ Temas

- *Wisdom of the crowd*: por qué combinar predicciones reduce error.
- Hard voting: predicción final = clase con más votos entre los modelos base.
- Soft voting: predicción final = clase con mayor **promedio de probabilidades** estimadas.
- Requisitos para soft voting: que cada modelo exponga `predict_proba` y esté bien calibrado.
- Diversidad entre modelos base (algoritmos distintos, no sólo hiperparámetros distintos).
- `VotingClassifier(estimators=[...], voting=..., weights=...)`.
- Limitaciones: si los modelos se equivocan en los mismos ejemplos, el ensemble no ayuda.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Ensemble | Varios modelos que responden juntos. |
| Modelo base | Cada integrante del ensemble. |
| Voto *hard* | Cada modelo elige una clase y gana la mayoría. |
| Voto *soft* | Se promedian las probabilidades y gana la mayor. |
| Diversidad | Que los modelos no se equivoquen en las mismas filas. |
| Calibración | Que un 80 % anunciado se cumpla cerca de 8 de cada 10 veces. |

**Recorrido de la lección:** el problema → hard contra soft → cuánto ayuda la mayoría → errores compartidos → código → diagnóstico → práctica.

### 1. El problema

Entrenaste una regresión logística, un bosque y una SVM. Cada uno acierta bastante y falla en lugares algo distintos. En vez de descartar dos, ¿se puede aprovechar a los tres?

### 2. La intuición

Una junta médica con especialidades distintas puede corregir el error de una persona. Pero si todos estudiaron del mismo libro equivocado, votar solo confirma el error.

### 3. Hard y soft, a mano

Tres modelos estiman la probabilidad de la clase 1 para una fila:

| Modelo | `P(clase 1)` | Voto |
|---|---|---|
| A | 0.45 | 0 |
| B | 0.45 | 0 |
| C | 0.90 | 1 |

- **Hard:** dos votos contra uno, gana la clase **0**.
- **Soft:** `(0.45 + 0.45 + 0.90) / 3 = 0.60`, gana la clase **1**.

Soft escucha cuán seguro está cada modelo. Eso ayuda si las probabilidades son confiables (clase 076) y perjudica si un modelo exagera.

![El mismo caso resuelto por voto hard y por voto soft con resultados opuestos](img/hard-soft.svg)

### 4. Cuánto ayuda una mayoría

Supongamos que cada votante acierta con probabilidad 0.6 y que sus errores son **independientes**. Con tres, la mayoría acierta si aciertan los tres (`0.6³ = 0.216`) o exactamente dos (`3·0.6²·0.4 = 0.432`): total **0.648**.

| Votantes | Acierto de la mayoría |
|---|---|
| 1 | 0.600 |
| 3 | 0.648 |
| 11 | 0.753 |
| 101 | 0.979 |

La independencia es la condición fuerte. Simulemos 11 votantes que, con cierta frecuencia, copian una señal común:

```python
import numpy as np

rng = np.random.default_rng(0)
for copia in [0.0, 0.5, 1.0]:
    comun = rng.random((100_000, 1))
    propio = rng.random((100_000, 11))
    usa_comun = rng.random((100_000, 11)) < copia
    acierta = np.where(usa_comun, comun, propio) < 0.6      # cada uno: 60 %
    print(copia, round(np.mean(acierta.sum(axis=1) > 5), 3))
```

Sin copiar, la mayoría llega a 0.753; si cada uno copia la mitad de las veces, baja a 0.624; copiando siempre queda en 0.600, como un solo votante.

![Acierto de la mayoría según la cantidad de votantes y cuánto se copian](img/mayoria.svg)

### 5. En scikit-learn

```python
from sklearn.datasets import make_moons
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.svm import SVC

X, y = make_moons(n_samples=500, noise=0.30, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

base = [("log", LogisticRegression()),
        ("rf", RandomForestClassifier(random_state=42)),
        ("svc", SVC(probability=True, random_state=42))]   # necesario para soft

modelos = dict(base)
modelos["hard"] = VotingClassifier(base, voting="hard")
modelos["soft"] = VotingClassifier(base, voting="soft")

for nombre, m in modelos.items():
    cv = cross_val_score(m, X_train, y_train, cv=5).mean()
    test = m.fit(X_train, y_train).score(X_test, y_test)
    print(f"{nombre:5} cv={cv:.3f} test={test:.3f}")
```

| Modelo | CV | Test |
|---|---|---|
| Logística | 0.843 | 0.850 |
| Random Forest | 0.910 | 0.880 |
| SVC | 0.920 | 0.870 |
| Voto hard | 0.915 | 0.870 |
| Voto soft | 0.915 | 0.890 |

Soft gana en test por una fila sobre el bosque, pero en validación cruzada queda apenas debajo de la SVC. La conclusión honesta es que acá el ensemble **no demuestra** una mejora. Combinar no garantiza ganar.

**Para mirar la diversidad,** no alcanza con comparar los aciertos globales. Dos modelos con 88 % de acierto pueden fallar exactamente en las mismas filas, o en filas casi distintas. Armá una tabla con una columna por modelo que marque dónde se equivocó cada uno, y contá cuántas filas fallan todos a la vez: en esas, ningún voto puede rescatar la respuesta.

### 6. Diagnóstico y cuándo usarlo

- **El ensemble iguala al mejor base:** compará en qué filas falla cada uno. Si coinciden, falta diversidad.
- **Queda peor:** quizás hay un integrante flojo o con probabilidades exageradas; sacalo, calibralo o usá hard.
- **Los pesos mejoran solo en test:** los ajustaste al test; elegí `weights` con validación cruzada.
- **Es demasiado lento:** cada predicción consulta a todos los modelos.

Usalo cuando tenés modelos de calidad parecida y construidos de maneras distintas. No conviene si uno domina claramente, o si necesitás una explicación simple.

Acá la diversidad vino de usar algoritmos distintos. En la **clase 084** se consigue con un solo algoritmo entrenado sobre muestras distintas.

### Practicá antes de los ejercicios

1. Probabilidades 0.9, 0.4 y 0.4 para la clase 1: ¿qué dan hard y soft?
2. ¿Qué aporta tener tres copias idénticas de un modelo?
3. ¿Qué método necesita cada modelo base para el voto soft?
4. Con pesos `[2, 1, 1]` y las probabilidades de la pregunta 1, ¿cuánto da el promedio?

**Respuestas**

1. Hard: clase 0. Soft: promedio 0.567, clase 1.
2. Nada: votan siempre igual.
3. `predict_proba`.
4. `(2·0.9 + 0.4 + 0.4) / 4 = 0.65`.

### Ideas para llevarte

- Hard cuenta votos; soft promedia confianzas.
- La mayoría mejora cuando los errores no coinciden.
- Soft depende de probabilidades confiables.
- Comparalo siempre contra el mejor modelo individual.
- Una diferencia de una fila no es una victoria.

## 📖 Definiciones y características

- **Hard voting**: cada clasificador del ensemble emite una predicción discreta y se elige la clase con más votos (moda). No requiere `predict_proba`.
- **Soft voting**: se promedian las probabilidades estimadas por cada modelo (opcionalmente ponderadas) y se elige la clase con mayor probabilidad promedio. Suele rendir mejor que hard voting cuando las probabilidades son confiables.
- **`VotingClassifier`** (sklearn.ensemble): meta-estimador que envuelve una lista de `(nombre, estimador)` y expone `fit`, `predict`, `predict_proba` (sólo si `voting="soft"`).
- **Weak learner / strong learner**: un *weak learner* apenas supera el azar; al combinar muchos *weak learners* diversos se obtiene un *strong learner*. Ley de los grandes números aplicada a clasificadores **independientes**.
- **Wisdom of the crowd**: si los errores de los modelos son independientes, la probabilidad de que la mayoría se equivoque cae exponencialmente con el número de modelos.
- **Diversidad**: condición clave para que el ensemble funcione. Se logra usando algoritmos distintos (logística, SVM, árbol, kNN, etc.), no copias del mismo modelo con seeds distintos.
- **Calibración**: un modelo está calibrado si `predict_proba` ≈ frecuencia empírica. SVM con `probability=True` y árboles puros suelen estar **mal calibrados**, lo que degrada el soft voting.

## 📂 Dataset / recursos

- Dataset sugerido: `make_moons(n_samples=500, noise=0.30, random_state=42)` (mismo que usa Géron en el cap. 7).
- Alternativa: `load_breast_cancer()` de `sklearn.datasets` para un caso real.
- Imports clave: `LogisticRegression`, `RandomForestClassifier`, `SVC`, `VotingClassifier`, `train_test_split`, `accuracy_score`.

## 🧪 Ejercicios

1. Cargar `make_moons` y partir en train/test (80/20, `random_state=42`). Entrenar por separado `LogisticRegression`, `RandomForestClassifier` y `SVC(probability=True)`. Reportar accuracy de cada uno.
2. Armar un `VotingClassifier` con esos tres modelos y `voting="hard"`. Comparar accuracy contra cada modelo base.
3. Repetir con `voting="soft"` (recordá `SVC(probability=True)`). ¿Mejora? ¿Por qué?
4. Probar `weights=[1, 2, 1]` favoreciendo al Random Forest. ¿Cómo cambia la performance? Justificar.
5. Reemplazar uno de los modelos por una copia casi idéntica de otro (ej.: dos regresiones logísticas con `C` muy parecido). Observar y explicar por qué el ensemble deja de ganar.

## 📝 Homework verificable

Entregar un script `voting.py` que:

1. Cargue `make_moons(n_samples=500, noise=0.30, random_state=42)`.
2. Entrene tres modelos base distintos y un `VotingClassifier` en modo `hard` y otro en modo `soft`.
3. Imprima la accuracy en test de los cinco (3 base + 2 ensembles).

**Criterio de aceptación**: el `VotingClassifier` en modo `soft` debe alcanzar accuracy **≥ que el mejor modelo base individual** sobre el test split. Si no lo logra, justificar en un comentario qué modelo está rompiendo la diversidad o la calibración.

## ⚠️ Errores comunes

- **Usar `voting="soft"` con modelos no calibrados** (ej.: `SVC` sin `probability=True`, o árboles muy profundos). Las probabilidades estimadas son ruido y el promedio empeora la predicción.
- **Olvidar `probability=True` en `SVC`**: sin eso, `SVC` no expone `predict_proba` y `voting="soft"` falla con `AttributeError`.
- **Modelos base correlacionados** (tres árboles, o tres regresiones logísticas con hiperparámetros parecidos): no hay diversidad, el ensemble no aporta nada.
- **Pesos arbitrarios en `weights=`** sin validación cruzada que los respalde. Mejor empezar con pesos iguales y ajustar con evidencia.
- **No fijar `random_state`** en los modelos estocásticos: los resultados no son reproducibles y dificultan la comparación.

## ❓ Preguntas frecuentes

- **¿Soft voting es siempre mejor que hard?** No. Es mejor *si* los modelos base están bien calibrados. Con modelos mal calibrados, hard voting puede ganarle.
- **¿Cuántos modelos conviene meter?** Géron muestra que con 3-5 modelos diversos ya hay ganancia notoria. Más allá, los rendimientos decrecen.
- **¿Puedo mezclar modelos lineales y no lineales?** Sí, y es lo recomendado: la diversidad de sesgos inductivos es justo lo que hace funcionar al ensemble.
- **¿Diferencia con bagging?** Bagging usa el **mismo algoritmo** entrenado en distintos bootstraps. Voting usa **algoritmos distintos** sobre el mismo dataset. Se cubre en la clase 084.
- **¿Y si un modelo base es mucho peor que los demás?** Suele convenir sacarlo o bajarle el peso; arrastra al ensemble, sobre todo en hard voting.

## 🔗 Referencias

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3ª ed.), cap. 7 — sección "Voting Classifiers".
- scikit-learn — [`VotingClassifier`](https://scikit-learn.org/1.8/modules/generated/sklearn.ensemble.VotingClassifier.html).
- scikit-learn — [Ensemble methods: voting classifier](https://scikit-learn.org/1.8/modules/ensemble.html#voting-classifier).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-083-voting-classifiers-hard-soft-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-083-voting-classifiers-hard-soft-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 084 — Bagging y pasting](../084-bagging-y-pasting/README.md)
