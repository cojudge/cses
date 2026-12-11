#include <bits/stdc++.h>
using namespace std;
// accumulates the sum of predecessors in a 32-bit int (overflows on dense graphs)
int main() {
    int n, m; scanf("%d %d", &n, &m);
    vector<vector<int>> in(n);
    for (int i = 0; i < m; i++) { int a, b; scanf("%d %d", &a, &b); in[b - 1].push_back(a - 1); }
    vector<vector<int>> w(1 << n, vector<int>(n)); w[1][0] = 1;
    int full = (1 << n) - 1;
    for (int mask = 1; mask <= full; mask += 2) {
        if ((mask >> (n - 1) & 1) && mask != full) continue;
        for (int v = 1; v < n; v++) if (mask >> v & 1) {
            int t = 0, p = mask ^ (1 << v);
            for (int u : in[v]) if (p >> u & 1) t = (t + w[p][u]) ;
            w[mask][v] = ((t % 1000000007) + 1000000007) % 1000000007;
        }
    }
    printf("%d\n", w[full][n - 1]);
}
