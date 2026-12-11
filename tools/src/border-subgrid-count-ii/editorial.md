## Approach

Precompute for every cell the length of the monochromatic run ending there extending left. Fix the top and bottom rows of the rectangles and maintain, for each column, whether the whole column segment between them is monochromatic (it stays monochromatic as the bottom row grows only while consecutive cells agree). For a right side `j` whose column is monochromatic, the top and bottom borders are monochromatic exactly when the left side is at or after both horizontal run starts in the top and bottom rows, and the left border is monochromatic exactly when the left column is monochromatic; a prefix count of monochromatic columns therefore gives the number of valid left sides for this right side, all having the letter of the bottom-right corner. Summing over all row pairs counts every border rectangle once.

## Complexity Analysis

- **Time Complexity:** O(n^3) for the O(n) work per pair of top/bottom rows
- **Space Complexity:** O(n^2) for the run table, O(n) otherwise
