## Approach

Use dynamic programming over subsets: `ways[mask][v]` is the number of routes that start at city 1, visit exactly the cities in `mask`, and end at `v`. It equals the sum of `ways[mask \ {v}][u]` over flights `u → v` with `u` in the smaller set. Masks are processed in increasing order, so the smaller subsets are ready. Two prunings keep it fast: skip masks without city 1, and skip masks that contain city `n` unless they contain every city (the route must end there). The answer is `ways[all][n]` modulo `10^9+7`.

## Complexity Analysis

- **Time Complexity:** O(2^n · (n + m))
- **Space Complexity:** O(2^n · n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const int MOD = 1'000'000'007;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    // incoming[v] lists the start city of every flight into v (repeated for parallel flights)
    vector<vector<int>> incoming(n);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        incoming[b - 1].push_back(a - 1);
    }

    const int full = (1 << n) - 1;
    // ways[mask][v]: routes from city 0 visiting exactly `mask`, currently at v.
    vector<vector<int>> ways(1 << n, vector<int>(n, 0));
    ways[1][0] = 1;
    for (int mask = 1; mask <= full; mask++) {
        if (!(mask & 1)) continue;                                  // must contain the start
        if ((mask >> (n - 1) & 1) && mask != full) continue;        // city n only at the very end
        for (int v = 1; v < n; v++) {
            if (!(mask >> v & 1)) continue;
            int previous = mask ^ (1 << v);
            long long total = 0;
            for (int u : incoming[v])
                if (previous >> u & 1) total += ways[previous][u];
            ways[mask][v] = total % MOD;
        }
    }
    cout << ways[full][n - 1] << '\n';
}
```
