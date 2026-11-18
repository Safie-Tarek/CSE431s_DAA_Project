#include <iostream>
#include <utility>
#include <vector>
using namespace std;

struct Point {
    int r, c;
};
struct Domino {
    Point p1, p2;
};

bool fillBoard(vector<vector<bool>>& used, int n, vector<Domino>& tiles) {
    int r = -1, c = -1;

    // Pick the first uncovered square so every tiling is explored once.
    for (int i = 0; i < n && r == -1; ++i) {
        for (int j = 0; j < n; ++j) {
            if (!used[i][j]) {
                r = i;
                c = j;
                break;
            }
        }
    }

    if (r == -1) return true; // Every square is covered.

    // Only right and down need checking from the first uncovered square.
    const int dr[] = {0, 1};
    const int dc[] = {1, 0};
    for (int k = 0; k < 2; ++k) {
        int nr = r + dr[k], nc = c + dc[k];
        if (nr < n && nc < n && !used[nr][nc]) {
            used[r][c] = used[nr][nc] = true;
            tiles.push_back({{r, c}, {nr, nc}});
            if (fillBoard(used, n, tiles)) return true;

            // Undo this placement before trying the other direction.
            tiles.pop_back();
            used[r][c] = used[nr][nc] = false;
        }
    }
    return false;
}