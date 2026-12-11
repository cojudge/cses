## Approach

Root the tree at node 1 and use difference counts: for a path between `a` and `b`, add `1` at both endpoints, subtract `1` at their lowest common ancestor, and subtract another `1` at the ancestor's parent. Accumulating these counts bottom-up (each node adds its total into its parent) makes the accumulated value at a node exactly the number of paths passing through that node, because a path contributes to precisely the nodes on the route between its endpoints. Binary lifting supplies each lowest common ancestor in logarithmic time, and the traversal is iterative so a chain-shaped tree is safe.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n)
- **Space Complexity:** O(n log n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }

    // Root the tree at 1 with an iterative walk (a chain-shaped tree would
    // overflow a recursive search). up[v][j] is the 2^j-th ancestor of v.
    const int LOG = 19;  // 2^18 > 2*10^5, covering every possible jump
    vector<array<int, 19>> up(n + 1);
    vector<int> depth(n + 1, 0), parent(n + 1, 0), order;
    order.reserve(n);
    for (int v = 1; v <= n; v++) up[v].fill(0);
    parent[1] = -1;
    vector<int> stack = {1};
    while (!stack.empty()) {
        int u = stack.back();
        stack.pop_back();
        order.push_back(u);
        for (int v : adj[u]) {
            if (v != parent[u]) {
                parent[v] = u;
                depth[v] = depth[u] + 1;
                up[v][0] = u;
                stack.push_back(v);
            }
        }
    }
    for (int j = 1; j < LOG; j++) {
        for (int v = 1; v <= n; v++) {
            int mid = up[v][j - 1];
            up[v][j] = (mid == 0) ? 0 : up[mid][j - 1];
        }
    }

    auto lca = [&](int a, int b) {
        if (depth[a] < depth[b]) swap(a, b);
        int diff = depth[a] - depth[b];
        for (int j = LOG - 1; j >= 0; j--) {
            if (diff & (1 << j)) a = up[a][j];
        }
        if (a == b) return a;
        // Lift both while their 2^j ancestors still differ; afterwards they
        // sit just below the lowest common ancestor.
        for (int j = LOG - 1; j >= 0; j--) {
            if (up[a][j] != up[b][j]) {
                a = up[a][j];
                b = up[b][j];
            }
        }
        return up[a][0];
    };

    // Difference counts on the tree: +1 at both endpoints, -1 at the LCA
    // and -1 at the LCA's parent. A bottom-up subtree sum then counts,
    // for each node, the paths that pass through it.
    vector<int> diff(n + 1, 0);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        int w = lca(a, b);
        diff[a]++;
        diff[b]++;
        diff[w]--;
        if (parent[w] > 0) diff[parent[w]]--;
    }
    for (int i = n - 1; i >= 0; i--) {
        int u = order[i];
        if (parent[u] > 0) diff[parent[u]] += diff[u];
    }

    for (int i = 1; i <= n; i++) {
        if (i > 1) cout << ' ';
        cout << diff[i];
    }
    cout << '\n';
}
```
