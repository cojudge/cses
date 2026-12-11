## Approach

Every component of the teleporter graph is one cycle with trees hanging into it. Precompute the cycles (cycle id, position, length) and for every planet its distance `toCycle` to the cycle; with binary lifting we can also jump `k` teleports in O(log n). For a query `(a, b)`:

- If `b` is a tree planet, it is reachable only if it lies on `a`'s path down to the cycle: then `d = toCycle[a] − toCycle[b] ≥ 0` and jumping `d` steps from `a` must land exactly on `b`.
- If `b` is on a cycle, jump `toCycle[a]` steps to the cycle planet where `a` arrives; if it is on the same cycle as `b`, add the forward distance along the cycle `(pos[b] − pos[entry]) mod length`.

Otherwise the answer is `-1`. Walking teleport by teleport per query is too slow when tails are long.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n log n)
