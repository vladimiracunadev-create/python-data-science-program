<div align="center">

# ✅ Guía de evaluación rápida

### **Para institución, evaluador técnico, reclutador o docente externo**

[![Tiempo](https://img.shields.io/badge/recorrido-10%20min-3fb950?style=for-the-badge)](#%EF%B8%8F-recorrido-de-10-minutos)
[![Técnico](https://img.shields.io/badge/t%C3%A9cnico-30%20min-7c5cff?style=for-the-badge)](#-inventario-real-del-producto)
[![Honestidad](https://img.shields.io/badge/estado-honesto-f59e0b?style=for-the-badge)](#-executive-summary)

</div>

---

## 🎯 Executive summary

Este repositorio es una **pauta avanzada y completa de Python y Data Science** organizada en 232 clases y 9 partes. La pauta está derivada de referentes profesionales: *Hands-On ML* (Géron, 3ª ed.), *Python Data Science Handbook* (VanderPlas), *Designing ML Systems* (Huyen), *ISLP* (James et al) y *Fairness and ML* (Barocas/Hardt/Narayanan).

```
v3.12.0:  232 clases · 9 partes · explicación paso a paso con diagramas en cada clase · glosario de 1.421 términos
```

Incluye laboratorio interactivo local (Flask), app de escritorio nativa para Windows, app Android y una familia documental que distingue producto, operación y seguridad.

**Estado honesto (v3.12.0, diciembre 2026):** las 232 clases tienen README con Explicación paso a paso (483 diagramas SVG), Definiciones, Errores comunes y FAQ, y su cuaderno comentado; las 9 partes tienen README pedagógico y hay un [glosario](glosario/README.md). En la verificación, 178 cuadernos ejecutaron completos y 54 no se pudieron ejecutar por librerías ausentes (se revisaron por lectura). Los datos legales de la clase 227 y algunas citas están pendientes de confirmar en la fuente. Ver el [currículo en GitHub Pages](https://vladimiracunadev-create.github.io/python-data-science-program/clases/).

---

## 💪 Lo que demuestra hoy

| Área | Evidencia concreta | Dónde verla |
|---|---|---|
| Diseño curricular profesional | 232 clases en 9 partes con prerrequisitos, ML, DL, MLOps, ética, capstones | `classes/README.md` · `docs/syllabus.md` |
| Fuentes acreditadas del currículo | pauta derivada de 5 libros referentes en el campo | `docs/syllabus.md` |
| Laboratorio operativo | Flask shell + kernel Jupyter real (`jupyter_client`) ejecutando notebooks reales del currículo | `app/` → `uv run python run_program.py` |
| Distribución de escritorio | App nativa Windows con PySide6 / Qt puro (v3.12.0) — sin web, sin localhost, sin WebView; viewer del currículo con tree + cabecera de clase + tabs Clase/Notebook, la clase renderizada en HTML | `installer/` · `launcher.py` · `app_desktop/` |
| Distribución móvil | App Android Expo/React Native (232 clases embebidas, pestaña Lección) | `mobile/` |
| Portal público funcional | GitHub Pages con portal del alumno + vista institucional | `site/` |
| Postura de seguridad | Validación de slugs, timeout de ejecución, CSP estricto, sin CDN externas | `SECURITY.md` · `app/app.py` |
| CI/CD activo | Tests + lint + build de contenedor + SAST en GitHub Actions | `.github/workflows/` |
| Documentación auditada | Arquitectura, operación, pedagogía y seguridad como documentos separados | `docs/` |

---

## ⏱️ Recorrido de 10 minutos

```
1. README.md                        → qué es, estado actual, superficies, inicio rápido
2. docs/syllabus.md                 → pauta completa de 232 clases
3. classes/README.md                → índice navegable
4. docs/CATALOGO_PRODUCTO.md        → qué superficies existen y qué entrega cada una hoy
5. docs/ARQUITECTURA_PRODUCTO.md    → capas, diagramas de flujo, fronteras
6. SECURITY.md                      → qué está protegido y qué límites se declaran
```

---

## 📦 Inventario real del producto

### Currículo

| Parte | Tema | Clases | Estado |
|---|---|---|---|
| 0 | Prerrequisitos | 49 | 🟢 **completa · README + cuaderno** |
| 1 | Machine Learning clásico | 50 | 🟢 **completa · README + cuaderno** |
| 2 | Deep Learning | 75 | 🟢 **completa · README + cuaderno** |
| 3 | Estadística inferencial | 19 | 🟢 **completa · README + cuaderno** |
| 4 | MLOps | 14 | 🟢 **completa · README + cuaderno** |
| 5 | Ingeniería de datos | 8 | 🟢 **completa · README + cuaderno** |
| 6 | Recomendadores | 7 | 🟢 **completa · README + cuaderno** |
| 7 | Ética, fairness, privacidad | 6 | 🟢 **completa · README + cuaderno** |
| 8 | Capstones | 4 | 🟢 **completa · README + cuaderno** |
| | **Total** | **232** | 232 README + 232 cuadernos (178 ejecutaron completos; 54 sin ejecutar) |

**232/232 clases desarrolladas**: cada clase trae `README.md` con objetivo, resultados, temas, dataset, **🧠 Explicación paso a paso**, **📖 Definiciones**, ejercicios, homework, **⚠️ Errores comunes**, **❓ FAQ** y referencias, más `notebook.ipynb` (datos sintéticos, seed 42). El [estándar pedagógico](GUIA_PEDAGOGICA.md) se verifica con `scripts/check_lessons.py` y `scripts/audit_notebooks.py`.

### Datasets sintéticos

| Dataset | Descripción |
|---|---|
| ventas_tienda.csv | Ventas multitienda con categorías y medios de pago |
| retencion_clientes.csv | Serie mensual de altas, bajas e ingresos |
| soporte_tickets.csv | Tickets por categoría, prioridad y canal |
| transporte.csv | Viajes con origen, destino y retrasos |
| estudiantes.csv | Registro académico con asistencia y evaluaciones |
| comentarios_productos.csv | 100 reseñas en español con etiqueta de sentimiento |

### Distribuciones disponibles

| Superficie | Estado |
|---|---|
| Portal del alumno (GitHub Pages) | operativo |
| Vista institucional (GitHub Pages) | operativo |
| Laboratorio de ejecución Python (Flask + kernel Jupyter) | operativo |
| App Windows (PySide6 Qt nativa) | ✅ [ZIP portable v3.12.0](https://github.com/vladimiracunadev-create/python-data-science-program/releases/tag/v3.12.0) (~281 MB), clase renderizada en HTML; sin instalador `.exe` |
| App Android (Expo/React Native) | ✅ [APK debug v3.12.0](https://github.com/vladimiracunadev-create/python-data-science-program/releases/tag/v3.12.0) (versionCode 43) — 232 clases embebidas, pestaña Lección |

---

## 🏆 Señales de madurez

| Señal | Dónde se ve |
|---|---|
| Rutas por audiencia | [INDEX.md](INDEX.md) |
| Fuente de verdad del producto | [CATALOGO_PRODUCTO.md](CATALOGO_PRODUCTO.md) |
| Pauta curricular profesional | [syllabus.md](syllabus.md) |
| Arquitectura con diagramas Mermaid | [ARQUITECTURA_PRODUCTO.md](ARQUITECTURA_PRODUCTO.md) |
| Operación reproducible y smoke checks | [../RUNBOOK.md](../RUNBOOK.md) |
| Seguridad declarada y honesta | [../SECURITY.md](../SECURITY.md) |
| CI/CD visible y rastreable | `.github/workflows/` |
| Historial de cambios | [../CHANGELOG.md](../CHANGELOG.md) |
| Capa pública no técnica | `site/` · `site/product/` |

---

## 🚫 Lo que este repositorio no vende

- una plataforma multiusuario endurecida para internet abierta;
- un LMS con autenticación, roles y seguimiento centralizado;
- cuadernos 100% verificados en ejecución (54 requieren librerías que no estaban disponibles);
- contenido de uso comercial libre: es CC BY-NC-SA 4.0 ([licencias](../LICENSING.md));
- la app Android en producción (APK debug, producción está en roadmap);
- personalización ilimitada antes de definir condiciones reales.

---

## 🎓 Conclusiones que una evaluación justa puede sacar

- la **pauta cubre un currículo de Data Science avanzado y empleable en 2026** (incluye LLMs, MLOps real, inferencia causal, fairness — temas ausentes en programas más superficiales);
- existe coherencia entre contenido, laboratorio, distribución y documentación;
- haber construido primero la estructura y después el contenido evidencia capacidad de **diseñar el producto antes de implementarlo**;
- el valor no depende de una tecnología puntual sino de la mediación pedagógica y el criterio de diseño curricular.
