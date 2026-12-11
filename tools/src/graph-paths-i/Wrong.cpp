#include <bits/stdc++.h>
using namespace std;
// multiplies in 32-bit arithmetic before reducing
const int MOD = 1000000007; typedef vector<vector<int>> M;
M mul(const M &a, const M &b) { int n = a.size(); M c(n, vector<int>(n)); for (int i = 0; i < n; i++) for (int t = 0; t < n; t++) for (int j = 0; j < n; j++) c[i][j] = (c[i][j] + a[i][t] * b[t][j]) % MOD; return c; }
int main() { int n, m, k; scanf("%d %d %d", &n, &m, &k); M a(n, vector<int>(n)), r(n, vector<int>(n));
    for (int i = 0; i < m; i++) { int x, y; scanf("%d %d", &x, &y); a[x - 1][y - 1]++; }
    for (int i = 0; i < n; i++) r[i][i] = 1;
    while (k) { if (k & 1) r = mul(r, a); a = mul(a, a); k >>= 1; }
    printf("%d\n", (r[0][n - 1] % MOD + MOD) % MOD); }
