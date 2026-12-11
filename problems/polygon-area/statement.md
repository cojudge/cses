You are given a simple polygon (it does not intersect itself) with vertices `(x1, y1), (x2, y2), ..., (xn, yn)` in order. Consecutive vertices, and also the last and the first, are joined by edges.

Calculate the area of the polygon. Because the area can be a half-integer, print twice the area as an integer: if the area is `a`, print `2a`.

**Input**

- The first line contains `n`, the number of vertices.
- Each of the next `n` lines contains two integers `x y` for a vertex.

**Output**

Print one integer: twice the area of the polygon.

**Constraints:**

- 3 ≤ n ≤ 1000
- -10^9 ≤ xi, yi ≤ 10^9
