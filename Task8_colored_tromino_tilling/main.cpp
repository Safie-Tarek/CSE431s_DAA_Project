#include <iostream>
#include <vector>
using namespace std;

// A tromino = 3 cells (r[i], c[i]) + a color (0 = Blue, 1 = Yellow, 2 = Green)
struct Tromino { int r[3], c[3], color; };

vector<Tromino> tiles;     // all placed trominoes
vector<vector<int>> id;    // id[i][j] = index of the tromino covering cell (i,j); -1 for the missing cell

// ----------------------------------------------------------------------------
// solve: tiles and colors the block whose top-left corner is (r,c), of size
//        size x size, with its missing cell at (mr,mc).
// ----------------------------------------------------------------------------
void solve(int r, int c, int size, int mr, int mc) {
    if (size == 1) return;                       // Base case: a single cell (the missing one), nothing to cover

    int h = size / 2;                            // half size
    int cr = r + h, cc = c + h;                  // first row/column of the bottom/right half

    // The 4 center cells (one inside each quadrant, touching the block's center):
    // order: 0 = top-left, 1 = top-right, 2 = bottom-left, 3 = bottom-right
    int qr[4] = {cr - 1, cr - 1, cr, cr};
    int qc[4] = {cc - 1, cc,     cc - 1, cc};

    // Which quadrant contains the missing cell?
    int mq = (mr >= cr) * 2 + (mc >= cc);

    // ---------- Divide ----------
    // The center tromino takes the center cells of the 3 quadrants that do NOT
    // contain the missing cell. We also decide each quadrant's new missing cell (nr, nc):
    //   - the quadrant with the original missing cell keeps it
    //   - every other quadrant gets its center cell (covered by the center tromino)
    Tromino t{};                                 // the center tromino
    int k = 0, nr[4], nc[4];
    int st[5];                                   // st[i] = first tromino index of quadrant i (used later to permute its colors)
    for (int i = 0; i < 4; i++) {
        nr[i] = qr[i]; nc[i] = qc[i];
        if (i == mq) { nr[i] = mr; nc[i] = mc; }
        else { t.r[k] = qr[i]; t.c[k] = qc[i]; k++; }
    }

    // ---------- Conquer ----------
    // Solve the 4 quadrants (each one is tiled and colored on its own)
    for (int i = 0; i < 4; i++) {
        st[i] = tiles.size();
        solve(r + (i / 2) * h, c + (i % 2) * h, h, nr[i], nc[i]);
    }
    st[4] = tiles.size();                        // end of the 4th quadrant's trominoes

    // Register the center tromino (added after the quadrants, since they never touch these cells)
    int cid = tiles.size();
    for (int i = 0; i < 3; i++) id[t.r[i]][t.c[i]] = cid;
    tiles.push_back(t);

    // ---------- Combine ----------
    // P = all permutations of the 3 colors (6 options)
    const int P[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
    int p[4] = {0, 0, 0, 0};                     // p[i] = permutation applied to quadrant i (quadrant 0 stays fixed)
    int cen = 0;                                 // color of the center tromino
    int n = id.size();                           // size of the whole board

    // col(a,b): color of cell (a,b) "as if" the permutations were applied (colors are not changed yet)
    auto col = [&](int a, int b) {
        int x = id[a][b];
        if (x == cid) return cen;                                  // center tromino
        return P[p[(a >= cr) * 2 + (b >= cc)]][tiles[x].color];    // old color permuted by its quadrant's permutation
    };

    // conflict: do the adjacent cells (a,b) and (a2,b2) belong to different trominoes with the same color?
    auto conflict = [&](int a, int b, int a2, int b2) {
        if (a2 < r || b2 < c || a2 >= r + size || b2 >= c + size || a2 >= n || b2 >= n)
            return false;                                          // outside the current block, not our concern
        int x = id[a][b], y = id[a2][b2];
        return x >= 0 && y >= 0 && x != y && col(a, b) == col(a2, b2);
    };

    // valid: do the current permutations + center color produce no conflicts?
    // New conflicts can only appear in two places:
    auto valid = [&]() {
        // (1) along the two lines separating the quadrants (row cr-1|cr and column cc-1|cc)
        for (int i = 0; i < size; i++)
            if (conflict(cr - 1, c + i, cr, c + i) || conflict(r + i, cc - 1, r + i, cc))
                return false;
        // (2) around the center tromino (the 4 neighbors of each of its cells)
        for (int i = 0; i < 3; i++)
            for (int d = 0; d < 4; d++)
                if (conflict(t.r[i], t.c[i],
                             t.r[i] + (d == 0) - (d == 1),
                             t.c[i] + (d == 2) - (d == 3)))
                    return false;
        return true;
    };

    // Try every permutation for quadrants 1,2,3 (6*6*6) and every center color (3) until a valid combination is found
    for (int a = 0; a < 6; a++) for (int b = 0; b < 6; b++) for (int d = 0; d < 6; d++)
        for (cen = 0; cen < 3; cen++) {
            p[1] = a; p[2] = b; p[3] = d;
            if (valid()) goto done;
        }
done:
    // Actually apply the chosen permutation to each quadrant's trominoes
    for (int i = 0; i < 4; i++)
        for (int j = st[i]; j < st[i + 1]; j++)
            tiles[j].color = P[p[i]][tiles[j].color];
    tiles[cid].color = cen;                      // and set the center tromino's color
}

// The function required by the project
vector<Tromino> tileTromino(int n, int missingRow, int missingCol) {
    int N = 1 << n;                              // board size 2^n
    tiles.clear();
    id.assign(N, vector<int>(N, -1));
    solve(0, 0, N, missingRow, missingCol);
    return tiles;
}

int main() {
    int n, mr, mc;
    cout << "Enter n, missingRow, missingCol: ";
    cin >> n >> mr >> mc;
    int N = 1 << n;
    if (n < 2 || n > 10 || mr < 0 || mc < 0 || mr >= N || mc >= N) {   // project requires n > 1
        cout << "Invalid input\n";
        return 1;
    }

    vector<Tromino> res = tileTromino(n, mr, mc);

    // Print each tromino's cells and color
    cout << "Trominoes: " << res.size() << "\n";
    const char* names[3] = {"Blue", "Yellow", "Green"};
    for (auto& t : res) {
        for (int k = 0; k < 3; k++) cout << "(" << t.r[k] << "," << t.c[k] << ") ";
        cout << "-> " << names[t.color] << "\n";
    }

    // Draw the board: X = missing cell, B/Y/G = tromino colors
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++)
            cout << (id[i][j] < 0 ? 'X' : "BYG"[res[id[i][j]].color]) << ' ';
        cout << "\n";
    }
}