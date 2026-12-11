## Approach

**Existence.** Colour the grid like a chessboard. A path visiting every square alternates colours, so when `n·m` is even the endpoints must have different colours. When `n·m` is odd both endpoints must have the corner colour, which is the majority colour. By a theorem of Itai, Papadimitriou and Szwarcfiter, this condition is also sufficient except in three families of thin grids:
- In a 1-wide grid, the endpoints must be the two ends.
- In a 2-wide grid, the endpoints may not form a "rung" (both in the same position across the width) unless that rung is at one of the two ends.
- In a 3-wide grid with even length, certain placements are impossible. In the orientation where endpoint `w` has the opposite colour of the top-left corner and `b` has the corner colour, the grid fails when `w` lies more than one column to the left of `b`, or when `w` is in the middle row and to the left of `b`; both mirror orientations must be checked.

**Construction.** Solve recursively on rectangles:
1. If a 2-wide strip along one side contains neither endpoint and the remaining rectangle satisfies the conditions, solve the remainder. Its boundary line next to the strip has at least 3 squares, so some non-endpoint square on it uses an edge along that line. Replace that edge by a detour that runs around the 2-wide strip.
2. Otherwise cut the rectangle into two parts, one containing each endpoint. Choose adjacent squares `p` and `q` on the two sides of the cut such that both halves are solvable, and join a path `a → p` with a path `q → b`.
3. Small leftovers (area ≤ 64) are handled by a depth-first search with dead-end pruning.

The procedure was checked against brute force on every instance up to 12×12, including every NO answer on thin grids, and on 20,000 random instances up to 50×50.

## Complexity Analysis

- **Time Complexity:** O((n·m)·(n + m)) per test in the worst case for the recursion (each level peels or splits and scans the path once); fast in practice
- **Space Complexity:** O(n·m)
