#include <bits/stdc++.h>
using namespace std;
// Bellman-Ford only from node 1: misses cycles not reachable from node 1
int main() {
    int n, m; scanf("%d %d", &n, &m);
    vector<int> a(m), b(m); vector<long long> c(m);
    for (int i = 0; i < m; i++) scanf("%d %d %lld", &a[i], &b[i], &c[i]);
    const long long INF = LLONG_MAX / 4;
    vector<long long> d(n + 1, INF); vector<int> p(n + 1); d[1] = 0; int x = -1;
    for (int r = 0; r < n; r++) { x = -1; for (int i = 0; i < m; i++) if (d[a[i]] < INF && d[a[i]] + c[i] < d[b[i]]) { d[b[i]] = d[a[i]] + c[i]; p[b[i]] = a[i]; x = b[i]; } }
    if (x == -1) { puts("NO"); return 0; }
    for (int i = 0; i < n; i++) x = p[x];
    vector<int> cy = {x}; for (int v = p[x]; v != x; v = p[v]) cy.push_back(v); cy.push_back(x);
    reverse(cy.begin(), cy.end()); puts("YES"); for (int v : cy) printf("%d ", v); puts("");
}
