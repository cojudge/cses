## Approach

Keep the remaining children in an order-statistics structure (here a segment tree of counts). If `m` children remain and counting starts at index `start` among them, skipping `k` and removing the next gives index `(start + k) mod m`. Find the child at that rank by descending the tree, remove it, and keep the same index as the new start (the child after the removed one slides into it). Reducing `k` modulo the current size is essential since `k` can be much larger than `n`.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
