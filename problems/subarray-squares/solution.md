## Approach

Let `S` be the prefix sums and `dp[t][i]` the minimum cost of splitting the first `i` elements into `t` subarrays. The last cut after position `j` gives `dp[t][i] = min_j dp[t-1][j] + (S[i] - S[j])^2`; expanding the square turns the inner minimum into lines `y = (-2 * S[j]) * X + (dp[t-1][j] + S[j]^2)` evaluated at `X = S[i]`, plus `S[i]^2`. All values are positive, so prefix sums strictly increase: slopes arrive in decreasing order and queries in increasing order, and a deque convex hull trick maintains the lower envelope in amortized constant time per step, with exact `__int128` cross-multiplication for redundancy tests. Costs fit in 64 bits (at most about 9·10^16).

## Complexity Analysis

- **Time Complexity:** O(k · n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Line {
    long long m, b;  // y = m * x + b
    long long eval(long long x) const { return m * x + b; }
};

// True when the middle line is unnecessary between the other two.
// Slopes are strictly decreasing (prefix sums strictly increase), so the
// cross-multiplication below can be done exactly in __int128.
bool isBad(const Line& l1, const Line& l2, const Line& l3) {
    __int128 left = __int128(l2.b - l1.b) * (l2.m - l3.m);
    __int128 right = __int128(l3.b - l2.b) * (l1.m - l2.m);
    return left >= right;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, k;
    if (!(cin >> n >> k)) return 0;
    vector<long long> prefix(n + 1, 0);
    for (int i = 1; i <= n; i++) {
        long long x;
        cin >> x;
        prefix[i] = prefix[i - 1] + x;
    }

    const long long INF = (long long)4e18;
    vector<long long> prev(n + 1, INF), curr(n + 1, INF);
    prev[0] = 0;

    // Layer by layer over the number of subarrays. With S the prefix
    // sums, cutting after j last gives
    //   curr[i] = S[i]^2 + min_j (prev[j] + S[j]^2 - 2 * S[j] * S[i]),
    // a minimum of lines slope -2 * S[j], intercept prev[j] + S[j]^2,
    // queried at X = S[i]. Slopes arrive decreasing and queries are
    // increasing, so a deque hull works in amortized O(1) per step.
    for (int layer = 1; layer <= k; layer++) {
        fill(curr.begin(), curr.end(), INF);
        deque<Line> hull;
        for (int i = 1; i <= n; i++) {
            int j = i - 1;  // newest possible previous cut
            if (prev[j] != INF) {
                Line nw{-2 * prefix[j], prev[j] + prefix[j] * prefix[j]};
                while (hull.size() >= 2
                       && isBad(hull[hull.size() - 2], hull[hull.size() - 1], nw)) {
                    hull.pop_back();
                }
                hull.push_back(nw);
            }
            if (!hull.empty()) {
                long long x = prefix[i];
                while (hull.size() >= 2 && hull[1].eval(x) <= hull[0].eval(x)) {
                    hull.pop_front();
                }
                curr[i] = hull[0].eval(x) + x * x;
            }
        }
        prev.swap(curr);
    }
    cout << prev[n] << '\n';
}
```
