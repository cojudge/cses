Given an array of `n` integers, consider the sums of all `2^n` subsets (including the empty subset with sum `0`). Find the `k` smallest subset sums and print them in increasing order.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

- Print `k` integers: the `k` smallest subset sums in increasing order.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ k ≤ min(2^n, 2·10^5)
- −10^9 ≤ x[i] ≤ 10^9
