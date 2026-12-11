A set of points is built up one point at a time: `n` points are added in the given order. After each addition, consider all pairs of points currently in the set and compute the largest Manhattan distance between any two of them, where the Manhattan distance of `(x1, y1)` and `(x2, y2)` is `|x1 - x2| + |y1 - y2|`. With a single point in the set, the maximum distance is `0`.

**Input**

- The first line contains `n`, the number of points.
- Each of the next `n` lines contains two integers `x y` for a point. All points are distinct.

**Output**

After each addition, print the current maximum Manhattan distance on its own line.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- -10^9 ≤ x, y ≤ 10^9
