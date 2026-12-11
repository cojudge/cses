#include <bits/stdc++.h>
using namespace std;
// does not allow the empty subarray: leaves are not clamped at 0
struct N { long long s, p, f, b; };
int n, sz; vector<N> t;
N mk(long long v) { return {v, v, v, v}; }
N cb(N l, N r) { return {l.s + r.s, max(l.p, l.s + r.p), max(r.f, r.s + l.f), max({l.b, r.b, l.f + r.p})}; }
int main() {
    int m; scanf("%d %d", &n, &m); sz = 1; while (sz < n) sz <<= 1;
    t.assign(2 * sz, mk(-4e18 / 8));
    for (int i = 0; i < n; i++) { long long v; scanf("%lld", &v); t[sz + i] = mk(v); }
    for (int v = sz - 1; v >= 1; v--) t[v] = cb(t[2 * v], t[2 * v + 1]);
    while (m--) { int k; long long x; scanf("%d %lld", &k, &x); int v = sz + k - 1; t[v] = mk(x); for (v >>= 1; v; v >>= 1) t[v] = cb(t[2 * v], t[2 * v + 1]); printf("%lld\n", t[1].b); }
}
