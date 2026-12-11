#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<int> from(m), to(m);
    vector<long long> weight(m);
    for (int i = 0; i < m; i++) cin >> from[i] >> to[i] >> weight[i];

    // All distances start at 0: like a virtual source with a 0-edge to every node,
    // so negative cycles anywhere in the graph are detected.
    vector<long long> dist(n + 1, 0);
    vector<int> pred(n + 1, 0);
    int relaxedNode = -1;
    for (int round = 1; round <= n; round++) {
        relaxedNode = -1;
        for (int i = 0; i < m; i++) {
            if (dist[from[i]] + weight[i] < dist[to[i]]) {
                dist[to[i]] = dist[from[i]] + weight[i];
                pred[to[i]] = from[i];
                relaxedNode = to[i];
            }
        }
        if (relaxedNode == -1) break;  // converged: no negative cycle
    }
    if (relaxedNode == -1) {
        cout << "NO\n";
        return 0;
    }

    // relaxedNode may hang off the cycle; n predecessor steps surely land on it.
    int onCycle = relaxedNode;
    for (int i = 0; i < n; i++) onCycle = pred[onCycle];

    // Walk the predecessor links once around the cycle (this lists it backwards).
    vector<int> cycle = {onCycle};
    for (int v = pred[onCycle]; v != onCycle; v = pred[v]) cycle.push_back(v);
    cycle.push_back(onCycle);
    reverse(cycle.begin(), cycle.end());

    cout << "YES\n";
    for (size_t i = 0; i < cycle.size(); i++) cout << cycle[i] << (i + 1 == cycle.size() ? '\n' : ' ');
}
