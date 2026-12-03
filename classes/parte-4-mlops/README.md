# Parte 4 — MLOps — Modelos en Producción

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏮️ Parte anterior](../parte-3-estadistica-inferencial/README.md) · [⏭️ Parte siguiente](../parte-5-ingenieria-de-datos/README.md)

**14 clases** · ~4–5 semanas · ✅ **completada (junio 2026)**

**Fuente principal:** **Huyen** ([*Designing Machine Learning Systems*](https://www.oreilly.com/library/view/designing-machine-learning/9781098107956/)) — el manual de cabecera para MLOps moderno.

---

## 🎯 ¿De qué trata esta parte?

La parte que convierte un notebook que entrena bien en un **sistema que funciona en producción 24/7**. Cubre versionado (de datos, modelos y experimentos), packaging (Docker), serving (FastAPI, Kubernetes, serverless), monitoreo (data drift, model drift) y los rituales que evitan que el modelo se degrade silenciosamente (reentrenamiento programado, shadow deployment, canary releases).

Incluye una unidad fuerte de **interpretabilidad** (SHAP, LIME, PDP, ICE) porque ningún modelo va a producción sin alguien preguntando "¿por qué dijo eso?", y otra de **testing** (datos con Great Expectations, modelos con tests de invariancia) porque en ML el bug habitual no es un crash sino un drift silencioso.

## 🧩 Problemas que resuelve

- Versionar datasets pesados con DVC y modelos/experimentos con MLflow.
- Empaquetar un modelo entrenado en un contenedor Docker reproducible.
- Servir el modelo como API (FastAPI) y escalar con Kubernetes o serverless.
- Detectar data drift y model drift antes de que el negocio reclame.
- Hacer despliegues seguros (shadow, canary) para evitar romper producción.
- Explicar predicciones individuales y globales con SHAP / LIME / PDP / ICE.
- Validar entradas con Great Expectations antes de que lleguen al modelo.

## 🎓 Resultados de aprendizaje

Al finalizar esta parte, el estudiante podrá:

- Tomar un modelo entrenado y publicarlo como API monitoreada en producción en menos de un día.
- Diseñar un pipeline CI/CD que reentrene y redesplíegue automáticamente cuando llega data nueva.
- Configurar alertas de drift que avisen *antes* de que la métrica de negocio caiga.
- Generar un reporte de interpretabilidad para stakeholders no técnicos.

## 🧭 Antes de empezar

**¿Qué es esto, en una frase?** MLOps es el conjunto de prácticas para que un modelo siga siendo útil y reparable cuando otras personas dependen de él.

Pensá en un modelo que aprueba o rechaza solicitudes de crédito. Entrenarlo en un notebook es el comienzo: después hay que poder reconstruirlo, ofrecerlo como servicio, notar si empieza a fallar y reemplazarlo sin interrumpir a nadie.

**Vocabulario mínimo**

| Término | Significado | En el ejemplo |
|---|---|---|
| Producción | Entorno que usan personas o sistemas reales | Las solicitudes de hoy |
| Artefacto | Archivo que resulta de un proceso | El modelo entrenado |
| Despliegue | Poner una versión a funcionar | Publicar el modelo nuevo |
| Inferencia | Usar el modelo para predecir | Evaluar una solicitud |
| Contenedor | Paquete con la aplicación y sus dependencias | Imagen con modelo y librerías |
| Drift | Cambio en los datos o en su relación con la respuesta | Llegan solicitantes distintos |
| Rollback | Volver a la versión anterior | Restaurar el modelo previo |

**Qué conviene traer:** Python, Git, línea de comandos ([Parte 0](../parte-0-prerrequisitos/README.md)) y haber entrenado y evaluado un modelo ([Parte 1](../parte-1-machine-learning-clasico/README.md)).

### El ciclo de operación

![Ciclo: versionar, probar, desplegar, vigilar y reentrenar](img/ciclo.svg)

Un servicio puede responder sin errores y aun así predecir mal. Por eso se vigilan los datos y las predicciones, no solo que el servidor esté encendido.

### Qué herramienta mirar según el problema

![Mapa que relaciona problemas de operación con herramientas y clases](img/mapa-problemas.svg)

## 🗺️ Recorrido clase por clase

![Los cinco bloques de la Parte 4 y sus clases](img/recorrido.svg)

El orden sigue el camino de un modelo hacia producción. En cada clase se indica **qué pregunta responde**.

### Bloque 1 · Poder repetir lo que hiciste

| Clase | Qué vas a entender |
|---|---|
| [**194** DVC](194-versionado-de-datos-con-dvc/README.md) | ¿Con qué datos entrené? Git guarda un puntero y el archivo pesado vive en un almacenamiento aparte. |
| [**195** MLflow](195-versionado-de-modelos-y-experimentos-con-mlflow/README.md) | ¿Qué prueba dio este resultado? Registro de parámetros, métricas, artefactos y versiones de modelo. |
| [**196** Feature stores](196-feature-stores-feast/README.md) | ¿Ve el modelo en producción las mismas features que al entrenar? Definiciones compartidas con Feast. |

### Bloque 2 · Automatizar y empaquetar

| Clase | Qué vas a entender |
|---|---|
| [**197** CI/CD con GitHub Actions](197-ci-cd-para-ml-con-github-actions/README.md) | ¿Cómo evitar publicar algo peor? Pruebas, entrenamiento y comparación automáticos en cada cambio. |
| [**198** Docker](198-docker-para-empaquetar-modelos/README.md) | ¿Por qué funciona en mi equipo y no en otro? Una imagen fija el entorno de ejecución. |
| [**199** FastAPI](199-apis-con-fastapi-sirviendo-modelos/README.md) | ¿Cómo lo usan otros programas? Una API que valida entradas, predice e informa su estado. |

### Bloque 3 · Atender más demanda

| Clase | Qué vas a entender |
|---|---|
| [**200** Kubernetes](200-kubernetes-para-servir-modelos-a-escala/README.md) | ¿Cómo mantener varias copias y actualizarlas? Despliegues, comprobaciones de salud, recursos y autoescalado. |
| [**201** Serverless](201-serverless-ml-aws-lambda-gcp-cloud-functions/README.md) | ¿Puedo no administrar servidores? Funciones que escalan con la demanda, con costos como el arranque en frío. |

### Bloque 4 · Operar sin sorpresas

| Clase | Qué vas a entender |
|---|---|
| [**202** Monitoreo y drift](202-monitoreo-data-drift-model-drift-alertas/README.md) | ¿Cómo me entero de que algo cambió? Distingue drift de datos, de predicciones y de concepto, y define alertas. |
| [**203** Reentrenamiento](203-reentrenamiento-programado/README.md) | ¿Cuándo y cómo actualizar? Por calendario o por señal, promoviendo solo si el modelo nuevo mejora. |
| [**204** Shadow y canary](204-shadow-deployment-y-canary-releases/README.md) | ¿Cómo probar con tráfico real? Primero sin afectar respuestas y después con una fracción creciente. |

### Bloque 5 · Explicar y probar

| Clase | Qué vas a entender |
|---|---|
| [**205** Interpretabilidad](205-interpretabilidad-shap-lime-pdp-ice/README.md) | ¿Por qué predijo eso? SHAP y LIME para casos; PDP e ICE para ver el efecto de una variable. Explican el modelo, no prueban causalidad. |
| [**206** Pruebas de datos](206-testing-de-datos-great-expectations-deequ/README.md) | ¿Llegó la tabla que esperaba? Reglas sobre columnas, nulos y rangos antes de usar los datos. |
| [**207** Pruebas de modelos](207-testing-de-modelos-invariance-behavioral-tests/README.md) | ¿Se comporta como debe? Invariancia, dirección esperada, casos mínimos y subgrupos. |

### Cómo saber que podés avanzar

- Reconstruís un modelo anterior sabiendo qué código, datos y parámetros usó.
- Empaquetás un modelo y lo consultás a través de una API con entradas validadas.
- Decís qué vigilarías, con qué umbral y qué harías si salta la alerta.
- Explicás la diferencia entre shadow y canary, y cómo volverías atrás.

## 🛡️ Las 6 capas de protección que dejás armadas

Al terminar P4, todo modelo en producción está cubierto por:

1. **Data tests** (206) — validación de cada batch antes de entrar al pipeline.
2. **Model tests** (207) — INV/DIR/MFT/slice tests como gate de CI.
3. **Monitoring** (202) — PSI/KS/Wasserstein + CBPE sobre tráfico real.
4. **Shadow** (204) — challenger predice sin afectar usuarios.
5. **Canary** (204) — rollout 1% → 5% → 25% → 100% con sticky assignment.
6. **Rollback automático** (204) — vuelta al champion ante degradación de guardrails.

## 📚 Índice de clases (14)

- [194 — Versionado de datos con DVC](194-versionado-de-datos-con-dvc/README.md)
- [195 — Versionado de modelos y experimentos con MLflow](195-versionado-de-modelos-y-experimentos-con-mlflow/README.md)
- [196 — Feature stores (Feast)](196-feature-stores-feast/README.md)
- [197 — CI/CD para ML con GitHub Actions](197-ci-cd-para-ml-con-github-actions/README.md)
- [198 — Docker para empaquetar modelos](198-docker-para-empaquetar-modelos/README.md)
- [199 — APIs con FastAPI sirviendo modelos](199-apis-con-fastapi-sirviendo-modelos/README.md)
- [200 — Kubernetes para servir modelos a escala](200-kubernetes-para-servir-modelos-a-escala/README.md)
- [201 — Serverless ML: AWS Lambda, GCP Cloud Functions](201-serverless-ml-aws-lambda-gcp-cloud-functions/README.md)
- [202 — Monitoreo: data drift, model drift, alertas](202-monitoreo-data-drift-model-drift-alertas/README.md)
- [203 — Reentrenamiento programado](203-reentrenamiento-programado/README.md)
- [204 — Shadow deployment y canary releases](204-shadow-deployment-y-canary-releases/README.md)
- [205 — Interpretabilidad: SHAP, LIME, PDP, ICE](205-interpretabilidad-shap-lime-pdp-ice/README.md)
- [206 — Testing de datos: Great Expectations, Deequ](206-testing-de-datos-great-expectations-deequ/README.md)
- [207 — Testing de modelos: invariance, behavioral tests](207-testing-de-modelos-invariance-behavioral-tests/README.md)

## 📥 Material descargable — parte completa

Materiales consolidados con TODAS las clases de esta parte (útiles para revisar offline o imprimir el bloque entero):

- 📄 [Guía PDF — parte completa](../../docs/pdfs/parts/parte-4-mlops-completa.pdf) — todas las clases concatenadas con headings demoteados.
- 🎞️ [Presentación PPTX — parte completa](../../docs/presentaciones/parts/parte-4-mlops-completa.pptx) — portada + TOC + slides de cada clase.

---

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏮️ Parte anterior](../parte-3-estadistica-inferencial/README.md) · [⏭️ Parte siguiente](../parte-5-ingenieria-de-datos/README.md)
