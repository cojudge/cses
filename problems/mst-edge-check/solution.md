## Approach

Compute any minimum spanning tree with Kruskal's algorithm; its edges qualify trivially. For an edge outside the tree, swapping it with a maximum-weight edge on the tree path between its endpoints gives another spanning tree, which is minimum exactly when the two weights are equal — and by the cut/cycle properties of MSTs, that equality is also necessary for the edge to appear in some MST. Maximum edge weights on tree paths are answered for all non-tree edges with binary lifting (jump pointers storing both the 2^j-th ancestor and the maximum edge weight on the jump), after an iterative traversal of the tree.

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

    // Kruskal: pick any MST, recording which edges were chosen.
    vector<Edge> sorted = edges;
    sort(sorted.begin(), sorted.end(),
         [](const Edge& a, const Edge& b) { return a.w < b.w; });
    DSU dsu(n);
    vector<char> inMst(m, 0);
    vector<vector<pair<int, int>>> tree(n + 1);  // (to, weight)
    for (auto& e : sorted) {
        if (dsu.unite(e.u, e.v)) {
            inMst[e.idx] = 1;
            tree[e.u].push_back({e.v, e.w});
            tree[e.v].push_back({e.u, e.w});
        }
    }

    // Binary lifting over the MST (iterative stack traversal).
    upTable.assign(LOG, vector<int>(n + 1, 0));
    mxTable.assign(LOG, vector<int>(n + 1, 0));
    depthArr.assign(n + 1, 0);
    vector<int> stack = {1};
    vector<char> seen(n + 1, 0);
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
    for (int j = 1; j < LOG; j++) {
        for (int v = 1; v <= n; v++) {
            int mid = upTable[j - 1][v];
            upTable[j][v] = mid == 0 ? v : upTable[j - 1][mid];
            mxTable[j][v] = max(mxTable[j - 1][v], mid == 0 ? 0 : mxTable[j - 1][mid]);
        }
    }

    // An MST edge qualifies trivially. A non-tree edge (u, v, w) can be
    // swapped with a maximum-weight edge on the tree path u-v, so it lies
    // in some MST exactly when w equals that maximum.
    for (auto& e : edges) {
        bool ok = inMst[e.idx] || e.w == pathMax(e.u, e.v);
        cout << (ok ? "YES\n" : "NO\n");
    }
}
```
