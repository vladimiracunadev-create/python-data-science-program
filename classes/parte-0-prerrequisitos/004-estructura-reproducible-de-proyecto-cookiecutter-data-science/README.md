# Clase 004 — Estructura reproducible de proyecto (cookiecutter-data-science)

> Parte: **0 — Prerrequisitos** · Fuente: cookiecutter-data-science v2 · *Hidden Technical Debt in ML Systems* (Sculley et al., 2015).
> ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno deje de crear proyectos como "una carpeta con notebooks" y empiece a usar una estructura estándar que separa código, datos, modelos, notebooks de exploración y documentación. Esto no es estética — es lo que permite que un compañero entienda el proyecto en 5 minutos y que el código viva más allá del notebook donde nació.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Generar** un proyecto con la plantilla `cookiecutter-data-science` (CCDS v2).
2. **Justificar** la separación `data/raw` (inmutable) ↔ `data/interim` ↔ `data/processed`.
3. **Mover código** de un notebook a `src/` cuando deja de ser exploratorio.
4. **Documentar** dependencias en `pyproject.toml` (no en `requirements.txt` suelto).
5. **Reconocer** los olores de un proyecto mal estructurado (notebooks con números 01/02/03, código duplicado, datos en git).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Estructura CCDS v2 | Convención > improvisación. |
| 2 | `data/raw` es sagrado | Nunca se modifica; siempre se puede regenerar todo desde ahí. |
| 3 | `notebooks/` vs `src/` | Exploración vs producción. |
| 4 | `pyproject.toml` como fuente de verdad de deps | Reemplaza `requirements.txt` suelto. |
| 5 | `Makefile` como interfaz | `make data`, `make train`, `make test` — lo lee humano y máquina. |
| 6 | Olores típicos | `Untitled27.ipynb`, datos en git, `final_FINAL_v2.py`. |

## 📌 Complemento: Testing con pytest

El folder `tests/` que genera CCDS suele quedar vacío — y es un error. Un data scientist necesita tests por tres razones concretas: las funciones de feature engineering se reusan en producción y un bug silencioso te corrompe el dataset; los pipelines reproducibles se rompen sin avisar cuando cambias una dependencia; y al refactorizar código de notebook a `src/` querés saber que el comportamiento sigue siendo el mismo. Tests bien escritos son la red que te deja moverte rápido sin romper lo que ya funciona.

**Estructura mínima:** archivos `test_*.py` dentro de `tests/`, funciones `test_*()` adentro, y `assert` para verificar. pytest descubre todo automáticamente.

| Concepto | Para qué sirve |
|---|---|
| `assert` | Verificación básica: `assert resultado == esperado`. Si falla, pytest muestra ambos valores. |
| `pytest.fixture` | Datos o objetos reutilizables entre tests (ej.: un DataFrame de prueba). |
| `pytest.mark.parametrize` | Corre el mismo test con varios inputs distintos. |
| `pytest.raises` | Verifica que una función levante la excepción esperada. |
| `conftest.py` | Fixtures compartidas entre varios archivos de test, sin imports. |
| `--cov` | Reporta cobertura de código (requiere `pytest-cov`). |

**Mini-ejemplo.** Función en `src/mi_proyecto/features.py`:

```python
def normalize(x):
    return (x - x.mean()) / x.std()
```

Test en `tests/test_features.py`:

```python
import numpy as np
import pandas as pd
from mi_proyecto.features import normalize

def test_normalize_media_cero():
    s = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0])
    result = normalize(s)
    assert np.isclose(result.mean(), 0.0)
    assert np.isclose(result.std(), 1.0)
```

**Correr los tests:** `pytest -v` para ver todo lo que corre, `pytest --cov=src tests/` para incluir cobertura.

**¿Qué testear en DS?** Funciones puras de transformación (limpieza, encoding, feature engineering) **sí** — son determinísticas y rápidas. Modelos entrenados con aleatoriedad **no** se testean directamente sobre métricas exactas; o fijás `random_state`/seeds y verificás contra un valor congelado, o usás snapshots tolerantes (`pytest.approx`). Lo que importa es testear la lógica que escribiste, no reinventar `scikit-learn`.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Datos crudos | Los datos tal como llegaron. |
| Pipeline | Pasos que transforman una entrada en un resultado, en orden. |
| Módulo | Archivo `.py` que se puede importar. |
| Ruta relativa | Ubicación escrita a partir de otra carpeta, no desde la raíz de tu disco. |
| Reproducible | Otra persona obtiene el mismo resultado siguiendo los pasos. |

**Recorrido de la lección:** el problema → la intuición → la estructura → un proyecto en miniatura → comprobar la reproducibilidad → pasar a módulos → diagnóstico → práctica.

### 1. El problema

Una carpeta tiene `datos.csv`, `datos_limpio.csv`, `datos_limpio2.csv` y cinco notebooks. Para actualizar el informe hay que recordar qué se ejecutó y en qué orden. Si alguien editó el CSV a mano, no queda rastro.

### 2. La intuición

Una cocina ordenada separa la despensa, la mesa de preparación y los platos servidos. Nadie devuelve verdura picada a la despensa como si estuviera entera.

- `data/raw`: la despensa. Se lee, **nunca** se modifica.
- `data/interim`: preparación a medio camino.
- `data/processed`: lo listo para analizar o entrenar.

![Flujo de datos desde raw hasta processed y resultados](img/flujo.svg)

La regla que sostiene todo: **lo que se deriva de `raw` se puede borrar y regenerar con código**.

### 3. La estructura

![Carpetas principales de un proyecto de ciencia de datos y para qué sirve cada una](img/carpetas.svg)

| Carpeta o archivo | Pregunta que responde |
|---|---|
| `notebooks/` | ¿Qué exploré? |
| `mi_proyecto/` o `src/` | ¿Qué código se reutiliza? |
| `models/` | ¿Qué modelos entrené? |
| `reports/` | ¿Qué entrego? |
| `tests/` | ¿Cómo sé que sigue funcionando? |
| `pyproject.toml` | ¿Qué necesita para ejecutarse? |

La plantilla CCDS v2 nombra la carpeta de código como tu módulo; `src/<proyecto>/` es otra convención muy usada. Elegí una y sostenela. La plantilla es un punto de partida: una carpeta vacía "porque venía" no aporta.

### 4. Un proyecto en miniatura

Armamos uno en una carpeta temporal: tres ventas, una de ellas sin monto.

```python
import csv
import hashlib
import tempfile
from pathlib import Path

carpeta = tempfile.TemporaryDirectory()
raiz = Path(carpeta.name)
for sub in ("data/raw", "data/processed"):
    (raiz / sub).mkdir(parents=True)

crudo = raiz / "data/raw/ventas.csv"
crudo.write_text("producto,monto\nmate,10\nyerba,\ntermo,35\n", encoding="utf-8")

def huella(ruta):
    return hashlib.sha256(ruta.read_bytes()).hexdigest()

huella_original = huella(crudo)
```

La **huella** (hash) es un resumen del contenido: si cambia un solo byte, cambia la huella. Ahora el paso de limpieza, escrito como función que recibe rutas:

```python
def limpiar(entrada, salida):
    with entrada.open(encoding="utf-8", newline="") as f:
        filas = list(csv.DictReader(f))
    validas = [fila for fila in filas if fila["monto"]]   # regla explícita
    with salida.open("w", encoding="utf-8", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=["producto", "monto"])
        escritor.writeheader()
        escritor.writerows(validas)
    return len(filas), len(validas)

limpio = raiz / "data/processed/ventas.csv"
print(limpiar(crudo, limpio))        # (3, 2): una fila descartada
```

A mano: entran 3 filas, `yerba` no tiene monto, salen 2 y suman `10 + 35 = 45`. La regla quedó escrita en código, así que se puede discutir y cambiar.

### 5. Comprobar la reproducibilidad

Borramos el resultado, lo regeneramos y comparamos huellas:

```python
primera = huella(limpio)
limpio.unlink()                              # se puede borrar sin miedo
limpiar(crudo, limpio)
print(huella(limpio) == primera)             # True: mismo resultado
print(huella(crudo) == huella_original)      # True: raw intacto
```

En proyectos reales también influyen las versiones de las bibliotecas, las semillas aleatorias y los datos de origen. La estructura ayuda, pero no garantiza nada por sí sola.

### 6. Del notebook al módulo

Cuando una función se usa dos veces, sacala del notebook. Escribimos un módulo y lo importamos:

```python
import importlib.util

modulo = raiz / "features.py"
modulo.write_text("def total(montos):\n    return sum(float(m) for m in montos)\n",
                  encoding="utf-8")

spec = importlib.util.spec_from_file_location("features_demo", modulo)
features = importlib.util.module_from_spec(spec)
spec.loader.exec_module(features)

with limpio.open(encoding="utf-8", newline="") as f:
    montos = [fila["monto"] for fila in csv.DictReader(f)]
assert features.total(montos) == 45.0        # una comprobación mínima
print(features.total(montos))                # 45.0
carpeta.cleanup()
```

Esa carga por ruta es solo para la demostración. En tu proyecto declarás el paquete en `pyproject.toml`, ejecutás una vez `python -m pip install -e .` y escribís `from mi_proyecto.features import total`.

No uses rutas como `C:\Users\ana\Desktop\datos.csv`: fuera de esa máquina no existen. Construí las rutas desde la raíz del proyecto con `pathlib`.

### 7. Diagnóstico, uso y puente

1. **"En mi máquina daba otra cosa":** compará huellas del crudo y versiones instaladas.
2. **No sabés de dónde salió un CSV:** debería existir el código que lo genera.
3. **Git muestra datos grandes:** falta ignorarlos antes del primer commit.
4. **Para una exploración de una tarde**, un notebook y un README alcanzan.

En la **clase 005** vas a configurar el editor para trabajar cómodo con esta estructura.

### Practicá antes de los ejercicios

1. Encontraste un error en un valor de `data/raw`. ¿Lo corregís a mano?
2. ¿Se puede borrar `data/processed`?
3. ¿Por qué `limpiar` recibe rutas como argumentos?
4. ¿Qué indican dos huellas SHA-256 iguales?

**Respuestas**

1. No. Escribís la corrección como un paso de código, o pedís un nuevo archivo de origen y lo registrás.
2. Sí, si tenés el crudo y el código que lo regenera.
3. Para usarla y probarla con otros archivos, incluso temporales.
4. Que el contenido es, a efectos prácticos, idéntico byte a byte.

### Ideas para llevarte

- `raw` se lee, no se toca.
- Todo resultado tiene un código que lo produce.
- Exploración en notebooks; lo reutilizable, en módulos.
- La estructura sirve para que otra persona encuentre las cosas.

## 📖 Definiciones y características

**Cookiecutter**
: Generador de proyectos a partir de plantillas. Tomas una plantilla (URL de un repo), respondes 3-5 preguntas y obtienes un proyecto con estructura pre-armada. Característica: genera la estructura inicial — la plantilla no sabe ni le importa el contenido futuro del proyecto.

**CCDS (cookiecutter-data-science)**
: Plantilla específica para proyectos de DS, v2 (2023+). Separa `data/raw`, `data/interim`, `data/processed`, `src/`, `notebooks/`, `reports/`, `docs/`. Es **convención**, no dogma.

**Editable install (`pip install -e .`)**
: Instala el paquete pero apuntando al código fuente — los cambios se reflejan sin reinstalar. Habilita `from mi_proyecto.features import x` desde notebooks dentro del repo.

**`pyproject.toml`**
: Estándar moderno (PEP 621) para metadata + dependencias + config de tools (ruff, mypy, pytest). Reemplaza `setup.py` + `setup.cfg` + `requirements.txt` suelto + configs sueltas.

**`Makefile`**
: Archivo con "recetas" nombradas (`make data`, `make train`). Escrito en tabs (no espacios), las dependencias se declaran arriba (`target: dep1 dep2`). En proyectos DS funciona como interfaz humana a comandos típicos.

## 📂 Dataset / recursos

Para el ejercicio principal, descarga el dataset de Palmer Penguins (https://github.com/allisonhorst/palmerpenguins) — pequeño (~13 KB), público, ideal para que `data/raw/penguins.csv` ocupe poco y se pueda commitear sin mala práctica.

## 🧪 Ejercicios

**1.** **Genera un proyecto CCDS.** instala con `pipx install cookiecutter-data-science` y ejecuta `ccds`, con nombre `ds-lab-004`. Explora la estructura.

**2.** **Mueve código a `src/`.** Toma una función de un notebook tuyo previo y muévela a `src/<proyecto>/features.py`. Importa desde el notebook con `from <proyecto>.features import …`.

**3.** **Convierte `requirements.txt` a `pyproject.toml`** (sección `[project.dependencies]`).

**4.** **Refactoriza un notebook caótico.** Toma uno con bloques copy-paste y extrae 2 funciones a `src/`.

**5.** **Lista 5 olores** en un repo público que conozcas y propón cómo arreglarlos.

## 📝 Homework verificable

Un repo público con estructura CCDS, `data/raw/` con un dataset pequeño, al menos 1 notebook que importa funciones desde `src/`, `pyproject.toml` con deps, Makefile con `make setup` y `make data`.

**Criterio de aceptación:** Un compañero clona, corre `make setup && make data` y obtiene la misma estructura de datos procesados que tú reportaste. README explica el flujo.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `ModuleNotFoundError: No module named 'mi_proyecto'` al importar desde notebook | El paquete no está instalado en el venv del kernel. **Fix**: con el venv activo, `pip install -e .` desde la raíz del proyecto (necesita `pyproject.toml` con `[project] name='mi_proyecto'`). |
| CSV en `data/raw/` apareció en `git status` y pesa 200 MB | El `.gitignore` no cubre `data/raw/*` o no se aplicó a tiempo. **Fix**: añade `data/raw/*` al `.gitignore` + `!data/raw/.gitkeep` (mantén placeholder); si ya commiteaste, `git rm --cached data/raw/customers.csv`. |
| Tengo 3 notebooks con la misma función `limpiar_fechas` | Copy-paste. **Fix**: extrae a `src/mi_proyecto/features/cleaning.py` y haz `from mi_proyecto.features.cleaning import limpiar_fechas` en cada notebook. Si modificas la función, todos los notebooks la heredan. |
| El compañero clonó el repo y `make data` falla con "command not found" | Make no está instalado en Windows por default. **Fix**: instalar make (Git Bash no lo incluye) o documentar el comando equivalente en README; alternativamente, usa scripts Python directos. |
| Edité `pyproject.toml` y los imports siguen viejos | Tras cambios en metadata o entry-points debes reinstalar. **Fix**: `pip install -e . --force-reinstall --no-deps` (sin deps si no las cambiaste). |
| `pytest` corre pero dice `collected 0 items` | Los archivos o funciones no respetan la convención de nombres. **Fix**: renombrá los archivos a `test_*.py` y las funciones a `test_*()`. Si además ves `ModuleNotFoundError: No module named 'mi_proyecto'` al correr los tests, falta `pip install -e .` en el venv o agregar `[tool.pytest.ini_options] pythonpath = ["src"]` en `pyproject.toml`. |

## ❓ Preguntas frecuentes

**❓ ¿Realmente necesito una plantilla? ¿No puedo improvisar?**

Puedes, pero perderás el 80% de la ganancia: el compañero que ya conoce CCDS sabe dónde buscar; sin plantilla, cada proyecto es una caja de sorpresas.

**❓ ¿`data/raw/` o `data/01_raw/`?**

CCDS v2 usa `data/raw/`, `data/interim/`, `data/processed/`, `data/external/`. La numeración `01_/02_/03_` la verás en Kedro y en algunas variantes — ambas son válidas, sigue una sola convención por proyecto.

**❓ ¿`requirements.txt` o `pyproject.toml`?**

**`pyproject.toml`** para declarar las deps de tu paquete. **`requirements.txt`** (generado con `pip freeze` o `uv pip compile`) es el **lockfile** con versiones exactas para reproducir. No están en conflicto; conviven.

**❓ ¿Y si el proyecto es solo un notebook exploratorio?**

No fuerces CCDS. Carpeta con `notebook.ipynb`, `data.csv` y `README.md` está bien. La estructura completa aporta cuando el proyecto vive >3 meses o tiene >1 persona.

**❓ ¿Por qué los notebooks tienen prefijo numérico como `0.01-jvp-eda.ipynb`?**

Convención CCDS: `<fase>.<orden>-<iniciales>-<tema>`. Fases sugeridas: 0=exploración, 1=limpieza y features, 2=visualización, 3=modelado, 4=publicación. Iniciales del autor evitan conflictos cuando varias personas crean notebooks.

**❓ ¿Hace falta testear notebooks?**

Los notebooks **no** se testean directamente — son scratchpads exploratorios y cambian todo el tiempo. Lo que sí se testea es el código que **migrás** del notebook a `src/`: en el momento que una función deja de ser exploración y pasa a `src/mi_proyecto/`, le escribís su `test_*` correspondiente. Regla práctica: si la función vive en `src/`, tiene test; si vive en una celda, no.

## 🔗 Referencias

- [cookiecutter-data-science v2 docs](https://cookiecutter-data-science.drivendata.org/)
- Sculley et al., [*Hidden Technical Debt in ML Systems*](https://papers.nips.cc/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html) (NeurIPS 2015).
- [Palmer Penguins dataset](https://github.com/allisonhorst/palmerpenguins)
- [pytest docs](https://docs.pytest.org/)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-004-estructura-reproducible-de-proyecto-cookiecutter-data-science-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-004-estructura-reproducible-de-proyecto-cookiecutter-data-science-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 005 — VS Code / Cursor para Python y Jupyter](../005-vs-code-cursor-para-python-y-jupyter/README.md)
