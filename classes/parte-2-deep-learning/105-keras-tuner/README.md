# Clase 105 — Keras Tuner (+ Optuna, Ray Tune)

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 10** § *Fine-Tuning Neural Network Hyperparameters* + docs Keras Tuner / Optuna / Ray Tune. ⏱️ Duración estimada: **85 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Hacer **hyperparameter tuning** sistemático en redes neuronales — buscar `n_layers`, `units`, `lr`, `dropout`, etc. con estrategias modernas: Random Search, **Hyperband** y **Bayesian Optimization**. Conocer las tres herramientas estándar de Python — **Keras Tuner** (TF-native, simple), **Optuna** (multi-framework, default industrial) y **Ray Tune** (distribuido, escalable a clusters).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Definir un `model-building function` con hiperparámetros declarados vía `hp.Int`, `hp.Float`, `hp.Choice`.
- Lanzar tuners de Keras Tuner: `RandomSearch`, `Hyperband`, `BayesianOptimization`.
- Migrar el mismo problema a **Optuna** con `optuna.create_study(direction='minimize')` y `trial.suggest_float`.
- Lanzar **Ray Tune** con `tune.Tuner` para distribuir trials en múltiples GPUs/nodos.
- Comparar las 3 estrategias (Random vs Hyperband vs Bayesian) en términos de eficiencia.

## 🗺️ Temas

- ¿Por qué tuning? Los defaults (Adam `lr=1e-3`, dropout `0.5`) rara vez son óptimos.
- **Random Search** vs Grid Search: Bergstra & Bengio (2012) — random gana casi siempre por el "curse of low effective dimensionality".
- **Hyperband** (Li et al. 2017): asignar más cómputo a configs prometedoras (successive halving).
- **Bayesian Optimization** (TPE, GP): construye un modelo del paisaje y elige el siguiente trial inteligentemente.
- Trade-off cómputo vs ganancia: típicamente 50-200 trials para una primera optimización.
- **Complemento moderno**: Optuna y Ray Tune como alternativas multi-framework.


## 📌 Versión profundizada — 2026

El tema moderno que vivía como complemento dentro de esta clase ahora tiene clase propia dedicada con patrón completo, ejercicios y homework:

- 👉 [Clase 058 — Optuna y HPO bayesiano dedicado (ML clásico)](../../parte-1-machine-learning-clasico/058-optuna-bayesian-hpo-dedicado/README.md)
- 👉 [Clase 106 — Ray Tune: HPO distribuido y a escala](../106-ray-tune-hpo-distribuido/README.md)

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Hiperparámetro | Lo que elegís antes de entrenar. |
| Espacio de búsqueda | Los valores permitidos. |
| Trial | Un entrenamiento con una combinación. |
| Log-uniforme | Muestreo que reparte por igual entre órdenes de magnitud. |
| Successive halving | Rondas que descartan a los peores y dan más presupuesto al resto. |

**Recorrido de la lección:** el problema → grid contra random → escala logarítmica → successive halving → búsqueda bayesiana → herramientas → práctica.

### 1. El problema y la intuición

Probar combinaciones es caro: cada una es un entrenamiento. Es como ajustar la temperatura y el tiempo de una receta nueva con pocos ingredientes: importa **qué** combinaciones probás y cuánto gastás en las malas.

### 2. Grid contra random

Con 9 trials y 2 hiperparámetros, una grilla `3 × 3` prueba solo **3** valores distintos de cada uno. Nueve puntos al azar prueban **9**. Si solo uno de los dos importa, random lo explora mucho mejor.

![Nueve puntos en grilla y nueve al azar, con sus proyecciones sobre el eje que importa](img/grid-random.svg)

```python
import numpy as np

rng = np.random.default_rng(0)
grilla = np.array([(a, b) for a in (0.2, 0.5, 0.8) for b in (0.2, 0.5, 0.8)])
azar = rng.uniform(0, 1, (9, 2))
print(len(np.unique(grilla[:, 0])), len(np.unique(azar[:, 0])))   # 3 9
```

### 3. El learning rate se muestrea en escala logarítmica

Entre `1e-5` y `1e-2` hay tres órdenes de magnitud. Con muestreo uniforme, casi todo cae arriba de `1e-3`.

```python
import numpy as np

rng = np.random.default_rng(0)
uniforme = rng.uniform(1e-5, 1e-2, 100_000)
logaritmico = 10 ** rng.uniform(-5, -2, 100_000)
print(round(float((uniforme < 1e-3).mean()), 2),
      round(float((logaritmico < 1e-3).mean()), 2))
```

Por debajo de `1e-3` cae cerca del 10 % de las muestras uniformes y cerca de dos tercios de las logarítmicas.

### 4. Successive halving, con números

Arrancás con 8 configuraciones y 1 época. Te quedás con la mitad y duplicás las épocas:

| Ronda | Configuraciones | Épocas totales de cada una |
|---|---|---|
| 1 | 8 | 1 |
| 2 | 4 | 2 |
| 3 | 2 | 4 |
| 4 | 1 | 8 |

Si cada ronda continúa desde donde quedó, el costo es `8 + 4 + 4 + 4 = 20` épocas, contra `8 × 8 = 64` de entrenar todas hasta el final.

![Rondas de successive halving: de ocho configuraciones a una, con más épocas cada vez](img/halving.svg)

```python
n, epocas, hechas, costo = 8, 1, 0, 0
while n >= 1:
    costo += n * (epocas - hechas)
    print(n, epocas)
    hechas, epocas, n = epocas, epocas * 2, n // 2
print(costo, 8 * 8)
```

El riesgo: una configuración que arranca lenta puede ser la mejor al final y quedar eliminada. **Hyperband** reparte el presupuesto en varias tandas, algunas con más épocas iniciales, para reducir ese riesgo.

### 5. Búsqueda bayesiana

Usa los trials anteriores para proponer el siguiente: explora donde hay poca información y explota donde ya hubo buenos resultados. No garantiza ganar; con pocos trials o mucho ruido, random es una línea base difícil de superar.

**Un ejemplo de la intuición:** si probaste `lr = 1e-4` (regular), `1e-3` (muy bien) y `1e-1` (mal), tiene sentido gastar el próximo trial cerca de `1e-3` y no volver al extremo. Un método bayesiano formaliza esa decisión con un modelo de los resultados; los primeros trials suelen ser al azar porque todavía no hay con qué modelar.

**El presupuesto manda.** Antes de lanzar, multiplicá trials por tiempo de cada uno. Con 50 trials de 10 minutos son más de 8 horas en una sola GPU. Fijá ese límite primero y elegí el espacio después.

### 6. Las herramientas

No se ejecutan acá. Keras Tuner:

```text
def construir(hp):
    model = keras.Sequential([
        keras.layers.Input((784,)),
        keras.layers.Dense(hp.Choice("units", [32, 64, 128]), activation="relu"),
        keras.layers.Dense(10, activation="softmax"),
    ])
    lr = hp.Float("lr", 1e-4, 1e-2, sampling="log")
    model.compile(optimizer=keras.optimizers.Adam(lr),
                  loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    return model

tuner = keras_tuner.RandomSearch(construir, objective="val_accuracy", max_trials=20)
tuner.search(X_train, y_train, validation_data=(X_val, y_val), epochs=10)
```

Optuna:

```text
def objetivo(trial):
    lr = trial.suggest_float("lr", 1e-5, 1e-2, log=True)
    units = trial.suggest_categorical("units", [32, 64, 128])
    return entrenar_y_medir(lr, units)       # función tuya, con validación

study = optuna.create_study(direction="maximize")
study.optimize(objetivo, n_trials=50)
```

Para que un pruner actúe, el objetivo tiene que reportar valores intermedios con `trial.report` y consultar `trial.should_prune()`.

### 7. Diagnóstico, cuándo no y qué sigue

- **El mejor valor está en el borde del rango:** ampliá el rango.
- **Dos corridas iguales dan distinto:** hay ruido; repetí las mejores con varias semillas.
- **La validación mejora y el test no:** probaste tantas veces que ajustaste a la validación.
- **Cuándo no:** si el modelo base todavía no aprende, arreglá datos y código antes de buscar.

En la **clase 106** vas a repartir los trials entre varios recursos.

### Practicá antes de los ejercicios

1. ¿Cuántas combinaciones tiene una grilla de 4 valores en 3 hiperparámetros?
2. ¿Por qué `log=True` para el learning rate?
3. En halving con factor 2 y 16 configuraciones, ¿cuántas rondas hay hasta quedar 1?
4. ¿Qué conjunto se usa para elegir el mejor trial?

**Respuestas**

1. `4³ = 64`.
2. Para explorar por igual cada orden de magnitud.
3. Cinco: 16, 8, 4, 2, 1.
4. Validación. El test se reserva para el final.

### Ideas para llevarte

- Random prueba más valores distintos que una grilla con el mismo presupuesto.
- Algunos parámetros se buscan en escala logarítmica.
- Descartar temprano ahorra cómputo, con riesgo de perder a los lentos.
- El mejor puntaje de la búsqueda es optimista.

## 📖 Definiciones y características

- **Search space**: el rango/conjunto donde busca cada hiperparámetro.
- **Trial**: una corrida de entrenamiento con una config específica.
- **Random Search**: muestrea trials al azar del espacio.
- **Hyperband**: corre muchos trials cortos, mata a los peores, sigue con los buenos por más épocas (successive halving en múltiples brackets).
- **Bayesian Optimization / TPE (Tree-structured Parzen Estimator)**: modela P(config | resultado bueno) y muestrea de ahí.
- **Pruner**: lógica para matar trials sin terminar (callback en cada época).
- **`log=True`** en `suggest_float`: muestreo log-uniform — esencial para LR.

## 📂 Dataset / recursos

- Fashion-MNIST como dataset chico para iterar rápido.
- Librerías: `keras-tuner` (`pip install keras-tuner`), `optuna`, `ray[tune]`.

## 🧪 Ejercicios

1. **Keras Tuner — RandomSearch**: tunear `units` ∈ `{32, 64, 128}` y `lr` ∈ `[1e-4, 1e-2]` log con 20 trials. Reportar mejores hiperparámetros y val_accuracy.
2. **Keras Tuner — Hyperband**: el mismo espacio con Hyperband (el presupuesto se fija con `max_epochs`, `factor` y `hyperband_iterations`). Comparar tiempo total vs RandomSearch.
3. **Optuna**: traducir el espacio a Optuna; correr 50 trials con `HyperbandPruner`; graficar `plot_optimization_history` y `plot_param_importances`.
4. **Multi-objective**: optimizar simultáneamente `val_accuracy` (max) y `n_params` (min) con `optuna.create_study(directions=['maximize', 'minimize'])`. Inspeccionar la Pareto front.
5. **Visualización**: con Optuna, generar `plot_parallel_coordinate(study)` y entender qué dimensiones son las más sensibles.

## 📝 Homework verificable

Tunear un MLP sobre Fashion-MNIST con Optuna:

1. Espacio: `n_layers ∈ [1, 4]`, `units ∈ {32, 64, 128, 256}`, `dropout ∈ [0, 0.5]`, `lr ∈ [1e-5, 1e-2] log`, `optimizer ∈ {Adam, SGD}`.
2. 100 trials con `HyperbandPruner`, `n_jobs=1`.
3. Reportar `best_params`, `best_value`, y guardar el modelo final entrenado con esos params.
4. Generar los 3 plots de visualización.

**Criterio de aceptación**: val_accuracy del mejor modelo ≥ 0.89; interpretá qué muestra `plot_param_importances` (es frecuente que `lr` pese mucho, pero no está garantizado).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| LR muestreado uniforme entre `1e-5` y `1e-2` y nunca encuentra el óptimo | LR debe ser **log-uniform**. **Fix**: `trial.suggest_float('lr', 1e-5, 1e-2, log=True)`. |
| Bayesian optimization parece random | Necesita >10-20 trials para que el modelo interno aprenda. Con <20 trials, Random es competitivo. |
| Hyperband poda trials demasiado pronto | `factor` muy alto o `max_epochs` muy bajo. **Fix**: ajustar `factor=3, max_epochs=30`. |
| Problemas al usar `n_jobs > 1` con Keras | `n_jobs` usa hilos que comparten el mismo proceso y la misma GPU. **Fix**: usar `n_jobs=1`, o lanzar procesos separados con storage compartido (SQLite/Postgres). |
| Reportar el resultado del mejor trial **del set de val** | Eso es el resultado de búsqueda, no de evaluación. **Fix**: tener un test set separado e intacto para reportar el resultado final del mejor modelo. |

## ❓ Preguntas frecuentes

**❓ ¿Cuántos trials?**

Mínimo 20–50 para Random / Hyperband. Bayesian se beneficia de más (100+). Si cada trial cuesta 1h → 100 trials = ~4 días en 1 GPU; con Ray Tune en 4 GPUs, ~1 día.

**❓ ¿Tuning del LR primero o del resto?**

LR primero, siempre. Es de lejos el hiperparámetro más sensible. Después arquitectura, después regularización.

**❓ ¿Optuna o Keras Tuner para alguien que recién empieza?**

Keras Tuner para entender la idea (más simple). Optuna apenas el problema es serio. La transición es rápida.

**❓ ¿Cómo guardo el resultado del estudio Optuna?**

`optuna.create_study(study_name='exp1', storage='sqlite:///optuna.db', load_if_exists=True)`. Persistencia gratis; podés agregar trials después.

**❓ ¿Ray Tune en una sola máquina vale la pena?**

Sí si tenés ≥ 4 cores o ≥ 2 GPUs. Optuna `n_jobs` también paraleliza pero Ray maneja mejor recursos heterogéneos y crashes.

## 🔗 Referencias

- Géron, **cap. 10** — *Fine-Tuning Neural Network Hyperparameters*.
- Bergstra & Bengio (2012), *Random Search for Hyper-Parameter Optimization*, JMLR.
- Li et al. (2017), *Hyperband*, JMLR.
- Akiba et al. (2019), *Optuna: A Next-Generation Hyperparameter Optimization Framework*, KDD.
- Liaw et al. (2018), *Tune: A Research Platform for Distributed Model Selection and Training*.
- [Keras Tuner docs](https://keras.io/keras_tuner/), [Optuna docs](https://optuna.org/), [Ray Tune docs](https://docs.ray.io/en/releases-2.57.0/tune/index.html).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-105-keras-tuner-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-105-keras-tuner-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 106 — Ray Tune: HPO distribuido y a escala](../106-ray-tune-hpo-distribuido/README.md)
