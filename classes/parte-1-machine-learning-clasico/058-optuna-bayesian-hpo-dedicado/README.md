# Clase 058 — Optuna y HPO bayesiano dedicado

> Parte: **1 — Machine Learning Clásico** · Fuente: Akiba et al. (2019) + [Optuna docs](https://optuna.org/). ⏱️ Duración estimada: **80 min**.
> 🎚️ **Nivel:** Intermedio

## 🎯 Objetivo

Profundizar en **Optuna** —el framework de hyperparameter optimization estándar industrial 2026— aplicado a ML clásico (sklearn, XGBoost, LightGBM, CatBoost). Pasar de Grid/Random Search (clase 057) a **TPE (Tree-structured Parzen Estimator)** + **Hyperband Pruner** + **persistencia con SQLite**. Aprender a interpretar `plot_optimization_history`, `plot_param_importances` y `plot_slice` para entender qué hiperparámetros mueven la aguja.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Definir un `objective(trial)` con `suggest_int`, `suggest_float`, `suggest_categorical`, `suggest_float('lr', 1e-5, 1e-1, log=True)`.
- Aplicar **TPE** (default) vs **CmaEs** vs **NSGAIISampler** (multi-objective).
- Aplicar pruners (**MedianPruner**, **HyperbandPruner**) para cortar trials malos temprano.
- Persistir el study con `storage='sqlite:///study.db'` y resumir trials.
- Visualizar e interpretar los 5 plots de Optuna.
- Comparar costo total: Grid Search (1000 trials) vs Optuna (100 trials) llegan a mismo accuracy.

## 🗺️ Temas

- TPE: separa los trials en buenos y resto según un cuantil, modela cada grupo con KDE, propone candidatos desde los buenos y elige el de mayor cociente de densidades.
- Pruning: callback que reporta progreso intermedio; si va mal vs históricos, kill.
- Multi-objective: optimizar accuracy AND latencia.
- Distributed: varios workers contra el mismo SQLite/PostgreSQL.
- Integration con sklearn, XGBoost, LightGBM, CatBoost.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Trial | Un intento: elegir hiperparámetros, entrenar y medir. |
| Study | El historial de todos los intentos de una búsqueda. |
| Función objetivo | Recibe un trial y devuelve el número que querés mejorar. |
| Sampler | La regla que propone el próximo intento. |
| Pruner | La regla que abandona un intento antes de terminarlo. |

**Recorrido de la lección:** el problema → la idea de TPE → una cuenta a mano → una versión mínima en código → pruning → la API de Optuna → diagnóstico → práctica.

### El problema y la intuición

En la clase 057, el intento número 30 se elegía sin mirar los 29 anteriores. Si cada entrenamiento tarda una hora, es un desperdicio. Pensá en buscar dónde pica el pez: al principio probás en cualquier lado; después tirás más veces cerca de donde hubo pique, sin dejar de probar alrededor.

**TPE** (*Tree-structured Parzen Estimator*) formaliza eso. Separa los intentos en dos grupos, **buenos** y **resto**, y estima dos densidades: `l(x)`, dónde suelen caer los buenos, y `g(x)`, dónde caen los demás. Genera varios candidatos a partir de `l` y se queda con el de mayor cociente `l(x) / g(x)`.

### Una cuenta a mano

Tenés tres candidatos y estas densidades (valores inventados para seguir la cuenta):

| Candidato | `l(x)`: parecido a los buenos | `g(x)`: parecido al resto | `l/g` |
|---|---|---|---|
| A | 0.60 | 0.50 | 1.2 |
| B | 0.40 | 0.10 | **4.0** |
| C | 0.05 | 0.40 | 0.125 |

Se elige **B**, aunque A tenga más densidad entre los buenos: A también es muy común entre los demás. Se prefieren las zonas donde los buenos son **relativamente** frecuentes.

### Una versión mínima que podés leer entera

Esto **no es Optuna**: es un TPE simplificado en NumPy para ver el mecanismo. Busca `C` y `gamma` de una SVM, en escala logarítmica.

```python
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

X, y = load_breast_cancer(return_X_y=True)
X_train, _, y_train, _ = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)
cv = StratifiedKFold(5, shuffle=True, random_state=42)
bajo, alto = np.array([-2.0, -5.0]), np.array([3.0, 0.0])    # exponentes de C y gamma

def objetivo(p):
    modelo = make_pipeline(StandardScaler(), SVC(C=10 ** p[0], gamma=10 ** p[1]))
    return cross_val_score(modelo, X_train, y_train, cv=cv).mean()

def densidad(candidatos, puntos, ancho):      # una campana sobre cada punto ya probado
    k = np.exp(-0.5 * ((candidatos[:, None] - puntos[None]) / ancho) ** 2) / (ancho * 2.5066)
    return (k.sum(1) + 1 / (alto - bajo)) / (len(puntos) + 1)   # + un poco de azar uniforme

def buscar(usar_tpe, semilla=1, n=30):
    rng = np.random.default_rng(semilla)
    probados, scores = [], []
    for i in range(n):
        if not usar_tpe or i < 10:                          # arranque al azar
            p = rng.uniform(bajo, alto)
        else:
            orden = np.argsort(scores)[::-1]
            k = max(3, len(scores) // 4)                    # el cuarto mejor
            A = np.array(probados)
            buenos, resto = A[orden[:k]], A[orden[k:]]
            ancho = (alto - bajo) / 8
            centros = buenos[rng.integers(len(buenos), size=24)]
            cand = np.clip(centros + rng.normal(0, ancho, (24, 2)), bajo, alto)
            razon = (np.log(densidad(cand, buenos, ancho))
                     - np.log(densidad(cand, resto, ancho))).sum(1)
            p = cand[razon.argmax()]                        # mayor l/g
        probados.append(p)
        scores.append(objetivo(p))
    return np.array(probados), np.array(scores)

for nombre, usar in [("azar", False), ("tpe", True)]:
    _, s = buscar(usar)
    print(nombre, round(float(s.max()), 4), int((s[10:] >= 0.96).sum()), "de 20")
```

![Puntos probados por búsqueda aleatoria y por un TPE simplificado en el plano de C y gamma](img/tpe-puntos.svg)

Después de los 10 intentos iniciales, el azar logra 5 de 20 con accuracy de al menos 0.96; el TPE simplificado, 17 de 20. El **mejor** valor final es 0.9766 en los dos. Moraleja: TPE gasta el presupuesto en zonas prometedoras, pero en un problema chico y fácil el azar puede llegar al mismo máximo.

![Mejor score acumulado promedio de diez semillas para azar y TPE simplificado](img/tpe-convergencia.svg)

La segunda figura promedia diez semillas, porque una sola corrida puede favorecer a cualquiera por suerte. La ventaja existe, pero es pequeña.

### Pruning: no terminar lo que ya se ve mal

El pruning sirve cuando el entrenamiento avanza por etapas. La regla de la mediana, en versión simple: si en la etapa `t` vas peor que la mediana de los intentos anteriores en esa misma etapa, cortá.

Ejemplo: en la época 3, tres intentos previos tenían 0.90, 0.94 y 0.96. La mediana es 0.94. Un intento nuevo con 0.88 se corta.

```python
from sklearn.datasets import load_digits
from sklearn.linear_model import SGDClassifier

Xd, yd = load_digits(return_X_y=True)
Xa, Xv, ya, yv = train_test_split(Xd / 16, yd, test_size=0.3, stratify=yd, random_state=0)
historial, epocas_usadas = [], 0
for i, eta in enumerate([0.03, 0.1, 0.3, 0.00001, 0.0001, 0.001, 0.01, 1.0]):
    m = SGDClassifier(loss="log_loss", learning_rate="constant", eta0=eta, random_state=0)
    curva = []
    for epoca in range(15):
        m.partial_fit(Xa, ya, classes=np.arange(10))      # una etapa más
        curva.append(m.score(Xv, yv))                     # medir el intermedio
        epocas_usadas += 1
        previos = [h[epoca] for h in historial if len(h) > epoca]
        if i >= 3 and epoca >= 2 and curva[-1] < np.median(previos):
            break                              # tras 3 intentos completos y 3 épocas
    historial.append(curva)
    print(eta, len(curva), round(curva[-1], 3))
print(epocas_usadas, "épocas en lugar de", 8 * 15)
```

Se usan 62 épocas en lugar de 120. El orden de los intentos importa: acá los tres primeros eran buenos y fijaron una vara alta. Con curvas que arrancan lento y mejoran tarde, un pruner agresivo descarta ganadores.

### Lo mismo con Optuna

Este bloque es de referencia y no se ejecutó (Optuna no está instalado en el entorno de verificación).

```text
import optuna

def objective(trial):
    C = trial.suggest_float("C", 1e-2, 1e3, log=True)
    gamma = trial.suggest_float("gamma", 1e-5, 1.0, log=True)
    modelo = make_pipeline(StandardScaler(), SVC(C=C, gamma=gamma))
    return cross_val_score(modelo, X_train, y_train, cv=cv).mean()

study = optuna.create_study(direction="maximize",
                            sampler=optuna.samplers.TPESampler(seed=42),
                            storage="sqlite:///study.db",   # sin storage, queda en memoria
                            study_name="svm", load_if_exists=True)
study.optimize(objective, n_trials=30)
print(study.best_params, study.best_value)
```

Para podar, dentro del objetivo se llama `trial.report(valor, etapa)` y, si `trial.should_prune()` es verdadero, se lanza `optuna.TrialPruned()`.

### Diagnóstico y cuándo usarlo

- **El mejor está en un borde:** ampliá el rango.
- **El historial no mejora:** el rango quizá no contiene nada mejor, o el score es muy ruidoso.
- **Casi todo se poda:** aumentá las etapas de calentamiento.
- **Importancias:** describen *ese* rango y *esos* trials; no son una propiedad universal del algoritmo.
- **Usalo** cuando cada fit es caro o hay muchas dimensiones. Con pocas combinaciones y fits rápidos, alcanza la grilla.

El test sigue apartado: optimizar muchas veces contra la misma validación también puede sobreajustarla. En la **clase 059** el modelo elegido sale a producción.

### Practicá antes de los ejercicios

1. Candidato D con `l = 0.3` y `g = 0.3`, candidato E con `l = 0.2` y `g = 0.05`. ¿Cuál elige TPE?
2. ¿Por qué los primeros intentos son al azar?
3. ¿Se puede podar un `fit().score()` de una sola etapa?
4. ¿Por qué `learning_rate` se muestrea en escala logarítmica?

**Respuestas**

1. **E**: su cociente es 4 contra 1.
2. Todavía no hay historial para separar buenos de malos.
3. No: no existe un valor intermedio que reportar.
4. Porque importan los órdenes de magnitud; en escala lineal casi no se probarían valores chicos.

### Ideas para llevarte

- TPE propone donde los buenos resultados son relativamente frecuentes.
- Usar mejor el presupuesto no garantiza un máximo mejor.
- El pruning necesita valores intermedios.
- Un pruner agresivo puede descartar modelos que arrancan lento.
- Guardá el study si la búsqueda es larga.

## 📖 Definiciones y características

- **`Trial`**: una corrida del objective.
- **`Study`**: contenedor de trials; se persiste opcional.
- **TPE**: Tree-structured Parzen Estimator. Modelo bayesiano que estima con KDE dos densidades: la de los buenos y la del resto.
- **`HyperbandPruner`**: combina successive halving con varios brackets.
- **`storage`**: backend de persistencia. por defecto el study queda en memoria; SQLite para persistir local, Postgres para distributed.
- **`plot_param_importances`**: importancia fANOVA — cuánto contribuye cada hiperparámetro a la varianza del objetivo.

## 📂 Dataset / recursos

- `sklearn.datasets.fetch_california_housing` (regresión) o `fetch_openml('credit-g')` (clasificación).
- Librerías: `optuna`, `optuna-integration`, `scikit-learn`, `xgboost`, `lightgbm`.

## 🧪 Ejercicios

1. **Objective básico**: tunear `LogisticRegression(C, penalty)` y `RandomForest(n_estimators, max_depth)` con TPE. 50 trials.
2. **Search space compuesto**: hiperparámetros condicionales (e.g., solver=`liblinear` solo permite ciertos `penalty`). Optuna lo maneja con `if`.
3. **Pruning en XGBoost**: usar `XGBoostPruningCallback` que reporta validación por boosting round → mata trials malos.
4. **Persistencia**: `optuna.create_study(study_name='exp1', storage='sqlite:///opt.db', load_if_exists=True)`. Re-correr y agregar trials.
5. **Multi-objective**: maximizar accuracy AND minimizar inference time; obtener Pareto front con `optuna.create_study(directions=['maximize', 'minimize'])`.

## 📝 Homework verificable

HPO con Optuna sobre XGBoost en credit-g:

1. Espacio: `n_estimators`, `max_depth`, `lr`, `subsample`, `colsample_bytree`, `reg_alpha`, `reg_lambda`.
2. 100 trials con TPE + Hyperband pruning.
3. Reportar `best_params`, `best_value`, plot history + importances.
4. Comparar contra RandomizedSearchCV(50 trials).

**Criterio de aceptación**: comparar el AUC de Optuna y RandomizedSearch (Optuna no tiene garantizado ganar) e interpretar qué hiperparámetros señala `plot_param_importances`.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| LR muestreado uniforme | **Fix**: `suggest_float('lr', 1e-5, 1e-1, log=True)`. |
| TPE no parece "inteligente" en < 20 trials | El modelo interno necesita warmup. **Fix**: ≥ 50 trials. |
| `study.optimize(n_jobs=4)` se cuelga | Race conditions con SQLite. **Fix**: usar Postgres para multi-job. |
| Pruner muy agresivo mata trials buenos | **Fix**: ajustar `MedianPruner(n_startup_trials=10, n_warmup_steps=5)`. |
| Olvido reportar valor intermedio para pruning | El pruner no funciona sin `trial.report(value, step)`. |

## ❓ Preguntas frecuentes

**❓ ¿TPE o CmaEs?**

TPE para search spaces mezclados (cat + cont). CmaEs para puramente continuo, con poca cardinalidad — converge más rápido.

**❓ ¿Cuántos trials?**

Para ML clásico, 50-200 alcanza. Para DL caro (cada trial 1 h), 20-50 con pruning agresivo.

**❓ ¿Distributed HPO?**

Postgres storage + varios workers (Python processes en distintas máquinas). Optuna lo soporta nativo.

**❓ ¿Pruning siempre?**

Solo si el objective expone progreso intermedio (cada época en NN, cada boosting round en XGBoost). Para `fit().score()` directo, no aplica.

**❓ ¿Visualizaciones para reportar al cliente?**

`plot_param_importances` y `plot_slice` son las más comunicables. Muestran "qué cambió y cuánto".

## 🔗 Referencias

- Akiba et al. (2019), *Optuna*, KDD.
- [Optuna docs](https://optuna.org/) — tutorials y examples.
- Bergstra, Bardenet, Bengio & Kégl (2011), *Algorithms for Hyper-Parameter Optimization*, NeurIPS — paper original TPE.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-058-optuna-bayesian-hpo-dedicado-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-058-optuna-bayesian-hpo-dedicado-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 059 — Launch, monitoreo y mantenimiento de modelos](../059-launch-monitoreo-y-mantenimiento/README.md)
