# Glosario — J

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-jackknife"></a>

## Jackknife

Recalcular el estadístico dejando afuera un dato por vez.

Recalcula el estadístico dejando afuera un dato por vez. La variación entre esos resultados permite estimar el error estándar y el sesgo, y detectar observaciones muy influyentes. El intervalo BCa lo usa para calcular la aceleración. Es determinista, simple y no necesita sorteos. Usalo con estadísticos suaves, como promedios o funciones de ellos. Cuando el estadístico no cumple eso, preferí el bootstrap, que tolera más formas de cálculo.

**Cuidado:** Funciona mal con estadísticos no suaves, como la mediana, y con datos dependientes requiere dejar afuera bloques.

**Clases:** [Clase 184 — BCa bootstrap y APIs modernas de scipy](../../classes/parte-3-estadistica-inferencial/184-bca-bootstrap-scipy-permutation-test-moderno/README.md)

**Términos asociados:** [`a`](a.md#t-a) · [Remuestra](r.md#t-remuestra) · [Error estándar (SE)](e.md#t-errorestandarse) · [Estadístico](e.md#t-estadistico)

**Fuentes de la clase 184:**

- Efron (1987), *Better Bootstrap Confidence Intervals*, JASA.
- DiCiccio & Efron (1996), *Bootstrap Confidence Intervals*, Statistical Science.
- [`scipy.stats.bootstrap`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bootstrap.html).
- [`scipy.stats.permutation_test`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.permutation_test.html).

<a id="t-jerarquiadeexcepciones"></a>

## Jerarquía de excepciones

`BaseException` → `SystemExit` / `KeyboardInterrupt` / `Exception` → `ValueError` / `TypeError` / `LookupError` (→ `KeyError`, `IndexError`) / `OSError` / `ArithmeticError` (→ `ZeroDivisionError`). Captura siempre la más específica que sepas manejar.

Las excepciones son clases organizadas por herencia, y un `except` atrapa la clase indicada y todas sus subclases. Eso te deja elegir cuán amplio ser: una clave faltante en particular, cualquier error de búsqueda o casi todo. Capturá lo más específico que sepas resolver y, si hay varios bloques, poné primero los particulares. Dejá pasar interrupciones del usuario y salidas del programa para que se pueda detener.

**Ejemplo:** `except LookupError:` atrapa tanto `KeyError` como `IndexError`.

**Cuidado:** Un `except:` sin tipo también captura `KeyboardInterrupt`.

**Clases:** [Clase 009 — Manejo de excepciones y context managers](../../classes/parte-0-prerrequisitos/009-manejo-de-excepciones-y-context-managers/README.md)

**Términos asociados:** [Excepción](e.md#t-excepcion) · [Excepción propia (custom)](e.md#t-excepcionpropiacustom) · [Herencia](h.md#t-herencia)

**Contenidos asociados:** Jerarquía de excepciones built-in; `try/except/else/finally`; Capturar específico, no genérico; Excepciones propias; Context managers: protocolo `__enter__`/`__exit__`; `@contextmanager` de `contextlib`

**Fuentes de la clase 009:**

- [Python Tutorial — Errors and Exceptions](https://docs.python.org/3.12/tutorial/errors.html)
- Ramalho, *Fluent Python* 2e — cap. 18 *Context Managers and else Blocks*.
- [`contextlib` docs](https://docs.python.org/3.12/library/contextlib.html)

<a id="t-jit"></a>

## `jit`

Compila la función con XLA para el hardware disponible.

Es la transformación de JAX que compila una función con XLA para el hardware disponible. La primera llamada traza y compila, por eso tarda más; las siguientes reutilizan el código compilado si coinciden formas y tipos. Usala en funciones numéricas que se llaman muchas veces. Al medir tiempos, separá la compilación y esperá a que termine el cálculo asíncrono. Compará siempre contra la versión sin compilar.

**Cuidado:** El control de flujo de Python que depende de valores trazados falla, y las formas cambiantes provocan recompilaciones.

**Clases:** [Clase 173 — JAX y Flax: el stack moderno de Google para DL](../../classes/parte-2-deep-learning/173-jax-flax-fundamentos/README.md)

**Términos asociados:** [`grad`](g.md#t-grad) · [`vmap`](v.md#t-vmap) · [Función pura](f.md#t-funcionpura) · [Transformación](t.md#t-transformacion)

**Fuentes de la clase 173:**

- [JAX docs](https://jax.readthedocs.io/).
- [Flax docs](https://flax.readthedocs.io/).
- [Optax docs](https://optax.readthedocs.io/).
- Bradbury et al. (2018), *JAX: composable transformations of Python+NumPy programs*.
- [MaxText](https://github.com/google/maxtext) — LLM training en JAX.

<a id="t-job"></a>

## Job

Grupo de pasos que corre en un mismo runner.

En GitHub Actions es un bloque de pasos que se ejecutan en orden dentro de la misma máquina. Un workflow tiene uno o varios, que corren en paralelo salvo que declaren con needs de cuáles dependen. Así se arma un grafo: primero las verificaciones rápidas, luego el entrenamiento y al final la compuerta de calidad. En runners hospedados cada job empieza en una máquina nueva, por lo que los archivos no pasan solos de uno a otro.

**Ejemplo:** Train declara needs sobre lint y test para no gastar tiempo con código que ya falló.

**Cuidado:** Para compartir archivos entre jobs, subilos y descargalos como artefactos.

**Clases:** [Clase 197 — CI/CD para ML con GitHub Actions](../../classes/parte-4-mlops/197-ci-cd-para-ml-con-github-actions/README.md)

**Términos asociados:** [CI](c.md#t-ci) · [Artefacto](a.md#t-artefacto) · [Código de salida](c.md#t-codigodesalida) · [DAG](d.md#t-dag)

**Contenidos asociados:** Anatomía de un workflow: triggers, jobs, steps, runners; Matrix builds (`strategy.matrix`); Caché de pip + datasets pesados; CML: reportar métricas en PR; OIDC para deploy (sin secret long-lived); Branch protection + required status checks

**Fuentes de la clase 197:**

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 10** — *Infrastructure and Tooling*.
- [GitHub Actions docs](https://docs.github.com/en/actions) — empezar por *Quickstart* y *Workflow syntax*.
- [CML.dev](https://cml.dev/) — Continuous Machine Learning de Iterative.ai.
- [Configuring OIDC with AWS](https://docs.github.com/en/actions/deployment/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services) — deploy sin claves.
- [`awesome-actions`](https://github.com/sdras/awesome-actions) — actions útiles del marketplace.

<a id="t-joblibdumpjoblibload"></a>

## `joblib.dump` / `joblib.load`

Serialización optimizada para objetos sklearn (matrices NumPy grandes). Preferido sobre `pickle` puro. Convención: `modelo.pkl` o `modelo.joblib`.

Guardan en disco un objeto de Python, como un pipeline ya entrenado, y lo recuperan para predecir sin volver a entrenar. Joblib maneja de forma eficiente objetos con arreglos grandes. Guardá el pipeline completo, para no perder el preprocesamiento, y registrá las versiones de las librerías, porque cargar con otras puede fallar o comportarse distinto. Para interoperar entre lenguajes, considerá formatos como ONNX.

**Ejemplo:** `joblib.dump(pipe, "modelo.joblib")` y `pipe = joblib.load("modelo.joblib")`

**Cuidado:** Nunca cargues archivos de origen no confiable: pueden ejecutar código.

**Clases:** [Clase 056 — Selección y entrenamiento de modelo](../../classes/parte-1-machine-learning-clasico/056-seleccion-y-entrenamiento-de-modelo/README.md)

**Términos asociados:** [`Pipeline` (sklearn)](p.md#t-pipelinesklearn) · [Deployment](d.md#t-deployment) · [Model card](m.md#t-modelcard)

**Contenidos asociados:** Entrenar baseline `LinearRegression` y medir RMSE en train; `DecisionTreeRegressor` con RMSE = 0 en train; `cross_val_score(..., cv=10, scoring='neg_root_mean_squared_error')`; `RandomForestRegressor` y comparación con los anteriores; `learning_curve` — train vs validation score vs tamaño de muestra; `validation_curve` — score vs un hiperparámetro; Decidir cuándo pasar a HPO vs cuándo seguir feature-engineering

**Fuentes de la clase 056:**

- Géron, **cap. 2** § *Select and Train a Model* + § *Better Evaluation Using Cross-Validation*.
- [sklearn `cross_val_score`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.cross_val_score.html)
- [sklearn `learning_curve`](https://scikit-learn.org/1.8/modules/generated/sklearn.model_selection.learning_curve.html)
- [sklearn Scoring parameter](https://scikit-learn.org/1.8/modules/model_evaluation.html#scoring-parameter)
- [Model Cards for Model Reporting (Mitchell et al., 2019)](https://arxiv.org/abs/1810.03993)

<a id="t-join"></a>

## Join

Combinar filas cuyas claves coinciden.

Es la operación de combinar filas de dos tablas cuando comparten el valor de una clave. Permite guardar cada dato una vez y reunirlo cuando hace falta. El tipo de unión define qué pasa con las filas sin coincidencia. En SQL se escribe con JOIN y una condición ON; en pandas, normalmente con merge, ya que el método join trabaja sobre el índice por defecto.

**Ejemplo:** Unir pedidos con productos para conocer la categoría de cada venta.

**Cuidado:** Olvidar o escribir mal la condición puede generar un producto cartesiano enorme.

**Clases:** [Clase 027 — Pandas: concat, merge, join](../../classes/parte-0-prerrequisitos/027-pandas-concat-merge-join/README.md) · [Clase 043 — SQL fundamental: SELECT, WHERE, JOIN, GROUP BY, HAVING](../../classes/parte-0-prerrequisitos/043-sql-fundamental-select-where-join-group-by-having/README.md)

**Términos asociados:** [`merge` (SQL-style join)](m.md#t-mergesqlstylejoin) · [INNER JOIN](i.md#t-innerjoin) · [LEFT JOIN](l.md#t-leftjoin) · [Clave](c.md#t-clave)

**Contenidos asociados:** `concat` axis=0 (filas) vs axis=1 (columnas); `merge` how='inner'/'left'/'right'/'outer'; `on` vs `left_on`/`right_on`; `validate` para evitar duplicación; `indicator=True` para auditar; `df.join` por index

**Fuentes de la clase 027:**

- VanderPlas, **cap. 3** §§ 3.7-3.8.
- [pandas Merge user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/merging.html)

<a id="t-jsrendering"></a>

## JS rendering

Páginas SPA (React, Vue) cargan contenido vía JavaScript tras el HTML inicial. `requests` solo trae el HTML inicial — JS no se ejecuta. **Solución**: Playwright o Selenium (navegador headless).

Explica por qué a veces tu scraper no encuentra datos que sí ves en pantalla: la página llega casi vacía y JavaScript la completa después en el navegador. `requests` no ejecuta ese código. Primero inspeccioná las llamadas de red, porque muchas veces los datos vienen de un JSON que podés pedir directamente, si está permitido. Si no, usá un navegador automatizado como Playwright o Selenium, que es más lento y consume más recursos.

**Ejemplo:** Buscá en el HTML descargado un texto visible; si no está, probablemente lo cargue JavaScript.

**Cuidado:** Con navegador automatizado, esperá a que aparezca el elemento y no un tiempo fijo.

**Clases:** [Clase 048 — Web scraping con BeautifulSoup](../../classes/parte-0-prerrequisitos/048-web-scraping-con-beautifulsoup/README.md)

**Términos asociados:** [Web scraping](w.md#t-webscraping) · [HTML](h.md#t-html) · [DOM (Document Object Model)](d.md#t-domdocumentobjectmodel) · [JSON](j.md#t-json)

**Contenidos asociados:** HTTP → HTML → parser tree; BeautifulSoup: find vs select; Extracción de texto y atributos; Páginas dinámicas (JS) — `requests` no las renderiza; robots.txt — qué dice y por qué respetar; Ética: ToS, rate limiting, datos personales

**Fuentes de la clase 048:**

- Mitchell, *Web Scraping with Python* 2e, caps. 1-3.
- [BeautifulSoup docs](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [quotes.toscrape.com](https://quotes.toscrape.com/) (sitio para practicar)
- [Google — robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

<a id="t-json"></a>

## JSON

Texto con forma de diccionarios y listas.

Es un formato de texto para intercambiar datos estructurados con objetos, listas, textos, números, booleanos y nulos. Resuelve la comunicación entre programas escritos en lenguajes distintos. En Python se traduce a diccionarios y listas con el módulo `json` o con `response.json()`. Usalo para APIs y archivos de configuración. Para grandes volúmenes tabulares son más eficientes formatos como Parquet. Si viene anidado, `pd.json_normalize` ayuda a aplanarlo.

**Ejemplo:** `json.loads('{"nombre": "silla", "stock": null}')` entrega un diccionario con `None`.

**Cuidado:** No admite fechas como tipo propio ni comas sobrantes.

**Clases:** [Clase 047 — APIs REST con requests](../../classes/parte-0-prerrequisitos/047-apis-rest-con-requests/README.md)

**Términos asociados:** [Response](r.md#t-response) · [Documento](d.md#t-documento) · [GeoJSON](g.md#t-geojson) · [API](a.md#t-api)

**Contenidos asociados:** Métodos HTTP: GET, POST, PUT, DELETE; Status codes: 2xx/3xx/4xx/5xx; Params, headers, body; Autenticación: Bearer token, API key; Paginación: offset/limit, cursor, link header; Rate limiting + retry exponencial; `requests.Session` para reuso

**Fuentes de la clase 047:**

- [requests docs](https://requests.readthedocs.io/)
- [urllib3 Retry](https://urllib3.readthedocs.io/en/2.7.0/reference/urllib3.util.html#urllib3.util.Retry)
- [GitHub REST API](https://docs.github.com/en/rest)
- [HTTP status codes (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [httpx docs](https://www.python-httpx.org/)
- [asyncio + Jupyter (autoawait)](https://ipython.readthedocs.io/en/9.12.0/interactive/autoawait.html)

<a id="t-jsonrpc"></a>

## JSON-RPC

Formato de mensajes de pedido y respuesta en JSON.

Es el formato de mensajes que usa MCP para pedir y responder: objetos JSON con el nombre de un método, sus parámetros y un identificador que permite emparejar cada respuesta con su pedido. También admite notificaciones, que no esperan respuesta. Es independiente del transporte, así que el mismo contenido viaja por entrada y salida estándar o por HTTP. Lo vas a mirar cuando depures por qué un cliente y un server no se entienden.

**Cuidado:** Es solo la envoltura: qué métodos existen y qué significan lo define MCP.

**Clases:** [Clase 153 — MCP (Model Context Protocol): herramientas y datos para LLMs](../../classes/parte-2-deep-learning/153-mcp-model-context-protocol/README.md)

**Términos asociados:** [Client](c.md#t-client) · [Server](s.md#t-server) · [Host](h.md#t-host) · [REST / gRPC](r.md#t-restgrpc)

**Fuentes de la clase 153:**

- [MCP spec](https://modelcontextprotocol.io/).
- [MCP servers official repo](https://github.com/modelcontextprotocol/servers).
- [fastmcp](https://github.com/jlowin/fastmcp).
- Anthropic blog (Nov 2024), *Introducing the Model Context Protocol*.

<a id="t-juez"></a>

## Juez

Persona o LLM que compara o puntúa respuestas abiertas.

Es quien compara o puntúa respuestas abiertas cuando no hay una única correcta: una persona o un LLM con una rúbrica. El juez LLM permite evaluar muchos casos rápido, pero tiene sesgos, como preferir respuestas largas o la que aparece primero. Por eso se le pregunta en los dos órdenes y se audita su acuerdo con etiquetas humanas. Usalo para calidad de redacción o utilidad; si algo se verifica exactamente, no hace falta.

**Cuidado:** No tomes sus veredictos como verdad sin haber medido cuánto coinciden con los de personas.

**Clases:** [Clase 155 — LLM Evaluation: MMLU, MT-Bench, LLM-as-judge, evals propios](../../classes/parte-2-deep-learning/155-llm-evaluation-mmlu-mtbench-llm-as-judge/README.md)

**Términos asociados:** [Benchmark](b.md#t-benchmark) · [Elo](e.md#t-elo) · [MCQ](m.md#t-mcq)

**Fuentes de la clase 155:**

- Hendrycks et al. (2021), *MMLU*, ICLR.
- Zheng et al. (2023), *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*, NeurIPS.
- [LM Evaluation Harness](https://github.com/EleutherAI/lm-evaluation-harness).
- [LMSys Arena](https://chat.lmsys.org/).
- [Inspect AI](https://inspect.ai-safety-institute.org.uk/) — UK AISI eval framework.
