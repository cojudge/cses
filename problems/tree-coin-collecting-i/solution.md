## Approach

Root the tree at `1` and let `w` be the LCA of `a` and `b`. Any `a`-to-`b` walk visiting a coin meets the direct `a`-`b` path at some node `x` and makes a there-and-back detour to the nearest coin reachable from `x` without first stepping along the path, so the answer is `dist(a, b) + 2 * (minimum detour distance over path nodes)` (a coin on the path itself gives detour `0`). Precompute `down[v]` (nearest coin in `v`'s subtree) and `upDist[v]` (nearest coin outside it). For a node `x` on the `a`-chain below `w`, its detour value excluding the child towards `a` is captured by `H[child]`, the best detour from `parent[child]` avoiding child's subtree; binary lifting stores minima of `H` over ancestor chains, so the best detour along each side chain up to `w` (excluding `w`) is a range-minimum query. Detours from `w` itself exclude both the `a`-side and `b`-side child subtrees (but may use `upDist[w]`), and endpoints use `down[a]`/`down[b]`.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n log n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const int LOG = 19;
const int INF_INT = 1000000000;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    if (!(cin >> n >> q)) return 0;
    vector<int> coin(n + 1);
    for (int i = 1; i <= n; i++) cin >> coin[i];
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }

    // Root the tree at 1 iteratively: parent/depth, binary lifting, and a
    // preorder whose reverse is a postorder.
    vector<int> parent(n + 1, 0), depth(n + 1, 0), order;
    order.reserve(n);
    {
        vector<int> stack = {1};
        parent[1] = -1;
        while (!stack.empty()) {
            int u = stack.back();
            stack.pop_back();
            order.push_back(u);
            for (int v : adj[u]) {
                if (v != parent[u]) {
                    parent[v] = u;
                    depth[v] = depth[u] + 1;
                    stack.push_back(v);
                }
            }
        }
    }
    vector<vector<int>> up(LOG, vector<int>(n + 1, 0));
    for (int v = 1; v <= n; v++) up[0][v] = parent[v] > 0 ? parent[v] : v;
    for (int j = 1; j < LOG; j++) {
        for (int v = 1; v <= n; v++) up[j][v] = up[j - 1][ up[j - 1][v] ];
    }
    auto lca = [&](int a, int b) {
        if (depth[a] < depth[b]) swap(a, b);
        int diff = depth[a] - depth[b];
        for (int j = 0; j < LOG; j++) {
            if (diff & (1 << j)) a = up[j][a];
        }
        if (a == b) return a;
        for (int j = LOG - 1; j >= 0; j--) {
            if (up[j][a] != up[j][b]) {
                a = up[j][a];
                b = up[j][b];
            }
        }
        return up[0][a];
    };
    auto jumpUp = [&](int v, int steps) {
        for (int j = 0; j < LOG; j++) {
            if (steps & (1 << j)) v = up[j][v];
        }
        return v;
    };

    // down[v]: distance to the closest coin in v's subtree.
    // upDist[v]: distance to the closest coin outside v's subtree.
    vector<int> down(n + 1, INF_INT), upDist(n + 1, INF_INT);
    for (int i = n - 1; i >= 0; i--) {
        int u = order[i];
        if (coin[u]) down[u] = 0;
        for (int v : adj[u]) {
            if (v != parent[u]) down[u] = min(down[u], down[v] + 1);
        }
    }
    for (int u : order) {
        for (int v : adj[u]) {
            if (v == parent[u]) continue;
            int best = upDist[u];
            for (int w : adj[u]) {
                if (w != parent[u] && w != v) best = min(best, down[w] + 1);
            }
            if (coin[u]) best = min(best, 0);
            upDist[v] = best >= INF_INT ? INF_INT : best + 1;
        }
    }

    // H[v] (v != root): the best detour distance from parent[v] when the
    // subtree of v is excluded (coin at parent[v], or in another child
    // subtree of parent[v]). Binary lifting stores minima of H over
    // ancestor chains, so the best detour along the chain from a node up
    // to (but excluding) an ancestor is a range-minimum query.
    vector<int> H(n + 1, INF_INT);
    for (int v = 1; v <= n; v++) {
        int p = parent[v];
        if (p <= 0) continue;
        int best = coin[p] ? 0 : INF_INT;
        for (int w : adj[p]) {
            if (parent[w] == p && w != v) best = min(best, down[w] + 1);
        }
        H[v] = best;
    }
    vector<vector<int>> mn(LOG, vector<int>(n + 1, INF_INT));
    for (int v = 1; v <= n; v++) mn[0][v] = H[v];
    for (int j = 1; j < LOG; j++) {
        for (int v = 1; v <= n; v++) {
            mn[j][v] = min(mn[j - 1][v], mn[j - 1][ up[j - 1][v] ]);
        }
    }
    auto chainMin = [&](int v, int steps) {
        int res = INF_INT;
        int cur = v;
        int bit = 0;
        while (steps > 0) {
            if (steps & 1) {
                res = min(res, mn[bit][cur]);
                cur = up[bit][cur];
            }
            steps >>= 1;
            bit++;
        }
        return res;
    };

    while (q--) {
        int a, b;
        cin >> a >> b;
        int w = lca(a, b);
        int base = depth[a] + depth[b] - 2 * depth[w];
        int da = depth[a] - depth[w];
        int db = depth[b] - depth[w];

        // Detour from w itself, avoiding both the a-side and b-side child
        // subtrees (the outside-subtree coin via upDist[w] is allowed).
        int childA = da >= 1 ? jumpUp(a, da - 1) : -1;
        int childB = db >= 1 ? jumpUp(b, db - 1) : -1;
        int detour = upDist[w];
        if (coin[w]) detour = min(detour, 0);
        for (int nb : adj[w]) {
            if (parent[nb] == w && nb != childA && nb != childB) {
                detour = min(detour, down[nb] + 1);
            }
        }
        // Detours meeting the a-chain or b-chain at interior points are
        // captured by the H chain minima; endpoints by down[a]/down[b].
        if (da >= 1) {
            detour = min(detour, down[a]);
            detour = min(detour, chainMin(a, da));
        }
        if (db >= 1) {
            detour = min(detour, down[b]);
            detour = min(detour, chainMin(b, db));
        }
        cout << base + 2 * detour << '\n';
    }
}
```
