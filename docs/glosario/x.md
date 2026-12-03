# Glosario — X

[Índice](README.md) · [A](a.md) · [B](b.md) · [C](c.md) · [D](d.md) · [E](e.md) · [F](f.md) · [G](g.md) · [H](h.md) · [I](i.md) · [J](j.md) · [K](k.md) · [L](l.md) · [M](m.md) · [N](n.md) · [O](o.md) · [P](p.md) · [Q](q.md) · [R](r.md) · [S](s.md) · [Símbolos](simbolos.md) · [T](t.md) · [U](u.md) · [V](v.md) · [W](w.md) · [X](x.md) · [Y](y.md) · [Z](z.md)

<a id="t-xscrosssection"></a>

## `xs` (cross-section)

Slice por un valor en un nivel: `df.xs(2024, level='año')`. Más limpio que indexar con tuplas parciales.

Extrae una rebanada transversal: fija un valor en un nivel del índice jerárquico y devuelve todo lo que corresponde a él. Evita escribir tuplas con huecos o slices especiales cuando el nivel buscado no es el primero. Por defecto elimina el nivel usado en la selección, aunque podés conservarlo con drop_level en falso. Es una herramienta de lectura. Resulta cómoda para explorar un corte puntual de datos jerárquicos.

**Ejemplo:** Pedir con xs un año concreto devuelve los valores de todos los países para ese año.

**Cuidado:** No sirve para asignar valores; para modificar usá loc.

**Clases:** [Clase 026 — Pandas: MultiIndex](../../classes/parte-0-prerrequisitos/026-pandas-multiindex/README.md)

**Términos asociados:** [`MultiIndex`](m.md#t-multiindex) · [Nivel (level)](n.md#t-nivellevel) · [`.loc[fila, col]`](simbolos.md#t-locfilacol)

**Contenidos asociados:** MultiIndex: motivación; Construcción: tuples, arrays, from_product; Indexación: tuple selector; `stack` / `unstack` — pivot rápido; groupby + multiindex resultado; Cuándo aplanar

**Fuentes de la clase 026:**

- VanderPlas, **cap. 3** § 3.6.
- [pandas MultiIndex user guide](https://pandas.pydata.org/pandas-docs/version/3.0/user_guide/advanced.html)
