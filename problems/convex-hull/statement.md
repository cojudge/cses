Given a set of `n` distinct points in the plane, determine the points that lie on the convex hull of the set: the boundary of the smallest convex polygon containing all the points. This includes points that lie collinearly along a hull edge, between its corner endpoints, not only the corners themselves.

**Input**

- The first line contains `n`, the number of points.
- Each of the next `n` lines contains two integers `x y` for a point.

You may assume that all points are distinct and that the convex hull has positive area (the points are not all collinear).

**Output**

First print `k`, the number of points on the convex hull. Then print `k` lines, each with two integers `x y` giving one hull point. The points may be printed in any order.

**Constraints:**

- 3 ≤ n ≤ 2·10^5
- -10^9 ≤ x, y ≤ 10^9
