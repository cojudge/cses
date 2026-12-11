## Approach

The minimum number of streets separating crossings 1 and `n` equals the maximum number of edge-disjoint routes between them (max-flow min-cut). Model every two-way street as a pair of opposite arcs of capacity 1 that serve as each other's reverse residual arc, and augment one unit at a time with BFS until no route remains; there are at most `deg(1) < n` augmentations. Afterwards, the crossings reachable from 1 in the residual graph form one side of a minimum cut, and the streets with exactly one endpoint on that side are the streets to close; their number equals the flow.

## Complexity Analysis

- **Time Complexity:** O(n·(n + m))
- **Space Complexity:** O(n + m)
