#include <bits/stdc++.h>
using namespace std;
// reports -1 for any positive cycle reachable from 1, even if it cannot reach n
int main() {
    int n, m; scanf("%d %d", &n, &m);
    vector<int> a(m), b(m); vector<long long> x(m);
    for (int i = 0; i < m; i++) scanf("%d %d %lld", &a[i], &b[i], &x[i]);
    vector<long long> d(n + 1, LLONG_MIN); d[1] = 0;
    for (int r = 1; r <= n; r++) for (int i = 0; i < m; i++)
        if (d[a[i]] != LLONG_MIN && d[a[i]] + x[i] > d[b[i]]) { d[b[i]] = d[a[i]] + x[i]; if (r == n) { puts("-1"); return 0; } }
    printf("%lld\n", d[n]);
}
