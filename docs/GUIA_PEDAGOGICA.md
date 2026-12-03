# Estándar pedagógico de las clases

Modelo de referencia: la
[clase 070](../classes/parte-1-machine-learning-clasico/070-gradient-descent-batch-stochastic-mini-batch/README.md).

## Qué se agrega

Una sección `## 🧠 Explicación paso a paso`, justo antes de `## 📖 Definiciones`.
No se borra ni se reescribe el resto de la clase. Contenido, en este orden:

1. `### Antes de empezar`: tabla de vocabulario y recorrido de la lección.
2. El problema que resuelve y la intuición (una analogía concreta).
3. El mecanismo paso a paso, con un ejemplo numérico pequeño que se pueda seguir a mano.
4. Código comentado y ejecutable, que explique por qué se hace cada cosa.
5. Cómo diagnosticar problemas, cuándo usarlo y cuándo no, y puente a la clase siguiente.
6. `### Practicá antes de los ejercicios`: 4 preguntas con sus respuestas.
7. `### Ideas para llevarte`: 4 o 5 puntos.

Referencia de tamaño: entre 900 y 1.600 palabras. La profundidad importa más que el largo.

## Reglas

- Mismo registro que el resto del curso (español, voseo).
- Toda cifra que aparezca en el texto sale de ejecutar el código. Nada inventado.
- Los bloques `python` de la sección se ejecutan en orden, en un mismo espacio de nombres,
  sin red, sin descargas y en pocos segundos. Datos sintéticos o incluidos en scikit-learn.
- Si una librería no está instalada o requiere GPU, red o un servicio, el bloque se marca
  `text` en vez de `python`, y el texto no afirma salidas que no se ejecutaron.
- Si algo del contenido existente es inexacto, se informa; no se corrige en silencio.

## Diagramas SVG

- Entre 2 y 3 por clase, en `img/` junto al README, con texto alternativo descriptivo.
- Solo donde aclaren algo. Los que muestran datos se calculan con código.
- Se generan desde un script en `scripts/svg/`, reutilizando las funciones de
  `scripts/generate_class_svgs.py` (`text`, `line`, `poly`, `dot`, `rect`, `box`, `arrow`, `save`).
- Ancho 720. Solo atributos de presentación: sin CSS, `<marker>` ni `<foreignObject>`
  (la app de escritorio usa el renderizador SVG de Qt). Fondo blanco.
- Ningún texto debe salirse de su caja ni solaparse.

## Verificación

```bash
python scripts/check_lessons.py classes/parte-1-machine-learning-clasico/071-regresion-polinomial
```
