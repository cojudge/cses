## Approach

Write the zero-based coordinates from the corner as `(a, b)` with `a ≥ b`. The knight changes one coordinate by 2 and the other by 1 per move, so reaching the corner needs at least `ceil(a/2)` moves for the larger coordinate and at least `ceil((a+b)/3)` moves to cover both, and these bounds are attainable for all sufficiently large coordinates after fixing the parity: a knight alternates square color each move, so the number of moves must have the same parity as `a + b`. The handful of small exceptional cells next to the corner (`(0,0)`, `(1,0)`, `(1,1)`, `(2,2)` in sorted coordinates) are handled directly.

## Complexity Analysis

- **Time Complexity:** O(1) per query (a few arithmetic operations)
- **Space Complexity:** O(1)
