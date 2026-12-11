You are given an array of `n` integers and a window size `k`. For every window of `k` consecutive elements, from left to right, find its mex: the smallest non-negative integer that does not occur in the window. For example, the mex of `[3, 1, 4, 3, 0, 5]` is `2`.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print `n − k + 1` integers: the mex of each window.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 0 ≤ x[i] ≤ 10^9
