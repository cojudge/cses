## Approach

Encode each bit string as a 32-bit integer (length at most 30 fits comfortably), so the Hamming distance between two strings is the popcount of the xor of their codes. First rule out the small distances directly: a duplicate code (found by sorting) means distance `0`, and flipping each single bit of each code and checking membership in a hash set detects distance `1`. With `0` and `1` excluded, the first pair at distance `2` encountered by the pairwise popcount scan is already optimal and stops the search; only when the minimum is at least `3` does the scan run over all pairs, at most about 2·10^8 fast 32-bit popcounts.

## Complexity Analysis

- **Time Complexity:** O(n · k) for the small-distance checks, plus O(n^2) worst-case popcounts
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, k;
    if (!(cin >> n >> k)) return 0;
    vector<uint32_t> code(n);
    string s;
    for (int i = 0; i < n; i++) {
        cin >> s;
        uint32_t v = 0;
        for (int j = 0; j < k; j++) {
            if (s[j] == '1') v |= 1u << j;
        }
        code[i] = v;  // k <= 30, so a string fits in one 32-bit word
    }

    // Distance 0: some string occurs twice.
    vector<uint32_t> sorted = code;
    sort(sorted.begin(), sorted.end());
    for (int i = 1; i < n; i++) {
        if (sorted[i] == sorted[i - 1]) {
            cout << 0 << '\n';
            return 0;
        }
    }

    // Distance 1: flipping any single bit of any string produces
    // another string from the set.
    unordered_set<uint32_t> present(code.begin(), code.end());
    present.reserve(n * 2);
    for (uint32_t v : code) {
        for (int b = 0; b < k; b++) {
            if (present.count(v ^ (1u << b))) {
                cout << 1 << '\n';
                return 0;
            }
        }
    }

    // Distances 0 and 1 are now excluded, so the first pair found at
    // distance 2 is optimal. Otherwise fall back to popcounts of xors
    // over all pairs (at most about 2*10^8 32-bit operations).
    int best = k;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < i; j++) {
            int d = __builtin_popcount(code[i] ^ code[j]);
            if (d == 2) {
                cout << 2 << '\n';
                return 0;
            }
            if (d < best) best = d;
        }
    }
    cout << best << '\n';
}
```
