## Approach

Model the game as a flow network: every teleporter is an arc with capacity 1 (usable once) and cost 1 (one coin). Playing `k` days with distinct teleporters is a flow of value `k` from room 1 to room `n`, and the coins paid equal the flow's cost, so we need a minimum-cost flow of value `k`. Run `k` rounds of successive shortest paths: find a cheapest path in the residual graph (reverse arcs cost −1, so use Bellman–Ford) and push one unit along it. If some round finds no path, the answer is `-1`. Finally decompose the flow into routes: from room 1, repeatedly leave the current room through an unused teleporter that carries flow until room `n` is reached. Flow conservation guarantees this works, and the total number of teleporters used equals the cost. A minimum-cost flow never contains a positive-cost cycle, so the routes do not waste coins.

## Complexity Analysis

- **Time Complexity:** O(k · n · m)
- **Space Complexity:** O(n + m)
