# Clase 024 — Pandas: operaciones y alineación

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 3** § 3.4 *Operating on Data in Pandas*.
> ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno entienda cómo pandas **alinea automáticamente por index** en operaciones entre Series/DataFrames, cómo manejar NaN resultantes, y use `apply`/`map` para transformaciones custom (con consciencia de cuándo es lento).

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Predecir** el resultado de operar dos Series/DataFrames con indexes parcialmente distintos.
2. **Usar `fill_value`** en operaciones para no propagar NaN: `s1.add(s2, fill_value=0)`.
3. **Aplicar funciones** con `apply` (lento, flexible), `map` (Series), `applymap` / `df.map` (elementwise).
4. **Vectorizar** transformaciones cuando se puede en vez de `apply` (10–100× más rápido).
5. **Usar ufuncs NumPy** sobre Series — pandas las soporta directamente y preserva el index.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Alineación automática por index | Producto, suma, todo — pandas alinea, no asume orden. |
| 2 | `fill_value` para operaciones | Reemplaza el NaN antes de calcular. |
| 3 | `apply` axis=0 vs axis=1 | Por columna vs por fila — costoso en filas. |
| 4 | `map` para Series con dict | `s.map({'A': 1, 'B': 2})`. |
| 5 | `df.map` (era `applymap`) — elementwise | Cell-by-cell, lento. |
| 6 | Vectorización > apply | Si puedes hacerlo con ufunc, hazlo. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Operación vectorizada | Se aplica a toda la columna de una vez, sin escribir un bucle. |
| Alineación | Emparejar datos por etiqueta antes de operar. |
| `NaN` | Marca de «no hay dato». |
| `map` | Transforma elemento por elemento. |
| `apply` | Ejecuta una función tuya sobre filas, columnas o elementos. |

**Recorrido de la lección:** el problema → operar columnas → alineación y `fill_value` → recodificar → `apply` → diagnóstico → práctica.

### 1. El problema

Casi siempre necesitás columnas nuevas: un total, un porcentaje, un código. Recorrer fila por fila funciona, pero es largo de escribir y lento. Pandas permite expresar la cuenta una vez para toda la columna.

### 2. La intuición

En una planilla escribís la fórmula en la primera celda y la arrastrás. En pandas escribís `df["precio"] * df["cantidad"]` y la fórmula ya vale para todas las filas.

```python
import numpy as np
import pandas as pd

df = pd.DataFrame({"precio": [10.0, 4.0, 25.0], "cantidad": [3, 10, 2]}, index=["pan", "leche", "cafe"])
df["total"] = df["precio"] * df["cantidad"]
print(df["total"].tolist())               # [30.0, 40.0, 50.0]
print((df["total"] / df["total"].sum()).round(2).tolist())   # [0.25, 0.33, 0.42]
print(np.sqrt(df["precio"]).round(2))     # conserva las etiquetas pan, leche, cafe
```

Las funciones de NumPy (*ufuncs*) aceptan una Series y devuelven otra con el mismo index.

### 3. Cuando las etiquetas no coinciden

Dos días de ventas no tienen necesariamente los mismos productos.

![Tabla que compara la suma directa con add y fill_value igual a cero](img/fill-value.svg)

```python
a = pd.Series({"pan": 5, "leche": 3, "huevo": np.nan, "te": np.nan})
b = pd.Series({"pan": 2, "huevo": 4, "cafe": 1, "te": np.nan})
print(a + b)                    # solo pan tiene resultado: 7
print(a.add(b, fill_value=0))   # cafe 1, huevo 4, leche 3, pan 7, te NaN
```

`fill_value=0` reemplaza el dato ausente **antes** de sumar, solo cuando el otro lado sí existe. Si faltan ambos (`te`), sigue siendo `NaN`.

Elegir el cero es una decisión sobre tus datos. «No aparece porque no se vendió» justifica 0; «no aparece porque se perdió el registro» no lo justifica.

El orden de las etiquetas no importa: se emparejan igual. Existen `sub`, `mul` y `div` con el mismo parámetro.

### 4. Recodificar: `map` y `replace`

![Un valor ausente del diccionario queda como NaN con map y se conserva con replace](img/map-replace.svg)

```python
talles = pd.Series(["S", "M", "XL"])
print(talles.map({"S": 1, "M": 2}).tolist())      # [1.0, 2.0, nan]
print(talles.replace({"S": "chico"}).tolist())    # ['chico', 'M', 'XL']
```

Usá `map` cuando **todo** valor debe tener traducción: los `NaN` te avisan lo que olvidaste. Usá `replace` cuando querés cambiar algunos y dejar el resto.

### 5. `apply`: el recurso general

`apply` llama a tu función. En un DataFrame, con `axis=1` la llama una vez por fila; sin indicarlo (`axis=0`), una vez por columna.

```python
nums = df[["precio", "cantidad"]]
print(nums.apply(lambda col: col.max() - col.min()))   # precio 21.0, cantidad 8.0
por_fila = df.apply(lambda f: f["precio"] * f["cantidad"], axis=1)
print(por_fila.tolist())                               # [30.0, 40.0, 50.0]
print(nums.map(lambda v: f"{v:.1f}").loc["pan"].tolist())  # ['10.0', '3.0']
```

La versión con `apply` da el mismo total, pero ejecuta Python una vez por fila. Con tres filas no se nota; con muchas, sí. Medilo en tu máquina:

```python
from timeit import timeit

grande = pd.DataFrame({"precio": np.ones(20_000), "cantidad": np.ones(20_000)})
lento = timeit(lambda: grande.apply(lambda f: f["precio"] * f["cantidad"], axis=1), number=1)
rapido = timeit(lambda: grande["precio"] * grande["cantidad"], number=1)
print(lento > rapido)    # True
```

Una condición tampoco necesita `apply`:

```python
df["nivel"] = np.where(df["total"] >= 40, "alto", "bajo")
print(df["nivel"].tolist())    # ['bajo', 'alto', 'alto']
```

### 6. Diagnóstico

| Lo que ves | Qué revisar |
|---|---|
| Muchos `NaN` tras operar | `a.index.difference(b.index)` muestra lo que sobra en `a`. |
| El resultado tiene más filas que cada entrada | La alineación devuelve la unión de las etiquetas. |
| `KeyError` dentro de `apply` | Si olvidaste `axis=1`, la función recibe columnas, no filas. |
| `-inf` o `NaN` al usar `np.log` | Hay ceros (dan `-inf`), negativos o faltantes (dan `NaN`). |

### Operar una tabla contra una Series

La alineación también vale entre un DataFrame y una Series. Por defecto, las etiquetas de la Series se emparejan con los **nombres de columna**; para emparejarlas con las filas se usa `axis=0`:

```python
tabla = pd.DataFrame({"x": [10, 20], "y": [30, 40]}, index=["f1", "f2"])

print(tabla - tabla.mean())                      # centra cada columna
por_fila = pd.Series({"f1": 1, "f2": 2})
print(tabla.sub(por_fila, axis=0))               # f1 resta 1, f2 resta 2
```

A mano: la media de `x` es 15 y la de `y` es 35, así que la tabla centrada tiene `-5` en la primera fila y `5` en la segunda, en ambas columnas.

Si restás `por_fila` sin `axis=0`, pandas busca columnas llamadas `f1` y `f2`, no encuentra coincidencias y devuelve una tabla de `NaN`. Es un caso típico en el que no hay error, solo un resultado vacío de sentido.

### 7. Cuándo usar cada cosa y qué sigue

Probá en este orden: operadores y métodos de columna, `np.where` o `map`, y recién después `apply`. En la **clase 025** vas a decidir qué hacer con los `NaN` que acá aparecieron.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. `a` solo tiene `x=1` y `b` solo tiene `y=2`. ¿Qué da `a + b`? ¿Y `a.add(b, fill_value=0)`?
2. ¿Qué recibe la función en `df.apply(f, axis=1)`?
3. Tenés un diccionario incompleto y querés detectar lo que falta. ¿`map` o `replace`?
4. ¿Cómo creás `doble` a partir de `x` sin `apply`?

**Respuestas**

1. Dos `NaN`; con `fill_value=0`, `x=1` e `y=2`.
2. Cada fila, como una Series cuyo index son los nombres de columna.
3. `map`: lo no traducido queda en `NaN`.
4. `df["doble"] = df["x"] * 2`.

### Ideas para llevarte

- Escribí la cuenta sobre columnas enteras.
- La alineación es por etiqueta y devuelve la unión.
- `fill_value` es una decisión sobre los datos, no un truco para ocultar `NaN`.
- `apply` es flexible; dejalo para lo que no se puede expresar de otra forma.

## 📖 Definiciones y características

**Alineación por index**
: Operación matemática entre dos pandas (Series + Series, DF + Series, etc.) alinea por **etiqueta** de index. Labels que no estén en ambos → NaN.

**`fill_value` en operaciones**
: Parámetro que reemplaza NaN durante la operación: `s1.add(s2, fill_value=0)` trata índices ausentes como 0 en vez de propagar NaN.

**`apply`**
: Aplica función a cada fila (`axis=1`) o columna (`axis=0`) de un DataFrame, o cada elemento de una Series. **Lento** porque itera en Python. Usa solo si vectorización no aplica.

**`map` (Series)**
: Aplica función o **dict** a cada elemento. Útil para recodificación rápida: `s.map({'A': 1, 'B': 2})`. Su API es más acotada que la de `apply`.

**`df.map` (antes `applymap`)**
: Aplica función a **cada celda** del DataFrame (elementwise). Lento; usa solo cuando vectorización no aplica. `applymap` está deprecated en pandas 2.1+.

**Ufunc-aware**
: Pandas Series respeta ufuncs NumPy: `np.log(s)`, `np.sqrt(s)` funcionan y **preservan el index**. Ventaja sobre convertir a array y perder labels.

## 📂 Dataset / recursos

Sintético + Palmer Penguins. Sin descarga adicional.

## 🧪 Ejercicios

**1.** **Suma con alineación.** Dos Series con index parcialmente solapado. Súmalas (default) y con `fill_value=0`.

**2.** **`apply` por fila.** Define una función que reciba una fila de penguins y devuelva BMI = body_mass / bill_length². Aplica con `axis=1`.

**3.** **Mismo cálculo vectorizado.** Implementa BMI con operaciones vectorizadas. Mide ambos con `%timeit`.

**4.** **`map` con dict.** Mapea `species` a códigos: `{'Adelie': 0, 'Chinstrap': 1, 'Gentoo': 2}`.

**5.** **ufunc NumPy preserva index.** Aplica `np.log` a una columna; verifica que el index sigue intacto.

## 📝 Homework verificable

Notebook con penguins: (a) BMI por fila con `apply` vs vectorizado (tabla `%timeit`); (b) species → código numérico con `map`; (c) demo de alineación con `fill_value`; (d) `np.log` sobre body_mass preservando index.

**Criterio de aceptación:** Vectorizado >50× más rápido que apply. Mapping y alineación correctos.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `apply` toma 10× más que vectorización equivalente | Iteración Python por fila. **Fix**: piensa si tu lógica es expresable con operaciones vectorizadas (`df['a'] * df['b']`); 99% de los `apply` simples se pueden eliminar. |
| `s1 + s2` produce NaN aunque los datos están completos | Las etiquetas no coinciden (el orden no importa). **Fix**: compara `s1.index` y `s2.index`; si corresponde, `s1.add(s2, fill_value=0)`. |
| `df.apply(func, axis=1)` rompe con `KeyError` | Tu función accede `row['col_x']` pero esa col no existe. **Fix**: imprime `row.index` dentro de la función para ver qué hay. |
| `df.map(lambda x: ...)` falla "object has no attribute 'map'" | Es método de DataFrame solo en pandas ≥2.1. Para versiones viejas: `df.applymap(...)`. Para Series: `s.map(...)`. |
| `np.log(df['x'])` devuelve NaN o `-inf` | NaN da NaN sin error; los negativos dan NaN con warning y el cero da `-inf`. **Fix**: filtra primero (`df[df['x'] > 0]`) o usa `np.log1p` para log(1+x). |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo `apply` y cuándo NO?**

**NO**: si lo puedes hacer con `df['a'] * df['b']` u operación pandas built-in (groupby, transform, etc.). **SÍ**: lógica compleja por fila que no se descompone.

**❓ ¿`apply(axis=1)` con tipos mixtos da problemas?**

Sí — pandas convierte cada row a Series con dtype común. Si tienes `int` y `str`, queda `object`, se pierde rendimiento y comparar texto con número falla. Mejor extrae columnas y opera directo.

**❓ ¿Cómo paralelizo apply?**

`pandarallel`, `swifter`, `modin` — drop-in replacements. Pero antes de paralelizar, asegúrate que tu apply no es vectorizable (el speedup es mayor).

**❓ ¿`s.map(dict)` o `s.replace(dict)`?**

**`map`**: mapea uno-a-uno; valores no encontrados en dict → NaN. **`replace`**: reemplaza solo los que aparecen; el resto queda igual. Elige según comportamiento deseado en valores faltantes.

**❓ ¿Por qué pandas a veces es más lento que NumPy?**

Overhead del index, manejo de NaN, dtype-aware. Para operaciones puramente numéricas sobre datos limpios y rectangulares, NumPy puede ser 2-5× más rápido. Pandas vale por la API, no por velocidad raw.

## 🔗 Referencias

- VanderPlas, **cap. 3** § 3.4.
- [pandas — apply, map](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/basics.html#function-application)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-024-pandas-operaciones-y-alineacion-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-024-pandas-operaciones-y-alineacion-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 025 — Pandas: datos faltantes](../025-pandas-datos-faltantes/README.md)
