#include <bits/stdc++.h>
using namespace std;

struct Edge {
    int to;
    int w;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<long long> cost(m);
    for (auto& c : cost) cin >> c;

    // Bipartite model: city nodes 0..n-1, company nodes n..n+m-1.
    // A city -> company edge costs the ticket price (buying a ticket),
    // a company -> city edge costs 0 (riding it to that city). A trip
    // between two cities of one company is therefore city -> company
    // (price) -> city (free), and re-entering the same company at the
    // next city pays the price again, as each trip should.
    vector<vector<Edge>> adj(n + m);
    for (int company = 0; company < m; company++) {
        int k;
        cin >> k;
        int compNode = n + company;
        for (int i = 0; i < k; i++) {
            int city;
            cin >> city;
            --city;
            adj[city].push_back({compNode, (int)cost[company]});
            adj[compNode].push_back({city, 0});
        }
    }

    const long long INF = (long long)4e18;
    vector<long long> dist(n + m, INF);
    using pli = pair<long long, int>;
    priority_queue<pli, vector<pli>, greater<pli>> pq;
    dist[0] = 0;
    pq.push({0, 0});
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

    for (int i = 0; i < n; i++) {
        if (i > 0) cout << ' ';
        cout << dist[i];
    }
    cout << '\n';
}
