"""Color points so every occupied row and column is nearly balanced.

Technique: iterative improvement.  Start from a cheap greedy coloring, then
repeatedly repair one unbalanced line by flipping the colors along an
alternating path until no line is unbalanced.
"""

from collections import deque
from typing import Hashable, Sequence


def colorPoints(n: int, points: Sequence[tuple[Hashable, Hashable]]) -> list[str]:
    """Return one ``"B"``/``"W"`` color per point, in input order.

    On every horizontal line (same y) and vertical line (same x) the numbers of
    black and white points differ by at most one.

    Model: every line is a vertex and every point ``(x, y)`` is an edge between
    vertex "row y" and vertex "column x".  Orient an edge row -> column when the
    point is ``B`` and column -> row when it is ``W``.  For a vertex let
    ``d = outgoing - incoming``; a line is balanced exactly when ``|d| <= 1``.

    Improvement step.  Pick a vertex ``v`` with ``|d(v)| >= 2``; say
    ``d(v) >= 2`` (the other sign is symmetric, using incoming edges).  Follow
    outgoing edges from ``v`` (BFS) until reaching a vertex ``w`` with
    ``d(w) <= -1``.  Such a ``w`` always exists: the set ``R`` reachable from
    ``v`` has no outgoing edges, so the ``d`` values in ``R`` sum to
    ``-(edges entering R) <= 0`` while ``d(v) >= 2``.  Reversing the path
    (flipping the color of each of its points) changes only the endpoints:
    ``d(v) -= 2`` and ``d(w) += 2``.  Hence ``sum(d**2)`` falls by at least 4
    per step, so the process terminates, and ``w`` never becomes newly
    unbalanced (``d(w) + 2 <= 1``).
    """
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("n must be a non-negative integer")
    if len(points) != n:
        raise ValueError("n must equal the number of points")

    # ---- validate input and number the lines -------------------------------
    row_id: dict[Hashable, int] = {}
    col_id: dict[Hashable, int] = {}
    edges: list[tuple[int, int]] = []  # (row vertex, column vertex) per point
    seen: set[tuple[Hashable, Hashable]] = set()
    for point in points:
        if not isinstance(point, (tuple, list)) or len(point) != 2:
            raise ValueError("each point must be an (x, y) pair")
        x, y = point
        try:
            key = (x, y)
            hash(key)
        except TypeError as error:
            raise ValueError("point coordinates must be hashable") from error
        if key in seen:
            raise ValueError("points must be distinct")
        seen.add(key)
        edges.append((row_id.setdefault(y, len(row_id)), col_id.setdefault(x, len(col_id))))

    if n == 0:
        return []

    # Vertices 0..R-1 are rows, R..R+C-1 are columns.
    num_rows = len(row_id)
    num_vertices = num_rows + len(col_id)
    adjacency: list[list[tuple[int, int]]] = [[] for _ in range(num_vertices)]
    for index, (r, c) in enumerate(edges):
        c += num_rows
        edges[index] = (r, c)
        adjacency[r].append((index, c))
        adjacency[c].append((index, r))

    # ---- initial coloring: greedy -------------------------------------------
    black = [False] * n  # True = B = oriented row -> column
    d = [0] * num_vertices  # outgoing - incoming
    for index, (r, c) in enumerate(edges):
        if d[r] <= d[c]:  # B raises d[row] and lowers d[col]
            black[index] = True
            d[r] += 1
            d[c] -= 1
        else:
            d[r] -= 1
            d[c] += 1

    def is_out(vertex: int, index: int) -> bool:
        """Whether point ``index`` is oriented away from ``vertex``."""
        return (vertex < num_rows) == black[index]

    # ---- iterative improvement ----------------------------------------------
    pending = [v for v in range(num_vertices) if abs(d[v]) >= 2]
    stamp = [0] * num_vertices  # BFS visit marks, reused via a counter
    parent_edge = [0] * num_vertices
    parent_vertex = [0] * num_vertices
    round_number = 0

    while pending:
        v = pending.pop()
        if abs(d[v]) < 2:
            continue
        sign = 1 if d[v] > 0 else -1  # follow outgoing (+1) or incoming (-1) edges
        round_number += 1
        stamp[v] = round_number
        queue = deque([v])
        target = -1
        while queue and target < 0:
            u = queue.popleft()
            for index, w in adjacency[u]:
                if stamp[w] == round_number or is_out(u, index) != (sign > 0):
                    continue
                stamp[w] = round_number
                parent_edge[w] = index
                parent_vertex[w] = u
                if sign * d[w] <= -1:
                    target = w
                    break
                queue.append(w)
        # The argument in the docstring guarantees a target exists.
        assert target >= 0, "no improving path: invariant violated"

        w = target
        while w != v:
            black[parent_edge[w]] = not black[parent_edge[w]]
            w = parent_vertex[w]
        d[v] -= 2 * sign
        d[target] += 2 * sign
        if abs(d[v]) >= 2:
            pending.append(v)

    return ["B" if b else "W" for b in black]


def is_valid_coloring(points: Sequence[tuple[Hashable, Hashable]], colors: Sequence[str]) -> bool:
    """Return whether ``colors`` is a B/W list that balances every line."""
    if len(points) != len(colors) or any(color not in ("B", "W") for color in colors):
        return False
    balance: dict[tuple[str, Hashable], int] = {}
    for (x, y), color in zip(points, colors):
        step = 1 if color == "B" else -1
        for line in (("row", y), ("col", x)):
            balance[line] = balance.get(line, 0) + step
    return all(abs(value) <= 1 for value in balance.values())


if __name__ == "__main__":
    sample = [(0, 0), (1, 0), (4, 0), (6, 0), (0, 1), (2, 1),
              (3, 1), (5, 1), (1, 2), (3, 2), (5, 2), (6, 2),
              (1, 3), (2, 3), (4, 3)]
    result = colorPoints(len(sample), sample)
    print("Colors:", result)
    print("Valid:", is_valid_coloring(sample, result))
