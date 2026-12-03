# Clase 204 — Shadow deployment y canary releases

> Parte: **4 — MLOps** · Fuente: Huyen **cap. 11** + Fowler, *Continuous Delivery* + [Istio traffic management](https://istio.io/latest/docs/concepts/traffic-management/). ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Desplegar un modelo nuevo **sin arriesgar producción**: primero en **shadow** (recibe tráfico real pero sus predicciones no se devuelven al usuario), después **canary** (1% → 5% → 25% → 100% del tráfico). Convertir "creo que esto es mejor" en "lo medí en producción real".

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Implementar **shadow mode**: doble call (champion + challenger), respuesta del champion al user, log de ambas para análisis offline.
- Configurar **canary release** progresivo (1% → 5% → 25% → 100%) con K8s + Istio, o con feature flag a nivel app (LaunchDarkly, Unleash).
- Definir **rollback automático**: si la métrica del canary degrada >X%, volver al 100% champion en <5 min.
- Implementar **A/B test** correcto: muestra del mismo segmento, métrica primaria pre-registrada, poder estadístico calculado.
- Diferenciar **shadow** (sin riesgo, costo doble) de **canary** (riesgo limitado, costo nuevo solo).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Shadow vs canary vs blue-green vs A/B | 4 estrategias, propósitos distintos. |
| 2 | Implementación: app-level vs infra-level | Feature flag (LaunchDarkly) vs Istio/AWS ALB. |
| 3 | Métrica de "salud" del canary | Latency, error rate, business KPI proxy. |
| 4 | Rollback automático | Sin esto, canary es solo "esperar a que algo rompa". |
| 5 | Análisis de shadow data | Comparación distribucional (KS) + métricas estimadas. |
| 6 | A/B test riguroso | Effect size + poder + duración mínima. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Shadow | El modelo nuevo calcula en paralelo y su respuesta no se usa. |
| Canary | Una fracción chica de usuarios recibe de verdad el modelo nuevo. |
| Asignación estable | El mismo usuario cae siempre en el mismo grupo. |
| Rollback | Volver al modelo anterior. |
| Poder estadístico | Probabilidad de detectar un efecto que realmente existe. |

**Recorrido de la lección:** el problema → shadow → canary → cuántos datos hacen falta → rollback → infraestructura → práctica.

### El problema

Un challenger que gana offline (clase 203) todavía puede fallar en producción: recibe campos vacíos que no había visto, tarda demasiado o mejora la accuracy y empeora las ventas. Hay que probarlo con tráfico real **limitando el daño posible**.

Un piloto nuevo primero observa desde la cabina (shadow) y después vuela pocos tramos supervisados (canary).

![Comparación del flujo de pedidos en shadow y en canary](img/estrategias.svg)

### Shadow: mirar sin tocar

Cada pedido va a los dos modelos. Al usuario le llega solo el champion; ambas salidas se registran.

A mano, con cinco pedidos: champion `[1, 0, 1, 1, 0]` y challenger `[1, 0, 0, 1, 0]`. Coinciden en 4 de 5, un acuerdo del 80 %.

```python
import numpy as np

rng = np.random.default_rng(7)
score = rng.uniform(0, 1, 1000)
champion = (score > 0.50).astype(int)
challenger = (score > 0.55).astype(int)       # candidato más exigente

respuesta = champion                          # lo único que ve el usuario
print("acuerdo:", np.mean(champion == challenger))
print("aprobados:", champion.mean(), "->", challenger.mean())
```

El desacuerdo no dice quién tiene razón: dice **dónde mirar**. Shadow detecta errores, latencia y cambios grandes de comportamiento, pero no puede medir cómo reacciona el usuario, porque este nunca ve la respuesta nueva.

### Canary: asignar de forma estable

Sortear en cada pedido haría que una persona salte entre modelos. En cambio, se calcula un hash del identificador y se lo convierte en un número de 0 a 99, el "balde".

```python
import hashlib

def grupo(usuario, porcentaje, experimento="modelo-v2"):
    clave = f"{experimento}:{usuario}".encode()
    balde = int(hashlib.sha256(clave).hexdigest(), 16) % 100
    return "challenger" if balde < porcentaje else "champion"

usuarios = [f"u{i}" for i in range(10_000)]
al_5 = {u for u in usuarios if grupo(u, 5) == "challenger"}
al_25 = {u for u in usuarios if grupo(u, 25) == "challenger"}
print(len(al_5), len(al_25), al_5 <= al_25)
```

Al subir del 5 % al 25 %, quienes ya estaban se quedan. El nombre del experimento entra en la clave para que otro experimento reparta distinto. No uses `hash()` de Python para esto: con textos cambia entre procesos.

### Cuántos datos hacen falta

Para comparar dos proporciones, con significancia 0,05 y poder 0,8, una aproximación del tamaño **por grupo** es `(1,96 + 0,84)² · [p1(1−p1) + p2(1−p2)] / (p2 − p1)²`.

A mano, para pasar de 0,80 a 0,82: `7,84 × (0,16 + 0,1476) / 0,0004`, unas 6.000 observaciones por grupo.

```python
from scipy.stats import norm

def muestra_por_grupo(p1, p2, alfa=0.05, poder=0.8):
    z = norm.ppf(1 - alfa / 2) + norm.ppf(poder)
    return int(np.ceil(z**2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p2 - p1) ** 2))

for mejora in (0.04, 0.02, 0.01):
    print(mejora, muestra_por_grupo(0.80, 0.80 + mejora))
```

![Muestra necesaria por grupo según el tamaño de la mejora a detectar](img/muestra.svg)

Detectar la mitad de efecto exige cerca de **cuatro veces** más datos. Con un canary del 5 %, el grupo chico es el que marca el reloj: si recibe 300 observaciones por día, juntar 6.000 lleva unos 20 días. El diseño del test se desarrolla en la clase 185.

### Rollback con reglas escritas antes

Un canary sirve si hay una condición de salida. Exigir varias ventanas malas seguidas evita reaccionar a un pico.

```python
latencia_champion = [100, 102, 99, 101, 100, 103]
latencia_canary = [105, 180, 104, 135, 140, 150]

malas, peso = 0, 5
for ventana, (a, b) in enumerate(zip(latencia_champion, latencia_canary), 1):
    malas = malas + 1 if b > 1.2 * a else 0
    if malas == 3:
        peso = 0
        print("rollback en la ventana", ventana)
        break
print("peso final del canary:", peso)
```

La ventana 2 es mala pero aislada. Estas reglas protegen **métricas de guarda** (errores, latencia). No reemplazan el análisis de la métrica principal, y mirar el p-valor a cada rato para frenar cuando "da significativo" infla los falsos positivos.

### En la infraestructura

Requiere un cluster con Istio; es un fragmento de `VirtualService` y no se ejecutó.

```text
http:
- route:
  - destination: {host: modelo, subset: champion}
    weight: 95
  - destination: {host: modelo, subset: challenger}
    weight: 5
```

Un peso de Istio reparte pedidos, no usuarios: para que sea estable hay que agregar enrutado por cabecera o cookie, o hacer la asignación en la aplicación.

### Diagnóstico, cuándo usarlo y qué sigue

- **El canary recibe mucho más o menos de lo esperado:** revisá la asignación antes de leer métricas.
- **Los grupos ya diferían antes del cambio:** no son comparables.
- **Shadow vuelve lento al sistema:** ejecutalo de forma asíncrona o sobre una muestra.

No uses shadow si el modelo produce efectos (cobrar, enviar correos) que no podés aislar. Con poco tráfico, un canary detecta fallas groseras, no mejoras finas. En la **clase 205** el foco pasa de si el modelo funciona a **por qué** decide lo que decide.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Qué estrategia no muestra a ningún usuario la salida del modelo nuevo?
2. Un usuario cae en el balde 12. ¿Está en el canary al 10 %? ¿Y al 25 %?
3. Si querés detectar una mejora cinco veces menor, ¿cuánto crece la muestra, aproximadamente?
4. ¿Por qué exigir tres ventanas malas?

**Respuestas**

1. Shadow.
2. Al 10 % no; al 25 % sí.
3. Unas 25 veces.
4. Para no volver atrás por un pico aislado, a cambio de reaccionar más tarde.

### Ideas para llevarte

- Shadow prueba el funcionamiento; canary expone y mide.
- La asignación debe ser estable y reproducible.
- Los efectos chicos necesitan muchos datos.
- Las condiciones de rollback se escriben antes de empezar.

## 📖 Definiciones y características

- **Shadow deployment**: el modelo nuevo recibe el mismo tráfico que el viejo, predice, pero su predicción **NO se devuelve al usuario**. Se loggea para análisis. Ventaja: cero riesgo. Costo: 2× compute.
- **Canary release**: % del tráfico real es servido por el modelo nuevo. Empezar 1%, escalar gradual. Si métricas OK al 100%, el canary se convierte en champion. Si no, rollback.
- **Blue-green**: dos versiones desplegadas simultáneamente (blue=actual, green=nueva). Switch del LB de blue→green en un momento puntual. Rollback = switch back. Sin gradualidad, pero rollback instantáneo.
- **A/B test**: comparación estadística entre dos variantes con asignación random por usuario (sticky). Mide impacto en KPI de negocio (no solo en accuracy). Requiere poder estadístico calculado.
- **Sticky assignment**: el mismo usuario siempre cae en la misma variante (hash por user_id). Evita que un usuario vea ambos modelos y "engañe" la medición.
- **Rollback automático**: cuando alguna métrica clave del canary cae bajo un umbral (latency p99 > X, error rate > Y%, conversion rate cae > Z%), el sistema vuelve el peso del canary a 0 sin intervención humana.
- **Guardrail metric**: métrica que NO querés que empeore aunque la primaria mejore. Ej: latency, errors. Si guardrail rompe → rollback aunque "el modelo prediga mejor".

## 📂 Dataset / recursos

- **Stack ejemplo**: FastAPI + Istio (canary) o feature flag in-process (shadow simple).
- Librerías: `scipy.stats` (A/B test), `numpy`.

## 🧪 Ejercicios

1. **Shadow en proceso**: en el FastAPI de Clase 199, agregá la lógica: cargá `model_champion` y `model_challenger`. En `/predict`, predeci con ambos, devolvé solo champion, log los dos en JSON. Después de 1000 requests, analizá la distribución de diferencias.
2. **Canary con feature flag**: implementá un toggle `CANARY_PERCENT` (env var). Si `random.random() < CANARY_PERCENT/100`, usá challenger. Sticky: hash por `user_id` para que el mismo user vea siempre lo mismo dentro del test.
3. **Canary con Istio**: `VirtualService` con `weight: 95 / 5`. `kubectl apply` y verificá distribución de tráfico con `kubectl logs`.
4. **Rollback automático**: agregá un sidecar (Python script) que cada 60 s consulta Prometheus: si `latency_p99{model=challenger} > 200ms`, cambia el `weight` a `100 / 0` automáticamente.
5. **A/B test riguroso**: calculá tamaño de muestra para detectar `δ = 0.02` en accuracy con `α=0.05`, `power=0.8`. Corré el A/B test el tiempo necesario para acumular ese N. Reportá p-value + CI de la diferencia.

## 📝 Homework verificable

Sistema de deployment con:

1. Modelo champion en producción sirviendo 100% del tráfico.
2. Endpoint `/admin/canary` que setea peso del challenger (sticky por user_id hash).
3. Métricas en Prometheus: `predictions_total{model, class}`, `latency_seconds{model}`, `error_rate{model}`.
4. Alerta + auto-rollback si: `latency_p99{model=challenger} > 1.2 * latency_p99{model=champion}` durante 5 min seguidos.
5. Dashboard Grafana con: distribución de tráfico, latency por modelo, agreement rate champion-challenger, business KPI proxy.
6. Runbook documentando los pasos: shadow 7 días → canary 1% 24 h → 5% 24 h → 25% 48 h → 100%.

**Criterio de aceptación**: simular un challenger con `time.sleep(0.5)` artificial (alta latencia). El rollback automático debe activarse en <10 min, sin pérdida de servicio para usuarios fuera del canary.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Canary muestra mejor accuracy pero peor business KPI | Métrica offline (accuracy) ≠ métrica online (conversion). **Fix**: el A/B test debe pre-registrar la métrica primaria de negocio, no la accuracy. |
| El A/B test "ganó" pero la decisión no se replica al rollout 100% | **Regression to the mean** + tamaño de muestra insuficiente. **Fix**: calcular sample size **antes** del test, no después. Si N<requerido, el resultado es ruido. |
| El user ve modelos distintos en distintos requests | Asignación no es sticky. **Fix**: hash por user_id, no por request_id. Si no hay user_id: hash por cookie/IP + agregar más estabilidad. |
| Shadow no es "free" como prometieron — el sistema cae | 2× compute requiere 2× capacidad. **Fix**: dimensionar antes de habilitar shadow. Para modelos caros: shadow sobre N% del tráfico, no 100%. |
| Canary a 5% no muestra estadística significativa después de 1 semana | El N es chico — 5% × N usuarios típicos requiere tiempo. **Fix**: aumentar % o aceptar test largo. Si la decisión es urgente: empezar con canary más grande (riesgo a cambio). |
| Rollback automático se dispara por ruido | Umbral muy estricto o ventana muy chica. **Fix**: ventana de 5+ min, requerir N mediciones consecutivas, no 1 spike. |

## ❓ Preguntas frecuentes

**❓ ¿Shadow obligatorio antes de canary?**

Para modelos críticos: sí. Shadow detecta bugs evidentes (modelo cae, output con NaN) sin afectar usuarios. Canary asume que el modelo funciona y mide impacto. Si saltás shadow, podés desplegar un modelo roto al 1% real.

**❓ ¿Canary o blue-green?**

Canary: gradual, deteccion temprana, recovery limitado. Blue-green: rollback instantáneo (un switch), sin gradualidad — el 100% se va o no se va. Para ML: canary es más común (cambios en distribución de tráfico revelan problemas que blue-green no).

**❓ ¿Tengo que usar Istio?**

No. Alternativas:
- AWS ALB/NLB con weighted target groups
- GCP Cloud Load Balancing weighted backends
- App-level feature flag (LaunchDarkly, Unleash) — más simple, opera fuera del infra
- Nginx con `split_clients`

Istio agrega valor cuando ya tenés service mesh.

**❓ ¿Cómo elijo la métrica primaria del A/B?**

Debe ser: (1) **directly tied to business value** (revenue, retention, conversion), (2) **medible rápido** (mejor: detectable en días, no meses), (3) **una sola** (multi-metric = comparison-shopping, mala práctica). Métricas técnicas (accuracy, AUC) son **proxies** — útiles pero no la métrica final.

**❓ ¿Y si el canary mejora un segmento y empeora otro?**

Análisis por segmento siempre. Si segmento A mejora 10% y segmento B empeora 5%: discutir trade-off con producto. Algunas opciones: (a) modelo distinto por segmento, (b) re-entrenar con foco en B, (c) decidir explícitamente que A pesa más.

**❓ ¿Stat test correcto para A/B con accuracy?**

Para **proporciones** (CTR, conversion): test de proporciones con corrección de continuidad. Para **medias** (latencia, revenue/user): t-test de Welch (no asume varianzas iguales). Para **counts** (clicks/usuario): Mann-Whitney o bootstrap (típicamente no-normal). Ver Parte 3 (clases 176-178 y 185) para más detalle.

## 🔗 Referencias

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 11** — *Model Deployment* y *Continuous Delivery*.
- Fowler, M. — [*CanaryRelease*](https://martinfowler.com/bliki/CanaryRelease.html) y [*BlueGreenDeployment*](https://martinfowler.com/bliki/BlueGreenDeployment.html).
- [Istio Traffic Splitting tutorial](https://istio.io/latest/docs/tasks/traffic-management/traffic-shifting/).
- Kohavi, R. et al. *Trustworthy Online Controlled Experiments* (Cambridge, 2020) — la biblia del A/B test.
- [LaunchDarkly](https://launchdarkly.com/) / [Unleash](https://www.getunleash.io/) — feature flags as a service.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-204-shadow-deployment-y-canary-releases-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-204-shadow-deployment-y-canary-releases-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 205 — Interpretabilidad: SHAP, LIME, PDP, ICE](../205-interpretabilidad-shap-lime-pdp-ice/README.md)
