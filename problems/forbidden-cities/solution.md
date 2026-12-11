## Approach

If `c` equals `a` or `b` the answer is clearly `NO`. Otherwise, build the block-cut tree of the graph. Find its biconnected components (blocks) with Tarjan's low-link DFS; the tree has one node per city and one per block, and joins each city to every block containing it. Two cities stay connected after deleting city `c` exactly when `c` does not lie on the path between them in this tree. Inside a block, any two cities are joined by two vertex-disjoint routes, so only cut vertices on the tree path can separate them. Root the block-cut tree and use Euler tour times and an LCA structure: `c` is on the path `a – b` iff `c` is a descendant of `lca(a, b)` and an ancestor of `a` or of `b`. All DFS traversals are iterative because the recursion could be 10^5 deep.

## Complexity Analysis

- **Time Complexity:** O((n + m) + (n + q) log n)
- **Space Complexity:** O((n + m) log n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, q;
    cin >> n >> m >> q;
    vector<vector<pair<int, int>>> adj(n + 1);  // (neighbour, edge id)
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back({b, i});
        adj[b].push_back({a, i});
    }

    // 1) Biconnected components with an iterative Tarjan DFS (edge stack variant via vertex stack).
    //    Block-cut tree: nodes 1..n are cities, nodes n+1.. are blocks; a city joins every block it is in.
    vector<int> tin(n + 1, -1), low(n + 1), parentEdge(n + 1, -1), vertexStack;
    vector<size_t> nextIdx(n + 1, 0);
    vector<vector<int>> tree(n + 1);
    int timer = 0;
    vector<int> dfs = {1};
    tin[1] = low[1] = timer++;
    vertexStack.push_back(1);
    while (!dfs.empty()) {
        int v = dfs.back();
        if (nextIdx[v] < adj[v].size()) {
            auto [u, id] = adj[v][nextIdx[v]++];
            if (id == parentEdge[v]) continue;
            if (tin[u] >= 0) {
                low[v] = min(low[v], tin[u]);
            } else {
                tin[u] = low[u] = timer++;
                parentEdge[u] = id;
                vertexStack.push_back(u);
                dfs.push_back(u);
            }
        } else {
            dfs.pop_back();
            if (dfs.empty()) break;
            int p = dfs.back();
            low[p] = min(low[p], low[v]);
            if (low[v] >= tin[p]) {  // p separates v's subtree: pop one block
                int block = tree.size();
                tree.emplace_back();
                int w;
                do {
                    w = vertexStack.back();
                    vertexStack.pop_back();
                    tree[block].push_back(w);
                    tree[w].push_back(block);
                } while (w != v);
                tree[block].push_back(p);
                tree[p].push_back(block);
            }
        }
    }

    // 2) Root the block-cut tree at city 1; Euler times + binary lifting for "is x on the path a-b".
    int total = tree.size();
    const int LOG = 19;
    vector<vector<int>> up(LOG, vector<int>(total, 1));
    vector<int> depth(total, 0), enter(total), leave(total);
    vector<size_t> pointer(total, 0);
    vector<int> order = {1};
    vector<char> visited(total, 0);
    visited[1] = 1;
    timer = 0;
    enter[1] = timer++;
    while (!order.empty()) {
        int v = order.back();
        if (pointer[v] < tree[v].size()) {
            int u = tree[v][pointer[v]++];
            if (visited[u]) continue;
            visited[u] = 1;
            up[0][u] = v;
            depth[u] = depth[v] + 1;
            enter[u] = timer++;
            order.push_back(u);
        } else {
            leave[v] = timer++;
            order.pop_back();
        }
    }
    for (int j = 1; j < LOG; j++)
        for (int v = 0; v < total; v++) up[j][v] = up[j - 1][up[j - 1][v]];
    auto isAncestor = [&](int u, int v) { return enter[u] <= enter[v] && leave[v] <= leave[u]; };
    auto lca = [&](int a, int b) {
        if (isAncestor(a, b)) return a;
        if (isAncestor(b, a)) return b;
        for (int j = LOG - 1; j >= 0; j--)
            if (!isAncestor(up[j][a], b)) a = up[j][a];
        return up[0][a];
    };

    // 3) Removing city c disconnects a and b iff c lies on the block-cut tree path between them.
    while (q--) {
        int a, b, c;
        cin >> a >> b >> c;
        bool blocked;
        if (c == a || c == b) blocked = true;
        else {
            int l = lca(a, b);
            blocked = isAncestor(l, c) && (isAncestor(c, a) || isAncestor(c, b));
        }
        cout << (blocked ? "NO" : "YES") << '\n';
    }
}
```
