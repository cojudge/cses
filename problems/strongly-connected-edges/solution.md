## Approach

A strongly connected orientation exists exactly when the undirected graph is connected and bridgeless (Robbins' theorem). Orient the edges of a depth-first search tree away from the root, and every back edge toward its ancestor: in a bridgeless connected graph every vertex can then reach the root by following back edges up from its subtree, and the root can reach every vertex down the tree, so the orientation is strongly connected. Lowlink values from the same iterative DFS detect bridges, and a second DFS root detects disconnectedness; either condition makes the answer `IMPOSSIBLE`. The search uses explicit stack frames so deep graphs are safe.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<vector<pair<int, int>>> adj(n + 1);  // (to, edge id)
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back({b, i});
        adj[b].push_back({a, i});
    }

    // Iterative DFS (explicit frames): orient tree edges away from the
    // root and back edges toward their ancestor. Lowlink values detect
    // bridges; a strongly connected orientation exists iff the graph is
    // connected and bridgeless (Robbins' theorem).
    vector<int> tin(n + 1, 0), low(n + 1, 0), parent(n + 1, 0), parentEdge(n + 1, -1);
    vector<int> dirFrom(m, -1), dirTo(m, -1);
    struct Frame {
        int u;
        size_t idx;
    };
    vector<Frame> stack;
    int timer = 0;
    int roots = 0;
    bool hasBridge = false;

    for (int start = 1; start <= n; start++) {
        if (tin[start] != 0) continue;
        roots++;
        tin[start] = low[start] = ++timer;
        parent[start] = 0;
        parentEdge[start] = -1;
        stack.push_back({start, 0});
        while (!stack.empty()) {
            Frame& fr = stack.back();
            int u = fr.u;
            if (fr.idx < adj[u].size()) {
                auto [v, id] = adj[u][fr.idx++];
                if (id == parentEdge[u]) continue;
                if (tin[v] == 0) {
                    tin[v] = low[v] = ++timer;
                    parent[v] = u;
                    parentEdge[v] = id;
                    dirFrom[id] = u;
                    dirTo[id] = v;
                    stack.push_back({v, 0});
                } else if (tin[v] < tin[u]) {
                    dirFrom[id] = u;
                    dirTo[id] = v;
                    low[u] = min(low[u], tin[v]);
                }
            } else {
                stack.pop_back();
                int p = parent[u];
                if (p != 0) {
                    if (low[u] > tin[p]) hasBridge = true;
                    low[p] = min(low[p], low[u]);
                }
            }
        }
    }

    if (hasBridge || roots > 1) {
        cout << "IMPOSSIBLE\n";
        return 0;
    }
    for (int i = 0; i < m; i++) {
        cout << dirFrom[i] << ' ' << dirTo[i] << '\n';
    }
}
```
