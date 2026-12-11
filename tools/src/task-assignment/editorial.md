## Approach

This is a minimum-weight perfect matching (assignment problem) on a complete bipartite graph, solved by the Hungarian algorithm in `O(n^3)`. Row and column potentials `u` and `v` keep all reduced costs `c[i][j] - u[i] - v[j]` nonnegative, with equality on matched and tight edges. Employees are inserted one at a time: an alternating tree of tight edges is grown from the new employee until a free task is reached (each expansion adjusts potentials by the minimum slack `delta`), and the matching is flipped along the tree path. The resulting assignment is optimal by complementary slackness, and its cost is output together with the assignment itself.

## Complexity Analysis

- **Time Complexity:** O(n^3)
- **Space Complexity:** O(n^2)
