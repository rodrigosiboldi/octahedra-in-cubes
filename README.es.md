# Cómo acomodar 16 y 29 octaedros en cubos más pequeños

**Rodrigo Siboldi · Diciembre de 2026** · [Casos 16 y 29 en el Packing Center](https://erich-friedman.github.io/packing/octincub/) · [English](README.md)

¿Cuánto se puede achicar un cubo que contiene 29 octaedros regulares de arista 1? Cada pieza puede girar y desplazarse. Todas tienen que quedar adentro y ninguna puede invadir el interior de otra.

El proyecto mejoró dos marcas de la tabla de Erich Friedman, que en diciembre de 2026 atribuyó ambas configuraciones a Rodrigo Siboldi.

| 16 octaedros | 29 octaedros |
|:---:|:---:|
| ![Configuración de 16 octaedros](16.gif) | ![Configuración de 29 octaedros](29.gif) |
| Marca anterior 2,46211+ | Marca anterior 2,85384+ |
| **Lado verificado < 2,46186975** | **Lado verificado < 2,84991226** |
| 120 pares comprobados | 406 pares comprobados |

Cada resultado da una cota superior. Demostrar cuál es el cubo más pequeño posible sigue siendo otra pregunta.

## Cómo comprobar los resultados

Con Python 3.9 o posterior, sin instalar dependencias y sin acceso a internet, ejecutá

```sh
python verificar_octaedros.py
```

El programa comprueba las aristas y diagonales, encuentra un plano que separa cada uno de los 526 pares entre los dos casos y calcula cuánto espacio ocupan las piezas en los tres ejes. Usa números enteros y fracciones para hacer comparaciones exactas.

## Cómo se pasó de una búsqueda numérica a una comprobación exacta

El proyecto usó Claude para implementar y ejecutar la búsqueda en C++ y Python. El programa exploró posiciones y orientaciones, penalizó las superposiciones y refinó las mejores configuraciones mediante programación lineal sucesiva. Un verificador independiente desarrollado con OpenAI Codex comprueba la geometría sin depender del código de búsqueda.

Un error de redondeo puede ocultar una colisión. Para evitarlo, se multiplicaron las distancias entre centros por 1,00000001 en el caso de 16 piezas y por 1,00000020 en el de 29. El verificador contiene los centros y las rotaciones codificados con enteros. Las cotas indicadas ya incluyen ese ajuste.

[coordinates.txt](coordinates.txt) contiene los vértices redondeados para visualización. Para las comprobaciones exactas se usan los datos internos del verificador. El repositorio permite repetir la verificación de los resultados sin volver a ejecutar la búsqueda.
