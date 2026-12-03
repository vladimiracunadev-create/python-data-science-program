"""Rasteriza los diagramas de las clases a ``mobile/assets/lessons/`` (Android no lee SVG).

Uso:  python scripts/generate_mobile_images.py   (después de generate_mobile_curriculum.py)
"""

from __future__ import annotations

import shutil

from generate_mobile_curriculum import lesson_key
from lesson_content import IMAGE_RE, ROOT, lesson_section, svg_to_png

OUT = ROOT / "mobile" / "assets" / "lessons"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    wanted: set[str] = set()
    for readme in (ROOT / "classes").glob("parte-*/[0-9]*/README.md"):
        number = int(readme.parent.name[:3])
        for _, link in IMAGE_RE.findall(lesson_section(readme.read_text(encoding="utf-8"))):
            name = lesson_key(number, link) + ".png"
            shutil.copyfile(svg_to_png(readme.parent / link), OUT / name)
            wanted.add(name)
    for old in OUT.glob("*.png"):
        if old.name not in wanted:
            old.unlink()
    print(f"{len(wanted)} imágenes en {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
