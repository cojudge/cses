You have `n` coins numbered `1, 2, ..., n`; coin `i` has positive value `x[i]`. Answer `q` queries: if you may use only coins `a, a+1, ..., b` (each at most once), what is the smallest positive sum you cannot pay exactly?

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Each of the next `q` lines contains two integers `a` and `b`.

**Output**

For each query, print the smallest sum that cannot be formed.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- 1 ≤ a ≤ b ≤ n
