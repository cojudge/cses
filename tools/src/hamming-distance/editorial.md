## Approach

Encode each bit string as a 32-bit integer (length at most 30 fits comfortably), so the Hamming distance between two strings is the popcount of the xor of their codes. First rule out the small distances directly: a duplicate code (found by sorting) means distance `0`, and flipping each single bit of each code and checking membership in a hash set detects distance `1`. With `0` and `1` excluded, the first pair at distance `2` encountered by the pairwise popcount scan is already optimal and stops the search; only when the minimum is at least `3` does the scan run over all pairs, at most about 2·10^8 fast 32-bit popcounts.

## Complexity Analysis

- **Time Complexity:** O(n · k) for the small-distance checks, plus O(n^2) worst-case popcounts
- **Space Complexity:** O(n)
