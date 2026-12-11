## Approach

Build a bipartite graph with one node per city and one per company. From a city, an edge to each company serving it costs that company's ticket price (buying a ticket); from a company node, edges to all its cities cost `0` (riding the ticket to any of them). A trip between two cities of the same company is then a two-edge path costing exactly the ticket price, and switching companies at an intermediate city pays the new company's price, matching the per-trip cost model. Dijkstra's algorithm from city `1` on this graph (which has size linear in the total number of company-city incidences) gives the cheapest cost to every city, with distances in 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O((n + m + Σk) log (n + m))
- **Space Complexity:** O(n + m + Σk)

## Implementation

```cpp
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
```
