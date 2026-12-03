# Avisos de terceros

Cada componente conserva su licencia. Las versiones son las del entorno donde se verificó.

## Aplicación de escritorio y herramientas (Python)

| Componente | Licencia declarada | Se redistribuye en el binario |
|---|---|---|
| PySide6 / shiboken6 (Qt for Python) 6.11.1 | LGPL-3.0-only, GPL-2.0-only o GPL-3.0-only | Sí |
| Markdown 3.10.2, Flask 3.1.3 | BSD-3-Clause | Según el empaquetado |
| Pygments 2.20.0 | BSD-2-Clause | Sí |
| jupyter_client, ipykernel, nbformat | BSD-3-Clause | Sí |
| NumPy, pandas, SciPy, scikit-learn, matplotlib | BSD o compatible con BSD | Según el empaquetado |
| Pillow | MIT-CMU | Según el empaquetado |
| python-pptx | MIT | No (genera las presentaciones) |
| fpdf2 | LGPL-3.0-only | No (genera los PDF) |
| PyInstaller | GPL-2.0-or-later con excepción para los ejecutables generados | Solo su cargador |

### Qt / PySide6 bajo LGPL

El paquete de Windows distribuye PySide6 y Qt como bibliotecas separadas dentro de la carpeta de la
aplicación, por lo que pueden reemplazarse. Su código fuente está en https://code.qt.io y el texto
de la LGPL-3.0 en https://www.gnu.org/licenses/lgpl-3.0.html.

## Aplicación Android

Expo 51, React 18.2, React Native 0.74.5, React Navigation, AsyncStorage,
react-native-markdown-display, react-native-syntax-highlighter y módulos asociados: MIT según su
`package.json`. Las dependencias transitivas conservan sus propias licencias.

## Obras citadas

El registro [sources/bibliography.json](sources/bibliography.json) lista libros, artículos,
documentación y normas. Figurar allí no transfiere derechos ni autoriza a reproducir la obra.
