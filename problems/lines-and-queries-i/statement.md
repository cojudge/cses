Process `n` queries of two kinds:

- `1 a b`: add the line `y = a·x + b`;
- `2 x`: print the largest value `a·x + b` among all lines added so far.

The first query is always of the first kind.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains a query `1 a b` or `2 x`.

**Output**

For every query of the second kind, print the answer on its own line.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- −10^9 ≤ a, b ≤ 10^9
- 0 ≤ x ≤ 10^5
