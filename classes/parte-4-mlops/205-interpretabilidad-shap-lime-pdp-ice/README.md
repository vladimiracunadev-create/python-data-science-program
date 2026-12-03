# Clase 205 — Interpretabilidad: SHAP, LIME, PDP, ICE

> Parte: **4 — MLOps** · Fuente: [Molnar, *Interpretable ML* (2ª ed.)](https://christophm.github.io/interpretable-ml-book/) + Lundberg & Lee (2017, *NIPS*, SHAP paper) + Ribeiro et al. (2016, *KDD*, LIME paper). ⏱️ Duración estimada: **80 min**.
>
> 🎚️ **Nivel:** Avanzado

> 📎 Esta clase es **complementaria** a la Clase 087 (SHAP profundo, Parte 1). Acá el foco es **producción**: cómo integrar interpretabilidad al servicio (`/explain` endpoint), cómo escalar SHAP a grandes datasets, y cómo presentar explicaciones a stakeholders no técnicos.

## 🎯 Objetivo

Hacer interpretabilidad **deployable**: exponer un endpoint `/explain` que devuelva la atribución por feature de una predicción individual (SHAP/LIME), generar reportes globales (PDP/ICE) al promover un modelo, y entender los **tres trade-offs**: fidelidad vs simplicidad, global vs local, exacto vs aproximado.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Diferenciar **local** (esta predicción) vs **global** (modelo en general) y **model-agnostic** vs **model-specific**.
- Usar **SHAP** con `TreeExplainer` (rápido, exacto, árboles), `KernelExplainer` (lento, model-agnostic), `DeepExplainer` (redes neuronales) y `Partition` (recientes).
- Usar **LIME** para explicaciones model-agnostic en texto/imágenes/tabular.
- Generar **PDP** (Partial Dependence Plot) e **ICE** (Individual Conditional Expectation) con `sklearn.inspection`.
- Decidir cuándo SHAP es lo correcto y cuándo es overkill (ej. modelo lineal: usar coeficientes directamente).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Local vs global, model-agnostic vs specific | Vocabulario antes de elegir herramienta. |
| 2 | SHAP: TreeExplainer vs KernelExplainer | Exacto y rápido vs aproximado y lento. |
| 3 | LIME para texto/imágenes | Cuando SHAP no aplica. |
| 4 | PDP + ICE: efecto marginal vs heterogeneidad | Lo que cambia con cada feature. |
| 5 | Endpoint `/explain` en producción | Latencia, caching, on-demand vs pre-computado. |
| 6 | Comunicar a stakeholders no técnicos | Bar chart con top 5 features ≠ paper academic. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Explicación local | Por qué salió **esta** predicción. |
| Explicación global | Cómo se comporta el modelo en general. |
| Fondo (*background*) | Datos de referencia que representan "no saber nada" del caso. |
| Valor de Shapley | Reparto del aporte promediando todos los órdenes posibles. |
| PDP / ICE | Curva promedio / curvas individuales al mover una variable. |

**Recorrido de la lección:** el problema → Shapley a mano → cálculo exacto → PDP e ICE → un sustituto local → producción → práctica.

### El problema

Una persona pregunta por qué el sistema le asignó un riesgo alto. "Porque el bosque tiene 300 árboles" no responde. Necesitamos atribuir el resultado a las entradas, sabiendo que una explicación describe **al modelo** y no demuestra causas del mundo.

Dos personas empujan un auto. Para repartir el mérito, medís cuánto agrega cada una cuando llega primera y cuando llega segunda, y promediás.

### Shapley a mano

Modelo: `f(a, b) = 2a + b + a·b`. El caso a explicar es `(1, 3)` y la referencia es `(0, 0)`.

| Variables conocidas | Valor |
|---|---|
| ninguna | `f(0, 0) = 0` |
| solo `a` | `f(1, 0) = 2` |
| solo `b` | `f(0, 3) = 3` |
| ambas | `f(1, 3) = 8` |

- Aporte de `a`: si llega primera, `2 − 0 = 2`; si llega segunda, `8 − 3 = 5`. Promedio **3,5**.
- Aporte de `b`: `3 − 0 = 3` o `8 − 2 = 6`. Promedio **4,5**.

Suman 8, la distancia entre la predicción y la base. La interacción `a·b = 3` se repartió en partes iguales.

![Del valor base a la predicción sumando las contribuciones de Shapley](img/shapley.svg)

### El cálculo exacto en código

Con pocas variables se pueden recorrer todos los subconjuntos. "No conocer" una variable se simula reemplazándola por los valores del fondo y promediando.

```python
from itertools import combinations
from math import factorial

import numpy as np

def shapley(predecir, x, fondo):
    n = len(x)
    def valor(conocidas):
        datos = fondo.copy()
        datos[:, list(conocidas)] = x[list(conocidas)]
        return predecir(datos).mean()
    phi = np.zeros(n)
    for j in range(n):
        resto = [k for k in range(n) if k != j]
        for tam in range(n):
            peso = factorial(tam) * factorial(n - tam - 1) / factorial(n)
            for s in combinations(resto, tam):
                phi[j] += peso * (valor(s + (j,)) - valor(s))
    return phi, valor(())

def f(X):
    return 2 * X[:, 0] + X[:, 1] + X[:, 0] * X[:, 1]

phi, base = shapley(f, np.array([1.0, 3.0]), np.zeros((1, 2)))
print(phi, base)
```

El costo crece como `2ⁿ`: con 30 variables son más de mil millones de subconjuntos. La librería `shap` usa aproximaciones o aprovecha la estructura de los árboles (clase 087). Sus resultados pueden diferir de este cálculo según cómo trate las variables ausentes.

### PDP e ICE

Para una variable, ICE fija todo lo demás de una fila y la mueve por una grilla. PDP es el promedio de esas curvas. A mano: si una fila sube de 0 a 2 y otra baja de 2 a 0, el promedio vale 1 en ambos extremos y parece que no pasa nada.

```python
from sklearn.ensemble import RandomForestRegressor
from sklearn.inspection import partial_dependence

rng = np.random.default_rng(0)
X = rng.uniform(-1, 1, (1000, 2))
signo = np.where(X[:, 1] > 0, 1.0, -1.0)
y = signo * X[:, 0] + rng.normal(0, 0.1, 1000)      # el efecto de x0 depende de x1
bosque = RandomForestRegressor(50, min_samples_leaf=5, random_state=0).fit(X, y)

res = partial_dependence(bosque, X, [0], kind="both", grid_resolution=11)
pdp, ice = res["average"][0], res["individual"][0]
cambio = ice[:, -1] - ice[:, 0]
print("cambio del PDP:", round(float(pdp[-1] - pdp[0]), 2))
print("cambio medio, grupo x1>0:", round(float(cambio[X[:, 1] > 0].mean()), 2))
print("cambio medio, grupo x1<0:", round(float(cambio[X[:, 1] <= 0].mean()), 2))
```

![Curvas ICE de dos grupos con pendientes opuestas y su promedio casi plano](img/pdp-ice.svg)

El PDP casi no cambia y parece decir que `x0` no importa. ICE muestra dos efectos fuertes y opuestos que se cancelan. Además, con variables muy correlacionadas, ambos evalúan combinaciones que casi no existen en los datos.

### La idea de LIME

Se generan puntos cerca del caso, se pregunta al modelo y se ajusta una recta que pesa más los vecinos cercanos.

```python
from sklearn.linear_model import Ridge

x = np.array([0.5, 0.5])
vecinos = x + rng.normal(0, 0.2, (500, 2))
pesos = np.exp(-np.sum((vecinos - x) ** 2, axis=1) / (2 * 0.2**2))
sustituto = Ridge(alpha=0.01).fit(vecinos, bosque.predict(vecinos), sample_weight=pesos)
print("pendientes locales:", sustituto.coef_.round(2))
```

Alrededor de `(0,5; 0,5)`, subir `x0` aumenta la predicción y mover `x1` casi no cambia nada. El resultado depende del ancho del vecindario y del muestreo: probá varios antes de confiar. Es la idea, no una réplica de la librería `lime`.

### En producción

`shap` no está instalada en este entorno:

```text
explicador = shap.TreeExplainer(modelo)
explicacion = explicador(X_nuevo)
shap.plots.waterfall(explicacion[0])
```

Un endpoint `/explain` debería devolver la predicción, el valor base, las principales contribuciones, la **unidad de salida** (probabilidad o log-odds) y la versión del modelo. Verificá que la base más todas las contribuciones reconstruya la salida, incluidas las que no mostrás.

### Diagnóstico, cuándo usarlo y qué sigue

- **No suma la predicción:** estás mezclando unidades o sumando solo las principales.
- **La explicación cambia entre corridas:** fijá la semilla y medí cuánto varía.
- **Una variable absurda domina:** sospechá *leakage*.

Con un modelo lineal simple, el coeficiente por la diferencia respecto de la referencia suele alcanzar. No uses una atribución como consejo de acción causal. En la **clase 206** vamos antes del modelo: comprobar que los datos que entran tengan sentido.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Base 10, contribuciones `+4` y `−1`. ¿Predicción?
2. ¿Puede un PDP plano esconder un efecto?
3. Si cambiás el fondo, ¿pueden cambiar los valores de Shapley?
4. SHAP alto en "código postal": ¿mudarse cambia el riesgo real?

**Respuestas**

1. 13.
2. Sí, cuando hay efectos opuestos que se cancelan.
3. Sí: cambia contra qué se compara.
4. No se puede concluir; describe al modelo, no una causa.

### Ideas para llevarte

- Toda atribución es relativa a una referencia.
- Las contribuciones de Shapley suman la diferencia con la base.
- Mirá ICE además del PDP.
- Una explicación del modelo no es causalidad.

## 📖 Definiciones y características

- **Interpretabilidad local**: explica una predicción individual. "¿Por qué a este cliente lo categorizaste como riesgo?".
- **Interpretabilidad global**: explica el modelo en agregado. "¿Qué features pesan más en general?".
- **Model-agnostic**: funciona sin importar el modelo (LIME, KernelSHAP, PDP). Pro: portable. Con: más lento, aproximaciones.
- **Model-specific**: usa estructura del modelo (TreeSHAP usa árboles). Pro: rápido, exacto. Con: solo para esa familia.
- **SHAP values**: contribución de cada feature al cambio respecto a la predicción base, basado en teoría de juegos (valores de Shapley). Propiedades garantizadas: efficiency (suman al output), symmetry, dummy, additivity.
- **TreeExplainer**: para tree-based (XGBoost, LightGBM, CatBoost, sklearn RF). Polynomial time, exacto.
- **KernelExplainer**: agnostic. Aproxima Shapley values con regresión lineal local con kernel. `O(2^n)` para exacto, K samples para aprox.
- **PDP** (Partial Dependence Plot): efecto promedio de una feature `j` sobre la predicción, marginalizando las demás. Asume independencia entre features (riesgo: si correladas, PDP miente).
- **ICE** (Individual Conditional Expectation): un PDP por instancia, sin promediar. Permite ver **heterogeneidad** (si el efecto de la feature varía por sub-grupo).
- **LIME**: aprende un modelo lineal/árbol simple alrededor de una instancia perturbando los inputs y observando outputs.

## 📂 Dataset / recursos

- **Dataset**: California Housing.
- **Modelos**: `XGBRegressor` (TreeSHAP) y `MLPRegressor` (KernelSHAP; DeepSHAP requiere una red de PyTorch o TensorFlow, no de sklearn).
- Librerías: `shap>=0.45`, `lime`, `sklearn>=1.5`, `matplotlib`.

## 🧪 Ejercicios

1. **TreeSHAP**: entrená XGB sobre California. `explainer = shap.TreeExplainer(model)`. `shap_values = explainer(X_test[:100])`. `shap.plots.waterfall(shap_values[0])` (local) y `shap.plots.beeswarm(shap_values)` (global).
2. **KernelSHAP vs TreeSHAP**: corré `KernelExplainer` con 100 background samples sobre el mismo XGB. Compará SHAP values con TreeSHAP. ¿Son iguales? ¿Cuánto tardó cada uno?
3. **LIME tabular**: `LimeTabularExplainer` sobre el mismo modelo. Explicá la misma instancia que en SHAP. Compará las features importantes.
4. **PDP + ICE**: `sklearn.inspection.PartialDependenceDisplay.from_estimator(model, X, features=['MedInc', 'HouseAge'], kind='both')`. Identificá si hay no-linealidad y/o heterogeneidad.
5. **Endpoint `/explain`**: extendé el FastAPI (Clase 199) con `POST /explain` que devuelve top-5 features + SHAP values + base value, para una instancia. Medí latencia — TreeSHAP debería ser <50 ms.

## 📝 Homework verificable

Servicio FastAPI con:

1. `POST /predict` (de Clase 199).
2. `POST /explain` que devuelve `{"prediction": float, "base_value": float, "top_features": [{"name": "MedInc", "shap": 0.23}, ...]}`.
3. Endpoint `GET /global-explanation` que devuelve PDP + global SHAP precomputados (cacheados al startup).
4. UI HTML básica que muestra waterfall plot (SHAP) para inputs interactivos.
5. README que justifica: por qué TreeSHAP y no KernelSHAP, por qué top-5 y no top-20, por qué pre-computar global.

**Criterio de aceptación**: `curl /explain -d '{"features":[...]}'` devuelve top-5 features con SHAP, latencia <100 ms p99, y la UI muestra el waterfall correctamente.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `KernelExplainer` tarda 30 s por instancia | Esperado — es O(N samples × N features). **Fix**: si tu modelo es árbol, usá TreeExplainer (1000× más rápido). Si es agnóstico: bajar `nsamples` (default es alto). |
| SHAP values no suman a la predicción | Probablemente comparás `shap_values + base_value` contra `predict_proba` (no `predict`). **Fix**: usar `explainer.expected_value` correcto y `model.predict` (en regresión) o `model.decision_function` (en clasificación). |
| PDP miente: la curva sugiere `feature j` no afecta, pero el modelo sí depende de ella | `feature j` está correlada con otra feature; PDP marginaliza ignorando esto. **Fix**: usar **ALE plots** (Accumulated Local Effects, `alibi`) que respetan correlaciones. |
| Explicaciones distintas en cada corrida | LIME usa sampling random. **Fix**: fijar seed; o aceptar que LIME no es determinístico y promediar K corridas. |
| Top features no coinciden entre SHAP y LIME | Es esperado — son métodos distintos con asunciones distintas. SHAP es más principled (Shapley). LIME es heurístico. **Recomendación**: SHAP cuando posible. |
| Bar chart con SHAP global muestra "MedInc primero", stakeholder no lo entiende | Comunicación. **Fix**: traducir nombres ("MedInc" → "Ingreso mediano del bloque"), normalizar a 100%, mostrar dirección (signo) además de magnitud. |

## ❓ Preguntas frecuentes

**❓ ¿SHAP, LIME, Permutation Importance — cuál uso?**

- **Modelo árbol** (XGBoost, LightGBM, RF): **TreeSHAP** sin pensar.
- **Modelo agnóstico, dataset grande**: **Permutation Importance** (sklearn) para global; **LIME** para local si SHAP es muy lento.
- **Red neuronal**: **DeepSHAP** o **Integrated Gradients** (Captum para PyTorch).
- **Modelo lineal**: coeficientes × valor de feature.

**❓ ¿Por qué SHAP es "el estándar"?**

Por las propiedades teóricas (axiomas de Shapley: efficiency, symmetry, dummy, additivity) y porque tiene implementaciones rápidas (TreeSHAP) para modelos populares. LIME es más viejo y más heurístico.

**❓ ¿On-demand `/explain` o pre-computado?**

- **Pocas inferencias/día**: on-demand está bien.
- **Muchas inferencias, mismo input recurrente**: cachear.
- **Análisis batch (auditoría mensual)**: pre-computar en bulk con TreeSHAP — sklearn pipelines + Spark/Dask.

**❓ ¿Cómo manejo SHAP para LLMs?**

`shap.Explainer(model)` con `Partition` masker funciona para text. Para LLMs grandes: caro y lento. Alternativas: **attention attribution**, **gradient-based** (`Captum`), o **prompt-level** ("¿qué part del prompt fue importante?"). Área activa de research.

**❓ ¿Y si el regulador me pide explicabilidad pero el modelo es Black Box?**

Tres opciones: (1) Cambiá a un modelo intrínsecamente interpretable (Logistic Regression, GAM, EBM de `interpret`); (2) Generá SHAP por cada decisión + archivá; (3) Para fairness/compliance, también probá `aequitas` o `fairlearn` (Clase 224).

**❓ ¿PDP o ALE?**

PDP es más popular y simple, pero **mentira** con features correladas. ALE corrige eso, ligeramente más complejo. Si tus features son correladas (lo usual): ALE. Si independientes (raro): PDP alcanza.

## 🔗 Referencias

- Molnar, C. *Interpretable Machine Learning* (2ª ed., libro online gratis): https://christophm.github.io/interpretable-ml-book/
- Lundberg, S. & Lee, S. *A Unified Approach to Interpreting Model Predictions* (NIPS 2017) — SHAP.
- Ribeiro, M. et al. *"Why Should I Trust You?": Explaining the Predictions of Any Classifier* (KDD 2016) — LIME.
- [SHAP docs](https://shap.readthedocs.io/) — TreeExplainer, KernelExplainer, plots.
- [InterpretML / EBM](https://interpret.ml/) — modelos intrínsecamente interpretables (Microsoft Research).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-205-interpretabilidad-shap-lime-pdp-ice-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-205-interpretabilidad-shap-lime-pdp-ice-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 206 — Testing de datos: Great Expectations, Deequ](../206-testing-de-datos-great-expectations-deequ/README.md)
