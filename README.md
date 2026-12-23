# Packing 16 and 29 regular octahedra into smaller cubes

**Rodrigo Siboldi · December 2026** · [Packing Center entries 16 and 29](https://erich-friedman.github.io/packing/octincub/) · [Español](README.es.md)

How small can a cube be if it has to hold 29 regular octahedra, each with edge length 1? Each piece can move and rotate. All pieces must stay inside the cube, and their interiors must be disjoint.

This project improved two previously listed cube side lengths. Erich Friedman's Packing Center credited both configurations to Rodrigo Siboldi in December 2026.

| 16 octahedra | 29 octahedra |
|:---:|:---:|
| ![Packing of 16 octahedra](16.gif) | ![Packing of 29 octahedra](29.gif) |
| Previous listing 2.46211+ | Previous listing 2.85384+ |
| **Verified side < 2.46186975** | **Verified side < 2.84991226** |
| 120 pairs checked | 406 pairs checked |

These are upper bounds. The smallest possible cube for each case remains a separate question.

## Reproduce the verification

Run the following command with Python 3.9 or newer. No packages or network access are required.

```sh
python verificar_octaedros.py
```

The script checks every edge and diagonal, finds a separating plane for each of the 526 pairs across the two cases, and bounds the cube side from the coordinate ranges. All comparisons use exact integers or fractions.

## From search to verification

The project used Claude to implement and run a numerical search in C++ and Python. It explored positions and rotations, penalized overlap, and refined promising configurations using successive linear programming. A separate verifier developed with OpenAI Codex checks the resulting geometry independently of the search code.

The main challenge is that a small numerical error can hide a collision. For verification, the distances between centers were increased by factors of 1.00000001 and 1.00000020 for 16 and 29 pieces respectively. The verifier embeds integer coordinates and quaternions that encode these adjusted configurations. It checks the bounds **after** the adjustment.

[coordinates.txt](coordinates.txt) contains rounded vertex coordinates for visualization. The script uses its embedded data for the exact checks. This repository reproduces the verification of the two results. It does not rerun the optimization.
