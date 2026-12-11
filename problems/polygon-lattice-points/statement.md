You are given a simple polygon (it does not intersect itself) with `n` vertices `(x1, y1), ..., (xn, yn)` in order. A lattice point is a point whose coordinates are integers.

Count the lattice points strictly inside the polygon, and the lattice points on its boundary, and print the two counts.

**Input**

- The first line contains `n`, the number of vertices.
- Each of the next `n` lines contains two integers `x y` for a vertex.

**Output**

Print two integers: the number of lattice points inside the polygon, and the number on its boundary.

**Constraints:**

- 3 ≤ n ≤ 10^5
- -10^9 ≤ xi, yi ≤ 10^9
