## Approach

Fix the bottom row of the rectangles. For each column, its height is the number of consecutive cells of the bottom cell's letter ending upward in that column. Inside a maximal block of one letter in the bottom row, these heights form a histogram for that letter, and the number of monochromatic rectangles ending at column `c` is the sum of the minimum heights over all subarrays ending at `c`. A monotone stack finds the previous strictly smaller height `p` for each column in overall linear time, giving `ends[c] = heights[c] * (c - p) + ends[p]`, which is added to the answer for the block's letter. Summing over all rows counts every monochromatic rectangle exactly once, by its bottom-right corner.

## Complexity Analysis

- **Time Complexity:** O(n^2) for the heights and one stack pass per row
- **Space Complexity:** O(n + k)
