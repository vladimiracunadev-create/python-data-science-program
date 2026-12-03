# Clase 136 — Forecasting de series con RNN

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 15** § *Forecasting a Time Series*. ⏱️ Duración estimada: **80 min**.

> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Aplicar RNN/LSTM/GRU a un problema real de **forecasting de series temporales**. Hacer split temporal (NO aleatorio), preparar windows, comparar contra **baselines** (naive, MA, ARIMA), y reportar métricas estándar (MAE, MAPE, RMSE).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Hacer split temporal (train: período antiguo, val/test: período más reciente).
- Construir samples de longitud `T` con `tf.keras.utils.timeseries_dataset_from_array`.
- Comparar contra el baseline naïve (`ŷ_t = y_{t-1}`) y media móvil.
- Reportar MAE, MAPE, RMSE.
- Reconocer cuándo Deep Learning es mejor que ARIMA / Prophet / XGBoost para series.

## 🗺️ Temas

- Split temporal estricto (no shuffle).
- Stationarity / diferenciación.
- Baseline naïve y por qué siempre comparar contra él.
- Windowing: cómo elegir tamaño de window (T) y horizonte.
- Forecasting multi-step: directo vs recursivo vs seq2seq.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Forecasting | Predecir valores futuros usando solo el pasado. |
| Lookback (`L`) | Cuántos pasos pasados recibe el modelo. |
| Horizonte (`H`) | Cuántos pasos futuros predice. |
| Baseline | Regla simple que tu modelo tiene que superar. |
| Leakage | Información del futuro que se cuela en el entrenamiento. |

**Recorrido de la lección:** el problema → split temporal → baselines a mano → ventanas → directo contra recursivo → diagnóstico → práctica.

### 1. El problema y la intuición

Querés anticipar la demanda de la semana que viene. Si mezclás las filas al azar antes de separar train y test, el modelo entrena con el jueves y se evalúa con el miércoles anterior: es como estudiar con las respuestas. En series temporales el corte respeta el reloj.

![Serie dividida en tramos de entrenamiento, validación y test, y una ventana de 14 pasos que predice 7](img/split-ventanas.svg)

### 2. Baselines: un ejemplo a mano

Ventas de los últimos 7 días: `[10, 12, 11, 12, 14, 4, 0]`. Para mañana:

- **Naive:** repetir el último valor, 0.
- **Media móvil de 7:** `63 / 7 = 9`.
- **Naive estacional:** repetir el de hace una semana, 10.

Si mañana se venden 11, los errores absolutos son 11, 2 y 1. Con un patrón semanal, "lo de ayer" es una referencia muy floja y "lo del mismo día de la semana pasada" es mucho más exigente.

```python
import numpy as np

rng = np.random.default_rng(42)
n = 730
t = np.arange(n)
semana = np.array([10, 12, 11, 12, 14, 4, 0])
y = 100 + 0.03 * t + semana[t % 7] + rng.normal(0, 2, n)   # nivel + tendencia + semana

a, b = int(0.70 * n), int(0.85 * n)                        # cortes temporales
idx = np.arange(b, n)                                      # test: lo más reciente

def mae(pred, real):
    return round(float(np.mean(np.abs(pred - real))), 2)

print("naive           ", mae(y[idx - 1], y[idx]))
print("media móvil 7   ", mae(np.array([y[i - 7:i].mean() for i in idx]), y[idx]))
print("naive estacional", mae(y[idx - 7], y[idx]))
```

El MAE a un paso es 5.14 para naive, 4.27 para la media móvil y 2.34 para el naive estacional. Decir "superé al naive" habría sido muy poco en esta serie.

### 3. Ventanas: convertir la serie en una tabla

Con la serie `[1, 2, 3, 4, 5]`, `L = 3` y `H = 1` salen dos ejemplos: `[1, 2, 3] → 4` y `[2, 3, 4] → 5`. Para entrenar una red es exactamente lo mismo; solo cambia el modelo que va de la ventana al objetivo.

Acá usamos una **autorregresión lineal** como modelo: es rápida y sirve de vara para cualquier LSTM. La normalización usa media y desvío **de train**.

```python
L, H = 14, 7
mu, sd = y[:a].mean(), y[:a].std()           # solo train

def ventanas(desde, hasta):
    inicios = range(max(desde, L), hasta - H + 1)
    return (np.array([y[i - L:i] for i in inicios]),
            np.array([y[i:i + H] for i in inicios]))

Xtr, Ytr = ventanas(0, a)
Xte, Yte = ventanas(b, n)                    # el pasado puede venir de validación

def diseno(X):
    return np.c_[np.ones(len(X)), (X - mu) / sd]

W = np.linalg.lstsq(diseno(Xtr), (Ytr - mu) / sd, rcond=None)[0]
directo = diseno(Xte) @ W * sd + mu          # una columna por horizonte

historia, pasos = Xte.copy(), []
for h in range(H):                           # recursivo: realimentar
    p = diseno(historia) @ W[:, 0] * sd + mu
    pasos.append(p)
    historia = np.c_[historia[:, 1:], p]
recursivo = np.array(pasos).T

estacional = np.array([y[i - 7:i] for i in range(b, n - H + 1)])
print(len(Xtr), "ventanas de train,", len(Xte), "de test")
print("naive estacional", mae(estacional, Yte))
print("directo         ", mae(directo, Yte))
print("recursivo       ", mae(recursivo, Yte))
```

Hay 490 ventanas de train y 104 de test. A 7 pasos, el MAE es 2.33 para el naive estacional, 2.11 directo y 2.13 recursivo. La mejora sobre el baseline es modesta, y es esperable: la serie se generó con un patrón semanal más ruido independiente de desvío 2, que nadie puede predecir.

![MAE de cada horizonte para el modelo directo, el recursivo y el naive estacional](img/error-horizonte.svg)

### 4. Directo, recursivo o secuencia a secuencia

- **Directo:** una salida por horizonte (`Dense(H)`). No realimenta sus propios errores.
- **Recursivo:** un modelo de un paso que consume sus predicciones. Los errores pueden acumularse, aunque acá la diferencia es mínima.
- **Seq2seq:** predice el horizonte con un decoder (la idea aparece en la **clase 141**).

La versión con Keras, sin ejecutar:

```text
ds = keras.utils.timeseries_dataset_from_array(
    data=serie[:-1], targets=serie[L:], sequence_length=L, batch_size=32)

model = keras.Sequential([keras.layers.Input(shape=(L, 1)),
                          keras.layers.LSTM(32),
                          keras.layers.Dense(1)])
```

### 5. Diagnóstico, cuándo usar deep learning y qué sigue

- **Error de test sospechosamente bajo:** buscá leakage (shuffle antes del corte, escalado global, features del futuro).
- **La predicción es la serie corrida un paso:** el modelo aprendió a copiar el último valor. Compará con naive.
- **Una diferencia chica entre modelos:** probá varios cortes temporales (*backtesting*). Los errores de una serie suelen estar correlacionados, así que un test pareado común puede exagerar la certeza.
- **Deep learning** vale la pena evaluarlo con muchas series, mucho historial o relaciones no lineales. Con poco historial, empezá por modelos clásicos.

La **clase 137** reemplaza la celda simple por LSTM y GRU.

### Practicá antes de los ejercicios

1. Con 100 datos, `L = 10` y `H = 5`, ¿cuántas ventanas completas hay?
2. ¿Por qué la media del escalador sale solo de train?
3. ¿Qué baseline usarías con datos horarios y ciclo diario?
4. ¿Por qué MAPE es problemático si hay días con ventas cercanas a 0?

**Respuestas**

1. `100 − 10 − 5 + 1 = 86`.
2. Porque el resto representa el futuro, que en producción no conocés.
3. Repetir el valor de 24 horas antes.
4. Divide por el valor real; cerca de 0 el porcentaje se dispara.

### Ideas para llevarte

- El split de una serie es temporal.
- El baseline estacional suele ser el rival a superar.
- Una ventana convierte forecasting en aprendizaje supervisado.
- Reportá el error por horizonte, no solo el promedio.

## 📖 Definiciones y características

- **Window / lookback**: cuántos pasos pasados usás para predecir.
- **Horizon**: cuántos pasos hacia el futuro predecís.
- **Naïve forecast**: predicción = último valor observado.
- **MAPE**: `mean(|y - ŷ| / |y|) × 100` — error porcentual.
- **`timeseries_dataset_from_array`**: helper Keras para crear ds de windows automáticamente.

## 📂 Dataset / recursos

- `seaborn` flights dataset o cualquier serie pública (e.g., consumo eléctrico).
- Un dataset público de consumo eléctrico o una serie sintética.
- Librerías: `tensorflow`, `keras`, `pandas`, `matplotlib`.

## 🧪 Ejercicios

1. **Split temporal**: separar primer 70 % train, 15 % val, último 15 % test. **No** mezclar.
2. **Baseline naïve**: `y_pred = y_test.shift(1)`. Reportar MAE.
3. **LSTM forecasting**: `Sequential([LSTM(32), Dense(1)])`. Comparar contra naïve.
4. **GRU**: igual con GRU. Comparar performance y velocidad.
5. **Multi-step**: predecir 7 pasos directamente (`Dense(7)` al final). Comparar contra predicción recursiva.

## 📝 Homework verificable

Forecasting de consumo eléctrico:

1. Dataset diario, 5 años; split 70/15/15 temporal.
2. Baselines: naïve y MA(7).
3. LSTM `[64]`, lookback=30 días, horizon=7 días.
4. Reportar MAE en test para los 3.

**Criterio de aceptación**: LSTM debe superar a naive en MAE; comparable o mejor que MA(7). Documentar dónde gana y dónde pierde.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `train_test_split` con shuffle por costumbre | Filtración de futuro al pasado. **Fix**: split temporal manual o `TimeSeriesSplit`. |
| LSTM mejor que naïve por 0.001 → declarar victoria | Sin significancia clara. **Fix**: backtesting con varios cortes; un test pareado común ignora la autocorrelación de los errores. |
| Normalizar usando stats de todo el dataset (incluyendo test) | Leakage. **Fix**: fitear solo en train. |
| Predicción multi-step recursiva diverge | Error acumulado. **Fix**: entrenar con teacher forcing + predicción directa. |
| Reportar MAPE cuando hay valores cerca de 0 | MAPE explota. **Fix**: usar SMAPE o reportar MAE. |

## ❓ Preguntas frecuentes

**❓ ¿DL siempre supera a ARIMA?**

No. Para series cortas, regulares, sin features exógenas: ARIMA / ETS suelen igualar o ganar. DL gana con series largas + features adicionales + complejidad no lineal.

**❓ ¿Lookback óptimo?**

Empezar con 1-2 ciclos (e.g., 14 días si hay estacionalidad semanal). Tunear con val.

**❓ ¿RNN o Transformer para series?**

Los Transformers de series temporales (TFT, Informer, PatchTST) son una opción para series largas, pero no ganan siempre: compará con modelos lineales y baselines. Para series chicas, empezá por modelos clásicos o LSTM/GRU con features manuales.

**❓ ¿Multi-step directo o recursivo?**

Directo: 1 modelo predice todos los horizontes. Recursivo: feedback de cada paso. Directo más simple y a veces mejor en horizonte largo.

**❓ ¿Cómo manejo estacionalidad?**

Features explícitas (mes, día de semana, hora) ayudan mucho. Diferenciar la serie también.

## 🔗 Referencias

- Géron, **cap. 15** — *Forecasting a Time Series*.
- Hyndman & Athanasopoulos (2021), *Forecasting: Principles and Practice* (libro gratuito).
- Lim et al. (2021), *Temporal Fusion Transformers*, IJF.
- Nie et al. (2023), *PatchTST*, ICLR.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-136-forecasting-de-series-con-rnn-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-136-forecasting-de-series-con-rnn-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 137 — LSTM, GRU](../137-lstm-gru/README.md)
