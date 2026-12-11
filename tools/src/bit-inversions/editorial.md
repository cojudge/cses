## Approach

Maintain the bit string in a segment tree where each node stores, separately for runs of `0`s and runs of `1`s, the longest prefix run, suffix run and internal run within its segment. Merging two children extends a prefix or suffix run only when the child's whole side is one run of that colour, and the best run either lies in a child or crosses the boundary as suffix plus prefix. A lazy flip flag swaps the `0` and `1` statistics of a node, so flipping one bit is a point update in O(log n) and the root's best values give the longest equal-bit substring after each update.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n) to build the tree and process each flip
- **Space Complexity:** O(n)
