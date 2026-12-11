A line passes through points `p1 = (x1, y1)` and `p2 = (x2, y2)`, and there is a third point `p3 = (x3, y3)`. Looking in the direction from `p1` towards `p2`, determine whether `p3` lies to the left of the line, to the right of it, or exactly on the line.

**Input**

- The first line contains `t`, the number of tests.
- Each of the next `t` lines contains six integers `x1 y1 x2 y2 x3 y3`.

**Output**

For each test, print `LEFT`, `RIGHT`, or `TOUCH` according to the position of `p3`.

**Constraints:**

- 1 ≤ t ≤ 10^5
- -10^9 ≤ x1, y1, x2, y2, x3, y3 ≤ 10^9
- Point `p1` and `p2` are distinct.
