# Clase 188 — Inferencia causal: DAGs, confounders, instrumentos

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: Pearl, *The Book of Why* + Hernán & Robins, *Causal Inference: What If* (libro gratuito, 2024) + Imbens & Rubin. ⏱️ Duración estimada: **95 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Distinguir **correlación de causalidad** con rigor: dibujar **DAGs** (Directed Acyclic Graphs), identificar **confounders**, **colliders** y **mediators**, aplicar el **backdoor criterion** para decidir qué variables controlar, y usar **variables instrumentales (IV)** cuando la randomización no es posible. Conocer la herramienta moderna **Double Machine Learning (DoubleML / EconML)** para estimar **ATE/CATE** con ML como nuisance estimator.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Dibujar un DAG para un problema de negocio e identificar los tres tipos de estructura: chain (X → M → Y), fork (X ← Z → Y, confounder), collider (X → C ← Y).
- Aplicar el **backdoor criterion** de Pearl: encontrar el conjunto mínimo de variables a controlar para identificar el efecto causal.
- Reconocer que controlar por un **collider** o un **mediator** introduce sesgo, NO lo elimina.
- Estimar ATE (Average Treatment Effect) con regresión + controles, IPW (Inverse Probability Weighting) y matching.
- Usar **2SLS (Two-Stage Least Squares)** con `linearmodels.iv` cuando hay un instrumento válido.
- Aplicar **Double Machine Learning** con `doubleml` / `econml` para estimar ATE/CATE con ML como nuisance (sin asumir linealidad).

## 🗺️ Temas

- Correlación ≠ causalidad: el clásico ejemplo "helado y ahogamientos" — confounder: temperatura.
- DAGs: nodos = variables, flechas = relación causal.
- 3 estructuras canónicas: chain, fork, collider.
- **Backdoor criterion**: bloquear todos los caminos no causales de X a Y; **no abrir** colliders.
- ATE = `E[Y | do(T=1)] - E[Y | do(T=0)]`. El "do" indica intervención, no observación.
- Identificación: ¿se puede expresar `E[Y | do(T)]` con datos observacionales? Si sí → estimar.
- IV: variable Z que afecta T pero NO a Y excepto vía T. Permite identificar el efecto cuando hay confounders no observados.
- **Complemento moderno**: Double Machine Learning (Chernozhukov et al. 2018) — usa ML para estimar las "nuisance functions" y separa la inferencia causal de la complejidad del fit.

## 📌 Versión profundizada — 2026

El tema moderno que antes vivía como complemento dentro de esta clase ahora tiene su(s) clase(s) propia(s) con patrón completo, ejercicios y homework:

- 👉 [Clase 189 — DoubleML / EconML: Machine Learning para causalidad](../189-doubleml-econml-ml-para-causalidad/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Tratamiento (`T`) | Lo que podrías cambiar: una campaña, un remedio, un precio. |
| Resultado (`Y`) | Lo que querés saber si cambia. |
| DAG | Dibujo de flechas «esto causa aquello», sin ciclos. |
| Confounder | Variable que causa a la vez `T` e `Y`. |
| Collider | Variable en la que chocan dos flechas. |
| Mediador | Variable en el camino entre `T` e `Y`. |
| Instrumento | Algo que empuja a `T`, no toca `Y` por otro lado y no comparte causas con `Y` (tampoco las no observadas). |

**Recorrido de la lección:** el problema → tres estructuras → ajuste a mano → qué controlar → instrumentos → diagnóstico → práctica.

### 1. El problema

Un hospital observa que quienes reciben un tratamiento se recuperan **menos** que quienes no. ¿El tratamiento hace daño, o se lo dan a los pacientes más graves? Los datos solos no distinguen las dos historias. Hace falta decir **cómo se generaron**, y eso es lo que dibuja el DAG.

La intuición: las flechas son cañerías por donde circula asociación. Querés dejar abierta solo la que va de `T` a `Y` y cerrar las demás.

### 2. Tres estructuras

![Tres estructuras causales: cadena, confounder y collider](img/estructuras.svg)

- **Cadena** (`T → M → Y`): la asociación circula. Controlar `M` la corta y borra esa parte del efecto.
- **Confounder** (`T ← Z → Y`): la asociación circula aunque `T` no cause nada. Controlar `Z` la corta.
- **Collider** (`T → C ← Y`): el camino está **cerrado**. Controlar `C` lo **abre**.

El collider es el menos intuitivo. Si para entrar a una carrera alcanza con tener buenas notas o ser buen deportista, entre los admitidos las dos cosas tienden a oponerse: quien no destaca en una tiene que destacar en la otra.

### 3. Un ajuste que se puede hacer a mano

| Gravedad | Tratados: recuperados / total | No tratados: recuperados / total |
|---|---|---|
| Leve | 90 / 100 (90 %) | 340 / 400 (85 %) |
| Grave | 200 / 400 (50 %) | 45 / 100 (45 %) |
| **Total** | 290 / 500 (58 %) | 385 / 500 (77 %) |

1. **Comparación ingenua:** `58 − 77 = −19` puntos. El tratamiento «parece» dañino.
2. **Dentro de cada gravedad:** `+5` puntos en los leves y `+5` en los graves.
3. **Promediar según la población total** (500 leves y 500 graves): `0,5·5 + 0,5·5 = +5` puntos.

Eso es el **ajuste por backdoor**: comparar dentro de cada valor del confounder y después promediar con los pesos de toda la población. El signo se dio vuelta porque los graves se tratan mucho más.

### 4. Qué controlar y qué no

Simulamos un mundo donde conocemos la respuesta (el efecto es 2), con un confounder y un collider.

```python
import numpy as np

rng = np.random.default_rng(0)
n = 20_000
z = rng.normal(size=n)                      # confounder: causa t y también y
t = z + rng.normal(size=n)
y = 2 * t + 3 * z + rng.normal(size=n)      # el efecto verdadero de t es 2
c = t + y + rng.normal(size=n)              # collider: lo causan t e y

def coef(objetivo, *columnas):
    """Coeficiente de la primera columna en una regresión lineal."""
    X = np.column_stack([np.ones(len(objetivo)), *columnas])
    return np.linalg.lstsq(X, objetivo, rcond=None)[0][1]

print("sin controlar:", round(coef(y, t), 3))
print("controlando z:", round(coef(y, t, z), 3))
print("controlando z y c:", round(coef(y, t, z, c), 3))
```

![Coeficiente estimado según las variables de control](img/controles.svg)

Sin controles sale 3,485: sobra la parte que aporta `z`. Controlando `z` sale 2,006. Si además se agrega `c`, cae a 0,497. **Más controles no es mejor.** El ajuste no te avisa: la regresión con `c` predice `y` mejor que las otras y estima peor el efecto.

La regla (criterio *backdoor*): elegí un conjunto que cierre todos los caminos que **entran** a `T` por detrás y que no incluya descendientes de `T`.

### 5. Cuando el confounder no se ve: variables instrumentales

Si `u` no está en los datos, no se puede controlar. Pero supongamos que existe un sorteo `w` (por ejemplo, un cupón) que empuja a la gente a tratarse.

A mano: el cupón sube la proporción de tratados de 20 % a 60 % (`+0,4`) y el gasto medio de 10 a 12 (`+2`). Como el cupón solo actúa a través del tratamiento, el efecto es `2 / 0,4 = 5`.

```python
u = rng.normal(size=n)                      # confounder NO observado
w = rng.normal(size=n)                      # instrumento: sorteado, solo mueve a t2
t2 = 0.8 * w + u + rng.normal(size=n)
y2 = 2 * t2 + 3 * u + rng.normal(size=n)

ingenuo = coef(y2, t2)
primera = coef(t2, w)                       # cuánto mueve w a t2
reducida = coef(y2, w)                      # cuánto mueve w a y2
print("OLS:", round(ingenuo, 3))
print("primera etapa:", round(primera, 3), "forma reducida:", round(reducida, 3))
print("IV:", round(reducida / primera, 3))
```

OLS da 3,138 cuando la verdad es 2. El cociente entre la **forma reducida** (1,658) y la **primera etapa** (0,81) da 2,047. Con un solo instrumento y sin otros controles, esto coincide con 2SLS.

Tres condiciones; de ellas, la relevancia es la que se puede comprobar directamente con los datos:

1. **Relevancia:** `w` mueve a `T`. Se mira la primera etapa.
2. **Exclusión:** `w` no afecta a `Y` por otro camino. Es un argumento de dominio.
3. **Independencia:** `w` no comparte causas con `Y`. El sorteo la garantiza.

Si el efecto cambia entre personas, el instrumento estima el efecto **local**: el de quienes cambian de conducta por el instrumento, siempre que nadie haga lo contrario de lo que el instrumento empuja.

### 6. Diagnóstico y límites

1. **¿El estimado cambia mucho al agregar un control?** Antes de celebrar, ubicá esa variable en el DAG.
2. **¿Una variable se midió después del tratamiento?** Sospechá que es mediador o collider.
3. **¿La primera etapa es débil?** Dividís por un número cercano a cero y el resultado se vuelve inestable.
4. **¿Hay grupos donde todos o nadie se trata?** No hay con quién comparar (falta de *overlap*).

Usalo cuando no podés aleatorizar y podés defender un DAG. Si podés hacer un experimento, hacelo. En la **clase 189** el ajuste lineal se reemplaza por modelos de machine learning para confounders con formas complicadas.

> **Comprobá que entendiste:** ¿por qué controlar una variable puede crear una asociación que no existía?

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. En `publicidad → visitas → ventas`, ¿controlás las visitas para medir el efecto total de la publicidad?
2. En la tabla de gravedad, si la población fuera 80 % leve, ¿cuánto da el efecto ajustado?
3. Un instrumento sube el tratamiento en 0,1 y el resultado en 0,3. ¿Cuál es el estimado?
4. Solo analizás clientes que respondieron una encuesta, y responder depende de `T` y de `Y`. ¿Qué problema hay?

**Respuestas**

1. No: es un mediador y le quitarías al efecto la parte que pasa por las visitas.
2. `+5` puntos, porque el efecto es igual en los dos grupos; con efectos distintos, el promedio cambiaría.
3. `0,3 / 0,1 = 3`.
4. Estás condicionando en un collider: es sesgo de selección.

### Ideas para llevarte

- La causalidad necesita supuestos explícitos; el DAG los deja a la vista.
- Controlar confounders ayuda; controlar colliders o mediadores puede arruinar el estimado.
- Ajustar es comparar dentro de grupos y promediar.
- Un instrumento esquiva confounders no observados, a cambio de supuestos que no se prueban.
- El ajuste del modelo no dice si el coeficiente es causal.

## 📖 Definiciones y características

- **DAG**: grafo dirigido acíclico que representa relaciones causales. Cada flecha es una hipótesis causal.
- **Confounder (fork)**: `T ← Z → Y`. Z causa tanto T como Y; controlando Z se identifica el efecto.
- **Collider**: `T → C ← Y`. Controlar C **introduce** asociación espuria (sesgo de selección). Ejemplo clásico: Berkson's bias.
- **Mediator (chain)**: `T → M → Y`. Controlar M **bloquea** el efecto causal indirecto y solo deja el directo (a veces útil, a veces no).
- **Backdoor criterion** (Pearl): un set Z de variables identifica el efecto causal de T sobre Y si: (a) bloquea todos los caminos backdoor (que empiezan con flecha entrando a T), y (b) no contiene descendientes de T.
- **ATE (Average Treatment Effect)**: `E[Y(1) - Y(0)]` — efecto promedio si todos vs nadie recibiera tratamiento.
- **CATE (Conditional ATE)**: `E[Y(1) - Y(0) | X=x]` — efecto para individuos con características X=x.
- **Instrumento (IV)**: variable Z que satisface (a) **relevancia** (afecta a T), (b) **exclusión** (no afecta Y excepto vía T), (c) **independencia** (no comparte confounders con Y, ni observados ni no observados).
- **2SLS**: estima IV ajustando `T = αZ + ε₁` (1ª etapa), reemplazando `T̂` en `Y = θT̂ + ε₂` (2ª etapa).
- **DML**: ML para nuisance + Neyman-orthogonal score + cross-fitting → inferencia causal robusta.

## 📂 Dataset / recursos

- Ejemplos simulados de Pearl: smoking-cancer con tar como mediator.
- `econml.data.dgps` para datos sintéticos con efectos heterogéneos conocidos.
- Lalonde 1986 (NSW job training program) — clásico de causal inference.
- Librerías: `doubleml`, `econml`, `linearmodels`, `pgmpy` (DAG inference), `dowhy` (Microsoft, framework completo).

## 🧪 Ejercicios

1. **DAG en código**: con `pgmpy` (o `networkx`), definí un DAG con T, Y, Z (confounder), C (collider). Identificá visualmente paths y aplicá `dowhy` para encontrar el adjustment set.
2. **Sesgo del collider**: simulá `T ~ N(0,1)`, `Y ~ N(T, 1)`, `C = T + Y + ε`. Estimá `Y ~ T` sin controlar C y controlando C. Mostrá que controlar el collider **destruye** la relación causal.
3. **Backdoor ajustando confounder**: simulá `Z, T = f(Z) + ε, Y = 2T + 3Z + δ`. OLS `Y ~ T` sesgado. OLS `Y ~ T + Z` recupera el 2.
4. **2SLS**: simular un IV `Z → T → Y` con confounder no observado entre T y Y. Aplicar `linearmodels.iv.IV2SLS.from_formula('Y ~ 1 + [T ~ Z]', data).fit()`. Recuperar el efecto verdadero.
5. **DML con random forest**: dataset sintético con confounders no lineales. Comparar OLS ingenuo vs OLS con polinomios vs `DoubleMLPLR(ml_l=RF, ml_m=RF)`. Verificar que DML es el menos sesgado.

## 📝 Homework verificable

Sobre un dataset simulado de "efecto de un programa de capacitación sobre salario":

1. Generar `X` (edad, educación, experiencia) como confounders. Generar `T` (participa) con `P(T|X)` no trivial. Generar `Y` con efecto causal `θ_true = 2_000`.
2. Estimar el efecto con: (a) diferencia ingenua de medias, (b) OLS con controles lineales, (c) DoubleML con RF.
3. Comparar contra `θ_true`. Reportar bias y IC95 %.
4. Dibujar el DAG (puede ser un comentario con notación o un grafo simple).
5. Discutir en 3 líneas qué pasaría si hubieras controlado por un mediator (ej.: "horas trabajadas").

**Criterio de aceptación**: DML debe recuperar `θ_true ± 200`. OLS lineal puede estar sesgado si la relación X→Y no es lineal. La diferencia ingenua debe estar fuertemente sesgada. La discusión debe mencionar que controlar un mediator quita del estimado la parte del efecto que pasa por él.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Controlo "todo lo que tengo" en la regresión para "estar seguro" | Si entre esos hay colliders o mediators, **introducís sesgo**. **Fix**: dibujar DAG primero, aplicar backdoor criterion. |
| Asumo que el coeficiente OLS es causal cuando hay confounders no observados | No lo es. **Fix**: IV (si tenés instrumento), DiD (con paneles), o decir explícitamente que la estimación es asociacional. |
| Uso un instrumento débil (correlación con T < 0.1) | 2SLS con IV débil tiene sesgo y SE inflado. **Fix**: F-statistic de la 1ª etapa ≥ 10 (regla práctica de Staiger y Stock). |
| `doubleml` con `n_folds=2` y muestra chica | Cross-fitting con pocos folds no estabiliza. **Fix**: `n_folds=5` mínimo. |
| Interpreto un coeficiente OLS como ATE sin verificar identificación | OLS = ATE solo bajo unconfoundedness. **Fix**: dibujar DAG y justificar. |

## ❓ Preguntas frecuentes

**❓ ¿Cómo sé si dibujé bien el DAG?**

No hay método estadístico para validarlo completamente — el DAG codifica supuestos sustantivos (de dominio). Lo que sí podés hacer: **falsificación condicional** — el DAG implica ciertas independencias condicionales; testealas con los datos y si fallan, el DAG está mal. `dowhy.refute_estimate` automatiza muchos refutation tests.

**❓ ¿IV o DML cuando tengo ambos?**

Si tenés un IV válido y confiable, IV es **identificación más fuerte** (resiste confounders no observados). DML solo aguanta confounders observados. Lo ideal: triangular con ambos.

**❓ ¿Causal forest vs random forest clásico?**

Causal forest no minimiza error de predicción; elige divisiones que **maximizan** la diferencia de efecto causal entre los nodos hijos. Así cada hoja agrupa unidades con efecto similar.

**❓ ¿Qué tan robusto es DML a especificación errónea?**

Depende del score. El AIPW (modelo IRM) es **doubly robust**: alcanza con que uno de los dos modelos sea correcto. El score *partialling-out* de PLR es **ortogonal** (tolera errores pequeños en ambos nuisances), pero no es doubly robust en ese sentido. Ninguno corrige confounders no observados.

**❓ ¿Inferencia causal con datos observacionales puede reemplazar un RCT?**

No completamente. RCT randomiza el tratamiento → corta todas las flechas backdoor por diseño. Observacional siempre depende de supuestos no testables (unconfoundedness, IV exclusion). El estándar es: RCT cuando se puede; cuasi-experimental (DiD, IV, RDD) cuando no; y reportar sensitivity analyses.

## 🔗 Referencias

- Pearl, J. (2018), *The Book of Why* — intuición sin matemática pesada.
- Pearl, J., Glymour, M. & Jewell, N. (2016), *Causal Inference in Statistics: A Primer* — el libro técnico corto.
- Hernán, M. & Robins, J. (2024), *Causal Inference: What If*. [Libro gratuito](https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/).
- Chernozhukov et al. (2018), *Double/Debiased Machine Learning for Treatment and Structural Parameters*, Econometrics Journal.
- [doubleml docs](https://docs.doubleml.org/) (Python + R).
- [EconML docs](https://econml.azurewebsites.net/) — Microsoft Research.
- [DoWhy](https://www.pywhy.org/dowhy/) — framework de identificación + estimación + refutación.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-188-inferencia-causal-dags-confounders-instrumentos-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-188-inferencia-causal-dags-confounders-instrumentos-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 189 — DoubleML / EconML: Machine Learning para causalidad](../189-doubleml-econml-ml-para-causalidad/README.md)
