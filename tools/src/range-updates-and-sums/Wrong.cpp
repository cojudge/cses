#include <bits/stdc++.h>
using namespace std;
// assignment does not clear the pending addition of the node
int n; vector<long long> s, sv, av; vector<char> hs;
void as(int v, int len, long long x) { s[v] = x * len; hs[v] = 1; sv[v] = x; }
void ad(int v, int len, long long x) { s[v] += x * len; av[v] += x; }
void push(int v, int l, int r) { int m = (l + r) / 2;
    if (hs[v]) { as(2 * v, m - l + 1, sv[v]); as(2 * v + 1, r - m, sv[v]); hs[v] = 0; }
    if (av[v]) { ad(2 * v, m - l + 1, av[v]); ad(2 * v + 1, r - m, av[v]); av[v] = 0; } }
void upd(int v, int l, int r, int a, int b, long long x, bool A) {
    if (b < l || r < a) return;
    if (a <= l && r <= b) { if (A) as(v, r - l + 1, x); else ad(v, r - l + 1, x); return; }
    push(v, l, r); int m = (l + r) / 2; upd(2 * v, l, m, a, b, x, A); upd(2 * v + 1, m + 1, r, a, b, x, A); s[v] = s[2 * v] + s[2 * v + 1]; }
long long qry(int v, int l, int r, int a, int b) { if (b < l || r < a) return 0; if (a <= l && r <= b) return s[v]; push(v, l, r); int m = (l + r) / 2; return qry(2 * v, l, m, a, b) + qry(2 * v + 1, m + 1, r, a, b); }
int main() { int q; scanf("%d %d", &n, &q); s.assign(4 * n, 0); sv = av = s; hs.assign(4 * n, 0);
    for (int i = 1; i <= n; i++) { long long v; scanf("%lld", &v); upd(1, 1, n, i, i, v, true); }
    while (q--) { int t, a, b; scanf("%d %d %d", &t, &a, &b); if (t == 3) printf("%lld\n", qry(1, 1, n, a, b)); else { long long x; scanf("%lld", &x); upd(1, 1, n, a, b, x, t == 2); } } }
