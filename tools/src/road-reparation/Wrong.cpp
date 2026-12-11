#include <bits/stdc++.h>
using namespace std;
// 32-bit total
int p[100005];
int f(int x) { return p[x] == x ? x : p[x] = f(p[x]); }
int main() {
    int n, m; scanf("%d %d", &n, &m);
    vector<array<int,3>> e(m);
    for (auto &x : e) scanf("%d %d %d", &x[1], &x[2], &x[0]);
    sort(e.begin(), e.end());
    for (int i = 1; i <= n; i++) p[i] = i;
    int tot = 0, c = n;
    for (auto &x : e) { int a = f(x[1]), b = f(x[2]); if (a != b) { p[a] = b; tot += x[0]; c--; } }
    if (c == 1) printf("%d\n", tot); else puts("IMPOSSIBLE");
}
