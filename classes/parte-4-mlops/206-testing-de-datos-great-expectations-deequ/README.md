# Clase 206 — Testing de datos: Great Expectations, Deequ

> Parte: **4 — MLOps** · Fuente: Huyen **cap. 4** + [Great Expectations docs (1.x)](https://docs.greatexpectations.io/) + [Deequ paper](https://www.amazon.science/publications/automating-large-scale-data-quality-verification). ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Aplicar **testing como código** a los datos: definir "expectations" (assertions sobre el dataset) y validarlas en cada corrida del pipeline. Detectar **schema drift**, **outliers extremos**, **nulos inesperados** antes de que lleguen al entrenamiento o a la predicción. Bug típico: no es que el modelo se rompe — es que la data está rota y nadie se entera.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Definir un **Expectation Suite** con Great Expectations 1.x: schema, ranges, uniqueness, null rates, regex.
- Generar un **Data Docs HTML** que documenta el dataset + resultados de validación (auditoría para regulador).
- Integrar GE en un pipeline DVC/Airflow: si validación falla, abortar el pipeline.
- Usar **Deequ** (Scala/Python via PyDeequ) para datasets grandes en Spark.
- Diferenciar **data tests** (sobre el dataset) de **unit tests** (sobre el código) — son ortogonales.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Por qué unit tests no alcanzan en data pipelines | El código está OK; la data llega rota. |
| 2 | Expectation Suite: schema + business rules | Catalogar lo que es "data correcta" en este contexto. |
| 3 | Profiling automático | Un perfil del data actual sirve de borrador para la suite. |
| 4 | Data Docs: docs ejecutables | Auditoría + onboarding sin esfuerzo extra. |
| 5 | Checkpoints e integración con pipelines | El gate que aborta el flow si la data está rota. |
| 6 | Deequ para Spark scale | Cuando el dataset no entra en pandas. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Expectativa | Una afirmación comprobable sobre los datos. |
| Suite | El conjunto de expectativas de un dataset. |
| Lote | Los datos concretos que se validan en una corrida. |
| Severidad | Si una falla frena el proceso o solo avisa. |
| Gate | El punto del pipeline que deja pasar o corta. |

**Recorrido de la lección:** el problema → a mano → una suite mínima → romperla a propósito → Great Expectations y Deequ → diagnóstico → práctica.

### El problema

El código puede estar perfecto y los datos llegar rotos: una columna cambia de metros a centímetros, un formulario deja de enviar un campo, una carga se ejecuta dos veces. El modelo acepta los números y responde igual.

Es el control de recepción de una cocina: antes de cocinar se revisa que llegó lo pedido, en buen estado y en la cantidad esperada.

![Gate de validación entre la ingesta y el entrenamiento, con cuarentena para lotes rechazados](img/gate.svg)

### A mano

| `id` | `edad` | `pais` |
|---|---|---|
| 1 | 34 | AR |
| 2 | vacío | CL |
| 2 | 210 | XX |

Cuatro reglas: `id` único, `edad` sin nulos, `edad` entre 0 y 120 (sobre los no nulos) y `pais` en `{AR, BR, CL}`. Las cuatro fallan. Cada resultado conviene que informe **cuántas filas** fallan: en el rango de edad es una de dos, porque al nulo lo juzga otra regla.

### Una suite mínima

El contrato se escribe una vez y se ejecuta sobre cada lote.

```python
import numpy as np
import pandas as pd

def validar(df):
    if list(df.columns) != ["id", "edad", "ingreso"]:
        return {"columnas": (False, "critica")}   # sin esquema no se puede seguir
    return {
        "columnas": (True, "critica"),
        "filas": (900 <= len(df) <= 1100, "critica"),
        "id único": (df["id"].is_unique, "critica"),
        "edad nulos": (df["edad"].isna().mean() <= 0.01, "critica"),
        "edad rango": (df["edad"].dropna().between(0, 120).all(), "critica"),
        "ingreso >= 0": ((df["ingreso"].dropna() >= 0).all(), "critica"),
        "mediana ingreso": (800 <= df["ingreso"].median() <= 1200, "aviso"),
    }

def gate(df):
    fallas = {k: sev for k, (ok, sev) in validar(df).items() if not ok}
    return "critica" not in fallas.values(), list(fallas)

rng = np.random.default_rng(3)
bueno = pd.DataFrame({"id": np.arange(1000),
                      "edad": rng.integers(18, 80, 1000).astype(float),
                      "ingreso": rng.normal(1000, 100, 1000)})
print(gate(bueno))
```

El gate devuelve dos cosas: si el lote pasa y qué reglas fallaron, incluidas las que solo avisan. Ahora se **rompen los datos a propósito**. Un test que nunca viste fallar no demostró nada.

```python
nulos = bueno.copy()
nulos.loc[:49, "edad"] = np.nan                      # 5% de nulos
roto = {
    "nulos": nulos,
    "carga doble": pd.concat([bueno, bueno]),
    "columna renombrada": bueno.rename(columns={"edad": "age"}),
    "ingreso x100": bueno.assign(ingreso=bueno["ingreso"] * 100),
    "edad mezclada": bueno.assign(edad=rng.permutation(bueno["edad"].to_numpy())),
}
for nombre, df in roto.items():
    pasa, fallas = gate(df)
    print(f"{nombre:19} pasa={pasa} fallas={fallas}")
```

![Matriz de qué expectativas detectan cada tipo de dato roto](img/matriz.svg)

Dos resultados importan:

- **Ingreso multiplicado por 100** pasa el gate: solo dispara un aviso. Si es un error de unidades, la severidad está mal elegida.
- **Edades mezcladas entre filas** pasan sin ninguna falla. Cada columna se ve normal, pero la relación entre columnas se destruyó.

Una suite verde significa "cumple lo que pregunté", no "los datos son correctos".

### De dónde salen los umbrales

Del dominio primero (una edad negativa es imposible) y del historial después (cuántas filas llegan normalmente). Copiar el mínimo y el máximo de una muestra produce falsas alarmas apenas aparece un valor legítimo nuevo. En el pipeline, un lote rechazado va a cuarentena y la tarea termina con error; no se corrige en silencio.

### Great Expectations y Deequ

No están instalados; el esquema siguiente usa la API 1.x y no se ejecutó. La versión 1.x se maneja desde Python: los comandos `gx ...` de versiones anteriores ya no existen.

```text
import great_expectations as gx

context = gx.get_context(mode="file")
asset = context.data_sources.add_pandas("origen").add_dataframe_asset(name="clientes")
lote = asset.add_batch_definition_whole_dataframe("todo")

suite = context.suites.add(gx.ExpectationSuite(name="contrato"))
suite.add_expectation(gx.expectations.ExpectColumnValuesToNotBeNull(column="id"))
suite.add_expectation(gx.expectations.ExpectColumnValuesToBeBetween(
    column="edad", min_value=0, max_value=120))

validacion = context.validation_definitions.add(
    gx.ValidationDefinition(name="v", data=lote, suite=suite))
checkpoint = context.checkpoints.add(
    gx.Checkpoint(name="gate", validation_definitions=[validacion]))
resultado = checkpoint.run(batch_parameters={"dataframe": df})
if not resultado.success:
    raise SystemExit("lote rechazado")
```

Deequ expresa la misma idea sobre Spark, útil cuando los datos no entran en una máquina. En Scala:

```text
Check(CheckLevel.Error, "contrato").isComplete("id").isUnique("id").isNonNegative("ingreso")
```

### Diagnóstico, cuándo usarlo y qué sigue

- **Falla todos los días:** la regla no refleja el negocio, o nadie atiende el origen.
- **Nunca falla:** probala con datos rotos.
- **No sabés qué filas fallaron:** guardá conteos y ejemplos, cuidando los datos personales.

No hace falta una plataforma para un script chico: unas pocas verificaciones explícitas alcanzan. En la **clase 207** aplicamos la misma disciplina al comportamiento del modelo.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Llega el mismo lote dos veces pegado. ¿Qué reglas lo detectan?
2. ¿Un nulo cuenta como "fuera de rango" en esta suite?
3. Cambió el nombre de una columna: ¿aviso o crítico?
4. ¿Por qué pasa el lote con edades mezcladas?

**Respuestas**

1. La cantidad de filas y la unicidad de `id`.
2. No: se descartan antes; los nulos tienen su propia regla.
3. Crítico: todo lo que sigue depende del esquema.
4. Todas las reglas miran las columnas por separado.

### Ideas para llevarte

- Los datos necesitan un contrato versionado.
- Probá los tests contra datos rotos.
- Separá lo que frena de lo que avisa.
- Validar la forma no reemplaza monitorear drift (clase 202).

## 📖 Definiciones y características

- **Expectation**: assertion sobre los datos. Ej: `expect_column_values_to_not_be_null('user_id')`, `expect_column_values_to_be_between('age', 0, 120)`, `expect_column_distinct_values_to_be_in_set('country', ['AR', 'BR', 'CL'])`.
- **Expectation Suite**: colección de expectations versionada (YAML/JSON).
- **Validation**: ejecutar el suite contra un batch real → result con `success: true/false` por expectation.
- **Checkpoint**: configuración que une `data + suite + acción` (postear a Slack, abortar pipeline, generar docs).
- **Data Docs**: HTML auto-generado que muestra: schema, ejemplos, resultados de validación, evolución.
- **Profiling**: inspeccionar el dataset para proponer expectations iniciales. El `UserConfigurableProfiler` era de GE 0.x y no está en 1.x. Siempre revisar a mano.
- **Deequ**: librería de Amazon (Scala, también PyDeequ para Python) que hace lo mismo pero sobre Spark. Diseñada para TB.
- **Pandera**: alternativa Python-first, integrada con pandas/polars DataFrames con sintaxis decorator.

## 📂 Dataset / recursos

- **Dataset**: California Housing (sin shift) como reference, después con shift sintético para ver fallas.
- Librerías: `great-expectations>=1.0`, opcional `pandera`, `pydeequ`.

## 🧪 Ejercicios

1. **Bootstrap de un suite**: `gx.get_context(mode="file")` para crear el proyecto y `context.data_sources.add_pandas(...)` para el CSV (GE 1.x ya no trae CLI `gx`). Perfilá el dataset con pandas (`describe`, nulos) y escribí a mano una suite inicial.
2. **Custom expectations**: agregá: `expect_column_values_to_be_between('MedInc', 0, 20)`, `expect_table_row_count_to_be_between(1000, 100000)`, `expect_column_pair_values_A_to_be_greater_than_B('AveRooms', 'AveBedrms')` (más rooms que bedrooms).
3. **Checkpoint**: configurá un checkpoint que (a) corre el suite, (b) si falla, abre un Slack alert. Corré con `checkpoint.run()`.
4. **Data Docs**: `context.build_data_docs()`. Abrí el HTML. Mostrá a un PM/regulador hipotético: la suite + el último validation result.
5. **Pandera alternative**: el mismo schema con `pandera`: `class HousingSchema(pa.DataFrameModel): MedInc: Series[float] = pa.Field(in_range={"min_value": 0, "max_value": 20})`. Compará verbosidad y velocidad.

## 📝 Homework verificable

Pipeline ML con:

1. Expectation Suite Great Expectations versionada en git (YAML/JSON).
2. Checkpoint que se corre como step del pipeline DVC o Airflow (Clase 203) antes del training.
3. Data Docs HTML buildeado en CI y publicado a GitHub Pages.
4. Slack alert (con webhook stub si no tenés real) cuando una expectation falla.
5. Demonstración de un dataset alterado (NaN inyectados, outliers, schema cambiado) que el pipeline detecta y aborta, sin que el modelo se entrene con data sucia.

**Criterio de aceptación**: el pipeline corre clean con data buena. Inyectando NaN en `MedInc`: el checkpoint falla, el pipeline aborta, el Slack alerta dispara, el modelo NO se re-entrena con data corrupta.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `gx: command not found` al seguir tutoriales viejos | GE 1.x eliminó la CLI. **Fix**: usá la API Python, con `great-expectations` instalado en el mismo venv que corre el pipeline. |
| `expect_column_values_to_be_in_set` falla porque hay valores válidos nuevos | Tu suite quedó vieja. **Fix**: actualizar el suite con nuevos valores legítimos, o cambiar a `expect_column_values_to_be_of_type`. |
| Validation pasa pero el modelo igual rinde mal | Validación de **forma** ≠ validación de **distribución**. Las expectations chequean schema; el drift (Clase 202) chequea distribución. Son complementarias. |
| Profiler genera 200 expectations, todas se vuelven flaky | El profiler es muy permisivo. **Fix**: empezar con un suite mínimo (5-10 expectations críticas) y agregar a demanda. |
| El Data Docs no muestra el último validation | `data_docs` no se rebuildeó. **Fix**: agregar `UpdateDataDocsAction` a las actions del checkpoint. |
| Performance lento en 10M filas | GE sobre pandas escanea todo. **Fix**: para volumen grande, usar PyDeequ (Spark) o muestrear (`expectations` sobre `sample_n=100k`). |

## ❓ Preguntas frecuentes

**❓ ¿Great Expectations, Pandera o Deequ?**

- **GE**: más completo (Data Docs, suite versioning, plugin ecosystem), pero verboso.
- **Pandera**: Python-first, sintaxis decorator, mejor DX para devs. No tiene Data Docs.
- **Deequ / PyDeequ**: para Spark, datasets grandes.

Para equipos chicos en pandas: Pandera. Para empresas con auditoría: GE. Para Spark: Deequ.

**❓ ¿Cuándo data testing vs schema validation (Pydantic)?**

- **Pydantic / `dataclasses`**: validación por fila / record (en API requests). Rápido, in-process.
- **GE / Pandera**: validación por dataset (batch). Tests sobre agregados (medias, conteos), no solo schema.

Son complementarios: API valida cada request con Pydantic; pipeline batch valida cada slice con GE.

**❓ ¿Cómo manejo expectations que cambian con el tiempo (estacionalidad)?**

(1) Expectations relativas: "row count entre `last_week × 0.8` y `last_week × 1.2`". (2) Múltiples suites por época. (3) Marcar la expectation como `warning` (no aborta) y revisar manualmente.

**❓ ¿GE rompe mi pipeline cada deploy?**

Sí, si tu suite es muy estricto y la data cambia legítimamente. **Fix**: separar expectations **críticas** (abortan: PII no debe ser null, schema no debe cambiar) de **alertas** (warning, no abortan: distribución shift).

**❓ ¿Versionar el Expectation Suite en git?**

Sí siempre. Cambios al suite van por PR como cambios de código — review, CI, merge. El suite es contrato de datos = parte del contrato del producto.

**❓ ¿Y datos de producción real-time (streaming)?**

GE no es ideal para streaming. Alternativas: **Apache Griffin**, validations custom en el consumer Kafka, o aceptar que el testing es batch (validar cada 1 h sobre el último window).

## 🔗 Referencias

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 4** — *Training Data*.
- [Great Expectations docs](https://docs.greatexpectations.io/docs/) — 1.x es la versión actual (rompió compat con 0.x).
- [Pandera docs](https://pandera.readthedocs.io/) — schema validation for pandas/polars.
- [PyDeequ](https://github.com/awslabs/python-deequ) — Spark-scale data testing.
- Schelter et al. *Automating large-scale data quality verification* (VLDB 2018) — paper de Deequ.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-206-testing-de-datos-great-expectations-deequ-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-206-testing-de-datos-great-expectations-deequ-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 207 — Testing de modelos: invariance, behavioral tests](../207-testing-de-modelos-invariance-behavioral-tests/README.md)
