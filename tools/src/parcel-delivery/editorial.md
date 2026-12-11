## Approach

This is a minimum-cost flow problem: send `k` units of flow from city 1 to city `n`, where each route has capacity `r` and cost `c` per unit. Use successive shortest paths. Repeatedly find a cheapest path from 1 to `n` in the residual graph, push along it as many parcels as its bottleneck allows (but no more than the parcels still left), and add `amount · pathCost` to the answer. Reverse residual arcs have negative cost, which lets later paths reroute earlier parcels, so use Bellman–Ford (or SPFA) instead of plain Dijkstra. There are no negative cycles because every augmentation follows a shortest path. If no path is left before `k` parcels are sent, the answer is `-1`. At most `k ≤ 100` augmentations are needed.

## Complexity Analysis

- **Time Complexity:** O(k · n · m)
- **Space Complexity:** O(n + m)
