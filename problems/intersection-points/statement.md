You are given `n` line segments, each of them horizontal or vertical. Count the points where a horizontal segment crosses a vertical one.

It is guaranteed that parallel segments never touch or overlap, and that no endpoint of a segment lies on another segment.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains four integers `x1`, `y1`, `x2`, `y2`: a segment from `(x1, y1)` to `(x2, y2)`. Either `y1 = y2` (horizontal) or `x1 = x2` (vertical).

**Output**

The number of intersection points.

**Constraints:**

- 1 ≤ n ≤ 10^5
- −10^6 ≤ x1 ≤ x2 ≤ 10^6
- −10^6 ≤ y1 ≤ y2 ≤ 10^6
- (x1, y1) ≠ (x2, y2)
