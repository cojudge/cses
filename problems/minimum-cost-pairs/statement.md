Given an array of `n` integers, consider pairings of `k` disjoint pairs (each element in at most one pair); the cost of a pair `(a, b)` is `|a − b|`. For every `k = 1, ..., ⌊n/2⌋`, print the minimum total cost of a pairing with exactly `k` pairs.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

- Print `⌊n/2⌋` integers: the minimum costs for `k = 1, 2, ..., ⌊n/2⌋`.

**Constraints:**

- 2 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
