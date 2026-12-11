You are given an array of `n` integers and `q` queries. For each query `[a, b]`, find the maximum sum of a contiguous subarray lying inside `x[a..b]`. The empty subarray (sum 0) is allowed, so the answer is never negative.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Each of the next `q` lines contains two integers `a` and `b`.

**Output**

For each query, print the answer.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- -10^9 ≤ x[i] ≤ 10^9
- 1 ≤ a ≤ b ≤ n
