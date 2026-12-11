## Approach

Fix one letter. A valid subgrid is exactly a pair of columns in which the letter appears in at least two different rows, so sweep the rows top to bottom while remembering, for each column `c`, the bitset of columns `c2 > c` that have already co-occurred with `c` in an earlier row. For the current row, its letter positions as a bitset are intersected with these remembered pair sets: any common bit is a repeated column pair and hence a valid subgrid. If no repeat occurs, the current row's pairs are added to the remembered sets. Each letter is handled independently, and the bitsets keep the total work far below enumerating row or column pairs explicitly.

## Complexity Analysis

- **Time Complexity:** O(k · n^2 / 64) words-level operations in the worst case, typically much less with early exits
- **Space Complexity:** O(n^2 / 64) per letter
