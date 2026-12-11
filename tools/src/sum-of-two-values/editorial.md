## Approach

Scan the array once and keep a hash map from each value seen so far to its position. For the current value `v`, look up `x - v` in the map before inserting `v`; a hit gives two different positions, and inserting afterwards guarantees an element is never paired with itself (the usual pitfall when `2v = x`). If the scan ends with no hit, the answer is `IMPOSSIBLE`.

## Complexity Analysis

- **Time Complexity:** O(n) expected
- **Space Complexity:** O(n)
