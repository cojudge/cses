You are given an `n × m` grid and two different squares `a = (y1, x1)` and `b = (y2, x2)` (row, column). Find a path that starts at `a`, ends at `b`, moves between side-adjacent squares and visits every square of the grid exactly once.

**Input**

- The first line contains `t`, the number of tests.
- Each of the next `t` lines contains six integers `n`, `m`, `y1`, `x1`, `y2`, `x2`.

**Output**

For each test print `YES` if such a path exists and `NO` otherwise. After `YES`, print the path on the next line as a string of moves `U` (up), `D` (down), `L` (left) and `R` (right). If there are several paths, print any of them.

**Constraints:**

- 1 ≤ t ≤ 100
- 1 ≤ n, m ≤ 50
- 1 ≤ y1, y2 ≤ n and 1 ≤ x1, x2 ≤ m
- (y1, x1) ≠ (y2, x2)
