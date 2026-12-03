<div align="center">

# 🏗️ Arquitectura del producto

### **Vista funcional con diagramas Mermaid de las superficies, capas y fronteras**

[![Capas](https://img.shields.io/badge/capas-3-7c5cff?style=for-the-badge)](#-visi%C3%B3n-general)
[![Diagramas](https://img.shields.io/badge/diagramas-Mermaid-ec4899?style=for-the-badge&logo=mermaid)](#%EF%B8%8F-mapa-de-alto-nivel)
[![Local-first](https://img.shields.io/badge/postura-local--first-3fb950?style=for-the-badge)](#%EF%B8%8F-fronteras-importantes)

</div>

> 🗺️ Vista de alto nivel del programa, sus superficies, límites operativos y la relación entre contenido, laboratorio y publicación.

---

## 🔭 Visión general

El producto se organiza en tres capas coordinadas:

- una **capa pedagógica reusable** (`classes/`, `datasets/`) — **232 clases en 9 partes** (v3.12.0, numeración 001-232), cada una con explicación paso a paso y diagramas; README pedagógico por parte y [glosario](glosario/README.md);
- una **capa operativa local** dividida en dos superficies independientes:
  - **App Windows nativa (PySide6)** — `launcher.py` + `app_desktop/` (Qt puro, sin web, sin localhost, sin WebView); es solo viewer del currículo (READMEs + notebooks con outputs renderizados).
  - **Laboratorio de ejecución Python (Flask + Jupyter kernel)** — `app/` (`uv run python -m app.app`); herramienta separada para EJECUTAR código sobre los notebooks reales del currículo.
  - **App Android** (`mobile/`).
- una **capa pública** para alumnos e institución (`site/`, GitHub Pages).

---

## 🗺️ Mapa de alto nivel

```mermaid
graph LR
    INST["🏫 Institución / evaluador"] --> PRODUCT["Vista institucional\nsite/product/"]
    ALUM["🎓 Alumno"] --> PORTAL["Portal del alumno\nsite/"]
    ALUM --> MOBILE["📱 App Android\nmobile/"]
    DOC["👩‍🏫 Docente"] --> LAB["🧪 Lab ejecución Python\napp/ (Flask + Jupyter kernel)"]
    DOC --> WIN["🖥️ App escritorio Windows\nPythonDSProgram.exe"]

    PRODUCT --> DOCS["📚 Documentación canónica\ndocs/"]
    PORTAL --> DOCS
    WIN --> CLASSES
    MOBILE --> CLASSES["📂 Clases y materiales\nclasses/ — 232 clases · 9 partes"]
    MOBILE --> COLAB["☁️ Google Colab\n(ejecución externa)"]
    LAB --> CLASSES
    LAB --> DATA["🗃️ Datasets\ndatasets/ — 6 CSV sintéticos"]
    DOCS --> PDFS["📄 PDFs de apoyo\ndocs/pdfs/"]
    DOCS --> PPTX["📊 Presentaciones\ndocs/presentaciones/"]
```

---

## 🔬 Flujo funcional del laboratorio

```mermaid
graph TD
    USER["👩‍💻 Docente o estudiante guiado"] --> UI["Interfaz web\nindex.html + lab.js"]
    UI --> CURAPI["GET /api/curriculum"]
    UI --> CLASSAPI["GET /api/class/slug"]
    UI --> NBAPI["GET /api/notebook/slug"]
    UI --> EXECAPI["POST /api/kernel/id/execute"]
    UI --> CTRLAPI["interrupt · restart · delete"]

    CURAPI --> NBLOADER["notebook_loader.py"]
    CLASSAPI --> LOADER["content_loader.py\n_safe_resolve + markdown"]
    LOADER --> CLASSES["classes/\n232 clases"]
    NBAPI --> NBLOADER
    NBLOADER --> CLASSES
    EXECAPI --> ENGINE["kernel_manager.py\njupyter_client + ipykernel"]
    CTRLAPI --> ENGINE
    ENGINE --> SESSION["Kernel Jupyter por sesión"]
    ENGINE --> FIGS["PNG base64\n(matplotlib inline)"]
```

---

## 🖥️ Flujo de la app Windows nativa (PySide6)

```mermaid
graph TD
    EXE["PythonDSProgram.exe\nPyInstaller bundle"] --> LAUNCHER["launcher.py"]
    LAUNCHER --> QAPP["QApplication\nPySide6 / Qt"]
    QAPP --> MAIN["app_desktop.main_window\nMainWindow"]
    MAIN --> TREE["QTreeView\n9 partes · 232 clases"]
    MAIN --> README["readme_view.py\napp/class_html.py → setHtml()"]
    MAIN --> NB["notebook_view.py\nQScrollArea + celdas"]
    MAIN --> CURR["curriculum.py\nlee classes/ (dev) o sys._MEIPASS (frozen)"]
    NB --> OUT["outputs: stdout, image/png base64 → QPixmap, errores"]
    MAIN --> WIN["🖥️ Ventana Qt nativa Windows\nsin web, sin localhost, sin WebView"]
```

---

## 🚀 Publicación y despliegue

```mermaid
graph LR
    REPO["📦 Repositorio GitHub\nmain"] --> CI["⚙️ ci.yml\ntests + lint + docker"]
    REPO --> SEC["🔒 security.yml\nBandit + dep audit"]
    REPO --> PAGES["🌐 deploy-pages.yml\npush a main"]
    PAGES --> SITE["site/ publicado\nGitHub Pages"]

    LOCAL["💻 Máquina del docente"] --> VENV["uv run python run_program.py\ndev mode"]
    LOCAL --> DOCKER["🐳 docker compose\ncontenedor"]
    LOCAL --> WINAPP["🖥️ PythonDSProgram.exe\napp Windows nativa (PySide6/Qt)"]
    VENV --> LAB["app/ en localhost:8000"]
    DOCKER --> LAB
    WINAPP --> CLASSESDIR["classes/\nlectura directa de READMEs y notebooks"]
```

---

## 🧩 Componentes y responsabilidades

### `app/` — Laboratorio de ejecución Python (Flask shell + kernel Jupyter)

- **Flask shell** (`app/app.py`) sirve la SPA (`app/templates/index.html`) y enruta las API REST;
- **`app/kernel_manager.py`** gestiona kernels Jupyter reales vía `jupyter_client` + `ipykernel` (un kernel por sesión — soporta `execute`, `interrupt`, `restart`);
- **`app/notebook_loader.py`** descubre y lee los `classes/**/notebook.ipynb` reales del currículo (no genera notebooks desde templates) y marca `has_notebook: bool` por clase;
- rutas API: `/api/curriculum`, `/api/notebook/<slug>`, `/api/kernel/start`, `/api/kernel/<id>/execute`, `/api/kernel/<id>/interrupt`, `/api/kernel/<id>/restart`, `DELETE /api/kernel/<id>`;
- headers de seguridad (CSP estricto) + endpoints de salud (`/health`, `/ready`).

### `launcher.py` + `app_desktop/` — App Windows nativa (PySide6 / Qt)

- `launcher.py` arranca directamente `QApplication` y la `MainWindow` de `app_desktop` — **sin Flask, sin Edge WebView2, sin puerto local**;
- `app_desktop/` (8 módulos, ~1000 líneas): `main_window.py` (QMainWindow con QTreeView de las 9 partes + 232 clases, búsqueda en vivo, tabs Clase/Notebook, toolbar Abrir PDF/PPTX/Carpeta), `readme_view.py` (QTextBrowser con `setHtml()` sobre `app/class_html.py`), `notebook_view.py` (QScrollArea con widget por celda — markdown en QTextBrowser, code en QTextEdit oscuro, outputs PNG base64 → QPixmap), `curriculum.py` (adapter que reusa `app.notebook_loader` y funciona en dev y bundle PyInstaller vía `sys._MEIPASS`), `styles.py` (QSS light/dark);
- en el bundle frozen, los botones "Abrir PDF/PPTX" abren la URL raw del repo de GitHub (los PDFs/PPTX no van empaquetados → bundle slim, ZIP de ~281 MB).

### `classes/` — Currículo modular

Concentra el contenido de las **232 clases** en 9 partes (v3.12.0, numeración 001-232): README con explicación paso a paso, diagramas SVG en `img/` y cuaderno. Contenido bajo CC BY-NC-SA 4.0 ([licencias](../LICENSING.md)). La pauta y sus fuentes están en [syllabus.md](syllabus.md) y en `sources/`.

| Parte | Tema | Clases | Rango |
|---|---|---|---|
| 0 | Prerrequisitos: Python, NumPy, pandas, Polars, Parquet/Arrow/DuckDB, viz, SQL, NoSQL, APIs, async | 49 | 001-049 |
| 1 | Machine Learning clásico | 50 | 050-099 |
| 2 | Deep Learning (Keras, PyTorch+Lightning, CNN, RNN, Transformers, LLMs, multimodal, MCP/agentes, RL, ONNX/JAX, despliegue) | 75 | 100-174 |
| 3 | Estadística inferencial y causal | 19 | 175-193 |
| 4 | MLOps en producción | 14 | 194-207 |
| 5 | Ingeniería de datos | 8 | 208-215 |
| 6 | Sistemas de recomendación | 7 | 216-222 |
| 7 | Ética, fairness, privacidad | 6 | 223-228 |
| 8 | Capstones | 4 | 229-232 |

Layout por clase: `classes/parte-N-slug/NNN-tema-slug/` con `README.md` (ficha pedagógica con **🧠 Explicación paso a paso**, **📖 Definiciones**, **⚠️ Errores comunes** y **❓ FAQ** en las 232 clases) + `notebook.ipynb` + `img/` + `clase-NNN-...-guia-explicativa.pdf` + `clase-NNN-...-presentacion.pptx`.

### `mobile/` — App Android

- Expo/React Native — **232 clases embebidas** con pestaña Lección y diagramas, generadas desde `classes/**/README.md`;
- integración con Google Colab para ejecución de código;
- seguimiento de progreso local con AsyncStorage.

### `datasets/` — Datos sintéticos

| Dataset | Descripción |
|---|---|
| ventas_tienda.csv | Ventas multitienda con categorías y medios de pago |
| retencion_clientes.csv | Serie mensual de altas, bajas e ingresos |
| soporte_tickets.csv | Tickets por categoría, prioridad y canal |
| transporte.csv | Viajes con origen, destino y retrasos |
| estudiantes.csv | Registro académico con asistencia y evaluaciones |
| comentarios_productos.csv | Reseñas en español con etiqueta de sentimiento |

La asignación dataset → clase se hace al desarrollar el contenido pedagógico de cada clase.

### `site/` — Portales públicos

- `site/`: portal del alumno desplegado en GitHub Pages;
- `site/product/`: vista institucional con narrativa de producto;
- evita que la única entrada pública sea un README técnico.

### `docs/` — Documentación canónica

- ordena la narrativa de producto por audiencias;
- separa operación, seguridad, pedagogía y evaluación;
- PDFs y PPTX por clase generados en `docs/pdfs/classes/` y `docs/presentaciones/classes/` (232+232), bundles por parte en `docs/pdfs/parts/` y `docs/presentaciones/parts/` (9+9), y unificados `docs/pdfs/curso-completo.pdf` + `docs/presentaciones/curso-completo.pptx`;
- notas del maintainer en `docs/maintainer/`.

### `scripts/` — Automatización

| Script | Función |
|---|---|
| `generate_v2_curriculum.py` | genera la estructura de carpetas + stubs de las 232 clases (idempotente) |
| `generate_class_assets_v3.py` | genera el PDF y PPTX por clase recorriendo la estructura anidada del currículo |
| `generate_part_bundles.py` | genera los bundles PDF/PPTX por parte (9+9) y los unificados `curso-completo.pdf` / `.pptx` |
| `generate_site_curriculum.py` | regenera `site/clases/` y copia PDFs/PPTX/notebooks a Pages |
| `generate_glossary.py` | genera `docs/glosario/` |
| `check_lessons.py` · `audit_notebooks.py` | verifican el estándar pedagógico y ejecutan los cuadernos |
| `generate_mobile_curriculum.py` | genera los datos de la app Android |
| `generate_extended_study_pdf.py` | regenera guía ampliada de estudio |
| `generar_pdf_documento.py` | generación genérica de PDFs |

---

## ⚖️ Fronteras importantes

| Frontera | Decisión actual | Motivo |
|---|---|---|
| Portal público vs runner | separados | el alumno no necesita exposición directa al runner |
| Vista institucional vs README | separados pero coherentes | una superficie vende la idea, la otra documenta el repo |
| Laboratorio vs internet abierta | local-first | el runner no está endurecido para exposición externa |
| PDFs vs docs canónicas | PDFs son derivados | la fuente de verdad vive en el repo, no en binarios |
| App de escritorio vs browser | PySide6 / Qt nativo | sin web, sin localhost, sin WebView — un binario nativo real, no un wrapper de Flask en una ventana de navegador |
| Android vs ejecución nativa | Google Colab como backend | mantiene el APK liviano, sin runtime Python en el dispositivo |

---

## 🧠 Trade-offs conscientes

- se privilegia **claridad pedagógica** por sobre multiusuario endurecido;
- se privilegia **operación local segura** por sobre exposición rápida a internet;
- se privilegia **separación de audiencias** por sobre una sola portada gigantesca;
- se usa PySide6 / Qt nativo en lugar de pywebview o Electron — el binario es una app de escritorio real, sin HTTP local ni motor de navegador embebido;
- se acepta que la ruta móvil tiene APK debug publicado — release firmado de producción es roadmap.

---

## 🛣️ Camino de evolución

Ver [ROADMAP.md](../ROADMAP.md) para el detalle completo. Las mejoras naturales de la arquitectura son:

1. autenticación básica para modo servidor local de aula;
2. observabilidad mayor si el laboratorio evoluciona a multiusuario;
3. app de escritorio para macOS y Linux (PySide6 corre nativo en ambas plataformas);
4. panel de progreso del alumno visible al instructor;
5. build de producción firmado para la app Android.
