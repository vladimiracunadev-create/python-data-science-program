# Clase 005 — VS Code / Cursor para Python y Jupyter

> Parte: **0 — Prerrequisitos** · Fuente: VS Code Python docs · Cursor docs · *The Pragmatic Programmer* cap. "Power Editing".
> ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno deje de usar VS Code como Notepad y lo configure como un IDE serio para Python + Jupyter: selector de intérprete, debugger gráfico, linter (ruff), formatter (ruff format), tests integrados y notebooks editables. Bonus: cuándo conviene Cursor (VS Code + IA integrada).

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Configurar VS Code** con la extensión Python + Jupyter, seleccionando el intérprete del venv del proyecto.
2. **Debuggear** un script Python paso a paso desde el panel gráfico (breakpoints, watch, call stack).
3. **Editar y ejecutar notebooks** sin Jupyter web — con autocompletado, type hints y debug de celda.
4. **Configurar ruff** como linter + formatter (reemplaza black + isort + flake8 en un solo tool).
5. **Decidir cuándo usar Cursor** (idéntico a VS Code + IA integrada con autorización por chat).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Selección de intérprete por workspace | El bug "funciona en terminal pero no en VS Code" se evita aquí. |
| 2 | Debugger gráfico vs `print` | Breakpoints, watch, evaluación expresiones — mucho más rápido. |
| 3 | Notebooks nativos en VS Code | Mejor UX que Jupyter web para edición; mismo backend. |
| 4 | ruff = linter + formatter en uno | Reemplaza black/isort/flake8 y parte de pylint. Más rápido (Rust). |
| 5 | Tests integrados (`pytest`) | Run/debug tests con un click; coverage inline. |
| 6 | Extensiones esenciales | Python, Jupyter, GitLens, ruff, Even Better TOML. |
| 7 | Cursor: cuándo sí | Cuando quieres pair-programming con IA sin salir del editor. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Editor | Programa donde escribís el código. |
| Intérprete | El Python que lo ejecuta; el editor solo lo llama. |
| Linter | Revisa el código sin ejecutarlo y señala problemas. |
| Formateador | Reordena espacios y saltos de línea con un estilo fijo. |
| Breakpoint | Línea donde pedís que la ejecución se detenga. |

**Recorrido de la lección:** el problema → quién hace qué → configurar el proyecto → qué ve un linter → depurar un error → diagnóstico → práctica.

### 1. El problema

El código corre en la terminal pero el editor subraya `import pandas`, o al revés. Y cuando un promedio da mal, llenás el archivo de `print`. Ambas cosas se resuelven entendiendo qué herramienta hace cada tarea.

### 2. La intuición

El editor es el tablero de un auto: muestra y controla, pero no es el motor. El motor es el **intérprete** que elegiste. Si el tablero está conectado a otro motor, los indicadores confunden.

![El editor delega en el intérprete, el linter y el depurador](img/piezas.svg)

### 3. Configurar un proyecto

1. Abrí la **carpeta** del proyecto, no un archivo suelto.
2. Instalá las extensiones Python, Jupyter y Ruff.
3. Con `Ctrl+Shift+P` elegí **Python: Select Interpreter** y señalá el de `.venv`.
4. Abrí una terminal nueva y comprobá `sys.executable`.

La configuración compartida va en `.vscode/settings.json`:

```json
{
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff",
    "editor.formatOnSave": true
  },
  "python.testing.pytestEnabled": true
}
```

Cursor se basa en VS Code y muchos de estos pasos son iguales; su catálogo de extensiones no es idéntico, así que revisá que estén las que usás. Si usás funciones de IA, leé el código que proponen antes de aceptarlo y no le entregues secretos.

### 4. Qué puede ver una herramienta sin ejecutar

Un linter lee el código como estructura. Con el módulo `ast` podemos hacer uno diminuto que busca imports sin usar:

```python
import ast

codigo = """
import math
import statistics

def promedio(xs):
    return statistics.mean(xs)
"""

arbol = ast.parse(codigo)                   # analiza, no ejecuta
importados = {alias.name for nodo in ast.walk(arbol)
              if isinstance(nodo, ast.Import) for alias in nodo.names}
usados = {nodo.id for nodo in ast.walk(arbol) if isinstance(nodo, ast.Name)}
print(sorted(importados - usados))          # ['math']
```

Ruff hace esto y muchísimo más. Lo que **no** puede saber es si tu fórmula es la que querías: para eso están los tests y el depurador.

Un formateador cambia la apariencia y no el significado. En este ejemplo se puede comprobar:

```python
feo = "total=( 1+2 )*3"
lindo = "total = (1 + 2) * 3"
print(ast.dump(ast.parse(feo)) == ast.dump(ast.parse(lindo)))   # True
```

### 5. Depurar un error que no lanza excepción

Queremos el promedio de las notas aprobadas (4 o más) de `[8, 2, 6]`. A mano: `(8 + 6) / 2 = 7`.

```python
def promedio_aprobadas(notas):
    suma = 0
    for nota in notas:
        if nota >= 4:
            suma += nota
    return suma / len(notas)        # error: divide por todas

print(round(promedio_aprobadas([8, 2, 6]), 2))   # 4.67, esperábamos 7
```

No hay traceback: el programa "funciona". Con el depurador:

1. Clic a la izquierda del número de la línea del `return` (o `F9`) para poner el breakpoint.
2. `F5` para ejecutar en modo depuración.
3. Al detenerse, mirás **Variables**: `suma` vale `14` y la lista `notas` tiene 3 elementos.
4. El numerador es correcto; el error está en el denominador.

![Ejecución detenida en el return con los valores de las variables](img/depurar.svg)

La corrección:

```python
def promedio_aprobadas(notas):
    aprobadas = [n for n in notas if n >= 4]
    if not aprobadas:               # caso límite: nadie aprobó
        return None
    return sum(aprobadas) / len(aprobadas)

assert promedio_aprobadas([8, 2, 6]) == 7
assert promedio_aprobadas([1, 2]) is None
print(promedio_aprobadas([8, 2, 6]))        # 7.0
```

Los dos `assert` pueden convertirse en un test, para que el error no vuelva.

| Tecla | Acción |
|---|---|
| `F10` | Ejecuta la línea sin entrar en las funciones. |
| `F11` | Entra en la función. |
| `Shift+F11` | Termina la función actual y vuelve. |
| `F5` | Continúa hasta el próximo breakpoint. |

### 6. Diagnóstico

1. **Import subrayado:** intérprete equivocado o paquete no instalado en él.
2. **La terminal usa otro Python:** cerrala y abrí una nueva tras elegir intérprete.
3. **No formatea al guardar:** revisá el formateador por defecto de Python.
4. **El breakpoint se ignora:** ejecutaste sin depuración (`Ctrl+F5`).
5. **No aparecen tests:** revisá nombres `test_*.py` y que `pytest` esté instalado.

### 7. Cuándo usarlo y qué sigue

El depurador conviene cuando no sabés en qué punto un valor se vuelve incorrecto. Para revisar una sola variable en un script corto, un `print` sigue siendo válido. El editor ayuda, pero tu proyecto debe funcionar también desde la terminal.

En la **clase 006** empezás con el lenguaje: tipos, estructuras y control de flujo. Usá el depurador para mirar cómo cambian las variables.

### Practicá antes de los ejercicios

1. ¿Elegir un intérprete instala paquetes como `pandas`?
2. ¿Un linter detecta que dividiste por el número equivocado?
3. ¿Qué diferencia hay entre `F10` y `F11`?
4. ¿Qué conviene mirar primero en el breakpoint del ejemplo?

**Respuestas**

1. No. Indica qué Python usar.
2. En general no: el código es válido.
3. `F10` pasa por encima de la llamada; `F11` entra en ella.
4. El numerador y el denominador por separado.

### Ideas para llevarte

- El editor no es el intérprete.
- Abrí carpetas, no archivos sueltos.
- Linter y formateador no reemplazan a los tests.
- Antes de depurar, escribí qué resultado esperás.

## 📖 Definiciones y características

**Workspace**
: Concepto de VS Code = una carpeta (o conjunto de carpetas) con configuración asociada en `.vscode/settings.json`. La configuración del workspace **override** a la del usuario. Característica: pones `.vscode/` en git para que todos los colaboradores hereden la misma config.

**Intérprete Python**
: Ejecutable concreto (`/path/to/.venv/bin/python`). VS Code recuerda **uno por workspace**. Es el origen del 90% de los "funciona en mi máquina" entre IDE y terminal.

**ruff**
: Linter + formatter en un solo binario, escrito en Rust. Reemplaza black + isort + flake8 + (parte de) pylint con un único tool 10–100× más rápido. Config en `[tool.ruff]` de `pyproject.toml`.

**Breakpoint**
: Marca en una línea (F9) que pausa la ejecución cuando llega ahí. Permite inspeccionar variables, paso a paso, evaluar expresiones — mil veces más eficiente que `print`.

**`launch.json`**
: Config de debug de VS Code. Define perfiles: "debug archivo actual", "debug tests", "debug Django", etc. Cada perfil tiene su `program`, `args`, `env`, `justMyCode`.

## 📂 Dataset / recursos

Sin dataset externo. Usamos un script Python con un bug intencional para practicar debug gráfico, y un notebook trivial para verificar autocompletado/type hints.

## 🧪 Ejercicios

**1.** **Selecciona intérprete.** En VS Code: `Ctrl+Shift+P` → "Python: Select Interpreter" → elige el del `.venv` del proyecto. Verifica con `print(sys.executable)` en una celda.

**2.** **Debug paso a paso.** Toma un script con un bug, pon breakpoint (F9), ejecuta con F5, navega con F10 (next), F11 (step in), Shift+F11 (step out). Inspecciona variables en panel.

**3.** **Configura ruff.** En `pyproject.toml`: `[tool.ruff]` con `line-length = 100`, `[tool.ruff.lint]` con `select = ["E", "F", "I", "UP"]`. Habilita format on save.

**4.** **Edita un notebook.** Abre `notebook.ipynb` en VS Code, ejecuta una celda, comprueba que el autocompletado funciona con type hints de pandas.

**5.** **Tests con un click.** Instala `pytest`, crea `tests/test_simple.py` con 2 tests (uno OK, uno FAIL). Usa el panel "Testing" para correr/debuggear.

## 📝 Homework verificable

Repo con `pyproject.toml` que incluye `[tool.ruff]`, `.vscode/settings.json` con `python.defaultInterpreterPath` y format-on-save habilitado, screenshot del debugger gráfico mostrando un breakpoint activo y variables inspeccionadas.

**Criterio de aceptación:** Otro alumno clona el repo, abre en VS Code, y al guardar un .py se aplica ruff format automáticamente. El screenshot muestra al menos 1 breakpoint y la variable inspeccionada.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| "Python interpreter is not selected" al abrir un .py | Workspace nuevo, VS Code no eligió uno. **Fix**: `Ctrl+Shift+P` → "Python: Select Interpreter" → elige el del `.venv` del proyecto. VS Code recuerda la elección por workspace (no la escribe en `settings.json`). |
| Format-on-save no aplica ruff aunque está instalado | Falta declarar ruff como formatter por default para Python. **Fix**: en `settings.json`, `"[python]": { "editor.defaultFormatter": "charliermarsh.ruff" }` y `"editor.formatOnSave": true`. |
| Debugger arranca pero se salta mis breakpoints | Estás corriendo el archivo (Ctrl+F5 = sin debug) en vez de debug (F5). O `justMyCode: true` está saltando código que vive en librerías que sí querías inspeccionar. |
| Tests no aparecen en el panel "Testing" | VS Code no detectó pytest. **Fix**: `Ctrl+Shift+P` → "Python: Configure Tests" → pytest → carpeta `tests`. O añade `[tool.pytest.ini_options] testpaths = ["tests"]` en `pyproject.toml`. |
| Cambié interpreter y los imports siguen rotos | VS Code cachea symbols del intérprete viejo. **Fix**: `Ctrl+Shift+P` → "Python: Restart Language Server". Si persiste, recarga la ventana (`Reload Window`). |

## ❓ Preguntas frecuentes

**❓ ¿VS Code o Cursor?**

Cursor = VS Code + IA integrada (chat con contexto del repo, edición multi-archivo). Si pagas Copilot o no te interesa IA, quédate en VS Code. Si quieres pair-programming con IA sin saltar a otra app, Cursor. La mayoría de las extensiones funcionan, pero el catálogo no es idéntico.

**❓ ¿Debo commitear `.vscode/`?**

**Sí** la parte compartida: `settings.json` (interpreter path relativo, formatter, etc.), `extensions.json` (recomendaciones). **No** lo personal: `.vscode/launch.json` con paths absolutos del tester.

**❓ ¿Notebook en VS Code o en JupyterLab?**

VS Code para escribir/refactorizar (autocomplete con type hints, debug por celda, git inline). JupyterLab cuando alguien necesita un navegador y no quiere instalar VS Code (alumno, demo en proyector).

**❓ ¿Para qué `justMyCode: false`?**

Por default, el debugger se salta código de librerías de terceros (numpy, pandas) — útil para no perderte. Pero a veces el bug viene **desde dentro de pandas** (datos malformados); con `false` puedes entrar a ver.

**❓ ¿Ruff reemplaza todo el stack? ¿No necesito black?**

Sí — `ruff format` es drop-in replacement de black (mismo output prácticamente). Mismo con isort (`ruff check --select I --fix`) y flake8 (`ruff check`). Único caso donde aún conviene black: si tu org ya tiene CI con black configurado y no quieres tocar.

## 🔗 Referencias

- [VS Code Python docs](https://code.visualstudio.com/docs/python/python-tutorial)
- [VS Code Jupyter docs](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)
- [ruff docs](https://docs.astral.sh/ruff/)
- [Cursor docs](https://docs.cursor.com/)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-005-vs-code-cursor-para-python-y-jupyter-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-005-vs-code-cursor-para-python-y-jupyter-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 006 — Python: tipos, estructuras, control de flujo](../006-python-tipos-estructuras-control-de-flujo/README.md)
