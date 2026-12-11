## Approach

Insert the numbers `1, 2, ..., n` in increasing order. When the new largest number `i` is inserted into a permutation of the previous numbers, it forms an inversion with exactly those existing elements placed after it, so the insertion can add any number `t` of new inversions with `0 ≤ t ≤ i-1`, and every choice gives a distinct permutation. Hence `dp_next[j]` is the sum of `dp_prev[j-t]` over that range — a sliding window of width `i` over the previous row, maintained in O(1) per entry — and after all insertions `dp[k]` is the number of permutations of `n` with exactly `k` inversions, modulo `1\,000\,000\,007`. Only inversion counts up to the requested `k` are tracked.

## Complexity Analysis

- **Time Complexity:** O(nk) for the DP rows (at most about 6·10^7 operations at the maximum size)
- **Space Complexity:** O(k)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

constexpr int MOD = 1'000'000'007;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, k;
    if (!(cin >> n >> k)) return 0;

    // dp_prev[j] = number of permutations of the numbers inserted so
    // far with j inversions. Inserting the next largest number creates
    // t = 0..i-1 new inversions, depending on how many existing
    // elements end up after it, so dp_next is a sliding window sum of
    // dp_prev of width i.
    vector<int> dp_prev(k + 1, 0), dp_next(k + 1, 0);
    dp_prev[0] = 1;
    for (int i = 1; i <= n; ++i) {
        long long window = 0;
        for (int j = 0; j <= k; ++j) {
            window += dp_prev[j];
            if (window >= MOD) window -= MOD;
            if (j - i >= 0) {
                window -= dp_prev[j - i];
                if (window < 0) window += MOD;
            }
            dp_next[j] = (int)window;
        }
        dp_prev.swap(dp_next);
    }
    cout << dp_prev[k] << '\n';
    return 0;
}
```
