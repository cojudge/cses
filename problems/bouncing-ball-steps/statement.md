A ball starts at the top-left corner `(1, 1)` of an `n × m` grid, moving diagonally away from the corner (down-right). Each step it moves one cell diagonally; whenever it hits a border it reverses the corresponding direction component. After `k` steps, report the ball's cell and how many times it has changed direction in total (each border hit counts once — a corner hit flips both components but counts as one change).

**Input**

- The first line contains `t`, the number of test cases.
- Each of the following `t` lines contains `n`, `m`, and `k`.

**Output**

- For each test case print the row, the column, and the number of direction changes, separated by spaces.

**Constraints:**

- 1 ≤ t ≤ 1000
- 2 ≤ n, m ≤ 10^9
- 0 ≤ k ≤ 10^18
