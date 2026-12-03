"""Genera ``docs/glosario/`` desde «Definiciones» y «Antes de empezar» de las clases.

Fuente única: los README. No se redacta nada nuevo: cada entrada es la
definición que ya da la clase, con enlace a todas las clases que la usan.

Uso:  python scripts/generate_glossary.py
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

from lesson_content import ROOT


def sort_key(term: str) -> str:
    plain = unicodedata.normalize("NFD", term.replace("`", "").lower())
    return "".join(c for c in plain if unicodedata.category(c) != "Mn").lstrip("_([{\"'«¿")


def definitions(text: str) -> list[tuple[str, str]]:
    """Pares (término, definición) de las dos fuentes que usa cada clase."""
    found: list[tuple[str, str]] = []
    if "## 📖" in text:
        block = text.split("## 📖", 1)[1].split("\n## ", 1)[0]
        lines = block.split("\n")
        for i, line in enumerate(lines[:-1]):
            term = re.match(r"^\*\*(.+?)\*\*\s*$", line.strip())
            if not term or not lines[i + 1].lstrip().startswith(":"):
                continue
            body = [lines[i + 1].lstrip()[1:].strip()]
            for extra in lines[i + 2:]:
                if not extra.strip() or extra.startswith("**"):
                    break
                body.append(extra.strip().lstrip(":").strip())
            found.append((term[1], " ".join(body)))
    if "### Antes de empezar" in text:
        block = text.split("### Antes de empezar", 1)[1].split("\n### ", 1)[0]
        rows = [r for r in block.split("\n") if r.startswith("|")]
        for row in rows[2:]:
            cells = [c.strip() for c in row.strip().strip("|").split(" | ")]
            if len(cells) >= 2 and cells[0] and cells[1]:
                found.append((cells[0].strip("* "), cells[1]))
    return found


DATA = ROOT / "sources" / "glossary"
OUT_DIR = ROOT / "docs" / "glosario"


def class_info(readme) -> dict:
    """Título, temas y fuentes de una clase."""
    text = readme.read_text(encoding="utf-8").replace("\r\n", "\n")

    def section(emoji: str) -> list[str]:
        if f"## {emoji}" not in text:
            return []
        return text.split(f"## {emoji}", 1)[1].split("\n## ", 1)[0].split("\n")

    title = re.search(r"^# (.+)$", text, re.M)[1]
    topics = [c[1].strip() for c in
              (r.strip().strip("|").split(" | ") for r in section("🗺️") if r.startswith("|"))
              if len(c) > 1 and c[0].strip().isdigit()]
    refs = [r[2:].strip() for r in section("🔗") if r.startswith("- ")]
    return {"title": title, "topics": topics, "refs": refs, "text": text,
            "path": readme.relative_to(ROOT).as_posix()}


def collect() -> tuple[dict, dict]:
    entries: dict[str, dict] = {}
    classes: dict[str, dict] = {}
    for readme in sorted((ROOT / "classes").glob("parte-*/[0-9]*/README.md"),
                         key=lambda p: p.parent.name):
        number = readme.parent.name[:3]
        classes[number] = info = class_info(readme)
        for term, body in definitions(info["text"]):
            body = re.sub(r"\[([^\]]+)\]\((?!https?:)[^)]+\)", r"\1", body)
            key = re.sub(r"[^a-z0-9]+", "", sort_key(term)) or term
            entry = entries.setdefault(key, {"term": term, "body": body, "classes": []})
            if number not in entry["classes"]:
                entry["classes"].append(number)
    return entries, classes


def load_explanations() -> dict:
    merged: dict = {}
    for path in sorted(DATA.glob("*.json")):
        merged.update(json.loads(path.read_text(encoding="utf-8")))
    return merged


def letter_of(term: str) -> str:
    first = sort_key(term)[:1]
    return first if "a" <= first <= "z" else "simbolos"


def relative(markdown: str, class_path: str) -> str:
    """Reescribe enlaces relativos de una clase para que sirvan desde el glosario."""
    base = "../../" + class_path.rsplit("/", 1)[0] + "/"
    return re.sub(r"\]\((?!https?:|#)([^)]+)\)", lambda m: f"]({base}{m[1]})", markdown)


def export(folder: Path) -> None:
    """Listas de trabajo por parte, para redactar las explicaciones."""
    entries, classes = collect()
    groups: dict[str, list] = {}
    for key, e in entries.items():
        part = classes[e["classes"][0]]["path"].split("/")[1]
        groups.setdefault(part, []).append(
            {"key": key, "term": e["term"], "definition": e["body"],
             "classes": [classes[n]["path"] for n in e["classes"]]})
    folder.mkdir(parents=True, exist_ok=True)
    for part, items in groups.items():
        (folder / f"{part}.json").write_text(
            json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
        print(part, len(items))


def main() -> None:
    if len(sys.argv) > 2 and sys.argv[1] == "--export":
        export(Path(sys.argv[2]))
        return
    entries, classes = collect()
    deep = load_explanations()
    letters: dict[str, list] = {}
    for key, e in sorted(entries.items(), key=lambda kv: sort_key(kv[1]["term"])):
        letters.setdefault(letter_of(e["term"]), []).append((key, e))
    anchor = {key: f"t-{key}" for key in entries}
    page = {key: letter_of(e["term"]) for key, e in entries.items()}
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    nav = " · ".join(f"[{'Símbolos' if x == 'simbolos' else x.upper()}]({x}.md)"
                     for x in sorted(letters))
    for letter, items in letters.items():
        title = "Símbolos" if letter == "simbolos" else letter.upper()
        out = [f"# Glosario — {title}", "", f"[Índice](README.md) · {nav}", ""]
        for key, e in items:
            extra = deep.get(key, {})
            out += [f'<a id="{anchor[key]}"></a>', "", f"## {e['term']}", "",
                    relative(e["body"], classes[e["classes"][0]]["path"]), ""]
            if extra.get("explicacion"):
                out += [extra["explicacion"].strip(), ""]
            if extra.get("ejemplo"):
                out += [f"**Ejemplo:** {extra['ejemplo'].strip()}", ""]
            if extra.get("cuidado"):
                out += [f"**Cuidado:** {extra['cuidado'].strip()}", ""]
            out += ["**Clases:** " + " · ".join(
                f"[{classes[n]['title']}](../../{classes[n]['path']})" for n in e["classes"]), ""]
            related = [k for k in extra.get("relacionados", []) if k in entries and k != key]
            if related:
                out += ["**Términos asociados:** " + " · ".join(
                    f"[{entries[k]['term']}]({page[k]}.md#{anchor[k]})" for k in related), ""]
            first = classes[e["classes"][0]]
            if first["topics"]:
                out += ["**Contenidos asociados:** " + "; ".join(first["topics"]), ""]
            if first["refs"]:
                out += [f"**Fuentes de la clase {e['classes'][0]}:**", ""]
                out += [f"- {relative(r, first['path'])}" for r in first["refs"]] + [""]
        (OUT_DIR / f"{letter}.md").write_text("\n".join(out), encoding="utf-8")

    index = ["# 📖 Glosario del programa", "",
             f"**{len(entries)} términos** de las 232 clases, con explicación, clases, "
             "términos y contenidos asociados y las fuentes de la clase que los presenta.", "",
             "Las fuentes son las referencias de esa clase: sirven para profundizar y no "
             "garantizan que cada frase salga textualmente de ellas.", "",
             "Generado con `python scripts/generate_glossary.py`: no editar a mano.", "", nav, ""]
    for letter in sorted(letters):
        index += [f"## {'Símbolos' if letter == 'simbolos' else letter.upper()}", "",
                  " · ".join(f"[{e['term']}]({letter}.md#{anchor[k]})"
                             for k, e in letters[letter]), ""]
    (OUT_DIR / "README.md").write_text("\n".join(index), encoding="utf-8")
    done = sum(1 for k in entries if deep.get(k, {}).get("explicacion"))
    print(f"{len(entries)} términos, {done} con explicación, {len(letters)} páginas")


if __name__ == "__main__":
    main()
