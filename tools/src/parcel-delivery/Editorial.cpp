#include <bits/stdc++.h>
using namespace std;

struct Arc {
    int to, capacity;
    long long cost;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    vector<Arc> arcs;  // arc i and arc i ^ 1 are each other's residual reverse
    for (int i = 0; i < m; i++) {
        int a, b, r;
        long long c;
        cin >> a >> b >> r >> c;
        arcs.push_back({b, r, c});
        arcs.push_back({a, 0, -c});
    }
    vector<int> from(arcs.size());
    for (int i = 0; i < m; i++) {
        from[2 * i] = arcs[2 * i + 1].to;
        from[2 * i + 1] = arcs[2 * i].to;
    }

    const long long INF = LLONG_MAX / 4;
    int delivered = 0;
    long long totalCost = 0;
    while (delivered < k) {
        // Bellman-Ford on the residual graph (reverse arcs have negative costs).
        vector<long long> dist(n + 1, INF);
        vector<int> lastArc(n + 1, -1);
        dist[1] = 0;
        for (int round = 0; round < n - 1; round++) {
            bool changed = false;
            for (size_t e = 0; e < arcs.size(); e++) {
                if (arcs[e].capacity == 0 || dist[from[e]] == INF) continue;
                if (dist[from[e]] + arcs[e].cost < dist[arcs[e].to]) {
                    dist[arcs[e].to] = dist[from[e]] + arcs[e].cost;
                    lastArc[arcs[e].to] = e;
                    changed = true;
                }
            }
            if (!changed) break;
        }
        if (dist[n] == INF) break;  // no more augmenting paths

        // Push as much as the path allows, but not more than the parcels still left.
        int amount = k - delivered;
        for (int v = n; v != 1; v = from[lastArc[v]]) amount = min(amount, arcs[lastArc[v]].capacity);
        for (int v = n; v != 1; v = from[lastArc[v]]) {
            arcs[lastArc[v]].capacity -= amount;
            arcs[lastArc[v] ^ 1].capacity += amount;
        }
        delivered += amount;
        totalCost += amount * dist[n];
    }
    cout << (delivered < k ? -1 : totalCost) << '\n';
}
