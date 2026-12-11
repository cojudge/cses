## Approach

All flight lengths are positive, so Dijkstra's algorithm applies: repeatedly take the unsettled city with the smallest tentative distance from a priority queue and relax its outgoing flights. Instead of a decrease-key operation, push a new entry whenever a distance improves and skip entries that are out of date when popped. Distances can reach about `10^5 · 10^9 = 10^14`, so 32-bit integers overflow.

## Complexity Analysis

- **Time Complexity:** O((n + m) log m)
- **Space Complexity:** O(n + m)
