# Clase 190 — Uplift modeling, DiD (difference-in-differences)

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: Gutierrez & Gerardy (2017), *Causal Inference and Uplift Modeling* + Abadie, Diamond & Hainmueller (2010), *Synthetic Control Methods*. ⏱️ Duración estimada: **90 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Dominar las dos técnicas causales más usadas en industria cuando hay datos panel/observacionales: **DiD (Difference-in-Differences)** —comparar la evolución antes/después en grupo tratado vs control— y **uplift modeling** —predecir a quién conviene tratar (heterogeneidad del efecto causal a nivel individuo). Conocer el complemento moderno **Synthetic Control Method** para cuando no hay grupo de control natural y solo se trata una unidad (una ciudad, un país).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Aplicar **DiD** clásico con OLS: `Y = β₀ + β₁·tratado + β₂·post + β₃·(tratado×post) + ε`. El coeficiente `β₃` es el efecto causal bajo **parallel trends**.
- Diagnosticar la asunción de **parallel trends** con un gráfico antes/después y un placebo test.
- Construir modelos de **uplift**: T-learner, S-learner, X-learner (Künzel et al. 2019), Causal Forest (`econml`).
- Evaluar uplift con **Qini curve** y **uplift@k** (no con AUC clásico — uplift es individual, no global).
- Aplicar **Synthetic Control** con `pysyncon` o `SparseSC` cuando una sola unidad recibe tratamiento (estudio de caso).

## 🗺️ Temas

- DiD: comparación dos-por-dos en panel (2 grupos × 2 tiempos).
- Asunción crítica: **parallel trends** — sin tratamiento, ambos grupos hubieran evolucionado paralelos.
- Generalización: DiD con muchos tiempos, two-way fixed effects (TWFE), event study designs.
- Uplift = CATE individual = `E[Y(1) - Y(0) | X=x]`.
- 4 cuadrantes de uplift: persuadables, sure things, lost causes, do-not-disturb (no tocarlos).
- Métricas: Qini, uplift@k, AUUC (area under uplift curve).
- **Complemento moderno**: Synthetic Control Method (Abadie et al.) — construye un "país sintético" como combinación convexa de unidades no tratadas que replica la trayectoria pre-tratamiento.

## 📌 Versión profundizada — 2026

El tema moderno que antes vivía como complemento dentro de esta clase ahora tiene su(s) clase(s) propia(s) con patrón completo, ejercicios y homework:

- 👉 [Clase 191 — Synthetic Control Method dedicado (pysyncon, SparseSC)](../191-synthetic-control-method-pysyncon/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| DiD | Diferencia de dos cambios: el del grupo tratado menos el del control. |
| Parallel trends | Sin tratamiento, ambos grupos habrían cambiado lo mismo. |
| Contrafactual | Lo que habría pasado y no se puede observar. |
| Event study | El efecto estimado período por período. |
| Uplift | Cuánto cambia la probabilidad de un resultado **por** tratar. |
| T-learner | Un modelo para tratados, otro para controles, y se restan. |
| Curva Qini | Ganancia incremental al tratar primero a quienes el modelo ordena arriba. |

**Recorrido de la lección:** el problema → DiD a mano → tendencias → uplift → evaluar el orden → diagnóstico → práctica.

### 1. El problema

Una región cambia una regla. Comparar antes y después mezcla el cambio con todo lo que pasó en el tiempo. Comparar con otra región mezcla el cambio con las diferencias que ya existían. **DiD combina las dos comparaciones** para que cada una cancele el defecto de la otra.

### 2. Un ejemplo que se puede hacer a mano

| Empleo medio | Antes | Después | Cambio |
|---|---|---|---|
| Región tratada | 20 | 21 | +1 |
| Región control | 23 | 21 | −2 |

`DiD = (+1) − (−2) = +3`. La tratada apenas subió, pero el control muestra que sin la regla habría bajado 2. El contrafactual de la tratada es `20 − 2 = 18`, y se observó 21.

![Difference-in-differences con la trayectoria contrafactual](img/did.svg)

La diferencia de **nivel** inicial no molesta. Lo que sí rompe el método es una diferencia de **pendiente**.

### 3. Varios períodos: el event study

```python
import numpy as np

# Empleo medio de dos regiones, antes y después (números de juguete)
tratada = np.array([20.0, 21.0])
control = np.array([23.0, 21.0])
did = (tratada[1] - tratada[0]) - (control[1] - control[0])
print("DiD:", did)

rng = np.random.default_rng(0)
periodos = np.arange(8)                       # el tratamiento empieza en t = 5
base_c = 10 + 0.5 * periodos
base_t = 14 + 0.5 * periodos                  # otro nivel, misma pendiente
y_c = base_c + rng.normal(0, 0.2, 8)
y_t = base_t + 3.0 * (periodos >= 5) + rng.normal(0, 0.2, 8)
brecha = y_t - y_c
efecto = brecha - brecha[4]                   # referencia: último período previo
print("event study:", np.round(efecto, 2))
print("DiD agregado:", round(brecha[5:].mean() - brecha[:5].mean(), 3))
```

El event study mide la brecha entre grupos en cada período, tomando como referencia el último anterior al tratamiento. Antes quedan valores chicos (0,19; 0,13; 0,11; 0,35) y después 3,24; 2,85 y 3,02. El estimado agregado es 2,883; el efecto simulado era 3.

Coeficientes previos cercanos a cero hacen **plausibles** las tendencias paralelas, pero no las demuestran: el supuesto habla de lo que habría pasado después.

### 4. Uplift: a quién conviene tratar

DiD responde cuánto en promedio. Uplift pregunta **a quién**. Cuatro perfiles, para un cupón:

| Perfil | Sin cupón | Con cupón | Qué hacer |
|---|---|---|---|
| Persuadible | No compra | Compra | Tratar |
| Seguro | Compra | Compra | No gastar |
| Perdido | No compra | No compra | No gastar |
| No molestar | Compra | No compra | Evitar |

Nunca ves las dos columnas para una misma persona, así que se estima por grupos parecidos. Con tratamiento **aleatorio**, un T-learner entrena un modelo en cada brazo y resta:

```python
from sklearn.linear_model import LogisticRegression

def datos(n):
    X = rng.uniform(-1, 1, size=(n, 2))
    T = rng.integers(0, 2, size=n)                    # tratamiento aleatorio
    uplift = 0.3 * X[:, 0]                            # ayuda a unos, daña a otros
    p = 0.4 + 0.2 * X[:, 1] + uplift * T
    return X, T, (rng.uniform(size=n) < p).astype(int), uplift

X_tr, T_tr, y_tr, _ = datos(8000)
X_te, T_te, y_te, real = datos(8000)

# T-learner: un modelo por grupo y se restan las probabilidades
m1 = LogisticRegression().fit(X_tr[T_tr == 1], y_tr[T_tr == 1])
m0 = LogisticRegression().fit(X_tr[T_tr == 0], y_tr[T_tr == 0])
pred = m1.predict_proba(X_te)[:, 1] - m0.predict_proba(X_te)[:, 1]
print("correlación con el uplift real:", round(np.corrcoef(pred, real)[0, 1], 3))
```

La correlación con el uplift verdadero es 0,982. Es un caso favorable: los datos se generaron con una estructura casi lineal. Con datos reales no conocés el uplift verdadero y esa correlación no se puede calcular.

Otras variantes: el **S-learner** usa un solo modelo con `T` como columna; el **X-learner** imputa efectos individuales y los combina con el propensity, útil cuando un brazo es mucho más chico.

### 5. Evaluar el orden

Se ordenan personas del conjunto de prueba por uplift predicho, se toma la fracción de arriba y se compara la conversión de tratados y controles **dentro** de ella.

```python
def ganancia(puntaje, fraccion):
    """Conversiones incrementales al tratar la fracción con mayor puntaje."""
    top = np.argsort(-puntaje)[: int(fraccion * len(puntaje))]
    yt, tt = y_te[top], T_te[top]
    return (yt[tt == 1].mean() - yt[tt == 0].mean()) * len(top)

azar = rng.uniform(size=len(y_te))
for f in (0.25, 0.5, 0.75, 1.0):
    print(f, "modelo:", round(ganancia(pred, f)), "azar:", round(ganancia(azar, f)))
```

![Ganancia incremental según la fracción tratada, modelo frente a azar](img/qini.svg)

Tratando al 50 % que el modelo pone primero se ganan unas 501 conversiones; con un orden al azar, el resultado es −92. Tratando a todos da −154: en esta simulación el efecto promedio es cercano a cero, con una mitad beneficiada y otra perjudicada. Un promedio casi nulo no significa que el tratamiento no haga nada.

La función calcula la diferencia de tasas multiplicada por la cantidad seleccionada (curva de *uplift*). La curva Qini clásica usa `Y_t − Y_c·N_t/N_c`; ambas miden lo mismo con escalas distintas.

### 6. Cómo se ve con las librerías

No se ejecutó: `econml` no está instalado.

```text
est = CausalForestDML(discrete_treatment=True, cv=5)
est.fit(y, T, X=X)
uplift = est.effect(X_nuevo)
inferior, superior = est.effect_interval(X_nuevo)
```

### 7. Diagnóstico y cuándo usarlo

1. **¿Los coeficientes previos se mueven en una dirección?** No hay tendencias paralelas.
2. **¿La gente anticipó el cambio?** El período «antes» ya está afectado.
3. **¿Cambió quién compone cada grupo?** Estás comparando poblaciones distintas.
4. **¿Tratamiento en fechas distintas por unidad?** El TWFE simple puede mezclar mal; usá un método para adopción escalonada.
5. **¿El uplift se entrenó con datos no aleatorizados?** Puede estar aprendiendo quién fue elegido.

Calculá los errores estándar de DiD agrupando por unidad: las filas de una misma unidad en el tiempo no son independientes. En la **clase 191** el control no se elige: se **construye** combinando varias unidades.

> **Comprobá que entendiste:** ¿qué problema resuelve el grupo control en DiD que el «antes y después» no resuelve?

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Tratados pasan de 50 a 58 y controles de 40 a 45. ¿Cuánto da DiD?
2. ¿Importa que los tratados partan 10 puntos más arriba?
3. Una persona compra con probabilidad 0,9 con o sin cupón. ¿Cuál es su uplift?
4. ¿Por qué un AUC alto no garantiza buen uplift?

**Respuestas**

1. `8 − 5 = 3`.
2. No, mientras los cambios sin tratamiento sean iguales (en la escala en que medís).
3. Cero: es un cliente seguro.
4. El AUC evalúa quién compra, no quién cambia por el cupón.

### Ideas para llevarte

- DiD resta el cambio del control al cambio del tratado.
- Todo descansa en tendencias paralelas, que se argumentan y no se prueban.
- Uplift ordena por efecto, no por probabilidad de compra.
- La evaluación de uplift compara tratados y controles dentro de cada tramo.
- El efecto promedio puede esconder efectos opuestos.

## 📖 Definiciones y características

- **DiD**: estima `(Y_tratado,post - Y_tratado,pre) - (Y_control,post - Y_control,pre)`. Equivale al coeficiente de la interacción `tratado × post` en OLS.
- **Parallel trends**: sin el tratamiento, ambos grupos hubieran tenido la misma trayectoria. NO testeable directamente; sí en el pre.
- **TWFE (Two-Way Fixed Effects)**: regresión con dummies de unidad + dummies de tiempo + tratamiento. Generaliza DiD a panel.
- **Event study**: grafica los coeficientes de `dummy × (t - t_tratamiento)` para cada t. Permite ver dinámica del efecto y testear pre-tendencias.
- **Uplift / CATE**: `τ(x) = E[Y(1) - Y(0) | X=x]`. Diferencia entre lo que pasa con tratamiento vs sin.
- **T-learner**: ajustar dos modelos separados, uno por grupo (`μ₁(x) = E[Y|X, T=1]`, `μ₀(x) = E[Y|X, T=0]`); restar.
- **S-learner**: un solo modelo con `T` como feature; predecir con `T=1` y `T=0` y restar.
- **X-learner** (Künzel et al. 2019): combina T y S, usando propensity para ponderar; mejor con grupos desbalanceados.
- **Causal Forest** (`econml.CausalForestDML`): random forest cuyas divisiones maximizan la heterogeneidad del efecto, con IC.
- **Qini curve**: ranking individuos por uplift predicho; eje x = % tratado; eje y = ganancia incremental acumulada vs random.

## 📂 Dataset / recursos

- DiD clásico: Card & Krueger 1994 (mínimum wage en NJ vs PA).
- Uplift: **Hillstrom email dataset** (MineThatData), **Criteo** y **Lenta uplift datasets**.
- Synthetic Control: California Prop 99 (smoking) — clásico de Abadie.
- Librerías: `linearmodels` (PanelOLS), `econml`, `causalml` (Uber), `pysyncon`, `SparseSC`.

## 🧪 Ejercicios

1. **DiD ingenuo**: simulá panel con 2 grupos y 2 períodos. Aplicá DiD con OLS y verificá que `β₃` recupera el efecto verdadero. Probá violar parallel trends y ver el sesgo.
2. **Event study**: con panel 10 períodos (5 pre, 5 post), graficá coeficientes por período. Si los pre son ≈ 0 → parallel trends plausible.
3. **T-learner**: en Hillstrom (binario tratamiento email), entrená dos `RandomForestClassifier` y predecí uplift = `p₁(x) - p₀(x)`.
4. **Qini curve**: con las predicciones del ej. 3, calculá Qini con `sklift.metrics.qini_auc_score` o a mano. Compará contra "tratar al azar".
5. **Synthetic Control**: con un dataset panel simulado (10 estados × 20 años, tratamiento en California año 11), ajustá pesos con `pysyncon` y graficá `path_plot` + `gaps_plot`. Hacé un placebo test (`PlaceboTest`).

## 📝 Homework verificable

Sobre el dataset Card & Krueger (mínimum wage NJ vs PA, 1992):

1. Cargar datos, calcular promedio de empleo por estado en pre (Feb 1992) y post (Nov 1992).
2. Aplicar DiD con OLS y reportar `β₃` con IC95 %.
3. Hacer un event study si hay más de 2 períodos disponibles, o el gráfico 2×2 si no.
4. Discutir en 4 líneas: ¿se cumple parallel trends? ¿Cómo se relaciona el `β₃` con el debate clásico (Card vs Neumark)?

**Criterio de aceptación**: el coeficiente DiD debe ser positivo y ≈ +2.7 empleados (consistente con el paper original); la discusión menciona parallel trends y un riesgo concreto (sesgo de selección de stores, attrition).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Aplico DiD sin verificar parallel trends | Si los grupos tenían trayectorias divergentes pre, el DiD captura esa divergencia, no el efecto. **Fix**: event study con pre-período, placebo test. |
| Uplift evaluado con AUC | AUC mide clasificación, no uplift. Un modelo que predice bien `P(Y=1|X)` puede ser pésimo para uplift. **Fix**: Qini, uplift@k. |
| T-learner con un grupo mucho más chico que el otro | El modelo del grupo chico overfittea. **Fix**: X-learner o causal forest. |
| Synthetic control con pre-período de 2 años | Pesos no convergen a algo confiable. **Fix**: mínimo 5-10 períodos pre. |
| Interpreto el sintético como "lo que hubiera pasado" sin placebo test | Sin placebo, no podés saber si tu "efecto" es real o ruido. **Fix**: placebo test sobre cada control no tratado, comparar contra el efecto real. |

## ❓ Preguntas frecuentes

**❓ ¿DiD funciona con un solo período pre y un solo post?**

Sí (es el "2×2 DiD"), pero **no podés testear parallel trends** — solo asumirlo. Con más períodos, podés hacer event study y verificarlo.

**❓ ¿Uplift modeling vs causal forest?**

Causal forest **es** uplift modeling — produce CATE por instancia con IC. Las otras (T/S/X-learner) son métodos clásicos. En la práctica, X-learner y causal forest tienen el mejor performance en benchmarks.

**❓ ¿Cuántas unidades de control mínimas para synthetic control?**

10-20 idealmente; con menos los pesos saturan en 1 o 2 unidades y pierde robustez. Si pocas unidades pero muchos períodos: **synthetic DiD** o **factor models**.

**❓ ¿Negative weights en synthetic control?**

El método clásico fuerza `w ≥ 0` (combinación convexa). Variantes modernas (Doudchenko & Imbens 2016, `SparseSC`) relajan esto y permiten negativos con regularización — más flexible pero menos interpretable.

**❓ ¿DiD con TWFE es siempre correcto?**

No con tratamientos **escalonados** (unidades tratadas en momentos distintos). TWFE puede pesar con signo negativo períodos donde unidades "ya tratadas" sirven de control de "recién tratadas". **Fix**: Callaway & Sant'Anna 2021, `did` package en R o `differences` en Python.

## 🔗 Referencias

- Angrist & Pischke (2009), *Mostly Harmless Econometrics*, cap. 5 (DiD).
- Künzel, Sekhon, Bickel & Yu (2019), *Metalearners for estimating heterogeneous treatment effects using ML*, PNAS.
- Abadie, Diamond & Hainmueller (2010), *Synthetic Control Methods*, JASA.
- Callaway & Sant'Anna (2021), *Difference-in-Differences with Multiple Time Periods*, J. of Econometrics.
- Gutierrez & Gerardy (2017), *Causal Inference and Uplift Modeling*, JMLR Workshop.
- [econml](https://econml.azurewebsites.net/), [causalml](https://github.com/uber/causalml) (Uber), [pysyncon](https://github.com/sdfordham/pysyncon), [SparseSC](https://github.com/microsoft/SparseSC).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-190-uplift-modeling-did-difference-in-differences-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-190-uplift-modeling-did-difference-in-differences-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 191 — Synthetic Control Method dedicado (pysyncon, SparseSC)](../191-synthetic-control-method-pysyncon/README.md)
