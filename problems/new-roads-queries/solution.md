## Approach

Roads are only added, so connectivity between a queried pair is monotone in the day: once connected, the pair stays connected. Each query's first connecting day can therefore be binary searched in `[0, m]`, and all queries are searched in parallel — in each round they are grouped by their midpoint day, the roads are swept once in order with a disjoint-set union, and each query narrows its interval according to whether its endpoints are connected at its midpoint. Queries that are never connected keep the answer `-1` (a query with `a = b` is connected at day `0`). About `log m` sweeps of all roads and queries suffice.

## Complexity Analysis

- **Time Complexity:** O((m + q) log m · α(n))
- **Space Complexity:** O(n + m + q)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct DSU {
    vector<int> parent, sz;
    explicit DSU(int n) : parent(n + 1), sz(n + 1, 1) {
        iota(parent.begin(), parent.end(), 0);
    }
    int find(int x) {
        int root = x;
        while (parent[root] != root) root = parent[root];
        while (parent[x] != x) {
            int nxt = parent[x];
            parent[x] = root;
            x = nxt;
        }
        return root;
    }
    void unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return;
        if (sz[a] < sz[b]) swap(a, b);
        parent[b] = a;
        sz[a] += sz[b];
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m, q;
    if (!(cin >> n >> m >> q)) return 0;
    vector<int> eu(m + 1), ev(m + 1);  // 1-indexed by day
    for (int d = 1; d <= m; d++) cin >> eu[d] >> ev[d];
    vector<int> qa(q), qb(q);
    for (int i = 0; i < q; i++) cin >> qa[i] >> qb[i];

    // Parallel binary search: connectivity by day t is monotone, so each
    // query's answer lies in [lo, hi]. In each round, queries are grouped
    // by their midpoint day and the roads are swept once with a DSU;
    // a query whose endpoints are connected at its midpoint searches
    // below it, and the others above it.
    vector<int> lo(q, 0), hi(q, m), ans(q, -1);
    vector<vector<int>> buckets(m + 1);
    for (int iter = 0; iter < 25; iter++) {
        bool any = false;
        for (int i = 0; i < q; i++) {
            if (lo[i] <= hi[i]) {
                any = true;
                int mid = lo[i] + (hi[i] - lo[i]) / 2;
                buckets[mid].push_back(i);
            }
        }
        if (!any) break;

        DSU dsu(n);
        for (int day = 0; day <= m; day++) {
            if (day > 0) dsu.unite(eu[day], ev[day]);
            for (int qi : buckets[day]) {
                if (dsu.find(qa[qi]) == dsu.find(qb[qi])) {
                    ans[qi] = day;
                    hi[qi] = day - 1;
                } else {
                    lo[qi] = day + 1;
                }
            }
            buckets[day].clear();
        }
    }

    for (int i = 0; i < q; i++) cout << ans[i] << '\n';
}
```
