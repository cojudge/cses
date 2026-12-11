## Approach

The number of days is the maximum number of edge-disjoint routes from room 1 to room `n`, which equals the maximum flow when every teleporter has capacity 1. Compute it with unit augmenting paths (each BFS finds one more route, using reverse residual arcs to reroute earlier ones). Then decompose the flow: a teleporter carries flow when its residual capacity dropped to 0; starting from room 1, repeatedly leave the current room through an unused flow-carrying teleporter until room `n` is reached. Flow conservation guarantees such a teleporter always exists, and removing each one as it is used makes the routes edge-disjoint. A route may revisit a room; that is allowed.

## Complexity Analysis

- **Time Complexity:** O(n·m) augmentations bounded by deg(1), each O(n + m)
- **Space Complexity:** O(n + m)
