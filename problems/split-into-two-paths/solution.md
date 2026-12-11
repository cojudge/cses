## Approach

A cover of the DAG's vertices by `k` directed paths corresponds to a matching of size `n - k` in the bipartite graph that splits each vertex into a left and a right copy, with an edge `u_left -> v_right` for every DAG edge `u -> v` (matched edges link consecutive path vertices). So two paths suffice exactly when a matching of size at least `n - 2` exists. Hopcroft-Karp finds a maximum matching, stopping early once `n - 2` matches are reached; following matched edges then recovers the (at most two) paths. If the maximum matching is smaller, the minimum path cover has more than two paths and the answer is `NO`.

## Complexity Analysis

- **Time Complexity:** O(m √n) for the Hopcroft-Karp matching
- **Space Complexity:** O(n + m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct HopcroftKarp {
    int nLeft, nRight;
    vector<vector<int>> adj;
    vector<int> dist, pairU, pairV;
    vector<int> qbuf;
    static const int INF = 1e9;

    HopcroftKarp(int nLeft, int nRight)
        : nLeft(nLeft), nRight(nRight), adj(nLeft + 1), dist(nLeft + 1),
          pairU(nLeft + 1, 0), pairV(nRight + 1, 0), qbuf(nLeft + 1) {}

    void addEdge(int u, int v) { adj[u].push_back(v); }

    bool bfs() {
        int qh = 0, qt = 0;
        for (int u = 1; u <= nLeft; u++) {
            if (pairU[u] == 0) {
                dist[u] = 0;
                qbuf[qt++] = u;
            } else {
                dist[u] = INF;
            }
        }
        dist[0] = INF;
        while (qh < qt) {
            int u = qbuf[qh++];
            if (dist[u] < dist[0]) {
                for (int v : adj[u]) {
                    int pu = pairV[v];
                    if (dist[pu] == INF) {
                        dist[pu] = dist[u] + 1;
                        qbuf[qt++] = pu;
                    }
                }
            }
        }
        return dist[0] != INF;
    }

    bool dfs(int u) {
        if (u == 0) return true;
        for (int v : adj[u]) {
            int pu = pairV[v];
            if (dist[pu] == dist[u] + 1 && dfs(pu)) {
                pairU[u] = v;
                pairV[v] = u;
                return true;
            }
        }
        dist[u] = INF;
        return false;
    }

    // Maximum matching, stopping early once `target` matches are found.
    int maxMatching(int target) {
        int matching = 0;
        while (matching < target && bfs()) {
            for (int u = 1; u <= nLeft; u++) {
                if (pairU[u] == 0 && dfs(u)) {
                    matching++;
                    if (matching >= target) break;
                }
            }
        }
        return matching;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    HopcroftKarp hk(n, n);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        hk.addEdge(a, b);
    }

    int target = max(n - 2, 0);
    int matching = hk.maxMatching(target);
    if (matching < target) {
        cout << "NO\n";
        return 0;
    }

    // The matched edges form vertex-disjoint directed paths covering all
    // vertices; with `matching` edges there are n - matching paths
    // (exactly two when the target was reached).
    vector<vector<int>> paths;
    for (int v = 1; v <= n; v++) {
        if (hk.pairV[v] == 0) {
            vector<int> path;
            for (int cur = v; cur != 0; cur = hk.pairU[cur]) path.push_back(cur);
            paths.push_back(move(path));
        }
    }
    while ((int)paths.size() < 2) paths.push_back({});

    cout << "YES\n";
    for (int i = 0; i < 2; i++) {
        cout << paths[i].size();
        for (int v : paths[i]) cout << ' ' << v;
        cout << '\n';
    }
}
```
