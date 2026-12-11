## Approach

Root the tree at node 1 and compute, bottom-up, the height of each node: the longest downward path starting there. A longest path in the whole tree has a unique highest node where its two halves meet, and at that node the path is exactly the sum of the two longest child branches. Tracking that sum at every node and taking the maximum yields the diameter.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
