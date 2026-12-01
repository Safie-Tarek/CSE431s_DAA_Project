# Task 4: Point Coloring

## Problem

Color each distinct point black (`B`) or white (`W`) so that on every
horizontal or vertical line containing points, the two color counts are equal
or differ by one.

## Algorithm

Represent each horizontal line and vertical line as vertices in a bipartite
graph. Each point becomes an edge between its row and column. Connect all
odd-degree vertices to a dummy vertex, making every degree even. An Euler
circuit then exists in each component. Alternating colors along its edges
balances the incident colors at every vertex. Removing the dummy edges can
change that balance by at most one. The colors are returned in the same order
as the input points.

`colorPoints(n, points)` returns a list of `B` and `W` characters. It raises
`ValueError` if `n` is invalid, differs from the number of points, or the point
coordinates are repeated or malformed.

## Run

```text
python main.py
```

The script colors the example grid and reports whether the result satisfies
the constraints. To run the automated tests:

```text
python -m unittest discover -s tests -v
```

Tests cover the pictured example, empty and single-point inputs, large rows
and columns, disconnected point groups, invalid arguments, and every subset
of a 3-by-3 grid (512 point sets).

## Complexity

The graph construction and Euler traversal take `O(n)` time and `O(n)` space
for `n` points.
