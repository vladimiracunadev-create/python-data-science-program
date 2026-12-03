# Clase 074 — Early stopping

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 4**. ⏱️ Duración estimada: **45 min**.
>
> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Aplicar **early stopping** como técnica de regularización implícita en entrenamientos iterativos: monitorear la pérdida de validación durante el descenso por gradiente y detener el ajuste cuando deja de mejorar, conservando el mejor modelo visto.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Explicar por qué detener el entrenamiento antes del óptimo de train actúa como regularización.
- Configurar `SGDRegressor(early_stopping=True)` con `validation_fraction`, `n_iter_no_change` y `tol`.
- Graficar curvas de train loss vs. validation loss e identificar la **best epoch**.
- Implementar manualmente un loop con paciencia y snapshot del mejor modelo (`partial_fit`).
- Decidir cuándo early stopping reemplaza o complementa a Ridge/Lasso.

## 🗺️ Temas

- Sobreajuste en entrenamientos iterativos (SGD, gradient boosting, redes neuronales).
- Curva de aprendizaje por época: train baja, validación baja y luego sube.
- Mecánica del early stopping: monitorear val loss + criterio de paciencia.
- API de scikit-learn: `SGDRegressor` / `SGDClassifier` con `early_stopping=True`.
- Implementación manual con `partial_fit` + `copy.deepcopy` del mejor estimador.
- Relación con otras regularizaciones (L1, L2, dropout en deep learning).

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Época | Una pasada completa por los datos de entrenamiento. |
| Validación | Datos que no entrenan y sirven para decidir cuándo parar. |
| Mejor época | La época con menor error de validación vista. |
| Paciencia | Cuántas épocas seguidas sin mejora tolerás antes de cortar. |
| `tol` | Mejora mínima para que cuente como mejora. |
| *Snapshot* | Copia del modelo guardada en la mejor época. |

**Recorrido de la lección:** el problema → la analogía → la regla a mano → un caso con sobreajuste → paciencia → la API de scikit-learn → diagnóstico → práctica.

### 1. El problema

Gradient descent (**clase 070**) ajusta el modelo época tras época. Con un modelo flexible y pocos datos, las primeras épocas aprenden el patrón general y las siguientes empiezan a ajustar el ruido de esa muestra. El error de entrenamiento sigue bajando mientras el de datos nuevos deja de bajar o sube. ¿Cuántas épocas conviene entrenar?

### 2. La intuición

Es como estudiar con exámenes viejos. Al principio aprendés los temas; después de muchas vueltas empezás a memorizar las respuestas exactas. Si cada tanto te tomás un simulacro con preguntas que no practicaste, podés ver cuándo dejaste de mejorar. El simulacro es el conjunto de **validación**.

### 3. La regla, a mano

Estos son los errores de validación de siete épocas, con paciencia `2`:

| Época | Validación | ¿Mejora? | Mejor hasta ahora | Contador |
|---|---|---|---|---|
| 1 | 10.0 | sí | 10.0 (época 1) | 0 |
| 2 | 7.0 | sí | 7.0 (época 2) | 0 |
| 3 | 5.0 | sí | 5.0 (época 3) | 0 |
| 4 | 5.2 | no | 5.0 (época 3) | 1 |
| 5 | 4.8 | sí | 4.8 (época 5) | 0 |
| 6 | 5.0 | no | 4.8 (época 5) | 1 |
| 7 | 5.3 | no | 4.8 (época 5) | 2: cortar |

![Siete errores de validación con el contador de paciencia y la época elegida](img/paciencia.svg)

Se **detiene** en la época 7 y se **entrega** el modelo de la época 5. Son dos cosas distintas. Con paciencia `1` habrías cortado en la 4 y entregado la época 3, sin llegar a ver la mejora.

```python
errores = [10.0, 7.0, 5.0, 5.2, 4.8, 5.0, 5.3]

def parar(val, paciencia, tol=1e-4):
    mejor, mejor_epoca, espera = float("inf"), 0, 0
    for epoca, error in enumerate(val, start=1):
        if error < mejor - tol:                  # mejora que vale la pena
            mejor, mejor_epoca, espera = error, epoca, 0
        else:
            espera += 1
        if espera >= paciencia:
            break
    return epoca, mejor_epoca                    # dónde corto, qué entrego

print(parar(errores, 1))   # (4, 3)
print(parar(errores, 2))   # (7, 5)
```

### 4. Un caso con sobreajuste de verdad

Usamos 30 puntos de una parábola ruidosa y un polinomio de grado 15: capacidad de sobra. Entrenamos con `partial_fit`, que hace una época por llamada, y guardamos una copia cada vez que mejora.

```python
import copy
import numpy as np
from sklearn.linear_model import SGDRegressor
from sklearn.metrics import root_mean_squared_error
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

def verdad(x):
    return 0.5 * x**2 + x + 2

rng = np.random.default_rng(3)
x_tr = rng.uniform(-3, 3, 30)
y_tr = verdad(x_tr) + rng.normal(0, 1, 30)
x_val = rng.uniform(-3, 3, 200)
y_val = verdad(x_val) + rng.normal(0, 1, 200)

prep = make_pipeline(PolynomialFeatures(15, include_bias=False), StandardScaler())
A = prep.fit_transform(x_tr[:, None] / 3)        # se ajusta solo con train
V = prep.transform(x_val[:, None] / 3)

modelo = SGDRegressor(penalty=None, learning_rate="constant",
                      eta0=0.02, random_state=0)
mejor, mejor_modelo = np.inf, None
curva_tr, curva_val = [], []
for epoca in range(1, 5001):
    modelo.partial_fit(A, y_tr)
    curva_tr.append(root_mean_squared_error(y_tr, modelo.predict(A)))
    curva_val.append(root_mean_squared_error(y_val, modelo.predict(V)))
    if curva_val[-1] < mejor:
        mejor, mejor_epoca = curva_val[-1], epoca
        mejor_modelo = copy.deepcopy(modelo)     # copia, no una referencia

print("mejor época", mejor_epoca, "val", round(float(mejor), 3),
      "train", round(float(curva_tr[mejor_epoca - 1]), 3))
print("época 5000: val", round(float(curva_val[-1]), 3),
      "train", round(float(curva_tr[-1]), 3))
```

![Error de entrenamiento y validación por época, con la mejor época marcada](img/curva-epocas.svg)

La mejor época es la `236`, con validación `1.062`. Si seguís hasta la `5000`, train baja de `0.952` a `0.883`, pero validación **sube** a `1.161`. Esa divergencia es el sobreajuste. Sin `deepcopy`, `mejor_modelo` apuntaría al mismo objeto que sigue cambiando.

### 5. Cuánta paciencia

Reutilizamos la función `parar` sobre la curva real:

```python
for paciencia in (5, 20, 100):
    corte, elegida = parar(curva_val, paciencia)
    print(paciencia, "corta en", corte, "entrega la época", elegida,
          "val", round(float(curva_val[elegida - 1]), 3))
```

Con paciencia `5` corta en la época `174` y entrega la `169`. Con `20` corta en la `229` y entrega la `209`. Con `100` corta en la `309` y también entrega la `209`: la regla con `tol` no considera mejora los avances menores que `0.0001`, así que puede no coincidir con el mínimo absoluto (`236`). La diferencia de error es mínima.

La paciencia protege contra los altibajos. Poca paciencia ahorra cómputo pero puede cortar antes de tiempo; mucha paciencia gasta más y, mientras guardes el mejor *snapshot*, no empeora tu error de validación.

### 6. La opción integrada de scikit-learn

`SGDRegressor(early_stopping=True)` separa una fracción `validation_fraction` del entrenamiento y corta tras `n_iter_no_change` épocas sin mejorar más que `tol`. Dos diferencias importantes con el bucle anterior:

- La métrica que mira es el **score** (`R²` en regresión, accuracy en clasificación), no la pérdida.
- **No restaura los pesos de la mejor época:** `coef_` queda como estaba en la última época ejecutada.

El segundo punto se puede comprobar: un entrenamiento limitado a la misma cantidad de épocas, sin corte anticipado, termina con los mismos coeficientes.

```python
from sklearn.datasets import make_regression

X, y = make_regression(n_samples=1000, n_features=20, noise=20, random_state=0)
X = StandardScaler().fit_transform(X)
base = dict(early_stopping=True, validation_fraction=0.2, random_state=42)

con_corte = SGDRegressor(n_iter_no_change=10, **base).fit(X, y)
mismas = SGDRegressor(max_iter=con_corte.n_iter_, tol=None, **base).fit(X, y)
print(con_corte.n_iter_, np.allclose(con_corte.coef_, mismas.coef_))
```

Imprime `13 True`: devolvió el modelo de la época 13, la última. Si necesitás el mejor *snapshot*, usá el bucle manual.

### Diagnóstico y límites

- **Validación sube desde la primera época:** revisá `eta0` y el escalado.
- **Validación sigue bajando al terminar:** no hubo sobreajuste todavía; subí `max_iter`.
- **Curva muy ruidosa:** el conjunto de validación puede ser chico; agrandalo o subí la paciencia.
- **Cortes muy distintos según la semilla:** la decisión es inestable; promediá varios splits.

Usalo en métodos iterativos (SGD, boosting, redes). No tiene sentido en una solución directa como `LinearRegression`. Cuesta datos: los de validación no entrenan. Y como elegiste la época mirándolos, su error es optimista; el **test** sigue reservado para el final. En series de tiempo, el split de validación debe respetar el orden.

En la **clase 075** pasás de predecir números a predecir probabilidades de clase, también con un entrenamiento iterativo.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Validación: `9, 8, 8.5, 8.6, 7`. Con paciencia `2`, ¿dónde corta y qué entrega?
2. ¿Por qué no sirve mirar el error de entrenamiento para cortar?
3. ¿Qué pasa si guardás `mejor_modelo = modelo` sin copiar?
4. ¿Podés informar el error de validación de la mejor época como desempeño final?

**Respuestas**

1. Corta en la época 4 y entrega la 2. Nunca ve el `7`.
2. Suele seguir bajando aunque el modelo empeore en datos nuevos.
3. Quedan dos nombres para el mismo objeto y terminás con la última época.
4. No: se usó para elegir. Informá el del test.

### Ideas para llevarte

- La cantidad de épocas también controla la capacidad.
- Cortar y recuperar el mejor modelo son pasos distintos.
- La paciencia equilibra cómputo y riesgo de cortar pronto.
- `SGDRegressor` corta, pero no vuelve atrás.

## 📖 Definiciones y características

- **Early stopping**: detener el entrenamiento iterativo cuando una métrica de validación deja de mejorar durante un número fijo de iteraciones, devolviendo los parámetros del mejor punto observado.
- **Validation loss**: error medido sobre un split separado del de entrenamiento; es la señal que decide cuándo cortar. No debe usarse el test set para esta decisión.
- **Patience (paciencia)** / `n_iter_no_change`: cantidad de épocas consecutivas sin mejora superior a `tol` que se toleran antes de detener. Valores típicos: 5–20.
- **Best epoch snapshot**: copia de los parámetros (`coef_`, `intercept_`) en la época con menor val loss. Sin este snapshot, al cortar nos quedaríamos con un modelo ya degradado.
- **`tol`**: umbral mínimo de mejora para considerar que hubo progreso. Si `loss_actual > loss_best - tol`, la época no cuenta como mejora.
- **Regularización implícita**: a diferencia de Ridge/Lasso (que penalizan la magnitud de los pesos en la función objetivo), early stopping limita *cuánto* se ajustan los pesos, controlando capacidad efectiva.

## 📂 Dataset / recursos

- `sklearn.datasets.fetch_california_housing` para regresión.
- `sklearn.datasets.make_regression(n_samples=2000, n_features=50, noise=20)` para experimentos controlados.
- Géron, *Hands-On ML* (3ª ed.), cap. 4 § "Early Stopping" (figura de la "U" en val loss).

## 🧪 Ejercicios

1. **Curva clásica**: entrenar `SGDRegressor(max_iter=1, warm_start=True, learning_rate='constant', eta0=0.0005)` por 500 épocas sobre California Housing escalado. Graficar RMSE de train y validación por época. Marcar la best epoch.
2. **Early stopping automático**: comparar `SGDRegressor(early_stopping=True, validation_fraction=0.2, n_iter_no_change=10, tol=1e-4)` contra el modelo sin early stopping. Reportar n.º de épocas reales (`n_iter_`) y RMSE en test.
3. **Paciencia**: barrer `n_iter_no_change ∈ {1, 5, 20, 100}` y mostrar cómo afecta la época final y el error de test.
4. **Implementación manual**: escribir un loop con `partial_fit` que mantenga `best_loss`, `best_model = deepcopy(sgd)` y un contador de paciencia. Devolver el mejor modelo.
5. **Comparación con Ridge**: sobre `make_regression` con ruido, comparar (a) SGD sin regularización + early stopping, (b) Ridge con `alpha` tuneado por CV. Discutir cuál generaliza mejor y por qué.

## 📝 Homework verificable

Sobre California Housing (split 60/20/20 train/val/test, features escaladas con `StandardScaler`):

1. Entrenar un `SGDRegressor` con `early_stopping=True`, `validation_fraction=0.2`, `n_iter_no_change=15`, `tol=1e-4`, `random_state=42`.
2. Guardar la curva de `loss_curve` reconstruida con `partial_fit` (paralela, sin early stopping, 1000 épocas) en `curva_val.png`.
3. Reportar: épocas usadas por el modelo con early stopping (`n_iter_`), RMSE en test, y época óptima vista en la curva manual.

**Criterio de aceptación**: el informe compara las épocas y el RMSE de ambos procedimientos y explica las diferencias. No se exige que coincidan: usan splits y reglas de corte distintos. Si el RMSE de test sale desproporcionado, revisá los valores extremos de las features.

## ⚠️ Errores comunes

- **Monitorear train loss en vez de val loss**: train siempre baja; nunca dispara el corte. Hay que usar un split de validación interno.
- **No guardar el snapshot del mejor modelo**: si cortás en la época *k* después de *patience* épocas malas, los pesos finales no son los mejores. `SGDRegressor(early_stopping=True)` no restaura la mejor época: si la necesitás, guardala vos en un loop manual.
- **Confundir validación con test**: usar el test set para decidir el corte filtra información y arruina la estimación de generalización. El test se toca una sola vez al final.
- **Patience demasiado baja**: con ruido en val loss, `n_iter_no_change=1` corta prematuro por fluctuaciones aleatorias. Subir a 5–20.
- **Olvidar escalar features**: SGD es muy sensible a la escala; sin `StandardScaler` el descenso oscila y la curva de validación no muestra la "U" clara.

## ❓ Preguntas frecuentes

- **¿Early stopping reemplaza a Ridge/Lasso?** No siempre. En modelos lineales con muchos features correlacionados, Ridge suele dar mejor sesgo-varianza. Early stopping brilla en modelos iterativos costosos (boosting, redes) donde tunear `alpha` por CV es caro.
- **¿Sirve para modelos cerrados como `LinearRegression` o `Ridge` con `solver='cholesky'`?** No: esos resuelven en un paso, no hay "épocas" que detener. Aplica a algoritmos iterativos: SGD, gradient boosting (`n_estimators` con `early_stopping_rounds`), redes neuronales.
- **¿Cuánto debería ser `validation_fraction`?** 10–20 % suele alcanzar. Con datasets chicos (<1000 filas) usar CV externa en lugar de un split interno fijo.
- **¿`n_iter_no_change=5` es estándar?** Es el default de sklearn y razonable. Subilo si la val loss es ruidosa o si la curva baja muy lento.
- **¿Por qué la val loss puede *subir* después de cierto punto?** Porque el modelo empieza a memorizar ruido del train: train sigue bajando pero la capacidad efectiva se gastó en patrones espurios que no generalizan.

## 🔗 Referencias

- Géron, A. (2022). *Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow* (3ª ed.), cap. 4, sección "Early Stopping".
- scikit-learn docs: [`SGDRegressor`](https://scikit-learn.org/1.8/modules/generated/sklearn.linear_model.SGDRegressor.html) (parámetros `early_stopping`, `validation_fraction`, `n_iter_no_change`, `tol`).
- Prechelt, L. (1998). *Early Stopping — But When?* en *Neural Networks: Tricks of the Trade*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-074-early-stopping-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-074-early-stopping-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 075 — Regresión logística binaria y softmax](../075-regresion-logistica-binaria-y-softmax/README.md)
