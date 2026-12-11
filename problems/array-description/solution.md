## Approach

Let `ways[v]` be the number of valid prefixes ending with value `v`. For the first position it is 1 for every allowed value (all of 1..m if unknown, only the given value otherwise). Each next position takes `ways'[v] = ways[v-1] + ways[v] + ways[v+1]` if `v` is allowed there, and 0 otherwise. The answer is the sum over all `v` of the last row, modulo 10^9+7. Index 0 and m+1 are padding that stay 0.

## Complexity Analysis

- **Time Complexity:** O(n · m)
- **Space Complexity:** O(m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const int MOD = 1'000'000'007;
    int n, m;
    cin >> n >> m;
    vector<int> x(n);
    for (int& v : x) cin >> v;

    // ways[v] for v in 1..m; indices 0 and m+1 are zero padding
    vector<int> ways(m + 2, 0), next(m + 2, 0);
    for (int v = 1; v <= m; v++) ways[v] = (x[0] == 0 || x[0] == v) ? 1 : 0;
    for (int i = 1; i < n; i++) {
        for (int v = 1; v <= m; v++) {
            bool allowed = (x[i] == 0 || x[i] == v);
            next[v] = allowed ? (int)(((long long)ways[v - 1] + ways[v] + ways[v + 1]) % MOD) : 0;
        }
        swap(ways, next);
    }
    long long total = 0;
    for (int v = 1; v <= m; v++) total += ways[v];
    cout << total % MOD << '\n';
}
```
