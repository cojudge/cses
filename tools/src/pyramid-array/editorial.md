## Approach

Adjacently swapping a permutation into a target ordering costs the number of discordant pairs, so think of assigning each element to the increasing left side or the decreasing right side of the pyramid (the maximum element sits at the peak). For an element of value-rank `i`, every larger element lies either before or after it in the initial array. If the element goes to the left side, exactly the larger elements before it are discordant with it; if it goes to the right side, exactly the larger elements after it are discordant — and this cost depends only on the element's own side choice, not on the others', because the target order of any two elements is determined by the smaller element's side. Hence each element independently contributes the minimum of those two counts, computed for all elements by sweeping values in decreasing order with a Fenwick tree over initial positions.

## Complexity Analysis

- **Time Complexity:** O(n log n) for sorting by value and the Fenwick operations
- **Space Complexity:** O(n)
