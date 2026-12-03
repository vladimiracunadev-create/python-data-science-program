# Clase 009 — Manejo de excepciones y context managers

> Parte: **0 — Prerrequisitos** · Fuente: *Python Tutorial* cap. 8 (Errors and Exceptions) · Ramalho, *Fluent Python* 2e — cap. 18 (Context Managers).
> ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno maneje excepciones con criterio (sin `except: pass`), construya jerarquías de excepciones propias cuando aporta, y use context managers (`with`) — tanto los built-in como propios con `@contextmanager` — para garantizar limpieza de recursos. Sin esto, el código de carga de datos es una bomba de relojería.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Diferenciar** los 3 tipos de errores (Syntax, runtime exceptions, logical) y dónde se manejan.
2. **Capturar** excepciones específicas (`except ValueError`, no `except:`) y propagar las que no sabes manejar.
3. **Crear** una excepción propia heredando de la jerarquía estándar (`class DatasetCorruptoError(Exception)`).
4. **Usar `with`** para archivos, sesiones HTTP, transacciones DB.
5. **Escribir** un context manager propio con `@contextmanager` (timer, suppress, change_dir).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Jerarquía de excepciones built-in | `BaseException` → `Exception` → `ValueError`/`KeyError`/... |
| 2 | `try/except/else/finally` | Cada bloque tiene un rol específico. |
| 3 | Capturar específico, no genérico | `except:` esconde bugs. |
| 4 | Excepciones propias | Comunican intención en vez de cargar mensajes string. |
| 5 | Context managers: protocolo `__enter__`/`__exit__` | Garantiza cleanup. |
| 6 | `@contextmanager` de `contextlib` | Crear cms con función + `yield`. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Excepción | Un objeto que avisa que algo no se pudo hacer. |
| Lanzar (`raise`) | Emitir ese aviso e interrumpir el flujo normal. |
| Capturar (`except`) | Recibir el aviso y decidir qué hacer. |
| Traceback | El informe que muestra por dónde pasó el error. |
| Context manager | Un objeto que prepara algo al entrar en `with` y lo cierra al salir. |

**Recorrido de la lección:** el problema → los cuatro bloques → qué capturar → excepciones propias → `with` → tu propio context manager → diagnóstico y práctica.

### 1. El problema

Los datos reales vienen rotos: una celda dice `"doce"` donde esperabas un número, un archivo no está, una línea tiene columnas de menos. Tenés tres opciones: que el programa se caiga, que siga como si nada (la peor, porque los resultados quedan mal sin avisar) o que **reaccione de forma explícita** a lo que sabe resolver.

Pensá en una cocina. Si falta sal, sabés qué hacer: usás otra o avisás. Si se incendia la cocina, no seguís cocinando como si nada. Y pase lo que pase, al terminar **apagás el fuego**. Esos son `except`, dejar propagar y `finally`.

### 2. Los cuatro bloques

![Recorrido de try, except, else y finally cuando hay error y cuando no](img/flujo-try.svg)

- `try`: lo que puede fallar. Cuanto más corto, mejor.
- `except`: qué hacer ante un fallo concreto.
- `else`: lo que se hace solo si no hubo fallo.
- `finally`: lo que se hace siempre.

Hagamos a mano la conversión de `["10", "doce", "5"]`. `"10"` se convierte y suma 10. `"doce"` lanza `ValueError`: se registra y se sigue. `"5"` suma 5. Total: **15**, con **1** dato rechazado.

```python
datos = ["10", "doce", "5"]
total, rechazados = 0, []

for texto in datos:
    try:
        numero = int(texto)              # solo lo que puede fallar
    except ValueError as error:
        rechazados.append(texto)         # no lo escondo: lo anoto
        print("rechazado:", error)
    else:
        total += numero                  # solo si int() funcionó
    finally:
        print("procesado:", texto)       # siempre

print(total, rechazados)                 # 15 ['doce']
```

Anotar los rechazados importa: si descartás 1 de 3 datos, el total ya no representa lo mismo, y quien lo lea tiene que saberlo.

### 3. Qué capturar

Las excepciones forman una familia. `except` atrapa la clase que nombrás **y todas sus hijas**.

![Árbol parcial de las excepciones de Python](img/jerarquia.svg)

```python
print(issubclass(KeyError, LookupError))          # True
print(issubclass(KeyboardInterrupt, Exception))   # False

def a_entero(texto):
    try:
        return int(texto)
    except ValueError:
        return None

print(a_entero("7"), a_entero("x"))      # 7 None
try:
    a_entero({})                         # no es texto: es un error de programación
except TypeError as error:
    print("se propagó:", type(error).__name__)
```

Que el `TypeError` se escape es **bueno**: pasar un diccionario indica un error en tu código, y querés enterarte. Un `except Exception: return None` lo habría ocultado.

### 4. Excepciones propias

Cuando quien llama necesita distinguir *tu* problema de cualquier otro, creá una clase. Podés guardar información útil, como la línea.

```python
class DatasetCorruptoError(Exception):
    def __init__(self, linea, motivo):
        super().__init__(f"línea {linea}: {motivo}")
        self.linea = linea

def leer_monto(numero_linea, texto):
    try:
        return float(texto)
    except ValueError as causa:
        # 'from causa' conserva el error original en la cadena
        raise DatasetCorruptoError(numero_linea, "monto no numérico") from causa

try:
    leer_monto(4, "abc")
except DatasetCorruptoError as error:
    print(error, "|", error.linea, "|", type(error.__cause__).__name__)
```

### 5. `with`: cerrar sin acordarse

Abrir un archivo es pedir prestado un recurso. Si hay un error entre `open` y `close`, la línea `close` no se ejecuta. `with` garantiza el cierre.

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "montos.txt"
    ruta.write_text("10\n20\n", encoding="utf-8")
    try:
        with open(ruta, encoding="utf-8") as archivo:
            primera = archivo.readline().strip()
            raise RuntimeError("algo falló a mitad de la lectura")
    except RuntimeError as error:
        print(error)
    print(primera, "cerrado:", archivo.closed)    # 10 cerrado: True
```

### 6. Tu propio context manager

Con `@contextmanager`, lo que está antes de `yield` es la entrada y lo que está después, la salida. El `try/finally` es lo que hace que la salida ocurra aunque el bloque falle.

```python
from contextlib import contextmanager

@contextmanager
def etapa(nombre):
    print("entra:", nombre)
    try:
        yield                     # acá corre el bloque del with
    finally:
        print("sale:", nombre)    # corre con error o sin él

try:
    with etapa("carga"):
        1 / 0
except ZeroDivisionError:
    print("el error siguió su camino")
```

Fijate en el orden de la salida: entra, sale y recién entonces el `except` de afuera. El context manager limpió, pero no se tragó el error.

### 7. Diagnóstico, cuándo usarlo y qué sigue

- **Leé el traceback de abajo hacia arriba:** la última línea dice el tipo y el mensaje; las de arriba, el camino.
- **Un resultado raro sin ningún error:** buscá un `except` demasiado amplio o un `pass`.
- **Usá `try`** cuando podés hacer algo concreto: valor alternativo, reintento, mensaje con contexto. Si no, dejá que el error suba.
- **No uses excepciones** para decisiones que un `if` expresa con claridad.

En la **clase 010** vas a ver con más calma las clases y la herencia que usaste para `DatasetCorruptoError`.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. Si `int("8")` funciona dentro del bucle, ¿qué bloques se ejecutan?
2. ¿Un `except LookupError` atrapa un `IndexError`?
3. ¿Para qué sirve `from causa`?
4. En `etapa`, ¿qué pasaría sin el `try/finally` si el bloque falla?

**Respuestas**

1. `try`, `else` y `finally`.
2. Sí: `IndexError` es hija de `LookupError`.
3. Para conservar el error original como causa del nuevo.
4. La línea posterior al `yield` no se ejecutaría y quedaría sin limpiar.

### Ideas para llevarte

- Capturá lo específico que sabés resolver; lo demás, que suba.
- Un dato descartado se cuenta y se informa.
- `finally` y `with` sirven para limpiar pase lo que pase.
- Una excepción propia le da nombre a un problema de tu dominio.
- El traceback es tu mejor pista: leelo entero.

## 📖 Definiciones y características

**Excepción**
: Objeto que se 'lanza' (`raise`) cuando algo anómalo ocurre. Sube por el stack hasta que un `except` lo captura, o termina el programa. Todas heredan de `BaseException`; las que debes capturar heredan de `Exception`.

**`try/except/else/finally`**
: **`try`**: código riesgoso. **`except`**: maneja una excepción específica. **`else`**: corre si `try` no lanzó (raro pero útil). **`finally`**: cleanup garantizado, lanzó o no.

**Jerarquía de excepciones**
: `BaseException` → `SystemExit` / `KeyboardInterrupt` / `Exception` → `ValueError` / `TypeError` / `LookupError` (→ `KeyError`, `IndexError`) / `OSError` / `ArithmeticError` (→ `ZeroDivisionError`). Captura siempre la más específica que sepas manejar.

**Excepción propia (custom)**
: Subclase de `Exception` (o subclase específica). Permite tipificar errores de tu dominio (`class DatasetCorruptoError(Exception): ...`) en vez de strings. El caller puede `except DatasetCorruptoError` con precisión.

**Context manager**
: Objeto con `__enter__` y `__exit__` que se usa con `with`. Garantiza setup/teardown (abrir/cerrar archivo, conectar/desconectar BD, lock/unlock). El `__exit__` corre incluso si hay excepción.

**`@contextmanager`**
: Decorador de `contextlib` que convierte una función con `yield` en context manager. Pre-yield = `__enter__`, post-yield = `__exit__`. Mucho más corto que escribir la clase completa.

## 📂 Dataset / recursos

Archivo temporal generado en el notebook. Sin descarga.

## 🧪 Ejercicios

**1.** **Captura específica.** Escribe una función `parse_int_safe(s, default=0)` que use try/except solo para `ValueError`. Demuestra que no esconde otros errores (ej. `TypeError` si pasas un dict).

**2.** **Excepción propia.** Define `class DatasetCorruptoError(Exception)` con un atributo `linea`. Lanzala desde una función `cargar_csv` cuando una línea no tenga el número correcto de columnas.

**3.** **`with` para archivo.** Lee un archivo línea por línea contando palabras. Compara con la versión sin `with` (manual `open/close`) y muestra qué pasa si hay excepción a mitad.

**4.** **Context manager propio: timer.** Con `@contextmanager`, escribe `with timer("carga"):` que imprima cuánto duró el bloque.

**5.** **Context manager: change_dir.** `with cd("/tmp"):` cambia de directorio al entrar y vuelve al salir — incluso si hay excepción.

## 📝 Homework verificable

Notebook con: (a) `parse_int_safe` con tests de los 3 casos (válido, inválido, otro tipo); (b) `DatasetCorruptoError` usada en una función `cargar_csv` que valida #columnas; (c) decorador-context manager `timer` aplicado a 2 operaciones; (d) `cd` context manager.

**Criterio de aceptación:** Excepciones se capturan solo donde sabes manejarlas. `timer` reporta segundos correctamente.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `except:` o `except Exception:` ciego esconde bugs | Cualquier error queda silenciado (incluso typos `NameError`). **Fix**: captura el tipo específico (`except ValueError as e`). Si quieres loguear cualquiera, `except Exception as e: log.error(...); raise`. |
| `finally` con `return` traga la excepción | Si `finally` ejecuta `return`, la excepción del `try` desaparece silenciosamente. **Fix**: NO uses `return` en `finally`; sólo cleanup. |
| `with (open(a) as f, open(b) as g):` (con paréntesis) da `SyntaxError` | La forma entre paréntesis es oficial desde Python 3.10; sin paréntesis, `with open(a) as f, open(b) as g:` funciona también en versiones anteriores. **Fix**: quita los paréntesis o actualiza Python. |
| Capturé `KeyError` pero el código sigue rompiéndose | Tu `except` está más arriba del `try`, o el error proviene de otra línea. **Fix**: lee el traceback completo, busca el `KeyError` real y rodea solo esa línea con try. |
| Excepción dentro de generator no se captura como espero | la excepción salta al **iterar** el generator, no al crearlo. **Fix**: rodea con `try` el `for` o el `next()`. |

## ❓ Preguntas frecuentes

**❓ ¿`except Exception` o `except`?**

Casi siempre `except Exception` — más explícito. `except:` desnudo captura también `KeyboardInterrupt` y `SystemExit`, lo cual rompe Ctrl+C y `sys.exit()`.

**❓ ¿Cuándo creo una excepción propia?**

Cuando el caller necesita **diferenciar** este error de otros. `raise ValueError('CSV corrupto')` obliga al caller a parsear strings; `raise DatasetCorruptoError(linea=42)` le da un tipo y un atributo concreto.

**❓ ¿`with` solo para archivos?**

No — para CUALQUIER recurso que necesite cleanup. Files (`open`), conexiones DB (`engine.connect()`), locks (`threading.Lock`), sesiones HTTP (`requests.Session`), transacciones (`db.atomic()`), timing (`with timer(...)`).

**❓ ¿Debo capturar y re-lanzar para añadir contexto?**

Sí, con `raise ExceptionNueva(...) from e` — preserva el stacktrace original como '`__cause__`'. El log muestra ambos errores en cadena.

**❓ ¿`pass` en `except` es siempre malo?**

**Casi siempre sí.** Si tienes que silenciar, al menos `log.warning(...)`. Solo OK cuando la excepción es esperada (`except FileNotFoundError: pass` al limpiar archivos opcionales).

## 🔗 Referencias

- [Python Tutorial — Errors and Exceptions](https://docs.python.org/3.12/tutorial/errors.html)
- Ramalho, *Fluent Python* 2e — cap. 18 *Context Managers and else Blocks*.
- [`contextlib` docs](https://docs.python.org/3.12/library/contextlib.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-009-manejo-de-excepciones-y-context-managers-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-009-manejo-de-excepciones-y-context-managers-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 010 — OOP básico, dataclasses, herencia](../010-oop-basico-dataclasses-herencia/README.md)
