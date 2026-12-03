# Clase 228 — Reproducibilidad: seeds, lock files, versionado de datasets

> Parte: **7 — Ética, Fairness y Privacidad** · Fuente: Pineau et al., [*Improving Reproducibility in ML Research*](https://arxiv.org/abs/2003.12206) (JMLR 2021) + Gebru et al., [*Datasheets for Datasets*](https://arxiv.org/abs/1803.09010) (CACM 2021) + Mitchell et al., [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993) (FAT* 2019). ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Cerrar la Parte 7 con el problema que atraviesa todo lo anterior: si un experimento no es **reproducible**, no es auditable, no es comparable y no es ciencia. Aprender a controlar las tres fuentes de no-determinismo (código, datos, ambiente) con **seeds**, **lock files**, **hashes de datasets**, **model cards** y manifiestos de pipeline. Entender por qué Hutson (Science, 2018) habló de **"crisis de reproducibilidad"** en ML y qué piden hoy NeurIPS/JMLR como mínimo.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Sembrar correctamente `random`, `numpy`, `sklearn` (y comentar `torch`) con una función `seed_everything()` y `PYTHONHASHSEED`.
- Distinguir `requirements.txt` (top-level) de un **lock file** (`uv.lock`, `poetry.lock`, `conda-lock`) que pinea toda la **transitive tree**.
- Calcular un **hash estable** de un `DataFrame` (`sha256_of_df`) que sobreviva a reorden de columnas e índice y sirva como `dataset_id`.
- Producir un **manifest** JSON con `{data_hash, code_hash, seed, package_versions}` y validar reproducibilidad antes de re-entrenar.
- Redactar una **model card** mínima (intended use, training data hash, metrics, limitations) según Mitchell et al. 2019.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Fuentes de no-determinismo | GPU `atomicAdd`, dict/set ordering, `num_workers>0`, float associativity. |
| 2 | Seeds en stack Python | `random.seed`, `np.random.default_rng`, `torch.manual_seed`, `PYTHONHASHSEED`. |
| 3 | Lock files vs requirements | `uv.lock`/`poetry.lock` pinean **toda** la transitive tree; `requirements.txt` solo top-level. |
| 4 | Ambiente reproducible | Docker + base image pineada por digest (`python:3.12-slim@sha256:...`). |
| 5 | Versionado de datasets | DVC, Git LFS, lakeFS, S3 versioning, hash + manifest. |
| 6 | Documentación: datasheets + model cards | Gebru 2018 (dataset) y Mitchell 2019 (modelo) como artefactos auditables. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Semilla | Número que fija el punto de partida de un generador pseudoaleatorio. |
| Hash | Huella corta de un contenido; si cambian los bytes, cambia la huella. |
| Lock file | Lista resuelta con versiones exactas de todas las dependencias. |
| Manifiesto | Ficha que registra con qué se produjo un resultado. |
| Determinismo | Mismas entradas y ambiente producen la misma salida. |

**Recorrido de la lección:** el problema → la intuición → un ejemplo a mano → semillas → hash de datos → ambiente → diagnóstico.

### 1. El problema

Ayer obtuviste una accuracy y hoy otra. ¿Cambió el código, los datos, una biblioteca o el azar? Si no lo registraste, no podés saberlo ni explicar a una auditoría qué se desplegó.

### 2. La intuición

Es como una receta de pan: no basta con decir "harina y horno". Necesitás cantidades, tipo de harina, temperatura y tiempo. En ML: código, datos, ambiente y azar.

![Cuatro entradas, código, datos, ambiente y azar, que se registran en un manifiesto](img/manifiesto.svg)

Conviene separar dos metas. **Repetir** es obtener lo mismo con todo fijo. **Sostener una conclusión** es que no dependa de una semilla afortunada.

### 3. Un ejemplo a mano

Dos modelos, tres semillas:

| Semilla | Modelo A | Modelo B |
|---|---|---|
| 0 | 0.86 | 0.84 |
| 1 | 0.82 | 0.85 |
| 2 | 0.84 | 0.86 |

Las medias son `0.84` y `0.85`. Mirando solo la semilla 0 elegirías A; con las tres, B queda apenas arriba y la diferencia es menor que la variación entre semillas. No hay evidencia fuerte para ninguno.

### 4. Semillas

```python
import numpy as np
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

X, y = make_classification(n_samples=600, n_features=20, n_informative=5, random_state=0)

def evaluar(seed):
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=seed)
    return RandomForestClassifier(n_estimators=30, random_state=seed).fit(Xtr, ytr).score(Xte, yte)

print("misma semilla:", evaluar(7) == evaluar(7))
accs = np.array([evaluar(s) for s in range(20)])
print(f"20 semillas: media {accs.mean():.3f} | desvío {accs.std(ddof=1):.3f} | min {accs.min():.3f} | max {accs.max():.3f}")
```

Repetir la semilla 7 da exactamente el mismo resultado en esta ejecución. Con 20 semillas, la accuracy tiene media 0.877, desvío 0.019, mínimo 0.847 y máximo 0.913. La semilla cambia a la vez la partición y el bosque.

![Accuracy de 20 semillas dispersa alrededor de la media](img/semillas.svg)

Reportá media y dispersión, y no elijas la semilla mirando el test. Esos números salieron de las versiones instaladas donde se ejecutó; con otras podrían variar.

Sobre `PYTHONHASHSEED`: se lee al arrancar Python. Asignarla con `os.environ` dentro del proceso no cambia su hashing actual; sirve para subprocesos nuevos. Por eso, en el ejercicio 1, `seed_everything` no alcanza para esa variable: definila antes de lanzar el script. Afecta el orden de recorrido de conjuntos de cadenas; los diccionarios conservan el orden de inserción.

### 5. Identificar los datos

```python
import hashlib
import json
import math

import pandas as pd

def sha256_of_df(df):
    canon = df.sort_index(axis=1).reset_index(drop=True)
    return hashlib.sha256(canon.to_csv(index=False, lineterminator="\n").encode()).hexdigest()

df = pd.DataFrame({"edad": [30, 41, 25], "ingreso": [1000.0, 1500.5, 900.0]})
h = sha256_of_df(df)
print("reordeno columnas  :", sha256_of_df(df[["ingreso", "edad"]]) == h)
print("cambio el índice   :", sha256_of_df(df.set_axis([9, 8, 7])) == h)
print("reordeno filas     :", sha256_of_df(df.iloc[::-1]) == h)
print("cambio un valor    :", sha256_of_df(df.assign(edad=[30, 41, 26])) == h)
manifiesto = {"data_hash": h[:12], "seed": 7, "numpy": np.__version__}
print(sorted(json.loads(json.dumps(manifiesto))))
```

La salida muestra `True` al reordenar columnas o cambiar el índice, y `False` al reordenar filas o cambiar un valor. Es una decisión de diseño: si para vos el orden de filas no importa, ordenalas por una clave única antes de calcular el hash. Si el índice tiene información, convertilo en columna.

El hash de un CSV generado desde el DataFrame depende de cómo se escriben los números, nulos y fechas, y no registra todos los tipos. Guardá también el esquema y, cuando puedas, el hash del archivo original. Un hash identifica contenido, pero no lo conserva: necesitás además almacenar esa versión.

### 6. Ambiente y manifiesto

Un `requirements.txt` puede listar solo lo que pediste o, si lo generaste con `pip freeze`, lo instalado en el entorno. Un lock file registra el resultado de una resolución y puede incluir hashes de los paquetes. Tampoco fija por sí solo el sistema operativo, el controlador de GPU ni las bibliotecas del sistema.

Un manifiesto útil incluye el commit (y si había cambios sin guardar), hash y ubicación de los datos, versiones, semillas, parámetros, hardware y métricas. El del ejemplo es deliberadamente mínimo. Nunca incluyas contraseñas ni datos personales.

La aritmética también juega:

```python
print((0.1 + 0.2) + 0.3 == 0.1 + (0.2 + 0.3), math.fsum([0.1] * 10) == 1.0, sum([0.1] * 10) == 1.0)
```

Salen `False True True`: cambiar la agrupación cambia el redondeo. `math.fsum` está diseñada para sumar con precisión; en la versión de Python usada, `sum` sobre números `float` también compensa el error, pero no supongas lo mismo en otras versiones o tipos. Para comparar métricas entre máquinas, definí una tolerancia justificada y reservá la igualdad exacta para donde controlás el ambiente.

### 7. Diagnóstico

Cuando dos corridas difieren, revisá en este orden:

1. Hash de datos y particiones.
2. Commit y parámetros.
3. Versiones instaladas.
4. Semillas y `random_state`.
5. Paralelismo y hardware.

Cambiá una cosa por vez. Fijar todo es útil para depurar y auditar; exigir igualdad bit a bit entre hardware distinto puede costar mucho o no ser posible. Reproducir un resultado tampoco prueba que sea correcto: una fuga de datos se reproduce perfectamente.

**Puente:** cerraste la parte 7. En los capstones, empezá cada proyecto con su manifiesto y su model card desde el primer día.

### Practicá antes de los ejercicios

1. **¿Una sola semilla alcanza para comparar modelos?**
   Respuesta: no; no muestra la variación.
2. **¿Reordenar filas cambia el hash de esta función?**
   Respuesta: sí.
3. **Cambiaste `PYTHONHASHSEED` dentro del script. ¿Afecta ese proceso?**
   Respuesta: no.
4. **¿El mismo hash de datos garantiza el mismo modelo?**
   Respuesta: no; también cuentan código, ambiente, parámetros y azar.

### Ideas para llevarte

- Registrá código, datos, ambiente y azar.
- Las semillas permiten repetir; varias semillas permiten juzgar estabilidad.
- Un hash identifica, pero hay que conservar el contenido.
- Reproducible no significa correcto.

## 📖 Definiciones y características

- **Determinismo**: misma entrada + mismo código + mismo ambiente → mismo output **bit-a-bit**. En ML rara vez se logra al 100% sobre GPU; se aspira a **reproducibilidad estadística**.
- **Seed**: entero que inicializa el estado de un PRNG. Cambiar el seed cambia la trayectoria — reportar **un solo seed** sin promediar varios es una mala práctica (Pineau 2021).
- **`PYTHONHASHSEED`**: variable de entorno que controla el hash de strings/objetos. Desde Python 3.3, por default es **aleatorio** por proceso — afecta el orden de iteración de `set` con cadenas o bytes (los `dict` conservan el orden de inserción). Hay que definirla antes de iniciar Python.
- **Float associativity**: `(a + b) + c ≠ a + (b + c)` en float32/64 por redondeo. Sumar en otro orden (BLAS multi-threaded, GPU reductions) da resultados que pueden diferir en el último bit o en unos pocos — suficiente para divergir tras muchas iteraciones.
- **Lock file**: archivo que pinea la versión exacta de **cada dependencia transitiva** con hash del wheel. `requirements.txt` con `pandas==2.2.0` no pinea `numpy`, `pytz`, etc. — `uv.lock` sí.
- **DVC (Data Version Control)**: git para datos. Guarda un `.dvc` pointer en git (hash MD5 + tamaño) y el blob real en storage remoto (S3/GCS). `dvc pull` re-hidrata.
- **Datasheet for Datasets** (Gebru et al. 2018): documento que acompaña al dataset con motivación, composición, recolección, uses, distribución. Equivalente al *spec sheet* de un componente electrónico.
- **Model Card** (Mitchell et al. 2019): documento que acompaña a un modelo con intended use, factores, métricas desagregadas, training/eval data, ethical considerations, caveats.

## 📂 Dataset / recursos

- Dataset sintético generado in-notebook (no externo) — la clase es sobre el **proceso**, no sobre el dato.
- Librerías: stdlib (`hashlib`, `json`, `importlib.metadata`, `os`, `random`), `numpy`, `pandas`, `scikit-learn`.
- Opcional para homework: [DVC](https://dvc.org/doc), [uv](https://docs.astral.sh/uv/).

## 🧪 Ejercicios

1. **Seed everything**: implementar `seed_everything(seed=42)` que cubra `random`, `numpy` y `PYTHONHASHSEED`. Verificar que `np.random.rand(5)` da el mismo vector en dos corridas consecutivas.
2. **Hash de DataFrame**: escribir `sha256_of_df(df)` que ordene columnas alfabéticamente, resetee el índice y serialice a CSV bytes antes de hashear. Mostrar que dos `df` con columnas en distinto orden dan el **mismo** hash.
3. **Manifest de experimento**: dict con `{data_hash, code_hash, seed, sklearn_version, numpy_version, pandas_version, python_version}` serializado a `experiment.json`.
4. **Validación de reproducibilidad**: dado un manifest guardado, re-leer el dataset, recomputar su hash, comparar — abortar con `RuntimeError` si difiere.
5. **Model card mínima**: función `build_model_card(model, X, y, intended_use, limitations, date_trained)` que devuelve dict con campos de Mitchell et al. y lo dumpea a JSON.

## 📝 Homework verificable

Notebook (o script) que:

1. Construya un pipeline `load → train → evaluate` con `seed_everything(42)` al inicio.
2. Calcule `dataset_hash` con `sha256_of_df` y `code_hash` con `sha256` sobre el `.py` (o el source string vía `inspect.getsource`).
3. Guarde `manifest.json` con `data_hash, code_hash, seed, package_versions` y `model_card.json` con métricas + limitations.
4. Re-corra el mismo pipeline en otra ejecución; verifique que `accuracy` reportada coincide **bit-a-bit** y que ambos hashes coinciden.
5. Cree `requirements.lock` con `uv pip compile requirements.in -o requirements.lock` (o `pip freeze > requirements.lock` como fallback) y commitee ambos al repo.

**Criterio de aceptación**: en dos máquinas distintas (o dos venvs limpios) con `uv pip sync requirements.lock`, el pipeline produce el **mismo `accuracy`** y el mismo `dataset_hash`. El `manifest.json` está commiteado.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Resultados cambian entre corridas a pesar de `np.random.seed(42)` | Hay otra fuente: `random` stdlib sin seedear, o sklearn sin `random_state`. **Fix**: `seed_everything()` que cubra **todos** los PRNGs + pasar `random_state=` a cada estimator. |
| Hash del DataFrame cambia y los datos "son los mismos" | Estás hasheando `df.to_csv()` directo — incluye el índice, que puede variar. **Fix**: `df.reset_index(drop=True).sort_index(axis=1).to_csv(index=False).encode()`. |
| `requirements.txt` con `pandas==2.2.0` rompe en otra máquina | No pinea `numpy` (transitive). **Fix**: usar `uv.lock`/`poetry.lock`/`pip-compile` que pinean toda la tree con hashes. |
| Torch da resultados distintos en GPU con seed fija | `atomicAdd` en GPU no es determinista. **Fix parcial**: `torch.use_deterministic_algorithms(True)` + `CUBLAS_WORKSPACE_CONFIG=:4096:8`. Aceptar overhead. |
| Iteración sobre `set` da orden distinto cada corrida | `PYTHONHASHSEED` aleatorio. **Fix**: setearla **antes** de iniciar el proceso (`PYTHONHASHSEED=0 python train.py`) o ordenar explícito con `sorted()`. |
| `sum(arr)` ≠ `np.sum(arr)` con float32 | Float associativity + orden de reducción. **Fix**: aceptar diferencia en ULP, o usar `np.float64` para reducciones críticas, o `math.fsum` (suma de alta precisión). |

## ❓ Preguntas frecuentes

**❓ ¿Es realmente posible reproducir bit-a-bit un entrenamiento en GPU?**

En general **no** sin esfuerzo. Hay ops no deterministas (atomicAdd, cuDNN convolutions con autotuner). Con `torch.use_deterministic_algorithms(True)` + `CUBLAS_WORKSPACE_CONFIG` + `num_workers=0` + `cudnn.deterministic=True` te acercás, a costa de 1.5-3× más slow. En CPU es mucho más fácil.

**❓ ¿`requirements.txt` no alcanza si pineo todo con `==`?**

No del todo. Aunque pinees `pandas==2.2.0`, `pip` puede resolver `numpy` a una versión distinta entre máquinas si el resolver tiene libertad. Un **lock file** congela el resultado del resolver con hashes de wheels. `uv.lock`, `poetry.lock`, `Pipfile.lock`, `conda-lock` son equivalentes funcionales.

**❓ ¿DVC, Git LFS o S3 versioning?**

- **DVC**: si tu workflow es git-céntrico y querés `dvc repro` (pipelines con cache por inputs). Storage backend a elección.
- **Git LFS**: si los archivos son binarios chicos (<2GB) y querés transparencia total con git. No tiene pipelines.
- **S3 versioning**: si ya vivís en AWS y solo necesitás "ver versiones anteriores del objeto". Sin metadata de pipeline.
- **lakeFS / Quilt / Pachyderm**: para escala enterprise con branching real sobre data lakes.

**❓ ¿Hashear el `.csv` original o el `DataFrame` cargado?**

El **DataFrame normalizado** (columnas ordenadas, sin índice). El `.csv` puede tener BOM, line endings distintos (`\r\n` vs `\n`), encoding distinto y romper el hash sin que el contenido cambie. Hashear post-parsing es semánticamente correcto.

**❓ ¿Una model card es un trámite burocrático?**

No si la usás como gate de release. Auditorías regulatorias (EU AI Act 2024, NIST AI RMF) piden (AI Act, según el caso) o recomiendan (NIST AI RMF, voluntario) documentación de este tipo. Una model card bien hecha es además **la entrada del próximo experimento**: "el baseline al que tengo que ganarle es éste, entrenado con estos datos, evaluado así".

## 🔗 Referencias

- Pineau, J. et al. [*Improving Reproducibility in Machine Learning Research*](https://arxiv.org/abs/2003.12206) (JMLR 2021) — el NeurIPS Reproducibility Checklist.
- Gebru, T. et al. [*Datasheets for Datasets*](https://arxiv.org/abs/1803.09010) (CACM 2021).
- Mitchell, M. et al. [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993) (FAT* 2019).
- Hutson, M. *Artificial intelligence faces reproducibility crisis* (Science, 2018).
- [PyTorch Reproducibility notes](https://pytorch.org/docs/2.13/notes/randomness.html) — qué controla cada flag.
- [DVC docs](https://dvc.org/doc) · [uv (lock files modernos)](https://docs.astral.sh/uv/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-228-reproducibilidad-seeds-lock-files-versionado-de-datasets-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-228-reproducibilidad-seeds-lock-files-versionado-de-datasets-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 229 — Capstone 1 — Problema tabular end-to-end](../../parte-8-capstones/229-capstone-1-problema-tabular-end-to-end-eda-modelo-api-dashboard/README.md)
