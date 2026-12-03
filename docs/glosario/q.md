# Glosario — Q

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-qsa"></a>

## `Q(s,a)`

Cuánto vale hacer `a` en `s` y después seguir una policy.

Es el valor de hacer la acción a en el estado s y después seguir una policy. Permite comparar acciones directamente: si conocés el Q óptimo, elegís la acción de mayor valor sin necesitar el modelo del entorno. Q-learning lo estima a partir de transiciones observadas, guardándolo en una tabla o aproximándolo con una red como en DQN. Usalo sobre todo con acciones discretas.

**Cuidado:** Tomar el máximo sobre estimaciones ruidosas tiende a sobreestimar.

**Clases:** [Clase 163 — Markov Decision Processes](../../classes/parte-2-deep-learning/163-markov-decision-processes/README.md) · [Clase 164 — TD Learning, Q-Learning, Deep Q-Networks](../../classes/parte-2-deep-learning/164-td-learning-q-learning-deep-q-networks/README.md)

**Términos asociados:** [`V(s)`](v.md#t-vs) · [Error TD (`δ`)](e.md#t-errortd) · [ε-greedy](simbolos.md#t-greedy) · [Advantage (`A`)](a.md#t-advantagea)

**Fuentes de la clase 163:**

- Géron, **cap. 18** — *Markov Decision Processes*.
- Sutton & Barto, cap. 3-4.
- Bellman (1957), *Dynamic Programming*.

<a id="t-query"></a>

## `query`

Filtra filas a partir de una condición escrita como texto.

Es el método para quedarte con las filas que cumplen una condición escrita como cadena. Las columnas se nombran directamente y se combinan con operadores lógicos legibles. Devuelve una tabla nueva sin modificar la original. Es útil para filtros con varias condiciones dentro de un encadenamiento de transformaciones. El nombre significa consulta, y recuerda a la cláusula WHERE de SQL en cuanto a seleccionar filas.

**Ejemplo:** Pedir las filas donde la edad supera un valor y la ciudad coincide con otra condición.

**Cuidado:** Los textos dentro de la condición necesitan comillas distintas de las que delimitan la cadena. No confundir con una consulta SQL completa.

**Clases:** [Clase 032 — Pandas: eval y query](../../classes/parte-0-prerrequisitos/032-pandas-eval-y-query/README.md)

**Términos asociados:** [`df.query()`](d.md#t-dfquery) · [Variables locales (`@var`)](v.md#t-variableslocalesvar) · [Máscara booleana](m.md#t-mascarabooleana)

**Contenidos asociados:** `df.query` — sintaxis tipo SQL; `df.eval` — expresiones aritméticas; Variables locales con `@`; `numexpr` para speedup; Trade-off: legibilidad vs introspección IDE

**Fuentes de la clase 032:**

- VanderPlas, **cap. 3** § 3.13.
- [pandas eval/query docs](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/enhancingperf.html)
- [`numexpr` project](https://numexpr.readthedocs.io/)

<a id="t-queryq"></a>

## Query (`Q`)

Vector que representa lo que una posición está buscando.

En atención, cada posición necesita decidir de dónde tomar información. La query es un vector, obtenido con una proyección aprendida, que representa lo que esa posición busca. Se compara con las keys de los elementos mediante productos punto, se escala y se aplica softmax para obtener pesos, con los que se promedian los values. En autoatención, queries, keys y values salen de la misma secuencia.

**Cuidado:** Olvidar dividir por la raíz de la dimensión puede saturar softmax.

**Clases:** [Clase 142 — Mecanismos de atención](../../classes/parte-2-deep-learning/142-mecanismos-de-atencion/README.md)

**Términos asociados:** [Key (`K`)](k.md#t-keyk) · [Value (`V`)](v.md#t-valuev) · [Producto punto](p.md#t-productopunto) · [Softmax](s.md#t-softmax) · [SDPA](s.md#t-sdpa)

**Fuentes de la clase 142:**

- Géron, **cap. 16** — *Attention Mechanisms*.
- Bahdanau, Cho & Bengio (2015), *Neural Machine Translation by Jointly Learning to Align and Translate*, ICLR.
- Luong, Pham & Manning (2015), *Effective Approaches to Attention-based Neural Machine Translation*, EMNLP.
- Vaswani et al. (2017), *Attention Is All You Need*, NeurIPS — paper del Transformer.
