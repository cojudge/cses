## Approach

Use the bipartite b-matching network of the unweighted puzzle (source to rows with capacity `a[i]`, rows to columns with capacity 1, columns to sink with capacity `b[j]`), but give each row-to-column edge cost `−c[i][j]`. A minimum-cost flow saturating the demand then maximizes the collected coins; successive shortest paths with Dijkstra and potentials computes it, and the used edges are read back from residual capacities. If the flow cannot saturate the demand, the answer is `-1`.

## Complexity Analysis

- **Time Complexity:** O(flow · E log V) with successive shortest paths, easily fast for n ≤ 50
- **Space Complexity:** O(n²)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

using ll = long long;

struct MinCostMaxFlow {
    struct Edge {
        int to, rev, cap;
        ll cost;
    };
    int n;
    vector<vector<Edge>> graph;
    vector<ll> potential, dist;
    vector<int> prevv, preve;
    explicit MinCostMaxFlow(int n_) : n(n_), graph(n_), potential(n_, 0), dist(n_), prevv(n_), preve(n_) {}
    void addEdge(int fr, int to, int cap, ll cost) {
        Edge a{to, (int)graph[to].size(), cap, cost};
        Edge b{fr, (int)graph[fr].size(), 0, -cost};
        graph[fr].push_back(a);
        graph[to].push_back(b);
    }
    // Returns {flow, cost} with successive shortest paths (Dijkstra
    // with potentials; after each update potential[t] is the true
    // shortest-path cost of the augmentation, as potential[s] is 0).
    pair<ll, ll> minCostFlow(int s, int t, int maxf) {
        ll flow = 0, cost = 0;
        using P = pair<ll, int>;
        while (flow < maxf) {
            priority_queue<P, vector<P>, greater<P>> pq;
            fill(dist.begin(), dist.end(), (ll)4e18);
            dist[s] = 0;
            pq.push({0, s});
            while (!pq.empty()) {
                auto [d, v] = pq.top();
                pq.pop();
                if (dist[v] < d) continue;
                for (int i = 0; i < (int)graph[v].size(); ++i) {
                    Edge& e = graph[v][i];
                    if (e.cap <= 0) continue;
                    ll nd = dist[v] + e.cost + potential[v] - potential[e.to];
                    if (dist[e.to] > nd) {
                        dist[e.to] = nd;
                        prevv[e.to] = v;
                        preve[e.to] = i;
                        pq.push({nd, e.to});
                    }
                }
            }
            if (dist[t] == (ll)4e18) break;
            for (int v = 0; v < n; ++v) {
                if (dist[v] < (ll)4e18) potential[v] += dist[v];
            }
            int d = (int)(maxf - flow);
            for (int v = t; v != s; v = prevv[v]) {
                d = min(d, graph[prevv[v]][preve[v]].cap);
            }
            flow += d;
            cost += (ll)d * potential[t];
            for (int v = t; v != s; v = prevv[v]) {
                Edge& e = graph[prevv[v]][preve[v]];
                e.cap -= d;
                graph[v][e.rev].cap += d;
            }
        }
        return {flow, cost};
    }
    int residualCap(int fr, int to) const {
        for (auto& e : graph[fr]) {
            if (e.to == to) return e.cap;
        }
        return -1;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<int> a(n), b(n);
    ll sumA = 0;
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
        sumA += a[i];
    }
    for (int j = 0; j < n; ++j) cin >> b[j];
    vector<vector<int>> c(n, vector<int>(n));
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j) cin >> c[i][j];

    // Min-cost flow on the bipartite b-matching network with
    // row->column costs -c[i][j]: a minimum-cost flow of value
    // sum(a) maximizes the collected coins.
    int source = 0;
    int rowStart = 1;
    int colStart = 1 + n;
    int sink = 1 + 2 * n;
    MinCostMaxFlow mcmf(sink + 1);
    for (int i = 0; i < n; ++i) mcmf.addEdge(source, rowStart + i, a[i], 0);
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            mcmf.addEdge(rowStart + i, colStart + j, 1, -(ll)c[i][j]);
        }
    }
    for (int j = 0; j < n; ++j) mcmf.addEdge(colStart + j, sink, b[j], 0);

    auto [flow, cost] = mcmf.minCostFlow(source, sink, (int)sumA);
    if (flow != sumA) {
        cout << -1 << '\n';
        return 0;
    }
    cout << -cost << '\n';
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            cout << (mcmf.residualCap(rowStart + i, colStart + j) == 0 ? 'X' : '.');
        }
        cout << '\n';
    }
    return 0;
}
```
