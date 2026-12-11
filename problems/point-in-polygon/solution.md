## Approach

Handle the boundary first: the point lies on an edge exactly when its cross product with the edge is zero and it falls within the edge's coordinate ranges. For the remaining points, cast a horizontal ray to the right and count crossings with a half-open vertex rule (exactly one endpoint strictly above the point's `y`), which counts each polygon vertex once and also handles horizontal edges. The crossing abscissa is compared against the point's `x` by cross-multiplying the fraction — an exact integer comparison, flipping the inequality with the sign of the edge's `dy` — so no floating point is involved. An odd crossing count means inside, an even count outside.

## Complexity Analysis

- **Time Complexity:** O(n · m)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

using i128 = __int128_t;

struct Point {
    long long x, y;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<Point> poly(n);
    for (auto& p : poly) cin >> p.x >> p.y;

    while (m--) {
        Point q;
        cin >> q.x >> q.y;
        bool onBoundary = false;
        bool inside = false;
        for (int i = 0; i < n; i++) {
            Point a = poly[i];
            Point b = poly[(i + 1) % n];

            // Boundary: q is collinear with the edge (exact cross product,
            // computed in __int128) and between its endpoints.
            i128 cross = i128(b.x - a.x) * (q.y - a.y) - i128(b.y - a.y) * (q.x - a.x);
            if (cross == 0
                && q.x >= min(a.x, b.x) && q.x <= max(a.x, b.x)
                && q.y >= min(a.y, b.y) && q.y <= max(a.y, b.y)) {
                onBoundary = true;
                break;
            }

            // Cast a ray from q towards +infinity in x. With the
            // half-open rule (exactly one endpoint strictly above q.y)
            // every vertex is counted once. The intersection abscissa
            // a.x + (q.y - a.y) * (b.x - a.x) / (b.y - a.y) is compared
            // against q.x by cross-multiplication, flipping the
            // inequality when b.y - a.y is negative.
            if ((a.y > q.y) != (b.y > q.y)) {
                i128 dy = i128(b.y - a.y);
                i128 lhs = i128(q.x - a.x) * dy;
                i128 rhs = i128(q.y - a.y) * (b.x - a.x);
                bool rayCrosses = (dy > 0) ? (lhs < rhs) : (lhs > rhs);
                if (rayCrosses) inside = !inside;
            }
        }
        cout << (onBoundary ? "BOUNDARY" : inside ? "INSIDE" : "OUTSIDE") << '\n';
    }
}
```
