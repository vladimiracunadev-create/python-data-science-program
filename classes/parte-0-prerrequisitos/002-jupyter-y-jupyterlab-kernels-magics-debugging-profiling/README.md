# Clase 002 — Jupyter y JupyterLab — kernels, magics, debugging, profiling

> Parte: **0 — Prerrequisitos** · Fuente: VanderPlas, *Python Data Science Handbook*, **cap. 1** — IPython: Beyond Normal Python.
> ⏱️ Duración estimada: **90 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno deje de usar Jupyter como un editor de texto con botón "play" y empiece a usarlo como un entorno exploratorio profesional: con magics que ahorran horas, debugger interactivo (`%debug`), y profiling real (`%timeit`, `%prun`). Al final debe poder diagnosticar por qué un notebook es lento sin adivinar.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Diferenciar** kernel, frontend (Notebook vs JupyterLab vs VS Code) y servidor — y saber qué pasa cuando uno se cuelga.
2. **Usar magics esenciales:** `%timeit`, `%%time`, `%run`, `%load`, `%matplotlib inline`, `%debug`, `%who`, `%xmode`.
3. **Conectar un kernel específico** a un notebook (`ipykernel install --user --name <env>`) sin pelearse con el venv equivocado.
4. **Debuggear** una excepción con `%debug` y `pdb` (n, s, c, q, p, l).
5. **Profilar** código lento con `%timeit` (microbenchmark) y `%prun` (perfil por función; para líneas, `%lprun`) para decidir dónde optimizar.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Kernel ↔ frontend ↔ servidor | Saber cuál murió cuando el notebook se cuelga. |
| 2 | Modo comando vs modo edición + atajos | Velocidad real: A/B/X/M/Y/Esc/Enter. |
| 3 | Magics line (`%`) vs cell (`%%`) | El 80% del valor de Jupyter está en las magics. |
| 4 | `%timeit` y `%%time` | Microbenchmark con varias corridas; reporta media y desviación. |
| 5 | `%debug` + pdb | Inspección post-mortem sin re-correr todo el notebook. |
| 6 | `%prun` y `%lprun` | Saber qué función pesa antes de optimizar. |
| 7 | Registro de kernels por venv | Cada proyecto, su propio kernel — evita el bug `import` falla. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Notebook | Documento `.ipynb` con celdas de código, texto y resultados. |
| Celda | Un bloque que se ejecuta de una vez. |
| Kernel | El proceso que ejecuta el código y recuerda las variables. |
| Magic | Orden especial de IPython que empieza con `%` o `%%`. |
| Profiling | Medir en qué se va el tiempo de un programa. |

**Recorrido de la lección:** el problema → quién hace qué → el estado oculto → medir → depurar → perfilar → diagnóstico → práctica.

### 1. El problema

Al explorar datos no querés volver a cargar todo cada vez que cambiás una línea. El notebook resuelve eso: las variables quedan en memoria entre celdas. Esa misma ventaja trae una trampa muy común: lo que ves en pantalla puede no coincidir con lo que hay en memoria.

### 2. La intuición

Es como una conversación por mensajes con alguien que anota todo en una pizarra. Vos, desde el **frontend**, enviás pedidos; la otra persona, el **kernel**, los resuelve y va escribiendo en la pizarra (las variables). Si borrás un mensaje del chat, la pizarra no cambia.

![El frontend envía código al kernel, que guarda las variables y devuelve resultados](img/kernel.svg)

- El **frontend** muestra y edita: JupyterLab, Notebook o VS Code.
- El **servidor** de Jupyter conecta el navegador con los kernels y guarda los archivos.
- El **kernel** ejecuta. Reiniciarlo borra la pizarra, no el archivo.

### 3. El estado oculto, paso a paso

Tres celdas:

| Celda | Código |
|---|---|
| A | `total = 100` |
| B | `total = total + 10` |
| C | `print(total)` |

Si ejecutás A, B, C, ves `110`. Si ejecutás B **otra vez** y después C, ves `120`. El texto de las celdas no cambió; cambió el **orden y la cantidad** de ejecuciones. El número entre corchetes a la izquierda (`[1]`, `[2]`...) registra ese orden.

![El valor de total depende de cuántas veces se ejecutó la celda B](img/orden.svg)

Podemos imitarlo en Python puro: un diccionario hace de memoria del kernel y cada celda es un texto.

```python
celdas = {"A": "total = 100", "B": "total = total + 10"}

def ejecutar(orden):
    memoria = {}                      # un kernel recién iniciado
    for nombre in orden:
        exec(celdas[nombre], memoria)
    return memoria["total"]

print(ejecutar("AB"))                 # 110
print(ejecutar("ABB"))                # 120

try:
    ejecutar("BA")                    # B antes de que exista total
except NameError as error:
    print("NameError:", error)
```

Una buena prueba de que un notebook está sano es **Restart Kernel and Run All**: memoria vacía y celdas de arriba hacia abajo.

### 4. Medir tiempos sin engañarse

Una sola medición varía según lo que esté haciendo la computadora. `%timeit` repite muchas veces y muestra la **media y la desviación estándar** de varias corridas. `%%time` mide una sola ejecución de la celda.

```text
%timeit sum(range(10_000))

%%time
resultado = sum(range(10_000_000))
```

Las variables asignadas dentro de `%timeit` o `%%timeit` no quedan en el notebook; las de `%%time` sí.

Fuera de Jupyter existe el módulo `timeit`, la herramienta en la que se apoya la magic:

```python
import timeit

def con_bucle(n):
    total = 0
    for i in range(n):
        total += i
    return total

print(con_bucle(10_000) == sum(range(10_000)))   # primero: que den lo mismo

for nombre, funcion in [("bucle", lambda: con_bucle(10_000)),
                        ("sum", lambda: sum(range(10_000)))]:
    tiempos = timeit.repeat(funcion, number=200, repeat=5)
    print(nombre, f"{min(tiempos) / 200 * 1e6:.0f} microsegundos")
```

Los microsegundos cambian de una máquina a otra; lo que importa es comparar las dos alternativas **en la misma**. Y comparar rapidez solo tiene sentido si ambas devuelven lo mismo.

### 5. Depurar después del error

Cuando una celda falla, IPython conserva la cadena de llamadas de ese error. `%debug`, ejecutado justo después, te deja entrar ahí:

| Orden | Qué hace |
|---|---|
| `p nombre` | Muestra una variable. |
| `u` / `d` | Sube o baja en la cadena de llamadas. |
| `l` | Muestra el código alrededor. |
| `q` | Sale. |

En un análisis post-mortem no podés avanzar la ejecución: ya falló. Para ir línea por línea (`n`, `s`, `c`) poné `breakpoint()` antes de la línea sospechosa.

### 6. Perfilar: dónde se va el tiempo

`%timeit` responde "cuánto tarda"; `%prun` responde "**qué función** pesa". Usa el perfilador de Python, que también podés llamar directo con `cProfile`:

```python
import cProfile
import pstats

def normalizar(texto):
    return texto.strip().lower()

def procesar(lineas):
    return [normalizar(linea) for linea in lineas]

perfil = cProfile.Profile()
perfil.enable()
salida = procesar(["  Hola  "] * 1000)
perfil.disable()

for (_, _, funcion), datos in pstats.Stats(perfil).stats.items():
    if funcion in ("normalizar", "procesar"):
        print(funcion, "llamadas:", datos[1])
```

Salen `1000` llamadas a `normalizar` y `1` a `procesar`. Una función barata llamada muchísimas veces puede ser la que más pesa. Para ver el costo **línea por línea** hace falta `%lprun`, de la extensión `line_profiler`, que se instala aparte.

### 7. Diagnóstico, uso y puente

1. **`NameError` de algo que "ya definiste":** reiniciaste el kernel o no ejecutaste esa celda.
2. **Un resultado que no podés reproducir:** Restart and Run All.
3. **`[*]` que no termina:** interrumpí el kernel antes de reiniciarlo.
4. **`import` falla:** revisá `sys.executable`, como en la clase 001.

El notebook sirve para explorar y explicar. El código que vas a reutilizar conviene pasarlo a archivos `.py` (clase 004). En la **clase 003** vas a versionar ese trabajo con git.

### Practicá antes de los ejercicios

1. ¿Qué se pierde al reiniciar el kernel?
2. Si ejecutás A, B, B, B, ¿cuánto vale `total`?
3. ¿Qué magic usás para saber qué función es la más cara?
4. ¿Borrar una celda borra las variables que creó?

**Respuestas**

1. Las variables, funciones e imports en memoria; el archivo queda.
2. `130`.
3. `%prun`.
4. No: siguen en memoria hasta que las borres o reinicies.

### Ideas para llevarte

- El estado vive en el kernel, no en la pantalla.
- Antes de compartir: Restart and Run All.
- Verificá que dos versiones den lo mismo antes de comparar tiempos.
- Medí antes de optimizar.

## 📖 Definiciones y características

**Kernel**
: Proceso Python (u otro lenguaje) que ejecuta el código de las celdas. Vive separado del frontend; si lo matas, pierdes el estado en memoria pero los archivos siguen intactos. Cada notebook se asocia a UN kernel, normalmente el del venv del proyecto.

**Frontend**
: La interfaz visual (Notebook clásico, JupyterLab, VS Code, Cursor, Colab). Todas hablan el mismo protocolo con el kernel — puedes cambiar de frontend sin perder datos si guardas el `.ipynb`.

**Magic**
: Comando especial de IPython, no de Python. Empieza con `%` (afecta una línea) o `%%` (afecta la celda entera). Ejemplos: `%timeit`, `%matplotlib inline`, `%%time`, `%debug`. No funcionan fuera de IPython/Jupyter.

**`%timeit` vs `%%time`**
: `%timeit` corre la expresión **muchas veces** y reporta media ± desviación estándar → microbenchmark más confiable que una sola corrida. `%%time` mide **una sola corrida** del bloque → bueno para operaciones largas donde repetir cuesta. Característica clave: usa `%timeit` para algo en milisegundos, `%%time` para algo en segundos.

**pdb / `%debug`**
: Debugger interactivo de Python. `%debug` lo lanza en modo **post-mortem** después de una excepción — entras al stack en el punto del error sin re-correr nada. Comandos: `n` siguiente línea, `s` entra a función, `c` continúa, `p var` imprime, `u/d` sube/baja en stack, `q` salir.

## 📂 Dataset / recursos

No requiere dataset externo. Usamos arreglos sintéticos con `numpy.random` para benchmarks. Para el ejercicio de debug, generamos un `ValueError` intencional.

## 🧪 Ejercicios

**1.** **Atajos sin mouse.** Crea 5 celdas, navega solo con teclado: convierte 2 a markdown, ejecuta todo en orden, borra una, deshaz. Cronométrate.

**2.** **Registra tu kernel.** Desde un venv recién creado: `python -m ipykernel install --user --name ds-lab-001 --display-name 'DS Lab 001'`. Abre Jupyter, selecciona ese kernel, verifica con `import sys; sys.executable`.

**3.** **Benchmark vectorización.** Con `%timeit`, compara sumar `range(10_000)` con un `for` vs `np.arange(10_000).sum()`. Anota cuántas veces más rápido es NumPy.

**4.** **Post-mortem.** Provoca un `ZeroDivisionError`, luego ejecuta `%debug` en la siguiente celda y navega el stack con `u`/`d`, inspecciona variables con `p`.

**5.** **Profila una función.** Escribe una función que ordene una lista 1000 veces con sort burbuja. Ejecuta `%prun -s cumulative tu_func()`. Identifica la función más cara (para ver líneas, usa `%lprun`).

## 📝 Homework verificable

Entrega un notebook `homework.ipynb` con: (a) celda que muestra `sys.executable` confirmando que usas un kernel registrado por ti; (b) benchmark `%timeit` comparando `sum(range(N))` vs `np.arange(N).sum()` para N=10k, 100k, 1M; (c) tabla markdown con los resultados; (d) gráfico simple del speedup.

**Criterio de aceptación:** El notebook abre con kernel propio (no el global), las 3 mediciones corren sin errores, y la conclusión incluye un número concreto ("NumPy es ~50× más rápido para N=1M").

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `ModuleNotFoundError` aunque acabo de instalar el paquete | El kernel activo NO es el venv donde corriste `pip install`. **Fix**: en una celda, `import sys; print(sys.executable)` — si no apunta a tu venv, cambia el kernel (menú Kernel → Change Kernel) o registra el venv con `python -m ipykernel install --user --name <nombre>`. |
| El notebook está "congelado" / la barra dice `[*]` | Una celda quedó atrapada en bucle infinito o esperando input. **Fix**: menú Kernel → Interrupt (Esc + I dos veces). Si no responde, Restart Kernel — perderás variables en memoria pero los archivos quedan intactos. |
| Cambié código de un módulo importado y el notebook ignora el cambio | Python cachea módulos importados. **Fix**: `%load_ext autoreload` + `%autoreload 2` al inicio del notebook; recarga automáticamente al ejecutar. |
| `%timeit` en una celda con asignación da error "NameError" | Las variables creadas dentro de `%timeit` **no quedan** en el namespace (corre en sandbox). `%%timeit` tampoco las conserva. **Fix**: asigna fuera de la magic, o usa `%%time` si basta una corrida. |
| Outputs gigantes hacen el .ipynb pesado y el diff de git ilegible | Cada output (imagen, tabla) queda guardado en el JSON del notebook. **Fix**: pre-commit hook con `nbstripout` (limpia outputs antes de commitear) o `Cell → All Output → Clear` antes de guardar. |

## ❓ Preguntas frecuentes

**❓ ¿Notebook clásico o JupyterLab o VS Code?**

Para aprender, **VS Code** (mismo backend, mejor UX: autocomplete con type hints, debug gráfico, git inline). Para reuniones colaborativas en navegador, JupyterLab. La interfaz clásica (Notebook 6 y anteriores) quedó atrás; Notebook 7 se construye sobre JupyterLab y sigue en desarrollo.

**❓ ¿Debo crear un kernel por proyecto o usar uno global?**

**Uno por proyecto.** Cada proyecto tiene dependencias distintas que entran en conflicto: el kernel global tarde o temprano se rompe. Comando: `python -m ipykernel install --user --name <proyecto>`.

**❓ ¿Cuándo `%timeit` no es confiable?**

Cuando lo que mides toca disco/red/GPU — la varianza es enorme y el caché puede falsear el resultado. Usa `%%time` con varios runs manuales y reporta mediana. Tampoco confiable si la primera corrida hace JIT (numba) — calienta con un run previo.

**❓ `%debug` no funciona, no muestra prompt**

Necesita haber ocurrido una excepción **en el kernel** justo antes. Si la celda falló pero el kernel se reinició, perdiste el stack. También: en VS Code Jupyter, usa el panel de debug en su lugar (más cómodo).

**❓ ¿Por qué mi notebook tarda 30 segundos en abrir si pesa solo 200 KB?**

Probablemente trae outputs binarios grandes (imágenes inline en base64). El JSON parece chico pero al renderizar el navegador procesa MB. Limpia outputs y guarda.

## 🔗 Referencias

- VanderPlas, **cap. 1** — *IPython: Beyond Normal Python*.
- [IPython magics reference](https://ipython.readthedocs.io/en/9.12.0/interactive/magics.html)
- [JupyterLab user guide](https://jupyterlab.readthedocs.io/)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-002-jupyter-y-jupyterlab-kernels-magics-debugging-profiling-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-002-jupyter-y-jupyterlab-kernels-magics-debugging-profiling-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 003 — Git y GitHub para data scientists](../003-git-y-github-para-data-scientists/README.md)
