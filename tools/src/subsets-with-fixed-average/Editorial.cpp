#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    const int MOD = 1000000007;
    int n, a;
    if (!(cin >> n >> a)) return 0;
    vector<int> x(n);
    int maxAbs = 0;
    for (int i = 0; i < n; i++) {
        cin >> x[i];
        maxAbs += abs(x[i] - a);
    }

    // A subset has average a iff sum of (x_i - a) over it is 0, so we
    // only need subset-sum counts over the shifted values (the subset
    // size does not need to be tracked separately).
    int W = 2 * maxAbs + 1;
    int OFF = maxAbs;
    vector<int> dp(W, 0);
    dp[OFF] = 1;
    for (int v : x) {
        int d = v - a;
        if (d >= 0) {
            for (int s = W - 1 - d; s >= 0; s--) {
                if (dp[s]) {
                    dp[s + d] += dp[s];
                    if (dp[s + d] >= MOD) dp[s + d] -= MOD;
                }
            }
        } else {
            int ad = -d;
            for (int s = ad; s < W; s++) {
                if (dp[s]) {
                    dp[s - ad] += dp[s];
                    if (dp[s - ad] >= MOD) dp[s - ad] -= MOD;
                }
            }
        }
    }
    int ans = dp[OFF] - 1;  // exclude the empty subset
    if (ans < 0) ans += MOD;
    cout << ans << '\n';
}
