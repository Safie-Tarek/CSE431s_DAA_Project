# Task 4: Point Coloring (Iterative Improvement)

## Problem

Color each distinct point black (`B`) or white (`W`) so that on every
horizontal or vertical line containing points, the two color counts are equal
or differ by one.

## Algorithm

Model every horizontal and vertical line as a vertex and every point as an edge
between its row and its column. Orient the edge row -> column for `B` and
column -> row for `W`. With `d(v) = outgoing - incoming`, a line is balanced
exactly when `|d(v)| <= 1`.

1. **Start** with a greedy coloring: give each point the color that moves its
   row and column imbalances toward zero.
2. **Improve** while some vertex `v` has `|d(v)| >= 2` (say `d(v) >= 2`):
   BFS along outgoing edges from `v` to a vertex `w` with `d(w) <= -1`, then
   flip the color of every point on that path. Only the endpoints change:
   `d(v)` drops by 2 and `d(w)` rises by 2.

Why it always works:

* **A target exists.** The set `R` reachable from `v` has no outgoing edges, so
  the `d` values inside `R` sum to minus the number of edges entering `R`,
  which is `<= 0`. Since `d(v) >= 2`, some vertex of `R` has `d <= -1`.
* **It makes progress.** `sum(d^2)` drops by at least 4 per step, so the loop
  terminates.
* **It never creates new problems.** After the step `d(w) + 2 <= 1`, so `w` is
  never newly unbalanced. When `d(v) <= -2` the same argument runs on incoming
  edges.

`colorPoints(n, points)` returns a list of `"B"`/`"W"` in input order. It raises
`ValueError` if `n` is invalid or differs from the number of points, or if a
point is malformed, unhashable, or repeated.

## Run

```text
python main.py
python -m unittest discover -s tests -v
```

Tests (with an independent checker that does not use `main.py`) cover the
pictured example, empty and single-point inputs, long rows and columns,
disconnected groups, every subset of a 3x3 and of a 4x4 grid, 3000 random
sets, non-integer and negative coordinates, a 60k-point input, and invalid
arguments.

## Complexity

Each improvement step is one BFS, `O(n)` in the worst case, and the number of
steps is bounded by the initial `sum(d^2) / 4`. The greedy start keeps that
small: about 470k random points are colored in under a second. The worst-case
bound is therefore `O(n * sum(d^2))`, not linear, but it was not approached on
any input tried. Memory is `O(n)`.
