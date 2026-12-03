<div align="center">

# 📦 Catálogo del producto

### **Fuente de verdad de superficies, artefactos y reglas de comunicación**

[![Autoridad](https://img.shields.io/badge/prioridad-este%20documento-ef4444?style=for-the-badge)](#-regla-de-prioridad)
[![Estado](https://img.shields.io/badge/release-v3.12.0-2e8b57?style=for-the-badge)](../CHANGELOG.md)

</div>

> ⚠️ Si algún README, landing o presentación contradice este documento, **este tiene prioridad.**
>
> 📌 El currículo tiene **232 clases en 9 partes** (v3.12.0, numeración secuencial 001-232). Cada clase trae README con Explicación paso a paso y diagramas, Definiciones, Errores comunes y FAQ, más su cuaderno; cada parte tiene README pedagógico y hay un [glosario de 1.421 términos](glosario/README.md). En la verificación, 178 cuadernos ejecutaron completos y 54 no se pudieron ejecutar por librerías ausentes. Pauta en [syllabus.md](syllabus.md), índice en [../classes/README.md](../classes/README.md), licencias en [../LICENSING.md](../LICENSING.md).

---

## 📖 Definiciones

| Término | Significado |
|---|---|
| **Superficie** | Forma concreta en que una audiencia interactúa con el producto |
| **Artefacto** | Archivo o salida reutilizable que apoya la evaluación, presentación u operación |
| **Ruta documental** | Documento canónico que ordena, explica o limita el producto |
| **Evolución** | Capacidad proyectada, pero no operativa hoy como pieza principal |

---

## 🎛️ Matriz canónica de superficies

| Superficie | Tipo | Estado | Audiencia | Qué entrega hoy |
|---|---|---|---|---|
| Laboratorio de ejecución Python (`app/`) | núcleo operativo | operativo | docente / estudiante guiado | Flask shell + kernel Jupyter real (`jupyter_client`), lee notebooks reales del currículo, outputs ricos (HTML/imágenes/errores) |
| App de escritorio Windows (`launcher.py` + `app_desktop/` + `installer/`) | distribución de escritorio | ✅ [**ZIP portable en el release v3.12.0**](https://github.com/vladimiracunadev-create/python-data-science-program/releases/tag/v3.12.0) (~281 MB; sin instalador `.exe`) | alumno / docente en aula | **app Qt nativa con PySide6 — sin web, sin localhost, sin WebView, sin Flask**; árbol con las 9 partes y 232 clases, clase en HTML con `app/class_html.py` (el mismo conversor de GitHub Pages), notebooks por celda. Sin Python instalado en el equipo del usuario. PDFs/PPTX no van empaquetados: el viewer abre la URL raw de GitHub. |
| App Android (`mobile/`) | distribución móvil | ✅ [**APK debug v3.12.0 en el release**](https://github.com/vladimiracunadev-create/python-data-science-program/releases/tag/v3.12.0) (versionCode 43, ~145 MB) · **232 clases embebidas** | alumno en movimiento | pestaña Lección con diagramas, además de Teoría y Práctica; catálogo generado desde `classes/**/README.md`, validado en `tests/test_mobile_curriculum.py`; buscador y progreso por parte |
| Portal del alumno (`site/`) | superficie pública | operativo | alumno | muestra el resumen de 232 clases en 9 partes con tarjeta por parte |
| Vista institucional (`site/product/`) | superficie pública | operativo (mensaje genérico) | institución / evaluador | narrativa del producto, alcance, arquitectura visual |
| Currículo modular (`classes/`) | base pedagógica | 232/232 clases con README y cuaderno | docente / alumno | 9 partes (001-232), cada una con README pedagógico. Explicación paso a paso con diagramas, Definiciones, Errores comunes y FAQ en cada clase |
| Kit documental (`docs/`) | capa editorial | operativo | docente / stakeholder | metodología, operación, evaluación, seguridad y arquitectura |
| PDFs (`docs/pdfs/`) | artefacto de apoyo | ✅ generados | docente / alumno / evaluador | 232 PDFs por clase + 9 PDFs por parte + `curso-completo.pdf` (10 MB, 1.375 páginas) |
| Presentaciones (`docs/presentaciones/`) | artefacto de apoyo | ✅ generados | docente | 232 PPTX por clase + 9 PPTX por parte + `curso-completo.pptx` (8,4 MB, 1.887 diapositivas) |

---

## 🗂️ Estructura del currículo

| Parte | Tema | Clases |
|---|---|---|
| 0 | Prerrequisitos: Python, NumPy, pandas, Polars, Parquet/Arrow/DuckDB, viz, SQL, NoSQL, APIs, async | 49 (001-049) |
| 1 | Machine Learning clásico (regresión, clasificación, ensembles, no supervisado, Optuna, SHAP, calibración, Model Cards) | 50 (050-099) |
| 2 | Deep Learning (Keras + PyTorch + Lightning, CNN/SAM/YOLO, Transformers + Flash/RoPE/GQA, LLMs LoRA/DPO/vLLM, multimodal CLIP/Whisper, MCP/agentes, SDXL+ControlNet, RL, ONNX/JAX, despliegue) | 75 (100-174) |
| 3 | Estadística inferencial y causal (DoubleML, Synthetic Controls, CUPED, PyMC v5) | 19 (175-193) |
| 4 | MLOps en producción (DVC, MLflow, Feast, Docker, K8s, FastAPI, drift, shadow/canary, SHAP, Great Expectations, behavioral tests) | 14 (194-207) |
| 5 | Ingeniería de datos (Airflow, Prefect/Dagster, PySpark, Polars, DuckDB/BQ/Snowflake, Kafka, Parquet/Avro, star schemas SCD2) | 8 (208-215) |
| 6 | Sistemas de recomendación | 7 (216-222) |
| 7 | Ética, fairness, privacidad | 6 (223-228) |
| 8 | Capstones públicos | 4 (229-232) |
| | **Total** | **232** |

Cada clase vive en `classes/parte-N-slug/NNN-tema-slug/` con `README.md` pedagógico (Explicación paso a paso · Definiciones · Errores comunes · FAQ · referencias) + `notebook.ipynb` + `clase-NNN-...-guia-explicativa.pdf` + `clase-NNN-...-presentacion.pptx`. Las 232 clases están desarrolladas; no quedan stubs.

---

## ⚙️ Funcionalidad real por superficie

| Capacidad | Lab ejecución Python | App Windows | App Android | Portal alumno | Vista institucional |
|---|---|---|---|---|---|
| Ver contenido de las clases | ✅ (READMEs renderizados) | ✅ (Qt nativo, READMEs + notebooks) | ✅ (lección, teoría y práctica) | ✅ (resumen por parte) | ❌ |
| Ejecutar código Python | ✅ (runner local, kernel Jupyter) | ❌ (viewer puro, sin kernel) | ↗️ Google Colab | ❌ | ❌ |
| Leer código comentado | ✅ | ✅ | ✅ | ❌ | ❌ |
| Abrir en Colab | ❌ | ❌ | ✅ | ❌ | ❌ |
| Guardar notebooks | ❌ | ❌ (viewer puro) | ❌ | ❌ | ❌ |
| Seguimiento de progreso | ❌ | ❌ | ✅ (local) | ❌ | ❌ |
| Mostrar producto a terceros | parcial | ❌ | ❌ | parcial | ✅ |
| Operar sin internet | ✅ | ✅ | ✅ (contenido) | ❌ | ❌ |
| Sin Python instalado | ❌ | ✅ | ✅ | ✅ | ✅ |

---

## 🎨 Artefactos oficiales de apoyo

| Artefacto | Rol | Estado |
|---|---|---|
| `classes/README.md` | índice navegable de las 232 clases | vigente |
| `scripts/generate_v2_curriculum.py` | regeneración idempotente de la estructura de carpetas | vigente |
| `docs/pdfs/classes/` y `docs/pdfs/parts/` | 232 guías imprimibles por clase + 9 bundles por parte | ✅ generadas |
| `docs/pdfs/curso-completo.pdf` | currículo completo unificado (10 MB, 1.375 páginas) | ✅ generado |
| `docs/presentaciones/classes/` y `docs/presentaciones/parts/` | 232 decks por clase + 9 bundles por parte | ✅ generados |
| `docs/presentaciones/curso-completo.pptx` | currículo completo unificado (8,4 MB, 1.887 diapositivas) | ✅ generado |
| `scripts/generate_class_assets_v3.py` | regenerador idempotente del PDF + PPTX por clase | vigente |
| `scripts/generate_part_bundles.py` | regenerador de bundles por parte + unificado | vigente |
| `scripts/generate_extended_study_pdf.py` | regeneración de la guía ampliada | vigente |

---

## 📣 Reglas de comunicación

### Lo que sí se puede afirmar

- el repo contiene una pauta de curso completo de Python y Data Science **avanzado** (232 clases en 9 partes);
- la pauta está derivada de referentes profesionales (Géron, VanderPlas, Huyen, ISLP, Barocas/Hardt/Narayanan);
- el laboratorio interactivo es operativo como herramienta local de aula y consume la estructura del currículo;
- existen superficies públicas funcionales para alumno e institución;
- la propuesta puede arrancar acotada (un bloque) y crecer sin rehacer la base.

### Lo que no se debe mezclar

- el contenido pedagógico está completo (232 clases), pero no todos los cuadernos se verificaron en ejecución: 54 dependen de librerías ausentes en el entorno de verificación;
- el portal del alumno **no es** todo el producto;
- la vista institucional **no reemplaza** el laboratorio;
- el contenido es CC BY-NC-SA 4.0: no admite uso comercial sin permiso aparte (el software es MIT);
- la app Android **no ejecuta Python nativo** — usa Google Colab;
- la app Windows es una app de escritorio Qt nativa real — **no abre el navegador del sistema, no usa WebView, no levanta Flask, no abre ningún puerto local**;
- el runner local **no debe presentarse** como SaaS expuesto a internet.

---

## 🚀 Siguiente paso (post-v3.12.0)

El release v3.12.0 publicó el ZIP portable de Windows, el APK debug (versionCode 43), el PDF y el PPTX del curso. Lo que queda:

1. ejecutar los 54 cuadernos que requieren librerías ausentes y compilar el instalador Inno Setup `.exe`;
2. firmar el binario Windows con un certificado de code-signing (sin firma SmartScreen muestra warning la primera vez);
3. mejoras incrementales al laboratorio de ejecución Python (navegación jerárquica, modo oscuro configurable, etc.).

Para una primera implementación acotada por aula, **Parte 0 — Prerrequisitos** (49 clases, 001-049) sigue siendo el punto de entrada natural:

1. Setup y herramientas (clases 001–005)
2. Python aplicado a datos (clases 006–013)
3. NumPy completo (clases 014–021)
4. Pandas completo (clases 022–032) + Polars + Parquet/Arrow/DuckDB (033–034)
5. Visualización (clases 035–042)
6. SQL y fuentes de datos (clases 043–048) + async/httpx (049)

Con esto un alumno ya puede afrontar cualquier capstone tabular básico. Las partes 1 (ML clásico) y 3 (estadística inferencial) son el siguiente bloque natural.

---

## ⚖️ Regla de prioridad

Si alguna presentación, README o landing contradice esta matriz, **este documento tiene prioridad.**
