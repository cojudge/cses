You are given an array of `n` integers. In one operation you may increase any single element by one.

Answer `q` queries: considering only the subarray `x[a..b]`, what is the minimum number of operations that makes it non-decreasing (every element at least as large as the one before it)?

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Each of the next `q` lines contains two integers `a` and `b`.

**Output**

For each query, print the minimum number of operations.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- 1 ≤ a ≤ b ≤ n
