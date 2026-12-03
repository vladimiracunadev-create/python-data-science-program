# Clase 013 — Type hints y mypy

> Parte: **0 — Prerrequisitos** · Fuente: *Fluent Python* 2e cap. 8 (Type Hints in Functions) · *typing* docs · mypy docs.
> ⏱️ Duración estimada: **75 min**.
> 🎚️ **Nivel:** Básico-Intermedio

---

## 🎯 Objetivo

Que el alumno anote tipos en sus funciones y dataclasses — no por dogma, sino porque permiten que el IDE autocomplete bien, que `mypy` detecte bugs antes de runtime, y que el lector entienda la intención. Tipos como **documentación verificable**.

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Anotar** funciones con tipos en parámetros y retorno (`def f(x: int) -> str`).
2. **Usar tipos compuestos**: `list[int]`, `dict[str, float]`, `tuple[int, str]`, `Optional[X]`, `X | None`.
3. **Definir tipos personalizados** con `TypeAlias` y `Protocol` (structural typing).
4. **Ejecutar mypy** sobre código y interpretar sus errores.
5. **Reconocer** cuándo type hints aportan (APIs públicas, data classes) y cuándo no (notebooks exploratorios).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Sintaxis básica: `x: int`, `-> bool` | Solo anotaciones — no afectan runtime. |
| 2 | Tipos compuestos modernos (3.9+): `list[int]` | Sin `from typing import List`. |
| 3 | `Optional[X]` y `X | None` (3.10+) | Cuando algo puede ser None. |
| 4 | `Literal`, `TypedDict`, `Protocol` | Tipos avanzados útiles. |
| 5 | `mypy`: instalar y correr | Static type checker. |
| 6 | `reveal_type(x)` y `# type: ignore` | Diagnóstico y escape hatch. |
| 7 | Cuándo SÍ y cuándo NO | API pública sí; notebook exploratorio quizá no. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Tipo | La clase de un valor: `int`, `str`, `list`. |
| Type hint | Una anotación que dice qué tipo se espera. |
| Verificación estática | Revisar el código sin ejecutarlo. |
| Runtime | El momento en que el programa corre. |
| mypy | La herramienta que revisa las anotaciones. |

**Recorrido de la lección:** el problema → anotar → Python no verifica → mypy → `None` → tipos con forma → Protocol → diagnóstico y práctica.

### 1. El problema

Ves `def aplicar(datos, tasa)`. ¿`datos` es una lista o un diccionario? ¿`tasa` es `0.19` o `19`? Tenés que leer todo el cuerpo para adivinar. Las anotaciones lo dicen en la firma, y además una herramienta puede comprobar que se respete.

Son como las etiquetas en los frascos de una cocina: no impiden físicamente poner sal en el de azúcar, pero quien revise puede detectarlo.

### 2. Cómo se anota

```python
def con_impuesto(monto: float, tasa: float = 0.19) -> float:
    return round(monto * (1 + tasa), 2)

montos: list[float] = [100.0, 50.0]
print([con_impuesto(m) for m in montos])        # [119.0, 59.5]
print(con_impuesto.__annotations__["return"])   # <class 'float'>
```

Se lee: `monto` es un `float`, `tasa` también y vale 0.19 si no la pasás, y la función devuelve un `float`.

### 3. Python no verifica

![Las anotaciones las revisa mypy antes de ejecutar; Python no las comprueba](img/cuando-se-revisa.svg)

```python
def repetir(texto: str, veces: int) -> str:
    return texto * veces

print(repetir(3, 4))   # 12, aunque la anotación pide un str
```

No hubo error: `3 * 4` es una operación válida. El resultado es un número donde alguien esperaba un texto, y el problema va a aparecer más lejos.

### 4. mypy lo detecta sin ejecutar

El bloque escribe un archivo con dos errores en una carpeta temporal y le pide a mypy que lo revise (requiere tener `mypy` instalado). En tu terminal sería `mypy archivo.py`.

```python
import os
import tempfile
from pathlib import Path

from mypy import api

codigo = '''def repetir(texto: str, veces: int) -> str:
    return texto * veces

def siguiente(x: int) -> str:
    return x + 1

repetir(3, 4)
'''

with tempfile.TemporaryDirectory() as carpeta:
    archivo = Path(carpeta) / "ejemplo.py"
    archivo.write_text(codigo, encoding="utf-8")
    salida, _, estado = api.run([
        str(archivo), f"--config-file={os.devnull}",
        f"--cache-dir={carpeta}", "--no-error-summary"])

for linea in salida.splitlines():
    print("línea " + linea.split("ejemplo.py:")[1])
print("estado:", estado)
```

Informa dos problemas: en la línea 5 se devuelve un `int` donde se prometió `str`; en la 7 se pasa un `int` como `texto`. Cada mensaje trae un código entre corchetes (`return-value`, `arg-type`) que sirve para buscar la explicación. El estado 1 indica que encontró errores.

### 5. Cuando puede no haber valor

`float | None` significa "un número o nada". mypy te obliga a considerar el segundo caso antes de operar.

![Un valor float o None debe separarse con un if antes de operar](img/opcional.svg)

```python
def promedio(valores: list[float]) -> float | None:
    if not valores:
        return None
    return sum(valores) / len(valores)

resultado = promedio([])
if resultado is None:
    print("sin datos")
else:                              # acá mypy sabe que es float
    print(round(resultado, 1))
```

Preguntá `is None` y no `if not resultado`: un promedio de `0.0` es un dato válido y también es "falso".

Ojo: "opcional" habla del valor, no del argumento. `x: int = 0` se puede omitir, pero su anotación no admite `None`.

### 6. Describir la forma de los datos

```python
from typing import Literal, TypedDict

class Persona(TypedDict):
    nombre: str
    edad: int

Orden = Literal["asc", "desc"]       # solo estos dos textos

def ordenar(gente: list[Persona], orden: Orden = "asc") -> list[str]:
    en_orden = sorted(gente, key=lambda p: p["edad"], reverse=orden == "desc")
    return [p["nombre"] for p in en_orden]

print(ordenar([{"nombre": "Ana", "edad": 30}, {"nombre": "Beto", "edad": 25}]))
```

`TypedDict` sigue siendo un diccionario común al ejecutar. Si mypy ve una clave mal escrita, la marca.

### 7. Protocol: lo que importa es lo que sabe hacer

```python
from typing import Protocol

class TienePromedio(Protocol):
    def promedio(self) -> float: ...

class Curso:                       # no hereda de TienePromedio
    def promedio(self) -> float:
        return 5.5

def informar(cosa: TienePromedio) -> str:
    return f"promedio: {cosa.promedio()}"

print(informar(Curso()))           # promedio: 5.5
```

`Curso` cumple porque tiene el método con la firma correcta.

### 8. Diagnóstico, cuándo usarlo y qué sigue

- **mypy no dice nada:** quizá la función no tiene anotaciones; por defecto no revisa su cuerpo. Probá `--strict`.
- **Muchos errores en un proyecto viejo:** empezá por un módulo.
- **Anotá** funciones compartidas. En una exploración rápida suele alcanzar con nombres claros.
- **Datos externos** (JSON, formularios) hay que validarlos al ejecutar: las anotaciones no lo hacen.

En la **clase 014** vas a ver los `dtype` de NumPy: ahí el tipo define cómo se guarda cada dato en memoria y puede cambiar los resultados.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿`con_impuesto("100")` falla por la anotación?
2. ¿Qué significa `str | None`?
3. ¿mypy ejecuta tu programa?
4. ¿Qué necesita una clase para cumplir `TienePromedio`?

**Respuestas**

1. No por la anotación; falla al multiplicar un texto por un decimal.
2. Un texto o `None`.
3. No: lo analiza.
4. Un método `promedio` que devuelva `float`.

### Ideas para llevarte

- Las anotaciones documentan la firma.
- Python no las comprueba; mypy sí.
- Separá el caso `None` antes de operar.
- `TypedDict`, `Literal` y `Protocol` describen formas.
- Verificar tipos no reemplaza probar el comportamiento.

## 📖 Definiciones y características

**Type hint (annotation)**
: Anotación de tipo en signature o variable: `def f(x: int) -> str`. **Python NO verifica en runtime** — son metadata leída por IDE/linter/mypy. Disponibles en `f.__annotations__`.

**`Optional[X]` / `X | None`**
: Indica que el valor puede ser `X` o `None`. `Optional[X]` ≡ `Union[X, None]` ≡ `X | None` (PEP 604, 3.10+). Usa la sintaxis con `|` en código nuevo.

**`TypedDict`**
: Esquema para diccionarios: `class PersonaDict(TypedDict): nombre: str; edad: int`. Permite tipear dicts que vienen de JSON/API sin convertirlos a dataclass.

**`Literal`**
: Restringe a un conjunto de valores: `Literal['asc', 'desc']` solo acepta esas 2 strings. Útil para flags, modos, enums simples.

**`Protocol` (structural typing)**
: Define interfaz por **estructura** (duck typing tipado): `class TienePromedio(Protocol): def promedio(self) -> float: ...`. Cualquier clase con `.promedio()` la satisface, sin heredarla.

**mypy**
: Static type checker oficial. Lee tu código, sigue las anotaciones, reporta inconsistencias antes de ejecutar. Modo `--strict` lo hace exigente; recomendado para librerías.

## 📂 Dataset / recursos

Funciones de ejemplo en el notebook. Sin descarga.

## 🧪 Ejercicios

**1.** **Anota una función.** Toma una función de los ejercicios de clase 008 (sin tipos) y anótala completa.

**2.** **Optional vs default.** Distingue `def f(x: int = 0)` (default 0) de `def f(x: int | None = None)` (puede no haber valor).

**3.** **TypedDict.** Define `class PersonaDict(TypedDict)` con `nombre: str`, `edad: int`. Úsala como tipo de un parámetro.

**4.** **Corre mypy.** Instala mypy, créate un archivo con un bug de tipo intencional (`def f(x: int) -> str: return x + 1`) y corre `mypy archivo.py`. Lee y explica el error.

**5.** **Protocol.** Define `class TienePromedio(Protocol)` con método `promedio() -> float`. Acepta cualquier clase que lo implemente (duck typing tipado).

## 📝 Homework verificable

Repo con un módulo `analytics.py` (5+ funciones completamente anotadas), `pyproject.toml` que incluye mypy en `[tool.mypy]` con `strict = true`, y screenshot/log de `mypy analytics.py` sin errores.

**Criterio de aceptación:** `mypy --strict` corre sin errores ni warnings. Tipos consistentes y precisos.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `from typing import List` es un alias obsoleto (mypy no avisa por defecto) | Python 3.9+ usa lowercase: `list[int]` en vez de `List[int]`. **Fix**: actualiza imports + sintaxis. |
| `Optional[int] = 0` confunde | `Optional[int]` admite `None`. Si tu default es `0`, no necesitas Optional. **Fix**: `x: int = 0` (no admite None) vs `x: int | None = None` (admite None). |
| mypy se queja "Cannot find module 'libreria'" | Lib sin type stubs publicados. **Fix**: `pip install types-libreria` si existe (PEP 561), o `[tool.mypy] ignore_missing_imports = true` en pyproject. |
| Anoté pero mypy no encuentra errores | mypy no se llamó. **Fix**: `mypy archivo.py`. No es automático — debe estar en CI o pre-commit. |
| `reveal_type(x)` no existe en runtime | Para mypy no hace falta importarlo, pero al ejecutar sin import lanza `NameError`. **Fix**: quítalo, o impórtalo con `from typing import reveal_type` (3.11+). |

## ❓ Preguntas frecuentes

**❓ ¿Tipo hints son obligatorios?**

**No** — Python no los verifica. Pero son fuertemente recomendados en: APIs públicas (funciones que importan otros), librerías, código compartido. En notebooks exploratorios, casi nunca aportan.

**❓ ¿Slow my code los type hints?**

**No** — son metadata, no impactan runtime. `from __future__ import annotations` además las hace lazy (strings, evaluadas solo si introspeccionas).

**❓ ¿mypy en CI: estricto o permisivo?**

Empieza permisivo (sin `--strict`), arregla lo obvio, luego activa `--strict` gradualmente. Si arrancas estricto en un repo viejo, te ahogas en errores y termina ignorado.

**❓ ¿Y si no sé qué tipo poner?**

`Any` (de `typing`) es válido — desactiva el check para ese caso. Mejor que mentir con un tipo incorrecto. Convención: comentario `# TODO: tipo correcto` para revisión futura.

**❓ ¿Pydantic vs dataclass + type hints?**

**dataclass + hints**: tipos solo a nivel mypy, no en runtime. **Pydantic**: valida en runtime (parsing de JSON con coerción y errores legibles). Para input externo (API, config) → Pydantic. Para internal record → dataclass.

## 🔗 Referencias

- Ramalho, *Fluent Python* 2e — cap. 8.
- [`typing` docs](https://docs.python.org/3.12/library/typing.html)
- [mypy docs](https://mypy.readthedocs.io/)
- [PEP 484 — Type Hints](https://peps.python.org/pep-0484/)
- [PEP 604 — `X | Y` syntax](https://peps.python.org/pep-0604/)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-013-type-hints-y-mypy-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-013-type-hints-y-mypy-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 014 — NumPy: tipos, creación, atributos](../014-numpy-tipos-creacion-atributos/README.md)
