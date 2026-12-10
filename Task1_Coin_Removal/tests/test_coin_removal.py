"""Tests for the greedy fixed-neighbor coin-removal solution."""

from functools import lru_cache
from itertools import product
import unittest

from Task1_Coin_Removal.main import parse_coins, removeCoins, simulate_removals


def brute_force_possible(coins: list[str]) -> bool:
    """Try every legal next move; used as an independent small-row oracle."""
    n = len(coins)
    initial_heads = sum((coin == "H") << index for index, coin in enumerate(coins))
    full_mask = (1 << n) - 1

    @lru_cache(maxsize=None)
    def can_clear(present_mask: int, heads_mask: int) -> bool:
        if present_mask == 0:
            return True
        for index in range(n):
            coin_bit = 1 << index
            if present_mask & coin_bit and heads_mask & coin_bit:
                remaining = present_mask & ~coin_bit
                next_heads = heads_mask & ~coin_bit
                for neighbor in (index - 1, index + 1):
                    if 0 <= neighbor < n:
                        neighbor_bit = 1 << neighbor
                        if remaining & neighbor_bit:
                            next_heads ^= neighbor_bit
                if can_clear(remaining, next_heads):
                    return True
        return False

    return can_clear(full_mask, initial_heads)


class CoinRemovalTests(unittest.TestCase):
    def test_parse_supported_coin_row_formats(self) -> None:
        examples = [
            ("H T T H", ["H", "T", "T", "H"]),
            ("H, T, T, H", ["H", "T", "T", "H"]),
            ("HTTH", ["H", "T", "T", "H"]),
            ("H, T H, T", ["H", "T", "H", "T"]),
            ("  H  ,   T   H , T  ", ["H", "T", "H", "T"]),
        ]
        for row, expected in examples:
            with self.subTest(row=row):
                self.assertEqual(parse_coins(row), expected)

    def test_parse_rejects_invalid_and_malformed_rows(self) -> None:
        for row in ("H,X", "H,,T", ",HT", "HT,", "H T, ,T", "H-T"):
            with self.subTest(row=row):
                with self.assertRaises(ValueError):
                    parse_coins(row)

    def assert_solution(self, coins: list[str], expected: bool) -> None:
        possible, order = removeCoins(len(coins), coins)
        self.assertEqual(possible, expected, coins)

        if possible:
            self.assertEqual(sorted(order), list(range(len(coins))))
            self.assertEqual(len(order), len(set(order)))
            self.assertTrue(simulate_removals(coins, order), (coins, order))
        else:
            self.assertEqual((possible, order), (False, []), coins)

    def test_six_original_examples(self) -> None:
        examples = [
            ([], True),
            (["H"], True),
            (["T"], False),
            (["T", "H", "T"], True),
            (["H", "T", "H"], False),
            (["H", "H", "T"], False),
        ]
        for coins, expected in examples:
            with self.subTest(coins=coins):
                self.assert_solution(coins, expected)

    def test_required_explicit_rows(self) -> None:
        examples = [
            (["H", "H", "H"], True),
            (["H", "T", "H"], False),
            (["T", "H", "T"], True),
            (["H", "H", "T"], False),
            (["T", "T", "H"], True),
            (["H", "T", "T", "H"], False),
        ]
        for coins, expected in examples:
            with self.subTest(coins=coins):
                self.assert_solution(coins, expected)

    def test_greedy_matches_oracle_for_every_row_up_to_length_eight(self) -> None:
        checked_rows = 0
        for n in range(9):
            for row in product(("H", "T"), repeat=n):
                coins = list(row)
                possible, order = removeCoins(n, coins)
                oracle_result = brute_force_possible(coins)
                self.assertEqual(possible, oracle_result, coins)
                if possible:
                    self.assertEqual(sorted(order), list(range(n)), coins)
                    self.assertEqual(len(order), len(set(order)), coins)
                    self.assertTrue(simulate_removals(coins, order), (coins, order))
                else:
                    self.assertEqual((possible, order), (False, []), coins)
                checked_rows += 1
        self.assertEqual(checked_rows, 511)

    def test_invalid_inputs_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            removeCoins(-1, [])
        with self.assertRaises(ValueError):
            removeCoins(2, ["H"])
        with self.assertRaises(ValueError):
            removeCoins(1, ["X"])
        with self.assertRaises(ValueError):
            removeCoins(1, "H")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
