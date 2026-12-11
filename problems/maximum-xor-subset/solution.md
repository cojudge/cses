## Approach

The set of all subset xors is a vector space over GF(2), so it can be described by a basis of at most 30 numbers, one per leading bit. Insert each number by repeatedly xoring away its highest set bit with the basis vector that has the same leading bit; if no such vector exists, the number becomes a new basis vector. To maximise, start from 0 and go through the basis from the highest leading bit down, xoring in a vector whenever that makes the value larger: deciding the high bits first is optimal because a higher bit outweighs all lower ones.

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
    // basis[b] is either 0 or a vector whose highest set bit is b
    array<int, BITS> basis{};
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        for (int b = BITS - 1; b >= 0 && x != 0; b--) {
            if (!(x >> b & 1)) continue;
            if (basis[b] == 0) {
                basis[b] = x;
                x = 0;
            } else {
                x ^= basis[b];
            }
        }
    }

    // Greedy from the highest bit: take a vector if it increases the value.
    int best = 0;
    for (int b = BITS - 1; b >= 0; b--) best = max(best, best ^ basis[b]);
    cout << best << '\n';
}
```
