#include <bits/stdc++.h>
using namespace std;
// off-by-one in the greedy condition: requires the next coin to be at most s (instead of s + 1)
int main() {
    int n, q; scanf("%d %d", &n, &q); const int G = 30;
    vector<vector<int>> w(G), v(G); vector<vector<long long>> p(G, vector<long long>(1, 0));
    for (int i = 1; i <= n; i++) { long long x; scanf("%lld", &x); int g = 63 - __builtin_clzll(x); w[g].push_back(i); v[g].push_back(x); p[g].push_back(p[g].back() + x); }
    while (q--) { int a, b; scanf("%d %d", &a, &b); long long s = 0;
        for (int g = 0; g < G; g++) { int l = lower_bound(w[g].begin(), w[g].end(), a) - w[g].begin(), r = upper_bound(w[g].begin(), w[g].end(), b) - w[g].begin();
            if (l == r) continue; int mn = *min_element(v[g].begin() + l, v[g].begin() + r); if (mn > s) break; s += p[g][r] - p[g][l]; }
        printf("%lld\n", s + 1); }
}
