## Approach

For two points, `|dx| + |dy|` is attained by one of the sign combinations `±(x+y)` and `±(x-y)` (choose the signs to match those of `dx` and `dy`), so the largest Manhattan distance over all pairs equals the larger of the ranges of `x + y` and `x - y` over the inserted points. Points only ever get added, so the four extremes (minimum and maximum of each quantity) are maintained incrementally and the diameter after each insertion is `max(maxSum - minSum, maxDiff - minDiff)`. All values fit comfortably in 64-bit integers (differences reach 4·10^9).

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(1) besides the input
