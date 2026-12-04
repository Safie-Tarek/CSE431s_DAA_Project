# Task 2 – Domino Tiling

## Problem
Tile an `n × n` board (`2 <= n <= 8`) with `2 × 1` dominoes after removing two squares. Coordinates are 0-based `(row, col)`.

## Approach
1. **Reject early** (no search) if:
   - `n < 2`, a missing square is out of bounds, or both missing squares are the same
   - the missing squares have the same color: `(r1 + c1) % 2 == (r2 + c2) % 2`
   - `n² − 2` is odd (happens when `n` is odd)
2. **Backtrack** (`fillBoard`):
   - Pick the first uncovered cell, scanning row by row.
   - Try a domino to the right `(0, 1)`, then down `(1, 0)`. Left and up are already covered, so these are the only options, and no tiling is generated twice.
   - If a placement leads to a dead end, remove the domino, unmark its cells, and try the other direction.
   - No uncovered cells left means a tiling is found.
3. **Print** the board: `#` = missing square, `A–Z` then `a–z` = one label per domino. The `(r1, c1) - (r2, c2)` list is commented out to keep output short.

## Test Cases

| # | n | Missing | Result | Reason |
|---|---|---|---|---|
| 1 | 4 | (0,0), (3,2) | Tiling, 7 dominoes | Opposite colors, 14 cells |
| 2 | 8 | (0,0), (7,6) | Tiling, 31 dominoes | Opposite colors, 62 cells |
| 3 | 2 | (0,0), (0,1) | Tiling, 1 domino | Minimum size |
| 4 | 5 | (0,0), (2,1) | No tiling | 23 cells left (odd) |
| 5 | 4 | (0,0), (1,1) | No tiling | Same color |
| 6 | 4 | (0,0), (4,0) | No tiling | Out of bounds |

Invalid and unsolvable inputs both print `No tiling exists.`

Case 1 board (hand-traced):

```
# A A B
C C D B
E E D F
G G # F
```

## Complexity
- **Time:** worst case `O(n² · 2^((n²−2)/2))`; rejected inputs cost `O(1)`.
- **Space:** `O(n²)` for the `used` grid, `tiles` vector, recursion depth (at most 31 for `n = 8`), and the temporary `board` in `displayBoard`.
