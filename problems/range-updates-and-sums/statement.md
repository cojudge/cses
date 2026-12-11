Maintain an array of `n` values under `q` queries of three kinds:

- `1 a b x`: increase every value in positions `a..b` by `x`;
- `2 a b x`: set every value in positions `a..b` to `x`;
- `3 a b`: print the sum of the values in positions `a..b`.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `t[1], ..., t[n]`: the initial values.
- Each of the next `q` lines contains a query in one of the formats above.

**Output**

For each query of the third kind, print the sum.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ t[i], x ≤ 10^6
- 1 ≤ a ≤ b ≤ n
