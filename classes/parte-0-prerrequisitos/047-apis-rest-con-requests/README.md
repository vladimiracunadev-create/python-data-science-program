# Clase 047 — APIs REST con requests

> Parte: **0 — Prerrequisitos** · Fuente: *HTTP: The Definitive Guide* caps. 1-2 · requests docs.
> ⏱️ Duración estimada: **90 min**.
> 🎚️ **Nivel:** Básico-Intermedio

---

## 🎯 Objetivo

Que el alumno consuma APIs REST públicas con `requests`: GET con parámetros, manejo de status codes, autenticación (header, bearer token), paginación, rate limiting con `Retry`, y carga eficiente con `Session`. Lo mínimo para no romper la API del proveedor ni tu pipeline.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Hacer GET/POST** con `requests`, manejar params, headers, body JSON.
2. **Verificar status code** (200 vs 4xx vs 5xx) y usar `raise_for_status()`.
3. **Autenticarse** con header `Authorization: Bearer ...` o API key en header/query.
4. **Paginar** correctamente cuando la API devuelve resultados en páginas.
5. **Rate-limiting** con `urllib3.util.retry.Retry` para reintentos exponenciales.
6. **Reusar conexión** con `requests.Session` para múltiples requests.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Métodos HTTP: GET, POST, PUT, DELETE | Verbos REST. |
| 2 | Status codes: 2xx/3xx/4xx/5xx | Cómo reaccionar a cada uno. |
| 3 | Params, headers, body | Las 3 formas de mandar datos. |
| 4 | Autenticación: Bearer token, API key | Header `Authorization`. |
| 5 | Paginación: offset/limit, cursor, link header | 3 patrones comunes. |
| 6 | Rate limiting + retry exponencial | No tirar la API ajena. |
| 7 | `requests.Session` para reuso | Más rápido + cookies persistentes. |


## 📌 Versión profundizada — 2026

El tema moderno que vivía como complemento dentro de esta clase ahora tiene clase propia dedicada:

- 👉 [Clase 049 — async / httpx / aiohttp para data scientists](../049-async-httpx-aiohttp-para-data-scientists/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| API | Un contrato para que un programa pida datos o acciones a otro. |
| Request | El pedido: método, URL, encabezados y a veces un cuerpo. |
| Response | La respuesta: código de estado, encabezados y cuerpo. |
| Endpoint | Una dirección concreta de la API, como `/productos`. |
| JSON | Texto con forma de diccionarios y listas. |
| Timeout | Cuánto estás dispuesto a esperar antes de rendirte. |

**Recorrido de la lección:** el problema → anatomía de un pedido → un servidor de mentira → status codes → paginación → reintentos → diagnóstico → práctica.

### 1. El problema y la intuición

Los datos que necesitás están en el servidor de otro. No podés entrar a su base, pero ofrece una API.

Es como el mostrador de una farmacia. No pasás al depósito: pedís con un formato establecido y recibís el producto o una explicación de por qué no. El código de estado es esa primera señal.

![Anatomía de una petición HTTP y de su respuesta](img/anatomia.svg)

### 2. Un servidor de mentira para practicar

Para que la lección funcione sin internet, reemplazamos el transporte de `requests` por una clase propia. El resto del código es como el que usarías con una API real.

```python
import json
from urllib.parse import parse_qs, urlsplit

import requests

class ApiLocal(requests.adapters.BaseAdapter):
    productos = [{"id": i} for i in range(1, 8)]    # 7 productos
    fallos = 2                                      # /inestable falla dos veces

    def send(self, pedido, **kwargs):
        url = urlsplit(pedido.url)
        codigo, cuerpo = 404, {"error": "no existe"}
        if url.path == "/productos":
            pagina = int(parse_qs(url.query).get("page", ["1"])[0])
            inicio = (pagina - 1) * 3               # 3 productos por página
            codigo = 200
            cuerpo = {"data": self.productos[inicio:inicio + 3],
                      "next": pagina + 1 if inicio + 3 < 7 else None}
        elif url.path == "/inestable":
            self.fallos -= 1
            codigo, cuerpo = (503, {}) if self.fallos >= 0 else (200, {"ok": True})
        respuesta = requests.Response()
        respuesta.status_code, respuesta.url = codigo, pedido.url
        respuesta._content = json.dumps(cuerpo).encode()
        return respuesta

    def close(self):
        pass

sesion = requests.Session()                  # reutiliza configuración y conexiones
sesion.mount("https://api.local", ApiLocal())
BASE = "https://api.local"
```

No hace falta que entiendas la clase `ApiLocal`: hace de servidor. Lo importante es lo que sigue.

### 3. Paso 1: pedir y revisar

```python
r = sesion.get(f"{BASE}/productos", params={"page": 1}, timeout=5)
print(r.url)           # requests armó el ?page=1
print(r.status_code)   # 200
print(r.json())        # texto JSON convertido a diccionario
```

Pasá los parámetros con `params=` en vez de pegarlos a mano: así los espacios y símbolos se codifican bien. `requests` no pone ningún `timeout` por vos.

### 4. Paso 2: los errores no se lanzan solos

```python
r = sesion.get(f"{BASE}/nada", timeout=5)
print(r.status_code)             # 404, y el programa sigue como si nada
try:
    r.raise_for_status()         # convierte 4xx y 5xx en excepción
except requests.HTTPError as error:
    print("Error:", error)
```

| Código | Significado | Qué hacer |
|---|---|---|
| 200 | Salió bien | Leer los datos. |
| 400 / 404 | Pedido o dirección incorrectos | Corregir; reintentar igual no sirve. |
| 401 / 403 | Falta identificación o permiso | Revisar la credencial. |
| 429 | Demasiados pedidos | Esperar (mirá `Retry-After`). |
| 500 / 503 | Falla del servidor | Reintentar con espera. |

La autenticación suele ir en un encabezado. El token se lee del entorno, nunca se escribe en el código:

```text
import os
sesion.headers["Authorization"] = f"Bearer {os.environ['API_TOKEN']}"
```

### 5. Paso 3: paginar

![Tres peticiones paginadas que juntan siete productos](img/paginacion.svg)

```python
productos, pagina = [], 1
while pagina is not None:                      # la API dice cuándo parar
    r = sesion.get(f"{BASE}/productos", params={"page": pagina}, timeout=5)
    r.raise_for_status()
    datos = r.json()
    productos.extend(datos["data"])
    print("página", pagina, "->", len(datos["data"]), "productos")
    pagina = datos["next"]
print(len(productos))                          # 7
```

Los tamaños son 3, 3 y 1. Si solo leés la primera página, perdés 4 de 7 registros sin ver ningún error. Cada API nombra distinto estos campos: leé su documentación.

### 6. Paso 4: reintentar con espera creciente

```python
import time

for intento in range(4):                    # nunca infinito
    r = sesion.get(f"{BASE}/inestable", timeout=5)
    print("intento", intento + 1, "->", r.status_code)
    if r.status_code != 503:
        break
    time.sleep(0.01 * 2 ** intento)         # 0.01, 0.02... (en la vida real, segundos)
r.raise_for_status()
```

Se ve 503, 503 y 200. La espera se duplica para dar tiempo a que el servidor se recupere. En un proyecto real conviene delegarlo en `urllib3`:

```text
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

politica = Retry(total=3, backoff_factor=1, status_forcelist=[429, 500, 502, 503])
sesion.mount("https://", HTTPAdapter(max_retries=politica))
```

`status_forcelist` indica qué códigos reintentar; sin él, un 500 no se repite. Y por defecto `Retry` no repite un `POST` ante esos códigos, porque podría crear dos veces lo mismo.

### 7. Diagnóstico, uso y puente

- **`.json()` falla:** imprimí `status_code` y los primeros caracteres de `r.text`.
- **El script queda colgado:** falta `timeout`.
- **Faltan registros:** no estás recorriendo todas las páginas.
- **401 repentino:** el token venció o no llegó.

Preferí una API oficial antes que extraer datos de una página. Si el proveedor ofrece una descarga completa y la necesitás entera, suele ser mejor que miles de pedidos. En la **clase 048** vas a ver qué hacer cuando solo hay HTML.

### Practicá antes de los ejercicios

1. Con 25 registros y 10 por página, ¿cuántos pedidos hacés?
2. ¿Qué diferencia hay entre `params=` y `json=`?
3. ¿Reintentarías un 404?
4. ¿Qué hace `raise_for_status()` con un 200?

**Respuestas**

1. 3 (10, 10 y 5), si la API indica el final en la tercera.
2. `params` va en la URL; `json`, en el cuerpo de la petición.
3. No: repetir el mismo pedido no suele hacer que el recurso exista.
4. Nada; solo lanza con códigos 4xx y 5xx.

### Ideas para llevarte

- Siempre `timeout` y revisión del estado.
- Una respuesta puede ser solo una parte de los datos.
- Reintentá fallas transitorias, con límite y espera.
- Las credenciales viven fuera del código.

## 📖 Definiciones y características

**REST (REpresentational State Transfer)**
: Estilo arquitectónico para APIs web sobre HTTP. Recursos identificados por URLs, operaciones por verbos HTTP (GET=leer, POST=crear, PUT=update, DELETE=borrar).

**`requests`**
: Librería Python de facto para hacer HTTP. API simple: `requests.get(url, params=..., headers=..., timeout=...)`. Soporta auth, cookies y sessions; para reintentos automáticos hay que montar un `HTTPAdapter` con `Retry` de `urllib3`.

**Status code**
: Número HTTP que indica resultado: **2xx** éxito, **3xx** redirect, **4xx** error cliente (404 no encontrado, 401 no auth, 403 prohibido, 429 rate limited), **5xx** error servidor.

**Paginación**
: API que devuelve resultados en bloques (no todo de golpe). Patrones: **offset/limit** (`?page=2`), **cursor** (`?after=<id>`), **Link header** (`<url>; rel="next"`).

**Rate limiting**
: Política del servidor: máximo N requests/seg/usuario. Excederlo → 429. **Respétalo** con delays y retries exponenciales.

**`Session`**
: Reuso de conexión TCP/TLS entre requests. Mantiene cookies. Suele ser bastante más rápido que `requests.get` repetido para múltiples requests al mismo host (la ganancia depende de la latencia).

**Bearer token**
: Esquema de auth común: `Authorization: Bearer <token>` header. Token suele ser JWT o opaque string emitido por OAuth/login.

## 📂 Dataset / recursos

API pública sin auth: https://api.coingecko.com (precios cripto). Sin API key necesaria.

## 🧪 Ejercicios

**1.** **GET básico.** `requests.get('https://api.github.com')`. Inspecciona `status_code`, `headers`, `.json()`.

**2.** **Con params.** GitHub search: `https://api.github.com/search/repositories?q=python+ml&sort=stars`. Imprime top 5.

**3.** **`raise_for_status` + try.** Pega a una URL que devuelve 404 (`/notfound`) y maneja la excepción.

**4.** **Paginación.** GitHub events API. Itera 3 páginas con `page=1,2,3`.

**5.** **Session + Retry.** Configura una `Session` con `HTTPAdapter` + `Retry` (3 intentos, backoff 1s). Verifica que reintenta en 5xx simulado.

## 📝 Homework verificable

Notebook que: (a) consulta una API pública (CoinGecko, GitHub, JSONPlaceholder) con GET; (b) maneja status codes con try/except; (c) pagina 3+ páginas; (d) configura Session con Retry exponencial; (e) reporta cuánto se tardó vs un loop sin Session.

**Criterio de aceptación:** Maneja al menos un error sin crash. Pagination devuelve datos esperados.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `requests.exceptions.ConnectTimeout` o `Timeout` | API lenta o sin red. **Fix**: siempre pasa `timeout=10` (segundos) — sin él, request puede colgarse indefinidamente. |
| API responde 200 pero `.json()` lanza error | Body no es JSON (HTML de error, vacío). **Fix**: verifica `r.headers['content-type']` o usa `try: r.json() except ValueError: print(r.text)`. |
| Hardcodeé el token en el código y subí a GitHub | **Catástrofe de seguridad** — el token es público. **Fix**: rota el token YA, usa `.env` + `python-dotenv`, añade `.env` a `.gitignore`. |
| Mi script tira la API ajena (HTTP 429) | Sin rate limiting. **Fix**: `time.sleep()` entre requests, o `Session` con `Retry(total=3, backoff_factor=2, status_forcelist=[429, 503])` para reintentos exponenciales. |
| HTTPError no se lanza con status 4xx | `requests` NO lanza por default. **Fix**: `r.raise_for_status()` después de `requests.get(...)` para lanzar en 4xx/5xx. |
| `RuntimeError: asyncio.run() cannot be called from a running event loop` en Jupyter | El notebook ya tiene un event loop corriendo, `asyncio.run()` intenta crear otro. **Fix**: dentro de Jupyter usá `await fetch_all(urls)` directamente en la celda (autoawait); fuera de Jupyter sí va `asyncio.run(...)`. |

## ❓ Preguntas frecuentes

**❓ ¿`requests` o `httpx`?**

**`requests`** sigue siendo la default (estable, ubícua). **`httpx`** API muy parecida (no idéntica) y con async support (`async with httpx.AsyncClient() as client:`). Para async/HTTP2, httpx; para todo lo demás, requests.

**❓ ¿Cuándo Session?**

Más de 2-3 requests al mismo host. La primera request hace handshake TCP/TLS (~100ms); Session lo reusa. Para single request, no aporta.

**❓ ¿`json=` o `data=` en POST?**

**`json=dict`**: serializa a JSON y setea `Content-Type: application/json`. **`data=dict`**: form-encoded (`application/x-www-form-urlencoded`). Para APIs REST modernas, casi siempre `json=`.

**❓ ¿Cómo paginar genéricamente?**

Loop hasta que la API diga "no más": `while True: r = requests.get(url, params=...); items.extend(r.json()['data']); if not r.json().get('next'): break`.

**❓ ¿Auth OAuth desde Python?**

Para casos simples (Bearer fijo): pasa el header. Para OAuth flow completo: `authlib`, `requests-oauthlib`. Para producción: librería oficial del proveedor (`google-auth`, `msal`, etc.).

**❓ ¿Cuándo paso de requests a httpx async?**

Regla práctica: cuando tenés **>20 requests simultáneos** al mismo proveedor y el cuello de botella es **latencia de red** (no CPU). Si tu script está 90% del tiempo esperando respuestas HTTP, async te da un speedup de 10-100×. Si en cambio estás parseando JSONs gigantes o haciendo cálculo pesado, async no ayuda — ahí lo tuyo es `multiprocessing`. Pocas requests (<10): seguí con `requests`, no vale la complejidad.

## 🔗 Referencias

- [requests docs](https://requests.readthedocs.io/)
- [urllib3 Retry](https://urllib3.readthedocs.io/en/2.7.0/reference/urllib3.util.html#urllib3.util.Retry)
- [GitHub REST API](https://docs.github.com/en/rest)
- [HTTP status codes (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [httpx docs](https://www.python-httpx.org/)
- [asyncio + Jupyter (autoawait)](https://ipython.readthedocs.io/en/9.12.0/interactive/autoawait.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-047-apis-rest-con-requests-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-047-apis-rest-con-requests-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 048 — Web scraping con BeautifulSoup](../048-web-scraping-con-beautifulsoup/README.md)
