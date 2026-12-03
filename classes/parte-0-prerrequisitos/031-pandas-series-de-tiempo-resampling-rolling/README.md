# Clase 031 — Pandas: series de tiempo, resampling, rolling

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 3** § 3.12 *Working with Time Series*.
> ⏱️ Duración estimada: **90 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno trabaje con datos temporales correctamente: parsear fechas, indexar por `DatetimeIndex`, hacer **resampling** (cambiar la frecuencia) y **rolling** (ventanas móviles para tendencias).

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Parsear** strings de fecha con `pd.to_datetime(..., format=..., errors=...)`.
2. **Indexar** por `DatetimeIndex` y slicear con strings de fecha (`df.loc['2024-01':'2024-03']`).
3. **Resamplear** a otra frecuencia: `df.resample('ME').sum()`, `'W'`, `'D'`, `'h'`.
4. **Aplicar ventanas móviles** con `rolling(window).mean()` para suavizar tendencias.
5. **Manejar zonas horarias** con `tz_localize` y `tz_convert`.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | `pd.to_datetime` con errors='coerce' | Parseo robusto. |
| 2 | DatetimeIndex y slicing por fecha | Sintaxis natural: `'2024-01':'2024-03'`. |
| 3 | Resampling: 'D', 'W', 'ME', 'QE', 'YE', 'h' | Cambiar frecuencia + agregar. |
| 4 | Rolling windows | Suavizado, medias móviles. |
| 5 | `shift` y `diff` | Diferencias entre periodos, lag features. |
| 6 | Timezones: localize → convert | Cuando los datos tienen TZ. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| `Timestamp` | Un instante concreto: fecha y hora. |
| `DatetimeIndex` | Un índice formado por instantes. |
| Frecuencia | Cada cuánto hay un dato: diario, semanal, mensual. |
| Resampling | Cambiar la frecuencia de la serie. |
| Ventana móvil | Los últimos N datos, que se van corriendo de a uno. |

**Recorrido de la lección:** convertir fechas → seleccionar → resamplear → ventana móvil → rezagos → zonas horarias → diagnóstico → práctica.

### 1. El problema y la intuición

Las ventas diarias suben y bajan: los fines de semana se vende distinto que un martes. Mirando día por día cuesta saber si el negocio crece. Hay dos preguntas diferentes:

- «¿Cuánto se vendió **cada semana**?» Se responde con `resample`.
- «¿Cuál es la **tendencia reciente** en cada día?» Se responde con `rolling`.

`resample` es como juntar las hojas de un calendario en paquetes. `rolling` es como mirar por una ventanilla de siete días que se desliza sobre el calendario.

### 2. Convertir texto en fechas

Una fecha guardada como texto no sabe de meses ni de días. Primero hay que convertirla:

```python
import pandas as pd

textos = pd.Series(["15/01/2024", "02/03/2024", "no sé"])
fechas = pd.to_datetime(textos, format="%d/%m/%Y", errors="coerce")
print(fechas)
print("sin convertir:", fechas.isna().sum())
```

`format` declara el orden día/mes/año; así `02/03` es 2 de marzo y no 3 de febrero. `errors="coerce"` convierte lo ilegible en `NaT`, el faltante de las fechas. No lo uses para esconder problemas: contá los `NaT` y revisá de dónde salen.

### 3. El índice temporal

Vamos a usar 14 días, desde el lunes 1 de enero de 2024:

```python
dias = pd.date_range("2024-01-01", periods=14, freq="D")
ventas = pd.Series([10, 12, 11, 13, 15, 30, 28,
                    14, 16, 15, 17, 19, 34, 32], index=dias)

print(ventas.loc["2024-01-06":"2024-01-08"])  # el final se incluye
print(len(ventas.loc["2024-01"]))             # todo el mes
```

Con un índice de fechas ordenado, podés seleccionar con textos. A diferencia de las posiciones de una lista, el extremo final entra.

### 4. `resample`: menos filas, más resumidas

A mano: la primera semana es `10 + 12 + 11 + 13 + 15 + 30 + 28 = 119`; la segunda, `147`.

```python
semanal = ventas.resample("W").sum()   # semanas que terminan el domingo
print(semanal)
print(ventas.resample("ME").sum())     # ME = fin de mes
```

![Catorce barras diarias agrupadas en dos sumas semanales de 119 y 147](img/resample.svg)

La etiqueta de cada grupo semanal es el domingo en que termina. El total de enero es 266, aunque solo hay dos semanas de datos: pandas no avisa que el mes está incompleto. Compará periodos completos.

| Alias | Significado |
|---|---|
| `"h"`, `"D"`, `"W"` | hora, día, semana |
| `"ME"`, `"MS"` | fin y comienzo de mes |
| `"QE"`, `"YE"` | fin de trimestre y de año |

Elegí la agregación según el significado: las ventas se suman; una temperatura se promedia; un saldo de cuenta suele tomarse con `last`.

### 5. `rolling`: mismas filas, más suaves

La primera media de 7 días aparece el día 7: `119 / 7 = 17`. El día 8 entra el 14 y sale el 10: `123 / 7 = 17.57`.

```python
media = ventas.rolling(7).mean()
print(media.round(2))
```

![Ventas diarias y su media móvil de siete días, que arranca en el séptimo día](img/rolling.svg)

Los seis primeros valores son `NaN` porque la ventana no está completa. Con `min_periods=1` obtendrías números desde el comienzo, calculados con menos datos. Usar 7 días en datos diarios hace que cada ventana contenga un día de cada tipo, y por eso amortigua el efecto del fin de semana.

`rolling(7)` cuenta **filas**. Si faltan fechas, siete filas abarcan más de siete días; `rolling("7D")` mide tiempo.

### 6. Comparar con el pasado

```python
comparacion = pd.DataFrame({
    "ventas": ventas,
    "ayer": ventas.shift(1),                    # valor de la fila anterior
    "cambio_semana": ventas.diff(7),            # contra el mismo día de la semana previa
    "variacion": ventas.pct_change(7).round(3),
})
print(comparacion.iloc[6:9])
```

El día 8 vendió 14 frente a 10 del día 1: la diferencia es 4 y la variación, 0.4 (40 %).

Para predecir, usá solo información disponible en ese momento. `ventas.shift(1).rolling(7).mean()` excluye el día actual. `shift(-1)` trae datos del futuro y produce fuga de información.

### 7. Zonas horarias

```python
instante = pd.Series(pd.to_datetime(["2024-01-15 12:00"]))
utc = instante.dt.tz_localize("UTC")          # declara en qué zona está
local = utc.dt.tz_convert("America/Santiago")  # mismo instante, otro reloj
print(utc.iloc[0])
print(local.iloc[0])
```

`tz_localize` etiqueta; `tz_convert` traduce. Etiquetar con la zona equivocada cambia el instante real.

### 8. Diagnóstico y qué sigue

1. **¿`resample` falla?** El índice debe ser temporal; usá `set_index` o el parámetro `on`.
2. **¿Los meses quedan en otro orden?** Todavía son texto.
3. **¿Aparecen ceros o `NaN` inesperados?** Hay huecos: `resample("D").sum()` rellena con 0 los días sin datos, y un cero no es lo mismo que «no medido».
4. **¿Hay fechas repetidas?** Revisá `index.duplicated()`.

En la **clase 032** verás una forma compacta de escribir filtros y cálculos sobre columnas.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Qué cambia más la cantidad de filas: `resample` semanal o `rolling(7)`?
2. ¿Cuántos `NaN` iniciales deja `rolling(5).mean()` en una serie completa?
3. ¿Qué agregación usarías para las ventas mensuales?
4. ¿Por qué `shift(-1)` es peligroso como feature?

**Respuestas**

1. `resample`: `rolling` conserva todas las filas.
2. Cuatro.
3. La suma.
4. Porque usa el valor del periodo siguiente, que no se conoce al predecir.

### Ideas para llevarte

- Convertí las fechas declarando su formato y contá los `NaT`.
- `resample` agrupa por periodos; `rolling` desliza una ventana.
- La agregación depende de qué mide el número.
- Distinguí ventanas por filas de ventanas por tiempo.
- En predicción, mirá solo hacia atrás.

## 📖 Definiciones y características

**`Timestamp` / `DatetimeIndex`**
: Tipo nativo de pandas para fechas-horas. Vectorizado. Permite indexar con strings: `df.loc['2024-01':'2024-03']`.

**`pd.to_datetime`**
: Conversor robusto string→Timestamp. `errors='coerce'` convierte fallos a `NaT` (Not a Time) en vez de excepción.

**Resampling**
: Cambiar la frecuencia de una serie: diaria→mensual, horaria→semanal. Requiere **agregación** (sum, mean, last, ohlc). Códigos: `'D'`, `'W'`, `'ME'` (month-end), `'h'`, `'min'`.

**Rolling window**
: Ventana móvil: para cada punto, aplicar función a los últimos N (`.rolling(N).mean()`). Suaviza tendencias, calcula medias móviles.

**`shift` / `diff` / `pct_change`**
: **`shift(N)`**: desplaza N posiciones (NaN al inicio). **`diff(N)`**: `s - s.shift(N)` (cambio absoluto). **`pct_change()`**: cambio relativo.

**`tz_localize` vs `tz_convert`**
: **`localize`** asigna TZ a fecha naive (no convierte). **`convert`** convierte de una TZ a otra (mantiene el instante). Patrón: localize primero, convert después.

## 📂 Dataset / recursos

Sintético: serie diaria de 2 años de ventas. Sin descarga.

## 🧪 Ejercicios

**1.** **Parseo robusto.** Lista de fechas con formatos mixtos (`'2024-01-15'`, `'15/02/2024'`, `'foo'`). Parsea con `errors='coerce'`. Reporta NaT.

**2.** **Slice por fecha.** Con índice datetime, selecciona Q1 2024 con `df.loc['2024-01':'2024-03']`.

**3.** **Resample diaria → mensual.** Suma ventas por mes con `df.resample('ME').sum()`.

**4.** **Rolling 7-day mean.** Calcula media móvil de 7 días sobre ventas diarias. Plotea junto a la serie original.

**5.** **`shift` para lag feature.** Crea columna `ventas_lag_1` con `shift(1)`. Útil para features de ML.

## 📝 Homework verificable

Notebook con serie sintética de 2 años: (a) parseo robusto; (b) slice por trimestre; (c) resample a mensual con sum y mean; (d) rolling 7/30 días con plot; (e) diff y pct_change para variación.

**Criterio de aceptación:** Plots muestran tendencia clara. Resample correcto (#meses esperado).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `pd.to_datetime` falla con `ValueError` | Formato no estándar. **Fix**: `format='%d/%m/%Y'` explícito, o `errors='coerce'` para convertir fallos a NaT y diagnosticar después. |
| `df.loc['2024-13']` lanza KeyError | Mes inválido. **Fix**: verifica formato — pandas espera ISO (`'2024-01'`). |
| `resample('M')` lanza `ValueError` | En pandas 3 `'M'` ya no existe: usá `'ME'` (month-end) o `'MS'` (month-start). **Fix**: actualiza el alias. |
| Resta de fechas da `Timedelta` en lugar de número | Es correcto — para días usa `.dt.days`; para segundos totales, `.dt.total_seconds()` (`.dt.seconds` es solo el resto del día). |
| Operaciones con TZ mezcladas: `Cannot compare tz-naive and tz-aware` | Una fecha tiene timezone, la otra no. **Fix**: alinea — `tz_localize('UTC')` a la naive. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo `DatetimeIndex`?**

Cuando vas a hacer `resample`, slicing por fechas, o cualquier operación temporal. `set_index('fecha')` después de parsear.

**❓ ¿`resample` o `groupby(date.dt.month)`?**

**`resample`** es nativo y maneja gaps + zonas horarias mejor. **`groupby`** para agrupaciones no temporales ("por mes ignorando año").

**❓ ¿Desde cuándo empieza a dar valores el rolling?**

Default: NaN en los primeros N-1 (no hay datos suficientes para la ventana). Si quieres usar lo que haya: `.rolling(N, min_periods=1)`.

**❓ ¿Cómo manejo zonas horarias en producción?**

**Regla**: guarda todo en UTC, convierte solo para mostrar. `df['fecha'] = pd.to_datetime(...).dt.tz_localize('UTC')` al ingerir, `tz_convert('America/Santiago')` al exhibir.

**❓ ¿`pd.date_range` o `pd.timestamp_range`?**

**`date_range`** — `timestamp_range` no existe. `pd.date_range('2024-01-01', '2024-12-31', freq='D')` para 365 fechas diarias.

## 🔗 Referencias

- VanderPlas, **cap. 3** § 3.12.
- [pandas Time Series user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/timeseries.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-031-pandas-series-de-tiempo-resampling-rolling-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-031-pandas-series-de-tiempo-resampling-rolling-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 032 — Pandas: eval y query](../032-pandas-eval-y-query/README.md)
