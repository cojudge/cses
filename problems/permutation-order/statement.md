Let `p(n, k)` be the `k`-th permutation of `1, 2, ..., n` in lexicographic order. For example, `p(4, 1) = [1, 2, 3, 4]` and `p(4, 2) = [1, 2, 4, 3]`.

Answer `t` tests of two kinds:

- `1 n k`: print `p(n, k)`;
- `2 n p1 p2 ... pn`: the permutation `p(n, k)` is given; print `k`.

**Input**

- The first line contains `t`.
- Each of the next `t` lines contains a test in one of the formats above.

**Output**

For each test print the answer: a permutation as `n` space-separated numbers, or the number `k`.

**Constraints:**

- 1 ≤ t ≤ 1000
- 1 ≤ n ≤ 20
- 1 ≤ k ≤ n!
