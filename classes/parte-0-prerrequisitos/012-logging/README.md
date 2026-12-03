# Clase 012 — Logging

> Parte: **0 — Prerrequisitos** · Fuente: *Python Tutorial* logging HOWTO · *The Pragmatic Programmer* — "Programming by Coincidence".
> ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno **deje de usar `print` para debug** y aprenda el módulo `logging` estándar: niveles (DEBUG/INFO/WARNING/ERROR/CRITICAL), handlers (consola, archivo), formatters, y configuración por módulo. Es la diferencia entre código que se debuggea reiniciando el notebook y código que se debuggea leyendo logs.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Diferenciar** los 5 niveles de logging y cuándo usar cada uno.
2. **Configurar** un logger con `logging.basicConfig` y entender por qué `basicConfig` solo funciona una vez.
3. **Crear loggers por módulo** con `logging.getLogger(__name__)`.
4. **Agregar handlers**: uno a consola (INFO+), otro a archivo (DEBUG+).
5. **Formatear** logs con timestamp, módulo y nivel.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | `print` vs `logging` | print() es output; logging es observabilidad. |
| 2 | Niveles: DEBUG/INFO/WARNING/ERROR/CRITICAL | Filtran qué se ve sin tocar código. |
| 3 | Logger jerárquico por módulo | `getLogger(__name__)` para herencia natural. |
| 4 | Handlers: consola, archivo, rotating | Mismo log → múltiples destinos. |
| 5 | Formatters | Timestamp + nivel + módulo + mensaje. |
| 6 | `logging.basicConfig` y sus límites | Solo afecta el primero; preferir config explícita. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Log | Un mensaje que registra qué hizo el programa. |
| Nivel | La gravedad del mensaje. |
| Logger | El objeto al que le pedís registrar mensajes. |
| Handler | El que decide a dónde va el mensaje: pantalla, archivo. |
| Formatter | La plantilla que define cómo se ve. |

**Recorrido de la lección:** el problema → niveles → el recorrido de un mensaje → dos destinos → un logger por módulo → errores con traceback → diagnóstico y práctica.

### 1. El problema

Tu proceso corrió de noche y a la mañana el resultado está mal. Con `print` tenés un montón de líneas sin hora, sin origen y sin forma de separar lo urgente de lo trivial; y si querés menos ruido, hay que borrar líneas del código. `logging` permite **escribir los mensajes una vez y decidir después cuáles ver y dónde**.

Es como el cuaderno de bitácora de un barco: cada anotación tiene hora, autor y gravedad.

### 2. Los cinco niveles

![Los cinco niveles de logging y el filtro del umbral](img/niveles.svg)

| Nivel | Número | Ejemplo |
|---|---|---|
| DEBUG | 10 | "fila 3: monto = 80" |
| INFO | 20 | "se leyeron 100 filas" |
| WARNING | 30 | "2 filas sin monto, se descartan" |
| ERROR | 40 | "no se pudo guardar el reporte" |
| CRITICAL | 50 | "no hay base de datos, se detiene todo" |

El **umbral** deja pasar su nivel y los superiores. Con umbral `WARNING` (30) se ven 30, 40 y 50; no se ven 10 ni 20.

```python
import logging
import sys

log = logging.getLogger("ventas")
log.handlers.clear()                 # evita duplicar al re-ejecutar la celda
log.propagate = False                # no reenviar al logger raíz
log.setLevel(logging.WARNING)

consola = logging.StreamHandler(sys.stdout)
consola.setFormatter(logging.Formatter("%(levelname)s %(name)s: %(message)s"))
log.addHandler(consola)

log.info("esto no se ve")
log.warning("%d filas sin monto", 2)
log.error("no se pudo guardar")
```

Salen dos líneas. El mensaje `info` quedó descartado sin que hayas borrado nada.

### 3. El recorrido de un mensaje

![Un mensaje pasa por el nivel del logger y luego por el de cada handler](img/recorrido-log.svg)

Hay **dos filtros en serie**. Primero el nivel del logger; después, el de cada handler. Un mensaje DEBUG llega al archivo solo si el logger lo admite **y** el handler del archivo también.

### 4. Consola corta, archivo detallado

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "app.log"
    log.handlers.clear()
    log.setLevel(logging.DEBUG)          # el logger deja pasar todo

    consola = logging.StreamHandler(sys.stdout)
    consola.setLevel(logging.INFO)       # pantalla: INFO o más
    archivo = logging.FileHandler(ruta, encoding="utf-8")
    archivo.setLevel(logging.DEBUG)      # archivo: todo
    archivo.setFormatter(logging.Formatter(
        "%(asctime)s [%(levelname)s] %(name)s: %(message)s"))
    log.addHandler(consola)
    log.addHandler(archivo)

    log.debug("fila 1: monto=30")
    log.info("se leyeron 3 filas")
    log.warning("1 fila sin monto")

    archivo.close()                      # liberar el archivo antes de borrarlo
    log.removeHandler(archivo)
    print("líneas en el archivo:", len(ruta.read_text(encoding="utf-8").splitlines()))
```

En pantalla aparecen dos mensajes; en el archivo hay tres. La fecha de cada línea depende del momento en que lo corras.

### 5. Un logger por módulo

En un proyecto, cada archivo hace `log = logging.getLogger(__name__)`. Los puntos del nombre forman una jerarquía: lo de `tienda.datos` sube hasta `tienda`, y alcanza con configurar el de arriba.

```python
padre = logging.getLogger("tienda")
padre.handlers.clear()
padre.propagate = False
padre.setLevel(logging.INFO)
salida = logging.StreamHandler(sys.stdout)
salida.setFormatter(logging.Formatter("%(name)s | %(message)s"))
padre.addHandler(salida)

logging.getLogger("tienda.datos").info("cargando")
logging.getLogger("tienda.modelo").info("entrenando")
```

El módulo **emite**; el punto de entrada del programa **configura**.

### 6. Errores con su traceback

Dentro de un `except`, `log.exception` registra el mensaje en nivel ERROR y adjunta el recorrido del error.

```python
try:
    int("doce")
except ValueError:
    padre.exception("monto inválido: %r", "doce")
```

Fijate en `%r` y la coma: los valores se pasan aparte y el texto se arma solo si el mensaje se va a emitir. Eso **no** evita calcular los argumentos. Si calcularlos es caro, preguntá antes:

```python
def resumen_costoso():
    print("calculando...")
    return sum(range(1000))

if padre.isEnabledFor(logging.DEBUG):     # umbral INFO: no entra
    padre.debug("resumen: %s", resumen_costoso())
print("fin")
```

No aparece "calculando...".

### 7. Diagnóstico, cuándo usarlo y qué sigue

- **No se ve nada:** revisá el nivel del logger y el de cada handler.
- **Cada línea sale dos veces:** hay handlers repetidos, o el mensaje también sube al logger raíz.
- **Usá `print`** para el resultado que querés mostrar; `logging`, para contar qué pasó por dentro.
- **Nunca registres** contraseñas, tokens ni datos personales: los logs se copian y se comparten.

En la **clase 013** vas a documentar qué tipo de dato espera cada función, para encontrar errores antes de ejecutar.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Con umbral `ERROR`, ¿se ve un `warning`?
2. Logger en `INFO` y handler en `DEBUG`: ¿llega un `debug` emitido en ese logger?
3. ¿Quién debe configurar los handlers?
4. ¿Desde dónde se usa `log.exception`?

**Respuestas**

1. No: 30 es menor que 40.
2. No: lo frena el logger.
3. El punto de entrada del programa, una vez.
4. Desde un bloque `except`.

### Ideas para llevarte

- El nivel permite filtrar sin tocar los mensajes.
- Logger y handler filtran en serie.
- Un logger por módulo, una configuración central.
- `log.exception` conserva el traceback.
- Los secretos no van al log.

## 📖 Definiciones y características

**Logger**
: Punto de entrada para emitir logs. Se obtiene con `logging.getLogger(__name__)` — esto crea un logger nombrado por el módulo. Característica clave: los loggers son **jerárquicos** (separados por `.`); un hijo sin nivel propio hereda el nivel efectivo de sus ancestros, y sus registros se propagan hacia arriba hasta los handlers de root.

**Handler**
: Define **a dónde** van los logs (consola, archivo, syslog, sentry…). Un logger puede tener N handlers. Cada handler tiene su propio nivel y formatter.

**Formatter**
: Define **cómo** se renderiza el log: `'%(asctime)s [%(levelname)s] %(name)s: %(message)s'`. Campos comunes: `asctime`, `levelname`, `name` (logger), `message`, `funcName`, `lineno`, `pathname`.

**Nivel (DEBUG/INFO/WARNING/ERROR/CRITICAL)**
: Severidad ascendente. Filtran qué se emite. **DEBUG**: detalle interno; **INFO**: progreso normal; **WARNING**: algo raro pero no fatal; **ERROR**: operación falló; **CRITICAL**: sistema no puede continuar.

**`dictConfig`**
: Forma declarativa de configurar logging desde un dict (o YAML/JSON). Más mantenible que llamadas `basicConfig`/`addHandler` dispersas. Convención: una sola llamada en el entrypoint.

## 📂 Dataset / recursos

Genera un log file de demo. Sin descarga.

## 🧪 Ejercicios

**1.** **Reemplaza prints.** Toma una función con 5 prints y conviértelos a logger con niveles apropiados.

**2.** **Logger por módulo.** Crea 2 archivos `.py` que cada uno usa `getLogger(__name__)`. Configura el root logger una vez; verifica que ambos heredan.

**3.** **Handler doble.** Configura: consola = INFO+, archivo `app.log` = DEBUG+. Genera 5 logs de niveles distintos y verifica qué aparece en cada destino.

**4.** **Formato con timestamp.** Cambia el formato a `'%(asctime)s [%(levelname)s] %(name)s: %(message)s'`. Inspecciona output.

**5.** **Logger en notebook.** Pelea con `basicConfig` no recordando estado entre reinicios — usa `dictConfig` o `force=True`.

## 📝 Homework verificable

Notebook + 2 módulos `.py` que importan y loguean. Un `logging_config.py` con `dictConfig` que define: consola (INFO+, formato corto) y `app.log` (DEBUG+, formato verbose con timestamp). El notebook ejecuta funciones que generan logs de distintos niveles desde ambos módulos. Adjunta el `app.log` resultante.

**Criterio de aceptación:** `app.log` contiene timestamp y módulo correcto en cada línea; consola filtra DEBUG.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `logging.basicConfig(...)` no tiene efecto | `basicConfig` solo aplica si root no tiene handlers ya. **Fix**: `basicConfig(..., force=True)` o limpia handlers (`for h in logging.root.handlers[:]: logging.root.removeHandler(h)`). |
| Logs duplicados (cada mensaje aparece 2 veces) | Configuraste el mismo handler dos veces (común al recargar módulos en Jupyter). **Fix**: limpia handlers antes de añadir, o usa `dictConfig` con `disable_existing_loggers=False` cuidadosamente. |
| `log.debug(f'valor: {expensive_call()}')` siempre evalúa | El f-string se construye **antes** de pasar a `debug` — el filtro de nivel no ayuda. El formato `%s` tampoco evita la llamada. **Fix**: `if log.isEnabledFor(logging.DEBUG): log.debug('valor: %s', expensive_call())`. |
| Mi logger emite en INFO pero quiero ver DEBUG | El nivel está en handler o logger raíz. **Fix**: `logging.getLogger().setLevel(logging.DEBUG)` Y `handler.setLevel(logging.DEBUG)` (ambos deben permitirlo). |
| `logging` rompe en multiprocessing | Handlers no son fork-safe. **Fix**: en cada proceso, configura logging de nuevo; o usa `QueueHandler` + `QueueListener` del cookbook oficial. |

## ❓ Preguntas frecuentes

**❓ ¿`print` o `logging`?**

**`logging` siempre en código que vivirá >1 día.** `print` solo para REPL/scripts one-shot. Logging te da niveles, timestamps, módulo origen, múltiples destinos, integración con observabilidad.

**❓ ¿Dónde configuro logging?**

**Una sola vez** en el entrypoint (`__main__`, `app.py`, `cli.py`). Cada módulo solo hace `log = logging.getLogger(__name__)`; nunca llama a `basicConfig`/`addHandler` desde un módulo importable.

**❓ ¿Por qué `getLogger(__name__)`?**

Crea un logger jerárquico nombrado por el módulo. Permite silenciar uno específico (`logging.getLogger('mi_app.db').setLevel(WARNING)`) sin tocar el resto. Pattern estándar.

**❓ ¿Cómo formato un dict/object en el mensaje?**

`log.info('user=%s data=%s', user_id, data)` (mejor que f-string por el lazy). Para JSON estructurado, usa `python-json-logger` o stdlib con custom formatter.

**❓ ¿`logging` propaga al root logger?**

Por default, sí — cada logger propaga al padre hasta root. Si configuras handlers en root y en hijos, verás el mensaje dos veces. **Fix**: `logger.propagate = False` en el hijo, o solo configura root.

## 🔗 Referencias

- [Logging HOWTO](https://docs.python.org/3.12/howto/logging.html)
- [Logging Cookbook](https://docs.python.org/3.12/howto/logging-cookbook.html)
- [`logging.config` — dictConfig](https://docs.python.org/3.12/library/logging.config.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-012-logging-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-012-logging-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 013 — Type hints y mypy](../013-type-hints-y-mypy/README.md)
