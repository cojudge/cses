## Approach

For a free campsite `q`, split the reserved campsites by the quadrant they lie in relative to `q`. In the quadrant determined by signs `(sx, sy)`, the Manhattan distance becomes the linear form `(sx*xp + sy*yp) - (sx*xq + sy*yq)`, so the closest reserved campsite there minimises `sx*xp + sy*yp` subject to the quadrant's `x` and `y` constraints. Each of the four quadrants is answered offline: sort reserved and free points by `x` in the sweep direction, insert reserved points as they enter the `x` range into a segment tree over compressed `y` coordinates storing the minimum linear form, and query the `y` range of the quadrant. Taking the best of the four quadrants per free campsite and then the maximum over all free campsites gives the answer.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n) for the four sweeps with segment-tree updates and queries
- **Space Complexity:** O(n + m)
