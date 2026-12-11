## Approach

Root the tree at node 1 and precompute depths plus binary lifting ancestors, so the lowest common ancestor of any two nodes can be found in logarithmic time: lift the deeper node to the other's depth, then lift both together while their `2^j` ancestors still differ. Every path between `a` and `b` goes up from `a` to their lowest common ancestor `w` and back down to `b`, giving the distance `depth[a] + depth[b] - 2 * depth[w]`.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n log n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }

    // up[v][j] = ancestor of v that is 2^j levels higher (0 = none).
    // 2^18 > 2*10^5, so 19 levels cover every possible jump.
    const int LOG = 19;
    vector<array<int, 19>> up(n + 1);
    vector<int> depth(n + 1, 0), parent(n + 1, 0);
    for (int v = 1; v <= n; v++) up[v].fill(0);

    // Iterative walk from node 1 setting depths and direct parents
    // (no recursion on a chain-shaped tree).
    parent[1] = -1;
    vector<int> stack = {1};
    while (!stack.empty()) {
        int u = stack.back();
        stack.pop_back();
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

    auto jumpUp = [&](int node, int steps) {
        for (int j = 0; j < LOG; j++) {
            if (steps & (1 << j)) node = up[node][j];
        }
        return node;
    };

    auto lca = [&](int a, int b) {
        if (depth[a] < depth[b]) swap(a, b);
        a = jumpUp(a, depth[a] - depth[b]);  // now depth[a] == depth[b]
        if (a == b) return a;
        // Lift both while their 2^j ancestors still differ; afterwards
        // they sit just below the lowest common ancestor.
        for (int j = LOG - 1; j >= 0; j--) {
            if (up[a][j] != up[b][j]) {
                a = up[a][j];
                b = up[b][j];
            }
        }
        return up[a][0];
    };

    while (q--) {
        int a, b;
        cin >> a >> b;
        int w = lca(a, b);
        // The path a-b climbs from a to w and from b to w.
        cout << depth[a] + depth[b] - 2 * depth[w] << '\n';
    }
}
```
