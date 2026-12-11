## Approach

An update adds an arithmetic progression `1, 2, 3, ...` to a range. Use a segment tree with lazy propagation whose tag is a progression `(first, step)` to be added to the node's positions from left to right. Tags compose by adding both components, because the sum of two progressions is a progression. Applying a tag to a node of length `len` increases its sum by `first·len + step·len(len−1)/2`. When pushing down, the left child receives `(first, step)` and the right child `(first + step·leftLength, step)`. A fully covered node `[l, r]` of the update `[a, b]` receives `(l − a + 1, 1)`. Sums reach about `10^15`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)
