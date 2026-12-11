## Approach

Each person must spend at least `S = sum(t)` reading, so the answer is at least `S`. Also, the longest book `M` is read by both people at different times, so the answer is at least `2M`. If `M ≤ S - M` (no dominant book), a cyclic-shift schedule achieves `S`; otherwise one person reads the long book first while the other reads everything else, and then they swap, giving `2M`. Hence the answer is `max(S, 2M)`.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
