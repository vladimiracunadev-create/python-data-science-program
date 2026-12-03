# Clase 187 — Diseño experimental

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: Montgomery, *Design and Analysis of Experiments* (8ª ed.) + Kohavi, Tang & Xu (cap. 4-5). ⏱️ Duración estimada: **80 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Pasar del A/B simple a diseños más ricos: **bloques aleatorizados**, **factorial completo / fraccional**, **diseños cruzados (cross-over)**, **switchback** para experimentos con interferencia, y **cluster randomization** cuando la unidad de análisis no coincide con la unidad de tratamiento. Saber qué problema resuelve cada diseño y leer las consideraciones de SUTVA (Stable Unit Treatment Value Assumption).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Distinguir **diseño completamente aleatorizado** (CRD), **bloques aleatorizados** (RBD), **factorial** y **fraccional 2^(k-p)**.
- Detectar cuándo SUTVA se viola (efectos de red, interferencia entre usuarios, fila/competencia) y aplicar el diseño correcto: cluster randomization, switchback, marketplace experiments.
- Diseñar un factorial 2² o 2³ con `pyDOE2` / `statsmodels` y descomponer efectos principales + interacciones.
- Saber cuándo usar fraccional (`2^(k-p)`) para reducir corridas y qué se sacrifica (confounding de interacciones de alto orden).
- Aplicar cross-over para experimentos pareados dentro de sujeto, con análisis vía test pareado o modelo mixto.

## 🗺️ Temas

- **CRD**: el A/B clásico. Asume SUTVA (no interferencia entre unidades).
- **RBD (bloques)**: bloquear por variable nuisance (ej.: día de semana, país) para reducir varianza dentro del bloque.
- **Factorial 2^k**: testear k factores simultáneamente. Captura interacciones; mucho más eficiente que A/B por factor.
- **Fraccional 2^(k-p)**: corridas reducidas. Se confunden ("aliasing") efectos de alto orden con principales.
- **Cross-over**: cada sujeto recibe ambos tratamientos en períodos distintos. Análisis pareado, controla variabilidad inter-sujeto. Riesgo: carry-over effect.
- **Cluster randomization**: aleatorizar grupos (clases, ciudades) en lugar de individuos cuando hay contaminación social.
- **Switchback**: alternar tratamiento global en bloques de tiempo (típico de marketplaces de dos lados — Uber, DoorDash).
- **SUTVA**: hay **una sola** versión de cada tratamiento; los efectos no se propagan entre unidades.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Factor | Algo que cambiás a propósito, como el color de un botón. |
| Interacción | El efecto de un factor depende del nivel de otro. |
| Bloque | Grupo de unidades parecidas dentro del cual sorteás. |
| Cluster | Grupo completo que recibe el mismo tratamiento. |
| Aliasing | Dos efectos que el diseño no puede separar. |

**Recorrido de la lección:** el problema → factorial a mano → bloques → clusters → fraccional → elegir diseño → práctica.

### 1. El problema

El A/B simple cambia una cosa y supone que cada persona responde sin influir en las demás. Se queda corto cuando querés probar varias cosas, cuando hay una fuente grande de variación (el día, el país) o cuando los usuarios comparten aula, ciudad o conductores. El diseño se decide **antes** de recoger datos.

### 2. La intuición

Para probar riego y abono podrías hacer dos ensayos separados. Pero si el abono solo funciona con mucha agua, dos ensayos aislados pueden no mostrarlo. Plantar las cuatro combinaciones responde las dos preguntas y además una tercera: ¿se potencian?

### 3. Factorial 2×2 a mano

| A | B | Conversión |
|---|---|---|
| bajo | bajo | 10 % |
| alto | bajo | 12 % |
| bajo | alto | 11 % |
| alto | alto | 17 % |

1. **Efecto principal de A:** promedio con A alto menos promedio con A bajo: `(12 + 17)/2 − (10 + 11)/2 = 4`.
2. **Efecto de B:** `(11 + 17)/2 − (10 + 12)/2 = 3`.
3. **Interacción:** subir A suma 2 puntos con B bajo y 6 con B alto. La mitad de la diferencia es `(6 − 2)/2 = 2`.

```python
import numpy as np

A = np.array([-1, 1, -1, 1])                      # -1 = nivel bajo, 1 = alto
B = np.array([-1, -1, 1, 1])
y = np.array([10.0, 12.0, 11.0, 17.0])            # conversión (%) por celda
for nombre, col in (("A", A), ("B", B), ("AB", A * B)):
    print(nombre, float(y[col == 1].mean() - y[col == -1].mean()))
```

![Gráfico de interacción con líneas no paralelas](img/interaccion.svg)

Líneas paralelas indican ausencia de interacción; aquí se abren. Decir «A suma 4» es un promedio que no describe ninguno de los dos casos.

Cada celda se usa para estimar **todos** los efectos: por eso el factorial aprovecha mejor la muestra que probar un factor por vez. Si lo que te importa es una interacción chica, planificá más muestra. En un `ols` con codificación 0/1, los coeficientes de A y B son efectos respecto de la celda base (aquí 2 y 1) y la interacción vale 4: no coinciden con las cifras de arriba porque la codificación es otra.

### 4. Bloques: comparar lo comparable

Diez días, cada uno con su nivel de actividad. Dentro de cada día hay una unidad control y una tratada.

```python
rng = np.random.default_rng(5)
dia = np.repeat(np.arange(10), 2)                 # 10 bloques de 2 unidades
trat = np.tile([0, 1], 10)
base = rng.normal(100, 15, 10)[dia]               # cada día tiene su nivel
y = base + 4 * trat + rng.normal(0, 3, 20)
a, b = y[trat == 0], y[trat == 1]
ee_crd = np.sqrt(a.var(ddof=1) / 10 + b.var(ddof=1) / 10)
d = b - a                                         # diferencia dentro de cada día
ee_bloque = d.std(ddof=1) / np.sqrt(10)
print(round(float(d.mean()), 2), round(float(ee_crd), 2), round(float(ee_bloque), 2))
```

La diferencia estimada es 4.46 (la simulada es 4). Ignorando el día, el error estándar es 6.05; analizando la diferencia **dentro** de cada día, 1.35. El día dejó de ser ruido porque se cancela al restar. El análisis debe respetar el bloqueo: si bloqueás y después hacés un test no pareado, desperdiciás la ventaja.

### 5. Clusters: el error más caro

Sorteás **escuelas**, no alumnos. Los compañeros se parecen entre sí; esa similitud se mide con el ICC.

```python
from scipy import stats

def falsos_positivos(reps=2000, k=20, m=30, icc=0.10):
    ingenuo = correcto = 0
    for _ in range(reps):
        escuela = rng.normal(0, np.sqrt(icc), (2 * k, 1))      # efecto compartido
        notas = escuela + rng.normal(0, np.sqrt(1 - icc), (2 * k, m))
        ctrl, tr = notas[:k], notas[k:]                         # sin efecto real
        ingenuo += stats.ttest_ind(ctrl.ravel(), tr.ravel()).pvalue < 0.05
        correcto += stats.ttest_ind(ctrl.mean(1), tr.mean(1)).pvalue < 0.05
    return float(ingenuo / reps), float(correcto / reps)

print(falsos_positivos())
deff = 1 + (30 - 1) * 0.10
print(round(deff, 2), round(1200 / deff))
```

![Falsos positivos analizando por alumno y por escuela](img/cluster-falsos-positivos.svg)

Sin efecto real, el t-test por alumno «encuentra» uno en 32.75 % de los experimentos; promediando por escuela, en 4.55 %. El efecto de diseño es `1 + (30 − 1)·0.10 = 3.9`: 1 200 alumnos informan como unos 308 independientes. Sumar alumnos a las mismas escuelas ayuda poco; sumar escuelas ayuda mucho.

### 6. Fraccional: menos corridas, con un costo

Tres factores exigen 8 combinaciones. Si agregás un cuarto sin sumar corridas, lo asignás a la columna `D = A·B·C`:

```python
from itertools import product

base3 = np.array(list(product([-1, 1], repeat=3)))
a, b, c = base3.T
d = a * b * c                                     # generador D = ABC
print(len(a), np.array_equal(a * b, c * d), np.array_equal(a, b * c * d))
```

Son 8 corridas en lugar de 16, pero la columna de `AB` es **idéntica** a la de `CD`: si ese contraste sale grande, los datos no dicen cuál de las dos interacciones lo produjo. Y `A` queda mezclado con `BCD`, que suele suponerse despreciable. Elegir un fraccional es aceptar por escrito esos supuestos.

### Interferencia y otros diseños

SUTVA pide que lo que recibe una unidad no cambie el resultado de otra y que cada tratamiento tenga una sola versión.

| Situación | Diseño | Cuidado |
|---|---|---|
| Unidades independientes, un factor | Completamente aleatorizado | Verificá el SRM |
| Variable molesta conocida | Bloques | Analizar con el bloque |
| Varios factores | Factorial | Muestra por celda |
| Contagio dentro de grupos | Cluster | Analizar por cluster o con modelo adecuado |
| Mercado compartido | Switchback (alternar en el tiempo) | Arrastre entre bloques y tendencia |
| Cada sujeto puede probar ambos | Cross-over | Orden aleatorio y período de lavado |

**Diagnóstico.** Si el control cambia cuando entra el tratamiento, sospechá interferencia. Si un p-value es llamativamente chico, preguntate si la unidad analizada es la unidad sorteada.

En la **clase 188** vas a trabajar cuando no podés aleatorizar y hay que razonar sobre causas con DAGs.

### Practicá antes de los ejercicios

1. Con celdas `10, 14, 13, 17` (mismo orden de la tabla), ¿hay interacción?
2. ¿Cuántas corridas tiene un `2^(5−2)`?
3. Con ICC = 0, ¿cuál es el efecto de diseño?
4. Probás precios en una app de viajes con conductores compartidos. ¿Aleatorizás usuarios?

**Respuestas**

1. No: A suma 4 con B bajo y con B alto.
2. `2³ = 8`.
3. 1: los alumnos cuentan como independientes.
4. Conviene no hacerlo, porque se afectan entre sí; considerá switchback o clusters geográficos.

### Ideas para llevarte

- El análisis no puede rescatar un mal diseño.
- El factorial estima interacciones y reutiliza la muestra.
- Bloquear sirve si la variable explica mucha variación.
- Analizá en la unidad que sorteaste.
- Un fraccional ahorra corridas confundiendo efectos.

## 📖 Definiciones y características

- **Aleatorización**: asignación al azar a tratamiento; protege contra confounders observados y no observados.
- **Bloqueo**: agrupar unidades similares en bloques homogéneos; aleatorizar **dentro** del bloque. Reduce varianza si la variable de bloqueo importa.
- **Efecto principal**: efecto promedio de un factor sobre la respuesta.
- **Interacción**: efecto que un factor tiene sobre el efecto de otro (no aditividad).
- **Confounding (en fraccional)**: la imposibilidad estructural de distinguir un efecto de otro debido al diseño. Se acepta confundir interacciones triples con efectos principales (asumimos triples ≈ 0).
- **SUTVA**: no interference + no hidden variations of treatment. Es la asunción callada de todo A/B clásico.
- **Carry-over**: efecto residual de un tratamiento previo en cross-over. Se mitiga con washout periods y diseños equilibrados (Latin square).
- **ICC (Intra-Cluster Correlation)**: correlación dentro del cluster. Si `ρ > 0`, el `n` efectivo es menor; corrigir con `n_effective = n / (1 + (m-1)·ρ)` donde m es tamaño del cluster.

## 📂 Dataset / recursos

- Sintéticos para factorial 2² (e.g., A=color botón, B=texto botón → CTR).
- Iris / penguins para análisis ANOVA tipo factorial.
- Librerías: `pyDOE2` (`pip install pyDOE2`), `statsmodels.formula.api`, `pingouin`.

## 🧪 Ejercicios

1. **Factorial 2²**: simulá CTR con `ctr = 0.10 + 0.02·A + 0.015·B + 0.005·A·B + ε`. Hacé el experimento con 1 000 obs por celda. Ajustá `ols('ctr ~ A * B', data).fit()` y reportá los 4 coeficientes (intercepto, A, B, A:B). Verificá contra el verdadero.
2. **Bloqueo**: simulá un experimento de uplift en tasa de retención por país con `paises = ['AR','BR','MX']` con baselines distintos (`p0 ∈ {0.5, 0.3, 0.4}`). Compará: A/B sin estratificar vs bloqueado por país. Mostrá cómo el SE de `δ` cae con bloqueo.
3. **Fraccional 2^(4-1)**: usá `pyDOE2.fracfact('a b c abc')` y discutí qué interacciones quedan aliased. ¿Cuántas corridas vs full factorial?
4. **Cluster randomization**: simulá 50 escuelas con 30 alumnos c/u, ICC=0.10, efecto verdadero 0.3. Compará t-test ingenuo (n=1500) vs análisis correcto a nivel cluster (n=50). El primero infla α; el segundo es correcto.
5. **Switchback**: simulá precio dinámico en una ciudad con bloques de 1 h alternando A y B durante 7 días. Análisis: comparar bloques A vs B con tests pareados por hora-del-día.

## 📝 Homework verificable

Sobre un dataset simulado de factorial 2³ (3 factores binarios, ej.: color × texto × posición sobre conversion):

1. Generar datos con efectos principales no nulos y una interacción A:B.
2. Ajustar OLS con todos los términos hasta triple.
3. Reportar la tabla ANOVA y identificar los términos significativos.
4. Verificar gráficamente la interacción A:B con `sns.pointplot(x='A', y='conv', hue='B')`.
5. Discutir en 3 líneas qué pasaría si hubieras hecho 3 A/B tests separados en vez del factorial.

**Criterio de aceptación**: el OLS recupera los efectos verdaderos; la ANOVA marca A, B y A:B como significativos; el análisis muestra que el factorial requiere menos corridas totales que 3 A/B independientes (alrededor de un tercio, a igual precisión por efecto principal) y además detecta la interacción.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Hago A/B en una red social y "el grupo control mejora también" | SUTVA violada por contaminación (el control ve features compartidas con el tratamiento). **Fix**: cluster randomization o switchback. |
| Análisis a nivel individual de experimento con cluster randomization | α inflado por correlación intra-cluster. **Fix**: análisis a nivel cluster, modelo mixto (`statsmodels.MixedLM`), o GEE. |
| Asumo interacción nula y la interpretación es engañosa | Si A solo funciona cuando B está activo, los efectos principales son chicos pero la combinación es excelente. **Fix**: factorial con interacciones. |
| Cross-over sin washout y carry-over inflado | El efecto del tratamiento 1 contamina la medición del 2. **Fix**: período de washout o diseño Williams. |
| Hago RBD pero no bloquéo lo que importa | Si bloqueás por país pero el efecto importante es plataforma, no ganás nada. **Fix**: identificá ANTES la variable nuisance de mayor varianza. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo factorial vs A/B múltiple?**

Casi siempre **factorial**. A/B múltiple (1 factor a la vez) requiere más muestra y **no detecta interacciones**. Un factorial 2² con n por celda (4n en total) estima cada efecto principal con la misma precisión que dos A/B independientes de 4n cada uno.

**❓ ¿Cuántos factores antes de necesitar fraccional?**

Con `2^k = 16` (k=4) ya tenés 16 celdas → si querés ~1 000 por celda son 16 000 obs. Manejable. A partir de `k=5` (32 celdas) considerar fraccional, sobre todo si esperás interacciones de alto orden insignificantes.

**❓ ¿Cuándo cluster randomization?**

Cuando hay contaminación natural: educación (alumnos en la misma aula), salud pública (familias), marketplaces (oferta + demanda compartidas). Costo: `n` efectivo cae con ICC; necesitás muchos clusters.

**❓ ¿Switchback es válido si hay tendencia temporal?**

Sí pero requiere modelar la tendencia (ej.: incluir hora del día como covariable). Si tu métrica tiene fuerte estacionalidad y bloques son largos, mejor diseño Latin square en el tiempo.

**❓ ¿Diseño antes o análisis primero?**

**Diseño primero**, siempre. El análisis sin diseño correcto produce conclusiones sospechosas (Simpson, confounders, peeking). "You can't analyze your way out of a bad design" (Tukey).

## 🔗 Referencias

- Montgomery, D.C. (2017), *Design and Analysis of Experiments* (8ª ed.) — referencia clásica completa.
- Kohavi, R., Tang, D. & Xu, Y. (2020), *Trustworthy Online Controlled Experiments*, caps. 4-5 (advanced designs, interference).
- Imbens & Rubin (2015), *Causal Inference for Statistics, Social, and Biomedical Sciences*.
- [pyDOE2](https://github.com/clicumu/pyDOE2) — generación de matrices de diseño.
- Athey, Eckles & Imbens (2018), *Exact p-Values for Network Interference*, JASA.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-187-diseno-experimental-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-187-diseno-experimental-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 188 — Inferencia causal: DAGs, confounders, instrumentos](../188-inferencia-causal-dags-confounders-instrumentos/README.md)
