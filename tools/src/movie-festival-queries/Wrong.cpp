#include <bits/stdc++.h>
using namespace std;
// requires the last movie to end strictly before the leaving time
int main() {
    const int T = 1000001; int n, q; scanf("%d %d", &n, &q);
    vector<int> f(T + 2, INT_MAX);
    for (int i = 0; i < n; i++) { int s, e; scanf("%d %d", &s, &e); f[s] = min(f[s], e); }
    for (int t = T - 1; t >= 1; t--) f[t] = min(f[t], f[t + 1]);
    const int L = 20; vector<vector<int>> up(L, vector<int>(T + 2));
    for (int t = 1; t <= T + 1; t++) up[0][t] = f[t] == INT_MAX ? T + 1 : f[t];
    for (int j = 1; j < L; j++) for (int t = 1; t <= T + 1; t++) up[j][t] = up[j - 1][up[j - 1][t]];
    while (q--) { int a, b; scanf("%d %d", &a, &b); int c = 0, t = a;
        for (int j = L - 1; j >= 0; j--) if (up[j][t] < b) { t = up[j][t]; c += 1 << j; }
        printf("%d\n", c); }
}
