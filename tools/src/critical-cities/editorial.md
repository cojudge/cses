## Approach

A city lies on every route from `1` to `n` exactly when it dominates `n` in the flow graph rooted at `1` and postdominates `1`, i.e. dominates `1` in the reversed graph rooted at `n`. Immediate dominators for both flow graphs are computed with the Lengauer-Tarjan algorithm: a DFS numbering, semi-dominator computation in decreasing DFS order with a link/eval disjoint-set structure, bucket processing, and a final correction pass (in increasing DFS order). The critical cities are the intersection of the ancestor chain of `n` in the forward dominator tree with the ancestor chain of `1` in the reversed dominator tree; vertices unreachable from the respective roots are ignored, so only vertices on some `1`-to-`n` route can qualify.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
