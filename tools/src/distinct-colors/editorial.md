## Approach

Flatten the rooted tree with an iterative depth-first order: the nodes of every subtree then form one contiguous range of positions. Answer each subtree range offline, ordered by its right end. Sweeping the flattened order from left to right, a Fenwick tree keeps a marker only at the most recent occurrence of each color seen so far (the previous occurrence of the same color is unmarked); the markers inside a range are therefore exactly its distinct colors. Colors up to 10^9 are compressed before indexing the last-occurrence table.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
