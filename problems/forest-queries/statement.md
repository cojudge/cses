An `n × n` grid represents a forest. Each cell either is empty (`.`) or contains a tree (`*`). Rows and columns are numbered from `1`, with row `1` and column `1` at the upper-left corner. Answer `q` questions, each asking how many trees lie inside an axis-aligned rectangle given by its upper-left corner `(y1, x1)` and lower-right corner `(y2, x2)`.

**Input**

- The first line contains `n` and `q`.
- Then there are `n` lines of `n` characters each: `.` for an empty cell and `*` for a tree.
- Then there are `q` lines, each with four integers `y1 x1 y2 x2`.

**Output**

For each question, print the number of trees in the rectangle on its own line.

**Constraints:**

- 1 ≤ n ≤ 1000
- 1 ≤ q ≤ 2·10^5
- 1 ≤ y1 ≤ y2 ≤ n
- 1 ≤ x1 ≤ x2 ≤ n
