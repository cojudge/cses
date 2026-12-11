## Approach

Every path to a square on anti-diagonal `d` (where `r + c = d`) has the same length, so we can build the answer one diagonal at a time. Keep the set of squares on the current diagonal that are reachable by a path spelling the best prefix so far. For the next diagonal, look at all squares reachable by one move from this set, find the smallest letter among them, append it, and keep only the squares holding that letter. Ties are kept together, which avoids the mistake of a plain greedy walk. Mark squares to avoid inserting duplicates in the set.

## Complexity Analysis

- **Time Complexity:** O(n^2)
- **Space Complexity:** O(n^2) for the grid (O(n) extra for the frontier)
