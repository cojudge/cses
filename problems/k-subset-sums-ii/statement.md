Given an array of `n` integers, consider the sums of all subsets with exactly `m` elements. Find the `k` smallest such sums and print them in increasing order.

**Input**

- The first line contains `n`, `m`, and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

- Print `k` integers: the `k` smallest subset sums (of exactly `m` elements) in increasing order.

**Constraints:**

- 1 ≤ m < n ≤ 2·10^5
- 1 ≤ k ≤ min(C(n, m), 2·10^5)
- −10^9 ≤ x[i] ≤ 10^9
