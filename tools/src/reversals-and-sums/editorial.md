## Approach

Keep the array in an implicit treap: a randomised balanced binary tree whose in-order traversal is the array, where positions are given by subtree sizes rather than stored keys. Every node stores its subtree size and subtree sum and a lazy "reversed" flag. For an operation on `[a, b]`, split the treap into the first `a − 1` elements, the next `b − a + 1` elements and the rest. The middle tree is exactly the range: either read its sum, or toggle its reversed flag. Then merge the three parts back. The flag is pushed down (swap the children and toggle the flag of both children) before a node's children are visited. Splits and merges take O(log n) expected time, and sums need 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n) expected
- **Space Complexity:** O(n)
