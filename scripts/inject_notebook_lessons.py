"""Copia la explicación paso a paso de cada README al ``notebook.ipynb``.

Las celdas quedan marcadas con ``metadata.lesson`` para poder regenerarlas sin
duplicar. Van después de la portada; una celda final borra las variables que
crearon para no contaminar los ejemplos originales del cuaderno.

Uso:  python scripts/inject_notebook_lessons.py
"""

from __future__ import annotations

import ast
import hashlib
import json
import re

from lesson_content import IMAGE_RE, RAW_BASE, ROOT, lesson_section

CLEAN_HEADER = "# Fin de la explicación: se liberan sus variables antes de los ejemplos."


def split_cells(section: str) -> list[tuple[str, str]]:
    """Parte la sección en celdas: markdown por ``###`` y código ``python``."""
    cells: list[tuple[str, str]] = []
    buffer: list[str] = []
    code: list[str] | None = None
    fenced = False

    def flush() -> None:
        text = "\n".join(buffer).strip()
        if text:
            cells.append(("markdown", text))
        buffer.clear()

    for line in section.split("\n"):
        if code is not None:
            if line.startswith("```"):
                cells.append(("code", "\n".join(code).rstrip()))
                code = None
            else:
                code.append(line)
            continue
        if not fenced and line.strip() == "```python":
            flush()
            code = []
            continue
        if line.startswith("```"):
            fenced = not fenced
        elif line.startswith("### ") and not fenced:
            flush()
        buffer.append(line)
    flush()
    return cells


def defined_names(sources: list[str]) -> list[str]:
    names: set[str] = set()
    for source in sources:
        try:
            tree = ast.parse(source)
        except SyntaxError:
            continue  # p. ej. ``await`` de nivel superior
        stack = list(tree.body)
        while stack:
            node = stack.pop()
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                names.add(node.name)
                continue
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                names.update((a.asname or a.name.split(".")[0]) for a in node.names)
            elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
                names.add(node.id)
            if not isinstance(node, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
                stack.extend(ast.iter_child_nodes(node))
    return sorted(n for n in names if n != "*" and not n.startswith("__"))


def make_cell(kind: str, source: str, key: str) -> dict:
    cell = {"cell_type": kind, "id": hashlib.sha1(key.encode(), usedforsecurity=False).hexdigest()[:12],
            "metadata": {"lesson": True}, "source": source.splitlines(keepends=True)}
    if kind == "code":
        cell.update(execution_count=None, outputs=[])
    return cell


def main() -> None:
    changed = 0
    for readme in sorted((ROOT / "classes").glob("parte-*/*/README.md")):
        folder = readme.parent
        section = lesson_section(readme.read_text(encoding="utf-8"))
        path = folder / "notebook.ipynb"
        if not section or not path.exists():
            continue
        base = RAW_BASE + folder.relative_to(ROOT).as_posix() + "/"
        section = IMAGE_RE.sub(lambda m: f"![{m[1]}]({base}{m[2]})", section)
        # Los enlaces relativos del README siguen apuntando a su carpeta.
        section = re.sub(r"\]\((\.\.?/[^)]+)\)",
                         lambda m: "](" + base.replace("raw.githubusercontent.com", "github.com")
                         .replace("/main/", "/blob/main/") + m[1] + ")", section)
        pieces = split_cells(section)
        # Jupyter ya tiene un bucle de eventos: ahí se usa ``await`` de nivel superior.
        pieces = [(k, s.replace("asyncio.run(", "await (") if k == "code" else s) for k, s in pieces]
        names = defined_names([s for k, s in pieces if k == "code"])
        if names:
            pieces.append(("code", f"{CLEAN_HEADER}\nfor _nombre in {names!r}:\n"
                                   "    globals().pop(_nombre, None)"))
        new = [make_cell(k, s, f"{folder.name}:{i}") for i, (k, s) in enumerate(pieces)]

        raw = path.read_bytes().decode("utf-8")
        newline = "\r\n" if "\r\n" in raw else "\n"
        nb = json.loads(raw)
        cells = [c for c in nb["cells"] if not c.get("metadata", {}).get("lesson")]
        at = 1 if cells and cells[0]["cell_type"] == "markdown" else 0
        nb["cells"] = cells[:at] + new + cells[at:]
        text = json.dumps(nb, ensure_ascii=False, indent=1) + "\n"
        text = text.replace("\n", newline)
        if text != raw:
            path.write_bytes(text.encode("utf-8"))
            changed += 1
    print(f"cuadernos actualizados: {changed}")


if __name__ == "__main__":
    main()
