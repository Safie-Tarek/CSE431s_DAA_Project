# Task 7 – Poisoned Wine

## Problem

One of `1000` wine barrels is poisoned and kills a tester **exactly `30` days** after tasting. Given a feast in `5` weeks, determine whether `testers` testers can identify the poisoned barrel in time, and construct a `schedule` and `decoder` using **Divide and Conquer**.

## Approach

1. Choose testing days (`designWineTests`):
   - Results must arrive before Day `35`, allowing up to `maxTestDays = 35 - 30 = 5` testing days (`Days 0..4` → deaths on `Days 30..34`).
   - **Why `d + 1`:** Over `d` testing days, each tester has `d + 1` possible outcomes : **survive** (`-1`), or **die on one of the `d` days** (`Day 30` to `Day 30 + d - 1`).
   - **Why `(d + 1)^k` unique combinations:** Because only **one** barrel is poisoned, each of the `k` testers independently has `d + 1` outcomes. Multiplying choices across all `k` testers gives `(d + 1)^k` unique combinations, so every barrel gets a distinct pattern whenever `(d + 1)^k >= 1000`.
   - Cap `activeTesters` at `10` since `2^10 = 1024 >= 1000` already finishes in `1` day.
   - Find the smallest `d` in `1..5` where `(d + 1)^activeTesters >= 1000`. If none exists (`testers < 4`), return `possible = false`.
2. Build the schedule (`buildSchedule` – Divide & Conquer):
   - Set `parts = daysUsed + 1` and `capacity = parts^activeTesters` so every recursive split divides evenly.
   - Divide `[low, high]` into `parts` equal sub-ranges: for `p == 0`, the tester skips the sub-range; for `p >= 1`, the tester tastes every barrel in that sub-range on Day `p - 1`.
   - Recurse on each sub-range with `tester + 1`; stop at `low == high`.
3. Decode the result (`decodeBarrel` – Divide & Conquer):
   - Reject `deathDays` with fewer than `activeTesters` entries, or invalid days.
   - Map each tester's outcome to one sub-range and recurse with `tester + 1` until `low == high`.

## Test Cases

| # | Testers | Secret Barrel | Result | Reason |
|---|---|---|---|---|
| 1 | 10 | 733 | Possible, 1 day → `733` | `2^10 = 1024 >= 1000` (deaths Day `30`) |
| 2 | 8 | 735 | Possible, 2 days → `735` | `3^8 = 6561 >= 1000` (deaths Days `30..31`) |
| 3 | 4 | 468 | Possible, 5 days → `468` | `6^4 = 1296 >= 1000` (deaths Days `30..34`) |
| 4 | 3 | 500 | Not possible | `6^3 = 216 < 1000` |

Both `10` testers and `8` testers suffice before the feast. Invalid observations return `-1` from `decoder`.

## Complexity

Let `N = 1000` (barrels), `k = activeTesters` (`<= 10`), `p = daysUsed + 1` (parts per split), and `n = p^k` (padded range size).

- **Time (Master Theorem: `T(n) = a·T(n/b) + f(n)` where `f(n) ∈ Θ(n^d)`, comparing `a` vs `b^d`):**
  - Choosing `daysUsed`: loops at most `5` days → `O(1)`.
  - `buildSchedule`: `T(n) = p·T(n/p) + Θ(n)` → `a = p`, `b = p`, `d = 1` → `a = b^d` (`p = p^1`) → `Θ(n log_p n)`. Substituting `n = p^k` gives `Θ(n log_p(p^k)) = Θ(n * k)`,and pruning `low > N` limits each of the `k` levels to the `N` real barrels, giving `O(N * k)`.
  - `decodeBarrel`: `T(n) = 1·T(n/p) + Θ(1)` → `a = 1`, `b = p`, `d = 0` → `a = b^d` (`1 = p^0`) → `Θ(log_p n)`. Substituting `n = p^k` gives `Θ(log_p(p^k)) = Θ(k)`.
  - **Total:** `O(N * k)` (dominated by `buildSchedule`).
- **Space:**
  - `O(N * k)` for `schedule` (each of the `N` barrels is assigned to each of the `k` testers at most once).
