## Approach

Say `L(x)` is the last position in the input of any value smaller than `x`. If `x` comes before `y`, `y` is larger than `x`, and `y` is pushed while `x` is still on its stack (`pos[y] < L(x)`), then `x` and `y` cannot share a stack: `y` would sit above `x` but must leave later. Every other pair may share a stack, so the task is to 2-color the graph of these forbidden pairs. Sweeping the input left to right, the forbidden partners of the current element are exactly the still-active earlier smaller elements; a parity disjoint-set union merges their components (one representative per component suffices), and a second sweep with a color-mask segment tree detects any edge joining equal colors, which is precisely the impossibility condition.

## Complexity Analysis

- **Time Complexity:** O(n log² n) for the sweep segment-tree operations and small-to-large component relabelling
- **Space Complexity:** O(n)
