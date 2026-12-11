## Approach

Let `dp` be the number of distinct subsequences of the processed prefix, including the empty subsequence. Appending a new character `c` doubles `dp`: every old subsequence either stays as it is or gains `c` at the end. The second batch duplicates exactly the subsequences that were already created when `c` last appeared, whose count is the `dp` value from just before that previous occurrence; storing that value per letter (there are only 26) and subtracting it on each occurrence removes the duplicates, all modulo `1\,000\,000\,007`. Subtracting the empty subsequence at the end gives the answer.

## Complexity Analysis

- **Time Complexity:** O(n), one pass over the string
- **Space Complexity:** O(1) (26 stored values)
