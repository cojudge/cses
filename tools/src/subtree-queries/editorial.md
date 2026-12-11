## Approach

Flatten the rooted tree with an iterative depth-first order: the nodes of every subtree then form one contiguous range of positions. A Fenwick tree over this order stores the node values, so changing a node's value is a point update at its position and a subtree sum is a range sum. Subtree sizes, needed to turn a position into a whole subtree range, come from a bottom-up pass over the same order. Sums can exceed 32 bits (up to 2·10^14), so 64-bit integers are used throughout.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)
