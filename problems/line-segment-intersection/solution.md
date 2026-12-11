## Approach

Compute the four orientation signs from cross products. In the general case the segments intersect exactly when the endpoints of each segment lie on opposite sides of the line through the other segment (`o1 != o2` and `o3 != o4`). Collinear configurations (an orientation of zero, meaning an endpoint lies on the other segment's line) are handled separately by checking that the endpoint also falls within the other segment's coordinate ranges. All predicates are exact integer cross products — differences reach 2·10^9 and products about 4·10^18, so 128-bit (or arbitrary-precision) integers are used rather than floating point.

## Complexity Analysis

- **Time Complexity:** O(t)
- **Space Complexity:** O(1) besides the input

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

using i128 = __int128_t;

struct Point {
    long long x, y;
};

// Sign of the cross product (b - a) x (c - a). Differences reach 2*10^9,
// so the products reach 4*10^18; __int128 keeps this exact and safe.
int orient(const Point& a, const Point& b, const Point& c) {
    i128 cross = i128(b.x - a.x) * (c.y - a.y) - i128(b.y - a.y) * (c.x - a.x);
    if (cross > 0) return 1;
    if (cross < 0) return -1;
    return 0;
}

bool onSegment(const Point& a, const Point& p, const Point& b) {
    return p.x >= min(a.x, b.x) && p.x <= max(a.x, b.x)
        && p.y >= min(a.y, b.y) && p.y <= max(a.y, b.y);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    if (!(cin >> t)) return 0;
    while (t--) {
        Point p1, p2, p3, p4;
        cin >> p1.x >> p1.y >> p2.x >> p2.y >> p3.x >> p3.y >> p4.x >> p4.y;
        int o1 = orient(p1, p2, p3);
        int o2 = orient(p1, p2, p4);
        int o3 = orient(p3, p4, p1);
        int o4 = orient(p3, p4, p2);
        bool hit = (o1 != o2 && o3 != o4)
            || (o1 == 0 && onSegment(p1, p3, p2))
            || (o2 == 0 && onSegment(p1, p4, p2))
            || (o3 == 0 && onSegment(p3, p1, p4))
            || (o4 == 0 && onSegment(p3, p2, p4));
        cout << (hit ? "YES\n" : "NO\n");
    }
}
```
