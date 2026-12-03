# Datos y datasets

No hay una licencia única para todos los datos.

## Incluidos en el repositorio

Los seis archivos de `datasets/` son sintéticos, creados para el programa, y no representan
personas ni organizaciones reales. Licencia MIT con atribución
([diccionario](datasets/README.md)).

## Externos: se descargan, no se redistribuyen

Las clases usan datasets que cada alumno obtiene del proveedor al ejecutar el código, por ejemplo
MNIST, California Housing, `credit-g` y Adult (vía scikit-learn u OpenML), los ejemplos de seaborn
(`tips`, `penguins`, `titanic`, `flights`, `diamonds`), IMDB y SQuAD (vía `datasets`), MovieLens y
Natural Earth.

**Este proyecto no declara su licencia ni la ha auditado una por una.** Antes de redistribuirlos o
usarlos comercialmente, verificá los términos en la fuente original. Si no están claros, no los
redistribuyas.

## Datos personales

No se publican identificadores, direcciones, teléfonos, correos privados ni credenciales
(`tests/test_no_personal_data.py` revisa los correos en clases y cuadernos).
