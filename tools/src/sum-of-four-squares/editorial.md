## Approach

By Lagrange's four-square theorem every `n` is a sum of four squares, i.e. a sum of two sums of two squares. Precompute, for every `s` up to the largest query, one pair `(x, y)` with `x^2 + y^2 = s` when such a pair exists (there are only Theta(max_n) such pairs with `x, y ≥ 0`). For each query, search pairs `(a, b)` in decreasing order until the remainder `n - a^2 - b^2` is in the table; the representation promised by the theorem guarantees that the search finds a pair, and the stored pair for the remainder supplies the last two squares. Any representation is accepted.

## Complexity Analysis

- **Time Complexity:** O(max_n) to build the two-square table (the pairs with `x^2 + y^2 ≤ max_n`), plus the pair search per query, bounded by the stated bound on the sum of the queries
- **Space Complexity:** O(max_n)
