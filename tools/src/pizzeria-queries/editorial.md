## Approach

Split the absolute value: for a pizzeria `a ≤ k` the price is `(p[a] − a) + k`, and for `a ≥ k` it is `(p[a] + a) − k`. So keep the minimum of `p[a] − a` and of `p[a] + a` in segment trees. A query takes the prefix minimum over `[1, k]` of the first key and the suffix minimum over `[k, n]` of the second, adds `k` and subtracts `k` respectively, and prints the smaller one. A price change is a point update in both trees. Considering only one side of `k` is a common mistake.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)
