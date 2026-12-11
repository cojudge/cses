## Approach

Represent the string as an implicit treap (a randomized balanced binary tree keyed by inorder position, with subtree sizes stored at each node), so splitting by position and merging sequences take logarithmic expected time. Cutting `[a, b]` and appending it at the end is two splits — at `a - 1` and at `b` — producing a prefix, the cut segment, and a suffix, followed by the merges `prefix + suffix` and then `+ segment`. An inorder traversal at the end prints the final string. Rebuilding the string after every operation would be quadratic, since up to 2·10^5 operations can each move a segment of length 2·10^5.

## Complexity Analysis

- **Time Complexity:** O((n + m) log n) expected
- **Space Complexity:** O(n)
