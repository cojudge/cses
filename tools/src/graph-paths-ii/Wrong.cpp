#include <bits/stdc++.h>
using namespace std;
// puts 0 on the diagonal of the weight matrix: computes "at most k edges"
const long long N = LLONG_MAX; typedef vector<vector<long long>> M;
M mp(const M &a, const M &b) { int n = a.size(); M c(n, vector<long long>(n, N)); for (int i = 0; i < n; i++) for (int t = 0; t < n; t++) if (a[i][t] != N) for (int j = 0; j < n; j++) if (b[t][j] != N) c[i][j] = min(c[i][j], a[i][t] + b[t][j]); return c; }
int main() { int n, m; long long k; cin >> n >> m >> k; M w(n, vector<long long>(n, N)), r(n, vector<long long>(n, N));
    for (int i = 0; i < m; i++) { int a, b; long long c; cin >> a >> b >> c; w[a - 1][b - 1] = min(w[a - 1][b - 1], c); }
    for (int i = 0; i < n; i++) { w[i][i] = 0; r[i][i] = 0; }
    while (k) { if (k & 1) r = mp(r, w); w = mp(w, w); k >>= 1; }
    cout << (r[0][n - 1] == N ? -1 : r[0][n - 1]) << '\n'; }
