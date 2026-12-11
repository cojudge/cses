## Approach

All values are below `2^20`. The condition `x | y = x` means that `y` is a bitwise subset of `x`, and `x & y = x` means that `y` is a superset of `x`. Build a frequency table `cnt` and compute two sum-over-subsets transforms with the standard bit-by-bit DP: `sub[m]` is the number of elements that are subsets of `m`, and `sup[m]` the number that are supersets of `m`. The third count is the complement: `y` has no common bit with `x` exactly when `y` is a subset of `~x` (within 20 bits), so the answer is `n − sub[~x]`.

## Complexity Analysis

- **Time Complexity:** O(n + V log V), with V = 2^20
- **Space Complexity:** O(V)

## Implementation

```cpp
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
```
