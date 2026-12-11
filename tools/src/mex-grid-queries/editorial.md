## Approach

Switch to zero-based coordinates `i = y - 1` and `j = x - 1`. The cell then contains `i XOR j`: the entries to its left are `i XOR j'` for smaller `j'`, those above are `i' XOR j` for smaller `i'`, the value `i XOR j` itself would require the excluded indices `j' = j` or `i' = i`, and an induction on the highest differing bit shows every smaller nonnegative integer already occurs on the left or above. So the answer is a single XOR.

## Complexity Analysis

- **Time Complexity:** O(1) for the single XOR
- **Space Complexity:** O(1)
