"""Tests for the iterative-improvement point-coloring algorithm."""

from collections import Counter
from itertools import combinations
from pathlib import Path
import random
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import colorPoints


def discrepancy(points, colors):
    """Largest |#B - #W| over all rows and columns (independent of main.py)."""
    counts = Counter()
    for (x, y), color in zip(points, colors):
        counts[("row", y), color] += 1
        counts[("col", x), color] += 1
    lines = {line for line, _ in counts}
    return max((abs(counts[line, "B"] - counts[line, "W"]) for line in lines), default=0)


class PointColoringTests(unittest.TestCase):
    def assert_valid(self, points):
        colors = colorPoints(len(points), points)
        self.assertEqual(len(colors), len(points))
        self.assertTrue(set(colors) <= {"B", "W"}, colors)
        self.assertLessEqual(discrepancy(points, colors), 1, (points, colors))

    def test_empty_and_single_point(self):
        self.assertEqual(colorPoints(0, []), [])
        self.assert_valid([(3, 7)])

    def test_pictured_grid_example(self):
        self.assert_valid([(0, 0), (1, 0), (4, 0), (6, 0), (0, 1), (2, 1),
                           (3, 1), (5, 1), (1, 2), (3, 2), (5, 2), (6, 2),
                           (1, 3), (2, 3), (4, 3)])

    def test_rows_columns_and_disconnected_components(self):
        self.assert_valid([(x, 0) for x in range(8)])
        self.assert_valid([(0, y) for y in range(7)])
        self.assert_valid([(0, 0), (1, 0), (10, 10), (11, 10), (10, 11)])

    def test_every_subset_of_three_by_three_grid(self):
        grid = [(x, y) for y in range(3) for x in range(3)]
        for size in range(len(grid) + 1):
            for points in combinations(grid, size):
                self.assert_valid(points)

    def test_every_subset_of_four_by_four_grid(self):
        grid = [(x, y) for y in range(4) for x in range(4)]
        for mask in range(1 << len(grid)):
            self.assert_valid([p for i, p in enumerate(grid) if mask >> i & 1])

    def test_adversarial_greedy_cases(self):
        # Dense cross / star shapes where the greedy start is unbalanced.
        self.assert_valid([(x, 0) for x in range(20)] + [(0, y) for y in range(1, 20)])
        self.assert_valid([(x, y) for x in range(15) for y in range(15) if (x + y) % 3])
        self.assert_valid([(x, y) for x in range(12) for y in range(12) if x <= y])

    def test_random_point_sets(self):
        rng = random.Random(2024)
        for _ in range(3000):
            w, h = rng.randint(1, 12), rng.randint(1, 12)
            cells = [(x, y) for x in range(w) for y in range(h)]
            self.assert_valid(rng.sample(cells, rng.randint(0, len(cells))))

    def test_non_integer_and_negative_coordinates(self):
        self.assert_valid([("a", 1), ("a", 2), ("b", 1), (1.5, 2.5), (-3, -3), (-3, 4)])

    def test_same_x_and_y_value_are_different_lines(self):
        self.assert_valid([(1, 0), (0, 1), (1, 1), (0, 0)])

    def test_larger_input(self):
        rng = random.Random(7)
        points = list({(rng.randint(0, 300), rng.randint(0, 300)) for _ in range(60000)})
        self.assert_valid(points)

    def test_invalid_inputs(self):
        for n, points in [(-1, []), (True, []), (2, [(0, 0)]), (2, [(0, 0), (0, 0)]),
                          (1, [(0, 0, 0)]), (1, [([], 0)])]:
            with self.subTest(n=n, points=points), self.assertRaises(ValueError):
                colorPoints(n, points)


if __name__ == "__main__":
    unittest.main()
