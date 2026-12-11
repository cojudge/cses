## Approach

Simulating `k` teleports is too slow for `k` up to 10^9, so use binary lifting: `jump[j][v]` is the planet reached from `v` after `2^j` teleports, with `jump[0][v] = t[v]` and `jump[j][v] = jump[j−1][jump[j−1][v]]`. Thirty levels cover every `k ≤ 10^9`. A query writes `k` in binary and applies `jump[j]` for each set bit `j`; the order of the jumps does not matter because they are all powers of the same function.

## Complexity Analysis

- **Time Complexity:** O((n + q) log k)
- **Space Complexity:** O(n log k)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    const int LOG = 30;  // 2^30 > 10^9
    // jump[j][v] = planet reached from v after 2^j teleports
    vector<vector<int>> jump(LOG, vector<int>(n + 1));
    for (int v = 1; v <= n; v++) cin >> jump[0][v];
    for (int j = 1; j < LOG; j++)
        for (int v = 1; v <= n; v++)
            jump[j][v] = jump[j - 1][jump[j - 1][v]];

    while (q--) {
        int x;
        long long k;
        cin >> x >> k;
        for (int j = 0; j < LOG; j++)
            if (k & (1LL << j)) x = jump[j][x];
        cout << x << '\n';
    }
}
```
