## Approach

Fix the top and bottom rows of a horizontal strip and summarise each column by the bitmask of letters occurring in that column within the strip (built incrementally as the bottom row grows). Sweeping the right side `j`, maintain for every letter its last column at most `j` whose mask contains it; a rectangle in the strip ending at `j` contains all letters exactly when its left side is at most the minimum of those lasts, giving `min + 1` choices for the left side. The current minimum and how many letters attain it are maintained while updating the lasts from each column mask, recomputing the minimum over the complement mask only when every minimising letter was just updated.

## Complexity Analysis

- **Time Complexity:** O(n^3) strips/columns steps, each updating the letters present in one column mask (at most `k` of them)
- **Space Complexity:** O(n + k)
