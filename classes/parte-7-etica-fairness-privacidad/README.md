# Parte 7 — Ética, Fairness y Privacidad

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏮️ Parte anterior](../parte-6-sistemas-de-recomendacion/README.md) · [⏭️ Parte siguiente](../parte-8-capstones/README.md)

**6 clases** · ~2 semanas · ✅ **completada (junio 2026)**

**Fuente principal:** **Barocas / Hardt / Narayanan** ([*Fairness and Machine Learning*](https://fairmlbook.org/)) — el texto de referencia académico para fairness algorítmica. Complementan: Suresh & Guttag 2021 (taxonomía de sesgos), Dwork & Roth 2014 (privacidad diferencial), McMahan et al. 2017 (federated learning), Reglamentos UE 2016/679 (GDPR) y 2024/1689 (AI Act), Pineau et al. 2021 + Mitchell et al. 2019 (reproducibilidad / model cards).

---

## 🎯 ¿De qué trata esta parte?

La parte que ningún currículo serio puede omitir en 2026: cómo construir sistemas de ML que **no discriminen, no filtren datos personales y sean reproducibles**. Cubre los tipos y orígenes del sesgo algorítmico, las **métricas formales de fairness** (demographic parity, equalized odds, calibration — y por qué son matemáticamente incompatibles entre sí), técnicas modernas como **privacidad diferencial** y **federated learning**, y el marco regulatorio actual (GDPR, AI Act europeo).

Cierra con una clase sobre **reproducibilidad** (seeds, lock files, versionado de datasets) que es prerrequisito de cualquier discusión seria sobre fairness: si no se puede reproducir, no se puede auditar.

## 🧩 Problemas que resuelve

- Identificar los tipos y fuentes de sesgo en un dataset y en un modelo entrenado.
- Medir fairness con las métricas correctas y explicar por qué no se pueden cumplir todas a la vez.
- Aplicar privacidad diferencial básica para publicar estadísticas sin filtrar individuos.
- Entender cuándo federated learning es la solución correcta (y cuándo es overkill).
- Cumplir requisitos básicos de GDPR y AI Act en un proyecto de ML.
- Hacer un experimento reproducible bit-a-bit.

## 🎓 Resultados de aprendizaje

Al finalizar esta parte, el estudiante podrá:

- Auditar un modelo clasificador por demographic parity y equalized odds, y reportar trade-offs.
- Documentar un dataset y un modelo con un datasheet / model card.
- Producir un experimento que cualquiera puede reproducir desde el repo en menos de 30 minutos.

## 🧭 Antes de empezar

**¿Qué es esto, en una frase?** Es comprobar que un sistema de ML no perjudique injustamente a las personas, no exponga sus datos y pueda ser revisado por otros.

Pensá en un modelo que ayuda a decidir créditos. Puede acertar mucho en promedio y aun así rechazar más a buenos pagadores de un grupo. Además usa datos personales y alguien puede pedir que se explique o se repita una decisión. La parte responde: **a quién daña un error**, **qué se filtra de cada persona** y **cómo demostrar lo que se hizo**.

**Vocabulario mínimo**

| Término | Significado | En el ejemplo |
|---|---|---|
| Sesgo | Error sistemático que perjudica a ciertas personas | Menos aprobaciones injustificadas a un grupo |
| Atributo protegido | Característica por la que no se debe discriminar | Sexo o edad |
| Proxy | Columna que delata a otra | Código postal |
| Fairness | Criterio de trato justo, expresado como medida | Comparar aprobaciones por grupo |
| Privacidad diferencial | Ruido calibrado que limita lo que se aprende de un individuo | Publicar un promedio de deuda |
| Dato personal | Información sobre una persona identificada o identificable | El historial de pagos |
| Reproducibilidad | Poder volver a obtener el resultado | Reentrenar y comparar |

**Qué conviene traer:** clasificación, matriz de confusión y calibración ([Parte 1](../parte-1-machine-learning-clasico/README.md)). Para federated learning ayuda conocer el descenso de gradiente ([Parte 2](../parte-2-deep-learning/README.md)).

### El ciclo de una auditoría

![Ciclo: contexto, datos, medición por grupo y mitigación documentada](img/ciclo.svg)

Se empieza por las personas afectadas y no por la métrica. Una cifra buena no vuelve aceptable un uso que no lo es.

### Qué mirar según la preocupación

![Mapa de preocupaciones y temas que las abordan](img/mapa-riesgos.svg)

Son problemas distintos: resolver uno no resuelve los demás. Esta parte es una introducción técnica y no reemplaza asesoría legal.

## 🗺️ Recorrido clase por clase

![Los bloques de la Parte 7 y sus clases](img/recorrido.svg)

Los bloques están en orden de dependencia. En cada clase se indica **qué pregunta responde**.

### Bloque 1 · Sesgo y fairness

Primero se nombra de dónde viene el problema y después se mide.

| Clase | Qué vas a entender |
|---|---|
| [**223** Tipos y orígenes del sesgo](223-tipos-de-sesgo-algoritmico-y-origenes/README.md) | ¿Por dónde entró? Recorre sesgo histórico, de representación, medición, agregación, evaluación y despliegue. |
| [**224** Métricas de fairness](224-metricas-de-fairness-demographic-parity-equalized-odds-calibration/README.md) | ¿Cómo lo mido? Demographic parity, equalized odds y calibración por grupo, y por qué en general no se cumplen todas a la vez. |

### Bloque 2 · Privacidad

Quitar nombres no basta: los datos se pueden cruzar con otras fuentes.

| Clase | Qué vas a entender |
|---|---|
| [**225** Privacidad diferencial](225-privacidad-diferencial-intro/README.md) | ¿Cómo publicar resultados sin delatar a nadie? Se agrega ruido y se administra un presupuesto de privacidad (ε). |
| [**226** Federated learning](226-federated-learning-intro/README.md) | ¿Se puede entrenar sin reunir los datos? Cada cliente entrena localmente y comparte actualizaciones, que también pueden filtrar información. |

### Bloque 3 · Norma y reproducibilidad

Lo que se hizo debe poder justificarse ante terceros.

| Clase | Qué vas a entender |
|---|---|
| [**227** GDPR y AI Act](227-gdpr-y-ai-act-eu/README.md) | ¿Qué exige la regulación europea? Bases legales, derechos de las personas y niveles de riesgo. |
| [**228** Reproducibilidad](228-reproducibilidad-seeds-lock-files-versionado-de-datasets/README.md) | ¿Puedo repetir el resultado? Semillas, lock files, hashes de datos y model cards. |

### Cómo saber que podés avanzar

- Ante un sistema concreto, señalás quién puede resultar perjudicado y por qué fase pudo entrar el sesgo.
- Calculás tasas por grupo y justificás qué criterio de fairness priorizás y qué sacrificás.
- Explicás qué hace ε y por qué anonimizar no es lo mismo que privacidad diferencial.
- Decís qué protege federated learning y qué no.
- Otra persona puede repetir tu experimento a partir del repositorio.

## 📚 Índice de clases (6)

- [223 — Tipos de sesgo algorítmico y orígenes](223-tipos-de-sesgo-algoritmico-y-origenes/README.md)
- [224 — Métricas de fairness: demographic parity, equalized odds, calibration](224-metricas-de-fairness-demographic-parity-equalized-odds-calibration/README.md)
- [225 — Privacidad diferencial (intro)](225-privacidad-diferencial-intro/README.md)
- [226 — Federated learning (intro)](226-federated-learning-intro/README.md)
- [227 — GDPR y AI Act (EU)](227-gdpr-y-ai-act-eu/README.md)
- [228 — Reproducibilidad: seeds, lock files, versionado de datasets](228-reproducibilidad-seeds-lock-files-versionado-de-datasets/README.md)

## 📥 Material descargable — parte completa

Materiales consolidados con TODAS las clases de esta parte (útiles para revisar offline o imprimir el bloque entero):

- 📄 [Guía PDF — parte completa](../../docs/pdfs/parts/parte-7-etica-fairness-privacidad-completa.pdf) — todas las clases concatenadas con headings demoteados.
- 🎞️ [Presentación PPTX — parte completa](../../docs/presentaciones/parts/parte-7-etica-fairness-privacidad-completa.pptx) — portada + TOC + slides de cada clase.

---

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏮️ Parte anterior](../parte-6-sistemas-de-recomendacion/README.md) · [⏭️ Parte siguiente](../parte-8-capstones/README.md)
