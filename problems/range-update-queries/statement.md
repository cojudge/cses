An array `x[1], x[2], ..., x[n]` changes over time. Process `q` operations of two kinds:

- `1 a b u`: increase every element at positions `a, ..., b` by `u`.
- `2 k`: report the current value at position `k`.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Then there are `q` lines. Each line is either `1 a b u` or `2 k`.

**Output**

For every operation of the second kind, print the requested value on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i], u ≤ 10^9
- 1 ≤ k ≤ n
- 1 ≤ a ≤ b ≤ n
