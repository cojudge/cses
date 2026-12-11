#include <bits/stdc++.h>
using namespace std;
// treats the value bounds as exclusive at the lower end (c < x[i] <= d)
int main() {
    int n, q; scanf("%d %d", &n, &q); vector<int> x(n + 1); for (int i = 1; i <= n; i++) scanf("%d", &x[i]);
    vector<int> v(x.begin() + 1, x.end()); sort(v.begin(), v.end()); v.erase(unique(v.begin(), v.end()), v.end()); int m = v.size();
    vector<array<int,3>> ev; vector<int> lo(q), hi(q); vector<long long> ans(q);
    for (int i = 0; i < q; i++) { int a, b, c, d; scanf("%d %d %d %d", &a, &b, &c, &d);
        lo[i] = upper_bound(v.begin(), v.end(), c) - v.begin(); hi[i] = upper_bound(v.begin(), v.end(), d) - v.begin();
        ev.push_back({b, 1, i}); if (a > 1) ev.push_back({a - 1, -1, i}); }
    sort(ev.begin(), ev.end()); vector<int> f(m + 1); int ins = 0;
    auto cnt = [&](int i) { int s = 0; for (; i > 0; i -= i & -i) s += f[i]; return s; };
    for (auto &e : ev) { while (ins < e[0]) { ins++; for (int i = lower_bound(v.begin(), v.end(), x[ins]) - v.begin() + 1; i <= m; i += i & -i) f[i]++; }
        ans[e[2]] += e[1] * (cnt(hi[e[2]]) - cnt(lo[e[2]])); }
    for (auto a : ans) printf("%lld\n", a);
}
