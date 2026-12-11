## Approach

Copying an array explicitly costs O(n) per copy, too slow. Use a persistent segment tree instead: nodes are never changed after creation, and every array is represented only by the index of its root. A copy appends the same root to the list in O(1). A point update builds new nodes along the path from the root to the leaf (O(log n) of them), reusing all untouched subtrees, and stores the new root for that array only, so other arrays sharing the old nodes are unaffected. Range sums are ordinary segment tree queries from the array's root. The total number of nodes is O(n + q log n), and sums need 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n + q log n)
- **Space Complexity:** O(n + q log n)
