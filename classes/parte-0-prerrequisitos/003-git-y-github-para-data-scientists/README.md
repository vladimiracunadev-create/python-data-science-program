# Clase 003 — Git y GitHub para data scientists

> Parte: **0 — Prerrequisitos** · Fuente: Pro Git (Chacon & Straub) — caps. 2 y 3 · GitHub docs.
> ⏱️ Duración estimada: **120 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno use git no como "botón save" sino como un sistema serio de versionado: commits atómicos con mensajes útiles, branches por feature, PRs con review, y resolución de conflictos sin pánico. Adicionalmente: ignorar correctamente los archivos típicos de DS (datos pesados, notebooks con output, secrets).

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Inicializar** un repo, hacer commits atómicos con mensajes en formato convencional.
2. **Trabajar con branches**: crear, cambiar, mergear y resolver un conflicto sin perder código.
3. **Configurar `.gitignore`** para un proyecto de DS (datos, `.venv`, secrets, outputs de notebooks).
4. **Abrir y revisar un PR en GitHub** desde la línea de comandos con `gh`.
5. **Recuperar** trabajo perdido con `git reflog` (la red de seguridad invisible).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Modelo de git: working tree → staging → repo → remote | Sin este modelo mental, todo parece magia. |
| 2 | Commits atómicos + mensajes convencionales | Un commit = un cambio lógico revertible. |
| 3 | Branches y merge vs rebase | Cuándo usar cada uno; por qué no rebasear ramas públicas. |
| 4 | `.gitignore` para data science | Datos, modelos, notebooks con output, `.env` no van al repo. |
| 5 | Conflictos: anatomía y resolución | `<<<<<<<`, `=======`, `>>>>>>>` y cómo no entrar en pánico. |
| 6 | Pull Requests + review en GitHub | El review es donde se transfiere conocimiento. |
| 7 | `git reflog` — la red de seguridad | Aunque borres una rama, los commits se pueden recuperar un tiempo (por defecto, al menos 30 días). |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Repositorio | Carpeta cuyo historial administra git. |
| Commit | Una foto guardada del proyecto, con autor y mensaje. |
| Staging | Los cambios elegidos para la próxima foto. |
| Rama | Una etiqueta móvil que apunta a un commit. |
| Remoto | Otra copia del repositorio, por ejemplo en GitHub. |

**Recorrido de la lección:** el problema → las zonas → el primer commit → ramas y conflicto → qué ignorar → recuperación → diagnóstico → práctica.

### 1. El problema

`analisis.py`, `analisis_v2.py`, `analisis_final_ahora_si.py`. No sabés cuál produjo el gráfico que entregaste ni qué cambió entre uno y otro. Con git tenés **un** archivo en tu carpeta y, aparte, su historia con explicaciones.

### 2. La intuición

Es como armar un álbum de fotos. La mesa donde acomodás cosas es tu **working tree**; lo que ponés dentro del encuadre es el **staging**; disparar es el **commit**; mandar una copia del álbum a un familiar es el **push**.

![Las cuatro zonas de git y los comandos que mueven cambios entre ellas](img/zonas.svg)

El staging existe para elegir. Si arreglaste un error y además probaste un gráfico, podés hacer dos commits separados.

### 3. El mecanismo, con un ejemplo real

El bloque siguiente crea un repositorio en una carpeta temporal, que se borra al final. Ignora tu configuración global para no depender de ella ni tocarla.

```python
import os
import subprocess
import tempfile
from pathlib import Path

carpeta = tempfile.TemporaryDirectory()
repo = Path(carpeta.name)
entorno = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
           "GIT_AUTHOR_NAME": "Alumna", "GIT_AUTHOR_EMAIL": "alumna@example.com",
           "GIT_COMMITTER_NAME": "Alumna", "GIT_COMMITTER_EMAIL": "alumna@example.com"}

def git(*args, check=True):
    r = subprocess.run(["git", *args], cwd=repo, env=entorno, check=check,
                       capture_output=True, text=True, encoding="utf-8")
    return r.stdout.rstrip()

def escribir(nombre, contenido):
    (repo / nombre).write_text(contenido, encoding="utf-8")

git("init", "-b", "main")
escribir("nota.txt", "umbral = 0.5\n")
print(git("status", "--short"))       # ?? nota.txt  (git no lo sigue todavía)
git("add", "nota.txt")
print(git("status", "--short"))       # A  nota.txt  (en staging)
git("commit", "-m", "feat: define el umbral")
print(repr(git("status", "--short"))) # ''  (nada pendiente)
```

### 4. Ramas y conflicto

Una rama no copia archivos: es un puntero. Cada commit recuerda a su padre, y así se arma la historia. Vamos a cambiar **la misma línea** en dos ramas:

```python
git("switch", "-c", "feature/umbral")
escribir("nota.txt", "umbral = 0.7\n")
git("commit", "-am", "feat: sube el umbral")

git("switch", "main")
escribir("nota.txt", "umbral = 0.3\n")
git("commit", "-am", "fix: baja el umbral")

git("merge", "feature/umbral", check=False)   # falla a propósito: hay conflicto
print((repo / "nota.txt").read_text(encoding="utf-8"))
```

La salida muestra las marcas: entre `<<<<<<< HEAD` y `=======` está lo de tu rama actual (`0.3`); entre `=======` y `>>>>>>> feature/umbral`, lo que viene (`0.7`). Git no adivina cuál es correcto. Vos editás el archivo, quitás las marcas, lo agregás y cerrás el merge:

```python
escribir("nota.txt", "umbral = 0.6\n")        # la decisión es tuya
git("add", "nota.txt")
git("commit", "-m", "merge: acuerda el umbral")
print(len(git("log", "--oneline").splitlines()))   # 4 commits
```

![Historia con dos ramas que se separan y se unen en un commit de merge](img/ramas.svg)

Los cuatro son: el inicial, uno por cada rama y el de merge, que tiene **dos padres**.

### 5. Qué no versionar

El archivo `.gitignore` lista patrones que git no debe ofrecer. En datos: secretos, entornos, datos pesados o sensibles.

```python
escribir(".gitignore", ".env\n*.csv\n.venv/\n")
escribir(".env", "CLAVE=valor-de-ejemplo\n")
escribir("datos.csv", "a,b\n1,2\n")
print(git("status", "--short"))       # solo ?? .gitignore
```

`.gitignore` no actúa sobre archivos que **ya** están seguidos. Y si un secreto llegó a un remoto, borrarlo no alcanza: hay que revocarlo y emitir otro.

Los notebooks guardan resultados dentro del archivo: limpiá las salidas antes del commit para evitar diferencias ilegibles y datos filtrados.

### 6. Recuperación

El **reflog** es un diario local de por dónde pasaron `HEAD` y las ramas. Si borrás una rama, sus commits siguen un tiempo y ahí encontrás su identificador.

```python
git("switch", "-c", "experimento")
escribir("idea.txt", "probar otro modelo\n")
git("add", "idea.txt")
git("commit", "-m", "test: idea suelta")
sha = git("rev-parse", "HEAD")
git("switch", "main")
git("branch", "-D", "experimento")            # la rama desaparece
print("test: idea suelta" in git("reflog"))   # True: quedó anotado
git("switch", "-c", "rescate", sha)           # el commit seguía ahí
print((repo / "idea.txt").exists())           # True
carpeta.cleanup()
```

No es un respaldo eterno: por defecto las entradas vencen (90 días, o 30 si el commit ya no es alcanzable desde la punta de la referencia) y el reflog no viaja al remoto. Lo que nunca commiteaste no aparece ahí.

### 7. Diagnóstico, uso y puente

- Antes de cualquier acción, `git status`. Antes de commitear, `git diff --staged`.
- **Push rechazado:** traé primero los cambios del remoto.
- **Conflicto confuso:** `git merge --abort` intenta volver al estado anterior al merge.
- Git es excelente con texto; para datos grandes se usan herramientas como DVC.

En GitHub, un **pull request** propone unir una rama y permite que otra persona la revise. En la **clase 004** vas a decidir qué va en cada carpeta del repositorio.

### Practicá antes de los ejercicios

1. Modificaste un archivo y no hiciste `git add`. ¿Entra en un `git commit` simple?
2. ¿Una rama nueva duplica los archivos en el historial?
3. ¿Qué lado del conflicto es `HEAD`?
4. Agregaste `.env` a `.gitignore` después de commitearlo. ¿Alcanza?

**Respuestas**

1. No. Con `git commit -a` sí entraría, si el archivo ya está seguido.
2. No: es un puntero a un commit.
3. La rama en la que estabas al hacer el merge.
4. No. Hay que dejar de seguirlo con `git rm --cached` y revocar el secreto si se publicó.

### Ideas para llevarte

- Primero elegís (`add`), después fotografiás (`commit`).
- Un commit, un cambio lógico.
- Un conflicto es una decisión pendiente, no un desastre.
- Los secretos no entran al repositorio.
- El reflog ayuda, pero no reemplaza al push.

## 📖 Definiciones y características

**Repositorio (repo)**
: Carpeta con un subdirectorio `.git/` que guarda toda la historia. Características: contenido inmutable identificado por SHA-1, ramas son punteros móviles, lo publicado puede quedar copiado en otros clones; en tu clon, el reflog permite recuperar commits por un tiempo limitado.

**Commit**
: Snapshot inmutable del estado del repo en un momento. Tiene SHA-1, padre(s), autor, fecha, mensaje. Característica: **atómico** — debería poder revertirse solo sin romper nada.

**Branch (rama)**
: Puntero móvil a un commit. Mover el puntero es barato. `HEAD` apunta a la rama actual. La rama `main` no es especial; solo es la rama por defecto del proyecto.

**Working tree / Staging / Repo / Remote**
: Las 4 zonas: working tree (lo que editas) → staging area (lo preparado con `git add`) → repo local (lo commiteado) → remote (GitHub/GitLab). Cada `git` mueve cosas entre estas 4 zonas.

**Merge vs Rebase**
: **Merge** crea un commit nuevo que junta dos historias (preserva ambas). **Rebase** reescribe los commits de tu rama encima de otra (historia lineal pero modificada). Característica clave: **nunca rebases ramas compartidas** — reescribir SHAs rompe a tus compañeros.

**Conventional Commits**
: Convención que prescribe `tipo(scope): descripción`. Tipos: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `perf`, `style`. Beneficio: changelogs y semver automáticos.

## 📂 Dataset / recursos

No requiere dataset. El "dataset" son los propios cambios que el alumno hace en archivos de prueba. Para el ejercicio del `.gitignore`, simulamos archivos típicos de DS (csv pesado, `.env`, `.ipynb_checkpoints/`).

## 🧪 Ejercicios

**1.** **Repo desde cero.** `git init`, crea 3 archivos (`README.md`, `data.csv`, `notebook.ipynb`), haz 3 commits con mensajes en formato `tipo: descripción` (feat/fix/docs/chore).

**2.** **Branch + conflicto.** Crea rama `feature/x`, modifica una línea en `README.md`. Vuelve a `main`, modifica la **misma línea** distinto. Mergea, resuelve el conflicto a mano.

**3.** **`.gitignore` profesional.** Genera uno que ignore: `.venv/`, `__pycache__/`, `.ipynb_checkpoints/`, `*.csv` en `data/raw/`, `.env`, `models/*.pkl`. Verifica con `git status` que no aparecen.

**4.** **PR desde la CLI.** Crea repo en GitHub (con `gh repo create`), push, crea PR con `gh pr create` y descripción no trivial.

**5.** **Recuperación.** Borra una rama con commits. Recupera el HEAD con `git reflog` + `git checkout <sha>` + `git switch -c rescate`.

## 📝 Homework verificable

Repo público en GitHub con: 5+ commits en formato convencional, al menos 1 branch mergeada, un `.gitignore` de DS completo, README con badges (build status si aplica) y un PR cerrado.

**Criterio de aceptación:** El historial (`git log --oneline`) se lee como cambios atómicos coherentes. `git status` limpio después de un experimento. PR mergeado con descripción legible.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `error: failed to push some refs to 'origin/main'` | El remote tiene commits que no tienes localmente (alguien más empujó). **Fix**: `git pull --rebase` primero, resuelve conflictos si los hay, luego `git push`. |
| `fatal: refusing to merge unrelated histories` | Estás juntando dos repos sin ancestro común. **Fix**: `git pull --allow-unrelated-histories` (raro, asegúrate de que es lo que querías). |
| Hice `git reset --hard` y perdí mi trabajo 😱 | Si fue local y no había commit: perdido. Si había commit, **`git reflog`** lo recupera: busca el SHA antes del reset y `git reset --hard <sha>`. |
| `Please tell me who you are` al hacer commit | Falta config global. **Fix**: `git config --global user.name "Tu Nombre"` y `git config --global user.email "tu@email.com"`. |
| Commit con archivo enorme; ahora `git push` rechaza por >100 MB | GitHub bloquea blobs >100 MB. **Fix**: NO basta con borrar el archivo en un commit nuevo (queda en historia). Usa `git filter-repo` o BFG para reescribir historia, o agrega a `.gitignore` desde el inicio. |
| Mergeé un PR pero ahora hay conflictos en `main` | Alguien mergeó algo antes y tu base local es vieja. **Fix**: `git switch main && git pull` y resuelve los conflictos en una nueva rama, no directo en main. |
| `.gitignore` no funciona — el archivo sigue apareciendo en `git status` | Si el archivo **ya estaba trackeado** antes del `.gitignore`, git lo sigue viendo. **Fix**: `git rm --cached <archivo>` y commitea — desde ahora lo ignora. |

## ❓ Preguntas frecuentes

**❓ ¿Merge o rebase?**

Regla simple: **merge para todo lo público, rebase solo localmente antes de PR** para limpiar tus propios commits. Nunca rebases una rama que alguien más usa.

**❓ ¿Force push (`git push -f`) es siempre malo?**

En `main` o ramas compartidas: catástrofe. En tu propia rama de feature después de rebase: aceptable. Mejor usar `--force-with-lease` que falla si alguien más empujó mientras.

**❓ ¿Cómo deshago el último commit?**

Si NO empujaste: `git reset --soft HEAD~1` (mantiene cambios staged) o `--hard` (los borra). Si YA empujaste y quieres revertirlo sin reescribir historia: `git revert HEAD` (crea commit nuevo que deshace).

**❓ ¿Squash o no squash al mergear?**

Squash = un solo commit final con todo el PR. Bueno para mantener historia limpia en main. Pierdes el detalle de pasos intermedios. Política común: squash en PRs pequeños, merge commit en grandes.

**❓ ¿Está bien commitear el `.venv/` o el `data/raw/customers.csv`?**

NO. `.venv/` se reconstruye con `requirements.txt`. Datos grandes/sensibles van fuera del repo (DVC, S3, etc.) — ver clase 194, Parte 4.

**❓ Tengo 30 commits "wip" en mi rama, ¿qué hago antes del PR?**

`git rebase -i main` para entrar al rebase interactivo. Cambia `pick` por `squash` (o `fixup`) en los commits intermedios; quedará un historial limpio.

## 🔗 Referencias

- [Pro Git book](https://git-scm.com/book) — cap. 2 *Git Basics*, cap. 3 *Branching*.
- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub CLI manual](https://cli.github.com/manual/)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-003-git-y-github-para-data-scientists-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-003-git-y-github-para-data-scientists-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 004 — Estructura reproducible de proyecto (cookiecutter-data-science)](../004-estructura-reproducible-de-proyecto-cookiecutter-data-science/README.md)
