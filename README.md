 DetectionObject-Project

Sistema de reconocimiento y clasificación de objetos mediante visión artificial.

Este proyecto permite identificar objetos por su forma y color usando Python, OpenCV y algoritmos de procesamiento de imágenes, realizando además un diagnóstico de su estado (bueno/malo) a través de la comparación de firmas de contorno. Toda la información detectada se almacena automáticamente en un reporte Excel para trazabilidad y control.

## Características principales

- **Identificación de figuras** (rectángulo, cilindro, triángulo, etc.) usando momentos de Hu.
- **Detección de color** para clasificar los objetos.
- **Diagnóstico de estado** (“bueno” o “malo”) mediante comparación de la firma del contorno con una base de datos de referencia.
- **Reporte automático en Excel** con fecha, hora, color, tipo, estado y confiabilidad.
- **Interfaz visual** en tiempo real para overview.

## Tecnologías usadas

- Python 3
- OpenCV
- Numpy
- openpyxl

## Uso básico

1. Captura video en tiempo real y detecta objetos presentes en la escena.
2. Clasifica el objeto por color y forma.
3. Compara la “firma” del objeto con la base de datos para determinar su estado.
4. Muestra el resultado en pantalla y guarda la información en un archivo Excel.
