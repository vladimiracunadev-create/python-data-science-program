# Clase 207 — Testing de modelos: invariance + behavioral tests

> Parte: **4 — MLOps** · Fuente: Ribeiro et al., [*Beyond Accuracy: Behavioral Testing of NLP Models with CheckList*](https://aclanthology.org/2020.acl-main.442/) (ACL 2020, best paper) + Huyen **cap. 9** + [Deepchecks docs](https://docs.deepchecks.com/). ⏱️ Duración estimada: **80 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Ir más allá de "accuracy en hold-out": tests que verifican que el modelo se comporta **como debería** en casos específicos. Tres familias: **invariance tests** ("misma predicción si reemplazo Juan por María"), **directional tests** ("si subo el ingreso, la proba de aprobar el préstamo no debe bajar"), **minimum functionality tests** ("predicción correcta sobre casos canónicos hand-crafted").

Cierra la Parte 4: con esto, el modelo en producción tiene **6 capas de protección** (data tests, model tests, monitoring, shadow, canary, rollback).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Implementar **invariance tests** (perturbaciones que NO deben cambiar la predicción): swap de nombres protegidos, sinónimos, ruido pequeño.
- Implementar **directional tests** (perturbaciones que deben cambiar la predicción en una dirección esperada): subir ingreso → menos riesgo crediticio.
- Crear **minimum functionality test sets** (MFT): casos hand-crafted que cubren cada feature/segmento crítico.
- Integrar tests de modelo en `pytest` y correrlos en CI antes de promover (gate de Clase 197).
- Usar **Deepchecks** o **CheckList** para suites pre-armados (especialmente NLP).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Accuracy ≠ corrección — los 3 tipos de test | Modelo "bueno" puede tener bugs sistemáticos. |
| 2 | Invariance tests | Detecta sesgos (mismo CV con nombre cambia decisión). |
| 3 | Directional tests | Detecta inconsistencias (más experiencia → menor probabilidad de hire). |
| 4 | MFT (Minimum Functionality) | Casos triviales que un humano resuelve sin pensar. |
| 5 | Slice-based testing | Performance por subgrupo, no solo overall. |
| 6 | Integración con CI | Tests verdes ≠ gate, requerir explícitamente. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| MFT | Casos obvios que el modelo tiene que acertar. |
| Invarianza (INV) | Un cambio irrelevante no debe cambiar la salida. |
| Direccional (DIR) | Un cambio con sentido conocido no debe mover la salida al revés. |
| Slice | Subgrupo de datos que se evalúa por separado. |
| Tasa de falla | Proporción de casos que incumplen la expectativa. |

**Recorrido de la lección:** el problema → los tres tests a mano → un modelo con un defecto → el atajo que no sirve → pytest y CI → diagnóstico → práctica.

### El problema

Un 90 % de accuracy no dice **cuáles** son el 10 % de errores. Pueden concentrarse en un grupo, o el modelo puede reaccionar a algo que no debería. El promedio no lo muestra.

Un examen de manejo no se aprueba con un puntaje promedio: se verifica que frenes en rojo, aunque todo lo demás salga bien.

![Los tres tipos de test de comportamiento: casos mínimos, invarianza y direccional](img/tres-tests.svg)

### A mano

Un puntaje de crédito de ejemplo: `p = ingreso/100 − deuda/100 + (0,1 si el nombre es "Juan")`.

- **MFT:** con ingreso 90 y deuda 5 debe dar alto: `p` vale al menos 0,85.
- **INV:** con ingreso 80 y deuda 15, Juan obtiene 0,75 y María 0,65. Si se aprueba desde 0,70, la decisión cambia: la prueba falla.
- **DIR:** subir el ingreso de 60 a 70 no debe bajar `p`. Sube 0,10: pasa.

En INV y DIR no hace falta conocer la respuesta correcta: se compara el modelo **consigo mismo**.

### Un modelo con un defecto sembrado

Generamos préstamos donde la etiqueta histórica perjudicaba a un grupo, y además hay una variable `zona` muy asociada a ese grupo.

```python
import numpy as np
from sklearn.linear_model import LogisticRegression

rng = np.random.default_rng(5)
n = 4000
grupo = (rng.random(n) < 0.15).astype(float)                    # 15% minoría
ingreso = rng.normal(50, 10, n)
deuda = rng.normal(20, 5, n)
zona = np.where(rng.random(n) < 0.9, grupo, 1 - grupo)          # proxy del grupo
logit = (ingreso - 50) / 5 - (deuda - 20) / 5 - 1.5 * grupo     # sesgo histórico
y = (logit + rng.logistic(0, 1, n) > 0).astype(int)

X = np.c_[ingreso, deuda, grupo, zona]
modelo = LogisticRegression(max_iter=2000).fit(X[:3000], y[:3000])
X_test, y_test = X[3000:], y[3000:]
print("accuracy global:", round(modelo.score(X_test, y_test), 3))
```

Ahora los tres tests. Cada uno cambia **una sola cosa**.

```python
mft = np.array([[80, 10, 0, 0], [80, 10, 1, 1], [25, 35, 0, 0], [25, 35, 1, 1]])
print("MFT:", modelo.predict(mft).tolist(), "esperado [1, 1, 0, 0]")

otro = X_test.copy()
otro[:, 2] = 1 - otro[:, 2]                      # solo cambia el grupo
cambian = modelo.predict(X_test) != modelo.predict(otro)
print("INV decisiones que cambian:", float(cambian.mean()))

mas_ingreso = X_test.copy()
mas_ingreso[:, 0] += 5
bajan = modelo.predict_proba(mas_ingreso)[:, 1] < modelo.predict_proba(X_test)[:, 1]
print("DIR violaciones:", float(bajan.mean()))
```

El MFT pasa y la dirección del ingreso es correcta, pero cambiar el grupo altera una parte de las decisiones: hay un defecto que la accuracy no mostraba.

### El atajo que no arregla nada

Probemos quitar la columna `grupo` y comparar cuánto se aprueba en cada grupo.

```python
sin_grupo = LogisticRegression(max_iter=2000).fit(X[:3000][:, [0, 1, 3]], y[:3000])
for g in (0, 1):
    m = X_test[:, 2] == g
    con = modelo.predict(X_test[m])
    sin = sin_grupo.predict(X_test[m][:, [0, 1, 3]])
    print(f"grupo {g}: n={m.sum()} aprueba con={con.mean():.3f} sin={sin.mean():.3f}")
```

El modelo sin `grupo` pasa trivialmente la invarianza, porque esa columna no existe para él. Sin embargo, sigue aprobando menos a la minoría: `zona` hace de **proxy**. Cambiar solo un atributo detecta su uso directo; para los usos indirectos hay que comparar resultados por slice y revisar asociaciones entre variables.

![Tasa de aprobación por grupo con y sin la columna de grupo](img/slices.svg)

Una diferencia de aprobación tampoco prueba por sí sola una injusticia: es una señal que se analiza con las métricas de la clase 224 y con conocimiento del dominio. Informá siempre `n`: un slice con diez filas casi no dice nada.

### Pytest y CI

Cada expectativa es una función con un umbral decidido de antemano.

```python
def test_ingreso_no_perjudica():
    assert not bajan.any()

def test_casos_minimos():
    assert modelo.predict(mft).tolist() == [1, 1, 0, 0]

test_ingreso_no_perjudica()
test_casos_minimos()
print("2 tests pasan")
```

En un repositorio se ejecutan con `pytest`, como paso obligatorio del flujo de la clase 197:

```text
pytest tests/test_model_behavior.py
```

CheckList y Deepchecks ofrecen generadores y suites armadas; no están instalados acá.

### Diagnóstico, cuándo usarlo y qué sigue

- **Falla la invarianza:** confirmá que la perturbación sea realista y cambie una sola cosa.
- **Falla la dirección:** quizá la relación no es monótona y la expectativa estaba mal.
- **Todo pasa siempre:** las perturbaciones son demasiado suaves; sumá errores reales de producción.

Usá estos tests para riesgos concretos; no reemplazan el test set ni el monitoreo. Con esto cierra la Parte 4. La **clase 208** abre la ingeniería de datos: cómo se construyen los pipelines que alimentan todo lo anterior.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Cambian de decisión 3 de 200 pares. ¿Tasa de falla?
2. ¿Qué test usás para "una reseña obviamente negativa se clasifica como negativa"?
3. ¿Quitar un atributo sensible garantiza trato igual?
4. ¿Por qué DIR no necesita etiquetas?

**Respuestas**

1. 1,5 %.
2. MFT.
3. No: pueden quedar proxies.
4. Porque compara dos salidas del mismo modelo.

### Ideas para llevarte

- El promedio esconde fallas sistemáticas.
- MFT, INV y DIR preguntan cosas distintas.
- Pasar la invarianza directa no descarta proxies.
- Los umbrales se fijan antes de mirar el resultado.
- Cada error real de producción puede volverse un test.

## 📖 Definiciones y características

- **Invariance test (INV)**: `assert model(x) == model(perturb(x))`. La perturbación es una transformación que no debería cambiar la predicción. Ej: cambiar nombre, agregar puntuación, sinónimos.
- **Directional Expectation test (DIR)**: `assert sign(model(x_modified) - model(x)) == expected_direction`. Ej: si aumento `income`, `P(default)` debe **bajar** o quedar igual — nunca subir.
- **Minimum Functionality Test (MFT)**: un set chico de ejemplos hand-crafted etiquetados manualmente. El modelo DEBE acertar todos. Ej: "Pésimo servicio" → negativo en un sentiment classifier.
- **Slice-based testing**: medir métrica por sub-grupo (gender, age, country) y reportar el peor caso, no el promedio. El promedio esconde regresiones en minorías.
- **CheckList** (Ribeiro et al.): framework + paper que estandarizó los 3 tipos de test (INV/DIR/MFT) para NLP. Acabó ganando best paper en ACL 2020.
- **Deepchecks**: librería Python con suites pre-armados para tabular, vision, NLP. Detecta data leakage, train-test drift, performance bias.
- **Adversarial testing**: variante de invariance — perturbaciones pequeñas adversarialmente diseñadas que rompen el modelo. `cleverhans`, `foolbox` para deep learning.

## 📂 Dataset / recursos

- **Tabular**: Adult Income (UCI) con `gender` como atributo sensible.
- **NLP**: subset de IMDb reviews para sentiment.
- Librerías: `deepchecks>=0.18`, `checklist`, `pytest`, `pandas`.

## 🧪 Ejercicios

1. **MFT tabular**: para un modelo de crédito sobre Adult, hand-craft 20 casos: 10 obvios "should approve" (educación alta, `capital-gain` alto, jornada completa) y 10 obvios "should reject" (poca educación, edad joven, pocas horas, sin `capital-gain`). Asseré con `pytest` que el modelo acierta los 20.
2. **Invariance — gender swap**: tomá 500 registros, cambiá `gender M ↔ F`, dejá el resto igual. Mediá `accuracy(predictions_original == predictions_swapped)`. Si <99%: el modelo usa gender de forma directa. Este swap no detecta proxies (para eso, ejercicio 4 y correlaciones). En Adult la columna se llama `sex`.
3. **Directional — income up**: para los mismos 500, multiplicá `hours-per-week` o `capital-gain` × 1.5 (en Adult el ingreso es el target, no una feature). La proba predicha de `>50K` debería subir (o quedar igual) en >95% de los casos. Si baja en muchos: bug.
4. **Slice-based**: calculá accuracy por slice (gender × race × age_bucket). Reportá top 5 worst slices. Si el peor slice tiene accuracy 0.55 y el promedio 0.85: tenés un problema de fairness invisible en métricas agregadas.
5. **Pytest gate**: empaquetá los 4 tests anteriores en `tests/test_model_behavior.py`. Hacelo correr en GitHub Actions (Clase 197) como `required check`. Si tests rojos: PR no se mergea.

## 📝 Homework verificable

Repo con:

1. `tests/test_model_behavior.py` con ≥4 tests: 1 MFT, 1 INV, 1 DIR, 1 slice-based.
2. CI workflow que corre `pytest tests/test_model_behavior.py` después de cada training.
3. `deepchecks` full suite ejecutado, reporte HTML guardado.
4. Reporte por slice (markdown) con métricas en `gender`, `race`, `age_bucket` y bottom-5 worst slices identificados.
5. Documentación de **3 bugs reales encontrados** por estos tests durante el desarrollo (puede ser bug fixed; lo importante es demostrar que los tests sirven).

**Criterio de aceptación**: si en una iteración futuro alguien cambia el modelo y un test rompe (ej. gender swap accuracy cae de 0.99 a 0.85), el CI falla y el PR no se mergea sin discusión explícita.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Gender swap test pasa pero hay diferencias por género | El modelo puede estar usando un **proxy** (ocupación, código postal), que el swap de una columna no mueve. **Fix**: comparar por slice, investigar la asociación gender-feature, considerar quitar la feature o aplicar fairness constraints. |
| MFT pasa pero el modelo rinde mal en producción | El MFT está sesgado al subset que vos imaginás. **Fix**: expandir MFT con casos descubiertos en producción (error analysis). |
| Slice-based: el worst slice tiene `n=12` y métrica `0.5` | Sample size insuficiente para sacar conclusiones. **Fix**: requerir `n >= 50` por slice, y reportar CI de Wilson o bootstrap. |
| Tests behavioral pasan todos siempre | Probablemente las perturbaciones son triviales. **Fix**: revisar que las perturbaciones sean realistas (un domain expert debería validar). |
| Directional test falla "raro" | Quizás la relación NO es monótona — ej: ingreso vs probabilidad de default puede tener U-shape. **Fix**: revisar asunción antes de declararla bug. |
| CI lento por tests | Si `pytest` tarda 20 min, nadie los corre localmente. **Fix**: cachear el modelo entre tests (fixture `scope='session'`), paralelizar con `pytest-xdist`. |

## ❓ Preguntas frecuentes

**❓ ¿Esto reemplaza al test set normal?**

No, lo complementa. **Hold-out test set** mide **performance estadística** sobre distribución similar a training. **Behavioral tests** miden **correctness** sobre casos importantes hand-crafted. Necesitás ambos.

**❓ ¿Cuántos behavioral tests son suficientes?**

CheckList paper sugiere 1 MFT + 1 INV + 1 DIR por **capability** del modelo. En tabular: por cada feature crítica. En NLP: por cada fenómeno linguístico. Empezá con 10-20 tests bien diseñados, no con 1000 mediocres.

**❓ ¿Esto es lo mismo que fairness testing?**

Hay overlap. Fairness suele ser un subset de invariance tests (perturbar atributos protegidos) + slice-based (medir disparidad). Pero behavioral tests también cubren directional/MFT que no son sobre fairness directamente.

**❓ ¿Deepchecks o escribir tests propios?**

Deepchecks ofrece checks pre-armados (data leakage, integrity, performance bias) que cubren casos genéricos. Para tu **dominio específico** (correctness de negocio), escribís tests custom. Usar ambos.

**❓ ¿Cómo manejo tests probabilísticos (no determinísticos)?**

(1) Fijar seeds. (2) Para tests aproximados: `assert metric > 0.99` (no `== 1.0`). (3) Bootstrap CI para asseré `lower_bound > threshold`.

**❓ ¿Y modelos LLM?**

Aplican igual los 3 tipos:
- **MFT**: prompts canónicos con respuestas esperadas exactas/reguladas.
- **INV**: paráfrasis del mismo prompt no debería cambiar el output dramáticamente.
- **DIR**: agregar "be brief" al prompt debería acortar output.

Frameworks: `promptfoo`, `LangSmith`, `Phoenix` (Arize).

## 🔗 Referencias

- Ribeiro, M. et al. *Beyond Accuracy: Behavioral Testing of NLP Models with CheckList* (ACL 2020) — el paper que estableció el vocabulario.
- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 9** — *Continual Learning and Test in Production*.
- [Deepchecks docs](https://docs.deepchecks.com/) — suites para tabular/vision/NLP.
- [CheckList GitHub](https://github.com/marcotcr/checklist) — framework de Ribeiro.
- [promptfoo](https://www.promptfoo.dev/) / [LangSmith](https://www.langchain.com/langsmith) — equivalente para LLMs.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-207-testing-de-modelos-invariance-behavioral-tests-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-207-testing-de-modelos-invariance-behavioral-tests-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 208 — Pipelines ETL/ELT con Airflow](../../parte-5-ingenieria-de-datos/208-pipelines-etl-elt-con-airflow/README.md)

> 🎉 **Fin de la Parte 4 — MLOps**. Tenés ahora 6 capas de protección para modelos en producción: data tests (206), model tests (207), monitoring (202), shadow (204), canary (204), rollback (204). El próximo módulo (Parte 5) entra a **ingeniería de datos** — qué pasa antes de que la data llegue al modelo.
