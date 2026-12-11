## Approach

A road is necessary exactly when it is a bridge of the (connected) graph. Run a depth-first search computing discovery times `tin` and lowlink values `low`, where `low[v]` is the earliest discovery time reachable from `v`'s subtree using one back edge. A tree edge to a child `v` is a bridge precisely when `low[v] > tin[parent]`, i.e. the child's subtree has no way back above the parent. Because the graph can be a path of 10^5 cities, the search is iterative with explicit stack frames holding the next neighbour to explore; when a frame finishes, its lowlink is propagated to the parent and the bridge test is applied.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
