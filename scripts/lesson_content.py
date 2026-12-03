"""Acceso común a la sección «Explicación paso a paso» y a sus diagramas.

Lo usan los generadores de cuadernos, PDF, PPTX y Android para que todos
publiquen el mismo contenido que el README de la clase.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARK = "## 🧠 Explicación paso a paso"
RAW_BASE = ("https://raw.githubusercontent.com/vladimiracunadev-create/"
            "python-data-science-program/main/")
PNG_CACHE = ROOT / "build" / "svgpng"
IMAGE_RE = re.compile(r"!\[([^\]]*)\]\((img/[^)\s]+\.svg)\)")

_APP = None


def lesson_section(readme_text: str) -> str:
    """Devuelve la sección completa (con su título) o ``""`` si no existe."""
    text = readme_text.replace("\r\n", "\n")
    if MARK not in text:
        return ""
    body = text.split(MARK, 1)[1].split("\n## 📖", 1)[0]
    return (MARK + body).strip()


def svg_to_png(svg: Path, width: int = 1080) -> Path:
    """Rasteriza un SVG con Qt (paleta reducida para que pese poco)."""
    global _APP
    out = PNG_CACHE / svg.resolve().relative_to(ROOT).with_suffix(".png")
    if out.exists() and out.stat().st_mtime >= svg.stat().st_mtime:
        return out
    from PIL import Image
    from PySide6.QtGui import QColor, QGuiApplication, QImage, QPainter
    from PySide6.QtSvg import QSvgRenderer

    _APP = QGuiApplication.instance() or QGuiApplication([])
    renderer = QSvgRenderer(str(svg))
    size = renderer.defaultSize()
    image = QImage(width, round(width * size.height() / size.width()), QImage.Format.Format_RGB32)
    image.fill(QColor("white"))
    painter = QPainter(image)
    renderer.render(painter)
    painter.end()
    out.parent.mkdir(parents=True, exist_ok=True)
    image.save(str(out))
    with Image.open(out) as raw:
        raw.convert("RGB").quantize(colors=96).save(out, optimize=True)
    return out
