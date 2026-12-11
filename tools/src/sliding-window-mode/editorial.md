## Approach

Compress the values and build a segment tree over them in which every leaf holds the value's count in the current window. Each internal node stores the winner of its range: the larger count, with ties going to the left child, which holds the smaller value. Sliding the window changes two counts (two point updates), and the root then holds the mode. Another approach groups values by frequency in sorted sets: the maximum frequency changes by at most one per step.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
