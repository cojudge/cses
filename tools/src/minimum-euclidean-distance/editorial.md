## Approach

Sort the points by `x` and sweep from left to right, keeping the best squared distance `D` found so far and `d = ⌈√D⌉`. Keep the points whose `x` is at most `d` to the left of the current point in a balanced tree ordered by `y`; points further left are removed with a pointer that only moves forward. A closer partner of the current point must lie in that tree with `y` in `[y − d, y + d]`. That `d × 2d` box can only contain O(1) points that are all at least `√D` apart, so each point is compared with a constant number of candidates. All arithmetic stays in integers: squared distances reach `8·10^18`, which still fits in a signed 64-bit integer. Rounding the square root up only makes the window slightly larger, so no candidate is missed.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
