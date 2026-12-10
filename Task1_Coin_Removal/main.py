"""Greedy solution for the fixed-neighbor Coin Removal problem.

Time complexity: O(n) per call.
Space complexity: O(n), including the returned removal order and graph.
"""

from collections import deque
import subprocess
import sys


def removeCoins(n: int, coins: list[str]) -> tuple[bool, list[int]]:
    """Return whether the row can be cleared and one valid removal order.

    Indices in the returned order are zero-based. A direction i -> j on an
    original neighbor edge means coin i must be removed before coin j.
    """
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("n must be a non-negative integer")
    if not isinstance(coins, list):
        raise ValueError("coins must be a list containing only 'H' and 'T'")
    if n != len(coins):
        raise ValueError("n must equal the number of coins")
    if any(coin not in ("H", "T") for coin in coins):
        raise ValueError("coins must contain only 'H' and 'T'")

    # Removing a coin requires an even number of previous flips for H,
    # and an odd number for T. Store that required parity as 0 or 1.
    required_parity = [1 if coin == "T" else 0 for coin in coins]

    if n == 0:
        return True, []
    if n == 1:
        return (coins[0] == "H", [0] if coins[0] == "H" else [])

    # Build a directed version of each original adjacency. Greedily orient
    # edges from left to right, fixing each coin's parity as soon as possible.
    directed_edges: list[tuple[int, int]] = []
    first_edge_points_into_zero = required_parity[0] == 1
    if first_edge_points_into_zero:
        directed_edges.append((1, 0))
    else:
        directed_edges.append((0, 1))

    incoming_parity = [0] * n
    for source, destination in directed_edges:
        incoming_parity[destination] ^= 1

    for i in range(1, n - 1):
        # Choose whether edge (i, i+1) points into i. This makes coin i's
        # total incoming-edge parity equal its required flip parity.
        next_edge_points_into_i = required_parity[i] ^ incoming_parity[i]
        if next_edge_points_into_i:
            edge = (i + 1, i)
        else:
            edge = (i, i + 1)
        directed_edges.append(edge)
        incoming_parity[edge[1]] ^= 1

    # The final coin has no remaining edge to choose, so check its parity.
    if incoming_parity[n - 1] != required_parity[n - 1]:
        return False, []

    # Topologically sort the oriented path to get a removal order.
    adjacency = [[] for _ in range(n)]
    indegree = [0] * n
    for source, destination in directed_edges:
        adjacency[source].append(destination)
        indegree[destination] += 1

    ready = deque(i for i in range(n) if indegree[i] == 0)
    order: list[int] = []
    while ready:
        coin = ready.popleft()
        order.append(coin)
        for later_coin in adjacency[coin]:
            indegree[later_coin] -= 1
            if indegree[later_coin] == 0:
                ready.append(later_coin)

    # An oriented path is always acyclic, so all coins should be ordered.
    if len(order) != n:
        return False, []
    return True, order


def simulate_removals(coins: list[str], order: list[int]) -> bool:
    """Check a proposed order using the original fixed-neighbor rules."""
    if (len(order) != len(coins)
            or any(not isinstance(index, int) or isinstance(index, bool) for index in order)
            or sorted(order) != list(range(len(coins)))):
        return False

    state = [coin == "H" for coin in coins]
    present = [True] * len(coins)
    for coin in order:
        if not present[coin] or not state[coin]:
            return False
        present[coin] = False
        # Only original immediate neighbors can be flipped. Removed coins
        # are skipped, and no new adjacency is created across a gap.
        for neighbor in (coin - 1, coin + 1):
            if 0 <= neighbor < len(coins) and present[neighbor]:
                state[neighbor] = not state[neighbor]
    return not any(present)


def parse_coins(user_input: str) -> list[str]:
    """Accept coin letters with optional spaces and comma separators."""
    compact_input = "".join(user_input.upper().split())
    if not compact_input:
        return []
    groups = compact_input.split(",")
    if any(not group or any(coin not in ("H", "T") for coin in group) for group in groups):
        raise ValueError("Enter only H or T, separated by spaces or commas, or written together.")
    return list("".join(groups))


def run_interactive() -> None:
    """Read and process rows until the user enters Q on its own line."""
    print("Enter one coin row per line as H T H or HTH. Enter Q when finished.")
    while True:
        try:
            entered_row = input("Row (or Q to finish): ")
        except EOFError:
            print("\nFinished reading input.")
            return

        if entered_row.strip().upper() == "Q":
            print("Finished processing rows.")
            return

        display_row = entered_row.strip() or "(empty)"
        print(f"Input row: {display_row}")
        try:
            coins = parse_coins(entered_row)
            possible, order = removeCoins(len(coins), coins)
        except ValueError as error:
            print(f"Invalid input: {error}")
            print("Simulation verification: not run because the input is invalid.")
            continue

        if not possible:
            print("Can be cleared: No")
            print("Removal order: none")
            print("Simulation verification: not run because no valid removal order exists.")
            continue

        print("Can be cleared: Yes")
        print("Removal order (zero-based indices):", order)
        if simulate_removals(coins, order):
            print("Simulation verification: passed; every removal is legal and the row is cleared.")
        else:
            print("Simulation verification: failed; the proposed removal order is not legal.")


def main() -> None:
    print("Coin Removal")
    print("1. Try a coin row")
    print("2. Run the automated test suite")
    choice = input("Choose 1 or 2: ").strip()
    if choice == "1":
        run_interactive()
    elif choice == "2":
        result = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
            check=False,
        )
        if result.returncode != 0:
            print("The automated test suite failed.")
    else:
        print("Please choose 1 or 2.")


if __name__ == "__main__":
    main()
