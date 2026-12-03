# Parte 6 — Sistemas de Recomendación

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏮️ Parte anterior](../parte-5-ingenieria-de-datos/README.md) · [⏭️ Parte siguiente](../parte-7-etica-fairness-privacidad/README.md)

**7 clases** · ~2–3 semanas · ✅ **completada (junio 2026)**

**Fuente principal:** Aggarwal *Recommender Systems: The Textbook* (Springer, 2016) + Koren/Bell/Volinsky 2009 (matrix factorization) + Hu/Koren/Volinsky 2008 (implicit feedback) + Burke 2002 (hybrids) + docs LightFM/Implicit/Surprise.

---

## 🎯 ¿De qué trata esta parte?

Una unidad especializada en una de las aplicaciones de ML con más impacto comercial directo: **recomendar el siguiente producto, video, canción o contenido**. Cubre los dos enfoques clásicos (filtrado colaborativo y content-based), su unión en sistemas **híbridos**, y la matemática detrás (factorización de matrices: SVD, ALS).

También cubre las **métricas correctas** (MAP@k, NDCG, recall@k — no accuracy) y el problema del **cold-start** (usuarios o items nuevos sin historial), que es donde mueren la mayoría de los recomendadores en su primer mes en producción. Termina con un tour por las librerías que se usan en la práctica (LightFM, Implicit, Surprise).

## 🧩 Problemas que resuelve

- Construir un recomendador user-based o item-based desde una matriz usuario-item dispersa.
- Aplicar factorización de matrices (SVD / ALS) para llegar a recomendaciones escalables.
- Combinar señales colaborativas y de contenido en un recomendador híbrido.
- Evaluar un recomendador con la métrica correcta (no con accuracy ni RMSE de rating).
- Mitigar el cold-start con estrategias basadas en contenido o popularidad.

## 🎓 Resultados de aprendizaje

Al finalizar esta parte, el estudiante podrá:

- Entrenar y evaluar un recomendador end-to-end con LightFM o Implicit sobre un dataset real (MovieLens o similar).
- Reportar la calidad del recomendador con MAP@k y NDCG, no con accuracy.
- Diseñar una estrategia explícita para usuarios y items nuevos.

## 🧭 Antes de empezar

**¿Qué es esto, en una frase?** Un sistema de recomendación ordena opciones para cada persona y le muestra primero las que probablemente le interesen.

Pensá en un servicio de películas. Tiene miles de títulos y cada usuario vio unos pocos. A partir de lo que vio cada quien, y de cómo es cada película, hay que elegir diez para mostrar. La parte responde tres preguntas: **de dónde sale la señal de gusto**, **cómo saber si la lista es buena** y **qué hacer cuando no hay historial**.

**Vocabulario mínimo**

| Término | Significado | En el ejemplo |
|---|---|---|
| Usuario | Quien recibe la recomendación | Una persona suscrita |
| Ítem | Lo que se recomienda | Una película |
| Interacción | Rastro de la relación entre ambos | La vio o le puso nota |
| Feedback explícito / implícito | Opinión declarada / conducta observada | Estrellas / reproducciones |
| Matriz usuario-ítem | Tabla de usuarios por ítems, casi toda vacía | Quién vio qué |
| Top-k | Los `k` primeros de la lista ordenada | Las 10 sugeridas |
| Cold-start | Falta de historial | Usuario recién registrado |

**Qué conviene traer:** Python, NumPy y pandas ([Parte 0](../parte-0-prerrequisitos/README.md)), y la idea de entrenar, validar y elegir una métrica ([Parte 1](../parte-1-machine-learning-clasico/README.md)).

### El ciclo de un recomendador

![Ciclo: interacciones, modelo, lista top-k y evaluación](img/ciclo.svg)

El sistema influye en sus propios datos: solo se puede reaccionar a lo que se mostró.

### Qué enfoque mirar primero

![Mapa de decisión entre colaborativo, contenido, híbrido y arranque en frío](img/mapa-enfoques.svg)

La elección depende más de qué datos hay que de cuál algoritmo está de moda.

## 🗺️ Recorrido clase por clase

![Los bloques de la Parte 6 y sus clases](img/recorrido.svg)

Los bloques están en orden de dependencia. En cada clase se indica **qué pregunta responde**.

### Bloque 1 · Aprender de las interacciones

La idea central del filtrado colaborativo: el comportamiento de muchos ayuda a elegir para uno, sin saber de qué trata cada ítem.

| Clase | Qué vas a entender |
|---|---|
| [**216** Filtrado colaborativo](216-filtrado-colaborativo-user-based-e-item-based/README.md) | ¿Quién se parece a quién? Calcula similitudes entre usuarios o entre ítems y recomienda a partir de los vecinos. |
| [**217** Factorización de matrices](217-factorizacion-de-matrices-svd-als/README.md) | ¿Y si la tabla está casi vacía y es enorme? Resume cada usuario e ítem en pocos números (factores) con SVD o ALS. |

### Bloque 2 · Usar el contenido y combinar

Cuando las interacciones no alcanzan, las características de cada ítem aportan otra señal.

| Clase | Qué vas a entender |
|---|---|
| [**218** Basado en contenido](218-content-based-filtering/README.md) | ¿Qué se parece a lo que ya te gustó? Representa cada ítem por sus atributos o texto y arma un perfil del usuario. |
| [**219** Híbridos](219-recomendadores-hibridos/README.md) | ¿Cómo juntar ambas señales? Sumar puntajes, alternar según el caso o aprender un modelo único. |

### Bloque 3 · Medir y arrancar en frío

Una lista se juzga por qué pone arriba. También hay que decidir qué mostrar cuando no se sabe nada.

| Clase | Qué vas a entender |
|---|---|
| [**220** Métricas de ranking](220-metricas-map-k-ndcg-recall-k/README.md) | ¿Es buena la lista? Recall@k, precision@k, MAP@k y NDCG@k, con una separación de datos que no mire el futuro. |
| [**221** Cold-start](221-cold-start-problem/README.md) | ¿Qué hago con usuarios o ítems nuevos? Popularidad corregida, preguntas iniciales, contenido y exploración. |

### Bloque 4 · Herramientas

Con los conceptos claros, se elige librería en lugar de reimplementar todo.

| Clase | Qué vas a entender |
|---|---|
| [**222** Librerías](222-librerias-lightfm-implicit-surprise/README.md) | ¿Cuál uso? Compara Surprise, Implicit y LightFM, entre otras, según el tipo de feedback, la escala y las columnas disponibles. |

### Cómo saber que podés avanzar

- Distinguís feedback explícito de implícito y explicás por qué una celda vacía no significa rechazo.
- Explicás la diferencia entre filtrado colaborativo, contenido e híbrido, y cuándo usar cada uno.
- Calculás recall@k y NDCG@k a mano en una lista corta.
- Comparás tu modelo contra recomendar lo más popular.
- Decís qué ve un usuario nuevo y cómo entra un ítem nuevo.

## 📚 Índice de clases (7)

- [216 — Filtrado colaborativo user-based e item-based](216-filtrado-colaborativo-user-based-e-item-based/README.md)
- [217 — Factorización de matrices: SVD, ALS](217-factorizacion-de-matrices-svd-als/README.md)
- [218 — Content-based filtering](218-content-based-filtering/README.md)
- [219 — Recomendadores híbridos](219-recomendadores-hibridos/README.md)
- [220 — Métricas: MAP@k, NDCG, recall@k](220-metricas-map-k-ndcg-recall-k/README.md)
- [221 — Cold-start problem](221-cold-start-problem/README.md)
- [222 — Librerías: LightFM, Implicit, Surprise](222-librerias-lightfm-implicit-surprise/README.md)

## 📥 Material descargable — parte completa

Materiales consolidados con TODAS las clases de esta parte (útiles para revisar offline o imprimir el bloque entero):

- 📄 [Guía PDF — parte completa](../../docs/pdfs/parts/parte-6-sistemas-de-recomendacion-completa.pdf) — todas las clases concatenadas con headings demoteados.
- 🎞️ [Presentación PPTX — parte completa](../../docs/presentaciones/parts/parte-6-sistemas-de-recomendacion-completa.pptx) — portada + TOC + slides de cada clase.

---

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏮️ Parte anterior](../parte-5-ingenieria-de-datos/README.md) · [⏭️ Parte siguiente](../parte-7-etica-fairness-privacidad/README.md)
