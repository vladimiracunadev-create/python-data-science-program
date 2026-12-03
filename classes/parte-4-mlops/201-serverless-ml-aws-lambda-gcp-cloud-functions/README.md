# Clase 201 — Serverless ML: AWS Lambda, GCP Cloud Functions

> Parte: **4 — MLOps** · Fuente: Huyen **cap. 11** + [docs Lambda container images](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html) + [Cloud Functions 2nd gen](https://cloud.google.com/functions/docs/concepts/execution-environment). ⏱️ Duración estimada: **75 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Desplegar un modelo como **función serverless** que escala de 0 a N sin gestionar servidores. Decidir cuándo serverless **gana** (tráfico bursty, batch chico, no podés mantener infra) y cuándo **pierde** (cold start crítico, modelo >1 GB, latencia <50 ms requerida).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Empaquetar un modelo sklearn/XGBoost como **Lambda Container Image** (hasta 10 GB) o **Cloud Function 2nd gen** (build automático con Buildpacks).
- Mitigar **cold starts** con: provisioned concurrency (Lambda), min-instances=1 (Cloud Functions), o snapshot-based init (SnapStart, solo con paquetes ZIP).
- Configurar **API Gateway** o **HTTP trigger** para exponer la función como REST.
- Calcular costo: $/M invocations × duration × memory, vs un pod K8s 24/7.
- Reconocer límites: timeout 15 min (Lambda), payload 6 MB sync / 256 KB async, disco efímero 512 MB `/tmp` (10 GB con `ephemeral-storage`).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Modelo de ejecución: scale-to-zero, request-per-instance | Diferente a K8s/EC2 24/7. |
| 2 | Cold start vs warm | El bug que arruina la UX. |
| 3 | Package formats: ZIP (≤250 MB) vs Container (≤10 GB) | Para modelos ML: container. |
| 4 | Cost model: invocations + GB-seconds | Cruce con K8s al ~1M req/día sostenido. |
| 5 | Provisioned concurrency / min-instances | Cambia la economía y la latencia. |
| 6 | Cuándo NO usar serverless | Modelos grandes, latencia <50 ms, stateful. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Función serverless | Código que el proveedor ejecuta cuando llega un pedido; vos no administrás la máquina. |
| Instancia | Una copia viva de tu función; en Lambda atiende un pedido a la vez. |
| Cold start | Espera extra del primer pedido de una instancia nueva: arrancar y cargar el modelo. (En recomendadores el término significa otra cosa: falta de historial; clase 221.) |
| GB-segundo | Unidad de cobro: memoria reservada (GB) por tiempo de ejecución (s). |
| Concurrencia | Cuántos pedidos se están atendiendo al mismo tiempo. |

**Recorrido de la lección:** el problema → cómo vive una instancia → cuánto se paga → código → comandos del proveedor → diagnóstico → práctica.

### El problema

Un servicio como el de la clase 199, desplegado en el cluster de la clase 200, está prendido las 24 horas. Si recibe pedidos solo a ratos, pagás horas de espera. Serverless invierte el trato: no reservás nada hasta que llega un pedido, y a cambio algunos pedidos tienen que esperar a que se arme la instancia.

Pensá en un taxi frente a un auto propio. El taxi no cuesta nada mientras no viajás, pero hay que esperarlo; el auto está siempre listo y se paga aunque quede estacionado.

### Cómo vive una instancia

1. Llega un pedido y no hay instancia libre: el proveedor crea una.
2. Se ejecuta el código **de módulo** (imports y carga del modelo). Esto es parte del cold start.
3. Se ejecuta el `handler` con el pedido.
4. La instancia queda libre un rato. Si llega otro pedido, solo corre el paso 3.
5. Pasado un tiempo sin uso, el proveedor la descarta. Ese tiempo no está garantizado.

De acá sale la regla principal: **el modelo se carga fuera del handler**. Un ejemplo a mano, con supuestos redondos: cargar tarda 2.000 ms y predecir 80 ms. En 100 pedidos seguidos sobre una misma instancia:

- Cargando fuera: `2000 + 100 × 80 = 10.000 ms`.
- Cargando dentro: `100 × (2000 + 80) = 208.000 ms`.

![Línea de tiempo de un pedido en frío y dos pedidos en caliente en una misma instancia](img/cold-warm.svg)

Y la cantidad de instancias sale de otra cuenta simple. La concurrencia promedio es `pedidos por segundo × duración`: con 100 pedidos por segundo de 0,08 s hay 8 pedidos simultáneos, es decir unas 8 instancias ocupadas. Los picos exigen más, y cada instancia nueva paga su cold start.

### Cuánto se paga

El costo por demanda tiene dos partes: un cargo por pedido y otro por GB-segundo. Usamos precios **de ejemplo** (0,20 USD por millón de pedidos y 0,0000166667 USD por GB-segundo); verificá la tabla vigente de tu región antes de decidir.

Con 512 MB (0,5 GB) y 80 ms, un millón de pedidos consume `1.000.000 × 0,08 × 0,5 = 40.000 GB-segundos`. Son 0,67 USD, más 0,20 USD de pedidos: **0,87 USD**.

Compará con un servidor fijo de 120 USD al mes (otro supuesto): el cruce está en unos 138 millones de pedidos al mes, cerca de 4,6 millones por día. El cruce **no es una constante**: si subís memoria o duración, baja mucho. Por eso las cifras de referencia que aparecen más abajo sirven como alerta, no como regla.

![Costo mensual de serverless según pedidos por día frente a un servidor de costo fijo](img/costo.svg)

### El mismo mecanismo en código

No hace falta una cuenta cloud para ver la estructura de un handler:

```python
import json
import pickle

import numpy as np
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression

X, y = load_iris(return_X_y=True)
artefacto = pickle.dumps(LogisticRegression(max_iter=1000).fit(X, y))

CARGAS = []                              # para contar cuántas veces se carga

def cargar_modelo():
    CARGAS.append(1)
    return pickle.loads(artefacto)       # en la nube: leer del disco o de S3

MODELO = cargar_modelo()                 # nivel de módulo: una vez por instancia

def lambda_handler(event, context):
    datos = json.loads(event["body"])
    fila = np.array(datos["features"], dtype=float).reshape(1, -1)
    clase = int(MODELO.predict(fila)[0])
    return {"statusCode": 200, "body": json.dumps({"class": clase})}

evento = {"body": json.dumps({"features": [5.1, 3.5, 1.4, 0.2]})}
for _ in range(3):
    print(lambda_handler(evento, None))
print("cargas del modelo:", len(CARGAS))
```

Tres pedidos, una sola carga. El `handler` recibe texto y devuelve texto: convertir y validar la entrada es tu trabajo.

La cuenta de costos, escrita para poder mover los supuestos:

```python
def costo_mensual(pedidos, memoria_gb=0.5, segundos=0.08,
                  por_millon=0.20, por_gb_s=0.0000166667):
    return pedidos / 1e6 * por_millon + pedidos * segundos * memoria_gb * por_gb_s

fijo = 120.0                             # supuesto: servidor propio, USD/mes
unitario = costo_mensual(1_000_000)
print("USD por millón:", round(unitario, 2))
print("cruce (millones/mes):", round(fijo / unitario, 1))
print("100 pedidos/s sostenidos:", round(costo_mensual(100 * 86400 * 30), 2))
```

A 100 pedidos por segundo sostenidos da unos 225 USD al mes: más que el servidor supuesto, siempre que ese servidor realmente aguante la carga.

### Con el proveedor real

Estos comandos requieren cuenta, red y permisos; no se ejecutaron acá. `ACCOUNT`, `REGION` y `ROL` son marcadores.

```text
docker build -t ACCOUNT.dkr.ecr.REGION.amazonaws.com/iris-lambda:1 .
docker push ACCOUNT.dkr.ecr.REGION.amazonaws.com/iris-lambda:1
aws lambda create-function --function-name iris --package-type Image \
  --code ImageUri=ACCOUNT.dkr.ecr.REGION.amazonaws.com/iris-lambda:1 \
  --role ROL --timeout 30 --memory-size 512

gcloud functions deploy iris --gen2 --runtime=python312 --trigger-http \
  --source=. --entry-point=predict --memory=512Mi
```

SnapStart, que restaura una foto de la instancia ya inicializada, funciona con paquetes ZIP y runtimes compatibles, **no** con imágenes de contenedor.

### Diagnóstico, cuándo usarlo y qué sigue

- **Solo algunos pedidos son lentos:** buscá `Init Duration` en los logs; son cold starts.
- **Todos son lentos:** buscá cargas o conexiones dentro del handler, o memoria insuficiente (en Lambda la CPU crece con la memoria).
- **Aparecen errores en los picos:** revisá el límite de concurrencia y los reintentos.

Usalo con tráfico irregular, modelos chicos y equipos sin tiempo para operar un cluster. Evitalo si la latencia máxima es estricta, el modelo tarda mucho en cargar o la carga es alta y constante.

En la **clase 202** el modelo ya está sirviendo, donde sea que viva, y aparece la pregunta siguiente: cómo saber si los datos que recibe se parecen a los del entrenamiento.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con carga de 3 s y predicción de 100 ms, ¿cuánto tarda el primer pedido y cuánto el segundo en la misma instancia?
2. Llegan 50 pedidos por segundo y cada uno dura 0,2 s. ¿Cuántas instancias ocupadas hay en promedio?
3. Si duplicás la memoria sin que cambie la duración, ¿qué parte del costo se duplica?
4. ¿Por qué no sirve guardar el historial de un usuario en una variable global?

**Respuestas**

1. Unos 3,1 s el primero y 100 ms el segundo, sin contar red ni arranque del runtime.
2. `50 × 0,2 = 10`.
3. La de GB-segundos; el cargo por pedido no cambia.
4. Cada instancia tiene su propia memoria y puede desaparecer en cualquier momento.

### Ideas para llevarte

- Serverless cambia costo fijo por costo por uso, a cambio de una cola de latencia.
- El modelo se carga a nivel de módulo, nunca en cada pedido.
- Concurrencia promedio = pedidos por segundo × duración.
- El punto de cruce se calcula con tus números.
- Las instancias son descartables: el estado va afuera.

## 📖 Definiciones y características

- **Cold start**: tiempo entre llegada del request y arranque del runtime + carga del modelo en una instancia nueva. Lambda Python: ~300 ms (runtime) + tu init code. Con modelo grande: 5-15 s.
- **Warm**: instancia ya inicializada que recibe request → latencia = solo `predict`. Lambda mantiene warm ~5-15 min sin invocations (no garantizado).
- **Provisioned Concurrency** (Lambda): pagás por mantener N instancias warm permanentemente. Elimina cold starts a cambio de costo fijo.
- **SnapStart** (Lambda; Java, Python 3.12+ y .NET 8+, solo paquetes ZIP, no imágenes de contenedor): toma un snapshot después de init y lo restaura, lo que reduce el cold start; cuánto, hay que medirlo.
- **Cloud Functions 2nd gen** (basado en Cloud Run): timeouts hasta 60 min, hasta 32 GB RAM, mejor cold start que 1st gen, y la opción `--min-instances=1` para mantener warm.
- **API Gateway**: pone HTTP delante de Lambda. Maneja auth, throttling, CORS. Cobra extra por request — para tráfico volumétrico, **Lambda Function URL** (gratis) es alternativa.
- **Provisioned vs On-Demand**: provisioned mantiene N instancias warm (no escala a 0). On-demand escala a 0. Trade-off costo vs latency tail.

## 📂 Dataset / recursos

- **Modelo**: `LogisticRegression` sobre Iris (chico — buen fit serverless).
- **Tools**: AWS CLI + SAM (Serverless Application Model), o `gcloud functions deploy`.
- **Imagen base Lambda**: `public.ecr.aws/lambda/python:3.12`.

## 🧪 Ejercicios

1. **Lambda con container**: buildeá un Dockerfile basado en `public.ecr.aws/lambda/python:3.12`, copiá `app.py` con `lambda_handler(event, context)`, y `model.pkl`. Push a ECR. `aws lambda create-function` con `--package-type Image`.
2. **API Gateway**: creá una API HTTP y conectala a la Lambda. `curl <api-url>/predict -d '{"features":[5.1,3.5,1.4,0.2]}'`. Medí latencia primera vs segunda llamada (cold vs warm).
3. **Provisioned Concurrency**: configurá `provisioned-concurrency=1` en la Lambda. Vuelve a medir — debería eliminar el cold start.
4. **Cloud Functions equivalent**: `gcloud functions deploy iris --gen2 --runtime=python312 --trigger-http --source=. --entry-point=predict --memory=512Mi --min-instances=1`. Compará cold start con Lambda.
5. **Cost calc**: asumí 100 req/s sostenido, modelo en RAM 512 MB, 80 ms p99. Calculá $/mes en Lambda vs un pod K8s con 4 vCPU 24/7. Encontrá el punto de cruce.

## 📝 Homework verificable

1. Lambda function (container image) que sirve `predict` con cold start <3 s y warm <80 ms.
2. API Gateway HTTP exponiendo la Lambda.
3. CloudWatch alarm que dispara si `Errors > 5` en 5 min, o `Duration P99 > 1000 ms`.
4. Script `python cost_analysis.py` que dado `req_per_second_mean`, `req_size`, `mem_mb`, `duration_ms` calcula $/mes en (a) Lambda on-demand, (b) Lambda con PC=2, (c) ECS Fargate equivalente, (d) K8s con 3 pods t3.medium.
5. Recomendación escrita: para tu workload, qué opción elegir y por qué.

**Criterio de aceptación**: `curl <api>/predict` responde en <100 ms (warm) y <3 s (cold), el cost analysis identifica el punto de cruce correcto (típicamente serverless gana <~500k requests/día sostenido).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Cold start de 30 s | Carga del modelo dentro del `handler`. **Fix**: cargar a **module level** (fuera del handler) — se carga una vez por instancia, no por request. |
| `Task timed out after 3.00 seconds` | Default Lambda timeout es 3 s. **Fix**: `aws lambda update-function-configuration --timeout 30` (máximo 900). Cloud Functions 2nd gen default 60 s, máx 3600. |
| Imagen ZIP excede 250 MB descomprimido | Probablemente trayendo `numpy`+`scipy`+`pandas`. **Fix**: cambiar a **Container Image** (hasta 10 GB). Lambda runtime soporta imágenes OCI desde 2020. |
| Pérdida de estado entre invocations | Esperado: cada instancia es efímera. **Fix**: estado en DynamoDB, S3, ElastiCache. NO en `/tmp` (cleared en cold start). |
| Costos explotaron | (1) Provisioned concurrency olvidada. (2) Loops infinitos o retries en cascade. (3) Memoria sobre-asignada (Lambda cobra por GB-second). **Fix**: CloudWatch metrics + cost anomaly detection. |
| `errorMessage: Unable to import module` | Falta una dep o estructura incorrecta. **Fix**: en Container Image, asegurarse que `CMD ["app.lambda_handler"]` referencia `app.py` con función `lambda_handler`. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo serverless conviene para ML?**

(1) Tráfico bursty con valles largos (1000 req/min picos, 0 req/min noche). (2) Modelo chico (<1 GB) y latencia tolerante (>200 ms p99 OK). (3) Equipo sin DevOps. (4) Predicciones batch ad-hoc (S3 trigger). Suma ~70% de los casos típicos en startups.

**❓ ¿Cuándo NO?**

(1) Latencia estricta <50 ms — cold start es matador. (2) Modelo grande (>3 GB) — init carísimo. (3) Throughput sostenido >1000 req/s 24/7 — sale más caro que K8s. (4) Stateful: caches calientes, sessions, websockets persistentes.

**❓ ¿Lambda o SageMaker Serverless Inference?**

SageMaker Serverless: built-in para ML (deploy con un click desde model registry, batch transform). Misma idea de scale-to-zero. Latencia similar. Pros: integración con SageMaker; cons: vendor-locked y más caro por request. Para ML puro en AWS: SageMaker. Para mezcla ML + lógica de negocio: Lambda.

**❓ ¿GPU en serverless?**

Lambda no tiene GPU. Cloud Run sí ofrece GPU (según región y cuota). Otras opciones de inferencia GPU serverless: **Modal**, **Replicate** (SaaS de terceros). Sino: K8s con GPU nodes.

**❓ ¿Cómo monitoreo cold start vs warm?**

CloudWatch: métrica `InitDuration` (solo en cold), `Duration` (siempre). Lambda Insights agrega CPU/mem/network. Para correlacionar con latencia user-facing: X-Ray tracing.

**❓ ¿Container Image vs Layer?**

Lambda Layers: hasta 5 layers compartidos entre funciones; función y layers suman como máximo 250 MB descomprimidos. Container Image: hasta 10 GB, todo en uno. Para ML moderno: Container Image siempre — más simple, sin límite efectivo.

## 🔗 Referencias

- Huyen, Chip. *Designing Machine Learning Systems* (O'Reilly, 2022), **cap. 11**.
- [AWS Lambda container images for Python](https://docs.aws.amazon.com/lambda/latest/dg/python-image.html).
- [Lambda SnapStart for Python](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html).
- [Cloud Functions 2nd gen](https://cloud.google.com/functions/docs/2nd-gen/overview).
- [Modal](https://modal.com/) — serverless con GPU para ML.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-201-serverless-ml-aws-lambda-gcp-cloud-functions-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-201-serverless-ml-aws-lambda-gcp-cloud-functions-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 202 — Monitoreo: data drift, model drift, alertas](../202-monitoreo-data-drift-model-drift-alertas/README.md)
