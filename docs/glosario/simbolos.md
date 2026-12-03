# Glosario — Símbolos

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-elemmatch"></a>

## `$elemMatch`

Operador para filtrar por condiciones sobre **elementos de un array** dentro del documento. Útil con arrays de sub-docs (reviews dentro de producto).

Resuelve una trampa de las consultas sobre listas de subdocumentos. Si pedís dos condiciones sobre campos del arreglo por separado, cada una puede cumplirla un elemento distinto. `$elemMatch` exige que un mismo elemento satisfaga todas. Usalo cuando la combinación importa, como una reseña de cierta persona con una puntuación baja. Para una sola condición de igualdad o comparación simple no suele hacer falta: la notación con punto es suficiente.

**Ejemplo:** `{"reviews": {"$elemMatch": {"user": "ana", "rating": {"$lt": 3}}}}`

**Cuidado:** Devuelve el documento completo, no solo el elemento que coincidió; para recortar el arreglo usá una proyección o el pipeline.

**Clases:** [Clase 046 — NoSQL: MongoDB con pymongo](../../classes/parte-0-prerrequisitos/046-nosql-mongodb-con-pymongo/README.md)

**Términos asociados:** [Operador (`$gt`, `$in`, `$elemMatch`)](o.md#t-operadorgtinelemmatch) · [Documento](d.md#t-documento) · [Filtro](f.md#t-filtro)

**Contenidos asociados:** SQL vs NoSQL — cuándo cada uno; Modelo documento: collections + docs JSON; pymongo: connect, insert_one, find, update_one; Operadores de query: $gt/$lt/$in/$regex; Aggregation pipeline; Cuándo NO usar Mongo

**Fuentes de la clase 046:**

- [pymongo docs](https://pymongo.readthedocs.io/)
- [MongoDB query operators](https://www.mongodb.com/docs/manual/reference/operator/query/)
- [mongomock](https://github.com/mongomock/mongomock)
- Bradshaw, *MongoDB: The Definitive Guide* 3e, cap. 1.

<a id="t-timeitvstime"></a>

## `%timeit` vs `%%time`

`%timeit` corre la expresión **muchas veces** y reporta media ± desviación estándar → microbenchmark más confiable que una sola corrida. `%%time` mide **una sola corrida** del bloque → bueno para operaciones largas donde repetir cuesta. Característica clave: usa `%timeit` para algo en milisegundos, `%%time` para algo en segundos.

Ambos responden cuánto tarda algo, con distinta precisión. `%timeit` repite la sentencia muchas veces y resume los resultados, de modo que una interrupción puntual del sistema pesa menos. `%%time` ejecuta la celda una sola vez e informa tiempo de CPU y tiempo real transcurrido. Usá el primero para comparar alternativas rápidas y el segundo para cargas, entrenamientos o consultas largas. Compará siempre con los mismos datos y en la misma máquina.

**Ejemplo:** Comparás con `%timeit` un bucle contra la versión vectorizada de la misma suma.

**Cuidado:** Usar `%timeit` sobre código que modifica datos: cada repetición parte de un estado ya cambiado.

**Clases:** [Clase 002 — Jupyter y JupyterLab — kernels, magics, debugging, profiling](../../classes/parte-0-prerrequisitos/002-jupyter-y-jupyterlab-kernels-magics-debugging-profiling/README.md)

**Términos asociados:** [Magic](m.md#t-magic) · [Profiling](p.md#t-profiling) · [Vectorización](v.md#t-vectorizacion)

**Contenidos asociados:** Kernel ↔ frontend ↔ servidor; Modo comando vs modo edición + atajos; Magics line (`%`) vs cell (`%%`); `%timeit` y `%%time`; `%debug` + pdb; `%prun` y `%lprun`; Registro de kernels por venv

**Fuentes de la clase 002:**

- VanderPlas, **cap. 1** — *IPython: Beyond Normal Python*.
- [IPython magics reference](https://ipython.readthedocs.io/en/9.12.0/interactive/magics.html)
- [JupyterLab user guide](https://jupyterlab.readthedocs.io/)

<a id="t-argskwargs"></a>

## `*args` / `**kwargs`

**`*args`** captura argumentos posicionales sobrantes en una **tupla**. **`**kwargs`** captura argumentos nombrados sobrantes en un **dict**. Convención: solo el `*` y `**` importan; los nombres `args`/`kwargs` son convención.

Permiten escribir funciones que aceptan una cantidad variable de argumentos. Lo que sobra por posición llega agrupado en una tupla y lo que sobra por nombre en un diccionario. Son especialmente útiles en envoltorios y decoradores, que reciben cualquier cosa y la reenvían a otra función. Si conocés los parámetros, declaralos explícitamente: la firma documenta mejor y Python detecta nombres mal escritos.

**Ejemplo:** `def registrar(*args, **kwargs): return f(*args, **kwargs)` reenvía todo a `f`.

**Cuidado:** Un argumento mal escrito puede caer en `**kwargs` y ser ignorado en silencio.

**Clases:** [Clase 008 — Funciones: args, kwargs, lambdas, closures](../../classes/parte-0-prerrequisitos/008-funciones-args-kwargs-lambdas-closures/README.md)

**Términos asociados:** [Unpacking](u.md#t-unpacking) · [Parámetro](p.md#t-parametro) · [Argumento](a.md#t-argumento) · [Decorador](d.md#t-decorador)

**Contenidos asociados:** Argumentos: posicional, keyword, default; `*args` y `**kwargs`; Keyword-only con `*` separador; Funciones como objetos; Lambdas: dónde sí y dónde no; Closures: capturando scope

**Fuentes de la clase 008:**

- Ramalho, *Fluent Python* 2e — caps. 7 y 9.
- [Python docs — More on Defining Functions](https://docs.python.org/3.12/tutorial/controlflow.html#more-on-defining-functions)
- [PEP 3102 — Keyword-Only Arguments](https://peps.python.org/pep-3102/)

<a id="t-atfilacoliatfilacol"></a>

## `.at[fila, col]` / `.iat[fila, col]`

Versiones para acceder/asignar **un único valor**. Más rápidos que `.loc`/`.iloc` para una sola celda (cuánto, depende de la versión y los datos). Mismo patrón label vs posición.

Son accesos especializados para una sola celda: at usa etiquetas e iat usa posiciones enteras. Al no tener que contemplar listas, rangos ni máscaras, hacen menos trabajo que loc e iloc. Conviene usarlos cuando leés o escribís valores puntuales. Si te encontrás llamándolos dentro de un bucle sobre toda la tabla, el problema real es el bucle, y casi siempre existe una operación vectorizada que resuelve todo de una vez.

**Ejemplo:** Corregir el precio de un único producto identificado por su código es un caso natural para at.

**Cuidado:** No sirven para seleccionar varias filas o columnas a la vez.

**Clases:** [Clase 023 — Pandas: indexación (loc, iloc, at, iat)](../../classes/parte-0-prerrequisitos/023-pandas-indexacion-loc-iloc-at-iat/README.md)

**Términos asociados:** [`.loc[fila, col]`](simbolos.md#t-locfilacol) · [`.iloc[fila, col]`](simbolos.md#t-ilocfilacol) · [Operación vectorizada](o.md#t-operacionvectorizada)

**Contenidos asociados:** `[]` directo: shortcut con quirks; `.loc`: por label, slicing inclusivo; `.iloc`: por posición, slicing exclusivo (como Python); `.at` / `.iat`: single value; Mask + loc para filtros con asignación; Asignación encadenada: qué es y cómo evitarla

**Fuentes de la clase 023:**

- VanderPlas, **cap. 3** § 3.3.
- [pandas Indexing user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/indexing.html)
- [SettingWithCopyWarning explained](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/indexing.html#returning-a-view-versus-a-copy)

<a id="t-ilocfilacol"></a>

## `.iloc[fila, col]`

Acceso por **posición entera**. Slicing es **exclusivo** del extremo (estilo Python). `df.iloc[0:5]` da 5 filas (índices 0..4).

Selecciona por ubicación entera, contando desde cero, sin importar cómo se llamen las filas o columnas. Sirve para tomar las primeras filas, la última, o partir una tabla ya ordenada en tramos. Sigue las reglas de slicing de Python: el extremo final no se incluye y los negativos cuentan desde atrás. Cuando la selección depende del significado del dato, preferí loc, porque las posiciones cambian al ordenar o filtrar.

**Ejemplo:** Luego de ordenar por fecha, iloc con menos uno devuelve el registro más reciente.

**Cuidado:** El mismo rango da un elemento menos con iloc que con loc cuando las etiquetas coinciden con las posiciones.

**Clases:** [Clase 023 — Pandas: indexación (loc, iloc, at, iat)](../../classes/parte-0-prerrequisitos/023-pandas-indexacion-loc-iloc-at-iat/README.md)

**Términos asociados:** [`.loc[fila, col]`](simbolos.md#t-locfilacol) · [Posición](p.md#t-posicion) · [Slicing](s.md#t-slicing) · [`.at[fila, col]` / `.iat[fila, col]`](simbolos.md#t-atfilacoliatfilacol)

**Contenidos asociados:** `[]` directo: shortcut con quirks; `.loc`: por label, slicing inclusivo; `.iloc`: por posición, slicing exclusivo (como Python); `.at` / `.iat`: single value; Mask + loc para filtros con asignación; Asignación encadenada: qué es y cómo evitarla

**Fuentes de la clase 023:**

- VanderPlas, **cap. 3** § 3.3.
- [pandas Indexing user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/indexing.html)
- [SettingWithCopyWarning explained](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/indexing.html#returning-a-view-versus-a-copy)

<a id="t-locfilacol"></a>

## `.loc[fila, col]`

Acceso por **etiqueta**. Slicing es **inclusivo** en ambos extremos (`df.loc['a':'c']` incluye 'c'). Acepta booleano: `df.loc[df['x'] > 0, 'col']`.

Selecciona y modifica datos usando nombres de filas y columnas. Admite una etiqueta, una lista, un intervalo o una máscara booleana, y permite elegir filas y columnas en una sola operación, que es la forma segura de asignar valores condicionados. A diferencia del slicing normal de Python, el intervalo incluye el final, porque con nombres no siempre se sabe cuál viene después. Usalo como opción por defecto cuando conocés las etiquetas.

**Ejemplo:** Con loc podés marcar como revisadas todas las filas cuyo importe supera un umbral, indicando la columna en la misma instrucción.

**Cuidado:** Con un index entero, loc interpreta los números como etiquetas, no como posiciones.

**Clases:** [Clase 023 — Pandas: indexación (loc, iloc, at, iat)](../../classes/parte-0-prerrequisitos/023-pandas-indexacion-loc-iloc-at-iat/README.md)

**Términos asociados:** [`.iloc[fila, col]`](simbolos.md#t-ilocfilacol) · [Etiqueta](e.md#t-etiqueta) · [Máscara booleana](m.md#t-mascarabooleana) · [Indexer chaining (`df[cond][col] = x`)](i.md#t-indexerchainingdfcondcolx)

**Contenidos asociados:** `[]` directo: shortcut con quirks; `.loc`: por label, slicing inclusivo; `.iloc`: por posición, slicing exclusivo (como Python); `.at` / `.iat`: single value; Mask + loc para filtros con asignación; Asignación encadenada: qué es y cómo evitarla

**Fuentes de la clase 023:**

- VanderPlas, **cap. 3** § 3.3.
- [pandas Indexing user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/indexing.html)
- [SettingWithCopyWarning explained](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/indexing.html#returning-a-view-versus-a-copy)

<a id="t-mplstyle"></a>

## `.mplstyle`

Archivo de texto con tu propio estilo.

Es la extensión de los archivos de texto que definen un estilo de matplotlib. Cada línea asigna un valor a un parámetro, separados por dos puntos. Mantener el estilo en un archivo separa la apariencia del código de análisis y permite reutilizarlo en varios proyectos. Se activa con plt.style.use. Es una forma simple de fijar la identidad visual de tus figuras sin repetir configuración.

**Ejemplo:** Una línea que activa la grilla en todos los ejes.

**Cuidado:** No es código Python: no se usan comillas ni signos igual como en un script.

**Clases:** [Clase 039 — Matplotlib: stylesheets](../../classes/parte-0-prerrequisitos/039-matplotlib-stylesheets/README.md)

**Términos asociados:** [`.mplstyle` propio](simbolos.md#t-mplstylepropio) · [Stylesheet](s.md#t-stylesheet) · [`rcParams`](r.md#t-rcparams)

**Contenidos asociados:** `plt.style.available`; `plt.style.use(...)` global; `with plt.style.context(...)`; Archivo `.mplstyle` propio; Stylesheets comunes; rcParams override puntual

**Fuentes de la clase 039:**

- VanderPlas, **cap. 4** § 4.11.
- [matplotlib stylesheets gallery](https://matplotlib.org/3.10.8/gallery/style_sheets/style_sheets_reference.html)

<a id="t-mplstylepropio"></a>

## `.mplstyle` propio

Archivo de texto con `clave: valor` (igual sintaxis que rcParams). Ubícalo donde sea y carga con `plt.style.use('/ruta/al.mplstyle')`.

Es un archivo que escribís con tus preferencias de gráficos, una por línea, usando los nombres de rcParams. Permite versionar el estilo junto al proyecto y compartirlo, de modo que las figuras de un equipo se vean iguales. Se carga pasando la ruta a plt.style.use. Incluí solo lo que querés cambiar. Las líneas que empiezan con numeral funcionan como comentarios.

**Ejemplo:** Un archivo que fija tamaño de figura, fuente y ciclo de colores del equipo.

**Cuidado:** Una ruta relativa depende del directorio de trabajo; construila a partir de la ubicación del proyecto.

**Clases:** [Clase 039 — Matplotlib: stylesheets](../../classes/parte-0-prerrequisitos/039-matplotlib-stylesheets/README.md)

**Términos asociados:** [`.mplstyle`](simbolos.md#t-mplstyle) · [`rcParams`](r.md#t-rcparams) · [Stylesheet](s.md#t-stylesheet) · [Ruta relativa](r.md#t-rutarelativa)

**Contenidos asociados:** `plt.style.available`; `plt.style.use(...)` global; `with plt.style.context(...)`; Archivo `.mplstyle` propio; Stylesheets comunes; rcParams override puntual

**Fuentes de la clase 039:**

- VanderPlas, **cap. 4** § 4.11.
- [matplotlib stylesheets gallery](https://matplotlib.org/3.10.8/gallery/style_sheets/style_sheets_reference.html)

<a id="t-strextractpattern"></a>

## `.str.extract(pattern)`

Aplica regex con grupos `()` y devuelve DataFrame con una columna por grupo. Soporta grupos nombrados (`(?P<dominio>...)`).

Obtiene partes específicas de un texto usando una expresión regular con grupos de captura. Cada grupo se convierte en una columna, y si los grupos tienen nombre, esos nombres encabezan el resultado. Sirve para separar códigos, dominios de correo o números embebidos en descripciones. Toma la primera coincidencia de cada texto; para todas existe extractall. Probá el patrón con casos límite antes de aplicarlo a toda la columna.

**Ejemplo:** Extraer el dominio de una columna de correos con un grupo posterior a la arroba.

**Cuidado:** Las filas que no coinciden quedan como faltantes sin error, y lo extraído sigue siendo texto.

**Clases:** [Clase 030 — Pandas: operaciones vectorizadas sobre strings](../../classes/parte-0-prerrequisitos/030-pandas-operaciones-vectorizadas-sobre-strings/README.md)

**Términos asociados:** [Regex](r.md#t-regex) · [Accessor `.str`](a.md#t-accessorstr) · [`.str.split(sep, expand=True)`](simbolos.md#t-strsplitsepexpandtrue)

**Contenidos asociados:** Accessor `.str`; Casos típicos: lower, strip, replace, contains; Regex con `.str.extract` y grupos nombrados; `.str.split(expand=True)` → DataFrame; `dtype='string'` (nullable) vs object; `Categorical` para baja cardinalidad

**Fuentes de la clase 030:**

- VanderPlas, **cap. 3** § 3.11.
- [pandas Text data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/text.html)
- [pandas Categorical](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/categorical.html)
- [Python `re` HOWTO](https://docs.python.org/3.12/howto/regex.html)

<a id="t-strsplitsepexpandtrue"></a>

## `.str.split(sep, expand=True)`

Divide cada string y opcionalmente expande a DataFrame de columnas. Útil para denormalizar 'Apellido, Nombre' → 2 cols.

Parte cada texto por un separador y, con expand activado, reparte las piezas en columnas. Es útil cuando un campo mezcla varios datos con una estructura constante. Podés limitar la cantidad de cortes con n para conservar el resto junto. Después conviene quitar espacios sobrantes y asignar nombres claros a las columnas. Revisá el resultado con ejemplos irregulares antes de confiar en él.

**Ejemplo:** Separar un campo con apellido y nombre usando la coma.

**Cuidado:** Si algunas filas tienen más o menos separadores, cambia la cantidad de columnas y aparecen faltantes.

**Clases:** [Clase 030 — Pandas: operaciones vectorizadas sobre strings](../../classes/parte-0-prerrequisitos/030-pandas-operaciones-vectorizadas-sobre-strings/README.md)

**Términos asociados:** [Accessor `.str`](a.md#t-accessorstr) · [`.str.extract(pattern)`](simbolos.md#t-strextractpattern) · [String](s.md#t-string)

**Contenidos asociados:** Accessor `.str`; Casos típicos: lower, strip, replace, contains; Regex con `.str.extract` y grupos nombrados; `.str.split(expand=True)` → DataFrame; `dtype='string'` (nullable) vs object; `Categorical` para baja cardinalidad

**Fuentes de la clase 030:**

- VanderPlas, **cap. 3** § 3.11.
- [pandas Text data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/text.html)
- [pandas Categorical](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/categorical.html)
- [Python `re` HOWTO](https://docs.python.org/3.12/howto/regex.html)

<a id="t-422"></a>

## 422

Respuesta que indica que los datos no cumplen el esquema.

Es el código HTTP que FastAPI devuelve cuando el pedido se entiende pero su contenido no cumple el esquema declarado: falta un campo, el tipo no se puede convertir o un valor está fuera de rango. La respuesta incluye en detail dónde está el problema y qué regla se violó, así quien consume la API puede corregirlo. La función del endpoint no llega a ejecutarse, de modo que el modelo nunca recibe esa entrada.

**Ejemplo:** Enviar tres medidas cuando el esquema pide cuatro.

**Cuidado:** Ante un 422 inesperado, leé detail antes de tocar el servidor.

**Clases:** [Clase 199 — APIs con FastAPI sirviendo modelos](../../classes/parte-4-mlops/199-apis-con-fastapi-sirviendo-modelos/README.md)

**Términos asociados:** [Esquema](e.md#t-esquema) · [503](simbolos.md#t-503) · [Status code](s.md#t-statuscode) · [Contrato de la API](c.md#t-contratodelaapi)

**Contenidos asociados:** ASGI vs WSGI: por qué FastAPI no es Flask; Pydantic v2: validación + serialización; Lifespan: cargar modelo 1 vez; Sync vs async para predict; Batching: `/predict-batch`; Observabilidad: `/health`, `/metrics`, logs estructurados

**Fuentes de la clase 199:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 11**.
- [FastAPI docs](https://fastapi.tiangolo.com/) — *Tutorial* y *Advanced User Guide*.
- [Pydantic v2 migration guide](https://docs.pydantic.dev/2.12/migration/) — qué cambió desde v1.
- [Locust](https://locust.io/) — loadtest distribuido en Python.
- [NVIDIA Triton](https://github.com/triton-inference-server/server) — alternativa para producción seria.

<a id="t-503"></a>

## 503

El servicio todavía no está en condiciones de atender.

Es el código HTTP de servicio no disponible: el servidor está activo pero por ahora no puede atender. En una API de modelos es apropiado responderlo cuando el modelo todavía no terminó de cargarse o falta un recurso necesario. Un chequeo de salud que lo devuelva en esa situación permite que balanceadores o probes dejen de enviar tráfico a esa instancia. Comunica una condición temporal, distinta de un pedido mal formado.

**Cuidado:** Un health que responde 200 sin verificar que el modelo esté cargado engaña a quien enruta el tráfico.

**Clases:** [Clase 199 — APIs con FastAPI sirviendo modelos](../../classes/parte-4-mlops/199-apis-con-fastapi-sirviendo-modelos/README.md)

**Términos asociados:** [422](simbolos.md#t-422) · [Probe](p.md#t-probe) · [`lifespan`](l.md#t-lifespan) · [Status code](s.md#t-statuscode)

**Contenidos asociados:** ASGI vs WSGI: por qué FastAPI no es Flask; Pydantic v2: validación + serialización; Lifespan: cargar modelo 1 vez; Sync vs async para predict; Batching: `/predict-batch`; Observabilidad: `/health`, `/metrics`, logs estructurados

**Fuentes de la clase 199:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 11**.
- [FastAPI docs](https://fastapi.tiangolo.com/) — *Tutorial* y *Advanced User Guide*.
- [Pydantic v2 migration guide](https://docs.pydantic.dev/2.12/migration/) — qué cambió desde v1.
- [Locust](https://locust.io/) — loadtest distribuido en Python.
- [NVIDIA Triton](https://github.com/triton-inference-server/server) — alternativa para producción seria.

<a id="t-dataclass"></a>

## `@dataclass`

Decorador que genera `__init__`, `__repr__`, `__eq__` automáticamente desde las anotaciones de tipo de la clase. Reduce boilerplate. Con `frozen=True` la hace inmutable y hashable.

Quita el código repetitivo de las clases que principalmente guardan datos. A partir de los atributos anotados genera el constructor, una representación legible y la comparación por valores. Usala para registros, configuraciones o resultados con campos fijos. Podés agregar métodos como en cualquier clase. Las anotaciones no validan tipos al ejecutar. Para listas o diccionarios por defecto, usá `field(default_factory=...)`. Así la clase queda corta y fácil de leer.

**Ejemplo:** `@dataclass` sobre una clase `Alumno` con `nombre: str` y `nota: float` ya permite crear y comparar alumnos.

**Cuidado:** Creer que `frozen=True` también congela una lista guardada dentro.

**Clases:** [Clase 010 — OOP básico, dataclasses, herencia](../../classes/parte-0-prerrequisitos/010-oop-basico-dataclasses-herencia/README.md)

**Términos asociados:** [Clase](c.md#t-clase) · [Type hint](t.md#t-typehint) · [NamedTuple vs dataclass vs TypedDict](n.md#t-namedtuplevsdataclassvstypeddict) · [Método dunder ("magic method")](m.md#t-metododundermagicmethod)

**Contenidos asociados:** Clase mínima: `__init__` + atributos + métodos; `@dataclass(frozen=True)`; Herencia + `super()`; Composición > herencia; Métodos dunder; `dataclass` vs `NamedTuple` vs `TypedDict`

**Fuentes de la clase 010:**

- Ramalho, *Fluent Python* 2e — caps. 5, 11, 14.
- [`dataclasses` docs](https://docs.python.org/3.12/library/dataclasses.html)
- [Python Tutorial — Classes](https://docs.python.org/3.12/tutorial/classes.html)

<a id="t-k"></a>

## `@k`

Se miran solo las primeras `k` posiciones.

Indica el corte de una métrica de ranking: solo se consideran las primeras k posiciones de la lista, que representan lo que la persona probablemente ve. Precision en k mide la fracción de aciertos entre ellas y recall en k cuántos de los relevantes quedaron incluidos. Elegí k según la interfaz real y mantenelo igual al comparar modelos, para que los números sean comparables.

**Ejemplo:** Con 10 relevantes y k igual a 5, el recall máximo es 0,5.

**Clases:** [Clase 220 — Métricas: MAP@k, NDCG, recall@k](../../classes/parte-6-sistemas-de-recomendacion/220-metricas-map-k-ndcg-recall-k/README.md)

**Términos asociados:** [Top-N](t.md#t-topn) · [Recall@k](r.md#t-recallk) · [NDCG](n.md#t-ndcg) · [AP / MAP](a.md#t-apmap) · [Hit rate@10](h.md#t-hitrate10)

**Contenidos asociados:** Por qué NO usar RMSE de rating; Precision@k vs recall@k; MAP@k: precision promediada por posición; NDCG@k con descuento `log2(i+1)`; Leave-one-out vs temporal split; Coverage + diversity (beyond accuracy)

**Fuentes de la clase 220:**

- Aggarwal *Recommender Systems: The Textbook* (Springer, 2016), **cap. 7** — *Evaluating Recommender Systems*.
- Järvelin, K. & Kekäläinen, J. *Cumulated Gain-Based Evaluation of IR Techniques* (ACM TOIS 2002) — paper original de NDCG.
- [`recmetrics`](https://github.com/statisticianinstilettos/recmetrics) — libreria con todas implementadas.
- *Beyond accuracy: evaluating recommender systems by coverage and serendipity* (Ge et al., RecSys 2010).

<a id="t-α"></a>

## α

Probabilidad de declarar un efecto cuando no existe.

Es el nivel de significancia: la probabilidad que aceptás de declarar un efecto cuando no existe. Se fija antes del experimento y funciona como umbral para el p-value. Un valor menor da menos falsos positivos, pero exige más datos para conservar el mismo poder. Elegilo según cuánto cuesta equivocarte, por ejemplo al lanzar algo que en realidad no mejora nada.

**Cuidado:** Mirar resultados repetidamente o probar muchas métricas infla el riesgo real por encima del nominal.

**Clases:** [Clase 185 — A/B testing: tamaño de muestra, poder estadístico](../../classes/parte-3-estadistica-inferencial/185-a-b-testing-tamano-de-muestra-poder-estadistico/README.md)

**Términos asociados:** [Falso positivo](f.md#t-falsopositivo) · [Poder (`1 − β`)](p.md#t-poder1) · [p-value](p.md#t-pvalue) · [Frontera](f.md#t-frontera)

**Fuentes de la clase 185:**

- Bruce & Bruce, **cap. 3** — *A/B Testing*.
- Kohavi, R., Tang, D. & Xu, Y. (2020), *Trustworthy Online Controlled Experiments*, Cambridge University Press — la biblia industrial.
- Deng, A. et al. (2013), *Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data*, WSDM (CUPED original).
- Howard, Ramdas, McAuliffe & Sekhon (2021), *Time-Uniform, Nonparametric, Nonasymptotic Confidence Sequences*, Annals of Statistics.
- [`statsmodels.stats.power`](https://www.statsmodels.org/v0.14.6/stats.html#power-and-sample-size-calculations).
- [confseq](https://github.com/gostevehoward/confseq) — always-valid CIs.

<a id="t-`α`"></a>

## `α`

Peso que se le da a CF en la mezcla.

En un híbrido ponderado es el número entre cero y uno que reparte el peso: alfa para el puntaje colaborativo y uno menos alfa para el de contenido. En los extremos queda un solo método. Se elige en validación, después de normalizar los puntajes, y puede variar según cuánto historial haya. El mismo símbolo tiene otros significados en estadística, regularización y confianza de ALS.

**Ejemplo:** Con CF 0,2, CB 0,8 y alfa 0,75 el puntaje es 0,35.

**Cuidado:** El alfa con mejor total puede no recomendar ningún ítem frío.

**Clases:** [Clase 219 — Recomendadores híbridos](../../classes/parte-6-sistemas-de-recomendacion/219-recomendadores-hibridos/README.md)

**Términos asociados:** [Híbrido](h.md#t-hibrido) · [CF](c.md#t-cf) · [CB](c.md#t-cb) · [Confianza (`c`)](c.md#t-confianzac) · [`alpha`](a.md#t-alpha)

**Contenidos asociados:** 7 patrones de Burke (2002); Weighted hybrid: `α × CF + (1-α) × CB`; Switching: cold-start triage; LightFM: hybrid aprendido; Tuning `α` por segmento; Two-tower modelo (concept)

**Fuentes de la clase 219:**

- Burke, R. *Hybrid Recommender Systems: Survey and Experiments* (UMUAI 2002) — los 7 patrones canónicos.
- Kula, M. *Metadata Embeddings for User and Item Cold-start Recommendations* (DLRS 2015) — LightFM paper.
- [LightFM docs](https://making.lyst.com/lightfm/docs/home.html).
- [TensorFlow Recommenders](https://www.tensorflow.org/recommenders) — two-tower moderno.
- Aggarwal **cap. 6** — *Ensemble-Based and Hybrid Recommender Systems*.

<a id="t-`β`"></a>

## `β`

Cuánto pesa quedarse cerca de la referencia.

En DPO, β controla cuánto se premia permanecer cerca del modelo de referencia frente a seguir las preferencias. Un valor alto mantiene la política más parecida a la original; uno bajo permite cambios mayores, con riesgo de degradar la calidad. Se ajusta con validación y revisando respuestas, junto con la cantidad de épocas. La misma letra aparece en otros métodos con significados distintos.

**Cuidado:** No lo confundas con el β de las capas de normalización, que es un desplazamiento aprendido.

**Clases:** [Clase 150 — DPO y RLHF: alineamiento de LLMs](../../classes/parte-2-deep-learning/150-dpo-rlhf-alineamiento-de-llms/README.md)

**Términos asociados:** [DPO](d.md#t-dpo) · [KL](k.md#t-kl) · [Modelo de referencia](m.md#t-modelodereferencia) · [`γ` y `β`](simbolos.md#t-y)

**Fuentes de la clase 150:**

- Ouyang et al. (2022), *Training language models to follow instructions with human feedback (InstructGPT)*, NeurIPS.
- Rafailov et al. (2023), *Direct Preference Optimization*, NeurIPS.
- Ethayarajh et al. (2024), *KTO*, NeurIPS.
- Hong et al. (2024), *ORPO*.
- [TRL docs](https://huggingface.co/docs/trl).

<a id="t-t"></a>

## `β_t`

Varianza del ruido agregado en el paso `t`.

Es la varianza del ruido que se agrega en el paso t del proceso forward de difusión. La sucesión de valores se llama calendario o schedule y controla a qué velocidad se destruye la imagen. De ella se derivan los coeficientes que indican cuánta señal y cuánto ruido hay en cada paso. La elegís al diseñar o cargar un modelo; los calendarios lineal y coseno son opciones habituales.

**Cuidado:** El muestreo debe ser coherente con el calendario usado al entrenar.

**Clases:** [Clase 159 — Modelos de difusión (+ Stable Diffusion XL, ControlNet, LCM)](../../classes/parte-2-deep-learning/159-modelos-de-difusion-ddpm-score-based/README.md)

**Términos asociados:** [Proceso forward](p.md#t-procesoforward) · [Proceso reverse](p.md#t-procesoreverse)

**Fuentes de la clase 159:**

- Géron, **cap. 17** — *Diffusion Models*.
- Ho, Jain & Abbeel (2020), *Denoising Diffusion Probabilistic Models*, NeurIPS.
- Rombach et al. (2022), *Stable Diffusion*, CVPR.
- Zhang, Rao & Agrawala (2023), *ControlNet*, ICCV.
- Luo et al. (2023), *Latent Consistency Models*.
- [diffusers docs](https://huggingface.co/docs/diffusers).

<a id="t-`γ`"></a>

## `γ`

Cuánto pesa una recompensa futura frente a una inmediata.

Es el factor de descuento, entre cero y uno: determina cuánto pesa una recompensa futura frente a una inmediata. Cerca de cero el agente es miope; cerca de uno planifica a largo plazo. También ayuda a que las sumas largas queden acotadas. Elegilo según el horizonte de tu tarea. Forma parte de la definición del problema: cambiarlo puede cambiar cuál es la policy óptima.

**Cuidado:** Con valor uno en tareas sin final garantizado, los métodos iterativos pueden no converger.

**Clases:** [Clase 163 — Markov Decision Processes](../../classes/parte-2-deep-learning/163-markov-decision-processes/README.md)

**Términos asociados:** [Retorno](r.md#t-retorno) · [Retorno (`G_t`)](r.md#t-retornogt) · [MDP](m.md#t-mdp) · [`V(s)`](v.md#t-vs)

**Fuentes de la clase 163:**

- Géron, **cap. 18** — *Markov Decision Processes*.
- Sutton & Barto, cap. 3-4.
- Bellman (1957), *Dynamic Programming*.

<a id="t-y"></a>

## `γ` y `β`

Escala y desplazamiento que la red aprende después de normalizar.

Después de normalizar, todas las activaciones quedarían forzadas a media cero y desvío uno, lo que podría limitar lo que la capa puede representar. Para devolverle libertad, la normalización multiplica por γ y suma β, dos parámetros que se aprenden con el resto de los pesos. Con ellos la red puede elegir la escala y el centro que le convengan, incluso deshacer la normalización. Aparecen en BatchNorm y LayerNorm; normalmente no necesitás configurarlos a mano.

**Cuidado:** Este β no tiene relación con el β de DPO ni con los coeficientes de momento de un optimizador.

**Clases:** [Clase 110 — Batch Normalization, Layer Normalization](../../classes/parte-2-deep-learning/110-batch-normalization-layer-normalization/README.md)

**Términos asociados:** [Normalizar](n.md#t-normalizar) · [LayerNorm](l.md#t-layernorm) · [Estadísticas de BatchNorm](e.md#t-estadisticasdebatchnorm)

**Fuentes de la clase 110:**

- Géron, **cap. 11** — *Batch Normalization*.
- Ioffe & Szegedy (2015), *Batch Normalization*, ICML.
- Ba, Kiros & Hinton (2016), *Layer Normalization*.
- Wu & He (2018), *Group Normalization*, ECCV.
- Santurkar et al. (2018), *How Does Batch Normalization Help Optimization?*, NeurIPS — explicación moderna.

<a id="t-decliff"></a>

## δ de Cliff

Cuánto más seguido un grupo le gana al otro, par a par.

La delta de Cliff compara todos los pares formados por un dato de cada grupo y resta la proporción en que gana uno a la proporción en que gana el otro. Va de -1 a 1; cero indica que ninguno tiende a superar al otro. Solo usa el orden, así que sirve con datos ordinales, asimétricos o con atípicos, junto al test de Mann-Whitney.

**Cuidado:** No dice en cuántas unidades difieren, y un cero no implica distribuciones iguales.

**Clases:** [Clase 177 — Effect size dedicado: Cohen's d, Hedges' g, Cliff's δ con pingouin](../../classes/parte-3-estadistica-inferencial/177-effect-size-cohen-d-hedges-g-cliff-delta-pingouin/README.md)

**Términos asociados:** [`U`](u.md#t-u) · [Rank-biserial](r.md#t-rankbiserial) · [`d` de Cohen](d.md#t-ddecohen) · [Tamaño del efecto](t.md#t-tamanodelefecto)

**Fuentes de la clase 177:**

- Cohen (1988), *Statistical Power Analysis for the Behavioral Sciences*.
- Lakens (2013), *Calculating and reporting effect sizes to facilitate cumulative science*, Frontiers in Psychology.
- Romano et al. (2006), *Cliff's δ interpretation*.
- [pingouin docs](https://pingouin-stats.org/).
- APA Publication Manual 7th ed.

<a id="t-epsilon"></a>

## `ε` (épsilon)

Cota de cuánto puede notarse una persona; menor es más protector.

Es el parámetro que fija la fuerza de la garantía de privacidad diferencial: limita cuánto puede cambiar la probabilidad de cualquier resultado por la presencia de una persona, con un factor de e elevado a épsilon. Más chico protege más y exige más ruido. Interpretalo junto con la definición de vecino y sumá lo gastado en todas las consultas. Valores muy grandes dejan una garantía débil.

**Ejemplo:** Para un conteo con épsilon 0,5, la escala de Laplace es 2.

**Cuidado:** No confundir con el eps de DBSCAN ni el de epsilon-greedy.

**Clases:** [Clase 225 — Privacidad diferencial: intro](../../classes/parte-7-etica-fairness-privacidad/225-privacidad-diferencial-intro/README.md)

**Términos asociados:** [Presupuesto](p.md#t-presupuesto) · [Sensibilidad (`Δf`)](s.md#t-sensibilidadf) · [Ruido de Laplace](r.md#t-ruidodelaplace) · [Datasets vecinos](d.md#t-datasetsvecinos)

**Contenidos asociados:** Anonimización falla (Netflix Prize, AOL search logs); Definición (ε, δ)-DP y datasets vecinos; Sensibilidad `Δf`; Mecanismos Laplace y Gaussiano; Composición y post-processing; DP-SGD (Abadi 2016)

**Fuentes de la clase 225:**

- Dwork, McSherry, Nissim, Smith. [*Calibrating Noise to Sensitivity in Private Data Analysis*](https://link.springer.com/chapter/10.1007/11681878_14) (TCC 2006) — el paper original que define DP.
- Dwork, C., Roth, A. [*The Algorithmic Foundations of Differential Privacy*](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf) (Foundations and Trends, 2014) — el libro de referencia.
- Abadi et al. [*Deep Learning with Differential Privacy*](https://arxiv.org/abs/1607.00133) (CCS 2016) — DP-SGD + moments accountant.
- [Opacus](https://opacus.ai/) — DP-SGD en PyTorch (Meta).
- [TensorFlow Privacy](https://github.com/tensorflow/privacy) — DP-SGD en TF/Keras (Google).
- [IBM diffprivlib](https://github.com/IBM/differential-privacy-library) — mecanismos básicos sklearn-compatible.

<a id="t-greedy"></a>

## ε-greedy

Con probabilidad `ε` elegir al azar; si no, la mejor acción conocida.

Es una estrategia de exploración: con probabilidad épsilon se elige una acción al azar y, en el resto de los casos, la de mayor valor conocido. Resuelve el dilema entre probar cosas nuevas y aprovechar lo aprendido. Suele empezarse con un épsilon alto e ir bajándolo a medida que las estimaciones mejoran. Es simple y funciona con acciones discretas, como en Q-learning y DQN.

**Cuidado:** Explora a ciegas, sin distinguir acciones prometedoras de claramente malas; al evaluar se reduce o apaga la exploración.

**Clases:** [Clase 164 — TD Learning, Q-Learning, Deep Q-Networks](../../classes/parte-2-deep-learning/164-td-learning-q-learning-deep-q-networks/README.md)

**Términos asociados:** [`Q(s,a)`](q.md#t-qsa) · [Error TD (`δ`)](e.md#t-errortd) · [Entropía](e.md#t-entropia)

**Fuentes de la clase 164:**

- Géron, **cap. 18** — *Q-Learning* y *Deep Q-Learning*.
- Watkins (1989), *Learning from Delayed Rewards* (PhD thesis).
- Mnih et al. (2015), *Human-level control through deep reinforcement learning*, Nature — DQN paper.
- van Hasselt et al. (2016), *Deep Reinforcement Learning with Double Q-learning*.

<a id="t-χ²"></a>

## χ²

Suma de las discrepancias `(O − E)² / E`.

Es el estadístico que suma, sobre todas las celdas, la diferencia al cuadrado entre observado y esperado dividida por el esperado. Cuanto más grande, peor coinciden los datos con la hipótesis nula. Se compara con la distribución chi-cuadrado según los grados de libertad para obtener el p-value. Usalo para independencia entre categóricas o ajuste a proporciones teóricas. Revisá antes los conteos esperados.

**Cuidado:** Crece con n y no mide la fuerza de la relación; tampoco demuestra causalidad.

**Clases:** [Clase 178 — Test chi-cuadrado de independencia y bondad de ajuste](../../classes/parte-3-estadistica-inferencial/178-test-chi-cuadrado-de-independencia-y-bondad-de-ajuste/README.md)

**Términos asociados:** [Observado (`O`)](o.md#t-observadoo) · [Esperado (`E`)](e.md#t-esperadoe) · [V de Cramér](v.md#t-vdecramer) · [Grados de libertad (gl)](g.md#t-gradosdelibertadgl)

**Contenidos asociados:** Tablas de contingencia; Estadístico χ² = Σ (O - E)² / E; Grados de libertad `(r-1)·(c-1)`; Supuesto de E ≥ 5 (Cochran); Fisher exact para 2×2 con n chico; Cramér's V; Bondad de ajuste vs independencia

**Fuentes de la clase 178:**

- ISLP, **cap. 4** — *Classification*, parte sobre datos categóricos.
- Bruce & Bruce, **cap. 3** — sección *Chi-Square Test*.
- Cochran, W.G. (1954), *Some Methods for Strengthening the Common χ² Tests*, Biometrics.
- [`scipy.stats.chi2_contingency`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.chi2_contingency.html) y [`fisher_exact`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.fisher_exact.html).
- [pingouin.chi2_independence](https://pingouin-stats.org/generated/pingouin.chi2_independence.html) — reporta Cramér's V automáticamente.
