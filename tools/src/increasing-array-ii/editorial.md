## Approach

Let `f(b)` be the minimum cost of a non-decreasing prefix ending with value `b`; it is convex and piecewise linear. Passing to the next element replaces `f` by its prefix minimum (the best previous value at most `b`) and then adds `|b - x|` for the new element's adjustment cost. The slope trick maintains such a function with two heaps of breakpoints (a max-heap below the minimum interval and a min-heap above it) plus the minimum value: adding `|b - x|` inserts `x` into both heaps and rebalances their tops, while the prefix minimum simply discards the right heap. After processing all elements, the accumulated minimum is the answer.

## Complexity Analysis

- **Time Complexity:** O(n log n) for the heap operations over all elements
- **Space Complexity:** O(n)
