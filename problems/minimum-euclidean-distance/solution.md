## Approach

Sort the points by `x` and sweep from left to right, keeping the best squared distance `D` found so far and `d = ⌈√D⌉`. Keep the points whose `x` is at most `d` to the left of the current point in a balanced tree ordered by `y`; points further left are removed with a pointer that only moves forward. A closer partner of the current point must lie in that tree with `y` in `[y − d, y + d]`. That `d × 2d` box can only contain O(1) points that are all at least `√D` apart, so each point is compared with a constant number of candidates. All arithmetic stays in integers: squared distances reach `8·10^18`, which still fits in a signed 64-bit integer. Rounding the square root up only makes the window slightly larger, so no candidate is missed.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;

ll ceilSqrt(ll value) {
    ll root = (ll)sqrtl((long double)value);
    while (root > 0 && root * root > value) root--;
    while (root * root < value) root++;
    return root;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    vector<pair<ll, ll>> points(n);  // (x, y)
    for (auto& [x, y] : points) cin >> x >> y;
    sort(points.begin(), points.end());

    ll best = LLONG_MAX;          // best squared distance so far
    set<pair<ll, ll>> window;     // points near the sweep line, ordered by (y, x)
    int oldest = 0;               // first point (in x order) still in the window
    for (int i = 0; i < n; i++) {
        auto [x, y] = points[i];
        ll reach = best == LLONG_MAX ? LLONG_MAX : ceilSqrt(best);

        // Drop points too far to the left to beat the current best.
        while (oldest < i && x - points[oldest].first > reach) {
            window.erase({points[oldest].second, points[oldest].first});
            oldest++;
        }

        // Only points with y in [y - reach, y + reach] can be closer.
        ll low = reach == LLONG_MAX ? LLONG_MIN : y - reach;
        for (auto it = window.lower_bound({low, LLONG_MIN}); it != window.end(); ++it) {
            if (reach != LLONG_MAX && it->first > y + reach) break;
            ll dx = x - it->second, dy = y - it->first;
            best = min(best, dx * dx + dy * dy);
        }
        window.insert({y, x});
    }
    cout << best << '\n';
}
```
