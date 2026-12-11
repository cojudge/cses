Process `n` queries of two kinds:

- `1 a b l r`: add the line `y = a·x + b`, which is active only for `l ≤ x ≤ r`;
- `2 x`: print the largest value `a·x + b` among the added lines that are active at `x`, or `NO` if there is none.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains a query `1 a b l r` or `2 x`.

**Output**

For every query of the second kind, print the answer (or `NO`) on its own line.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- −10^9 ≤ a, b ≤ 10^9
- 0 ≤ x ≤ 10^5
- 0 ≤ l ≤ r ≤ 10^5
