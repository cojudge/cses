Given an `n × n` grid, choose some cells (`X`) so that row `i` contains exactly `a[i]` chosen cells and column `j` contains exactly `b[j]` chosen cells. Print any valid choice, or `-1` if impossible.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `a[1], ..., a[n]`.
- The third line contains `n` integers `b[1], ..., b[n]`.

**Output**

- Print `n` lines with `X` for chosen cells and `.` otherwise, or the single integer `-1` if no valid choice exists. If several choices exist, print any of them.

**Constraints:**

- 1 ≤ n ≤ 50
- 0 ≤ a[i], b[j] ≤ n
