# Clase 223 — Tipos de sesgo algorítmico y orígenes

> Parte: **7 — Ética, Fairness y Privacidad** · Fuente: Suresh & Guttag, [*A Framework for Understanding Sources of Harm throughout the ML Life Cycle*](https://arxiv.org/abs/1901.10002) (EAAMO 2021) + Barocas, Hardt, Narayanan, [*Fairness and Machine Learning*](https://fairmlbook.org/) (2023), **caps. 1-2**. ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Aprender a **nombrar y diagnosticar** el origen del sesgo en un sistema ML antes de intentar mitigarlo. Un modelo "sesgado" no es un bug: es el resultado de decisiones tomadas en cada fase del life cycle (recolección, medición, modelado, evaluación, despliegue). Si no sabemos **dónde** entró el sesgo, no podemos elegir la mitigación correcta.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Distinguir los **6 tipos** del framework Suresh-Guttag: **histórico, representación, medición, agregación, evaluación, despliegue**.
- Identificar el origen probable de un sesgo dado evidencia empírica (gap de accuracy entre subgrupos, drift, proxy-target gap).
- Reproducir el patrón de **Gender Shades** (Buolamwini & Gebru 2018): accuracy alta global, accuracy baja en subgrupo minoritario.
- Reconocer **Simpson's paradox** y por qué un modelo único puede ser peor que un modelo por subgrupo.
- Justificar por qué **fairness no es solo un problema del modelo** — empieza en la definición de la tarea.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Sesgo histórico | El dato es "correcto" pero refleja un mundo injusto. COMPAS, Amazon Hiring 2018. |
| 2 | Sesgo de representación | Subgrupos sub-muestreados → modelo aprende mal sobre ellos (Gender Shades). |
| 3 | Sesgo de medición | El proxy ≠ el target real (re-arresto ≠ recidiva; calificación docente ≠ aprendizaje). |
| 4 | Sesgo de agregación | Un modelo único asume que todos los subgrupos comparten distribución (Simpson). |
| 5 | Sesgo de evaluación | El benchmark de test no representa la población de despliegue. |
| 6 | Sesgo de despliegue | El modelo se usa fuera del contexto en que se entrenó (population shift). |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Sesgo algorítmico | Diferencia sistemática en cómo un sistema trata o acierta según el grupo, y que causa un daño. |
| Atributo sensible | Característica como sexo, edad u origen sobre la que querés auditar. |
| Proxy | Variable que representa a otra: el código postal puede delatar el origen. |
| Etiqueta (`y`) | Lo que el modelo aprende a predecir; no siempre coincide con lo que te importa. |
| Subgrupo | Parte de la población que mirás por separado. |

**Recorrido de la lección:** el problema → la intuición → las etapas → un ejemplo a mano → código → diagnóstico.

### 1. El problema

Un modelo puede tener un buen promedio y fallar mucho en un grupo. Antes de arreglarlo hay que saber **dónde** entró el problema: si está en las etiquetas, juntar más filas no lo corrige; si faltan filas de un grupo, cambiar de algoritmo tampoco suele alcanzar.

### 2. La intuición

Pensá en un profesor que prepara un examen mirando solo a los alumnos del turno mañana. No tiene mala intención, pero sus ejemplos, horarios y referencias le sirven a ese turno. El promedio del curso puede verse aceptable porque la mayoría es de la mañana, mientras el turno noche queda mal evaluado.

### 3. Las etapas donde entra

![Etapas del ciclo de vida: mundo, muestra, etiquetas, modelo, evaluación y despliegue, cada una con su tipo de sesgo](img/ciclo-de-vida.svg)

Esta clase trabaja con seis tipos. El artículo de Suresh y Guttag describe además un **sesgo de aprendizaje** (decisiones de modelado, como la función objetivo, que amplifican diferencias entre grupos), así que no tomes la lista de seis como cerrada.

| Pregunta de diagnóstico | Tipo que sospechás |
|---|---|
| ¿El mundo medido ya era desigual? | Histórico |
| ¿Hay pocas filas de un grupo? | Representación |
| ¿La etiqueta es un sustituto de lo que querés? | Medición |
| ¿La relación entre `x` e `y` cambia según el grupo? | Agregación |
| ¿El test se parece a la población real? | Evaluación |
| ¿Se usa para otra cosa o en otro lugar? | Despliegue |

Un mismo sistema puede acumular varios. Anotá la evidencia de cada respuesta, no solo un sí o un no.

### 4. Un ejemplo a mano

Un test tiene 90 personas del grupo A y 10 del grupo B. El modelo acierta 87 en A y 5 en B.

1. Accuracy en A: `87 / 90 = 0.967`.
2. Accuracy en B: `5 / 10 = 0.500`.
3. Accuracy global: `(87 + 5) / 100 = 0.920`.

El 0.920 es un promedio ponderado: `0.9·0.967 + 0.1·0.500`. El grupo pequeño pesa tan poco que su resultado, igual al de tirar una moneda, casi no se nota.

### 5. Código: representación y agregación juntas

Generamos datos sintéticos donde el historial ayuda a pagar en el grupo A y juega **al revés** en B. El modelo no recibe el grupo. Achicamos B en el train y medimos siempre sobre el mismo test balanceado.

```python
import numpy as np
from sklearn.linear_model import LogisticRegression

def prestamos(n_a, n_b, seed):
    rng = np.random.default_rng(seed)
    g = np.r_[np.zeros(n_a, int), np.ones(n_b, int)]          # 0 = grupo A, 1 = grupo B
    ingreso = rng.normal(0, 1, len(g))
    historial = rng.normal(0, 1, len(g))
    # en B el historial se relaciona AL REVÉS con el pago: P(y|x) cambia
    signo = np.where(g == 0, 1.0, -1.0)
    y = (ingreso + 1.5 * signo * historial + rng.normal(0, 0.5, len(g)) > 0).astype(int)
    return np.c_[ingreso, historial], y, g

Xte, yte, gte = prestamos(5000, 5000, seed=1)                 # test balanceado
for n_b in (4000, 1000, 100):
    Xtr, ytr, _ = prestamos(4000, n_b, seed=0)
    ok = LogisticRegression().fit(Xtr, ytr).predict(Xte) == yte
    parte = n_b / (4000 + n_b)
    print(f"B es {parte:.1%} del train | global {ok.mean():.3f} | A {ok[gte == 0].mean():.3f} | B {ok[gte == 1].mean():.3f}")
```

| B en el train | Global | A | B |
|---|---|---|---|
| 50.0% | 0.680 | 0.688 | 0.673 |
| 20.0% | 0.672 | 0.891 | 0.453 |
| 2.4% | 0.654 | 0.920 | 0.389 |

![Barras de accuracy por grupo: al reducir B en el train, A sube y B cae](img/representacion.svg)

Dos lecturas. Con mitad y mitad, ambos grupos quedan mediocres: un solo modelo lineal sin el grupo no puede seguir dos relaciones opuestas (**agregación**). Al achicar B, el modelo se inclina por la mayoría (**representación**), y en B queda por debajo del azar. Como el test es balanceado, el global se mueve poco y esconde el cambio.

Ahora un modelo por grupo, con los mismos datos de entrenamiento del caso de 20%:

```python
Xtr, ytr, gtr = prestamos(4000, 1000, seed=0)
for grupo, nombre in enumerate("AB"):
    propio = LogisticRegression().fit(Xtr[gtr == grupo], ytr[gtr == grupo])
    acc = propio.score(Xte[gte == grupo], yte[gte == grupo])
    print(f"modelo propio de {nombre}: {acc:.3f}")
```

Salen 0.919 en A y 0.914 en B. El problema no era que B fuera difícil: era forzar una sola regla. Un modelo único con términos de interacción `grupo × variable` es otra forma de permitirlo. Ambas opciones usan el atributo sensible al decidir, y eso puede estar restringido según el dominio y la jurisdicción: consultalo antes.

**Qué no muestra este ejemplo:** acá las etiquetas son correctas. Con sesgo histórico o de medición, la accuracy contra esas mismas etiquetas puede verse excelente y el daño seguir intacto.

### 6. Diagnóstico y límites

- Reportá cada métrica **por grupo**, con la cantidad de filas al lado. Con 10 filas, un solo acierto mueve la accuracy 10 puntos.
- Mirá cruces (por ejemplo sexo y tono de piel juntos): un promedio por separado puede ocultar el peor caso.
- Compará las proporciones de tu train y de tu test con las de la población donde se va a usar.
- Preguntá cómo se produjo la etiqueta antes de tocar el modelo.
- Quitar la columna sensible no alcanza si otras columnas la reconstruyen; probá predecir el grupo a partir de las demás.

Este diagnóstico sirve para cualquier modelo que afecte personas. No sirve como certificado de justicia: no encontrar diferencias en los grupos que miraste no prueba nada sobre los que no miraste.

**Puente:** ya sabés dónde buscar. En la clase 224 vas a ponerle números a las diferencias en las **decisiones**.

### Practicá antes de los ejercicios

1. **Un modelo de salud usa el gasto médico como etiqueta de necesidad. ¿Qué sesgo sospechás?**
   Respuesta: de medición. El gasto es un proxy y depende del acceso a la atención.
2. **En el ejemplo a mano, ¿cuál sería el global si A y B pesaran igual?**
   Respuesta: `(0.967 + 0.500) / 2`, cerca de 0.73.
3. **¿Juntar más filas de B arregla el modelo único de este código?**
   Respuesta: no del todo. Con 50% de B ambos grupos quedan cerca de 0.68, porque las relaciones se oponen.
4. **¿Por qué conviene conservar el atributo sensible aunque no sea una entrada?**
   Respuesta: porque sin él no podés medir diferencias. Conservarlo exige base legal y control de acceso.

### Ideas para llevarte

- Un promedio global puede esconder un grupo con resultados pésimos.
- Primero ubicá la etapa donde nace el sesgo; después elegí la mitigación.
- Representación y agregación se parecen en los síntomas, pero no en el arreglo.
- Con etiquetas sesgadas, una métrica alta no tranquiliza.

## 📖 Definiciones y características

- **Sesgo histórico**: la realidad social que se midió ya era injusta. *El dato es preciso, pero codifica desigualdad.* Ej.: Amazon entrenó su hiring tool con 10 años de CVs (~mayoría hombres en tech) → penalizaba la palabra "women's" en CVs.
- **Sesgo de representación**: el dataset bajo-representa un subgrupo. *No es que el modelo sea injusto: nunca vio suficientes ejemplos.* Ej.: Gender Shades observó que benchmarks como IJB-A (79.6% de piel clara) estaban desbalanceados y, evaluando clasificadores comerciales sobre un benchmark balanceado propio, reportó errores de hasta 34.7% en mujeres de piel oscura frente a un máximo de 0.8% en hombres de piel clara (Buolamwini & Gebru, 2018).
- **Sesgo de medición (proxy bias)**: el `y` que medimos no es el `y` que queremos. *Recidiva* (queremos predecir) ≠ *re-arresto* (lo que medimos) — el arresto depende del policing, que ya está sesgado.
- **Sesgo de agregación**: un modelo único asume una única función óptima `f(x) → y` para toda la población. Si los subgrupos tienen distintas `P(y | x)`, el modelo único es peor que **k modelos por subgrupo** (instancia del *Simpson's paradox*).
- **Sesgo de evaluación**: el test set no representa la población objetivo. Ej.: evaluar un detector de melanoma sobre un benchmark 90% piel clara y reportar "97% accuracy".
- **Sesgo de despliegue**: el modelo se aplica a una distribución distinta a la de entrenamiento (covariate shift, label shift) — o a un contexto socio-técnico donde su salida significa otra cosa. Un score que era "una sugerencia para el juez" se vuelve "la decisión".
- **Framework Suresh-Guttag (2021)**: mapea los 6 sesgos a las fases del ML life cycle (data collection → preparation → modeling → evaluation → deployment). Cada fase introduce su propio harm; mitigar en la fase equivocada no funciona.
- **Harm allocacional vs representacional** (Barocas et al., cap. 1): el sistema deniega recursos (préstamo, libertad bajo fianza) **vs** refuerza estereotipos (autocomplete de Google asocia "CEO" con foto de hombre).

## 📂 Dataset / recursos

- **Dataset**: sintético (préstamos con sesgo histórico inyectado). Auto-generado en el notebook con `numpy` seed 42.
- Librerías: `numpy`, `pandas`, `scikit-learn`. Sin descargas externas.

## 🧪 Ejercicios

1. **Sesgo histórico**: generar un dataset de préstamos donde `P(aprobado | grupo=A) = 0.70` y `P(aprobado | grupo=B) = 0.30` por razones históricas (no por capacidad de pago). Entrenar `LogisticRegression` sin la feature `grupo` y mostrar que el modelo igual reproduce el gap vía proxies (código postal, ingreso, etc.).
2. **Selection rate disparity**: calcular `P(ŷ=1 | grupo=A)` vs `P(ŷ=1 | grupo=B)` — la métrica más simple de **demographic parity** (Clase 224).
3. **Sesgo de representación (Gender Shades)**: re-muestrear el dataset al 10% del grupo B. Reportar accuracy global vs accuracy por subgrupo. Mostrar el patrón "97% global, 60% en B".
4. **Sesgo de medición**: definir `y_proxy = y_true XOR ruido_correlacionado_con_grupo`. Entrenar sobre `y_proxy`. Mostrar que el modelo aprende el patrón del **ruido**, no del target real.
5. **Sesgo de agregación (Simpson)**: comparar AUC de **un modelo único** vs **un modelo por subgrupo**. Mostrar que el modelo único es subóptimo en ambos subgrupos.

## 📝 Homework verificable

Notebook con:

1. Reproducir el patrón Gender Shades sobre un dataset tabular (sintético o UCI Adult con `sex` y `race`).
2. Calcular **gap de accuracy** entre subgrupos para 3 niveles de sub-muestreo del grupo minoritario (50%, 20%, 5%).
3. Aplicar el framework Suresh-Guttag a un caso real (COMPAS, Amazon Hiring, o un modelo del trabajo) — escribir 1 párrafo por cada uno de los 6 tipos: ¿está presente? evidencia.
4. Implementar Simpson's paradox: dataset donde la correlación global es opuesta a la correlación intra-grupo.
5. Discutir: ¿qué mitigación corresponde a cada tipo? (representación → re-sampling; medición → re-definir target; agregación → modelo por subgrupo).

**Criterio de aceptación**: el alumno identifica los 6 tipos en al menos un caso real con evidencia cuantitativa, y propone una mitigación específica por tipo (no genérica "más datos").

## ⚠️ Errores comunes

| Síntoma | Causa y cómo arreglar |
|---|---|
| "Saqué la variable sensible y el modelo sigue siendo sesgado" | **Fairness through unawareness** no funciona — hay proxies (ZIP, nombre, escuela). **Fix**: medir disparidad sobre la variable sensible aunque no la uses como input. |
| Accuracy global alta pero el cliente reporta errores en un subgrupo | Sesgo de representación o evaluación. **Fix**: stratified metrics — reportar accuracy/AUC **por subgrupo** siempre, no solo global. |
| El modelo es "objetivo, solo aprendió del dato" | El dato no es neutro — refleja decisiones históricas (sesgo histórico). **Fix**: cuestionar el dataset antes que el modelo. |
| "Agregamos más datos del grupo minoritario y empeoró" | Probablemente sesgo de medición — el `y` para ese grupo es ruidoso (ej. arrestos en zonas más patrulladas). **Fix**: auditar el proceso de labeling. |
| Modelo único performa peor que k modelos por subgrupo | Sesgo de agregación. **Fix**: modelo por subgrupo **o** features de interacción `grupo × features`. |
| Modelo cae en producción pero pasó test | Sesgo de evaluación/despliegue. **Fix**: test set representativo de **deployment**, no del train; monitoreo continuo. |

## ❓ Preguntas frecuentes

**❓ ¿Por qué no simplemente sacar la variable sensible (sex, race)?**

Eso es **fairness through unawareness** y casi nunca funciona. Las features que sí usás (ZIP, nombre, historial crediticio, escuela) son **proxies** correlacionados. Quitar la variable sensible te impide **medir** el sesgo pero no lo elimina. Lo que sí se hace: usar la variable sensible para **auditar** disparidades, no como input del modelo.

**❓ ¿Sesgo histórico vs sesgo de representación — cuál es la diferencia?**

Histórico = el dato es preciso pero el mundo medido era injusto (mujeres ganan menos → modelo de salarios predice salarios más bajos para mujeres). Representación = el dato no representa bien a un subgrupo (pocas caras oscuras en ImageNet → mala accuracy ahí). El primero requiere reescribir el target o el objetivo; el segundo, recolectar/re-muestrear.

**❓ ¿Simpson's paradox es realmente común en ML?**

Sí, especialmente en datasets con subgrupos heterogéneos (Berkeley admissions 1973 es el clásico). Si tu accuracy global mejora pero la accuracy por subgrupo empeora, es Simpson. Por eso **siempre** se reporta métrica stratificada.

**❓ ¿Esto se resuelve con un algoritmo de fairness?**

No solo. Los algoritmos (re-weighting, adversarial debiasing) atacan principalmente representación y agregación. El sesgo histórico y de medición requieren **decisiones humanas**: ¿qué estamos prediciendo? ¿es el target correcto? Ningún optimizador resuelve "el target estaba mal definido".

**❓ ¿Cómo encaja todo esto con Clases 224 (métricas) y 225-227 (mitigación)?**

223 = **diagnóstico** (qué tipo de sesgo y dónde nace). 224 = **medición cuantitativa** (demographic parity, equalized odds, calibration). La mitigación puede ser de pre-, in- o post-procesamiento (la clase 224 muestra umbrales por grupo); 225-227 tratan privacidad y regulación. El orden importa: sin diagnóstico, la mitigación es a ciegas.

## 🔗 Referencias

- Suresh, H., Guttag, J. [*A Framework for Understanding Sources of Harm throughout the ML Life Cycle*](https://arxiv.org/abs/1901.10002) (EAAMO 2021) — el framework canónico de los 6 tipos.
- Buolamwini, J., Gebru, T. [*Gender Shades: Intersectional Accuracy Disparities in Commercial Gender Classification*](http://proceedings.mlr.press/v81/buolamwini18a.html) (FAT* 2018) — el paper que disparó la auditoría algorítmica.
- Barocas, S., Hardt, M., Narayanan, A. [*Fairness and Machine Learning: Limitations and Opportunities*](https://fairmlbook.org/) (MIT Press, 2023) — caps. 1-2 (libre online).
- Mehrabi, N. et al. [*A Survey on Bias and Fairness in Machine Learning*](https://arxiv.org/abs/1908.09635) (ACM Computing Surveys, 2021).
- Angwin, J. et al. [*Machine Bias*](https://www.propublica.org/article/machine-bias-risk-assessments-in-criminal-sentencing) (ProPublica, 2016) — la investigación sobre COMPAS.
- Dastin, J. [*Amazon scraps secret AI recruiting tool that showed bias against women*](https://www.reuters.com/article/idUSKCN1MK0AG/) (Reuters, 2018).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-223-tipos-de-sesgo-algoritmico-y-origenes-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-223-tipos-de-sesgo-algoritmico-y-origenes-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 224 — Métricas de fairness: demographic parity, equalized odds, calibration](../224-metricas-de-fairness-demographic-parity-equalized-odds-calibration/README.md)
