## Approach

Flatten the rooted tree with an iterative depth-first order: the nodes of every subtree then form one contiguous range of positions. Changing the value of a node `s` changes the root-to-node answer of exactly the nodes in the subtree of `s`, so maintain a Fenwick tree that supports adding a delta to a whole subtree range and querying a single position; the point query at `s` is then the sum on the root-to-`s` path. Subtree ranges come from positions plus subtree sizes computed in a bottom-up pass. Answers can reach about 2·10^14, so 64-bit integers are used throughout.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)
