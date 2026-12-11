## Approach

Place the values `1, 2, …` one after another: if value `i` is not already at position `i`, reverse the subarray from `i` to its current position, which brings it into place and never disturbs the already sorted prefix. This uses at most one reversal per position, hence at most `n` reversals. The current sequence is maintained in an implicit treap (random priorities, split/merge by size, lazy reversal) with parent pointers, so the current index of any value and each interval reversal both cost logarithmic time.

## Complexity Analysis

- **Time Complexity:** O(n log n) expected for building the treap and performing the n placements, each a constant number of splits and merges
- **Space Complexity:** O(n)
