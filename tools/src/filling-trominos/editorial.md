## Approach

A rectangle admits an L-tromino tiling exactly when its area is divisible by 3, both sides are at least 2, and it is not 3 by odd or odd by 3. Rectangles with an even side facing a multiple of 3 are tiled by 2x3 and 3x2 blocks, each split into two L-trominoes. The remaining tileable rectangles (for example 9x5, 9x7, 9x9 and their transposes, given as fixed special blocks) are handled by splitting the rectangle along a full horizontal or vertical line into two smaller tileable rectangles and tiling those recursively, until only block rectangles and special blocks remain. Finally each tromino is lettered greedily with a letter unused by its already-lettered neighbours — a tromino has at most 8 neighbouring trominoes, so one of the 26 letters always remains.

## Complexity Analysis

- **Time Complexity:** O(nm) per test case to emit the trominoes and letter them
- **Space Complexity:** O(nm)
