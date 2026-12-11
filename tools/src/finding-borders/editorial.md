## Approach

Compute the prefix function `pi`, where `pi[i]` is the length of the longest proper border of the prefix ending at `i`, in one linear scan: on a mismatch, fall back to `pi[j - 1]` and retry. The value `pi[n - 1]` is the longest border of the whole string, and every shorter border is itself a border of that longest border. Following `pi` links from `pi[n - 1]` down to `0` therefore enumerates all border lengths (in decreasing order, so reverse them for the output). The chain can be `n - 1` links long, for example for a string of one repeated character.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Space Complexity:** O(n)
