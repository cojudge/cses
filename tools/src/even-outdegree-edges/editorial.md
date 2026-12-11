## Approach

Orient edges during a depth-first search so that parity is fixed bottom-up. Back edges are oriented toward their ancestor immediately. When a node finishes, all of its incident edges except the tree edge to its parent are already oriented, so that last edge is directed to make the node's outdegree parity even: upward if the current parity is odd, downward otherwise. Only the DFS root has no remaining edge to fix, and its final parity equals the parity of its component's edge count (outdegrees in a component sum to that count), so a component is feasible exactly when it has an even number of edges. The search is iterative with explicit stack frames.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(n + m)
