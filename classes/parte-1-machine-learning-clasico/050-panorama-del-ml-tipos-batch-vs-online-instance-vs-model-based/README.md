# Clase 050 — Panorama del ML: tipos, batch vs online, instance vs model-based

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 1**. ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Básico-Intermedio

---

## 🎯 Objetivo

Que el alumno arme un mapa mental claro del campo de ML antes de entrar en algoritmos concretos: qué *tipos* de aprendizaje existen, en qué se diferencia entrenar de una sola vez (*batch*) vs en streaming (*online*), y por qué algunos modelos "memorizan ejemplos" (*instance-based*) y otros "abstraen una regla" (*model-based*). Sirve de andamio para ubicar cada algoritmo de las próximas clases dentro de esta taxonomía.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Clasificar un problema dado** como supervisado, no supervisado, semi-supervisado o reforzado, justificando con la pinta de los datos (¿hay etiquetas?, ¿hay recompensa?).
2. **Decidir batch vs online** según el volumen de datos, la velocidad a la que cambia la distribución y el costo de reentrenar.
3. **Distinguir instance-based de model-based** y reconocer cuál usa scikit-learn por debajo en un algoritmo dado (KNN vs regresión lineal, por ejemplo).
4. **Detectar señales de mala generalización** (overfitting / data drift) en términos del marco del cap. 1 — anticipo de la clase 051.
5. **Ubicar cualquier algoritmo del curso** dentro de la grilla `(supervisión × batch/online × instance/model)` sin googlear.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Qué es ML (Samuel 1959, Mitchell 1997) | Definición operativa: aprender = mejorar en T según métrica P al ver más E. |
| 2 | Aprendizaje supervisado | El 80% de lo que vas a tocar en la industria (clasificación + regresión). |
| 3 | Aprendizaje no supervisado | Clustering, reducción de dim, detección de anomalías — sin etiquetas. |
| 4 | Semi-supervisado y auto-supervisado | Etiquetar es caro; mezclás un poco de label con mucho dato crudo. |
| 5 | Aprendizaje por refuerzo | Otro paradigma (agente + recompensa); útil saber que existe y por qué *no* es lo mismo que supervisado. |
| 6 | Batch vs online learning | Reentrenar de cero vs aprender incrementalmente. Define la arquitectura del sistema. |
| 7 | Instance-based vs model-based | Dos formas de generalizar: por similitud con vistos, o construyendo un modelo paramétrico. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Instancia | Un ejemplo, es decir, una fila de la tabla. |
| Feature (`X`) | Dato de entrada que describe la instancia. |
| Etiqueta (`y`) | La respuesta que querés predecir. |
| Entrenar (`fit`) | Usar ejemplos para construir algo que después sirva para predecir. |
| Generalizar | Acertar en casos que no se usaron para entrenar. |
| Drift | Cambio, con el tiempo, en los datos o en la relación entre `X` e `y`. |

**Recorrido de la lección:** el problema → tres preguntas para clasificar un sistema → un ejemplo a mano → instance vs model en código → batch vs online en código → decisión → práctica.

### 1. El problema

"Hacer machine learning" abarca desde un filtro de spam hasta un programa que juega al ajedrez. Sin un mapa, cada algoritmo parece un mundo aparte. El mapa de esta clase son **tres preguntas independientes**:

1. **¿Qué supervisión tengo?** Etiquetas en todo (supervisado), en nada (no supervisado), en una parte (semi-supervisado) o solo recompensas por actuar (refuerzo).
2. **¿Cómo llegan los datos al entrenamiento?** Todos juntos (*batch*) o de a tandas que actualizan el mismo modelo (*online*).
3. **¿Cómo generaliza?** Comparando con ejemplos guardados (*instance-based*) o con una regla de parámetros ajustados (*model-based*).

Cada sistema tiene una respuesta para cada pregunta. "Supervisado" y "online" no compiten: se combinan.

### 2. La intuición

Pensá en dos tasadores de casas. El primero tiene una carpeta con ventas anteriores: cuando le preguntás por una casa, busca las más parecidas y promedia sus precios. El segundo estudió esas ventas, escribió una fórmula (tanto por metro cuadrado, más un valor base) y tiró la carpeta.

El primero es instance-based; el segundo, model-based. Ninguno es mejor en general: la carpeta se adapta a formas raras, la fórmula es compacta y se anima a opinar sobre casas distintas de las vistas (con razón o sin ella).

### 3. Un ejemplo a mano

Cuatro casas, con tamaño en cientos de m² y precio en una unidad cualquiera:

| Tamaño `x` | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Precio `y` | 3 | 5 | 7 | 9 |

**Con 2 vecinos (instance-based)**, para `x = 3.4`: las dos casas más cercanas son 3 y 4; el promedio es `(7 + 9) / 2 = 8`.

**Con una recta (model-based):** los datos cumplen `y = 2x + 1`, así que la predicción es `2·3.4 + 1 = 7.8`.

Ahora preguntá por `x = 10`, muy lejos de todo lo visto:

- Los vecinos siguen siendo 3 y 4: responde **8**.
- La recta responde **21**.

![Comparación entre la predicción de 2 vecinos, escalonada y plana fuera de los datos, y la de una recta que sigue creciendo](img/instancia-vs-modelo.svg)

La recta solo acierta lejos si la relación sigue siendo lineal allí. Eso no se puede saber mirando estas cuatro casas.

### 4. Instance-based vs model-based en código

```python
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression

X, y = load_iris(return_X_y=True)
# separar test ANTES de entrenar: queremos medir sobre flores no vistas
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, stratify=y, random_state=42)

knn = KNeighborsClassifier(n_neighbors=5).fit(X_tr, y_tr)    # instance-based
logreg = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)   # model-based

print("accuracy", round(knn.score(X_te, y_te), 3), round(logreg.score(X_te, y_te), 3))
print("lo que guarda KNN   :", knn._fit_X.shape)                    # las filas de train
print("lo que guarda LogReg:", logreg.coef_.size + logreg.intercept_.size, "números")
```

KNN acierta 0.978 y la regresión logística 0.933 en estas 45 flores de test: con tan pocos casos, la diferencia son 2 flores y no permite declarar un ganador. Lo que sí es estructural es **qué queda guardado**: KNN conserva las 105 filas de entrenamiento con sus 4 columnas; la regresión logística, 15 números (3 clases × 4 coeficientes, más 3 interceptos). Si el train creciera a un millón de filas, el primero crecería con él y el segundo seguiría teniendo 15.

(`_fit_X` es un atributo interno de scikit-learn: sirve para mirar, no para usar en producción.)

### 5. Batch vs online cuando el mundo cambia

Simulamos 20 días con 100 datos cada uno. Hasta el día 10 la relación es `y = 2x`; desde el día 11 pasa a ser `y = −x`. El modelo online recibe solo el lote del día; el batch se reentrena cada vez con **toda** la historia.

```python
import numpy as np
from sklearn.linear_model import SGDRegressor

rng = np.random.default_rng(42)

def lote(pendiente, n=100):
    x = rng.uniform(-1, 1, (n, 1))
    return x, pendiente * x[:, 0] + rng.normal(0, 0.1, n)

online = SGDRegressor(learning_rate="constant", eta0=0.05, random_state=42)
historia_x, historia_y = [], []
for dia in range(1, 21):
    pendiente = 2.0 if dia <= 10 else -1.0       # el día 11 cambia el mundo
    x, y = lote(pendiente)
    online.partial_fit(x, y)                     # aprende solo del lote nuevo
    historia_x.append(x)
    historia_y.append(y)
    if dia in (10, 11, 12, 15, 20):
        X_all, y_all = np.vstack(historia_x), np.concatenate(historia_y)
        todo = np.polyfit(X_all[:, 0], y_all, 1)[0]   # batch con toda la historia
        print(f"día {dia:2d}  real {pendiente:+.0f}  online {online.coef_[0]:+.2f}  batch {todo:+.2f}")
```

![Pendiente estimada día a día por un modelo online, que se adapta rápido al cambio, y por un batch con toda la historia, que tarda](img/online-vs-batch.svg)

| Día | Pendiente real | Online | Batch con toda la historia |
|---|---|---|---|
| 10 | +2 | +1.99 | +2.00 |
| 11 | −1 | −0.47 | +1.72 |
| 12 | −1 | −0.90 | +1.50 |
| 20 | −1 | −0.98 | +0.53 |

El modelo online casi se acomoda en dos días. El batch con toda la historia sigue promediando un mundo que ya no existe: el día 20 todavía estima una pendiente positiva.

Ojo con la conclusión: batch no está condenado. Si reentrenás solo con una **ventana reciente**, también se adapta. Y la rapidez del online tiene un costo: si el lote del día viene con errores de carga, el modelo los aprende con la misma facilidad. El *learning rate* (`eta0`) regula cuánto pesa lo nuevo frente a lo ya aprendido. Además, `partial_fit` no vuelve a mirar datos pasados: si querés poder auditar o volver atrás, tenés que guardar los lotes y versiones del modelo.

### 6. Diagnóstico y cuándo usar cada cosa

**Para clasificar un problema**, preguntá en este orden:

1. ¿Existe una columna con la respuesta correcta? Si está completa, supervisado; si está en pocas filas, semi-supervisado.
2. ¿No existe, pero un agente actúa y recibe premios o castigos? Refuerzo.
3. ¿No hay respuesta ni recompensa? No supervisado.

**Señales de que algo anda mal:**

- Bien en train y mal en datos nuevos: el modelo no generaliza.
- Bien al desplegar y peor cada semana: sospechá drift; medí el error por período, no solo el total.
- Predicciones lentas y modelo pesado: típico de instance-based con mucho dato.

**Cuándo elegir:**

- **Batch** como punto de partida: es simple y reproducible.
- **Online** si los datos no entran en memoria (*out-of-core*) o cambian más rápido que tu ciclo de reentrenamiento, y podés monitorear lo que entra.
- **Instance-based** con datos moderados, pocas dimensiones y una noción clara de "parecido" (escalando las features).
- **Model-based** cuando la latencia o el tamaño importan, o querés interpretar parámetros.

En la **clase 051** vemos por qué un modelo, de cualquiera de estos tipos, puede fallar al generalizar.

### Practicá antes de los ejercicios

1. Tenés 10.000 fotos y solo 50 con el nombre de la persona. ¿Qué tipo de supervisión es?
2. En el ejemplo a mano, ¿qué responde el modelo de 2 vecinos para `x = 0`?
3. Un modelo usa `partial_fit` sobre un archivo enorme que nunca cambia. ¿Es online? ¿Se está adaptando a drift?
4. ¿Por qué no alcanza con que KNN haya sacado más accuracy en Iris para preferirlo?

**Respuestas**

1. Semi-supervisado.
2. Los vecinos son `x = 1` y `x = 2`: `(3 + 5) / 2 = 4`.
3. Aprende de forma incremental (*out-of-core*), pero no hay drift al que adaptarse: son dos motivos distintos para usar la misma técnica.
4. La diferencia son 2 casos de 45 en una sola partición; además importan tamaño, latencia y estabilidad.

### Ideas para llevarte

- Supervisión, forma de entrenar y forma de generalizar son tres ejes independientes.
- Instance-based guarda ejemplos; model-based guarda parámetros o una estructura aprendida.
- Online se adapta rápido, también a los datos malos.
- Fuera del rango visto, cualquier predicción es una suposición.
- Lo que cuenta es el desempeño en datos nuevos.

## 📖 Definiciones y características

**Aprendizaje supervisado**
: El dataset trae cada instancia con su etiqueta (`y`). El algoritmo aprende un mapeo `f: X → y`. Sub-divisiones: *clasificación* (y categórica) y *regresión* (y continua). Ejemplos: spam filter, predicción de precio de casa.

**Aprendizaje no supervisado**
: Solo hay `X`, sin `y`. El algoritmo busca estructura: clusters (k-means), componentes (PCA), densidad (DBSCAN), anomalías (isolation forest). Métricas de éxito son menos directas que en supervisado.

**Aprendizaje semi-supervisado**
: Mezcla — pocas instancias etiquetadas + muchas sin etiqueta. Típico cuando etiquetar es caro (imagenes médicas, audio transcripto). Google Photos lo usa para clusterear caras y pedirte el nombre solo del cluster.

**Aprendizaje por refuerzo (RL)**
: Un *agente* observa el entorno, toma acciones, recibe *recompensa* (positiva o negativa), aprende una *política* que maximiza recompensa acumulada. Distinto de supervisado: no hay "respuesta correcta", solo señal de recompensa. Ej: AlphaGo, robots, trading bots.

**Batch learning (offline)**
: Se entrena con *todo* el dataset de una sola pasada. El modelo queda congelado en producción. Para incorporar datos nuevos hay que reentrenar desde cero. Simple, reproducible, pero pesado si el dataset crece o la distribución cambia.

**Online learning (incremental)**
: El modelo se actualiza con mini-batches o instancias una a la vez (`partial_fit` en sklearn). Ideal para *streaming* (precios, clicks) o datasets que no caben en RAM (*out-of-core*). El parámetro clave es el **learning rate**: alto = se adapta rápido pero olvida; bajo = estable pero lento.

**Instance-based learning**
: El sistema "memoriza" las instancias de entrenamiento y generaliza comparando una nueva instancia con las vistas, vía una **medida de similitud**. Ejemplo canónico: KNN. No hay parámetros aprendidos — el "modelo" es el propio dataset.

**Model-based learning**
: Se asume una forma funcional (lineal, árbol, red neuronal) con parámetros `θ`, y se ajustan los `θ` minimizando una función de costo sobre el train set. Una vez entrenado, podés tirar el dataset: el modelo es autocontenido. Ejemplos: regresión lineal/logística, random forest, redes neuronales.

**Generalización**
: Capacidad del modelo de funcionar bien en datos *nuevos* (no vistos en entrenamiento). Es el objetivo real de ML — no la performance en train. Se mide con un **test set** separado. Falla por dos motivos: *overfitting* (memorizó ruido) o *underfitting* (modelo demasiado simple). Tema central de la clase 051.

## 📂 Dataset / recursos

Para los ejercicios prácticos: **California Housing** (`sklearn.datasets.fetch_california_housing`) — regresión, supervisado, ~20k filas. Y **Iris** (`sklearn.datasets.load_iris`) — clasificación clásica, 150 filas, perfecto para comparar KNN (instance-based) vs LogisticRegression (model-based) en pocos segundos.

Lectura de fondo: Géron, cap. 1 entero (~25 páginas). Mirá especialmente las figuras 1-13 a 1-17, que son el resumen visual de toda la taxonomía.

## 🧪 Ejercicios

**1.** **Clasificá 6 problemas reales.** Para cada uno indicá supervisado/no-supervisado/semi/RL y por qué: (a) detectar fraude en transacciones con tarjeta; (b) segmentar clientes de un e-commerce; (c) traducir inglés→español; (d) jugar al ajedrez; (e) detectar caras duplicadas en una galería de 10k fotos donde solo 50 están taggeadas; (f) predecir el precio del dólar a 7 días.

**2.** **Batch o online.** Decidí qué corresponde y justificá en una línea: (a) modelo de scoring crediticio que se reentrena trimestralmente; (b) recomendador de noticias que reacciona a clicks en tiempo real; (c) clasificador de imágenes médicas en un hospital; (d) detector de spam en Gmail.

**3.** **KNN vs LogReg en Iris.** Entrená un `KNeighborsClassifier(n_neighbors=5)` y un `LogisticRegression(max_iter=1000)` sobre iris. Compará: accuracy en test, tamaño del modelo serializado (`pickle.dumps`), tiempo de inferencia sobre 1000 predicciones. ¿Cuál es instance-based? Verificalo mirando el tamaño.

**4.** **Out-of-core con `SGDRegressor`.** Cargá California Housing y entrená un `SGDRegressor` en mini-batches de 500 filas usando `partial_fit` en un loop. Plotteá el MSE en train a medida que pasan los batches. Es el patrón canónico de online learning.

**5.** **Mapa mental.** En papel (o draw.io), dibujá una grilla 2×2×2 con los ejes `supervisión / batch-online / instance-model`. Ubicá: KNN, regresión lineal, k-means, random forest, SGDClassifier, AlphaGo, autoencoder. Algunos van a quedar en celdas raras — anotá por qué.

## 📝 Homework verificable

Notebook que: (a) carga Iris y California Housing; (b) entrena 4 modelos — `KNeighborsClassifier`, `LogisticRegression`, `KNeighborsRegressor`, `SGDRegressor` con `partial_fit` en 10 batches; (c) reporta para cada uno: tipo de aprendizaje (sup/no-sup), batch o online, instance o model-based, métrica en test (accuracy o RMSE) y tamaño en bytes del modelo serializado; (d) produce una tabla resumen en markdown al final del notebook.

**Criterio de aceptación:** La tabla final clasifica correctamente los 4 modelos en los 3 ejes y muestra que el KNN ocupa significativamente más bytes que LogReg para el mismo problema (evidencia empírica de que es instance-based).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| "Mi modelo da 99% en train y 60% en test" | Overfitting clásico. El modelo memorizó el train set en lugar de generalizar. **Fix**: cross-validation, regularización, más datos, modelo más simple. Tema completo en clase 051. |
| `partial_fit` da resultados muy distintos a `fit` con los mismos datos | Online learning depende del **orden** de los batches y del **learning rate**. **Fix**: barajá los datos (`shuffle=True`) antes de los batches, y ajustá `eta0` / `learning_rate='adaptive'`. |
| `KNeighborsClassifier` tarda una eternidad en `.predict` con 1M filas | Es instance-based — comparar contra *todo* el train set escala con N. **Fix**: usá `algorithm='ball_tree'` o `'kd_tree'`, o pasate a un model-based si la latencia importa. |
| "El test accuracy fluctúa cada vez que corro el script" | No fijaste `random_state` en el `train_test_split`. **Fix**: `train_test_split(X, y, random_state=42)`. Sin seed no hay experimento reproducible. |
| Confundir "no supervisado" con "sin entrenamiento" | k-means igual *entrena* (ajusta centroides). No-supervisado significa "sin etiquetas", no "sin fit". **Fix**: chequeá que el algoritmo tenga `.fit(X)` (sin `y`) — ese es el verdadero indicador. |

## ❓ Preguntas frecuentes

**❓ ¿Semi-supervisado es lo mismo que self-supervised?**

No. **Semi-supervisado** = pocas etiquetas + muchos datos sin etiquetar, en un problema supervisado clásico. **Self-supervised** (auto-supervisado) = el modelo se inventa la etiqueta a partir del propio dato (ej: BERT enmascara palabras y predice la enmascarada). Self-supervised es el motor de los LLMs modernos.

**❓ ¿Cuándo elijo online learning en serio, no como juguete?**

Tres casos: (1) **streaming real** donde los datos llegan continuamente y la distribución cambia (clicks, precios, sensores IoT); (2) **out-of-core** — el dataset no entra en RAM y entrenar offline en disco es prohibitivo; (3) **adaptación rápida** a concept drift sin reentrenar de cero. Para el 90% de problemas tabulares estáticos, batch es más simple y suficiente.

**❓ ¿KNN realmente no entrena nada?**

Técnicamente `fit` solo *guarda* el train set (con un índice como KD-tree opcional). Todo el trabajo se hace en `predict`. Por eso se le dice "lazy learner". Contraste total con regresión lineal, donde `fit` calcula los coeficientes y `predict` es una multiplicación.

**❓ ¿Random forest es instance o model-based?**

Model-based. Aunque "guarda árboles" — esos árboles son la *forma funcional aprendida*, no las instancias originales. Una vez fiteado, podés tirar el train set y el modelo sigue funcionando solo con los árboles. KNN no — sin el train set, KNN no existe.

**❓ ¿Por qué arrancamos con este panorama antes de meternos en código?**

Porque sin el mapa, cada algoritmo nuevo se siente desconectado del anterior. Con el marco del cap. 1, cuando lleguemos a SVM (clase 077) ya sabés que es supervisado, batch, model-based — y eso te dice automáticamente qué API de sklearn esperar, cómo evaluarlo y cuáles son sus debilidades genéricas. El marco ahorra horas más adelante.

## 🔗 Referencias

- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3rd ed., O'Reilly, 2022), **cap. 1** — *The Machine Learning Landscape*.
- [scikit-learn User Guide — Supervised learning](https://scikit-learn.org/1.8/supervised_learning.html)
- [scikit-learn User Guide — Unsupervised learning](https://scikit-learn.org/1.8/unsupervised_learning.html)
- [scikit-learn — Scaling strategies (out-of-core)](https://scikit-learn.org/1.8/computing/scaling_strategies.html) — base teórica de `partial_fit`.
- Mitchell, T. *Machine Learning* (McGraw-Hill, 1997) — definición clásica de aprendizaje (T, P, E).
- [Distill — *A visual exploration of Gaussian Processes*](https://distill.pub/2019/visual-exploration-gaussian-processes/) — bonus para entender model-based no paramétrico.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 051 — Desafíos del ML: overfitting, underfitting, datos insuficientes](../051-desafios-del-ml-overfitting-underfitting-datos-insuficientes/README.md)
