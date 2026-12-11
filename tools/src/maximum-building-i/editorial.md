## Approach

Fix the bottom row of the building. For each column, its height is the number of consecutive empty squares ending upward in that column (reset by a tree), so every all-empty rectangle with this bottom row is a rectangle in the histogram of these heights. A monotone increasing stack (with a zero-height sentinel) finds, for each column popped, the widest rectangle of its height; the maximum over all columns and rows is the answer. Each row's histogram is processed in linear time.

## Complexity Analysis

- **Time Complexity:** O(nm) for updating heights and scanning each row's histogram
- **Space Complexity:** O(m)
