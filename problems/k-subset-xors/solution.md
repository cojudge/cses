## Approach

Build a xor basis of the numbers; let its size be `r`. The map from subsets to xors is linear, and every value of the span is hit by the same number of subsets, namely `2^(n−r)` (the size of the kernel). Next bring the basis to reduced form, so that each vector's leading bit appears in no other vector, and sort the vectors by leading bit. Then the xor of a selection of vectors is ordered exactly like the binary number describing the selection, so the `j`-th smallest span value (0-indexed) is the xor of the vectors chosen by the bits of `j`. The `i`-th output is therefore the span value with index `i >> (n−r)`. When `n − r` is large, every printed value is 0; cap the shift to avoid overflow.

## Complexity Analysis

- **Time Complexity:** O((n + k) · log C), with C = 10^9
- **Space Complexity:** O(log C) besides the output

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const int BITS = 30;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, k;
    cin >> n >> k;
    array<int, BITS> basis{};  // basis[b]: vector with leading bit b, or 0
    int rank = 0;
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        for (int b = BITS - 1; b >= 0 && x != 0; b--) {
            if (!(x >> b & 1)) continue;
            if (basis[b] == 0) {
                basis[b] = x;
                rank++;
                x = 0;
            } else {
                x ^= basis[b];
            }
        }
    }

    // Reduce: the leading bit of each vector must not appear in any other vector.
    for (int b = 0; b < BITS; b++) {
        if (basis[b] == 0) continue;
        for (int c = b + 1; c < BITS; c++)
            if (basis[c] >> b & 1) basis[c] ^= basis[b];
    }
    vector<int> vectors;  // sorted by leading bit, ascending
    for (int b = 0; b < BITS; b++)
        if (basis[b]) vectors.push_back(basis[b]);

    // Each span value occurs 2^(n - rank) times.
    int shift = min(n - rank, 40);
    string out;
    for (int i = 0; i < k; i++) {
        long long index = shift >= 40 ? 0 : (long long)i >> shift;
        int value = 0;
        for (int t = 0; t < rank; t++)
            if (index >> t & 1) value ^= vectors[t];
        if (i) out += ' ';
        out += to_string(value);
    }
    out += '\n';
    cout << out;
}
```
