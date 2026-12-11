## Approach

Represent the string as an implicit treap (a randomized balanced binary tree keyed by inorder position, with subtree sizes and a lazy reverse flag at each node), so splitting by position and merging sequences take logarithmic expected time. Reversing `[a, b]` is two splits (at `a - 1` and at `b`), toggling the lazy flag on the middle treap, and merging the three pieces back; the flag swaps a subtree's children and propagates to them on descent (`push`), which is applied before recursing in both split and merge. An inorder traversal that pushes flags along the way prints the final string. Reversing substrings directly would cost the segment length per operation.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n) expected
- **Space Complexity:** O(n)
