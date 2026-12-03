# Clase 001 — Instalación de Python 3.12+ y entornos virtuales (venv, uv, conda)

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, *Python Data Science Handbook*, prefacio "Installation Considerations".
> ⏱️ Duración estimada: **90 min** (45 lectura + 45 práctica).
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno deje su máquina lista para trabajar en data science: con **Python 3.12+** instalado correctamente, con **al menos dos gestores de entornos virtuales** funcionando (`venv` nativo + `uv` o `conda`), y con la disciplina de **nunca instalar paquetes en el Python del sistema**. Al final de la clase, deberá poder crear un entorno limpio, activarlo, instalar dependencias declaradas, y reproducirlo exactamente en otra máquina.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Verificar** qué versión de Python tiene su máquina y desde qué ruta se ejecuta (`python -V`, `which python` / `where python`, `sys.executable`).
2. **Crear, activar y destruir** entornos virtuales con `venv`, `uv venv` y `conda create` — y explicar cuándo conviene cada uno.
3. **Instalar dependencias** desde `requirements.txt` y desde `pyproject.toml`, y **congelar** versiones reproducibles (`pip freeze`, `uv pip compile`, `conda env export`).
4. **Diagnosticar** el error más frecuente del principiante: "instalé un paquete pero el import falla" (causa: pip instaló en un Python distinto del que ejecuta el notebook).
5. **Justificar** por qué un entorno virtual por proyecto es no-negociable en data science (reproducibilidad, conflictos de versiones, aislamiento de experimentos).

## 🧩 Prerrequisitos

- Acceso a una terminal (PowerShell en Windows, Terminal en macOS/Linux).
- Permisos para instalar software en la máquina propia.
- **Conocimiento previo:** ninguno. Esta es la primera clase del programa.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Qué es Python "del sistema" y por qué no tocarlo | Romperlo deja tu OS inestable (macOS/Linux lo usan internamente). |
| 2 | Instaladores oficiales vs. `pyenv` / `mise` | Cómo tener varias versiones de Python conviviendo. |
| 3 | `venv` (stdlib) | El más simple, viene incluido — el "default safe". |
| 4 | `uv` (Astral) | Rápido (10–100× pip), reemplazo moderno de pip + virtualenv + pip-tools. |
| 5 | `conda` / `mamba` | Necesario cuando hay dependencias C/CUDA (PyTorch + GPU, geopandas, rdkit). |
| 6 | `requirements.txt` vs `pyproject.toml` vs `environment.yml` | Tres formatos, tres ecosistemas — cuándo usar cuál. |
| 7 | El bug más común: "pip install funciona pero `import` falla" | Diagnóstico con `sys.executable` y `pip -V`. |

## 📂 Dataset / recursos

**No requiere dataset.** Es una clase de setup. Los únicos archivos generados son los propios entornos virtuales (que se ignoran en git vía `.gitignore`).

Recursos externos:
- [Python.org downloads](https://www.python.org/downloads/) — instalador oficial.
- [uv docs](https://docs.astral.sh/uv/) — gestor moderno de Astral.
- [Miniconda](https://docs.conda.io/projects/miniconda/) — instalación mínima de conda (evita Anaconda completo, pesa 3 GB).

## 🧪 Ejercicios

1. **Diagnóstico inicial.** Abre una terminal y reporta: versión de Python (`python -V`), ruta absoluta (`where python` en Windows, `which python` en Unix) y el contenido de `sys.path` ejecutando un script. Anótalo — lo usarás de baseline.
2. **Crea un entorno `venv` llamado `.venv`** en un directorio nuevo, actívalo, instala `numpy==2.1.0` y `pandas==2.2.3`, y verifica con `pip list`. Luego desactívalo y comprueba que `numpy` ya no se importa desde el Python global.
3. **Replica el mismo entorno con `uv`.** Instala uv (`pipx install uv` o el instalador oficial), corre `uv venv`, `uv pip install numpy pandas`, y compara la velocidad contra el paso anterior.
4. **Genera `requirements.txt`** congelando versiones exactas con `pip freeze > requirements.txt`. Borra el entorno, recréalo desde cero y reinstala con `pip install -r requirements.txt`. Verifica que las versiones coinciden.
5. **Provoca y resuelve el bug clásico.** Desde Jupyter (ejecutando con un Python distinto al del venv activo), corre `!pip install seaborn` y luego `import seaborn`. Diagnostica por qué falla (o por qué se instaló en el lugar equivocado) usando `import sys; sys.executable` en una celda.

## 📝 Homework verificable

Entrega un repo (o carpeta zip) con:

- [ ] `README.md` indicando tu OS, versión de Python instalada y gestor elegido (venv / uv / conda).
- [ ] `.gitignore` con `.venv/` y `__pycache__/` (mínimo).
- [ ] `requirements.txt` con exactamente: `numpy>=2.0`, `pandas>=2.2`, `matplotlib>=3.8`, `jupyter>=1.0`.
- [ ] Un script `verify.py` que imprima:
  - `sys.version`
  - `sys.executable`
  - `numpy.__version__`, `pandas.__version__`
- [ ] Output de `python verify.py` pegado al final del `README.md`.

**Criterio de aceptación:** otra persona debe poder clonar tu repo, ejecutar:

```bash
python -m venv .venv
source .venv/bin/activate    # o .venv\Scripts\activate en Windows
pip install -r requirements.txt
python verify.py
```

…y obtener un output similar al que tú reportaste (mismo Python mayor.menor, mismos paquetes importables).

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Terminal | Ventana donde escribís comandos y la computadora responde con texto. |
| Intérprete | El programa `python` que lee tu código y lo ejecuta. |
| Paquete | Código escrito por otras personas que instalás para usarlo (`numpy`, `pandas`). |
| Entorno virtual | Una carpeta con su propio lugar para paquetes, separada del resto. |
| `PATH` | La lista de carpetas donde la terminal busca los programas, en orden. |

**Recorrido de la lección:** el problema → la intuición → qué es un entorno → crearlo y activarlo → comprobarlo desde Python → declarar versiones → diagnóstico → práctica.

### 1. El problema

Tenés dos proyectos. Uno necesita `pandas` 1.5 porque su código es viejo; el otro necesita `pandas` 2.2. Si instalás todo en un único Python, solo puede haber **una** versión de cada paquete: al instalar la segunda, la primera desaparece y el proyecto viejo se rompe sin que lo hayas tocado.

### 2. La intuición

Pensá en una cocina compartida frente a una caja de ingredientes por receta. En la cocina compartida, si alguien cambia la harina, cambian todas las tortas. Con una caja por receta, cada una conserva lo suyo.

- El **Python instalado** es la cocina: hornos y herramientas comunes.
- Cada **entorno virtual** es una caja: sus paquetes y sus versiones.
- El archivo de **dependencias** es la lista de compras que permite armar la caja otra vez.

![Un Python base y dos entornos virtuales con versiones distintas de pandas](img/entornos.svg)

### 3. Qué pasa al crear y activar un entorno

El mecanismo tiene tres pasos y conviene separarlos.

1. **Crear.** `python -m venv .venv` genera una carpeta `.venv` con un archivo `pyvenv.cfg` (anota de qué Python salió), una carpeta de ejecutables (`Scripts` en Windows, `bin` en macOS y Linux) y una carpeta `site-packages` para los paquetes.
2. **Activar.** Antepone la carpeta de ejecutables al `PATH` de **esa** terminal. No instala ni copia nada.
3. **Instalar.** `python -m pip install ...` deja los paquetes en el `site-packages` del Python que ejecutó el comando.

Un ejemplo a mano. Supongamos que el `PATH` tiene `C:\Python312` y después `C:\Windows`. Al escribir `python`, la terminal mira la primera carpeta, encuentra `python.exe` y lo usa. Al activar, el `PATH` pasa a ser `proyecto\.venv\Scripts`, `C:\Python312`, `C:\Windows`. Ahora la **primera** coincidencia es la del entorno. Por eso "gana", y al hacer `deactivate` se quita esa entrada.

![El PATH antes y después de activar un entorno](img/path.svg)

Los comandos, según tu sistema (se muestran como texto porque modifican tu máquina):

```text
# Windows (PowerShell)
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install numpy pandas
deactivate

# macOS / Linux
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install numpy pandas
deactivate
```

Con `uv` la idea es la misma: `uv venv --python 3.12` crea la carpeta y `uv pip install numpy pandas` instala en ella. Con `conda`: `conda create -n lab python=3.12` y `conda activate lab`. Conda suele guardar los entornos en su propia carpeta y puede instalar también bibliotecas que no son de Python.

### 4. Comprobarlo desde Python

Preguntale al propio intérprete dónde está. `sys.prefix` es la carpeta del entorno en uso y `sys.base_prefix` la del Python del que salió: si difieren, estás dentro de un entorno creado con `venv` o `uv`.

```python
import sys

print(sys.version_info[:2])          # versión mayor y menor
print(sys.executable)                # qué archivo está ejecutando este código
en_entorno = sys.prefix != sys.base_prefix
print("¿dentro de un venv?", en_entorno)
```

La salida depende de tu máquina, y justamente por eso es útil. Ahora creemos un entorno descartable en una carpeta temporal, sin `pip` y sin instalar nada, para mirar qué contiene:

```python
import tempfile
import venv
from pathlib import Path

with tempfile.TemporaryDirectory() as carpeta:
    destino = Path(carpeta) / ".venv"
    venv.create(destino, with_pip=False)        # solo la estructura
    config = (destino / "pyvenv.cfg").read_text(encoding="utf-8")
    ejecutables = "Scripts" if sys.platform == "win32" else "bin"
    print((destino / "pyvenv.cfg").exists())    # True
    print((destino / ejecutables).is_dir())     # True
    print(config.splitlines()[0].split("=")[0].strip())   # home
```

La línea `home` apunta al Python base. El entorno guarda rutas de tu máquina, así que **no conviene moverlo ni copiarlo** a otra: se borra y se crea de nuevo.

### 5. Declarar las versiones

Lo que se comparte no es la carpeta sino la lista. Hay dos niveles:

- **Rangos** (`pandas>=2.2`): "me sirve cualquiera desde esta". Van en `pyproject.toml`.
- **Versiones exactas** (`pandas==2.2.3`): "usá justo esta". Salen de `python -m pip freeze`.

Ojo con comparar versiones como si fueran texto. Python compara cadenas carácter por carácter:

```python
print("3.9" > "3.12")                # True: compara "9" contra "1"
print((3, 9) > (3, 12))              # False: compara números
```

Por eso, para exigir una versión mínima en un script, usá `sys.version_info >= (3, 12)` y nunca el texto de `sys.version`.

### 6. Diagnóstico: "lo instalé y el import falla"

Seguí este orden y no adivines:

1. En el lugar donde **falla**, ejecutá `import sys; print(sys.executable)`.
2. En la terminal donde **instalaste**, ejecutá `python -m pip -V`; muestra la carpeta y la versión de Python de ese `pip`.
3. Si las rutas no son del mismo entorno, ahí está el error.
4. Instalá con `ruta\al\python -m pip install paquete`, usando la ruta del paso 1.

Si PowerShell no deja activar, no hace falta activar: podés llamar directo a `.venv\Scripts\python.exe`.

### 7. Cuándo usar cada cosa y qué sigue

- **`venv`**: viene con Python; alcanza para buena parte del curso.
- **`uv`**: mismo flujo, más rápido, y puede descargar versiones de Python.
- **`conda`**: cuando necesitás bibliotecas compiladas que te resulta difícil instalar con `pip`.
- No uses un entorno único para todo: vuelve el problema del principio.

En la **clase 002** vas a conectar este entorno con Jupyter: el notebook tiene que ejecutar con el mismo intérprete donde instalaste.

### Practicá antes de los ejercicios

1. ¿Activar un entorno instala paquetes?
2. En un Python sin conda, si `sys.prefix` y `sys.base_prefix` son iguales, ¿qué significa?
3. ¿Por qué no se versiona `.venv/` en git?
4. ¿Qué imprime `"10" < "9"` y por qué?

**Respuestas**

1. No. Solo cambia variables de esa terminal, sobre todo el `PATH`.
2. Que no estás usando un entorno creado con `venv`.
3. Porque pesa mucho, guarda rutas de tu máquina y se reconstruye con la lista de dependencias.
4. `True`: compara el primer carácter, y `"1"` va antes que `"9"`.

### Ideas para llevarte

- Un proyecto, un entorno.
- Activar reordena el `PATH`; no instala.
- `python -m pip` instala en el Python que nombraste.
- Se comparte la lista de dependencias, no la carpeta.
- Ante la duda, mirá `sys.executable`.

## 📖 Definiciones y características

**Python "del sistema"**
: Intérprete instalado por el OS (macOS y Linux lo traen por default; Windows no). Lo usan herramientas internas del sistema — **modificarlo puede romper el OS**. Regla: nunca instales paquetes ahí.

**Entorno virtual (venv)**
: Carpeta autocontenida con su propio Python ejecutable y sus propios paquetes. Aislada del Python global y de otros venvs. Crear/destruir es barato — uno por proyecto es la norma.

**`pip`**
: Gestor de paquetes oficial de Python. Instala desde PyPI (Python Package Index). Característica clave: **usa el Python con el que se invoca** — siempre prefiere `python -m pip install` sobre `pip install` solo.

**`uv` (Astral)**
: Reemplazo moderno (2024+) escrito en Rust. Ofrece comandos al estilo de pip y venv (`uv pip`, `uv venv`), con algunas diferencias de comportamiento, y es mucho más rápido (el proyecto anuncia **10–100×** frente a pip). Maneja también versiones de Python (reemplazo de pyenv). API: `uv venv`, `uv pip install`, `uv python install 3.12`.

**`conda` / `mamba`**
: Gestor multilenguaje (no solo Python). Maneja también dependencias **binarias C/C++/CUDA** (PyTorch+GPU, geopandas, rdkit). Más pesado pero imprescindible para esos casos. `mamba` es conda en C++ (más rápido).

**`requirements.txt` vs `pyproject.toml` vs `environment.yml`**
: Tres formatos, tres ecosistemas. `requirements.txt` (pip; sirve como lockfile si fija versiones exactas). `pyproject.toml` (estándar moderno PEP 621, declarativo). `environment.yml` (conda).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `ModuleNotFoundError` aunque acabo de instalar el paquete | `pip` y `python` apuntan a Pythons distintos. **Fix**: siempre `python -m pip install <paquete>` para garantizar el mismo Python. |
| `Permission denied` al hacer `pip install` | Estás instalando en el Python del sistema sin sudo. **NO uses sudo** — activa un venv primero. |
| `.venv\Scripts\Activate.ps1 cannot be loaded` (Windows PowerShell) | Execution policy bloquea scripts. **Fix**: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` (una vez). |
| Pip muy lento descargando | Red lenta o servidor PyPI lejano. **Fix**: prueba con `uv` (10–100× más rápido) o mirror más cercano (`pip install -i https://...`). |
| Borré la carpeta `.venv/` y `pip list` sigue mostrando los paquetes | Tu shell aún tiene el PATH del venv borrado y `pip` puede resolver a otro Python (por ejemplo, el global). **Fix**: `deactivate` y abre terminal nueva. |
| `conda activate` no funciona en script no-interactive | conda init requiere shell interactivo. **Fix**: usa `conda run -n <env> <comando>`. |

## ❓ Preguntas frecuentes

**❓ ¿`venv`, `uv` o `conda` — cuál uso?**

**venv** si quieres simplicidad y solo tocas Python puro (stdlib + pandas + numpy + sklearn). **uv** si haces lo mismo pero quieres velocidad — recomendado en 2026. **conda** solo si necesitas dependencias C/CUDA (PyTorch con GPU, geopandas, química).

**❓ ¿Puedo tener `venv` y `conda` en la misma máquina?**

Sí — coexisten. Lo único: no actives ambos a la vez. Tu PATH se confunde y `python` apunta a uno u otro impredeciblemente.

**❓ ¿Por qué `.venv/` en el repo está en `.gitignore`?**

Porque pesa cientos de MB y es reconstruible desde `requirements.txt`/`pyproject.toml`. Versionar el venv duplica el repo y crea conflicto si cambias de OS.

**❓ ¿Debo actualizar pip al crear un venv?**

Sí, primer paso: `python -m pip install --upgrade pip`. El pip dentro de venvs viejos tiene bugs conocidos y es lento.

**❓ ¿Cómo sé en qué venv estoy?**

`python -c "import sys; print(sys.executable)"` o `which python` (Unix) / `where python` (Windows). El prompt suele cambiar (`(.venv) C:\...>`) pero no siempre — confirma con el comando.

**❓ ¿Necesito Python 3.12 específicamente?**

Para este curso, sí (varias features usadas dependen). En general, usa la última estable. Python 3.10 dejó de tener soporte en octubre de 2026.

## 🔗 Referencias

- VanderPlas, *Python Data Science Handbook*, **Preface § "Installation Considerations"**.
- [PEP 405](https://peps.python.org/pep-0405/) — `venv` (especificación oficial).
- [Astral uv — Getting started](https://docs.astral.sh/uv/getting-started/).
- [Conda vs pip vs venv](https://www.anaconda.com/blog/understanding-conda-and-pip) — comparación oficial.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-001-instalacion-de-python-3-12-y-entornos-virtuales-venv-uv-conda-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-001-instalacion-de-python-3-12-y-entornos-virtuales-venv-uv-conda-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 002 — Jupyter y JupyterLab — kernels, magics, debugging, profiling](../002-jupyter-y-jupyterlab-kernels-magics-debugging-profiling/README.md)
