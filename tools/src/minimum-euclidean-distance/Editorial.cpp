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
