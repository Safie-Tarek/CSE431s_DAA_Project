"""Color points so every occupied row and column is nearly balanced."""

from collections import defaultdict
from typing import Hashable, Sequence


def colorPoints(n: int, points: Sequence[tuple[Hashable, Hashable]]) -> list[str]:
    """Return one ``B``/``W`` color per point with discrepancy at most one.

    Each point is an edge between its horizontal-line vertex and vertical-line
    vertex. We add dummy edges between all odd-degree vertices, then find an
    Euler circuit and alternate colors along it. Removing dummy edges leaves
    every original vertex with color counts differing by at most one.
    """
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("n must be a non-negative integer")
    if len(points) != n:
        raise ValueError("n must equal the number of points")

    normalized: list[tuple[Hashable, Hashable]] = []
    seen_points = set()
    for point in points:
        if not isinstance(point, (tuple, list)) or len(point) != 2:
            raise ValueError("each point must be an (x, y) pair")
        x, y = point
        try:
            key = (x, y)
            hash(key)
        except TypeError as error:
            raise ValueError("point coordinates must be hashable") from error
        if key in seen_points:
            raise ValueError("points must be distinct")
        seen_points.add(key)
        normalized.append((x, y))

    if not normalized:
        return []

    # Vertices are tagged so equal x and y values remain different line nodes.
    row_vertex = lambda y: ("row", y)
    col_vertex = lambda x: ("col", x)
    adjacency: dict[tuple[str, Hashable] | tuple[str, int], list[tuple[tuple[str, Hashable] | tuple[str, int], int]]] = defaultdict(list)
    edges: list[tuple[tuple[str, Hashable], tuple[str, Hashable]] | None] = []
    degree = defaultdict(int)

    for index, (x, y) in enumerate(normalized):
        u, v = row_vertex(y), col_vertex(x)
        edges.append((u, v))
        adjacency[u].append((v, index))
        adjacency[v].append((u, index))
        degree[u] += 1
        degree[v] += 1

    odd_vertices = [vertex for vertex, value in degree.items() if value % 2]
    dummy = ("dummy", 0)
    for offset, vertex in enumerate(odd_vertices):
        edge_id = n + offset
        edges.append(None)
        adjacency[vertex].append((dummy, edge_id))
        adjacency[dummy].append((vertex, edge_id))

    # Hierholzer's algorithm gives an edge order for an Euler circuit.
    used = [False] * len(edges)
    cursor = defaultdict(int)
    circuit: list[int] = []
    # If dummy edges are present, start that Euler circuit at the dummy node.
    # An odd-length circuit can fail to alternate across its closing seam;
    # placing the seam at the dummy keeps that possible imbalance off real lines.
    starts = ([dummy] if dummy in adjacency else []) + [
        vertex for vertex in adjacency if vertex != dummy
    ]
    for start in starts:
        while cursor[start] < len(adjacency[start]):
            if used[adjacency[start][cursor[start]][1]]:
                cursor[start] += 1
                continue
            stack: list[tuple[tuple[str, Hashable] | tuple[str, int], int | None]] = [(start, None)]
            local_edges: list[int] = []
            while stack:
                vertex, incoming = stack[-1]
                while cursor[vertex] < len(adjacency[vertex]) and used[adjacency[vertex][cursor[vertex]][1]]:
                    cursor[vertex] += 1
                if cursor[vertex] == len(adjacency[vertex]):
                    stack.pop()
                    if incoming is not None:
                        local_edges.append(incoming)
                else:
                    neighbor, edge_id = adjacency[vertex][cursor[vertex]]
                    cursor[vertex] += 1
                    if not used[edge_id]:
                        used[edge_id] = True
                        stack.append((neighbor, edge_id))
            circuit.extend(reversed(local_edges))

    colors = [""] * n
    for position, edge_id in enumerate(circuit):
        if edge_id < n:
            colors[edge_id] = "B" if position % 2 == 0 else "W"
    return colors


def is_valid_coloring(points: Sequence[tuple[Hashable, Hashable]], colors: Sequence[str]) -> bool:
    """Return whether colors has one B/W entry per point and balances all lines."""
    if len(points) != len(colors) or any(color not in ("B", "W") for color in colors):
        return False
    lines: dict[tuple[str, Hashable], list[str]] = defaultdict(list)
    for (x, y), color in zip(points, colors):
        lines[("row", y)].append(color)
        lines[("col", x)].append(color)
    return all(abs(line.count("B") - line.count("W")) <= 1 for line in lines.values())


if __name__ == "__main__":
    sample = [(0, 0), (1, 0), (4, 0), (6, 0), (0, 1), (2, 1),
              (3, 1), (5, 1), (1, 2), (3, 2), (5, 2), (6, 2),
              (1, 3), (2, 3), (4, 3)]
    result = colorPoints(len(sample), sample)
    print("Colors:", result)
    print("Valid:", is_valid_coloring(sample, result))
