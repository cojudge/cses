## Approach

A value `d` can occur as the greatest common divisor of a pair exactly when at least two array elements are multiples of `d`. Build a frequency table of the values, then scan `d` from the maximum value downwards, counting array elements divisible by `d` with a sieve-style loop over multiples. The first `d` whose count reaches two is the largest achievable gcd. The scan usually stops early, and even the full sieve over 10^6 is cheap.

## Complexity Analysis

- **Time Complexity:** O(M log M) worst case for maximum value M (most scans stop early), plus O(n) to build frequencies
- **Space Complexity:** O(M)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<int> frequency(1000001, 0);
    int maxX = 0;
    for (int i = 0; i < n; ++i) {
        int x;
        cin >> x;
        ++frequency[x];
        maxX = max(maxX, x);
    }

    // Scan candidate values from large to small. d can be the gcd of a
    // pair exactly when at least two array values are multiples of d,
    // so the first such d (scanning downwards) is the optimum.
    for (int d = maxX; d >= 1; --d) {
        int multiples = 0;
        for (int m = d; m <= maxX; m += d) {
            multiples += frequency[m];
            if (multiples >= 2) break;  // early exit: we only need two
        }
        if (multiples >= 2) {
            cout << d << '\n';
            return 0;
        }
    }
    return 0;
}
```
