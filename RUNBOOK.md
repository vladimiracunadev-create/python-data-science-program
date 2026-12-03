<div align="center">

# 🛠️ RUNBOOK

### **Operación diaria · Smoke checks · Recuperación básica**

[![Health](https://img.shields.io/badge/endpoints-%2Fhealth%20%2Fready-3fb950?style=for-the-badge)](#-smoke-checks-m%C3%ADnimos)
[![Local](https://img.shields.io/badge/host-127.0.0.1-7c5cff?style=for-the-badge)](#variables-de-entorno-disponibles-modo-desarrollo-y-docker)

</div>

---

## 🚀 Arranque estándar

### 🖥️ App de escritorio Windows (usuarios finales)

Ejecutar directamente el binario distribuido:

```bat
PythonDSProgram.exe
```

Abre una ventana Qt nativa (PySide6). No aparece consola, no se abre ningún navegador, no se levanta servidor HTTP ni se reserva puerto local.

**Requisitos en el PC del usuario:** ninguno — el bundle PyInstaller incluye PySide6 + Qt completos. No requiere Python, Edge WebView2 ni runtime adicional.

### 🐍 Modo desarrollo (desde el repositorio)

```powershell
uv sync
uv run python run_program.py
```

Levanta Flask en `http://127.0.0.1:8000` y abre el navegador automáticamente cuando el servidor responde `/health`. Ctrl+C para detener.

### 🐳 Docker Compose

```powershell
docker compose up --build
```

### 🛡️ Docker endurecido

```powershell
docker compose -f docker-compose.prod.yml up -d --build
```

---

## 🩺 Smoke checks mínimos

Los smoke checks aplican al **laboratorio de ejecución Python** (modo desarrollo en puerto 8000 o Docker). La app Windows nativa (`PythonDSProgram.exe`) **no levanta servidor HTTP**, no tiene endpoints — para verificarla, abrir el ejecutable y comprobar que el QTreeView lista las 9 partes y abre una clase.

### 💚 Health

```powershell
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:8000/health
```

Respuesta esperada: `{"service": "python-data-science-program", "status": "ok"}`

### ✅ Readiness

```powershell
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:8000/ready
```

Respuesta esperada: `{"classes": 232, "parts": 9, "service": "python-data-science-program", "status": "ready"}`

### 📚 Catálogo de clases

```powershell
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:8000/api/classes
```

Debe devolver un array con las 232 clases.

### ⚡ Ejecución básica

```powershell
$k = (Invoke-RestMethod -Method Post http://127.0.0.1:8000/api/kernel/start).kernel_id
Invoke-RestMethod -Method Post -ContentType 'application/json' `
  -Body '{"code":"import pandas as pd; print(pd.__version__)"}' `
  "http://127.0.0.1:8000/api/kernel/$k/execute"
Invoke-RestMethod -Method Delete "http://127.0.0.1:8000/api/kernel/$k"
```

La respuesta de `execute` debe traer la versión de pandas en sus outputs, sin errores.

---

## 🧪 Validaciones del repositorio

```powershell
uv run pytest                                  # suite completa
uv run ruff check .                            # lint
uv run bandit -r app run_program.py launcher.py -x app/saved_notebooks
uv run python scripts/check_links.py
uv run python scripts/verify-sources
```

---

## 📦 Build de distribución

```bat
build_windows.bat
```

Genera:
- 💾 `dist/PythonDSProgram/PythonDSProgram.exe` — ejecutable principal (Qt nativo)
- 🗜️ `release_artifacts/PythonDSProgram_windows_portable_v3.12.0.zip` — portable (ZIP, ~281 MB)
- 📦 `dist_installer/PythonDSProgram_Setup_v3.12.0.exe` — instalador (requiere Inno Setup 6; no se incluyó en el release v3.12.0)

> 📖 Ver [docs/BUILD_INSTALLER.md](docs/BUILD_INSTALLER.md) para detalle completo.

---

## 🚨 Incidentes comunes

| ⚠️ Incidente | 🔍 Qué revisar |
|---|---|
| 🖥️ App Windows nativa no abre ventana | revisar logs en consola corriendo `uv run python launcher.py` desde el repo para ver el error de Qt/PySide6 |
| ❌ App Windows muestra una clase vacía | verificar que `classes/` se incluyó en el bundle PyInstaller (`program.spec`, sección `datas`) |
| 🐍 Modo dev: app no levanta | validar dependencias con `uv sync` |
| 🔌 Modo dev: puerto 8000 ocupado | cambiar `PROGRAM_PORT=XXXX` antes de lanzar |
| ⏱️ Celda queda colgada | a los 60 s se interrumpe; usar los botones Interrumpir o Reiniciar kernel |
| 🐳 Docker expone mal el puerto | confirmar mapeo `127.0.0.1:8000:8000` en compose |
| 🌐 GitHub Pages no se publica | confirmar que el workflow corre sobre `main` y que `site/` existe |
| 📦 Build PyInstaller falla | asegurar que PySide6 está instalado: `uv sync --group build` |

---

## 🛑 Apagado

### 🖥️ App Windows nativa

Cerrar la ventana Qt normalmente. El proceso PySide6 se cierra limpio (no hay Flask ni hilos daemon que apagar).

### 🐍 Modo desarrollo

`Ctrl+C` en la terminal donde corre `uv run python run_program.py`.

### 🐳 Docker

```powershell
docker compose down
docker compose -f docker-compose.prod.yml down
```

---

## 🩹 Recuperación básica

- 🔄 si un kernel queda en estado inconsistente, reiniciarlo desde la UI o reiniciar la app;
- ✅ si cambia el material de clases, volver a ejecutar smoke checks de `/ready` y `/api/classes`;
- 📋 si falla un smoke check después de cambios de código, revisar `pytest` y los logs del servidor.

---

## 🔧 Variables de entorno disponibles (modo desarrollo y Docker)

| 🔤 Variable | 📌 Default | 📝 Descripción |
|---|---|---|
| `PROGRAM_HOST` | `127.0.0.1` | 🌐 dirección de escucha del servidor |
| `PROGRAM_PORT` | `8000` | 🔌 puerto del servidor |

> 🖥️ La app Windows nativa (`PythonDSProgram.exe`) no usa estas variables: no levanta servidor HTTP.
