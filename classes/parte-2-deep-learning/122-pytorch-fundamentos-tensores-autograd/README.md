# Clase 122 — PyTorch fundamentos: tensores, autograd, nn.Module

> Parte: **2 — Deep Learning** · Fuente: [PyTorch tutorials](https://pytorch.org/tutorials/) + Howard & Gugger, *Deep Learning for Coders with fastai & PyTorch*. ⏱️ Duración estimada: **90 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Aprender **PyTorch** —el framework dominante en research y en LLMs/multimodal 2026—. Cubrir: **tensores** (similar a NumPy, en GPU), **autograd** (`requires_grad`, `.backward()`), **`nn.Module`** (forma de definir modelos), `Dataset/DataLoader` para data pipelines. Equivalencias 1:1 con Keras/TF de las clases anteriores.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Crear tensores: `torch.tensor`, `torch.zeros`, `torch.randn`, `device='cuda'`.
- Aplicar autograd: `x.requires_grad_(True); y = f(x); y.backward(); x.grad`.
- Definir un MLP custom: `class Net(nn.Module): def __init__(self): ...; def forward(self, x): ...`.
- Escribir el loop manual: `optimizer.zero_grad(); loss.backward(); optimizer.step()`.
- Usar `Dataset` y `DataLoader` para pipelines de datos.

## 🗺️ Temas

- Tensors vs ndarray, `.to(device)`.
- Computation graph dinámico (vs estático TF1) — define-by-run.
- `requires_grad` y autograd.
- `nn.Module`, `nn.Linear`, `nn.Sequential`, `nn.functional`.
- Loss funcs: `nn.CrossEntropyLoss`, `nn.MSELoss`.
- Optim: `torch.optim.Adam(model.parameters(), lr=...)`.
- `Dataset` + `DataLoader(num_workers, pin_memory)`.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Tensor | Arreglo de números con forma y tipo, que puede vivir en CPU o GPU. |
| Grafo de cómputo | Registro de qué operaciones produjeron cada valor. |
| Autograd | El sistema que recorre ese grafo al revés para obtener gradientes. |
| Hoja | Tensor creado por vos (no resultado de una operación), como un peso. |
| `nn.Module` | Clase que agrupa capas y parámetros. |
| `DataLoader` | Objeto que entrega los datos en lotes. |

**Recorrido de la lección:** el problema → el grafo a mano → un autograd en miniatura → módulos y parámetros → datos en lotes → diagnóstico.

### 1. El problema que resuelve

Una red tiene miles o millones de parámetros y para cada uno necesitás la derivada de la pérdida. Escribir esas fórmulas a mano es inviable, y cambian cada vez que tocás la arquitectura. Autograd las obtiene solo: anota cada operación mientras se ejecuta y luego aplica la regla de la cadena hacia atrás.

**Analogía:** es un recibo detallado. Mientras comprás, se anota cada ítem; al final podés ver cuánto aportó cada uno al total.

### 2. El mecanismo con números

Sea `x = 2`, `w = 3`, `b = 1` y el objetivo `y = 10`.

1. `z = w·x + b = 7`.
2. `L = (z − y)² = 9`.

Ahora hacia atrás:

3. `dL/dz = 2·(z − y) = −6`.
4. `dz/dw = x = 2`, entonces `dL/dw = −6·2 = −12`.
5. `dz/db = 1`, entonces `dL/db = −6`.

![Grafo de cómputo con valores hacia adelante y gradientes hacia atrás](img/grafo-autograd.svg)

Cada nodo solo necesita saber su derivada local y el gradiente que le llega desde la salida.

### 3. Un autograd en miniatura

No es PyTorch, pero reproduce la idea en pocas líneas.

```python
class Valor:
    def __init__(self, dato, padres=()):
        self.dato, self.grad, self.padres = float(dato), 0.0, padres

    def __add__(self, o):
        return Valor(self.dato + o.dato, ((self, 1.0), (o, 1.0)))

    def __sub__(self, o):
        return Valor(self.dato - o.dato, ((self, 1.0), (o, -1.0)))

    def __mul__(self, o):                      # derivada local: el otro factor
        return Valor(self.dato * o.dato, ((self, o.dato), (o, self.dato)))

    def backward(self):
        orden, vistos = [], set()
        def visitar(v):                        # primero los padres
            if id(v) not in vistos:
                vistos.add(id(v))
                for p, _ in v.padres:
                    visitar(p)
                orden.append(v)
        visitar(self)
        self.grad = 1.0
        for v in reversed(orden):              # de la salida hacia las hojas
            for p, local in v.padres:
                p.grad += v.grad * local       # se SUMA: puede haber varios caminos

x, w, b, y = Valor(2), Valor(3), Valor(1), Valor(10)
e = w * x + b - y
L = e * e
L.backward()
print(L.dato, w.grad, b.grad)
L2 = (w * x + b - y) * (w * x + b - y)         # otro forward, mismas hojas
L2.backward()
print(w.grad, b.grad)                          # se sumó sobre lo anterior
```

La primera línea da `9.0 -12.0 -6.0`. La segunda, `-24.0 -12.0`: las hojas conservan lo anterior. Por eso existe `zero_grad()`. PyTorch, además, libera el grafo tras recorrerlo salvo que pidas conservarlo.

El mismo ejemplo con PyTorch (esquema, no se ejecuta aquí):

```text
w = torch.tensor(3.0, requires_grad=True)
b = torch.tensor(1.0, requires_grad=True)
L = (w * 2.0 + b - 10.0) ** 2
L.backward()
w.grad, b.grad
```

### 4. Módulos, parámetros y formas

Un `nn.Module` declara las capas en `__init__` y las usa en `forward`. Al asignar una capa o un `nn.Parameter` como atributo queda registrado, y por eso `model.parameters()` lo encuentra. Si guardás capas en una lista común de Python, no se registran: usá `nn.ModuleList`.

```text
class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.oculta1 = nn.Linear(784, 300)
        self.oculta2 = nn.Linear(300, 100)
        self.salida = nn.Linear(100, 10)

    def forward(self, x):
        x = torch.relu(self.oculta1(x))
        x = torch.relu(self.oculta2(x))
        return self.salida(x)             # logits
```

Contar parámetros a mano ayuda a detectar errores:

```python
formas = [(784, 300), (300, 100), (100, 10)]
por_capa = [ent * sal + sal for ent, sal in formas]   # pesos + sesgos
print(por_capa, sum(por_capa))
```

Salen `235500`, `30100` y `1010`: en total **266610**.

`nn.CrossEntropyLoss` espera **logits** (sin softmax) y, en su uso habitual, etiquetas enteras. Agregar un softmax en el `forward` lo aplica dos veces y perjudica el aprendizaje.

### 5. Datos en lotes

Un `Dataset` responde cuántos ejemplos hay y cuál es el número `i`. El `DataLoader` elige índices y los agrupa.

```python
import numpy as np

indices = np.random.default_rng(0).permutation(10)
lotes = [indices[i:i + 4] for i in range(0, len(indices), 4)]
print([len(lote) for lote in lotes])     # [4, 4, 2]
```

![Diez ejemplos mezclados y repartidos en lotes de cuatro](img/lotes.svg)

`shuffle=True` va en entrenamiento. `num_workers` agrega procesos de carga: más no siempre es mejor, así que medí. En un script de Windows, el código que usa workers debe ir bajo `if __name__ == "__main__":`.

### 6. Diagnóstico y cuándo usarlo

- **Error de dispositivos distintos:** modelo y datos tienen que estar en el mismo (`.to(device)`).
- **`x.grad` es `None`:** todavía no hubo `backward`, el tensor no es hoja, no pide gradiente o quedó desconectado de la pérdida.
- **La memoria crece en cada paso:** quizá estás guardando la pérdida con su grafo; acumulá `loss.item()`.
- **Predicciones que cambian entre llamadas:** falta `model.eval()`. `torch.no_grad()` no cambia el modo de las capas: son dos cosas independientes.

PyTorch puro conviene cuando querés ver y controlar cada paso. Para no repetir el mismo bucle en cada proyecto, la **clase 123** presenta Lightning.

### Practicá antes de los ejercicios

1. Con `y = x³` y `x = 2`, ¿cuánto vale el gradiente?
2. En el grafo del ejemplo, ¿qué pasa con `dL/dw` si `x = 0`?
3. ¿Cuántos parámetros tiene `nn.Linear(100, 10)`?
4. Con 103 ejemplos y `batch_size = 25`, ¿cuántos lotes hay con y sin `drop_last`?

**Respuestas**

1. `3·x² = 12`.
2. Vale 0: ese peso no influye en la salida para ese dato.
3. `100·10 + 10 = 1010`.
4. Cinco lotes (el último de 3) sin `drop_last`; cuatro con él.

### Ideas para llevarte

- Autograd es la regla de la cadena sobre un registro de operaciones.
- Los gradientes se acumulan hasta que los borrás.
- Lo que asignás como atributo del módulo queda registrado.
- `eval()` y `no_grad()` resuelven problemas distintos.
- Revisar formas y contar parámetros ahorra errores.

## 📖 Definiciones y características

- **`torch.tensor`**: similar a `np.ndarray` pero con GPU + autograd.
- **`nn.Module`**: clase base de todos los modelos. `__init__` declara capas, `forward` define forward.
- **`nn.Parameter`**: tensor con `requires_grad=True` registrado automáticamente.
- **`optimizer.zero_grad()`**: **OBLIGATORIO** al inicio de cada batch (sino se acumulan).
- **`model.train()` / `model.eval()`**: cambia comportamiento de BatchNorm y Dropout.
- **`with torch.no_grad():`**: contexto para inference, no construye grafo.

## 📂 Dataset / recursos

- Fashion-MNIST vía `torchvision.datasets`.
- Librerías: `torch`, `torchvision`.

## 🧪 Ejercicios

1. **Tensores**: crear, mover a GPU, operaciones básicas. Comparar con NumPy.
2. **Autograd**: `x = torch.tensor([2.0], requires_grad=True); y = x**3; y.backward(); print(x.grad)` → debe ser 12.
3. **MLP custom**: definir clase con 2 `nn.Linear` + ReLU. Verificar `model.parameters()`.
4. **Training loop manual**: Fashion-MNIST, 1 época, reportar loss.
5. **DataLoader**: `DataLoader(dataset, batch_size=32, shuffle=True, num_workers=2)`. Iterar.

## 📝 Homework verificable

Reproducir el modelo de Fashion-MNIST de Clase 102 en PyTorch:

1. MLP `[300, 100, 10]`.
2. CrossEntropy loss, Adam(1e-3).
3. EarlyStopping manual (cuando val_loss no baja por 5 épocas).
4. Reportar test accuracy.

**Criterio de aceptación**: accuracy ≥ 0.87 (igual que la versión Keras); código compacto y legible.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Olvido `optimizer.zero_grad()` | Gradientes acumulados. **Fix**: agregar al inicio de cada batch. |
| `RuntimeError` por tensores en dispositivos distintos | Olvidaste `.to(device)` en model o data. **Fix**: ambos en mismo device. |
| `RuntimeError: Trying to backward through the graph a second time` | Reusar el grafo. **Fix**: `loss.backward(retain_graph=True)` o re-compute. |
| Eval con `model.train()` (BN/Dropout activos) | Métricas distorsionadas. **Fix**: `model.eval()` + `with torch.no_grad():`. |
| DataLoader lento | `num_workers=0`. **Fix**: `num_workers=4, pin_memory=True`. |

## ❓ Preguntas frecuentes

**❓ ¿PyTorch o TF/Keras?**

PyTorch para research, LLMs, multimodal, HuggingFace ecosystem. Keras para tabular/imagen estándar. Saber ambos.

**❓ ¿`torch.compile` mejora velocidad?**

Sí — `model = torch.compile(model)` en PyTorch 2.0+: puede acelerar con una línea; la ganancia depende del modelo y del hardware, así que medila.

**❓ ¿Equivalente de Keras `fit`?**

PyTorch puro no lo tiene. Lo provee **Lightning** (clase 123) y **HuggingFace Trainer**.

**❓ ¿`nn.Sequential` o `nn.Module` custom?**

Sequential para pilas lineales. Custom Module para cualquier topología no trivial.

**❓ ¿GPU mac (Apple Silicon)?**

`device='mps'` desde PyTorch 1.12. Funcional; el rendimiento relativo depende del chip y del modelo.

## 🔗 Referencias

- [PyTorch tutorials](https://pytorch.org/tutorials/).
- Howard & Gugger, *Deep Learning for Coders with fastai & PyTorch*.
- Paszke et al. (2019), *PyTorch: An Imperative Style, High-Performance Deep Learning Library*, NeurIPS.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-122-pytorch-fundamentos-tensores-autograd-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-122-pytorch-fundamentos-tensores-autograd-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 123 — PyTorch Lightning: Trainer, callbacks, distributed](../123-pytorch-lightning-trainer-distribuido/README.md)
