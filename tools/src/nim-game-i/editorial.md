## Approach

This is the normal-play game of Nim, where a move reduces one heap and the player taking the last stick wins. By the Sprague-Grundy theory for Nim, a heap of size `x` has Grundy number `x`, and the xor of the Grundy numbers (`x1 xor ... xor xn`) is zero exactly in losing positions. So the first player wins if and only if the xor of all heap sizes is nonzero; no need to simulate any moves.

## Complexity Analysis

- **Time Complexity:** O(sum of n) over all test cases
- **Space Complexity:** O(1) besides input and output buffers
