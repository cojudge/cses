#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<vector<pair<int, int>>> adj(n + 1);  // (to, edge id)
    vector<pair<int, int>> road(m);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        road[i] = {a, b};
        adj[a].push_back({b, i});
        adj[b].push_back({a, i});
    }

    // Bridges by lowlink values from an iterative depth-first search.
    // A recursive search would overflow the stack on a path-shaped graph,
    // so the DFS stack holds explicit frames with the next neighbour
    // index to explore. tin[v] is the discovery time of v and low[v] the
    // earliest discovery time reachable from the subtree of v by one
    // back edge; when a child subtree finishes with low[child] >
    // tin[parent], the tree edge to that child is a bridge.
    vector<int> tin(n + 1, 0), low(n + 1, 0), parent(n + 1, 0), parentEdge(n + 1, -1);
    struct Frame {
        int u;
        size_t idx;
    };
    vector<Frame> stack;
    vector<int> bridges;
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
                    stack.push_back({v, 0});
                }
            } else {
                stack.pop_back();
                int p = parent[u];
                if (p != 0) {
                    if (low[u] > tin[p]) bridges.push_back(parentEdge[u]);
                    low[p] = min(low[p], low[u]);
                }
            }
        }
    }

    cout << bridges.size() << '\n';
    for (int id : bridges) {
        cout << road[id].first << ' ' << road[id].second << '\n';
    }
}
