# EED461 Project - Task 8: Colored Tromino Tiling

**Required technique:** Divide and Conquer
**Language:** C++17

## Problem

Given a `2^n x 2^n` board (`n > 1`) with one missing square, tile every remaining square with non-overlapping right trominoes (L-shaped tiles of three squares). Only three colors may be used, and no two trominoes that share an edge may have the same color. The output is the position and color of every placed tromino.

```cpp
vector<Tromino> tileTromino(int n, int missingRow, int missingCol);
```

## Assumptions

- Rows and columns are **zero-based**: valid values are `0 .. 2^n - 1`.
- `n > 1`, as required by the project (the smallest board is 4x4).
- Exactly one square is missing, and its position is valid.
- A tromino is stored as 3 cells `(r[i], c[i])` plus a color: `0 = Blue`, `1 = Yellow`, `2 = Green`.
- Two trominoes are adjacent if they share an edge (touching only at a corner is allowed to have the same color).

## Algorithm (Divide and Conquer)

`solve(r, c, size, mr, mc)` tiles and colors the `size x size` block whose top-left corner is `(r, c)` and whose missing cell is `(mr, mc)`.

1. **Base case:** `size == 1` - the block is just the missing cell, nothing to cover.
2. **Divide:** split the block into 4 quadrants. Place one tromino at the center of the block covering the center cell of each quadrant **except** the quadrant that contains the missing cell. Now every quadrant has exactly one "missing" cell (the original one, or the one covered by the center tromino), so each quadrant is the same problem at half the size.
3. **Conquer:** solve the 4 quadrants recursively. Each quadrant returns already tiled and colored with 3 colors.
4. **Combine:** the quadrants were colored independently, so same-colored trominoes may touch along the quadrant borders. To fix this, keep quadrant 0 as it is, try the 6 permutations of the three colors for each of quadrants 1, 2, 3 (`6 x 6 x 6`), and try each of the 3 colors for the center tromino, until no conflict remains. Conflicts can only appear in two places, and only these are checked:
   - along the two lines separating the quadrants;
   - around the center tromino.

   The chosen permutation is then applied to the trominoes of each quadrant.

Permuting the colors of a whole quadrant keeps it valid internally, so only the borders need checking. In all tests run (every possible missing position for `n = 2..6`, random positions for `n = 7`, and single large cases for `n = 8` and `n = 9`) a valid combination was always found; this is an empirical result, not a formal proof.

### Example

Board 4x4, missing cell `(0,0)` (`X` = missing, `B/Y/G` = Blue/Yellow/Green):

```
X B Y Y
B B G Y
Y G G B
Y Y B B
```

## Complexity

Let `N = 2^n` be the board side, so the board has `N^2 = 4^n` cells.

- **Time:** `T(N) = 4 T(N/2) + O(N^2)` -> `O(N^2 log N) = O(4^n * n)`.
  The combine step tries at most `6*6*6*3 = 648` combinations (a constant), each checked in `O(N)` along the borders, then applies the permutation to all trominoes of the block in `O(N^2)`.
- **Space:** `O(N^2) = O(4^n)` for the `id` grid and the list of `(4^n - 1) / 3` trominoes. The recursion depth is only `n`.

## Build and Run

```bash
g++ -std=c++17 -Wall -Wextra -Wpedantic -O2 main.cpp -o main
./main          # Linux / macOS
.\main.exe      # Windows (PowerShell)
```

Running the program executes all test cases in `runTests()`, prints the generated trominoes, the final colored board, and a validation result (`PASS` / `FAIL`) for each test.

The validator `validateTiling()` checks that: the number of trominoes is `(4^n - 1) / 3`, every tromino is an L-shape inside a 2x2 square, colors are in `0..2`, the missing cell is not covered, no cell is covered twice, every other cell is covered, and no two edge-adjacent trominoes have the same color.

## Test Cases

All test inputs are defined in `runTests()` inside `main.cpp`.

| # | Input `(n, missingRow, missingCol)` | Board | Description | Trominoes | Result |
|---|-------------------------------------|-------|-------------|-----------|--------|
| 1 | `(2, 0, 0)`  | 4x4   | Missing cell at the top-left corner | 5  | PASS |
| 2 | `(2, 1, 2)`  | 4x4   | Missing cell at an internal position | 5  | PASS |
| 3 | `(3, 3, 4)`  | 8x8   | Missing cell near the center | 21 | PASS |
| 4 | `(4, 15, 15)` | 16x16 | Missing cell at the bottom-right corner | 85 | PASS |

Final program output: `4/4 Tests Passed`.

Boards for tests 2 and 3:

```
Test 2 (4x4, missing (1,2))     Test 3 (8x8, missing (3,4))
B B Y Y                         B B Y Y B B Y Y
B G X Y                         B G G Y B G G Y
Y G G B                         Y G B B Y Y G B
Y Y B B                         Y Y B G X Y B B
                                B B Y G G B Y Y
                                B G Y Y B B G Y
                                Y G G B Y G G B
                                Y Y B B Y Y B B
```
