# Clase 200 — Kubernetes para servir modelos a escala

> Parte: **4 — MLOps** · Fuente: Huyen **cap. 11** + Burns et al., *Kubernetes: Up and Running* (3ª ed.) + [docs k8s](https://kubernetes.io/docs/). ⏱️ Duración estimada: **90 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Desplegar el contenedor de Clase 198–199 en Kubernetes con `Deployment` + `Service` + `Ingress`, autoescalar con HPA (CPU + custom metrics), hacer rolling updates seguros, y configurar `livenessProbe`/`readinessProbe`/`resources` correctamente. Aprender los **5 manifests mínimos** que necesita cualquier servicio de inferencia.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Escribir manifests YAML para `Deployment`, `Service`, `ConfigMap`, `Secret`, `HPA`, `Ingress`.
- Diferenciar `livenessProbe` (reinicia pod) de `readinessProbe` (saca del LB) de `startupProbe` (gracia inicial para modelos lentos).
- Configurar `resources.requests`/`limits` y entender por qué un pod sin requests ni limits es de los primeros en ser desalojado y sin limits puede ser noisy-neighbor.
- Hacer `kubectl rollout`/`rollback` y entender los `maxSurge`/`maxUnavailable` del rolling update.
- Diagnosticar `CrashLoopBackOff`, `ImagePullBackOff`, `Pending`, `Evicted` con `kubectl describe` y `kubectl logs`.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Pod, Deployment, ReplicaSet, Service | Las abstracciones core. |
| 2 | Probes (liveness, readiness, startup) | Diferencia entre "el pod murió" y "el pod aún no está listo". |
| 3 | Resources: requests vs limits | Scheduling + OOMkill control. |
| 4 | HPA: CPU + custom metrics (latency, queue depth) | Autoescalado más allá de "CPU alta". |
| 5 | Rolling update + rollback | Deploy sin downtime y vuelta atrás. |
| 6 | Ingress + service mesh (mention) | Cómo expone tráfico externo. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Pod | Uno o más contenedores que se programan juntos. |
| Deployment | "Quiero N copias de este pod"; las repone y las actualiza. |
| Service | Dirección estable que reparte pedidos entre pods listos. |
| Probe | Pregunta periódica sobre la salud de un contenedor. |
| `requests` / `limits` | Lo que se reserva y el máximo permitido. |
| HPA | Ajusta la cantidad de pods según una métrica. |

**Recorrido de la lección:** el problema → la intuición → reconciliar → probes → autoescalado → actualización sin cortes → manifiestos → práctica.

### 1. El problema

Tu contenedor atiende bien con poco tráfico. A mediodía llegan muchos más pedidos; de noche el proceso se cae y nadie lo repone; y publicar una versión nueva corta el servicio.

### 2. La intuición

Un termostato. No le decís "encendé la estufa": le decís "quiero 21 grados" y él compara y corrige sin parar. En Kubernetes declarás el **estado deseado** y unos controladores acercan el estado real a él.

![Ciclo de reconciliación: estado deseado, observación y corrección](img/reconciliacion.svg)

### 3. Reconciliar y repartir

```python
def reconciliar(deseados, pods):
    vivos = [p for p in pods if p["vivo"]]
    while len(vivos) < deseados:
        vivos.append({"vivo": True, "listo": False})   # nace sin estar listo
    return vivos[:deseados]

pods = [{"vivo": True, "listo": True} for _ in range(3)]
pods[1]["vivo"] = False                                # se cae uno
pods = reconciliar(3, pods)
destinos = [i for i, p in enumerate(pods) if p["listo"]]
print("pods:", len(pods), "| reciben tráfico:", destinos)
```

Hay tres pods otra vez, pero solo dos reciben tráfico: el nuevo todavía no está listo. Para decidirlo existen las probes:

| Probe | Pregunta | Si falla |
|---|---|---|
| `startupProbe` | ¿Terminó de arrancar? | Reinicia al agotar los intentos; hasta que pase, las otras no corren. |
| `readinessProbe` | ¿Puede atender ahora? | Sale del Service, sin reiniciar. |
| `livenessProbe` | ¿Sigue funcionando? | Reinicia el contenedor. |

No hagas que `liveness` dependa de una base externa: si la base cae, se reinician todos los pods sin arreglar nada.

### 4. El autoescalado, a mano

El HPA calcula `deseadas = ceil(actuales × métrica / objetivo)`. Si la razón difiere de 1 en 10% o menos (tolerancia por defecto), no hace nada. Después aplica el mínimo y el máximo.

Con 3 pods, 90% de CPU y objetivo 50%: `3 × 90 / 50 = 5.4`, que se redondea hacia arriba a **6**. El porcentaje de CPU se mide sobre el `requests`, no sobre el límite.

```python
import math

def hpa(actuales, metrica, objetivo=50, minimo=3, maximo=10, tolerancia=0.1):
    razon = metrica / objetivo
    if abs(razon - 1) <= tolerancia:
        return actuales
    return max(minimo, min(maximo, math.ceil(actuales * razon)))

pods_hpa = 3
for demanda in [40, 90, 180, 300, 300, 120, 40]:    # uso que habría con 3 pods
    uso = demanda * 3 / pods_hpa                    # uso medio por pod
    nuevo = hpa(pods_hpa, uso)
    print(f"uso={uso:6.1f}%  pods {pods_hpa} -> {nuevo}")
    pods_hpa = nuevo
```

El número de pods sube 3 → 6 → 10 y queda en el máximo aunque con el pico el uso siga en 90%. Al bajar la carga vuelve a reducirse hasta 3. La simulación es simplificada: el HPA real aplica por defecto una ventana de estabilización de 5 minutos antes de achicar, y los pods nuevos tardan en estar listos.

![Uso por pod y cantidad de pods durante un pico de carga](img/hpa.svg)

### 5. Actualizar sin cortar

Con `replicas = 4`, `maxSurge = 25%` y `maxUnavailable = 25%`: el primero redondea hacia arriba (1) y el segundo hacia abajo (1). Durante la actualización puede haber **hasta 5** pods y **al menos 3** disponibles.

```python
for replicas in (3, 4, 10):
    surge = math.ceil(replicas * 0.25)
    no_disp = math.floor(replicas * 0.25)
    print(replicas, "máximo:", replicas + surge, "mínimo disponible:", replicas - no_disp)
```

Con 3 réplicas el mínimo disponible es 3, porque `floor(0.75)` es 0. Si la versión nueva nunca pasa `readiness`, el despliegue se estanca y los pods viejos siguen atendiendo. Sin esa probe, un pod que arranca pero no sabe predecir cuenta como listo.

### 6. Los manifiestos

No se aplican acá porque requieren un clúster.

```text
apiVersion: apps/v1
kind: Deployment
metadata: {name: iris-api}
spec:
  replicas: 3
  selector: {matchLabels: {app: iris-api}}
  template:
    metadata: {labels: {app: iris-api}}
    spec:
      containers:
        - name: api
          image: iris-api:v1
          ports: [{containerPort: 8000}]
          resources:
            requests: {cpu: 250m, memory: 256Mi}
            limits: {cpu: "1", memory: 512Mi}
          startupProbe:
            httpGet: {path: /health, port: 8000}
            periodSeconds: 5
            failureThreshold: 30
          readinessProbe:
            httpGet: {path: /health, port: 8000}
          livenessProbe:
            httpGet: {path: /health, port: 8000}
---
apiVersion: v1
kind: Service
metadata: {name: iris-api}
spec:
  selector: {app: iris-api}
  ports: [{port: 80, targetPort: 8000}]
```

```text
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata: {name: iris-api}
spec:
  scaleTargetRef: {apiVersion: apps/v1, kind: Deployment, name: iris-api}
  minReplicas: 3
  maxReplicas: 10
  metrics:
    - type: Resource
      resource: {name: cpu, target: {type: Utilization, averageUtilization: 50}}
```

```text
kubectl apply -f k8s/
kubectl rollout status deployment/iris-api
kubectl rollout undo deployment/iris-api
```

La `startupProbe` de ejemplo concede hasta 30 × 5 = 150 segundos para arrancar.

### 7. Diagnóstico y cuándo usarlo

1. **`Pending`:** ningún nodo puede alojar el pod; mirá `kubectl describe pod`.
2. **Reinicios repetidos:** `kubectl logs --previous` muestra el intento anterior.
3. **Corre pero no recibe tráfico:** falla `readiness` o el selector no coincide.
4. **El HPA muestra `unknown`:** faltan métricas o `requests.cpu`.

Si tenés un solo servicio con poco tráfico, una plataforma gestionada de contenedores da mucho menos trabajo. En la **clase 201** vas a ver la alternativa serverless.

> **Comprobá que entendiste:** ¿qué probe protege a los usuarios de una versión que arranca pero no puede predecir?

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con 4 pods, 80% de uso y objetivo 50%, ¿cuántos pide el HPA?
2. ¿Y con 53% de uso?
3. ¿Qué probe reinicia y cuál solo saca del tráfico?
4. Con 10 réplicas y `maxSurge` 25%, ¿cuántos pods puede haber como máximo?

**Respuestas**

1. `ceil(6.4) = 7`.
2. Los mismos 4: está dentro de la tolerancia.
3. `liveness` reinicia; `readiness` saca del Service.
4. 13.

### Ideas para llevarte

- Declarás el estado deseado y el clúster lo sostiene.
- Vivo y listo son cosas distintas.
- El HPA es una proporción con tolerancia y topes.
- `requests` condiciona dónde entra el pod y cómo escala.
- Sin una `readiness` honesta no hay actualización segura.

## 📖 Definiciones y características

- **Pod**: unidad de scheduling. 1+ containers que comparten network + storage. Para ML: típicamente 1 container por pod.
- **Deployment**: declara "quiero N réplicas de este pod con esta imagen". Gestiona un `ReplicaSet` que gestiona los pods. Rolling updates son responsabilidad del Deployment.
- **Service**: load balancer estable interno. Tipo `ClusterIP` (default, interno), `NodePort` (expone puerto en cada node), `LoadBalancer` (cloud LB).
- **livenessProbe**: si falla, K8s **reinicia** el container. Apuntar a `/health` con timeouts generosos.
- **readinessProbe**: si falla, K8s **saca el pod del Service** (no recibe tráfico) pero NO lo reinicia. Apuntar a `/ready` que chequee modelo cargado + deps disponibles.
- **startupProbe**: ventana de gracia para containers lentos en arrancar (modelos grandes). Mientras corre, liveness/readiness no se ejecutan. Una vez OK, pasan a evaluarse normalmente.
- **resources.requests**: lo que el scheduler **reserva** para el pod. Sin requests ni limits, el pod queda en "BestEffort" → de los primeros en ser desalojados con presión de memoria.
- **resources.limits**: tope duro. Si memoria > limit: OOMKill. Si CPU > limit: throttling (no kill).
- **HPA** (Horizontal Pod Autoscaler): escala réplicas entre `minReplicas` y `maxReplicas` según métrica (default: CPU%). CPU y memoria usan `metrics-server`; las custom metrics (latency p99, queue depth) requieren un adapter (por ejemplo, Prometheus Adapter).
- **Rolling update**: estrategia default. Crea pods nuevos (`maxSurge`), espera readiness, mata viejos (`maxUnavailable`). Garantiza disponibilidad continua.
- **Rollback**: `kubectl rollout undo deployment/<name>`. Vuelve a la revisión anterior del Deployment. Casi instantáneo si los pods viejos siguen referenciados.

## 📂 Dataset / recursos

- **Cluster**: `minikube`, `kind`, o `k3d` para local. Equivalente en cloud: GKE/EKS/AKS.
- **Imagen**: la de Clase 198 (`iris-api:v1`).
- Herramientas: `kubectl`, `kustomize` (built-in) o `helm`.

## 🧪 Ejercicios

1. **Cluster local**: `kind create cluster --name ml`. Pusheá la imagen local con `kind load docker-image iris-api:v1 --name ml`. Verificá con `kubectl get nodes`.
2. **Deployment + Service**: aplicá los YAML del notebook. `kubectl get pods -w` mientras los 3 pods arrancan. `kubectl port-forward svc/iris-api 8000:80` y pegale con `curl -X POST localhost:8000/predict -H 'content-type: application/json' -d '{"features":[5.1,3.5,1.4,0.2]}'`.
3. **Probes**: cambiá `livenessProbe` a apuntar a `/wrong-endpoint`. Observá con `kubectl get pods -w` cómo entra en `CrashLoopBackOff`. Revertí.
4. **HPA**: `kubectl apply -f hpa.yaml` con `targetCPUUtilizationPercentage: 50`. Generá carga con `kubectl run loadtester --image=busybox -it --rm -- /bin/sh -c "while true; do wget -q -O- --header='content-type: application/json' --post-data='{\"features\":[5.1,3.5,1.4,0.2]}' http://iris-api/predict; done"`. Observá `kubectl get hpa -w` escalar de 3 → 10.
5. **Rolling update + rollback**: cambiá la imagen a `iris-api:v2` (versión rota a propósito). `kubectl rollout status deployment/iris-api` debería timeoutear. `kubectl rollout undo deployment/iris-api` y verificá recuperación.

## 📝 Homework verificable

Cluster (local o cloud) con:

1. Manifests YAML para `Deployment` (3 réplicas, probes, resources), `Service` (ClusterIP), `HPA` (CPU 50%, min 3 max 10), `Ingress`.
2. Imagen pusheada a un registry (Docker Hub o ECR).
3. Loadtest que dispara HPA y demostrar escalado en logs/screenshots.
4. Rolling update a una versión `v2` exitosa, después rollback con `kubectl rollout undo`.
5. README con comandos `kubectl apply`, `port-forward`, troubleshooting con `describe`.

**Criterio de aceptación**: `kubectl get pods -l app=iris-api` muestra 3-10 pods escalando con la carga, `kubectl get hpa` reporta target CPU, y `curl <ingress-host>/predict` funciona desde fuera del cluster.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Pods en `Pending` infinito | Cluster sin recursos para `requests`. **Fix**: `kubectl describe pod` → busca "Insufficient cpu/memory". Bajar `requests` o agregar nodos. |
| `CrashLoopBackOff` | Container falla al iniciar y K8s reintenta con backoff exponencial. **Fix**: `kubectl logs <pod>` (último intento), `kubectl logs <pod> --previous` (intento anterior). Causa típica: probe fallando, comando inválido, modelo no encontrado. |
| `ImagePullBackOff` | No puede bajar la imagen. **Fix**: chequear nombre/tag, credenciales del registry (`imagePullSecrets`), o que con `kind` hayas hecho `kind load docker-image`. |
| Liveness mata el pod durante startup del modelo | `livenessProbe` arranca antes que el modelo cargue. **Fix**: usar `startupProbe` con `failureThreshold` alto, y `livenessProbe` con `initialDelaySeconds` ≥ tiempo de carga. |
| OOMKilled silencioso | `kubectl describe pod` muestra "OOMKilled" en el último container. **Fix**: subir `resources.limits.memory`, o investigar memory leak con `kubectl top pod`. |
| HPA no escala aunque CPU está alta | `metrics-server` no está instalado o el pod no tiene `resources.requests.cpu`. **Fix**: `kubectl get apiservice v1beta1.metrics.k8s.io` y `kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/...`. |

## ❓ Preguntas frecuentes

**❓ ¿K8s vs Cloud Run vs ECS Fargate vs Lambda?**

K8s es el más flexible y portable; el más pesado en mantenimiento. Cloud Run / Fargate: contenedor managed, escalan a 0, sin K8s machinery — buen punto intermedio. Lambda (Clase 201): serverless puro, frío, máx 15 min, ideal para batch chico. Para ML serving 24/7: K8s o Cloud Run.

**❓ ¿1 worker por pod o N workers por pod?**

Recomendación K8s: **1 worker por pod**. K8s se encarga del fleet (HPA, rolling update, restart). Múltiples workers complican observabilidad por pod, hacen restart costoso, y suelen reproducir lo que ya hace K8s.

**❓ ¿GPU pods?**

Necesitás un node pool con GPUs y el [NVIDIA device plugin](https://github.com/NVIDIA/k8s-device-plugin) instalado. En el pod: `resources.limits["nvidia.com/gpu"]: 1`. La imagen base debe ser CUDA-compatible (`nvidia/cuda:...` o `pytorch/pytorch:cuda`).

**❓ ¿Helm o Kustomize?**

**Kustomize** (built-in en `kubectl`): overlays por entorno (dev/staging/prod) sin templating string-based. **Helm**: package manager con templates Go, más expresivo pero también más complejo. Para empezar: Kustomize. Para distribuir charts (ej. instalar Prometheus): Helm.

**❓ ¿Cómo manejo secrets?**

`Secret` resource (base64, NO encripta por default). Para producción: enable encryption-at-rest en etcd, o mejor: **External Secrets Operator** que sincroniza de AWS Secrets Manager / Vault → K8s Secrets. Nunca commitear secrets a git, ni siquiera "fake" — usá `kubectl create secret` o secrets externos.

**❓ ¿Service mesh (Istio/Linkerd) es necesario?**

No para empezar. Resuelve: mTLS automático entre pods, retries/timeouts/circuit breaking, canary releases (Clase 204) sin tocar código, observabilidad fina. Agrega complejidad (sidecar por pod, control plane). Vale la pena cuando: ≥10 microservicios, requerimiento mTLS interno, o canary serio.

## 🔗 Referencias

- Burns et al. *Kubernetes: Up and Running* (3ª ed., O'Reilly, 2022).
- [Kubernetes docs](https://kubernetes.io/docs/concepts/) — *Workloads*, *Services*, *Scheduling, Preemption and Eviction*.
- [Probes guide](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/) — patrones correctos.
- [Horizontal Pod Autoscaler walkthrough](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/).
- [Kind quickstart](https://kind.sigs.k8s.io/docs/user/quick-start/) — cluster local en segundos.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-200-kubernetes-para-servir-modelos-a-escala-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-200-kubernetes-para-servir-modelos-a-escala-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 201 — Serverless ML: AWS Lambda, GCP Cloud Functions](../201-serverless-ml-aws-lambda-gcp-cloud-functions/README.md)
