#include <bits/stdc++.h>
using namespace std;
// off by one: adds 0, 1, 2, ... instead of 1, 2, 3, ...
int n; vector<long long> s, f, d, t;
void ap(int v, int l, int r, long long a, long long b) { long long len = r - l + 1; s[v] += a * len + b * len * (len - 1) / 2; f[v] += a; d[v] += b; }
void push(int v, int l, int r) { if (!f[v] && !d[v]) return; int m = (l + r) / 2; ap(2 * v, l, m, f[v], d[v]); ap(2 * v + 1, m + 1, r, f[v] + d[v] * (m - l + 1), d[v]); f[v] = d[v] = 0; }
void build(int v, int l, int r) { if (l == r) { s[v] = t[l]; return; } int m = (l + r) / 2; build(2 * v, l, m); build(2 * v + 1, m + 1, r); s[v] = s[2 * v] + s[2 * v + 1]; }
void upd(int v, int l, int r, int a, int b) { if (b < l || r < a) return; if (a <= l && r <= b) { ap(v, l, r, l - a, 1); return; } push(v, l, r); int m = (l + r) / 2; upd(2 * v, l, m, a, b); upd(2 * v + 1, m + 1, r, a, b); s[v] = s[2 * v] + s[2 * v + 1]; }
long long qry(int v, int l, int r, int a, int b) { if (b < l || r < a) return 0; if (a <= l && r <= b) return s[v]; push(v, l, r); int m = (l + r) / 2; return qry(2 * v, l, m, a, b) + qry(2 * v + 1, m + 1, r, a, b); }
int main() { int q; scanf("%d %d", &n, &q); s.assign(4 * n, 0); f = d = s; t.assign(n + 1, 0);
    for (int i = 1; i <= n; i++) scanf("%lld", &t[i]); build(1, 1, n);
    while (q--) { int ty, a, b; scanf("%d %d %d", &ty, &a, &b); if (ty == 1) upd(1, 1, n, a, b); else printf("%lld\n", qry(1, 1, n, a, b)); } }
