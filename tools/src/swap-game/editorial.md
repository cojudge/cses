## Approach

Model each arrangement as a permutation of `0..8` and run a breadth-first search from the sorted arrangement over the `9! = 362880` states, where each move swaps the contents of two side-adjacent cells (12 possible swaps). BFS layers give the minimum number of swaps to reach every state. States are stored compactly by their factorial rank (Lehmer code), computed from a bitmask of unused values, and queued packed into a 64-bit integer (four bits per cell). The answer for the input grid is its BFS distance from the sorted state.

## Complexity Analysis

- **Time Complexity:** O(9! · 12 · 9) for the BFS expansion with rank computations
- **Space Complexity:** O(9!) for the distance table and queue
