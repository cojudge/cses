## Approach

Deletions are hard for a DSU, but the process is offline: start from the final graph (only connections that never break), compute its components, and then re-add the broken connections in reverse order. Each re-added connection is a union operation, so a running component count (decremented on every successful merge) gives, in reverse, the number of components after each breakdown. A hash map from unordered endpoint pairs to edge indices identifies which edges ever break and which edge each breakdown refers to.

## Complexity Analysis

- **Time Complexity:** O((n + m + k) α(n))
- **Space Complexity:** O(n + m)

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
    // Returns true when a merge happened.
    bool unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;
        if (sz[a] < sz[b]) swap(a, b);
        parent[b] = a;
        sz[a] += sz[b];
        return true;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m, k;
    if (!(cin >> n >> m >> k)) return 0;
    vector<pair<int, int>> edges(m);
    unordered_map<long long, int> edgeIndex;
    edgeIndex.reserve(m * 2);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        edges[i] = {a, b};
        long long key = ((long long)min(a, b) << 32) | (unsigned int)max(a, b);
        edgeIndex[key] = i;
    }
    vector<int> breakEdge(k);
    vector<char> everBreaks(m, 0);
    for (int i = 0; i < k; i++) {
        int a, b;
        cin >> a >> b;
        long long key = ((long long)min(a, b) << 32) | (unsigned int)max(a, b);
        int id = edgeIndex[key];
        breakEdge[i] = id;
        everBreaks[id] = 1;
    }

    // Start from the graph after all breakdowns (only edges that never
    // break are present), then add connections back in reverse order.
    DSU dsu(n);
    int components = n;
    for (int i = 0; i < m; i++) {
        if (!everBreaks[i] && dsu.unite(edges[i].first, edges[i].second)) {
            components--;
        }
    }
    vector<int> answer(k);
    for (int i = k - 1; i >= 0; i--) {
        answer[i] = components;
        int id = breakEdge[i];
        if (dsu.unite(edges[id].first, edges[id].second)) components--;
    }

    for (int i = 0; i < k; i++) {
        if (i > 0) cout << ' ';
        cout << answer[i];
    }
    cout << '\n';
}
```
