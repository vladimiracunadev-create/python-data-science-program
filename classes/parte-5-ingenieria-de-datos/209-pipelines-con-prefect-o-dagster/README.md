# Clase 209 — Pipelines con Prefect o Dagster

> Parte: **5 — Ingeniería de Datos** · Fuente: [Prefect 3 docs](https://docs.prefect.io/) + [Dagster docs](https://docs.dagster.io/) + Reis & Housley **cap. 8**. ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Construir el mismo pipeline de Clase 208 con **Prefect 3** (API Python moderna, hybrid execution) y con **Dagster** (asset-oriented, mejor lineage). Entender qué problemas resuelven mejor que Airflow y cuándo elegir cada uno.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Escribir un flow Prefect con `@flow`/`@task`, deployments, work pools y workers.
- Definir **assets** Dagster (`@asset`) y entender la diferencia entre "task-oriented" (Airflow/Prefect) y "asset-oriented" (Dagster).
- Configurar **hybrid execution** Prefect: control plane en cloud, workers en tu infra (sin enviar data sensible).
- Usar **Dagster's UI** para ver lineage automático: qué asset depende de qué, cuándo se materializó cada uno.
- Decidir Airflow vs Prefect vs Dagster según contexto (equipo, escala, tipo de pipeline).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Prefect 3: flows, tasks, deployments | Reemplaza DAGs con código Python idiomático. |
| 2 | Work pools + workers | Hybrid execution: control en cloud, compute donde quieras. |
| 3 | Dagster: asset-oriented vs task-oriented | Lineage automático, mejor para data products. |
| 4 | Software-defined assets (SDA) | Cada asset es código + metadata + checks. |
| 5 | Scheduling: cron, interval, event-driven | Las 3 formas de disparar. |
| 6 | Cuándo migrar de Airflow | Costo de migración vs beneficio. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Flow (Prefect) | Una función Python que coordina tareas. |
| Task | Un paso con sus propios reintentos y caché. |
| Asset (Dagster) | Un dato persistente que querés tener actualizado: tabla, archivo, modelo. |
| Materializar | Ejecutar el código que produce un asset. |
| Desactualizado | El asset se calculó con una versión vieja de sus entradas o de su código. |

**Recorrido de la lección:** el problema → pensar en tareas o en datos → un mini orquestador de assets → caché → el código real → cómo elegir.

### 1. El problema

En la clase 208 el grafo describe **pasos**. Pero quien usa el resultado no pregunta «¿corrió la tarea 3?», sino «¿está al día la tabla de promedios?, ¿de qué depende?». Si cambia una fórmula, ¿qué hay que recalcular y qué puede quedarse como está?

### 2. La intuición

Una lista de tareas es una receta: «picar, freír, servir». Un grafo de assets es la despensa etiquetada: «la salsa se hizo con estos tomates; si cambian los tomates, la salsa quedó vieja». La primera dice qué hacer; la segunda, qué tenés y si sigue sirviendo.

![Comparación entre un grafo de tareas con verbos y un grafo de assets con datos](img/tareas-assets.svg)

### 3. El mecanismo paso a paso

Cada asset recuerda una **huella** de lo que usó para calcularse: su versión de código más las huellas de sus entradas. Si la huella que tendría hoy difiere de la guardada, está desactualizado. Con tres assets en cadena `precios → promedio → reporte`:

1. Al principio ninguno está materializado: los tres están pendientes.
2. Materializás todo: los tres quedan al día.
3. Cambiás el código de `promedio`: queda desactualizado él, y también `reporte`, porque depende de él. `precios` sigue al día.
4. Recalculás solo esos dos.

![Estado de tres assets antes y después de cambiar el código del asset del medio](img/desactualizados.svg)

Los nombres de las dependencias salen de los parámetros de la función, la misma idea que usa Dagster:

```python
import hashlib
import inspect

assets, guardado = {}, {}          # definiciones y (huella, valor) materializados

def asset(version):
    def registrar(funcion):
        deps = list(inspect.signature(funcion).parameters)
        assets.update({funcion.__name__: (funcion, deps, version)})
        return funcion
    return registrar

def huella(nombre):
    funcion, deps, version = assets.get(nombre)
    texto = nombre + version + "".join(huella(d) for d in deps)
    return hashlib.sha256(texto.encode()).hexdigest()

def pendientes():
    return [n for n in assets if guardado.get(n, ("",))[0] != huella(n)]

def materializar():
    hechos = []
    for nombre in pendientes():                 # definidos en orden de dependencia
        funcion, deps, _ = assets.get(nombre)
        entradas = [guardado.get(d)[1] for d in deps]
        guardado.update({nombre: (huella(nombre), funcion(*entradas))})
        hechos.append(nombre)
    return hechos

@asset("v1")
def precios():
    return [100, 110, 90, 120]

@asset("v1")
def promedio(precios):                          # el parámetro declara la dependencia
    return sum(precios) / len(precios)

@asset("v1")
def reporte(promedio):
    return f"promedio: {promedio:.1f}"

print(materializar())
print(materializar())
print(guardado.get("reporte")[1])
```

La primera llamada materializa los tres; la segunda no hace nada porque nada cambió. El reporte dice `promedio: 105.0`. Ahora cambiamos la regla del promedio para ignorar el mínimo y el máximo:

```python
@asset("v2")
def promedio(precios):
    centrales = sorted(precios)[1:-1]
    return sum(centrales) / len(centrales)

print(pendientes())
print(materializar())
print(guardado.get("reporte")[1])
```

Quedan pendientes `promedio` y `reporte`, no `precios`. El nuevo valor también es 105.0, porque en estos datos los dos cálculos coinciden: **desactualizado** significa «calculado con otra definición», no «el número es distinto».

Es una versión de juguete. En Dagster podés declarar la versión de cada asset con `code_version`, y la interfaz marca lo que quedó sin sincronizar.

### 4. La otra pieza: caché de tareas

Prefect pone el foco en el flow, y puede evitar trabajo repetido guardando el resultado de una task según sus entradas:

```python
from functools import lru_cache

llamadas = []

@lru_cache(maxsize=None)            # clave: los argumentos
def descargar(dia):
    llamadas.append(dia)
    return len(dia)

for dia in ["lunes", "martes", "lunes", "lunes"]:
    descargar(dia)
print(len(llamadas), llamadas)
```

Cuatro pedidos, **2** ejecuciones reales. La trampa: si la fuente cambió y los argumentos no, la caché devuelve el dato viejo. En Prefect se define una política de caché y una expiración.

### 5. El código real

Ni Prefect ni Dagster están instalados aquí, así que estos bloques no se ejecutan:

```text
# Prefect 3
from prefect import flow, task

@task(retries=3)
def extract():
    return [100, 110, 90, 120]

@flow
def btc_pipeline():
    datos = extract()
    print(sum(datos) / len(datos))

btc_pipeline.serve(name="btc-hourly", cron="0 * * * *")
```

```text
# Dagster
import dagster as dg

@dg.asset
def btc_price():
    return [100, 110, 90, 120]

@dg.asset(code_version="1", automation_condition=dg.AutomationCondition.eager())
def daily_avg(btc_price):
    return sum(btc_price) / len(btc_price)

defs = dg.Definitions(assets=[btc_price, daily_avg])
```

`AutomationCondition` reemplaza a `AutoMaterializePolicy`, que está en desuso. En Prefect 3 tampoco quedan «agents»: se usa `prefect worker start --pool <nombre-del-pool>`.

### Diagnóstico y cómo elegir

1. **El deployment no corre:** no hay worker escuchando ese pool, o el proceso de `serve` se cerró.
2. **Un asset sigue viejo:** nadie lo materializa ni tiene condición de automatización.
3. **Resultado viejo aunque corrió:** revisá la caché.

Elegí **Prefect** si querés envolver código Python existente con poca ceremonia y flujos dinámicos. Elegí **Dagster** si el centro de tu trabajo son tablas y modelos con linaje. Quedate con **Airflow** si ya funciona, tu equipo lo conoce y dependés de sus integraciones; Airflow también incorporó assets, así que la frontera es menos nítida que hace unos años. Con dos scripts, ninguno es imprescindible.

En la **clase 210** pasamos de coordinar el trabajo a ejecutar el trabajo pesado con PySpark.

### Practicá antes de los ejercicios

1. ¿Qué pregunta contesta mejor un grafo de assets que uno de tareas?
2. Si cambia `precios`, ¿qué queda desactualizado?
3. ¿Cuándo es peligrosa una caché por argumentos?
4. ¿Dónde se ejecuta el cómputo en el modelo híbrido de Prefect?

**Respuestas**

1. Qué datos están al día y de qué dependen.
2. Los tres: él y todo lo que está aguas abajo.
3. Cuando el resultado depende de algo que no figura en los argumentos, como el contenido de una API.
4. En los workers de tu infraestructura; el servidor coordina.

### Ideas para llevarte

- Las tareas describen acciones; los assets, datos que deben existir.
- Un cambio invalida lo que está aguas abajo, no lo de arriba.
- La caché ahorra trabajo y puede esconder datos viejos.
- La migración se justifica por un dolor concreto, no por moda.

## 📖 Definiciones y características

- **Prefect Flow**: equivalente al DAG. Decorador `@flow`. Puede invocar tasks (`@task`) y sub-flows.
- **Prefect Task**: unidad de trabajo. Tiene retries, cache, timeout configurables. Diferente a Airflow: las tasks pueden tener loops/condicionales sin XCom hackery.
- **Deployment**: la receta de "cómo y cuándo correr este flow" (schedule, parameters, infra). Prefect 3 los empaqueta como código (`flow.deploy(...)`).
- **Work pool**: cola lógica donde los deployments mandan runs. Los **workers** la consumen.
- **Worker**: proceso que corre los runs. Puede vivir en tu laptop, K8s, ECS, etc. **Cloud variant**: control plane managed; workers tuyos (hybrid).
- **Dagster Asset**: objeto persistente versionado (una tabla, un modelo, un dashboard). Definido con `@asset`. Las dependencias entre assets se infieren del código.
- **Op** (Dagster): equivalente más cercano a "task" — unidad atómica. Los assets generalmente componen ops.
- **Materializar**: ejecutar el código que produce el asset (re-genera el output). Dagster trackea cuándo se materializó cada asset por última vez.
- **Sensor** (Dagster/Prefect): trigger basado en eventos (nuevo archivo, mensaje en queue) en vez de schedule.

## 📂 Dataset / recursos

- Mismo pipeline de Clase 208 (BTC price), implementado dos veces.
- Librerías: `prefect>=3`, `dagster>=1.7`, `duckdb`, `pandas`, `requests`.

## 🧪 Ejercicios

1. **Prefect flow**: copiá la lógica del DAG Airflow al patrón Prefect: `@flow def btc_pipeline(): notify(transform(load(extract())))`. Corré `python btc.py` directo (no necesita scheduler).
2. **Deployment Prefect**: `flow.serve(name="btc-hourly", cron="0 * * * *")`. Dejá corriendo, observá ejecuciones programadas en `localhost:4200`.
3. **Dagster assets**: convertí las funciones a `@asset def btc_price()`, `@asset def daily_avg(btc_price)`. Dagster infiere `daily_avg` depende de `btc_price`. UI muestra el grafo.
4. **Materializar**: en Dagster UI, click "Materialize" sobre `btc_price`. Solo se ejecuta ese asset; `daily_avg` queda "stale" hasta que se materialice también.
5. **Comparativa**: mismo pipeline en Airflow + Prefect + Dagster. Compará LOC, claridad, UI, velocidad de feedback dev.

## 📝 Homework verificable

Repo con el **mismo** pipeline implementado en los 3 frameworks:

1. `airflow/dags/btc.py` (de Clase 208).
2. `prefect/btc.py` con `@flow`/`@task` y deployment programado.
3. `dagster/btc.py` con `@asset` definitions y un `Definitions` object.
4. README comparativo: LOC, complejidad de setup, calidad de UI, lineage support, cuándo elegir cada uno.
5. Bonus: GitHub Actions que corre los 3 en CI y verifica que producen el mismo output.

**Criterio de aceptación**: los 3 pipelines producen idénticos resultados sobre el mismo input; el README compara honestamente fortalezas/debilidades.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `prefect server start` falla | Otro proceso en `:4200`. **Fix**: `--port 4201`. |
| Deployment no se ejecuta automáticamente | Workers no están corriendo o pool mal configurado. **Fix**: `prefect worker start --pool <nombre-del-pool>`. |
| Dagster asset materialization "stale" pero no se actualiza | Auto-materialization no está habilitada. **Fix**: agregar `automation_condition=AutomationCondition.eager()` al asset (reemplaza a `AutoMaterializePolicy`). |
| Re-import circular entre `@asset`s | Dagster intenta resolver dependencias en import. **Fix**: definir todos los assets en un solo módulo o usar `SourceAsset` para externos. |
| Performance lento en Prefect con muchas tasks | El backend default está en SQLite. **Fix**: para >1000 tasks/run usar Postgres backend. |
| Mixed Airflow + Prefect + Dagster en el mismo repo causa import conflicts | Cada uno tiene su propio ecosistema. **Fix**: separar en repos o usar venvs distintos. |

## ❓ Preguntas frecuentes

**❓ Airflow vs Prefect vs Dagster en una frase**

- **Airflow**: el camión de carga industrial — feo pero llega.
- **Prefect**: el Tesla — UI moderna, código limpio, hybrid execution.
- **Dagster**: la BMW — lineage hermoso, ideal cuando pensás en data products.

**❓ ¿Vale la pena migrar desde Airflow?**

Calcular: (costo de migrar N DAGs) vs (ahorro mensual en mantenimiento + horas dev). Si Airflow funciona y nadie está sufriendo: no. Si nuevos pipelines: empezar con Prefect/Dagster, dejar los viejos donde están.

**❓ ¿Prefect Cloud o self-hosted?**

Cloud: control plane managed, free tier generoso, hybrid execution (workers tuyos). Self-hosted: `prefect server start` corre todo local — para dev. Para prod: Cloud es mucho más práctico.

**❓ ¿Dagster's asset model es overkill para pipelines simples?**

Para 3-5 tareas en cascada: sí, Prefect es más simple. Para data warehouse con 100+ tablas modeladas: Dagster brilla (lineage, freshness, partition awareness).

**❓ ¿Cómo manejo secrets en Prefect/Dagster?**

- **Prefect**: `Secret.load("my-key").get()` desde blocks (cifrados en backend).
- **Dagster**: `EnvVar("MY_SECRET")` o resources con `ConfigurableResource`.

Ambos integran con AWS Secrets Manager / GCP Secret Manager / Vault.

**❓ ¿Puedo usar Dagster con dbt?**

Sí — `dagster-dbt` carga modelos dbt como assets Dagster automático. Lineage atraviesa Python → dbt → SQL → tablas. Es el sweet spot del stack moderno.

## 🔗 Referencias

- [Prefect 3 docs](https://docs.prefect.io/) — empezar por *Quickstart*.
- [Dagster docs](https://docs.dagster.io/) — *Concepts → Assets*.
- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 8**.
- [*Prefect vs Airflow* (Prefect, 2024)](https://www.prefect.io/blog/airflow-vs-prefect) — sesgado pero útil.
- [`dagster-dbt` integration](https://docs.dagster.io/integrations/dbt) — el combo más usado.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-209-pipelines-con-prefect-o-dagster-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-209-pipelines-con-prefect-o-dagster-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 210 — PySpark para datasets grandes](../210-pyspark-para-datasets-grandes/README.md)
