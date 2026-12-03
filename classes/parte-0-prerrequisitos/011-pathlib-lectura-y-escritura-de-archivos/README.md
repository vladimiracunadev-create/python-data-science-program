# Clase 011 — pathlib, lectura y escritura de archivos

> Parte: **0 — Prerrequisitos** · Fuente: *Python Tutorial* cap. 10 · `pathlib` docs.
> ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno deje de usar `os.path.join` + strings y adopte `pathlib.Path` — API orientada a objetos, multiplataforma (Windows/Unix), con métodos legibles para todas las operaciones de filesystem que hace todo el tiempo en DS (leer CSV, listar archivos, crear carpetas).

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Construir paths** con `Path(...) / 'subdir' / 'file.csv'` (operador `/`).
2. **Leer/escribir** archivos texto y binarios con métodos de `Path` (`read_text`, `write_bytes`).
3. **Listar y filtrar** archivos con `iterdir`, `glob`, `rglob` (recursivo).
4. **Crear/eliminar** estructuras de directorios sin pelear con `os.makedirs(exist_ok=True)`.
5. **Manejar rutas relativas vs absolutas** y entender `__file__`.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | `Path` vs strings | Objetos con métodos > concatenación manual. |
| 2 | Operador `/` para componer | Legible y multiplataforma. |
| 3 | `read_text` / `write_text` / `read_bytes` | One-liners para operaciones simples. |
| 4 | `glob` y `rglob` | Patrones tipo shell: `*.csv`, `**/*.py`. |
| 5 | `mkdir(parents=True, exist_ok=True)` | Crea árbol completo idempotente. |
| 6 | `Path(__file__).parent` y `resolve()` | Localizar recursos relativos al script. |


## 📌 Versión profundizada — 2026

El tema moderno que vivía como complemento dentro de esta clase ahora tiene clase propia dedicada:

- 👉 [Clase 034 — Parquet, Arrow, PyArrow, DuckDB](../034-parquet-arrow-pyarrow-duckdb/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Ruta | La dirección de un archivo o carpeta. |
| Directorio de trabajo (cwd) | La carpeta desde la que está corriendo el programa. |
| Ruta relativa | Una dirección que se interpreta desde el cwd. |
| Ruta absoluta | Una dirección completa, que no depende del cwd. |
| Codificación | La regla para convertir texto en bytes; usá `utf-8`. |

**Recorrido de la lección:** el problema → partes de una ruta → leer y escribir → buscar archivos → rutas relativas → diagnóstico y práctica.

### 1. El problema

Tu script funciona en tu computadora y falla en la de otra persona: la ruta tenía `C:\Users\tu_nombre`, usaba barras de Windows o suponía que lo ejecutabas desde cierta carpeta. `pathlib` representa una ruta como un **objeto**, no como un texto que vas pegando.

Una ruta es como una dirección postal: país, ciudad, calle, número. Con un texto suelto tenés que cortar y pegar caracteres; con `Path` le preguntás directamente por cada parte.

### 2. Anatomía de una ruta

![Partes de una ruta: parent, name, stem y suffix](img/anatomia-ruta.svg)

```python
from pathlib import Path

ruta = Path("datos") / "2026" / "ventas.csv"   # / une partes, no divide

print(ruta.as_posix())          # datos/2026/ventas.csv
print(ruta.parent.as_posix())   # datos/2026
print(ruta.name)                # ventas.csv
print(ruta.stem, ruta.suffix)   # ventas .csv
print(ruta.with_suffix(".parquet").name)   # ventas.parquet
```

Crear un `Path` **no crea nada en disco**. Es solo una dirección. `with_suffix` tampoco convierte el archivo: arma otra dirección.

### 3. Escribir y leer

Para no tocar tus archivos, los ejemplos usan una carpeta temporal.

```python
import tempfile

temporal = tempfile.TemporaryDirectory()
base = Path(temporal.name)

crudos = base / "datos" / "crudos"
crudos.mkdir(parents=True, exist_ok=True)   # crea también las carpetas padre

enero = crudos / "enero.csv"
enero.write_text("producto,monto\nté,30\ncafé,80\n", encoding="utf-8")

lineas = enero.read_text(encoding="utf-8").splitlines()
total = sum(int(linea.split(",")[1]) for linea in lineas[1:])
print(enero.exists(), len(lineas), total)   # True 3 110
```

A mano: hay una línea de encabezado y dos de datos; `30 + 80 = 110`. El `split(",")` alcanza para este ejemplo, pero un CSV real puede tener comas dentro de un campo: usá el módulo `csv` o pandas.

`write_text` **reemplaza** el contenido. Para agregar al final, abrí en modo `"a"`.

```python
with enero.open("a", encoding="utf-8") as archivo:
    archivo.write("mate,50\n")

print(len(enero.read_text(encoding="utf-8").splitlines()))   # 4
```

### 4. Buscar archivos

`glob("*.csv")` mira un nivel; `rglob("*.csv")` baja por todo el árbol.

![Diferencia entre glob, que mira un nivel, y rglob, que recorre todo el árbol](img/glob-rglob.svg)

```python
datos = base / "datos"
(datos / "resumen.csv").write_text("a\n", encoding="utf-8")
(datos / "notas.txt").write_text("hola\n", encoding="utf-8")

print(sorted(p.name for p in datos.glob("*.csv")))     # ['resumen.csv']
print(sorted(p.name for p in datos.rglob("*.csv")))    # ['enero.csv', 'resumen.csv']

for p in sorted(datos.rglob("*")):
    if p.is_file():
        print(p.relative_to(base).as_posix(), p.suffix)
```

Ordená con `sorted`: el orden en que el sistema entrega los archivos no está garantizado. Si concatenás meses en un orden distinto según la máquina, tus resultados dejan de ser reproducibles.

### 5. Relativo ¿a qué?

Una ruta como `Path("datos.csv")` se resuelve contra el **cwd**, que depende de desde dónde lanzaste el programa, no de dónde está el archivo `.py`.

```python
relativa = Path("datos.csv")
print(relativa.is_absolute())             # False
print(relativa.resolve().is_absolute())   # True: se completó con el cwd
```

En un script, para un recurso que vive a su lado:

```text
AQUI = Path(__file__).resolve().parent
datos = AQUI / "datos.csv"
```

En un notebook `__file__` normalmente no existe. Ahí conviene definir una carpeta base explícita al principio y construir todo desde ella.

Al terminar, la carpeta temporal se elimina:

```python
temporal.cleanup()
print(base.exists())   # False
```

Cuidado con los borrados: `unlink` elimina un archivo y `shutil.rmtree` un árbol completo, sin pasar por la papelera. Antes de borrar, imprimí qué vas a borrar.

### 6. Diagnóstico, cuándo usarlo y qué sigue

- **`FileNotFoundError`:** imprimí `Path.cwd()` y `ruta.resolve()`. Es frecuente estar mirando otra carpeta.
- **Acentos rotos al leer:** la codificación no coincide. Declarala siempre.
- **`glob` devuelve vacío:** revisá la carpeta, las mayúsculas de la extensión y si necesitabas `rglob`.
- **Usá `Path`** para las rutas locales. Para el contenido, usá la herramienta del formato: `csv`, `json`, pandas.
- **Archivos enormes:** `read_text` carga todo en memoria; recorrelos línea por línea.

En la **clase 012** vas a escribir un archivo de registro, y `Path` te va a servir para decidir dónde guardarlo.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Cuál es el `stem` de `informe.final.pdf`?
2. ¿`base.glob("*.csv")` habría encontrado `enero.csv`?
3. ¿Qué pasa si llamás dos veces a `write_text` sobre el mismo archivo?
4. ¿Para qué sirve `exist_ok=True`?

**Respuestas**

1. `informe.final`: solo se separa el último sufijo.
2. No: está dos niveles más abajo.
3. Queda únicamente el segundo contenido.
4. Para que `mkdir` no falle si la carpeta ya existe.

### Ideas para llevarte

- Un `Path` es una dirección, exista o no el archivo.
- Uní partes con `/`, sin pegar textos.
- Declará `encoding="utf-8"`.
- `glob("*")` mira un nivel; `rglob`, todos.
- Una ruta relativa depende del cwd.

## 📖 Definiciones y características

**`Path`**
: Objeto que representa una ruta de filesystem orientada a objetos (`pathlib.Path`). Sobreescribe `/` para componer rutas, multiplataforma (Windows usa `\`, Unix `/`, transparente). Tiene métodos para casi todo: leer, escribir, listar, mover, borrar.

**Ruta absoluta vs relativa**
: **Absoluta**: empieza desde la raíz (`C:\dev\proyecto\data.csv` o `/home/user/data.csv`). **Relativa**: parte del cwd (`data.csv`). Las rutas relativas dependen de dónde se ejecuta — fuente de bugs.

**`Path.cwd()` vs `Path(__file__).parent`**
: `cwd()` es el directorio donde se ejecutó el script (cambia según el invocante). `__file__` es la ruta al archivo Python actual; `.parent` su carpeta. **Usa `__file__`** para recursos que viven junto al script.

**`glob` vs `rglob`**
: Patrones tipo shell. `glob('*.csv')` busca en el directorio actual (1 nivel). `rglob('*.csv')` busca recursivo (todo el árbol). `**` significa 'cualquier número de directorios'.

**`read_text` / `write_text`**
: One-liners para texto: `Path('x.txt').write_text(contenido, encoding='utf-8')`. Para binario: `read_bytes` / `write_bytes`. Para JSON/CSV usa librerías especializadas.

## 📂 Dataset / recursos

Carpeta temporal creada en el notebook con archivos sintéticos. Sin descarga.

## 🧪 Ejercicios

**1.** **Construye una ruta multiplataforma.** Dado `Path.home() / 'datos' / '2026' / 'enero.csv'`, imprime cómo se ve en Windows vs Unix.

**2.** **Lista CSVs.** En una carpeta con archivos mixtos (.csv, .txt, .py), lista solo los `.csv` ordenados por tamaño.

**3.** **Búsqueda recursiva.** En un árbol de carpetas, encuentra todos los `.py` que contengan la palabra `TODO` en su contenido.

**4.** **Escribe + lee.** Genera 3 archivos `txt` con `write_text`, léelos con `read_text`, concaténalos en uno solo.

**5.** **Ruta del script.** Escribe un script que cargue un dataset que vive *al lado* del script (no del cwd), usando `Path(__file__).parent / 'data.csv'`.

## 📝 Homework verificable

Script `inventario.py` que recibe un directorio y produce un reporte CSV con: nombre, tamaño_bytes, extensión, última_modificación para cada archivo recursivamente, usando solo `pathlib` (no `os`).

**Criterio de aceptación:** El script corre tanto en Windows como en Linux/macOS sin cambios.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `FileNotFoundError` aunque el archivo existe | Estás usando ruta relativa y el cwd no es el que crees. **Fix**: `print(Path.cwd())` para diagnosticar; usa rutas relativas a `__file__` para archivos del proyecto. |
| `PermissionError` al escribir | Carpeta read-only, OneDrive sincronizando, antivirus bloqueando. **Fix**: chequea permisos con `p.stat()`, escribe a `tempfile.gettempdir()` para tests. |
| `mkdir()` falla si el directorio ya existe | Default es `exist_ok=False`. **Fix**: `p.mkdir(parents=True, exist_ok=True)` — crea árbol completo idempotente. |
| Mezclo `os.path` y `pathlib` | Algunos funciones esperan strings (`open()`, `pd.read_csv()`). Path soporta el protocolo `os.PathLike` y la mayoría las acepta directo; si no, `str(p)` lo convierte. |
| `glob('*.CSV')` no encuentra `archivo.csv` | Case-sensitive en Linux, insensible en Windows. **Fix**: filtra explícito con `[p for p in path.iterdir() if p.suffix.lower() == '.csv']`. |
| `ImportError: Missing optional dependency 'pyarrow'` al llamar `to_parquet`/`to_feather` | pandas delega Parquet/Arrow a `pyarrow` (o `fastparquet`), no viene de fábrica. **Fix**: `pip install pyarrow`. Bonus: confirmá que tu venv es el correcto (`which python` / `where python`). |

## ❓ Preguntas frecuentes

**❓ ¿`pathlib` o `os.path`?**

**`pathlib`** para código nuevo. `os.path` es la API funcional vieja (strings + funciones); pathlib es OO y mucho más legible. Solo usa `os.path` para compatibilidad con código viejo.

**❓ ¿Cómo evito el típico `'C:/Users/...'` vs `'/home/...'` cross-platform?**

**No hardcodees rutas absolutas.** Usa `Path.home()`, `Path(__file__).parent`, `tempfile.gettempdir()`. Y siempre `Path` + `/`, nunca strings concatenados.

**❓ ¿Cómo leo un CSV grande con pathlib?**

Pathlib es para *paths*, no parsing. Combina: `pd.read_csv(Path('data') / 'big.csv')`. El Path se convierte a string automáticamente.

**❓ ¿`Path('a') / 'b/c'` o `Path('a') / 'b' / 'c'`?**

Ambas funcionan: `Path` parsea separadores. Pero la primera es menos explícita; prefiere la segunda.

**❓ ¿`shutil` o `pathlib` para mover/copiar?**

**`shutil`** para operaciones recursivas (copytree, rmtree, move) — pathlib solo cubre operaciones simples. Combinable: `shutil.copy(src_path, dst_path)` acepta Path directo.

**❓ ¿Cuándo dejo de usar CSV?**

Regla práctica: **CSV solo para intercambio con no-técnicos** (alguien lo va a abrir en Excel o mandarlo por mail). Para cualquier dataset >100 MB, o uno que vas a releer más de una vez en tu pipeline, pasalo a **Parquet**: ahorrás disco, ganás velocidad de lectura y no perdés tipos. Si lo único que querés es cachear un DataFrame entre dos scripts de la misma máquina, usá **Feather**.

## 🔗 Referencias

- [`pathlib` docs](https://docs.python.org/3.12/library/pathlib.html)
- [PEP 428 — Object-oriented filesystem paths](https://peps.python.org/pep-0428/)
- [Apache Arrow / Parquet](https://arrow.apache.org/docs/python/parquet.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-011-pathlib-lectura-y-escritura-de-archivos-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-011-pathlib-lectura-y-escritura-de-archivos-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 012 — Logging](../012-logging/README.md)
