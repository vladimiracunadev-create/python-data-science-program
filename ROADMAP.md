<div align="center">

# 🛣️ Roadmap

### **Dirección futura del Python Data Science Program**

[![Version](https://img.shields.io/badge/release-v3.12.0-2e8b57?style=for-the-badge)](CHANGELOG.md)
[![Estado](https://img.shields.io/badge/curr%C3%ADculo-232%20clases-3fb950?style=for-the-badge)](#-trabajo-cr%C3%ADtico--completar-el-contenido-pedag%C3%B3gico)

</div>

> 🗺️ No es un compromiso de fechas — es un mapa de intención técnica y pedagógica.

---

## 📊 Estado actual — v3.12.0 (diciembre 2026)

- ✅ App Windows nativa (PySide6) — reemplaza el wrapper pywebview/Flask, sin web ni localhost
- ✅ [Release v3.12.0 publicado (2026-12-03)](https://github.com/vladimiracunadev-create/python-data-science-program/releases/tag/v3.12.0): explicación paso a paso con 483 diagramas en las 232 clases, README de las 9 partes, glosario de 1.421 términos, pestaña Lección en Android, licencias por capas y uv.
- ✅ [Release v3.11.0 publicado (2026-08-04)](https://github.com/vladimiracunadev-create/python-data-science-program/releases/tag/v3.11.0): renderizador markdown→HTML compartido entre la app y el sitio (`app/class_html.py`), resaltado de sintaxis con Pygments, cabecera de clase, columna de lectura, zoom de texto y tema oscuro real; icono de producto en el `.exe`, el instalador, la ventana Qt, el favicon del portal y el launcher de Android; APK reconstruido (versionCode 42) con el bundle JS regenerado —el commiteado no traía el currículo— y verificado por dentro; 36 enlaces rotos del sitio corregidos y `scripts/check_links.py` en CI.
- ✅ [Release v3.10.0 publicado (2026-07-28)](https://github.com/vladimiracunadev-create/python-data-science-program/releases/tag/v3.10.0): app Windows Qt nativa **reconstruida** que ahora empaqueta los 232 notebooks reales (el binario v3.8.1 llevaba stubs) — ZIP portable Windows slim (273 MB) + APK Android debug v3.8.1 **reutilizado sin cambios** (versionCode 39, **232 clases embebidas**; los enlaces a Colab ahora resuelven a notebooks reales) + bundles curso-completo PDF/PPTX + SHA256SUMS. Sin instalador Inno Setup `.exe` (no había Inno Setup en el entorno de build) — pendiente para v3.10.0.
- ✅ [Release v3.8.1 publicado (2026-07-20)](https://github.com/vladimiracunadev-create/python-data-science-program/releases/tag/v3.8.1): ZIP portable Windows slim + instalador Inno Setup + APK Android debug v3.8.1 (versionCode 39, **232 clases embebidas**) + bundles curso-completo PDF/PPTX + SHA256SUMS
- ✅ [Release v3.8.0 (2026-06-19)](https://github.com/vladimiracunadev-create/python-data-science-program/releases/tag/v3.8.0): primera publicación de la app Windows nativa. Su APK salió con el catálogo vacío — corregido en v3.8.1.


| 🎛️ Superficie | 🚦 Estado |
|---|---|
| 📚 Currículo (**232 clases en 9 partes**) | ✅ README con explicación paso a paso + cuaderno por clase; 178 cuadernos ejecutaron completos en la verificación y 54 quedaron sin ejecutar por librerías ausentes |
| 🧪 Laboratorio de ejecución Python (Flask + Jupyter kernel) | ✅ operativo |
| 🖥️ App de escritorio Windows (PySide6 nativo, sin web, sin localhost) | ✅ [ZIP portable v3.12.0](https://github.com/vladimiracunadev-create/python-data-science-program/releases/tag/v3.12.0) — sin PDFs embebidos (el viewer abre la URL raw del repo) |
| 📱 App Android | ✅ [APK debug v3.12.0](https://github.com/vladimiracunadev-create/python-data-science-program/releases/tag/v3.12.0) (versionCode 43) — 232 clases embebidas, pestaña Lección |
| 🌐 Portal del alumno | ✅ en vivo |
| 🏛️ Vista institucional | ✅ en vivo |
| 📖 Documentación | ✅ alineada con el currículo actual |

---

## 🔥 Trabajo crítico — completar el contenido pedagógico

### 📝 Contenido pedagógico

- [x] **0️⃣ Parte 0 — Prerrequisitos (49 clases · 001-049)** ✅ completada (mayo 2026, ampliada junio 2026 con clases dedicadas), **ampliada con Definiciones, Errores comunes y FAQ por clase** + 3 clases dedicadas modernas (Polars, Parquet/Arrow/DuckDB, async httpx/aiohttp) + 2 complementos integrados (regex, pytest) — VanderPlas + Ramalho + Tanimura + Mitchell + docs oficiales
- [x] **1️⃣ Parte 1 — ML clásico (50 clases · 050-099)** ✅ completada (junio 2026), patrón pedagógico completo + **7 clases dedicadas modernas** (validación temporal, FE avanzado + MICE, Optuna dedicado, Model Cards/Responsible ML, class imbalance + SMOTE, calibración Platt/isotonic, SHAP en profundidad) — Géron 3ª ed., caps. 1–9 + docs XGBoost/LightGBM/CatBoost
- [x] **2️⃣ Parte 2 — Deep Learning (75 clases · 100-174)** ✅ completada (junio 2026), patrón pedagógico completo + **19 clases dedicadas modernas 2024-2026** (Ray Tune, Lion/Sophia, Stochastic Depth, PyTorch+Lightning, SAM/YOLOv11, Flash Attention/RoPE/GQA, CLIP/SigLIP, Whisper, LoRA/QLoRA, DPO/RLHF, vLLM/TGI, MCP, Agentes ReAct, LLM Evaluation, SDXL+ControlNet, ONNX, JAX/Flax) — Géron 3ª ed. caps. 10-19 + papers seminales + HuggingFace + PyTorch ecosystem
- [x] **3️⃣ Parte 3 — Estadística inferencial y causal (19 clases · 175-193)** ✅ completada (junio 2026), patrón pedagógico completo + **6 clases dedicadas modernas** (effect size, BCa bootstrap, CUPED+sequential, DoubleML/EconML, Synthetic Controls, stack PyMC v5/NumPyro/ArviZ) — ISLP + Bruce & Bruce + Pearl + Hernán & Robins
- [x] **4️⃣ Parte 4 — MLOps (14 clases · 194-207)** ✅ completada (junio 2026), patrón pedagógico completo — Huyen *Designing ML Systems* + ecosistema MLOps actual (DVC 3, MLflow 2.x, Feast 0.40+, GH Actions+CML, Docker multi-stage, FastAPI+Pydantic v2, K8s+HPA, Lambda Container/Cloud Functions 2nd gen, Evidently+NannyML, Prefect 3, Istio canary, SHAP TreeExplainer en producción, Great Expectations 1.x+Pandera, behavioral tests al estilo CheckList)
- [x] **5️⃣ Parte 5 — Ingeniería de Datos (8 clases · 208-215)** ✅ completada (junio 2026), patrón pedagógico completo — Reis & Housley *Fundamentals of Data Engineering* + Kimball & Ross *Data Warehouse Toolkit* (Airflow TaskFlow API, Prefect 3 + Dagster assets, PySpark 3.5 broadcast/AQE/skew, Polars 1.x lazy+streaming, BigQuery/Snowflake/DuckDB cost-aware, Kafka KRaft + Kinesis, Parquet/Avro + schema evolution, star/snowflake schemas con SCD 2)
- [x] **6️⃣ Parte 6 — Sistemas de Recomendación (7 clases · 216-222)** ✅ completada (junio 2026), patrón pedagógico completo — Aggarwal *Recommender Systems* + Koren/Bell/Volinsky 2009 + Hu/Koren/Volinsky 2008 + Burke 2002 (user/item-based kNN, SVD+ALS implicit, content-based con sentence-transformers+FAISS, hybrid weighted/switching/LightFM, MAP@k/NDCG@k/coverage/diversity, cold-start con Bayesian shrinkage+bandits, comparativa Surprise/Implicit/LightFM)
- [x] **7️⃣ Parte 7 — Ética, Fairness y Privacidad (6 clases · 223-228)** ✅ completada (junio 2026), patrón pedagógico completo — Barocas/Hardt/Narayanan *Fairness and ML* + Suresh-Guttag 2021 + Hardt-Price-Srebro 2016 + Chouldechova 2017 + Kleinberg-Mullainathan-Raghavan 2017 + Dwork-Roth 2014 + Abadi 2016 (DP-SGD) + McMahan 2017 (FedAvg) + Zhu 2019 (gradient leakage) + Reglamentos UE 2016/679 (GDPR) y 2024/1689 (AI Act) + Pineau 2021 + Mitchell 2019 + Gebru 2018 (taxonomía de sesgos, métricas DP/EO/calibration con impossibility theorem, privacidad diferencial Laplace+Gauss+DP-SGD, federated learning FedAvg+leakage, GDPR+AI Act por riesgo, reproducibilidad seeds/lock files/datasheets/model cards)
- [x] **8️⃣ Parte 8 — Capstones (4 clases · 229-232)** ✅ completada (junio 2026), patrón pedagógico completo — integrador de Partes 0-7 + Huyen *Designing ML Systems* + Hyndman & Athanasopoulos *FPP3* + timm/Lightning/Albumentations + MkDocs Material/Quarto (Capstone 1 tabular E2E con ColumnTransformer+GBM+Optuna+MLflow+FastAPI+Streamlit+SHAP+CI, Capstone 2 NLP o forecasting con baselines+SARIMA/ETS+ML+backtesting+intervalos cuantiles, Capstone 3 visión transfer learning con ConvNeXt/EfficientNetV2/ViT+RandAugment/MixUp/CutMix+ONNX+FastAPI, clase 232 portafolio público con MkDocs/Quarto+GitHub Pages+demos hosted+deck+CV técnico+reproducibilidad como diferenciador)
- [x] **🎓 Currículo completo: 232 READMEs + 232 cuadernos** — todas las partes con README pedagógico y cuaderno
- [x] 📓 **Generadas las 35 `.ipynb` faltantes** de las clases dedicadas modernas (Polars, Optuna, Ray Tune, Lightning, SAM, YOLO, LoRA, DPO, vLLM, MCP, JAX, BCa, CUPED, DoubleML, PyMC, etc.) — v3.7.0, todas self-contained con datasets sintéticos y try/except sobre libs pesadas

### 🔄 Superficies migradas

- [x] 📱 `mobile/src/data/classes.js` — generado desde `classes/**/README.md` (232 clases en 9 partes) y consumido por la UI Android
- [x] 🌐 `site/` — regenerado contra el currículo v3.0.0 (`scripts/generate_site_curriculum.py`)
- [x] 📄 `docs/pdfs/classes/` y `docs/presentaciones/classes/` — generados los 232 PDFs y 232 PPTX por clase + 9 bundles por parte + `curso-completo.pdf` / `curso-completo.pptx` (via `scripts/generate_class_assets_v3.py` y `scripts/generate_part_bundles.py`)
- [x] 🔧 `scripts/generate_class_assets_v3.py` ya recorre la estructura anidada del currículo (los scripts viejos `generate_class_docs.py` / `generate_class_assets.py` quedan obsoletos)

### ✅ Verificación de calidad pedagógica

- [x] 🧠 Estándar pedagógico ([docs/GUIA_PEDAGOGICA.md](docs/GUIA_PEDAGOGICA.md)) y verificadores `scripts/check_lessons.py` y `scripts/audit_notebooks.py`
- [ ] 📓 Ejecutar los 54 cuadernos que requieren librerías ausentes en el entorno de verificación
- [ ] ⚖️ Confirmar en la fuente los datos legales de la clase 227 y las citas pendientes
- [ ] 🤖 Script de CI que falle si una clase tiene `notebook.ipynb` con menos de N celdas reales
- [ ] 🔗 Script de CI que verifique que cada clase referencia un dataset existente
- [ ] 🧠 Quizzes interactivos pre/post lección como parte del estándar de cada clase

---

## ⏱️ Corto plazo — mejoras al núcleo existente

### 🧪 Laboratorio

- [ ] 📊 Indicador de progreso por clase en el sidebar (con cobertura de las 232 clases)
- [ ] 🌲 Navegación jerárquica (parte → clase) en lugar de lista plana
- [ ] 📥 Soporte para importar notebooks `.ipynb` externos
- [ ] 🌓 Modo oscuro / claro configurable desde la interfaz

### 🖥️ App de escritorio Windows (PySide6 nativo)

- [x] 🎨 Icono de producto para el ejecutable y el instalador (v3.11.0)
- [ ] 🖼️ Modo quiosco (pantalla completa sin barra de menú)
- [ ] 🔏 Versión firmada digitalmente (para eliminar alertas de SmartScreen)
- [x] 📦 Instalador Inno Setup `PythonDSProgram_Setup_v3.8.0.exe` (181 MB) publicado en release v3.8.0 además del ZIP portable. Pendiente firmar el binario con un certificado de code-signing (sin firma SmartScreen muestra warning la primera vez).

### 🔐 Seguridad y operación

- [ ] 🚦 Rate limiting básico en el motor de ejecución (por sesión)
- [ ] 📋 Log estructurado de ejecuciones para auditoría docente
- [ ] 🎭 Opción de modo demo (sin guardado de notebooks)

---

## 🎯 Mediano plazo — nuevas capacidades

### 🏗️ Plataforma

- [ ] 🔑 Autenticación básica opcional (PIN por clase o por cohorte)
- [ ] 💾 Exportación de notebooks guardados a `.ipynb`
- [ ] 📈 Panel de resumen de progreso por alumno (para el docente) con métricas a nivel de las 9 partes
- [ ] 🌍 Soporte multi-idioma (inglés como segunda lengua de la UI)

### 📱 App Android

- [ ] 🚀 Publicación en APK release (firmado) para distribución directa
- [ ] 🔄 Seguimiento de progreso con sincronización local
- [ ] 📴 Modo offline completo (la lección ya se lee sin conexión; falta el cuaderno completo)

---

## 🌠 Largo plazo — evolución del producto

### 👥 Multiusuario y red

- [ ] 🌐 Modo servidor local de aula (múltiples alumnos en la misma red WiFi)
- [ ] 🔐 Autenticación real (OAuth básico) para entornos compartidos
- [ ] 📊 Dashboard de clase para el instructor con estado de alumnos

### 🤖 IA integrada

- [ ] 🦙 Asistente local de consulta pedagógica (vía Ollama/modelo local)
- [ ] 💡 Sugerencias automáticas de corrección en ejercicios
- [ ] ⚡ Generación asistida de nuevos ejercicios por clase a partir del scaffold

### 📦 Distribución

- [ ] 🍎 Paquete de instalación para macOS (PySide6 corre nativo en macOS — empaquetar con PyInstaller + `.app`)
- [ ] 🐧 Instalador para Linux (PySide6 nativo + AppImage o .deb)
- [ ] 🐳 Imagen Docker pre-construida publicada en Docker Hub

---

## 🚫 Lo que NO es parte del roadmap

- ❌ conversión a SaaS con hosting externo (sale del scope de herramienta docente local);
- ❌ soporte para múltiples lenguajes de programación en el runner (el foco es Python);
- ❌ integración con LMS (Moodle, Canvas) sin un contrato específico que lo justifique;
- ❌ versión cloud con datos de alumnos en servidor externo sin acuerdo de privacidad.

---

## 💬 Cómo influir en el roadmap

- 📨 abre un issue describiendo la necesidad y el contexto educativo que la justifica;
- 🎯 las mejoras con casos de uso reales (cohortes específicas, problemas documentados) tienen prioridad;
- 🤝 las contribuciones de código son bienvenidas — ver [CONTRIBUTING.md](CONTRIBUTING.md).
