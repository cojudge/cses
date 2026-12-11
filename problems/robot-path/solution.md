## Approach

"Some point is visited twice during the first `k` commands" is monotone in `k`, so binary search for the first command `k` during which the robot reaches an old point. To test a prefix, view the moves as axis-parallel segments. Consecutive segments always share a turning point, so double all coordinates and cut the last half unit off every segment except the last one. Then two segments intersect exactly when the robot really revisits a lattice point; all intersections of integer axis-parallel segments happen at lattice points. Detecting any intersection among closed axis-parallel segments takes three checks:
- after sorting horizontal segments by `(y, x1)`, overlaps on a common line appear between neighbours;
- the same holds for vertical segments;
- a sweep over `x` with a Fenwick tree over the active horizontal `y` values finds horizontal/vertical crossings.

Once `k` is known, walk along command `k`: every earlier segment hits it in an interval of distances. The robot stops at the smallest positive distance in any of them, and the answer adds the lengths of the first `k − 1` commands. Coordinates reach `10^11`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n log² n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;

// Closed axis-parallel segment with x1 <= x2 and y1 <= y2.
struct Segment { ll x1, y1, x2, y2; bool horizontal() const { return y1 == y2; } };

int n;
vector<ll> px, py, length;   // P[0..n] are the turning points, P[0] = (0, 0)
vector<int> dirX, dirY;

// Does any pair of the given closed segments share a point?
bool anyIntersection(const vector<Segment>& segs) {
    vector<Segment> hor, ver;
    for (const auto& s : segs) (s.horizontal() ? hor : ver).push_back(s);

    // Overlaps on a common line show up between neighbours after sorting.
    sort(hor.begin(), hor.end(), [](auto& a, auto& b) { return make_pair(a.y1, a.x1) < make_pair(b.y1, b.x1); });
    for (size_t i = 1; i < hor.size(); i++)
        if (hor[i].y1 == hor[i - 1].y1 && hor[i].x1 <= hor[i - 1].x2) return true;
    sort(ver.begin(), ver.end(), [](auto& a, auto& b) { return make_pair(a.x1, a.y1) < make_pair(b.x1, b.y1); });
    for (size_t i = 1; i < ver.size(); i++)
        if (ver[i].x1 == ver[i - 1].x1 && ver[i].y1 <= ver[i - 1].y2) return true;
    if (hor.empty() || ver.empty()) return false;

    // Horizontal/vertical crossings: sweep over x, Fenwick tree over the horizontal y-values.
    vector<ll> ys;
    for (auto& h : hor) ys.push_back(h.y1);
    sort(ys.begin(), ys.end());
    ys.erase(unique(ys.begin(), ys.end()), ys.end());
    vector<int> fenwick(ys.size() + 1, 0);
    auto add = [&](ll y, int delta) {
        for (int i = lower_bound(ys.begin(), ys.end(), y) - ys.begin() + 1; i <= (int)ys.size(); i += i & -i) fenwick[i] += delta;
    };
    auto countBelow = [&](int idx) { int c = 0; for (int i = idx; i > 0; i -= i & -i) c += fenwick[i]; return c; };

    struct Event { ll x; int type; const Segment* s; };   // 0 insert, 1 query, 2 remove
    vector<Event> events;
    for (auto& h : hor) { events.push_back({h.x1, 0, &h}); events.push_back({h.x2, 2, &h}); }
    for (auto& v : ver) events.push_back({v.x1, 1, &v});
    sort(events.begin(), events.end(), [](auto& a, auto& b) { return make_pair(a.x, a.type) < make_pair(b.x, b.type); });
    for (auto& e : events) {
        if (e.type == 0) add(e.s->y1, +1);
        else if (e.type == 2) add(e.s->y1, -1);
        else {
            int lo = lower_bound(ys.begin(), ys.end(), e.s->y1) - ys.begin();
            int hi = upper_bound(ys.begin(), ys.end(), e.s->y2) - ys.begin();
            if (countBelow(hi) - countBelow(lo) > 0) return true;
        }
    }
    return false;
}

// Does the robot revisit a point during the first k commands?
// Coordinates are doubled and every segment except the k-th loses its last half unit,
// so consecutive segments no longer touch while every real revisit remains an intersection.
bool revisitsWithin(int k) {
    vector<Segment> segs;
    for (int i = 1; i <= k; i++) {
        ll ax = 2 * px[i - 1], ay = 2 * py[i - 1], bx = 2 * px[i], by = 2 * py[i];
        if (i < k) { bx -= dirX[i]; by -= dirY[i]; }
        segs.push_back({min(ax, bx), min(ay, by), max(ax, bx), max(ay, by)});
    }
    return anyIntersection(segs);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    cin >> n;
    px.assign(n + 1, 0); py.assign(n + 1, 0); length.assign(n + 1, 0);
    dirX.assign(n + 1, 0); dirY.assign(n + 1, 0);
    for (int i = 1; i <= n; i++) {
        char d;
        cin >> d >> length[i];
        dirX[i] = d == 'R' ? 1 : d == 'L' ? -1 : 0;
        dirY[i] = d == 'U' ? 1 : d == 'D' ? -1 : 0;
        px[i] = px[i - 1] + dirX[i] * length[i];
        py[i] = py[i - 1] + dirY[i] * length[i];
    }

    // Smallest k whose prefix revisits a point (n + 1 if the robot never stops early).
    int lo = 1, hi = n + 1;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (revisitsWithin(mid)) hi = mid;
        else lo = mid + 1;
    }

    ll travelled = 0;
    for (int i = 1; i < lo && i <= n; i++) travelled += length[i];
    if (lo == n + 1) {
        cout << travelled << '\n';
        return 0;
    }

    // During command k the robot stops at the first point (distance t >= 1) already visited.
    int k = lo;
    ll firstHit = LLONG_MAX;
    for (int j = 1; j < k; j++) {
        ll ax = min(px[j - 1], px[j]), bx = max(px[j - 1], px[j]);
        ll ay = min(py[j - 1], py[j]), by = max(py[j - 1], py[j]);
        ll from, to;   // distances along command k that lie on segment j
        if (dirX[k] != 0) {
            if (py[k - 1] < ay || py[k - 1] > by) continue;
            ll t1 = (ax - px[k - 1]) * dirX[k], t2 = (bx - px[k - 1]) * dirX[k];
            from = min(t1, t2); to = max(t1, t2);
        } else {
            if (px[k - 1] < ax || px[k - 1] > bx) continue;
            ll t1 = (ay - py[k - 1]) * dirY[k], t2 = (by - py[k - 1]) * dirY[k];
            from = min(t1, t2); to = max(t1, t2);
        }
        ll t = max(from, 1LL);
        if (t <= to && t <= length[k]) firstHit = min(firstHit, t);
    }
    cout << travelled + firstHit << '\n';
}
```
