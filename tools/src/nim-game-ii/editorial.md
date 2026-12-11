## Approach

For a single heap, removing 1, 2, or 3 sticks reaches the three preceding Grundy numbers, whose mex repeats with period 4: the Grundy number of a heap of size `x` is `x mod 4`. The disjunctive sum of independent heaps is losing exactly when the xor of the Grundy numbers is zero (Sprague-Grundy theory for impartial games), so the first player wins exactly when `x1 mod 4 xor ... xor xn mod 4` is nonzero.

## Complexity Analysis

- **Time Complexity:** O(sum of n) over all test cases
- **Space Complexity:** O(1) besides input and output buffers
