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
