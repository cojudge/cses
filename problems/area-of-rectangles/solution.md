## Approach

Sweep a vertical line over the sorted x-coordinates of all left and right rectangle sides. Between two consecutive event coordinates the set of rectangles crossing the sweep line does not change. So the area in that slab is the total covered length on the sweep line times the slab width. Compress the y-coordinates and build a segment tree over the elementary intervals between consecutive distinct y values. Each node stores how many rectangles cover its whole range, plus the covered length inside its range. That length is the full range if the count is positive, otherwise the sum of its children (0 for a leaf). A left side adds `+1` on its y-range and a right side `−1`. Because every `−1` matches an earlier `+1` on exactly the same nodes, no lazy propagation is needed. The area reaches `4·10^12`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;

vector<ll> ys;            // distinct y-coordinates; elementary interval i is [ys[i], ys[i+1])
vector<int> coverCount;   // rectangles covering the whole node range
vector<ll> coveredLength; // covered length inside the node range

void update(int node, int lo, int hi, int l, int r, int delta) {
    if (r <= lo || hi <= l) return;
    if (l <= lo && hi <= r) {
        coverCount[node] += delta;
    } else {
        int mid = (lo + hi) / 2;
        update(2 * node, lo, mid, l, r, delta);
        update(2 * node + 1, mid, hi, l, r, delta);
    }
    if (coverCount[node] > 0) coveredLength[node] = ys[hi] - ys[lo];
    else if (hi - lo == 1) coveredLength[node] = 0;
    else coveredLength[node] = coveredLength[2 * node] + coveredLength[2 * node + 1];
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    struct Event { ll x; int delta; ll yLow, yHigh; };
    vector<Event> events;
    for (int i = 0; i < n; i++) {
        ll x1, y1, x2, y2;
        cin >> x1 >> y1 >> x2 >> y2;
        events.push_back({x1, +1, y1, y2});   // left side: rectangle starts
        events.push_back({x2, -1, y1, y2});   // right side: rectangle ends
        ys.push_back(y1);
        ys.push_back(y2);
    }
    sort(ys.begin(), ys.end());
    ys.erase(unique(ys.begin(), ys.end()), ys.end());
    int intervals = ys.size() - 1;
    coverCount.assign(4 * intervals, 0);
    coveredLength.assign(4 * intervals, 0);

    sort(events.begin(), events.end(), [](const Event& a, const Event& b) { return a.x < b.x; });
    ll area = 0;
    for (size_t i = 0; i < events.size(); i++) {
        if (i > 0) area += coveredLength[1] * (events[i].x - events[i - 1].x);  // slab since last event
        int l = lower_bound(ys.begin(), ys.end(), events[i].yLow) - ys.begin();
        int r = lower_bound(ys.begin(), ys.end(), events[i].yHigh) - ys.begin();
        update(1, 0, intervals, l, r, events[i].delta);
    }
    cout << area << '\n';
}
```
