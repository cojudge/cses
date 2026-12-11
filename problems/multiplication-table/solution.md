## Approach

The sorted multiplication table's middle entry (at rank `(n^2+1)/2`) is the smallest value `x` such that at least that many entries are at most `x`. The count of entries `i*j <= x` is `sum_i min(n, x / i)` over the `n` rows, computable in O(n) and monotone in `x`, so a binary search over `x` in `[1, n^2]` finds the threshold; stopping the count early once it reaches the target rank keeps the inner loops short in practice.

## Complexity Analysis

- **Time Complexity:** O(n log(n^2)) for the binary search iterations, each O(n) worst case
- **Space Complexity:** O(1)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    long long n;
    if (!(cin >> n)) return 0;
    long long target = (n * n + 1) / 2;

    // Binary search the middle entry value x: the count of entries
    // i*j <= x is sum_i min(n, x / i), monotone in x, and the answer
    // is the smallest x whose count reaches the target rank.
    long long lo = 1, hi = n * n;
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        long long count = 0;
        for (long long i = 1; i <= n; ++i) {
            count += min(n, mid / i);
            if (count >= target) break;
        }
        if (count >= target) hi = mid;
        else lo = mid + 1;
    }
    cout << lo << '\n';
    return 0;
}
```
