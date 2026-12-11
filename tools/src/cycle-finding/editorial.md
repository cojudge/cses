## Approach

Run Bellman–Ford with every distance initialised to 0, which is the same as adding a virtual source with zero-weight edges to all nodes; this finds negative cycles anywhere, not just those reachable from node 1. Without a negative cycle the distances settle within `n − 1` rounds, so if some edge still relaxes in round `n`, a negative cycle exists. The node relaxed last may only hang off the cycle, but following predecessor links `n` times certainly lands on it; from there, follow predecessors until returning to the same node and print the walk reversed. Predecessor links always form the cycle in reverse edge order, so the reversed list is a valid walk.

## Complexity Analysis

- **Time Complexity:** O(n·m)
- **Space Complexity:** O(n + m)
