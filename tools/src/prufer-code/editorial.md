## Approach

In a Prüfer code, a node's degree in the tree is one plus its number of occurrences in the code. Decoding replays the construction backwards: maintain the set of current leaves (nodes of remaining degree 1) in a min-heap, repeatedly take the smallest leaf, connect it to the next code value, decrement both degrees, and insert the neighbor if it becomes a leaf. After consuming the whole code, the two remaining leaves are joined by the final edge. Choosing the *smallest* leaf at every step is essential — any other leaf order generally reconstructs a different tree.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
