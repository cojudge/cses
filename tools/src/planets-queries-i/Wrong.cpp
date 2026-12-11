#include <bits/stdc++.h>
using namespace std;
// only 20 levels: wrong for k >= 2^20
int main() {
    int n, q; scanf("%d %d", &n, &q);
    vector<vector<int>> up(20, vector<int>(n + 1));
    for (int i = 1; i <= n; i++) scanf("%d", &up[0][i]);
    for (int j = 1; j < 20; j++) for (int i = 1; i <= n; i++) up[j][i] = up[j - 1][up[j - 1][i]];
    while (q--) { int x, k; scanf("%d %d", &x, &k); for (int j = 0; j < 20; j++) if (k >> j & 1) x = up[j][x]; printf("%d\n", x); }
}
