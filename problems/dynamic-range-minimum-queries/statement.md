An array `x[1], x[2], ..., x[n]` changes over time. Process `q` operations of two kinds:

- `1 k u`: replace the value at position `k` with `u`.
- `2 a b`: report the smallest element at positions `a, ..., b`.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Then there are `q` lines. Each line is either `1 k u` or `2 a b`.

**Output**

For every operation of the second kind, print the requested minimum on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i], u ≤ 10^9
- 1 ≤ k ≤ n
- 1 ≤ a ≤ b ≤ n
