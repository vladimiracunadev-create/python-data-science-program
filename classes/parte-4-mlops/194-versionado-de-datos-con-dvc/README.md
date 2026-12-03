# Clase 194 — Versionado de datos con DVC

> Parte: **4 — MLOps** · Fuente: Huyen, *Designing Machine Learning Systems* **cap. 6** + [docs oficiales DVC 3.x](https://dvc.org/doc). ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Versionar datasets pesados (>100 MB, que GitHub rechaza) con **DVC 3.x**, separando *qué* dato se usó (puntero en git, ~200 bytes) de *dónde* vive el blob real (S3, GCS, Azure, disco local). Reproducir un entrenamiento de hace 3 meses con `git checkout <sha> && dvc pull` y entender por qué `dvc.lock` es a los datos lo que `package-lock.json` es a npm.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Inicializar un repo con `dvc init` y rastrear un dataset con `dvc add data/raw.csv` (entiende que git solo guarda el `.dvc` pointer).
- Configurar un **remote** (`dvc remote add -d origin s3://bucket/path`) y sincronizar con `dvc push` / `dvc pull`.
- Construir un **pipeline reproducible** declarando stages en `dvc.yaml` (`deps`, `outs`, `params`, `metrics`) y ejecutarlo con `dvc repro`.
- Comparar experimentos con `dvc exp run`, `dvc exp show`, `dvc exp diff` — alternativa ligera a MLflow para casos simples.
- Diagnosticar `ERROR: output 'X' is already tracked by SCM` y otros choques DVC ↔ git.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | El problema: git LFS no escala a TB | Costo por GB, throughput, y bloqueo en `git push`. |
| 2 | Modelo mental DVC: pointer en git + blob en remote | Git versiona el hash MD5; el dato vive afuera. |
| 3 | `dvc add` vs `dvc.yaml` stages | Trackeo manual vs pipeline declarativo. |
| 4 | Remotes (S3, GCS, Azure, SSH, local) | Donde realmente está la data; `dvc remote modify` para credenciales. |
| 5 | `dvc.lock` — el "lockfile" de tu pipeline | Hashes congelados de inputs/outputs por stage. |
| 6 | `dvc exp` — branching-less experiments | Ejecutar 20 corridas sin ensuciar git log. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Hash | Huella corta calculada a partir del contenido: si cambia un byte, cambia la huella. |
| Puntero (`.dvc`) | Archivo chico que guarda la huella, el tamaño y el nombre del dato. |
| Cache | Carpeta local donde cada archivo se guarda con su huella como nombre. |
| Remote | Copia compartida del cache de DVC (S3, GCS, un disco de red). |
| Stage | Paso del pipeline con sus entradas, salidas y comando. |

**Recorrido de la lección:** el problema → la intuición → huellas y punteros a mano → pipeline que salta lo que no cambió → comandos reales → diagnóstico → práctica.

### 1. El problema

Hace tres meses entrenaste un modelo con buena métrica. Hoy el mismo código da otro resultado. El código está en git, pero `train.csv` se sobrescribió cuatro veces. Meter el archivo en git no resuelve el problema: el historial conserva cada versión, el repositorio crece sin parar y GitHub rechaza archivos de más de 100 MB.

### 2. La intuición

Pensá en un guardarropas. No cargás el abrigo toda la noche: lo dejás en el depósito y te llevás un **ticket**. Git guarda los tickets; el depósito guarda los abrigos. La diferencia es que acá el número del ticket sale del propio contenido, así que dos archivos idénticos reciben el mismo.

![Git guarda el puntero y el cache y el remote guardan el contenido identificado por su hash](img/puntero-cache-remote.svg)

### 3. El mecanismo paso a paso

Tenemos un CSV de tres líneas:

1. **Calcular la huella** del contenido. DVC 3 usa MD5.
2. **Copiar el archivo al cache** en `files/md5/<2 primeros caracteres>/<resto>`.
3. **Escribir el puntero** con `md5`, `size` y `path`. Eso va a git.
4. **Cambiar una fila** produce otra huella y otro archivo en el cache. El anterior sigue ahí.
5. **Volver atrás** es recuperar el puntero viejo y traer del cache el archivo con esa huella.

El código hace eso mismo con la librería estándar. El cache es un diccionario en memoria, para no escribir nada en disco.

```python
import hashlib

cache = {}                                   # huella -> contenido

def agregar(path, contenido):
    huella = hashlib.md5(contenido).hexdigest()
    cache[huella] = contenido                # mismo contenido, una sola copia
    return {"md5": huella, "size": len(contenido), "path": path}

v1 = b"id,monto\n1,100\n2,250\n"
v2 = b"id,monto\n1,100\n2,999\n"            # cambia una sola fila

p1 = agregar("train.csv", v1)
p2 = agregar("train.csv", v2)
p3 = agregar("copia.csv", v1)                # mismo contenido, otro nombre

print(p1["md5"][:8], p1["size"])
print(p2["md5"][:8], p2["size"])
print("blobs en cache:", len(cache))
print("recupero v1:", cache[p1["md5"]] == v1)
```

Los dos archivos miden 21 bytes, pero sus huellas no se parecen en nada. El tercer `agregar` no sumó nada: quedan **2** blobs. Y como DVC deduplica **archivos enteros**, no filas, cambiar una fila de un archivo de 10 GB cuesta otros 10 GB.

### 4. El pipeline: correr solo lo que cambió

`dvc.yaml` declara cada stage. `dvc.lock` anota las huellas de la última corrida exitosa. En la siguiente, DVC compara: si el comando, las dependencias y los parámetros de un stage coinciden, lo saltea.

```python
def firma(valores):
    return hashlib.md5(repr(valores).encode()).hexdigest()

lock = {}
estado = {"raw": v1, "code_prepare": "v1", "test_size": 0.2}

def correr(nombre, entradas, funcion):
    marca = firma(entradas)
    if nombre in lock and lock[nombre][0] == marca:
        return lock[nombre][1], "salteado"
    salida = funcion()
    lock[nombre] = (marca, salida)
    return salida, "ejecutado"

def repro():
    limpio, a = correr("prepare", (estado["raw"], estado["code_prepare"]),
                       lambda: estado["raw"].lower())
    _, b = correr("train", (limpio, estado["test_size"]), lambda: "modelo")
    print(f"prepare={a:9} train={b}")

repro()                                      # primera vez
repro()                                      # nada cambió
estado["test_size"] = 0.3
repro()                                      # cambió un parámetro de train
estado["code_prepare"] = "v2"
repro()                                      # cambió prepare, misma salida
estado["raw"] = v2
repro()                                      # cambiaron los datos
```

![Tabla de qué stages se ejecutan o se saltean en cinco corridas](img/dvc-repro.svg)

Mirá la cuarta corrida: `prepare` se ejecuta porque cambió su código, pero produce exactamente la misma salida, así que `train` se saltea. DVC decide por **contenido**, no por fecha de modificación: guardar un archivo sin cambiarlo no dispara nada.

La misma idea exige una condición: el código tiene que figurar en `deps`. Si `train.py` no está declarado, lo editás y DVC responde que todo está al día.

### 5. Cómo se ve con la herramienta real

Estos comandos no se ejecutan acá porque requieren DVC.

```text
dvc init
dvc add data/raw/titanic.csv
git add data/raw/titanic.csv.dvc data/raw/.gitignore
dvc remote add -d origin s3://mi-bucket/dvc
dvc push

# Volver a una versión anterior
git checkout <sha>
dvc checkout        # desde el cache local
dvc pull            # si falta en el cache, lo baja del remote
```

```text
# dvc.yaml
stages:
  prepare:
    cmd: python src/prepare.py
    deps: [src/prepare.py, data/raw/titanic.csv]
    outs: [data/processed/clean.csv]
  train:
    cmd: python src/train.py
    deps: [src/train.py, data/processed/clean.csv]
    params: [test_size]
    outs: [model.pkl]
    metrics: [metrics.json]
```

`git push` sube los punteros y `dvc push` sube los datos. Si hacés solo el primero, tu compañera recibe tickets de un depósito vacío.

### 6. Diagnóstico y cuándo usarlo

1. **`dvc pull` no encuentra un archivo:** `dvc status -c` compara el cache con el remote; revisá si faltó un `dvc push`.
2. **Un cambio de código no re-ejecuta:** falta el script en `deps`.
3. **Se re-ejecuta de más:** una salida intermedia incluye fecha u orden aleatorio y cambia en cada corrida. Fijá la semilla.
4. **El disco se llena:** cada versión es una copia completa; `dvc gc` borra las que quedan fuera del alcance que le indiques.

Usalo si los datos son archivos que cambian por versiones y querés atarlos a commits. No hace falta si pesan unos pocos KB y rara vez cambian. Tampoco encaja con una tabla que se actualiza fila por fila todo el día: ahí conviene el versionado del propio almacén de datos.

En la **clase 195** vas a registrar corridas y modelos. La huella del dato que viste acá es justo lo que conviene anotar en cada corrida.

> **Comprobá que entendiste:** ¿qué parte de la reproducibilidad vive en git y cuál en el remote?

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Renombrás un archivo sin cambiar su contenido. ¿Se crea un blob nuevo?
2. En un archivo de 2 GB cambiás una fila. ¿Cuánto crece el cache, aproximadamente?
3. En la cuarta corrida, ¿por qué `train` no se ejecutó?
4. Hiciste `git push` pero no `dvc push`. ¿Qué le pasa a quien clona?

**Respuestas**

1. No. La huella depende solo del contenido; cambia el `path` del puntero.
2. Unos 2 GB: se guarda el archivo completo.
3. Porque la salida de `prepare` quedó idéntica y sus otras entradas no cambiaron.
4. Tiene los punteros, pero `dvc pull` falla porque el remote no recibió los datos.

### Ideas para llevarte

- El hash identifica el contenido; el puntero lo conecta con un commit.
- Git versiona punteros y `dvc.lock`; cache y remote guardan los datos.
- `dvc repro` saltea un stage cuando sus entradas no cambiaron.
- Lo que no declarás como dependencia, DVC no lo ve.
- Reproducir también exige fijar entorno y semillas.

## 📖 Definiciones y características

- **DVC** (Data Version Control): herramienta open-source que extiende git para datos/modelos. Versión actual: **3.x** (rompió compat con 2.x — `dvc.yaml` mismo, pero comandos `exp` cambiaron).
- **`.dvc` file**: archivo YAML pequeño (~200 B) con `md5`, `size`, `path` del blob. Va a git. El blob va al remote.
- **Cache local** (`.dvc/cache/`): copia local de los blobs. `dvc add` guarda el archivo en el cache y lo materializa en el working tree según `cache.type` (por defecto `reflink,copy`). **No duplica espacio en disco** si el filesystem soporta reflinks (APFS, XFS, btrfs); si no, copia, salvo que configures `hardlink` o `symlink`.
- **Remote**: backend remoto (S3/GCS/Azure/SSH/HTTP/local-path). `dvc push` sube cache local → remote; `dvc pull` baja remote → cache → working tree.
- **Stage** (en `dvc.yaml`): unidad reproducible. Tiene `cmd`, `deps` (inputs), `outs` (outputs), opcionalmente `params` (de `params.yaml`) y `metrics`. DVC re-ejecuta solo los stages cuyos hashes de `deps` cambiaron — como `make`, pero por contenido en vez de timestamp.
- **`dvc.lock`**: hashes congelados de `deps`/`outs` después de la última `dvc repro` exitosa. Va a git. Es lo que hace reproducible el pipeline.
- **`dvc exp run`**: ejecuta el pipeline con (opcionalmente) parámetros distintos y guarda el resultado como "experimento" — un commit interno que no contamina `git log` hasta que hagás `dvc exp apply` o `dvc exp branch`.

## 📂 Dataset / recursos

- **Dataset**: `seaborn.load_dataset('titanic')` exportado a `data/raw/titanic.csv` (~60 KB — pequeño a propósito para que la clase corra sin S3 real).
- **Remote demo**: directorio local `/tmp/dvc-remote-demo` (simula S3 sin credenciales). El comando para S3 real se muestra pero no se ejecuta.
- Librerías: `dvc[s3]` (o `dvc` pelado si remote local), `pandas`, `scikit-learn`.

## 🧪 Ejercicios

1. **Setup mínimo**: inicializá un repo git + DVC (`git init && dvc init`). Generá `data/raw/titanic.csv`, hacelo trackear con `dvc add data/raw/titanic.csv`. Inspeccioná el `.dvc` resultante con `cat data/raw/titanic.csv.dvc` y entendé los campos `md5`, `size`, `path`.
2. **Remote local**: configurá un remote en `/tmp/dvc-remote-demo` con `dvc remote add -d local /tmp/dvc-remote-demo`. Hacé `dvc push` y verificá con `ls /tmp/dvc-remote-demo/files/md5/` que el blob aparece como `<2-char-prefix>/<resto-del-hash>`.
3. **Pipeline declarativo**: creá `dvc.yaml` con dos stages — `prepare` (lee `raw/titanic.csv`, elimina nulos, escribe `data/processed/clean.csv`) y `train` (entrena un `LogisticRegression`, escribe `model.pkl` y `metrics.json`). Corré `dvc repro` y observá `dvc.lock`.
4. **Reproducción**: tocá un parámetro en `params.yaml` (`test_size: 0.2` → `0.3`). Volvé a correr `dvc repro` y verificá que se re-ejecuta **solo** `train`, porque `prepare` no declara ese parámetro. Compará con `dvc repro --dry`.
5. **Experimentos sin branching**: `dvc exp run -S 'train.C=0.1'` tres veces con valores distintos de `C`. Listalos con `dvc exp show`. Aplicá el mejor con `dvc exp apply <hash>`.

## 📝 Homework verificable

Pipeline DVC en un repo nuevo con:

1. `dvc.yaml` con stages `prepare → train → evaluate`.
2. `params.yaml` con al menos `test_size`, `random_state`, `model.C`.
3. `metrics.json` con `accuracy` y `f1` que se reporten con `dvc metrics show`.
4. Tres corridas `dvc exp run` variando `model.C ∈ {0.01, 1, 100}`.
5. Output de `dvc exp show --no-pager` adjunto como `experiments.txt`.

**Criterio de aceptación**: `dvc repro` corre limpio desde cero (`rm -rf .dvc/cache data/processed model.pkl metrics.json && dvc pull && dvc repro`) y produce los mismos hashes en `dvc.lock`.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `ERROR: output 'data/raw/titanic.csv' is already tracked by SCM` | El archivo ya está en git. **Fix**: `git rm --cached data/raw/titanic.csv && dvc add data/raw/titanic.csv`. Después agregalo a `.gitignore` (DVC lo hace automático, pero a veces no si el path ya estaba). |
| `dvc push` no hace nada y dice "Everything is up to date" | El cache local y el remote están iguales — pero quizás otro colaborador hizo `dvc add` y solo subió el `.dvc` a git, no el blob al remote. **Fix**: pediles `dvc push`, o usá `dvc status -c` para comparar el cache con el remote. |
| `dvc repro` re-ejecuta todo aunque no cambiaste nada | Alguna dependencia cambia de contenido en cada corrida (fechas, orden aleatorio) o un stage tiene `always_changed: true`. Tocar solo el timestamp no alcanza: DVC compara hashes. **Fix**: chequeá `dvc status` — muestra qué `deps` cambiaron por hash. Si dice "always changed", probablemente tenés `always_changed: true` en algún stage. |
| Pierdo el cache y `dvc pull` falla | Probablemente el remote nunca recibió `dvc push` para esa versión, o las credenciales cambiaron. **Fix**: `dvc pull -v` para ver el error completo. Si es S3, revisá `aws sts get-caller-identity`. |
| Git push lentísimo después de usar DVC | Alguien hizo `git add data/raw.csv` (el blob, no el `.dvc`) por error. **Fix**: `git log --all --pretty=format: --name-only --diff-filter=A \| sort -u \| xargs -I{} du -h {} 2>/dev/null \| sort -h \| tail`. Después `git filter-repo` o BFG para limpiar el histórico. |

## ❓ Preguntas frecuentes

**❓ ¿DVC vs git LFS?**

LFS es más simple (un binario, `git lfs track "*.csv"`) pero (1) cobra por GB en GitHub Enterprise/GitLab, (2) bloquea `git push` hasta que el blob suba, (3) no tiene noción de **pipeline reproducible** ni de **experimentos**. DVC desacopla storage del provider git y agrega `dvc.yaml`/`dvc.lock`/`dvc exp`. Para datasets <1 GB y casos triviales, LFS alcanza; para ML serio, DVC.

**❓ ¿DVC vs MLflow?**

Son complementarios, no competidores. **DVC** versiona datos + pipeline (lado git). **MLflow** trackea runs (params, metrics, artifacts) y registra modelos en un model registry (Clase 195). En la práctica: DVC para reproducibilidad determinística del pipeline; MLflow para comparar 500 experimentos en un dashboard.

**❓ ¿Tengo que usar S3? ¿Funciona en una notebook personal?**

No, funciona con remote local (`dvc remote add -d local /path/a/carpeta`). Útil para aprender, o para equipos chicos con un NAS compartido. Para producción real con varios colaboradores: S3/GCS/Azure.

**❓ ¿Qué pasa con datos sensibles (PII)?**

DVC no encripta por sí mismo. Si el remote es S3 con SSE-KMS, ya está encriptado en reposo. Para PII fuerte: bucket privado + IAM rol por equipo + auditoría con CloudTrail. **No** subas datos con PII a un remote público (S3 público, GCS público) — DVC no te avisa.

**❓ ¿`dvc.lock` lo edito a mano?**

No. Lo regenera `dvc repro`. Editarlo manualmente rompe la garantía de reproducibilidad. Si necesitás "forzar" un hash, usá `dvc commit` (con cuidado — saltea la ejecución).

**❓ ¿Funciona con Jupyter notebooks?**

Sí, pero el notebook *en sí* sigue versionado por git. DVC entra cuando un cell genera/lee artefactos pesados. Patrón común: notebook orquesta, pero las funciones heavy van a un `src/`, y los datasets están bajo DVC. (Para diff limpio de notebooks: `nbdime` o `jupytext` — fuera del scope de esta clase.)

## 🔗 Referencias

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 6** — *Model Development and Offline Evaluation*, sección sobre data versioning.
- [DVC 3.x documentation](https://dvc.org/doc) — empezar por *Get Started*.
- [DVC `dvc.yaml` reference](https://dvc.org/doc/user-guide/project-structure/dvcyaml-files) — todos los campos de stage.
- [Iterative Studio](https://studio.iterative.ai) — UI hosted opcional para visualizar pipelines DVC (no requerida, gratis para repos públicos).
- Comparativa práctica DVC vs LFS vs LakeFS: [*Data versioning landscape 2024*](https://lakefs.io/blog/data-version-control/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-194-versionado-de-datos-con-dvc-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-194-versionado-de-datos-con-dvc-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 195 — Versionado de modelos y experimentos con MLflow](../195-versionado-de-modelos-y-experimentos-con-mlflow/README.md)
