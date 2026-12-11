## Approach

The route is an Euler circuit starting at crossing 1. It exists exactly when every crossing has even degree and every street lies in the connected component of crossing 1 (isolated crossings do not matter). Hierholzer's algorithm builds the circuit: keep a stack of crossings, repeatedly follow an unused street from the top crossing, and when the top has no unused streets left, pop it into the route. Mark streets used by id so each two-way street is taken once, and skip used ones with a per-crossing pointer to keep the total work linear. If the finished route has fewer than `m + 1` crossings, some streets were unreachable and the answer is `IMPOSSIBLE`.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
