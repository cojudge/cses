## Approach

Keep the window's elements in a Fenwick tree of counts over compressed values. When the leftmost element leaves, it takes away one inversion for every smaller element still in the window (they were all to its right). When a new element joins on the right, it adds one inversion for every strictly larger element already in the window. Both are prefix-count queries, so each step costs O(log n). The first window is built the same way, by adding its elements one by one. Counts reach about `k²/2 ≈ 2·10^10`, beyond 32 bits.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
