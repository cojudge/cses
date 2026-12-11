#include <bits/stdc++.h>
using namespace std;
// same segment tree, but values are stored in 32-bit ints
struct N { int s, p, f, b; };
N cb(N l, N r) { return {l.s + r.s, max(l.p, l.s + r.p), max(r.f, r.s + l.f), max({l.b, r.b, l.f + r.p})}; }
int n, sz; vector<N> t;
int main() {
    int q; scanf("%d %d", &n, &q); sz = 1; while (sz < n) sz <<= 1; t.assign(2 * sz, {0, 0, 0, 0});
    for (int i = 0; i < n; i++) { int v; scanf("%d", &v); int c = max(0, v); t[sz + i] = {v, c, c, c}; }
    for (int v = sz - 1; v; v--) t[v] = cb(t[2 * v], t[2 * v + 1]);
    while (q--) { int a, b; scanf("%d %d", &a, &b); int l = a - 1 + sz, r = b + sz; N A{0, 0, 0, 0}, B{0, 0, 0, 0};
        while (l < r) { if (l & 1) A = cb(A, t[l++]); if (r & 1) B = cb(t[--r], B); l >>= 1; r >>= 1; }
        printf("%d\n", cb(A, B).b); }
}
