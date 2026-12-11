There are `n` heaps of sticks. Two players move alternately; on a move a player chooses a non-empty heap and removes any positive number of sticks from it. The player who removes the last stick overall wins. Both players play optimally. For each test case, determine whether the first or the second player has a winning strategy.

**Input**

- The first line contains `t`, the number of test cases.
- Each test case consists of a line with `n`, followed by a line with `n` integers `x[1], ..., x[n]`, the heap sizes.

**Output**

For each test case print `first` if the first player wins and `second` otherwise, one answer per line.

**Constraints:**

- 1 ≤ t ≤ 2·10^5
- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- the sum of all `n` over test cases is at most 2·10^5
