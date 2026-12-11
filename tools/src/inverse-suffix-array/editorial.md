## Approach

Walk through the suffix array, assigning letters in non-decreasing order, which every valid string must satisfy because suffixes are sorted by their first letter. Consider adjacent suffixes `p` and `q` in the array (`p` first). If they get the same letter, their order is decided by the remaining suffixes `p + 1` and `q + 1`, so this is allowed exactly when `p + 1` comes before `q + 1` in the array (the empty suffix counts as the smallest). Otherwise `q` must get the next letter. Increasing the letter only when forced uses the fewest letters possible, and the resulting string has exactly the given suffix array. If more than 26 letters are needed, no answer exists and we print `-1`.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
