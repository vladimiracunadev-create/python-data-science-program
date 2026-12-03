# Clase 032 — Pandas: eval y query

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 3** § 3.13 *High-Performance Pandas: eval and query*.
> ⏱️ Duración estimada: **45 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno conozca `df.eval` y `df.query` — herramientas para expresar operaciones y filtros con sintaxis tipo SQL en strings. Útiles para legibilidad en cadenas largas y, en datasets muy grandes, también más rápidos (usan `numexpr`).

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Filtrar** con `df.query("col > 10 and other == 'X'")`.
2. **Calcular columnas nuevas** con `df.eval('z = x + y')` o `df.eval('x * 2')`.
3. **Referenciar variables locales** en query/eval con prefijo `@`: `df.query('x > @threshold')`.
4. **Decidir** cuándo usar query (legibilidad en cadenas largas) vs filtro tradicional (mejor autocompletado IDE).
5. **Saber** que el speedup real solo aparece con datasets >10k filas y expresiones complejas.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | `df.query` — sintaxis tipo SQL | Una sola string en vez de máscara compuesta. |
| 2 | `df.eval` — expresiones aritméticas | Calcula columnas sin temporales. |
| 3 | Variables locales con `@` | Pasar valores del scope. |
| 4 | `numexpr` para speedup | Solo en datasets grandes. |
| 5 | Trade-off: legibilidad vs introspección IDE | Query strings no tienen autocompletado. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Máscara booleana | Una columna de `True` y `False` que dice qué filas conservar. |
| Expresión | Un cálculo escrito, como `precio * cantidad`. |
| `query` | Filtra filas a partir de una condición escrita como texto. |
| `eval` | Calcula una expresión escrita como texto. |
| `@variable` | Dentro del texto, señala una variable de Python. |

**Recorrido de la lección:** el problema → la máscara a mano → `query` → variables → `eval` → rendimiento → seguridad y diagnóstico → práctica.

### 1. El problema y la intuición

Un filtro con varias condiciones se llena de ruido: `df[(df["precio"] > 100) & (df["categoria"] == "A") & (df["cantidad"] < 5)]`. Se repite `df` y hay que cuidar cada paréntesis.

Es la diferencia entre dictarle a alguien cada movimiento y darle una nota con el pedido: «precio mayor a 100 y categoría A». `query` lee esa nota y arma el filtro.

### 2. El mecanismo, a mano

| precio | cantidad | categoria |
|---|---|---|
| 50 | 3 | A |
| 120 | 1 | B |
| 200 | 2 | A |
| 80 | 10 | A |
| 150 | 4 | B |

Para `precio > 100 and categoria == "A"`:

1. `precio > 100` da `False, True, True, False, True`.
2. `categoria == "A"` da `True, False, True, True, False`.
3. `and` exige ambas: `False, False, True, False, False`.

Queda solo la tercera fila.

![Tabla con las dos condiciones evaluadas fila por fila y la única fila que cumple ambas](img/mascara.svg)

### 3. Las dos formas de escribirlo

```python
import pandas as pd

df = pd.DataFrame({
    "precio": [50, 120, 200, 80, 150],
    "cantidad": [3, 1, 2, 10, 4],
    "categoria": ["A", "B", "A", "A", "B"],
})

con_mascara = df[(df["precio"] > 100) & (df["categoria"] == "A")]
con_query = df.query('precio > 100 and categoria == "A"')

print(con_query)
print(con_mascara.equals(con_query))
```

Fijate en las comillas: simples por fuera para el texto completo, dobles por dentro para el valor `"A"`. Sin comillas internas, `A` se buscaría como nombre de columna.

`query` devuelve un DataFrame nuevo y conserva el índice original (aquí, 2). Si una columna tiene espacios, rodeala con acentos graves: `` `precio final` > 100 ``.

### 4. Variables de Python con `@`

```python
tope = 100
categorias = ["A"]

print(df.query("precio > @tope"))
print(df.query("categoria in @categorias and cantidad < 5"))
```

Sin `@`, pandas busca una columna llamada `tope` y, si no la encuentra, lanza `UndefinedVariableError`. La `@` deja claro qué viene de la tabla y qué de tu programa.

No armes la condición pegando textos con valores adentro. Pasar el valor con `@` evita problemas de comillas.

### 5. `eval`: calcular columnas

A mano, los totales de las cinco filas son `150, 120, 400, 800, 600`.

```python
con_total = df.eval("total = precio * cantidad")
print(con_total)
print("total" in df.columns)   # df no cambió

# Varias asignaciones, una por línea; la segunda usa la primera
completo = df.eval("""
total = precio * cantidad
con_impuesto = total * 1.19
""")
print(completo[["total", "con_impuesto"]])
print(completo.query("total > 300")["total"].tolist())
```

El factor 1.19 es solo un ejemplo. Asignar el resultado a una variable nueva suele ser más fácil de seguir que `inplace=True`, porque se ve qué tabla tiene la columna.

### 6. ¿Es más rápido?

![Cuatro etapas de query: texto, interpretación, cálculo y filtrado](img/flujo-query.svg)

Antes de calcular, pandas tiene que interpretar el texto. Si está instalada la librería `numexpr`, puede usarla para cálculos numéricos sobre tablas grandes: procesa por bloques, usa varios núcleos y evita algunos resultados intermedios. Si no está, el cálculo se hace por la vía de Python y no hay que esperar mejora.

La forma de saberlo es medir con tus datos:

```python
import timeit
import numpy as np

rng = np.random.default_rng(0)
grande = pd.DataFrame(rng.random((200_000, 3)), columns=list("abc"))

mascara = lambda: grande[(grande.a > 0.5) & (grande.b < 0.2)]
consulta = lambda: grande.query("a > 0.5 and b < 0.2")
print(mascara().equals(consulta()))

for nombre, funcion in [("máscara", mascara), ("query", consulta)]:
    mejor = min(timeit.repeat(funcion, number=5, repeat=3)) / 5
    print(nombre, f"{mejor * 1000:.2f} ms")
```

Primero comprobá que el resultado sea idéntico; después compará tiempos. Los milisegundos cambian entre máquinas, así que repetí la medición y no saques conclusiones de una sola corrida.

### 7. Seguridad, diagnóstico y qué sigue

**Nunca pases a `query` o `eval` un texto escrito por una persona usuaria.** La documentación de pandas advierte que pueden ejecutar código arbitrario. Para filtros que vienen de afuera, dejá fija la estructura y recibí solo valores, validados, mediante `@`.

1. **¿`UndefinedVariableError`?** Falta `@`, o hay un nombre de columna mal escrito.
2. **¿Error de sintaxis?** Revisá las comillas y los nombres con espacios.
3. **¿La columna no aparece?** `eval` devolvió una copia que no guardaste.
4. **¿Resultado inesperado?** Calculá cada condición por separado y mirá las máscaras.

Usá `query` cuando haga el filtro más legible. Para una condición simple, o cuando necesitás ayuda del editor para detectar errores, la máscara es una buena opción. En la **clase 033** vas a ver Polars, que describe operaciones con expresiones en código en lugar de textos.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Cuántas filas cumplen `cantidad >= 4`?
2. Escribí el filtro de precios menores o iguales que la variable `maximo`.
3. ¿`df.eval("t = precio * 2")` modifica `df`?
4. ¿Qué hacés antes de comparar la velocidad de dos filtros?

**Respuestas**

1. Dos: las de cantidad 10 y 4.
2. `df.query("precio <= @maximo")`.
3. No; devuelve un DataFrame nuevo.
4. Comprobar que devuelven lo mismo.

### Ideas para llevarte

- `query` filtra; `eval` calcula.
- `@` trae variables de Python.
- La legibilidad es el motivo principal; la velocidad se mide.
- Sin `numexpr`, no cuentes con aceleración.
- Nunca evalúes texto de origen no confiable.

## 📖 Definiciones y características

**`df.query()`**
: Filtro como string tipo SQL: `df.query('precio > 100 and categoria == "A"')`. Más legible que máscara booleana compuesta cuando hay >2 condiciones.

**`df.eval()`**
: Evalúa expresiones aritméticas: `df.eval('total = precio * cantidad')`. Con `inplace=True` añade la columna al DF.

**Variables locales (`@var`)**
: Dentro de query/eval, prefijo `@` referencia variables del scope Python: `df.query('x > @threshold')`.

**`numexpr`**
: Motor de cómputo que vectoriza expresiones en C/SIMD. Usado por eval/query bajo el capó cuando los datasets son grandes. Acelera operaciones aritméticas complejas.

**Trade-off legibilidad vs IDE**
: Query strings: más legibles para humanos. Filtros tradicionales: autocomplete del IDE, type checking. Elige según contexto.

## 📂 Dataset / recursos

Sintético: DataFrame grande para benchmark. Sin descarga.

## 🧪 Ejercicios

**1.** **Filter tradicional vs query.** `df[(df.a > 10) & (df.b < 5) & (df.c == 'x')]` vs `df.query('a > 10 and b < 5 and c == "x"')`. Compara legibilidad.

**2.** **Variable local.** `threshold = 100`; filtra con `df.query('precio > @threshold')`.

**3.** **eval para nueva columna.** `df.eval('total = precio * cantidad', inplace=True)`.

**4.** **Benchmark.** Genera df 1M filas. Compara filter tradicional vs query con `%timeit`.

**5.** **eval con `inplace=False`** vs cálculo tradicional `df['total'] = df['precio'] * df['cantidad']` — verifica resultados idénticos.

## 📝 Homework verificable

Notebook con df 100k filas: (a) 3 filtros equivalentes (mask, query, query con @var); (b) eval para crear 2 columnas derivadas; (c) benchmark tradicional vs query en N=100k y N=1M; (d) reporte: cuándo conviene cada uno.

**Criterio de aceptación:** Resultados idénticos entre métodos. Se reportan los tiempos medidos en N=100k y N=1M (sin `numexpr` instalado no esperes speedup).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `UndefinedVariableError: name 'X' is not defined` | Variable Python no prefijada con `@`. **Fix**: `df.query('x > @threshold')` no `df.query('x > threshold')`. |
| Strings dentro de query con comillas dobles dan error | Mezcla de quotes. **Fix**: usa quotes opuestas: `df.query("categoria == 'A'")` o triple-quoted. |
| `df.eval('col_nueva = ...')` no añade la columna | Sin `inplace=True`. **Fix**: `df.eval('col = x*y', inplace=True)` o `df = df.eval('col = x*y')`. |
| query/eval más lento que máscara tradicional en mi caso | Para datasets pequeños (<10k filas), el overhead del parser no compensa. **Fix**: usa máscara tradicional ahí; reserva query/eval para datasets grandes. |
| Funciones custom no funcionan en query | La sintaxis admitida es limitada. **Fix**: calculá antes y pasá el resultado con `@`, o usá una máscara tradicional con la función. |

## ❓ Preguntas frecuentes

**❓ ¿`query` o máscara tradicional?**

**Máscara** para filtros simples (1-2 condiciones) y autocomplete del IDE. **`query`** para filtros largos (4+ condiciones), parametrizables (`@var`), o cuando el lector lo encuentra más claro.

**❓ ¿`eval` y `query` siempre son más rápidos?**

**No** — solo en datasets grandes (>100k) con expresiones complejas. Para pequeños son iguales o ligeramente más lentos.

**❓ ¿Qué operadores acepta query?**

Aritméticos (`+ - * / **`), comparación (`==`, `<`, `>`, `<=`, `>=`, `!=`), boolean (`and`, `or`, `not` o `&`, `|`, `~`), `in`, `not in`. También funciones matemáticas como `sqrt` o `log`.

**❓ ¿`query` reemplaza a SQL en pandas?**

Para filtros, sí (mismo nivel expresivo). Para joins y aggregations, no — usa `merge` y `groupby` clásicos. Para datasets >1GB, considera DuckDB directo.

**❓ ¿Hay `eval` peligroso (security)?**

Sí. La documentación de pandas advierte que `eval` y `query` pueden ejecutar código arbitrario: nunca les pases texto escrito por usuarios.

## 🔗 Referencias

- VanderPlas, **cap. 3** § 3.13.
- [pandas eval/query docs](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/enhancingperf.html)
- [`numexpr` project](https://numexpr.readthedocs.io/)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-032-pandas-eval-y-query-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-032-pandas-eval-y-query-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 033 — Polars: DataFrames modernos](../033-polars-dataframes-modernos/README.md)
