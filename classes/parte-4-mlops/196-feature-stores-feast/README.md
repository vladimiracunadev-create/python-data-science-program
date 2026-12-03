# Clase 196 — Feature stores (Feast)

> Parte: **4 — MLOps** · Fuente: Huyen **cap. 6** + [Feast docs 0.40+](https://docs.feast.dev/). ⏱️ Duración estimada: **70 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Resolver el problema más caro de ML en producción —**training/serving skew**: que las features que ve el modelo en producción sean distintas a las que vio en training— centralizando definiciones de features en un **feature store**. Usar **Feast** para definir entidades + feature views, materializar al **online store** (Redis/SQLite), y servir features con `get_online_features` en <10 ms.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Explicar la diferencia entre **offline store** (parquet/BigQuery, para training) y **online store** (Redis/DynamoDB, para serving low-latency).
- Definir `Entity`, `FeatureView`, `FileSource` y registrar el repo con `feast apply`.
- Generar un **training dataset point-in-time correct** con `get_historical_features` (evita data leakage temporal).
- Materializar features (`feast materialize-incremental`) y consumirlas en serving con `get_online_features`.
- Reconocer cuándo NO usar feature store (ML con <5 features estables, equipo de 1, datos batch puro).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Training/serving skew — el bug más caro de MLOps | Modelo bueno en offline, malo en producción. |
| 2 | Offline vs online store | Latencia distinta, datos idénticos (en teoría). |
| 3 | `Entity` + `FeatureView` + `FileSource` | Modelo de datos de Feast. |
| 4 | Point-in-time joins | Mismo timestamp para feature y label → sin leakage. |
| 5 | `materialize` / `materialize-incremental` | Offline → online en batch programado. |
| 6 | Feast vs construir uno propio | Cuándo justifica la dependencia. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Feature | Dato de entrada del modelo, ya calculado, como "compras en 7 días". |
| Entidad | Sobre quién se calcula: un cliente, un conductor, un producto. |
| Offline store | El historial completo, para entrenar. |
| Online store | El último valor por entidad, para responder rápido. |
| Point-in-time | Tomar el valor que se conocía en ese momento, no el de hoy. |
| TTL | Antigüedad máxima para que un valor se considere vigente. |

**Recorrido de la lección:** el problema → la intuición → el join en el tiempo → materializar → TTL → Feast → práctica.

### 1. El problema

Querés predecir si un conductor aceptará un viaje. Para entrenar unís cada ejemplo con su tasa de aceptación. Si tomás la tasa **actual**, le das al modelo información que no existía cuando ocurrió el ejemplo: la métrica offline sale inflada y en producción cae. Además, si entrenamiento calcula la feature de una forma y el servicio de otra, el modelo recibe datos distintos de los que aprendió.

### 2. La intuición

Un diario archivado: para saber qué se sabía el martes, leés el diario del martes, no el de hoy. El feature store guarda todas las ediciones con su fecha y, aparte, deja sobre el mostrador la última para consultas rápidas.

### 3. El mecanismo paso a paso

Un conductor tiene tres mediciones de `acc_rate`: día 1 → 0.90, día 4 → 0.70, día 8 → 0.40. Hay un ejemplo etiquetado en el día 5.

1. **Filtrar** las mediciones de esa entidad.
2. **Descartar** las posteriores al día 5 (la del día 8).
3. **Tomar la más reciente** de las que quedan: la del día 4, es decir 0.70.
4. **Revisar el TTL:** si es más vieja que el máximo permitido, devolver vacío.

![Línea de tiempo con las mediciones de un conductor y el valor correcto para un ejemplo del día 5](img/point-in-time.svg)

```python
historial = [                       # (conductor, día, acc_rate)
    (1001, 1, 0.90), (1001, 4, 0.70), (1001, 8, 0.40),
    (1002, 2, 0.55),
]

def valor_en(conductor, dia, ttl=None):
    previas = [(d, v) for c, d, v in historial if c == conductor and d <= dia]
    if not previas:
        return None                             # todavía no se conocía
    d, v = max(previas)
    if ttl is not None and dia - d > ttl:
        return None                             # demasiado viejo
    return v

def ultimo_valor(conductor):                    # el join ingenuo
    return max((d, v) for c, d, v in historial if c == conductor)[1]

for conductor, dia in [(1001, 5), (1001, 8), (1002, 1), (1002, 9)]:
    print(conductor, dia, "ingenuo:", ultimo_valor(conductor),
          "correcto:", valor_en(conductor, dia))
```

Para el día 5 el join ingenuo entrega 0.40, un valor que recién existiría tres días después. El correcto es 0.70. Para el conductor 1002 en el día 1 no había nada, y la respuesta honesta es vacío.

Con `pandas`, `merge_asof` hace la misma operación de forma vectorizada:

```python
import pandas as pd

features = pd.DataFrame(historial, columns=["driver_id", "dia", "acc_rate"])
ejemplos = pd.DataFrame({"driver_id": [1001, 1002, 1002], "dia": [5, 1, 9]})
unido = pd.merge_asof(ejemplos.sort_values("dia"), features.sort_values("dia"),
                      on="dia", by="driver_id", direction="backward")
print(unido.to_string(index=False))
```

Ojo con un detalle real: el valor tiene que haber estado **disponible** en ese momento. Si la tasa del día 4 se publica recién el día 5 a la madrugada, la fecha que importa es la de publicación.

### 4. Materializar: llenar el online store

El servicio no debería recorrer el historial en cada pedido. Un proceso programado copia el último valor de cada entidad a un almacén clave-valor.

```python
online = {}

def materializar(hasta):
    for conductor, dia, v in sorted(historial, key=lambda f: f[1]):
        if dia <= hasta:
            online[conductor] = (dia, v)

def servir(conductor, hoy, ttl):
    if conductor not in online:
        return None
    dia, v = online[conductor]
    return v if hoy - dia <= ttl else None

materializar(hasta=5)
print("hoy 9, ttl 7:", servir(1001, 9, 7), "| offline:", valor_en(1001, 9, 7))
materializar(hasta=9)
print("hoy 9, ttl 7:", servir(1001, 9, 7), "| offline:", valor_en(1001, 9, 7))
print("ttl 3 para 1002:", servir(1002, 9, 3))
```

Antes de volver a materializar, el servicio respondía 0.70 mientras el historial ya decía 0.40. Definir la feature una sola vez no alcanza: si la materialización se atrasa, **igual hay skew**. El último caso devuelve vacío porque el dato del conductor 1002 tiene 7 días.

![El historial offline alimenta el entrenamiento y, por materialización, el online store que atiende al servicio](img/offline-online.svg)

### 5. Cómo se ve con Feast

Estos fragmentos no se ejecutan acá porque Feast no está instalado.

```text
conductor = Entity(name="driver", join_keys=["driver_id"])

stats = FeatureView(
    name="driver_hourly_stats",
    entities=[conductor],
    ttl=timedelta(days=7),
    schema=[Field(name="acc_rate", dtype=Float32)],
    source=FileSource(path="data/driver_stats.parquet",
                      timestamp_field="event_timestamp"),
)
```

```text
feast apply
feast materialize-incremental 2026-01-09T00:00:00

store.get_historical_features(entity_df=entity_df,
                              features=["driver_hourly_stats:acc_rate"])
store.get_online_features(features=["driver_hourly_stats:acc_rate"],
                          entity_rows=[{"driver_id": 1001}])
```

### 6. Diagnóstico y cuándo usarlo

1. **Métrica offline sospechosamente alta:** buscá un join sin condición de tiempo.
2. **Muchos vacíos al entrenar:** TTL corto, zonas horarias mezcladas o entidades sin historia.
3. **Online y offline distintos:** revisá cuándo corrió la última materialización.
4. **Vacíos solo en producción:** la entidad es nueva o su valor expiró; definí qué hace el modelo en ese caso.

Conviene cuando varios modelos comparten features y se sirven en línea. Con un solo modelo que puntúa por lotes cada noche, un `merge_asof` bien probado suele bastar.

En la **clase 197** vas a automatizar comprobaciones: un test que compare valores online y offline es un buen candidato.

> **Comprobá que entendiste:** ¿qué garantiza el join point-in-time y qué no?

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Para el conductor 1001 en el día 3, ¿qué valor corresponde?
2. ¿Y en el día 12 con TTL de 3 días?
3. ¿Por qué el join ingenuo infla la métrica offline?
4. ¿Qué store consultás al atender un pedido?

**Respuestas**

1. 0.90, la medición del día 1.
2. Vacío: la última es del día 8 y tiene 4 días.
3. Porque usa datos posteriores al momento de la predicción.
4. El online.

### Ideas para llevarte

- El tiempo es parte de la clave: entidad más momento.
- Nunca uses un valor que todavía no existía.
- El online store es una copia y puede quedar atrasada.
- El TTL convierte un dato viejo en un vacío explícito.
- Un feature store no corrige transformaciones hechas fuera de él.

## 📖 Definiciones y características

- **Feature store**: sistema que (1) define features una vez y las sirve en training + producción con **garantía de equivalencia**, (2) provee **point-in-time correctness** para evitar leakage, (3) baja latencia en serving.
- **Training/serving skew**: la causa #1 de modelos que rinden bien en CV y mal en producción. Surge cuando el pipeline de feature engineering offline y online divergen (lenguajes distintos, librerías distintas, bugs distintos).
- **Offline store**: dónde viven los datos históricos para training. Feast soporta File (parquet local), BigQuery, Snowflake, Redshift, Spark.
- **Online store**: dónde viven los valores actuales para serving low-latency. Soporta SQLite (dev), Redis, DynamoDB, Bigtable, Postgres.
- **Entity**: dimensión de negocio sobre la que se computan features (ej. `user_id`, `driver_id`, `product_sku`). Tiene un nombre y un tipo (`String`, `Int64`).
- **FeatureView**: agrupa features que (1) vienen de la misma fuente y (2) se computan para la misma entidad. Define `ttl` (cuánto vive el feature antes de ser stale).
- **Point-in-time join**: dado `(entity_id, event_timestamp)` para cada fila del training set, Feast devuelve el valor del feature **vigente en ese timestamp** — no el más reciente. Evita meter información del futuro en training.
- **Materialize**: copia features de offline → online. `materialize-incremental` procesa el intervalo de tiempo desde la última materialización.

## 📂 Dataset / recursos

- **Dataset**: drivers de un servicio tipo Uber — `driver_id`, `event_timestamp`, `conv_rate`, `acc_rate`, `avg_daily_trips`. Generado sintéticamente en el notebook.
- **Offline store**: parquet local en `data/`.
- **Online store**: SQLite local en `data/online_store.db`.
- Librerías: `feast>=0.40`, `pandas`, `pyarrow`.

## 🧪 Ejercicios

1. **Setup mínimo**: `feast init driver_repo`. Inspeccioná `feature_store.yaml`, `example_repo.py`. Corré `feast apply` y verificá `feast feature-views list`.
2. **Training dataset histórico**: armá un `entity_df` con `driver_id` y `event_timestamp` para 5 momentos distintos del día. Pedile a Feast el feature `driver_hourly_stats:conv_rate` con `get_historical_features`. Confirmá manualmente que el valor devuelto es el último anterior al timestamp pedido (no el futuro).
3. **Materialización + serving**: `feast materialize-incremental $(date +%Y-%m-%d)`. Después: `store.get_online_features(features=['driver_hourly_stats:conv_rate'], entity_rows=[{'driver_id': 1001}]).to_dict()`. Medí latencia con `%timeit` (debería ser <2 ms).
4. **TTL en acción**: configurá `ttl=timedelta(days=1)`. Materializá datos viejos de 3 días atrás. Pedí features online → debería devolver `None` (porque expiró). Cambiá `ttl=timedelta(days=7)` y reintentá.
5. **Skew check**: comparé el feature offline (parquet) y el online (SQLite) para el mismo `driver_id`. Si difieren después de `materialize`, hay un bug.

## 📝 Homework verificable

Repo Feast con:

1. Una `Entity` `customer_id` y una segunda `merchant_id`.
2. Tres `FeatureView`: `customer_stats` (avg_purchase, n_purchases_7d), `merchant_stats` (avg_rating, n_disputes_30d), `transaction_features` (amount, hour_of_day).
3. Un script `build_training.py` que arma el training set point-in-time correct para una tarea de fraud detection.
4. Un script `serve.py` que, dado un `(customer_id, merchant_id)`, devuelve el vector de features listo para el modelo.
5. README del repo Feast con instrucciones para `feast apply` + `materialize` + `serve`.

**Criterio de aceptación**: el vector de features que devuelve `serve.py` para un `(customer_id, merchant_id, timestamp)` coincide exactamente con la fila correspondiente del training set generado por `build_training.py` (mismo customer/merchant/timestamp).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `get_historical_features` devuelve `NaN` para todos los features | El `event_timestamp` del `entity_df` está fuera del rango de datos en el offline store, o el formato no es `datetime64[ns]`. **Fix**: `entity_df['event_timestamp'] = pd.to_datetime(entity_df['event_timestamp'])`. |
| `get_online_features` devuelve `None` aunque acabo de materializar | TTL expirado, o materializaste hasta `now() - X` y los datos son posteriores. **Fix**: `feast materialize-incremental $(date -u +%Y-%m-%dT%H:%M:%S)`. |
| `feast apply` falla con `No module named example_repo` | El cwd no es el `feature_repo/`. Feast carga el repo desde `feature_store.yaml` relativo al cwd. **Fix**: `cd feature_repo && feast apply`. |
| Training tarda muchísimo con offline=BigQuery | La consulta filtra por tiempo, pero si la tabla no está particionada igual la recorre entera. **Fix**: particionala por la columna de timestamp y acotá el rango y el `ttl`. |
| Mi modelo en producción usa features distintas a training, aunque uso Feast | Probablemente tu pipeline de transformación está *fuera* de Feast. **Fix**: o llevás esa transformación a una `OnDemandFeatureView`, o aceptás que Feast solo cubre features pre-calculadas. |

## ❓ Preguntas frecuentes

**❓ ¿Necesito un feature store?**

No siempre. Si: ≥3 modelos comparten features, equipo ≥5 personas, requerís serving <50 ms, o tenés bug recurrente de training/serving skew → sí. Si: 1 modelo, 1 persona, batch scoring nocturno → es overkill. Empezá sin feature store y migrá cuando duela.

**❓ ¿Feast vs Tecton vs Hopsworks?**

**Feast** es open-source, self-hosted, no cobra. No hace **compute** (vos generás los parquets/tablas). **Tecton** y **Hopsworks** son SaaS managed que incluyen compute (definís transformaciones SQL/Python y ellos las corren). Para empezar: Feast. Para empresas grandes con presupuesto y muchas features: Tecton.

**❓ ¿Feast hace feature engineering?**

No por default. Feast **sirve** features — no las computa. Las **OnDemandFeatureView** (request-time) y las **Stream Feature Views** (con Spark) le agregan compute, pero el patrón principal es: vos generás parquet, Feast lo sirve.

**❓ ¿Por qué point-in-time joins son tan importantes?**

Porque la alternativa naive (`LEFT JOIN ... ON entity_id`) trae el valor **más reciente** del feature — que pudo ocurrir *después* del label. Ejemplo: predecís churn del usuario X el 1 de marzo, pero la feature `n_logins_7d` la tomás de hoy → metés información del futuro en training, y el modelo "predice" perfecto en CV y rompe en prod.

**❓ ¿SQLite online store sirve para producción?**

No: 1 escritor, no es multi-host. Para producción usá Redis (más común), DynamoDB (si ya estás en AWS), o Bigtable (si estás en GCP). SQLite es para desarrollo local y tests.

**❓ ¿Cómo testear que no hay skew?**

Job de comparación periódica: tomar N entities random, computar features offline (mismo código que el training) y online (vía Feast), assertear igualdad con tolerancia. Si falla → alerta. Es el equivalente de "smoke test" para feature stores.

## 🔗 Referencias

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 6** — sección *Feature Engineering* y *Feature Store*.
- [Feast docs](https://docs.feast.dev/) — empezar por *Quickstart*.
- [*Point-in-time joins explained* (Feast blog)](https://feast.dev/blog/feature-stores-and-point-in-time-correctness/) — el por qué con ejemplos.
- [Tecton vs Feast (2024 comparison)](https://www.tecton.ai/blog/feast-vs-tecton/) — vendor-biased, leer con criterio.
- *MLOps at Reasonable Scale* (Tagliabue, 2022) — cuándo NO usar feature store.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-196-feature-stores-feast-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-196-feature-stores-feast-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 197 — CI/CD para ML con GitHub Actions](../197-ci-cd-para-ml-con-github-actions/README.md)
