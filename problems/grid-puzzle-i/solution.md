## Approach

Model the choice as a flow network: a source connects to each row with capacity `a[i]`, each row to each column with capacity 1, and each column to a sink with capacity `b[j]`. Integrality of flow gives a 0/1 matrix whose row and column sums match the demands exactly when the maximum flow saturates both sides; the used row-to-column edges are read back from residual capacities. If the sums differ or the flow falls short, the answer is `-1`.

## Complexity Analysis

- **Time Complexity:** O(maxflow) with Dinic on a unit-capacity bipartite network, easily fast for n ≤ 50
- **Space Complexity:** O(n²)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Dinic {
    struct Edge {
        int to, rev, cap;
    };
    int n;
    vector<vector<Edge>> graph;
    vector<int> level, it;
    explicit Dinic(int n_) : n(n_), graph(n_), level(n_), it(n_) {}
    void addEdge(int fr, int to, int cap) {
        Edge a{to, (int)graph[to].size(), cap};
        Edge b{fr, (int)graph[fr].size(), 0};
        graph[fr].push_back(a);
        graph[to].push_back(b);
    }
    bool bfs(int s, int t) {
        fill(level.begin(), level.end(), -1);
        queue<int> q;
        level[s] = 0;
        q.push(s);
        while (!q.empty()) {
            int v = q.front();
            q.pop();
            for (auto& e : graph[v]) {
                if (e.cap > 0 && level[e.to] < 0) {
                    level[e.to] = level[v] + 1;
                    q.push(e.to);
                }
            }
        }
        return level[t] >= 0;
    }
    int dfs(int v, int t, int f) {
        if (v == t) return f;
        for (int& i = it[v]; i < (int)graph[v].size(); ++i) {
            Edge& e = graph[v][i];
            if (e.cap > 0 && level[v] < level[e.to]) {
                int d = dfs(e.to, t, min(f, e.cap));
                if (d > 0) {
                    e.cap -= d;
                    graph[e.to][e.rev].cap += d;
                    return d;
                }
            }
        }
        return 0;
    }
    int maxFlow(int s, int t) {
        int flow = 0;
        while (bfs(s, t)) {
            fill(it.begin(), it.end(), 0);
            int f;
            while ((f = dfs(s, t, INT_MAX)) > 0) flow += f;
        }
        return flow;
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
    long long sumA = 0, sumB = 0;
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
        sumA += a[i];
    }
    for (int j = 0; j < n; ++j) {
        cin >> b[j];
        sumB += b[j];
    }
    if (sumA != sumB) {
        cout << -1 << '\n';
        return 0;
    }

    // Bipartite b-matching: source -> rows (capacity a[i]), rows to
    // columns (capacity 1), columns -> sink (capacity b[j]). The
    // residual row->column capacities reveal the chosen cells.
    int source = 0;
    int rowStart = 1;
    int colStart = 1 + n;
    int sink = 1 + 2 * n;
    Dinic dinic(sink + 1);
    for (int i = 0; i < n; ++i) dinic.addEdge(source, rowStart + i, a[i]);
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            dinic.addEdge(rowStart + i, colStart + j, 1);
        }
    }
    for (int j = 0; j < n; ++j) dinic.addEdge(colStart + j, sink, b[j]);

    int flow = dinic.maxFlow(source, sink);
    if (flow != sumA) {
        cout << -1 << '\n';
        return 0;
    }
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            cout << (dinic.residualCap(rowStart + i, colStart + j) == 0 ? 'X' : '.');
        }
        cout << '\n';
    }
    return 0;
}
```
