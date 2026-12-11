## Approach

A cover of the DAG's vertices by `k` directed paths corresponds to a matching of size `n - k` in the bipartite graph that splits each vertex into a left and a right copy, with an edge `u_left -> v_right` for every DAG edge `u -> v` (matched edges link consecutive path vertices). So two paths suffice exactly when a matching of size at least `n - 2` exists. Hopcroft-Karp finds a maximum matching, stopping early once `n - 2` matches are reached; following matched edges then recovers the (at most two) paths. If the maximum matching is smaller, the minimum path cover has more than two paths and the answer is `NO`.

## Complexity Analysis

- **Time Complexity:** O(m √n) for the Hopcroft-Karp matching
- **Space Complexity:** O(n + m)
