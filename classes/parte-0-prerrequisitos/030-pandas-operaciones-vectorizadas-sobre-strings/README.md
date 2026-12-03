# Clase 030 — Pandas: operaciones vectorizadas sobre strings

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, **cap. 3** § 3.11 *Vectorized String Operations*.
> ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno limpie y transforme columnas de texto sin caer en `apply(lambda x: ...)`, usando el accessor `.str` de pandas — vectorizado, NaN-aware, con métodos análogos a los de Python (`lower`, `strip`, `replace`, `split`, `contains`, regex).

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Usar `.str`** para aplicar operaciones de string vectorizadamente a una Series.
2. **Manejar NaN automáticamente** (los métodos `.str` propagan NaN sin error).
3. **Aplicar regex** con `.str.contains(patron)`, `.str.extract(...)`, `.str.replace(...)`.
4. **Dividir y unir** con `.str.split(sep, expand=True)` que produce un DataFrame.
5. **Trabajar con categorical** cuando el cardinalidad es baja (memoria y speedup).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Accessor `.str` | Métodos vectorizados que respetan NaN. |
| 2 | Casos típicos: lower, strip, replace, contains | El 80% del trabajo. |
| 3 | Regex con `.str.extract` y grupos nombrados | Extracción estructurada. |
| 4 | `.str.split(expand=True)` → DataFrame | Desnormalizar columnas combinadas. |
| 5 | `dtype='string'` (nullable) vs object | El moderno y NA-aware. |
| 6 | `Categorical` para baja cardinalidad | Menos memoria, groupby más rápido. |

## 📌 Complemento previo: Regex con el módulo `re`

Antes de meternos con `.str.extract` / `.str.contains`, conviene tener una intro mínima a expresiones regulares. Pandas usa regex en varios métodos de texto, y en scraping (BeautifulSoup, parsing de HTML/logs) son prerrequisito invisible. Sin entender regex, los patrones se vuelven magia negra que se copypastea de Stack Overflow.

**Metacaracteres esenciales**

| Símbolo | Significado | Ejemplo |
|---|---|---|
| `.` | Cualquier carácter (excepto newline) | `a.c` matchea `abc`, `a c`, `a3c` |
| `*` | 0 o más repeticiones del anterior | `ab*` matchea `a`, `ab`, `abbb` |
| `+` | 1 o más repeticiones | `ab+` matchea `ab`, `abbb` (no `a`) |
| `?` | 0 o 1 (opcional) | `colou?r` matchea `color` y `colour` |
| `\d` | Dígito (incluye `0-9` y dígitos de otros alfabetos) | `\d\d\d` matchea `123` |
| `\w` | Letra (también acentuadas), dígito o `_` | `\w+` matchea `hola_123` |
| `\s` | Whitespace (espacio, tab, newline) | `\s+` matchea uno o más espacios |
| `[]` | Set de caracteres | `[aeiou]` matchea una vocal |
| `()` | Grupo de captura | `(\d+)-(\d+)` captura ambos números |
| `^` | Inicio de string | `^Hola` matchea solo si arranca con `Hola` |
| `$` | Fin de string | `\.com$` matchea solo si termina en `.com` |
| `\|` | OR | `gato\|perro` matchea cualquiera |
| `{n,m}` | Entre n y m repeticiones | `\d{2,4}` matchea 2 a 4 dígitos |

**Funciones clave de `re`**

| Función | Para qué sirve |
|---|---|
| `re.search(pat, s)` | Busca el primer match en cualquier parte del string. Devuelve `Match` o `None`. |
| `re.match(pat, s)` | Igual que `search` pero solo desde el inicio del string. |
| `re.findall(pat, s)` | Devuelve **lista** con todos los matches. |
| `re.sub(pat, repl, s)` | Reemplaza todos los matches por `repl`. Equivalente a `.str.replace` con `regex=True`. |
| `re.compile(pat)` | Pre-compila el patrón. Útil si lo vas a usar muchas veces (más rápido). |
| `re.IGNORECASE` (flag) | Match case-insensitive. Se pasa como `flags=re.IGNORECASE`. |

**Mini-ejemplo — extraer dominio de email con grupos nombrados:**

```python
import re

email = "ana.garcia@example.com"
pat = re.compile(r"(?P<usuario>[\w.]+)@(?P<dominio>[\w.]+)")
m = pat.search(email)
print(m.group("usuario"))  # ana.garcia
print(m.group("dominio"))  # example.com
```

**Raw strings (`r"..."`)**

Siempre se usan raw strings con regex. Sin la `r`, Python interpreta algunas secuencias (como `\b`, que pasa a ser retroceso) y avisa con un warning ante las que no reconoce (`\d`, `\w`, `\s`). Con `r"\d+"` le decís a Python "esto es literal, no lo toques, pasáselo crudo a `re`". Regla: **toda regex va en raw string, sin excepciones**.

> 🛠️ Herramienta recomendada para iterar patrones: [regex101.com](https://regex101.com) — testa en vivo, explica cada token y soporta flavor Python.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| String | Una cadena de texto, como `"Ana"`. |
| Accessor `.str` | La puerta para aplicar métodos de texto a toda una columna. |
| Vectorizado | Escribís la operación una vez y se aplica a todos los elementos, sin bucle a la vista. |
| Regex | Un patrón que describe la forma de un texto. |
| Cardinalidad | Cantidad de valores distintos de una columna. |

**Recorrido de la lección:** el problema → limpiar → buscar → extraer → separar → `category` → diagnóstico → práctica.

### 1. El problema y la intuición

Los textos escritos por personas llegan desparejos. `"  Ana@Example.COM "` y `"ana@example.com"` son el mismo correo para vos, pero dos valores distintos para la computadora. Si los contás así, el resultado sale mal.

Imaginá una cinta transportadora: cada estación hace una sola tarea sobre todas las cajas (quitar espacios, pasar a minúsculas, cortar una parte). Con `.str` armás esa cinta encadenando estaciones.

### 2. El mecanismo, a mano

Tomá `"  Ana@Example.COM "`:

1. `strip` quita los espacios de los extremos: `"Ana@Example.COM"`.
2. `lower` pasa a minúsculas: `"ana@example.com"`.
3. El patrón `@(.+)$` busca la arroba y captura lo que sigue hasta el final: `"example.com"`.

![Tres valores que pasan por strip, lower y extracción del dominio, incluido un faltante](img/cadena-str.svg)

El patrón se lee por partes: `@` es una arroba literal, `.+` es «uno o más caracteres», `$` es el final del texto y los paréntesis marcan lo que querés conservar.

### 3. Limpiar

```python
import pandas as pd

correos = pd.Series(["  Ana@Example.COM ", "luis@example.org", None])

# Cada método devuelve una Series nueva, por eso hay que repetir .str
limpios = correos.str.strip().str.lower()
print(limpios.tolist())
```

El faltante sigue faltante y no hay error. En cambio, `correos.apply(str.lower)` falla al llegar a él, porque `str.lower` espera un texto. La operación no modifica `correos`: si querés conservar el resultado, asignalo.

### 4. Buscar: preguntas de sí o no

```python
mensajes = pd.Series(["URGENTE: llamar", "todo bien", None, "es urgente"])

mascara = mensajes.str.contains("urgente", case=False, na=False)
print(mascara.tolist())            # [True, False, False, True]
print(mensajes[mascara].tolist())
```

`case=False` ignora mayúsculas. `na=False` declara qué hacer con los faltantes: «no contiene». Dejarlo escrito evita sorpresas, porque el comportamiento por defecto depende del dtype de la columna.

Cuidado: `contains` interpreta el texto como regex. El punto significa «cualquier carácter». Para buscar un punto literal usá `regex=False`:

```python
archivos = pd.Series(["v1.0", "v100"])
print(archivos.str.contains("1.0").tolist())                # el punto es comodín
print(archivos.str.contains("1.0", regex=False).tolist())   # texto literal
```

### 5. Extraer y separar

`extract` devuelve una columna por cada grupo entre paréntesis. Con `(?P<nombre>...)` además le ponés nombre a la columna:

```python
partes = limpios.str.extract(r"(?P<usuario>[^@]+)@(?P<dominio>.+)$")
print(partes)
```

`[^@]+` significa «uno o más caracteres que no sean arroba». Si el patrón no coincide, la fila queda con faltantes: contalos, porque son los datos que tu regla no contempló.

Cuando el separador es fijo, `split` es más simple que una regex:

```python
personas = pd.Series(["Ana García", "Luis Pérez Soto", "Madonna"])
columnas = personas.str.split(" ", n=1, expand=True)  # cortar solo en el primer espacio
columnas.columns = ["nombre", "resto"]
print(columnas)
```

Con `n=1` quedan como mucho dos columnas. `Madonna` no tiene segunda parte y aparece un faltante. Los nombres reales no siguen una sola regla (hay nombres compuestos), así que revisá los resultados.

### 6. `category` cuando hay pocos valores repetidos

Una columna de 100.000 filas con 5 países repite los mismos textos miles de veces. `category` guarda cada país una vez y, en cada fila, un código entero que apunta a él.

```python
paises = pd.Series(["Chile", "Perú", "Bolivia", "Argentina", "Uruguay"] * 20_000,
                   dtype=object)
como_categoria = paises.astype("category")

antes = paises.memory_usage(deep=True)
despues = como_categoria.memory_usage(deep=True)
print(antes, despues, round(antes / despues, 1))
print(como_categoria.cat.categories.tolist())
```

![Barras que comparan la memoria usada por object y por category en 100.000 filas](img/memoria-category.svg)

La comparación es contra `object`. En pandas 3 el texto usa por defecto el dtype `str`, y el ahorro frente a él puede ser distinto: medilo en tus datos. Si casi todos los valores son únicos, como un identificador, `category` no ayuda.

### 7. Diagnóstico, cuándo usarlo y qué sigue

1. **¿Dos categorías que parecen iguales?** Mirá `value_counts()` y aplicá `strip` y `lower`.
2. **¿`extract` devuelve todo faltante?** Probá el patrón sobre un solo valor y confirmá que tenga paréntesis.
3. **¿Coincide de más?** Hay un carácter especial sin escapar; usá `regex=False` o escribí `\.`.
4. **¿Perdiste filas?** Contá faltantes antes y después de cada paso.

`.str` mejora la legibilidad y maneja faltantes, pero no siempre es mucho más rápido que un bucle: depende del dtype y de la operación. Medí antes de prometer velocidad. Tampoco uses regex para formatos con su propio lector, como JSON o HTML.

En la **clase 031** vas a convertir textos en fechas, y limpiar espacios antes de convertir evita fallos.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Qué devuelve `pd.Series([" A "]).str.strip().str.lower()`?
2. ¿Por qué `contains(".")` marca como verdadero cualquier texto no vacío?
3. ¿Cuántas columnas produce `extract` con un patrón de dos grupos?
4. ¿Conviene `category` para una columna de números de factura todos distintos?

**Respuestas**

1. Una Series con el valor `"a"`.
2. Porque en regex el punto coincide con cualquier carácter, salvo el salto de línea.
3. Dos.
4. No: no hay repetición que aprovechar.

### Ideas para llevarte

- Limpiá antes de contar, agrupar o cruzar.
- `.str` encadena operaciones y respeta los faltantes.
- `contains` responde sí o no; `extract` devuelve pedazos; `split` corta.
- Escribí las regex como `r"..."` y probalas con casos que no deban coincidir.
- `category` conviene cuando pocos valores se repiten mucho.

## 📖 Definiciones y características

**Accessor `.str`**
: Espacio de nombres en Series con métodos string vectorizados. Análogos a los de Python (`.lower()`, `.split()`, `.replace()`) pero aplicados elementwise y NaN-aware (propagan NaN sin error).

**`.str.extract(pattern)`**
: Aplica regex con grupos `()` y devuelve DataFrame con una columna por grupo. Soporta grupos nombrados (`(?P<dominio>...)`).

**`.str.split(sep, expand=True)`**
: Divide cada string y opcionalmente expande a DataFrame de columnas. Útil para denormalizar 'Apellido, Nombre' → 2 cols.

**dtype `'string'` (nullable)**
: Dtype nullable para texto: usa `pd.NA`. En pandas 3 el texto se infiere por defecto como `str`, que marca faltantes con `NaN`.

**`Categorical`**
: Dtype para columnas con cardinalidad baja (pocos valores únicos). Almacena cada valor como entero + diccionario. **Ahorra ~10× memoria** y acelera groupby/sort.

## 📂 Dataset / recursos

Sintético: emails, nombres con espacios, fechas como string.

## 🧪 Ejercicios

**1.** **Lower + strip.** Lista de emails con mayúsculas y espacios. Normaliza con `.str.lower().str.strip()`.

**2.** **Extract dominio.** De una columna de emails, extrae el dominio con regex (`@(.+)$`).

**3.** **Split nombre completo.** Columna `'Ana García'` → `nombre`, `apellido` en columnas separadas.

**4.** **Filtro por contains.** Filas donde la columna `descripcion` contiene la palabra (case-insensitive) `'urgente'`.

**5.** **Categorical.** Convierte una columna con 5 valores únicos en 100k filas a `Categorical`. Compara memoria.

## 📝 Homework verificable

Notebook con CSV sintético de contactos (nombre, email, teléfono): (a) normalizar email (lower+strip); (b) extraer dominio; (c) separar nombre/apellido; (d) flag de email corporativo (no gmail/yahoo/hotmail); (e) convertir país a Categorical y reportar memoria.

**Criterio de aceptación:** Operaciones manejan NaN sin error. Categorical reduce memoria al menos 5×.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `TypeError: descriptor 'lower' for 'str' objects doesn't apply...` al hacer `s.apply(str.lower)` | Hay NaN/None en la Series. **Fix**: usa `.str.lower()` (accessor) — maneja NaN automáticamente. |
| Regex no captura nada con `.str.extract` | Falta `()` para definir grupo, o el pattern no matchea. **Fix**: testa el regex en https://regex101.com con un sample primero. |
| Filtrar con `.str.contains('foo')` falla si hay faltantes | En columnas `object` el faltante se propaga a la máscara. **Fix**: `s.str.contains('foo', na=False)` trata NaN como False. |
| Convertí a `Categorical` y el sort sale alfabético | Categorical por default es no-ordenado. **Fix**: `pd.Categorical(s, categories=['bajo','medio','alto'], ordered=True)` para imponer orden. |
| `.str.split(',')` da listas, no columnas | Sin `expand=True`. **Fix**: `s.str.split(',', expand=True)` devuelve DataFrame con una columna por parte. |
| Regex sin `r` tira `invalid escape sequence` (`"\d+"`) o no matchea (`"\b"`) | Olvidaste la `r` del raw string — Python procesa los backslashes antes que `re`. **Fix**: usá siempre `r"\d+"` en lugar de `"\d+"`. Misma regla para `\w`, `\s`, `\b`, etc. |

## ❓ Preguntas frecuentes

**❓ ¿`.str.lower()` o `.apply(str.lower)`?**

**`.str.lower()`** siempre — vectorizado, maneja NaN, mucho más rápido en N grande. `apply` es loop Python disfrazado.

**❓ ¿Cuándo convertir a `Categorical`?**

Cuando la cardinalidad es baja (~<5% de N filas) y vas a hacer groupby/sort. Para 100k filas de 5 países: enorme ganancia. Para 100k filas de 80k strings únicos: no ayuda.

**❓ ¿`'string'` o `object` dtype?**

**`'string'`** si querés semántica `pd.NA`. En pandas 3 el default es **`str`**, ya no `object`. Para convertir: `df['col'] = df['col'].astype('string')`.

**❓ ¿Regex case-insensitive?**

`s.str.contains('foo', case=False)` o `flags=re.IGNORECASE`. También `s.str.lower().str.contains('foo')` (más explícito).

**❓ ¿Cómo elimino acentos?**

Pandas no trae nativo. Usa `unidecode` o `s.str.normalize('NFKD').str.encode('ascii', 'ignore').str.decode('ascii')`.

**❓ ¿Por qué `\d` a veces falla?**

Porque te olvidaste de la `r` del raw string. `"\d"` no es un escape válido: Python conserva el backslash pero avisa (`SyntaxWarning` desde 3.12). Otros, como `"\b"`, sí cambian el texto. Con `r"\d"` el backslash se pasa literal a `re`, que es quien lo interpreta como "dígito". Regla mecánica: **toda regex en raw string, sin pensarlo**.

## 🔗 Referencias

- VanderPlas, **cap. 3** § 3.11.
- [pandas Text data user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/text.html)
- [pandas Categorical](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/categorical.html)
- [Python `re` HOWTO](https://docs.python.org/3.12/howto/regex.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-030-pandas-operaciones-vectorizadas-sobre-strings-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-030-pandas-operaciones-vectorizadas-sobre-strings-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 031 — Pandas: series de tiempo, resampling, rolling](../031-pandas-series-de-tiempo-resampling-rolling/README.md)
