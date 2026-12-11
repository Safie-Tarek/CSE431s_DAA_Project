#define main original_main
#include "Task3.cpp"
#undef main

int main() {
    // Test inputs: n = 0, 1, 2, 3, 4, 5, -5
    vector<int> tests = {0, 1, 2, 3, 4, 5, -5};

    for (size_t i = 0; i < tests.size(); i++) {
        int total_No_of_Switches = tests[i];

        cout << "Test Case " << i + 1 << endl;
        cout << "Enter number of switches: " << total_No_of_Switches << endl;

        Result answer = turnOffSwitches(total_No_of_Switches);

        cout << "Minimum moves: " << answer.minMoves << endl;

        cout << "Toggle sequence: ";
        for (int x : answer.toggles) {
            cout << x << " ";
        }
        cout << endl;

        cout << "-----------------------------------------" << endl;
    }

    return 0;
}
