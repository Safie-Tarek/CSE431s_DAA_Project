#include <cmath>
#include <functional>
#include <iostream>
#include <tuple>
#include <vector>
using namespace std;

//schedule[day][tester] = list of barrels tasted by tester on day
//decoder is lambda that takes vector contains eacht tester state whether he died or not and if he died on what day and returns the poisoned barrel
using Schedule = vector<vector<vector<int>>>;
using Decoder = function<int(const vector<int>&)>;

const int NUM_BARRELS = 1000;
const int POISON_DAYS = 30;
const int FEAST_DAYS = 35; 

/* 
Creates a unique tasting combination for each of the 1,000 barrels using the
available testers and testing days. Splits [low, high] into equal parts:
the current tester skips the first part, drinks each remaining part on a
different day, and passes every part separately to the next tester.
*/
void buildSchedule(int low, int high, int tester, int parts, Schedule& schedule) {
    if (low == high || low > NUM_BARRELS) {
        return; // Base case
    }

    int partSize = (high - low + 1) / parts;

    for (int p = 0; p < parts; p++) {
        int subLow = low + p * partSize;
        int subHigh = subLow + partSize - 1;

        // p == 0 -> tester does not drink
        // p >= 1 -> tester drinks on day p-1
        if (p > 0) {
            for (int barrel = subLow; barrel <= subHigh && barrel <= NUM_BARRELS; barrel++) {
                schedule[p - 1][tester].push_back(barrel);
            }
        }
        // Recursively pass this smaller sub-range to the next tester
        buildSchedule(subLow, subHigh, tester + 1, parts, schedule);
    }
}

// Divide & Conquer: recursively narrow [low, high] to the poisoned barrel
int decodeBarrel(int low, int high, int tester, int parts, const vector<int>& deathDays) {
    if (low == high) {
        return (low <= NUM_BARRELS) ? low : -1; // Reject padded slots (> 1000)
    }

    int day = deathDays[tester];
    if (day != -1 && day < POISON_DAYS) {
        return -1; // Reject invalid death day earlier than POISON_DAYS
    }

    int p = (day == -1) ? 0 : (day - POISON_DAYS + 1);
    if (p < 0 || p >= parts) {
        return -1; // Reject out-of-range observation day
    }

    int partSize = (high - low + 1) / parts;
    int subLow = low + p * partSize;
    int subHigh = subLow + partSize - 1;

    return decodeBarrel(subLow, subHigh, tester + 1, parts, deathDays);
}

// takes number of tester and give u back is it possible and the schedule and decoder
tuple<bool, Schedule, Decoder> designWineTests(int testers) {
    int maxTestDays = FEAST_DAYS - POISON_DAYS; 
    int activeTesters = (testers > 10) ? 10 : testers; //if testers more than 10 we use 10 

    int daysUsed = -1;
    int capacity = 1;

    // Find minimum days needed so (days + 1)^activeTesters >= 1000
    if (activeTesters > 0) {
        for (int d = 1; d <= maxTestDays; d++) {
            int cap = static_cast<int>(round(pow(d + 1, activeTesters)));
            if (cap >= NUM_BARRELS) {
                daysUsed = d;
                capacity = cap;
                break;
            }
        }
    }
    //if number of tester not enough to find the poisoned barrel ((days + 1)^activeTesters < 1000) return false 
    if (daysUsed == -1) {
        Decoder emptyDecoder = [](const vector<int>&) { return -1; };
        return {false, {}, emptyDecoder};
    }

    int parts = daysUsed + 1;
    Schedule schedule(daysUsed, vector<vector<int>>(testers));

    buildSchedule(1, capacity, 0, parts, schedule);
    // make decoder and store parameters in the lambda function to use it later
    Decoder decoder = [activeTesters, capacity, parts](const vector<int>& deathDays) {
        if (static_cast<int>(deathDays.size()) < activeTesters) {
            return -1; // Reject if number of death days is less than number of active testers
        }
        return decodeBarrel(1, capacity, 0, parts, deathDays);
    };

    return {true, schedule, decoder};
}

// Helper to simulate who dies for a secret poisoned barrel and print the result
void runTest(int testers, int secretPoison) {
    auto [possible, schedule, decoder] = designWineTests(testers);

    cout << "Testers: " << testers << " | Possible: " << (possible ? "Yes" : "No") << "\n";
    if (!possible) {
        cout << "\n";
        return;
    }

    // Determine which testers die and on what day
    vector<int> deathDays(testers, -1);
    for (int day = 0; day < static_cast<int>(schedule.size()); day++) {
        for (int t = 0; t < testers; t++) {
            for (int barrel : schedule[day][t]) {
                if (barrel == secretPoison) {
                    deathDays[t] = day + POISON_DAYS;
                }
            }
        }
    }

    int found = decoder(deathDays);
    cout << "Days used: " << schedule.size()<<"\n"
         << "Secret barrel: " << secretPoison<<"\n"
         << "Decoded barrel: " << found << "\n\n";
}

int main() {
    runTest(10, 733); // Test 1: 10 testers 
    runTest(8, 735);  // Test 2: 8 testers 
    runTest(4, 468);  // Test 3: 4 testers 
    runTest(3, 500);  // Test 4: 3 testers 
    return 0;
}
