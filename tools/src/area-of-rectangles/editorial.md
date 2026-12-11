## Approach

Sweep a vertical line over the sorted x-coordinates of all left and right rectangle sides. Between two consecutive event coordinates the set of rectangles crossing the sweep line does not change. So the area in that slab is the total covered length on the sweep line times the slab width. Compress the y-coordinates and build a segment tree over the elementary intervals between consecutive distinct y values. Each node stores how many rectangles cover its whole range, plus the covered length inside its range. That length is the full range if the count is positive, otherwise the sum of its children (0 for a leaf). A left side adds `+1` on its y-range and a right side `−1`. Because every `−1` matches an earlier `+1` on exactly the same nodes, no lazy propagation is needed. The area reaches `4·10^12`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
