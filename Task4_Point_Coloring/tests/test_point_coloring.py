"""Tests for the Euler-tour point-coloring construction."""

from itertools import combinations
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import colorPoints, is_valid_coloring


class PointColoringTests(unittest.TestCase):
    def assert_valid(self, points):
        colors = colorPoints(len(points), points)
        self.assertEqual(len(colors), len(points))
        self.assertTrue(is_valid_coloring(points, colors), (points, colors))

    def test_empty_and_single_point(self):
        self.assertEqual(colorPoints(0, []), [])
        self.assert_valid([(3, 7)])

    def test_pictured_grid_example(self):
        points = [(0, 0), (1, 0), (4, 0), (6, 0), (0, 1), (2, 1),
                  (3, 1), (5, 1), (1, 2), (3, 2), (5, 2), (6, 2),
                  (1, 3), (2, 3), (4, 3)]
        self.assert_valid(points)

    def test_rows_columns_and_disconnected_components(self):
        self.assert_valid([(x, 0) for x in range(8)])
        self.assert_valid([(0, y) for y in range(7)])
        self.assert_valid([(0, 0), (1, 0), (10, 10), (11, 10), (10, 11)])

    def test_every_subset_of_three_by_three_grid(self):
        grid = [(x, y) for y in range(3) for x in range(3)]
        for size in range(len(grid) + 1):
            for points in combinations(grid, size):
                with self.subTest(points=points):
                    self.assert_valid(points)

    def test_invalid_inputs(self):
        for n, points in [(-1, []), (True, []), (2, [(0, 0)]), (2, [(0, 0), (0, 0)])]:
            with self.subTest(n=n, points=points), self.assertRaises(ValueError):
                colorPoints(n, points)


if __name__ == "__main__":
    unittest.main()
