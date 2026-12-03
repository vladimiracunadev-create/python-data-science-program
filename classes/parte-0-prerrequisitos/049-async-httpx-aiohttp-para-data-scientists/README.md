# Clase 049 — async / httpx / aiohttp para data scientists

> Parte: **0 — Prerrequisitos** · Fuente: docs `asyncio` + `httpx` + Beazley *Python Concurrency*. ⏱️ Duración estimada: **80 min**.
> 🎚️ **Nivel:** Básico-Intermedio

## 🎯 Objetivo

Aprender **asyncio** y **httpx** —el HTTP client moderno con soporte sync + async + HTTP/2 (opcional: `httpx[http2]` y `http2=True`)— para hacer **scraping y consumo de APIs en paralelo** sin bloquear. Pasar de "1 request por segundo" con `requests` a "100+ concurrentes" con `httpx.AsyncClient`. Comparar con **`aiohttp`** (alternativa popular) y **`concurrent.futures`** (parallelism con threads).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Definir `async def` y `await`; ejecutar con `asyncio.run`.
- Usar `httpx.AsyncClient` para fetches concurrentes con `asyncio.gather`.
- Limitar concurrencia con `asyncio.Semaphore` para no DOS-ear a la API.
- Implementar **rate limiting** + **retries con backoff exponencial**.
- Decidir entre asyncio, threading, multiprocessing según I/O-bound vs CPU-bound.

## 🗺️ Temas

- Event loop, coroutines, await.
- httpx: API unificada sync/async, HTTP/2, timeouts.
- `asyncio.gather`, `asyncio.as_completed`.
- Semaphore para limitar concurrencia.
- Backoff exponencial con `tenacity` o `backoff` lib.
- aiohttp como alternativa (más antigua, más utilities).
- Cuándo NO async: tareas CPU-bound (usar `multiprocessing`).

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Coroutine | Función definida con `async def`, que puede pausarse y seguir después. |
| `await` | "Esperá este resultado; mientras tanto, que avance otro". |
| Event loop | El coordinador que decide qué coroutine avanza. |
| Concurrencia | Varias tareas en curso a la vez, turnándose. |
| I/O | Esperar algo externo: red, disco, base de datos. |
| Semáforo | Contador que limita cuántas tareas entran a la vez. |

**Recorrido de la lección:** el problema → una coroutine → gather → un cliente HTTP simulado → límite → fallos y reintentos → diagnóstico → práctica.

### 1. El problema y la intuición

Si cada pedido a una API tarda 0.2 segundos y tenés 100, de a uno son unos 20 segundos. Casi todo ese tiempo tu programa está **esperando**.

Pensá en una cocina. Quien pone agua a hervir no se queda mirando la olla: mientras tanto corta verduras. Es una sola persona que aprovecha las esperas. Eso hace `asyncio`: no calcula más rápido, **espera mejor**.

![Línea de tiempo de cuatro pedidos en secuencia, concurrentes y con límite de dos](img/linea-tiempo.svg)

### 2. La primera coroutine

```python
import asyncio
import time

async def tarea(nombre, segundos):
    await asyncio.sleep(segundos)     # simula una espera de red
    return nombre

async def comparar():
    inicio = time.perf_counter()
    for i in range(4):
        await tarea(i, 0.1)           # una después de otra
    print("en serie:", round(time.perf_counter() - inicio, 1))

    inicio = time.perf_counter()
    resultados = await asyncio.gather(*(tarea(i, 0.1) for i in range(4)))
    print("juntas:  ", round(time.perf_counter() - inicio, 1), resultados)

asyncio.run(comparar())
```

En serie tarda cerca de 0.4 s; juntas, cerca de 0.1 s. Los valores exactos dependen de tu equipo. `gather` devuelve los resultados **en el orden en que pasaste las tareas**, no en el que terminaron.

Llamar `tarea(1, 0.1)` no ejecuta nada: crea una coroutine, que corre cuando se la espera. En Jupyter ya hay un loop activo: escribí `await comparar()` en lugar de `asyncio.run(comparar())`.

### 3. httpx sin red

`httpx.MockTransport` reemplaza la red por una función. Nuestro servidor tarda 0.05 s por pedido y registra cuántos atiende a la vez.

```python
import httpx

estado = {"activos": 0, "maximo": 0}

async def servidor(pedido):
    estado["activos"] += 1
    estado["maximo"] = max(estado["maximo"], estado["activos"])
    await asyncio.sleep(0.05)
    estado["activos"] -= 1
    numero = int(pedido.url.path.rsplit("/", 1)[1])
    codigo = 404 if numero == 7 else 200            # un recurso no existe
    return httpx.Response(codigo, json={"id": numero})

transporte = httpx.MockTransport(servidor)
```

### 4. Limitar la concurrencia

Lanzar mil pedidos de golpe puede saturar al servidor o hacer que te bloquee. Un semáforo con 5 lugares funciona como un estacionamiento lleno: entra uno solo cuando sale otro.

![Veinte pedidos con un semáforo de cinco lugares, en cuatro tandas](img/semaforo.svg)

A mano: 20 pedidos de 0.05 s, de a 5, forman 4 tandas, o sea unos 0.2 s. En serie sería 1 s.

```python
async def pedir(cliente, limite, numero):
    async with limite:                          # espera un lugar libre
        r = await cliente.get(f"/item/{numero}")
        r.raise_for_status()
        return r.json()["id"]

async def descargar():
    limite = asyncio.Semaphore(5)
    async with httpx.AsyncClient(transport=transporte, base_url="https://api.local",
                                 timeout=5) as cliente:   # un solo cliente para todo
        return await asyncio.gather(
            *(pedir(cliente, limite, n) for n in range(20)),
            return_exceptions=True)             # un fallo no esconde los demás

inicio = time.perf_counter()
resultados = asyncio.run(descargar())
print("segundos:", round(time.perf_counter() - inicio, 1))
buenos = [x for x in resultados if not isinstance(x, Exception)]
print("bien:", len(buenos), "mal:", len(resultados) - len(buenos))
print("máximo simultáneo:", estado["maximo"])
```

Salen 19 correctos, 1 error y un máximo de 5. Con `return_exceptions=True`, las excepciones llegan como elementos de la lista: **tenés que revisarlas**. Sin esa opción, la primera excepción se propaga al `await asyncio.gather(...)`.

El semáforo limita pedidos **simultáneos**, no pedidos por segundo. Si la API fija una cuota por tiempo, además hay que espaciar los inicios.

### 5. Reintentar solo lo que puede mejorar

```python
async def con_reintento(operacion, intentos=3):
    for intento in range(intentos):
        try:
            return await operacion()
        except ConnectionError:
            if intento == intentos - 1:
                raise                                   # se acabaron los intentos
            await asyncio.sleep(0.01 * 2 ** intento)    # espera creciente

contador = {"n": 0}

async def inestable():
    contador["n"] += 1
    if contador["n"] < 3:
        raise ConnectionError("corte momentáneo")
    return "ok"

print(asyncio.run(con_reintento(inestable)), "en", contador["n"], "intentos")
```

Responde `ok` al tercer intento. Con `httpx` capturarías `httpx.TransportError` y revisarías los códigos 5xx. Un 404 no se arregla repitiendo. Se usa `await asyncio.sleep`, porque `time.sleep` frenaría a **todas** las tareas.

### 6. Diagnóstico, uso y puente

- **`coroutine ... was never awaited`:** falta un `await`.
- **No hay mejora:** estás esperando de a uno dentro de un bucle, o llamando código bloqueante.
- **Muchos 429 o timeouts:** bajá el límite y respetá la cuota.
- **Se agota la memoria:** no crees millones de tareas juntas; procesá por tandas.

Usá async cuando hay muchas esperas independientes. Para cálculo pesado no sirve: ahí van la vectorización o varios procesos. Para cinco pedidos, el código secuencial suele ser suficiente. Con esto cerrás los prerrequisitos: en la **clase 050** empieza el machine learning, que necesita datos como los que ya sabés conseguir.

### Practicá antes de los ejercicios

1. Con 30 pedidos de 0.1 s y `Semaphore(10)`, ¿cuánto tarda idealmente?
2. ¿Qué pasa si escribís `tarea("a", 1)` sin `await`?
3. ¿Por qué no usar `time.sleep` dentro de una coroutine?
4. ¿En qué orden devuelve los resultados `gather`?

**Respuestas**

1. Son 3 tandas de 0.1 s: unos 0.3 s.
2. Se crea la coroutine pero no se ejecuta, y Python avisa.
3. Porque bloquea el event loop y nadie más avanza.
4. En el orden de los argumentos.

### Ideas para llevarte

- Async aprovecha las esperas; no acelera los cálculos.
- `gather` lanza juntas; el semáforo pone el límite.
- Un cliente compartido y con `timeout`.
- Decidí qué hacer con cada fallo antes de lanzar cientos de pedidos.

## 📖 Definiciones y características

- **Coroutine**: función `async def`, devuelve un objeto coroutine que el event loop ejecuta.
- **`await`**: cede control al event loop hasta que la operación termina.
- **Event loop**: scheduler que ejecuta coroutines cooperativamente.
- **`asyncio.gather(*coros)`**: ejecuta varias coroutines concurrentemente, espera todas.
- **`asyncio.as_completed(coros)`**: itera resultados a medida que llegan.
- **`asyncio.Semaphore(n)`**: limita a n coroutines concurrentes.
- **httpx**: HTTP client moderno (Tom Christie, dev de Django REST Framework).
- **aiohttp**: client + server async. Más viejo, más maduro, sin sync API.

## 📂 Dataset / recursos

- Una API pública lenta: `https://httpbin.org/delay/2` (espera 2 seg).
- Lista de 100 URLs para fetcher.
- Librerías: `httpx`, `aiohttp`, opcional `tenacity`.

## 🧪 Ejercicios

1. **Sync baseline**: fetcher de 50 URLs con `requests.get` en loop. Medir tiempo.
2. **Async con httpx**: `async with httpx.AsyncClient() as c: results = await asyncio.gather(*[c.get(url) for url in urls])`. Comparar tiempo (debería ser ~20-50× más rápido).
3. **Semaphore**: limitar a 10 concurrent. Útil para no ser bloqueado por rate limits.
4. **Retry exponencial**: usar `tenacity.retry(stop=stop_after_attempt(5), wait=wait_exponential(min=1, max=30))` sobre un fetcher.
5. **httpx vs aiohttp**: hacer el mismo benchmark con ambos. Similar performance; httpx tiene mejor DX.

## 📝 Homework verificable

Scraper concurrente de 200 URLs (una página de Wikipedia o API pública):

1. Implementar con `httpx.AsyncClient` + `asyncio.gather`.
2. Limitar a 20 concurrent con `Semaphore`.
3. Retry con backoff sobre errores 5xx.
4. Reportar tiempo total y % de éxito.

**Criterio de aceptación**: tiempo total ≤ 1/10 de la versión sync; success rate ≥ 95 %.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `RuntimeError: This event loop is already running` en Jupyter | Jupyter ya tiene un loop. **Fix**: `nest_asyncio.apply()` o `await ...` directo en celda. |
| Olvido `await` → `coroutine never awaited` warning | **Fix**: `await coro()` o `asyncio.run(coro())`. |
| Mezclar sync `requests` adentro de coroutine | Bloquea el event loop. **Fix**: usar `httpx.AsyncClient` o `asyncio.to_thread` para sync code. |
| Sin limit → API te banea | Demasiada concurrencia. **Fix**: `Semaphore` + delays. |
| `AsyncClient` no cerrado | Resource leak. **Fix**: `async with httpx.AsyncClient() as c:`. |

## ❓ Preguntas frecuentes

**❓ async o threading?**

Async para I/O-bound (HTTP, DB) — más eficiente, menos overhead. Threading para I/O-bound legacy code. Multiprocessing para CPU-bound (cálculo numérico, ML training).

**❓ httpx o aiohttp?**

httpx es default moderno: API unificada sync/async, mejor DX, HTTP/2. aiohttp incluye además un servidor web, pero su cliente es solo async (sesiones y subida de archivos existen en ambos).

**❓ async con pandas / numpy?**

No tiene sentido — son CPU-bound. Async brilla cuando esperás de I/O externo.

**❓ Test de async code?**

`pytest-asyncio` con `@pytest.mark.asyncio`.

**❓ async en Django / Flask?**

Django 4+ soporta async views. Flask 2+ también. FastAPI es async-native (default moderno).

## 🔗 Referencias

- [httpx docs](https://www.python-httpx.org/)
- [asyncio docs](https://docs.python.org/3.12/library/asyncio.html)
- [aiohttp docs](https://docs.aiohttp.org/)
- Beazley, D. *Python Concurrency from the Ground Up* (PyCon 2015).
- [tenacity](https://tenacity.readthedocs.io/) para retries.

## ➡️ Siguiente parte

[Clase 050 — Panorama del ML: tipos, batch vs online, instance vs model-based](../../parte-1-machine-learning-clasico/050-panorama-del-ml-tipos-batch-vs-online-instance-vs-model-based/README.md)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-049-async-httpx-aiohttp-para-data-scientists-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-049-async-httpx-aiohttp-para-data-scientists-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.
