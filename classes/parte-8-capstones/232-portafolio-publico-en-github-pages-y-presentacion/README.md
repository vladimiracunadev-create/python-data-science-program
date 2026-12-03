# Clase 232 — Portafolio público en GitHub Pages y presentación

> Parte: **8 — Capstones** · Fuentes: Chip Huyen, *How to build a data science portfolio* + Eugene Yan, *What I learned from looking at 200 ML portfolios* + Mitchell et al., [*Model Cards for Model Reporting*](https://arxiv.org/abs/1810.03993) (FAT* 2019). ⏱️ Duración estimada: **150 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Empaquetar los tres capstones (229, 230, 231) en un **portafolio público** que un reclutador entienda en **30 segundos**: sitio en GitHub Pages, demos hosted, blog técnico, deck de presentación y CV. La regla es **calidad > cantidad**: 3 proyectos terminados con métricas honestas valen más que 10 a medias.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Estructurar un sitio de portafolio con **MkDocs Material** o **Quarto** desplegado en GitHub Pages.
- Escribir un **README de proyecto** que comunica problema, approach, métricas y limitaciones sin marketing vacío.
- Publicar **demos hosted** (Streamlit Community Cloud, HuggingFace Spaces) y un blog técnico por capstone.
- Armar un **deck de 10-15 slides** que cuenta cada proyecto en formato problema → datos → enfoque → resultado → trade-offs.
- Detectar y evitar los **antipatterns** clásicos (10 proyectos a medias, README sin números, demo rota).

## 🗺️ Componentes del portafolio

| # | Componente | Para qué sirve |
|---|---|---|
| 1 | **README pulido** por proyecto | Es la primera impresión. Badge de CI, hero image, quick start, métricas, limitaciones. |
| 2 | **Demos hosted** (Streamlit/HF Spaces) | El reclutador clickea y prueba en 10 seg. Sin demo = invisible. |
| 3 | **Blog técnico** (1 post por capstone) | Demuestra que sabés **comunicar** además de codear. Más diferenciador que el código. |
| 4 | **Presentación (deck 10-15 slides)** | Para entrevistas técnicas y meetups. Reusable como guion de video. |
| 5 | **Video demo (2-3 min)** | Loom o screencast. Único formato consumible para un reclutador no técnico. |
| 6 | **CV técnico (1 página)** | Verbo de impacto + número medible. Linkea a portafolio, no al revés. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Portafolio | Sitio que reúne tus proyectos y permite comprobarlos. |
| Sitio estático | Archivos ya generados, sin un servidor propio que ejecute código. |
| Demo | Versión que se puede probar sin instalar nada. |
| Evidencia | Algo que el lector puede verificar: código, métrica, enlace. |
| Despliegue | Publicar el sitio en una dirección. |

**Recorrido de la lección:** público → fases → README generado desde las métricas → revisión automática → publicación.

### 1. El problema y la intuición

Quien revisa suele tener poco tiempo. Un portafolio se parece a una vidriera: muestra poco y claro, y deja entrar a quien quiera ver más. Tomá los «30 segundos» de esta clase como una regla práctica de diseño, no como una medición.

### 2. Cómo planificar

Definí a quién le escribís y qué querés que haga (probar la demo, escribirte). Para cada proyecto, juntá antes de diseñar nada: problema, datos y licencia, métrica con baseline, una figura, una limitación y el comando para correrlo.

### 3. Fases y decisiones

![Tres niveles de lectura de un portafolio: portada, página de proyecto y repositorio](img/niveles.svg)

1. **Congelar** los proyectos: cada repo corre desde cero.
2. **Escribir** un README por proyecto.
3. **Armar** el sitio y publicarlo, primero con una sola página.
4. **Demo** del proyecto que mejor se explica solo.
5. **Presentación:** problema → datos → enfoque → resultado → límites.
6. **Prueba:** pedile a otra persona que lo recorra sin tu ayuda.

| Decisión | Elegí | Cuando |
|---|---|---|
| Generador | MkDocs | El sitio es sobre todo texto. |
| Generador | Quarto | Publicás notebooks con fórmulas y gráficos. |
| Demo | Servicio de hosting | Aceptás que se suspenda sin uso. |
| Demo | GIF o video | La demo es cara o usa datos privados. |

### 4. Un ejemplo a mano

«Logré 97.7 % de balanced accuracy» no dice cuánto aportaste. Si el baseline tiene 50.0 %, la mejora es de 47.7 **puntos porcentuales**. Escribí las dos cifras.

![Balanced accuracy del baseline y de la regresión logística, con desvío entre folds](img/baseline.svg)

### 5. Proyecto mínimo ejecutable

La idea: que las cifras del README salgan del código y no se copien a mano.

```python
from sklearn.datasets import load_breast_cancer
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_breast_cancer(return_X_y=True)
metricas = {}
for nombre, modelo in {
    "baseline": DummyClassifier(strategy="most_frequent"),
    "logistica": make_pipeline(StandardScaler(), LogisticRegression()),
}.items():
    s = cross_val_score(modelo, X, y, cv=5, scoring="balanced_accuracy")
    metricas[nombre] = (float(s.mean()), float(s.std()))
    print(f"{nombre:10s} {s.mean():.3f} ± {s.std():.3f}")
```

```python
secciones = {
    "Problema": "Clasificar tumores como benignos o malignos (ejercicio educativo).",
    "Datos": f"Breast Cancer Wisconsin de scikit-learn: {len(y)} filas, {X.shape[1]} columnas.",
    "Resultados": "\n".join(["| Modelo | Balanced accuracy (CV 5) |", "|---|---|"]
        + [f"| {n} | {m:.3f} ± {d:.3f} |" for n, (m, d) in metricas.items()]),
    "Cómo correrlo": "    uv sync\n    uv run python train.py",
    "Limitaciones": "Datos de una sola fuente. No sirve para diagnóstico.",
}
readme = "# Clasificador de tumores\n\n" + "\n\n".join(
    f"## {titulo}\n\n{cuerpo}" for titulo, cuerpo in secciones.items())
print(readme.split("## Resultados")[1].split("## Cómo")[0].strip())
```

Ahora un control automático, como el que correrías en CI antes de publicar:

```python
import re
import tempfile
from pathlib import Path

def revisar(carpeta):
    texto = (carpeta / "README.md").read_text(encoding="utf-8")
    fallas = [f"falta la sección {s}" for s in secciones if f"## {s}" not in texto]
    if "baseline" not in texto:
        fallas.append("sin baseline")
    for destino in re.findall(r"\]\(([^)]+)\)", texto):      # enlaces locales rotos
        if not destino.startswith("http") and not (carpeta / destino).exists():
            fallas.append(f"enlace roto: {destino}")
    return fallas

with tempfile.TemporaryDirectory() as tmp:
    carpeta = Path(tmp)
    (carpeta / "README.md").write_text("# Mi modelo\n\nFunciona muy bien. ![demo]" "(demo.gif)",
                                       encoding="utf-8")
    print("antes:", len(revisar(carpeta)), "fallas;", revisar(carpeta)[-2:])
    (carpeta / "README.md").write_text(readme, encoding="utf-8")
    print("después:", revisar(carpeta))
```

El README inicial tiene 7 fallas: le faltan las cinco secciones, no hay baseline y la demo apunta a un archivo que no existe. El generado pasa. El control no sabe si el texto es bueno: eso lo juzga una persona.

### 6. Publicar

Estos comandos no se ejecutan acá: instalan paquetes y publican en internet.

```text
pip install mkdocs-material
mkdocs new portfolio
cd portfolio
mkdocs build --strict
mkdocs gh-deploy
```

Para usar el tema, agregá `theme:` con `name: material` en `mkdocs.yml`; `gh-deploy` necesita que la carpeta sea un repositorio git con remoto en GitHub. Antes de publicar, revisá que no haya claves, datos personales ni datasets que no puedas redistribuir.

### 7. Criterios de calidad

- La portada dice quién sos, qué hacés y enlaza los proyectos.
- Cada cifra tiene baseline, dataset y forma de evaluación.
- Los comandos del README funcionan en un clon limpio.
- Los enlaces responden y la demo avisa si tarda en despertar.
- Se lee bien en el teléfono y las imágenes tienen texto alternativo.

### 8. Diagnóstico, cuándo usarlo y qué sigue

| Señal | Qué hacer |
|---|---|
| Quien prueba no entiende el problema | Reescribí las dos primeras líneas sin jerga. |
| Preguntan «¿contra qué comparaste?» | Falta el baseline a la vista. |
| La demo falla | Revisá versiones fijadas y logs; dejá un video de respaldo. |
| Nunca está listo | Publicá una versión con un proyecto y agregá el resto. |

Si tu trabajo es confidencial, no lo publiques: usá datos públicos, o contá el enfoque sin detalles y con permiso. Esta es la última clase; lo que sigue es mantener el portafolio al día con lo que aprendas.

### Practicá antes de los ejercicios

1. ¿Por qué generar la tabla desde el código?
2. Un modelo pasa de 0.80 a 0.84. ¿Cuántos puntos porcentuales mejora?
3. ¿Qué detecta el control y qué no?
4. Subiste una clave y borraste el archivo en el commit siguiente. ¿Alcanza?

**Respuestas**

1. Para que no quede desactualizada ni mal copiada.
2. 4 puntos porcentuales.
3. Secciones, la palabra baseline y enlaces locales; no la claridad ni los enlaces externos.
4. No: hay que revocar la clave, porque sigue en el historial.

### Ideas para llevarte

- Pocos proyectos, terminados y verificables.
- Cada número con su comparación.
- Decir los límites genera confianza.
- Que otra persona lo pruebe antes de compartirlo.

## 📖 Definiciones y características

- **Portafolio**: sitio público (no PDF) que centraliza proyectos, blog, CV y links de contacto. Vive en `username.github.io` o subdominio propio.
- **GitHub Pages**: hosting estático gratis de GitHub. Build con Jekyll por defecto, pero podés deployar cualquier sitio estático (MkDocs, Quarto, Docusaurus, Hugo).
- **MkDocs Material**: generador estático en Python; búsqueda built-in, dark mode, navegación lateral. Lo más rápido de levantar. Está en modo mantenimiento desde fines de 2025 (sus autores desarrollan Zensical como sucesor).
- **Quarto**: generador científico (Posit/RStudio); ejecuta notebooks `.qmd`/`.ipynb` y renderiza con bibliografía BibTeX y matemáticas LaTeX. Ideal si tu blog tiene mucho código + plots.
- **Model Card** (Mitchell et al., 2019): ficha estándar de un modelo — datos de entrenamiento, métricas por subgrupo, casos de uso previstos y NO previstos, riesgos éticos.
- **Hero image / GIF**: imagen o screencast al inicio del README que muestra el output en 1 vistazo. Sin hero, nadie scrollea.
- **Quick start de 30 segundos**: bloque `bash` con 3-5 líneas para correr el proyecto local. Si no entra en 30 seg, perdiste al reviewer.
- **Reproducibilidad** (Parte 7): lock file + Dockerfile + CI verde + dataset documentado. Es el diferenciador entre "proyecto de tutorial" y "proyecto serio".

## 📂 Recursos

- Herramientas: **MkDocs Material**, **Quarto**, **Streamlit Community Cloud**, **HuggingFace Spaces**, **Render**, **Vercel**.
- Templates: [`mkdocs-material` starter](https://squidfunk.github.io/mkdocs-material/getting-started/), [Quarto blog template](https://quarto.org/docs/websites/website-blog.html).
- Inspiración: portfolios de Eugene Yan, Chip Huyen, Vicki Boykis, Hamel Husain — todos en `eugeneyan.com`, `huyenchip.com`, etc.

## 🧪 Ejercicios

1. **MkDocs Material setup**: `pip install mkdocs-material`, `mkdocs new portfolio`, editar `mkdocs.yml` con tema material y deployar a `gh-pages` con `mkdocs gh-deploy`. Verificar que el sitio carga en `https://<user>.github.io/portfolio`.
2. **README de capstone**: tomar el capstone 229 (tabular) y reescribir el README con hero image, badges (CI, license, Python version), quick start de 30 seg, sección "decisiones técnicas" (3 bullets) y "limitaciones" (3 bullets).
3. **Demo hosted**: subir el capstone 231 (visión) a HuggingFace Spaces con Gradio. URL pública compartible.
4. **Blog post técnico**: escribir 1 post de 800-1500 palabras sobre el capstone 229 (tabular) siguiendo el outline problema → datos → approach → resultado con un plot → trade-offs → próximos pasos.
5. **Deck**: armar 10-15 slides (Google Slides, Marp o `reveal.js`) presentando los 3 capstones con la regla de "1 idea por slide".

## 📝 Homework verificable

Sitio en GitHub Pages con:

1. **Index** con foto, bio de 3 líneas, links a 3 proyectos, link a blog, link a CV PDF, link a LinkedIn/GitHub.
2. **Una página por proyecto** (3 capstones) con README + Model Card + link a demo + link a blog post + link a repo.
3. **Blog** con al menos 1 post técnico publicado.
4. **CV PDF** de 1 página linkeado desde el index.
5. **Demos**: al menos 1 de los 3 proyectos con demo hosted funcionando (Streamlit Cloud o HF Spaces).

**Criterio de aceptación**: un reclutador no técnico abre el sitio, en **30 segundos** sabe (a) tu nombre, (b) qué hacés, (c) ve un proyecto con métricas, (d) puede clickear una demo que funciona. Si falla algún paso → el portafolio no aprueba.

## ⚠️ Errores comunes

| Síntoma | Causa y cómo arreglar |
|---|---|
| README dice "implementé un modelo de ML para clasificar" sin número | Cero métricas, cero credibilidad. **Fix**: poner accuracy/F1/AUC con baseline y mejora absoluta. |
| 10 proyectos en el portafolio, todos a 30% | Cantidad sin profundidad. **Fix**: borrar 7, dejar 3 con README pulido, demo y blog. |
| Demo rota (link a Streamlit que duerme y nunca despierta) | Los hostings gratuitos suspenden las apps sin tráfico (Streamlit Community Cloud, tras 12 horas) y despertarlas tarda. **Fix**: avisar que la primera carga demora y probar el link antes de compartirlo. |
| Hero image inexistente — README es solo texto | Sin imagen no scrollean. **Fix**: GIF de 5 seg del output, o screenshot del dashboard/plot. |
| `requirements.txt` con `pandas` sin versión | Imposible reproducir. **Fix**: lock file (`uv.lock`/`poetry.lock`) committeado. |
| CV de 3 páginas con responsabilidades genéricas | Nadie lee la pág 2. **Fix**: 1 página, verbos de impacto + números (`redujo latencia de inferencia 40% migrando a ONNX`). |

## ❓ Preguntas frecuentes

**❓ ¿MkDocs Material o Quarto?**

MkDocs Material si el sitio es **documentación + landing**. Quarto si el sitio tiene **mucho notebook ejecutable y math** (papers, posts técnicos largos con BibTeX). Ambos deployan a GitHub Pages igual.

**❓ ¿Necesito dominio propio?**

No para empezar. `username.github.io` funciona perfecto. Comprá dominio (`tunombre.dev`, ~12 USD/año) cuando el portafolio esté en versión estable y quieras una URL más memorable.

**❓ ¿Y si no tengo experiencia laboral todavía?**

El portafolio **reemplaza** la falta de experiencia laboral. 3 capstones con métricas, demo y blog post pesan más en una entrevista junior que "tomé 5 cursos en Coursera".

**❓ ¿Subo el código del homework de las clases?**

No al portafolio principal. Mantenelos en un repo aparte (`python-data-science-program-homework`). El portafolio es solo para proyectos pulidos.

**❓ ¿Cuánto tiempo dedicar al portafolio antes de aplicar a trabajos?**

Regla práctica: **1 semana** de pulido full-time tras terminar el capstone 231. Pasada esa semana, aplicás aunque no sea perfecto — el portafolio se itera con feedback real de entrevistas.

## 🔗 Referencias

- Chip Huyen, *How to build a data science portfolio* — [huyenchip.com](https://huyenchip.com/).
- Eugene Yan, *What I learned from looking at 200 ML portfolios* — [eugeneyan.com](https://eugeneyan.com/).
- [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) — documentación oficial.
- [Quarto](https://quarto.org/) — sitio oficial, especialmente *Websites* y *Blogs*.
- [HuggingFace Spaces](https://huggingface.co/spaces) — hosting gratis para demos.
- Mitchell, M. et al. *Model Cards for Model Reporting* (FAT* 2019) — [arxiv:1810.03993](https://arxiv.org/abs/1810.03993).

## 🎓 Cierre del programa

Llegaste a la clase **232 de 232**. Empezaste con `print("hola mundo")` y terminás con un portafolio público, tres capstones con métricas honestas, demos hosted y un blog que explica cómo pensás. El programa termina acá; tu trabajo como practicante de data science recién arranca. Lo que sigue no es otro curso — es elegir una vertical (research, applied science, MLE, product DS), buscar a la gente que está haciendo el trabajo que querés hacer, y empezar a contribuir: issues en open source, posts en tu blog, charlas en meetups, un proyecto nuevo cada trimestre. La ventaja competitiva no es saber más algoritmos: es **enviar cosas terminadas, medibles y reproducibles**. Eso ya lo sabés hacer.

Gracias por llegar hasta acá. Ahora andá a romperla.

[⬅️ Volver al índice general](../../../README.md) · [📚 Índice de Parte 8](../README.md)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-232-portafolio-publico-en-github-pages-y-presentacion-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-232-portafolio-publico-en-github-pages-y-presentacion-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.
