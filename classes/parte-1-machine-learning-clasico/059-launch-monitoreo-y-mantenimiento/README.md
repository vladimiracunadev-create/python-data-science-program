# Clase 059 — Launch, monitoreo y mantenimiento de modelos

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 2** § *Launch, Monitor, and Maintain Your System*.
> ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Intermedio

---

## 🎯 Objetivo

Que el alumno entienda que **entrenar el modelo es la mitad del trabajo**: el resto es ponerlo en producción de forma segura, monitorearlo para detectar degradación (data drift, model drift) y mantenerlo vivo con un ciclo de retraining. Además, documentar el modelo con una **Model Card** para que terceros (compliance, negocio, usuarios) sepan qué hace, dónde falla y qué no hay que hacerle.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Diseñar un pipeline de deploy** mínimo (serialización con `joblib`, servicio detrás de una API, versionado del artefacto).
2. **Distinguir data drift de model drift** y elegir métricas para cada uno (PSI, KS, accuracy en holdout móvil).
3. **Definir un retraining trigger** (calendario fijo vs. trigger por drift vs. trigger por caída de KPI de negocio).
4. **Comparar estrategias de release** (canary, shadow deploy, A/B test) y elegir según riesgo.
5. **Redactar una Model Card** con secciones mínimas (uso previsto, métricas por subgrupo, limitaciones).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Pipeline de deploy: `joblib.dump`, contenedor, endpoint | El modelo serializado es el artefacto productivo. |
| 2 | Data drift (inputs cambian) vs. model drift (performance baja) | Se monitorean distinto; confundirlos te lleva a falsos retraining. |
| 3 | Métricas de drift: PSI, KS-test, distancia de Wasserstein | Cuantifican el cambio en distribución antes de que la métrica de negocio caiga. |
| 4 | Retraining: calendario, trigger por drift, trigger por KPI | Cuándo reentrenar sin gastar de más ni quedarse corto. |
| 5 | Estrategias de release: shadow, canary, A/B | Bajan el riesgo de un modelo malo en producción. |
| 6 | Alertas y observabilidad | Logueo de inputs/outputs, dashboards, on-call. |
| 7 | Model Cards y Datasheets | Documentación responsable del modelo y de los datos. |
| 8 | Governance y rollback | Versionar modelos como código; poder volver atrás. |

## 📌 Versión profundizada — 2026

El tema moderno que antes vivía como complemento dentro de esta clase ahora tiene su(s) clase(s) propia(s) con patrón completo, ejercicios y homework:

- 👉 [Clase 060 — Model Cards y Responsible ML](../060-model-cards-y-responsible-ml/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Producción | El lugar donde el modelo atiende pedidos reales. |
| Referencia | Los datos contra los que comparás, normalmente los de entrenamiento. |
| Data drift | Cambia la distribución de las entradas `X`. |
| Concept drift | Cambia la relación entre `X` y la respuesta `y`. |
| Rollback | Volver a la versión anterior del modelo. |

**Recorrido de la lección:** el problema → guardar el modelo → PSI a mano → PSI en código → lo que PSI no ve → releases y alertas → práctica.

### El problema y la intuición

Un modelo es una foto de cómo eran los datos cuando lo entrenaste. El mundo sigue moviéndose y el código no avisa: sigue respondiendo, sin errores, quizá cada vez peor. Es como un mapa viejo: no se rompe, simplemente deja de coincidir con las calles.

Por eso se vigilan tres cosas distintas: que el **servicio** responda (errores, latencia), que las **entradas** se parezcan a las conocidas y que los **aciertos** se mantengan, cuando llegan las respuestas reales.

### Guardar y cargar sin sorpresas

```python
import io
import joblib
import numpy as np
import sklearn
from sklearn.linear_model import LogisticRegression

rng = np.random.default_rng(42)
X = rng.normal(0, 1, (4000, 2))
y = X[:, 0] + X[:, 1] + rng.normal(0, 0.5, 4000) > 0
modelo = LogisticRegression().fit(X, y)

archivo = io.BytesIO()                      # en un proyecto real, un archivo versionado
joblib.dump({"modelo": modelo, "sklearn": sklearn.__version__}, archivo)
archivo.seek(0)
artefacto = joblib.load(archivo)            # cargá solo archivos de origen confiable
print(bool((artefacto["modelo"].predict(X) == modelo.predict(X)).all()))
```

Se guarda la versión de la librería junto al modelo porque cargarlo con otra versión no está garantizado. Y `joblib.load`, como `pickle`, puede ejecutar código: nunca abras un artefacto desconocido.

### PSI: una cuenta a mano

El **Population Stability Index** parte la variable en tramos y compara qué proporción cae en cada uno: `PSI = Σ (actual − referencia) · ln(actual / referencia)`.

| Tramo de edad | Referencia | Actual | Aporte |
|---|---|---|---|
| Joven | 0.50 | 0.30 | (−0.20) · ln(0.6) = 0.102 |
| Mayor | 0.50 | 0.70 | (0.20) · ln(1.4) = 0.067 |

El total es `0.169`. Cada aporte es positivo porque la diferencia y el logaritmo tienen el mismo signo. Los umbrales usuales (menos de 0.10 estable, de 0.10 a 0.25 revisar, más de 0.25 cambio fuerte) son una **convención**, no una prueba estadística, y el valor depende de cuántos tramos y datos uses.

### Seis meses simulados

```python
from scipy.stats import ks_2samp

def psi(referencia, actual, bins=10, eps=1e-6):
    cortes = np.quantile(referencia, np.linspace(0, 1, bins + 1))[1:-1]   # deciles
    p = np.bincount(np.searchsorted(cortes, referencia), minlength=bins) / len(referencia) + eps
    q = np.bincount(np.searchsorted(cortes, actual), minlength=bins) / len(actual) + eps
    return float(np.sum((q - p) * np.log(q / p)))   # eps evita dividir por cero

rng = np.random.default_rng(42)
referencia = rng.normal(40, 10, 5000)               # edades al entrenar
for mes, media in enumerate([40, 40.5, 42, 44, 46, 48], 1):
    actual = rng.normal(media, 10, 2000)
    print(mes, media, round(psi(referencia, actual), 3),
          f"{ks_2samp(referencia, actual).pvalue:.1e}")
```

![Distribución de edades de referencia y de un mes con la media corrida a 48 años](img/distribuciones.svg)

![PSI mensual comparado con los umbrales de 0.10 y 0.25](img/psi-mensual.svg)

El PSI pasa de 0.013 en el mes 1 a 0.155 en el mes 4 (revisar) y 0.391 en el mes 5 (alerta). El test KS marca significancia antes: en el mes 3 ya da un p-valor de `4.8e-10`, mientras el PSI sigue en 0.038.

Ojo con muestras enormes:

```python
a = rng.normal(40, 10, 200_000)
b = rng.normal(40.2, 10, 200_000)
print(round(psi(a, b), 4), f"{ks_2samp(a, b).pvalue:.1e}")
```

Un corrimiento de 0.2 años da un PSI insignificante, muy por debajo de 0.01, y aun así un p-valor diminuto. **Significativo no es lo mismo que importante**.

### Lo que el PSI no puede ver

Cambiemos la regla del mundo sin tocar la distribución de las entradas:

```python
rng = np.random.default_rng(7)
X_nuevo = rng.normal(0, 1, (4000, 2))
y_nuevo = X_nuevo[:, 0] - X_nuevo[:, 1] + rng.normal(0, 0.5, 4000) > 0   # otra relación

print(round(modelo.score(X, y), 3), round(modelo.score(X_nuevo, y_nuevo), 3))
print([round(psi(X[:, j], X_nuevo[:, j]), 3) for j in range(2)])
```

La accuracy cae a alrededor de 0.50, el nivel de una moneda, y el PSI de las dos columnas queda cerca de cero. Para detectar *concept drift* hacen falta las respuestas reales. Y al revés: puede haber PSI alto sin pérdida de calidad. El drift es una señal para investigar, no una orden automática de reentrenar.

### Cómo liberar y qué hacer ante una alerta

| Estrategia | El usuario recibe | Sirve para |
|---|---|---|
| Shadow | La respuesta del modelo viejo | Comparar en tráfico real sin afectar decisiones |
| Canary | El nuevo, solo en una fracción chica | Limitar el daño si algo falla |
| A/B | Cada grupo, una versión | Medir cuál mejora el resultado de negocio |

Ante una alerta: (1) descartá un error de datos, como una unidad cambiada o una columna vacía; (2) mirá la métrica con etiquetas si ya existen; (3) decidí entre no hacer nada, reentrenar o hacer rollback; (4) antes de promover un modelo reentrenado, comparalo con el actual sobre los mismos datos recientes.

Reentrenar automáticamente con datos rotos aprende el error. Un análisis puntual, que no alimenta decisiones posteriores, no necesita todo este aparato. La **clase 060** cubre cómo documentar el modelo que pusiste en marcha.

### Practicá antes de los ejercicios

1. Las proporciones actuales son iguales a las de referencia. ¿Cuánto vale el PSI?
2. Suben los fraudes por una táctica nueva, con montos y horarios iguales. ¿Qué drift es?
3. ¿En shadow, el usuario ve la predicción nueva?
4. El PSI salta porque una app empezó a enviar edades en meses. ¿Reentrenás?

**Respuestas**

1. **0**: cada diferencia es cero.
2. *Concept drift*: cambió la relación con la respuesta.
3. No; solo se registra para comparar.
4. No. Se corrige la ingesta de datos.

### Ideas para llevarte

- Un modelo puede fallar sin lanzar ningún error.
- PSI mira distribuciones; no mide aciertos.
- Con muchos datos, un p-valor chico puede describir un cambio irrelevante.
- Toda alerta necesita una acción y un responsable.
- Guardá la versión anterior para poder volver.

## 📖 Definiciones y características

**Deployment**
: Proceso de exponer un modelo entrenado como servicio consumible (REST, batch, edge). Incluye serialización del artefacto (`joblib`, `pickle`, ONNX), versionado y contenedorización.

**Concept drift**
: La relación entre `X` e `y` cambia con el tiempo. Ejemplo: hábitos de compra post-pandemia. Es una causa de *model drift* (caída de la performance), que se detecta midiendo accuracy/AUC sobre una ventana móvil con labels reales (cuando llegan).

**Data drift (covariate shift)**
: La distribución de los *inputs* `X` cambia, aunque la relación `X→y` siga estable. Se detecta sin necesidad de labels — comparás la distribución de cada feature en producción vs. la del set de entrenamiento (PSI, KS).

**Retraining trigger**
: Regla que decide cuándo reentrenar. Tres familias: (a) calendario fijo (cada N días), (b) drift detectado (PSI > 0.25), (c) caída de KPI de negocio (conversion baja > X%).

**A/B test**
: Dos versiones del modelo sirven tráfico en paralelo (e.g. 50/50). Se compara KPI de negocio con significancia estadística. Requiere volumen.

**Shadow deploy**
: El modelo nuevo recibe los mismos requests que el viejo pero **sus predicciones no se devuelven al usuario** — se loguean para comparar. Cero riesgo, ideal para validar en datos reales antes del switch.

**Model card**
: Documento estandarizado que describe modelo, uso previsto, métricas (overall + por subgrupo), datos, limitaciones y consideraciones éticas. Formalizado por Mitchell et al. (2019).

**Governance**
: Conjunto de políticas: quién aprueba un deploy, cómo se versiona el modelo, cómo se hace rollback, qué se loguea para auditoría. Equivalente del "code review" para modelos.

## 📂 Dataset / recursos

Sintético: dos snapshots de un dataset tabular (mes 1 y mes 6) para simular drift. Para la Model Card, usá como plantilla las nueve secciones de la clase 060.

## 🧪 Ejercicios

**1.** **Serializar y cargar.** Entrená un `RandomForestClassifier` sobre Titanic. Guardalo con `joblib.dump`. Cargalo en otro notebook y verificá que predice idéntico.

**2.** **Detectar data drift con PSI.** Calculá Population Stability Index entre dos snapshots de la feature `edad`. Interpretá: PSI < 0.1 estable, 0.1-0.25 leve, > 0.25 drift significativo.

**3.** **KS-test para drift.** Aplicá `scipy.stats.ks_2samp` a la feature `monto` entre snapshot1 y snapshot2. ¿p-valor < 0.05?

**4.** **Simular shadow deploy.** Tenés modelo A (viejo) y B (nuevo). Pasá 1000 requests por ambos, logueá las predicciones y reportá tasa de desacuerdo.

**5.** **Redactar una Model Card.** Tomá tu mejor modelo de la Parte 1 hasta ahora y completá una model card con las nueve secciones de la clase 060. Incluí al menos una métrica desagregada por subgrupo.

## 📝 Homework verificable

Notebook que: (a) entrene un clasificador, (b) lo serialice con `joblib`, (c) simule un mes de tráfico productivo con una feature drifteada, (d) calcule PSI por feature, (e) dispare una alerta si PSI > 0.25, (f) entregue un archivo `MODEL_CARD.md` completo en la carpeta del homework.

**Criterio de aceptación:** El notebook detecta el drift inyectado artificialmente. La Model Card tiene las nueve secciones con valores reales (no placeholders), incluye al menos una métrica por subgrupo y declara explícitamente un *out-of-scope use*.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| El modelo cargado con `joblib.load` predice distinto al original | Cambió la versión de sklearn entre `dump` y `load`. **Fix**: pinear versiones en `requirements.txt` y guardar la versión usada dentro del propio artefacto (metadata). |
| Reentreno cada semana "por las dudas" y el modelo empeora | Retraining sin trigger real introduce ruido y reentrena sobre cohortes no representativas. **Fix**: definí trigger por PSI o por caída de KPI, no por calendario ciego. |
| PSI da siempre 0 o `inf` | División por cero cuando un bin queda vacío. **Fix**: sumá un epsilon pequeño (`1e-6`) a cada bin antes de calcular el log. |
| El A/B test "no da significativo" después de 2 días | Volumen insuficiente. **Fix**: hacé power analysis *antes* de lanzar y respetá el tamaño muestral mínimo. Si no llegás, usá shadow deploy. |
| Model card con métrica única "accuracy = 0.92" | Oculta sesgos por subgrupo y no dice para qué *no* sirve. **Fix**: desagregá métricas por al menos un factor relevante y completá la sección *out-of-scope uses*. |

## ❓ Preguntas frecuentes

**❓ ¿Cada cuánto hay que reentrenar?**

No hay número mágico. Si el dominio es estable (físico, industrial), meses o años. Si es comportamiento humano online (e-commerce, fraude), semanas o incluso días. Lo correcto es **dejar que el trigger lo decida** (PSI, caída de KPI), no el calendario.

**❓ ¿Diferencia práctica entre shadow deploy y canary?**

**Shadow**: el modelo nuevo predice pero sus predicciones *no se devuelven al usuario* — cero riesgo, solo comparás. **Canary**: el modelo nuevo *sí* sirve tráfico real, pero a un % chico (1-5%) — bajo riesgo pero no nulo. Shadow para validar, canary para liberar gradualmente.

**❓ ¿Model card o documentación técnica clásica?**

Las dos. La doc técnica (README, API reference) es para desarrolladores. La model card es para **stakeholders no técnicos**: producto, legal, compliance, auditoría. Si tu modelo cae bajo EU AI Act, la model card no es opcional.

**❓ ¿`pickle` o `joblib` o ONNX?**

`joblib` para sklearn (más eficiente con arrays NumPy grandes que `pickle` puro). `pickle` para objetos Python genéricos. **ONNX** cuando necesitás portabilidad cross-language (servir un modelo Python desde un backend en C# o Java).

**❓ ¿PSI o KS-test?**

**PSI** es más interpretable para negocio (umbrales 0.1 / 0.25 son estándar de la industria de scoring crediticio) y opera sobre features categóricas/binneadas. **KS-test** es estadísticamente más riguroso para features continuas y devuelve p-valor. En la práctica, equipos serios reportan ambas.

## 🔗 Referencias

- Géron, **cap. 2** § *Launch, Monitor, and Maintain Your System*.
- Mitchell et al. (2019). [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993). FAT* 2019.
- Gebru et al. (2018). [*Datasheets for Datasets*](https://arxiv.org/abs/1803.09010).
- [HuggingFace Model Cards guide](https://huggingface.co/docs/hub/model-cards).
- [Google `model-card-toolkit`](https://github.com/tensorflow/model-card-toolkit).
- [EU AI Act — documentación técnica (Anexo IV)](https://artificialintelligenceact.eu/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-059-launch-monitoreo-y-mantenimiento-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-059-launch-monitoreo-y-mantenimiento-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 060 — Model Cards y Responsible ML](../060-model-cards-y-responsible-ml/README.md)
