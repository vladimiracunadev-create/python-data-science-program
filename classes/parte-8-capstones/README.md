# Parte 8 — Capstones — Proyectos Integradores

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏮️ Parte anterior](../parte-7-etica-fairness-privacidad/README.md)

**4 clases** · proyectos largos · ~4–6 semanas · ✅ **completada (junio 2026)**

**Fuente principal:** Síntesis — el estudiante demuestra dominio integrando todo lo aprendido en tres proyectos completos y un portafolio público.

---

## 🎯 ¿De qué trata esta parte?

La parte final del programa, donde no se aprende contenido nuevo: se **integra todo** en tres proyectos end-to-end y un portafolio público en GitHub Pages. Cada capstone cubre un dominio distinto (tabular, NLP/series, visión) para forzar al estudiante a demostrar versatilidad, y todos los proyectos deben llegar hasta el **deployment** (API, dashboard, app) — no se aceptan notebooks aislados.

El capstone final (la clase 232) no es código sino **comunicación**: armar un portafolio público navegable, una presentación de 10 minutos por proyecto y un README técnico que un reclutador o colega pueda entender. Es el entregable que se usa para buscar trabajo o para evaluar el programa entero.

## 🧩 Problemas que resuelve

- Demostrar que se puede llevar un problema desde dataset crudo hasta sistema en producción sin asistencia.
- Integrar las tres partes técnicas duras del programa: ML clásico (P1), DL (P2) y MLOps (P4).
- Comunicar resultados técnicos a audiencias no técnicas.
- Construir un portafolio público creíble para postular a trabajos de data scientist / ML engineer.

## 🎓 Resultados de aprendizaje

Al finalizar esta parte, el estudiante podrá:

- Tres proyectos completos publicados en GitHub con README, demo desplegada y documentación reproducible.
- Un portafolio público en GitHub Pages que sirva como CV técnico.
- Tres presentaciones de 10 minutos (una por capstone) listas para entrevistas.

## 🧭 Antes de empezar

**¿Qué es esto, en una frase?** Un capstone es un proyecto completo que integra lo aprendido y termina en algo que otra persona puede usar y revisar.

Pensá en un modelo que anticipa qué clientes se van a ir. Un notebook con una buena cifra no alcanza: hay que explicar el problema, preparar los datos sin pasos manuales, servir la predicción y contar sus límites. La parte responde: **si podés construirlo de punta a punta**, **si otro puede reproducirlo** y **si sabés explicarlo**.

**Vocabulario mínimo**

| Término | Significado | En el ejemplo |
|---|---|---|
| End-to-end | Desde los datos crudos hasta algo utilizable | De la tabla de clientes a una API |
| Baseline | Solución simple contra la que se compara | Regresión logística |
| Tracking | Registro de cada experimento | Parámetros y métricas en MLflow |
| API | Puerta por la que otro programa pide predicciones | `/predict` |
| Model Card | Ficha de uso, métricas y límites | Para qué clientes no sirve |
| Demo | Versión que se puede probar | Un dashboard |
| Portafolio | Sitio que reúne tus proyectos | GitHub Pages |

**Qué conviene traer:** las partes anteriores, en especial [Parte 1](../parte-1-machine-learning-clasico/README.md), [Parte 2](../parte-2-deep-learning/README.md), [Parte 4](../parte-4-mlops/README.md) y [Parte 7](../parte-7-etica-fairness-privacidad/README.md). Reservá tiempo: las duraciones indicadas en cada clase son una guía de trabajo guiado.

### El ciclo de un capstone

![Ciclo: problema, datos y modelo, despliegue y comunicación](img/ciclo.svg)

Conviene recorrerlo primero con una versión mínima y después mejorar. Así los problemas de integración aparecen temprano.

### Qué demuestra cada entrega

![Mapa de tipos de datos y entregas](img/mapa-capstones.svg)

Los tres proyectos cambian de tipo de dato; el método de trabajo se repite.

## 🗺️ Recorrido clase por clase

![Los bloques de la Parte 8 y sus clases](img/recorrido.svg)

Los bloques están en orden de dependencia. En cada clase se indica **qué pregunta responde**.

### Bloque 1 · Proyecto tabular

El recorrido completo sobre datos en forma de tabla.

| Clase | Qué vas a entender |
|---|---|
| [**229** Capstone 1: tabular](229-capstone-1-problema-tabular-end-to-end-eda-modelo-api-dashboard/README.md) | ¿Podés llevar una tabla hasta un servicio? Exploración, pipeline, tuning con registro, API, dashboard, Model Card y CI. |

### Bloque 2 · Texto o series de tiempo

Se elige una rama según el interés.

| Clase | Qué vas a entender |
|---|---|
| [**230** Capstone 2: NLP o series](230-capstone-2-nlp-o-series-de-tiempo-end-to-end/README.md) | ¿Podés evaluar con honestidad en otro dominio? Clasificar o consultar texto, o pronosticar respetando el orden temporal, con endpoint y control de drift. |

### Bloque 3 · Visión

Se parte de un modelo ya entrenado y se adapta.

| Clase | Qué vas a entender |
|---|---|
| [**231** Capstone 3: visión](231-capstone-3-vision-por-computadora-con-transfer-learning/README.md) | ¿Cómo aprovechar un modelo preentrenado? Transfer learning, aumento de imágenes, métricas por clase, exportación y API. |

### Bloque 4 · Portafolio

Un proyecto que nadie entiende no muestra tu trabajo.

| Clase | Qué vas a entender |
|---|---|
| [**232** Portafolio y presentación](232-portafolio-publico-en-github-pages-y-presentacion/README.md) | ¿Cómo lo muestro? Sitio en GitHub Pages, README por proyecto, demos, blog, presentación y CV. |

### Cómo saber que podés avanzar

- Alguien puede clonar cada proyecto y ejecutarlo siguiendo solo el README.
- Cada modelo se compara contra un baseline con una métrica justificada.
- Hay una demo o un endpoint que funciona, no solo notebooks.
- Cada proyecto declara sus límites y riesgos.
- Contás cada proyecto en 10 minutos: problema, datos, enfoque, resultado y compromisos.

## 📚 Índice de clases (4)

- [229 — Capstone 1: problema tabular end-to-end (EDA, modelo, API, dashboard)](229-capstone-1-problema-tabular-end-to-end-eda-modelo-api-dashboard/README.md)
- [230 — Capstone 2: NLP o series de tiempo end-to-end](230-capstone-2-nlp-o-series-de-tiempo-end-to-end/README.md)
- [231 — Capstone 3: visión por computadora con transfer learning](231-capstone-3-vision-por-computadora-con-transfer-learning/README.md)
- [232 — Portafolio público en GitHub Pages y presentación](232-portafolio-publico-en-github-pages-y-presentacion/README.md)

## 📥 Material descargable — parte completa

Materiales consolidados con TODAS las clases de esta parte (útiles para revisar offline o imprimir el bloque entero):

- 📄 [Guía PDF — parte completa](../../docs/pdfs/parts/parte-8-capstones-completa.pdf) — todas las clases concatenadas con headings demoteados.
- 🎞️ [Presentación PPTX — parte completa](../../docs/presentaciones/parts/parte-8-capstones-completa.pptx) — portada + TOC + slides de cada clase.

---

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏮️ Parte anterior](../parte-7-etica-fairness-privacidad/README.md)
