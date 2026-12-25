# 24 improvements to published packing records

**Rodrigo Siboldi · 23 December 2026** · [Explore in 3D](https://rodrigosiboldi.com/octahedra.html) · [Español](README.es.md)

I improved **24 existing records in Erich Friedman’s Packing Center**, ten for octahedra and fourteen for tetrahedra. In 22 cases I improved on another contributor’s result. In the other two I beat my own earlier packings of 16 and 29 octahedra.

The challenge is to fit regular solids with unit edges inside the smallest possible cube. For 23 tetrahedra I reduced the listed side length from **1.71487+ to 1.68501+**, a reduction of roughly 5.1% in volume.

| 23 tetrahedra | 29 octahedra |
|:---:|:---:|
| ![23 tetrahedra in a cube](tet-23.gif) | ![29 octahedra in a cube](29.gif) |

## All 24 improvements

The + sign indicates a truncated decimal. The previous values come from the snapshot saved immediately before the second submission. Live tables may change.

| Solid | Count | Previous side | New listed side | Previous contributor |
|---|---:|---:|---:|---|
| Octahedra | 16 | 2.46186+ | √6 = 2.44948+ | Rodrigo Siboldi |
| Octahedra | 17 | 2.47487+ | 2.46503+ | Haowei Lin |
| Octahedra | 18 | 2.48257+ | 2.47976+ | Ríain Walsh |
| Octahedra | 19 | 2.52683+ | 2.52666+ | Ríain Walsh |
| Octahedra | 20 | 2.57792+ | 2.56736+ | Ríain Walsh |
| Octahedra | 21 | 2.58957+ | 2.58673+ | Sam Scott |
| Octahedra | 22 | 2.60591+ | 2.60492+ | Ríain Walsh |
| Octahedra | 28 | 2.75738+ | 2.73414+ | Ríain Walsh |
| Octahedra | 29 | 2.84991+ | 2√2 = 2.82842+ | Rodrigo Siboldi |
| Octahedra | 30 | 2.89186+ | 2.88604+ | Ríain Walsh |
| Tetrahedra | 10 | 1.37141+ | 1.36738+ | Ríain Walsh |
| Tetrahedra | 17 | 1.57225+ | 1.57196+ | Julien Jacquet |
| Tetrahedra | 18 | 1.59767+ | 1.59500+ | Julien Jacquet |
| Tetrahedra | 19 | 1.61825+ | 1.61696+ | Julien Jacquet |
| Tetrahedra | 21 | 1.65364+ | 1.64971+ | Julien Jacquet |
| Tetrahedra | 22 | 1.66899+ | 1.66672+ | Julien Jacquet |
| Tetrahedra | 23 | 1.71487+ | 1.68501+ | Ríain Walsh |
| Tetrahedra | 24 | 1.70138+ | 1.70107+ | Julien Jacquet |
| Tetrahedra | 25 | 1.73112+ | 1.72927+ | Julien Jacquet |
| Tetrahedra | 26 | 1.74808+ | 1.74727+ | Julien Jacquet |
| Tetrahedra | 27 | 1.76990+ | 1.76344+ | Julien Jacquet |
| Tetrahedra | 28 | 1.79383+ | 1.78898+ | Julien Jacquet |
| Tetrahedra | 29 | 1.81298+ | 1.80915+ | Julien Jacquet |
| Tetrahedra | 30 | 1.83153+ | 1.82750+ | Julien Jacquet |

## 164 solutions across six tables

In December 2026 the Packing Center published 64 of my cube packings and 100 planar coverings. Of these 164 solutions, 24 improved existing records and 140 extended the tables. The tables are live, so other people keep improving some of them.

- [30 octahedron packings](https://erich-friedman.github.io/packing/octincub/) · 10 improvements and 20 new entries.
- [34 tetrahedron packings](https://erich-friedman.github.io/packing/tetincub/) · 14 improvements and 20 new entries.
- [Triangles covering a triangle](https://erich-friedman.github.io/packing/tricovtri/) · 20 new entries.
- [Triangles covering a square](https://erich-friedman.github.io/packing/tricosqu/) · 32 new entries.
- [Triangles covering a circle](https://erich-friedman.github.io/packing/tricovcir/) · 31 new entries.
- [Squares covering a circle](https://erich-friedman.github.io/packing/sqcovcir/) · 17 new entries.

For circle coverings, the value in `listed_side` is the radius. The 24-triangle case is listed as trivial and excluded from the count.

## Verify the cube packings

Run this command with Python 3.9 or newer. No external dependencies are required.

```sh
python verify.py
```

The verifier checks edges and diagonals, finds separating planes for all **38,760 pairs** and bounds the occupied space using integers and fractions. [witnesses.json](witnesses.json) contains the centers and rotations for all 64 packings. The [164-entry register](results.csv) distinguishes the listed value from the verified upper bound, which includes a small allowance for center separation. Exact expressions in the table are quoted from Friedman. The checks establish feasibility and the 24 improvements. Global optimality and the planar coverings are outside the scope of this verifier.

## Method and data

I directed the search and verification project with AI tools. I used Claude to implement and run a C++ and Python search with overlap penalties and successive linear programming, and Codex to prepare a separate verifier independent of the search code. This repository reproduces the verification.

Decimal coordinates for visualization · [octahedra](coordinates.txt) · [tetrahedra](tetrahedra.txt) · [triangles](triangles.txt).

The [first submission](https://github.com/rodrigosiboldi/octahedra-in-cubes/tree/0c50c90ad468d4d7ceac8fc83db6eee8707cd35c) and its historical script `verificar_octaedros.py` document the two earlier bounds.
