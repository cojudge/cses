## Approach

A necessary city is an articulation point of the connected graph. Run a depth-first search computing discovery times `tin` and lowlink values `low`, where `low[v]` is the earliest discovery time reachable from `v`'s subtree by one back edge. A non-root vertex `p` is an articulation point exactly when some child subtree finishes with `low[child] >= tin[p]` (that subtree has no way back above `p`), and the root of the search tree is one exactly when it has more than one DFS child. The search is iterative with explicit stack frames, because the graph can be a path of 10^5 cities that would overflow a recursive search.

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

    // Articulation points by lowlink values from an iterative depth-first
    // search (explicit frames, since a recursive search would overflow
    // the stack on a path-shaped graph). tin[v] is the discovery time of
    // v and low[v] the earliest discovery time reachable from the subtree
    // of v by one back edge. A finished child v of a non-root parent p
    // makes p an articulation point when low[v] >= tin[p]; the root is
    // one exactly when it has more than one DFS child.
    vector<int> tin(n + 1, 0), low(n + 1, 0), parent(n + 1, 0), parentEdge(n + 1, -1);
    vector<int> children(n + 1, 0);
    vector<char> marked(n + 1, 0);
    struct Frame {
        int u;
        size_t idx;
    };
    vector<Frame> stack;
    int timer = 0;

    for (int start = 1; start <= n; start++) {
        if (tin[start] != 0) continue;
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
                if (tin[v] != 0) {
                    low[u] = min(low[u], tin[v]);
                } else {
                    tin[v] = low[v] = ++timer;
                    parent[v] = u;
                    parentEdge[v] = id;
                    children[u]++;
                    stack.push_back({v, 0});
                }
            } else {
                stack.pop_back();
                int p = parent[u];
                if (p != 0) {
                    if (parent[p] != 0 && low[u] >= tin[p]) marked[p] = 1;
                    low[p] = min(low[p], low[u]);
                }
            }
        }
        if (children[start] > 1) marked[start] = 1;
    }

    vector<int> answer;
    for (int i = 1; i <= n; i++) {
        if (marked[i]) answer.push_back(i);
    }
    cout << answer.size() << '\n';
    for (size_t i = 0; i < answer.size(); i++) {
        if (i > 0) cout << ' ';
        cout << answer[i];
    }
    if (!answer.empty()) cout << '\n';
}
```
