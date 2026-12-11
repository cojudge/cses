## Approach

Run Dijkstra from `1` and from `n` on the reversed graph. An edge lies on some shortest `1`-to-`n` route exactly when `dist1[u] + w + distN[v]` equals the optimum distance `D`, and a vertex lies on some shortest route exactly when `dist1[v] + distN[v] = D`; these tight edges form a DAG (distances from `1` strictly increase along them). A city is visited by every shortest route exactly when it dominates `n` in this DAG and postdominates `1`. Immediate dominators in a DAG are computed in one topological pass: the immediate dominator of a vertex is the lowest common ancestor, in the dominator tree built so far, of all its predecessors (binary lifting maintains the growing tree). Intersecting the forward ancestor chain of `n` with the reverse ancestor chain of `1` gives precisely the certainly-visited cities.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n)
- **Space Complexity:** O(n log n)
