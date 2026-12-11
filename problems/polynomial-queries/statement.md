Maintain an array of `n` values under `q` queries of two kinds:

- `1 a b`: add `1` to the value at position `a`, `2` to the value at position `a+1`, `3` to position `a+2`, and so on, up to `b − a + 1` added at position `b`;
- `2 a b`: print the sum of the values in positions `a..b`.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `t[1], ..., t[n]`: the initial values.
- Each of the next `q` lines contains a query `1 a b` or `2 a b`.

**Output**

For each query of the second kind, print the sum.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ t[i] ≤ 10^6
- 1 ≤ a ≤ b ≤ n
