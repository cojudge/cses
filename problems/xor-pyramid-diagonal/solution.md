## Approach

Number the rows from the bottom starting at 0 and the elements of the bottom row from 0. The leftmost number of row `j` equals the xor over `i` of `C(j, i) · a[i]`, and only the parity of the binomial coefficient matters. By Lucas's theorem `C(j, i)` is odd exactly when `i` is a bitwise subset of `j`. So the answer for row `j` is the xor of `a[i]` over all subsets `i` of `j`, which is the sum-over-subsets transform with xor as the addition. Pad the array with zeros to a power of two and, for each bit, xor `f[m without bit]` into `f[m]` for every `m` that has the bit; afterwards `f[j]` is the answer for row `j`.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    int size = 1;
    while (size < n) size *= 2;
    vector<int> subsetXor(size, 0);
    for (int i = 0; i < n; i++) cin >> subsetXor[i];

    // After processing all bits, subsetXor[j] = xor of a[i] over all i that are subsets of j.
    for (int bit = 1; bit < size; bit <<= 1)
        for (int mask = 0; mask < size; mask++)
            if (mask & bit) subsetXor[mask] ^= subsetXor[mask ^ bit];

    // Row j (from the bottom) starts with xor of a[i] where C(j, i) is odd, i.e. i ⊆ j.
    string out;
    for (int j = 0; j < n; j++) {
        if (j) out += ' ';
        out += to_string(subsetXor[j]);
    }
    out += '\n';
    cout << out;
}
```
