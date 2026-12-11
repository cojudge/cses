## Approach

A subset has average `a` exactly when the sum of `(x_i - a)` over its elements is zero, regardless of its size — so no size dimension is needed. Count subsets by shifted sum with a 0/1 knapsack DP over the values `x_i - a` (iterating sums in the direction opposite to each shift to avoid reuse), modulo `1\,000\,000\,007`. The answer is the count at shifted sum zero minus one for the empty subset. The shifted-sum range is bounded by `Σ|x_i - a| ≤ 250000`.

## Complexity Analysis

- **Time Complexity:** O(n · Σ|x_i - a|)
- **Space Complexity:** O(Σ|x_i - a|)

## Implementation

```cpp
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
```
