# Clase 197 — CI/CD para ML con GitHub Actions

> Parte: **4 — MLOps** · Fuente: Huyen **cap. 10** + [docs GitHub Actions](https://docs.github.com/en/actions) + [CML.dev](https://cml.dev/). ⏱️ Duración estimada: **80 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Automatizar el ciclo **lint → test → entrenar → evaluar → comparar → desplegar** con GitHub Actions. Cada PR dispara entrenamiento sobre el slice actual de datos, postea métricas como comentario, y bloquea merge si la métrica empeoró >X%. Sin CI/CD, "el modelo nuevo es mejor" es opinión; con CI/CD, es un workflow check ✅ o ❌.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Escribir un workflow `.github/workflows/ml.yml` con jobs `lint`, `test`, `train`, `evaluate`.
- Usar **CML** (Continuous Machine Learning) para postear plots/metrics en el comentario del PR.
- Cachear dependencias (`actions/setup-python` con `cache: pip`) y pesos de modelos (`actions/cache`) para que el CI no tarde 20 min.
- Usar `secrets` y `OIDC` para deploy seguro a AWS/GCP sin claves long-lived.
- Configurar **branch protection** + **required checks** que bloqueen merge si las métricas degradan.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Anatomía de un workflow: triggers, jobs, steps, runners | Vocabulario base. |
| 2 | Matrix builds (`strategy.matrix`) | Probar 3 versiones de Python × 2 de PyTorch en paralelo. |
| 3 | Caché de pip + datasets pesados | CI <5 min vs CI >30 min. |
| 4 | CML: reportar métricas en PR | Trae al code review los números, no solo el código. |
| 5 | OIDC para deploy (sin secret long-lived) | Federation con AWS/GCP/Azure. |
| 6 | Branch protection + required status checks | Convierte el lint/test/eval en gate, no en sugerencia. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| CI | Verificar automáticamente cada cambio antes de integrarlo. |
| CD | Llevar automáticamente lo verificado a un entorno. |
| Workflow | Archivo YAML que dice cuándo correr y qué hacer. |
| Job | Grupo de pasos que corre en un mismo runner. |
| Gate | Condición que, si falla, bloquea el avance. |
| Código de salida | `0` es éxito; cualquier otro número marca el paso como fallido. |

**Recorrido de la lección:** el problema → la intuición → el ruido de la métrica → un gate → el grafo de jobs → el YAML → práctica.

### 1. El problema

Un cambio "chico" en el preprocesamiento pasa la revisión de código, los tests unitarios están en verde y, dos semanas después, se descubre que el modelo empeoró. Los tests de software preguntan si el código corre; falta preguntar si **el modelo sigue siendo bueno**.

### 2. La intuición

El control de calidad de una fábrica: cada lote pasa por estaciones en orden y, si una lo rechaza, no sigue. En ML se agrega una estación que compara el producto nuevo con el que ya se vende.

![Grafo de jobs con lint y test en paralelo, luego entrenamiento y gate](img/jobs.svg)

### 3. El mecanismo, empezando por el ruido

Antes de escribir "si baja la accuracy, fallar", hay que saber cuánto se mueve sola. Entrenamos el mismo modelo sobre Iris cambiando únicamente la partición:

```python
import numpy as np
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

X, y = load_iris(return_X_y=True)
accs = []
for semilla in range(30):
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=0.2, random_state=semilla, stratify=y)
    modelo = RandomForestClassifier(n_estimators=50, random_state=0).fit(X_tr, y_tr)
    accs.append(modelo.score(X_te, y_te))

accs = np.array(accs)
print("min", round(accs.min(), 3), "max", round(accs.max(), 3))
print("media", round(accs.mean(), 3), "desvío", round(accs.std(), 3))
```

La accuracy va de 0.867 a 1.000, con media 0.954 y desvío 0.040. El test tiene 30 filas: cada error pesa 3.3 puntos. Un umbral de "no caer más de 3 puntos" haría fallar el CI **con un solo acierto menos**.

![Histograma de la accuracy del mismo modelo en 30 particiones distintas](img/ruido-metrica.svg)

De ahí salen tres reglas: comparar base y candidato **sobre las mismas filas**, fijar semillas y elegir un umbral acorde al tamaño del test.

### 4. El gate

El gate lee dos conjuntos de métricas, aplica tolerancias y termina con un código de salida.

```python
def gate(base, candidato, caida_maxima=0.02, minimo=0.90):
    fallas = []
    for nombre, valor_base in base.items():
        delta = candidato[nombre] - valor_base
        print(f"{nombre:8} base={valor_base:.3f} nuevo={candidato[nombre]:.3f} "
              f"delta={delta:+.3f}")
        if delta < -caida_maxima:
            fallas.append(f"{nombre} cayó {-delta:.3f}")
        if candidato[nombre] < minimo:
            fallas.append(f"{nombre} bajo el mínimo {minimo}")
    return (1 if fallas else 0), fallas

base = {"accuracy": 0.950, "f1": 0.940}
print(gate(base, {"accuracy": 0.945, "f1": 0.938}))   # dentro de la tolerancia
print(gate(base, {"accuracy": 0.910, "f1": 0.880}))   # regresión
```

El primer candidato devuelve `0`. El segundo devuelve `1` y tres motivos: dos caídas y un mínimo incumplido. En un script del CI harías `sys.exit(codigo)`. Estas métricas son valores de ejemplo: la tolerancia real sale de medir el ruido de tu problema.

Hay dos límites distintos y conviene tener ambos. El **relativo** evita retrocesos respecto de producción; el **absoluto** evita que muchas caídas pequeñas y sucesivas te dejen muy abajo. Si al candidato le falta una métrica, el gate tiene que fallar, no ignorarla.

### 5. El orden de los jobs

Cada job declara de quién depende con `needs`. Lo barato va primero para fallar rápido.

```python
from graphlib import TopologicalSorter

needs = {"lint": [], "test": [], "train": ["lint", "test"], "gate": ["train"]}
orden = TopologicalSorter(needs)
orden.prepare()
while orden.is_active():
    listos = sorted(orden.get_ready())
    print("en paralelo:", listos)
    orden.done(*listos)
```

Salen tres tandas: `lint` y `test` juntos, después `train` y al final `gate`.

### 6. El workflow

Este YAML no se ejecuta acá: lo corre GitHub. El último job usa el código de salida de tu script `src/gate.py`.

```text
name: ml
on:
  pull_request:
    branches: [main]
permissions:
  contents: read
jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: pipx run ruff check .
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: "3.12", cache: pip}
      - run: pip install -r requirements.txt && pytest -q
  train:
    needs: [lint, test]
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: "3.12", cache: pip}
      - run: pip install -r requirements.txt && python src/train.py
      - uses: actions/upload-artifact@v4
        with: {name: metricas, path: metrics.json}
  gate:
    needs: [train]
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/download-artifact@v4
        with: {name: metricas}
      - run: python src/gate.py metrics.json
```

Cada job de runner hospedado arranca en una máquina nueva: los archivos de `train` no existen en el siguiente salvo que los subas como artefacto y los descargues.

### 7. Diagnóstico y cuándo usarlo

1. **El gate falla al azar:** test chico o semillas sin fijar.
2. **Nunca falla:** probalo rompiendo el modelo a propósito.
3. **Falla en CI y no en tu máquina:** versiones sin fijar o un archivo que no está en git.
4. **Se puede mergear igual:** el check no está marcado como requerido en la rama.

Si el entrenamiento tarda horas, en el PR corré una prueba corta y dejá el entrenamiento completo para un disparo aparte. En la **clase 198** vas a empaquetar el modelo para que CI y producción usen el mismo entorno.

> **Comprobá que entendiste:** ¿por qué un umbral elegido sin conocer el ruido no sirve?

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con 30 filas de test, ¿cuánto cambia la accuracy por cada error?
2. ¿Qué hace que un paso quede marcado como fallido?
3. ¿Por qué `train` declara `needs: [lint, test]`?
4. ¿Qué problema cubre el mínimo absoluto?

**Respuestas**

1. Unos 3.3 puntos.
2. Que su comando termine con un código distinto de `0`.
3. Para no gastar tiempo entrenando código que ya falló.
4. La degradación acumulada por caídas pequeñas aceptadas una tras otra.

### Ideas para llevarte

- En ML se prueba el código y también el comportamiento del modelo.
- Medí el ruido antes de fijar umbrales.
- Compará base y candidato sobre los mismos datos.
- El gate es un programa que devuelve un código de salida.
- Sin protección de rama, el check es solo un aviso.

## 📖 Definiciones y características

- **Workflow**: archivo YAML en `.github/workflows/*.yml`. Disparado por `on:` (push, pull_request, schedule, workflow_dispatch).
- **Job**: agrupación de **steps** que corren en el mismo runner (VM/container). Jobs corren en paralelo por default; usar `needs: [job1]` para serializar.
- **Step**: comando individual. Puede ser shell (`run:`) o una `action` reutilizable (`uses: actions/setup-python@v5`).
- **Runner**: máquina donde corren los jobs. `ubuntu-latest` (gratis para repos públicos; 4 vCPU/16 GB en públicos y 2 vCPU/8 GB en privados), `windows-latest`, `macos-latest`, o self-hosted (GPU, recursos custom).
- **CML** (Continuous Machine Learning): CLI de Iterative.ai que postea comentarios en PR con tablas/plots desde el workflow. Hace que las métricas sean visibles al reviewer sin abrir Actions tab.
- **OIDC** (OpenID Connect): GitHub emite un token efímero firmado que AWS/GCP/Azure aceptan para asumir un rol. Reemplaza guardar `AWS_ACCESS_KEY_ID` como secret. Una vulnerabilidad menos.
- **Required status checks**: configurable en *Settings → Branches → Branch protection*. Lista de jobs cuyo nombre debe terminar en ✅ para permitir merge.

## 📂 Dataset / recursos

- **Modelo del ejemplo**: `RandomForestClassifier` sobre Iris (corre en <5 s — ideal para CI).
- **Repo template**: estructura `src/`, `tests/`, `.github/workflows/`, `params.yaml`, `metrics.json`.
- Librerías: `scikit-learn`, `pytest`, `ruff` (lint), `cml` (npm package).

## 🧪 Ejercicios

1. **Workflow mínimo (lint + test)**: creá `.github/workflows/ci.yml` con dos jobs en paralelo: `lint` (corre `ruff check`) y `test` (corre `pytest`). Push y verificá que aparecen los dos checks en el PR.
2. **Job de training**: agregá un job `train` que corre `python src/train.py`, sube `model.pkl` y `metrics.json` como `actions/upload-artifact`. Solo en PRs (`if: github.event_name == 'pull_request'`).
3. **Reporte CML**: agregá un step que use `iterative/setup-cml@v2`, escribe `report.md` con `cat metrics.json` como tabla, y postea con `cml comment create report.md`. El comentario aparece en el PR.
4. **Comparación contra main**: en el mismo job, `git fetch origin main && python src/train.py` desde `main`, guardás `metrics_main.json`, y agregás al reporte una tabla con `Δaccuracy`, `Δf1`.
5. **Branch protection**: en Settings → Branches → Add rule → `main`, marcá `Require status checks to pass before merging` y seleccioná `lint`, `test`, `train`. PR con tests rotos = no podés mergear.

## 📝 Homework verificable

Repo público en GitHub con:

1. Workflow `.github/workflows/ml.yml` con jobs `lint`, `test`, `train`, `report`.
2. CML comment funcionando: PR muestra tabla con `accuracy`, `f1`, `Δaccuracy_vs_main`.
3. Cache de pip configurado (`actions/setup-python` con `cache: pip`).
4. Un PR abierto donde el modelo degrada accuracy en >3% — el job `report` debe fallar (`exit 1`) por umbral configurable en `params.yaml`.
5. Captura del PR mostrando el comentario CML y los checks rojos.

**Criterio de aceptación**: el reviewer puede decidir merge/no-merge mirando solo el PR (no Actions tab), y el merge está bloqueado por branch protection cuando algún check falla.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `Resource not accessible by integration` al postear comentario | El job no tiene permiso `pull-requests: write`. **Fix**: en el workflow, `permissions: { contents: read, pull-requests: write }`. |
| El cache de pip nunca se reutiliza | El `cache-key` cambia en cada run (probablemente incluye `${{ github.sha }}`). **Fix**: `actions/setup-python@v5` con `cache: pip` lo maneja solo — sacá tu config manual. |
| Workflow no se dispara en PRs de forks | Es comportamiento de seguridad: PRs de forks no tienen acceso a secrets. **Fix**: usá `pull_request_target` solo si entendés el trade-off de seguridad, o pediles a los contributors que branchen dentro del repo. |
| `Process completed with exit code 137` | El proceso fue terminado con SIGKILL, casi siempre por falta de memoria (la RAM del runner depende del tipo y del plan). **Fix**: reducir batch size, usar runner más grande (paid), o entrenar en self-hosted con GPU. |
| `OIDC token unavailable` al asumir rol AWS | Falta `permissions: { id-token: write }` en el job. **Fix**: agregar esa permission y configurar el trust policy en IAM para `repo:user/repo:*`. |
| El job `train` tarda 25 min en cada push | Falta caché de datasets y modelos pre-entrenados. **Fix**: `actions/cache` con `path: ~/.cache/huggingface` y `key: hf-${{ hashFiles('requirements.txt') }}`. |

## ❓ Preguntas frecuentes

**❓ ¿Conviene entrenar el modelo *real* en CI?**

Depende del tamaño. Si el training corre en <10 min en CPU: sí, en GitHub Actions. Si requiere GPU o tarda horas: usá CI solo para correr **smoke tests** (entrenar 1 epoch en data sample) y dispará el training real en un runner self-hosted con GPU, o en SageMaker/Vertex AI con `workflow_dispatch`.

**❓ ¿GitHub Actions vs GitLab CI vs Jenkins?**

GH Actions: integrado con GitHub, marketplace enorme de actions, gratis hasta cierto límite para repos públicos. GitLab CI: equivalente para GitLab, con `auto-devops` más opinado. Jenkins: self-hosted, máxima flexibilidad, mucho mantenimiento. Para equipos en GitHub: Actions sin pensar.

**❓ ¿Qué hago con secrets de larga vida (API keys, DB passwords)?**

(1) Si podés: OIDC + IAM role (zero secrets). (2) Si no: `secrets` de repo o de organization, rotados cada 90 días vía secrets-manager. (3) Nunca: hardcoded en el YAML ni en el código.

**❓ ¿Cómo evito que un PR malicioso fugue secrets via CI?**

PRs de forks NO ven secrets por default (correcto). Para repos públicos con muchos contributors: `Settings → Actions → General → Fork pull request workflows from outside collaborators: Require approval for all outside collaborators`. Revisar el diff del workflow antes de approve.

**❓ ¿CML es necesario o uso comentarios manuales con `gh pr comment`?**

CML está diseñado para ML (sabe armar tablas de metrics, embedded plots como PNG base64). `gh pr comment` es genérico. Para reportes simples: cualquiera. Para comparación de runs con plots: CML.

**❓ ¿Cómo manejo CI cuando uso self-hosted runners con GPU?**

Etiquetá runners (`runs-on: [self-hosted, gpu]`). Para jobs cortos sin GPU, dejá `runs-on: ubuntu-latest`. Atención a seguridad: PRs de forks NO deberían correr en self-hosted (pueden ejecutar arbitrary code en tu hardware). GitHub no lo bloquea por completo: exigí aprobación y evitá self-hosted en repos públicos.

## 🔗 Referencias

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 10** — *Infrastructure and Tooling*.
- [GitHub Actions docs](https://docs.github.com/en/actions) — empezar por *Quickstart* y *Workflow syntax*.
- [CML.dev](https://cml.dev/) — Continuous Machine Learning de Iterative.ai.
- [Configuring OIDC with AWS](https://docs.github.com/en/actions/deployment/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services) — deploy sin claves.
- [`awesome-actions`](https://github.com/sdras/awesome-actions) — actions útiles del marketplace.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-197-ci-cd-para-ml-con-github-actions-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-197-ci-cd-para-ml-con-github-actions-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 198 — Docker para empaquetar modelos](../198-docker-para-empaquetar-modelos/README.md)
