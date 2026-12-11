#include <bits/stdc++.h>
using namespace std;

const int BITS = 20;
const int SIZE = 1 << BITS;  // all values are < 2^20
const int FULL = SIZE - 1;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    vector<int> values(n);
    vector<int> subsetCount(SIZE, 0), supersetCount(SIZE, 0);
    for (auto& v : values) {
        cin >> v;
        subsetCount[v]++;
        supersetCount[v]++;
    }

    // Sum over subsets / supersets, one bit at a time.
    for (int b = 0; b < BITS; b++) {
        int bit = 1 << b;
        for (int mask = 0; mask < SIZE; mask++) {
            if (mask & bit)
                subsetCount[mask] += subsetCount[mask ^ bit];
            else
                supersetCount[mask] += supersetCount[mask | bit];
        }
    }

    string out;
    out.reserve((size_t)n * 20);
    for (int v : values) {
        int orCondition = subsetCount[v];               // y ⊆ v
        int andCondition = supersetCount[v];            // y ⊇ v
        int sharesBit = n - subsetCount[FULL ^ v];      // not (y ⊆ complement of v)
        out += to_string(orCondition) + ' ' + to_string(andCondition) + ' ' + to_string(sharesBit) + '\n';
    }
    cout << out;
}
