#include <iostream>
#include <vector>
using namespace std;


struct Result {
    int minMoves;
    vector<int> toggles;
};


// Recursive Function:
void generateSequence(int n, vector<int>& toggles) {
   if (n<=0)
     return ;
    if (n == 1) {
        toggles.push_back(1);
        return;
    }

    if (n % 2 != 0) {
        toggles.push_back(n);
    }

    vector<int> smaller;
    generateSequence(n - 1, smaller);

    for (int x : smaller) {
        toggles.push_back(x);
        toggles.push_back(n);
    }
}

Result turnOffSwitches(int n) {

    vector<int> toggles;

    // Generate the toggling sequence
    generateSequence(n, toggles);

    // Calculate minimum number of moves
    int minMoves = toggles.size();

    // Return both results
    return {minMoves, toggles};
}

int main() {

    int total_No_of_Switches;

    cout << "Enter number of switches: ";
    cin >> total_No_of_Switches;

    Result answer = turnOffSwitches(total_No_of_Switches);

    cout << "Minimum moves: " << answer.minMoves << endl;

    cout << "Toggle sequence: ";

    for (int x : answer.toggles) {
        cout << x << " ";
    }

    cout << endl;

    return 0;
}
