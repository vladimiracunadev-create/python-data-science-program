"""SVG de apoyo de los README de las Partes 3, 4 y 5.

Uso:  python scripts/svg/readme_p3_p5.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from generate_class_svgs import SOFT, W, arrow, box, save, text  # noqa: E402

CLASSES = Path(__file__).resolve().parents[2] / "classes"
P3 = CLASSES / "parte-3-estadistica-inferencial" / "img"
P4 = CLASSES / "parte-4-mlops" / "img"
P5 = CLASSES / "parte-5-ingenieria-de-datos" / "img"
BLUE_BG, GREEN_BG, ORANGE_BG = "#ddf4ff", "#dafbe1", "#fff1e5"


def title(s: str) -> str:
    return text(W / 2, 26, s, 16, anchor="middle", bold=True)


def cycle(path: Path, name: str, steps: list[tuple[str, str]], note: str) -> None:
    """Fila de cinco pasos con una flecha de retorno."""
    body = [title(name)]
    for i, (step, sub) in enumerate(steps):
        x = 10 + i * 145
        body += box(x, 50, 120, 55, step, sub, BLUE_BG)
        if i < len(steps) - 1:
            body += arrow(x + 120, 77, x + 145, 77)
    body.append(f'<polyline points="650,105 650,130 70,130" fill="none" stroke="{SOFT}" '
                'stroke-width="1.5"/>')
    body += arrow(70, 130, 70, 105)
    body.append(text(W / 2, 155, note, 12, SOFT, "middle"))
    save(path, 170, name, body)


def decision(path: Path, name: str, rows: list[tuple[str, str, str, str]]) -> None:
    """Filas «situación → herramienta»."""
    body = [title(name)]
    for i, (have, example, tool, classes) in enumerate(rows):
        y = 45 + i * 70
        body += box(40, y, 290, 55, have, example)
        body += arrow(330, y + 27, 390, y + 27)
        body += box(390, y, 290, 55, tool, classes, GREEN_BG)
    save(path, 45 + len(rows) * 70, name, body)


def route(path: Path, name: str, blocks: list[tuple[str, str]]) -> None:
    """Bloques en orden de lectura, de arriba hacia abajo."""
    body = [title(name)]
    fills = (BLUE_BG, ORANGE_BG, GREEN_BG)
    for i, (block, classes) in enumerate(blocks):
        y = 45 + i * 80
        body += box(180, y, 360, 55, f"{i + 1}. {block}", classes, fills[i % 3])
        if i < len(blocks) - 1:
            body += arrow(360, y + 55, 360, y + 80)
    save(path, 35 + len(blocks) * 80, name, body)


def parte_3() -> None:
    cycle(P3 / "ciclo.svg", "De una pregunta a una decisión",
          [("Pregunta", "qué decidir"), ("Diseño", "cuántos y cómo"), ("Datos", "recolectar"),
           ("Estimación", "efecto e intervalo"), ("Decisión", "actuar o no")],
          "El diseño se fija antes de mirar los resultados.")
    decision(P3 / "mapa-metodos.svg", "Qué método mirar primero", [
        ("Comparar promedios", "dos o más grupos", "Test t, ANOVA o rangos", "clases 176, 179, 180"),
        ("Relacionar categorías", "conteos en una tabla", "Chi-cuadrado", "clase 178"),
        ("No hay fórmula cómoda", "mediana, razón, otro", "Bootstrap y permutación", "clases 183-184"),
        ("Puedo asignar al azar", "producto o campaña", "Experimento A/B", "clases 185-187"),
        ("No puedo asignar al azar", "datos observados", "Métodos causales", "clases 188-191"),
        ("Quiero probabilidades", "sobre el parámetro", "Modelo bayesiano", "clases 192-193"),
    ])
    route(P3 / "recorrido.svg", "Recorrido de la Parte 3", [
        ("Azar y pruebas clásicas", "clases 175-181"), ("Incertidumbre", "clases 182-184"),
        ("Experimentos", "clases 185-187"), ("Causalidad", "clases 188-191"),
        ("Enfoque bayesiano", "clases 192-193")])


def parte_4() -> None:
    cycle(P4 / "ciclo.svg", "La vida de un modelo en producción",
          [("Versionar", "datos y modelo"), ("Probar", "datos y modelo"), ("Desplegar", "API o función"),
           ("Vigilar", "drift y errores"), ("Reentrenar", "si hace falta")],
          "El ciclo no termina: lo reentrenado vuelve a versionarse y probarse.")
    decision(P4 / "mapa-problemas.svg", "Qué herramienta mirar según el problema", [
        ("No puedo repetir un resultado", "¿qué datos y parámetros?", "DVC y MLflow", "clases 194-195"),
        ("En producción llega otra cosa", "features distintas", "Feature store", "clase 196"),
        ("Funciona solo en mi equipo", "entorno distinto", "Docker y CI/CD", "clases 197-198"),
        ("Otros deben usar el modelo", "pedidos por red", "API, Kubernetes, serverless", "clases 199-201"),
        ("Se degrada sin avisar", "los datos cambian", "Monitoreo y reentrenamiento", "clases 202-203"),
        ("Cambiarlo da miedo", "riesgo para usuarios", "Shadow y canary", "clase 204"),
    ])
    route(P4 / "recorrido.svg", "Recorrido de la Parte 4", [
        ("Versionado y features", "clases 194-196"), ("Automatizar y empaquetar", "clases 197-199"),
        ("Escalar", "clases 200-201"), ("Operar con seguridad", "clases 202-204"),
        ("Explicar y probar", "clases 205-207")])


def parte_5() -> None:
    cycle(P5 / "ciclo.svg", "El viaje de un dato",
          [("Origen", "apps y archivos"), ("Ingesta", "lotes o eventos"), ("Almacén", "archivos o DW"),
           ("Transformar", "limpiar y unir"), ("Consumo", "informes y ML")],
          "Un orquestador decide cuándo corre cada paso y qué hacer si falla.")
    decision(P5 / "mapa-herramientas.svg", "Qué herramienta mirar primero", [
        ("Varios pasos programados", "con dependencias", "Airflow, Prefect o Dagster", "clases 208-209"),
        ("Cabe en una máquina", "pandas se queda corto", "Polars o DuckDB", "clases 211-212"),
        ("No cabe en una máquina", "hace falta un clúster", "PySpark", "clase 210"),
        ("Los eventos no paran", "respuesta continua", "Kafka o Kinesis", "clase 213"),
        ("Guardar y consultar", "formato y esquema", "Parquet y modelo estrella", "clases 214-215"),
    ])
    route(P5 / "recorrido.svg", "Recorrido de la Parte 5", [
        ("Orquestar", "clases 208-209"), ("Procesar volumen", "clases 210-211"),
        ("Almacenar y transmitir", "clases 212-213"), ("Formatos y modelado", "clases 214-215")])


if __name__ == "__main__":
    parte_3()
    parte_4()
    parte_5()
