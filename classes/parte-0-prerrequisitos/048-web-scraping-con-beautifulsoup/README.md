# Clase 048 — Web scraping con BeautifulSoup

> Parte: **0 — Prerrequisitos** · Fuente: *Web Scraping with Python* (Mitchell, 2ª ed.) caps. 1-3 · BeautifulSoup docs.
> ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Básico-Intermedio

---

## 🎯 Objetivo

Que el alumno extraiga datos de páginas HTML cuando **no hay API disponible**, usando `requests` + `BeautifulSoup`. Y entienda los **límites éticos y legales**: robots.txt, rate limiting humano, ToS, datos personales, copyright. Lo último que debe hacer al scrapear es tirar abajo el sitio o meterse en problemas.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Parsear HTML** con `BeautifulSoup(html, 'html.parser')`.
2. **Encontrar elementos** con `find`, `find_all`, `select` (CSS selectors).
3. **Extraer texto y atributos** (`.text`, `['href']`).
4. **Respetar `robots.txt`** y rate limit (delay entre requests).
5. **Identificar** cuándo scraping es buena idea vs cuándo buscar otra fuente (API, dataset público).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | HTTP → HTML → parser tree | Cómo funciona scraping. |
| 2 | BeautifulSoup: find vs select | Selectores CSS son más potentes. |
| 3 | Extracción de texto y atributos | `.text`, `.get_text(strip=True)`, `['href']`. |
| 4 | Páginas dinámicas (JS) — `requests` no las renderiza | Para eso: Playwright/Selenium. |
| 5 | robots.txt — qué dice y por qué respetar | `User-agent`, `Disallow`, `Crawl-delay`. |
| 6 | Ética: ToS, rate limiting, datos personales | Lo que sí, lo que no. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| HTML | El texto con etiquetas que describe una página. |
| Etiqueta | Una marca como `<div>` o `<a>`, con contenido adentro. |
| Atributo | Un dato de la etiqueta, como `href` o `class`. |
| Parser | Programa que convierte el texto en un árbol navegable. |
| Selector CSS | Un patrón para señalar elementos, como `.precio`. |
| `robots.txt` | Archivo donde un sitio indica qué rutas pueden recorrer los bots. |

**Recorrido de la lección:** el problema → el árbol → buscar → extraer y limpiar → validar → robots.txt → diagnóstico → práctica.

### 1. El problema y la intuición

Necesitás una lista de precios que solo existe como página web. El navegador la muestra linda; tu programa recibe texto con etiquetas.

Pensá en las cajas dentro de cajas de una mudanza. Para encontrar un objeto no revisás todo: vas a la caja "cocina" y adentro a la caja "tazas". El HTML se recorre igual.

![El HTML de los productos representado como un árbol](img/arbol-html.svg)

### 2. Una página local

```python
from bs4 import BeautifulSoup

html = """
<html><body>
  <div class="producto"><h2>Mate</h2><span class="precio">$ 1.500</span>
    <a href="/p/mate">ver</a></div>
  <div class="producto"><h2>Termo</h2><span class="precio">$ 12.000</span>
    <a href="/p/termo">ver</a></div>
  <div class="producto"><h2>Bombilla</h2><a href="/p/bombilla">ver</a></div>
</body></html>
"""
sopa = BeautifulSoup(html, "html.parser")   # texto -> árbol
```

El tercer producto no tiene precio. Las páginas reales traen casos así.

### 3. Paso 1: encontrar elementos

![Selectores CSS y cuántos elementos señala cada uno](img/selectores.svg)

```python
print(len(sopa.find_all("div", class_="producto")))     # 3
print(len(sopa.select(".producto .precio")))            # 2
print(sopa.find("h2").get_text())                       # Mate: solo el primero
print(sopa.find("table"))                               # None: no hay tablas
```

`find` devuelve el primer elemento o `None`; `find_all` y `select` devuelven listas. En un selector, el punto indica una clase y el espacio significa "dentro de". Se escribe `class_` con guion bajo porque `class` es una palabra reservada de Python.

Para saber qué selector usar, abrí las herramientas de desarrollo del navegador, hacé clic derecho sobre el dato y elegí "Inspeccionar". Buscá la etiqueta que se repite una vez por registro.

### 4. Paso 2: extraer un registro por producto

No juntes todos los nombres por un lado y todos los precios por otro: con un precio faltante, las listas quedan desalineadas y el precio de un producto puede terminar en otro. Recorré cada contenedor y buscá **adentro**.

```python
from urllib.parse import urljoin

filas = []
for caja in sopa.select("div.producto"):
    etiqueta = caja.select_one(".precio")       # puede no existir
    precio = None
    if etiqueta is not None:
        crudo = etiqueta.get_text(strip=True)   # '$ 1.500'
        precio = int(crudo.replace("$", "").replace(".", "").strip())
    filas.append({
        "nombre": caja.h2.get_text(strip=True),
        "precio": precio,
        "url": urljoin("https://tienda.example", caja.a["href"]),
    })

for fila in filas:
    print(fila)
```

El punto es separador de miles en este ejemplo: por eso se elimina antes de convertir. En una página con otro formato, esa limpieza sería incorrecta. `urljoin` convierte la ruta relativa en una dirección completa. Un precio ausente queda como `None`, no como 0, que significaría "gratis".

### 5. Paso 3: validar lo extraído

```python
import pandas as pd

tabla = pd.DataFrame(filas)
print(tabla[["nombre", "precio"]])
assert len(tabla) == 3, "cambió la estructura de la página"
print("sin precio:", tabla["precio"].isna().sum())   # 1
```

Un scraper se puede romper en silencio cuando el sitio cambia una clase: devuelve cero filas, sin error. Comprobá cantidades y faltantes. En la tabla, pandas muestra los precios como decimales y el faltante como `NaN`.

### 6. Paso 4: respetar robots.txt y el ritmo

`urllib.robotparser`, de la biblioteca estándar, interpreta las reglas. Acá se las damos como texto:

```python
from urllib.robotparser import RobotFileParser

reglas = RobotFileParser()
reglas.parse("""
User-agent: *
Disallow: /privado/
Crawl-delay: 2
""".splitlines())

for ruta in ["/p/mate", "/privado/clientes"]:
    print(ruta, reglas.can_fetch("curso-bot", "https://tienda.example" + ruta))
print("pausa:", reglas.crawl_delay("curso-bot"))
```

La primera ruta está permitida, la segunda no, y se piden 2 segundos entre visitas. Contra un sitio real, la descarga tendría esta forma:

```text
import time, requests
for url in urls:
    r = requests.get(url, headers={"User-Agent": "mi-bot (contacto)"}, timeout=10)
    r.raise_for_status()
    procesar(r.text)
    time.sleep(2)
```

Que `robots.txt` permita una ruta no te autoriza a todo: revisá los términos de uso, los derechos sobre el contenido y si hay datos personales.

### 7. Diagnóstico, uso y puente

- **`AttributeError: 'NoneType' object...`:** el elemento no existe; comprobá antes de usarlo.
- **El navegador muestra datos que no están en `r.text`:** probablemente los carga JavaScript.
- **Cero resultados:** guardá el HTML recibido y miralo; quizá sea una página de bloqueo.
- **Acentos rotos:** revisá la codificación.

Antes de escribir un scraper, mirá en la pestaña "Network" del navegador si la página pide sus datos como JSON: leer ese JSON suele ser más estable que depender del diseño, siempre que los términos lo permitan. El orden de preferencia es: descarga oficial, API, y recién entonces scraping. En la **clase 049** vas a hacer muchos pedidos sin esperarlos de a uno, siempre con un límite.

### Practicá antes de los ejercicios

1. ¿Qué devuelve `sopa.select("table")` en el ejemplo?
2. ¿Cómo obtenés la dirección del primer enlace?
3. ¿Por qué conviene recorrer contenedor por contenedor?
4. Tu scraper devuelve 0 filas sin errores. ¿Qué mirás?

**Respuestas**

1. Una lista vacía; `find` devolvería `None`.
2. Con `sopa.find("a")["href"]`, que da `/p/mate`.
3. Para que cada dato quede con su producto aunque falte alguno.
4. El HTML realmente recibido, el código de estado y si cambiaron las clases.

### Ideas para llevarte

- El HTML es un árbol: ubicá el contenedor y buscá adentro.
- Los faltantes son normales y hay que manejarlos.
- Validá cantidades: los cambios del sitio no avisan.
- Que algo se pueda descargar no significa que se pueda usar.

## 📖 Definiciones y características

**Web scraping**
: Extracción programática de datos de páginas HTML cuando no hay API. Pipeline típico: descargar HTML con `requests`, parsear con `BeautifulSoup`, extraer con selectores.

**BeautifulSoup**
: Parser HTML tolerante a errores. `soup = BeautifulSoup(html, 'html.parser')`. Permite navegar el árbol y buscar por tag, atributo o selector CSS.

**CSS selector**
: Sintaxis para localizar elementos: `'.class'`, `'#id'`, `'tag'`, `'parent > child'`, `'tag[attr=val]'`. Usados con `soup.select(...)`. Más expresivos que `find_all`.

**DOM (Document Object Model)**
: Representación en árbol del HTML. Cada tag es un nodo; tiene padre, hermanos, hijos. BeautifulSoup navega este árbol con `.parent`, `.next_sibling`, `.find_all`, etc.

**`robots.txt`**
: Archivo en raíz del dominio (`/robots.txt`) que declara qué paths pueden crawlear los bots. Estandarizado en la RFC 9309 (`Crawl-delay` es una extensión no incluida); respetarlo es **legalmente** importante (variable por jurisdicción) y **éticamente** siempre.

**JS rendering**
: Páginas SPA (React, Vue) cargan contenido vía JavaScript tras el HTML inicial. `requests` solo trae el HTML inicial — JS no se ejecuta. **Solución**: Playwright o Selenium (navegador headless).

## 📂 Dataset / recursos

Página HTML simple servida desde un string en el notebook (sin tocar internet). Ejercicios opcionales con `https://quotes.toscrape.com` (sitio diseñado para practicar).

## 🧪 Ejercicios

**1.** **Parsea HTML local.** Crea un HTML con 3 productos (`<div class='product'>`). Extrae nombres y precios con `find_all`.

**2.** **Selectores CSS.** Lo mismo con `soup.select('.product .price')`.

**3.** **Tabla a DataFrame.** `pd.read_html(url)` para una tabla HTML — bonus: `requests` + `BeautifulSoup` para tablas custom.

**4.** **Scrape ético.** Scrapea `quotes.toscrape.com` (público, diseñado para esto). Respeta `Crawl-delay`. 3 páginas con `time.sleep(1)` entre cada una.

**5.** **Inspeccionar robots.txt.** Lee `https://quotes.toscrape.com/robots.txt` con requests. Identifica qué paths están `Disallow`.

## 📝 Homework verificable

Notebook: (a) HTML local con 5 productos, extrae nombre/precio/url; (b) scrape `quotes.toscrape.com` (3 páginas, con delay); (c) consulta robots.txt y razona; (d) listado de 3 escenarios cuando scrapear es buena idea y 3 cuando no.

**Criterio de aceptación:** Scraping respeta delays. Análisis de robots.txt correcto.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `soup.find('div')` devuelve None aunque hay divs | Buscas un atributo específico que no matchea. **Fix**: imprime `soup.prettify()[:500]` para ver el HTML real recibido; verifica clase/atributo. |
| Scrapeo y recibo HTML distinto al que veo en el navegador | El sitio renderiza con JavaScript. `requests` no ejecuta JS. **Fix**: inspecciona Network tab del navegador — quizás hay endpoint JSON que puedes consumir directo. Si no, Playwright/Selenium. |
| HTTP 403 Forbidden | El sitio detecta tu bot (User-Agent vacío o sospechoso). **Fix**: `headers={'User-Agent': 'Mozilla/5.0 ...'}` honesto, respeta robots.txt, rate limit. |
| Site funciona en navegador pero scraper devuelve `Captcha` | Anti-bot agresivo (Cloudflare, reCAPTCHA). **Fix**: respeta sus términos — si te bloquean, claramente NO quieren scraping. Busca API oficial. |
| Encoding raro (acentos `Ã¡`) | Pandas/requests dedujo encoding mal. **Fix**: `r.encoding = 'utf-8'` antes de `r.text`, o usa `r.content` (bytes) y decodifica explícito. |

## ❓ Preguntas frecuentes

**❓ ¿Scraping es legal?**

**Depende**: jurisdicción, ToS del sitio, naturaleza del dato. Datos personales = casi siempre regulado (GDPR/LGPD). Datos públicos sin ToS prohibitivo = generalmente OK. **Consulta abogado** para casos serios.

**❓ ¿`find_all` o `select`?**

**`select`** (CSS selectors) — más potente, sintaxis estándar web, más legible. **`find_all`** para casos simples o cuando integras con código heredado.

**❓ ¿Cómo descargo imágenes?**

`r = requests.get(url_imagen); open('img.jpg', 'wb').write(r.content)`. Para muchas, usa Session + thread pool.

**❓ ¿Scrapy vs BeautifulSoup?**

**BeautifulSoup**: librería de parsing. Una página, una request. **Scrapy**: framework completo (crawler, pipelines, throttling). Para proyectos serios (miles de páginas), Scrapy.

**❓ ¿Y si el sitio me bloquea?**

Respeta. Aumentar agresividad (proxies, rotating User-Agents) puede ser ilegal en algunas jurisdicciones (CFAA en USA). Considera: ¿realmente vale la pena? ¿hay otra fuente?

## 🔗 Referencias

- Mitchell, *Web Scraping with Python* 2e, caps. 1-3.
- [BeautifulSoup docs](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [quotes.toscrape.com](https://quotes.toscrape.com/) (sitio para practicar)
- [Google — robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-048-web-scraping-con-beautifulsoup-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-048-web-scraping-con-beautifulsoup-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 049 — async / httpx / aiohttp para data scientists](../049-async-httpx-aiohttp-para-data-scientists/README.md)
