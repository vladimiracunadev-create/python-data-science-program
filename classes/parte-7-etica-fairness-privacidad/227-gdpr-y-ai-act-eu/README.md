# Clase 227 — GDPR y AI Act (EU)

> Parte: **7 — Ética, Fairness y Privacidad** · Fuente: [Reglamento UE 2016/679 (GDPR)](https://eur-lex.europa.eu/eli/reg/2016/679/oj) + [Reglamento UE 2024/1689 (AI Act)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj). ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Entender qué exige la regulación europea a un sistema de ML que toca datos personales o decisiones automatizadas. **GDPR** (en vigor desde 25-may-2018) regula el **dato**: bases legales, derechos del titular, DPIA. **AI Act** (Reglamento UE 2024/1689, escalonado 2024-2027) regula el **sistema de IA** por nivel de riesgo: prohibido / alto / limitado / mínimo. Aterrizamos ambas normas en un **mini-toolkit programático** que un equipo de datos puede ejecutar antes de poner un modelo en producción.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Identificar la **base legal del Art. 6 GDPR** aplicable a un tratamiento (consentimiento, contrato, interés legítimo, etc.) y distinguir las **categorías especiales del Art. 9** (salud, biometría, raza).
- Implementar los derechos del titular más comunes: **acceso, rectificación, supresión (Art. 17 — derecho al olvido) y portabilidad**.
- Reconocer cuándo el Art. 22 GDPR (decisiones automatizadas con efectos significativos) exige **supervisión humana** y combinarlo con el Art. 14 del AI Act.
- Clasificar un caso de uso de IA en el **nivel de riesgo del AI Act** (prohibido, alto — Anexo III, limitado, mínimo) y listar las obligaciones que aplican.
- Generar una **model card** mínima y un **checklist DPIA** programático como artefactos de compliance.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Bases legales (Art. 6) y categorías especiales (Art. 9) GDPR | Sin base legal válida, el tratamiento es ilícito de origen — el modelo entero queda contaminado. |
| 2 | Derechos del titular (acceso, supresión, portabilidad, Art. 22) | El "derecho al olvido" obliga a poder **borrar a un usuario** de tus tablas y artefactos. |
| 3 | DPIA (Art. 35) — Data Protection Impact Assessment | Obligatoria para alto riesgo (perfilado masivo, biometría, vulnerables). |
| 4 | AI Act: pirámide de riesgo | Prohibido → alto → limitado → mínimo. Define qué papeleo, qué CE-marking, qué multa. |
| 5 | Sistemas de alto riesgo (Anexo III) | CV-screening, crédito, biometría, educación, infraestructura crítica → gestión de riesgos + supervisión humana + registros. |
| 6 | GPAI y modelos fundacionales | Transparencia + resumen de datos de entrenamiento; "systemic risk" si >10²⁵ FLOPs. |

## 🧠 Explicación paso a paso

### Antes de empezar

Esta sección es didáctica y **no es asesoramiento legal**. Las fechas, plazos, montos y listas de esta clase deben confirmarse en el texto vigente publicado en EUR-Lex, porque las normas pueden modificarse.

| Palabra | En una frase |
|---|---|
| Dato personal | Información sobre una persona identificada o identificable. |
| Responsable | Quien decide para qué y cómo se tratan los datos. |
| Encargado | Quien los trata por cuenta del responsable. |
| Base legal | El motivo admitido por la norma que permite el tratamiento. |
| DPIA | Evaluación previa de riesgos para las personas. |
| Proveedor / responsable del despliegue | Roles del AI Act: quien ofrece el sistema y quien lo usa bajo su autoridad. |

**Recorrido de la lección:** el problema → la intuición → preguntas en orden → un caso → triaje en código → supresión → límites.

### 1. El problema

Un modelo con buena métrica puede no ser utilizable: quizá no había base para usar los datos, nadie puede atender el pedido de una persona o el uso previsto tiene obligaciones especiales. Descubrirlo al final es caro.

### 2. La intuición

Pensá en abrir un restaurante. Unas reglas se ocupan de los **ingredientes** (qué podés usar y cómo cuidarlo) y otras de los **riesgos del servicio**. De forma aproximada, GDPR mira el tratamiento de datos personales y el AI Act mira los sistemas y modelos de IA. Pueden aplicar las dos a la vez, y también otras normas del sector.

### 3. Preguntas en orden

1. ¿Qué querés lograr y quién resulta afectado?
2. ¿Hay datos personales? ¿Alguno de categoría especial?
3. ¿Cuál es la finalidad y cuál la base legal? Se decide antes de tratar.
4. ¿Necesitás todos esos campos y por cuánto tiempo?
5. ¿Hay decisiones basadas solo en tratamiento automatizado con efectos significativos?
6. ¿En qué categoría del AI Act podría caer, y qué rol tenés?
7. ¿Quién revisa, con qué autoridad y cómo reclama la persona?

![Esquema de niveles de riesgo del AI Act: prohibido, alto, transparencia y resto](img/niveles-de-riesgo.svg)

La pirámide es una simplificación. Las obligaciones de transparencia pueden sumarse a las de alto riesgo, los modelos de propósito general tienen reglas propias y un uso listado en el Anexo III puede tener condiciones y excepciones.

Sobre decisiones automatizadas: el artículo 22 de GDPR admite excepciones (contrato, autorización legal, consentimiento explícito), con salvaguardas; la intervención humana se exige expresamente para las de contrato y consentimiento. Una persona que aprueba todo sin poder cambiar nada no es una revisión significativa.

### 4. Un caso recorrido

Un equipo quiere ordenar currículos.

| Pregunta | Anotación del equipo | Pendiente de verificar |
|---|---|---|
| Datos | Historial laboral y contacto | Inferencias sobre categorías especiales |
| Minimización | La foto no hace falta: no se recoge | Proxies en texto libre |
| Base legal | Propuesta, a validar | Con asesoría legal |
| AI Act | Empleo: candidato a alto riesgo | Anexo III y artículos asociados |
| Supervisión | Una persona puede revertir | Que tenga tiempo y criterio |

El resultado es una lista de preguntas con responsable, no un sello de "cumple".

### 5. Un triaje en código

```python
# Triaje DIDÁCTICO: no reemplaza leer la norma ni consultar a un especialista
ORDEN = [
    ("prohibido", {"puntuacion_social", "scraping_facial_indiscriminado"}),
    ("alto", {"seleccion_de_cv", "scoring_crediticio", "admision_educativa"}),
    ("limitado (transparencia)", {"chatbot", "contenido_sintetico"}),
]

def triaje(usos):
    for nivel, lista in ORDEN:               # de más a menos restrictivo
        if set(usos) & lista:
            return nivel
    return "revisar: sin coincidencias"

for caso in (["chatbot"], ["chatbot", "seleccion_de_cv"], ["videojuego"]):
    print(caso, "->", triaje(caso))
```

Con varios usos gana el más restrictivo: el chatbot que además selecciona currículos sale "alto". Lo desconocido devuelve "revisar", **no** "mínimo": no encontrar una palabra en una lista no demuestra que el riesgo sea bajo. El ejercicio 1 pide devolver "mínimo" para un juego; hacelo solo para casos que hayas revisado y listado de forma explícita.

### 6. Un pedido de supresión

Borrar una fila de una tabla no alcanza si la persona sigue en eventos, copias o archivos derivados. Antes de borrar hay que verificar la identidad de quien pide y revisar si existe una excepción que obligue o permita conservar algo: el derecho de supresión no es absoluto.

![Flujo de supresión: pedido, excepciones, propagación y registro](img/supresion.svg)

```python
import hashlib
import hmac

clave = b"clave-de-ejemplo-no-usar"       # en la práctica: en un gestor de secretos
tablas = {
    "clientes": [{"id": 1, "correo": "persona1@example.invalid"}, {"id": 2, "correo": "persona2@example.invalid"}],
    "eventos": [{"id": 1, "accion": "login"}, {"id": 2, "accion": "pago"}, {"id": 1, "accion": "baja"}],
}

def seudonimo(i):
    return hmac.new(clave, str(i).encode(), hashlib.sha256).hexdigest()[:10]

def suprimir(tablas, usuario):
    registro = {"sujeto": seudonimo(usuario), "borradas": {}}
    for nombre, filas in tablas.items():
        quedan = [f for f in filas if f["id"] != usuario]
        registro["borradas"][nombre] = len(filas) - len(quedan)
        tablas[nombre] = quedan
    return registro

print(suprimir(tablas, 1)["borradas"])
print("quedan:", {k: len(v) for k, v in tablas.items()})
```

Se borra 1 fila de clientes y 2 de eventos; queda una en cada tabla. El registro de auditoría no copia el correo: usa un identificador calculado con clave. Eso es **seudonimización**, no anonimización: quien tenga la clave puede volver a vincularlo, así que ese registro sigue necesitando protección y un plazo de conservación. Los datos usan el dominio reservado `.invalid` y no corresponden a nadie.

Este código no cubre backups, proveedores ni modelos entrenados. Qué hacer con un modelo depende del caso; documentá la decisión y consultala.

### 7. Diagnóstico y límites

- Si nadie puede decir dónde está el dato de una persona, falta un inventario.
- Si la finalidad cambió, revisá otra vez base legal, información y riesgos.
- Un hash sin clave de un identificador corto se puede adivinar probando valores.
- Anotá fecha, versión del texto consultado y responsable de cada conclusión.
- Para plazos de respuesta, fechas de aplicación y montos de sanciones, andá a la fuente oficial.

Usá estas listas para preparar la conversación con especialistas, no para reemplazarla.

**Puente:** una revisión necesita saber qué modelo, datos y código se evaluaron. De eso trata la clase 228.

### Practicá antes de los ejercicios

1. **¿Quitar los nombres vuelve anónimo un dataset?**
   Respuesta: no necesariamente; otros campos pueden permitir identificar.
2. **¿Qué responde bien un triaje ante un uso no listado?**
   Respuesta: que requiere revisión.
3. **¿Alcanza un botón de "aprobar" para hablar de supervisión humana?**
   Respuesta: no; la persona necesita información, tiempo y autoridad para cambiar la decisión.
4. **¿El registro seudonimizado queda fuera de GDPR?**
   Respuesta: no; siguen siendo datos personales.

### Ideas para llevarte

- Finalidad y base legal se definen antes de entrenar.
- GDPR y AI Act pueden aplicar juntos.
- Un chequeo automático ordena preguntas; no certifica cumplimiento.
- Fechas y cifras se verifican en la fuente oficial vigente.

## 📖 Definiciones y características

- **Dato personal** (GDPR Art. 4.1): toda información sobre una persona física identificada o identificable — incluye IP, cookie ID, hashes débiles.
- **Categorías especiales** (Art. 9): origen racial, opiniones políticas, religión, datos genéticos, biométricos para identificar, salud, orientación sexual. Requieren base reforzada (consentimiento explícito, interés público en salud, etc.).
- **Base legal Art. 6**: una de seis: (a) consentimiento, (b) contrato, (c) obligación legal, (d) interés vital, (e) interés público, (f) interés legítimo.
- **DPIA** (Art. 35): análisis previo de riesgos para los derechos del titular; obligatorio en perfilado sistemático a gran escala, categorías especiales, vigilancia pública.
- **Decisión automatizada significativa** (Art. 22): el titular tiene derecho a no ser sujeto a una decisión basada **solo** en tratamiento automatizado con efectos jurídicos o significativos — admite excepciones (consentimiento explícito, contrato o ley) con salvaguardas; la intervención humana se exige expresamente en las de contrato y consentimiento.
- **Sistema de IA de alto riesgo** (AI Act Anexo III): biometría, infraestructura crítica, educación, empleo, servicios esenciales (crédito, seguros), aplicación de la ley, migración, justicia. Obligaciones: gestión de riesgos, gobernanza de datos, documentación técnica, registros (logs), transparencia al usuario, **supervisión humana (Art. 14)**, robustez, conformidad CE.
- **GPAI** (General Purpose AI): modelos fundacionales reutilizables. Transparencia + resumen público de datos de entrenamiento; si superan **10²⁵ FLOPs** entran en "systemic risk" con red-teaming y reporte de incidentes.
- **Multas**: GDPR hasta **20 M€ o 4% revenue global**; AI Act hasta **35 M€ o 7%** (prácticas prohibidas).

## 📂 Dataset / recursos

- **Dataset sintético** de decisiones de crédito (1000 filas) con campos personales (`email`, `dni`, `age`, `salary`, `score`, `is_minority`) generado en el notebook con `np.random.default_rng(42)` — sin datos reales.
- Librerías: `numpy`, `pandas`, `scikit-learn`, `re` (regex para PII).

## 🧪 Ejercicios

1. **Clasificador de riesgo AI Act**: `is_high_risk_use_case("CV screening")` → `"alto"`; `"juego móvil de match-3"` → `"mínimo"`. Cubrir los 4 niveles con lookup table basada en Anexo III.
2. **DPIA checklist**: dado `{"sensitive_categories": True, "automated_decisions": True, "scale": "large"}`, listar las obligaciones GDPR aplicables (DPIA, DPO, consentimiento reforzado, etc.).
3. **Right to be forgotten**: implementar `right_to_be_forgotten(df, user_id)` que elimine al usuario y devuelva un **registro de auditoría** con timestamp + columnas afectadas.
4. **Data minimization audit**: detectar columnas que parecen email (`r"[\w\.-]+@[\w\.-]+"`) o DNI (`r"\d{8}[A-Z]"`); sugerir hash o remoción.
5. **Compliance report**: pipeline de scoring de crédito que ejecuta los 7 chequeos del notebook (clasificación de riesgo, DPIA, model card, supervisión humana, minimización, auditoría de PII, registro de borrado) e imprime un reporte único.

## 📝 Homework verificable

Notebook con:

1. Tomar un caso de uso **real propio o público** (ej.: recomendador de empleo, scoring de seguros) y clasificarlo en el AI Act con la función del ejercicio 1.
2. Producir una **model card** completa (intended use, training data summary, performance global y por grupo sensible, limitaciones, fecha, owner).
3. Ejecutar el **DPIA checklist** y listar las obligaciones GDPR aplicables al caso.
4. Implementar el **right to be forgotten** sobre un dataset de >10K filas y verificar que tras la deleción el usuario no aparece en ninguna columna (incluido `model.predict`).
5. Generar un **compliance report Markdown** con todas las secciones (riesgo AI Act, DPIA, model card, PII audit, human-in-the-loop).

**Criterio de aceptación**: el reporte ejecuta sin errores, identifica correctamente el nivel de riesgo del caso, lista al menos 5 obligaciones GDPR justificadas, y demuestra el borrado de un usuario con auditoría.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| "Tengo consentimiento, ya puedo hacer todo" | Consentimiento debe ser **libre, específico, informado, inequívoco y revocable** (Art. 7). Pre-marcado no vale; bundled tampoco. **Fix**: opt-in granular por finalidad. |
| Borrar al usuario de la tabla `users` pero seguir en `logs`, `model_weights`, backups | El derecho al olvido aplica a **todo el ecosistema**, incluidos modelos entrenados con esos datos. **Fix**: catálogo de datos, propagación a derivados, re-entrenar si es viable. |
| "Es solo un prototipo, GDPR no aplica" | GDPR aplica desde el primer dato personal procesado, incluso en dev. **Fix**: sintéticos o anonimizados (k-anonymity) en exploración. |
| Clasificar un CV-screener como "riesgo limitado" | Anexo III lo lista explícitamente como **alto riesgo**. **Fix**: revisar Anexo III antes de auto-clasificar. |
| "Anonimicé los datos" pero quedan IPs y user-agents | Pseudoanonimización ≠ anonimización. Si se puede re-identificar con esfuerzo razonable, sigue siendo dato personal. **Fix**: k-anonymity, differential privacy (Clase 225). |
| Modelo en producción sin **human override** para decisiones de alto impacto | Art. 22 GDPR + Art. 14 AI Act exigen supervisión humana significativa. **Fix**: workflow con revisión humana para scores borderline y derecho de apelación. |

## ❓ Preguntas frecuentes

**❓ Si mi empresa está fuera de la UE, ¿GDPR/AI Act aplican?**

Sí, si tratás datos de **personas en la UE** (GDPR Art. 3, alcance extraterritorial) o si ofrecés un sistema de IA cuyo **output se usa en la UE** (AI Act Art. 2). Es el mismo principio del CCPA / LGPD.

**❓ ¿GDPR me obliga a explicar mi modelo?**

Hay debate. Wachter, Mittelstadt & Floridi (2017) argumentan que el Art. 22 + Recitales 71 garantizan **información significativa sobre la lógica**, no una explicación post-hoc tipo SHAP. En la práctica: documentación de la lógica + derecho a intervención humana + posibilidad de contestar la decisión.

**❓ ¿Qué hago si entreno un LLM con datos scrapeados de internet?**

Riesgo legal real (caso Clearview AI, sancionado por varias autoridades europeas de protección de datos; confirmá los detalles en la fuente oficial). El AI Act prohíbe el scraping indiscriminado de imágenes faciales (Art. 5). Para texto, depende de base legal e intereses; minimizá, documentá fuentes, ofrecé opt-out.

**❓ ¿Cuándo debo registrar un DPO (Data Protection Officer)?**

Obligatorio si: autoridad pública, tratamiento a gran escala de categorías especiales, o monitoreo sistemático a gran escala (Art. 37). Evaluá cada caso: usar ML con datos personales no lo vuelve obligatorio por sí solo.

**❓ ¿Cuándo entran en vigor las obligaciones del AI Act?**

Escalonado. El texto de 2024 fijó prohibiciones desde **feb-2025**, GPAI desde **ago-2025** y alto riesgo desde **ago-2026/2027** según el caso. Después se propuso una modificación ("Digital Omnibus") para aplazar obligaciones de alto riesgo: **confirmá las fechas vigentes en EUR-Lex**.

## 🔗 Referencias

- [Reglamento UE 2016/679 (GDPR) — texto consolidado en EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679/oj).
- [Reglamento UE 2024/1689 (AI Act) — texto consolidado en EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj).
- [European Data Protection Board — guidelines y decisiones](https://www.edpb.europa.eu/).
- [Council of Europe Framework Convention on AI (2024)](https://www.coe.int/en/web/artificial-intelligence/the-framework-convention-on-artificial-intelligence) — primer tratado internacional vinculante sobre IA.
- Wachter, S., Mittelstadt, B., Floridi, L. *Why a Right to Explanation of Automated Decision-Making Does Not Exist in the General Data Protection Regulation* (IDPL, 2017). <https://academic.oup.com/idpl/article/7/2/76/3860948>.
- Mitchell, M. et al. *Model Cards for Model Reporting* (FAT* 2019) — base de la model card que implementamos.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-227-gdpr-y-ai-act-eu-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-227-gdpr-y-ai-act-eu-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 228 — Reproducibilidad: seeds, lock files, versionado de datasets](../228-reproducibilidad-seeds-lock-files-versionado-de-datasets/README.md)
