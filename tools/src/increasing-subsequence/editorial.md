## Approach

Maintain `tails[l]`, the smallest possible last element of an increasing subsequence of length `l+1` among the elements processed so far; this array is always sorted. For each new value `x`, binary search for the first tail entry at least `x` and replace it with `x` (a smaller ending value can only help future elements), or append `x` when every tail is smaller, which extends the longest length by one. Using the first entry `>= x` (rather than `> x`) is what makes the subsequence strictly increasing. The final length of `tails` is the answer.

## Complexity Analysis

- **Time Complexity:** O(n log n) for the binary searches
- **Space Complexity:** O(n)
