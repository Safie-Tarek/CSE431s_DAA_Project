#include <bits/stdc++.h>
using namespace std;
#define State bitset<192> //I chose this because n > 7 crashed the program
//and 192 is the maximum number of squares that can be formed in a 7*7 grid
//which means a bitset of 192 is the minimum that can 
//represent a state for any n <= 7 
//Note that at n =7 the program will take a couple of minutes
class Toothpick {
    public:
    bool is_horizontal; // true = horizontal, false = vertical
    int row;
    int col;
};

class Board {
public:
    int n;
    int num_squares = 0;
    vector<vector<vector<State>>> pick_squares; //What squares does each toothpick touch? 1 = yes, 0 = no 
    vector<vector<Toothpick>> square_picks; //What toothpicks touch each square?
    Board(int size) {
        n = size;
        vector<State> row(n + 1);            
        vector<vector<State>> grid(n + 1, row);     // Defining the 2D, (n+1) x (n+1) grid
        pick_squares = {grid, grid};                  // Defining the 3D pick_squares, [0] vertical, [1] horizontal
    }
};

class MemoEntry {
    public:
    int cost;
    Toothpick best_pick;
};
unordered_map<State, MemoEntry> table;
vector<Toothpick> get_square_border(int top_r, int left_c, int side) // Returns the toothpicks that make up the border of a square
//Given the top left cell of the square and its side length.
{
    vector<Toothpick> picks;
    for(int i = 0; i < side; i++) {
        picks.push_back({true, top_r, left_c + i}); // top horizontal
        picks.push_back({true, top_r + side, left_c + i}); // bottom horizontal
        picks.push_back({false, top_r + i, left_c}); // left vertical
        picks.push_back({false, top_r + i, left_c + side}); // right vertical
    }
    return picks;
}
Board build_board(int n) {
    Board board(n);
    for (int br = 0; br < n; br++)  // Starting at the top row of the board, iterate through each row and column 
    //to find all possible squares that are inside the board.  
    { 
        for (int bc = 0; bc < n; bc++) {

            int max_side = min(br, bc) + 1;   // To also build the squares that are greater than 1*1
            for (int side = 1; side <= max_side; side++) //To fill the sq_to_picks vector with 1*1 squares until
            //we hit the bottom right corner of a 2*2 square then continue the 1*1 and so on, until we fill the sq_to_picks vector
            {

                int top_r = br - side + 1;
                int left_c = bc - side + 1;  

                int square_id = board.square_picks.size();

                vector<Toothpick> border = get_square_border(top_r, left_c, side);
                for (int i = 0; i < border.size(); i++) //To fill the squares that each toothpick touches in the pick_squares vector
                {
                    board.pick_squares[border[i].is_horizontal][border[i].row][border[i].col][square_id] = 1;
                }

                board.square_picks.push_back(border);
            }
        }
    }

    board.num_squares = board.square_picks.size();
    return board;
}

int solve(State state, Board& board) {
    // Base case (All squares are broken)
    State x = 0;
    if (state == x) {
    return 0;
    }

    // If this state was solved before, return the saved result directly through memoization
    if (table.count(state)) {
        return table[state].cost;
    }

    // Pick the first remaining square we have to break
    int square_id = 0;
    // while ((state & (1ULL << sq_id)) == 0) {
    while (state[square_id] == 0) {
    square_id++;
     }
    vector<Toothpick>& picks = board.square_picks[square_id];
    int k = picks.size();

    // Find which currently remaining squares each border toothpick would break
    vector<State> effect(k);
    for (int i = 0; i < k; i++) {
        Toothpick p = picks[i];
        effect[i] = state & board.pick_squares[p.is_horizontal][p.row][p.col];
    }

    int best_cost = 1000000000; // A large number to represent infinity
    Toothpick best_pick = picks[0];
    // Prunning to not account for toothpicks whose squares they break are a subset of another toothpick's squares 
    // This is done to avoid redundant calculations and improve efficiency
    for (int i = 0; i < k; i++) {
        // Check if another toothpick on this square is strictly better (or identical)
        bool dominated = false;
        for (int j = 0; j < k; j++) {
            if (i == j) continue;

            // Does pick j break everything that pick i breaks?
            if ((effect[i] & effect[j]) == effect[i]) {
                // Skip i if j breaks strictly more, or if they tie and we already checked j
                // if j breaks more then we don't need to investigate i since j is a better choice
                //If they tie, we only need to check one of them (which is i) and skip i = j when we reach it afterwards
                if (effect[i] != effect[j] || j < i) {
                    dominated = true;
                    break;
                }
            }
        }

        if (dominated) {
            continue;
        }

        // Remove the squares broken by pick i and solve what's left
        // uint64_t next_state = state & ~eff[i];
        State next_state = state & ~effect[i];
        int cost = 1 + solve(next_state, board);

        if (cost < best_cost) {
            best_cost = cost;
            best_pick = picks[i];
        }
    }

    table[state] = {best_cost, best_pick}; // Store the best cost and pick for each state so that 
    // we can skip overlapping states
    return best_cost;
}

vector<Toothpick> build_path(State initial_state, Board& board) {
    vector<Toothpick> result;
    
    State state = initial_state;
    int steps = table[initial_state].cost;
    for (int i = 0; i < steps; i++) {
    Toothpick p = table[state].best_pick;
    result.push_back(p);

    // Apply the same removal to step to the next saved state
    state &= ~board.pick_squares[p.is_horizontal][p.row][p.col];
    }

    return result;
}
vector<pair<int, int>> convertPicks(vector<Toothpick> picks) {
    vector<pair<int, int>> result;
    for (int i = 0; i < picks.size(); i++) {
        int row, col;
        if (picks[i].is_horizontal) {
            row = 2 * picks[i].row;
            col = picks[i].col;
        } else {
            row = 2 * picks[i].row + 1;
            col = picks[i].col;
        }
        result.push_back({row, col});
    }
    return result;
}
vector<pair<int, int>> breakAllSquares(int n){
    
    Board board = build_board(n);
    State initial_state;
    
    for (int i = 0; i < board.num_squares; i++) {
        initial_state[i] = 1;
    }
    solve(initial_state, board); //calls the solve funcition to build the memoization table 
    vector<Toothpick> picks = build_path(initial_state, board);
    vector<pair<int, int>> result = convertPicks(picks);
    return result;
}
void printBoard(int n, const vector<pair<int, int>>& removed) {
    vector<vector<vector<bool>>> gone(2, vector<vector<bool>>(n + 1, vector<bool>(n + 1, false)));
    for (const auto& [row, col] : removed) {
        if (row % 2 == 0) gone[1][row / 2][col] = true;   // even row: horizontal toothpick
        else              gone[0][row / 2][col] = true;   // odd row: vertical (row / 2 == (row - 1) / 2)
    }
    for (int r = 0; r <= n; r++) {
        // Line with grid points and horizontal toothpicks on grid line r
        for (int c = 0; c < n; c++) {
            cout << '+' << (gone[1][r][c] ? "   " : "---");
        }
        cout << '+' << endl;
        if (r == n) break;
        // Line with vertical toothpicks between grid lines r and r+1
        for (int c = 0; c <= n; c++) {
            cout << (gone[0][r][c] ? ' ' : '|');
            if (c < n) cout << "   ";
        }
        cout << endl;
    }
}
int main() {
    int n;
    cout << "n = ";
    cin >> n;
    vector<pair<int, int>> picks = breakAllSquares(n); 
    cout << "Number of removals: " <<picks.size() << endl;
    cout << "Removals: " << endl;
    for (const auto& pick : picks) {
        cout << "Toothpick at (" << pick.first << ", " << pick.second << ")" << endl;
    }
    printBoard(n, picks);
}