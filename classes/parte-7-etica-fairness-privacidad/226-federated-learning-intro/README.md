# Clase 226 — Federated learning: intro

> Parte: **7 — Ética, Fairness y Privacidad** · Fuente: McMahan et al. [*Communication-Efficient Learning of Deep Networks from Decentralized Data*](https://arxiv.org/abs/1602.05629) (AISTATS 2017) + Kairouz et al. [*Advances and Open Problems in Federated Learning*](https://arxiv.org/abs/1912.04977) (FnTML 2021). ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Entrenar un modelo central **sin centralizar los datos**. Cada cliente (móvil, hospital, banco) entrena local sobre su data, sube solo **pesos o gradientes** al servidor, que agrega vía **FedAvg**. Implementar FedAvg manual sobre regresión logística, ver cómo degrada con datos **non-IID**, y demostrar el ataque básico de **gradient leakage** (los gradientes filtran data).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Explicar el setup FL: server + K clientes, rondas, **partial participation**, comunicación de pesos en vez de data.
- Implementar el algoritmo **FedAvg** (McMahan 2017): `w_{t+1} = Σ_k (n_k / n) * w_k^t`.
- Distinguir **cross-device** (millones de móviles, intermitentes) vs **cross-silo** (decenas de hospitales, estables).
- Reconocer el efecto de **datos non-IID**: FedAvg degrada cuando cada cliente ve una distribución distinta.
- Identificar los riesgos: **model poisoning**, **gradient leakage** (Zhu 2019), y las defensas (secure aggregation, DP-FedAvg, Krum).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Setup FL: server + clientes + rondas | La data nunca sale del cliente; solo viajan parámetros. |
| 2 | FedAvg: muestreo, local epochs, agregación ponderada | Es el baseline; todo lo demás se compara contra esto. |
| 3 | Cross-device vs cross-silo | Define el régimen: K=10⁶ intermitentes vs K=20 estables. |
| 4 | Heterogeneidad: non-IID + system + partial | El paper ya prueba non-IID; en la práctica puede ser mucho más severo. |
| 5 | Ataques: model poisoning, gradient leakage (DLG) | Compartir gradientes ≠ proteger data (Zhu et al. 2019). |
| 6 | Defensas: secure aggregation, DP, Krum/Median | Lo que se usa en producción real (Google Gboard, Apple). |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Cliente | Quien guarda sus datos y entrena en su casa: un teléfono o un hospital. |
| Servidor | Coordina las rondas y combina los modelos. |
| Ronda | Enviar el modelo, entrenar localmente y combinar. |
| FedAvg | Promedio de los pesos locales, ponderado por cantidad de datos. |
| Non-IID | Cada cliente ve datos con una distribución distinta. |
| Fuga de gradiente | Reconstruir datos a partir de lo que un cliente envía. |

**Recorrido de la lección:** el problema → la intuición → el promedio a mano → FedAvg en código → non-IID → fuga → defensas.

### 1. El problema

Varios hospitales quieren un modelo común, pero no pueden o no quieren juntar sus historias clínicas. En lugar de mover los datos hacia el modelo, movemos el modelo hacia los datos.

### 2. La intuición

Varias cocinas quieren mejorar una receta sin mostrar su lista de clientes. Cada una recibe la versión actual, la ajusta según sus comensales y devuelve su versión. La central las promedia. Si una cocina atiende solo a quienes aman la sal, su versión tira hacia un extremo.

![Una ronda de FedAvg: el servidor envía pesos, los clientes entrenan, devuelven y el servidor promedia](img/ronda-fedavg.svg)

### 3. El promedio a mano

| Cliente | Ejemplos | Peso aprendido |
|---|---|---|
| 1 | 100 | 2.0 |
| 2 | 300 | 4.0 |

El promedio simple da `3.0`. FedAvg usa `(100·2.0 + 300·4.0) / 400 = 3.5`. El cliente con más datos influye más. Eso es razonable para el error promedio por ejemplo, pero puede perjudicar a clientes pequeños: mirá también el resultado por cliente.

Cuando participan solo algunos clientes en una ronda, en esta implementación el total del denominador es el de **los elegidos**.

### 4. FedAvg en código

Datos sintéticos, 10 clientes, 2 por ronda, 5 épocas locales. Comparamos con un entrenamiento central y con dos repartos: al azar (IID) y ordenado por clase (non-IID), donde cada cliente ve una sola clase.

```python
import numpy as np
from sklearn.datasets import make_classification

X, y = make_classification(n_samples=3000, n_features=10, n_informative=6, class_sep=1.0, random_state=42)
X = np.c_[X, np.ones(len(X))]                      # columna de unos = intercepto
Xtr, ytr, Xte, yte = X[:2000], y[:2000], X[2000:], y[2000:]

def local_train(w, X, y, epocas=5, lr=0.05, lote=20, seed=0):
    rng = np.random.default_rng(seed)
    w = w.copy()
    for _ in range(epocas):
        orden = rng.permutation(len(y))
        for i in range(0, len(y), lote):
            j = orden[i:i + lote]
            p = 1 / (1 + np.exp(-X[j] @ w))
            w -= lr * X[j].T @ (p - y[j]) / len(j)
    return w

def fedavg(partes, rondas=30, por_ronda=2):
    rng = np.random.default_rng(1)
    w, curva = np.zeros(Xtr.shape[1]), []
    for r in range(rondas):
        elegidos = rng.choice(len(partes), por_ronda, replace=False)
        locales = [local_train(w, Xtr[partes[k]], ytr[partes[k]], seed=100 * r + k) for k in elegidos]
        w = np.average(locales, axis=0, weights=[len(partes[k]) for k in elegidos])
        curva.append(float(((Xte @ w > 0) == yte).mean()))
    return np.array(curva)

iid = np.array_split(np.random.default_rng(0).permutation(2000), 10)
no_iid = np.array_split(np.argsort(ytr, kind="stable"), 10)     # cada cliente ve una sola clase
central = local_train(np.zeros(11), Xtr, ytr, epocas=30)
print("central:", round(float(((Xte @ central > 0) == yte).mean()), 3))
for nombre, partes in (("IID", iid), ("non-IID", no_iid)):
    c = fedavg(partes)
    print(f"{nombre:8} media últimas 10 rondas {c[-10:].mean():.3f} | mínimo {c[-10:].min():.3f} | máximo {c[-10:].max():.3f}")
```

| Entrenamiento | Accuracy en test |
|---|---|
| Central | 0.908 |
| FedAvg IID, media de las últimas 10 rondas | 0.908 (entre 0.902 y 0.913) |
| FedAvg non-IID, media de las últimas 10 rondas | 0.870 (entre 0.812 y 0.912) |

![Curvas de accuracy por ronda: IID estable y non-IID oscilante](img/iid-vs-no-iid.svg)

El máximo non-IID llega a 0.912, tan alto como los otros. El problema es la **inestabilidad**: si los dos clientes elegidos son de la misma clase, el promedio se inclina hacia ella. Por eso una sola ronda final puede engañar; mirá la curva.

Esto es una demostración sobre un problema sencillo y una semilla de reparto. No permite afirmar cuánto se degrada en otro problema. El artículo original de FedAvg **sí** probó repartos non-IID; que funcione allí no garantiza que funcione en tus datos. Del mismo modo, FedProx está pensado para la heterogeneidad, pero no tiene por qué ganar en cada experimento: en el homework reportá lo que obtengas, aunque no cumpla lo esperado, y explicá por qué.

### 5. Los pesos hablan

En regresión logística con un solo ejemplo, el gradiente de los pesos es `r·x` y el del intercepto es `r`, con `r = p − y`. Dividiendo, aparece `x`.

```python
# fuga de gradiente: un solo ejemplo, regresión logística con intercepto
w = np.random.default_rng(3).normal(0, 0.1, 11)
secreto, etiqueta = Xtr[0], ytr[0]
p = 1 / (1 + np.exp(-secreto @ w))
gradiente = (p - etiqueta) * secreto                 # lo único que ve el servidor
reconstruido = gradiente / gradiente[-1]             # el último componente es el residuo
print("error máximo de reconstrucción < 1e-9:", bool(np.abs(reconstruido - secreto).max() < 1e-9))
```

La reconstrucción coincide con el dato original (error menor que `1e-9`). El servidor no recibió el dato, pero lo recibió disfrazado. Con lotes grandes, varias épocas y redes profundas el ataque suele volverse más difícil, pero eso no es una garantía.

### 6. Defensas y qué cubre cada una

| Defensa | Qué busca | Qué no resuelve |
|---|---|---|
| Agregación segura | El servidor ve la suma, no cada aporte | Lo que revele la suma o el modelo final |
| DP-FedAvg | Limitar la influencia de un cliente: **recortar** cada actualización y agregar ruido | La utilidad puede bajar; hay que contabilizar `ε` |
| Mediana, Krum | Resistir actualizaciones maliciosas | La privacidad |

Sumar `σ = 0.01` sin recortar y sin contabilizar no da ningún `ε`: es ruido, no una garantía de privacidad diferencial. Además, agregación segura y filtros robustos chocan entre sí, porque los filtros quieren mirar aportes individuales.

### 7. Diagnóstico y cuándo usarlo

- Compará siempre contra un modelo central (en simulación) y contra cada cliente entrenando solo.
- Si oscila: probá menos épocas locales, tasa menor o más clientes por ronda.
- Registrá quiénes participan: los que se conectan poco pueden quedar fuera.
- Normalizar con estadísticas globales también requiere compartir información; planificalo.
- Medí cuántos bytes viajan por ronda antes de elegir el tamaño del modelo.

Usalo cuando los datos no se pueden mover y hay infraestructura para coordinar. Si podés centralizar de forma legítima y segura, suele ser más simple. Federar no vuelve legal un tratamiento: consultá la normativa aplicable (clase 227).

**Puente:** ya viste técnicas. La clase 227 mira las obligaciones que enmarcan su uso.

### Practicá antes de los ejercicios

1. **Clientes con 200 y 600 ejemplos, pesos 1.0 y 5.0: ¿resultado de FedAvg?**
   Respuesta: `(200 + 3000) / 800 = 4.0`.
2. **¿Por qué non-IID hace oscilar?**
   Respuesta: cada ronda optimiza hacia la mezcla de los clientes elegidos.
3. **¿FL garantiza privacidad por sí solo?**
   Respuesta: no; las actualizaciones pueden filtrar datos.
4. **En la fuga, ¿qué pasa si no hay intercepto?**
   Respuesta: conocés la dirección de `x`, pero no directamente su escala.

### Ideas para llevarte

- FL mueve modelos en lugar de datos crudos.
- FedAvg pondera por cantidad de ejemplos.
- Con datos non-IID mirá la curva completa y los resultados por cliente.
- Privacidad y robustez requieren defensas explícitas, y tienen costos.

## 📖 Definiciones y características

- **Federated learning (FL)**: paradigma de entrenamiento donde K clientes con data local entrenan un modelo conjunto coordinados por un servidor, **sin compartir data cruda**.
- **FedAvg**: el algoritmo base (McMahan 2017). Cada ronda: server envía pesos `w_t`; un subset de clientes corre **E épocas** de SGD local; server promedia: `w_{t+1} = Σ (n_k / n) * w_k`.
- **Cross-device FL**: K = millones de teléfonos, clientes intermitentes (sin conexión, batería baja), participación parcial obligatoria. Ejemplo: Gboard de Google.
- **Cross-silo FL**: K = decenas de organizaciones (hospitales, bancos), clientes estables y siempre online. Ejemplo: consorcios médicos contra cáncer.
- **Non-IID data**: la distribución `P_k(x, y)` cambia por cliente. Caso típico: cada hospital ve una mezcla distinta de patologías. FedAvg degrada y oscila.
- **Gradient leakage**: dado un gradiente compartido (especialmente con batch chico), un atacante puede **reconstruir el input original** vía optimización inversa (Zhu, Liu, Han, *Deep Leakage from Gradients*, NeurIPS 2019).
- **Secure aggregation** (Bonawitz 2017): protocolo criptográfico donde el server solo ve la **suma** de pesos de N clientes, nunca los individuales — impide que el server ataque aportes individuales (la suma todavía puede filtrar).
- **DP-FedAvg**: recortar la actualización de cada cliente y agregar ruido gaussiano calibrado (en el servidor o de forma distribuida) → garantías formales de **differential privacy** (Clase 225) sobre la presencia de un cliente.

## 📂 Dataset / recursos

- **Dataset**: sintético tabular (clasificación binaria, 2000 muestras × 10 features), split en K=10 clientes. Self-contained, sin descargas.
- Librerías: `numpy`, `scikit-learn`. Implementamos FedAvg **manualmente** — sin `flower`, `PySyft` ni `TensorFlow Federated`, para que el algoritmo quede claro.

## 🧪 Ejercicios

1. **Particionado IID**: generar 2000 muestras, split aleatorio uniforme en K=10 clientes. Verificar que cada cliente tiene ~200 muestras con clases balanceadas.
2. **Local training**: implementar `local_train(X, y, w, epochs=5, lr=0.05)` — regresión logística con SGD manual. Devuelve nuevos pesos `w_k`.
3. **FedAvg loop**: 20 rondas. En cada ronda, samplear 5 de 10 clientes; entrenar local; agregar vía `fedavg(weights, sizes)`. Trackear loss global.
4. **Centralizado vs federado**: entrenar la misma logística sobre **todo el data junto**. Verificar que FL converge a una accuracy comparable (gap < 0.03 en setting IID).
5. **Non-IID**: re-partir asignando a cada cliente solo 1-2 clases (cliente 0 ve mayoritariamente clase 0, etc.). Correr FedAvg. Mostrar que la accuracy global **degrada** y oscila más.

## 📝 Homework verificable

Notebook con:

1. Implementar FedAvg + variante **FedProx** (agrega regularización `μ/2 · ||w_k - w_t||²` al loss local — Li et al. 2020) sobre el mismo dataset non-IID.
2. Comparar curvas de loss FedAvg vs FedProx vs central (3 curvas).
3. Implementar **DP-FedAvg**: ruido gaussiano `σ=0.01` sobre los pesos agregados. Medir pérdida de accuracy.
4. Reproducir gradient leakage simple sobre 1 muestra: dado el gradiente de regresión lineal con batch=1, recuperar `x` vía minimización de `||∇_w L(w; x_hat, y) - g||²`.
5. Discutir (≤200 palabras): cuándo FL paga el costo de comunicación vs entrenamiento central + acuerdo de data sharing.

**Criterio de aceptación**: FedProx supera a FedAvg en setting non-IID (loss final menor); DP-FedAvg con `σ=0.01` pierde <0.05 de accuracy; reconstrucción de `x` con MSE < 0.01 respecto al original.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| FedAvg diverge en non-IID | Demasiadas épocas locales → client drift. **Fix**: bajar `E` (3 en vez de 10) o usar FedProx con `μ=0.01`. |
| Loss global oscila ronda a ronda | Sampleo de pocos clientes por ronda. **Fix**: aumentar `C` (fracción muestreada) o pesar más por `n_k`. |
| Cliente con `n_k=0` rompe la agregación | División por cero en pesos. **Fix**: filtrar clientes sin data antes del `Σ`. |
| Promedio simple en vez de weighted | Clientes con poca data pesan igual que los grandes. **Fix**: `Σ (n_k / n) * w_k`, no `mean(w_k)`. |
| "FL = privado por default" | Falso. Los pesos filtran data (Zhu 2019). **Fix**: combinar con secure aggregation **y** DP. |
| Pesos cargados como listas python en el server | Costo de comunicación se dispara. **Fix**: enviar `np.float16` o aplicar **compresión** (top-k sparsification, quantization). |

## ❓ Preguntas frecuentes

**❓ ¿FL es differential privacy?**

No, son ortogonales. FL **no centraliza data**, pero los pesos compartidos pueden filtrar muestras individuales. DP da garantías formales (Clase 225). Producción real usa **FL + secure aggregation + DP** combinados.

**❓ ¿Cuándo elegir FL en vez de entrenar centralizado?**

Cuando la data **no puede moverse**: regulación (HIPAA, GDPR), data en edge (teclados, wearables), competidores que quieren modelo conjunto sin compartir clientes. Si podés centralizar, **centralizá** — es 10-100× más barato en comunicación y converge mejor.

**❓ ¿Cuánto cuesta la comunicación?**

Es el cuello de botella real. Cada ronda envía O(|w|) bytes por cliente — para una red de 10M params en float32 son 40 MB **por cliente, por ronda**. Por eso existen técnicas de compresión, quantization y top-k sparsification.

**❓ ¿FedAvg está obsoleto?**

Sigue siendo el baseline. Variantes modernas: **FedProx** (regularización local, 2020), **SCAFFOLD** (control variates para non-IID, 2020), **FedOpt** (Adam/Yogi del lado server, 2021). Todas se comparan contra FedAvg.

**❓ ¿Qué framework usar en producción?**

[**Flower**](https://flower.dev/) es agnóstico al ML framework y el más adoptado en investigación reciente. **TensorFlow Federated** si ya estás en TF. **PySyft** si querés combinar con SMPC/HE. Para móvil: TFF Lite y la stack interna de Google (no abierta).

## 🔗 Referencias

- McMahan, B., Moore, E., Ramage, D., Hampson, S., Arcas, B. *Communication-Efficient Learning of Deep Networks from Decentralized Data* (AISTATS 2017) — el paper original de FedAvg: <https://arxiv.org/abs/1602.05629>.
- Kairouz, P. et al. *Advances and Open Problems in Federated Learning* (FnTML 2021) — survey canónico, 50+ autores: <https://arxiv.org/abs/1912.04977>.
- Zhu, L., Liu, Z., Han, S. *Deep Leakage from Gradients* (NeurIPS 2019) — el ataque de reconstrucción desde gradientes: <https://arxiv.org/abs/1906.08935>.
- Bonawitz, K. et al. *Practical Secure Aggregation for Privacy-Preserving Machine Learning* (CCS 2017) — el protocolo de Google.
- [Flower framework](https://flower.dev/) — librería FL agnóstica al framework ML.
- Li, T., Sahu, A., Talwalkar, A., Smith, V. *Federated Learning: Challenges, Methods, and Future Directions* (IEEE Signal Processing, 2020).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-226-federated-learning-intro-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-226-federated-learning-intro-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 227 — GDPR y AI Act (EU)](../227-gdpr-y-ai-act-eu/README.md)
