You are given an array of `n` integers. Process `m` operations of two kinds:

- `1 a b`: reverse the subarray `x[a..b]`;
- `2 a b`: print the sum of the subarray `x[a..b]`.

**Input**

- The first line contains `n` and `m`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Each of the next `m` lines contains three integers `t`, `a`, `b` describing an operation.

**Output**

For each operation with `t = 2`, print the sum.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ m ≤ 10^5
- 0 ≤ x[i] ≤ 10^9
- 1 ≤ a ≤ b ≤ n
