#include <iostream>
#include <utility>
#include <vector>
using namespace std;

struct Point
{
    int r, c;
};
struct Domino
{
    Point p1, p2;
};

bool fillBoard(vector<vector<bool>> &used, int n, vector<Domino> &tiles)
{
    int r = -1, c = -1;

    // Pick the first uncovered square so every tiling is explored once.
    for (int i = 0; i < n && r == -1; ++i)
    {
        for (int j = 0; j < n; ++j)
        {
            if (!used[i][j])
            {
                r = i;
                c = j;
                break;
            }
        }
    }

    if (r == -1)
        return true; // Every square is covered.

    // Only right and down need checking from the first uncovered square.
    const int dr[] = {0, 1};
    const int dc[] = {1, 0};
    for (int k = 0; k < 2; ++k)
    {
        int nr = r + dr[k], nc = c + dc[k];
        if (nr < n && nc < n && !used[nr][nc])
        {
            used[r][c] = used[nr][nc] = true;
            tiles.push_back({{r, c}, {nr, nc}});
            if (fillBoard(used, n, tiles))
                return true;

            // Undo this placement before trying the other direction.
            tiles.pop_back();
            used[r][c] = used[nr][nc] = false;
        }
    }
    return false;
}

pair<bool, vector<Domino>> tileDominoes(int n, Point missing1, Point missing2)
{
    // Reject invalid inputs and cases that fail the color or square-count checks.
    if (n < 2 || missing1.r < 0 || missing1.r >= n || missing1.c < 0 || missing1.c >= n ||
        missing2.r < 0 || missing2.r >= n || missing2.c < 0 || missing2.c >= n ||
        (missing1.r == missing2.r && missing1.c == missing2.c) ||
        ((missing1.r + missing1.c) % 2 == (missing2.r + missing2.c) % 2) ||
        (n * n - 2) % 2 != 0)
    {
        return {false, {}};
    }

    vector<vector<bool>> used(n, vector<bool>(n, false));
    // Mark the missing squares as unavailable to the search.
    used[missing1.r][missing1.c] = true;
    used[missing2.r][missing2.c] = true;

    vector<Domino> tiles;
    if (fillBoard(used, n, tiles))
        return {true, tiles};
    return {false, {}};
}

char tileLabel(int index)
{
    if (index < 26)
        return 'A' + index;
    return 'a' + index - 26;
}

void displayBoard(int n, Point missing1, Point missing2, const vector<Domino> &tiles)
{
    vector<vector<char>> board(n, vector<char>(n, '.'));
    board[missing1.r][missing1.c] = '#';
    board[missing2.r][missing2.c] = '#';

    for (int i = 0; i < static_cast<int>(tiles.size()); ++i)
    {
        char label = tileLabel(i);
        const Domino &d = tiles[i];
        board[d.p1.r][d.p1.c] = label;
        board[d.p2.r][d.p2.c] = label;
    }

    for (const vector<char> &row : board)
    {
        for (char cell : row)
            cout << cell << ' ';
        cout << '\n';
    }
}

void runCase(int n, Point missing1, Point missing2)
{
    pair<bool, vector<Domino>> result = tileDominoes(n, missing1, missing2);
    cout << "n = " << n << ", missing (" << missing1.r << ", " << missing1.c
         << ") and (" << missing2.r << ", " << missing2.c << ")\n";
    if (!result.first)
    {
        cout << "No tiling exists.\n\n";
        return;
    }

    cout << "Tiling found with " << result.second.size() << " dominoes:\n";

    // this display all dominoes in for of two points disable it for make output more readable

    // for (const Domino& d : result.second) {
    //     cout << "  (" << d.p1.r << ", " << d.p1.c << ") - ("
    //          << d.p2.r << ", " << d.p2.c << ")\n";
    // }

    displayBoard(n, missing1, missing2, result.second);
    cout << '\n';
}

int main()
{

    // 1. Standard solvable 4x4 board with opposite-color missing squares ((0+0)%2 != (3+2)%2).
    runCase(4, {0, 0}, {3, 2});

    // 2. Maximum task size (8x8) solvable board with opposite-color missing squares ((0+0)%2 != (7+6)%2).
    runCase(8, {0, 0}, {7, 6});

    // 3. Minimum board size (2x2) with adjacent opposite-color missing squares.
    runCase(2, {0, 0}, {0, 1});

    // 4. Odd board (5x5) with opposite-color missing squares ((0+0)%2 != (2+1)%2) but 23 remaining cells (odd count).
    runCase(5, {0, 0}, {2, 1});

    // 5. Even board (4x4) with 14 remaining cells (even count) but same-color missing squares ((0+0)%2 == (1+1)%2).
    runCase(4, {0, 0}, {1, 1});

    // 6. Invalid input: out-of-bounds coordinate rejected before search.
    runCase(4, {0, 0}, {4, 0});

    return 0;
}
