## Approach

Let the net flow across the cut after column `j` on the top row be `x`; conservation in each column then forces the bottom-row flow and the vertical flow in the column. The total horizontal flow across the cut is not free: it equals the column prefix surplus, so only its split between the two rows (the state `x`) is a choice. The DP value as a function of `x` is convex piecewise-linear and is maintained with the slope trick: passing a column inf-convolves it with `|x - z|` (clamping slopes to `[-1, 1]`, i.e. keeping only the innermost breakpoints), shifts it by the top cell's surplus, and adds the outgoing top and bottom flow costs `|x|` and `|x - prefix surplus|`. Starting from fictitious boundary flows costing `2|x|` makes the first column act as if the incoming flow were fixed to zero.

## Complexity Analysis

- **Time Complexity:** O(n log n) for the heap operations (the clamped heaps stay tiny, so this is effectively linear)
- **Space Complexity:** O(n) worst case for the heaps (in fact O(1) breakpoints survive each clamp)
