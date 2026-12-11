You are given an array `x` of `n` integers. Answer `q` queries: given `a`, `b`, `c` and `d`, how many positions `i` satisfy `a ≤ i ≤ b` and `c ≤ x[i] ≤ d`?

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Each of the next `q` lines contains four integers `a`, `b`, `c`, `d`.

**Output**

For each query, print the count.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- 1 ≤ a ≤ b ≤ n
- 1 ≤ c ≤ d ≤ 10^9
