#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    // Residual graph: arc 2i is teleporter i (capacity 1, cost 1), arc 2i+1 its reverse.
    vector<int> from(2 * m), to(2 * m), capacity(2 * m), cost(2 * m);
    vector<vector<int>> out(n + 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        from[2 * i] = a, to[2 * i] = b, capacity[2 * i] = 1, cost[2 * i] = 1;
        from[2 * i + 1] = b, to[2 * i + 1] = a, capacity[2 * i + 1] = 0, cost[2 * i + 1] = -1;
        out[a].push_back(2 * i);
        out[b].push_back(2 * i + 1);
    }

    // Successive shortest paths: k augmentations of one unit each (Bellman-Ford handles cost -1 arcs).
    const int INF = INT_MAX / 2;
    long long coins = 0;
    for (int day = 0; day < k; day++) {
        vector<int> dist(n + 1, INF), lastArc(n + 1, -1);
        dist[1] = 0;
        for (int round = 0; round < n - 1; round++) {
            bool changed = false;
            for (int e = 0; e < 2 * m; e++)
                if (capacity[e] && dist[from[e]] < INF && dist[from[e]] + cost[e] < dist[to[e]]) {
                    dist[to[e]] = dist[from[e]] + cost[e];
                    lastArc[to[e]] = e;
                    changed = true;
                }
            if (!changed) break;
        }
        if (dist[n] >= INF) {
            cout << -1 << '\n';
            return 0;
        }
        for (int v = n; v != 1; v = from[lastArc[v]]) {
            capacity[lastArc[v]]--;
            capacity[lastArc[v] ^ 1]++;
        }
        coins += dist[n];
    }

    // Decompose the flow: a teleporter is used iff its forward arc has capacity 0.
    vector<vector<int>> usedOut(n + 1);
    for (int i = 0; i < m; i++)
        if (capacity[2 * i] == 0) usedOut[from[2 * i]].push_back(to[2 * i]);
    cout << coins << '\n';
    for (int day = 0; day < k; day++) {
        vector<int> route = {1};
        while (route.back() != n) {
            int v = route.back();
            int next = usedOut[v].back();  // flow conservation guarantees one is left
            usedOut[v].pop_back();
            route.push_back(next);
        }
        cout << route.size() << '\n';
        for (size_t i = 0; i < route.size(); i++) cout << route[i] << (i + 1 == route.size() ? '\n' : ' ');
    }
}
