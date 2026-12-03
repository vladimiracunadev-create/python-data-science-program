# Política de licenciamiento

Este repositorio usa **licencias por capas**: no todo se publica bajo las mismas condiciones.

## Qué licencia tiene cada cosa

| Capa | Dónde está | Licencia |
|---|---|---|
| Software original | `app/`, `app_desktop/`, `mobile/` (sin dependencias), `src/`, `scripts/`, `tests/`, `installer/`, `examples/`, `launcher.py`, `run_program.py`, configuración y workflows | [MIT](LICENSE) |
| Contenido educativo original | `classes/` (README, cuadernos, diagramas SVG, PDF y PPTX), `docs/` (guías, glosario, PDF y presentaciones), `sources/glossary/`, el portal en `site/` | [CC BY-NC-SA 4.0](LICENSE-CONTENT.md) |
| Datos sintéticos propios | `datasets/` | MIT, según [datasets/README.md](datasets/README.md); ver [DATA-LICENSE.md](DATA-LICENSE.md) |
| Datos y modelos externos | Los que las clases descargan; no se redistribuyen aquí | La de cada proveedor |
| Software de terceros | Dependencias y lo empaquetado en los binarios | La de cada proyecto: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) |
| Obras citadas | Libros, artículos, documentación y normas de [sources/bibliography.json](sources/bibliography.json) | Derechos de sus titulares |
| Nombre, icono y marcas | | Fuera de MIT y CC: [TRADEMARKS.md](TRADEMARKS.md) |

Dentro de `classes/`, el código que forma parte de una lección o de un cuaderno es parte del
contenido educativo.

## Qué podés hacer

| Quiero… | Software (MIT) | Contenido (CC BY-NC-SA 4.0) |
|---|---|---|
| Estudiar y usar en lo personal | Sí | Sí |
| Dar una clase sin cobrar por el material | Sí | Sí, con atribución |
| Adaptar y compartir | Sí, conservando el aviso | Sí, con atribución y bajo la misma licencia |
| Uso comercial (cursos pagados, LMS comercial, venta) | Sí | **No** sin [permiso aparte](COMMERCIAL-LICENSING.md) |

## Desde cuándo

Hasta la versión **3.11.0** inclusive, el repositorio se publicó completo bajo MIT. Quien obtuvo
esas versiones conserva los derechos que le daba MIT. El modelo por capas rige para el contenido
publicado desde este cambio.

## Atribución

> "Python Data Science Program", por Vladimir Acuña. CC BY-NC-SA 4.0.
> https://github.com/vladimiracunadev-create/python-data-science-program
> Si lo modificaste: "Modificado por NOMBRE, FECHA".

## Fuentes y material asistido por IA

- Las clases citan sus fuentes; el registro verificable está en [sources/](sources/README.md).
- Citar una obra no transfiere sus derechos a este proyecto ni la pone bajo estas licencias.
- Parte de las explicaciones, diagramas y glosario se redactó con asistencia de IA. No todo está
  verificado contra las fuentes: ante una cifra, un plazo legal o una API, confirmá en la original.

## Precedencia

1. Licencia indicada en el archivo o directorio.
2. Software original: MIT.
3. Contenido educativo original: CC BY-NC-SA 4.0.
4. Datos: [DATA-LICENSE.md](DATA-LICENSE.md).
5. Terceros: su licencia original.
6. Origen o licencia desconocidos: no redistribuir.

> Política operativa; no sustituye asesoría jurídica.
