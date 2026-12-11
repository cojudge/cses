#include <bits/stdc++.h>
using namespace std;
// treats every type-1 query as planting a tree (adds +1 even if there already is one)
int n; vector<vector<int>> f;
void add(int y, int x, int d) { for (int i = y; i <= n; i += i & -i) for (int j = x; j <= n; j += j & -j) f[i][j] += d; }
int pre(int y, int x) { int s = 0; for (int i = y; i > 0; i -= i & -i) for (int j = x; j > 0; j -= j & -j) s += f[i][j]; return s; }
int main() {
    int q; scanf("%d %d", &n, &q); f.assign(n + 1, vector<int>(n + 1)); char buf[1005];
    for (int r = 1; r <= n; r++) { scanf("%s", buf); for (int c = 1; c <= n; c++) if (buf[c - 1] == '*') add(r, c, 1); }
    while (q--) { int t; scanf("%d", &t);
        if (t == 1) { int y, x; scanf("%d %d", &y, &x); add(y, x, 1); }
        else { int a, b, c, d; scanf("%d %d %d %d", &a, &b, &c, &d); printf("%d\n", pre(c, d) - pre(a - 1, d) - pre(c, b - 1) + pre(a - 1, b - 1)); } }
}
