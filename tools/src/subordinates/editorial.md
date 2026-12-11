## Approach

Root the hierarchy at the general director and record everyone reachable by walking down child links. Visiting nodes in an iterative order from the root and then processing them in reverse guarantees every child is handled before its boss: the subtree size of an employee is one plus the subtree sizes of all direct reports. Subtracting one (the employee themself) gives the subordinate count.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
