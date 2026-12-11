## Approach

Build the prefix function `pi` of the pattern, where `pi[i]` is the length of the longest proper border of the pattern prefix ending at `i`. Then scan the text once while maintaining `j`, the length of the longest pattern prefix matched ending at the current position. On a mismatch, fall back to `pi[j - 1]` and retry instead of restarting, which keeps the scan linear (this matters for texts and patterns made almost entirely of one repeated character). After a full match, continue from `pi[m - 1]` so that overlapping occurrences are counted as well.

## Complexity Analysis

- **Time Complexity:** O(n + m)
- **Space Complexity:** O(m)
