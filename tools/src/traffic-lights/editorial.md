## Approach

Adding lights splits segments and the maximum may drop, which is hard to maintain directly. Reverse the process: start with all lights present, compute the longest gap, and remove lights from last to first. Removing a light merges two neighbouring gaps (tracked with a doubly linked list over the sorted positions), so the maximum never decreases and a single running value suffices. The answer for step `i` is the maximum just before removing light `i`.

## Complexity Analysis

- **Time Complexity:** O(n log n) for sorting
- **Space Complexity:** O(n)
