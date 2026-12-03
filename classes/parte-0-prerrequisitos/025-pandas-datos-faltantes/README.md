# Clase 025 — Pandas: datos faltantes

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 3** § 3.5 *Handling Missing Data*.
> ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno **detecte, cuantifique y maneje** datos faltantes con criterio. Eliminar es la opción fácil pero suele ser incorrecta: cuándo eliminar, cuándo imputar (media, mediana, forward-fill), y cuándo el faltante es **señal** que merece su propia columna.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Detectar** NaN con `isna()`, `notna()` y cuantificar por columna/fila.
2. **Eliminar** filas/columnas con NaN usando `dropna` con `how`/`thresh`/`subset`.
3. **Imputar** con `fillna`: valor escalar, media/mediana, forward/backward fill, interpolación.
4. **Distinguir** `NaN` vs `None` vs `pd.NA` y por qué importan los dtypes nullable (`Int64`, `boolean`).
5. **Decidir** entre eliminar/imputar/dejar — y crear columna `was_missing` cuando el faltante es informativo.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Tipos de missing en pandas: NaN, None, NaT, pd.NA | Cada uno tiene caso de uso. |
| 2 | Detección: `isna`, `notna`, `isna().sum()` | First-look obligatorio. |
| 3 | `dropna`: how='any'/'all', thresh, subset | Eliminar con precisión. |
| 4 | `fillna`: escalar, dict, ffill, bfill, interpolate | Imputar según contexto. |
| 5 | Dtypes nullable: Int64, Float64, boolean | El nuevo missing nativo. |
| 6 | `was_missing` como feature | Cuando el missing es señal. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Dato faltante | Un valor que debería estar y no está. |
| `NaN` / `NaT` / `pd.NA` | Marcas de faltante para números, fechas y tipos *nullable*. |
| Máscara | Tabla de `True`/`False` que señala dónde falta algo. |
| Imputar | Rellenar un faltante con un valor estimado. |
| Indicador | Columna que recuerda que el dato faltaba. |

**Recorrido de la lección:** el problema → detectar → eliminar → imputar → series ordenadas → tipos → diagnóstico → práctica.

### 1. El problema

Una encuesta sin respuesta, un sensor apagado, un campo opcional. Los faltantes distorsionan resultados sin avisar: pandas los **omite** al calcular una media, y muchos modelos directamente no los aceptan.

### 2. La intuición

Es un formulario con casilleros en blanco. Podés descartar el formulario, completar el casillero con una estimación o anotar «no respondió». Ninguna opción es gratis.

### 3. Primero, medir

![Una tabla con faltantes y la máscara de True y False que produce isna](img/mascara.svg)

```python
import numpy as np
import pandas as pd

df = pd.DataFrame({"edad": [25, np.nan, 40, 31], "ciudad": ["Lima", "Quito", None, "Cali"],
                   "ingreso": [900, np.nan, np.nan, 1200]})
print(df.isna().sum().to_dict())      # {'edad': 1, 'ciudad': 1, 'ingreso': 2}
print(df.isna().mean().to_dict())     # proporción: 0.25, 0.25, 0.5
print(df.isna().sum(axis=1).tolist()) # por fila: [0, 2, 2, 0]
print(np.nan == np.nan)               # False
```

`True` cuenta como 1, así que `sum` da cantidades y `mean`, proporciones. Como `NaN` no es igual ni a sí mismo, se busca con `isna()`, nunca con `==`.

### 4. Eliminar

```python
print(len(df.dropna()))                    # 2: sin ningún faltante
print(len(df.dropna(subset=["edad"])))     # 3: solo exige la edad
print(len(df.dropna(thresh=2)))            # 2: al menos 2 valores presentes
```

La primera opción descarta la mitad de las filas. Antes de eliminar, preguntate si las filas que se van son distintas de las que quedan: si quienes no declaran ingreso son quienes ganan más, el resultado queda sesgado.

### 5. Imputar y dejar rastro

A mano: los ingresos observados son 900 y 1200, así que la mediana es `(900 + 1200) / 2 = 1050`.

```python
limpio = df.copy()
limpio["ingreso_faltaba"] = limpio["ingreso"].isna()   # ANTES de rellenar
limpio["ingreso"] = limpio["ingreso"].fillna(limpio["ingreso"].median())
print(limpio["ingreso"].tolist())   # [900.0, 1050.0, 1050.0, 1200.0]
print(df["ingreso"].std().round(1), limpio["ingreso"].std().round(1))   # 212.1 122.5
```

Mirá la última línea: la dispersión bajó porque agregaste dos valores idénticos en el centro. Imputar no recupera información.

Si hay grupos con niveles distintos, usá la mediana de cada grupo:

```python
sueldos = pd.DataFrame({"rol": ["jr", "jr", "jr", "sr", "sr"],
                        "sueldo": [10, 12, np.nan, 40, np.nan]})
mediana = sueldos.groupby("rol")["sueldo"].transform("median")
print(sueldos["sueldo"].fillna(mediana).tolist())   # [10.0, 12.0, 11.0, 40.0, 40.0]
```

`transform` devuelve un valor por fila (lo vas a ver en la clase 028).

Cuando entrenes modelos, calculá la mediana **solo con los datos de entrenamiento** y aplicala al resto.

### 6. Datos con orden: tres rellenos

![La misma serie rellenada con ffill, bfill e interpolate](img/rellenos.svg)

```python
s = pd.Series([10, np.nan, np.nan, 16, np.nan, 20])
print(s.ffill().tolist())        # repite el anterior: 10, 10, 10, 16, 16, 20
print(s.bfill().tolist())        # toma el siguiente: 10, 16, 16, 16, 20, 20
print(s.interpolate().tolist())  # recta entre vecinos: 10, 12, 14, 16, 18, 20
```

Solo tienen sentido si las filas están ordenadas. `bfill` e `interpolate` usan valores futuros: en un pronóstico eso es hacer trampa.

### Tipos: enteros que admiten faltantes

```python
print(pd.Series([1, None, 3]).dtype)                  # float64
print(pd.Series([1, None, 3], dtype="Int64").dtype)   # Int64
```

### Faltantes dentro de las cuentas

Conviene saber qué hace cada operación cuando hay un hueco, porque no todas reaccionan igual:

```python
v = pd.Series([2, np.nan, 4])
print(v.mean(), v.sum(), v.count(), len(v))   # 3.0 6.0 2 3
print(v.mean(skipna=False))                   # nan
print((v + 10).tolist())                      # [12.0, nan, 14.0]
print((v > 3).tolist())                       # [False, False, True]
```

Los resúmenes omiten el faltante; las operaciones elemento a elemento lo propagan. La última línea es la más traicionera: comparar `NaN` da `False`, así que un filtro como `v > 3` y su contrario `v <= 3` dejan afuera la fila faltante en los dos casos. Las dos partes no suman el total.

Por eso, después de filtrar, vale la pena contar: filas que cumplen, filas que no cumplen y filas con `isna()`.

### 7. Diagnóstico y qué sigue

- **`dropna()` dejó la tabla vacía:** hay faltantes repartidos o una columna casi vacía; usá `subset` o quitá esa columna.
- **No detecta faltantes que ves:** pueden venir como `""`, `"?"` o `-999`. Convertilos con `na_values` al leer o con `replace`.
- **Cambió mucho la media o la dispersión:** revisá cuánto imputaste.

En la **clase 026** vas a trabajar con tablas que tienen varios niveles de etiquetas.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Qué da la media de `[2, NaN, 4]` en pandas?
2. ¿Por qué se crea el indicador antes de `fillna`?
3. ¿Qué hace `ffill` si el primer valor falta?
4. Una columna tiene 80 % de faltantes. ¿Imputás con la mediana sin más?

**Respuestas**

1. 3: omite el faltante.
2. Porque después de rellenar ya no se distingue qué faltaba.
3. Lo deja en `NaN`: no hay valor anterior.
4. No sin pensarlo: casi todo sería inventado. Evaluá descartarla o conservar solo el indicador.

### Ideas para llevarte

- Medí antes de decidir.
- Eliminar puede sesgar; imputar con un valor único reduce la variabilidad.
- Guardá un indicador cuando el faltante pueda significar algo.
- El relleno por vecinos requiere datos ordenados.

## 📖 Definiciones y características

**`NaN` (Not a Number)**
: Float especial IEEE 754 que representa missing en columnas numéricas. Característica: NO es igual a sí mismo (`np.nan == np.nan` → False). Usa `pd.isna()` para detectarlo.

**`None` vs `NaN`**
: **`None`** es objeto Python (en columnas `object`). **`NaN`** es float (en columnas numéricas). Pandas trata ambos como missing pero internamente son distintos.

**`pd.NA`**
: Sentinel "missing universal" (pandas 1.0+) compatible con dtypes nullable (`Int64`, `boolean`, `string`). Comportamiento más consistente que NaN en operaciones.

**MCAR / MAR / MNAR**
: **MCAR** (Missing Completely At Random): missing es aleatorio. **MAR** (Missing At Random): missing depende de variables observadas. **MNAR** (Missing Not At Random): depende del propio valor missing (peor caso).

**Imputación**
: Reemplazar missing con un valor estimado. Estrategias: media/mediana/moda global, por grupo (`groupby.transform`), forward-fill (series temporales), KNN, regresión, MICE.

**`was_missing` flag**
: Columna booleana adicional que registra qué filas tenían missing antes de imputar. Permite al modelo usar el hecho de que faltaba como feature (a veces es informativo).

## 📂 Dataset / recursos

Palmer Penguins (tiene NaN reales en sex y mediciones). Sin descarga adicional si ya está en clases anteriores.

## 🧪 Ejercicios

**1.** **Cuantifica.** Carga penguins, reporta % de NaN por columna y por fila.

**2.** **Eliminar filas con cualquier NaN.** `df.dropna(how='any')`. Compara shape antes/después.

**3.** **Eliminar solo filas con NaN en `sex`.** `df.dropna(subset=['sex'])`. Más selectivo.

**4.** **Imputar.** Rellena `bill_length_mm` con la mediana **por especie** (groupby + transform). Justifica por qué la mediana es mejor que la media aquí.

**5.** **Forward fill en series temporales.** Crea una Series con NaN intercalados. Aplica `ffill`, `bfill`, `interpolate`. Compara.

## 📝 Homework verificable

Notebook con penguins: (a) reporte completo de missing (% por col, % por fila, filas más incompletas); (b) 3 estrategias: drop all, drop subset, imputar por grupo; (c) columna `bill_was_missing` y demuestra que el flag puede mejorar un modelo simple; (d) demo de dtypes nullable `Int64`.

**Criterio de aceptación:** La imputación por grupo conserva las diferencias entre grupos; el flag was_missing añade información.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `if df['col'] == np.nan` no funciona | NaN no es igual a nada (incluso a sí mismo). **Fix**: `df['col'].isna()` o `pd.isna(df['col'])`. |
| `df.dropna()` borra todo | Sin parámetros, borra fila con CUALQUIER NaN. Si tienes muchos NaN repartidos, te queda 0 filas. **Fix**: `dropna(subset=['col_clave'])` para ser selectivo. |
| Imputar con media global introduce sesgo | Si los grupos tienen medias muy distintas, imputar global aplana las diferencias. **Fix**: imputa por grupo con `groupby.transform(lambda s: s.fillna(s.median()))`. |
| Una columna `int` se volvió `float` tras leer CSV | Tiene NaN → promoción automática (NumPy int no soporta NaN). **Fix**: dtype nullable `Int64`: `df['col'] = df['col'].astype('Int64')`. |
| `fillna(0)` mata el flag de "missing" | Pierdes la información de que faltaba. **Fix**: crea `df['col_was_missing'] = df['col'].isna()` ANTES de imputar. |

## ❓ Preguntas frecuentes

**❓ ¿Eliminar, imputar o flag?**

Depende: **<1% missing aleatorio** → drop. **5-30% MAR** → imputar (mediana por grupo). **>50%** → eliminar columna o tratar como categoría 'missing'. **Si missing es informativo** → flag + imputar.

**❓ ¿Mediana o media para imputar?**

**Mediana** es más robusta a outliers (recomendada por default). **Media** si la distribución es ~normal y sin outliers. Para categóricas: **moda**.

**❓ ¿`ffill` siempre bueno para series temporales?**

Bueno cuando los valores cambian poco entre observaciones (precios, temperaturas). Malo si los gaps son largos o el dato es volátil. Considera `interpolate(method='time')` para mejor resultado.

**❓ ¿Cómo sé si la imputación afecta mi modelo?**

Compara métricas: (a) baseline drop, (b) imputación X, (c) imputación + flag. Si el flag mejora el modelo, el hecho de faltar aporta información (eso no basta para saber si es MAR o MNAR).

**❓ ¿KNN/MICE para imputación en pandas?**

No nativo. Usa `sklearn.impute.KNNImputer` o `IterativeImputer` (experimental, inspirado en MICE). Más caro pero mejor que mediana en datasets con correlaciones fuertes.

## 🔗 Referencias

- VanderPlas, **cap. 3** § 3.5.
- [pandas — Missing data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/missing_data.html)
- [pandas nullable Integer dtypes](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/integer_na.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-025-pandas-datos-faltantes-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-025-pandas-datos-faltantes-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 026 — Pandas: MultiIndex](../026-pandas-multiindex/README.md)
