## Approach

The shortest cycle through a given edge `(u, v)` is one plus the shortest `u`-to-`v` path that does not use the edge itself, so the girth is the minimum of these quantities over all edges. For each edge, a BFS from `u` in the graph with that edge removed finds the shortest alternative path; BFS layers are explored in increasing distance, so the first time `v` is reached the cycle through this edge is as short as possible. The search stops early when the BFS depth can no longer beat the best cycle found so far, and stops entirely at girth 3. With `n ≤ 2500` and `m ≤ 5000` this per-edge BFS is easily fast enough.

## Complexity Analysis

- **Time Complexity:** O(m · (n + m)) worst case, with early pruning
- **Space Complexity:** O(n + m)
