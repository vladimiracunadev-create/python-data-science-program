# Clase 184 — BCa bootstrap y APIs modernas de scipy

> Parte: **3 — Estadística Inferencial y Causal** · Fuente: Efron (1987) BCa + DiCiccio & Efron (1996) + [scipy.stats.bootstrap docs](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bootstrap.html). ⏱️ Duración estimada: **75 min**.

> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Profundizar el **BCa (Bias-Corrected and accelerated) bootstrap** —el default moderno (Efron 1987)— y las **APIs modernas de scipy** (`scipy.stats.bootstrap` ≥ 1.7, `scipy.stats.permutation_test` ≥ 1.8). Cubrir las correcciones que BCa hace sobre percentile clásico: **bias correction** (z₀) y **acceleration** (a) vía jackknife.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Diferenciar bootstrap **percentile** vs **basic** vs **BCa**.
- Calcular `z₀` (bias correction) y `a` (acceleration) manualmente.
- Aplicar `scipy.stats.bootstrap((data,), statistic, method='BCa', n_resamples=10_000)`.
- Aplicar `permutation_test` para p-value de comparación de 2 grupos sin paramétrica.
- Reconocer cuándo BCa importa: estadísticos no lineales, distribuciones asimétricas.

## 🗺️ Temas

- Percentile bootstrap: cuantiles directos. Sub-cubre con asimetría.
- Basic bootstrap: reflexión `2θ̂ - q_{1-α/2}`.
- BCa: corrige bias (`z₀`) y aceleración (`a` vía jackknife).
- Studentized bootstrap: estandariza cada remuestra con su propio SE (bootstrap-t).
- Scipy.stats.bootstrap API.
- Permutation test exacto.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Percentile | Intervalo con los cuantiles directos de la distribución bootstrap. |
| Basic | El percentile reflejado alrededor del estimador. |
| `z₀` | Corrección de sesgo: cuánto se descentra la nube bootstrap. |
| `a` | Aceleración: cuánto cambia el error estándar según el valor del parámetro. |
| Jackknife | Recalcular el estadístico dejando afuera un dato por vez. |

**Recorrido de la lección:** el problema → tres intervalos → BCa paso a paso → cobertura real → la API → práctica.

### 1. El problema

La clase 183 usó los cuantiles de las remuestras como intervalo. Funciona bien si la distribución del estimador es simétrica y está centrada. Con datos muy asimétricos (ingresos, tiempos de respuesta) la media y su error estándar se mueven juntos: las muestras con media baja también parecen poco dispersas, y el intervalo queda corto, sobre todo por arriba.

### 2. La intuición

Imaginá una balanza que marca un poco corrido y cuyo error crece con el peso. No alcanza con sumar y restar lo mismo: hay que corregir el centro (`z₀`) y estirar más un lado que otro (`a`). BCa hace eso **eligiendo otros cuantiles** de la misma distribución bootstrap.

### 3. Tres intervalos para la misma muestra

```python
import numpy as np
from scipy import stats

x = np.random.default_rng(3).lognormal(0, 1, 40)  # muy asimétrica
for metodo in ("percentile", "basic", "BCa"):
    ci = stats.bootstrap((x,), np.mean, n_resamples=10_000, method=metodo,
                         rng=np.random.default_rng(1)).confidence_interval
    print(metodo, round(float(ci.low), 3), round(float(ci.high), 3))
print("media", round(float(x.mean()), 3))
```

La muestra son 40 valores lognormales, con media 2.102.

![Intervalos percentile, basic y BCa para una muestra asimétrica](img/tres-intervalos.svg)

| Método | Límite inferior | Límite superior |
|---|---|---|
| percentile | 1.08 | 3.697 |
| basic | 0.507 | 3.124 |
| BCa | 1.262 | 4.802 |

Basic calcula `(2θ̂ − q_alto, 2θ̂ − q_bajo)`: con `θ̂ = 2.102`, `2·2.102 − 3.697 = 0.507`. Como refleja, estira el intervalo hacia el lado **contrario** al de la cola de los datos. BCa se desplaza hacia la cola larga.

### 4. BCa a mano

1. **Sesgo.** Contá qué fracción de las remuestras queda por debajo de `θ̂` y pasala a escala normal: `z₀ = Φ⁻¹(fracción)`. Si es exactamente la mitad, `z₀ = 0`.
2. **Aceleración.** Calculá el estadístico dejando afuera cada dato (jackknife). Con `d = promedio − valor_i`, `a = Σd³ / (6·(Σd²)^1.5)`.
3. **Nuevos niveles.** Para `z = ±1.96`: `Φ(z₀ + (z₀ + z) / (1 − a·(z₀ + z)))`.
4. **Intervalo.** Tomá esos cuantiles de las remuestras.

Un control de la fórmula: si `z₀ = 0` y `a = 0`, los niveles vuelven a ser 2.5 % y 97.5 %, es decir, el percentile.

```python
rng = np.random.default_rng(1)
boot = rng.choice(x, size=(10_000, len(x))).mean(axis=1)
hat = x.mean()

z0 = stats.norm.ppf(np.mean(boot < hat))                  # sesgo
jack = np.array([np.delete(x, i).mean() for i in range(len(x))])
d = jack.mean() - jack
a = np.sum(d**3) / (6 * np.sum(d**2) ** 1.5)              # aceleración
z = stats.norm.ppf([0.025, 0.975])
niveles = stats.norm.cdf(z0 + (z0 + z) / (1 - a * (z0 + z)))
print(round(float(z0), 3), round(float(a), 3), np.round(niveles, 4))
print(np.round(np.quantile(boot, niveles), 3))            # intervalo BCa
```

Resultado: `z₀ = 0.142`, `a = 0.131` y niveles **9.21 %** y **99.88 %** en lugar de 2.5 % y 97.5 %. El intervalo es `[1.262, 4.802]`, igual al de scipy porque se usó la misma semilla y el mismo número de remuestras.

Fijate que el nivel superior es 99.88 %: depende de muy pocas remuestras (alrededor de 12 de 10 000). Por eso BCa necesita muchas; con pocas, el extremo es inestable.

### 5. ¿Cumple lo que promete?

Como los datos son simulados, conocemos la media real (`e^0.5`) y podemos contar aciertos:

```python
rng = np.random.default_rng(10)
datos = rng.lognormal(0, 1, (2000, 30))           # 2 000 muestras de n = 30
real = np.exp(0.5)                                # media verdadera
for metodo in ("percentile", "basic", "BCa"):
    ci = stats.bootstrap((datos,), np.mean, axis=-1, n_resamples=2000,
                         method=metodo, rng=np.random.default_rng(2)).confidence_interval
    cubre = np.mean((ci.low <= real) & (real <= ci.high))
    print(metodo, round(float(cubre), 3))
```

![Cobertura real de los tres métodos para la media de datos lognormales](img/cobertura-bootstrap.svg)

| Método | Cobertura (nominal 0.95) |
|---|---|
| percentile | 0.868 |
| basic | 0.841 |
| BCa | 0.877 |

Esta es la parte que suele omitirse: BCa **mejora poco** y ninguno llega al 95 %. Con `n = 30` y una cola así de larga, la muestra a menudo no contiene los valores grandes que determinan la media, y remuestrear no los puede recuperar. «Corregido» no significa «exacto».

El resultado depende del estadístico y de la distribución. No lo generalices: simulá un caso parecido al tuyo si la decisión es importante.

### 6. La API y cuándo usar cada método

- `bootstrap((x,), np.mean)`: los datos van en una **tupla**.
- `method="BCa"` es el valor por defecto.
- Si tu función acepta `axis`, `vectorized=True` evita un bucle en Python y suele ser mucho más rápido.
- `paired=True` para pares como `(y_true, y_proba)`.
- El resultado trae `confidence_interval`, `standard_error` y `bootstrap_distribution`.
- Pasá `rng=` para reproducibilidad (en versiones anteriores de scipy el argumento es `random_state`).

| Situación | Elección razonable |
|---|---|
| Distribución bootstrap simétrica | percentile suele alcanzar |
| Asimetría o sesgo, estadístico suave | BCa |
| Estadístico muy caro | percentile (el jackknife de BCa agrega `n` cálculos) |
| Proporción | Wilson (clase 182) |
| Series temporales | block bootstrap |

**Diagnóstico.** Un intervalo `nan` o un `DegenerateDataWarning` suele indicar que todas las remuestras dan el mismo valor (muestra constante o un AUC perfecto). Antes de confiar en el resultado, graficá `bootstrap_distribution`.

Para comparar dos grupos, `permutation_test` (clase 183) entrega el p-value; BCa sobre la diferencia indica su magnitud.

En la **clase 185** pasás de analizar datos ya recogidos a decidir **cuántos** recoger.

### Practicá antes de los ejercicios

1. Si el 50 % de las remuestras queda debajo de `θ̂`, ¿cuánto vale `z₀`?
2. ¿Qué intervalo obtenés con BCa si `z₀ = a = 0`?
3. Con `θ̂ = 10` y percentile `[8, 15]`, ¿cuál es el basic?
4. Un colega dice que BCa garantiza 95 % de cobertura. ¿Qué respondés?

**Respuestas**

1. Cero.
2. El percentile.
3. `[20 − 15, 20 − 8] = [5, 12]`.
4. Que es una aproximación; en la simulación de arriba cubrió 87.7 %.

### Ideas para llevarte

- BCa no cambia las remuestras: cambia qué cuantiles lee.
- `z₀` corrige el centro y `a` la asimetría del error.
- Basic puede moverse en dirección opuesta a BCa.
- Ningún bootstrap compensa una muestra que no vio la cola.

## 📖 Definiciones y características

- **`z₀`**: `Φ⁻¹(P(θ*_b ≤ θ̂))` — fracción de bootstraps por debajo del estimador.
- **`a` (acceleration)**: estima cómo SE depende del parámetro. Calculado con jackknife.
- **BCa interval**: percentiles ajustados `α₁, α₂` función de `z₀, a, z_{α/2}`.
- **`scipy.stats.bootstrap` desde 1.7**: vectorizable, BCa default; devuelve IC, SE y la distribución bootstrap.
- **`permutation_test`**: re-mezcla labels bajo H₀, calcula stat distribution.

## 📂 Dataset / recursos

- Datos lognormales sintéticos.
- `seaborn.load_dataset('diamonds')` para mediana de price.
- Librerías: `scipy.stats`, `numpy`, `matplotlib`.

## 🧪 Ejercicios

1. **Tres ICs**: para mediana de `x = rng.lognormal(0, 1, 100)`, calcular IC con percentile, basic, BCa. Comparar.
2. **z₀ a mano**: implementar `z₀ = ppf((B_below_θ̂) / B)`. Verificar contra scipy.
3. **`a` con jackknife**: implementar leave-one-out para cada `θ̂_(i)`. Calcular `a`.
4. **Cobertura empírica**: 1000 datasets `Exp(1)`, n=25; cobertura percentile vs BCa. BCa más cerca de 95 %.
5. **Permutation_test**: comparar dos lognormales con tamaño efecto chico. P-value exacto.

## 📝 Homework verificable

IC del AUC de un clasificador binario:

1. `LogisticRegression` en breast cancer. AUC en test.
2. Bootstrap BCa de `(y_test, y_proba)`: 5000 resamples.
3. Reportar `AUC [BCa 95% CI]`.
4. Comparar con percentile bootstrap (suele salir más estrecho).

**Criterio de aceptación**: BCa CI asimétrico (refleja asimetría de AUC cerca de 1.0); más amplio que percentile.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| BCa con `n_resamples=100` | Inestable. **Fix**: ≥ 5000, idealmente 10000. |
| Estadístico no vectorizable lento | Bootstrap es O(B). **Fix**: `vectorized=False` en scipy si statistic no vectoriza. |
| Bootstrap sobre serie temporal | Asume independencia. **Fix**: block bootstrap (clase de series). |
| `permutation_test` n_resamples=999 | Resolución del p-value `1/(n+1)`. **Fix**: 10_000+. |
| Reportar percentile vs BCa indistintamente | BCa suele acercarse más a la cobertura nominal, sin garantizarla. **Fix**: documentar el método. |

## ❓ Preguntas frecuentes

**❓ Cuándo BCa importa?**

Con estadísticos sesgados (mediana en asimetría) o n chico. Para media + n grande, percentile basta.

**❓ Studentized bootstrap mejor que BCa?**

A veces. Requiere SE del SE → bootstrap doble → costoso. BCa es el compromiso pragmático.

**❓ Para IC de proporciones?**

Wilson o Clopper-Pearson son específicos y mejores que bootstrap genérico.

**❓ `vectorized=True` en scipy?**

Si tu statistic acepta `axis=`, sí — suele ser mucho más rápido.

**❓ Block bootstrap para series?**

`scipy` no lo tiene; `arch.bootstrap.MovingBlockBootstrap` sí.

## 🔗 Referencias

- Efron (1987), *Better Bootstrap Confidence Intervals*, JASA.
- DiCiccio & Efron (1996), *Bootstrap Confidence Intervals*, Statistical Science.
- [`scipy.stats.bootstrap`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.bootstrap.html).
- [`scipy.stats.permutation_test`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.permutation_test.html).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-184-bca-bootstrap-scipy-permutation-test-moderno-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-184-bca-bootstrap-scipy-permutation-test-moderno-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 185 — A/B testing: tamaño de muestra, poder estadístico](../185-a-b-testing-tamano-de-muestra-poder-estadistico/README.md)
