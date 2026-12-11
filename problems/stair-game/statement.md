A staircase has stairs `1, 2, ..., n`, and stair `i` initially has `p[i]` balls. Players move alternately. A move consists of choosing a stair `k` with `k ≠ 1` that contains at least one ball, and moving any positive number of its balls to stair `k-1`. Balls on stair `1` can never be moved. The player who makes the last move wins; if no move is possible at all, the second player wins. Both players play optimally. For each test case, determine the winner.

**Input**

- The first line contains `t`, the number of test cases.
- Each test case consists of a line with `n`, followed by a line with `n` integers `p[1], ..., p[n]`, the initial numbers of balls.

**Output**

For each test case print `first` if the first player wins and `second` otherwise, one answer per line.

**Constraints:**

- 1 ≤ t ≤ 2·10^5
- 1 ≤ n ≤ 2·10^5
- 0 ≤ p[i] ≤ 10^9
- the sum of all `n` over test cases is at most 2·10^5
