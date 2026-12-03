# Clase 198 — Docker para empaquetar modelos

> Parte: **4 — MLOps** · Fuente: Huyen **cap. 11** + [docs Docker](https://docs.docker.com/) + Nilsson, *Docker Deep Dive*. ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Empaquetar un modelo entrenado + su runtime (Python, deps, código) en una **imagen Docker** reproducible, optimizada (multi-stage build, capas cacheadas, imagen <500 MB), y segura (non-root user, no secrets baked in). El resultado se corre idéntico en tu laptop, en CI, y en producción.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Escribir un `Dockerfile` correcto para un servicio ML: base slim, multi-stage, layer caching, non-root.
- Diferenciar `COPY` de `ADD`, `RUN` de `CMD` de `ENTRYPOINT`, y cuándo usar cada uno.
- Reducir tamaño de imagen (de 2 GB a <500 MB) con `python:3.12-slim`, `.dockerignore`, y multi-stage builds.
- Versionar imágenes con tags semánticos (`mymodel:1.2.3`) y digests (`@sha256:...`) — y por qué `:latest` es trampa en producción.
- Diagnosticar `image not building`, `image too big`, `slow rebuild` con `docker history`, `dive`, `docker scout`.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Imagen, capa, container, registry | Vocabulario base. |
| 2 | Dockerfile: `FROM`, `COPY`, `RUN`, `CMD`, `ENTRYPOINT` | Las instrucciones que importan. |
| 3 | Layer caching: orden de instrucciones | Diferencia entre build de 2 min vs 30 s. |
| 4 | Multi-stage build | Separar build-deps de runtime-deps. |
| 5 | Imágenes base: `python:slim` vs `distroless` vs `alpine` | Trade-off tamaño / compat / debug. |
| 6 | Security: non-root user, secrets via env/mount | No bakear API keys en la imagen. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Imagen | Plantilla inmutable con el sistema de archivos, las librerías y tu código. |
| Contenedor | Una ejecución de esa imagen. |
| Capa | Cambios de archivos que agrega una instrucción como `RUN` o `COPY`. |
| Contexto de build | Carpeta que se envía al constructor; de ahí salen los `COPY`. |
| Cache | Reutilización de una capa ya construida. |
| Digest | Huella que identifica exactamente una imagen. |

**Recorrido de la lección:** el problema → la intuición → cómo decide el cache → orden de instrucciones → multi-stage → el Dockerfile → práctica.

### 1. El problema

El modelo funciona en tu máquina y falla en el servidor: otra versión de Python, otra versión de `scikit-learn`, una librería del sistema ausente. Un `requirements.txt` ayuda, pero no describe el sistema operativo ni el intérprete.

### 2. La intuición

Hojas transparentes apiladas. Si cambiás la hoja de arriba, las de abajo se reutilizan. Si cambiás una de abajo, hay que redibujar todas las que están encima.

### 3. Cómo decide el cache

La clave de cada capa depende de **la capa anterior**, de la instrucción y, en un `COPY`, del contenido de los archivos copiados. Si la clave ya existe, se reutiliza. Lo simulamos con hashes (es un modelo simplificado del mecanismo):

```python
import hashlib

def construir(pasos, archivos, cache):
    padre, estados = "base", []
    for instruccion, copiados in pasos:
        material = padre + instruccion + "".join(archivos[f] for f in copiados)
        clave = hashlib.sha256(material.encode()).hexdigest()
        estados.append("cache" if clave in cache else "build")
        cache.add(clave)
        padre = clave                   # la siguiente capa depende de esta
    return estados

archivos = {"requirements.txt": "fastapi==0.1", "app.py": "print('v1')"}

malo = [("COPY . /app", ["requirements.txt", "app.py"]),
        ("RUN pip install -r requirements.txt", [])]
bueno = [("COPY requirements.txt /app/", ["requirements.txt"]),
         ("RUN pip install -r requirements.txt", []),
         ("COPY app.py /app/", ["app.py"])]

for nombre, pasos in (("malo", malo), ("bueno", bueno)):
    cache = set()
    construir(pasos, archivos, cache)                       # primer build
    nuevos = dict(archivos, **{"app.py": "print('v2')"})    # tocás solo código
    print(nombre, construir(pasos, nuevos, cache))
```

Con el orden malo, un cambio de una línea obliga a reinstalar las dependencias: `['build', 'build']`. Con el orden bueno solo se rehace la última capa: `['cache', 'cache', 'build']`. La regla es **lo que cambia poco, primero**.

![Comparación del cache de capas con dos órdenes de instrucciones después de cambiar el código](img/capas-cache.svg)

Una consecuencia menos obvia: si nada anterior cambia, `RUN pip install` queda cacheado aunque en el índice haya versiones nuevas. Por eso se fijan versiones.

### 4. Lo que se borra después sigue pesando

Las capas se suman. Borrar un archivo en una capa posterior lo oculta, pero no recupera el espacio ni lo vuelve secreto.

```python
capas = [("base", 120),
         ("RUN instalar compilador", 200),
         ("RUN pip install", 180),
         ("RUN borrar compilador", 0)]

print("una sola etapa:", sum(mb for _, mb in capas), "MB")

runtime = 120 + 180                 # base nueva + solo lo copiado del builder
print("multi-stage:", runtime, "MB")
```

Los tamaños son **inventados** para ver la aritmética: 500 contra 300 MB. En un build multi-stage, la primera etapa compila y la segunda parte de una base limpia y copia únicamente el resultado.

![Multi-stage: la etapa builder tiene compiladores y la etapa final solo recibe las librerías instaladas](img/multi-stage.svg)

### 5. El Dockerfile

No se ejecuta acá porque requiere Docker.

```text
FROM python:3.12-slim AS builder
WORKDIR /build
COPY requirements.txt .
RUN python -m pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim
RUN useradd --create-home --uid 1000 app
WORKDIR /app
COPY --from=builder /install /usr/local
COPY model.joblib app.py ./
USER app
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

```text
# .dockerignore
.git
__pycache__/
data/
mlruns/
.env
```

```text
docker build -t miml:1.0.0 .
docker history miml:1.0.0
docker run --rm -p 8000:8000 miml:1.0.0
docker run --rm miml:1.0.0 whoami
```

Tres detalles que suelen fallar. `--host 0.0.0.0` es necesario porque, con el valor por defecto `127.0.0.1`, el puerto publicado no llega al servidor. `USER` es una instrucción propia del Dockerfile, no un comando de `RUN`. Y `EXPOSE` solo documenta: el puerto se publica con `-p`.

Además, un modelo serializado depende de las versiones con que se guardó: la versión de `scikit-learn` de la imagen debe coincidir con la del entrenamiento.

### 6. Diagnóstico y cuándo usarlo

1. **Cada build reinstala todo:** `COPY . .` está antes de `pip install`.
2. **Contexto enorme:** falta `.dockerignore`.
3. **El contenedor termina enseguida:** leé `docker logs`; revisá el `CMD` y los imports.
4. **No responde desde afuera:** revisá `--host` y `-p`.

Usalo cuando el modelo se ejecuta en una máquina distinta de la tuya. Para un análisis que corre una vez en tu notebook, un entorno virtual alcanza. Un contenedor no garantiza reproducibilidad por sí solo: la etiqueta de la base puede cambiar, y para fijarla se usa el digest.

En la **clase 199** vas a escribir la aplicación que va dentro de esta imagen.

> **Comprobá que entendiste:** ¿por qué se copia `requirements.txt` antes que el resto?

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Si cambia la primera capa, ¿qué pasa con las siguientes?
2. ¿Borrar un secreto en una capa posterior lo elimina de la imagen?
3. ¿Qué gana el multi-stage?
4. ¿Qué diferencia hay entre una etiqueta y un digest?

**Respuestas**

1. Se reconstruyen, porque dependen de ella.
2. No: sigue en la capa donde se escribió.
3. La imagen final no arrastra herramientas de compilación.
4. La etiqueta puede apuntar a otra imagen mañana; el digest, no.

### Ideas para llevarte

- La imagen fija sistema, intérprete y librerías.
- El orden de las instrucciones determina cuánto reutiliza el cache.
- Lo escrito en una capa queda, aunque lo borres después.
- Corré como usuario sin privilegios y sin secretos dentro.
- Medí el tamaño real con `docker history`.

## 📖 Definiciones y características

- **Imagen**: filesystem inmutable + metadata (entrypoint, env, ports). Compuesta por **capas** read-only apiladas (cada `RUN`/`COPY` es una capa).
- **Container**: instancia ejecutándose de una imagen + capa writable encima. Efímero por default — al borrarlo, se pierde lo escrito (salvo volúmenes).
- **Layer caching**: si la instrucción N de tu Dockerfile no cambió ni cambiaron las anteriores, Docker reusa la capa cacheada. **Regla de oro**: lo que cambia poco va primero, lo que cambia mucho va al final.
- **Multi-stage build**: usar varias secciones `FROM ... AS stage` y copiar artefactos de una a otra con `COPY --from=stage`. Permite usar imagen grande para compilar y imagen pequeña para correr.
- **`.dockerignore`**: como `.gitignore` pero para `docker build`. Crítico — sin él, mandás todo el repo (incluido `.git/`, `__pycache__/`, datasets) como build context.
- **Tag semántico** (`myapp:1.2.3`): fija la versión exacta. **Digest** (`myapp@sha256:abc...`): fija el contenido exacto (inmutable). Producción usa digest. `:latest` no tiene garantía — puede cambiar entre `docker pull` y `docker run`.
- **Distroless** (`gcr.io/distroless/python3`): imagen sin shell, sin package manager, casi sin nada. Reduce attack surface; complica debug (no podés `exec` un shell).

## 📂 Dataset / recursos

- **Modelo**: `RandomForestClassifier` entrenado en Iris, serializado con `joblib`.
- **API**: FastAPI sirviendo `POST /predict`.
- Herramientas: `docker>=24`, opcional `dive`, `docker scout`.

## 🧪 Ejercicios

1. **Dockerfile básico**: empaquetá un script `predict.py` que carga `model.pkl` y predice una fila random. `FROM python:3.12-slim`, instalá deps de `requirements.txt`, `COPY . /app`, `CMD ["python", "predict.py"]`. Build con `docker build -t miml:v1 .` y corré.
2. **Layer caching**: cambiá una línea en `predict.py` sin tocar `requirements.txt`. Rebuildá. Confirmá que la capa de `pip install` se reusa (mensaje "CACHED").
3. **Multi-stage**: separá en dos stages: `builder` (`FROM python:3.12 AS builder`, instalá deps con compiladores) y `runtime` (`FROM python:3.12-slim`, copiá solo `site-packages` del builder). Compará tamaño con `docker images`.
4. **Non-root**: agregá `RUN useradd -m app` y, en otra línea, `USER app` antes del `CMD`. Verificá con `docker run --rm miml:v3 whoami`.
5. **Tags y digest**: hacé `docker tag miml:v1 <usuario>/miml:v1` y `docker push <usuario>/miml:v1` a Docker Hub. Obtené el digest con `docker inspect <usuario>/miml:v1 --format '{{index .RepoDigests 0}}'`. Discutí por qué deploys de producción referencian el digest.

## 📝 Homework verificable

Repo con:

1. `Dockerfile` multi-stage que produce imagen <500 MB para un modelo sklearn + FastAPI.
2. `.dockerignore` que excluye `.git`, `__pycache__`, `*.ipynb`, `data/raw`, `mlruns/`.
3. `docker-compose.yml` que levanta el servicio en `:8000` con healthcheck.
4. README del repo con comandos `build`, `run`, `push`, y la URL/digest de la imagen pushed.
5. Output de `dive miml:latest` (o `docker history`) mostrando que ninguna capa única pesa más de 200 MB.

**Criterio de aceptación**: `docker run --rm -p 8000:8000 miml:v1` levanta y responde a `curl localhost:8000/predict -X POST -d '{"features":[5.1,3.5,1.4,0.2]}' -H 'content-type: application/json'`. El contenedor corre como `app`, no como root (`docker exec ... whoami` devuelve `app`).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Imagen pesa 2.5 GB con un modelo de 50 MB | Estás usando `python:3.12` (no slim) y/o trayendo `torch` con CUDA. **Fix**: `python:3.12-slim`, y para inferencia CPU sin GPU: `torch --index-url https://download.pytorch.org/whl/cpu`. |
| Cada build rebuildea todo aunque no cambié deps | Tenés `COPY . /app` antes de `RUN pip install`. **Fix**: `COPY requirements.txt /app/ && RUN pip install -r requirements.txt && COPY . /app`. |
| `docker build` manda 3 GB de context | Falta `.dockerignore`. **Fix**: crearlo con al menos `.git`, `__pycache__`, `*.ipynb_checkpoints`, `data/`, `mlruns/`, `node_modules/`. |
| Error `ModuleNotFoundError` en el container pero local funciona | El `pip install` corrió en otra versión de Python. **Fix**: `python -m pip install` (no solo `pip`), y matcheá `python:X.Y-slim` con tu desarrollo local. |
| Container corre como root | No agregaste `USER` al Dockerfile. **Fix**: `RUN useradd -m -u 1000 app && chown -R app /app` y después la instrucción `USER app`. |
| `:latest` apunta a algo distinto que ayer | `:latest` es mutable. Otro `docker push myimg:latest` lo reemplaza. **Fix**: usá tags semánticos en CI (`myimg:1.2.3`) y digests en producción (`myimg@sha256:...`). |
| `COPY` no encuentra `model.pkl` | El path es relativo al **build context** (el `.` final de `docker build`), no al `Dockerfile`. **Fix**: chequeá que `model.pkl` está dentro de la carpeta que pasaste como context. |

## ❓ Preguntas frecuentes

**❓ ¿`slim`, `alpine`, o `distroless`?**

`slim` (Debian-based, sin doc/locales): default razonable, ~120 MB, glibc, compatible con wheels precompilados. `alpine` (musl): 50 MB pero usa musl, no glibc — wheels precompilados de muchas libs Python no funcionan. `distroless`: la imagen runtime más chica y segura; complica debugging. Para ML: **slim** salvo razón fuerte.

**❓ ¿Docker o Podman?**

Podman es API-compatible con Docker (alias `podman` ↔ `docker`), rootless por default, sin daemon. Para individuales: indistinto. Para producción Kubernetes: el OCI runtime que use el cluster (containerd, CRI-O). Las imágenes son **OCI**, no "Docker images" — funcionan en cualquier OCI runtime.

**❓ ¿Cómo paso credenciales al container?**

(1) Variables de entorno (`docker run -e API_KEY=...`) — visible en `docker inspect`. (2) Secretos montados como archivo (Docker Swarm o Kubernetes Secret; `--secret` de BuildKit es solo para el build) — preferido. (3) IAM role (en EC2/EKS) — el container hereda credenciales sin que las escribas. **Nunca**: `ENV API_KEY=xxx` en el Dockerfile, queda en una capa para siempre.

**❓ ¿Tamaño del modelo dentro o fuera de la imagen?**

Modelos pequeños (<200 MB): adentro, simple. Modelos grandes o que cambian seguido: afuera, en S3/MLflow, bajados en `entrypoint`. Trade-off: adentro = inmutable + lento de pull; afuera = imagen liviana pero acoplamiento con storage.

**❓ ¿`CMD` vs `ENTRYPOINT`?**

`ENTRYPOINT` es el "binario" fijo del container; `CMD` son sus "args default". Combinados: `ENTRYPOINT ["python"]` + `CMD ["app.py"]` → `docker run img otro.py` ejecuta `python otro.py`. Para imagen de modelo: ambos juntos, o solo `CMD ["python", "app.py"]` si querés que sea fácilmente overrideable.

**❓ ¿Por qué `docker scout` o `trivy`?**

Escanean la imagen contra CVE conocidas. Crítico antes de subir a producción — una `python:3.12-slim` de hace 6 meses tiene 200 CVE conocidas; rebuildear con la base actual elimina la mayoría. CI debería tener un step `trivy image myimg:tag --severity HIGH,CRITICAL --exit-code 1`.

## 🔗 Referencias

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 11** — *Model Deployment and Prediction Service*.
- [Docker official docs](https://docs.docker.com/) — *Best practices for writing Dockerfiles*.
- [Dive](https://github.com/wagoodman/dive) — TUI para inspeccionar capas y eficiencia.
- [Docker Scout](https://docs.docker.com/scout/) / [Trivy](https://github.com/aquasecurity/trivy) — vulnerability scanning.
- [`distroless`](https://github.com/GoogleContainerTools/distroless) — imágenes mínimas de Google.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-198-docker-para-empaquetar-modelos-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-198-docker-para-empaquetar-modelos-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 199 — APIs con FastAPI sirviendo modelos](../199-apis-con-fastapi-sirviendo-modelos/README.md)
