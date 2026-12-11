## Approach

Slide the window and keep how many times each value occurs in it (a hash map, or an array after coordinate compression). The number of distinct values only changes when a count goes from 0 to 1 (a new value enters) or from 1 to 0 (the last copy leaves), so each step is O(1). Recomputing a set for every window costs O(n·k) and is too slow.

## Complexity Analysis

- **Time Complexity:** O(n) expected (O(n log n) with sorting-based compression)
- **Space Complexity:** O(n)
