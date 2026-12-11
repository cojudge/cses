## Approach

Use a segment tree with lazy propagation where each node stores its range sum and a pending operation of the form "set every value to `v` (optional), then add `d`". This form is closed under composition: a new assignment replaces the whole pending operation (clearing the addition), while a new addition only increases `d`. Applying an operation to a node updates its sum directly (`v·len` for an assignment, `+ d·len` for an addition), and pushing down passes the assignment first, then the addition, to both children. Forgetting to clear a pending addition when an assignment arrives is the typical bug. Sums reach about `10^16`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)
