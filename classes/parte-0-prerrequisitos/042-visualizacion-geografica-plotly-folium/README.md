# Clase 042 — Visualización geográfica (Plotly / folium)

> Parte: **0 — Prerrequisitos** · Fuente: Plotly Choropleth docs · folium docs · *Cartographies of the Mind* (background).
> ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno construya mapas básicos cuando los datos tienen componente geográfico: **folium** (mapas Leaflet interactivos, markers, choropleth), **plotly** (choropleth, scatter geo). Sin entrar a GIS profundo (eso es geopandas, fuera del scope de Parte 0).

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Crear mapa folium** centrado, con tile layer básico.
2. **Añadir markers** con popup, tooltip, color según valor.
3. **Construir choropleth** (mapa de calor por región) con folium o plotly.
4. **Decidir entre folium y plotly geo** según destino (HTML standalone vs dashboard).
5. **Citar fuentes** de tiles y GeoJSON públicos.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Sistemas de coordenadas: lat/lng | Convención: lat primero en folium, lng primero en GeoJSON. |
| 2 | folium: mapa + markers + popups | Mapas Leaflet en notebook. |
| 3 | folium choropleth con GeoJSON | Mapas de calor por país/región. |
| 4 | plotly choropleth y scatter_geo | Cuando ya usas plotly. |
| 5 | Tile providers (OSM, CartoDB) | Estética y licencia. |
| 6 | Cuándo geopandas | Análisis geoespacial real. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Latitud | Grados al norte (+) o al sur (−) del ecuador. |
| Longitud | Grados al este (+) u oeste (−) de Greenwich. |
| Tile | Baldosa de imagen del mapa de fondo. |
| GeoJSON | Archivo de texto con puntos, líneas y polígonos. |
| Choropleth | Mapa que pinta cada región según un valor. |
| ISO-3 | Código de tres letras de un país: `CHL`, `ESP`. |

**Recorrido de la lección:** el problema → las coordenadas → folium → qué número pintar → unir datos y regiones → plotly → práctica.

### 1. El problema y la intuición

Una tabla con ciudades no deja ver que los valores altos están todos en la costa. Un mapa agrega algo que ya entendemos: la cercanía. Pensá en dos hojas transparentes superpuestas: abajo el mapa de fondo, arriba tus datos.

### 2. Dos números y un orden

Santiago de Chile está cerca de latitud `−33.45` y longitud `−70.67`: al sur (negativa) y al oeste (negativa). folium pide `[lat, lng]`; GeoJSON guarda `[lng, lat]`.

![El mismo par de números leído en dos órdenes cae en dos lugares distintos](img/orden-coordenadas.svg)

Un control simple atrapa muchos errores: la latitud nunca supera 90 en valor absoluto. Pero **no** los atrapa todos: `[−70.67, −33.45]` es válido y cae en el mar, frente a la Antártida.

```python
santiago = {"lat": -33.45, "lng": -70.67}
para_folium = [santiago["lat"], santiago["lng"]]
punto_geojson = {"type": "Point", "coordinates": [santiago["lng"], santiago["lat"]]}
print(para_folium)                       # [-33.45, -70.67]
print(punto_geojson["coordinates"])      # [-70.67, -33.45]
```

Usar diccionarios o columnas llamadas `lat` y `lng` es más seguro que listas sin nombre.

### 3. Un mapa con folium

```python
import folium

ciudades = [("Santiago", -33.45, -70.67), ("Valparaíso", -33.05, -71.62),
            ("Concepción", -36.83, -73.05)]
mapa = folium.Map(location=[-35, -71.5], zoom_start=6)   # centro y acercamiento
for nombre, lat, lng in ciudades:
    folium.Marker([lat, lng], tooltip=nombre, popup=f"Ciudad: {nombre}").add_to(mapa)
html = mapa.get_root().render()          # el HTML, en memoria
print("leaflet" in html.lower(), "Santiago" in html)      # True True
```

En Jupyter, escribir `mapa` en la última línea lo muestra; `mapa.save("mapa.html")` lo guarda. El `tooltip` aparece al pasar el cursor y el `popup` al hacer clic. Crear el HTML no requiere conexión, pero **verlo** sí: el navegador descarga las librerías y los tiles. Respetá la atribución del proveedor.

### 4. Qué número pintar

Antes del mapa, la decisión importante. Datos inventados:

| Región | Casos | Habitantes | Casos por 100.000 |
|---|---|---|---|
| Norte | 500 | 1.000.000 | 50 |
| Sur | 200 | 100.000 | 200 |

Por total, Norte parece peor; por tasa, Sur es cuatro veces mayor. Un choropleth de totales suele terminar mostrando dónde vive la gente.

![Barras de casos totales y de tasa por 100.000 habitantes: el orden de las regiones se invierte](img/total-o-tasa.svg)

```python
import pandas as pd

datos = pd.DataFrame({"region": ["Norte", "Sur"], "casos": [500, 200],
                      "habitantes": [1_000_000, 100_000]})
datos["tasa"] = datos["casos"] / datos["habitantes"] * 100_000
print(datos[["region", "tasa"]].to_string(index=False))
```

Además, una región grande llama más la atención aunque tenga poca gente. Considerá acompañar el mapa con barras ordenadas.

### 5. Unir datos con formas

Un choropleth es un *join*: cada fila se une con un polígono mediante una clave. Si la clave no coincide, la región queda sin su dato, muchas veces sin ningún error. Comprobalo antes. Los "países" de abajo son cuadrados ficticios.

```python
def cuadrado(codigo, oeste):
    anillo = [[oeste, 0], [oeste + 10, 0], [oeste + 10, 10], [oeste, 10], [oeste, 0]]
    return {"type": "Feature", "properties": {"codigo": codigo},
            "geometry": {"type": "Polygon", "coordinates": [anillo]}}

formas = {"type": "FeatureCollection",
          "features": [cuadrado("AAA", 0), cuadrado("BBB", 12)]}
valores = pd.DataFrame({"codigo": ["AAA", "BB"], "valor": [50, 200]})   # error a propósito

en_mapa = {f["properties"]["codigo"] for f in formas["features"]}
print(sorted(set(valores["codigo"]) - en_mapa), sorted(en_mapa - set(valores["codigo"])))
valores.loc[1, "codigo"] = "BBB"                      # corregido

mapa = folium.Map(location=[5, 10], zoom_start=4)
folium.Choropleth(geo_data=formas, data=valores, columns=["codigo", "valor"],
                  key_on="feature.properties.codigo", legend_name="Valor").add_to(mapa)
print(len(mapa.get_root().render()) > 0)      # True
```

La primera impresión, `['BB'] ['BBB']`, señala el código sobrante y la forma sin dato.

### 6. Lo mismo con plotly

Plotly Express ya sabe dibujar países, así que con códigos ISO-3 no necesitás un GeoJSON propio. Para otras regiones, sí.

```python
import plotly.express as px

paises = pd.DataFrame({"iso": ["CHL", "ARG", "PER"], "valor": [10, 20, 15]})  # inventado
fig = px.choropleth(paises, locations="iso", color="valor", scope="south america")
print(fig.data[0].type, list(fig.data[0].locations))

puntos = px.scatter_geo(lat=[-33.45], lon=[-70.67])   # argumentos con nombre
print(float(puntos.data[0].lat[0]), float(puntos.data[0].lon[0]))
```

Con `fig.show()` se ve interactivo. Según cómo se muestre o exporte, plotly puede necesitar red para las geometrías.

### Diagnóstico, uso y puente

- **Punto en un lugar absurdo:** revisá orden y signos.
- **Región sin color o ausente:** claves que no coinciden o dato faltante.
- **Casi todo del mismo color:** un valor extremo domina la escala; mirá la distribución.

Usá un mapa cuando la ubicación forma parte de la pregunta; para solo ordenar regiones, las barras ganan. Con esto cerrás el bloque de visualización: en la **clase 043** empezás SQL, para obtener y resumir los datos que después vas a graficar.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿En qué hemisferios está un punto con latitud positiva y longitud negativa?
2. ¿En qué orden escribís las coordenadas de ese punto en GeoJSON?
3. 300 casos en 600.000 habitantes, ¿qué tasa por 100.000 es?
4. ¿Qué revisás si un país aparece sin color?

**Respuestas**

1. Norte y oeste.
2. `[longitud, latitud]`.
3. `50`.
4. Que su código coincida con la clave de las formas y que tenga valor.

### Ideas para llevarte

- Nombrá latitud y longitud; no confíes en el orden.
- Para comparar regiones, preferí tasas.
- Un choropleth es una unión de tablas: validala.
- folium y plotly generan mapas interactivos; el fondo puede depender de la red.

## 📖 Definiciones y características

**Coordenadas geográficas (lat, lng)**
: **Latitud** (-90 a 90): N/S del ecuador. **Longitud** (-180 a 180): E/W de Greenwich. Convención y orden varía: folium `[lat, lng]`, GeoJSON `[lng, lat]` — fuente clásica de bugs.

**folium**
: Wrapper Python de Leaflet.js. Mapas interactivos (zoom, pan, popups) embebidos en notebook como HTML. Ideal para exploración.

**plotly geo**
: Mapas en plotly (scatter_geo, choropleth). Bonitos, interactivos, integran con dashboards Plotly/Dash. Para choropleth de países usa códigos ISO-3.

**Choropleth**
: Mapa de calor por región: color de cada polígono representa un valor (PIB, población, casos). Requiere las formas: un GeoJSON propio o, en plotly, las de países ya incluidas.

**Tile provider**
: Servidor de "baldosas" (imágenes 256×256) que componen el mapa de fondo. OpenStreetMap (default), CartoDB (limpio), Mapbox (premium).

**geopandas**
: Extensión de pandas con geometrías (Shapely). Para **análisis** espacial (intersection, buffer, dissolve), no solo visualizar. Fuera del scope Parte 0.

## 📂 Dataset / recursos

Sintético: lista de ciudades con coords + métrica simulada. GeoJSON de países público desde un CDN para choropleth.

## 🧪 Ejercicios

**1.** **Mapa con markers.** 5 ciudades españolas con marker y popup mostrando nombre + población.

**2.** **Markers coloreados.** Mismo, pero color verde si pop>1M, rojo si <500k.

**3.** **Choropleth folium.** Mapa mundial con un valor sintético por país (ej: PIB).

**4.** **Choropleth plotly.** Lo mismo con `plotly.express.choropleth`.

**5.** **Comparar.** ¿Cuándo folium (mapa físico explorable) vs plotly (integra con dashboard)?

## 📝 Homework verificable

Notebook: (a) mapa folium con 10+ markers + popups + tooltips; (b) choropleth folium de un dataset por país; (c) mismo choropleth con plotly express; (d) reporte 1-párrafo comparando ambos.

**Criterio de aceptación:** Mapas funcionales en notebook; popups muestran info correcta; choropleth con leyenda.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Marcadores aparecen en medio del océano | Invertiste lat/lng. **Fix**: folium espera `[lat, lng]`. Para Madrid: `[40.42, -3.70]` (lat positiva, lng negativa). |
| Mapa folium no se renderiza en VS Code | Algunas extensiones de notebook no muestran HTML inline complejo. **Fix**: `m.save('mapa.html')` y abre en navegador. |
| choropleth plotly sale gris | El código ISO no matchea con el shape. **Fix**: usa ISO-3 (`'ESP'` no `'ES'`). Verifica que los códigos del dataset coinciden con los esperados. |
| Mapa pesa MB y carga lento | Demasiados markers (>1000). **Fix**: usa `MarkerCluster` (`folium.plugins.MarkerCluster`) que agrupa por zoom level. |
| Tiles fallan a cargar | Provider con rate limit (Mapbox sin token, Stamen down). **Fix**: usa `'OpenStreetMap'` o `'CartoDB positron'` que son gratis sin token. |

## ❓ Preguntas frecuentes

**❓ ¿folium o plotly?**

**folium** para exploración interactiva en notebook (mapa real con zoom/pan/popups). **plotly** para integrar en dashboard o cuando ya usas plotly. Ambos producen HTML standalone.

**❓ ¿Cómo encuentro lat/lng de un lugar?**

Click derecho en Google Maps → "¿Qué hay aquí?". O geocodifica con `geopy` (`from geopy.geocoders import Nominatim`).

**❓ ¿GeoJSON dónde lo consigo?**

Para países: [Natural Earth](https://www.naturalearthdata.com/) (público). Para regiones: portal gov del país. Para custom: dibuja en geojson.io.

**❓ ¿Cuándo necesito geopandas?**

Análisis espacial real: "¿cuántos puntos caen en este polígono?", "buffer de 1km alrededor", re-proyección entre CRS. Para solo visualizar puntos en mapa: folium basta.

**❓ ¿Mapas offline?**

Tiles son online por default. Para offline: descarga tiles con `mbtiles`, sirve local con `folium.raster_layers.TileLayer(url='file://...')`. Setup complejo, considera si vale.

## 🔗 Referencias

- [folium docs](https://python-visualization.github.io/folium/)
- [plotly choropleth docs](https://plotly.com/python/choropleth-maps/)
- [Natural Earth GeoJSON](https://datahub.io/core/geo-countries)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-042-visualizacion-geografica-plotly-folium-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-042-visualizacion-geografica-plotly-folium-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 043 — SQL fundamental: SELECT, WHERE, JOIN, GROUP BY, HAVING](../043-sql-fundamental-select-where-join-group-by-having/README.md)
