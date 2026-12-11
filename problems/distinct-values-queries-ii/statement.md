You are given an array of `n` integers. Process `q` queries of two kinds:

- `1 k u`: set the value at position `k` to `u`;
- `2 a b`: check whether all values in the subarray `x[a..b]` are distinct.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Each of the next `q` lines contains a query `1 k u` or `2 a b`.

**Output**

For each query of the second kind, print `YES` if all values in the range are distinct and `NO` otherwise.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i], u ≤ 10^9
- 1 ≤ k ≤ n
- 1 ≤ a ≤ b ≤ n
