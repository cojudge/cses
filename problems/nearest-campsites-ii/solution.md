## Approach

For a free campsite `q`, split the reserved campsites by the quadrant they lie in relative to `q`. In the quadrant determined by signs `(sx, sy)`, the Manhattan distance becomes the linear form `(sx*xp + sy*yp) - (sx*xq + sy*yq)`, so the closest reserved campsite there minimises `sx*xp + sy*yp` subject to the quadrant's `x` and `y` constraints. Each of the four quadrants is answered offline for all queries at once: sort reserved and free points by `x` in the sweep direction, insert reserved points as they enter the `x` range into a segment tree over compressed `y` coordinates storing the minimum linear form, and query the `y` range of the quadrant. Taking the best of the four quadrants per free campsite gives its nearest-reserved distance.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n) for the four sweeps with segment-tree updates and queries
- **Space Complexity:** O(n + m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Point {
    int x, y, idx;
};

struct SegTree {
    int size;
    const int INF = INT_MAX / 2;
    vector<int> tree;
    explicit SegTree(int n = 0) { init(n); }
    void init(int n) {
        size = 1;
        while (size < n) size <<= 1;
        tree.assign(2 * size, INF);
    }
    void point_update(int pos, int value) {
        int p = pos + size;
        if (value >= tree[p]) return;
        tree[p] = value;
        for (p >>= 1; p >= 1; p >>= 1) {
            int nv = min(tree[2 * p], tree[2 * p + 1]);
            if (tree[p] == nv) break;
            tree[p] = nv;
        }
    }
    int range_min(int l, int r) const {
        if (l > r) return INF;
        l += size;
        r += size;
        int res = INF;
        while (l <= r) {
            if (l & 1) res = min(res, tree[l++]);
            if (!(r & 1)) res = min(res, tree[r--]);
            l >>= 1;
            r >>= 1;
        }
        return res;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<Point> reserved(n), free_pts(m);
    for (int i = 0; i < n; ++i) cin >> reserved[i].x >> reserved[i].y, reserved[i].idx = i;
    for (int i = 0; i < m; ++i) cin >> free_pts[i].x >> free_pts[i].y, free_pts[i].idx = i;

    vector<int> ys;
    ys.reserve(n);
    for (auto& p : reserved) ys.push_back(p.y);
    sort(ys.begin(), ys.end());
    ys.erase(unique(ys.begin(), ys.end()), ys.end());
    int yn = (int)ys.size();

    const int INF_INT = INT_MAX;
    vector<int> answer(m, INF_INT);

    // Four quadrant sweeps. For signs (sx, sy), reserved points in
    // the quadrant sx*(xp-xq) >= 0, sy*(yp-yq) >= 0 have Manhattan
    // distance (sx*xp + sy*yp) - (sx*xq + sy*yq); minimising the
    // distance there means minimising sx*xp + sy*yp.
    for (int sx : {1, -1}) {
        for (int sy : {1, -1}) {
            vector<Point> res_sorted = reserved, free_sorted = free_pts;
            auto by_x = [](const Point& a, const Point& b) { return a.x < b.x; };
            auto by_x_desc = [](const Point& a, const Point& b) { return a.x > b.x; };
            if (sx == 1) {
                sort(res_sorted.begin(), res_sorted.end(), by_x_desc);
                sort(free_sorted.begin(), free_sorted.end(), by_x_desc);
            } else {
                sort(res_sorted.begin(), res_sorted.end(), by_x);
                sort(free_sorted.begin(), free_sorted.end(), by_x);
            }
            SegTree seg(yn);
            size_t p = 0;
            for (const Point& q : free_sorted) {
                while (p < res_sorted.size()
                       && (sx == 1 ? res_sorted[p].x >= q.x : res_sorted[p].x <= q.x)) {
                    int yidx = lower_bound(ys.begin(), ys.end(), res_sorted[p].y) - ys.begin();
                    seg.point_update(yidx, sx * res_sorted[p].x + sy * res_sorted[p].y);
                    ++p;
                }
                int best;
                if (sy == 1) {
                    int l = lower_bound(ys.begin(), ys.end(), q.y) - ys.begin();
                    best = seg.range_min(l, yn - 1);
                } else {
                    int r = int(upper_bound(ys.begin(), ys.end(), q.y) - ys.begin()) - 1;
                    best = seg.range_min(0, r);
                }
                if (best < seg.INF) {
                    int dist = best - (sx * q.x + sy * q.y);
                    answer[q.idx] = min(answer[q.idx], dist);
                }
            }
        }
    }

    for (int i = 0; i < m; ++i) {
        if (i) cout << ' ';
        cout << answer[i];
    }
    cout << '\n';
    return 0;
}
```
