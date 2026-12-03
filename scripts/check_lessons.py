"""Verifica la sección «Explicación paso a paso» de una o varias clases.

Ejecuta sus bloques ``python``, comprueba que las imágenes existan y que los SVG
sean XML válido y compatibles con el renderizador de Qt.

Uso:  python scripts/check_lessons.py <carpeta-de-clase> [...]
"""

from __future__ import annotations

import contextlib
import io
import re
import sys
import xml.dom.minidom  # nosec B408 - SVG propios del repo
from pathlib import Path

MARK = "## 🧠 Explicación paso a paso"


def check(folder: Path, show_output: bool = True) -> list[str]:
    text = (folder / "README.md").read_text(encoding="utf-8")
    if MARK not in text:
        return ["falta la sección de explicación"]
    section = text.split(MARK, 1)[1].split("\n## 📖", 1)[0]
    errors: list[str] = []
    namespace: dict = {"__name__": "__lesson__"}
    for i, code in enumerate(re.findall(r"^```python\n(.*?)^```", section, re.M | re.S), 1):
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                exec(compile(code, f"bloque {i}", "exec", dont_inherit=True), namespace)  # nosec B102 - ejecuta el codigo de las clases a proposito
        except Exception as exc:  # noqa: BLE001 - se informa cualquier fallo
            errors.append(f"bloque {i}: {type(exc).__name__}: {exc}")
        if show_output:
            print(f"--- salida bloque {i} ---\n{out.getvalue()}")
    images = re.findall(r"!\[([^\]]*)\]\((img/[^)]+)\)", section)
    if len(images) < 2:
        errors.append(f"solo {len(images)} imágenes (mínimo 2)")
    for alt, link in images:
        path = folder / link
        if not alt.strip():
            errors.append(f"{link}: sin texto alternativo")
        if not path.exists():
            errors.append(f"{link}: no existe")
            continue
        svg = path.read_text(encoding="utf-8")
        xml.dom.minidom.parseString(svg)  # nosec B318 - SVG propios del repo
        if re.search(r"<(style|marker|foreignObject)\b", svg):
            errors.append(f"{link}: usa elementos que Qt no soporta")
    return errors


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    failed = 0
    for arg in sys.argv[1:]:
        errors = check(Path(arg))
        failed += bool(errors)
        print(f"{'FALLA' if errors else 'OK'} {Path(arg).name} {'; '.join(errors)}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
