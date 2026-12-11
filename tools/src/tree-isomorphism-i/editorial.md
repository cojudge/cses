## Approach

Root both trees at node 1 and compute canonical AHU codes bottom-up: a leaf's signature is its height (0) alone, and an internal node's signature is its height followed by the sorted codes of its children, mapped to a small integer through a dictionary shared by the two trees of a test case. Identical rooted subtree shapes always receive identical codes, and different shapes receive different codes (the height component separates shapes of different heights), so the roots' codes agree exactly when the rooted unordered trees are isomorphic. Children are attached by an iterative stack traversal from the root, processing nodes in reverse order so every child is coded before its parent.

## Complexity Analysis

- **Time Complexity:** O(n log n) per test case (sorting child codes)
- **Space Complexity:** O(n)
