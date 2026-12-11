## Approach

Record the position of every value in the second array. Reading the common values in the order of the first array produces a sequence of positions in the second array, and a common subsequence is exactly a set of values increasing in both orders — an increasing subsequence of that position sequence. A longest such subsequence is found in O(n log n) with patience sorting, keeping parent links to reconstruct one example.

## Complexity Analysis

- **Time Complexity:** O(n log n) for building the position sequence and computing its longest increasing subsequence
- **Space Complexity:** O(n + m)
