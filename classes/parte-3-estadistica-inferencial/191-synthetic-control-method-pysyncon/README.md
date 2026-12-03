# Clase 191 — Synthetic Control Method dedicado (pysyncon, SparseSC)

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: Abadie, Diamond & Hainmueller (2010) + Doudchenko & Imbens (2016) + Arkhangelsky et al. (2021) Synthetic DiD. ⏱️ Duración estimada: **80 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Aplicar **Synthetic Control Method** (Abadie et al. 2010) — el estándar para evaluar políticas o intervenciones aplicadas a una **única unidad** (un país, un estado, una ciudad) sin grupo control natural. Construir un "control sintético" como combinación ponderada de donors. Conocer variantes modernas: **Synthetic DiD** (Arkhangelsky 2021), **Generalized SC** (Xu 2017), **SparseSC** (Microsoft Research).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Construir un Synthetic Control con `pysyncon`: tratado, donors, predictors, períodos pre/post.
- Interpretar pesos `W` (combinación convexa) y path plot.
- Aplicar **placebo test** (in-time y in-space) como inference informal.
- Conocer **Synthetic DiD** que combina lo mejor de DiD y SCM.
- Reconocer cuándo SCM no aplica (pocos donors, fit pre malo).

## 🗺️ Temas

- Setup: 1 tratado + N donors + features predictoras + período pre/post.
- Optimización: pesos minimizan `||Y_treat_pre - W·Y_donors_pre||²`.
- Constraint: `w_i ≥ 0`, `Σ w_i = 1` (combinación convexa) — clásico.
- Placebo test in-space: aplicar SCM a cada donor; comparar effect real vs distribución de placebos.
- Placebo in-time: aplicar antes del tratamiento real → debería dar 0.
- Synthetic DiD: relax constraints + agregar pesos temporales.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Unidad tratada | La única que recibió la intervención. |
| Donantes | Unidades sin intervención que sirven de materia prima. |
| Control sintético | Promedio ponderado de donantes que imita a la tratada antes del cambio. |
| Combinación convexa | Pesos no negativos que suman 1. |
| RMSPE | Raíz del error cuadrático medio: tamaño típico de la brecha. |
| Placebo | Repetir el análisis donde no debería haber efecto. |

**Recorrido de la lección:** el problema → pesos a mano → optimizador → placebos → librería → diagnóstico → práctica.

### 1. El problema

Una sola ciudad implementa una política. No hay una ciudad gemela, y elegir «la más parecida» a ojo permite escoger la que da la respuesta que querés. El control sintético arma la gemela **mezclando** varias, con una regla escrita de antemano: copiar bien el pasado.

La intuición: si ningún color de la paleta coincide con el de la pared, mezclás varios hasta igualarlo. Después comparás cómo envejecen la pared y la mezcla.

### 2. Un ejemplo que se puede hacer a mano

| | Antes 1 | Antes 2 | Después |
|---|---|---|---|
| Tratada | 10 | 12 | 9 |
| Donante A | 8 | 10 | 11 |
| Donante B | 14 | 16 | 17 |

1. Buscar `w` tal que `w·8 + (1 − w)·14 = 10`. Sale `w = 2/3`.
2. Verificar el otro período previo: `(2/3)·10 + (1/3)·16 = 12`.
3. Proyectar: `(2/3)·11 + (1/3)·17 = 13`.
4. Efecto: `9 − 13 = −4`.

La tratada bajó de 12 a 9 (−3), pero el sintético dice que habría **subido** a 13.

### 3. El mismo mecanismo con un optimizador

Con 8 donantes y 20 períodos previos ya no se resuelve a ojo. Se minimiza el error previo con dos restricciones: `w ≥ 0` y `Σw = 1`. Simulamos una tratada que es mezcla de tres donantes y a la que restamos 4 desde el período 20.

```python
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(1)
T, T0, J = 30, 20, 8                          # períodos, períodos previos, donantes
tiempo = np.arange(T)
factores = np.column_stack([np.ones(T), tiempo / 10, np.sin(tiempo / 3)])
cargas = rng.uniform(0.5, 2.0, size=(J, 3)) * [10, 3, 2]
donantes = factores @ cargas.T + rng.normal(0, 0.3, size=(T, J))
w_real = np.array([0.5, 0.3, 0.2, 0, 0, 0, 0, 0])
efecto = np.where(tiempo >= T0, -4.0, 0.0)
tratada = donantes @ w_real + rng.normal(0, 0.3, T) + efecto

def pesos(objetivo, pool, hasta):
    """Pesos no negativos que suman 1 y ajustan el tramo previo."""
    k = pool.shape[1]
    perdida = lambda w: np.mean((objetivo[:hasta] - pool[:hasta] @ w) ** 2)
    res = minimize(perdida, np.full(k, 1 / k), method="SLSQP", bounds=[(0, 1)] * k,
                   constraints={"type": "eq", "fun": lambda w: w.sum() - 1},
                   options={"ftol": 1e-12, "maxiter": 500})
    return res.x

w = pesos(tratada, donantes, T0)
brecha = tratada - donantes @ w
print("pesos:", np.round(w, 2))
print("RMSPE previo:", round(float(np.sqrt(np.mean(brecha[:T0] ** 2))), 3))
print("efecto medio posterior:", round(float(brecha[T0:].mean()), 2))
```

![Serie de la unidad tratada y de su control sintético](img/sintetico.svg)

El optimizador asigna 0,52, 0,45 y 0,03, y el efecto medio posterior es −3,96 con RMSPE previo de 0,325. Notá que los pesos **no** son los verdaderos (0,5; 0,3; 0,2): con ruido y donantes de comportamiento parecido, varias mezclas ajustan casi igual. El efecto se recupera bien, pero no leas cada peso como una verdad.

Las restricciones evitan extrapolar. Si la tratada está por encima de todos los donantes, ninguna mezcla la alcanza, y el mal ajuste previo te lo dice.

Acá se ajusta solo con la trayectoria previa del resultado. El método de Abadie permite además usar covariables predictoras y ponderar su importancia.

### 4. ¿Es efecto o ruido? Placebos

No hay réplicas de la intervención, así que se fabrica una referencia: se hace de cuenta que **cada donante** fue el tratado. Para comparar con justicia se usa la razón entre RMSPE posterior y previo, porque una unidad mal ajustada tiende a tener brechas grandes siempre.

```python
def razon(brecha, corte):
    """RMSPE posterior dividido por RMSPE previo."""
    return float(np.sqrt(np.mean(brecha[corte:] ** 2) / np.mean(brecha[:corte] ** 2)))

unidades = np.column_stack([tratada, donantes])
razones = []
for i in range(unidades.shape[1]):            # placebo: cada unidad hace de "tratada"
    pool = np.delete(donantes, i - 1, axis=1) if i else donantes
    gap = unidades[:, i] - pool @ pesos(unidades[:, i], pool, T0)
    razones.append(razon(gap, T0))

posicion = sum(r >= razones[0] for r in razones)
print("razones:", np.round(razones, 1))
print("p de permutación:", posicion, "/", len(razones), "=", round(posicion / len(razones), 3))

# Placebo en el tiempo: fingir que la intervención fue en t = 14
w14 = pesos(tratada, donantes, 14)
falsa = tratada[14:T0] - donantes[14:T0] @ w14
print("efecto falso:", round(float(falsa.mean()), 2))
```

![Razón de RMSPE de la unidad tratada y de los placebos](img/placebos.svg)

La tratada tiene razón 12,2 y el placebo más alto llega a 4. Queda primera de 9: `p = 1/9 = 0,111`. Es el **menor valor posible** con 8 donantes. No es un fallo del código: con pocos donantes la evidencia tiene un techo. Para llegar a 0,05 necesitás al menos 20 unidades en total.

El **placebo en el tiempo** finge que la intervención fue en el período 14, usando solo datos anteriores al cambio real. El efecto falso es 0,04, prácticamente nulo, como debe ser.

### 5. Cómo se ve con pysyncon

No se ejecutó: `pysyncon` no está instalado.

```text
prep = Dataprep(foo=df, predictors=["gdp"], predictors_op="mean",
                dependent="y", unit_variable="region", time_variable="year",
                treatment_identifier="A", controls_identifier=["B", "C"],
                time_predictors_prior=range(1980, 1990),
                time_optimize_ssr=range(1980, 1990))
synth = Synth()
synth.fit(dataprep=prep)
synth.weights()
synth.path_plot(time_period=range(1980, 2000), treatment_time=1990)
synth.gaps_plot(time_period=range(1980, 2000), treatment_time=1990)
```

### 6. Variantes

**Synthetic DiD** agrega pesos sobre los períodos y permite una diferencia constante de nivel, como DiD. Las versiones con regularización admiten otros pesos y ayudan cuando hay muchos donantes.

### 7. Diagnóstico y cuándo usarlo

1. **¿El ajuste previo es malo?** No interpretes la brecha posterior.
2. **¿Algún donante sufrió la política o un shock propio?** Sacalo del pool.
3. **¿La política afecta a los vecinos?** Los donantes quedan contaminados.
4. **¿El resultado depende de un solo donante?** Repetí quitándolo (*leave-one-out*).
5. **¿El ajuste es perfecto con muy pocos períodos?** Puede estar copiando ruido.

Usalo con una o pocas unidades tratadas y un pasado largo. Con muchas unidades, DiD de la clase 190 suele ser más directo. En la **clase 192** cambia la pregunta: cómo expresar la incertidumbre como probabilidad sobre lo que no sabés.

> **Comprobá que entendiste:** ¿por qué los pesos se eligen mirando solo el período previo?

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Donantes valen 10 y 20; la tratada, 13. ¿Qué pesos la reproducen?
2. ¿Qué pasa si la tratada vale 25?
3. Con 19 donantes, ¿cuál es el menor p de permutación posible?
4. Un placebo en el tiempo da un efecto grande. ¿Qué concluís?

**Respuestas**

1. 0,7 y 0,3.
2. Queda fuera del rango: la mejor mezcla es 20 y el ajuste previo falla.
3. `1/20 = 0,05`.
4. El modelo no predice bien sin intervención; no confíes en el efecto estimado.

### Ideas para llevarte

- El control sintético es una mezcla de donantes que copia el pasado.
- El efecto es la brecha posterior entre lo observado y la mezcla.
- Sin buen ajuste previo no hay conclusión.
- La inferencia sale de placebos y su resolución depende de cuántos donantes hay.
- Los pesos pueden no ser únicos aunque el efecto sea estable.

## 📖 Definiciones y características

- **Tratado**: la única unidad que recibió intervención.
- **Donors**: pool de unidades no tratadas, idealmente similares pre.
- **Predictores**: covariables usadas para hacer matching pre.
- **`Dataprep`**: clase pysyncon que estructura input.
- **`Synth`**: optimizador que encuentra pesos.
- **Pre-RMSPE**: error de matching pre-período. Si alto, malo.
- **Post-RMSPE / Pre-RMSPE ratio**: indicador informal de magnitud del efecto.

## 📂 Dataset / recursos

- California Prop 99 smoking (Abadie's dataset clásico).
- Cualquier panel de países × años con una intervención.
- Librerías: `pysyncon`, `SparseSC` (Microsoft), `numpy`, `pandas`.

## 🧪 Ejercicios

1. **California Prop 99**: cargar dataset, definir tratado California, donors otros estados, pre 1970-1988, post 1989-2000.
2. **Path plot**: `synth.path_plot()` — California real vs sintética. Visualizar gap post-1989.
3. **Pesos**: imprimir `synth.weights()`. Verificar que solo few estados tienen peso > 0.
4. **Placebo in-space**: aplicar a cada otro estado; plot de gaps. California debe destacar.
5. **Placebo in-time**: tratamiento artificial en 1980 (9 años antes del real, 1989). Gap debería ser ≈ 0.

## 📝 Homework verificable

Estudio de caso: efecto de una política aplicada a 1 unidad (ej.: Brexit en UK, COVID lockdowns en una ciudad):

1. Dataset panel, 10+ donors, ≥ 5 años pre.
2. SCM con pysyncon.
3. Path + gap plots.
4. Placebo in-space.
5. Interpretación: ¿el efecto observado está en el extremo de la distribución placebo?

**Criterio de aceptación**: pre-RMSPE bajo (good fit); diagnóstico de placebo informativo; conclusión justificada.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Pre-RMSPE alto | Donors no comparables. **Fix**: filtrar donors irrelevantes, más predictores. |
| Pocos donors (<10) | Pesos no robustos. **Fix**: ampliar donor pool. |
| Predictores correlated → pesos inestables | **Fix**: SparseSC con regularización. |
| Reportar p-value clásico | No existe en SCM. **Fix**: placebo test ranks como inference. |
| Aplicar SCM a tratamiento gradual | SCM asume tratamiento discreto. **Fix**: Synthetic DiD o staggered methods. |

## ❓ Preguntas frecuentes

**❓ SCM vs DiD?**

DiD necesita "parallel trends"; SCM construye control sintético. SCM mejor cuando 1 tratado; DiD mejor con many.

**❓ Synthetic DiD cuándo?**

Combina virtudes: usable con many tratados + permite no-parallel trends. Default 2024+ en muchos casos.

**❓ Cuántos períodos pre necesarios?**

5-10 mínimo. Más es mejor para fit confiable.

**❓ SparseSC?**

Microsoft Research lib que extiende SCM a paneles grandes con regularización L2.

**❓ Bayesian SCM?**

Existe (Bayesian Structural Time Series — CausalImpact de Google). Otra alternativa.

## 🔗 Referencias

- Abadie, Diamond & Hainmueller (2010), *Synthetic Control Methods for Comparative Case Studies*, JASA.
- Doudchenko & Imbens (2016), *Balancing, Regression, Difference-in-Differences and Synthetic Control Methods*.
- Arkhangelsky et al. (2021), *Synthetic Difference-in-Differences*, AER.
- [pysyncon](https://github.com/sdfordham/pysyncon).
- [SparseSC (Microsoft)](https://github.com/microsoft/SparseSC).
- Google CausalImpact (R / Python ports).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-191-synthetic-control-method-pysyncon-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-191-synthetic-control-method-pysyncon-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 192 — Bayes intro: priors, posterior, MCMC con PyMC](../192-bayes-intro-priors-posterior-mcmc-con-pymc/README.md)
