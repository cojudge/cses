A forest is drawn on an `n × n` grid; each cell is either empty (`.`) or holds a tree (`*`). Process `q` queries of two kinds:

- `1 y x`: toggle the cell in row `y`, column `x` (a tree is cut down, or a tree is planted on an empty cell);
- `2 y1 x1 y2 x2`: count the trees in the rectangle with opposite corners `(y1, x1)` and `(y2, x2)`.

**Input**

- The first line contains `n` and `q`.
- Then `n` lines follow, each with `n` characters `.` or `*`.
- Each of the next `q` lines contains a query `1 y x` or `2 y1 x1 y2 x2`.

**Output**

For each query of the second kind, print the number of trees.

**Constraints:**

- 1 ≤ n ≤ 1000
- 1 ≤ q ≤ 2·10^5
- 1 ≤ y, x ≤ n
- 1 ≤ y1 ≤ y2 ≤ n, 1 ≤ x1 ≤ x2 ≤ n
