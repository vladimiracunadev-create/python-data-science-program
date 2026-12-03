<div align="center">

# 🎯 Para reclutadores y evaluadores técnicos

### **Evidencia técnica en 5 minutos · Sin lectura extensa**

[![Tiempo](https://img.shields.io/badge/lectura-5%20min-3fb950?style=for-the-badge)](#-c%C3%B3mo-evaluar-en-5-minutos)
[![Estado](https://img.shields.io/badge/CI-passing-3fb950?style=for-the-badge&logo=github-actions&logoColor=white)](https://github.com/vladimiracunadev-create/python-data-science-program/actions)
[![Bandit](https://img.shields.io/badge/Bandit-0%20issues-3fb950?style=for-the-badge)](SECURITY.md)

</div>

---

## 📦 Qué es este repositorio

Un sistema de capacitación en Python y Data Science que integra:

- 📚 **currículo modular** (232 clases · 9 partes · v3.12.0): explicación paso a paso en cada clase con 483 diagramas SVG, Definiciones, Errores comunes y FAQ; README pedagógico por parte; [glosario de 1.421 términos](docs/glosario/README.md). Pauta derivada de Géron, VanderPlas, Huyen, ISLP y Barocas/Hardt/Narayanan ([syllabus](docs/syllabus.md));
- 🧪 **laboratorio de ejecución Python** (Flask shell + kernel Jupyter real vía `jupyter_client`, lee notebooks reales del currículo, outputs ricos);
- 🖥️ **app de escritorio nativa para Windows** (PySide6 / Qt nativo · v3.12.0 — sin web, sin localhost, sin WebView; widgets Qt puros con QTreeView, `QTextBrowser.setHtml` alimentado por el **mismo renderizador markdown→HTML que genera GitHub Pages** (`app/class_html.py`), resaltado Pygments y QScrollArea por celda de notebook · diferencial técnico vs el wrapper pywebview anterior);
- 📱 **app Android** (Expo/React Native, 232 clases embebidas, pestaña Lección con diagramas y Google Colab);
- 🌐 **portal público** (GitHub Pages para alumnos + vista institucional), con el currículo generado desde el repositorio;
- 📖 **documentación de producto** organizada por audiencia.

---

## ✅ Estado real en producción

| 🧩 Componente | 🚦 Estado verificado | 🔍 Evidencia |
|---|---|---|
| Backend Flask | ✅ operativo | API REST de currículo y kernels, tests automatizados, CI en GitHub Actions |
| Ejecución de código Python | ✅ operativo | Jupyter kernel real (`jupyter_client` + `ipykernel`), pandas, matplotlib, scikit-learn, timeout por celda + interrupt/restart |
| 232 clases · 232 cuadernos | ✅ operativo | `/api/curriculum` y `/api/classes`; en la verificación de v3.12.0, 178 cuadernos ejecutaron completos y 54 no se pudieron ejecutar por librerías ausentes |
| App de escritorio Windows | ✅ ZIP portable v3.12.0 en el release | PySide6 + PyInstaller — clase renderizada en HTML con el conversor compartido con Pages; sin Flask, sin localhost, sin Edge WebView2 |
| Instalador Windows | no incluido en v3.12.0 | el ZIP portable es el artefacto autónomo; `installer/setup.iss` permite compilarlo con Inno Setup |
| App Android | ✅ APK debug v3.12.0 en el release | Expo SDK 51, versionCode 43 — 232 clases embebidas, pestaña Lección, navegación partes → clases → detalle |
| Portal del alumno | ✅ en vivo | GitHub Pages |
| CI/CD | ✅ activo | 3 workflows: tests, security scan, deploy-pages |
| Análisis de seguridad | ✅ limpio | Bandit: 0 High, 0 Medium, 0 Low |

---

## 🧰 Stack técnico

| 🧱 Capa | 🔧 Tecnología |
|---|---|
| 🐍 Backend | Python 3.12–3.13, Flask 3.x, dependencias con uv (`uv.lock`) |
| 📊 Data Science | pandas 2.x, numpy 1.26+, matplotlib 3.8+, scikit-learn 1.4+ |
| 🖥️ Desktop Windows | PySide6 / Qt nativo (sin WebView), PyInstaller 6.19 |
| 📦 Instalador | Inno Setup 6 |
| 📱 Mobile | Expo SDK 51, React Native, Android Gradle |
| 🎨 Frontend | HTML/CSS/JS vanilla (sin framework) |
| 🧪 Tests | pytest 8.x |
| 🧹 Lint | ruff |
| 🔐 Security | Bandit |
| ⚙️ CI/CD | GitHub Actions (3 workflows) |
| 🚀 Deploy | GitHub Pages |
| 🐳 Contenedores | Docker + Docker Compose (prod variant) |

---

## 💪 Lo que demuestra este proyecto

- ✅ capacidad de construir una app de escritorio Windows verdaderamente nativa (Qt/PySide6: sin WebView, sin localhost, sin Flask de fondo);
- ✅ criterio de seguridad documentado y verificado con análisis estático;
- ✅ diseño pedagógico con separación clara entre contenido, laboratorio y presentación;
- ✅ estructura de producto con documentación organizada por audiencias;
- ✅ flujo de build reproducible desde fuente hasta ZIP portable Windows y APK Android;
- ✅ operación local-first con múltiples modos de despliegue (uv, Docker, exe).

---

## 🚫 Lo que este proyecto no pretende demostrar

- ❌ una plataforma multiusuario SaaS lista para internet abierta;
- ❌ personalización infinita antes de un acuerdo comercial;
- ❌ profundidad total en todas las capas desde la primera versión.

---

## ⏱️ Cómo evaluar en 5 minutos

1. 📥 Clona el repo y ejecuta `uv sync` y `uv run python run_program.py` — el navegador abre automáticamente.
2. 🖱️ Haz clic en cualquier clase del sidebar — carga su cuaderno real.
3. 🐍 Ejecuta una celda con `Ctrl+Enter` en el kernel Jupyter.
4. 📦 Descarga el ZIP portable del Release y ejecuta `PythonDSProgram.exe` — se abre una ventana nativa.
5. 📖 Revisa [docs/GUIA_EVALUACION.md](docs/GUIA_EVALUACION.md) para la ruta ejecutiva completa.

---

## 📥 Descarga directa de binarios

Release oficial: [**v3.12.0**](https://github.com/vladimiracunadev-create/python-data-science-program/releases/tag/v3.12.0) (publicado 2026-12-03).

- 🖥️ [`PythonDSProgram_windows_portable_v3.12.0.zip`](https://github.com/vladimiracunadev-create/python-data-science-program/releases/download/v3.12.0/PythonDSProgram_windows_portable_v3.12.0.zip) (~281 MB) — descomprimir y ejecutar `PythonDSProgram.exe` ([capturas](https://vladimiracunadev-create.github.io/python-data-science-program/app/)).
- 📱 [`PythonDSProgram_android_v3.12.0_debug.apk`](https://github.com/vladimiracunadev-create/python-data-science-program/releases/download/v3.12.0/PythonDSProgram_android_v3.12.0_debug.apk) (~145 MB) — instalación directa en Android.
- 📄 [`curso-completo.pdf`](https://github.com/vladimiracunadev-create/python-data-science-program/releases/download/v3.12.0/curso-completo.pdf) (1.375 páginas) y [`curso-completo.pptx`](https://github.com/vladimiracunadev-create/python-data-science-program/releases/download/v3.12.0/curso-completo.pptx) (1.887 diapositivas).
- 🔐 [`SHA256SUMS_v3.12.0.txt`](https://github.com/vladimiracunadev-create/python-data-science-program/releases/download/v3.12.0/SHA256SUMS_v3.12.0.txt) — verificación de integridad.

Licencias por capas: MIT para el software y CC BY-NC-SA 4.0 para el contenido ([LICENSING.md](LICENSING.md)).

---

## 📬 Contacto

<div align="center">

**Vladimir Acuña**

[![GitHub](https://img.shields.io/badge/GitHub-vladimiracunadev--create-181717?style=for-the-badge&logo=github)](https://github.com/vladimiracunadev-create)

</div>
