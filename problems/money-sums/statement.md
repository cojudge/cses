You have `n` coins with given positive integer values. Find every sum of money that can be formed by choosing some subset of the coins (each coin used at most once). The empty subset, which gives 0, is not counted.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`: the coin values.

**Output**

On the first line print `k`, the number of distinct possible sums. On the second line print the `k` sums in increasing order.

**Constraints:**

- 1 ≤ n ≤ 100
- 1 ≤ x[i] ≤ 1000
