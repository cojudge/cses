You are given a simple polygon (it does not intersect itself) with `n` vertices `(x1, y1), ..., (xn, yn)` in order, and `m` query points. For each query point, determine whether it lies strictly inside the polygon, strictly outside it, or exactly on its boundary (on an edge or a vertex).

**Input**

- The first line contains `n` and `m`: the number of vertices and query points.
- Each of the next `n` lines contains two integers `x y` for a polygon vertex.
- Each of the next `m` lines contains two integers `x y` for a query point.

**Output**

For each query point, print `INSIDE`, `OUTSIDE`, or `BOUNDARY`.

**Constraints:**

- 3 ≤ n ≤ 1000
- 1 ≤ m ≤ 1000
- -10^9 ≤ xi, yi ≤ 10^9
- -10^9 ≤ x, y ≤ 10^9 for the query points
