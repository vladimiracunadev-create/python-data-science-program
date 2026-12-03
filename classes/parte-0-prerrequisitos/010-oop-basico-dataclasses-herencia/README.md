# Clase 010 — OOP básico, dataclasses, herencia

> Parte: **0 — Prerrequisitos** · Fuente: Ramalho, *Fluent Python* 2e — caps. 5 (Data Class Builders) y 14 (Inheritance) · *Python Tutorial* cap. 9.
> ⏱️ Duración estimada: **90 min**.
> 🎚️ **Nivel:** Básico

---

## 🎯 Objetivo

Que el alumno escriba clases cuando aportan (no por hábito Java), use `@dataclass` para records sin boilerplate, entienda herencia con criterio (preferir composición), y conozca los métodos dunder más usados (`__repr__`, `__eq__`, `__lt__`, `__len__`).

## 📚 Resultados de aprendizaje

Al finalizar la clase, el alumno podrá:

1. **Definir clases** con `__init__`, atributos de instancia y métodos.
2. **Usar `@dataclass`** para records inmutables/mutables sin escribir `__init__`/`__repr__`/`__eq__`.
3. **Heredar** y sobreescribir métodos con `super()`.
4. **Implementar dunders esenciales**: `__repr__`, `__str__`, `__eq__`, `__lt__`, `__len__`, `__iter__`.
5. **Decidir** entre clase, dataclass o NamedTuple según el caso.

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Clase mínima: `__init__` + atributos + métodos | El bloque básico. |
| 2 | `@dataclass(frozen=True)` | Records inmutables sin boilerplate. |
| 3 | Herencia + `super()` | Reutilizar implementación de la clase base. |
| 4 | Composición > herencia | "Has-a" generalmente mejor que "is-a". |
| 5 | Métodos dunder | Integran tu clase con `len()`, `==`, `repr()`, `sorted()`. |
| 6 | `dataclass` vs `NamedTuple` vs `TypedDict` | Elegir según necesidad de mutabilidad/comportamiento. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Clase | El molde que describe qué datos y acciones tiene un tipo de objeto. |
| Instancia | Un objeto concreto creado con ese molde. |
| Atributo | Un dato guardado en el objeto (`alumno.nombre`). |
| Método | Una función que pertenece a la clase (`alumno.promedio()`). |
| Herencia | Una clase que parte de otra y cambia o agrega cosas. |

**Recorrido de la lección:** el problema → clase e instancia → métodos especiales → dataclass → herencia → composición → diagnóstico y práctica.

### 1. El problema

Tenés el nombre de cada alumno en una lista y sus notas en otra. Si ordenás una y te olvidás de la otra, Ana queda con las notas de Beto. Una clase **junta los datos que van juntos** con las operaciones que tienen sentido sobre ellos.

Pensá en un formulario en blanco: es la clase. Cada formulario completado es una instancia. Todos tienen los mismos casilleros, pero distintos contenidos.

### 2. Clase e instancia

![Una clase como molde y dos instancias con sus propios datos](img/clase-instancias.svg)

```python
class Alumno:
    def __init__(self, nombre, notas):   # se ejecuta al crear el objeto
        self.nombre = nombre             # self es "este objeto"
        self.notas = notas

    def promedio(self):
        return sum(self.notas) / len(self.notas)

ana = Alumno("Ana", [6, 7, 5])
beto = Alumno("Beto", [4, 5])
print(ana.promedio(), beto.promedio())   # 6.0 4.5
```

A mano: el promedio de Ana es `(6 + 7 + 5) / 3 = 6.0`. Cuando escribís `ana.promedio()`, Python llama al método pasando `ana` como `self`. Por eso el método tiene un parámetro aunque la llamada no pase ninguno.

### 3. Métodos especiales (dunder)

Si imprimís `ana`, vas a ver algo como `<Alumno object at 0x...>`. Y dos alumnos con los mismos datos no son "iguales" para `==`. Los métodos con doble guion bajo le enseñan a Python cómo comportarse.

```python
class Punto:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):                       # cómo se muestra
        return f"Punto({self.x}, {self.y})"

    def __eq__(self, otro):                   # qué significa ==
        if not isinstance(otro, Punto):
            return NotImplemented
        return (self.x, self.y) == (otro.x, otro.y)

print(Punto(1, 2), Punto(1, 2) == Punto(1, 2))   # Punto(1, 2) True
```

No los llamás vos: Python llama a `__repr__` al mostrar el objeto y a `__eq__` al compararlo.

### 4. `@dataclass`: menos código repetido

Para clases que sobre todo guardan datos, `@dataclass` escribe `__init__`, `__repr__` y `__eq__` a partir de las anotaciones (los `nombre: tipo`, que vas a ver en la clase 013).

```python
from dataclasses import FrozenInstanceError, dataclass, field

@dataclass
class Estudiante:
    nombre: str
    notas: list[float] = field(default_factory=list)   # lista nueva por objeto

    def promedio(self) -> float:
        return sum(self.notas) / len(self.notas) if self.notas else 0.0

curso = [Estudiante("Ana", [6, 7, 5]), Estudiante("Beto", [4, 5])]
print(sorted(curso, key=Estudiante.promedio))      # Beto primero

@dataclass(frozen=True)
class Vector:
    x: float
    y: float

try:
    Vector(1, 2).x = 10
except FrozenInstanceError as error:
    print("inmutable:", error)
```

`default_factory=list` significa "creá una lista nueva cada vez". Escribir `= []` haría que todos compartieran la misma, y `dataclass` lo rechaza. `frozen=True` impide reasignar atributos: útil para configuraciones que no deberían cambiar por accidente.

### 5. Herencia

Una subclase recibe lo de la clase base y puede reemplazar métodos. `super()` permite reutilizar la versión original.

![Herencia como relación es un y composición como relación tiene un](img/herencia-composicion.svg)

```python
class Modelo:
    def __init__(self, nombre):
        self.nombre = nombre

    def predecir(self, x):
        raise NotImplementedError

    def describir(self):
        return f"{self.nombre}: {self.predecir(10)}"

class Constante(Modelo):
    def predecir(self, x):
        return 5

class Doble(Modelo):
    def __init__(self):
        super().__init__("doble")      # inicializa lo heredado

    def predecir(self, x):
        return 2 * x

for modelo in [Constante("constante"), Doble()]:
    print(modelo.describir())          # constante: 5 / doble: 20
```

El bucle no pregunta de qué clase es cada objeto: llama a `describir` y cada uno responde a su manera. Eso es **polimorfismo**, la idea que permite cambiar un modelo por otro en scikit-learn usando los mismos `fit` y `predict`.

### 6. Composición

Si la relación es "tiene un", guardá el objeto como atributo en vez de heredar.

```python
class Escalador:
    def aplicar(self, x):
        return x / 10

class Pipeline:
    def __init__(self, escalador, modelo):
        self.escalador = escalador     # el pipeline TIENE un escalador
        self.modelo = modelo

    def predecir(self, x):
        return self.modelo.predecir(self.escalador.aplicar(x))

print(Pipeline(Escalador(), Doble()).predecir(50))   # 10.0
```

A mano: `50 / 10 = 5` y el doble es `10`. Podés cambiar el escalador sin tocar el modelo.

### 7. Diagnóstico, cuándo usarlo y qué sigue

- **`takes 0 positional arguments but 1 was given`:** revisá si olvidaste `self`.
- **Cambiar un objeto cambia otro:** probablemente hay una lista definida en el cuerpo de la clase y compartida.
- **`AttributeError` en una subclase:** revisá que llames a `super().__init__`.
- **Usá una clase** cuando datos y comportamiento viajan juntos. Para un cálculo suelto, alcanza una función.
- **Cadenas largas de herencia** son difíciles de seguir: probá composición.

En la **clase 011** vas a usar objetos `Path`: una clase de la biblioteca estándar con atributos, métodos y el operador `/` definido por un método especial.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Qué es `self` en `beto.promedio()`?
2. ¿Cuánto da `Estudiante("Cata").promedio()`?
3. `Coche` y `Motor`: ¿herencia o composición?
4. ¿Qué devuelve `Doble().describir()`?

**Respuestas**

1. El objeto `beto`.
2. `0.0`, porque la lista está vacía.
3. Composición: un coche tiene un motor.
4. `"doble: 20"`.

### Ideas para llevarte

- La clase es el molde; cada instancia tiene sus datos.
- `self` es el objeto sobre el que se llamó el método.
- `@dataclass` ahorra código en clases de datos.
- Heredá para "es un"; componé para "tiene un".
- No toda solución necesita una clase.

## 📖 Definiciones y características

**Clase / instancia**
: Una **clase** es una plantilla (`class Punto:`); una **instancia** es un objeto concreto (`p = Punto(3, 4)`). `__init__` se llama al crear la instancia. `self` es la convención para referirse a la instancia dentro de los métodos.

**Método dunder ("magic method")**
: Método con doble underscore (`__init__`, `__repr__`, `__eq__`, `__lt__`, `__len__`, `__iter__`, `__add__`). Python los invoca implícitamente con sintaxis especial (`len(obj)` → `obj.__len__()`).

**`@dataclass`**
: Decorador que genera `__init__`, `__repr__`, `__eq__` automáticamente desde las anotaciones de tipo de la clase. Reduce boilerplate. Con `frozen=True` la hace inmutable y hashable.

**Herencia**
: `class B(A)` — B hereda atributos y métodos de A; puede sobreescribirlos. `super()` invoca al método de la clase padre. Múltiple herencia existe pero se complica (MRO).

**Composición**
: "B *tiene un* A" (atributo) en vez de "B *es un* A" (herencia). Generalmente preferible: menos acoplamiento, sin problemas de herencia múltiple/diamante.

**Polimorfismo**
: Distintas clases responden al mismo método con comportamiento distinto (`Animal.hablar()` → 'guau' o 'miau' según la subclase). Permite tratar instancias heterogéneas uniformemente.

**NamedTuple vs dataclass vs TypedDict**
: **NamedTuple**: tupla con nombres, inmutable, hashable si sus valores lo son; admite métodos. **dataclass**: clase con boilerplate auto, mutable por default (mejor con métodos). **TypedDict**: dict con esquema (estructural, no nominal).

## 📂 Dataset / recursos

Sintético: lista de objetos `Punto` y `Estudiante`. Sin descarga.

## 🧪 Ejercicios

**1.** **Clase Punto.** Define `Punto(x, y)` con `__repr__`, `__eq__`, distancia al origen y `__add__` para sumar puntos.

**2.** **Dataclass Estudiante.** `@dataclass` con `nombre`, `notas: list[float]`, método `promedio()`. Crea 3 instancias, ordena por promedio.

**3.** **Frozen Vector.** `@dataclass(frozen=True)` para un vector 2D inmutable. Intenta modificar un atributo y observa la excepción.

**4.** **Herencia.** `Animal` con `hablar()` → `'genérico'`. `Perro(Animal)` que sobreescribe a `'guau'`. `Gato(Animal)` a `'miau'`.

**5.** **Composición.** `Coche` que tiene un `Motor` (composición) en vez de heredar de `Motor`. Justifica por qué.

## 📝 Homework verificable

Notebook con: (a) `Punto` con 4 dunders y tests; (b) `@dataclass Estudiante` con sort por promedio; (c) `@dataclass(frozen=True) Vector` que demuestra inmutabilidad lanzando excepción; (d) jerarquía `Animal → Perro/Gato` con polimorfismo (lista mixta llamando `hablar()`).

**Criterio de aceptación:** Las 4 clases pasan tests; `frozen=True` lanza `FrozenInstanceError` al asignar.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Olvidé `self` en un método y el error es confuso | Cualquier método de instancia recibe `self` automáticamente. Sin él, Python lo confunde con otra cosa. **Fix**: siempre `def metodo(self, ...)`. |
| `@dataclass` con field mutable default rompe | `@dataclass class X: items: list = []` lanza `ValueError: mutable default ...`. **Fix**: `items: list = field(default_factory=list)`. |
| `__eq__` definido pero `__hash__` rompe | Definir `__eq__` sin `__hash__` hace la clase no-hashable automáticamente. **Fix**: define ambos, o usa `@dataclass(frozen=True)` (lo hace por ti). |
| `super().__init__(...)` olvidado en subclase | Atributos del padre quedan sin inicializar. **Fix**: si la subclase override `__init__`, llama `super().__init__(...)` explícitamente. |
| Modifico atributo y otra instancia también cambió | Asignaste un mutable como class attribute, no instance: `class X: items = []` — todas las instancias comparten esa lista. **Fix**: inicializa en `__init__` (`self.items = []`). |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo necesito OOP en data science?**

Menos de lo que crees. Para análisis exploratorio, funciones + dicts/dataclasses bastan. Necesitas clases cuando hay: estado mutable complejo (modelos sklearn), polimorfismo (varios algoritmos misma interfaz), o frameworks que lo exigen (PyTorch nn.Module).

**❓ ¿`@dataclass` o NamedTuple o pydantic?**

NamedTuple: record inmutable simple, sin validación. dataclass: record con métodos opcionales. **pydantic** (no en stdlib): cuando además quieres validación de tipos en runtime, parsing desde JSON, etc. (lo verás en MLOps).

**❓ ¿Composición > herencia siempre?**

Como regla. Usa herencia solo cuando *is-a* sea genuino (`PerroLabrador` is-a `Perro` is-a `Animal`). Para *has-a* (`Coche` tiene un `Motor`), composición. Para reutilizar comportamiento sin jerarquía, considera mixins o protocols.

**❓ ¿`property` y getters/setters Java-style?**

En Python no escribes `getNombre()/setNombre()`. Usa atributo público (`self.nombre = ...`). Si después necesitas lógica, conviertes a `@property` sin cambiar el caller. Es la magia.

**❓ ¿Cuándo `__slots__`?**

Optimización: define los atributos permitidos y ahorra memoria (~50%) al no usar `__dict__` por instancia. Útil solo en clases con millones de instancias. Costo: limita la herencia múltiple y el dinamismo.

## 🔗 Referencias

- Ramalho, *Fluent Python* 2e — caps. 5, 11, 14.
- [`dataclasses` docs](https://docs.python.org/3.12/library/dataclasses.html)
- [Python Tutorial — Classes](https://docs.python.org/3.12/tutorial/classes.html)

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-010-oop-basico-dataclasses-herencia-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-010-oop-basico-dataclasses-herencia-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 011 — pathlib, lectura y escritura de archivos](../011-pathlib-lectura-y-escritura-de-archivos/README.md)
