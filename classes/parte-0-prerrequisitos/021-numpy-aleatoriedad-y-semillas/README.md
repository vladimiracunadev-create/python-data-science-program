# Clase 021 — NumPy: aleatoriedad y semillas

> Parte: **0 — Prerrequisitos** · Fuente: *Numerical Recipes* cap. 7 (Random Numbers) · NumPy `random.Generator` docs.
> ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno genere números aleatorios **reproduciblemente** con el API moderno (`np.random.default_rng(seed)`), use las distribuciones más comunes (uniforme, normal, Bernoulli, Poisson, exponencial), y entienda por qué la reproducibilidad es no-negociable en ciencia de datos.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Crear un `Generator`** con `np.random.default_rng(seed)` y usarlo para reproducibilidad.
2. **Generar muestras** de uniforme, normal, integers, binomial, Poisson, exponencial.
3. **Permutar y muestrear** sin/con reemplazo con `permutation` y `choice`.
4. **Reproducir** un experimento exactamente con el mismo seed.
5. **Saber por qué** se prefiere `Generator` a `np.random.seed()` (API legacy).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | `np.random.default_rng(seed)` | El API moderno (Generator-based, PCG64). |
| 2 | Distribuciones continuas: uniform, normal, exponential, gamma, beta | Las más usadas en simulación. |
| 3 | Distribuciones discretas: integers, binomial, poisson | Conteos y procesos. |
| 4 | `permutation` y `choice` | Mezclar y muestrear. |
| 5 | Reproducibilidad: por qué importa | Misma cosa con mismo seed. |
| 6 | Múltiples generadores independientes | Evita interferencia entre experimentos. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Número pseudoaleatorio | Lo produce un algoritmo, pero se comporta como azar. |
| Semilla (`seed`) | El punto de partida de la secuencia. |
| Generador (`rng`) | El objeto que entrega los números y recuerda por dónde va. |
| Distribución | La regla que dice qué valores son más o menos probables. |
| Muestra | Un subconjunto de datos observados. |
| Bootstrap | Remuestrear la propia muestra para medir la incertidumbre. |

**Recorrido de la lección:** el problema → la intuición → semillas → distribuciones → mezclar y elegir → Monte Carlo → bootstrap → práctica.

### 1. El problema

Se usa azar para separar datos de entrenamiento y prueba, inicializar modelos o simular escenarios. Si cada ejecución da algo distinto, no podés saber si un resultado mejoró por tu cambio o por suerte.

### 2. La intuición

Imaginá un libro enorme de números desordenados. La semilla es la página donde empezás a leer. Quien empieza en la misma página lee los mismos números. El generador es el señalador: avanza con cada lectura.

### 3. Semillas en código

```python
import numpy as np

a = np.random.default_rng(42)
b = np.random.default_rng(42)

primera = a.integers(1, 7, size=5)   # dados: 1 a 6, el 7 queda afuera
segunda = b.integers(1, 7, size=5)
print(primera)
print(np.array_equal(primera, segunda))   # True: misma semilla
print(a.integers(1, 7, size=5))           # otra tirada: el generador avanzó
```

Creá el generador **una vez**, al principio, y pasalo a las funciones que lo necesiten. Si lo recreás dentro de un bucle con la misma semilla, vas a repetir siempre lo mismo.

La reproducibilidad exacta requiere el mismo código, las mismas llamadas en el mismo orden y la misma versión de NumPy: `Generator` no garantiza que la secuencia se conserve entre versiones. Anotá semilla y versión.

### 4. Distribuciones

```python
rng = np.random.default_rng(42)

uniforme = rng.uniform(0, 1, 100_000)      # todo el intervalo por igual
normal = rng.normal(5, 2, 100_000)         # campana: media 5, desvío 2
monedas = rng.binomial(10, 0.5, 100_000)   # caras en 10 tiros
llegadas = rng.poisson(4, 100_000)         # eventos por intervalo, promedio 4

for nombre, x in [("uniforme", uniforme), ("normal", normal),
                  ("binomial", monedas), ("poisson", llegadas)]:
    print(nombre, x.mean().round(2), x.std().round(2))
```

Compará con la teoría: medias 0.5, 5, 5 y 4; desvíos cercanos a 0.29, 2, 1.58 y 2. No tienen por qué coincidir exactamente porque son muestras.

### 5. Mezclar y elegir

```python
rng = np.random.default_rng(7)
datos = np.arange(10)

mezcla = rng.permutation(datos)                       # copia mezclada
sin_repetir = rng.choice(datos, size=4, replace=False)
con_repetir = rng.choice(datos, size=10, replace=True)

print(mezcla)
print(sin_repetir)
print(len(np.unique(con_repetir)))   # cuántos distintos salieron

prueba, entrenamiento = mezcla[:3], mezcla[3:]
print(np.intersect1d(prueba, entrenamiento).size)   # 0: no se pisan
```

Con `replace=False` es sacar cartas sin devolverlas; con `True`, devolver cada carta antes de sacar la siguiente.

### 6. Monte Carlo: calcular tirando al azar

Un círculo de radio 1 ocupa `π/4` del cuadrado de lado 2 que lo contiene. Si tirás puntos al azar, la fracción que cae dentro estima ese cociente.

![Puntos al azar dentro y fuera de un círculo inscrito en un cuadrado](img/monte-carlo.svg)

```python
rng = np.random.default_rng(42)
for n in [600, 10_000, 1_000_000]:
    p = rng.uniform(-1, 1, size=(n, 2))
    estimado = 4 * ((p**2).sum(axis=1) <= 1).mean()
    print(n, estimado, round(float(abs(estimado - np.pi)), 4))
```

El error típico baja como `1/√N`: para reducirlo diez veces hacen falta cien veces más puntos. En una corrida particular no tiene por qué bajar en cada paso.

### 7. Bootstrap: ¿cuánto puede variar mi promedio?

Tenés **una** muestra de 30 valores. Simulás otras sorteando 30 valores de ella con reemplazo, y calculás la media de cada una.

![Histograma de cinco mil medias remuestreadas con su intervalo central](img/bootstrap.svg)

```python
rng = np.random.default_rng(42)
muestra = rng.normal(50, 10, 30)
remuestras = rng.choice(muestra, size=(5000, 30), replace=True)
medias = remuestras.mean(axis=1)

print(muestra.mean().round(2))
print(np.percentile(medias, [2.5, 97.5]).round(1))   # intervalo aproximado del 95 %
```

El intervalo expresa la incertidumbre del promedio, no el rango donde caen los datos individuales. El método supone que la muestra representa a la población y que las observaciones son independientes: no corrige un muestreo sesgado.

**Diagnóstico:** si los resultados cambian entre ejecuciones, buscá un `default_rng()` sin semilla, otra biblioteca con su propio generador o celdas de notebook ejecutadas en otro orden. Probá además varias semillas: una conclusión que depende de una sola es frágil. Este generador no sirve para contraseñas; para eso está el módulo `secrets`.

**Puente:** terminaste el bloque de NumPy. En la **clase 022** empieza pandas, que agrega etiquetas a filas y columnas.

### Practicá antes de los ejercicios

1. ¿Qué valores puede dar `rng.integers(0, 3)`?
2. Dos generadores con semilla 5, ¿dan la misma primera muestra con las mismas llamadas?
3. ¿Qué muestreo usa el bootstrap, con o sin reemplazo?
4. Para reducir diez veces el error de Monte Carlo, ¿cuánto crece N?

**Respuestas**

1. 0, 1 o 2.
2. Sí, en la misma versión de NumPy.
3. Con reemplazo.
4. Cien veces.

### Ideas para llevarte

- Usá `default_rng(semilla)` y reutilizá el objeto.
- Registrá semilla y versión.
- Una muestra se parece a su distribución, no la copia.
- La semilla hace repetible un resultado, no más cierto.

## 📖 Definiciones y características

**Generador pseudoaleatorio (PRNG)**
: Algoritmo determinístico que produce secuencia que *parece* aleatoria. Con la misma semilla (seed) produce la misma secuencia → **reproducible**. NumPy usa PCG64 en `default_rng`.

**Seed (semilla)**
: Estado inicial del PRNG. Mismo seed y mismas llamadas → misma secuencia con la misma versión de NumPy. Es la base de la reproducibilidad científica.

**`np.random.default_rng(seed)`**
: API moderno (NumPy 1.17+). Devuelve `Generator` independiente — no toca estado global, múltiples generadores no se interfieren. Es la opción recomendada frente a `np.random.seed()` + funciones globales (legacy).

**Distribuciones continuas comunes**
: `uniform(lo, hi)`, `normal(μ, σ)`, `exponential(scale)`, `gamma(shape, scale)`, `beta(a, b)`. Cada una con parámetros que controlan ubicación y dispersión.

**Distribuciones discretas**
: `integers(lo, hi)` (uniforme discreto), `binomial(n, p)` (éxitos en n trials), `poisson(λ)` (eventos en intervalo).

**Bootstrap**
: Técnica: resampleas con reemplazo del sample original B veces, recalculas el estadístico → obtienes distribución empírica del estimador. Sin asumir CLT ni normalidad.

## 📂 Dataset / recursos

Sintético: simulación Monte Carlo. Sin descarga.

## 🧪 Ejercicios

**1.** **Reproducibilidad.** Crea 2 rngs con `seed=42`, genera 1000 normales con cada uno. Verifica que son idénticos.

**2.** **Distribuciones.** Genera 10000 muestras de: uniforme [0,1], normal(5,2), exponential(λ=1/3), poisson(λ=4). Calcula media y std empírica y compara con teórica.

**3.** **Monte Carlo de π.** Estima π lanzando puntos en un cuadrado 2×2 y contando cuántos caen dentro del círculo unitario. Compara con π real.

**4.** **Bootstrap.** Dado un sample de 30 valores, estima la distribución de la media por bootstrap (1000 resamples con reemplazo).

**5.** **Permutación.** Mezcla un array de 100 elementos con `permutation`. Verifica que es la misma cuando usas el mismo seed.

## 📝 Homework verificable

Notebook con: (a) Monte Carlo de π con N=10k, 100k, 1M reportando error; (b) bootstrap de la media de un sample (95% CI vs CLT); (c) demo de reproducibilidad con dos rngs; (d) tabla comparando momento empírico vs teórico para 4 distribuciones.

**Criterio de aceptación:** MC converge a π. Bootstrap CI similar al CLT. Reproducibilidad exacta.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Pongo seed pero el resultado cambia entre corridas | Probablemente otra librería (sklearn, pytorch) usa su propio PRNG. **Fix**: setea seed en cada lib que uses, o pasa el `rng` explícito a funciones que lo acepten. |
| `np.random.seed(42)` no funciona como antes | Es la API legacy: sigue disponible, pero su secuencia no coincide con la de `default_rng`. **Fix**: migra a `rng = np.random.default_rng(42); rng.normal(...)`. |
| `rng.choice(arr, size=N, replace=False)` falla con `ValueError: Cannot take a larger sample than population when 'replace=False'` | Pediste más muestras únicas que elementos disponibles. **Fix**: aumenta `arr` o usa `replace=True`. |
| Genero millones de números 'aleatorios' y mi laptop muere | Estás materializando lista en RAM. **Fix**: si solo agregas (sum, mean), procesa por chunks: `for _ in range(K): chunk = rng.normal(0,1,N); acc += chunk.sum()`. |
| Bootstrap CI parece muy estrecho | Suele deberse a una muestra chica o poco representativa; pocos resamples (B) vuelven inestables los extremos. **Fix**: usa B ≥ 1000 para CI 95%, B ≥ 10000 para 99%, y consigue más datos si la muestra es chica. |

## ❓ Preguntas frecuentes

**❓ ¿Por qué un generador independiente y no el global?**

(1) **No interfiere** con libs que también usan random global. (2) **Múltiples experimentos** simultáneos sin conflicto. (3) **API más limpia**. (4) Algoritmo más rápido (PCG64). El legacy es solo por compatibilidad.

**❓ ¿Mismo seed da mismos números en Linux/Windows/Mac?**

Los bits de PCG64 son iguales entre plataformas. Las distribuciones con decimales pueden diferir levemente, y `Generator` no garantiza la misma secuencia entre versiones de NumPy: registra la versión.

**❓ ¿Qué seed elegir?**

Cualquier entero. **42** es convención (Hitchhiker's Guide). **0** funciona pero genera secuencias 'menos aleatorias' en los primeros bits con algunos PRNG (no PCG64). Lo importante es **registrarlo** para reproducir.

**❓ ¿Bootstrap mejor que t-test?**

Diferente caso. **t-test**: asume normalidad, da p-valor analítico. **Bootstrap**: no asume una forma de distribución (sí una muestra representativa e independiente), da distribución empírica de cualquier estadístico (media, mediana, ratio). Para datos no-normales o estadísticos complejos, bootstrap gana.

**❓ ¿Cuántas muestras necesito para Monte Carlo?**

El error decrece como `1/√N`. Para 1 decimal de precisión: N ≈ 100. Para 2 decimales: N ≈ 10k. Para 3: N ≈ 1M. Verifica convergencia haciendo N=100, 1k, 10k, 100k y mirando que el resultado se estabilice.

## 🔗 Referencias

- [NumPy `random.Generator`](https://numpy.org/doc/2.4/reference/random/generator.html)
- [NEP 19 — Random number generator policy](https://numpy.org/neps/nep-0019-rng-policy.html)
- Press et al., *Numerical Recipes* 3e — cap. 7 *Random Numbers*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-021-numpy-aleatoriedad-y-semillas-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-021-numpy-aleatoriedad-y-semillas-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 022 — Pandas: Series y DataFrame](../022-pandas-series-y-dataframe/README.md)
