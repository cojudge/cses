## Approach

With at most 500 cities and up to 10^5 queries, precompute the distance between every pair with Floyd–Warshall and answer each query by a table lookup. Initialise the table with 0 on the diagonal, the minimum length over all parallel roads for each pair, and a large "infinity" elsewhere; then for each `k` try every route `i → k → j`. Pick infinity so that adding two of them cannot overflow a 64-bit integer, and print `-1` for pairs that stay at infinity.

## Complexity Analysis

- **Time Complexity:** O(n^3 + m + q)
- **Space Complexity:** O(n^2)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, q;
    cin >> n >> m >> q;
    const long long INF = LLONG_MAX / 4;  // large, but INF + INF does not overflow
    vector<vector<long long>> dist(n + 1, vector<long long>(n + 1, INF));
    for (int v = 1; v <= n; v++) dist[v][v] = 0;
    for (int i = 0; i < m; i++) {
        int a, b;
        long long c;
        cin >> a >> b >> c;
        // keep only the shortest of parallel roads
        dist[a][b] = min(dist[a][b], c);
        dist[b][a] = min(dist[b][a], c);
    }

    // Floyd-Warshall: allow intermediate cities 1..k one at a time.
    for (int k = 1; k <= n; k++)
        for (int i = 1; i <= n; i++)
            for (int j = 1; j <= n; j++)
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]);

    while (q--) {
        int a, b;
        cin >> a >> b;
        cout << (dist[a][b] >= INF ? -1 : dist[a][b]) << '\n';
    }
}
```
