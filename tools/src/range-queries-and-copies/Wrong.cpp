#include <bits/stdc++.h>
using namespace std;
// "copies" share the same tree, and updates modify nodes in place (no path copying)
int n; vector<int> Lc, Rc; vector<long long> S;
int build(vector<long long> &t, int l, int r) { int v = S.size(); S.push_back(0); Lc.push_back(0); Rc.push_back(0);
    if (l == r) { S[v] = t[l]; return v; } int m = (l + r) / 2; int a = build(t, l, m), b = build(t, m + 1, r); Lc[v] = a; Rc[v] = b; S[v] = S[a] + S[b]; return v; }
void upd(int v, int l, int r, int p, long long x) { if (l == r) { S[v] = x; return; } int m = (l + r) / 2; if (p <= m) upd(Lc[v], l, m, p, x); else upd(Rc[v], m + 1, r, p, x); S[v] = S[Lc[v]] + S[Rc[v]]; }
long long qry(int v, int l, int r, int a, int b) { if (b < l || r < a) return 0; if (a <= l && r <= b) return S[v]; int m = (l + r) / 2; return qry(Lc[v], l, m, a, b) + qry(Rc[v], m + 1, r, a, b); }
int main() { int q; scanf("%d %d", &n, &q); vector<long long> t(n + 1); for (int i = 1; i <= n; i++) scanf("%lld", &t[i]);
    vector<int> root = {0, build(t, 1, n)};
    while (q--) { int ty, k; scanf("%d %d", &ty, &k);
        if (ty == 1) { int a; long long x; scanf("%d %lld", &a, &x); upd(root[k], 1, n, a, x); }
        else if (ty == 2) { int a, b; scanf("%d %d", &a, &b); printf("%lld\n", qry(root[k], 1, n, a, b)); }
        else root.push_back(root[k]); } }
