#include <bits/stdc++.h>
using namespace std;
// binary lifting is right, but costs are summed in 32-bit ints
int main() {
    int n, q; scanf("%d %d", &n, &q); vector<int> x(n + 1); vector<int> pre(n + 1);
    for (int i = 0; i < n; i++) { scanf("%d", &x[i]); pre[i + 1] = pre[i] + x[i]; }
    const int L = 18; vector<vector<int>> up(L, vector<int>(n + 1)), c(L, vector<int>(n + 1)); vector<int> st;
    for (int i = n - 1; i >= 0; i--) { while (!st.empty() && x[st.back()] <= x[i]) st.pop_back(); up[0][i] = st.empty() ? n : st.back(); c[0][i] = x[i] * (up[0][i] - i); st.push_back(i); }
    up[0][n] = n;
    for (int j = 1; j < L; j++) for (int i = 0; i <= n; i++) { up[j][i] = up[j - 1][up[j - 1][i]]; c[j][i] = c[j - 1][i] + c[j - 1][up[j - 1][i]]; }
    while (q--) { int a, b; scanf("%d %d", &a, &b); a--; b--; int cur = a, t = 0;
        for (int j = L - 1; j >= 0; j--) if (up[j][cur] <= b) { t += c[j][cur]; cur = up[j][cur]; }
        t += x[cur] * (b - cur + 1); printf("%d\n", t - (pre[b + 1] - pre[a])); }
}
