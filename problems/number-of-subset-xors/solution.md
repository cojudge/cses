## Approach

Viewing each number as a 30-bit vector over GF(2), the subset xors are exactly the linear span of the input. Build a xor basis by Gaussian elimination: each number is reduced by the basis vectors with matching leading bits, and if something non-zero remains it becomes a new vector. With `r` basis vectors, every combination of them gives a different value, so the answer is `2^r` (at most `2^30`, which fits comfortably in 64 bits).

## Complexity Analysis

- **Time Complexity:** O(n · log C), with C = 10^9
- **Space Complexity:** O(log C)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const int BITS = 30;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    array<int, BITS> basis{};  // basis[b]: vector with leading bit b, or 0
    int rank = 0;
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        for (int b = BITS - 1; b >= 0 && x != 0; b--) {
            if (!(x >> b & 1)) continue;
            if (basis[b] == 0) {
                basis[b] = x;  // independent of the previous vectors
                rank++;
                x = 0;
            } else {
                x ^= basis[b];
            }
        }
    }
    cout << (1LL << rank) << '\n';
}
```
