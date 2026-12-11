## Approach

This is a bounded knapsack: `dp[w]` is the maximum number of pages obtainable by spending exactly `w`. Binary splitting turns each book's copies (capped by what the budget allows) into bundles of `1, 2, 4, …` copies — every feasible copy count is a sum of distinct bundle sizes — after which a standard descending 0/1 knapsack over the bundles gives the optimum for the full budget.

## Complexity Analysis

- **Time Complexity:** O(x · Σ log kᵢ) for the bundle knapsack loops
- **Space Complexity:** O(x)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, x;
    if (!(cin >> n >> x)) return 0;
    vector<int> h(n), s(n), k(n);
    for (int i = 0; i < n; ++i) cin >> h[i];
    for (int i = 0; i < n; ++i) cin >> s[i];
    for (int i = 0; i < n; ++i) cin >> k[i];

    // Binary splitting: the copies of a book that the budget can
    // afford are grouped into bundles of 1, 2, 4, ... copies. Every
    // feasible number of copies is a sum of some of these bundle
    // sizes, so a 0/1 knapsack over the bundles solves the bounded
    // knapsack. dp[w] is the best page count spending exactly w
    // (the descending loop uses each bundle at most once).
    vector<int> dp(x + 1, 0);
    for (int i = 0; i < n; ++i) {
        int copies = min(k[i], x / h[i]);
        int bundle = 1;
        while (copies > 0) {
            int take = min(bundle, copies);
            int weight = take * h[i];
            int value = take * s[i];
            for (int w = x - weight; w >= 0; --w) {
                dp[w + weight] = max(dp[w + weight], dp[w] + value);
            }
            copies -= take;
            bundle <<= 1;
        }
    }

    cout << dp[x] << '\n';
    return 0;
}
```
