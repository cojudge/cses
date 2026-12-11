## Approach

Plain backtracking over knight moves is hopeless in the worst case, but Warnsdorff's heuristic makes it fast: from the current square, try the next squares in increasing order of how many unvisited squares they can still reach. Squares that are hard to reach (corners, edges) are thereby visited early, before they become isolated. On an 8×8 board this greedy order succeeds from every start with little or no backtracking, and wrapping it in a depth-first search with an explicit stack guarantees a full tour even when a tie is broken badly. Note the input gives the column first and the row second.

## Complexity Analysis

- **Time Complexity:** O(64 · 8^2) in practice (exponential worst case for backtracking, never reached here)
- **Space Complexity:** O(64)
