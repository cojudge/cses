A monotone subsequence of a sequence is a subsequence that is either increasing or decreasing. For example, `[2, 4, 5]` and `[4, 3]` are monotone subsequences of `[2, 1, 4, 5, 3]`.

For each test, construct a permutation of `1, 2, ..., n` in which the longest monotone subsequence has exactly `k` elements.

**Input**

- The first line contains `t`, the number of tests.
- Each of the next `t` lines contains two integers `n` and `k`.

**Output**

For each test, print one line: a valid permutation, or `IMPOSSIBLE` if none exists. If there are several answers, print any of them.

**Constraints:**

- 1 ≤ t ≤ 1000
- 1 ≤ k ≤ n ≤ 100
