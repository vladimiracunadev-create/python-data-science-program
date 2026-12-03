# Parte 0 — Prerrequisitos: Python + NumPy + pandas + visualización + SQL + APIs

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏭️ Parte siguiente](../parte-1-machine-learning-clasico/README.md)

**49 clases** · ~11–13 semanas a ritmo moderado · ✅ Contenido completo

**Fuentes (por bloque):**

- **VanderPlas** ([*Python Data Science Handbook*](https://jakevdp.github.io/PythonDataScienceHandbook/)) — NumPy (014–021), pandas (022–032), visualización (035–041).
- **Ramalho** ([*Fluent Python* 2e](https://www.fluentpython.com/)) — Python idiomático (006–013).
- **Tanimura** ([*SQL for Data Scientists*](https://www.oreilly.com/library/view/sql-for-data/9781492088776/)) — SQL (043–044).
- **Mitchell** ([*Web Scraping with Python* 2e](https://www.oreilly.com/library/view/web-scraping-with/9781491985564/)) — clase 048.
- **Docs oficiales** (Python, requests, BeautifulSoup, folium/plotly, MongoDB) cuando son la mejor referencia.

Cada clase tiene su `README.md` con objetivo, resultados de aprendizaje verificables, dataset recomendado, 5 ejercicios y homework con criterio de aceptación. Cada `notebook.ipynb` trae 10–18 celdas mezclando markdown explicativo + código ejecutable (basado en VanderPlas/Ramalho donde aplica).

**✨ Ampliación pedagógica (v2.2.0):** todas las 49 clases incluyen además tres secciones nuevas:

- **📖 Definiciones y características** — términos técnicos con explicación y características clave.
- **⚠️ Errores comunes** — tabla de síntomas/mensajes con causa y solución concretas (los bugs que ven los alumnos en clase).
- **❓ Preguntas frecuentes** — FAQs auténticas que aparecen al estudiar cada tema.

---

## 🎯 ¿De qué trata esta parte?

Esta parte construye **toda la base técnica** que el resto del programa da por sentada. No es "introducción a Python" — es el conjunto mínimo de herramientas con las que un data scientist trabaja a diario: el lenguaje, los entornos reproducibles, el control de versiones, el stack numérico (NumPy / pandas), la visualización (matplotlib / seaborn / plotly), el acceso a datos (SQL, NoSQL, APIs, scraping) y la disciplina de proyecto (logging, type hints, manejo de errores, estructura cookiecutter).

El recorrido es deliberadamente extenso porque cada laguna acá se convierte en deuda invisible que aparece después en Parte 1 (ML clásico) y Parte 2 (Deep Learning). Quien complete bien esta parte puede leer cualquier notebook profesional, reproducirlo, modificarlo y debuggearlo.

## 🧩 Problemas que resuelve

- Configurar un entorno Python aislado y reproducible (venv / uv / conda) sin colisiones de dependencias.
- Manipular datasets tabulares de tamaño medio (cientos de miles de filas) sin caer en bucles ni código lento.
- Limpiar, transformar y unir datos sucios usando pandas (faltantes, tipos, formatos, joins, groupby).
- Producir gráficos publicables (no solo `df.plot()`) con matplotlib + seaborn, incluyendo mapas geográficos.
- Consultar bases relacionales con SQL avanzado (CTEs, window functions) y conectarlas desde Python.
- Acceder a datos externos vía APIs REST y, cuando no hay API, mediante web scraping responsable.

## 🎓 Resultados de aprendizaje

Al finalizar esta parte, el estudiante podrá:

- Levantar un proyecto nuevo con estructura reproducible, dependencias fijadas y `pre-commit` en menos de 10 minutos.
- Escribir código NumPy/pandas vectorizado (sin loops) y justificar por qué es más rápido.
- Diseñar visualizaciones efectivas que comuniquen una conclusión, no solo "que se vean lindas".
- Escribir consultas SQL no triviales (window functions, CTEs recursivas) y traducirlas a pandas y viceversa.
- Extraer datos de una API o sitio web y dejarlos listos para análisis, manejando paginación y rate-limiting.

## 🧭 Antes de empezar

**¿Qué es esto, en una frase?** Es aprender a pedirle a un computador que consiga datos, los ordene, los calcule y los muestre, de forma que otra persona pueda repetirlo.

Pensá en las ventas de una tienda. Llegan en archivos distintos, con fechas escritas de varias maneras y celdas vacías. A mano se puede hacer una vez; con código se hace igual cada mes y queda escrito qué se hizo. No se da por sabido Python: la parte empieza por instalarlo.

**Vocabulario mínimo**

| Término | Significado | En el ejemplo |
|---|---|---|
| Script o notebook | Archivo con instrucciones; el notebook las ejecuta por celdas | El informe de ventas |
| Librería | Código ya hecho que se importa | pandas |
| Entorno virtual | Instalación aislada de librerías para un proyecto | Las versiones que usa la tienda |
| Repositorio | Carpeta cuyo historial de cambios guarda Git | El proyecto y sus versiones |
| Array | Grilla de valores del mismo tipo | Los precios |
| DataFrame | Tabla con filas y columnas con nombre | Las ventas |
| Consulta | Pregunta escrita a una base de datos | «Total por mes» |
| API | Puerta por la que un programa pide datos a otro | El valor del dólar de hoy |

**Qué conviene traer:** saber usar archivos y carpetas, un computador donde puedas instalar programas y paciencia para leer mensajes de error.

### El camino de un dato

![Cinco pasos: obtener, cargar, limpiar, analizar y mostrar](img/flujo.svg)

Cada paso depende del anterior. Un gráfico extraño suele venir de una carga o una limpieza mal hecha.

### Qué herramienta mirar primero

![Qué herramienta usar según se tengan números, tablas, un patrón que ver, una base de datos o datos en internet](img/mapa-herramientas.svg)

## 🗺️ Recorrido clase por clase

![Los siete bloques de la Parte 0 y sus clases](img/recorrido.svg)

Los bloques están en orden de dependencia. En cada clase se indica **qué pregunta responde**.

### Bloque 1 · Preparar el taller

Antes de analizar nada hace falta un lugar de trabajo que se pueda reconstruir en otro computador y deshacer cuando algo se rompe.

| Clase | Qué vas a entender |
|---|---|
| [**001** Python y entornos](001-instalacion-de-python-3-12-y-entornos-virtuales-venv-uv-conda/README.md) | ¿Cómo instalo Python sin que un proyecto rompa a otro? Un entorno virtual por proyecto, con `venv`, `uv` o `conda`. |
| [**002** Jupyter](002-jupyter-y-jupyterlab-kernels-magics-debugging-profiling/README.md) | ¿Cómo pruebo código de a poco? Celdas, kernel, comandos mágicos, depuración y medición de tiempos. |
| [**003** Git y GitHub](003-git-y-github-para-data-scientists/README.md) | ¿Cómo vuelvo atrás y trabajo con otros? Commits, ramas, conflictos, revisiones y qué archivos no subir. |
| [**004** Estructura de proyecto](004-estructura-reproducible-de-proyecto-cookiecutter-data-science/README.md) | ¿Dónde va cada archivo? Separa datos originales, notebooks, código y modelos, e introduce las pruebas con pytest. |
| [**005** Editor](005-vs-code-cursor-para-python-y-jupyter/README.md) | ¿Cómo trabajo cómodo? VS Code o Cursor con intérprete correcto, depurador, formateo y pruebas. |

### Bloque 2 · El lenguaje Python

Primero guardar y recorrer información; después organizar el código para que se entienda y falle de forma clara.

| Clase | Qué vas a entender |
|---|---|
| [**006** Tipos y control de flujo](006-python-tipos-estructuras-control-de-flujo/README.md) | ¿Cómo guardo datos y decido qué hacer? Listas, diccionarios, bucles y la diferencia entre lo que se puede modificar y lo que no. |
| [**007** Comprehensions y generadores](007-comprehensions-y-generadores/README.md) | ¿Cómo transformo una colección en una línea? Y cómo procesar elementos de a uno cuando no caben todos en memoria. |
| [**008** Funciones](008-funciones-args-kwargs-lambdas-closures/README.md) | ¿Cómo reutilizo un cálculo? Parámetros flexibles, funciones que reciben funciones y closures. |
| [**009** Excepciones](009-manejo-de-excepciones-y-context-managers/README.md) | ¿Qué pasa cuando algo sale mal? Capturar errores concretos y cerrar recursos con `with`. |
| [**010** Clases y dataclasses](010-oop-basico-dataclasses-herencia/README.md) | ¿Cómo junto datos con su comportamiento? Clases, registros con `@dataclass` y cuándo heredar. |
| [**011** pathlib y archivos](011-pathlib-lectura-y-escritura-de-archivos/README.md) | ¿Cómo leo y escribo archivos en cualquier sistema? Rutas como objetos en lugar de texto pegado a mano. |
| [**012** Logging](012-logging/README.md) | ¿Cómo sé qué hizo mi programa? Mensajes con nivel y destino en lugar de `print`. |
| [**013** Type hints](013-type-hints-y-mypy/README.md) | ¿Cómo declaro qué recibe y devuelve una función? Anotaciones que `mypy` revisa antes de ejecutar. |

### Bloque 3 · NumPy: calcular con muchos números

Un *array* es una grilla de valores del mismo tipo. La idea central es operar sobre todos a la vez, sin escribir el bucle.

| Clase | Qué vas a entender |
|---|---|
| [**014** Arrays](014-numpy-tipos-creacion-atributos/README.md) | ¿Qué es un array y cómo lo creo? Forma, tipo de dato y memoria que ocupa. |
| [**015** Vectorización](015-numpy-ufuncs-y-vectorizacion/README.md) | ¿Cómo calculo sin bucles? Las ufuncs aplican una operación a cada elemento mucho más rápido. |
| [**016** Agregaciones](016-numpy-agregaciones/README.md) | ¿Cómo resumo muchos valores? Sumas, promedios y percentiles, eligiendo bien el eje. |
| [**017** Broadcasting](017-numpy-broadcasting/README.md) | ¿Cómo opero arrays de formas distintas? Las reglas que estiran el más pequeño sin copiarlo. |
| [**018** Máscaras e índices](018-numpy-boolean-masks-y-fancy-indexing/README.md) | ¿Cómo selecciono los que cumplen una condición? Filtros, listas de posiciones y cuándo se obtiene una copia. |
| [**019** Ordenar y buscar](019-numpy-ordenamiento-y-busqueda/README.md) | ¿Cómo encuentro los mayores o una posición? `argsort`, `partition` y búsqueda binaria. |
| [**020** Álgebra lineal](020-numpy-algebra-lineal-con-numpy-linalg/README.md) | ¿Cómo multiplico matrices y resuelvo sistemas? La matemática que usan los modelos. |
| [**021** Aleatoriedad](021-numpy-aleatoriedad-y-semillas/README.md) | ¿Cómo genero azar que se pueda repetir? Generadores con semilla y distribuciones comunes. |

### Bloque 4 · Tablas: pandas, Polars y formatos

Es el bloque más largo porque aquí se va buena parte del trabajo diario: leer, limpiar, unir y resumir tablas.

| Clase | Qué vas a entender |
|---|---|
| [**022** Series y DataFrame](022-pandas-series-y-dataframe/README.md) | ¿Qué es una tabla en pandas? Columnas con un índice que etiqueta cada fila. |
| [**023** Indexación](023-pandas-indexacion-loc-iloc-at-iat/README.md) | ¿Cómo pido filas y celdas concretas? Por etiqueta (`loc`) o por posición (`iloc`). |
| [**024** Operaciones y alineación](024-pandas-operaciones-y-alineacion/README.md) | ¿Cómo calculo entre columnas o tablas? pandas empareja por índice, no por orden. |
| [**025** Datos faltantes](025-pandas-datos-faltantes/README.md) | ¿Qué hago con las celdas vacías? Detectarlas y decidir entre eliminar, rellenar o marcar. |
| [**026** MultiIndex](026-pandas-multiindex/README.md) | ¿Cómo represento niveles, como país y ciudad? Índices jerárquicos y cuándo aplanarlos. |
| [**027** Unir tablas](027-pandas-concat-merge-join/README.md) | ¿Cómo junto datos de dos fuentes? `concat`, `merge` y cómo detectar filas duplicadas o perdidas. |
| [**028** Groupby](028-pandas-groupby-split-apply-combine/README.md) | ¿Cuánto vale algo por cada grupo? Dividir, aplicar un cálculo y recombinar. |
| [**029** Tablas dinámicas](029-pandas-pivot-tables-y-crosstab/README.md) | ¿Cómo cruzo dos categorías? `pivot_table` y `crosstab`. |
| [**030** Texto](030-pandas-operaciones-vectorizadas-sobre-strings/README.md) | ¿Cómo limpio columnas de texto? El accesor `.str` y una introducción a expresiones regulares. |
| [**031** Series de tiempo](031-pandas-series-de-tiempo-resampling-rolling/README.md) | ¿Cómo trabajo con fechas? Cambiar de frecuencia y calcular promedios móviles. |
| [**032** eval y query](032-pandas-eval-y-query/README.md) | ¿Cómo escribo filtros largos de forma legible? Expresiones dentro de un texto. |
| [**033** Polars](033-polars-dataframes-modernos/README.md) | ¿Y si pandas se queda corto? Otra librería de tablas, paralela y capaz de planificar antes de ejecutar. |
| [**034** Parquet, Arrow, DuckDB](034-parquet-arrow-pyarrow-duckdb/README.md) | ¿Cómo guardo datos grandes mejor que en CSV? Formatos por columnas y consultas SQL sobre ellos. |

### Bloque 5 · Gráficos y mapas

Un buen gráfico responde una pregunta. Primero se aprende a construirlo y después a que se lea sin explicación.

| Clase | Qué vas a entender |
|---|---|
| [**035** Figura y ejes](035-matplotlib-anatomia-figura-axes/README.md) | ¿De qué partes se compone un gráfico? La figura, sus ejes y lo que se dibuja en ellos. |
| [**036** Gráficos básicos](036-matplotlib-line-scatter-bar-histogram-boxplot/README.md) | ¿Cuál elijo? Líneas, puntos, barras, histograma y caja según la pregunta. |
| [**037** Subplots](037-matplotlib-subplots-y-gridspec/README.md) | ¿Cómo muestro varios juntos? Grillas regulares y disposiciones a medida. |
| [**038** Leyendas y anotaciones](038-matplotlib-legends-colorbars-ticks-anotaciones/README.md) | ¿Cómo guío la mirada? Leyendas, escalas de color, marcas y flechas. |
| [**039** Estilos](039-matplotlib-stylesheets/README.md) | ¿Cómo doy un aspecto consistente? Hojas de estilo incluidas y propias. |
| [**040** Gráficos 3D](040-matplotlib-3d-plotting/README.md) | ¿Cuándo sirve una tercera dimensión? Cómo hacerlos y por qué casi siempre basta con 2D. |
| [**041** Seaborn](041-seaborn-distribuciones-relaciones-categoricas-facetas/README.md) | ¿Cómo comparo distribuciones y categorías con poco código? Gráficos directos desde un DataFrame. |
| [**042** Mapas](042-visualizacion-geografica-plotly-folium/README.md) | ¿Cómo muestro datos con ubicación? Mapas interactivos con folium y Plotly. |

### Bloque 6 · Bases de datos

Cuando los datos viven en un servidor o en un archivo de base de datos, conviene pedir solo lo necesario en lugar de cargar todo.

| Clase | Qué vas a entender |
|---|---|
| [**043** SQL fundamental](043-sql-fundamental-select-where-join-group-by-having/README.md) | ¿Cómo pregunto a una base? Filtrar, unir y agrupar, y en qué orden se ejecuta. |
| [**044** SQL avanzado](044-sql-avanzado-ctes-window-functions-subqueries-correlacionadas/README.md) | ¿Cómo hago rankings o acumulados sin perder filas? CTE, funciones de ventana y subconsultas. |
| [**045** SQL desde Python](045-sql-desde-python-sqlite3-sqlalchemy-duckdb/README.md) | ¿Cómo conecto consulta y análisis? `sqlite3`, SQLAlchemy y DuckDB, sin pegar texto en las consultas. |
| [**046** MongoDB](046-nosql-mongodb-con-pymongo/README.md) | ¿Y si los datos no encajan en una tabla fija? Documentos parecidos a JSON y sus consultas. |

### Bloque 7 · Datos desde internet

Si el sitio ofrece una API, se usa. El scraping queda para cuando no la hay, respetando sus condiciones.

| Clase | Qué vas a entender |
|---|---|
| [**047** APIs REST](047-apis-rest-con-requests/README.md) | ¿Cómo pido datos a un servicio? Peticiones, códigos de respuesta, autenticación, páginas y límites. |
| [**048** Web scraping](048-web-scraping-con-beautifulsoup/README.md) | ¿Y si solo hay una página web? Extraer del HTML con BeautifulSoup, con sus límites éticos y legales. |
| [**049** Peticiones asíncronas](049-async-httpx-aiohttp-para-data-scientists/README.md) | ¿Cómo pido cientos de cosas sin esperar una por una? `asyncio` y `httpx`, limitando la concurrencia. |

### Cómo saber que podés avanzar

- Creás un entorno nuevo, instalás lo necesario y guardás el proyecto en Git sin consultar los pasos.
- Escribís funciones propias y, ante un error, leés el mensaje y encontrás la línea que lo causa.
- Reemplazás un bucle sobre números por una operación de NumPy y explicás qué hace cada eje.
- Cargás una tabla sucia, tratás los vacíos, la unís con otra y comprobás que no se duplicaron ni perdieron filas.
- Elegís un gráfico según la pregunta y le ponés título, ejes y unidades.
- Resolvés la misma pregunta con SQL y con pandas y obtenés el mismo resultado.
- Traés datos de una API controlando errores, páginas y límites de uso.

## 📚 Índice de clases (49)

- [001 — Instalación de Python 3.12+ y entornos virtuales (venv, uv, conda)](001-instalacion-de-python-3-12-y-entornos-virtuales-venv-uv-conda/README.md)
- [002 — Jupyter y JupyterLab — kernels, magics, debugging, profiling](002-jupyter-y-jupyterlab-kernels-magics-debugging-profiling/README.md)
- [003 — Git y GitHub para data scientists](003-git-y-github-para-data-scientists/README.md)
- [004 — Estructura reproducible de proyecto (cookiecutter-data-science)](004-estructura-reproducible-de-proyecto-cookiecutter-data-science/README.md)
- [005 — VS Code / Cursor para Python y Jupyter](005-vs-code-cursor-para-python-y-jupyter/README.md)
- [006 — Python: tipos, estructuras, control de flujo](006-python-tipos-estructuras-control-de-flujo/README.md)
- [007 — Comprehensions y generadores](007-comprehensions-y-generadores/README.md)
- [008 — Funciones: args, kwargs, lambdas, closures](008-funciones-args-kwargs-lambdas-closures/README.md)
- [009 — Manejo de excepciones y context managers](009-manejo-de-excepciones-y-context-managers/README.md)
- [010 — OOP básico, dataclasses, herencia](010-oop-basico-dataclasses-herencia/README.md)
- [011 — pathlib, lectura y escritura de archivos](011-pathlib-lectura-y-escritura-de-archivos/README.md)
- [012 — Logging](012-logging/README.md)
- [013 — Type hints y mypy](013-type-hints-y-mypy/README.md)
- [014 — NumPy: tipos, creación, atributos](014-numpy-tipos-creacion-atributos/README.md)
- [015 — NumPy: ufuncs y vectorización](015-numpy-ufuncs-y-vectorizacion/README.md)
- [016 — NumPy: agregaciones](016-numpy-agregaciones/README.md)
- [017 — NumPy: broadcasting](017-numpy-broadcasting/README.md)
- [018 — NumPy: boolean masks y fancy indexing](018-numpy-boolean-masks-y-fancy-indexing/README.md)
- [019 — NumPy: ordenamiento y búsqueda](019-numpy-ordenamiento-y-busqueda/README.md)
- [020 — NumPy: álgebra lineal con numpy.linalg](020-numpy-algebra-lineal-con-numpy-linalg/README.md)
- [021 — NumPy: aleatoriedad y semillas](021-numpy-aleatoriedad-y-semillas/README.md)
- [022 — Pandas: Series y DataFrame](022-pandas-series-y-dataframe/README.md)
- [023 — Pandas: indexación (loc, iloc, at, iat)](023-pandas-indexacion-loc-iloc-at-iat/README.md)
- [024 — Pandas: operaciones y alineación](024-pandas-operaciones-y-alineacion/README.md)
- [025 — Pandas: datos faltantes](025-pandas-datos-faltantes/README.md)
- [026 — Pandas: MultiIndex](026-pandas-multiindex/README.md)
- [027 — Pandas: concat, merge, join](027-pandas-concat-merge-join/README.md)
- [028 — Pandas: groupby (split-apply-combine)](028-pandas-groupby-split-apply-combine/README.md)
- [029 — Pandas: pivot tables y crosstab](029-pandas-pivot-tables-y-crosstab/README.md)
- [030 — Pandas: operaciones vectorizadas sobre strings](030-pandas-operaciones-vectorizadas-sobre-strings/README.md)
- [031 — Pandas: series de tiempo, resampling, rolling](031-pandas-series-de-tiempo-resampling-rolling/README.md)
- [032 — Pandas: eval y query](032-pandas-eval-y-query/README.md)
- [033 — Polars: DataFrames modernos](033-polars-dataframes-modernos/README.md)
- [034 — Parquet, Arrow, PyArrow, DuckDB](034-parquet-arrow-pyarrow-duckdb/README.md)
- [035 — Matplotlib: anatomía figura/axes](035-matplotlib-anatomia-figura-axes/README.md)
- [036 — Matplotlib: line, scatter, bar, histogram, boxplot](036-matplotlib-line-scatter-bar-histogram-boxplot/README.md)
- [037 — Matplotlib: subplots y gridspec](037-matplotlib-subplots-y-gridspec/README.md)
- [038 — Matplotlib: legends, colorbars, ticks, anotaciones](038-matplotlib-legends-colorbars-ticks-anotaciones/README.md)
- [039 — Matplotlib: stylesheets](039-matplotlib-stylesheets/README.md)
- [040 — Matplotlib: 3D plotting](040-matplotlib-3d-plotting/README.md)
- [041 — Seaborn: distribuciones, relaciones, categóricas, facetas](041-seaborn-distribuciones-relaciones-categoricas-facetas/README.md)
- [042 — Visualización geográfica (Plotly / folium)](042-visualizacion-geografica-plotly-folium/README.md)
- [043 — SQL fundamental: SELECT, WHERE, JOIN, GROUP BY, HAVING](043-sql-fundamental-select-where-join-group-by-having/README.md)
- [044 — SQL avanzado: CTEs, window functions, subqueries correlacionadas](044-sql-avanzado-ctes-window-functions-subqueries-correlacionadas/README.md)
- [045 — SQL desde Python: sqlite3, SQLAlchemy, DuckDB](045-sql-desde-python-sqlite3-sqlalchemy-duckdb/README.md)
- [046 — NoSQL: MongoDB con pymongo](046-nosql-mongodb-con-pymongo/README.md)
- [047 — APIs REST con requests](047-apis-rest-con-requests/README.md)
- [048 — Web scraping con BeautifulSoup](048-web-scraping-con-beautifulsoup/README.md)
- [049 — async / httpx / aiohttp para data scientists](049-async-httpx-aiohttp-para-data-scientists/README.md)

## 📥 Material descargable — parte completa

Materiales consolidados con TODAS las clases de esta parte (útiles para revisar offline o imprimir el bloque entero):

- 📄 [Guía PDF — parte completa](../../docs/pdfs/parts/parte-0-prerrequisitos-completa.pdf) — todas las clases concatenadas con headings demoteados.
- 🎞️ [Presentación PPTX — parte completa](../../docs/presentaciones/parts/parte-0-prerrequisitos-completa.pptx) — portada + TOC + slides de cada clase.

---

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏭️ Parte siguiente](../parte-1-machine-learning-clasico/README.md)
