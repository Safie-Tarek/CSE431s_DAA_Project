# Coin Removal

## Problem

Coins are arranged in a line and each shows Heads (`H`) or Tails (`T`). A move
may remove a heads-up coin, then flips its immediate neighbors in the original
line that are still present. Removing a coin does not make coins across the gap
new neighbors. The goal is to determine whether the whole row can be removed
and, when possible, return a valid removal order.

## Greedy technique and algorithm

For every original neighbor pair, direct an edge from the coin removed earlier
to the coin removed later. A coin's incoming edges then represent exactly the
neighbors removed before it, so the parity of its incoming edges must be even
for an initial `H` and odd for an initial `T`.

The greedy algorithm orients the edges from left to right. The first coin fixes
the direction of the first edge. Each internal coin then fixes the direction
of the next edge so its required parity is met. The last coin has no remaining
choice, so its parity is checked. If it fails, no removal order can clear the
row. If it passes, the directed path is topologically sorted to produce the
removal order. `removeCoins(n, coins)` returns `(possible, order)` with
zero-based indices; impossible rows return `(False, [])`.

## Run the program

From this directory, run:

```text
python main.py
```

Choose option `1` to enter a row. Inputs may be separated by spaces (`H T H`)
or continuous (`HTH`). The program prints whether the row can be cleared, the
zero-based removal order when it can, and a simulation confirmation. Choose
option `2` to run the automated tests.

## Run tests

```text
python -m unittest discover -s tests -v
```

The tests include six example rows, explicit edge cases, simulation of every
successful answer, and comparison with an independent brute-force oracle for
all rows of lengths 0 through 8.

## Example inputs and expected results

| Input row | Expected result |
| --- | --- |
| `H` | Can be cleared; removal order `[0]` |
| `T H T` | Can be cleared; one order is `[1, 0, 2]` |
| `H T H` | Cannot be cleared |
| `H H H` | Can be cleared; one order is `[0, 2, 1]` |

The program may produce a different valid order where multiple topological
orders are possible.

## Complexity

- **Time:** `O(n)` for `n` coins.
- **Space:** `O(n)`, including the directed graph and returned order.
