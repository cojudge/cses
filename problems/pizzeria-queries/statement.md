There are `n` buildings in a row, numbered `1, 2, ..., n`, and each has a pizzeria. The pizza in building `i` costs `p[i]`, and delivering it from building `a` to building `b` costs `|a − b|` extra, so the total is `p[a] + |a − b|`.

Process `q` queries of two kinds:

- `1 k x`: the pizza price in building `k` becomes `x`;
- `2 k`: you are in building `k`; print the minimum total price of a pizza delivered to you.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `p[1], ..., p[n]`.
- Each of the next `q` lines contains a query `1 k x` or `2 k`.

**Output**

For each query of the second kind, print the answer.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ p[i], x ≤ 10^9
- 1 ≤ k ≤ n
