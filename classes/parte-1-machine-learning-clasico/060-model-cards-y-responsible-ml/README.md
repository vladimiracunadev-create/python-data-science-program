# Clase 060 — Model Cards y Responsible ML

> Parte: **1 — Machine Learning Clásico** · Fuente: Mitchell et al. (2018) *Model Cards for Model Reporting* + EU AI Act + NIST AI RMF. ⏱️ Duración estimada: **70 min**.
> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Aprender a **documentar modelos** para producción y auditoría: el **Model Card** (Mitchell et al. 2018, adoptado por Google y luego por la industria) — ficha estandarizada con: propósito, métricas, limitaciones, distribución de datos, riesgos. Conocer el **EU AI Act** (en vigor desde 2024, con aplicación por etapas), **NIST AI RMF**, y las plantillas modernas (HuggingFace model cards, Datasheets for Datasets).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Escribir un Model Card completo con las 9 secciones de Mitchell et al.
- Distinguir un **Model Card** (sobre el modelo) de un **Datasheet** (sobre el dataset, Gebru et al. 2018).
- Reportar métricas **por subgrupo** (no solo global) — clave en fairness.
- Reconocer los 4 tiers de riesgo del **EU AI Act** (prohibido, alto, transparencia, mínimo).
- Aplicar el **NIST AI RMF** (Map, Measure, Manage, Govern) en un proyecto real.

## 🗺️ Temas

- Secciones de un Model Card: Model Details, Intended Use, Factors, Metrics, Evaluation Data, Training Data, Quant Analyses, Ethical Considerations, Caveats.
- Métricas por subgrupo (sexo, edad, raza, geografía).
- HuggingFace Model Card auto-generation.
- EU AI Act: clasificación de riesgo, obligaciones por tier.
- NIST AI RMF: framework de gestión.
- ISO/IEC 42001 — sistema de gestión de IA.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Model Card | Ficha que dice para qué sirve un modelo, cómo rinde y dónde no usarlo. |
| Subgrupo | Parte de la población que se evalúa por separado. |
| TPR | De los positivos reales, la fracción que el modelo detecta. |
| FPR | De los negativos reales, la fracción marcada como positiva. |
| Fuera de alcance | Usos para los que el modelo no debe emplearse. |

**Recorrido de la lección:** el problema → métricas por grupo a mano → en código → armar la ficha → el marco legal → práctica.

### El problema y la intuición

Un archivo con un modelo no dice con qué datos se entrenó, para qué se pensó ni a quién le falla. Quien lo reciba va a suponer. La Model Card cumple el papel del prospecto de un medicamento: indicación, dosis estudiada, contraindicaciones y efectos conocidos.

### Por qué un promedio no alcanza

Supongamos 1.000 personas: 900 del grupo A y 100 del grupo B. El modelo acierta 90 % en A y 50 % en B. Los aciertos son `810 + 50 = 860`, es decir **86 % global**. El número suena bien y, para B, el modelo acierta como una moneda.

### El cálculo en código

Datos sintéticos: B es minoría y su señal es mucho más ruidosa.

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(7)
n = 6000
grupo = rng.choice(["A", "B"], n, p=[0.85, 0.15])
senal = rng.normal(0, 1, n)
ruido = rng.normal(0, np.where(grupo == "A", 0.6, 1.8))       # B: señal menos fiable
y = (senal + ruido + np.where(grupo == "B", -0.5, 0) > 0).astype(int)

X_tr, X_te, y_tr, y_te, _, g_te = train_test_split(
    senal.reshape(-1, 1), y, grupo, test_size=0.4, stratify=grupo, random_state=0)
modelo = LogisticRegression().fit(X_tr, y_tr)                 # no recibe el grupo
pred = modelo.predict(X_te)

filas = {}
for nombre in ["todos", "A", "B"]:
    m = np.ones(len(y_te), bool) if nombre == "todos" else g_te == nombre
    tn, fp, fn, tp = confusion_matrix(y_te[m], pred[m]).ravel()
    filas[nombre] = (int(m.sum()), float((tp + tn) / m.sum()),
                     float(tp / (tp + fn)), float(fp / (fp + tn)))
    print(nombre, filas[nombre][0], [round(v, 3) for v in filas[nombre][1:]])
```

![Barras de accuracy, TPR y FPR para el total y para los grupos A y B](img/subgrupos.svg)

La accuracy global es 0.806. En A es 0.834 y en B, 0.649. Además B tiene una FPR de 0.366 contra 0.145 en A. El modelo **no recibió** la columna de grupo y aun así rinde distinto: quitar el atributo sensible no garantiza equidad.

Antes de concluir, mirá el tamaño: B tiene 362 casos en test. Con grupos chicos, un porcentaje puede moverse mucho por azar; informá siempre `n` y, si podés, un intervalo. Y una brecha no dice por sí sola cuál es la causa ni la corrección: distintos criterios de equidad pueden ser incompatibles entre sí.

### Convertir los números en una ficha

El código genera las partes medibles. El propósito y los límites los tiene que escribir una persona.

```python
tabla = "| Grupo | n | accuracy | TPR | FPR |\n|---|---|---|---|---|\n" + "\n".join(
    f"| {k} | {v[0]} | {v[1]:.3f} | {v[2]:.3f} | {v[3]:.3f} |" for k, v in filas.items())
contenido = {
    "Model details": "Regresión logística, versión 1.0, una sola variable.",
    "Intended use": "Demostración docente. Fuera de alcance: decisiones sobre personas.",
    "Factors": "Grupo A y grupo B (sintéticos).",
    "Metrics": "Accuracy, TPR y FPR con umbral 0.5.",
    "Evaluation data": f"{len(y_te)} filas sintéticas apartadas.",
    "Training data": f"{len(y_tr)} filas sintéticas; B es minoría.",
    "Quantitative analyses": tabla,
    "Ethical considerations": "Más falsos positivos en B. Revisar antes de cualquier uso.",
    "Caveats and recommendations": "Sin intervalos de confianza ni validación externa.",
}
ficha = "# Model Card\n\n" + "\n\n".join(f"## {s}\n{t}" for s, t in contenido.items())
print(len(contenido), "secciones")
print(tabla)
```

Tener los nueve títulos es fácil; lo que da valor es que cada uno responda algo concreto. "Usar para predicciones" no sirve. "Ordenar casos para revisión humana; no rechazar solicitudes de forma automática" sí.

**Model Card y Datasheet** no son lo mismo: la primera describe el modelo; el segundo, cómo se recolectaron y componen los datos.

### Dónde entra la regulación

![Cuatro niveles de riesgo del EU AI Act, de práctica prohibida a riesgo mínimo](img/niveles-riesgo.svg)

El EU AI Act entró en vigor en agosto de 2024 y sus obligaciones se aplican **por etapas**; hubo propuestas para cambiar plazos, así que verificá el texto vigente. El nivel depende del **uso previsto**, no del algoritmo: una regresión logística que decide créditos pesa más que una red que recomienda películas.

La norma exige documentación técnica para sistemas de alto riesgo; una Model Card ayuda, pero no la reemplaza ni demuestra cumplimiento. Las multas máximas varían según la infracción: el tope de 35 millones de euros o 7 % de la facturación mundial corresponde a las prácticas prohibidas. Nada de esto es asesoramiento legal.

El **NIST AI RMF** es voluntario y organiza el trabajo en cuatro funciones: Govern, Map, Measure y Manage.

### Diagnóstico, cuándo usarla y qué sigue

- **No podés completar "Intended use":** todavía no está definido el problema.
- **No hay datos por grupo:** declaralo como limitación; no inventes ni deduzcas atributos sensibles sin base legal.
- **Cambió el modelo o los datos:** actualizá la versión y las métricas.
- En un experimento personal alcanza una ficha breve; si afecta a personas, necesita revisión de quienes conocen el dominio y la ley.

La **clase 061** ubica esta documentación dentro del proceso completo, CRISP-DM.

### Practicá antes de los ejercicios

1. Hay 80 positivos reales y se detectan 60. ¿TPR?
2. ¿Sacar la columna sensible elimina las diferencias?
3. ¿Qué describe un Datasheet?
4. Accuracy global alta y FPR muy distinta entre grupos: ¿qué informás?

**Respuestas**

1. `60 / 80 = 0.75`.
2. No necesariamente; en el ejemplo la columna nunca entró y la brecha existe.
3. El dataset: origen, composición, recolección y usos.
4. Las dos cosas, con `n` por grupo, y el riesgo en las consideraciones éticas.

### Ideas para llevarte

- Una ficha dice también dónde **no** usar el modelo.
- El promedio puede tapar al grupo peor atendido.
- Cada métrica va con su `n` y su umbral.
- El riesgo regulatorio depende del uso.
- Documentar no corrige el problema: lo hace visible.

## 📖 Definiciones y características

- **Model Card**: ficha estructurada que documenta un modelo para terceros.
- **Datasheet for Datasets**: equivalente para datasets — origen, sesgos, demográficos.
- **EU AI Act**: regulación europea (en vigor desde agosto de 2024, aplicación por etapas). Multas de hasta 35M€ o 7 % de la facturación mundial para prácticas prohibidas.
- **High-risk AI**: sistemas en empleo, crédito, educación, justicia, infraestructura. Requieren conformity assessment.
- **GPAI (General-Purpose AI)**: LLMs y similares — obligaciones de transparencia adicionales.
- **NIST AI RMF**: framework voluntario US, ampliamente adoptado.

## 📂 Dataset / recursos

- Modelo del proyecto end-to-end (clases 054 a 056).
- Plantilla HuggingFace: <https://huggingface.co/docs/hub/model-cards>.
- Librerías: `model-card-toolkit` (Google).

## 🧪 Ejercicios

1. **Model Card básico**: para un Random Forest entrenado en California Housing, llenar las 9 secciones. Salvar como `MODEL_CARD.md` junto al modelo.
2. **Subgroup metrics**: para un clasificador de credit-g, reportar accuracy y FPR por `sex` y `age_group`. Identificar disparidades.
3. **Risk classification (EU AI Act)**: para 5 use cases (recomendación de películas, score crediticio, recurso humano selection, marketing email, detector de spam), clasificar el tier.
4. **HuggingFace Card**: usar el template de HF; subirla a un repo público si tenés modelo en Hub.
5. **NIST RMF**: para un proyecto propio, llenar las 4 categorías (Map: contexto, Measure: métricas, Manage: mitigaciones, Govern: ownership).

## 📝 Homework verificable

Model Card completo para el proyecto end-to-end (clases 054 a 056):

1. Las 9 secciones de Mitchell et al. llenadas con datos reales.
2. Métricas por al menos 2 subgrupos demográficos.
3. Sección "Ethical Considerations" con ≥ 3 riesgos identificados y mitigaciones.
4. Sección "Caveats and Recommendations" con limitaciones de validez.

**Criterio de aceptación**: un revisor externo puede entender propósito, performance, riesgos y cómo usarlo apropiadamente sin acceso al código.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Model Card que solo reporta accuracy global | Esconde disparidades de subgrupo. **Fix**: tabla por subgrupos. |
| "Intended use" vago ("for predictions") | Inútil. **Fix**: especificar exactamente qué decisiones puede informar y cuáles NO. |
| Omitir "Out-of-scope use cases" | No avisás al usuario. **Fix**: explícito ("NO usar para decisiones de crédito legal"). |
| Métricas en test, no en producción real | Distribution shift no documentado. **Fix**: monitoring post-deploy. |
| Asumir EU AI Act no aplica | Aplica si el modelo se usa en UE, **independiente del país de origen**. |

## ❓ Preguntas frecuentes

**❓ ¿Model Card obligatorio?**

Por ley: depende de jurisdicción y caso de uso (el EU AI Act exige documentación técnica para high-risk; una Model Card ayuda pero no la reemplaza). Como buena práctica: siempre.

**❓ ¿Qué pasa si mi modelo es high-risk EU AI Act?**

Obligaciones: conformity assessment, registro en base UE, documentación técnica, supervisión humana, robustez. Las multas dependen de la infracción; el tope de 7 % corresponde a prácticas prohibidas.

**❓ ¿Model Cards en producción industrial?**

Sí. Google, Meta, Microsoft, OpenAI, Anthropic — publican documentación de modelos (Model Cards o fichas similares). En HuggingFace Hub la ficha es la práctica habitual.

**❓ ¿Datasheet for Datasets equivalente?**

Sí, Gebru et al. (2018). Documenta origen, demográficos, sesgos del dataset. HuggingFace tiene Dataset Cards.

**❓ ¿Y ISO 42001?**

Sistema de gestión de IA (publicado dic 2023). Certificación auditable. Análogo a ISO 27001 para seguridad.

## 🔗 Referencias

- Mitchell, M., et al. (2018), *Model Cards for Model Reporting*, FAT* 2019.
- Gebru, T., et al. (2018), *Datasheets for Datasets*, CACM 2021.
- EU AI Act texto completo: <https://artificialintelligenceact.eu/>.
- NIST AI Risk Management Framework: <https://www.nist.gov/itl/ai-risk-management-framework>.
- HuggingFace Model Cards: <https://huggingface.co/docs/hub/model-cards>.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-060-model-cards-y-responsible-ml-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-060-model-cards-y-responsible-ml-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 061 — CRISP-DM como framework metodológico](../061-crisp-dm-como-framework-metodologico/README.md)
