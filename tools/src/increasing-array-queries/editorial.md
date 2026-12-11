## Approach

In the optimal solution every element is raised exactly to the maximum of the elements before it in the range, so the answer is (sum of prefix maxima over `[a, b]`) − (sum of `x[a..b]`). Starting at `a`, the prefix maximum stays `x[a]` until the next strictly larger element, then stays at that element's value, and so on; the range splits into blocks with constant prefix maximum. Sweep `a` from right to left with a monotonic stack holding the starts of these blocks, popping elements absorbed by `x[a]`. Store with each stack entry the cumulative sum of value × length of the complete blocks above it. A query binary-searches the block containing `b`, adds the cumulative sum of the complete blocks before it and the partial block up to `b`. Answers reach about `2·10^14`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n + q log n)
- **Space Complexity:** O(n + q)
