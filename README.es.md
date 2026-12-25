# 24 mejoras de récords de empaquetamiento

**Rodrigo Siboldi · 23 de diciembre de 2026** · [Explorar en 3D](https://rodrigosiboldi.com/octaedros.html) · [English](README.md)

Mejoré **24 marcas que ya figuraban en el Packing Center de Erich Friedman**. Diez corresponden a octaedros y catorce a tetraedros. En 22 casos superé marcas de otros autores y en dos, las que yo mismo había publicado para 16 y 29 octaedros.

El desafío es acomodar piezas de arista 1 en el cubo más chico posible. Por ejemplo, con 23 tetraedros reduje el lado publicado de **1,71487+ a 1,68501+**. Eso equivale a cerca de un 5,1 % menos de volumen.

| 23 tetraedros | 29 octaedros |
|:---:|:---:|
| ![23 tetraedros en un cubo](tet-23.gif) | ![29 octaedros en un cubo](29.gif) |

## Las 24 mejoras

El signo + indica que la tabla corta los decimales. La comparación usa la captura de datos guardada justo antes del segundo envío. Las tablas en vivo pueden cambiar.

| Piezas | Cantidad | Lado anterior | Nuevo lado en la tabla | Autor anterior |
|---|---:|---:|---:|---|
| Octaedros | 16 | 2,46186+ | √6 = 2,44948+ | Rodrigo Siboldi |
| Octaedros | 17 | 2,47487+ | 2,46503+ | Haowei Lin |
| Octaedros | 18 | 2,48257+ | 2,47976+ | Ríain Walsh |
| Octaedros | 19 | 2,52683+ | 2,52666+ | Ríain Walsh |
| Octaedros | 20 | 2,57792+ | 2,56736+ | Ríain Walsh |
| Octaedros | 21 | 2,58957+ | 2,58673+ | Sam Scott |
| Octaedros | 22 | 2,60591+ | 2,60492+ | Ríain Walsh |
| Octaedros | 28 | 2,75738+ | 2,73414+ | Ríain Walsh |
| Octaedros | 29 | 2,84991+ | 2√2 = 2,82842+ | Rodrigo Siboldi |
| Octaedros | 30 | 2,89186+ | 2,88604+ | Ríain Walsh |
| Tetraedros | 10 | 1,37141+ | 1,36738+ | Ríain Walsh |
| Tetraedros | 17 | 1,57225+ | 1,57196+ | Julien Jacquet |
| Tetraedros | 18 | 1,59767+ | 1,59500+ | Julien Jacquet |
| Tetraedros | 19 | 1,61825+ | 1,61696+ | Julien Jacquet |
| Tetraedros | 21 | 1,65364+ | 1,64971+ | Julien Jacquet |
| Tetraedros | 22 | 1,66899+ | 1,66672+ | Julien Jacquet |
| Tetraedros | 23 | 1,71487+ | 1,68501+ | Ríain Walsh |
| Tetraedros | 24 | 1,70138+ | 1,70107+ | Julien Jacquet |
| Tetraedros | 25 | 1,73112+ | 1,72927+ | Julien Jacquet |
| Tetraedros | 26 | 1,74808+ | 1,74727+ | Julien Jacquet |
| Tetraedros | 27 | 1,76990+ | 1,76344+ | Julien Jacquet |
| Tetraedros | 28 | 1,79383+ | 1,78898+ | Julien Jacquet |
| Tetraedros | 29 | 1,81298+ | 1,80915+ | Julien Jacquet |
| Tetraedros | 30 | 1,83153+ | 1,82750+ | Julien Jacquet |

## 164 soluciones en seis tablas

En diciembre de 2026 el Packing Center publicó 64 empaquetamientos míos en cubos y 100 coberturas planas. De esas 164 soluciones, 24 mejoraron récords y 140 ampliaron las tablas. Las tablas siguen abiertas y otras personas continúan mejorando algunas.

- [30 empaquetamientos de octaedros](https://erich-friedman.github.io/packing/octincub/) · 10 mejoras y 20 entradas nuevas.
- [34 empaquetamientos de tetraedros](https://erich-friedman.github.io/packing/tetincub/) · 14 mejoras y 20 entradas nuevas.
- [Triángulos sobre un triángulo](https://erich-friedman.github.io/packing/tricovtri/) · 20 entradas nuevas.
- [Triángulos sobre un cuadrado](https://erich-friedman.github.io/packing/tricosqu/) · 32 entradas nuevas.
- [Triángulos sobre un círculo](https://erich-friedman.github.io/packing/tricovcir/) · 31 entradas nuevas.
- [Cuadrados sobre un círculo](https://erich-friedman.github.io/packing/sqcovcir/) · 17 entradas nuevas.

En las coberturas de círculos, la columna `listed_side` indica el radio. El caso de 24 triángulos figura como trivial y queda fuera del recuento.

## Cómo verificar los cubos

Con Python 3.9 o posterior, sin dependencias externas, ejecutá

```sh
python verify.py
```

El programa comprueba las aristas y diagonales, separa los **38.760 pares de piezas** mediante planos y mide el espacio ocupado. Usa enteros y fracciones. Los 64 casos y sus rotaciones están en [witnesses.json](witnesses.json). El [registro de las 164 entradas](results.csv) distingue la cifra de Friedman de la cota superior verificada, que incluye un pequeño margen entre centros. Las expresiones exactas que figuran en la tabla proceden de Friedman. La prueba comprueba que las piezas caben y que los 24 lados mejoran las marcas anteriores. No establece el mínimo global ni verifica las coberturas planas.

## Método y datos

Dirigí el proyecto de búsqueda y comprobación con herramientas de IA. Usé Claude para implementar y ejecutar la búsqueda en C++ y Python, con penalizaciones por solapamiento y refinamiento por programación lineal sucesiva. Usé Codex para preparar un verificador independiente del código de búsqueda. Este repositorio permite repetir la comprobación.

Coordenadas decimales para visualización · [octaedros](coordinates.txt) · [tetraedros](tetrahedra.txt) · [triángulos](triangles.txt).

El [primer envío](https://github.com/rodrigosiboldi/octahedra-in-cubes/tree/0c50c90ad468d4d7ceac8fc83db6eee8707cd35c) y su programa histórico `verificar_octaedros.py` documentan las primeras dos marcas.
