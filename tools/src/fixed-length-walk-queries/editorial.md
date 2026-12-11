## Approach

If a walk of length `L` goes from `a` to `b`, then walks of length `L + 2, L + 4, …` also exist: step back and forth along any edge at the end. So the answer is `YES` exactly when `x` is at least the length of the shortest walk from `a` to `b` whose length has the same parity as `x`. These shortest walks come from a BFS over the states `(node, parity of the steps taken)`: each edge `u–v` connects `(u, p)` with `(v, 1 − p)`. A state is unreachable when the graph is bipartite and the parity does not match the colours. Group the queries by their source and run one BFS of size O(n + m) per distinct source. With at most `n` sources this is at most `2500 · 15000` steps, and it needs only O(n) memory.

## Complexity Analysis

- **Time Complexity:** O(n · (n + m) + q)
- **Space Complexity:** O(n + m + q)
