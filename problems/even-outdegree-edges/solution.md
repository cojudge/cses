## Approach

Orient edges during a depth-first search so that parity is fixed bottom-up. Back edges are oriented toward their ancestor immediately. When a node finishes, all of its incident edges except the tree edge to its parent are already oriented, so that last edge is directed to make the node's outdegree parity even: upward if the current parity is odd, downward otherwise. Only the DFS root has no remaining edge to fix, and its final parity equals the parity of its component's edge count (outdegrees in a component sum to that count), so a component is feasible exactly when it has an even number of edges. The search is iterative with explicit stack frames.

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

    // Iterative DFS. Back edges are oriented toward their ancestor at
    // once. When a node finishes, every incident edge except its tree
    // edge to its parent is already oriented, so that edge's direction
    // is chosen to make the node's outdegree even. The root of each DFS
    // tree ends with odd outdegree parity exactly when its component
    // has an odd number of edges, which cannot be repaired.
    vector<int> tin(n + 1, 0), parent(n + 1, 0), parentEdge(n + 1, -1);
    vector<int> dirFrom(m, -1), dirTo(m, -1);
    vector<char> outParity(n + 1, 0);
    struct Frame {
        int u;
        size_t idx;
    };
    vector<Frame> stack;
    int timer = 0;
    bool impossible = false;

    for (int start = 1; start <= n; start++) {
        if (tin[start] != 0) continue;
        tin[start] = ++timer;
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
                    tin[v] = ++timer;
                    parent[v] = u;
                    parentEdge[v] = id;
                    stack.push_back({v, 0});
                } else if (tin[v] < tin[u]) {
                    dirFrom[id] = u;
                    dirTo[id] = v;
                    outParity[u] ^= 1;
                }
            } else {
                stack.pop_back();
                int p = parent[u];
                if (p != 0) {
                    int eid = parentEdge[u];
                    if (outParity[u]) {
                        dirFrom[eid] = u;
                        dirTo[eid] = p;
                        outParity[u] = 0;
                    } else {
                        dirFrom[eid] = p;
                        dirTo[eid] = u;
                        outParity[p] ^= 1;
                    }
                } else if (outParity[u]) {
                    impossible = true;
                }
            }
        }
    }

    if (impossible) {
        cout << "IMPOSSIBLE\n";
        return 0;
    }
    for (int i = 0; i < m; i++) {
        cout << dirFrom[i] << ' ' << dirTo[i] << '\n';
    }
}
```
