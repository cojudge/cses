#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    const int LOG = 30;  // 2^30 > 10^9
    // jump[j][v] = planet reached from v after 2^j teleports
    vector<vector<int>> jump(LOG, vector<int>(n + 1));
    for (int v = 1; v <= n; v++) cin >> jump[0][v];
    for (int j = 1; j < LOG; j++)
        for (int v = 1; v <= n; v++)
            jump[j][v] = jump[j - 1][jump[j - 1][v]];

    while (q--) {
        int x;
        long long k;
        cin >> x >> k;
        for (int j = 0; j < LOG; j++)
            if (k & (1LL << j)) x = jump[j][x];
        cout << x << '\n';
    }
}
