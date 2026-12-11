## Approach

The sorted rotations form a matrix whose first column is the sorted transformed string and whose last column is the given string. Matching each last-column character with the same occurrence in the first column defines the LF permutation between rows, built here by a stable counting sort of the row indices by their last character (only 27 distinct characters occur). Starting from the row whose last character is `#` and repeatedly applying this permutation emits the original string from left to right followed by `#`, because the character after each row's last character in the cyclic string is the first character of the corresponding row. Dropping the final `#` gives the answer in linear time.

## Complexity Analysis

- **Time Complexity:** O(n) for counting sort and the traversal
- **Space Complexity:** O(n)
