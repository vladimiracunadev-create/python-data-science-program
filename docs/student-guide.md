# 🚀 Student Guide

Guía base para estudiantes que usan el programa por primera vez. Este documento no reemplaza la clase: ordena expectativas, reduce ansiedad y explica como aprovechar el material sin depender de copiar pasos.

## 🧭 1. Qué es este programa

Este programa mezcla cuatro cosas:

- clases modulares de Python y Data Science;
- notebooks con ejercicios guiados;
- datasets para practicar;
- una ruta pública de apoyo para revisar recursos y recordatorios.

La meta no es memorizar comandos. La meta es que puedas leer un problema, probar una idea, interpretar un resultado y explicar lo que hiciste.

## 📚 2. Cómo se aprende aqui

```mermaid
flowchart LR
    A["Mirar el objetivo"] --> B["Seguir el ejemplo guiado"]
    B --> C["Practicar con apoyo"]
    C --> D["Probar una variacion"]
    D --> E["Explicar el resultado"]
```

Cada clase tiene una lógica simple:

1. entender para que sirve la herramienta;
2. ver un ejemplo corto;
3. practicar paso a paso;
4. corregir errores;
5. sacar una conclusion.

Si solo copias código, avanzas poco. Si modificas, preguntas y justificas, avanzas de verdad.

## 🧰 3. Qué necesitas antes de empezar

### 📋 Minimo técnico

- Python 3.12 o 3.13 y [uv](https://docs.astral.sh/uv/);
- navegador moderno;
- acceso para instalar dependencias al menos una vez;
- ganas de equivocarte y corregir sin bloquearte.

### 🌿 Preparación del entorno

#### Windows

```powershell
uv sync
uv run jupyter notebook
```

#### Linux / macOS

```bash
uv sync
uv run jupyter notebook
```

Si trabajas desde el laboratorio local del repo, el docente puede indicarte abrir `http://127.0.0.1:8000`.

## 🗺 4. Ruta recomendada para usar el material

| Paso | Qué haces | Para qué sirve |
|---|---|---|
| 1 | leer el `README.md` de la clase, empezando por la Explicación paso a paso (los términos están en el [glosario](glosario/README.md)) | entender objetivo, contexto y entregable |
| 2 | abrir el notebook correspondiente | seguir la ruta de práctica |
| 3 | ejecutar celda por celda | ver cambios pequenos y no perder el hilo |
| 4 | resolver ejercicios antes de mirar soluciones | construir autonomia |
| 5 | escribir una conclusion breve | transformar código en aprendizaje |

## ✅ 5. Reglas de trabajo que te ayudan

- trabaja una idea a la vez;
- cambia valores pequenos y mira que ocurre;
- anota dudas concretas, no solo "no me funciona";
- guarda tus avances antes de experimentar de más;
- si algo te sale, intenta explicarlo con tus palabras.

## 💡 6. Cómo usar tecnología a tu favor

Este programa no se posiciona contra una tecnología puntual. Puedes usar buscadores, videos, asistentes de IA, documentación o notas externas. Lo importante es como las usas.

### ⚖️ Regla operativa

1. piensa primero que deberia pasar;
2. consulta la herramienta;
3. verifica si la respuesta sirve para tu objetivo;
4. adapta el resultado;
5. explica por que lo dejaste asi.

### ✅ Senales de buen uso

- usas la tecnología para destrabarte, no para apagar tu criterio;
- cambias el código recibido y entiendes la diferencia;
- puedes explicar una línea clave;
- detectas cuando una respuesta se pasa de complejidad para la clase.

### 🚫 Senales de mal uso

- pegas código sin leerlo;
- no sabes de donde salen las columnas, variables o gráficos;
- la respuesta usa conceptos que aun no viste y no puedes justificar;
- si cambia el ejercicio, te quedas sin punto de partida.

## 👥 7. Qué se espera de ti en clase

| Se espera | No se espera |
|---|---|
| participar aunque no tengas todo resuelto | saber programar perfecto desde el dia uno |
| preguntar con contexto | esconder errores por verguenza |
| intentar antes de pedir la solución completa | acertar siempre al primer intento |
| corregir y volver a probar | trabajar en silencio sin mostrar bloqueos |

## ❓ 🆘 8. Cómo pedir ayuda de forma útil

Cuando te bloquees, intenta decir:

- que estabas intentando hacer;
- que línea o paso te genero el problema;
- que mensaje de error viste;
- que probaste antes de pedir apoyo.

Eso ayuda a que la clase avance contigo y no por encima tuyo.

## 🧯 9. Problemas frecuentes y salida rápida

| Problema | Revision rápida |
|---|---|
| no abre el notebook | revisar entorno virtual y dependencias |
| un archivo no se encuentra | confirmar carpeta actual y nombre del archivo |
| aparece un error raro en Python | leer la ultima línea del mensaje con calma |
| un gráfico no sale como esperabas | revisar columnas, tipos de datos y orden del código |
| no entiendes una solución | volver al objetivo y pedir que la expliquen por bloques |

También puedes usar:

```bash
python examples/validate_program.py
```

## 📈 10. Cómo se verá tu progreso

Vas bien cuando puedes:

- leer un CSV y revisar sus primeras filas;
- filtrar o agrupar datos sin perderte;
- construir un gráfico simple;
- explicar un hallazgo en lenguaje claro;
- corregir un error pequeno con cada vez menos ayuda.

## 📱 11. Si usas el portal del alumno

El enlace oficial esperado para estudiantes es:

`https://vladimiracunadev-create.github.io/python-data-science-program/`

Ese portal sirve para:

- revisar la ruta del programa;
- encontrar recursos base;
- entender normas de trabajo;
- seguir una versión ligera desde celular.

El portal no reemplaza el laboratorio ni los notebooks. Es la entrada ordenada al curso.

## 📌 12. Regla final

Tu objetivo no es "hacer que corra". Tu objetivo es entender que pregunta respondiste, con que datos trabajaste y que significa el resultado.

## 🔗 13. Documentos relacionados

- [metodología-docente.md](metodologia-docente.md)
- [instructor-guide.md](instructor-guide.md)
- [plan-evaluación.md](plan-evaluacion.md)
- [herramientas-pedagogicas-de-aula.md](herramientas-pedagogicas-de-aula.md)
- [portal-estudiante-y-app-móvil.md](portal-estudiante-y-app-movil.md)
