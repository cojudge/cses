#include <bits/stdc++.h>
using namespace std;
// 32-bit distances overflow
int main() {
    int n, m; scanf("%d %d", &n, &m);
    vector<vector<pair<int,int>>> g(n + 1);
    for (int i = 0; i < m; i++) { int a, b, c; scanf("%d %d %d", &a, &b, &c); g[a].push_back({b, c}); }
    vector<int> d(n + 1, INT_MAX); d[1] = 0;
    priority_queue<pair<int,int>, vector<pair<int,int>>, greater<>> pq; pq.push({0, 1});
    while (!pq.empty()) {
        auto [dd, v] = pq.top(); pq.pop();
        if (dd != d[v]) continue;
        for (auto [u, c] : g[v]) if (dd + c < d[u]) { d[u] = dd + c; pq.push({d[u], u}); }
    }
    for (int v = 1; v <= n; v++) printf("%d ", d[v]);
    printf("\n");
}
