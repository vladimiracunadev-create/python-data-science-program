"""Ejecuta los cuadernos completos y clasifica los fallos, sin modificarlos.

Corre cada cuaderno en una carpeta temporal, con la red bloqueada y sin las
líneas que instalan paquetes o llaman al sistema (``!``, ``%pip``).

Uso:  python scripts/audit_notebooks.py [carpeta-de-clase ...] [--jobs 6]
"""

from __future__ import annotations

import argparse
import os
import re
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError, CellTimeoutError

ROOT = Path(__file__).resolve().parents[1]
BLOCKED_ENV = {
    "HTTP_PROXY": "http://127.0.0.1:9", "HTTPS_PROXY": "http://127.0.0.1:9",
    "NO_PROXY": "localhost,127.0.0.1", "HF_HUB_OFFLINE": "1", "MPLBACKEND": "Agg",
    "PIP_NO_INDEX": "1",
}
NETWORK = re.compile(r"URLError|ConnectionError|ProxyError|ConnectError|RemoteDisconnected|"
                     r"urlopen error|Max retries|10061|OfflineModeIsEnabled", re.I)


def run(folder: Path, timeout: int = 300) -> tuple[str, str, str]:
    """Devuelve (clase, categoría, detalle)."""
    nb = nbformat.read(folder / "notebook.ipynb", as_version=4)
    for cell in nb.cells:
        if cell.cell_type == "code":
            cell.source = "\n".join(
                "pass  # omitido en la auditoría" if re.match(r"\s*(!|%pip|%conda)", line) else line
                for line in cell.source.split("\n"))
    name = folder.name[:3]
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        client = NotebookClient(nb, timeout=timeout, kernel_name="python3", startup_timeout=240,
                                resources={"metadata": {"path": tmp}})
        try:
            client.execute()
        except CellTimeoutError:
            return name, "lento", f"una celda supera {timeout}s"
        except CellExecutionError as exc:
            kind = exc.ename or "Error"
            detail = f"{kind}: {str(exc.evalue)[:160]}"
            if kind in ("ModuleNotFoundError", "ImportError"):
                return name, "falta librería", detail
            if NETWORK.search(f"{kind} {exc.evalue}"):
                return name, "requiere red", detail
            return name, "ERROR", detail
        except Exception as exc:  # noqa: BLE001 - kernel caído u otro fallo
            return name, "ERROR", f"{type(exc).__name__}: {str(exc)[:160]}"
    return name, "ok", ""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("folders", nargs="*", type=Path)
    parser.add_argument("--jobs", type=int, default=6)
    args = parser.parse_args()
    os.environ.update(BLOCKED_ENV)
    folders = [f.resolve() for f in args.folders] or sorted(
        p.parent for p in (ROOT / "classes").glob("parte-*/*/notebook.ipynb"))
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        results = sorted(pool.map(run, folders))
    totals: dict[str, int] = {}
    for name, category, detail in results:
        totals[category] = totals.get(category, 0) + 1
        if category != "ok":
            print(f"{name}\t{category}\t{detail}".encode("ascii", "replace").decode())
    print(totals)
    return 1 if totals.get("ERROR") else 0


if __name__ == "__main__":
    raise SystemExit(main())
