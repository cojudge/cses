You are given two line segments in the plane: the first between `(x1, y1)` and `(x2, y2)`, the second between `(x3, y3)` and `(x4, y4)`. Determine whether the segments have at least one point in common. Touching at endpoints, touching in the middle of a segment, and overlapping collinear segments all count as intersecting.

**Input**

- The first line contains `t`, the number of tests.
- Each of the next `t` lines contains eight integers `x1 y1 x2 y2 x3 y3 x4 y4`.

**Output**

For each test, print `YES` if the segments intersect, otherwise print `NO`.

**Constraints:**

- 1 ≤ t ≤ 10^5
- -10^9 ≤ x1, y1, x2, y2, x3, y3, x4, y4 ≤ 10^9
- The two endpoints of each segment are distinct.
