## Approach

Compute one MST `T0` with Kruskal's algorithm and its total weight `W`. Edges already in `T0` answer `W`. Forcing a non-tree edge `e` into a spanning tree creates exactly one cycle — the tree path between its endpoints plus `e` — and the cheapest spanning tree containing `e` drops a maximum-weight edge of that cycle, giving `W + w(e) - maxEdgeOnPath(e)`. Maximum edge weights on tree paths are answered for all edges with binary lifting (jump pointers storing both the 2^j-th ancestor and the maximum edge weight on the jump) over an iterative traversal of `T0`.

## Complexity Analysis

- **Time Complexity:** O(m log m + m log n)
- **Space Complexity:** O(n log n)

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

struct Edge {
    int u, v, w, idx;
};

const int LOG = 19;
vector<vector<int>> upTable, mxTable;
vector<int> depthArr;

int pathMax(int u, int v) {
    int res = 0;
    if (depthArr[u] < depthArr[v]) swap(u, v);
    int diff = depthArr[u] - depthArr[v];
    for (int j = 0; j < LOG; j++) {
        if (diff & (1 << j)) {
            res = max(res, mxTable[j][u]);
            u = upTable[j][u];
        }
    }
    if (u == v) return res;
    for (int j = LOG - 1; j >= 0; j--) {
        if (upTable[j][u] != upTable[j][v]) {
            res = max({res, mxTable[j][u], mxTable[j][v]});
            u = upTable[j][u];
            v = upTable[j][v];
        }
    }
    res = max({res, mxTable[0][u], mxTable[0][v]});
    return res;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<Edge> edges(m);
    for (int i = 0; i < m; i++) {
        cin >> edges[i].u >> edges[i].v >> edges[i].w;
        edges[i].idx = i;
    }

    // One fixed MST T0 via Kruskal, with its total weight.
    vector<Edge> sorted = edges;
    sort(sorted.begin(), sorted.end(),
         [](const Edge& a, const Edge& b) { return a.w < b.w; });
    DSU dsu(n);
    vector<char> inMst(m, 0);
    vector<vector<pair<int, int>>> tree(n + 1);
    long long total = 0;
    for (auto& e : sorted) {
        if (dsu.unite(e.u, e.v)) {
            inMst[e.idx] = 1;
            total += e.w;
            tree[e.u].push_back({e.v, e.w});
            tree[e.v].push_back({e.u, e.w});
        }
    }

    // Binary lifting over T0 for path-maximum queries (iterative stack).
    upTable.assign(LOG, vector<int>(n + 1, 0));
    mxTable.assign(LOG, vector<int>(n + 1, 0));
    depthArr.assign(n + 1, 0);
    {
        vector<char> seen(n + 1, 0);
        vector<int> stack = {1};
        seen[1] = 1;
        upTable[0][1] = 1;
        while (!stack.empty()) {
            int u = stack.back();
            stack.pop_back();
            for (auto [v, w] : tree[u]) {
                if (!seen[v]) {
                    seen[v] = 1;
                    depthArr[v] = depthArr[u] + 1;
                    upTable[0][v] = u;
                    mxTable[0][v] = w;
                    stack.push_back(v);
                }
            }
        }
    }
    for (int j = 1; j < LOG; j++) {
        for (int v = 1; v <= n; v++) {
            int mid = upTable[j - 1][v];
            upTable[j][v] = mid == 0 ? v : upTable[j - 1][mid];
            mxTable[j][v] = max(mxTable[j - 1][v], mid == 0 ? 0 : mxTable[j - 1][mid]);
        }
    }

    // Forcing a non-tree edge e creates exactly one cycle (its tree
    // path plus e); dropping the maximum-weight edge of that cycle
    // gives the cheapest spanning tree containing e.
    for (auto& e : edges) {
        long long ans = inMst[e.idx] ? total : total + e.w - pathMax(e.u, e.v);
        cout << ans << '\n';
    }
}
```
