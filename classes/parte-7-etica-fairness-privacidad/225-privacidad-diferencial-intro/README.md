# Clase 225 — Privacidad diferencial: intro

> Parte: **7 — Ética, Fairness y Privacidad** · Fuente: Dwork & Roth, *The Algorithmic Foundations of Differential Privacy* (2014) **caps. 2-3** + Dwork, McSherry, Nissim, Smith (TCC, 2006) [*Calibrating Noise to Sensitivity*](https://link.springer.com/chapter/10.1007/11681878_14). ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Entender **privacidad diferencial (DP)** como la definición formal de referencia, con garantías matemáticas — no "anonimización" heurística que se rompe con un join. Implementar el **mecanismo de Laplace** desde cero, observar el trade-off **privacy-utility** vía el **presupuesto ε (epsilon)**, y mirar conceptualmente **DP-SGD** (Abadi et al. 2016): cómo se entrena un modelo sin que un atacante pueda inferir si tu registro estuvo en el training set.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Enunciar la definición de **(ε, δ)-DP**: `P[M(D) ∈ S] ≤ e^ε · P[M(D') ∈ S] + δ` para datasets vecinos `D`, `D'`.
- Calcular la **sensibilidad** `Δf` de funciones típicas (conteos, sumas acotadas, medias) y elegir ruido Laplace o Gaussiano calibrado.
- Implementar `laplace_mechanism(value, sensitivity, epsilon)` y verificar que `ε` chico → más ruido → menos utilidad.
- Aplicar **composición básica**: `k` consultas con `ε` cada una gastan `k·ε` del presupuesto total.
- Reconocer la idea de **DP-SGD**: per-sample gradient clipping + ruido gaussiano → entrenamiento DP (Opacus, TF-Privacy).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Anonimización falla (Netflix Prize, AOL search logs) | k-anonymity / pseudonimización son rotas por linkage attacks. DP es la respuesta formal. |
| 2 | Definición (ε, δ)-DP y datasets vecinos | El ε es **la garantía**; sin él, "privacidad" es marketing. |
| 3 | Sensibilidad `Δf` | Calibra cuánto ruido hace falta. Conteo: `Δf=1`. Suma acotada a `[0, B]`: `Δf=B`. |
| 4 | Mecanismos Laplace y Gaussiano | Laplace para ε-DP puro; Gaussiano para (ε, δ)-DP con δ chico. |
| 5 | Composición y post-processing | Cada query gasta presupuesto; cualquier f(salida DP) sigue siendo DP. |
| 6 | DP-SGD (Abadi 2016) | Clip per-sample + ruido gaussiano. Es el estándar para deep learning privado. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Datasets vecinos | Dos bases que difieren en los datos de una sola persona. |
| Sensibilidad (`Δf`) | Cuánto puede cambiar el resultado como máximo entre vecinos. |
| `ε` (épsilon) | Cota de cuánto puede notarse una persona; menor es más protector. |
| Ruido de Laplace | Número aleatorio centrado en cero que se suma al resultado. |
| Presupuesto | El `ε` total que aceptás gastar sobre los mismos datos. |

**Recorrido de la lección:** el problema → la intuición → la cuenta a mano → conteos → medias → composición → límites.

### 1. El problema

Publicás "hay 41 personas con cierta condición en la oficina". Entra alguien y publicás 42. Restando, sabés su condición. Quitar los nombres no evita este ataque por diferencia.

### 2. La intuición

La idea es responder con un poco de azar, de modo que las respuestas "41 más ruido" y "42 más ruido" se parezcan tanto que, viendo una, no puedas decidir con confianza si esa persona estaba. Sobre grupos grandes el ruido molesta poco; sobre un individuo lo tapa.

La garantía formal dice que ningún conjunto de salidas es más de `e^ε` veces más probable con un dataset que con su vecino (más un margen `δ` en la versión aproximada). No promete que nadie aprenda nada sobre vos: promete que tu participación cambia poco lo que se puede aprender.

### 3. La cuenta a mano

Un conteo cambia como máximo en 1 al agregar o quitar una persona: `Δf = 1`. El mecanismo de Laplace usa escala `b = Δf / ε`.

| `ε` | Escala `b` | `e^ε` |
|---|---|---|
| 0.1 | 10 | 1.11 |
| 1 | 1 | 2.72 |
| 10 | 0.1 | 22 026 |

El valor absoluto medio del ruido es `b`, y su varianza `2b²`.

![Dos densidades de Laplace: con epsilon menor la curva es más ancha](img/laplace.svg)

### 4. Conteos

```python
import numpy as np

rng = np.random.default_rng(42)
salarios = rng.uniform(0, 200_000, 10_000)
conteo = int((salarios > 100_000).sum())

def laplace(valor, sensibilidad, epsilon, size=None):
    return valor + rng.laplace(0.0, sensibilidad / epsilon, size)

print("conteo real:", conteo)
for eps in (0.1, 1.0, 10.0):
    ruidoso = laplace(conteo, 1, eps, 100_000)
    print(f"eps={eps:>4}: error medio absoluto {np.abs(ruidoso - conteo).mean():.3f}")
```

El conteo real es 4985. El error medio absoluto resulta 9.999, 1.001 y 0.100, muy cerca de las escalas de la tabla. Sobre un conteo de miles, un error de 10 casi no se nota; sobre un conteo de 3, lo destruye.

En el código usamos 100 000 repeticiones para **estudiar** el mecanismo. En una publicación real respondés una vez: cada respuesta adicional gasta presupuesto.

### 5. Medias: recortar antes de sumar

Sin una cota, un solo salario enorme puede mover la media sin límite. Fijás `[0, B]`, recortás cada valor y, si `n` es público y vecino significa **reemplazar** a una persona, la sensibilidad de la media es `B/n`.

```python
print("media real:", round(float(salarios.mean())))
for B in (50_000, 200_000, 2_000_000):
    recortada = np.clip(salarios, 0, B).mean()
    ruidosas = laplace(recortada, B / len(salarios), 1.0, 100_000)
    print(f"B={B:>9}: sesgo {recortada - salarios.mean():>9.0f} | ruido típico {np.abs(ruidosas - recortada).mean():6.1f}")
```

| `B` | Sesgo | Ruido típico |
|---|---|---|
| 50 000 | −55 731 | 5.0 |
| 200 000 | 0 | 20.0 |
| 2 000 000 | 0 | 199.0 |

La media real es 99 424. Una cota baja da poco ruido y una respuesta muy equivocada; una cota enorme no sesga, pero multiplica el ruido.

![Barras que comparan sesgo y escala del ruido para tres cotas de recorte](img/recorte.svg)

`B` debe salir del conocimiento del dominio, no del máximo observado: elegirlo mirando los datos privados también filtra información. La tabla de sesgos es una herramienta de estudio con datos sintéticos; publicarla sobre datos reales sería otro acceso sin protección.

La definición de "vecino" importa. En un histograma, si agregás o quitás a alguien cambia un solo bin en 1; si lo reemplazás, pueden cambiar dos bins y la sensibilidad L1 pasa a ser 2. Escribí siempre cuál usás.

### 6. Composición: el presupuesto se gasta

```python
# un atacante repite la misma consulta y promedia
for k in (1, 100, 10_000):
    estimacion = laplace(conteo, 1, 0.1, k).mean()
    print(f"{k:>6} consultas, eps total {0.1 * k:>6.1f}: error {abs(estimacion - conteo):.3f}")
```

Con una consulta el error fue 5.011 (`ε` total 0.1). Promediando 100 respuestas bajó a 0.175, y con 10 000 quedó en 0.210: en ambos casos el atacante recupera el conteo al redondear. El `ε` total, 10 y 1000, avisa que la protección se diluyó. Por composición básica, los `ε` se **suman**.

Existen cuentas más ajustadas (composición avanzada, Rényi) que pueden dar cotas mejores para muchas consultas, a cambio de un `δ` mayor que cero.

### 7. Diagnóstico, uso y límites

- Si el resultado es inútil, revisá primero la sensibilidad y la cantidad de consultas, antes de subir `ε`.
- La fórmula del mecanismo gaussiano que aparece en las definiciones tiene su demostración clásica para `ε < 1`.
- Este código es didáctico. En producción usá una biblioteca revisada: el muestreo en coma flotante y un generador con semilla conocida pueden romper la garantía.
- DP no cifra los datos ni controla quién accede a la base original.
- En DP-SGD el recorte es **por ejemplo**, y el `ε` final se calcula con un contador de privacidad; sumar ruido sin esa cuenta no permite afirmar ningún `ε`.

Usala para estadísticas agregadas y modelos que se van a compartir. No sirve para responder sobre una persona concreta ni para obtener cifras útiles de grupos diminutos.

**Puente:** hasta acá alguien de confianza junta los datos. En la clase 226 los datos se quedan donde están.

### Practicá antes de los ejercicios

1. **Conteo con `ε = 0.5`: ¿qué escala de ruido usás?**
   Respuesta: `1 / 0.5 = 2`.
2. **Cinco consultas con `ε = 0.2`: ¿cuánto gastaste?**
   Respuesta: `ε = 1` por composición básica.
3. **Media de 1000 valores en [0, 100], reemplazando una persona: ¿sensibilidad?**
   Respuesta: `100 / 1000 = 0.1`.
4. **¿Podés redondear la salida ruidosa sin gastar más?**
   Respuesta: sí; es post-procesamiento, mientras no vuelvas a mirar los datos.

### Ideas para llevarte

- El ruido se calibra con la sensibilidad y con `ε`.
- Sin cota sobre los datos no hay sensibilidad finita para sumas o medias.
- Cada acceso a los datos gasta presupuesto.
- Un `ε` se interpreta junto con su definición de vecino y su unidad de protección.

## 📖 Definiciones y características

- **(ε, δ)-Differential Privacy** (Dwork 2006): mecanismo aleatorizado `M` es (ε, δ)-DP si para todo par de datasets **vecinos** `D, D'` (que difieren en 1 registro) y todo conjunto de salidas `S`: `P[M(D) ∈ S] ≤ e^ε · P[M(D') ∈ S] + δ`. Si `δ = 0` se llama **ε-DP puro**.
- **Privacy budget ε**: chico = más privacidad, menos utilidad. Valores típicos en la práctica: `ε=0.1` (fuerte), `ε=1` (punto de partida intermedio), `ε=10` (débil — más marketing que garantía).
- **δ**: probabilidad de fallar la garantía. Regla: `δ << 1/n` (con n = tamaño del dataset).
- **Sensibilidad `Δf`** (L1): `Δf = max_{D,D' vecinos} |f(D) − f(D')|`. Conteo de registros: `Δf=1`. Suma de valores en `[0, B]`: `Δf=B`. Media sobre n fijo y valores en `[0, B]`: `Δf = B/n`.
- **Mecanismo de Laplace**: `M(D) = f(D) + Lap(0, Δf/ε)`. Cumple **ε-DP puro**.
- **Mecanismo Gaussiano**: `M(D) = f(D) + N(0, σ²)` con `σ ≥ sqrt(2 ln(1.25/δ)) · Δf / ε`. Cumple **(ε, δ)-DP**.
- **Composición básica**: `k` mecanismos `ε_i`-DP componen a `(Σ ε_i)`-DP. Composición avanzada da `sqrt(2k ln(1/δ)) · ε` — mejor escala.
- **Post-processing**: si `M` es (ε, δ)-DP, entonces `g(M(D))` también — no podés "des-privatizar" mirando la salida.
- **DP-SGD** (Abadi et al. 2016): en cada paso (1) calcular gradiente per-sample, (2) clipearlo a norma `C`, (3) promediar el batch, (4) sumar ruido gaussiano `N(0, σ²C²)`. Tracking del ε vía **moments accountant** / RDP.

## 📂 Dataset / recursos

- **Dataset**: sintético — un dataframe de salarios `n=10_000` con valores en `[0, 200_000]`. Suficiente para Laplace, mean privado, histograma y DP-SGD demo. Sin descarga externa.
- Librerías: `numpy`, `pandas`, `scikit-learn`. En producción real: [`opacus`](https://opacus.ai/) (PyTorch), [`tensorflow-privacy`](https://github.com/tensorflow/privacy), [`diffprivlib`](https://github.com/IBM/differential-privacy-library) (IBM).

## 🧪 Ejercicios

1. **Laplace básico**: implementar `laplace_mechanism(value, sensitivity, epsilon)` y verificar empíricamente sobre 10_000 corridas que la varianza es `2·(Δf/ε)²`.
2. **Conteo privado**: contar empleados con salario > 100k con `ε ∈ {0.1, 1.0, 10.0}`. Reportar error medio absoluto y discutir el trade-off.
3. **Mean privado con clipping**: clip salarios a `[0, B]`, sumar con Laplace `(Δf=B/n, ε=1)`, dividir por `n`. Mostrar bias vs varianza al variar `B`.
4. **Histograma privado**: 10 bins de salario, ruido Laplace independiente por bin (sensibilidad = 1 por bin). Comparar con histograma no privado.
5. **Composición**: hacer 10 conteos con `ε=0.1` cada uno → presupuesto total `ε=1.0`. Mostrar acumulación empírica del ruido.

## 📝 Homework verificable

Notebook con:

1. Cargar [Adult / Census Income](https://archive.ics.uci.edu/dataset/2/adult) (UCI, ~32K filas).
2. Publicar un **dashboard DP** con 5 estadísticas (count, mean age, mean hours-per-week, count por género, count por education) bajo presupuesto total `ε=1.0`. Repartir el presupuesto entre queries y justificar.
3. Entrenar un `LogisticRegression` clásico para predecir `income > 50k`, reportar accuracy.
4. Re-entrenar con **DP-SGD manual**: clip per-sample gradient norm a `C=1.0`, sumar `N(0, σ²)` con `σ=1.0`. Reportar accuracy y comparar.
5. Discutir: ¿cuánta utilidad perdés? ¿el modelo DP es publicable sin riesgo de membership inference?

**Criterio de aceptación**: el dashboard cumple `ε=1.0` total (verificable sumando los `ε_i`), el modelo DP-SGD entrena sin error y la pérdida de accuracy vs no-DP es < 10 pp.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| "Privatizo la salida pero el atacante reconstruye el dato" | Olvidaste **clippear** la entrada — un outlier hace `Δf` explotar y el ruido no alcanza. **Fix**: clip a `[a, b]` ANTES de sumar. |
| Calculo `Δf` de una media como `B` (no `B/n`) | Confundís sensibilidad de suma vs media. **Fix**: para mean con `n` fijo y valores en `[0, B]`, `Δf = B/n`. |
| Hago 100 queries con `ε=1` y digo "es ε=1-DP" | Sin tracking, gastaste `ε=100` por composición básica. **Fix**: dividir el budget total entre queries o usar Rényi DP / moments accountant. |
| `ε=10` o `ε=20` "porque así da mejor utility" | `ε≥10` da garantía prácticamente nula (`e^10 ≈ 22000` veces más probable). **Fix**: empezar con `ε∈[0.1, 1]`; si la utility no alcanza, revisar el diseño, no inflar ε. |
| DP-SGD sin clippear per-sample | Sin clipping, la sensibilidad del gradiente es ilimitada → garantía vacía. **Fix**: `torch.nn.utils.clip_grad_norm_` **por sample**, no por batch. |
| Reutilizar el dataset privado para "validar" el modelo DP | El proceso de validación también gasta budget. **Fix**: contar TODO acceso al dato sensible dentro del ε total. |

## ❓ Preguntas frecuentes

**❓ ¿Qué ε es "seguro"?**

No hay un número universal. La US Census 2020 usó `ε ≈ 19.6` (TopDown algorithm, criticado por flojo). Apple iOS reporta `ε` por feature (típicamente 2-8 por día). Recomendación práctica: empezar en `ε=1`, justificar cualquier valor mayor. `ε≥10` es difícil de defender ante un comité de ética.

**❓ ¿DP me protege de TODO ataque?**

Te protege contra **membership inference** y **reconstruction** bajo el modelo de atacante con conocimiento auxiliar arbitrario. NO te protege contra: ataques al modelo no-DP entrenado paralelamente, side-channels (timing), o si el atacante tiene el dato original (no es encriptación).

**❓ ¿Local DP vs Central DP?**

**Central DP**: confiás en el curador (el servidor agrega ruido). Más utilidad. **Local DP**: cada usuario agrega ruido antes de mandar (Apple, RAPPOR de Google). Menos utilidad, pero no confiás en nadie. La elección depende del modelo de amenaza.

**❓ ¿Vale la pena en deep learning?**

Sí, con caveats. DP-SGD penaliza accuracy (5-15 pp típicos), y necesita batches grandes para que el ruido se promedie. Opacus / TF-Privacy automatizan todo. Es **obligatorio** si vas a publicar el modelo o usar datos médicos/financieros bajo regulación.

**❓ ¿Y federated learning?**

Federated learning (Clase 226) por sí solo NO es DP — el server ve gradientes que filtran información. Se combina con **secure aggregation** + **DP** para garantías reales (lo que hace Google Gboard).

## 🔗 Referencias

- Dwork, McSherry, Nissim, Smith. [*Calibrating Noise to Sensitivity in Private Data Analysis*](https://link.springer.com/chapter/10.1007/11681878_14) (TCC 2006) — el paper original que define DP.
- Dwork, C., Roth, A. [*The Algorithmic Foundations of Differential Privacy*](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf) (Foundations and Trends, 2014) — el libro de referencia.
- Abadi et al. [*Deep Learning with Differential Privacy*](https://arxiv.org/abs/1607.00133) (CCS 2016) — DP-SGD + moments accountant.
- [Opacus](https://opacus.ai/) — DP-SGD en PyTorch (Meta).
- [TensorFlow Privacy](https://github.com/tensorflow/privacy) — DP-SGD en TF/Keras (Google).
- [IBM diffprivlib](https://github.com/IBM/differential-privacy-library) — mecanismos básicos sklearn-compatible.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-225-privacidad-diferencial-intro-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-225-privacidad-diferencial-intro-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 226 — Federated learning: intro](../226-federated-learning-intro/README.md)
