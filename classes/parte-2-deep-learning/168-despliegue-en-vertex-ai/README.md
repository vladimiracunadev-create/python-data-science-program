# Clase 168 — Despliegue en Vertex AI

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 19** § *Deploying a Model to Vertex AI* + docs Vertex AI. ⏱️ Duración estimada: **60 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Desplegar un modelo a **Vertex AI** (GCP) — el servicio managed de Google para servir modelos sin maintener infrastructure. Conocer alternativas: **AWS SageMaker**, **Azure ML**, **Modal**, **Replicate**, **HuggingFace Inference Endpoints**.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Subir un modelo a Vertex AI Model Registry.
- Crear un Endpoint y deployar el modelo.
- Hacer requests a un endpoint Vertex AI.
- Comparar managed (Vertex/SageMaker) vs self-hosted (TF Serving + GKE/EKS).
- Conocer alternativas modernas (Modal, Replicate) para deploy serverless.

## 🗺️ Temas

- Vertex AI Model Registry.
- Endpoint creation + traffic split (A/B testing).
- gcloud CLI: `gcloud ai models upload`, `gcloud ai endpoints deploy-model`.
- Pricing: la predicción online de modelos propios se cobra por tiempo de nodo (CPU/GPU) desplegado.
- Alternativas: SageMaker, Azure ML, Modal, Replicate.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Servicio administrado | El proveedor opera las máquinas; vos configurás qué correr. |
| Model Registry | Catálogo de modelos con sus versiones. |
| Endpoint | Dirección estable a la que se envían pedidos. |
| Réplica | Una copia del modelo corriendo en una máquina. |
| Traffic split | Qué porcentaje de pedidos recibe cada versión desplegada. |

**Recorrido de la lección:** el problema → la intuición → los cuatro pasos → réplicas y costo → reparto de tráfico → seguridad, limpieza y diagnóstico → práctica.

### 1. El problema que resuelve

En la clase 166 levantaste un servidor. En producción además hay que reiniciarlo si cae, sumar máquinas cuando sube el tráfico, controlar quién puede llamar, registrar lo que pasa y cambiar de versión sin cortar. Un servicio administrado se encarga de buena parte de eso, a cambio de un costo y de depender del proveedor.

### 2. La intuición

Es alquilar un local en un centro comercial en vez de construir el edificio: la seguridad y la electricidad ya están, pero pagás alquiler mientras el local esté abierto, **vengan o no clientes**.

![Del bucket al Model Registry y al Endpoint con dos versiones](img/vertex-flujo.svg)

### 3. Los cuatro pasos

1. **Guardar** los artefactos del modelo en Cloud Storage.
2. **Registrar** el modelo, indicando artefactos y contenedor que sabe servirlos.
3. **Crear** un endpoint.
4. **Desplegar** el modelo en el endpoint, eligiendo máquina y réplicas.

El registro no atiende pedidos ni reserva réplicas de predicción; el despliegue sí. Este código necesita un proyecto de GCP, credenciales y facturación: **no se ejecutó**. Revisá la documentación vigente, porque los nombres de productos, contenedores y máquinas cambian.

```text
from google.cloud import aiplatform

aiplatform.init(project=PROYECTO, location=REGION)
modelo = aiplatform.Model.upload(
    display_name="fashion",
    artifact_uri="gs://MI_BUCKET/fashion/1/",     # carpeta con el SavedModel
    serving_container_image_uri=IMAGEN_PREBUILT)  # elegila en la documentación

endpoint = aiplatform.Endpoint.create(display_name="fashion-ep")
modelo.deploy(endpoint=endpoint, machine_type="n1-standard-4",
              min_replica_count=1, max_replica_count=3, traffic_percentage=100)

resp = endpoint.predict(instances=X[:10].tolist())

endpoint.undeploy_all()                           # libera las réplicas
endpoint.delete()
```

La región tiene que ser coherente entre bucket, modelo y endpoint, y la forma de `instances` con la signature del modelo.

### 4. Réplicas y costo: la cuenta antes de desplegar

Dimensionar es aritmética. Supongamos (**cifras inventadas**) que una réplica atiende 20 pedidos por segundo, querés usarla como mucho al 60 % y cada réplica cuesta 0.20 unidades de dinero por hora. No son precios de Google: para esos, usá su calculadora.

```python
import numpy as np

trafico = np.array([2] * 8 + [15] * 4 + [45] * 4 + [15] * 4 + [2] * 4)   # pedidos/s por hora
capacidad = 20 * 0.6                                  # margen para picos

replicas = np.clip(np.ceil(trafico / capacidad), 1, 3).astype(int)
fijas = 3 * len(trafico)
print("réplica-hora con autoscaling:", replicas.sum(), "| fijas en 3:", fijas)
print("costo por día:", round(float(replicas.sum()) * 0.20, 2), "vs", round(fijas * 0.20, 2))
print("horas por encima del margen:", int(np.sum(trafico > capacidad * replicas)))
```

![Tráfico por hora y réplicas necesarias con un máximo de tres](img/replicas.svg)

Tres observaciones:

- El mínimo de 1 significa que **de madrugada seguís pagando**.
- En las horas pico se necesitarían `ceil(45 / 12) = 4` réplicas, pero el máximo es 3: no se supera la capacidad total (60 pedidos/s), pero se pierde el margen buscado.
- El autoscaling real reacciona con demora; esta cuenta supone un ajuste instantáneo.

### 5. Reparto de tráfico para probar una versión

Enviar un 20 % a la versión 2 limita el daño si algo falla. ¿Cuántos pedidos recibe de verdad? ¿Y alcanza para decidir?

```python
import numpy as np

rng = np.random.default_rng(0)
for n in (100, 10_000):
    va_a_v2 = rng.random(n) < 0.20
    print(n, "pedidos -> v2 recibe", va_a_v2.sum(), f"({va_a_v2.mean():.1%})")

errores_v1, errores_v2, n1, n2 = 80, 40, 8000, 2000     # conteos inventados
p1, p2 = errores_v1 / n1, errores_v2 / n2
se = np.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
print(f"tasa v1={p1:.1%} v2={p2:.1%} | diferencia={p2 - p1:.1%} ± {1.96 * se:.1%}")
```

El porcentaje configurado es una proporción esperada: con pocos pedidos varía. Antes de promover la versión 2, mirá si la diferencia supera la incertidumbre; en este ejemplo el intervalo no incluye el cero y v2 tiene **más** errores. Definí de antemano qué métrica y qué umbral provocan volver atrás.

Mandar una fracción chica a una versión nueva se conoce como *canary*. En un experimento A/B además suele querer que cada usuario vea siempre la misma versión, cosa que un reparto por pedido no garantiza.

### 6. Seguridad, limpieza y diagnóstico

- Usá una cuenta de servicio con los **permisos mínimos** para su tarea; un rol de administrador es cómodo para una prueba y excesivo para una aplicación.
- No subas claves al repositorio.
- Configurá una alerta de presupuesto antes del primer despliegue. Una alerta avisa; no detiene el gasto por sí sola.
- Al terminar, quitá el despliegue y verificá en la consola que no quede nada activo.

| Síntoma | Qué mirar |
|---|---|
| El despliegue falla | Logs del contenedor y estructura de los artefactos. |
| `PERMISSION_DENIED` | Qué identidad hace la llamada y qué roles tiene. |
| Error al predecir | Forma y nombres de `instances`. |
| Latencia que sube con la carga | Máximo de réplicas y métrica de autoscaling. |

### 7. Cuándo usarlo y qué sigue

Conviene con equipos chicos, necesidad de respuesta en tiempo real y datos que ya están en GCP. No conviene si las predicciones pueden calcularse de noche (mejor un trabajo por lotes), si el tráfico es esporádico y el costo fijo pesa, o si el modelo debe funcionar sin conexión. Para ese último caso sigue la **clase 169**, TF Lite en móviles y dispositivos embebidos.

### Practicá antes de los ejercicios

1. Con 30 pedidos/s y 12 de capacidad útil por réplica, ¿cuántas réplicas?
2. Registraste el modelo pero no lo desplegaste: ¿responde pedidos en el endpoint?
3. ¿Por qué `max_replica_count` también es una protección?
4. ¿Qué diferencia hay entre retirar el modelo desplegado y borrar el endpoint?

**Respuestas**

1. `ceil(30 / 12) = 3`.
2. No: falta desplegarlo en un endpoint.
3. Acota cuánto puede crecer el gasto ante un pico o un abuso.
4. Retirar libera las réplicas; borrar elimina además la dirección. Primero se retira y después se borra.

### Ideas para llevarte

- Registrar, crear el endpoint y desplegar son pasos distintos.
- Mientras haya réplicas desplegadas, hay costo.
- El reparto de tráfico limita el riesgo de una versión nueva.
- Calculá capacidad y presupuesto antes, y limpiá después.

## 📖 Definiciones y características

- **Model Registry**: catálogo de modelos versionados.
- **Endpoint**: URL HTTP para inference.
- **Traffic split**: routing parcial entre versiones (A/B).
- **Auto-scaling**: replicas automáticas según carga.
- **Prebuilt containers**: TF/PyTorch/sklearn containers oficiales.

## 📂 Dataset / recursos

- Modelo de clases previas exportado.
- GCP account con billing habilitado (free tier limitado).
- Librerías: `google-cloud-aiplatform`.

## 🧪 Ejercicios

1. **Setup**: `gcloud init`, `gcloud auth application-default login`. Crear bucket GCS.
2. **Upload model**: `gcloud ai models upload --display-name=fashion --container-image-uri=...`.
3. **Deploy endpoint**: con `n1-standard-4`. Min/max replicas 1-3.
4. **Predict request**: `from google.cloud import aiplatform; ep = aiplatform.Endpoint(...); ep.predict(...)`.
5. **A/B traffic**: deploy v2 con 20 % traffic, observar logs.

## 📝 Homework verificable

Deploy del modelo Fashion-MNIST a Vertex AI:

1. Subir a GCS.
2. Upload model en Vertex Model Registry.
3. Crear endpoint y deploy.
4. Hacer 10 predicciones desde notebook local.
5. (Opcional) cleanup para no gastar.

**Criterio de aceptación**: predicciones llegan correctamente; cost report < $1.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `PERMISSION_DENIED` al deploy | IAM mal configurado. **Fix**: rol `aiplatform.admin`. |
| Endpoint queda corriendo y factura $$$ | Olvidaste undeploy. **Fix**: `gcloud ai endpoints undeploy-model` o usar Cloud Function de cleanup. |
| Modelo no carga | Formato no soportado. **Fix**: SavedModel format o container custom. |
| Predicciones lentas (cold start) | Arranque de réplicas nuevas ante un pico (o desde 0, donde la modalidad lo permita). **Fix**: subir `min_replica_count`. |
| Output incomprensible | Signature mal definida. **Fix**: documentar inputs/outputs en `serving_default`. |

## ❓ Preguntas frecuentes

**❓ ¿Vertex AI o SageMaker?**

Depende del ecosistema. Si ya estás en AWS → SageMaker. En GCP → Vertex. Funcionalmente similares.

**❓ ¿Modal / Replicate cuándo?**

Para deployment rápido (serverless, pay-per-request) y para LLMs/diffusion específicamente. Modal es excelente DX, Replicate tiene modelos pre-built.

**❓ ¿Self-host con K8s en lugar de managed?**

Si tenés equipo de ops y volumen alto, sale más barato. Para empezar o equipos chicos, managed gana.

**❓ ¿Costos típicos?**

Dependen de región, máquina y horas desplegadas: calculalos con la calculadora de precios de Google Cloud antes de desplegar. Una réplica encendida 24/7 se cobra aunque no reciba pedidos.

**❓ ¿Inferencia batch para datasets grandes?**

Un batch prediction job (por ejemplo `Model.batch_predict` del SDK) — suele ser más barato que endpoint para volúmenes grandes sin necesidad real-time.

## 🔗 Referencias

- Géron, **cap. 19** — *Deploying a Model to Vertex AI*.
- [Vertex AI docs](https://cloud.google.com/vertex-ai/docs).
- [SageMaker docs](https://docs.aws.amazon.com/sagemaker/).
- [Modal](https://modal.com/), [Replicate](https://replicate.com/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-168-despliegue-en-vertex-ai-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-168-despliegue-en-vertex-ai-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 169 — TF Lite (mobile/embedded)](../169-tf-lite-mobile-embedded/README.md)
