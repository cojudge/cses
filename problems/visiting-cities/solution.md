## Approach

Run Dijkstra from `1` and from `n` on the reversed graph. An edge lies on some shortest `1`-to-`n` route exactly when `dist1[u] + w + distN[v]` equals the optimum distance `D`, and a vertex lies on some shortest route exactly when `dist1[v] + distN[v] = D`; these tight edges form a DAG (distances from `1` strictly increase along them). A city is visited by every shortest route exactly when it dominates `n` in this DAG and postdominates `1`. Immediate dominators in a DAG are computed in one topological pass: the immediate dominator of a vertex is the lowest common ancestor, in the dominator tree built so far, of all its predecessors (binary lifting maintains the growing tree). Intersecting the forward ancestor chain of `n` with the reverse ancestor chain of `1` gives precisely the certainly-visited cities.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n)
- **Space Complexity:** O(n log n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Edge {
    int to;
    int w;
};

vector<long long> dijkstra(int n, const vector<vector<Edge>>& adj, int src) {
    const long long INF = (long long)4e18;
    vector<long long> dist(n + 1, INF);
    using pli = pair<long long, int>;
    priority_queue<pli, vector<pli>, greater<pli>> pq;
    dist[src] = 0;
    pq.push({0, src});
    while (!pq.empty()) {
        auto [d, u] = pq.top();
        pq.pop();
        if (d != dist[u]) continue;
        for (auto e : adj[u]) {
            long long nd = d + e.w;
            if (nd < dist[e.to]) {
                dist[e.to] = nd;
                pq.push({nd, e.to});
            }
        }
    }
    return dist;
}

const int LOG = 19;

// Immediate dominators in a DAG rooted at `root`, processing vertices in
// topological order (starting with the root). The immediate dominator of
// a vertex is the lowest common ancestor, in the dominator tree built so
// far, of all its predecessors. Binary lifting over the dominator tree
// is maintained online as dominators are assigned.
vector<int> dagDominators(const vector<vector<int>>& adj, const vector<vector<int>>& radj,
                          int n, int root, const vector<int>& topo) {
    vector<int> idom(n + 1, 0), depth(n + 1, 0);
    vector<vector<int>> up(LOG, vector<int>(n + 1, 0));
    auto lcaDom = [&](int a, int b) {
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

    idom[root] = root;
    depth[root] = 0;
    for (int j = 0; j < LOG; j++) up[j][root] = root;
    for (int v : topo) {
        if (v == root) continue;
        int newIdom = -1;
        for (int p : radj[v]) {
            if (idom[p] == 0) continue;
            newIdom = (newIdom == -1) ? p : lcaDom(newIdom, p);
        }
        if (newIdom == -1) continue;  // unreachable in this DAG
        idom[v] = newIdom;
        depth[v] = depth[newIdom] + 1;
        up[0][v] = newIdom;
        for (int j = 1; j < LOG; j++) up[j][v] = up[j - 1][ up[j - 1][v] ];
    }
    return idom;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<vector<Edge>> adj(n + 1), radj(n + 1);
    struct OrigEdge {
        int u, v, w;
    };
    vector<OrigEdge> edges;
    edges.reserve(m);
    for (int i = 0; i < m; i++) {
        int a, b, c;
        cin >> a >> b >> c;
        edges.push_back({a, b, c});
        adj[a].push_back({b, c});
        radj[b].push_back({a, c});
    }

    vector<long long> dist1 = dijkstra(n, adj, 1);
    vector<long long> distN = dijkstra(n, radj, n);
    const long long INF = (long long)4e18;
    long long D = dist1[n];

    // The shortest-path DAG: tight edges lying on some shortest 1-n route.
    vector<vector<int>> dag(n + 1), rdag(n + 1);
    for (auto& e : edges) {
        if (dist1[e.u] == INF || distN[e.v] == INF) continue;
        if (dist1[e.u] + e.w + distN[e.v] == D) {
            dag[e.u].push_back(e.v);
            rdag[e.v].push_back(e.u);
        }
    }
    vector<int> relevant;
    for (int v = 1; v <= n; v++) {
        if (dist1[v] != INF && distN[v] != INF && dist1[v] + distN[v] == D) {
            relevant.push_back(v);
        }
    }
    sort(relevant.begin(), relevant.end(),
         [&](int a, int b) { return dist1[a] < dist1[b]; });

    vector<int> idomF = dagDominators(dag, rdag, n, 1, relevant);
    vector<int> revOrder(relevant.rbegin(), relevant.rend());
    vector<int> idomR = dagDominators(rdag, dag, n, n, revOrder);

    vector<char> inF(n + 1, 0), inR(n + 1, 0);
    for (int cur = n; cur != 0;) {
        inF[cur] = 1;
        if (cur == 1) break;
        cur = idomF[cur];
    }
    for (int cur = 1; cur != 0;) {
        inR[cur] = 1;
        if (cur == n) break;
        cur = idomR[cur];
    }
    vector<int> answer;
    for (int v = 1; v <= n; v++) {
        if (inF[v] && inR[v]) answer.push_back(v);
    }
    cout << answer.size() << '\n';
    for (size_t i = 0; i < answer.size(); i++) {
        if (i > 0) cout << ' ';
        cout << answer[i];
    }
    if (!answer.empty()) cout << '\n';
}
```
