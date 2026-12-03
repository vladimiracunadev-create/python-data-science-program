# Clase 093 — LLE (Locally Linear Embedding)

> Parte: **1 — Machine Learning Clásico** · Fuente: Géron, **cap. 8**. ⏱️ Duración estimada: **45 min**.

> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Entender LLE como técnica **no lineal** de reducción de dimensionalidad basada en **manifold learning**: preservar las relaciones lineales locales entre cada punto y sus vecinos para "desenrollar" estructuras curvas (Swiss roll, S-curve) donde PCA falla.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Explicar la intuición de LLE: cada punto se reconstruye como combinación lineal de sus `k` vecinos, y esa relación se preserva en baja dimensión.
- Aplicar `sklearn.manifold.LocallyLinearEmbedding` sobre un dataset no lineal (Swiss roll) y visualizar el resultado en 2D.
- Elegir el hiperparámetro `n_neighbors` y discutir su impacto (sub/sobre-ajuste local).
- Comparar LLE contra PCA y otras técnicas no lineales (Isomap, t-SNE) en términos de qué preservan.
- Identificar cuándo LLE es apropiado y cuándo conviene usar la variante **Modified LLE**.

## 🗺️ Temas

- Motivación: limitaciones de PCA en manifolds curvos.
- Algoritmo LLE en dos pasos: (1) pesos de reconstrucción local, (2) embedding que preserva esos pesos.
- Hiperparámetros: `n_neighbors`, `n_components`, `method` (`standard`, `modified`, `hessian`, `ltsa`).
- Variantes: Modified LLE (MLLE), Hessian LLE, LTSA.
- Visualización del Swiss roll antes y después.
- Limitaciones: costo computacional que crece con la cantidad de puntos y de vecinos, y sensibilidad al ruido.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Variedad (*manifold*) | Superficie de pocas dimensiones doblada dentro de un espacio más grande. |
| Vecinos | Los `k` puntos más cercanos a un punto (`n_neighbors`). |
| Peso de reconstrucción | Cuánto aporta cada vecino para rearmar un punto; los pesos suman 1. |
| Embedding | Las coordenadas nuevas, en baja dimensión, de cada punto. |
| Spearman | Correlación entre dos ordenamientos: 1 significa que el orden se conserva. |

**Recorrido de la lección:** el problema → la receta de cada punto → un cálculo a mano → el Swiss roll en código → elegir `n_neighbors` → diagnóstico → práctica.

### 1. El problema: PCA no sabe desenrollar

PCA (clase 092) busca direcciones rectas de máxima varianza. Si los datos forman una lámina enrollada, cualquier proyección recta apila vueltas distintas unas sobre otras: dos puntos que están muy lejos *caminando por la lámina* terminan juntos en el plano.

### 2. La intuición: copiar recetas, no posiciones

Imaginá un mapa hecho de tela y arrugado. No sabés dónde queda cada ciudad en el mapa estirado, pero sí podés anotar para cada una algo así: "estoy a un tercio del camino entre esta vecina y aquella". Si después estirás la tela respetando todas esas anotaciones, el mapa vuelve a quedar plano.

LLE hace exactamente eso en dos pasos:

1. En el espacio original, calcula para cada punto los pesos que mejor lo reconstruyen a partir de sus vecinos.
2. Olvida las coordenadas originales y busca puntos nuevos, en 2D, que cumplan **esos mismos pesos**.

### 3. Un ejemplo para hacer a mano

Un punto `x = 3` tiene dos vecinos: `1` y `4`. Buscamos `w₁` y `w₂` con:

- `w₁ + w₂ = 1`
- `w₁·1 + w₂·4 = 3`

De la primera, `w₁ = 1 − w₂`. Reemplazando: `1 + 3·w₂ = 3`, así que `w₂ = 2/3` y `w₁ = 1/3`. El vecino más cercano pesa más.

Ahora transformá los tres números con `10 + 5x`: quedan `25` (el punto), `15` y `30` (los vecinos). Los mismos pesos siguen funcionando: `15/3 + 2·30/3 = 25`. Los pesos **no cambian** si trasladás, escalás o rotás el vecindario. Por eso describen la forma local y sobreviven al "estirado".

![Un punto reconstruido con dos vecinos, antes y después de mover y escalar el vecindario](img/pesos-locales.svg)

```python
import numpy as np

vecinos = np.array([1.0, 4.0])
punto = 3.0

# Dos ecuaciones: los pesos reconstruyen el punto y además suman 1
A = np.vstack([vecinos, np.ones(2)])
w = np.linalg.solve(A, [punto, 1.0])
print("pesos:", w.round(3))

# Mismo vecindario trasladado y escalado: los pesos siguen sirviendo
print("reconstrucción:", round(float(w @ (10 + 5 * vecinos)), 3), "esperado:", 10 + 5 * punto)
```

En general los vecinos no reconstruyen el punto de forma exacta (se busca el menor error), o hay muchas combinaciones que sirven. Para elegir una estable, scikit-learn agrega una pequeña **regularización** (`reg`).

### 4. El segundo paso, sin álgebra pesada

Con los pesos `W` fijos, se buscan las coordenadas nuevas `z` que minimizan `Σ ||zᵢ − Σⱼ wᵢⱼ zⱼ||²`. Sin restricciones, la trampa sería poner todos los puntos en el mismo lugar (error cero). Por eso se exige que el embedding esté centrado y tenga varianza fija. Con esas condiciones, la solución sale de los autovectores de menor autovalor de la matriz `(I − W)ᵀ(I − W)`, descartando el trivial. No hay descenso de gradiente ni épocas.

### 5. El Swiss roll en código

`make_swiss_roll` devuelve también `t`, la posición de cada punto **a lo largo** del rollo. Nos sirve como respuesta correcta: un buen desenrollado debe conservar el orden de `t`.

```python
from scipy.stats import spearmanr
from sklearn.datasets import make_swiss_roll
from sklearn.decomposition import PCA
from sklearn.manifold import LocallyLinearEmbedding

X, t = make_swiss_roll(n_samples=1000, noise=0.05, random_state=42)

def orden_conservado(Z):
    # El signo y el orden de los ejes son arbitrarios: miramos el mejor eje en valor absoluto
    return max(abs(spearmanr(Z[:, i], t)[0]) for i in range(Z.shape[1]))

print("PCA:", round(float(orden_conservado(PCA(n_components=2).fit_transform(X))), 3))

lle = LocallyLinearEmbedding(n_neighbors=10, n_components=2, eigen_solver="dense")
print("LLE:", round(float(orden_conservado(lle.fit_transform(X))), 3))
```

PCA obtiene `0.212`: el orden se perdió. LLE obtiene `1.0` (redondeado): el recorrido del rollo quedó como un eje.

![Swiss roll visto de costado, proyectado con PCA y desenrollado con LLE](img/desenrollar.svg)

### 6. `n_neighbors`: el hiperparámetro que decide todo

```python
for k in (5, 8, 10, 12, 15, 30):
    modelo = LocallyLinearEmbedding(n_neighbors=k, n_components=2, eigen_solver="dense")
    print(k, round(float(orden_conservado(modelo.fit_transform(X))), 3))
```

| `n_neighbors` | Orden conservado | Lectura |
|---|---|---|
| 5 | 0.674 | Vecindarios demasiado pobres para describir la superficie. |
| 8 a 12 | 0.99 a 1.0 | Zona buena. |
| 15 | 0.916 | Empieza a degradarse. |
| 30 | 0.162 | Vecindarios demasiado amplios: aparecen atajos entre vueltas. |

El rango bueno es angosto y el salto de 15 a 30 es brusco. Y hay una trampa: el **error de reconstrucción** (`reconstruction_error_`) no sirve por sí solo para elegir `k`, porque mide cuán bien se cumplen las recetas, aunque las recetas hayan usado vecinos equivocados.

### Una precisión sobre datos nuevos

El estimador de scikit-learn **sí** ofrece `transform`: busca los vecinos del punto nuevo entre los de entrenamiento, calcula sus pesos y los aplica a las coordenadas ya aprendidas.

```python
nuevos, _ = make_swiss_roll(n_samples=5, noise=0.05, random_state=7)
lle.fit(X)
print(lle.transform(nuevos).shape)     # (5, 2)
```

No reaprende la variedad, así que un punto fuera de la zona de entrenamiento recibe una posición poco confiable.

### Diagnóstico y cuándo usarlo

1. **El resultado es una línea o una estrella con brazos:** probá otros `n_neighbors`, o `method="modified"`.
2. **Una feature domina:** escalá antes; los vecinos se eligen por distancia.
3. **Hay mucho ruido o agujeros:** los vecindarios dejan de ser planos y LLE sufre.
4. **Grupos separados sin conexión entre sí:** LLE supone una variedad conectada; no es la herramienta.

Usalo cuando sospechás una superficie curva, continua y bien muestreada. No lo uses para medir distancias globales ni como primer preprocesamiento de un clasificador. En la **clase 094** vas a ver otras formas de decidir qué conservar: distancias, caminos sobre el grafo, vecindarios probabilísticos o separación entre clases.

### Practicá antes de los ejercicios

1. Un punto `x = 5` tiene vecinos `4` y `8`. ¿Qué pesos lo reconstruyen?
2. ¿Por qué no alcanza con minimizar el error del embedding sin restricciones?
3. Con `n_neighbors = 30` el rollo no se desenrolló. ¿Qué pasó?
4. Si rotás todo el dataset, ¿cambian los pesos?

**Respuestas**

1. `w₄ = 0.75` y `w₈ = 0.25`: `0.75·4 + 0.25·8 = 5`.
2. Porque poner todos los puntos juntos daría error cero y no informaría nada.
3. Los vecindarios incluyeron puntos demasiado lejanos y dejaron de ser localmente planos.
4. No: son invariantes a rotación, traslación y escala uniforme.

### Ideas para llevarte

- LLE conserva **cómo se arma cada punto con sus vecinos**, no las distancias.
- Primero calcula pesos; después busca coordenadas que los respeten.
- `n_neighbors` es crítico: validalo siempre con varios valores.
- El eje y el signo del resultado son arbitrarios.
- Funciona en superficies continuas; no es un detector de grupos.

## 📖 Definiciones y características

- **LLE (Locally Linear Embedding):** técnica no lineal de reducción de dimensionalidad. No usa proyecciones; descubre cómo cada instancia se relaciona linealmente con sus vecinos más cercanos y busca una representación de baja dimensión donde esas relaciones locales se preserven al máximo.
- **Manifold learning:** familia de técnicas que asume que los datos de alta dimensión yacen sobre una variedad (manifold) de menor dimensión embebida en el espacio original. LLE, Isomap, t-SNE y UMAP son ejemplos.
- **k vecinos (`n_neighbors`):** cantidad de vecinos más cercanos que se usan para reconstruir cada punto. Valor bajo → ruido / desconexiones; valor alto → pierde la estructura local y se parece a PCA.
- **Reconstruction weights (`W`):** matriz de pesos que minimiza `Σ ||x⁽ⁱ⁾ − Σⱼ wᵢⱼ x⁽ʲ⁾||²` con `Σⱼ wᵢⱼ = 1` y `wᵢⱼ = 0` si `j` no es vecino de `i`. Captura la geometría local.
- **Modified LLE (MLLE):** variante que usa **múltiples vectores de pesos** por vecindario para evitar el problema de regularización del LLE estándar cuando hay más vecinos que dimensiones de entrada. Más estable y suele dar mejores embeddings.
- **Hessian LLE / LTSA:** otras variantes que reemplazan el criterio de reconstrucción por restricciones geométricas más fuertes (curvatura local, tangentes locales).

## 📂 Dataset / recursos

- `sklearn.datasets.make_swiss_roll(n_samples=1000, noise=0.2)` — dataset clásico para visualizar reducción no lineal.
- `sklearn.datasets.make_s_curve(n_samples=1000)` — manifold alternativo en forma de S.
- `sklearn.manifold.LocallyLinearEmbedding`.
- Géron, cap. 8 — sección "LLE" y figuras del Swiss roll.

## 🧪 Ejercicios

1. **Swiss roll básico:** generá un Swiss roll de 1000 puntos, aplicá `LocallyLinearEmbedding(n_neighbors=10, n_components=2)` y graficá el resultado coloreando por la coordenada original `t`. Verificá que el rollo quede "desenrollado".
2. **Comparación con PCA:** sobre el mismo Swiss roll, aplicá `PCA(n_components=2)` y compará visualmente. Discutí por qué PCA aplasta el rollo en lugar de desenrollarlo.
3. **Barrido de `n_neighbors`:** probá `n_neighbors ∈ {5, 10, 30, 100}` y graficá los 4 embeddings en una grilla 2×2. Describí qué pasa en cada extremo.
4. **Modified LLE:** repetí el ejercicio 1 con `method='modified'` y `n_neighbors=12`. Compará con el LLE estándar — ¿qué embedding se ve más limpio?
5. **LLE sobre datos reales:** cargá `load_digits()` (64 dimensiones) y proyectá a 2D con LLE. Coloreá por dígito. ¿Se separan las clases?

## 📝 Homework verificable

Generá un Swiss roll con `n_samples=1500` y `random_state=42`. Aplicá LLE estándar y MLLE (ambos con `n_neighbors=12`, `n_components=2`). Guardá los dos arrays resultantes en `embeddings.npz` con keys `lle` y `mlle`.

**Criterio de aceptación:** ambos arrays tienen shape `(1500, 2)`, ningún NaN, y la **correlación de Spearman** entre la primera coordenada del embedding de MLLE y la variable `t` del Swiss roll original es `|ρ| > 0.95` (el embedding preservó el orden a lo largo del rollo).

## ⚠️ Errores comunes

- **No escalar los datos** cuando las features tienen magnitudes muy distintas — los "vecinos" pasan a estar dominados por una feature.
- **Elegir `n_neighbors` muy bajo** (ej. 3-4): el grafo de vecindad queda desconectado y LLE devuelve embeddings rotos o con componentes colapsados.
- **Elegir `n_neighbors` muy alto:** se pierde el carácter local y el resultado tiende a parecerse a PCA, perdiendo la ventaja no lineal.
- **Esperar que LLE preserve distancias globales:** no lo hace. Para distancias geodésicas usar **Isomap**; para clusters bien separados, **t-SNE** o **UMAP**.
- **Usar LLE estándar con más vecinos que dimensiones de entrada** sin regularización: el sistema local de pesos queda singular. scikit-learn regulariza con `reg`; MLLE es otra salida.

## ❓ Preguntas frecuentes

- **¿PCA o LLE?** PCA si los datos viven en un subespacio **lineal** o si querés interpretar componentes / hacer compresión rápida. LLE (y otras técnicas de manifold) si la estructura es **curva** y querés visualizar. En la práctica, primero PCA para reducir ruido a ~50 dimensiones y después LLE/t-SNE a 2D.
- **¿LLE sirve para preprocesar antes de un clasificador?** Rara vez. Tiene `transform`, pero solo aproxima los puntos nuevos a partir de sus vecinos de entrenamiento y t-SNE/UMAP suelen visualizar mejor. Para preprocesar, PCA o autoencoders.
- **¿Qué diferencia hay con Isomap?** Isomap preserva **distancias geodésicas globales** sobre el grafo de vecinos; LLE preserva sólo **relaciones lineales locales**. Isomap suele dar embeddings más fieles a la geometría global; LLE es más barato.
- **¿Por qué a veces LLE colapsa todo en una línea?** Suele ser un `n_neighbors` mal elegido o falta de regularización. Probá MLLE o ajustá `reg` (parámetro de regularización del solver).
- **¿Es determinístico?** No del todo: depende del solver de eigendecomposición y de `random_state`. Fijá `random_state` y `eigen_solver='dense'` para reproducibilidad estricta.

## 🔗 Referencias

- Géron, A. *Hands-On Machine Learning*, 3ra ed., **cap. 8 — Dimensionality Reduction**, sección "LLE".
- Roweis, S. & Saul, L. (2000). *Nonlinear Dimensionality Reduction by Locally Linear Embedding*. **Science**, 290(5500).
- scikit-learn docs: [`LocallyLinearEmbedding`](https://scikit-learn.org/1.8/modules/generated/sklearn.manifold.LocallyLinearEmbedding.html) y [manifold learning comparison](https://scikit-learn.org/1.8/modules/manifold.html).
- Zhang, Z. & Wang, J. (2007). *MLLE: Modified Locally Linear Embedding Using Multiple Weights*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-093-lle-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-093-lle-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 094 — MDS, Isomap, t-SNE, UMAP, LDA](../094-mds-isomap-t-sne-umap-lda/README.md)
