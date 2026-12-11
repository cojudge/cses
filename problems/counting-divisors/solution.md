## Approach

Precompute divisor counts for every value up to the largest query with a sieve: for each candidate divisor `d`, increment the counter of every multiple of `d`. This costs `maxX * (1 + 1/2 + ... ) = maxX log maxX` operations, easily fast enough for `maxX` up to 10^6, and each query is then answered with a single array lookup. Factoring each query separately would repeat the same work many times.

## Complexity Analysis

- **Time Complexity:** O(M log M) sieve time for maximum query M, plus O(n) to answer queries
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
    vector<int> queries(n);
    int maxX = 0;
    for (int i = 0; i < n; ++i) {
        cin >> queries[i];
        maxX = max(maxX, queries[i]);
    }

    // divisorCount[v] = number of divisors of v. For every candidate
    // divisor d, add one to each of its multiples.
    vector<int> divisorCount(maxX + 1, 0);
    for (int d = 1; d <= maxX; ++d) {
        for (int multiple = d; multiple <= maxX; multiple += d) {
            ++divisorCount[multiple];
        }
    }

    for (int x : queries) {
        cout << divisorCount[x] << '\n';
    }
    return 0;
}
```
